---
name: wireguard-tunnel-forensics
description: Use when a WireGuard-based VPN reports connected but no traffic flows, when handshakes look stale, when an endpoint stops answering, or when you need to tell a healthy tunnel from a live-but-dead one and from one that is still recovering. Provides the metrics to read, the thresholds that matter, and the order to check them in.
triggers:
- wireguard
- tunnel tanpa data
- vpn tersambung tapi internet mati
- handshake basi
- keepalive
- peer diam
- jalur data mati
---

# WireGuard Tunnel Forensics

## Overview

`Tunnel.State.UP` only means the TUN interface is installed. It proves nothing about data
flow. Reporting "the VPN is broken" from an UP state, then toggling it, destroys the
evidence and often hides that the underlay network was the problem.

## Three states to separate

| State | Signature | Action |
|---|---|---|
| Healthy | fresh handshake (< 180 s), rx grows while traffic flows | none |
| Alive, no data | state UP, stale handshake or flat rx | check egress path, endpoint, underlay |
| Recovering | state DOWN/CONNECTING, an active attempt or a scheduled bounce | wait, do not add actions |

## Diagnosis order

1. **Read backend state.** `UP`, `DOWN`, `TOGGLE`, or `CONNECTING`.
2. **Compute handshake age.** `now - latestHandshakeMs`. WireGuard rekeys roughly every
   2 minutes; after about 180 s without a new handshake the key is expired and data cannot
   flow.
3. **Sample byte counters twice.** Take a sample, wait 5–10 s, sample again. tx rising
   while rx is flat means packets leave and nothing returns.
4. **Prove end-to-end data.** Run a DNS query through the tunnel with a short timeout. This
   tests the full path, not just the interface.
5. **Check the endpoint.** Is it the same address the last handshake used? An endpoint
   rotation without a new handshake means packets go to an address that will not answer.
6. **Check the underlay.** While the tunnel is up, the default network is the VPN itself.
   Wi-Fi or cellular changes are only visible through non-VPN monitoring
   (`NET_CAPABILITY_NOT_VPN`). Without it, handover is caught only by the watchdog.

## Numbers to report

- handshake age (ms) at the start and end of the observation;
- rx/tx byte delta across the window;
- DNS probe result (pass/fail, how long);
- endpoint in use;
- recovery time after the disturbance is removed.

Without these five, the report is an impression.

## Traps

1. **Keepalive is not proof of data.** It keeps NAT mappings open; it can succeed while
   user traffic fails.
2. **UP after a crash.** State can lag reality; re-read from the backend, not from UI
   cache.
3. **Restarting as a reflex.** A restart erases the evidence and disguises the cause.
   Measure first, then recover.
4. **Blaming the app.** If rx stops right after a network change, the underlay is the
   cause, not the tunnel code.
5. **Probe timeout too short.** On a slow link (RTT ~2 s) a 3 s DNS probe fails on a
   healthy path. Scale the timeout to measured RTT.

## Checklist

- [ ] Backend state re-read, not cached.
- [ ] Handshake age computed and recorded.
- [ ] rx/tx compared at two points in time.
- [ ] End-to-end probe run with an RTT-appropriate timeout.
- [ ] Endpoint and underlay checked.
- [ ] Conclusion quotes numbers, not "it sometimes works".

## Resources

- `references/membaca-state.md` — reading state, statistics, and handshake data from the
  Android WireGuard backend, with observed patterns.
