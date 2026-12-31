---
name: android-play-compliance
description: "Use when preparing an Android app for Play review or recovering from a policy rejection: target API level, foreground service types and their justification, data safety declarations, sensitive permissions, VpnService disclosure, and AAB artifact requirements. Marks the claims that must be re-read from Play Console instead of trusted from memory."
triggers:
- play console
- data safety form
- foreground service type
- targetsdk play
- kebijakan play
- penolakan play console
---

# Google Play Compliance

## Overview

Play rejects on declarations, not only on code. Most rejections come from a
manifest entry that has no matching declaration in the Console.

## 1. Target API level

New apps and updates must target an API level within one year of the latest
release. Play blocks the upload, not the build, so check before cutting a release:
`./gradlew :app:assembleRelease` succeeds and the Console upload fails.

```bash
"$ANDROID_HOME"/build-tools/*/aapt2 dump badging app/build/outputs/apk/release/app-release.apk \
  | grep -E "targetSdkVersion|minSdkVersion"
```

Also confirm `minSdk` matches what the store listing claims for device support.

## 2. Foreground service types

Every foreground service needs `android:foregroundServiceType` and a matching
`FOREGROUND_SERVICE_<TYPE>` permission. Android 14+ throws
`MissingForegroundServiceTypeException` at `startForeground()` when these are
inconsistent, which users see as a crash on connect.

```xml
<uses-permission android:name="android.permission.FOREGROUND_SERVICE" />
<uses-permission android:name="android.permission.FOREGROUND_SERVICE_SPECIAL_USE" />

<service
    android:name=".VpnService"
    android:exported="false"
    android:foregroundServiceType="specialUse">
    <property
        android:name="android.app.PROPERTY_SPECIAL_USE_FGS_SUBTYPE"
        android:value="Maintains an encrypted tunnel for user-initiated VPN sessions" />
</service>
```

`specialUse` requires a written justification in the Console. State the concrete
user-visible function, not "core functionality".

## 3. Data safety form

Declare every collection path in code, not just the ones you consider sensitive:

- Crash/analytics SDKs collect device IDs and diagnostics.
- `READ_PHONE_STATE`, `ACCESS_FINE_LOCATION`, `QUERY_ALL_PACKAGES` all need
  purpose statements; `QUERY_ALL_PACKAGES` needs a Play-approved use case or must
  be replaced with a `<queries>` element listing specific packages.
- Removing `com.google.android.gms.permission.AD_ID` when no ads SDK is present
  avoids an "advertising ID" declaration that would otherwise be required.

## 4. VpnService apps

A VPN app needs:

- Play policy acknowledgement that the app uses `VpnService`.
- A prominent disclosure screen before the first `VpnService.prepare()` call,
  describing what is routed through the tunnel.
- Privacy policy covering traffic data, and a statement that traffic is not sold.
- No `VpnService` use for ad blocking on behalf of other apps without disclosure.

The disclosure must appear in-app, before the system consent dialog, and be
affirmatively accepted. A link in settings is not a disclosure.

## 5. Artifact requirements

- Upload an AAB, not an APK, for new apps and updates.
- Provide 64-bit native libraries: `arm64-v8a` must be present when `lib/` exists.
- `android:debuggable` must be false in release, and the APK must not be signed
  with the debug key.
- `android:exported` is mandatory on every component with an intent filter.
- `allowBackup` should be explicitly set; a VPN or auth app usually wants `false`.

## 6. Pre-submission checklist

- [ ] `targetSdkVersion` within the current requirement window
- [ ] Every foreground service has a type plus the matching permission
- [ ] `specialUse` subtype property filled with a user-facing justification
- [ ] Data safety form matches manifest permissions and bundled SDKs
- [ ] In-app disclosure before permission or `VpnService.prepare()` prompts
- [ ] Privacy policy URL live and reachable
- [ ] Account deletion path documented if the app creates accounts
- [ ] AAB signed with the upload key, `versionCode` never reused
- [ ] Store listing screenshots show the current UI

## 7. When a release is rejected

Read the policy ID in the email, not the summary. Reproduce the exact path the
reviewer described, fix the declaration or the code, then reply in the appeal
form with the change and the build number. Re-submitting without a change spends
another review cycle and can escalate to a strike.

## Not verified

These claims were written from operating knowledge, not read from the Play
Console documentation on the date of writing. Re-read them before relying on
them, because Play changes the window and the wording:

- The exact target API level required this year (the rule is "within one year of
  the latest Android release", the number is not recorded here).
- The current `specialUse` justification prompt and whether review requires a
  video.
- Which Data safety answers map to which SDK, since SDK vendors publish their
  own mapping and it changes between versions.

What is verified from source: the manifest requirements in section 2 (a missing
`foregroundServiceType` throws at `startForeground()` on Android 14+) and the
artifact checks in section 5, which are `aapt2` and `apksigner` output.
