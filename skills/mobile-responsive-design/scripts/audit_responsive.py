from __future__ import annotations

import argparse
import json
import re
from dataclasses import dataclass
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parents[1]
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
    # ponytail: tightened to 3+ nested surfaces that each pair background + border + padding.
    # Cheap rounded/border divs no longer trip this. Deepen the window if false positives return.
    Check("card-nesting-risk", "P3", re.compile(r"(?:class(?:Name)?=[\"'][^\"']*\bbg-[^\"']*\bborder[^\"']*\bp[xytrbl]?-[^\"']*[\"'][\s\S]{0,300}){3}", re.I), "Three or more nested background+border+padding surfaces; flatten to reduce compact clutter."),
    Check("zoom-disabled", "P1", re.compile(r"(?:user-scalable\s*=\s*no|maximum-scale\s*=\s*1(?:\.0+)?)", re.I), "Viewport metadata appears to restrict zoom."),
    Check("global-overflow-mask", "P1", re.compile(r"(?:html|body|:root)[^{}]*\{[^{}]*overflow-x\s*:\s*hidden", re.I | re.S), "Global overflow-x:hidden may conceal responsive defects."),
    # ponytail: only flag overflow-x-hidden when it sits on the root tag or a full-height shell
    # class list, not on inner tab/scroll wrappers where it is a legitimate scoped clip.
    Check("root-overflow-mask", "P2", re.compile(r"<(?:body|html)\b[^>]*\boverflow-x-hidden\b|(?:min-h-screen|min-h-dvh|h-screen|h-dvh)[^\"']{0,80}\boverflow-x-hidden\b|\boverflow-x-hidden\b[^\"']{0,80}(?:min-h-screen|min-h-dvh|h-screen|h-dvh)", re.I), "overflow-x-hidden on the root/full-height shell can hide real page overflow; scope it or fix the source."),
    Check("classic-full-vh", "P2", re.compile(r"(?:height|min-height)\s*:\s*100vh\b|\bh-screen\b"), "Full mobile shells using classic 100vh/h-screen can conflict with dynamic browser chrome."),
    # ponytail: max-w-* is a cap (shrinks fine), not a fixed width. Only w-[..px]/min-w-[..px]
    # and CSS width/min-width are flagged; max-width and max-w-* are excluded by boundary guards.
    Check("large-fixed-width", "P2", re.compile(r"(?:(?:^|[\s;{])(?:min-width|width)\s*:\s*(?:[4-9]\d\d|\d{4,})px\b)|(?:[\"'\s](?:min-w|w)-\[(?:[4-9]\d\d|\d{4,})px\])", re.I | re.M), "Fixed/min width may exceed compact containers (max-w-* caps are fine and excluded)."),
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

# ponytail: --fix is deterministic text swaps only. Inserting min-w-0 needs to know which flex
# child actually shrinks (judgment), so it is left to the agent, not automated here.
FIXES = [
    (re.compile(r"(?<![\w-])min-h-screen\b"), "min-h-[100dvh]"),
    (re.compile(r"(?<![\w-])max-h-screen\b"), "max-h-[100dvh]"),
    (re.compile(r"(?<![\w-])h-screen\b"), "h-[100dvh]"),
    (re.compile(r"(min-height\s*:\s*)100vh\b", re.I), r"\g<1>100dvh"),
    (re.compile(r"(?<!min-)(?<!max-)(height\s*:\s*)100vh\b", re.I), r"\g<1>100dvh"),
]

RANK = {"P1": 1, "P2": 2, "P3": 3}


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


def scan_text(text: str):
    """Return (severity, check_id, line, message) for one file's contents."""
    out = []
    for check in CHECKS:
        for match in check.pattern.finditer(text):
            out.append((check.severity, check.id, line_number(text, match.start()), check.message))
    return out


def apply_fixes(text: str):
    """Return (new_text, replacement_count) for the deterministic mechanical fixes."""
    count = 0
    for pattern, repl in FIXES:
        text, n = pattern.subn(repl, text)
        count += n
    return text, count


def emit_review(path: Path, findings, route: str) -> None:
    skeleton = json.loads((SKILL_ROOT / "assets/mobile-review.json").read_text(encoding="utf-8"))
    skeleton["route"] = route
    skeleton["audit_findings"] = [
        {"severity": sev, "id": cid, "file": str(fpath), "line": line}
        for sev, cid, fpath, line, _msg in findings
    ]
    path.write_text(json.dumps(skeleton, indent=2) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Heuristic mobile responsive risk scanner")
    parser.add_argument("path", nargs="?", default=".", help="File or directory to scan")
    parser.add_argument("--fail-on", choices=["P1", "P2", "P3", "none"], default="none")
    parser.add_argument("--verbose", action="store_true", help="Include P3 (low-signal) findings; default shows P1-P2 only.")
    parser.add_argument("--fix", action="store_true", help="Apply deterministic fixes (h-screen->h-[100dvh], 100vh->100dvh) in place.")
    parser.add_argument("--dry-run", action="store_true", help="With --fix, show what would change without writing.")
    parser.add_argument("--emit-review", metavar="PATH", help="Write a mobile-review.json skeleton seeded with these findings for score_mobile_review.py.")
    args = parser.parse_args()

    root = Path(args.path).resolve()

    if args.fix:
        changed = 0
        for path in iter_files(root):
            try:
                text = path.read_text(encoding="utf-8")
            except (OSError, UnicodeDecodeError):
                continue
            new_text, n = apply_fixes(text)
            if n:
                changed += n
                where = path.relative_to(root) if root.is_dir() and path.is_relative_to(root) else path
                print(f"{'would fix' if args.dry_run else 'fixed'} {where}: {n} replacement(s)")
                if not args.dry_run:
                    path.write_text(new_text, encoding="utf-8")
        print(f"{'Would apply' if args.dry_run else 'Applied'} {changed} deterministic fix(es).")
        return 0

    findings = []
    for path in iter_files(root):
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for severity, check_id, line, message in scan_text(text):
            findings.append((severity, check_id, path, line, message))

    if not args.verbose:
        findings = [f for f in findings if f[0] != "P3"]

    findings.sort(key=lambda item: (RANK[item[0]], str(item[2]), item[3], item[1]))

    if args.emit_review:
        emit_review(Path(args.emit_review), findings, str(root))
        print(f"Wrote review skeleton: {args.emit_review}")
        print("Fill hard_gates, scores, and evidence, then run score_mobile_review.py on it.")

    if not findings:
        print("No known static responsive risk patterns found." + ("" if args.verbose else " (P3 hidden; use --verbose)"))
        print("This does not replace rendered mobile testing.")
        return 0

    print(f"Responsive risk findings: {len(findings)}" + ("" if args.verbose else " (P3 hidden; use --verbose)"))
    for severity, check_id, path, line, message in findings:
        try:
            shown = path.relative_to(root if root.is_dir() else root.parent)
        except ValueError:
            shown = path
        print(f"{severity} {shown}:{line} [{check_id}] {message}")

    print("\nThese findings are heuristic. Inspect rendered behavior before changing code.")

    if args.fail_on == "none":
        return 0
    threshold = RANK[args.fail_on]
    return 1 if any(RANK[f[0]] <= threshold for f in findings) else 0


if __name__ == "__main__":
    raise SystemExit(main())
