---
name: android-ci-github
description: "Use when building or debugging Android continuous integration on a hosted runner: workflow shape, Gradle caching, JDK setup, API level matrix for instrumentation, lint and test gates, artifact collection, and the usual reasons an emulator job times out. Avoids the built-in generic CI skill by staying on Android-specific commands and failure modes."
triggers:
- ci android
- matrix api level
- emulator runner
- gradle cache ci
- pipeline android merah
- workflow android
---

# Android CI on GitHub Actions

## Overview

Keep three jobs: a fast gate (unit tests + lint), an instrumentation job (emulator),
and a release job that only runs on tags. Everything else is latency.

## 1. Fast gate

```yaml
name: ci
on:
  pull_request:
  push:
    branches: [main]

concurrency:
  group: ci-${{ github.ref }}
  cancel-in-progress: true

jobs:
  gate:
    runs-on: ubuntu-latest
    timeout-minutes: 30
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-java@v4
        with:
          distribution: temurin
          java-version: 17
      - uses: gradle/actions/setup-gradle@v4
      - run: ./gradlew --no-daemon testDebugUnitTest lintDebug
      - uses: actions/upload-artifact@v4
        if: always()
        with:
          name: reports
          path: |
            **/build/reports/**
            **/build/test-results/**
```

`gradle/actions/setup-gradle` handles the dependency and configuration cache.
Do not hand-roll `actions/cache` for `~/.gradle` on top of it; duplicate caching
silently slows builds.

## 2. API level matrix

Run unit tests and lint once, not per API level. Only instrumentation needs the
matrix, because behaviour differences appear at runtime:

```yaml
  instrumented:
    needs: gate
    runs-on: ubuntu-latest
    timeout-minutes: 60
    strategy:
      fail-fast: false
      matrix:
        api: [24, 29, 35]
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-java@v4
        with: { distribution: temurin, java-version: 17 }
      - uses: gradle/actions/setup-gradle@v4
      - name: Enable KVM
        run: |
          echo 'KERNEL=="kvm", GROUP="kvm", MODE="0666", OPTIONS+="static_node=kvm"' \
            | sudo tee /etc/udev/rules.d/99-kvm4all.rules
          sudo udevadm control --reload-rules
          sudo udevadm trigger --name-match=kvm
      - uses: reactivecircus/android-emulator-runner@v2
        with:
          api-level: ${{ matrix.api }}
          target: google_apis
          arch: x86_64
          disable-animations: true
          emulator-options: -no-window -no-audio -no-snapshot -gpu swiftshader_indirect
          script: ./gradlew --no-daemon connectedDebugAndroidTest
      - uses: actions/upload-artifact@v4
        if: always()
        with:
          name: instrumented-api${{ matrix.api }}
          path: |
            **/build/reports/androidTests/**
            **/build/outputs/androidTest-results/**
```

`fail-fast: false` matters: one API level failing should not hide the others.

## 3. Release job

```yaml
  release:
    if: startsWith(github.ref, 'refs/tags/v')
    runs-on: ubuntu-latest
    permissions:
      contents: write
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-java@v4
        with: { distribution: temurin, java-version: 17 }
      - uses: gradle/actions/setup-gradle@v4
      - run: printf '%s' "$ANDROID_KEYSTORE_BASE64" | base64 -d > /tmp/release.jks
        env: { ANDROID_KEYSTORE_BASE64: "${{ secrets.ANDROID_KEYSTORE_BASE64 }}" }
      - run: ./gradlew --no-daemon assembleRelease bundleRelease
        env:
          KEYSTORE_PATH: /tmp/release.jks
          KEYSTORE_PASSWORD: ${{ secrets.KEYSTORE_PASSWORD }}
          KEY_ALIAS: ${{ secrets.KEY_ALIAS }}
          KEY_PASSWORD: ${{ secrets.KEY_PASSWORD }}
```

See `android-release-pipeline` for verification steps before publishing.

## 4. Caching that actually helps

- Cache Gradle (setup-gradle) and leave the Android SDK to the runner image.
- `--no-daemon` in CI: the daemon adds memory without reuse across jobs.
- Keep `org.gradle.jvmargs=-Xmx3g -XX:MaxMetaspaceSize=1g` in `gradle.properties`;
  the default heap OOMs on Kotlin compile + lint.
- Add `--build-cache` and `org.gradle.caching=true` for cross-job reuse.

## 5. Diagnosing red builds

| Symptom | Likely cause |
| --- | --- |
| `SDK location not found` | Missing `ANDROID_HOME` or `local.properties`; set `ANDROID_SDK_ROOT` |
| Emulator job times out at 0% | KVM not enabled, or `arch` mismatch on the runner |
| `No connected devices!` | Emulator not booted before Gradle; the action's `script` must run after boot |
| Tests pass locally, fail in CI | Animations, locale, or clock; `disable-animations: true` and fixed locale |
| OOM during lint | Heap too small, or lint analysing generated sources |
| Cache restore adds 2+ minutes | Stale cache key; let setup-gradle manage it |

Always upload `build/reports` on failure. A red job with no report forces a
re-run just to learn the assertion message.
