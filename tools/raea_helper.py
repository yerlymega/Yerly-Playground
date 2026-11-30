"""Native cross-platform helper for RAEA environment diagnostics & TSX composition hygiene."""

from __future__ import annotations

import argparse
import json
import platform
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

PROBED_TOOLS: tuple[str, ...] = ("raea", "node", "npm", "npx", "ffmpeg", "ffprobe", "uv")
SKIP_DIRS: frozenset[str] = frozenset({"node_modules", ".git", "dist", "out", ".next", "build"})

NON_DETERMINISTIC_RE = re.compile(r"\b(?:Math\.random|Date\.now)\s*\(|\bnew\s+Date\s*\(")
HARDCODED_PATH_RE = re.compile(r"(?:/Users/|/opt/homebrew/|[A-Za-z]:[/\\]+Users[/\\]+)")
SECRET_LEAK_RE = re.compile(
    r"(?:\bsk-[A-Za-z0-9]{16,}\b|\bghp_[A-Za-z0-9]{20,}\b|\bAKIA[0-9A-Z]{16}\b)"
)
COMPOSITION_HINT_RE = re.compile(r"<Composition\b|\bexport\s+(?:default\s+)?(?:function|const)\b")
FRAME_HOOK_RE = re.compile(r"\buseCurrentFrame\s*\(|\bframe\s*[:?,)=]")

WARN_LINE_LIMIT = 260
MAX_MODULE_LINES = 300


def _probe_version(binary_path: str, cmd: str) -> str | None:
    """Return a concise single-line version banner for an installed binary."""
    flag = "-version" if cmd in {"ffmpeg", "ffprobe"} else "--version"
    try:
        proc = subprocess.run(
            [binary_path, flag],
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )
        raw = (proc.stdout or proc.stderr or "").strip()
        return raw.splitlines()[0].strip()[:120] if raw else None
    except (OSError, subprocess.SubprocessError):
        return None


def _install_hint_for_os(system_name: str) -> str:
    if system_name.lower().startswith("win"):
        return "irm https://raea.io/install.ps1 | iex"
    return "curl -fsSL https://raea.io/install | sh"


def run_doctor(probe_versions: bool = True) -> dict[str, Any]:
    """Probe local RAEA, Node, and FFmpeg availability without network calls."""
    tools: dict[str, dict[str, Any]] = {}
    for cmd in PROBED_TOOLS:
        path = shutil.which(cmd)
        version = _probe_version(path, cmd) if (path and probe_versions) else None
        tools[cmd] = {"installed": path is not None, "path": path, "version": version}

    raea_ready = tools["raea"]["installed"]
    media_ready = tools["ffmpeg"]["installed"] and tools["ffprobe"]["installed"]
    system_name = platform.system()
    notes: list[str] = []
    if not raea_ready:
        notes.append(
            "raea binary not found on PATH; running in native-fallback mode "
            "(TSX static hygiene + local Node/FFmpeg media inspection)."
        )
    if system_name.lower().startswith(("win", "linux")):
        notes.append(
            "Upstream notes Windows/Linux GUI app builds remain experimental; "
            "prefer headless CLI verification for render pipelines."
        )

    return {
        "os": system_name,
        "mode": "tool-backed" if raea_ready else "native-fallback",
        "media_fallback_ready": media_ready,
        "node_ready": tools["node"]["installed"],
        "install_hint": _install_hint_for_os(system_name),
        "tools": tools,
        "notes": notes,
    }


def _collect_tsx_files(target: Path) -> list[Path]:
    """Resolve a single TSX/TS file or recursively discover project composition files."""
    if not target.exists():
        raise FileNotFoundError(f"Target path not found: {target}")
    if target.is_file():
        return [target]
    files: list[Path] = []
    for path in sorted(target.rglob("*.tsx")):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        files.append(path)
    return files


