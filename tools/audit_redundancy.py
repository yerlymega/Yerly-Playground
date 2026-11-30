#!/usr/bin/env python3
"""
Master Redundancy & Code Hygiene Audit Engine (audit_redundancy.py)
Author: Kaela Kovalskia (Ela 🌸) for Rio
Platform: Universal Cross-Platform (macOS, Linux, Windows)
Python: 3.8+ Standard Library Only (Zero Pip Dependencies)
"""

import argparse
import json
import os
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any, Dict, List, Tuple

try:
    from tools.audit_analyzers import (
        COMMON_BOILERPLATE_HEADINGS, SKIP_DIRS, build_classifications, calculate_sha256,
        detect_intentional_wrapper, extract_markdown_metrics, extract_python_ast_fingerprints,
        find_json_duplicate_keys, find_package_dependency_duplicates, format_terminal_report,
        is_junction_or_symlink, normalize_xpath,
    )
    from tools.audit_hygiene import HYGIENE_ISSUE_KEYS, run_hygiene_audit
except ImportError:
    from audit_analyzers import (  # type: ignore
        COMMON_BOILERPLATE_HEADINGS, SKIP_DIRS, build_classifications, calculate_sha256,
        detect_intentional_wrapper, extract_markdown_metrics, extract_python_ast_fingerprints,
        find_json_duplicate_keys, find_package_dependency_duplicates, format_terminal_report,
        is_junction_or_symlink, normalize_xpath,
    )
    from audit_hygiene import HYGIENE_ISSUE_KEYS, run_hygiene_audit  # type: ignore

CODE_SUFFIXES = (".groovy", ".java", ".cs", ".py", ".js", ".ts")


