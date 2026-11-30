---
name: ship
description: >-
  Structured Delivery, Deep Codebase Analysis (Read-Before-Plan), 19-Point Code Quality Gate, SemVer Classification, Polyglot Migration Bridge, GitHub-to-Native Skill Adoption/Sync, Advisory Second Opinion & Phase/Implementation/Task-List Orchestrator.
  Use when Yerly invokes `/ship` or asks to analyze, plan, implement, migrate, adopt, sync upstream skills, advise/recommend architecture options, review, or ship features/refactors with explicit Stage 0 Codebase Analysis, Phase Roadmap, Implementation Plan, Task List, 19-Point Clean Code audit, and Semantic Versioning.
---

# /ship — Deep Analysis, Code Quality, Phase Planning, Migration, Native Adoption & SemVer Gate

> **Canonical Rule**: `~/.gemini/config/rules/03_code_quality_semver_delivery_gate.md`
> **Playbook SSOTs**: [`playbooks/clean-code-engineering.md`](../../playbooks/clean-code-engineering.md) & [`playbooks/semver-release-engineering.md`](../../playbooks/semver-release-engineering.md)
> **Migration SSOT**: [`/vibe-migrate`](../vibe-migrate/SKILL.md)
> **Modes**: `ANALYZE` (read-only codebase recon) | `PLAN` (analyze + design before coding) | `BUILD` (full phased implementation) | `MIGRATE` (1-command polyglot port via `/vibe-migrate`) | `ADOPT` (GitHub-to-Native skill adoption & upstream delta sync) | `ADVISE` (read-only architectural/refactoring second opinion) | `AUDIT` (19-point review + SemVer check on existing diff/files)

---

## 1. Execution Flow (5 Deterministic Stages)

Whenever `/ship` is invoked (or triggered via `analyze` / `phase` / `implementation` / `task list` / `semver` / `migrate` / `adopt`), run this deterministic 5-stage pipeline:

### Stage 0 — Deep Codebase Analysis (`Read-Before-Plan`)
Inspect target modules before planning or writing code (scoped to relevant files, never blind full-repo scans on small fixes):
- **Target & Callers**: Read target files, callers/consumers, and relevant configs/constants.
- **Style & Reusable Assets**: Map existing folder conventions, linter/type rules, and reusable components/helpers.
- **Data Flow & Blast Radius**: Trace `input -> process -> output`, API/schema contracts, and affected modules for accurate compatibility and SemVer evaluation.
- **Risks & Tests**: Identify edge cases, validation/security boundaries, and existing test coverage.

### Stage 1 — Phase Roadmap (Anti-Vague Phasing)
Define explicitly before writing multi-file code:
- **Total Phases**: Exact integer (`Total: N Phases`).
- **Scope per Phase**: Exact modules/deliverables touched in each phase.
- **Finish Line**: Concrete completion criteria and verification gate.

### Stage 2 — Implementation Plan & Compatibility Design
Document concisely:
- **Target Files & Boundaries**: Files to create/modify and explicit out-of-scope boundary.
- **Contracts & Backward Compatibility**: Public API/schema preservation or explicit migration + rollback path if breaking.
- **Cross-Platform & Dependencies**: Zero OS-locked paths/scripts; justify any new dependency (default: none).
- **SemVer Classification**: `PATCH` | `MINOR` | `MAJOR` | `No version bump` + `CHANGELOG.md` entry draft if releasing.

### Stage 3 — Actionable Task List & Surgical Execution
Present an ordered atomic checklist (`[ ]` / `[x]`) per phase, then execute surgically:
- Keep every module focused (`<300` lines), DRY, SRP, typed, validated, secret-free, and consistent with existing codebase style.
- Comments explain *why*, never *what*; zero hardcoded magic values; clean up own unused imports/dead code without deleting unrelated legacy code unasked.

