#!/usr/bin/env python3
"""
Katalon Safe-Pull & Atomic TC Rescue v2 (Cross-Platform, Stdlib Only).

Guards Katalon Studio repositories with running-process protection,
ephemeral 3-way git worktree merge dry-runs, 0-byte/truncation scanning,
and lexical-brace + XML-validated atomic restoration.
"""

import argparse
import datetime
import json
import os
import platform
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any, Dict, List, Optional


def run_git(args: List[str], cwd: Path, check: bool = True) -> subprocess.CompletedProcess:
    proc = subprocess.run(["git", *args], cwd=str(cwd), capture_output=True, text=True)
    if check and proc.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)} failed: {proc.stderr.strip()}")
    return proc


def detect_git_root(repo_arg: Optional[str] = None) -> Optional[Path]:
    start = Path(repo_arg).resolve() if repo_arg else Path.cwd()
    if not start.exists():
        return None
    proc = run_git(["rev-parse", "--show-toplevel"], start, check=False)
    return Path(proc.stdout.strip()).resolve() if proc.returncode == 0 and proc.stdout.strip() else None


def is_katalon_running() -> bool:
    """Return True if Katalon Studio IDE appears to be open."""
    try:
        if platform.system().lower().startswith("win"):
            out = subprocess.run(["tasklist", "/FI", "IMAGENAME eq katalon.exe"], capture_output=True, text=True)
            return "katalon.exe" in out.stdout.lower()
        return subprocess.run(["pgrep", "-f", "Katalon Studio"], capture_output=True, text=True).returncode == 0
    except OSError:
        return False


def lexical_brace_depth(text: str) -> int:
    """Compute brace balance ignoring string literals and comments (Harness L1)."""
    depth, i, n = 0, 0, len(text)
    in_line = in_block = False
    quote: Optional[str] = None
    while i < n:
        ch, nxt = text[i], text[i : i + 2]
        if in_line:
            in_line = ch != "\n"
        elif in_block:
            if nxt == "*/":
                in_block = False
                i += 1
        elif quote:
            if len(quote) == 3 and text[i : i + 3] == quote:
                quote, i = None, i + 2
            elif ch == "\\":
                i += 1
            elif len(quote) == 1 and ch in (quote, "\n"):
                quote = None
        elif nxt == "//":
            in_line, i = True, i + 1
        elif nxt == "/*":
            in_block, i = True, i + 1
        elif text[i : i + 3] in ('"""', "'''"):
            quote, i = text[i : i + 3], i + 2
        elif ch in ('"', "'"):
            quote = ch
        elif ch in "{}":
            depth += 1 if ch == "{" else -1
        i += 1
    return depth


def audit_katalon_repo(repo_root: Path) -> Dict[str, Any]:
    """Scan local Scripts/, Test Cases/, and Object Repository/ for ghost/corrupt artifacts."""
    empty_scripts, unbalanced_braces, invalid_xml, uppercase_guids = [], [], [], []
    scripts_dir = repo_root / "Scripts"
    if scripts_dir.exists():
        for pf in sorted(scripts_dir.rglob("*.groovy")):
            rel = pf.relative_to(repo_root).as_posix()
            text = pf.read_text(encoding="utf-8", errors="ignore")
            if not text.strip():
                empty_scripts.append(rel)
            elif (diff := lexical_brace_depth(text)) != 0:
                unbalanced_braces.append({"file": rel, "brace_depth": diff})

    for folder in ("Test Cases", "Object Repository", "Scripts"):
        base = repo_root / folder
        if not base.exists():
            continue
        for pf in sorted(base.rglob("*")):
            if not pf.is_file() or pf.suffix.lower() not in (".tc", ".rs", ".meta"):
                continue
            rel = pf.relative_to(repo_root).as_posix()
            try:
                root = ET.fromstring(pf.read_text(encoding="utf-8", errors="ignore"))
                guid_node = root.find("testCaseGuid") if pf.suffix.lower() == ".tc" else None
                if guid_node is not None and guid_node.text and any(c.isupper() for c in guid_node.text):
                    uppercase_guids.append({"file": rel, "guid": guid_node.text.strip()})
            except ET.ParseError as exc:
                invalid_xml.append({"file": rel, "error": str(exc)})

    total = len(empty_scripts) + len(unbalanced_braces) + len(invalid_xml) + len(uppercase_guids)
    return {
        "repo": str(repo_root),
        "is_clean": total == 0,
        "empty_scripts": empty_scripts,
        "unbalanced_braces": unbalanced_braces,
        "invalid_xml": invalid_xml,
        "uppercase_guids": uppercase_guids,
    }


