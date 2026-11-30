#!/usr/bin/env python3
"""
Modular Hygiene Analyzers for audit_redundancy.py (Python 3.8+ Stdlib Only).
Detects Python unused imports, broken Markdown relative links/anchors,
Katalon ghost artifacts (0-byte scripts, uppercase GUIDs, invalid XML),
and external shields.io badges in README files.
"""

import ast
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any, Dict, List, Set, Tuple
from urllib.parse import unquote

LINK_PATTERN = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
ANCHOR_PATTERN = re.compile(r'href\s*=\s*["\']#([^"\']+)["\']', re.IGNORECASE)
HEADING_PATTERN = re.compile(r"^#{1,6}\s+(.+)$")
INLINE_CODE_PATTERN = re.compile(r"`[^`]*`")
FENCE_PATTERN = re.compile(r"^\s*(?:```|~~~)")
SHIELDS_PATTERN = re.compile(r"https://img\.shields\.io/[^\s)\"'>]+")
NOQA_PATTERN = re.compile(r"#\s*noqa(?:\s*:\s*[^\n]*)?", re.IGNORECASE)

HYGIENE_ISSUE_KEYS: Tuple[str, ...] = (
    "code_unused_imports",
    "doc_broken_links",
    "doc_broken_anchors",
    "katalon_empty_scripts",
    "katalon_uppercase_guids",
    "katalon_xml_parse_errors",
)

HYGIENE_REPORT_LABELS: Tuple[Tuple[str, str], ...] = (
    ("code_unused_imports", "UNUSED PYTHON IMPORTS"),
    ("doc_broken_links", "BROKEN MARKDOWN LINKS"),
    ("doc_broken_anchors", "BROKEN README/DOC ANCHORS"),
    ("katalon_empty_scripts", "EMPTY KATALON SCRIPTS (0-BYTE)"),
    ("katalon_uppercase_guids", "UPPERCASE KATALON TESTCASE GUIDS"),
    ("katalon_xml_parse_errors", "CORRUPT KATALON TC/META XML"),
)


def _extract_exported_names(tree: ast.AST) -> Set[str]:
    exported: Set[str] = set()
    for node in ast.walk(tree):
        if not isinstance(node, ast.Assign):
            continue
        is_all = any(isinstance(t, ast.Name) and t.id == "__all__" for t in node.targets)
        if is_all and isinstance(node.value, (ast.List, ast.Tuple)):
            for elt in node.value.elts:
                if isinstance(elt, ast.Constant) and isinstance(elt.value, str):
                    exported.add(elt.value)
    return exported


def _collect_string_annotation_ids(tree: ast.AST) -> Set[str]:
    ids: Set[str] = set()

    def _scan_expr(expr: Any) -> None:
        if expr is None:
            return
        for node in ast.walk(expr):
            if isinstance(node, ast.Constant) and isinstance(node.value, str):
                ids.update(re.findall(r"[A-Za-z_][A-Za-z0-9_]*", node.value))

    for node in ast.walk(tree):
        if isinstance(node, ast.AnnAssign):
            _scan_expr(node.annotation)
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            _scan_expr(node.returns)
            for arg in node.args.posonlyargs + node.args.args + node.args.kwonlyargs:
                _scan_expr(arg.annotation)
            if node.args.vararg:
                _scan_expr(node.args.vararg.annotation)
            if node.args.kwarg:
                _scan_expr(node.args.kwarg.annotation)
    return ids


def find_python_unused_imports(filepath: Path, content: str) -> List[Tuple[int, str]]:
    """Detect unused Python imports via AST while respecting __all__ and # noqa."""
    try:
        tree = ast.parse(content, filename=str(filepath))
    except SyntaxError:
        return []

    lines = content.splitlines()
    used: Set[str] = _extract_exported_names(tree) | _collect_string_annotation_ids(tree)
    for node in ast.walk(tree):
        if isinstance(node, ast.Name):
            used.add(node.id)

    findings: List[Tuple[int, str]] = []
    seen: Set[Tuple[int, str]] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            candidates = [(alias.asname or alias.name.split(".")[0]) for alias in node.names]
        elif isinstance(node, ast.ImportFrom):
            if node.module == "__future__":
                continue
            candidates = [
                (alias.asname or alias.name)
                for alias in node.names
                if alias.name != "*"
            ]
        else:
            continue

        line_text = lines[node.lineno - 1] if 0 < node.lineno <= len(lines) else ""
        if NOQA_PATTERN.search(line_text):
            continue
        for name in candidates:
            if name.startswith("_") or name in used:
                continue
            pair = (node.lineno, name)
            if pair not in seen:
                seen.add(pair)
                findings.append(pair)
    return sorted(findings)


def github_heading_slug(heading: str) -> str:
    """Compute GitHub-compatible Markdown heading anchor slug."""
    cleaned = re.sub(r"[^\w\s-]", "", heading.strip().lower(), flags=re.UNICODE)
    return cleaned.replace(" ", "-")


