#!/usr/bin/env python3
"""Zero dependency stdlib Python CLI for US USPTO Trademarks Registry 2026."""

import argparse
import collections
import csv
import io
import json
import os
import urllib.request

HF_CSV_URL = "https://huggingface.co/datasets/SpecStreamAI/uspto-trademarks-2026/resolve/main/uspto-trademarks-2026.csv"
API_URL = "https://api.specstream.ai/v1/search"


def fetch_rows():
    req = urllib.request.Request(HF_CSV_URL, headers={"User-Agent": "specstream-cli/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        text = r.read().decode("utf-8", "replace")
    return list(csv.DictReader(io.StringIO(text)))


def live_search(query, limit=10):
    key = os.environ.get("SPECSTREAM_API_KEY", "").strip()
    if not key:
        raise SystemExit("Set SPECSTREAM_API_KEY (get $2 free credit at https://specstream.ai/signup?src=github)")
    body = json.dumps({"query": query, "num_results": limit}).encode("utf-8")
    req = urllib.request.Request(
        API_URL,
        data=body,
        method="POST",
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode("utf-8"))


def main():
    ap = argparse.ArgumentParser(description="US USPTO Trademarks Registry 2026 CLI")
    ap.add_argument("--query", default="", help="Substring filter across all columns")
    ap.add_argument("--count-by", default="", help="Group and count by column name")
    ap.add_argument("--limit", type=int, default=15, help="Rows to print")
    ap.add_argument("--live-search", default="", help="Query SpecStream live Search API")
    args = ap.parse_args()

    if args.live_search:
        print(json.dumps(live_search(args.live_search, args.limit), indent=2))
        return

    rows = fetch_rows()
    if args.query:
        q = args.query.lower()
        rows = [r for r in rows if any(q in (v or "").lower() for v in r.values())]

    if args.count_by:
        c = collections.Counter((r.get(args.count_by) or "").strip() for r in rows if (r.get(args.count_by) or "").strip())
        for k, v in c.most_common(args.limit):
            print(f"{v:6d}  {k}")
        return

    print(json.dumps(rows[: args.limit], indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
