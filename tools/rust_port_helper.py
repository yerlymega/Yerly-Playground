"""Native cross-platform helper for incremental Rust porting, differential JSONL parity, and Rust hygiene gates."""

from __future__ import annotations

import argparse
import json
import math
import re
import shutil
import sys
from pathlib import Path
from typing import Any

RUST_TOOLCHAIN: tuple[str, ...] = ("rustc", "cargo", "rust-anything")
SOURCE_RUNTIMES: tuple[str, ...] = (
    "node",
    "python",
    "python3",
    "go",
    "java",
    "kotlinc",
    "gcc",
    "clang",
    "dotnet",
    "pwsh",
    "php",
    "ruby",
    "swift",
)
SKIP_DIRS: frozenset[str] = frozenset({"target", ".git", "node_modules"})

UNSAFE_RE = re.compile(r"\bunsafe\b\s*(?:\{|fn\b|impl\b)")
PANIC_CALL_RE = re.compile(r"(?:\.(?:unwrap|expect)\s*\(|panic!\s*\()")
STUB_RE = re.compile(r"\b(?:todo|unimplemented)!\s*\(")
ALLOW_RE = re.compile(r"#\[\s*allow\s*\(")
CFG_TEST_RE = re.compile(r"#\[\s*cfg\s*\(\s*test\s*\)\s*\]")


def run_doctor() -> dict[str, Any]:
    """Probe Rust toolchain and source language runtimes on PATH."""
    rust_status = {cmd: shutil.which(cmd) for cmd in RUST_TOOLCHAIN}
    runtimes = {cmd: path for cmd in SOURCE_RUNTIMES if (path := shutil.which(cmd))}
    tool_backed = all(rust_status[cmd] is not None for cmd in RUST_TOOLCHAIN)
    hints: list[str] = []
    if not rust_status["rustc"] or not rust_status["cargo"]:
        hints.append("Install Rust toolchain via rustup (https://rustup.rs)")
    if not rust_status["rust-anything"]:
        hints.append("Install upstream CLI via `cargo install rust-anything` when Rust is available")
    return {
        "mode": "tool-backed" if tool_backed else "native-fallback",
        "rust_toolchain": rust_status,
        "available_runtimes": runtimes,
        "install_hints": hints,
    }


def _load_jsonl(path: Path) -> list[dict[str, Any]]:
    if not path.is_file():
        raise FileNotFoundError(f"JSONL file not found: {path}")
    records: list[dict[str, Any]] = []
    for idx, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        stripped = raw.strip()
        if not stripped:
            continue
        parsed = json.loads(stripped)
        if not isinstance(parsed, dict):
            raise ValueError(f"{path}:{idx} expected JSON object, got {type(parsed).__name__}")
        records.append(parsed)
    return records


def _case_key(record: dict[str, Any], index: int) -> tuple[str, str]:
    if "id" in record and record["id"] is not None:
        return ("id", str(record["id"]))
    fn_name = str(record.get("fn", f"<row:{index}>"))
    args_json = json.dumps(record.get("args", []), sort_keys=True, separators=(",", ":"))
    return (fn_name, args_json)


def _values_equal(left: Any, right: Any, float_tol: float) -> bool:
    if isinstance(left, bool) or isinstance(right, bool):
        return type(left) is type(right) and left == right
    if isinstance(left, (int, float)) and isinstance(right, (int, float)):
        lf, rf = float(left), float(right)
        if math.isnan(lf) and math.isnan(rf):
            return True
        if math.isinf(lf) or math.isinf(rf):
            return lf == rf
        if float_tol > 0.0:
            return abs(lf - rf) <= float_tol
        return left == right
    if isinstance(left, list) and isinstance(right, list):
        return len(left) == len(right) and all(
            _values_equal(a, b, float_tol) for a, b in zip(left, right)
        )
    if isinstance(left, dict) and isinstance(right, dict):
        if set(left.keys()) != set(right.keys()):
            return False
        return all(_values_equal(left[k], right[k], float_tol) for k in left)
    return left == right


def diff_jsonl(
    orig_path: Path,
    port_path: Path,
    float_tol: float = 0.0,
    known_diffs_path: Path | None = None,
) -> dict[str, Any]:
    """Compare original vs ported JSONL outputs with optional float tolerance and known-diff exemptions."""
    if float_tol < 0.0:
        raise ValueError("float_tol must be non-negative")
    orig_rows = _load_jsonl(orig_path)
    port_rows = _load_jsonl(port_path)
    known_reasons: dict[tuple[str, str], str] = {}
    if known_diffs_path is not None:
        for idx, entry in enumerate(_load_jsonl(known_diffs_path), start=1):
            reason = str(entry.get("reason", "")).strip()
            if not reason:
                raise ValueError(f"{known_diffs_path}:{idx} known-diff entry must include non-empty 'reason'")
            known_reasons[_case_key(entry, idx)] = reason

    port_map = {_case_key(row, idx): row for idx, row in enumerate(port_rows, start=1)}
    matched = 0
    exempted: list[dict[str, Any]] = []
    mismatches: list[dict[str, Any]] = []

    for idx, orig in enumerate(orig_rows, start=1):
        key = _case_key(orig, idx)
        port = port_map.get(key)
        if port is None:
            mismatches.append({"case": key, "reason": "missing_in_port"})
            continue
        fields_match = (
            _values_equal(orig.get("result"), port.get("result"), float_tol)
            and orig.get("error") == port.get("error")
            and orig.get("exit_code") == port.get("exit_code")
        )
        if fields_match:
            matched += 1
        elif key in known_reasons:
            exempted.append({"case": key, "reason": known_reasons[key]})
        else:
            mismatches.append(
                {
                    "case": key,
                    "expected": {k: orig.get(k) for k in ("result", "error", "exit_code")},
                    "actual": {k: port.get(k) for k in ("result", "error", "exit_code")},
                }
            )

    return {
        "passed": len(mismatches) == 0,
        "total": len(orig_rows),
        "matched": matched,
        "known_diffs_applied": len(exempted),
        "mismatches": mismatches,
        "exempted": exempted,
    }


