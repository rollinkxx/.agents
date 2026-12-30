# Condition request protocol: the test asks, the host installs

## Problem

The test needs network conditions that require privilege, and it cannot read logcat to
receive instructions. Files in the app's `filesDir` solve both: the test writes, the host
reads with `run-as`, applies and verifies, then writes the answer.

## App side (Kotlin)

```kotlin
private fun requestFile() = File(context.filesDir, "kondisi-permintaan")
private fun answerFile() = File(context.filesDir, "kondisi-siap")

fun requestCondition(condition: String, timeoutMs: Long = 90_000): Boolean {
    log("kondisi", "minta", "kondisi" to condition)
    answerFile().delete()          // a stale answer must not satisfy a new request
    requestFile().writeText(condition)
    return waitFor(timeoutMs) { answer() == condition }
}

fun releaseCondition(condition: String, timeoutMs: Long = 60_000): Boolean {
    val target = "lepas:$condition"
    answerFile().delete()
    requestFile().writeText(target)
    return waitFor(timeoutMs) { answer() == target }
}

private fun answer(): String? =
    runCatching { answerFile().takeIf { it.exists() }?.readText()?.trim() }.getOrNull()
```

Delete both files at the start of every test so a previous scenario's request is not
replayed.

## Host side (bash)

```bash
read_request() {
  adb shell run-as "$pkg" cat files/kondisi-permintaan 2>/dev/null | tr -d '\r'
}

write_answer() {
  adb shell "run-as $pkg sh -c 'echo $1 > files/kondisi-siap'" >/dev/null 2>&1 || true
}

watch_conditions() {
  local stop="$1" last=""
  while [ ! -f "$stop" ]; do
    local now; now=$(read_request)
    if [ -n "$now" ] && [ "$now" != "$last" ]; then
      last="$now"
      case "$now" in
        lepas:*) local k="${now#lepas:}"
                 release_condition "$k"; write_answer "lepas:$k" ;;
        *)       if apply_condition "$now"; then
                   write_answer "$now"
                 else
                   echo "::error::failed to apply condition $now"
                 fi ;;
      esac
    fi
    sleep 1
  done
}
```

Rules used in practice:

| Condition | Command | Verify |
|---|---|---|
| `blackhole` | `iptables -I OUTPUT -p udp -d <CIDR> -j DROP` (+ `ip6tables`) | `iptables -C ...` |
| `dns` | `iptables -I OUTPUT -p udp --dport 53 -j DROP` and TCP 53 | `iptables -C ...` |
| `loss` | `iptables -I OUTPUT -p udp -m statistic --mode random --probability 0.6 -j DROP` | `iptables -C ...` |

Install a `trap` that releases every condition when the job ends, so a mid-run failure
does not leak rules into the next scenario.

## Proven pitfalls

1. **Stale answer file** — without `delete()`, the test reads an old answer and believes
   the new condition is ready.
2. **App not installed yet** — the watcher starts before `installDebug`; `run-as` fails
   and `cat` returns empty. Treat empty as "no request yet", not as an error.
3. **Package not debuggable** — `run-as` refuses; use the debug variant.
4. **Watcher re-applies** — remember the last handled value instead of reacting to the
   same file content repeatedly.
5. **Logcat as the channel** — does not work from the app domain; do not retry it.