class AuditEngine:
    def __init__(self, target_path: Path, audit_type: str = "auto"):
        self.target_path = target_path.resolve()
        self.audit_type = audit_type
        self.files_scanned = 0
        self.exact_file_duplicates: Dict[str, List[Path]] = {}
        self.or_locator_duplicates: Dict[str, List[Tuple[Path, str, str]]] = {}
        self.or_raw_spy_leftovers: List[Path] = []
        self.or_meta_mismatches: List[Tuple[Path, str, str]] = []
        self.unsanitized_artifact_names: List[Tuple[Path, str]] = []
        self.or_xml_parse_errors: List[Tuple[Path, str]] = []
        self.code_duplicate_methods_in_file: Dict[Path, List[Tuple[str, List[int]]]] = {}
        self.code_duplicate_imports: Dict[Path, List[str]] = {}
        self.code_unbalanced_braces: List[Tuple[Path, int]] = []
        self.code_functional_duplicates: Dict[str, List[Tuple[Path, str, int]]] = {}
        self.config_duplicate_keys: Dict[Path, List[str]] = {}
        self.dependency_duplicates: Dict[Path, List[str]] = {}
        self.doc_duplicate_headings_in_file: Dict[Path, List[Tuple[str, List[int]]]] = {}
        self.doc_duplicate_titles_across_files: Dict[str, List[Path]] = {}
        self.doc_overlapping_blocks: Dict[str, List[Tuple[Path, int, str]]] = {}
        self.intentional_duplications: List[Tuple[Path, str]] = []
        self.oversized_modules: List[Tuple[Path, int]] = []
        self.hygiene_report: Dict[str, Any] = {}

    def run(self) -> Dict[str, Any]:
        if not self.target_path.exists():
            return {"error": f"Target path does not exist: {self.target_path}"}
        if self.target_path.is_file():
            self.files_scanned = 1
            self._inspect_file(self.target_path)
            self.hygiene_report = run_hygiene_audit([self.target_path], self.audit_type)
        else:
            self._audit_directory(self.target_path)
        return self._compile_report()

    def _audit_directory(self, dirpath: Path) -> None:
        all_files: List[Path] = []
        for root, dirs, files in os.walk(dirpath):
            root_path = Path(root)
            kept_dirs: List[str] = []
            for d in dirs:
                d_path = root_path / d
                if is_junction_or_symlink(d_path) or d == ".agents":
                    self.intentional_duplications.append((d_path, "Intentional symlink/junction or compatibility mirror"))
                    continue
                if d not in SKIP_DIRS:
                    kept_dirs.append(d)
            dirs[:] = kept_dirs
            for f in files:
                if f.startswith("."):
                    continue
                f_path = root_path / f
                if is_junction_or_symlink(f_path):
                    self.intentional_duplications.append((f_path, "Intentional file symlink"))
                    continue
                all_files.append(f_path)
            for d in kept_dirs:
                self._audit_folder_meta(root_path, d)

        self.files_scanned = len(all_files)
        hashes: Dict[str, List[Path]] = {}
        for f in all_files:
            if f.is_file():
                h = calculate_sha256(f)
                if h:
                    hashes.setdefault(h, []).append(f)
                self._inspect_file(f)
        self.exact_file_duplicates = {h: fl for h, fl in hashes.items() if len(fl) > 1}
        self.hygiene_report = run_hygiene_audit(all_files, self.audit_type)

    def _audit_folder_meta(self, root_path: Path, folder_name: str) -> None:
        folder_path = root_path / folder_name
        bad = [c for c in ("'", '"', "$", "`") if c in folder_name]
        if bad:
            self.unsanitized_artifact_names.append((folder_path, "".join(bad)))
        meta_file = root_path / f"{folder_name}.meta"
        if meta_file.exists():
            try:
                name_tag = ET.parse(meta_file).find("name")
                if name_tag is not None and name_tag.text and name_tag.text != folder_name:
                    self.or_meta_mismatches.append((meta_file, name_tag.text, folder_name))
            except Exception:
                pass

    def _inspect_file(self, filepath: Path) -> None:
        suffix = filepath.suffix.lower()
        if suffix in (".tc", ".rs", ".groovy"):
            bad = [c for c in ("'", '"', "$", "`") if c in filepath.name]
            if bad:
                self.unsanitized_artifact_names.append((filepath, "".join(bad)))
        if suffix == ".rs" and self.audit_type in ("auto", "or", "all"):
            self._audit_rs_file(filepath)
        elif suffix in CODE_SUFFIXES and self.audit_type in ("auto", "code", "all"):
            self._audit_code_file(filepath)
        elif suffix == ".md" and self.audit_type in ("auto", "docs", "all"):
            self._audit_markdown_file(filepath)
        elif suffix == ".json" and self.audit_type in ("auto", "all"):
            dup_keys = find_json_duplicate_keys(filepath)
            if dup_keys:
                self.config_duplicate_keys[filepath] = dup_keys
            dep_dups = find_package_dependency_duplicates(filepath)
            if dep_dups:
                self.dependency_duplicates[filepath] = dep_dups

    def _audit_rs_file(self, filepath: Path) -> None:
        if re.match(r"^(android\.view\.|android\.widget\.|ViewGroup|TextView|Button)\.rs$", filepath.name, re.I) or \
           re.match(r"^(android\.view\.|android\.widget\.)[^\.]+\.rs$", filepath.name, re.I):
            self.or_raw_spy_leftovers.append(filepath)
        try:
            root = ET.parse(filepath).getroot()
            loc_tag, strat_tag = root.find("locator"), root.find("locatorStrategy")
            if loc_tag is not None and loc_tag.text:
                raw_loc = loc_tag.text.strip()
                strat = strat_tag.text.strip() if strat_tag is not None and strat_tag.text else "XPATH"
                self.or_locator_duplicates.setdefault(f"[{strat}] {normalize_xpath(raw_loc)}", []).append((filepath, raw_loc, strat))
        except Exception as e:
            self.or_xml_parse_errors.append((filepath, str(e)))

    def _audit_code_file(self, filepath: Path) -> None:
        try:
            content = filepath.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            return
        lines = content.splitlines()
        suffix = filepath.suffix.lower()
        if len(lines) > 300 and not any(x in filepath.parts for x in ("tests", "graph", "Catalogs")) and not filepath.name.startswith("test_") and not filepath.name.endswith("Catalog.cs"):
            self.oversized_modules.append((filepath, len(lines)))
        wrapper_reason = detect_intentional_wrapper(filepath, content)
        if wrapper_reason:
            self.intentional_duplications.append((filepath, wrapper_reason))
        if suffix in (".groovy", ".java", ".cs") and content.count("{") != content.count("}"):
            self.code_unbalanced_braces.append((filepath, content.count("{") - content.count("}")))

        imports_seen, dup_imports = set(), []
        for line in lines:
            s = line.strip()
            if s.startswith("import ") and not s.startswith("import static"):
                (dup_imports.append(s) if s in imports_seen else imports_seen.add(s))
        if dup_imports:
            self.code_duplicate_imports[filepath] = dup_imports

        if suffix == ".py":
            for fp, fn_name, ln in extract_python_ast_fingerprints(filepath, content):
                self.code_functional_duplicates.setdefault(fp, []).append((filepath, fn_name, ln))

        self._scan_duplicate_methods(filepath, suffix, lines)

    def _scan_duplicate_methods(self, filepath: Path, suffix: str, lines: List[str]) -> None:
        if suffix == ".cs":
            pat = re.compile(r"^\s*(?:(?:public|private|protected|internal|static|async|override|virtual|sealed|partial|extern)\s+)+(?:\([^)]+\)|[a-zA-Z0-9_<>\[\],\.\?]+(?:<[^>]+>)?)\s+([a-zA-Z0-9_]+)\s*\(")
        elif suffix in (".groovy", ".java"):
            pat = re.compile(r"^\s*(?:(?:public|private|protected|static|final|synchronized|abstract|default)\s+)*(?:def|(?!return\b|throw\b|new\b)[a-zA-Z0-9_<>\[\]]+)\s+([a-zA-Z0-9_]+)\s*\([^)]*\)\s*\{?")
        elif suffix == ".py":
            pat = re.compile(r"^\s*def\s+([a-zA-Z0-9_]+)\s*\(")
        else:
            pat = re.compile(r"^\s*(?:export\s+)?(?:async\s+)?function\s+([a-zA-Z0-9_]+)\s*\(|^\s*(?:export\s+)?(?:const|let|var)\s+([a-zA-Z0-9_]+)\s*=\s*(?:async\s*)?(?:\([^)]*\)|[a-zA-Z0-9_]+)\s*=>")
        cls_pat = re.compile(r"\b(?:class|struct|record|interface)\s+([A-Za-z0-9_]+)") if suffix == ".cs" else None
        methods, current_class = {}, ""
        skip_names = ("if", "for", "while", "switch", "catch", "elif", "with", "return", "throw", "new", "await", "static", "async")
        for idx, line in enumerate(lines, 1):
            clean = line.strip()
            if clean.startswith(("//", "#", "*")):
                continue
            if cls_pat and (cm := cls_pat.search(clean)):
                current_class = cm.group(1)
            if (m := pat.match(line)):
                name = m.group(1) or (m.group(2) if m.lastindex and m.lastindex >= 2 else None)
                if name and name not in skip_names:
                    methods.setdefault(f"{current_class}.{name}" if suffix == ".cs" and current_class else name, []).append(idx)
        dups = [(n, ln) for n, ln in methods.items() if len(ln) > 1 and n.split(".")[-1] not in ("__init__", "constructor")]
        if dups:
            self.code_duplicate_methods_in_file[filepath] = dups

    def _audit_markdown_file(self, filepath: Path) -> None:
        try:
            lines = filepath.read_text(encoding="utf-8", errors="ignore").splitlines()
        except OSError:
            return
        metrics = extract_markdown_metrics(filepath, lines)
        if metrics["headings_in_file"]:
            self.doc_duplicate_headings_in_file[filepath] = metrics["headings_in_file"]
        title = metrics["doc_title"]
        if title and len(title) > 10:
            clean_title = re.sub(r"^[^\w\s]+", "", title).strip().lower()
            if clean_title not in COMMON_BOILERPLATE_HEADINGS:
                self.doc_duplicate_titles_across_files.setdefault(title, []).append(filepath)
        for bh, ln, preview in metrics["prose_blocks"]:
            self.doc_overlapping_blocks.setdefault(bh, []).append((filepath, ln, preview))

    def _compile_report(self) -> Dict[str, Any]:
        or_dups = {k: v for k, v in self.or_locator_duplicates.items() if len(v) > 1}
        doc_titles = {k: v for k, v in self.doc_duplicate_titles_across_files.items() if len(v) > 1}
        func_dups = {
            k: v for k, v in self.code_functional_duplicates.items()
            if len({p for p, _, _ in v}) > 1
        }
        doc_overlaps = {
            k: v for k, v in self.doc_overlapping_blocks.items()
            if len({p for p, _, _ in v}) > 1
        }
        report = {
            "target": str(self.target_path),
            "files_scanned": self.files_scanned,
            "exact_file_duplicates": {k: [str(p) for p in v] for k, v in self.exact_file_duplicates.items()},
            "or_locator_duplicates": {k: [(str(p), l, s) for p, l, s in v] for k, v in or_dups.items()},
            "or_raw_spy_leftovers": [str(p) for p in self.or_raw_spy_leftovers],
            "or_meta_mismatches": [(str(p), o, n) for p, o, n in self.or_meta_mismatches],
            "unsanitized_artifact_names": [(str(p), b) for p, b in self.unsanitized_artifact_names],
            "or_xml_parse_errors": [(str(p), e) for p, e in self.or_xml_parse_errors],
            "code_duplicate_methods_in_file": {str(k): v for k, v in self.code_duplicate_methods_in_file.items()},
            "code_functional_duplicates": {k: [(str(p), fn, ln) for p, fn, ln in v] for k, v in func_dups.items()},
            "code_duplicate_imports": {str(k): v for k, v in self.code_duplicate_imports.items()},
            "code_unbalanced_braces": [(str(p), d) for p, d in self.code_unbalanced_braces],
            "config_duplicate_keys": {str(k): v for k, v in self.config_duplicate_keys.items()},
            "dependency_duplicates": {str(k): v for k, v in self.dependency_duplicates.items()},
            "doc_duplicate_headings_in_file": {str(k): v for k, v in self.doc_duplicate_headings_in_file.items()},
            "doc_duplicate_titles_across_files": {k: [str(p) for p in v] for k, v in doc_titles.items()},
            "intentional_duplications": [(str(p), r) for p, r in self.intentional_duplications],
            "advisories": {
                "doc_overlapping_blocks": {k: [(str(p), ln, pv) for p, ln, pv in v] for k, v in doc_overlaps.items()},
                "oversized_modules": [(str(p), lc) for p, lc in self.oversized_modules],
                "external_readme_badges": self.hygiene_report.get("external_readme_badges", {}),
            },
        }
        for h_key in HYGIENE_ISSUE_KEYS:
            default_val: Any = [] if h_key.startswith("katalon_") else {}
            report[h_key] = self.hygiene_report.get(h_key, default_val)
        core_keys = (
            "exact_file_duplicates", "or_locator_duplicates", "or_raw_spy_leftovers",
            "or_meta_mismatches", "unsanitized_artifact_names", "or_xml_parse_errors",
            "code_duplicate_methods_in_file", "code_functional_duplicates", "code_duplicate_imports",
            "code_unbalanced_braces", "config_duplicate_keys", "dependency_duplicates",
            "doc_duplicate_headings_in_file", "doc_duplicate_titles_across_files",
        )
        total_issues = sum(len(report[k]) for k in core_keys + HYGIENE_ISSUE_KEYS)
        report["total_issues"] = total_issues
        report["redundancy_rate"] = round((total_issues / self.files_scanned) * 100, 2) if self.files_scanned else 0.0
        report["is_clean"] = total_issues == 0
        report["classifications"] = build_classifications(report)
        return report


def main() -> None:
    parser = argparse.ArgumentParser(description="Yerly-Playground Code & Repository Redundancy Audit Engine")
    parser.add_argument("path", nargs="?", default=".", help="Target file or directory to audit")
    parser.add_argument("--type", "-t", choices=["auto", "or", "code", "docs", "all"], default="auto")
    parser.add_argument("--json", action="store_true", help="Output results in JSON format")
    args = parser.parse_args()
    report = AuditEngine(Path(args.path), args.type).run()
    print(json.dumps(report, indent=2) if args.json else format_terminal_report(report))
    sys.exit(0 if report.get("is_clean", False) else 1)

if __name__ == "__main__": main()