def _has_marker(lines: list[str], idx: int, marker: str) -> bool:
    if marker in lines[idx]:
        return True
    prev = idx - 1
    while prev >= 0 and not lines[prev].strip():
        prev -= 1
    return prev >= 0 and marker in lines[prev]


def _audit_rs_file(path: Path, max_lines: int) -> list[dict[str, Any]]:
    lines = path.read_text(encoding="utf-8").splitlines()
    findings: list[dict[str, Any]] = []
    if len(lines) > max_lines:
        findings.append(
            {
                "file": str(path),
                "line": len(lines),
                "severity": "ADVISORY",
                "rule": "module_size_limit",
                "detail": f"{len(lines)} lines exceeds {max_lines}-line target",
            }
        )

    pending_cfg_test = False
    test_depth = 0
    for idx, line in enumerate(lines):
        stripped = line.strip()
        if stripped.startswith("//"):
            continue
        if CFG_TEST_RE.search(line):
            pending_cfg_test = True

        in_test_block = test_depth > 0
        if pending_cfg_test:
            opens, closes = line.count("{"), line.count("}")
            if opens > 0:
                test_depth += opens - closes
                pending_cfg_test = False
                in_test_block = True
        elif in_test_block:
            test_depth = max(0, test_depth + line.count("{") - line.count("}"))

        line_no = idx + 1
        if UNSAFE_RE.search(line) and not _has_marker(lines, idx, "// SAFETY:"):
            findings.append({"file": str(path), "line": line_no, "severity": "CRITICAL", "rule": "unexplained_unsafe"})
        if STUB_RE.search(line):
            findings.append({"file": str(path), "line": line_no, "severity": "CRITICAL", "rule": "incomplete_stub"})
        if not in_test_block and PANIC_CALL_RE.search(line) and not _has_marker(lines, idx, "// INFALLIBLE:"):
            findings.append({"file": str(path), "line": line_no, "severity": "HIGH", "rule": "unannotated_panic_or_unwrap"})
        if ALLOW_RE.search(line):
            findings.append({"file": str(path), "line": line_no, "severity": "MEDIUM", "rule": "prefer_expect_over_allow"})
    return findings


def audit_rust_target(target: Path, max_lines: int = 300) -> dict[str, Any]:
    """Audit a .rs file or directory for unsafe, unannotated panics, stubs, #[allow], and bloat."""
    if not target.exists():
        raise FileNotFoundError(f"Rust audit target not found: {target}")
    rs_files = [target] if target.is_file() else sorted(
        p for p in target.rglob("*.rs") if not any(part in SKIP_DIRS for part in p.parts)
    )
    findings: list[dict[str, Any]] = []
    for rs_file in rs_files:
        findings.extend(_audit_rs_file(rs_file, max_lines=max_lines))

    counts = {"CRITICAL": 0, "HIGH": 0, "MEDIUM": 0, "ADVISORY": 0}
    for item in findings:
        counts[item["severity"]] = counts.get(item["severity"], 0) + 1
    return {
        "passed": counts["CRITICAL"] == 0 and counts["HIGH"] == 0,
        "files_scanned": len(rs_files),
        "summary": counts,
        "findings": findings,
    }


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint for `kaela.py rustport`."""
    parser = argparse.ArgumentParser(prog="rustport", description="Native Rust porting parity and safety helper")
    sub = parser.add_subparsers(dest="subaction", required=True)

    doc_p = sub.add_parser("doctor", help="Check Rust toolchain and source runtime availability")
    doc_p.add_argument("--json", action="store_true")

    diff_p = sub.add_parser("diff", help="Compare original vs ported JSONL outputs")
    diff_p.add_argument("orig", type=Path)
    diff_p.add_argument("port", type=Path)
    diff_p.add_argument("--float-tolerance", type=float, default=0.0)
    diff_p.add_argument("--known-diffs", type=Path, default=None)
    diff_p.add_argument("--json", action="store_true")

    aud_p = sub.add_parser("audit", help="Run Rust anti-cheating static gate")
    aud_p.add_argument("target", type=Path)
    aud_p.add_argument("--max-lines", type=int, default=300)
    aud_p.add_argument("--json", action="store_true")

    args = parser.parse_args(argv)
    try:
        if args.subaction == "doctor":
            result = run_doctor()
            print(json.dumps(result, indent=2) if args.json else f"mode={result['mode']} runtimes={','.join(result['available_runtimes'])}")
            return 0
        if args.subaction == "diff":
            result = diff_jsonl(args.orig, args.port, float_tol=args.float_tolerance, known_diffs_path=args.known_diffs)
            print(json.dumps(result, indent=2) if args.json else f"passed={result['passed']} matched={result['matched']}/{result['total']} mismatches={len(result['mismatches'])}")
            return 0 if result["passed"] else 1
        result = audit_rust_target(args.target, max_lines=args.max_lines)
        print(json.dumps(result, indent=2) if args.json else f"passed={result['passed']} scanned={result['files_scanned']} summary={result['summary']}")
        return 0 if result["passed"] else 1
    except (FileNotFoundError, ValueError, json.JSONDecodeError) as exc:
        print(json.dumps({"error": str(exc)}) if getattr(args, "json", False) else f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
