---
name: android-emulator
description: "\"Use when a task needs a running Android emulator: creating or booting an AVD headlessly, waiting for boot completion, installing an APK, running instrumentation, capturing logcat, or emulating network and GSM conditions. Covers the three failure points that make emulator verification lie: an AVD that never boots, an app installed but not running, and a stale result.\""
triggers:
- emulator headless
- avd manager
- boot completed
- adb install
- emulator tidak boot
- sys.boot_completed
- emulator ci
- avd lifecycle
---

# Android Emulator Automation

## Overview

Use this skill whenever verification needs a running device. Emulator work fails
in three places: the AVD never boots, the app is installed but not running, or
the test result is stale. Each section below closes one of those gaps.

## 1. Pick the runtime

| Need | Use |
| --- | --- |
| Full control, network/GSM manipulation, snapshots | `emulator` + `adb` (below) |
| Repeatable CI instrumentation runs | Gradle Managed Devices |
| GitHub Actions | `reactivecircus/android-emulator-runner` |

Gradle Managed Devices:

```kotlin
// build.gradle.kts (app module)
testOptions {
    managedDevices {
        localDevices {
            create("api35") {
                device = "Pixel 6"
                apiLevel = 35
                systemImageSource = "aosp-atd"
            }
        }
    }
}
```

```bash
./gradlew api35DebugAndroidTest
```

## 2. Create and boot an AVD headlessly

```bash
SDK="${ANDROID_SDK_ROOT:-$HOME/android-sdk}"
AVD=ci_api35
yes | "$SDK/cmdline-tools/latest/bin/sdkmanager" --licenses >/dev/null
"$SDK/cmdline-tools/latest/bin/sdkmanager" "platform-tools" "emulator" \
  "system-images;android-35;google_apis;x86_64"

echo no | "$SDK/cmdline-tools/latest/bin/avdmanager" create avd \
  -n "$AVD" -k "system-images;android-35;google_apis;x86_64" --force

"$SDK/emulator/emulator" -avd "$AVD" \
  -no-window -no-audio -no-boot-anim -no-snapshot \
  -gpu swiftshader_indirect -netdelay none -netspeed full \
  > /tmp/emulator.log 2>&1 &
```

Wait for boot, not for the device node. `adb wait-for-device` returns before the
framework is ready and tests then fail with "package manager not ready":

```bash
adb wait-for-device
until [ "$(adb shell getprop sys.boot_completed 2>/dev/null | tr -d '\r')" = "1" ]; do
  sleep 2
done
adb shell input keyevent 82   # dismiss keyguard
adb shell wm dismiss-keyguard
```

For API 24-29 also wait for `dev.bootcomplete` and `init.svc.bootanim=stopped`.

## 3. Install and exercise the app

```bash
adb install -r -t app/build/outputs/apk/debug/app-debug.apk
adb shell am start -W -n com.example.app/.MainActivity
adb shell am instrument -w -e class com.example.app.SmokeTest \
  com.example.app.test/androidx.test.runner.AndroidJUnitRunner
adb shell pm grant com.example.app android.permission.POST_NOTIFICATIONS
adb exec-out screencap -p > /tmp/screen.png
adb shell uiautomator dump /sdcard/ui.xml && adb pull /sdcard/ui.xml /tmp/ui.xml
```

`adb shell pidof com.example.app` is the cheapest liveness check; empty output
means the process died even if `am start` reported success.

## 4. Logcat that is usable

```bash
adb logcat -c
adb logcat -v threadtime > /tmp/logcat.txt &
# ... exercise the app ...
adb logcat -d -v brief *:E > /tmp/errors.txt
grep -E "FATAL EXCEPTION|ANR in|beginning of crash" -A 20 /tmp/errors.txt
```

Filter to your PID so unrelated system noise does not hide the crash:
`adb logcat --pid="$(adb shell pidof -s com.example.app)"`.

## 5. Emulate conditions

```bash
adb emu network delay gprs        # slow link
adb emu network speed edge
adb emu gsm data off              # cellular data down
adb emu gsm data on
adb shell svc wifi disable
adb shell settings put global airplane_mode_on 1
adb shell settings put global always_on_vpn_app com.example.app
adb reboot                        # boot-recovery scenarios
```

`adb emu` talks to the emulator console and needs the auth token in
`~/.emulator_console_auth_token`; prefer `adb shell` commands in CI because they
need no token.

## 6. Tear down cleanly

```bash
adb emu kill
pkill -f "emulator -avd $AVD" || true
"$SDK/cmdline-tools/latest/bin/avdmanager" delete avd -n "$AVD"
```

A leaked emulator process keeps the AVD lock and the next run fails with
"AVD is already running". Always kill before reusing the name.

## 7. CI notes

- Enable KVM: on GitHub-hosted runners add the `reactivecircus/android-emulator-runner`
  action with `arch: x86_64` and `target: google_apis`; nested virtualization must be
  available, otherwise the emulator boots in software mode and times out.
- Set `disable-animations: true` to remove flaky UI timing.
- Capture `adb logcat -d` and screenshots as artifacts on failure (`if: always()`),
  otherwise a red job gives no diagnosis.

## Red flags

- A test that passes without `sys.boot_completed` check is probably asserting on
  a cold boot race, not on app behaviour.
- `am start` returning `Warning: Activity not started` means the app was already
  running; kill it first when testing launch paths.
- Screenshots taken while the screen is off are black; wake the device first.
