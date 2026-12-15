#!/usr/bin/env python3
"""Build a raw source catalog from a verify report, keeping only passing IDs.

Usage:
  python3 scripts/finalize_signed_catalog.py --report reports/verify_x.json \
      --catalog /tmp/candidates.json --out /tmp/index_sources.json
"""
import argparse
import json


def key(src):
    host = src["base_url"].rstrip("/").lower().split("://")[-1].removeprefix("www.")
    return host, src.get("lang") or "all"


def rank(src):
    engine = 1 if src.get("engine") else 0
    mihon = 1 if src["id"].startswith("mh_") else 0
    return (-(engine * 2 + mihon), len(src["id"]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--report", required=True)
    ap.add_argument("--catalog", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    configs = {c["id"]: c for c in json.load(open(args.catalog)) if isinstance(c, dict) and "id" in c}
    report = json.load(open(args.report))
    passed = {r["id"] for r in report.get("results", []) if r.get("ok")}
    selected = {}
    for cid in passed:
        src = configs.get(cid)
        if not src:
            continue
        k = key(src)
        if k not in selected or rank(src) < rank(selected[k]):
            selected[k] = src
    out = sorted(selected.values(), key=lambda s: s["id"])
    json.dump(out, open(args.out, "w"), indent=1)
    print(f"passed={len(passed)} configs={len(configs)} unique_host_lang={len(out)} -> {args.out}")


if __name__ == "__main__":
    main()
