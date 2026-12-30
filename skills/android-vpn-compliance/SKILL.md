---
name: android-vpn-compliance
description: Use when building or shipping an Android VPN app on VpnService, when connect fails or permission is lost, when a foreground service type is rejected, or when preparing a VPN app for Google Play review. Covers the prepare/establish lifecycle, manifest declarations, the specialUse foreground service type, and the release statements Play expects.
triggers:
- aplikasi vpn
- vpn service
- foreground service vpn
- specialuse
- always-on vpn
- per-app vpn
- ditolak play store
- vpn play store
---

# Android VPN Compliance

## Overview

Three things sink VPN apps most often: permission that is not re-checked, a foreground
service type that does not match real usage, and release statements that do not match
actual behaviour. This skill covers the first two from source and flags the third so it
is verified rather than assumed.

## Step 1: Permission and preparation

`VpnService.prepare()` returns an Intent when permission has not been granted and `null`
when the app is already prepared. Call it every time you connect: another app can become
the active VPN between sessions, and only one app can be the prepared VPN service at a
time.

Treat it as part of the UI flow. If an Intent comes back, show the system dialog. If the
user declines, do not report "connected".

## Step 2: Manifest declarations

- Protect the service with `android.permission.BIND_VPN_SERVICE` so only the system can
  bind to it.
- Advertise it with the `android.net.VpnService` intent filter so the system can find it.

Without both, the system never starts the service no matter how correct the code is.

## Step 3: Foreground service type

A VPN that stays connected needs a foreground service. For usage not covered by another
type, use `specialUse`:

- declare `android:foregroundServiceType="specialUse"` on the `<service>`;
- declare the `FOREGROUND_SERVICE_SPECIAL_USE` permission;
- add a `<property>` element inside `<service>` describing the use case — these values are
  reviewed during Play review.

When the app targets Android 14 or higher, foreground service types must also be declared
in Play Console under **Policy > App content**.

A mismatched type makes the system throw `ForegroundServiceTypeNotAllowedException`.

## Step 4: Lifecycle

- The service can be started by the app (user taps connect) or by the system (always-on
  VPN).
- Handle `establish()` returning `null`: stop claiming "connected" and show the real
  reason.
- Track the system's selected VPN; if another app takes over, treat the old session as
  ended.
- Test always-on and per-app VPN explicitly; both change how the service starts.

## Step 5: Release readiness

Before submitting, make sure these exist and agree with each other:

1. A privacy policy stating what is not collected.
2. A Data safety form matching actual behaviour.
3. The VPN usage declaration in Play Console.
4. Foreground service type declaration (targetSdk 34+).
5. A `specialUse` use-case description that matches the product.
6. No user traffic logging, or if present, disclosed and bounded.

## Verification checklist

- [ ] `prepare()` called on every connect attempt, not once at install.
- [ ] `establish()` null handled and tested (revoke permission while running).
- [ ] `BIND_VPN_SERVICE` plus intent filter present.
- [ ] Foreground service type matches usage and `<property>` is filled in.
- [ ] Play Console foreground service declaration done.
- [ ] Always-on and per-app VPN tested on device or emulator.
- [ ] Data safety and privacy policy match real behaviour.

## Limits and honesty

Play requirements change. This skill was assembled from the official pages listed in
`references/rujukan-resmi.md`, read on 2026-12-30. Re-check those links before submitting,
and do not invent requirements that are not there.

## Resources

- `references/rujukan-resmi.md` — quotes and links to the Android and Play pages used to
  write this skill, plus what was not verified.
