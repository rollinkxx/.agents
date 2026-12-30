---
name: android-instrumentation-testing
description: Use when writing or debugging Android instrumentation tests that need privileged device manipulation (network conditions, process control, iptables, tc), or when a test result cannot be trusted because the condition under test may never have been applied. Covers capability probing, the SELinux boundary between the test process and adb shell, host-side condition setup, and the false-evidence traps that make a broken harness look like a product defect.
triggers:
- uji instrumentasi
- uji di emulator
- tes emulator
- adb root
- iptables emulator
- logcat kosong
- capability false
- ui automation
---

# Android Instrumentation Testing

## Overview

Instrumentation tests on Android fail in two directions. Either they cannot apply the
condition they claim to test, or they never trigger the behaviour at all — and both look
like product defects in the report. This skill fixes the harness first, so the numbers
mean something.

Three rules govern everything below:

1. Prove capability before planning around it.
2. Never conclude "no effect" from an unverified failure.
3. Every pass or fail must point at a specific evidence line.

## Step 1: Probe capability

Run this against a booted emulator before writing any test:

```bash
adb root; adb wait-for-device
adb shell id
adb shell which su; adb shell su 0 id
adb shell which iptables; adb shell su 0 iptables -L OUTPUT -n | head -5
adb shell su 0 iptables -I OUTPUT -p udp -d <CIDR-endpoint> -j DROP
adb shell su 0 iptables -C OUTPUT -p udp -d <CIDR-endpoint> -j DROP && echo VERIFY_OK
adb shell su 0 iptables -D OUTPUT -p udp -d <CIDR-endpoint> -j DROP
adb shell su 0 which tc; adb shell su 0 tc qdisc show dev wlan0
adb shell getenforce
```

`scripts/probe-emulator.sh` runs the same checks and exits non-zero on failure, so the
result can be attached as evidence. The probe decides the design: if `su` only works from
the host shell, conditions must be installed from the host.

## Step 2: Know which domain you are in

`UiAutomation.executeShellCommand` is **not** `adb shell`. It runs with the shell uid but
inside the app's SELinux domain, so `su` and logcat reads are denied even though the same
commands succeed from the host.

Practical consequences:

- Do not install iptables or tc from inside the test process.
- Do not use logcat as the channel between test and host.
- Use files in the app's `filesDir` as the request/response channel.

The permission matrix and how to prove each row: `references/domain-selinux.md`.

## Step 3: Split roles between host and app

The host installs privileged conditions and verifies them; the app only requests and
observes.

1. The test writes a condition name to `files/kondisi-permintaan`.
2. The host reads it with `adb shell run-as <pkg> cat files/kondisi-permintaan`.
3. The host applies the rule, verifies it with `iptables -C`, then writes
   `files/kondisi-siap`.
4. The test waits for the answer file to equal its request.

Full implementation, including stale-file handling: `references/protokol-kondisi.md`.

## Step 4: Verify installation, never silently skip

Every condition must be verified after installation (`iptables -C`, `tc qdisc show`), and
a failed installation must fail the job. A test that skips its condition still "passes"
without testing anything, and the numbers it produces mislead whoever reads them. If the
condition genuinely cannot be applied, report a harness limitation with the probe output —
not an application behaviour.

## Step 5: Assert the trigger, not just the outcome

A failure with no log line at all almost always means the trigger never ran.

```kotlin
scenario.onActivity {
    val button = it.findViewById<Button>(R.id.action)
    check(button.performClick()) { "button did not accept the click; nothing was triggered" }
}
```

If a test waits for a state (tunnel up, data flowing), it must also cause that state and
prove the cause succeeded.

## Step 6: Capture logs continuously

The emulator log buffer holds only a few minutes. A dump at the end loses exactly the
failure lines being investigated.

```bash
adb logcat -c
adb logcat -v time -s App:V TestAudit:I > "$out/logcat-live-$scenario.txt" 2>&1 &
LOGCAT_PID=$!
trap 'kill "$LOGCAT_PID" 2>/dev/null' EXIT
```

Capture the production tag as well as the test tag, or the failure cannot be attributed
to a layer.

## Checklist

- [ ] Capability probe run and its output attached.
- [ ] Condition verified installed (`iptables -C` / `tc qdisc show`).
- [ ] Trigger asserted (click return value, call result), not only the final state.
- [ ] Logs captured continuously, including the production tag.
- [ ] Reported numbers trace back to evidence lines.
- [ ] An unappliable condition fails the job or is flagged, never silently skipped.

## Resources

- `scripts/probe-emulator.sh` — capability probe; exits non-zero if any check fails.
- `references/domain-selinux.md` — app/shell/root permission matrix and how to prove it.
- `references/protokol-kondisi.md` — host/app request-response channel implementation.
- `references/antipola.md` — three real false-evidence failures and their fixes.
