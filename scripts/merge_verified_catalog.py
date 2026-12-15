#!/usr/bin/env python3
"""Merge catalogs and keep only source IDs that passed at least one verify run.

Usage:
  python3 scripts/merge_verified_catalog.py --out /tmp/union_candidates.json \
      reports/*.json /tmp/verify_v*.json
"""
import argparse
import glob
import json
import sys

CATALOG_PRIORITY = [
    "catalog/sources_expanded_migrated.json",
    "catalog/sources_clean.json",
    "catalog/sources_verified_working.json",
    "catalog/sources_expanded.json",
    "catalog/sources_migrated_v5.json",
    "catalog/sources_migrated_v3.json",
    "catalog/sources_migrated_nyora.json",
    "catalog/sources_migrated_1251.json",
    "catalog/sources_healed_1251.json",
    "catalog/sources_migrated.json",
    "catalog/sources_healed.json",
    "catalog/sources.json",
]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--catalog-glob", default="catalog/*.json")
    ap.add_argument("reports", nargs="*", help="verify reports to harvest passed IDs from")
    args = ap.parse_args()

    configs = {}
    ordered = []
    for path in CATALOG_PRIORITY:
        try:
            data = json.load(open(path))
        except (OSError, json.JSONDecodeError):
            continue
        ordered.append(path)
        if not isinstance(data, list):
            continue
        for src in data:
            if isinstance(src, dict) and "id" in src and "base_url" in src:
                configs.setdefault(src["id"], src)

    # Any remaining catalogs not in the priority list.
    for path in glob.glob(args.catalog_glob):
        if path in ordered:
            continue
        try:
            data = json.load(open(path))
        except (OSError, json.JSONDecodeError):
            continue
        if not isinstance(data, list):
            continue
        for src in data:
            if isinstance(src, dict) and "id" in src and "base_url" in src:
                configs.setdefault(src["id"], src)

    passed = set()
    for path in args.reports:
        try:
            report = json.load(open(path))
        except (OSError, json.JSONDecodeError):
            continue
        if not isinstance(report, dict):
            continue
        for res in report.get("results", []):
            if res.get("ok"):
                passed.add(res["id"])

    merged = [configs[i] for i in sorted(passed) if i in configs]
    missing = sorted(passed - set(configs))
    json.dump(merged, open(args.out, "w"), indent=1)
    print(f"catalogs: {len(ordered)}  configs: {len(configs)}  passed ids: {len(passed)}")
    print(f"written: {len(merged)} -> {args.out}")
    if missing:
        print(f"missing configs ({len(missing)}): {missing[:10]}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
