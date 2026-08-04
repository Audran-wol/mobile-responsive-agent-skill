"""Runnable check for the audit precision fixes. `python test_audit.py`."""
from audit_responsive import scan_text, apply_fixes


def ids(text):
    return {cid for _sev, cid, _line, _msg in scan_text(text)}


# max-w-* is a cap, not a fixed width -> must NOT flag; w-[..px] must flag.
assert "large-fixed-width" not in ids('<div className="max-w-[1700px]">'), "max-w cap wrongly flagged"
assert "large-fixed-width" not in ids("main { max-width: 1700px; }"), "max-width wrongly flagged"
assert "large-fixed-width" in ids('<div className="w-[1700px]">'), "w-[..px] should flag"
assert "large-fixed-width" in ids("main { width: 900px; }"), "css width should flag"

# overflow-x-hidden: scoped inner wrapper is fine; root/shell is flagged.
assert "root-overflow-mask" not in ids('<div className="overflow-x-hidden rounded">'), "inner wrapper wrongly flagged"
assert "root-overflow-mask" in ids('<body class="overflow-x-hidden">'), "root shell should flag"
assert "root-overflow-mask" in ids('<div className="min-h-dvh overflow-x-hidden">'), "full-height shell should flag"

# card nesting needs 3 real bg+border+padding levels, not any nested rounded/border.
two = '<div className="rounded border"><div className="rounded border"></div></div>'
assert "card-nesting-risk" not in ids(two), "shallow nesting wrongly flagged"
three = ('<div className="bg-white border p-4"><div className="bg-gray border p-3">'
         '<div className="bg-gray border p-2"></div></div></div>')
assert "card-nesting-risk" in ids(three), "3-level surface nesting should flag"

# deterministic --fix swaps.
fixed, n = apply_fixes('<div className="min-h-screen h-screen">')
assert fixed == '<div className="min-h-[100dvh] h-[100dvh]">', fixed
assert n == 2, n
fixed, n = apply_fixes("main { min-height: 100vh; height: 100vh; }")
assert fixed == "main { min-height: 100dvh; height: 100dvh; }", fixed

print("test_audit: all assertions passed")