def find_markdown_hygiene_issues(filepath: Path, content: str) -> Dict[str, Any]:
    """Check intra-repo relative links, HTML #anchor slugs, and README shields.io URLs."""
    broken_links: List[Tuple[int, str]] = []
    broken_anchors: List[Tuple[int, str]] = []
    external_badges: List[Tuple[int, str]] = []
    headings: Set[str] = set()
    non_code_lines: List[Tuple[int, str]] = []

    in_fence = False
    for line_no, raw_line in enumerate(content.splitlines(), 1):
        if FENCE_PATTERN.match(raw_line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        stripped_inline = INLINE_CODE_PATTERN.sub("", raw_line)
        heading_match = HEADING_PATTERN.match(stripped_inline)
        if heading_match:
            headings.add(github_heading_slug(heading_match.group(1)))
        non_code_lines.append((line_no, stripped_inline))

        if filepath.name.upper() == "README.MD":
            for url in SHIELDS_PATTERN.findall(stripped_inline):
                external_badges.append((line_no, url))

        for match in LINK_PATTERN.finditer(stripped_inline):
            target = match.group(1).strip().lstrip("<").rstrip(">")
            if not target:
                continue
            first_token = target.split()[0]
            if first_token.startswith(("http://", "https://", "mailto:", "#", "file://", "~/")):
                continue
            rel_part = first_token.split("#", 1)[0]
            if not rel_part:
                continue
            if not (filepath.parent / unquote(rel_part)).resolve().exists():
                broken_links.append((line_no, rel_part))

    for line_no, clean_line in non_code_lines:
        for match in ANCHOR_PATTERN.finditer(clean_line):
            anchor = match.group(1).strip()
            if anchor and anchor not in headings:
                broken_anchors.append((line_no, anchor))

    return {
        "broken_links": broken_links,
        "broken_anchors": broken_anchors,
        "external_readme_badges": external_badges,
    }


def find_katalon_ghost_issues(filepath: Path, content: str) -> Dict[str, Any]:
    """Detect 0-byte Groovy scripts, corrupt .tc/.meta XML, and uppercase testCaseGuid values."""
    suffix = filepath.suffix.lower()
    is_empty_script = suffix == ".groovy" and len(content.strip()) == 0
    xml_error = ""
    uppercase_guid = ""

    if suffix in (".tc", ".meta"):
        try:
            root = ET.fromstring(content)
            if suffix == ".tc":
                guid_node = root.find("testCaseGuid")
                if guid_node is not None and guid_node.text:
                    guid = guid_node.text.strip()
                    if any(ch.isupper() for ch in guid):
                        uppercase_guid = guid
        except ET.ParseError as exc:
            xml_error = str(exc)

    return {
        "is_empty_script": is_empty_script,
        "uppercase_guid": uppercase_guid,
        "xml_error": xml_error,
    }


def run_hygiene_audit(files: List[Path], audit_type: str = "auto") -> Dict[str, Any]:
    """Run Python, Markdown, and Katalon hygiene checks across discovered files."""
    unused_imports: Dict[str, List[Tuple[int, str]]] = {}
    broken_links: Dict[str, List[Tuple[int, str]]] = {}
    broken_anchors: Dict[str, List[Tuple[int, str]]] = {}
    empty_scripts: List[str] = []
    uppercase_guids: List[Tuple[str, str]] = []
    xml_errors: List[Tuple[str, str]] = []
    external_badges: Dict[str, List[Tuple[int, str]]] = {}

    check_code = audit_type in ("auto", "code", "all")
    check_docs = audit_type in ("auto", "docs", "all")
    check_katalon = audit_type in ("auto", "or", "code", "all")

    for filepath in files:
        suffix = filepath.suffix.lower()
        if suffix not in (".py", ".md", ".groovy", ".tc", ".meta"):
            continue
        try:
            content = filepath.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue

        fp_str = str(filepath)
        if suffix == ".py" and check_code:
            hits = find_python_unused_imports(filepath, content)
            if hits:
                unused_imports[fp_str] = hits
        elif suffix == ".md" and check_docs:
            res = find_markdown_hygiene_issues(filepath, content)
            if res["broken_links"]:
                broken_links[fp_str] = res["broken_links"]
            if res["broken_anchors"]:
                broken_anchors[fp_str] = res["broken_anchors"]
            if res["external_readme_badges"]:
                external_badges[fp_str] = res["external_readme_badges"]
        elif suffix in (".groovy", ".tc", ".meta") and check_katalon:
            k_res = find_katalon_ghost_issues(filepath, content)
            if k_res["is_empty_script"]:
                empty_scripts.append(fp_str)
            if k_res["uppercase_guid"]:
                uppercase_guids.append((fp_str, k_res["uppercase_guid"]))
            if k_res["xml_error"]:
                xml_errors.append((fp_str, k_res["xml_error"]))

    return {
        "code_unused_imports": unused_imports,
        "doc_broken_links": broken_links,
        "doc_broken_anchors": broken_anchors,
        "katalon_empty_scripts": empty_scripts,
        "katalon_uppercase_guids": uppercase_guids,
        "katalon_xml_parse_errors": xml_errors,
        "external_readme_badges": external_badges,
    }

