---
name: raea
description: Create local GPU-rendered videos, motion graphics, 3D scenes, and interactive playables/games using React and TypeScript with RAEA (Rust + Bevy) or Dual-Mode Node/FFmpeg fallback checks. Use when Yerly invokes `/raea` or asks to build/render local video compositions, motion graphics, Bevy/R3F scenes, or playable exports without cloud render farms.
---

# `/raea` — Local GPU Video, 3D & Playable Composition Engine

> **Upstream Provenance**:
> - Skill & CLI guide from `shinyobjectz/raea-skills` (`Apache-2.0`, baseline `105aede654f8a263fe1fddf42c42f70d211baa07`, synced `2026-11-30`).
> - Engine `shinyobjectz/raea` (`FSL-1.1-ALv2`, baseline `57373a9901a5c82d39dfc432893314448133d387` — non-competing/personal/research permitted; zero engine source copied).
> - **Canonical Playbook**: [`RAEA_GPU_RENDERING_AND_MEDIA_ENGINE_PLAYBOOK.md`](../../playbooks/parts/07-platforms-and-applied-domains/RAEA_GPU_RENDERING_AND_MEDIA_ENGINE_PLAYBOOK.md) · **Sync**: `/ship adopt sync raea`

---

## 1. Dual-Mode Pre-Flight Check (`tool-backed` vs `native-fallback`)

Run Yerly's local probe first before planning renders or exports:

```bash
python3 tools/raea_helper.py doctor
python3 tools/raea_helper.py check-tsx <file_or_dir>
```

- **`tool-backed`** (`raea` found on `PATH`): execute GPU rendering, quality floor (`raea check`), playable packaging, beat detection, and audio synthesis directly via `raea`.
- **`native-fallback`** (`raea` missing): scaffold/audit deterministic `.tsx` compositions via `python3 tools/raea_helper.py check-tsx`, inspect/process media with local `node` + `ffmpeg`/`ffprobe`, and report the OS install command (`irm https://raea.io/install.ps1 | iex` on Windows; `curl -fsSL https://raea.io/install | sh` on macOS/Linux) cleanly without simulating renders.

---

## 2. Deterministic Execution Workflow

1. **Settle `WORKSPACE/ID` First**: Confirm the target project path (`compositions/`, `assets/`, `out/`) before writing files. Never change working directories with `cd`; pass explicit paths or `Cwd`.
2. **Track Brief Reachability & Tasks (`brief.ts` + `plan.ts`)**: `brief.ts` is the project root (`plan.ts` optional import); keep every composition, component, and check reachable from it so `raea goal check` picks them up. Sync tasks in plain words via `raea goal tasks [--apply|--put]`.
3. **Write Pure Frame Functions (`<300` lines/module)**: Derive every visual change from `useCurrentFrame()` and `fps`. Never use `Math.random()`, `Date.now()`, hardcoded user paths, or credentials inside frame code.
4. **Verify Single Check Frame Before Full Video**: Run `raea render --frame <n>` (and `raea media sheet` / `ffmpeg` inspection) to catch layout, contrast, or clipping issues early.
5. **Run Goal & Quality Loop (`raea goal check` + `raea make`)**: Generate assets cleanly with `raea make <clothes|motion|solid|wear|splat|bake|sounds|component>`, audit contrast with `python3 tools/antislop_contrast.py`, and verify completion via `raea goal check` (`cut()`, `shot()`, `kit()`, `scene()`, `rules()`) + `raea check` before sign-off.

---

## 3. Core RAEA Verb Quick Reference

| Category | Commands & Key Flags |
|---|---|
| **Goal & Make** | `raea goal tasks [--apply\|--put]`, `raea goal check [--at edit]`, `raea make <clothes\|motion\|solid\|wear\|splat\|bake\|sounds\|component>` |
| **Workspace & Init** | `raea init`, `raea workspace`, `raea project`, `raea add`, `raea bundle` |
| **Render & Review** | `raea render [--frame N] [--review] [--clay] [--alpha] [--10bit] [--bundle]`, `raea check`, `raea show [--playable] [--question "..."] [--label "..."]` |
| **3D & Playables** | `raea play`, `raea export-game`, `raea playable` |
| **Media & Audio** | `raea media probe\|still\|sheet\|audio\|loudness\|motion\|cuts\|freezes\|trim\|concat\|ffmpeg\|ffprobe`, `raea cut`, `raea song`, `raea sao`, `raea tokensynth`, `raea setup-audio` |
| **Diagnostics** | `raea doctor`, `raea bug` |

> **Platform Note**: Upstream Windows (`DX12`/`Vulkan`) and Linux GUI builds remain experimental compared to macOS Apple Silicon; prefer headless CLI verification when automating on Windows or Linux.
