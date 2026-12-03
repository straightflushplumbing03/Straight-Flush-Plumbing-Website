#!/usr/bin/env python3
"""Build the monthly local-SEO scorecard from the tracking CSVs.

Reads whatever exists among:
    assets/review-tracking.csv
    assets/ai-visibility-log.csv
    assets/citation-audit.csv
    data/weekly.csv   (optional: week_start,gbp_calls,booked_jobs,revenue,...)

Missing files are reported as UNMEASURED, never as zero.

Usage:
    python3 scripts/monthly_report.py [--days 30]
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import pathlib
from collections import Counter


def read_csv(path: pathlib.Path) -> list[dict]:
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def parse_date(value: str) -> dt.date | None:
    value = (value or "").strip()
    if not value:
        return None
    for fmt in ("%Y-%m-%d", "%m/%d/%Y", "%Y/%m/%d"):
        try:
            return dt.datetime.strptime(value, fmt).date()
        except ValueError:
            continue
    return None


def to_float(value: str) -> float | None:
    value = (value or "").strip().replace("$", "").replace(",", "")
    if not value:
        return None
    try:
        return float(value)
    except ValueError:
        return None


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--days", type=int, default=30)
    args = parser.parse_args()

    today = dt.date.today()
    cutoff = today - dt.timedelta(days=args.days)

    reviews = read_csv(pathlib.Path("assets/review-tracking.csv"))
    ai_rows = read_csv(pathlib.Path("assets/ai-visibility-log.csv"))
    citations = read_csv(pathlib.Path("assets/citation-audit.csv"))
    weekly = read_csv(pathlib.Path("data/weekly.csv"))

    recent_reviews = [r for r in reviews if (d := parse_date(r.get("review_date", ""))) and d >= cutoff]
    asked = [r for r in reviews if (r.get("review_asked") or "").strip().upper() == "Y"]
    left = [r for r in asked if (r.get("review_left") or "").strip().upper() == "Y"]
    ratings = [to_float(r.get("rating", "")) for r in recent_reviews]
    ratings = [r for r in ratings if r is not None]
    keyword_hits = [
        r for r in recent_reviews
        if (r.get("service_mentioned") or "").strip().upper() == "Y"
        and (r.get("city_mentioned") or "").strip().upper() == "Y"
    ]

    recent_ai = [r for r in ai_rows if (d := parse_date(r.get("date", ""))) and d >= cutoff]
    ai_scores = [to_float(r.get("score", "")) for r in recent_ai]
    ai_scores = [s for s in ai_scores if s is not None]
    ai_counts = Counter(s for s in ai_scores)
    ai_money = [r for r in recent_ai if "money" in (r.get("notes") or "").lower()]

    clean_citations = [r for r in citations if (to_float(r.get("score", "")) or 0) >= 6]

    weekly_recent = [r for r in weekly if (d := parse_date(r.get("week_start", ""))) and d >= cutoff]
    booked = sum(to_float(r.get("booked_jobs", "")) or 0 for r in weekly_recent)
    revenue = sum(to_float(r.get("revenue", "")) or 0 for r in weekly_recent)
    gbp_calls = sum(to_float(r.get("gbp_calls", "")) or 0 for r in weekly_recent)

    def fmt(value: float | None, prefix: str = "") -> str:
        return "UNMEASURED" if value is None else f"{prefix}{value:,.0f}"

    lines = [
        f"# Monthly scorecard — {today.isoformat()}",
        "",
        f"Window: last {args.days} days (from {cutoff.isoformat()})",
        "",
        "## Revenue",
        "",
        "| Metric | Value |",
        "|---|---|",
        f"| Booked jobs | {fmt(booked if weekly else None)} |",
        f"| Revenue | {fmt(revenue if weekly else None, '$')} |",
        f"| GBP calls | {fmt(gbp_calls if weekly else None)} |",
        "",
        "## Reviews",
        "",
        "| Metric | Value |",
        "|---|---|",
        f"| New reviews | {len(recent_reviews) if reviews else 'UNMEASURED'} |",
        f"| Average rating | {f'{sum(ratings)/len(ratings):.2f}' if ratings else 'UNMEASURED'} |",
        f"| Review conversion | {f'{100*len(left)/len(asked):.0f}%' if asked else 'UNMEASURED'} |",
        f"| Service+city mention rate | {f'{100*len(keyword_hits)/len(recent_reviews):.0f}%' if recent_reviews else 'UNMEASURED'} |",
        "",
        "## AI visibility",
        "",
        f"- Logged answers in window: {len(recent_ai) if ai_rows else 'UNMEASURED'}",
        f"- Average score (0-4): {f'{sum(ai_scores)/len(ai_scores):.2f}' if ai_scores else 'UNMEASURED'}",
        f"- Score distribution: {dict(sorted(ai_counts.items())) if ai_counts else 'UNMEASURED'}",
        f"- Money prompts logged: {len(ai_money) if ai_rows else 'UNMEASURED'}",
        "",
        "## Citations",
        "",
        f"- Clean listings (score >= 6): {len(clean_citations) if citations else 'UNMEASURED'} / {len(citations) if citations else 'UNMEASURED'}",
        "",
        "## Notes",
        "",
        "UNMEASURED means the source file or column is missing. Fix the data source; do not read it as zero.",
    ]

    report_dir = pathlib.Path("reports")
    report_dir.mkdir(exist_ok=True)
    report_path = report_dir / f"monthly-scorecard-{today.isoformat()}.md"
    report_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {report_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
