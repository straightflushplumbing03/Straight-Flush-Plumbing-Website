#!/usr/bin/env python3
"""Check citation pages for NAP consistency.

Reads assets/citation-audit.csv, fetches each listing_url, and reports whether the
business name, phone, and address appear on the page. Fetch failures are reported
as UNMEASURED, never as missing.

Usage:
    python3 scripts/citation_check.py [path/to/citation-audit.csv]

Output:
    reports/citation-check-YYYY-MM-DD.md  (plus a console summary)
"""
from __future__ import annotations

import csv
import datetime as dt
import pathlib
import re
import sys
import urllib.error
import urllib.request

NAME_TOKENS = ("straight flush",)
PHONE_DIGITS = "9493746524"
ADDRESS_TOKENS = ("78 cameray", "laguna niguel", "92677")
USER_AGENT = "Mozilla/5.0 (compatible; StraightFlushNAP/1.0; +https://straightflushplumbing.com/)"
MAX_BYTES = 500_000


def normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text.lower())


def digits(text: str) -> str:
    return re.sub(r"\D", "", text)


def fetch(url: str) -> str:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=8) as response:
        return response.read(MAX_BYTES).decode("utf-8", "ignore")


def check_row(row: dict) -> dict:
    platform = (row.get("platform") or "").strip() or "(unnamed)"
    url = (row.get("listing_url") or "").strip()
    if not url:
        return {"platform": platform, "url": "", "status": "UNMEASURED", "detail": "no listing_url in CSV"}

    try:
        html = fetch(url)
    except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, OSError, ValueError) as exc:
        return {"platform": platform, "url": url, "status": "UNMEASURED", "detail": f"fetch failed: {type(exc).__name__}"}

    text = normalize(html)
    name_ok = all(token in text for token in NAME_TOKENS)
    phone_ok = PHONE_DIGITS in digits(html)
    address_ok = all(token in text for token in ADDRESS_TOKENS)

    score = sum((name_ok, phone_ok, address_ok))
    status = {3: "OK", 2: "PARTIAL", 1: "WEAK", 0: "MISSING"}[score]
    detail = f"name={'yes' if name_ok else 'no'} phone={'yes' if phone_ok else 'no'} address={'yes' if address_ok else 'no'}"
    return {"platform": platform, "url": url, "status": status, "detail": detail}


def main(argv: list[str]) -> int:
    positional = [arg for arg in argv[1:] if not arg.startswith("--")]
    source = pathlib.Path(positional[0]) if positional else pathlib.Path("assets/citation-audit.csv")
    if not source.exists():
        print(f"ERROR: {source} not found", file=sys.stderr)
        return 2

    offline = "--offline" in argv
    with source.open(newline="", encoding="utf-8") as handle:
        rows = []
        for row in csv.DictReader(handle):
            if offline:
                platform = (row.get("platform") or "").strip() or "(unnamed)"
                rows.append({"platform": platform, "url": (row.get("listing_url") or "").strip(),
                             "status": "UNMEASURED", "detail": "offline mode"})
            else:
                result = check_row(row)
                print(f"  {result['status']:<10} {result['platform']}", flush=True)
                rows.append(result)

    counts: dict[str, int] = {}
    for row in rows:
        counts[row["status"]] = counts.get(row["status"], 0) + 1

    report_dir = pathlib.Path("reports")
    report_dir.mkdir(exist_ok=True)
    report_path = report_dir / f"citation-check-{dt.date.today().isoformat()}.md"

    lines = [
        f"# Citation NAP check — {dt.date.today().isoformat()}",
        "",
        f"Source: `{source}` · {len(rows)} listings",
        "",
        "| Platform | Status | Detail | URL |",
        "|---|---|---|---|",
    ]
    for row in rows:
        url = f"[link]({row['url']})" if row["url"] else "—"
        lines.append(f"| {row['platform']} | {row['status']} | {row['detail']} | {url} |")

    lines += [
        "",
        "## Summary",
        "",
        " · ".join(f"{key}: {value}" for key, value in sorted(counts.items())),
        "",
        "UNMEASURED means the page could not be fetched (blocked, 403, timeout). It is not a failure.",
    ]
    report_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"Wrote {report_path}")
    print(" · ".join(f"{key}: {value}" for key, value in sorted(counts.items())))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
