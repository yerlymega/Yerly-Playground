---
name: rust-port
description: >-
  Incremental * -> Rust Porting, Differential Parity Verification & Whole-App Strangler-Fig Lift.
  Use when Yerly invokes `/rust-port`, asks to port/rewrite code or apps (TS/JS, Python, Go, Java,
  Kotlin, C, C#, PHP, Ruby, PowerShell, Swift) into Rust piece by piece, or verify differential
  JSONL parity and Rust safety gates.
---

# /rust-port — Incremental Rust Porting & Differential Parity Engine

> **Upstream Provenance Stamp**:
> - **Upstream Repo**: `https://github.com/erkamyaman/rust-anything` (`MIT OR Apache-2.0`)
> - **Adopted Baseline**: `v5.0.2 @ f0bc564c81ec55425ea7f532930cc643edb11143` (`2026-11-30`)
> - **Protected Native Customizations**: Dual-Mode (`tool-backed` vs `native-fallback`), Security-First bug-parity exception, cross-platform `cutover.sh` + `cutover.ps1`, `python3 tools/rust_port_helper.py`, and 19-Point Gate integration.
> **Canonical Playbook**: [`RUST_INCREMENTAL_PORTING_AND_PARITY_PLAYBOOK.md`](../../playbooks/parts/03-software-engineering/RUST_INCREMENTAL_PORTING_AND_PARITY_PLAYBOOK.md)
> **Master Migration Sibling**: [`/vibe-migrate`](../vibe-migrate/SKILL.md)

---

## 1. Pre-Flight Environment Check (Dual-Mode)

Always run first before choosing tooling commands:

```bash
python3 tools/rust_port_helper.py doctor
```

- **Mode A (`tool-backed`)**: `rustc`, `cargo`, and `rust-anything` are available — use `rust-anything` CLI/MCP (`profile`, `analyze`, `bridge`, `record`, `diff`, `bench`, `fuzz`, `gate`, `enable`, `app *`) plus Yerly gates.
- **Mode B (`native-fallback`)**: `rust-anything` or Rust toolchain is missing — follow the same incremental Strangler-Fig protocol and enforce parity/hygiene with `python3 tools/rust_port_helper.py diff` & `python3 tools/rust_port_helper.py audit`.

---

## 2. Execution Workflows (Single-Unit vs. Whole-App)

Read [`RUST_INCREMENTAL_PORTING_AND_PARITY_PLAYBOOK.md`](../../playbooks/parts/03-software-engineering/RUST_INCREMENTAL_PORTING_AND_PARITY_PLAYBOOK.md) for the full **11-Language Semantic Traps Table**, **Whole-App Grill Decision Tree**, and **Anti-Cheating Gate**.

1. **One Slow Command / Single Function (`go` or Unit Port)**:
   - Measure first (`profile` when optimizing speed), run `analyze`, confirm end-state (`replace | bindings | scaffold`) via `ask_question`.
   - Record ground truth (`--from-tests`, `--inputs`, `--pin-clock`, plus post-call argument & stdout diffing across TS/JS/Python/Ruby/Go/Java/Kotlin/PHP/C#), batch hot loops (`--batch` / `FnIndex`), port cleanly in `src/port.rs` (<300 lines/module), verify `diff` -> `bench` -> `fuzz --sandbox` -> `gate`, then `enable`.
2. **Whole App Rewrite (CLI, HTTP Server, or Library)**:
   - Grill decisions upfront -> freeze ADRs (`rust/DECISIONS.md`) & glossary (`rust/GLOSSARY.md`) -> track units (`rust/MAP.md` & `rust/HANDOFF.md`) -> record app behavior + side effects (`--effects http,smtp`, `--db-dump`) -> build `rust/app` front door -> wire units 1-by-1 at `100%` replay -> `app lift` at `0%` fallback -> provide both `cutover.sh` and `cutover.ps1`.
3. **New Rust CLI App (Spec-First)**:
   - Initialize via `rust-anything new <dir>` -> settle `spec/SPEC.md` (unanswered `- [ ]` open questions block `spec check`) -> author `spec/cases/` -> user approves via `spec approve` (`spec/approved.json` is user-written only) -> implement until `spec check` passes.

---

## 3. Native CLI Quick Reference & Gates

```bash
python3 tools/rust_port_helper.py doctor --json
python3 tools/rust_port_helper.py diff <orig.jsonl> <port.jsonl> --float-tolerance 1e-9 --known-diffs known-diffs.jsonl
python3 tools/rust_port_helper.py audit <rust-crate-or-file> --max-lines 300
```

- **Security-First Invariant**: Preserve benign functional quirks first (fix in follow-up + `known-diffs.jsonl`); NEVER preserve critical security vulnerabilities.
- **Anti-Cheating Gate**: 0 unexplained `unsafe` (`// SAFETY:`), 0 unannotated production `unwrap`/`expect`/`panic!` (`// INFALLIBLE:`), 0 `todo!()`/`unimplemented!()`, prefer `#[expect(..., reason = "...")]` over `#[allow(...)]`.
- **Upstream Updates**: Sync upstream improvements selectively via `/ship adopt sync rust-port`.
