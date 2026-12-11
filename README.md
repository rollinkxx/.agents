# .agents

User-level OpenHands skills (curated).

OpenHands loads skills from this repository for **all repositories belonging to
the user** (see docs: Organization and User Skills). Only the skills committed
here are loaded, so the catalog stays small.

## Contents

30 curated, coding-focused skills taken from
[affaan-m/ECC](https://github.com/affaan-m/ECC) at commit
`4adeee6732a12d1540f49a4d50a38ce8c97f9a53`.

| Group | Skills |
| --- | --- |
| Android / Kotlin | kotlin-patterns, kotlin-coroutines-flows, kotlin-ktor-patterns, kotlin-testing, android-clean-architecture, compose-multiplatform-patterns |
| Python & frontend | python-patterns, python-testing, fastapi-patterns, typescript-patterns, react-patterns, react-native-patterns |
| API / data / infra | api-design, postgres-patterns, redis-patterns, database-migrations, error-handling |
| Quality & verification | coding-standards, tdd-workflow, e2e-testing, verification-loop, production-audit, codebase-onboarding |
| Architecture | hexagonal-architecture, architecture-decision-records, contract-first |
| Security | security-review, agent-security-hardening |
| Agents / LLM | agent-architecture-audit, mcp-server-patterns |

## Trigger policy

Every skill declares `triggers:` (keyword list), matching the built-in OpenHands
convention. Two rules keep the catalog from flooding a single message:

- Do not reuse keywords already owned by a built-in skill (`docker`, `kubernetes`,
  `security`, `github`, ...). Duplicated topics were dropped for this reason.
- Do not embed a built-in keyword inside a phrase either: matching is whole-word,
  so `security review` also fires the built-in `security` skill. Use phrases that
  avoid the built-in word (`threat model`, `secrets audit`).
- Prefer specific phrases over generic words (`jetpack compose`, not `compose`;
  `db migration`, not `migration`).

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

The skill content is MIT licensed, Copyright (c) 2026 Affaan Mustafa.
See [LICENSE](LICENSE). This repository only selects a subset; it does not
modify the skill text.
