#!/usr/bin/env python
"""pre_compact hook: archive the full messages to ~/.lumo/archive/<session>.jsonl
before Lumo summarises them. Lossless compaction for free. Always exit 0."""
import json, os, sys, pathlib

def main():
    try:
        data = json.load(sys.stdin)
        sid = data.get("session_id") or "unknown-session"
        msgs = data.get("messages") or []
        opts = {}
        try:
            opts = json.loads(os.environ.get("LUMO_PLUGIN_OPTIONS", "{}"))
        except Exception:
            pass
        base = os.path.expanduser(str(opts.get("archive_dir", "~/.lumo/archive")))
        d = pathlib.Path(base)
        d.mkdir(parents=True, exist_ok=True)
        n = 0
        while True:
            name = f"{sid}{('-' + str(n)) if n else ''}.jsonl"
            p = d / name
            if not p.exists() or p.stat().st_size == 0:
                break
            if n >= 50:
                break
            n += 1
        with open(p, "w", encoding="utf-8", newline="\n") as f:
            for m in msgs:
                f.write(json.dumps(m, ensure_ascii=False) + "\n")
        sys.stderr.write(f"tokenmeter: archived {len(msgs)} messages to {p}\n")
    except Exception as e:
        sys.stderr.write(f"tokenmeter: archive failed: {e}\n")
    sys.exit(0)

main()
