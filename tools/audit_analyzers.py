#!/usr/bin/env python3
"""
Modular AST, Configuration, Dependency & Documentation Redundancy Analyzers.
Supports the 7-Category Redundancy Classification Model for audit_redundancy.py.
Python 3.8+ Standard Library Only.
"""

import ast
import hashlib
import json
import os
import re
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

try:
    from tools.audit_hygiene import HYGIENE_REPORT_LABELS
except ImportError:
    from audit_hygiene import HYGIENE_REPORT_LABELS  # type: ignore

SKIP_DIRS: Set[str] = {
    ".git", ".agents", "node_modules", "build", "bin", "obj", "publish",
    "dist", "out", "target", ".gradle", "Reports", ".system_generated",
    "__pycache__", ".venv", "venv",
}

AUDIT_EXECUTION_MODES: Tuple[str, ...] = ("MODE_A_AUDIT_ONLY", "MODE_B_APPROVED_REFACTORING", "MODE_C_CONTINUOUS_GOVERNANCE")
DEAD_CODE_CLASSIFICATIONS: Tuple[str, ...] = ("DEFINITELY_UNUSED", "POTENTIALLY_UNUSED", "RUNTIME_DEPENDENT", "EXTERNALLY_REFERENCED", "INTENTIONALLY_RETAINED")
FINDING_SEVERITIES: Tuple[str, ...] = ("CRITICAL", "HIGH", "MEDIUM", "LOW", "INFORMATIONAL")
FINDING_CONFIDENCES: Tuple[str, ...] = ("CONFIRMED", "HIGH_CONFIDENCE", "PROBABLE", "NEEDS_RUNTIME_VERIFICATION")
AUDIT_EXECUTION_PHASES: Tuple[str, ...] = ("PHASE_1_DISCOVERY", "PHASE_2_DEEP_INSPECTION", "PHASE_3_CROSS_REPO_ANALYSIS", "PHASE_4_ROOT_CAUSE", "PHASE_5_ASTRAL_DOMINION_REVIEW", "PHASE_6_CLASSIFICATION", "PHASE_7_ROADMAP")
AUDIT_REPORT_DELIVERABLES: Tuple[str, ...] = ("A_EXECUTIVE_SUMMARY", "B_ARCHITECTURE_OVERVIEW", "C_HIGH_PRIORITY_FINDINGS", "D_DUPLICATION_MATRIX", "E_NAMING_REPORT", "F_DEAD_CODE_REPORT", "G_ARCHITECTURE_RECOMMENDATIONS", "H_PERFORMANCE_CONCURRENCY", "I_SECURITY_RELIABILITY", "J_TESTING_GAPS", "K_REFACTORING_ROADMAP", "L_VERIFICATION_CHECKLIST", "M_AUDIT_COVERAGE_STATEMENT")

COMMON_BOILERPLATE_HEADINGS: Set[str] = {
    "daftar isi", "table of contents", "executive summary", "overview",
    "status", "identitas", "latar belakang", "background", "tujuan", "objective",
    "catatan", "notes", "kesimpulan", "checklist", "work accomplished",
    "key learnings", "learnings", "next steps", "context & problem statement",
    "considered options", "decision outcome", "pros and cons of the options",
    "referensi", "references", "panduan", "guide", "ringkasan", "summary",
    "alur eksekusi", "alur", "execution flow", "steps", "langkah", "parameter", "parameters",
    "context", "style", "tone", "audience", "response format", "example", "contoh",
}

DOC_OVERLAP_EXCLUDED_PARTS: Set[str] = {"daily", "graph", "archive"}


def normalize_xpath(xpath: str) -> str:
    """Normalize XPath by removing extraneous whitespace and standardizing quotes."""
    if not xpath:
        return ""
    xp = re.sub(r"'([^']*)'", r'"\1"', xpath)
    return re.sub(r"\s+", " ", xp).strip()


def calculate_sha256(filepath: Path) -> str:
    """Calculate SHA-256 hash of a file."""
    h = hashlib.sha256()
    try:
        with open(filepath, "rb") as f:
            while chunk := f.read(8192):
                h.update(chunk)
        return h.hexdigest()
    except OSError:
        return ""


def is_junction_or_symlink(path: Path) -> bool:
    """Cross-platform check for symlinks and Windows directory junctions."""
    if os.path.islink(path):
        return True
    is_junction = getattr(os.path, "isjunction", None)
    if callable(is_junction):
        try:
            return bool(is_junction(path))
        except OSError:
            return False
    return False


def detect_intentional_wrapper(filepath: Path, content: str) -> Optional[str]:
    """Identify thin intentional delegation wrappers (Category 7: Intentional Duplication)."""
    lines = content.splitlines()
    if len(lines) > 35:
        return None
    lower = content.lower()
    if "delegates" in lower or "wrapper" in lower or "delegasi" in lower:
        return "Thin wrapper/delegation entrypoint"
    return None


