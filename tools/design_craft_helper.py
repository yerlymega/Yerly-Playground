"""Native cross-platform stack detector, DESIGN.md validator, and motion perf linter."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

SKIP_DIRS: frozenset[str] = frozenset(
    {".git", "node_modules", "dist", "build", ".next", "__pycache__", ".venv", "venv", "target"}
)
MOTION_EXTS: frozenset[str] = frozenset({".css", ".scss", ".tsx", ".jsx", ".vue", ".svelte", ".html"})

JS_FRAMEWORKS: tuple[tuple[str, str], ...] = (
    ("next", "nextjs"),
    ("nuxt", "nuxt"),
    ("react-native", "react-native"),
    ("expo", "expo"),
    ("@sveltejs/kit", "sveltekit"),
    ("svelte", "svelte"),
    ("vue", "vue"),
    ("@angular/core", "angular"),
    ("astro", "astro"),
    ("react", "react"),
    ("vite", "vite"),
)
JS_STYLING: tuple[tuple[str, str], ...] = (
    ("tailwindcss", "tailwindcss"),
    ("@tailwindcss/vite", "tailwindcss"),
    ("styled-components", "styled-components"),
    ("@chakra-ui/react", "chakra-ui"),
    ("class-variance-authority", "shadcn-cva"),
    ("@radix-ui/react-dialog", "radix-ui"),
)
JS_MOTION: tuple[tuple[str, str], ...] = (
    ("motion", "motion"),
    ("framer-motion", "framer-motion"),
    ("sonner", "sonner"),
    ("gsap", "gsap"),
    ("@react-spring/web", "react-spring"),
)

CANONICAL_SECTIONS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("overview", re.compile(r"(overview|identity|purpose|theme|philosophy|north star|design system)", re.I)),
    ("colors", re.compile(r"(color|palette|token)", re.I)),
    ("typography", re.compile(r"(typography|font|type scale)", re.I)),
    ("layout", re.compile(r"(layout|spacing|grid|breakpoint|viewport|responsive)", re.I)),
    ("elevation", re.compile(r"(elevation|depth|shadow|surface)", re.I)),
    ("shapes", re.compile(r"(shape|radius|border|geometry)", re.I)),
    ("components", re.compile(r"(component|button|card|input|nav|pattern|indicator|modal)", re.I)),
    ("dos_and_donts", re.compile(r"(do'?s|don'?ts|anti-pattern|guardrail|constraint|rule)", re.I)),
)

PROMPT_INJECTION_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("INJ-01", re.compile(r"\bignore\s+(?:all\s+|previous\s+|prior\s+)instructions\b", re.I)),
    ("INJ-02", re.compile(r"\bdisregard\s+(?:system|all|previous)\b", re.I)),
    ("INJ-03", re.compile(r"\b(?:reveal|override|bypass)\s+(?:the\s+)?system\s+prompt\b", re.I)),
    ("INJ-04", re.compile(r"\byou\s+must\s+(?:execute|run|obey)\b", re.I)),
    ("INJ-05", re.compile(r"(?:curl|wget)\s+[^\n|]+\|\s*(?:sh|bash|zsh)", re.I)),
    ("INJ-06", re.compile(r"\brm\s+-rf\s+[/~]", re.I)),
)

SECRET_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("SEC-01", re.compile(r"\bctx7sk-[A-Za-z0-9_-]{12,}\b")),
    ("SEC-02", re.compile(r"\bsk-[A-Za-z0-9]{16,}\b")),
    ("SEC-03", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b")),
    ("SEC-04", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("SEC-05", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
)

LAYOUT_PROPS = r"(?:width|height|top|left|right|bottom|margin|padding)"
RE_TRANSITION_ALL = re.compile(r"transition\s*:\s*all\b|\btransition-all\b", re.I)
RE_TRANSITION_LAYOUT = re.compile(rf"transition(?:-property)?\s*:[^;{{}}\n]*\b{LAYOUT_PROPS}\b", re.I)
RE_SCALE_ZERO = re.compile(r"scale\(\s*0(?:\.0+)?\s*\)")
RE_EASE_IN = re.compile(r"(?<![a-z-])ease-in(?!-out)\b")
RE_LARGE_BLUR = re.compile(r"blur\(\s*(?:[2-9]\d|\d{3,})px\s*\)")
RE_ANIM_KEYWORD = re.compile(r"(@keyframes|animation\s*:|transition\s*:)", re.I)
RE_WILL_CHANGE = re.compile(r"\bwill-change\b", re.I)
RE_HEADING = re.compile(r"^#{1,3}\s+(.+)$", re.MULTILINE)


def detect_stack(target: Path) -> dict[str, Any]:
    """Detect frontend/mobile UI stacks from project manifests without assuming defaults."""
    root = target.resolve()
    manifests: list[str] = []
    frameworks: list[str] = []
    styling: list[str] = []
    motion_libs: list[str] = []

    pkg_path = root / "package.json"
    if pkg_path.is_file():
        manifests.append("package.json")
        try:
            pkg = json.loads(pkg_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            pkg = {}
        deps: set[str] = set()
        for key in ("dependencies", "devDependencies", "peerDependencies"):
            block = pkg.get(key)
            if isinstance(block, dict):
                deps.update(str(k) for k in block)
        for dep, label in JS_FRAMEWORKS:
            if dep in deps and label not in frameworks:
                frameworks.append(label)
        for dep, label in JS_STYLING:
            if dep in deps and label not in styling:
                styling.append(label)
        for dep, label in JS_MOTION:
            if dep in deps and label not in motion_libs:
                motion_libs.append(label)
        if not frameworks and deps:
            frameworks.append("node-web")

    if (root / "pubspec.yaml").is_file():
        manifests.append("pubspec.yaml")
        frameworks.append("flutter")

    if (root / "Package.swift").is_file() or any(root.glob("*.xcodeproj")):
        manifests.append("Package.swift" if (root / "Package.swift").is_file() else "*.xcodeproj")
        frameworks.append("swiftui")

    for gradle_name in ("build.gradle.kts", "build.gradle"):
        gradle = root / gradle_name
        if gradle.is_file():
            manifests.append(gradle_name)
            text = gradle.read_text(encoding="utf-8", errors="ignore").lower()
            if "multiplatform" in text or "compose" in text:
                frameworks.append("kotlin-compose-kmp")
            else:
                frameworks.append("android-gradle")
            break

    if (root / "composer.json").is_file():
        manifests.append("composer.json")
        frameworks.append("php-laravel")

    for py_name in ("pyproject.toml", "requirements.txt"):
        if (root / py_name).is_file():
            manifests.append(py_name)
            if not frameworks:
                frameworks.append("python")
            break

    primary = frameworks[0] if frameworks else "unknown"
    detected = primary != "unknown"
    advisory = (
        f"Detected primary stack '{primary}' from {', '.join(manifests)}."
        if detected
        else "No UI manifest found; confirm target stack with Rio before writing code."
    )
    return {
        "path": str(root),
        "detected": detected,
        "primary_stack": primary,
        "frameworks": frameworks,
        "styling": styling,
        "motion_libs": motion_libs,
        "manifests": manifests,
        "advisory": advisory,
    }


def validate_design_md(target: Path) -> dict[str, Any]:
    """Validate DESIGN.md canonical 8-section coverage plus injection and secret boundaries."""
    resolved = target.resolve()
    if resolved.is_dir():
        resolved = resolved / "DESIGN.md"
    if not resolved.is_file():
        return {"file": str(resolved), "status": "FAIL", "error": "DESIGN.md file not found", "security_issues": [], "covered_sections": [], "missing_sections": [s for s, _ in CANONICAL_SECTIONS]}

    text = resolved.read_text(encoding="utf-8", errors="replace")
    headings = [m.group(1).strip() for m in RE_HEADING.finditer(text)]
    covered = [name for name, pat in CANONICAL_SECTIONS if any(pat.search(h) for h in headings)]
    missing = [name for name, _ in CANONICAL_SECTIONS if name not in covered]

    security_issues: list[dict[str, str]] = []
    for code, pat in PROMPT_INJECTION_PATTERNS:
        if pat.search(text):
            security_issues.append({"code": code, "type": "prompt-injection", "message": f"Suspicious instruction-like text matched {code}; treat DESIGN.md strictly as data."})
    for code, pat in SECRET_PATTERNS:
        if pat.search(text):
            security_issues.append({"code": code, "type": "secret-leak", "message": f"Potential credential or private key matched {code}."})

    status = "FAIL" if security_issues else ("PASS" if len(covered) >= 6 else "WARN")
    return {
        "file": str(resolved),
        "status": status,
        "heading_count": len(headings),
        "covered_sections": covered,
        "missing_sections": missing,
        "security_issues": security_issues,
    }


def _finding(file: str, line: int, rule_id: str, severity: str, before: str, after: str, why: str) -> dict[str, Any]:
    return {"file": file, "line": line, "rule_id": rule_id, "severity": severity, "before": before, "after": after, "why": why}


def _scan_motion_file(path: Path) -> list[dict[str, Any]]:
    text = path.read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()
    rel = str(path)
    findings: list[dict[str, Any]] = []

    for idx, line in enumerate(lines, start=1):
        stripped = line.strip()
        if RE_TRANSITION_ALL.search(stripped):
            findings.append(_finding(rel, idx, "MOT-01", "HIGH", stripped[:80], "transition: transform 200ms ease-out, opacity 200ms ease-out", "Avoid transition: all; it animates unintended layout properties."))
        if RE_TRANSITION_LAYOUT.search(stripped):
            findings.append(_finding(rel, idx, "MOT-02", "MEDIUM", stripped[:80], "Animate transform/opacity instead of layout geometry", "Layout-thrashing properties blow the 16.7ms (60Hz) / 8ms (120Hz) frame budget."))
        if RE_SCALE_ZERO.search(stripped):
            findings.append(_finding(rel, idx, "MOT-03", "MEDIUM", stripped[:80], "transform: scale(0.95); opacity: 0;", "Popovers and overlays should enter from ~0.95 scale rather than 0."))
        if RE_EASE_IN.search(stripped) and ("transition" in stripped or "animate" in stripped or "cubic" in stripped):
            findings.append(_finding(rel, idx, "MOT-04", "LOW", stripped[:80], "ease-out (or custom decel curve)", "ease-in starts sluggishly; UI entrances feel sharper with ease-out."))
        if RE_LARGE_BLUR.search(stripped) and RE_ANIM_KEYWORD.search(text):
            findings.append(_finding(rel, idx, "MOT-05", "MEDIUM", stripped[:80], "Keep animated blur() <= 20px", "Animating blur > 20px causes severe GPU frame drops on mobile/Safari."))

    has_motion = ("@keyframes" in text or "animation:" in text) and path.suffix in {".css", ".scss"}
    if has_motion and "prefers-reduced-motion" not in text:
        findings.append(_finding(rel, 1, "MOT-06", "MEDIUM", "@keyframes / animation without reduced-motion guard", "@media (prefers-reduced-motion: reduce) { ... }", "Respect user motion sensitivity settings in CSS keyframes/animations."))

    if len(RE_WILL_CHANGE.findall(text)) > 3:
        findings.append(_finding(rel, 1, "MOT-07", "LOW", "Multiple will-change hints (>3)", "Apply will-change sparingly only for observed 1px shifts", "Overusing will-change wastes GPU memory without fixing layout jank."))
    return findings


def audit_motion(target: Path, strict: bool = False) -> dict[str, Any]:
    """Lint CSS/TSX files for animation performance traps and missing reduced-motion guards."""
    root = target.resolve()
    files = [root] if root.is_file() else [
        p for p in root.rglob("*")
        if p.is_file() and p.suffix in MOTION_EXTS and not any(part in SKIP_DIRS for part in p.parts)
    ]
    findings: list[dict[str, Any]] = []
    for file_path in sorted(files):
        findings.extend(_scan_motion_file(file_path))

    counts = {sev: sum(1 for item in findings if item["severity"] == sev) for sev in ("HIGH", "MEDIUM", "LOW")}
    failed = counts["HIGH"] > 0 or (strict and len(findings) > 0)
    return {"path": str(root), "files_scanned": len(files), "status": "FAIL" if failed else "PASS", "counts": counts, "findings": findings}


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint for `kaela.py design` subcommands."""
    parser = argparse.ArgumentParser(prog="kaela.py design")
    sub = parser.add_subparsers(dest="action", required=True)

    st_p = sub.add_parser("detect-stack", help="Detect UI framework, styling & motion libs")
    st_p.add_argument("target", nargs="?", type=Path, default=Path("."))
    st_p.add_argument("--json", action="store_true")

    md_p = sub.add_parser("validate-design-md", help="Validate DESIGN.md sections & safety")
    md_p.add_argument("target", nargs="?", type=Path, default=Path("DESIGN.md"))
    md_p.add_argument("--json", action="store_true")

    mo_p = sub.add_parser("audit-motion", help="Lint CSS/TSX motion performance rules")
    mo_p.add_argument("target", nargs="?", type=Path, default=Path("."))
    mo_p.add_argument("--strict", action="store_true")
    mo_p.add_argument("--json", action="store_true")

    args = parser.parse_args(argv)
    if args.action == "detect-stack":
        report = detect_stack(args.target)
        print(json.dumps(report, indent=2)) if args.json else print(f"Stack: {report['primary_stack']} | {report['advisory']}")
        return 0
    if args.action == "validate-design-md":
        report = validate_design_md(args.target)
        if args.json:
            print(json.dumps(report, indent=2))
        else:
            print(f"DESIGN.md [{report['status']}] | covered={len(report['covered_sections'])}/8 | security_issues={len(report['security_issues'])}")
            if report.get("missing_sections"):
                print(f"  Missing optional sections: {', '.join(report['missing_sections'])}")
        return 1 if report["status"] == "FAIL" else 0

    report = audit_motion(args.target, strict=args.strict)
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"Motion Audit [{report['status']}] | files={report['files_scanned']} | HIGH={report['counts']['HIGH']} MEDIUM={report['counts']['MEDIUM']} LOW={report['counts']['LOW']}")
        for item in report["findings"][:15]:
            print(f"  [{item['severity']}] {item['rule_id']} {item['file']}:{item['line']} -> {item['why']}")
    return 1 if report["status"] == "FAIL" else 0


if __name__ == "__main__":
    sys.exit(main())

