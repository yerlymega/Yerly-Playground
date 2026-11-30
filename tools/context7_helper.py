"""Native cross-platform Context7 MCP/CLI doctor and context7.json schema validator."""

from __future__ import annotations

import argparse
import json
import os
import platform
import re
import shutil
import subprocess
import sys
from collections.abc import Mapping
from pathlib import Path
from typing import Any

PROBED_TOOLS: tuple[str, ...] = ("ctx7", "node", "npm", "npx")
MIN_NODE_MCP: tuple[int, int, int] = (20, 18, 1)
MIN_NODE_CLI: tuple[int, int, int] = (22, 13, 0)
ALLOWED_CONFIG_KEYS: frozenset[str] = frozenset(
    {"$schema", "projectTitle", "description", "folders", "excludeFolders", "excludeFiles", "rules", "previousVersions"}
)
SEMVER_EXTRACT_RE = re.compile(r"v?(\d+)\.(\d+)\.(\d+)")
SEMVER_TAG_RE = re.compile(r"^v?\d+\.\d+\.\d+")
SECRET_LEAK_RE = re.compile(
    r"(?:\bctx7sk-[A-Za-z0-9_-]{12,}\b|\bsk-[A-Za-z0-9]{16,}\b|\bghp_[A-Za-z0-9]{20,}\b|\bAKIA[0-9A-Z]{16}\b)"
)


def parse_semver(raw: str | None) -> tuple[int, int, int] | None:
    """Extract a (major, minor, patch) tuple from a version string."""
    match = SEMVER_EXTRACT_RE.search(raw or "")
    return (int(match.group(1)), int(match.group(2)), int(match.group(3))) if match else None


def _probe_version(binary_path: str) -> str | None:
    """Return a single-line --version banner without shell interpolation."""
    try:
        proc = subprocess.run([binary_path, "--version"], capture_output=True, text=True, timeout=5, shell=False, check=False)
        raw = (proc.stdout or proc.stderr or "").strip()
        return raw.splitlines()[0].strip()[:120] if raw else None
    except (OSError, subprocess.SubprocessError):
        return None


