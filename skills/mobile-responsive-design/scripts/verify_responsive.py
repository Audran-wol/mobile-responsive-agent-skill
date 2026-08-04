"""Render a URL across the mobile viewport matrix and check the two things a
screenshot cannot fake: no page-level horizontal scroll, and tap-target sizes.

Real entrypoint (not a spec): boots Playwright, hits every viewport in
assets/viewport-test-matrix.json, dumps screenshots + a pass/fail JSON.

Degraded mode: if Playwright or a browser is unavailable it says so honestly
and exits 3 (never a false pass).

    pip install playwright && playwright install chromium
    python verify_responsive.py http://localhost:3000
"""
from __future__ import annotations

import argparse
import datetime
import json
import sys
from pathlib import Path

# ponytail: Playwright error text carries box-drawing Unicode; a cp1252 console
# would crash on print. Force UTF-8 so degraded mode reports honestly, not fatally.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

SKILL_ROOT = Path(__file__).resolve().parents[1]

OVERFLOW_JS = "() => ({ scrollWidth: document.documentElement.scrollWidth, clientWidth: document.documentElement.clientWidth })"

TARGETS_JS = """(min) => {
  const sel = "button, a[href], input:not([type='hidden']), select, textarea, [role='button'], [role='tab']";
  return Array.from(document.querySelectorAll(sel)).filter((el) => {
    const s = getComputedStyle(el);
    if (s.display === 'none' || s.visibility === 'hidden') return false;
    const r = el.getBoundingClientRect();
    if (r.width === 0 || r.height === 0) return false;
    return r.width < min || r.height < min;
  }).map((el) => ({
    tag: el.tagName,
    text: (el.innerText || el.getAttribute('aria-label') || '').trim().slice(0, 60),
    w: Math.round(el.getBoundingClientRect().width),
    h: Math.round(el.getBoundingClientRect().height),
  }));
}"""


def load_viewports():
    data = json.loads((SKILL_ROOT / "assets/viewport-test-matrix.json").read_text(encoding="utf-8"))
    return data["viewports"]


def degraded(out_path: Path, reason: str) -> int:
    report = {"browser": False, "status": "skipped-no-browser", "reason": reason, "pass": None}
    out_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print("Rendered verification SKIPPED - no browser available.")
    print(f"Reason: {reason}")
    print(f"Wrote {out_path} (status: skipped-no-browser). This is NOT a pass.")
    return 3


def run(url: str, out_path: Path, shots_dir: Path, min_target: int) -> int:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        return degraded(out_path, "playwright not installed - run: pip install playwright && playwright install chromium")

    shots_dir.mkdir(parents=True, exist_ok=True)
    results = []
    try:
        with sync_playwright() as p:
            try:
                browser = p.chromium.launch()
            except Exception as exc:  # browser binary missing / launch failure
                return degraded(out_path, f"chromium launch failed ({exc}) - run: playwright install chromium")
            for vp in load_viewports():
                page = browser.new_page(
                    viewport={"width": vp["width"], "height": vp["height"]},
                    is_mobile=bool(vp.get("touch")),
                )
                failures = []
                try:
                    page.goto(url, wait_until="networkidle", timeout=30000)
                except Exception as exc:
                    results.append({"viewport": vp["id"], "width": vp["width"], "error": str(exc), "pass": False})
                    page.close()
                    continue
                ov = page.evaluate(OVERFLOW_JS)
                overflow = ov["scrollWidth"] > ov["clientWidth"] + 1
                if overflow:
                    failures.append(f"horizontal overflow: scrollWidth {ov['scrollWidth']} > clientWidth {ov['clientWidth']}")
                small = page.evaluate(TARGETS_JS, min_target)
                shot = shots_dir / f"responsive-{vp['id']}.png"
                page.screenshot(path=str(shot), full_page=True)
                results.append({
                    "viewport": vp["id"],
                    "width": vp["width"],
                    "height": vp["height"],
                    "scrollWidth": ov["scrollWidth"],
                    "clientWidth": ov["clientWidth"],
                    "overflow": overflow,
                    "undersized_targets": small,
                    "screenshot": str(shot),
                    "pass": not failures,
                    "failures": failures,
                })
                page.close()
            browser.close()
    except Exception as exc:
        return degraded(out_path, f"verification run error: {exc}")

    overall = bool(results) and all(r.get("pass") for r in results)
    report = {
        "url": url,
        "generated": datetime.datetime.now().isoformat(timespec="seconds"),
        "browser": True,
        "min_target_px": min_target,
        "pass": overall,
        "results": results,
    }
    out_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {out_path}")
    for r in results:
        status = "PASS" if r.get("pass") else "FAIL"
        n = len(r.get("undersized_targets", []))
        extra = "" if r.get("pass") else f" - {r.get('failures') or r.get('error')}"
        print(f"{status} {r['viewport']} ({r.get('width')}px) undersized-targets={n}{extra}")
    print(f"Overall: {'PASS' if overall else 'FAIL'}")
    return 0 if overall else 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Render a URL across the mobile viewport matrix; assert no page overflow and report tap targets.")
    parser.add_argument("url", help="URL to verify, e.g. http://localhost:3000/route")
    parser.add_argument("--out", type=Path, default=Path("responsive-verify.json"), help="Pass/fail JSON output path.")
    parser.add_argument("--screenshots", type=Path, default=Path("responsive-shots"), help="Screenshot output directory.")
    parser.add_argument("--min-target", type=int, default=24, help="Minimum tap-target size in px to report (default 24).")
    args = parser.parse_args()
    return run(args.url, args.out, args.screenshots, args.min_target)


if __name__ == "__main__":
    raise SystemExit(main())
