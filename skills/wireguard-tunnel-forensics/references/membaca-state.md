# Reading WireGuard state and statistics (Android)

## Data sources

| Data | How to obtain | Meaning |
|---|---|---|
| State | `backend.getState(tunnel)` | `UP` = TUN interface installed, not proof of data flow |
| Statistics | `backend.statistics(tunnel)` | cumulative `totalRxBytes`, `totalTxBytes` per session |
| Last handshake | `statistics.latestHandshakeMs` or the wrapper equivalent | epoch ms of the last successful handshake |
| Config | `tunnel.config()` | endpoint, keepalive, allowed IPs |

```kotlin
val state = backend.getState(tunnel)
val stats = backend.statistics(tunnel)
val handshakeAgeMs = if (stats.latestHandshakeMs > 0) {
    System.currentTimeMillis() - stats.latestHandshakeMs
} else -1L
```

## Thresholds

- **rekey** roughly every 120 s: WireGuard starts a new handshake before the key expires.
- **key expiry** around 180 s: after that, packets cannot be encrypted with the old key, so
  data stops flowing.
- **keepalive** typically 25 s: keeps NAT mappings alive, not proof of user traffic.

Practical consequence: a handshake older than 180 s on an UP tunnel means the data path is
already dead, even while the UI still shows "connected".

## Pattern table

| Pattern | Likely cause |
|---|---|
| fresh handshake, rx growing | healthy |
| fresh handshake, tx rising, rx flat | replies not returning: wrong endpoint, blackhole, or firewall |
| stale handshake, tx rising | packets sent to a peer that does not answer; endpoint changed |
| stale handshake, tx flat | no egress traffic at all; check routing and underlay |
| UP, handshake never established | initial handshake fails; check keys, endpoint, system clock |

## Observation window

Take two samples 5–10 s apart. Keep the gap below the keepalive interval (25 s) so byte
growth reflects real traffic rather than keepalives.

## System clock

Handshakes are time-based. A clock jump makes a handshake look stale or fresh when it is
not. If a jump occurs, record it and discard that tick.
