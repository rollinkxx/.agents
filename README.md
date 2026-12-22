# .agents

User-level OpenHands skills (curated).

OpenHands loads skills from this repository for **all repositories belonging to
the user** (see docs: Organization and User Skills). Only the skills committed
here are loaded, so the catalog stays small.

## Contents

40 curated, coding-focused skills taken from
[affaan-m/ECC](https://github.com/affaan-m/ECC) at commit
`4adeee6732a12d1540f49a4d50a38ce8c97f9a53`.

7 workflow skills taken from
[addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) at commit
`6d9652ef3c1d10676d2bd61284e66c86cd3c6b41` (see Workflow skills below).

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
| Python & frontend | python-testing, fastapi-patterns, react-patterns, react-native-patterns |
| API / data / infra | api-design, postgres-patterns, redis-patterns, error-handling |
| Quality & verification | coding-standards, tdd-workflow, e2e-testing, verification-loop, production-audit, codebase-onboarding |
| Architecture | hexagonal-architecture |
| Security | security-review, agent-security-hardening |
| Debugging | systematic-debugging |
| Agents / LLM | agent-architecture-audit, mcp-server-patterns |

### Workflow skills

These fill gaps the sets above do not cover: requirements elicitation,
written specs, a recorded quality bar, adversarial doubt, production
observability, accessibility, and deprecation. They follow the same trigger
convention as the rest of this repository: plain phrase triggers, no slash
triggers, no `paths:`. Names were checked against the 40 skills above and
against the built-in public catalog; no duplicates.

| Skill | Purpose | Triggers |
| --- | --- | --- |
| interview-me | Extracts what the user actually wants, one question at a time, before any spec or code exists | `requirements interview`, `grill me` |
| spec-driven-development | Writes requirements as an approved spec before implementation | `write the spec`, `spec first` |
| constraint-driven-development | Records the project's quality bar and thresholds in CONSTRAINTS.md and flags diffs that weaken it | `quality bar`, `quality gate` |
| doubt-driven-development | Fresh-context adversarial review of non-trivial decisions while changes are still cheap | `challenge this decision`, `red team this` |
| observability-and-instrumentation | Adds logging, metrics, and tracing alongside the feature | `add telemetry`, `structured logging` |
| accessibility-engineering | Audits and remediates WCAG 2.2 AA violations | `wcag audit`, `accessibility audit` |
| deprecation-and-migration | Removes old systems and migrates users without breaking them | `deprecation plan`, `sunset this api` |

No trigger reuses a word owned by another skill (`quality`, `gate`, `audit`,
`telemetry`, `deprecation` and the rest are unused elsewhere in this repository
and in the built-in catalog), so a match injects only the intended skill.

Bundled files: `constraint-driven-development` ships `scripts/quality-gate.mjs`
and `references/floor-guard.md`; `doubt-driven-development` ships
`references/shared/orchestration-patterns.md`; `observability-and-instrumentation`
ships `references/shared/observability-checklist.md`; `accessibility-engineering`
ships `scripts/audit-a11y.sh` and `references/shared/accessibility-checklist.md`.
The other three are a single SKILL.md.

Two of these skills ship scripts. `quality-gate.mjs` only parses a scanner report file
passed as an argument. `audit-a11y.sh` downloads pinned npm packages at run time
(`@axe-core/cli@4.13.0`, `pa11y@9.1.1`) via `npx --yes`, so it needs network
access and Node in the sandbox.

## Trigger policy

Every skill declares either `paths:` (one skill per file extension, fires on file
touch) or `triggers:` (keyword list, matching the built-in OpenHands convention).
The two are mutually exclusive per file; `paths:` wins if both are present. Two rules keep the catalog from flooding a single message:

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

Then review the diff before committing: upstream changes may add instructions
that run scripts or read secrets.

## License

The ECC skill content is MIT licensed, Copyright (c) 2026 Affaan Mustafa.
The workflow skills are MIT licensed, Copyright (c) 2025 Addy Osmani
([source](https://github.com/addyosmani/agent-skills)).
See [LICENSE](LICENSE). This repository only selects skills; it does not
modify the skill text.