def _strip_docstring(body: List[ast.stmt]) -> List[ast.stmt]:
    if body and isinstance(body[0], ast.Expr):
        val = getattr(body[0], "value", None)
        if isinstance(val, ast.Constant) and isinstance(val.value, str):
            return body[1:]
    return body


def extract_python_ast_fingerprints(filepath: Path, content: str) -> List[Tuple[str, str, int]]:
    """
    Extract normalized AST body fingerprints for non-trivial Python functions/methods
    to detect Functional Duplication across files even when names differ.
    Returns list of (fingerprint_hash, qualified_name, line_number).
    """
    if "tests" in filepath.parts or filepath.name.startswith("test_"):
        return []
    try:
        tree = ast.parse(content, filename=str(filepath))
    except SyntaxError:
        return []

    results: List[Tuple[str, str, int]] = []
    for node in ast.walk(tree):
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        if node.name.startswith("__") and node.name.endswith("__"):
            continue
        stmts = _strip_docstring(list(node.body))
        if len(stmts) < 5:
            continue
        span = (getattr(node, "end_lineno", node.lineno) - node.lineno) + 1
        if span < 6:
            continue
        dumped = "|".join(ast.dump(stmt, include_attributes=False) for stmt in stmts)
        fp = hashlib.sha256(dumped.encode("utf-8")).hexdigest()[:16]
        results.append((fp, node.name, node.lineno))
    return results


def find_json_duplicate_keys(filepath: Path) -> List[str]:
    """Detect duplicate keys inside JSON objects (Category 4: Configuration Duplication)."""
    duplicates: List[str] = []

    def _hook(pairs: List[Tuple[str, Any]]) -> Dict[str, Any]:
        seen: Set[str] = set()
        obj: Dict[str, Any] = {}
        for k, v in pairs:
            if k in seen:
                duplicates.append(k)
            seen.add(k)
            obj[k] = v
        return obj

    try:
        raw = filepath.read_text(encoding="utf-8", errors="ignore")
        json.loads(raw, object_pairs_hook=_hook)
    except Exception:
        return []
    return sorted(set(duplicates))


def find_package_dependency_duplicates(filepath: Path) -> List[str]:
    """Detect packages declared in both dependencies and devDependencies (Category 6)."""
    if filepath.name != "package.json":
        return []
    try:
        data = json.loads(filepath.read_text(encoding="utf-8", errors="ignore"))
    except Exception:
        return []
    deps = set((data.get("dependencies") or {}).keys())
    dev_deps = set((data.get("devDependencies") or {}).keys())
    return sorted(deps & dev_deps)


def extract_markdown_metrics(filepath: Path, lines: List[str]) -> Dict[str, Any]:
    """Extract headings, H1 title, and normalized multi-line prose blocks for doc audit."""
    headings_in_file: Dict[str, List[int]] = {}
    doc_title: Optional[str] = None
    in_code_block = False
    paragraphs: List[Tuple[str, int, str]] = []
    buf: List[str] = []
    buf_start = 1

    def _flush_buf():
        if len(buf) >= 5:
            norm = re.sub(r"\s+", " ", " ".join(buf)).strip()
            if len(norm) >= 280:
                h = hashlib.sha256(norm.encode("utf-8")).hexdigest()[:16]
                paragraphs.append((h, buf_start, norm[:120]))
        buf.clear()

    for idx, line in enumerate(lines, 1):
        line_s = line.strip()
        if line_s.startswith("```") or line_s.startswith("~~~"):
            _flush_buf()
            in_code_block = not in_code_block
            continue
        if in_code_block:
            continue
        if line_s.startswith("#"):
            _flush_buf()
            if line_s.startswith("# ") and not doc_title:
                doc_title = re.sub(r"^#\s*", "", line_s).strip()
            h_text = re.sub(r"^#+\s*", "", line_s).strip()
            clean_h = re.sub(r"^[^\w\s]+", "", h_text).strip().lower()
            clean_h = re.sub(r"[:\s]+$", "", clean_h)
            if clean_h and clean_h not in COMMON_BOILERPLATE_HEADINGS and not re.match(r"^[-\|\s]+$", clean_h):
                headings_in_file.setdefault(clean_h, []).append(idx)
        elif not line_s or line_s.startswith("|") or line_s in ("---", "***"):
            _flush_buf()
        else:
            if not buf:
                buf_start = idx
            buf.append(line_s)
    _flush_buf()

    skip_overlap = (
        filepath.name.upper() == "CHANGELOG.MD"
        or bool(DOC_OVERLAP_EXCLUDED_PARTS & set(filepath.parts))
    )
    return {
        "headings_in_file": [(h, ln) for h, ln in headings_in_file.items() if len(ln) > 1],
        "doc_title": doc_title,
        "prose_blocks": [] if skip_overlap else paragraphs,
    }