def _scan_tsx_file(path: Path) -> list[dict[str, Any]]:
    """Run deterministic render and modular hygiene rules on one TSX/TS file."""
    content = path.read_text(encoding="utf-8")
    lines = content.splitlines()
    findings: list[dict[str, Any]] = []

    def add(rule: str, severity: str, line: int, message: str) -> None:
        findings.append(
            {
                "file": str(path),
                "line": line,
                "rule": rule,
                "severity": severity,
                "message": message,
            }
        )

    for idx, line in enumerate(lines, start=1):
        if NON_DETERMINISTIC_RE.search(line):
            add(
                "NON_DETERMINISTIC_RENDER",
                "ERROR",
                idx,
                "Non-deterministic RNG/time call breaks frame-reproducible GPU renders; derive from useCurrentFrame()/fps.",
            )
        if HARDCODED_PATH_RE.search(line):
            add(
                "HARDCODED_PERSONAL_PATH",
                "ERROR",
                idx,
                "Hardcoded personal machine path breaks portability; use project-relative assets.",
            )
        if SECRET_LEAK_RE.search(line):
            add(
                "POTENTIAL_SECRET_LEAK",
                "ERROR",
                idx,
                "Potential credential/token literal detected inside composition source.",
            )

    line_count = len(lines)
    if line_count > MAX_MODULE_LINES:
        add(
            "MODULE_LINE_LIMIT",
            "ERROR",
            line_count,
            f"Module has {line_count} lines (exceeds {MAX_MODULE_LINES}-line ceiling); split sub-scenes.",
        )
    elif line_count > WARN_LINE_LIMIT:
        add(
            "MODULE_LINE_LIMIT",
            "WARN",
            line_count,
            f"Module has {line_count} lines (approaching {MAX_MODULE_LINES}-line ceiling).",
        )

    if path.suffix.lower() == ".tsx" and COMPOSITION_HINT_RE.search(content) and not FRAME_HOOK_RE.search(content):
        add(
            "MISSING_FRAME_HOOK",
            "WARN",
            1,
            "TSX composition/component does not reference useCurrentFrame() or a frame prop.",
        )

    return findings


def check_tsx_target(target_str: str) -> dict[str, Any]:
    """Audit a file or directory of RAEA TSX/TS compositions."""
    target = Path(target_str)
    files = _collect_tsx_files(target)
    if not files:
        raise ValueError(f"No .tsx/.ts composition files found under: {target}")

    findings: list[dict[str, Any]] = []
    for file_path in files:
        findings.extend(_scan_tsx_file(file_path))

    errors = sum(1 for item in findings if item["severity"] == "ERROR")
    warnings = sum(1 for item in findings if item["severity"] == "WARN")
    return {
        "target": str(target),
        "files_checked": len(files),
        "errors": errors,
        "warnings": warnings,
        "passed": errors == 0,
        "findings": findings,
    }


def _print_doctor_text(report: dict[str, Any]) -> None:
    print(f"RAEA Mode   : {report['mode']} ({report['os']})")
    print(f"Media Ready : {report['media_fallback_ready']} | Node Ready: {report['node_ready']}")
    print(f"Install Hint: {report['install_hint']}")
    for name, info in report["tools"].items():
        status = info["path"] or "missing"
        ver = f" [{info['version']}]" if info["version"] else ""
        print(f"  - {name:8s}: {status}{ver}")
    for note in report["notes"]:
        print(f"Note: {note}")


def _print_check_text(report: dict[str, Any]) -> None:
    verdict = "PASS" if report["passed"] else "FAIL"
    print(
        f"RAEA TSX Check [{verdict}] | files={report['files_checked']} "
        f"| errors={report['errors']} | warnings={report['warnings']}"
    )
    for item in report["findings"]:
        print(f"  [{item['severity']}] {item['file']}:{item['line']} {item['rule']} — {item['message']}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="kaela.py raea")
    sub = parser.add_subparsers(dest="action", required=True)

    doc_p = sub.add_parser("doctor", help="Probe RAEA, Node & FFmpeg environment")
    doc_p.add_argument("--json", action="store_true", help="Emit JSON output")
    doc_p.add_argument("--no-version", action="store_true", help="Skip spawning --version subprocesses")

    chk_p = sub.add_parser("check-tsx", help="Audit RAEA React/TS compositions for determinism & hygiene")
    chk_p.add_argument("target", help="Path to a .tsx file or composition directory")
    chk_p.add_argument("--json", action="store_true", help="Emit JSON output")

    args = parser.parse_args(argv)
    if args.action == "doctor":
        report = run_doctor(probe_versions=not args.no_version)
        if args.json:
            print(json.dumps(report, indent=2))
        else:
            _print_doctor_text(report)
        return 0

    try:
        report = check_tsx_target(args.target)
    except (FileNotFoundError, ValueError) as exc:
        if args.json:
            print(json.dumps({"passed": False, "error": str(exc)}, indent=2))
        else:
            print(f"[ERROR] {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        _print_check_text(report)
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