def _simulate_worktree_merge(repo_root: Path, target_ref: str) -> List[str]:
    with tempfile.TemporaryDirectory() as tmp_dir:
        wt_path = Path(tmp_dir) / "wt"
        try:
            run_git(["worktree", "add", "-d", str(wt_path), "HEAD"], repo_root)
            merge_proc = run_git(["merge", "--no-commit", "--no-ff", target_ref], wt_path, check=False)
            if merge_proc.returncode == 0:
                run_git(["merge", "--abort"], wt_path, check=False)
                return []
            conf_proc = run_git(["diff", "--name-only", "--diff-filter=U"], wt_path, check=False)
            run_git(["merge", "--abort"], wt_path, check=False)
            return [ln.strip() for ln in conf_proc.stdout.splitlines() if ln.strip()] or ["MERGE_CONFLICT"]
        finally:
            run_git(["worktree", "remove", "--force", str(wt_path)], repo_root, check=False)
            run_git(["worktree", "prune"], repo_root, check=False)


def safe_pull(
    repo_root: Path, remote: str = "origin", branch: str = "master",
    dry_run: bool = False, auto_yes: bool = False, force: bool = False,
) -> Dict[str, Any]:
    """Fetch remote ref, inspect hazards + 3-way worktree conflicts, and pull with snapshot."""
    if not dry_run and not force and is_katalon_running():
        return {"ok": False, "reason": "Katalon Studio is open; close IDE or pass --force."}
    run_git(["fetch", remote, branch, "--prune"], repo_root)
    target_ref = "FETCH_HEAD"
    behind = int(run_git(["rev-list", "--left-right", "--count", f"HEAD...{target_ref}"], repo_root).stdout.split()[1])
    if behind == 0:
        return {"ok": True, "up_to_date": True, "hazards": [], "conflicts": []}

    deleted_files, hazardous_scripts = [], []
    for line in run_git(["diff", "--numstat", f"HEAD..{target_ref}"], repo_root).stdout.splitlines():
        parts = line.split("\t", 2)
        if len(parts) < 3:
            continue
        add_cnt = int(parts[0]) if parts[0].isdigit() else 0
        del_cnt = int(parts[1]) if parts[1].isdigit() else 0
        path = parts[2]
        if run_git(["cat-file", "-e", f"{target_ref}:{path}"], repo_root, check=False).returncode != 0:
            deleted_files.append(path)
        elif path.startswith("Scripts/") and path.endswith(".groovy"):
            content = run_git(["cat-file", "-p", f"{target_ref}:{path}"], repo_root, check=False).stdout
            if not content.strip():
                hazardous_scripts.append({"path": path, "reason": "0-byte"})
            elif del_cnt >= 15 and add_cnt <= 2:
                hazardous_scripts.append({"path": path, "reason": f"truncated (-{del_cnt}/+{add_cnt})"})

    conflicts = _simulate_worktree_merge(repo_root, target_ref)
    has_risk = bool(hazardous_scripts or conflicts)
    if dry_run:
        return {
            "ok": not has_risk, "dry_run": True, "behind": behind,
            "deleted_files": deleted_files, "hazardous_scripts": hazardous_scripts, "conflicts": conflicts,
        }
    if has_risk or not auto_yes:
        if not auto_yes and sys.stdin.isatty():
            if input(f"Proceed pulling {behind} commit(s) into HEAD? [y/N]: ").strip().lower() != "y":
                return {"ok": False, "reason": "Cancelled by user.", "conflicts": conflicts}
        elif not auto_yes:
            return {"ok": False, "reason": "Pass --yes or --dry-run in non-interactive mode.", "conflicts": conflicts}

    curr = run_git(["branch", "--show-current"], repo_root, check=False).stdout.strip() or "detached"
    backup_branch = f"backup/{curr}-{datetime.datetime.now().strftime('%Y%m%d-%H%M%S')}"
    run_git(["branch", backup_branch], repo_root)
    run_git(["merge", "--no-edit", target_ref], repo_root)
    return {"ok": True, "backup_branch": backup_branch, "behind": behind, "deleted_files": deleted_files}


