# Execution domains: app, shell, and root

## Summary

The same command succeeds or fails depending on where it runs. Measured on an AOSP
emulator (`target: default`, API 35) with SELinux `Enforcing`:

| Capability | From the test process (`UiAutomation.executeShellCommand`) | From host (`adb shell`) | From host (`adb shell su 0`) |
|---|---|---|---|
| `id` | works (uid 2000) | works | works (uid 0) |
| `su 0 id` | **denied** | works | works |
| `iptables -I/-C/-D` | denied (needs NET_ADMIN) | denied | **works** |
| `tc qdisc` | denied | denied | works |
| read `logcat -d` | **denied** | works | works |
| read `ip -o link show` | works | works | works |
| write own `filesDir` | works | — | — |
| read app `filesDir` | works | needs `run-as` | needs `run-as` |

Cause: `executeShellCommand` uses the shell uid but stays in the app's SELinux domain.
The domain, not the uid, is what restricts.

## Prove it, do not assume it

```bash
adb shell su 0 id                      # from host
adb shell su 0 iptables -C OUTPUT -j DROP
```

```kotlin
harness.shell("su 0 id")                        // empty/denied = app domain refuses
harness.shell("logcat -d -s MyTag:I | tail -1") // empty = logcat unreadable
```

If the test's output is empty while the host succeeds, the conclusion is "run it from the
host", not "the command is unavailable".

## Design consequences

1. Network, process, and packet manipulation: from the host.
2. Test-to-host channel: files in the app's `filesDir` (see `protokol-kondisi.md`).
3. `run-as` only works on `debuggable` builds; test variants usually carry an
   `applicationIdSuffix`, so use the suffixed package name.
4. Never disable SELinux (`setenforce 0`) to make a test pass: it changes the environment
   under test and the result stops representing a real device.

## Version note

Measured on API 35, `target: default`, `arch: x86_64`, GitHub Actions emulator runner.
`google_apis_playstore` images behave differently: `adb root` is unavailable, so `su 0`
cannot be used at all.
