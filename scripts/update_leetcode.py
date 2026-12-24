#!/usr/bin/env python3
"""Fetch live LeetCode stats for Soumabha100 and render minimal dual-mode SVGs.

Zero third-party dependencies — runs cleanly in GitHub Actions every 15 minutes.
Matches the exact #0B0F19 / #F8FAFC design system used across hero & stack SVGs.
"""
from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import sys
import urllib.request
from pathlib import Path

GRAPHQL_URL = "https://leetcode.com/graphql"

QUERY = """
query profileStats($username: String!) {
  allQuestionsCount { difficulty count }
  matchedUser(username: $username) {
    username
    profile { ranking }
    submitStatsGlobal {
      acSubmissionNum { difficulty count submissions }
      totalSubmissionNum { difficulty count submissions }
    }
    languageProblemCount { languageName problemsSolved }
    tagProblemCounts {
      fundamental { tagName problemsSolved }
      intermediate { tagName problemsSolved }
      advanced { tagName problemsSolved }
    }
    userCalendar {
      streak
      totalActiveDays
      submissionCalendar
    }
  }
}
"""

THEMES = {
    "dark": {
        "bg": "#0B0F19",
        "card": "#121A2B",
        "border": "#25324A",
        "text": "#E8EEF9",
        "sub": "#93A4C3",
        "muted": "#667A9A",
        "green": "#6DB33F",
        "blue": "#4F9CF9",
        "amber": "#F59E0B",
        "slate": "#93A4C3",
        "bar_bg": "#1B263B",
        "dot_dim": "#1C283E",
    },
    "light": {
        "bg": "#F8FAFC",
        "card": "#FFFFFF",
        "border": "#D5DEEA",
        "text": "#0F172A",
        "sub": "#52627A",
        "muted": "#64748B",
        "green": "#3F7D1F",
        "blue": "#1D63D8",
        "amber": "#B45309",
        "slate": "#52627A",
        "bar_bg": "#E2E8F0",
        "dot_dim": "#E2E8F0",
    },
}

FONT_SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
FONT_MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"


def esc(s: str) -> str:
    return html.escape(str(s), quote=True)


def text_width(label: str, px_per_char: float = 6.3) -> int:
    w = 0.0
    for ch in label:
        if ch in "ilIj.,:;|! ":
            w += px_per_char * 0.48
        elif ch in "mwMW@":
            w += px_per_char * 1.24
        elif ch.isupper():
            w += px_per_char * 1.02
        else:
            w += px_per_char * 0.88
    return int(round(w))


