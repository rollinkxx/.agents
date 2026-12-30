# Antipatterns that produced false evidence

Three failures below actually happened during an Android VPN stability audit. Each ended
with a number that looked like a product finding but was a harness artefact.

## 1. A test that waits for a state without triggering it

**Symptom:** `connectMs=-1` and a 300 s duration on every run, tunnel DOWN the whole time,
and **not a single application log line**.

**Cause:** the test had its own "wait for tunnel up" block and never pressed the connect
button. Nothing connected, so nothing could fail.

**Detection:** absence of production logs is the signal. If the app really tried, it would
leave a trace; no trace at all means suspect the trigger.

**Fix:** press the button inside the test and assert its return value; measure again. The
same profile then connected successfully and the finding was retracted.

**Lesson:** a finding that cannot be reproduced under a different configuration is not yet
a finding.

## 2. `capability=false` hiding an uninstalled condition

**Symptom:** loss/blackhole/DNS scenarios "passed" while logging
`method: NOT_AVAILABLE`, `installed: False`, `output: ''`.

**Cause:** iptables was installed from inside the test process. `executeShellCommand` runs
in the app's SELinux domain, so `su` was denied, and the failure was swallowed as
"module not available".

**Detection:** compare host and test output for the same command (see
`domain-selinux.md`). Host succeeds and test fails means the domain is the problem, not
module availability.

**Fix:** installation moved to the host, verified with `iptables -C`; a failed
installation fails the job. All three scenarios then produced real measurements.

**Lesson:** a "skip when unavailable" path turns a test into decoration. If the condition
cannot be applied, the job must go red or the scenario must be explicitly marked as
untested.

## 3. Logcat as a communication channel

**Symptom:** the host wrote "condition installed", the test reported `active: false` and
failed its assertion.

**Cause:** the test read the marker with `logcat -d`, which is also denied in the app
domain. The marker existed in the buffer but was invisible to the reader.

**Detection:** have the test log the raw output of its reader command. Empty while the
host is writing means a read-permission problem, not a protocol problem.

**Fix:** channel moved to `filesDir` + `run-as` (see `protokol-kondisi.md`).

**Lesson:** inter-layer channels must use a path whose permissions are already proven, not
the easiest one to write.

## General rules

1. Every reported number must trace to one evidence line.
2. A failure with no log trace is an observability or harness failure until proven
   otherwise.
3. A "skip" path must never produce a passing status.
4. If results swing between runs without code changes, inspect the harness before blaming
   the product.
