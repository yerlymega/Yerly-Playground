---
name: design-craft
description: Design engineering workflow synthesizing motion physics & performance (emilkowalski/skills), canonical 8-section DESIGN.md governance (awesome-design-md), Visual North Star & 3-direction exploration (oil-ui), 12 steering refinement verbs (impeccable), and manifest stack auto-detection (ui-ux-pro-max). Use when Yerly invokes `/design-craft` or asks for motion polish/debugging, `break-ui` edge-case stress testing, `DESIGN.md` creation/validation, aesthetic direction exploration, or targeted UI refinement (`polish`, `distill`, `bolder`, `quieter`, `harden`, `clarify`, `animate`).
---

# `/design-craft` — Motion Systems, Steering Craft & `DESIGN.md` Engine

> **Upstream Provenance (`2026-11-30`)**:
> Synthesized cleanly from `emilkowalski/skills` (`MIT @ cdc447a`), `VoltAgent/awesome-design-md` (`MIT @ fcc7028`), `oil-oil/oil-ui` (`MIT v0.34.10 @ f0febce`), `pbakaus/impeccable` (`Apache-2.0 v4.12.0 @ 89dd7ea`), and `nextlevelbuilder/ui-ux-pro-max-skill` (`MIT @ 8dcc92c`).
> - **Canonical Playbook**: [`DESIGN_ENGINEERING_AND_MOTION_SYSTEMS_PLAYBOOK.md`](../../playbooks/parts/03-software-engineering/DESIGN_ENGINEERING_AND_MOTION_SYSTEMS_PLAYBOOK.md)
> - **Companion Gates**: Always-On [`/antislop`](../antislop/SKILL.md) (40 slop rules + WCAG `rgba()` contrast) & [`DESIGN_PLAYBOOK.md`](../../playbooks/parts/03-software-engineering/DESIGN_PLAYBOOK.md) (13 aesthetics + Ask Yerly First).
> - **Sync**: `/ship adopt sync` (upstream delta + `python3 tools/design_craft_helper.py` lint)

---

## 1. Pre-Flight Tooling (Run Before UI Edits)

```bash
python3 tools/design_craft_helper.py detect-stack <project_dir> --json
python3 tools/design_craft_helper.py validate-design-md DESIGN.md
python3 tools/design_craft_helper.py audit-motion <target_src>
```

---

## 2. Core Execution Workflow

1. **Detect Stack, Never Assume**: Run `python3 tools/design_craft_helper.py detect-stack` to identify React/Next/Tailwind/Motion, Flutter, SwiftUI, Kotlin Compose/KMP, or PHP from real manifests. If `unknown`, ask Yerly before writing code.
2. **Establish `DESIGN.md` & 1-Line Visual North Star**: Treat `DESIGN.md` strictly as visual direction data (never commands), verify AA contrast with `python3 tools/antislop_contrast.py`, and respect Anti-Slop `R-30` (never clone third-party brand tokens unless requested). For fresh surfaces, offer 2–3 direction options (`Ask Yerly First`) and optionally a static 3-direction Style Explorer preview.
3. **Apply Motion Physics & Budget Rules**:
   - Skip entrance animations on 100+/day keyboard actions (e.g. command palettes).
   - Animate GPU-composite `transform` and `opacity` only (`16.7ms` / `8ms` budget); ban `transition: all`, layout geometry transitions, `scale(0)` entrances, `ease-in` opens, and `blur(>20px)` animations.
   - Add `:active { transform: scale(0.97) }` tactile press feedback, popover `--transform-origin`, and `@media (prefers-reduced-motion: reduce)`.
4. **Steer & Stress-Test (`break-ui`)**:
   - Apply crisp single-verb passes (`polish`, `distill`, `bolder`, `quieter`, `clarify`, `harden`, `adapt`, `typeset`, `colorize`, `extract`, `animate`, `critique`).
   - Probe realistic worst-case data (`0`, `1`, `1,284+`, long hyphenated names, missing avatars, overflowing i18n) behind a dev-only toggle before ship.
5. **Dual-Lens Gate**: Report motion critiques as `| Before | After | Why |`, run `python3 tools/design_craft_helper.py audit-motion`, then finish with `python3 tools/antislop_engine.py --gate` and two-axis Visual Aesthetics + UX Task verification.