def fetch_live(username: str) -> dict:
    payload = json.dumps({"query": QUERY, "variables": {"username": username}}).encode()
    req = urllib.request.Request(
        GRAPHQL_URL,
        data=payload,
        headers={
            "Content-Type": "application/json",
            "Referer": f"https://leetcode.com/u/{username}/",
            "User-Agent": "Mozilla/5.0 (compatible; GitHub-Profile-Card/1.0)",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        raw = json.loads(resp.read().decode())

    user = raw["data"]["matchedUser"]
    totals = {q["difficulty"]: q["count"] for q in raw["data"]["allQuestionsCount"]}
    ac_map = {s["difficulty"]: s for s in user["submitStatsGlobal"]["acSubmissionNum"]}
    all_map = {s["difficulty"]: s for s in user["submitStatsGlobal"]["totalSubmissionNum"]}

    total_solved = ac_map["All"]["count"]
    total_avail = totals["All"]
    ac_subs = ac_map["All"]["submissions"]
    total_subs = all_map["All"]["submissions"]
    acceptance = (ac_subs / total_subs * 100.0) if total_subs else 0.0

    cal = json.loads(user["userCalendar"]["submissionCalendar"] or "{}")
    # Last 14 UTC days sparkline
    today = dt.datetime.now(dt.timezone.utc).date()
    day_counts: dict[dt.date, int] = {}
    for ts_str, cnt in cal.items():
        d = dt.datetime.fromtimestamp(int(ts_str), dt.timezone.utc).date()
        day_counts[d] = day_counts.get(d, 0) + int(cnt)
    spark = [day_counts.get(today - dt.timedelta(days=13 - i), 0) for i in range(14)]
    subs_year = sum(c for d, c in day_counts.items() if (today - d).days < 365)

    langs = sorted(
        user["languageProblemCount"], key=lambda x: x["problemsSolved"], reverse=True
    )
    top_lang = langs[0] if langs else {"languageName": "Java", "problemsSolved": 0}

    def top_tags(items: list[dict], limit: int = 4) -> list[str]:
        s = sorted(items, key=lambda x: x["problemsSolved"], reverse=True)[:limit]
        return [f"{x['tagName']} ×{x['problemsSolved']}" for x in s if x["problemsSolved"] > 0]

    tags = user["tagProblemCounts"]
    level = (
        "Foundation" if total_solved < 50 else
        "Intermediate" if total_solved < 200 else
        "Strong" if total_solved < 500 else
        "Advanced"
    )

    return {
        "username": user["username"],
        "solved": total_solved,
        "available": total_avail,
        "easy": ac_map["Easy"]["count"],
        "easy_total": totals["Easy"],
        "med": ac_map["Medium"]["count"],
        "med_total": totals["Medium"],
        "hard": ac_map["Hard"]["count"],
        "hard_total": totals["Hard"],
        "acceptance": round(acceptance, 2),
        "total_subs": total_subs,
        "subs_year": subs_year,
        "active_days": user["userCalendar"]["totalActiveDays"],
        "streak": user["userCalendar"]["streak"],
        "top_lang": f"{top_lang['languageName']} ({top_lang['problemsSolved']})",
        "level": level,
        "spark": spark,
        "fundamental": top_tags(tags["fundamental"], 4),
        "intermediate": top_tags(tags["intermediate"], 3),
        "advanced": top_tags(tags["advanced"], 3),
        "updated": dt.datetime.now(dt.timezone.utc).strftime("%b %d, %Y · %H:%M UTC"),
    }


def seed_snapshot() -> dict:
    """Verified live snapshot from Dec 24, 2026 (used only for offline seeding)."""
    return {
        "username": "Soumabha100",
        "solved": 10,
        "available": 4152,
        "easy": 8,
        "easy_total": 982,
        "med": 1,
        "med_total": 2166,
        "hard": 1,
        "hard_total": 1004,
        "acceptance": 90.91,
        "total_subs": 11,
        "subs_year": 7,
        "active_days": 4,
        "streak": 2,
        "top_lang": "Java (10)",
        "level": "Foundation",
        "spark": [0, 0, 0, 0, 1, 2, 0, 0, 0, 0, 0, 3, 0, 0],
        "fundamental": ["Array ×9", "Two Pointers ×3", "Sorting ×2", "Stack ×1"],
        "intermediate": ["Hash Table ×2", "Math ×2", "Recursion ×1"],
        "advanced": ["DP ×4", "Divide & Conquer ×2", "Monotonic Stack ×1"],
        "updated": "Dec 24, 2026 · live via GitHub Actions",
    }


def render_svg(data: dict, mode: str) -> str:
    t = THEMES[mode]
    solved = max(1, data["solved"])
    r = 50
    circ = 2 * 3.14159265 * r
    dash = circ * (data["acceptance"] / 100.0)

    bars = [
        ("Easy", f"{data['easy']} / {data['easy_total']:,}", data["easy"] / solved, t["green"]),
        ("Medium", f"{data['med']} / {data['med_total']:,}", data["med"] / solved, t["amber"]),
        ("Hard", f"{data['hard']} / {data['hard_total']:,}", data["hard"] / solved, t["sub"]),
    ]
    bars_svg = []
    by = 88
    bw = 188
    for label, txt, frac, col in bars:
        fw = max(10, bw * frac) if frac > 0 else 0
        bars_svg.append(
            f'<text x="266" y="{by}" font-size="12" font-weight="600" fill="{t["sub"]}">{label}</text>'
            f'<text x="{266 + bw}" y="{by}" text-anchor="end" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" fill="{t["text"]}">{txt}</text>'
            f'<rect x="266" y="{by + 7}" width="{bw}" height="7" rx="3.5" fill="{t["bar_bg"]}"/>'
            f'<rect class="grow" x="266" y="{by + 7}" width="{fw:.1f}" height="7" rx="3.5" fill="{col}"/>'
        )
        by += 35

    spark_svg = []
    for i, c in enumerate(data["spark"]):
        col = t["dot_dim"] if c == 0 else (t["amber"] if c < 3 else t["green"])
        op = "0.6" if c == 0 else ("0.75" if c == 1 else "1")
        spark_svg.append(
            f'<rect x="{266 + i * 13.6:.1f}" y="218" width="9.5" height="9.5" rx="2.5" fill="{col}" opacity="{op}"/>'
        )

    skill_tiers = [
        ("FUNDAMENTAL", t["green"], data["fundamental"]),
        ("INTERMEDIATE", t["blue"], data["intermediate"]),
        ("ADVANCED", t["amber"], data["advanced"]),
    ]
    skills_svg = []
    sy = 84
    for tier, col, items in skill_tiers:
        skills_svg.append(
            f'<text x="502" y="{sy}" font-family="{FONT_MONO}" font-size="10.2" font-weight="700" letter-spacing="1.6" fill="{col}">{tier}</text>'
        )
        sx = 502
        sy_box = sy + 8
        for item in items:
            # shorten long tag label cleanly
            label = item.replace("Dynamic Programming", "DP")
            pw = max(56, text_width(label, 6.2) + 18)
            if sx + pw > 844:
                sx = 502
                sy_box += 28
            skills_svg.append(
                f'<rect x="{sx}" y="{sy_box}" width="{pw}" height="22" rx="6" fill="{t["card"]}" stroke="{t["border"]}"/>'
                f'<text x="{sx + pw/2:.1f}" y="{sy_box + 14.8}" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.2" fill="{t["text"]}">{esc(label)}</text>'
            )
            sx += pw + 6
        sy = sy_box + 42

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 268" font-family="{FONT_SANS}" role="img" aria-label="Live LeetCode stats for {esc(data['username'])}: {data['solved']} of {data['available']} solved, {data['acceptance']}% acceptance.">
<style>
.ring{{stroke-dasharray:{dash:.2f} {circ:.2f};stroke-dashoffset:0;animation:draw 1.2s ease-out both}}
@keyframes draw{{from{{stroke-dashoffset:{dash:.2f}}}to{{stroke-dashoffset:0}}}}
.grow{{transform-origin:left center;animation:grow .9s ease-out both}}
@keyframes grow{{from{{transform:scaleX(0)}}to{{transform:scaleX(1)}}}}
@media (prefers-reduced-motion:reduce){{.ring,.grow{{animation:none}}}}
</style>
<rect width="880" height="268" rx="18" fill="{t["bg"]}"/>
<text x="36" y="39" font-size="20" font-weight="800" fill="{t["text"]}" letter-spacing="-0.3">LeetCode · {esc(data['username'])}</text>
<text x="36" y="59" font-family="{FONT_MONO}" font-size="11.5" fill="{t["sub"]}">Primary: {esc(data['top_lang'])} · {data['solved']} / {data['available']:,} solved</text>
<g transform="translate(702 22)">
  <rect width="142" height="28" rx="14" fill="{t["card"]}" stroke="{t["border"]}"/>
  <circle cx="15" cy="14" r="3.8" fill="{t["amber"]}"/>
  <text x="26" y="18" font-family="{FONT_MONO}" font-size="11" fill="{t["text"]}">Level: {esc(data['level'])}</text>
</g>
<line x1="236" y1="78" x2="236" y2="238" stroke="{t["border"]}"/>
<line x1="478" y1="78" x2="478" y2="238" stroke="{t["border"]}"/>
<circle cx="128" cy="134" r="{r}" fill="none" stroke="{t["bar_bg"]}" stroke-width="9"/>
<circle class="ring" cx="128" cy="134" r="{r}" fill="none" stroke="{t["green"]}" stroke-width="9" stroke-linecap="round" transform="rotate(-90 128 134)"/>
<text x="128" y="131" text-anchor="middle" font-size="22" font-weight="800" fill="{t["text"]}">{data['acceptance']:.2f}%</text>
<text x="128" y="149" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.8" letter-spacing="1.2" fill="{t["sub"]}">ACCEPTANCE</text>
<rect x="40" y="202" width="82" height="34" rx="9" fill="{t["card"]}" stroke="{t["border"]}"/>
<text x="81" y="217" text-anchor="middle" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" fill="{t["amber"]}">{data['active_days']} days</text>
<text x="81" y="230" text-anchor="middle" font-family="{FONT_MONO}" font-size="9" fill="{t["muted"]}">ACTIVE</text>
<rect x="132" y="202" width="82" height="34" rx="9" fill="{t["card"]}" stroke="{t["border"]}"/>
<text x="173" y="217" text-anchor="middle" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" fill="{t["green"]}">{data['streak']} days</text>
<text x="173" y="230" text-anchor="middle" font-family="{FONT_MONO}" font-size="9" fill="{t["muted"]}">MAX STREAK</text>
{"".join(bars_svg)}
<text x="266" y="207" font-family="{FONT_MONO}" font-size="9.8" letter-spacing="1.1" fill="{t["muted"]}">LAST 14 DAYS · {data['subs_year']} SUBS / YR</text>
{"".join(spark_svg)}
{"".join(skills_svg)}
<text x="844" y="252" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" fill="{t["muted"]}">Updated {esc(data['updated'])}</text>
</svg>
'''


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--username", default="Soumabha100")
    parser.add_argument("--out-dir", default="assets")
    parser.add_argument("--seed", action="store_true", help="Use verified Dec 24, 2026 seed data (offline)")
    args = parser.parse_args()

    out = Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    data = seed_snapshot() if args.seed else fetch_live(args.username)
    for mode in ("dark", "light"):
        p = out / f"leetcode-{mode}.svg"
        p.write_text(render_svg(data, mode), encoding="utf-8")
        print("Wrote", p)
    return 0


if __name__ == "__main__":
    sys.exit(main())