def _find_candidates(repo_root: Path, query: str) -> List[str]:
    q, hits = query.lower(), set()
    for pf in repo_root.rglob("*"):
        if ".git" not in pf.parts and pf.is_file() and pf.suffix.lower() in (".groovy", ".tc"):
            rel = pf.relative_to(repo_root).as_posix()
            if q in rel.lower():
                hits.add(rel)
    for line in run_git(["log", "--all", "--name-only", "--pretty=format:"], repo_root, check=False).stdout.splitlines():
        rel = line.strip()
        if rel and rel.lower().endswith((".groovy", ".tc")) and q in rel.lower():
            hits.add(rel)
    return sorted(h for h in hits if h.endswith(".groovy")) or sorted(hits)


def rescue_tc(repo_root: Path, query: str, force: bool = False) -> Dict[str, Any]:
    """Restore matching Groovy script + companion .tc/.meta atomically from healthy commit."""
    if not force and is_katalon_running():
        return {"ok": False, "reason": "Katalon Studio is open; close IDE or pass --force."}
    targets = _find_candidates(repo_root, query)
    if not targets:
        return {"ok": False, "reason": f"No .groovy/.tc candidates matched {query!r}."}

    restored: List[Dict[str, str]] = []
    for target in targets:
        commits = [ln.strip() for ln in run_git(["log", "--format=%H", "--", target], repo_root, check=False).stdout.splitlines() if ln.strip()]
        chosen = None
        tc_rel = "Test Cases/" + target[len("Scripts/"):].rsplit("/", 1)[0] + ".tc" if target.startswith("Scripts/") else ""
        for chash in commits:
            size_res = run_git(["cat-file", "-s", f"{chash}:{target}"], repo_root, check=False)
            if size_res.returncode != 0 or int(size_res.stdout.strip() or "0") <= 100:
                continue
            body = run_git(["cat-file", "-p", f"{chash}:{target}"], repo_root, check=False).stdout
            if target.endswith(".groovy") and lexical_brace_depth(body) != 0:
                continue
            if tc_rel:
                tc_proc = run_git(["cat-file", "-p", f"{chash}:{tc_rel}"], repo_root, check=False)
                if tc_proc.returncode == 0:
                    try:
                        ET.fromstring(tc_proc.stdout)
                    except ET.ParseError:
                        continue
            chosen = chash
            break
        if not chosen:
            continue
        bundle = [target, f"{target}.meta"] + ([tc_rel, f"{tc_rel}.meta"] if tc_rel else [])
        for rel in bundle:
            if run_git(["cat-file", "-e", f"{chosen}:{rel}"], repo_root, check=False).returncode == 0:
                os.makedirs(str((repo_root / rel).parent), exist_ok=True)
                run_git(["restore", f"--source={chosen}", "--", rel], repo_root)
        restored.append({"target": target, "commit": chosen[:8]})
    return {"ok": bool(restored), "restored": restored}


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Katalon Safe-Pull & Atomic TC Rescue v2")
    parser.add_argument("--repo", help="Git repository path (auto-detected if omitted)")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("audit", help="Scan Scripts/Test Cases/Object Repository for ghost/corrupt artifacts")
    p_pull = sub.add_parser("pull", help="Worktree-simulated safe pull with snapshot backup")
    p_pull.add_argument("--remote", default="origin")
    p_pull.add_argument("--branch", default="master")
    p_pull.add_argument("--dry-run", action="store_true")
    p_pull.add_argument("--yes", "-y", action="store_true")
    p_pull.add_argument("--force", action="store_true")
    p_res = sub.add_parser("rescue", help="Atomically rescue matching .groovy + .tc from healthy commit")
    p_res.add_argument("query", help="TC/script substring to rescue")
    p_res.add_argument("--force", action="store_true")

    args = parser.parse_args(argv)
    root = detect_git_root(args.repo)
    if not root:
        print(json.dumps({"error": "Not a valid Git repository"}) if args.json else "ERROR: Not a valid Git repository")
        return 2
    res = (
        audit_katalon_repo(root) if args.cmd == "audit"
        else safe_pull(root, args.remote, args.branch, args.dry_run, args.yes, args.force) if args.cmd == "pull"
        else rescue_tc(root, args.query, args.force)
    )
    ok = res["is_clean"] if args.cmd == "audit" else res["ok"]
    print(json.dumps(res, indent=2))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