### Stage 4 — 19-Point Code Quality Self-Audit & Empirical Sign-Off
Run real verification commands (`build`, `typecheck`, `lint`, `test`) and close with a compact sign-off table:

```markdown
### Delivery Sign-Off (`/ship`)
- **Verification**: `<exact command(s)>` -> `PASS (exit code 0)`
- **19-Point Quality Gate**: `PASS` (Structure/Modularity, Clarity/Hygiene, Safety/Type/Testability, Perf/Backward-Compat)
- **SemVer Impact**: `PATCH` | `MINOR` | `MAJOR` | `None` — `<1-line reason>`
- **Recommendations (Advisory, 0–3)**: `None` or 1–3 evidence-backed items (`[High|Med] <finding> -> <action + trade-off>`); strictly read-only until Yerly approves
- **Notes / Pre-Existing Debt**: `<None or concise non-blocking observations>`
```

---

## 2. Mode Adaptation
- `/ship analyze <file/folder>` -> Read-only **Stage 0 Deep Codebase Analysis** (structure, data flow, reusable assets, blast radius, risks & tech debt; zero file edits).
- `/ship plan <ide>` -> Output **Stage 0 Analysis + Phase Roadmap + Implementation Plan + Task List + SemVer Impact** only (zero file edits until approved).
- `/ship <fitur/refactor baru>` -> Full flow: **Stage 0 Deep Analysis -> Phase Roadmap -> Implementation Plan -> Task List -> Implement -> 19-Point Audit + SemVer Sign-Off**.
- `/ship migrate plan <target> <A -> B>` -> Read-only **Stage 0 Deep Analysis + Runtime Semantics Trap Check + Library Equivalence (`/vibe-migrate`) + Phase Roadmap + Implementation Plan + Task List + SemVer** (zero file edits until approved).
- `/ship migrate <target> <A -> B>` -> 1-command full migration pipeline (**Stage 0 -> Phased Strangler-Fig Plan -> Non-Destructive Idiomatic Build via `/vibe-migrate` -> Golden Parity & 19-Point Audit + SemVer Sign-Off**).
- `/ship adopt plan <github-url1|path> [url2 ...]` -> Read-only **Pre-Flight `python3 tools/adopt_security_scanner.py` + Detailed Analysis & Native Adoption Plan** (malware/Unicode/postinstall/prompt-injection audit, license check, deep flaw/edge-case analysis, Check-First & cross-repo overlap triage, Phase/Implementation/Task List, SemVer; zero file edits).
- `/ship adopt <github-url1|path> [url2 ...]` -> Full GitHub-to-Native pipeline (`python3 tools/adopt_security_scanner.py` security gate -> multi-repo overlap & Check-First triage -> native modular rewrite/upgrade + tests + Upstream Provenance Stamp -> 19-Point Gate + 5-suite verification + SemVer).
- `/ship adopt sync all | <native-skill|github-url>` -> **Batch / Selective Upstream Delta Sync** (scan upstream delta with `python3 tools/adopt_security_scanner.py` -> inspect `ACTIONABLE` deltas `baseline..latest` -> triage `ADOPT | ADAPT | SKIP | REJECT` -> preserve protected native customizations -> update baseline + tests + SemVer).
- `/ship advise <target|ide>` -> Read-only **Second Opinion & Engineering Recommendations** (scoped Stage 0 check -> ranked architecture/refactor/stack/hardening options with `(Recommended)` + trade-offs; zero file edits).
- `/ship review <file/PR/diff>` -> Read-only **19-Point Code Quality Audit + Security/Compatibility Check + SemVer Impact** on target code.

> **Advisory Guardrail (`0–3` Cap, Strictly Read-Only)**: All `/ship` modes surface `0–3` concrete, evidence-only suggestions (`None` when optimal; `analyze`/`plan` compare options; `build`/`migrate`/`adopt` list next steps in Sign-Off; `review` splits `Must-Fix` vs `Optional`) and never auto-edit out-of-scope code.
