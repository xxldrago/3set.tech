#!/usr/bin/env python3
"""Pick the next page to write from bar/queries-with-intent.xlsx.

Rules (per the owner's instruction):
- commercial queries first, then the rest;
- within a group, by priority (P1 before P2 before P4) and then by frequency;
- queries already covered by a finished page (pages/done.json) are skipped.

Usage:
  python3 scripts/next_page.py                 # next 5 commercial queries
  python3 scripts/next_page.py --limit 30      # next 30
  python3 scripts/next_page.py --include-info  # commercial first, then informational
  python3 scripts/next_page.py --all           # print the whole ordered queue
"""
import argparse
import json
import os
import sys
import zipfile
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
XLSX = os.path.join(ROOT, "bar", "queries-with-intent.xlsx")
DONE = os.path.join(ROOT, "pages", "done.json")
M = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"


def read_rows(path):
    with zipfile.ZipFile(path) as z:
        shared = []
        if "xl/sharedStrings.xml" in z.namelist():
            root = ET.fromstring(z.read("xl/sharedStrings.xml"))
            for si in root.findall(M + "si"):
                shared.append("".join(t.text or "" for t in si.iter(M + "t")))
        root = ET.fromstring(z.read("xl/worksheets/sheet1.xml"))
        rows = []
        for row in root.iter(M + "row"):
            cells = {}
            for c in row.findall(M + "c"):
                col = "".join(ch for ch in (c.get("r") or "") if ch.isalpha())
                t = c.get("t")
                v = c.find(M + "v")
                if c.find(M + "is") is not None:
                    val = "".join(x.text or "" for x in c.find(M + "is").iter(M + "t"))
                elif v is not None and v.text is not None:
                    val = v.text
                    if t == "s":
                        val = shared[int(val)]
                else:
                    val = ""
                cells[col] = val
            rows.append(cells)
    return rows


def normalize(text):
    return " ".join((text or "").lower().replace("ё", "е").split())


def load_queue():
    rows = read_rows(XLSX)
    header = rows[0]
    data = rows[1:]
    # expected columns: A..H; E = query, F = frequency, G = intent, H = priority
    best = {}
    for r in data:
        query = (r.get("E") or "").strip()
        if not query:
            continue
        key = normalize(query)
        try:
            freq = int(float(r.get("F") or 0))
        except ValueError:
            freq = 0
        item = {
            "query": query,
            "frequency": freq,
            "intent": (r.get("G") or "").strip(),
            "priority": (r.get("H") or "").strip() or "P9",
            "category": (r.get("A") or "").strip(),
            "cluster": (r.get("B") or "").strip(),
        }
        cur = best.get(key)
        if cur is None or (item["priority"], -item["frequency"]) < (cur["priority"], -cur["frequency"]):
            best[key] = item
    items = list(best.values())
    # priority rank: P1 < P2 < P3 < P4 < P9
    items.sort(key=lambda i: (
        0 if i["intent"].lower().startswith("коммерч") else 1,
        i["priority"],
        -i["frequency"],
        i["query"].lower(),
    ))
    return items


def load_done():
    if not os.path.exists(DONE):
        return set()
    with open(DONE, encoding="utf-8") as f:
        return {normalize(q) for q in json.load(f).get("queries", [])}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=5)
    ap.add_argument("--include-info", action="store_true", help="also list informational queries after commercial ones")
    ap.add_argument("--all", action="store_true", help="print the whole ordered queue")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    args = ap.parse_args()

    done = load_done()
    items = [i for i in load_queue() if normalize(i["query"]) not in done]
    if not args.all and not args.include_info:
        items = [i for i in items if i["intent"].lower().startswith("коммерч")]
    if not args.all:
        items = items[: args.limit]

    if args.json:
        print(json.dumps(items, ensure_ascii=False, indent=2))
        return
    for n, i in enumerate(items, 1):
        print(f"{n:02d}. [{i['priority']}] {i['query']}  (частота {i['frequency']}, {i['intent']})")
        if i["cluster"]:
            print(f"    кластер: {i['cluster']}")


if __name__ == "__main__":
    main()
