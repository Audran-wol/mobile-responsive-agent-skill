from __future__ import annotations

import argparse
import re
from dataclasses import dataclass
from pathlib import Path

EXTENSIONS = {".css", ".scss", ".sass", ".less", ".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte"}
SKIP_DIRS = {"node_modules", ".git", ".next", "dist", "build", "coverage", "vendor"}

@dataclass(frozen=True)
class Check:
    id: str
    severity: str
    pattern: re.Pattern[str]
    message: str

CHECKS = [

    Check("clipped-nav-risk", "P2", re.compile(r"(?:role=[\"']tablist|<nav)[\s\S]{0,800}(?:overflow\s*:\s*hidden|overflow-hidden)", re.I), "Navigation overflow may clip destinations; verify an intentional compact pattern."),
    Check("wide-table-risk", "P2", re.compile(r"<table[\s\S]{0,1200}(?:min-width|whitespace-nowrap|w-max)|(?:min-width\s*:\s*[7-9]\d\dpx)[\s\S]{0,400}<table", re.I), "Wide table needs task classification, column priority, and contained mobile behavior."),
    Check("icon-button-name-risk", "P3", re.compile(r"<button[^>]*>\s*(?:<svg|<[^>]+Icon)\b", re.I), "Icon-only button may need an accessible name and visible label when meaning is ambiguous."),
    Check("card-nesting-risk", "P3", re.compile(r"(?:card|rounded[^\"']*border)[\s\S]{0,500}(?:card|rounded[^\"']*border)", re.I), "Nested card-like surfaces can create clutter and waste compact space."),
    Check("zoom-disabled", "P1", re.compile(r"(?:user-scalable\s*=\s*no|maximum-scale\s*=\s*1(?:\.0+)?)", re.I), "Viewport metadata appears to restrict zoom."),
    Check("global-overflow-mask", "P1", re.compile(r"(?:html|body|:root)[^{}]*\{[^{}]*overflow-x\s*:\s*hidden", re.I | re.S), "Global overflow-x:hidden may conceal responsive defects."),
    Check("tailwind-overflow-mask", "P2", re.compile(r"\boverflow-x-hidden\b"), "overflow-x-hidden may be masking a source overflow; inspect the exact component."),
    Check("classic-full-vh", "P2", re.compile(r"(?:height|min-height)\s*:\s*100vh\b|\bh-screen\b"), "Full mobile shells using classic 100vh/h-screen can conflict with dynamic browser chrome."),
    Check("large-fixed-width", "P2", re.compile(r"(?:width|min-width)\s*:\s*(?:[4-9]\d\d|\d{4,})px\b|\b(?:w|min-w)-\[(?:[4-9]\d\d|\d{4,})px\]"), "Large fixed width may exceed compact containers."),
    Check("fixed-height-text-risk", "P3", re.compile(r"(?:height)\s*:\s*(?:[1-9]\d?|1\d\d)px\b|\bh-\[(?:[1-9]\d?|1\d\d)px\]"), "Fixed height can clip variable text, validation, or zoomed content."),
    Check("nowrap-risk", "P3", re.compile(r"white-space\s*:\s*nowrap|\bwhitespace-nowrap\b"), "No-wrap content can overflow or force cramped controls on mobile."),
    Check("hover-only-handler", "P2", re.compile(r"onMouseEnter\s*=|onMouseOver\s*="), "Mouse-hover behavior needs tap/click and keyboard equivalents."),
    Check("css-order", "P3", re.compile(r"(?:^|[;{\s])order\s*:\s*-?\d+|\border-(?:first|last|\d+)\b"), "Visual order can diverge from DOM reading and focus order."),
    Check("fixed-bottom", "P2", re.compile(r"position\s*:\s*fixed[\s\S]{0,180}(?:bottom|inset-block-end)\s*:\s*0|\bfixed\b[^\n\"]{0,100}\bbottom-0\b"), "Fixed bottom UI needs safe-area, keyboard, focus, and content-space handling."),
    Check("absolute-layout", "P3", re.compile(r"position\s*:\s*absolute|\babsolute\b"), "Absolute positioning is fragile when used for primary responsive layout; verify content extremes."),
    Check("window-width-layout", "P2", re.compile(r"window\.innerWidth|matchMedia\("), "JavaScript viewport branching may be unnecessary or fragile; prefer CSS for layout when possible."),
    Check("duplicate-hidden-tree", "P3", re.compile(r"\bhidden\b[^\n\"]{0,120}\b(?:sm|md|lg):(?:block|flex|grid)\b|\b(?:sm|md|lg):hidden\b"), "Responsive hide/show pairs may duplicate full UI trees; inspect state, semantics, and bundle cost."),
    Check("tiny-target", "P3", re.compile(r"\b(?:h|w)-(?:4|5|6|7|8)\b"), "Small explicit dimensions on interactive controls may create undersized touch targets."),
]


def iter_files(root: Path):
    if root.is_file():
        if root.suffix.lower() in EXTENSIONS:
            yield root
        return
    for path in root.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in EXTENSIONS:
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        yield path


def line_number(text: str, index: int) -> int:
    return text.count("\n", 0, index) + 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Heuristic mobile responsive risk scanner")
    parser.add_argument("path", nargs="?", default=".", help="File or directory to scan")
    parser.add_argument("--fail-on", choices=["P1", "P2", "P3", "none"], default="none")
    args = parser.parse_args()

    root = Path(args.path).resolve()
    findings = []

    for path in iter_files(root):
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for check in CHECKS:
            for match in check.pattern.finditer(text):
                findings.append((check.severity, check.id, path, line_number(text, match.start()), check.message))

    rank = {"P1": 1, "P2": 2, "P3": 3}
    findings.sort(key=lambda item: (rank[item[0]], str(item[2]), item[3], item[1]))

    if not findings:
        print("No known static responsive risk patterns found.")
        print("This does not replace rendered mobile testing.")
        return 0

    print(f"Responsive risk findings: {len(findings)}")
    for severity, check_id, path, line, message in findings:
        try:
            shown = path.relative_to(root if root.is_dir() else root.parent)
        except ValueError:
            shown = path
        print(f"{severity} {shown}:{line} [{check_id}] {message}")

    print("\nThese findings are heuristic. Inspect rendered behavior before changing code.")

    if args.fail_on == "none":
        return 0
    threshold = rank[args.fail_on]
    return 1 if any(rank[f[0]] <= threshold for f in findings) else 0


if __name__ == "__main__":
    raise SystemExit(main())