def inspect_mcp_config(mcp_config_path: Path) -> dict[str, Any]:
    """Inspect Antigravity/IDE mcp_config.json for Context7 without leaking secrets."""
    result: dict[str, Any] = {
        "path": str(mcp_config_path),
        "exists": mcp_config_path.is_file(),
        "configured": False,
        "transport": None,
        "has_env_or_headers": False,
        "error": None,
    }
    if not result["exists"]:
        return result
    try:
        data = json.loads(mcp_config_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        result["error"] = f"Failed to parse MCP config: {exc}"
        return result
    if not isinstance(data, dict):
        result["error"] = "MCP config root must be a JSON object"
        return result

    entry = (data.get("mcpServers") or {}).get("context7")
    if not isinstance(entry, dict):
        return result

    result["configured"] = True
    result["has_env_or_headers"] = bool(entry.get("env") or entry.get("headers"))
    url = str(entry.get("url") or "")
    args_text = " ".join(str(a) for a in (entry.get("args") or []))
    if "mcp.context7.com" in url or "https://" in url or "https://" in args_text:
        result["transport"] = "remote"
    elif entry.get("command"):
        result["transport"] = "local-stdio"
    else:
        result["transport"] = "custom"
    return result


def run_doctor(
    probe_versions: bool = True,
    mcp_config_path: Path | None = None,
    env: Mapping[str, str] | None = None,
) -> dict[str, Any]:
    """Probe local Context7 MCP, CLI, Node compatibility, and env readiness."""
    tools: dict[str, dict[str, Any]] = {}
    for cmd in PROBED_TOOLS:
        resolved = shutil.which(cmd)
        tools[cmd] = {
            "installed": resolved is not None,
            "path": resolved,
            "version": _probe_version(resolved) if (resolved and probe_versions) else None,
        }

    node_ver = parse_semver(tools["node"]["version"])
    node_mcp_ok = (node_ver >= MIN_NODE_MCP) if node_ver else None
    node_cli_ok = (node_ver >= MIN_NODE_CLI) if node_ver else None

    cfg_path = mcp_config_path or (Path.home() / ".gemini" / "config" / "mcp_config.json")
    mcp = inspect_mcp_config(cfg_path)
    active_env = os.environ if env is None else env

    cli_usable = tools["ctx7"]["installed"] or (tools["npx"]["installed"] and node_cli_ok is not False)
    if mcp["configured"] and cli_usable:
        mode = "mcp+cli"
    elif mcp["configured"]:
        mode = "mcp-ready"
    else:
        mode = "cli-ready" if cli_usable else "setup-needed"

    notes: list[str] = []
    if node_cli_ok is False and node_ver is not None:
        notes.append(f"Node {'.'.join(map(str, node_ver))} is below ctx7 CLI minimum >=22.13.0.")
    if not tools["ctx7"]["installed"]:
        notes.append("Global ctx7 not on PATH; run via `npx -y ctx7@latest` or `npm install -g ctx7@latest`.")
    if not mcp["configured"]:
        notes.append(f"Context7 MCP server not registered in {cfg_path}.")
    if mcp["transport"] == "local-stdio":
        notes.append("Local @upstash/context7-mcp serves library docs; remote Skills over MCP requires https://mcp.context7.com/mcp.")

    return {
        "os": platform.system(),
        "mode": mode,
        "node_version": ".".join(map(str, node_ver)) if node_ver else None,
        "node_mcp_compatible": node_mcp_ok,
        "node_cli_compatible": node_cli_ok,
        "api_key_set": bool(str(active_env.get("CONTEXT7_API_KEY", "")).strip()),
        "base_url_set": bool(str(active_env.get("CONTEXT7_BASE_URL", "")).strip()),
        "mcp": mcp,
        "tools": tools,
        "notes": notes,
    }


def _validate_str_list(
    data: dict[str, Any], key: str, add: Any, *, unique: bool = False, no_slashes: bool = False, min_len: int = 1, max_len: int | None = None
) -> None:
    if key not in data:
        return
    val = data[key]
    if not isinstance(val, list):
        add(key, "error", f"'{key}' must be an array of strings.")
        return
    seen: set[str] = set()
    for idx, item in enumerate(val):
        if not isinstance(item, str) or len(item) < min_len:
            add(f"{key}[{idx}]", "error", f"Each item in '{key}' must be a string with length >= {min_len}.")
            continue
        if max_len is not None and len(item) > max_len:
            add(f"{key}[{idx}]", "error", f"Item exceeds maxLength {max_len}.")
        if no_slashes and ("/" in item or "\\" in item):
            add(f"{key}[{idx}]", "error", "excludeFiles accepts filenames only (no '/' or '\\\\').")
        if unique and item in seen:
            add(f"{key}[{idx}]", "error", f"Duplicate item {item!r} violates uniqueItems.")
        seen.add(item)


def validate_context7_config(path: Path) -> dict[str, Any]:
    """Validate a context7.json file against the official Context7 schema and secret rules."""
    target = path / "context7.json" if path.is_dir() else path
    if not target.is_file():
        raise FileNotFoundError(f"Context7 config file not found: {target}")

    raw_text = target.read_text(encoding="utf-8")
    findings: list[dict[str, str]] = []

    def add(field: str, severity: str, message: str) -> None:
        findings.append({"field": field, "severity": severity, "message": message})

    try:
        data = json.loads(raw_text)
    except json.JSONDecodeError as exc:
        add("$", "error", f"Invalid JSON: {exc}")
        return {"file": str(target), "valid": False, "error_count": 1, "warning_count": 0, "findings": findings}

    if not isinstance(data, dict):
        add("$", "error", "Root of context7.json must be a JSON object.")
        return {"file": str(target), "valid": False, "error_count": 1, "warning_count": 0, "findings": findings}

    for key in sorted(set(data.keys()) - ALLOWED_CONFIG_KEYS):
        add(key, "warn", f"Unknown top-level key '{key}' is not in context7.json schema.")
    for key, lo, hi in (("projectTitle", 1, 100), ("description", 10, 500)):
        if key in data and (not isinstance(data[key], str) or not (lo <= len(data[key]) <= hi)):
            add(key, "error", f"'{key}' must be a string with length {lo}..{hi}.")

    _validate_str_list(data, "folders", add, unique=True)
    _validate_str_list(data, "excludeFolders", add, unique=True)
    _validate_str_list(data, "excludeFiles", add, unique=True, no_slashes=True)
    _validate_str_list(data, "rules", add, min_len=5, max_len=200)

    if "previousVersions" in data:
        pv = data["previousVersions"]
        if not isinstance(pv, list):
            add("previousVersions", "error", "'previousVersions' must be an array.")
        else:
            for idx, item in enumerate(pv):
                if not isinstance(item, dict) or not isinstance(item.get("tag"), str) or not SEMVER_TAG_RE.match(item["tag"]):
                    add(f"previousVersions[{idx}].tag", "error", "Each entry requires a semver-like 'tag' (e.g. v1.2.1).")
                elif "title" in item and (not isinstance(item["title"], str) or not item["title"].strip()):
                    add(f"previousVersions[{idx}].title", "error", "'title' must be a non-empty string when present.")

    if SECRET_LEAK_RE.search(raw_text):
        add("$", "error", "Potential API key or credential token detected inside context7.json.")

    error_count = sum(1 for item in findings if item["severity"] == "error")
    warning_count = sum(1 for item in findings if item["severity"] == "warn")
    return {"file": str(target), "valid": error_count == 0, "error_count": error_count, "warning_count": warning_count, "findings": findings}


def _print_doctor_text(report: dict[str, Any]) -> None:
    print(f"Context7 Mode : {report['mode']} ({report['os']})")
    print(f"Node Version  : {report['node_version'] or 'missing'} (MCP>=20.18.1: {report['node_mcp_compatible']}, CLI>=22.13.0: {report['node_cli_compatible']})")
    print(f"MCP Server    : configured={report['mcp']['configured']} transport={report['mcp']['transport']} ({report['mcp']['path']})")
    print(f"Env Vars      : CONTEXT7_API_KEY={'set' if report['api_key_set'] else 'unset'}, CONTEXT7_BASE_URL={'set' if report['base_url_set'] else 'unset'}")
    for name, info in report["tools"].items():
        ver = f" [{info['version']}]" if info["version"] else ""
        print(f"  - {name:6s}: {info['path'] or 'missing'}{ver}")
    for note in report["notes"]:
        print(f"Note: {note}")


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint for `kaela.py context7` diagnostics and config validation."""
    parser = argparse.ArgumentParser(prog="kaela.py context7")
    sub = parser.add_subparsers(dest="action", required=True)

    doc_p = sub.add_parser("doctor", help="Inspect Context7 MCP, ctx7 CLI & Node readiness")
    doc_p.add_argument("--json", action="store_true", help="Emit JSON report")
    doc_p.add_argument("--no-version", action="store_true", help="Skip spawning --version subprocesses")
    doc_p.add_argument("--mcp-config", type=Path, default=None, help="Override path to mcp_config.json")

    val_p = sub.add_parser("validate-config", help="Validate context7.json schema and secret hygiene")
    val_p.add_argument("target", type=Path, help="Path to context7.json or containing folder")
    val_p.add_argument("--json", action="store_true", help="Emit JSON report")

    args = parser.parse_args(argv)
    if args.action == "doctor":
        report = run_doctor(probe_versions=not args.no_version, mcp_config_path=args.mcp_config)
        print(json.dumps(report, indent=2)) if args.json else _print_doctor_text(report)
        return 0

    try:
        report = validate_context7_config(args.target)
    except FileNotFoundError as exc:
        print(json.dumps({"valid": False, "error": str(exc)}, indent=2)) if args.json else print(f"[ERROR] {exc}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"context7.json [{'PASS' if report['valid'] else 'FAIL'}] | errors={report['error_count']} warnings={report['warning_count']}")
        for item in report["findings"]:
            print(f"  [{item['severity'].upper()}] {item['field']}: {item['message']}")
    return 0 if report["valid"] else 1


if __name__ == "__main__":
    sys.exit(main())
