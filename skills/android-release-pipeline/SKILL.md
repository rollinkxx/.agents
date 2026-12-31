---
name: android-release-pipeline
description: "Use when building, signing or publishing an Android release: versionCode strategy, keystore from CI secrets, R8 shrinking, AAB versus APK, apksigner verification, GitHub Release upload, or Play Console publishing. Encodes the difference between a build that succeeded and an artifact that is signed, versioned, verified and reproducible."
triggers:
- signed apk
- release build
- keystore ci
- apksigner
- versioncode
- minify r8
- rilis apk
- tanda tangan apk
---

# Android Release Pipeline

## Overview

A release is not "gradle assembleRelease succeeded". It is: the artifact is
signed by the expected key, its version is unique and monotonic, shrinking did
not remove reflection targets, and the published file is the one that was tested.

## 1. Version identity

```kotlin
// build.gradle.kts
android {
    defaultConfig {
        versionCode = (System.getenv("VERSION_CODE") ?: "1").toInt()
        versionName = System.getenv("VERSION_NAME") ?: "0.0.0-dev"
    }
}
```

Derive both from the same source in CI (git tag `v1.4.2` -> `versionName=1.4.2`).
Never let two builds share a `versionCode`: Play rejects the upload and users keep
the old build. Prefer `versionCode = 10000 + commitCount` style schemes so debug
and release lines never collide.

## 2. Keystore handling

The keystore and its passwords live in CI secrets, never in git. `.gitignore`
must contain `*.jks`, `*.keystore`, `keystore.properties`.

```kotlin
val keystoreProps = Properties().apply {
    val f = rootProject.file("keystore.properties")
    if (f.exists()) f.inputStream().use { load(it) }
}

android {
    signingConfigs {
        create("release") {
            storeFile = file(System.getenv("KEYSTORE_PATH") ?: keystoreProps.getProperty("storeFile"))
            storePassword = System.getenv("KEYSTORE_PASSWORD") ?: keystoreProps.getProperty("storePassword")
            keyAlias = System.getenv("KEY_ALIAS") ?: keystoreProps.getProperty("keyAlias")
            keyPassword = System.getenv("KEY_PASSWORD") ?: keystoreProps.getProperty("keyPassword")
        }
    }
    buildTypes {
        release {
            isMinifyEnabled = true
            isShrinkResources = true
            proguardFiles(getDefaultProguardFile("proguard-android-optimize.txt"), "proguard-rules.pro")
            signingConfig = signingConfigs.getByName("release")
        }
    }
}
```

Reconstruct the keystore in CI without echoing it:

```bash
printf '%s' "$ANDROID_KEYSTORE_BASE64" | base64 -d > /tmp/release.jks
export KEYSTORE_PATH=/tmp/release.jks
```

Required secrets: `ANDROID_KEYSTORE_BASE64`, `KEYSTORE_PASSWORD`, `KEY_ALIAS`,
`KEY_PASSWORD`. Fail the job when any is empty; a release signed with the debug
key installs fine and then cannot be updated later.

## 3. Build

```bash
./gradlew --no-daemon clean assembleRelease   # APK (direct distribution)
./gradlew --no-daemon bundleRelease           # AAB (Play)
```

Outputs: `app/build/outputs/apk/release/*.apk`,
`app/build/outputs/bundle/release/*.aab`.

## 4. Verify before publishing

```bash
BT=$(ls -d "$ANDROID_HOME"/build-tools/* | sort -V | tail -1)
"$BT/apksigner" verify --print-certs app/build/outputs/apk/release/app-release.apk
"$BT/aapt2" dump badging app/build/outputs/apk/release/app-release.apk \
  | grep -E "package:|sdkVersion|targetSdkVersion|native-code"
sha256sum app/build/outputs/apk/release/app-release.apk
```

Check all four:
1. `apksigner` reports the release certificate, not `CN=Android Debug`.
2. `versionCode`/`versionName` match the intended release.
3. `native-code` lists `arm64-v8a` when the app ships native libs.
4. The APK installs on a clean emulator (`adb install -r`) and launches.

## 5. Publish

GitHub Release:

```bash
gh release create "v$VERSION_NAME" app/build/outputs/apk/release/app-release.apk \
  --title "v$VERSION_NAME" --notes-file CHANGELOG.md
```

Play Console (service account JSON in secrets):

```yaml
- uses: r0adkll/upload-google-play@v1
  with:
    serviceAccountJsonPlainText: ${{ secrets.PLAY_SERVICE_ACCOUNT_JSON }}
    packageName: com.example.app
    releaseFiles: app/build/outputs/bundle/release/app-release.aab
    track: internal
    status: draft
```

Start with `track: internal` and `status: draft`; promote only after the artifact
is verified. Play does not allow reusing a `versionCode` after upload, even for a
failed draft, so bump before retrying.

## 6. Shrinking failures

R8 problems surface only in release builds. Common causes:

- Reflection (serialization, DI, JNI callbacks): add `-keep` rules for the model
  or annotate and use consumer rules from the library.
- `ClassNotFoundException` on startup: keep the entry point classes named in
  `AndroidManifest.xml`.
- Keep the mapping file as an artifact: `app/build/outputs/mapping/release/mapping.txt`
  is required to deobfuscate production stack traces.

## 7. Release checklist

- [ ] `versionCode` greater than every published build
- [ ] Signed with the release key, verified by `apksigner`
- [ ] `lintRelease` and unit tests green on the exact commit
- [ ] Release APK smoke-installed on a clean emulator
- [ ] `mapping.txt` archived with the release
- [ ] Checksums published next to the artifact
- [ ] Changelog written before tagging, not after