def build_classifications(report: Dict[str, Any]) -> Dict[str, Any]:
    """Map findings into the 7 Redundancy Classifications."""
    return {
        "1_exact_duplication": len(report["exact_file_duplicates"]),
        "2_functional_duplication": (
            len(report["code_functional_duplicates"])
            + len(report["code_duplicate_methods_in_file"])
            + len(report["or_locator_duplicates"])
        ),
        "3_architectural_duplication": len(report["doc_duplicate_titles_across_files"]),
        "4_configuration_duplication": (
            len(report["config_duplicate_keys"]) + len(report["or_meta_mismatches"])
        ),
        "5_instruction_duplication": len(report["doc_duplicate_headings_in_file"]),
        "6_dependency_duplication": (
            len(report["code_duplicate_imports"]) + len(report["dependency_duplicates"])
        ),
        "7_intentional_duplication": len(report["intentional_duplications"]),
    }


def format_terminal_report(report: Dict[str, Any]) -> str:
    """Format an AuditEngine JSON report for terminal output."""
    reset, bold, green, yellow, red, cyan = "\033[0m", "\033[1m", "\033[32m", "\033[33m", "\033[31m", "\033[36m"
    if "error" in report:
        return f"\n{red}❌ Error: {report['error']}{reset}\n"
    bar = f"{bold}{'═' * 80}{reset}"
    lines = [
        f"\n{bar}", f"{bold}🔍 YERLY-PLAYGROUND CODE & REPOSITORY REDUNDANCY AUDIT REPORT{reset}", bar,
        f"🎯 Target Scope     : {cyan}{report['target']}{reset}",
        f"📊 Files Scanned    : {bold}{report['files_scanned']}{reset}",
        f"⚠️ Total Anomali    : {red if report['total_issues'] else green}{report['total_issues']}{reset}",
        f"📉 Redundancy Rate  : {bold}{report['redundancy_rate']}%{reset}",
        f"🛡️ Intentional (Cat7): {cyan}{len(report.get('intentional_duplications', []))}{reset}",
    ]
    if report["is_clean"]:
        lines += [
            f"🏆 Status Arsitektur: {green}{bold}🟢 PRISTINE & 100% CLEAN (Zero Redundancies!){reset}",
            f"\n{green}✅ Seluruh berkas diverifikasi DRY across 7 Redundancy Classifications.{reset}",
        ]
    else:
        lines.append(f"🏆 Status Arsitektur: {red}{bold}🔴 ACTION REQUIRED (Redundancies Detected!){reset}")
        for key, label in (
            ("exact_file_duplicates", "EXACT FILE DUPLICATES (Cat 1)"),
            ("code_functional_duplicates", "CROSS-FILE FUNCTIONAL DUPLICATES (Cat 2)"),
            ("or_locator_duplicates", "OR LOCATOR COLLISION (Cat 2)"),
            ("code_duplicate_methods_in_file", "DUPLICATE METHODS IN FILE (Cat 2)"),
            ("doc_duplicate_titles_across_files", "DUPLICATE DOC TITLES (Cat 3)"),
            ("config_duplicate_keys", "CONFIG DUPLICATE KEYS (Cat 4)"),
            ("or_meta_mismatches", "META MISMATCHES (Cat 4)"),
            ("doc_duplicate_headings_in_file", "DUPLICATE DOC HEADINGS (Cat 5)"),
            ("code_duplicate_imports", "DUPLICATE IMPORTS (Cat 6)"),
            ("dependency_duplicates", "DEPENDENCY OVERLAP (Cat 6)"),
            ("or_raw_spy_leftovers", "RAW SPY LEFTOVERS"),
            ("unsanitized_artifact_names", "UNSANITIZED ARTIFACT NAMES"),
            ("or_xml_parse_errors", "CORRUPT XML"),
            ("code_unbalanced_braces", "UNBALANCED BRACES"),
        ) + HYGIENE_REPORT_LABELS:
            val = report.get(key)
            if val:
                lines.append(f"\n{red}{bold}🚨 [{label}] ({len(val)}):{reset}")
                items = list(val.items())[:10] if isinstance(val, dict) else val[:10]
                for item in items:
                    lines.append(f"    - {item}")
    adv = report.get("advisories", {})
    if adv.get("oversized_modules"):
        lines.append(f"\n{yellow}📐 [ADVISORY: >300L Modules]: {len(adv['oversized_modules'])} file(s){reset}")
    if adv.get("doc_overlapping_blocks"):
        lines.append(f"{yellow}📝 [ADVISORY: Overlapping Prose Blocks]: {len(adv['doc_overlapping_blocks'])} group(s){reset}")
    if adv.get("external_readme_badges"):
        lines.append(f"{yellow}🏷️ [ADVISORY: External README Badges]: {len(adv['external_readme_badges'])} file(s){reset}")
    lines.append(f"{bar}\n")
    return "\n".join(lines)
