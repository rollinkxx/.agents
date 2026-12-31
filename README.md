# .agents

User-level OpenHands skills (curated).

OpenHands loads skills from this repository for **all repositories belonging to
the user** (see docs: Organization and User Skills). Only the skills committed
here are loaded, so the catalog stays small.

## Contents

49 curated, coding-focused skills taken from
[affaan-m/ECC](https://github.com/affaan-m/ECC) at commit
`e6e43109fa6c1226ccdfa479bb968d3fa311b21e`.

15 skills taken from [obra/superpowers](https://github.com/obra/superpowers)
at commit `522986dabe61efd8bee711a6ffe30df679cf6195` (see Superpowers skills
below; `systematic-debugging` keeps its one localised cross-reference line).

10 workflow skills taken from
[addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) at commit
`abeb209c43eb9fff62ab078d48c16d8d11d6257c` (see Workflow skills below).

3 Android and VPN skills written for this repository from the
[rollinkxx/velum](https://github.com/rollinkxx/velum) stability audit on 2026-12-30
(see Android and VPN skills below).

5 Android delivery skills written for this repository on 2026-12-31 after a
catalog gap review (see Android delivery skills below).

11 Android build and data skills taken from
[rcosteira79/android-skills](https://github.com/rcosteira79/android-skills) at
commit `fa39ae26f224fac45b32280f66ac839ae57b4c64` (see Android build and data
skills below). Skill bodies are copied unchanged apart from two mechanical edits:
a `triggers:` block was added to the frontmatter, and `android-skills:<name>`
cross-references were retargeted to skills that exist in this repository.

5 document and MCP skills taken from
[anthropics/skills](https://github.com/anthropics/skills) at commit
`719bc4d770751e89b8937629f83a2f87bcdef070`, Apache 2.0 (see Document and MCP
skills below).

6 skills taken from [mattpocock/skills](https://github.com/mattpocock/skills)
at commit `558baad362af1352fb24c7998d758ba15ed8d581`, MIT licensed
(see Debugging and domain-modeling skills below).

2 skills taken from [wshobson/agents](https://github.com/wshobson/agents) at commit
`6bd882757248cbe78282d8625b61fec169bf3045`, MIT licensed (see Debugging
reference skills below).

### Path-triggered (fire when a matching file is touched)

| Skill | Globs |
| --- | --- |
| kotlin-patterns | `**/*.kt`, `**/*.kts` |
| python-patterns | `**/*.py` |
| typescript-patterns | `**/*.ts`, `**/*.tsx`, `**/*.js`, `**/*.jsx` |
| java-coding-standards | `**/*.java` |
| dotnet-patterns | `**/*.cs` |
| cpp-coding-standards | `**/*.cpp`, `**/*.hpp`, `**/*.cc`, `**/*.h` |
| golang-patterns | `**/*.go` |
| rust-patterns | `**/*.rs` |
| swiftui-patterns | `**/*.swift` |
| dart-flutter-patterns | `**/*.dart` |
| laravel-patterns | `**/*.php` |
| rails-patterns | `**/*.rb` |
| database-migrations | `**/migrations/**`, `**/*.sql` |
| architecture-decision-records | `docs/adr/**`, `**/adr/**` |
| contract-first | `**/openapi*.yaml`, `**/openapi*.yml`, `**/openapi*.json` |

### Keyword-triggered

| Group | Skills |
| --- | --- |
| Android / Kotlin | kotlin-coroutines-flows, kotlin-ktor-patterns, kotlin-testing, android-clean-architecture, compose-multiplatform-patterns |
| Android device & VPN | android-instrumentation-testing, android-vpn-compliance, wireguard-tunnel-forensics |
| Python & frontend | python-testing, fastapi-patterns, react-patterns, react-native-patterns, react-testing, vite-patterns, vue-patterns, nextjs-turbopack |
| API / data / infra | api-design, postgres-patterns, redis-patterns, error-handling, kubernetes-patterns, terraform-patterns |
| Java backend | springboot-patterns, springboot-tdd, springboot-verification |
| Quality & verification | coding-standards, tdd-workflow, e2e-testing, verification-loop, production-audit, codebase-onboarding, code-review-and-quality, performance-optimization, rust-testing, tdd, code-review |
| Architecture | hexagonal-architecture, improve-codebase-architecture, domain-modeling |
| Security | security-review, agent-security-hardening |
| Debugging | systematic-debugging, diagnosing-bugs, diagnosing-superpowers, debugging-and-error-recovery, debugging-strategies, parallel-debugging |
| Research | research |
| Agents / LLM | agent-architecture-audit, mcp-server-patterns |
| Documents & office | docx, pdf, pptx, xlsx, mcp-builder |
| Superpowers workflow | using-superpowers, brainstorming, writing-plans, executing-plans, subagent-driven-development, dispatching-parallel-agents, test-driven-development, verification-before-completion, finishing-a-development-branch, using-git-worktrees, requesting-code-review, receiving-code-review, writing-skills |

### Workflow skills

These fill gaps the sets above do not cover: requirements elicitation,
written specs, a recorded quality bar, adversarial doubt, production
observability, accessibility, and deprecation. They follow the same trigger
convention as the rest of this repository: plain phrase triggers, no slash
triggers, no `paths:`. Names were checked against the 39 ECC skills, the one
superpowers skill and the built-in public catalog; no duplicates.

| Skill | Purpose | Triggers |
| --- | --- | --- |
| interview-me | Extracts what the user actually wants, one question at a time, before any spec or code exists | `requirements interview`, `grill me` |
| spec-driven-development | Writes requirements as an approved spec before implementation | `write the spec`, `spec first` |
| constraint-driven-development | Records the project's quality bar and thresholds in CONSTRAINTS.md and flags diffs that weaken it | `quality bar`, `quality gate` |
| doubt-driven-development | Fresh-context adversarial review of non-trivial decisions while changes are still cheap | `challenge this decision`, `red team this` |
| observability-and-instrumentation | Adds logging, metrics, and tracing alongside the feature | `add telemetry`, `structured logging` |
| accessibility-engineering | Audits and remediates WCAG 2.2 AA violations | `wcag audit`, `accessibility audit` |
| deprecation-and-migration | Removes old systems and migrates users without breaking them | `deprecation plan`, `sunset this api` |
| debugging-and-error-recovery | Structured triage for test failures, build breaks, and runtime errors: reproduce, localize, reduce, fix root cause, guard with a regression test | `error recovery`, `triage error`, `what broke`, `test failure triage` |
| code-review-and-quality | Multi-axis review (correctness, readability, architecture, security, performance) before merge | `code review quality`, `multi-axis review`, `review before merge` |
| performance-optimization | Measure-first optimization across frontend, backend, queries, and databases | `performance tuning`, `optimize performance`, `n+1 query`, `core web vitals` |

No trigger reuses a word owned by another skill (`quality`, `gate`, `audit`,
`telemetry`, `deprecation` and the rest are unused elsewhere in this repository
and in the built-in catalog), so a match injects only the intended skill.

### Android and VPN skills

Written from a real stability audit rather than adapted from another set. Each
one encodes a failure that cost CI cycles: a test that never triggered the
behaviour it measured, a condition that was silently never applied, and a
"connected" state that carried no data. Trigger words were checked against every
other skill in this repository and the built-in catalog; none repeat a word
already owned.

| Skill | Purpose | Triggers |
| --- | --- | --- |
| android-instrumentation-testing | Probe device capability, respect the SELinux boundary between test process and `adb shell`, install network conditions from the host, and assert the trigger so a broken harness cannot masquerade as a product defect | `uji instrumentasi`, `uji di emulator`, `tes emulator`, `adb root`, `iptables emulator`, `logcat kosong`, `capability false`, `ui automation` |
| android-vpn-compliance | `VpnService.prepare()`/`establish()` lifecycle, `BIND_VPN_SERVICE`, the `specialUse` foreground service type and its Play Console declaration, plus release statements to verify rather than assume | `aplikasi vpn`, `vpn service`, `foreground service vpn`, `specialuse`, `always-on vpn`, `per-app vpn`, `ditolak play store`, `vpn play store` |
| wireguard-tunnel-forensics | Separate a healthy tunnel from a live-but-dead one and from one still recovering, using handshake age, rx/tx deltas, endpoint identity and underlay state | `wireguard`, `tunnel tanpa data`, `vpn tersambung tapi internet mati`, `handshake basi`, `keepalive`, `peer diam`, `jalur data mati` |

Bundled files: `android-instrumentation-testing` ships
`scripts/probe-emulator.sh` (probe that exits non-zero on failure) and three
references; `android-vpn-compliance` ships `references/rujukan-resmi.md` with the
official quotes and an explicit "not verified" section; `wireguard-tunnel-forensics`
ships `references/membaca-state.md`.

`android-vpn-compliance` deliberately records what was *not* verified: the Play
policies for VPN usage declarations and Data safety were not read from their
official pages, so the skill tells the reader to check Play Console instead of
asserting requirements from memory.

### Android delivery skills

Written for this repository on 2026-12-31, after reviewing the public Android
skill collections and finding that none of them covered the delivery path: how an
app gets built, signed, verified, tested on a device, and submitted. The five
skills below split that path so a task loads only the part it needs.

| Skill | Purpose | Triggers |
| --- | --- | --- |
| android-emulator | Boot an AVD headlessly, wait for `sys.boot_completed`, install and exercise the APK, read logcat by PID, emulate network/GSM conditions, and tear the emulator down so the next run does not hit a stale AVD lock | `emulator headless`, `avd manager`, `boot completed`, `adb install`, `emulator tidak boot`, `sys.boot_completed`, `emulator ci`, `avd lifecycle` |
| android-release-pipeline | Version identity, keystore from CI secrets, R8 shrinking and mapping file, AAB versus APK, `apksigner` and `aapt2` verification, GitHub Release and Play upload, plus the release checklist that separates "build succeeded" from "artifact is publishable" | `signed apk`, `release build`, `keystore ci`, `apksigner`, `versioncode`, `minify r8`, `rilis apk`, `tanda tangan apk` |
| android-ci-github | Three-job workflow shape (fast gate, API level matrix, tag-only release), Gradle caching that does not fight `setup-gradle`, KVM enablement, emulator action configuration, and a symptom table for red pipelines | `ci android`, `matrix api level`, `emulator runner`, `gradle cache ci`, `pipeline android merah`, `workflow android` |
| android-play-compliance | Target API level, foreground service types and the `specialUse` justification, Data safety declarations, sensitive permissions, `VpnService` disclosure, AAB artifact requirements, and what to do with a rejection | `play console`, `data safety form`, `foreground service type`, `targetsdk play`, `kebijakan play`, `penolakan play console` |
| compose-navigation | Type-safe routes, `NavHost`, nested graphs, bottom navigation state, deep links, back handling, destination-scoped state, and asserting on route objects in navigation tests | `navhost`, `navcontroller`, `navigation compose`, `deep link compose`, `back stack`, `navigasi jetpack compose` |

No bundled files: all five are a single `SKILL.md`.

`android-play-compliance` follows the same honesty rule as
`android-vpn-compliance`: its "Not verified" section names the claims that must
be re-read from Play Console (the exact target API level this year, the current
`specialUse` justification flow, and SDK-to-Data-safety mappings). Only the
manifest behaviour and the `aapt2`/`apksigner` checks are stated as verified.

Overlap is intentional and narrow: `android-emulator` covers device lifecycle
while `android-instrumentation-testing` covers what a test must prove;
`android-release-pipeline` covers signing and publishing while
`android-ci-github` covers where it runs; `android-play-compliance` covers the
submission surface while `android-vpn-compliance` covers the `VpnService`
lifecycle itself.

### Android build and data skills (imported)

Taken from [rcosteira79/android-skills](https://github.com/rcosteira79/android-skills)
at commit `fa39ae26f224fac45b32280f66ac839ae57b4c64`, MIT licensed. The eleven
below were selected because the catalog had no coverage of the build system, the
data layer, networking, dependency injection, Compose-level testing, Android
debugging, pagination or image loading. The other ten in that set were skipped:
`compose` (its description fires on nearly every Compose sentence and overlaps
`compose-multiplatform-patterns`), `android-dev` (a router skill with an even
broader trigger surface), `kmp-boundaries`, `kmp-ktor`, `kotlin-coroutines`,
`kotlin-flows` (covered by `kotlin-coroutines-flows`), `android-ux`,
`android-source-search`, `rxjava-migration` and `pdf-annotations`.

Bodies are copied byte-for-byte, with two mechanical edits:

1. `triggers:` was added, because the upstream set declares `description` alone and
   this repository requires every skill to declare `paths:` or `triggers:`.
2. `android-skills:<name>` cross-references were retargeted to the local skill
   name, because the upstream plugin namespace does not exist here. Four names
   needed a substitute: `android-dev` → `android-clean-architecture`,
   `kotlin-flows` → `kotlin-coroutines-flows`, `kmp-ktor` → `kotlin-ktor-patterns`,
   `kmp-boundaries` → `compose-multiplatform-patterns`.

If you re-sync from upstream, re-apply both edits; `python3 scripts/validate_skills.py`
catches a missed trigger block but not a missed cross-reference.

| Skill | Purpose | Triggers |
| --- | --- | --- |
| android-gradle-logic | Convention plugins inside a `build-logic/` composite build, version catalogs, and the AGP 9 wiring deltas | `convention plugin`, `version catalog`, `build-logic`, `libs.versions.toml`, `gradle konvensi` |
| gradle-build-performance | Measure-then-change workflow: build scans, configuration cache, kapt to KSP, cache misses, CI build time | `build scan`, `configuration cache`, `kapt to ksp`, `build lambat`, `gradle lambat` |
| android-data-layer | Repository as the error boundary, sealed `DataError`, Result placement, Room in `commonMain` with per-target KSP | `lapisan data`, `room database`, `repository error boundary`, `sealed dataerror` |
| android-retrofit | Suspend service interfaces, OkHttp configuration, converter setup, and where to catch `HttpException` | `retrofit`, `okhttp interceptor`, `mockwebserver`, `http service kotlin` |
| android-testing | RED-GREEN-REFACTOR foundation plus the Android/KMP traps: Compose test dispatching, semantics-first selectors, test clock, screenshot determinism | `compose test`, `robolectric`, `screenshot test`, `test scheduler compose` |
| datastore | Preferences vs Typed vs Room choice, corruption recovery, serializers, KMP file-path factories, SharedPreferences migration | `datastore`, `sharedpreferences migration` |
| koin | Module declarations, `verify()` graph check, ViewModel injection in Compose, Koin versus Hilt boundary | `koin`, `koinmodule`, `startkoin` |
| modularization | Declare at the lowest visibility that compiles: `private` → `internal` → `public`, and why Kotlin's public default leaks module API | `modularisasi`, `module boundary`, `internal visibility`, `public atau internal` |
| android-debugging | Root cause before fix: crashes, ANRs, obfuscated release stack traces with the mapping file, and values that go wrong across several layers | `crash android`, `anr`, `stack trace r8`, `ui state salah` |
| paging | Paging 3 wiring: `PagingSource`, `Pager`, `RemoteMediator` for offline-first lists, `LazyPagingItems` in `LazyColumn`, and `TestPager` assertions | `paging 3`, `infinite scroll`, `lazyitems`, `remote mediator` |
| coil-compose | Coil 3 image loading in Compose and Compose Multiplatform: `AsyncImage` versus `SubcomposeAsyncImage`, request configuration, placeholder/error states, list performance | `coil 3`, `asyncimage`, `image loading compose` |

Bundled files: `constraint-driven-development` ships `scripts/quality-gate.mjs`
and `references/floor-guard.md`; `doubt-driven-development` ships
`references/shared/orchestration-patterns.md`; `observability-and-instrumentation`
ships `references/shared/observability-checklist.md`; `accessibility-engineering`
ships `scripts/audit-a11y.sh` and `references/shared/accessibility-checklist.md`;
`typescript-patterns` ships `references/type-design.md` and
`references/type-level-testing.md`, which its SKILL.md links to;
`kubernetes-patterns` ships six references (autoscaling,
configmaps-and-secrets, deployment-template, kubectl-debugging, networking,
rbac). The other ECC additions in this batch are single `SKILL.md` files.
The other two are a single SKILL.md.

Two of these skills ship scripts. `quality-gate.mjs` only parses a scanner report file
passed as an argument. `audit-a11y.sh` downloads pinned npm packages at run time
(`@axe-core/cli@4.13.0`, `pa11y@9.1.1`) via `npx --yes`, so it needs network
access and Node in the sandbox.

### Document and MCP skills (imported)

Taken from [anthropics/skills](https://github.com/anthropics/skills) at commit
`719bc4d770751e89b8937629f83a2f87bcdef070`, Apache 2.0; each skill keeps its
upstream `LICENSE.txt`. These four document skills are the ones Anthropic runs in
production for Claude's file handling, and nothing in the catalog covered Office
files or PDF manipulation. `mcp-builder` complements `mcp-server-patterns`: the
local skill carries the server design rules, this one carries the build and
evaluation workflow.

| Skill | Purpose | Triggers |
| --- | --- | --- |
| docx | Create, read, edit and diff Word documents and templates, including tracked changes and comments | `word document`, `create a docx`, `word template` |
| pdf | Read, extract, split, merge, watermark, fill forms, encrypt and OCR PDFs | `pdf file`, `merge pdf`, `extract pdf text` |
| pptx | Create and edit slide decks and templates, read or extract text from them | `slide deck`, `powerpoint deck`, `create slides` |
| xlsx | Open, fix, restructure and create spreadsheets, compute formulas, convert tabular formats | `spreadsheet`, `excel file`, `xlsx file` |
| mcp-builder | Build MCP servers with FastMCP or the TypeScript SDK, design tools, run the included evaluator | `build an mcp server`, `mcp server generator`, `mcp tool design` |

Bodies are copied byte-for-byte; the only edit is the added `triggers:` block.
`docx`, `pptx` and `xlsx` each ship the same 39 ISO/IEC 29500 `.xsd` schemas plus
OOXML helper scripts, about 1.1 MB each. That duplication is upstream's, and it is
kept so the next sync stays a plain copy. The scripts expect the usual Python
packages at run time (`python-docx`, `openpyxl`, `python-pptx`, `pypdf`, `pdfplumber`),
which each SKILL.md tells the agent to install when needed.

Sixteen other skills in that repository were deliberately left out. Three are
already built into this account (`frontend-design`, `skill-creator`,
`theme-factory`). Five are creative or brand work with no use here
(`canvas-design` at 5.4 MB of poster art, `algorithmic-art`, `brand-guidelines`,
`internal-comms`, `slack-gif-creator`). `web-artifacts-builder` overlaps the
built-in `canvas-extension-api`, `webapp-testing` overlaps `e2e-testing`,
`claude-api` is a 3 MB reference that only pays off when working with the Anthropic
API directly, `academy-guide` recommends Claude Academy courses, and
`discernment-nudge` restates the verification habits already in
`verification-before-completion`. `doc-coauthoring` ships no `LICENSE.txt` and
declares no licence, so it cannot be redistributed here.

### Debugging, domain-modeling, and research skills (imported)

Taken from [mattpocock/skills](https://github.com/mattpocock/skills) at commit
`558baad362af1352fb24c7998d758ba15ed8d581`, MIT licensed. `diagnosing-bugs`
complements
`systematic-debugging`: where that skill mandates a four-phase root-cause
investigation, this one builds a tight pass/fail feedback loop first and
refuses to hypothesise without one, then minimises, ranks 3–5 falsifiable
hypotheses, instruments one variable at a time, and fixes at a correct seam
with a regression test.

| Skill | Purpose | Triggers |
| --- | --- | --- |
| diagnosing-bugs | Feedback-loop-first diagnosis for hard bugs and performance regressions: build a red-capable loop, minimise, hypothesise, instrument, fix, clean up | `diagnose`, `diagnosing bugs`, `debug this`, `root cause`, `feedback loop` |
| improve-codebase-architecture | Scan a codebase for deepening opportunities, present them as a visual HTML report, then work through the chosen one | `improve architecture`, `deepen codebase`, `architecture scan` |
| domain-modeling | Build and sharpen the project's domain model: challenge terms, invent edge cases, keep GLOSSARY.md and ADRs current | `domain model`, `glossary terms`, `sharpen terminology`, `ubiquitous language` |
| research | Investigate a question against high-trust primary sources and capture findings as a Markdown file in the repo | `research this`, `deep research`, `investigate question`, `primary sources` |
| tdd | Test-driven development as red-green loop discipline: tests at pre-agreed seams, anti-patterns (implementation-coupled, tautological, mock drift, horizontal slicing), vertical slices | `test-first development`, `integration tests first`, `tests worth keeping`, `mocking strategy` |
| code-review | Two-axis review of changes since a fixed point: Standards (repo standards + Fowler smell baseline) and Spec (match to originating issue/spec), run as parallel sub-agents | `review since`, `two-axis review`, `standards and spec review`, `review this branch` |

Body copied byte-for-byte; the only edit is the added `triggers:` block.
Bundled files: `diagnosing-bugs` ships `scripts/hitl-loop.template.sh` (the
human-in-the-loop reproduction template the body references) and
`agents/openai.yaml`; `improve-codebase-architecture` ships `HTML-REPORT.md`
and `agents/openai.yaml`; `domain-modeling` ships `ADR-FORMAT.md`,
`GLOSSARY-FORMAT.md`, and `agents/openai.yaml`; `research` ships
`agents/openai.yaml`; `tdd` ships `tests.md`, `mocking.md`, and
`agents/openai.yaml`; `code-review` ships `agents/openai.yaml`. `improve-codebase-architecture` keeps its upstream
`disable-model-invocation: true`, so it loads by trigger or by name, not by
model discretion.
Trigger words were checked against every other skill in this repository; none
repeat a word already owned (`diagnose`, `bugs`, `debug`, `cause` and `loop`
appear in no other skill's triggers), so a match injects only this skill.

### Debugging reference skills (imported)

Taken from [wshobson/agents](https://github.com/wshobson/agents) at commit
`6bd882757248cbe78282d8625b61fec169bf3045`, MIT licensed. `debugging-strategies`
covers scientific-method debugging, profiling tools, crash dumps and memory
leaks; `parallel-debugging` applies Analysis of Competing Hypotheses with
parallel investigation and root-cause arbitration.

| Skill | Purpose | Triggers |
| --- | --- | --- |
| debugging-strategies | Systematic debugging techniques, profiling tools, crash-dump and memory-leak investigation across any stack | `debugging strategies`, `profiling tools`, `crash dumps`, `memory leaks` |
| parallel-debugging | Debug complex issues with competing hypotheses, parallel investigation, evidence collection and root-cause arbitration (ACH) | `parallel debugging`, `competing hypotheses`, `hypothesis testing`, `root cause arbitration` |

Bodies are copied byte-for-byte; the only edit is the added `triggers:` block.
Bundled files: `debugging-strategies` ships `references/tools-and-techniques.md`;
`parallel-debugging` ships `references/hypothesis-testing.md`. The two skills
live under different plugin roots upstream, so `scripts/upstreams.json` records
them as two entries against the same repository and commit.

### Superpowers skills (imported)

The remaining fourteen skills from
[obra/superpowers](https://github.com/obra/superpowers) at commit
`522986dabe61efd8bee711a6ffe30df679cf6195`, MIT licensed, joining
`systematic-debugging` which was already here. They were previously enabled
through the OpenHands Cloud Marketplace; they now live only in this
repository so the set is version-controlled, validated, and cannot conflict
with a marketplace copy. The marketplace registrations should be removed.

The set is internally cross-referenced (`executing-plans` routes to
`writing-plans`, `subagent-driven-development`, `using-git-worktrees`,
`test-driven-development`, `systematic-debugging` and
`verification-before-completion`; `brainstorming` hands off to
`writing-plans`; `writing-skills` routes to `test-driven-development`), which
is why all fifteen are imported together rather than cherry-picked.

| Skill | Purpose | Triggers |
| --- | --- | --- |
| using-superpowers | Entry point: find and invoke the right skill before responding | `using superpowers`, `which skill applies`, `find the right skill` |
| brainstorming | Design before building: questions, options, and an approved design | `brainstorming`, `ideate`, `clarify requirements` |
| writing-plans | Turn an approved spec into a step-by-step implementation plan | `write a plan`, `implementation plan`, `plan this feature` |
| executing-plans | Execute a plan inline, task by task, with checkpoints | `execute this plan`, `run the plan`, `implementing the plan` |
| subagent-driven-development | Execute a plan by dispatching one subagent per task with review gates | `subagent driven`, `delegate to subagents`, `parallel subagents` |
| dispatching-parallel-agents | Fan independent tasks out to parallel agents | `parallel agents`, `independent tasks`, `dispatch agents` |
| test-driven-development | Red-green-refactor: failing test first, then the minimal fix | `test driven`, `red green refactor` |
| verification-before-completion | Evidence before claims: run the checks before saying work is done | `verify before claiming`, `evidence before claims`, `check before done` |
| finishing-a-development-branch | Decide how completed work integrates: merge, PR, or discard | `finish this branch`, `merge this branch`, `branch is done` |
| using-git-worktrees | Isolated workspace per feature via native worktrees or git fallback | `git worktree`, `isolated workspace`, `worktree setup` |
| requesting-code-review | Ask for review at the right moment, with the right context | `request a review`, `review my changes`, `review this pr` |
| receiving-code-review | Handle feedback with verification, not blind agreement | `review feedback`, `incorporate review`, `address review comments` |
| writing-skills | Author and test new skills before deployment | `write a skill`, `create a new skill`, `author a skill` |
| diagnosing-superpowers | Diagnose a failed superpowers session from its transcripts | `diagnosing superpowers`, `superpowers session failed`, `skill did not fire` |

Bodies are copied byte-for-byte; the only edit is the added `triggers:` block
and `metadata.origin` line, matching the existing `systematic-debugging`.
`tdd cycle` was deliberately not used as a trigger for
`test-driven-development`: it contains the single word `tdd`, which
`tdd-workflow` already owns. Bundled files ride along unchanged:
`brainstorming` ships its visual-companion server and templates,
`diagnosing-superpowers` its prompts/references/templates,
`subagent-driven-development` its reviewer prompts and scripts,
`executing-plans` its task scripts, and `writing-skills` its references and
graph renderer.

## Trigger policy

Every skill in this repository currently declares either `paths:` (one skill per
file extension, fires on file touch) or `triggers:` (keyword list, matching the
built-in OpenHands convention). The two are mutually exclusive per file; `paths:`
wins if both are present. Two rules keep the catalog from flooding a single message:

- Do not reuse keywords already owned by a built-in skill (`docker`, `kubernetes`,
  `security`, `github`, ...). Duplicated topics were dropped for this reason.
- Do not embed a built-in keyword inside a phrase either: matching is whole-word,
  so `security review` also fires the built-in `security` skill. Use phrases that
  avoid the built-in word (`threat model`, `secrets audit`).
- Prefer specific phrases over generic words (`jetpack compose`, not `compose`;
  `db migration`, not `migration`).
- Keep one path-triggered skill per extension. Two skills matching the same glob
  inject both bodies on the first touch.

A keyword match injects the full `SKILL.md` once per conversation, so a generic
keyword costs thousands of tokens the first time it appears.

## How skills load here

Three paths, each with a different UI label in Agent Canvas. Observed on
OpenHands Cloud, 2026-12-22.

| Path | UI label | Declared by | Deterministic |
| --- | --- | --- | --- |
| Keyword match | `Triggered Skill Knowledge` | `triggers:` phrase in the message | yes, content is injected |
| Model invocation | `Invoked Skill Knowledge` | `name` + `description` in the catalog | no, the model decides |
| Path rule | content appended to the tool result | `paths:` globs | yes, on first file touch; never model-invocable |

Typing `/skill-name` in the composer is not itself a trigger. The agent sees the
name, matches it against the catalog, and invokes the skill through the model. In
a live conversation, `/interview-me` loaded the skill and was labelled
`Invoked Skill Knowledge`, not `Triggered Skill Knowledge`. So a skill without
any trigger is still reachable by name, but loading depends on the model judging
the description relevant.

Slash triggers (`triggers: [/name]`) do give deterministic injection; the built-in
`code-review` skill uses `/codereview` and `/codereview-roasted` that way. That
mechanism is deprecated in favour of plugin commands, and this repository does not
use it. Everything here triggers on plain phrases instead.

Consequences worth remembering:

- A skill with neither `paths:` nor `triggers:` costs nothing until it is invoked,
  but may never be invoked. This repository uses no such skill today.
- A skill with triggers may inject thousands of tokens on an ordinary sentence
  that happens to contain the phrase.
- A new conversation is required to pick up any edit made here. Skills load at
  conversation start; there is no live reload.

## Validating a change

`scripts/validate_skills.py` checks everything that can be checked without a
conversation, and CI runs it on every pull request and on every push to `main`
(`.github/workflows/validate-skills.yml`):

```bash
python3 -m pip install pyyaml
python3 scripts/validate_skills.py
```

It fails on any of:

1. missing frontmatter, or YAML that does not parse;
2. `name` that differs from the directory name, or a missing `description`;
3. a skill that declares neither `triggers:` nor `paths:`, or declares both;
4. a trigger phrase declared by two skills;
5. a trigger phrase that contains another skill's single-word trigger;
6. a path glob declared by two skills;
7. a skill that is not mentioned in this README;
8. `scripts/upstreams.json` disagreeing with the tree: a skill listed twice, a
   listed skill that does not exist, a skill listed nowhere, or a recorded
   commit that this README does not quote.

`quick_validate.py` from the public `skill-creator` skill rejects `triggers` as an
unknown key, because it enforces the Anthropic AgentSkills allowlist
(`allowed-tools`, `description`, `license`, `metadata`, `name`) and does not know
the OpenHands extensions. Do not treat that error as a defect; the script above is
the authority here.

Two things the script cannot check, so do them by hand before opening a PR:

1. No other skill in the built-in catalog uses the same name. The script only sees
   this repository.
2. A new conversation loads the skill: type one trigger phrase and confirm
   `Triggered Skill Knowledge`. A conversation started in the sandbox of an
   existing one costs no daily quota; the catalog is snapshotted when the
   conversation starts, so an old conversation will not show the change.

## Layout

```
skills/<skill-name>/SKILL.md
```

Each skill keeps the upstream AgentSkills layout (`name` + `description`
frontmatter) plus any `references/`, `scripts/`, or `assets/` it ships with.

## Syncing with upstream

```bash
git clone --depth 1 https://github.com/affaan-m/ECC.git /tmp/ecc
for s in $(ls skills); do cp -r "/tmp/ecc/skills/$s" "skills/$s"; done
```

The Android build and data skills come from a second source:

```bash
git clone --depth 1 https://github.com/rcosteira79/android-skills.git /tmp/andskills
for s in android-gradle-logic gradle-build-performance android-data-layer android-retrofit \
         android-testing datastore koin modularization android-debugging paging coil-compose; do
  cp -r "/tmp/andskills/plugins/android-skills/skills/$s" "skills/$s"
done
```

That copy drops the `triggers:` blocks, because upstream declares `description`
alone, and it brings back the `android-skills:<name>` cross-references. Re-add the
trigger blocks from the table above and retarget the cross-references to local
names, or the skills become model-invocable only and their "Related" lines point
at names that do not exist here.

Then review the diff before committing: upstream changes may add instructions
that run scripts or read secrets.

### Drift status

Checked 2026-12-31 by comparing every local body against upstream at the recorded
commit and at upstream `HEAD`, then synced. Every skill that came from an upstream
now matches the commit recorded above:

| Set | Recorded commit | Synced on |
| --- | --- | --- |
| `affaan-m/ECC` | `e6e43109fa6c1226ccdfa479bb968d3fa311b21e` | 2026-12-31 |
| `addyosmani/agent-skills` | `abeb209c43eb9fff62ab078d48c16d8d11d6257c` | 2026-12-31 |
| `rcosteira79/android-skills` | `fa39ae26f224fac45b32280f66ac839ae57b4c64` | 2026-12-31 |
| `obra/superpowers` | `522986dabe61efd8bee711a6ffe30df679cf6195` | 2026-12-31 |
| `anthropics/skills` | `719bc4d770751e89b8937629f83a2f87bcdef070` | 2026-12-31 |
| `mattpocock/skills` | `558baad362af1352fb24c7998d758ba15ed8d581` | 2027-01-01 |
| `wshobson/agents` | `6bd882757248cbe78282d8625b61fec169bf3045` | 2027-01-01 |

What that sync changed, for anyone reviewing it later:

- ECC: `security-review` (secret-rotation guidance, verification steps),
  `verification-loop` (numbered phases, a "when to activate" gate and a
  `file:line`-only secret scan), `e2e-testing` (test-target verification,
  run-scoped artifacts), `typescript-patterns` (type-design and type-level-testing
  material moved into two `references/` files this repository ships) and
  `tdd-workflow` (a branch check before the first checkpoint commit).
- addyosmani: `spec-driven-development` (flow diagram), `constraint-driven-development`
  (the `osv-scanner` gate now fails on any known vulnerability, plus a new
  "test got easier" signal) and `deprecation-and-migration` (expand/contract
  clarification), with `references/floor-guard.md` following upstream.

Re-run the comparison the same way before the next sync: resolve each skill to
`skills/<name>/SKILL.md` at the recorded commit, strip frontmatter, and compare
bodies. ECC keeps copies of the same skill under `.agents/`, `.kiro/`,
`docs/<lang>/` and `pi/core/`, so a tree-wide name match is not enough.

### Automatic drift check

The comparison above is automated. `scripts/upstreams.json` is the machine-readable
record: for each upstream it holds the URL, the recorded commit, the path that
contains its skills, the skills it owns, and the documented mechanical edits
(`crossref_map` for the rcosteira79 set, `body_edits` for the one changed line in
`systematic-debugging`). Every skill in this repository must appear exactly once,
either under an upstream or in `written_here`; `validate_skills.py` enforces that.

`scripts/check_upstream_drift.py` clones each upstream, then answers two questions
per skill: does the local body still match the recorded commit, and has upstream
`HEAD` moved past it?

```bash
python3 scripts/check_upstream_drift.py                      # summary, exit 0 even with drift
python3 scripts/check_upstream_drift.py --fail-on-drift       # exit 1 when anything moved
python3 scripts/check_upstream_drift.py --json-out drift.json --markdown-out drift.md
```

`.github/workflows/drift-check.yml` runs it every Monday at 06:00 UTC and on manual
dispatch. When something moved it opens an issue labelled `upstream-drift`, or
updates the one already open; when everything is level again it closes that issue.
The job summary carries the same table. The workflow needs Issues enabled on this
repository; if an issue cannot be opened the run fails with an explicit message
instead of passing silently, and the table stays in the summary.

Adding a skill from a new upstream means adding an entry to `upstreams.json`,
moving that skill out of `written_here`, and quoting the new commit in this README.
The validator fails until all three are done.

## License

The ECC skill content is MIT licensed, Copyright (c) 2026 Affaan Mustafa.
The workflow skills are MIT licensed, Copyright (c) 2025 Addy Osmani
([source](https://github.com/addyosmani/agent-skills)).
The fifteen superpowers skills are MIT licensed, Copyright (c) 2025 Jesse
Vincent ([source](https://github.com/obra/superpowers)).
The document and MCP skills are Apache 2.0, Copyright Anthropic
([source](https://github.com/anthropics/skills)); each keeps its upstream
`LICENSE.txt`, and bundled third-party components are listed in that repository's
[THIRD_PARTY_NOTICES.md](https://github.com/anthropics/skills/blob/main/THIRD_PARTY_NOTICES.md).
The Android build and data skills are MIT licensed, Copyright (c) Ricardo
Costeira ([source](https://github.com/rcosteira79/android-skills)).
`diagnosing-bugs` is MIT licensed, Copyright (c) 2026 Matt Pocock
([source](https://github.com/mattpocock/skills)).
The debugging reference skills are MIT licensed, Copyright (c) 2024 Seth Hobson
([source](https://github.com/wshobson/agents)).
The Android and VPN skills and the Android delivery skills were written for this
repository and are MIT licensed, Copyright (c) 2026 rollinkxx.
See [LICENSE](LICENSE). For the imported sets this repository copies skill bodies
unchanged; the only edits are the `triggers:` block and the retargeted
`android-skills:<name>` cross-references in the rcosteira79 set.
