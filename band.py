#!/usr/bin/env python
"""Status band: token usage for the current session. Fails quiet (prints nothing)."""
import json, sys

try:
    s = json.load(sys.stdin)
    t = s.get("tokens") or {}
    inp, outp = t.get("input", 0), t.get("output", 0)
    turns = s.get("turns") or []
    ctx = s.get("context_tokens", 0)
    win = s.get("context_window") or 0
    pct = (ctx / win * 100) if win else 0
    last = f"· last turn {sum(turns[-1].values()):,}" if turns else ""
    print(f"tokens: {inp+outp:,} in {len(turns)} turns {last} · context {pct:.0f}%")
except Exception:
    pass
sys.exit(0)
