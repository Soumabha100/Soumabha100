#!/usr/bin/env python3
"""Fetch live LeetCode stats for Soumabha100 and render rich minimal dual-mode SVGs.

Zero third-party dependencies — runs automatically via GitHub Actions every 15 min.
Matches the exact #0B0F19 / #F8FAFC minimal design system used in hero & stack SVGs.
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
    problemsSolvedBeatsPercentage { difficulty percentage }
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
  recentAcSubmissionList(username: $username, limit: 3) {
    title
    timestamp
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
        "dot_dim": "#192438",
        "heat_1": "#294D2B",
        "heat_2": "#467F34",
        "heat_3": "#6DB33F",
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
        "dot_dim": "#E8EEF5",
        "heat_1": "#C6E3B7",
        "heat_2": "#7EBB5E",
        "heat_3": "#3F7D1F",
    },
}

FONT_SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,'Noto Sans',Helvetica,Arial,sans-serif"
FONT_MONO = "ui-monospace,SFMono-Regular,'Cascadia Mono','Segoe UI Mono',Menlo,Consolas,'Liberation Mono',monospace"


def esc(s: str) -> str:
    return html.escape(str(s), quote=True)


def text_width(label: str, px_per_char: float = 6.2) -> int:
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


def format_rank(rank: int) -> str:
    if rank >= 1_000_000:
        return f"~{rank / 1_000_000:.1f}M"
    if rank >= 1_000:
        return f"{rank:,}"
    return f"#{rank}"


def short_title(title: str, max_len: int = 24) -> str:
    return title if len(title) <= max_len else title[: max_len - 1].rstrip() + "…"


def fetch_live(username: str) -> dict:
    payload = json.dumps({"query": QUERY, "variables": {"username": username}}).encode()
    req = urllib.request.Request(
        GRAPHQL_URL,
        data=payload,
        headers={
            "Content-Type": "application/json",
            "Referer": f"https://leetcode.com/u/{username}/",
            "User-Agent": "Mozilla/5.0 (compatible; GitHub-Profile-Card/2.0)",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        raw = json.loads(resp.read().decode())

    user = raw["data"]["matchedUser"]
    totals = {q["difficulty"]: q["count"] for q in raw["data"]["allQuestionsCount"]}
    ac_map = {s["difficulty"]: s for s in user["submitStatsGlobal"]["acSubmissionNum"]}
    all_map = {s["difficulty"]: s for s in user["submitStatsGlobal"]["totalSubmissionNum"]}
    beats_map = {
        b["difficulty"]: b["percentage"]
        for b in (user.get("problemsSolvedBeatsPercentage") or [])
        if b.get("percentage") is not None
    }

    total_solved = ac_map["All"]["count"]
    total_avail = totals["All"]
    ac_subs = ac_map["All"]["submissions"]
    total_subs = all_map["All"]["submissions"]
    acceptance = (ac_subs / total_subs * 100.0) if total_subs else 0.0

    cal = json.loads(user["userCalendar"]["submissionCalendar"] or "{}")
    today = dt.datetime.now(dt.timezone.utc).date()
    day_counts: dict[dt.date, int] = {}
    for ts_str, cnt in cal.items():
        d = dt.datetime.fromtimestamp(int(ts_str), dt.timezone.utc).date()
        day_counts[d] = day_counts.get(d, 0) + int(cnt)
    # 28-day heatmap (4 rows? No, single sleek 28-day strip — super compact & readable)
    heat = [day_counts.get(today - dt.timedelta(days=27 - i), 0) for i in range(28)]
    subs_year = sum(c for d, c in day_counts.items() if (today - d).days < 365)

    langs = sorted(user["languageProblemCount"], key=lambda x: x["problemsSolved"], reverse=True)
    top_lang = langs[0] if langs else {"languageName": "Java", "problemsSolved": 0}

    def top_tags(items: list[dict], limit: int = 3) -> list[str]:
        s = sorted(items, key=lambda x: x["problemsSolved"], reverse=True)[:limit]
        return [
            f"{x['tagName'].replace('Dynamic Programming', 'DP').replace('Divide and Conquer', 'Div & Conq').replace('Monotonic Stack', 'Mono Stack')} ×{x['problemsSolved']}"
            for x in s
            if x["problemsSolved"] > 0
        ]

    tags = user["tagProblemCounts"]
    recent_raw = raw["data"].get("recentAcSubmissionList") or []
    recent = []
    for item in recent_raw[:2]:
        d = dt.datetime.fromtimestamp(int(item["timestamp"]), dt.timezone.utc).strftime("%b %d")
        recent.append((short_title(item["title"], 25), d))

    level = (
        "Foundation" if total_solved < 50 else
        "Intermediate" if total_solved < 200 else
        "Strong" if total_solved < 500 else
        "Advanced"
    )

    return {
        "username": user["username"],
        "ranking": format_rank(user["profile"]["ranking"]),
        "solved": total_solved,
        "available": total_avail,
        "easy": ac_map["Easy"]["count"],
        "easy_total": totals["Easy"],
        "easy_beats": beats_map.get("Easy"),
        "med": ac_map["Medium"]["count"],
        "med_total": totals["Medium"],
        "med_beats": beats_map.get("Medium"),
        "hard": ac_map["Hard"]["count"],
        "hard_total": totals["Hard"],
        "hard_beats": beats_map.get("Hard"),
        "acceptance": round(acceptance, 2),
        "total_subs": total_subs,
        "subs_year": subs_year,
        "active_days": user["userCalendar"]["totalActiveDays"],
        "streak": user["userCalendar"]["streak"],
        "top_lang": f"{top_lang['languageName']} ({top_lang['problemsSolved']})",
        "level": level,
        "heat": heat,
        "recent": recent,
        "fundamental": top_tags(tags["fundamental"], 4),
        "intermediate": top_tags(tags["intermediate"], 3),
        "advanced": top_tags(tags["advanced"], 3),
        "updated": dt.datetime.now(dt.timezone.utc).strftime("%b %d, %Y · %H:%M UTC"),
    }


def seed_snapshot() -> dict:
    """Verified live snapshot from Dec 24, 2026 (offline preview/seed)."""
    heat = [0] * 28
    # Exact UTC counts: Dec 14 (1), Dec 15 (2), Dec 21 (3) inside 28-day window ending Dec 24
    heat[17] = 1
    heat[18] = 2
    heat[24] = 3
    return {
        "username": "Soumabha100",
        "ranking": "~5.0M",
        "solved": 10,
        "available": 4152,
        "easy": 8,
        "easy_total": 982,
        "easy_beats": 21.33,
        "med": 1,
        "med_total": 2166,
        "med_beats": 0.0,
        "hard": 1,
        "hard_total": 1004,
        "hard_beats": 0.0,
        "acceptance": 90.91,
        "total_subs": 11,
        "subs_year": 7,
        "active_days": 4,
        "streak": 2,
        "top_lang": "Java (10)",
        "level": "Foundation",
        "heat": heat,
        "recent": [
            ("Squares of a Sorted Array", "Dec 21"),
            ("Majority Element", "Dec 21"),
        ],
        "fundamental": ["Array ×9", "Two Pointers ×3", "Sorting ×2", "Stack ×1"],
        "intermediate": ["Hash Table ×2", "Math ×2", "Recursion ×1"],
        "advanced": ["DP ×4", "Div & Conq ×2", "Mono Stack ×1"],
        "updated": "Dec 24, 2026 · live via Actions",
    }


def render_svg(data: dict, mode: str) -> str:
    t = THEMES[mode]
    solved = max(1, data["solved"])
    r = 46
    circ = 2 * 3.14159265 * r
    dash = circ * (data["acceptance"] / 100.0)

    bars = [
        ("Easy", f"{data['easy']} / {data['easy_total']:,}", data["easy_beats"], data["easy"] / solved, t["green"]),
        ("Medium", f"{data['med']} / {data['med_total']:,}", data["med_beats"], data["med"] / solved, t["amber"]),
        ("Hard", f"{data['hard']} / {data['hard_total']:,}", data["hard_beats"], data["hard"] / solved, t["sub"]),
    ]
    bars_svg = []
    by = 104
    bw = 210
    for label, txt, beats, frac, col in bars:
        fw = max(12, bw * frac) if frac > 0 else 0
        beats_txt = f" · Beats {beats:.1f}%" if beats and beats > 0 else ""
        bars_svg.append(
            f'<text x="274" y="{by}" font-size="12" font-weight="600" fill="{t["sub"]}">{label}'
            f'<tspan font-family="{FONT_MONO}" font-size="9.5" fill="{t["muted"]}">{esc(beats_txt)}</tspan></text>'
            f'<text x="{274 + bw}" y="{by}" text-anchor="end" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" fill="{t["text"]}">{txt}</text>'
            f'<rect x="274" y="{by + 7}" width="{bw}" height="7" rx="3.5" fill="{t["bar_bg"]}"/>'
            f'<rect class="grow" x="274" y="{by + 7}" width="{fw:.1f}" height="7" rx="3.5" fill="{col}"/>'
        )
        by += 37

    # 28-day heatmap (2 rows × 14 cols — ultra clean GitHub style)
    heat_svg = []
    cell = 11.5
    gap = 3.5
    for idx, c in enumerate(data["heat"]):
        row = idx // 14
        col_i = idx % 14
        fill = t["dot_dim"] if c == 0 else (t["heat_1"] if c == 1 else (t["heat_2"] if c == 2 else t["heat_3"]))
        hx = 274 + col_i * (cell + gap)
        hy = 236 + row * (cell + gap)
        heat_svg.append(f'<rect x="{hx:.1f}" y="{hy:.1f}" width="{cell}" height="{cell}" rx="2.5" fill="{fill}"/>')

    # Right column: DSA skill tiers + Recent Accepted
    skill_tiers = [
        ("FUNDAMENTAL", t["green"], data["fundamental"]),
        ("INTERMEDIATE", t["blue"], data["intermediate"]),
        ("ADVANCED", t["amber"], data["advanced"]),
    ]
    skills_svg = []
    sy = 100
    for tier, col, items in skill_tiers:
        skills_svg.append(
            f'<text x="530" y="{sy}" font-family="{FONT_MONO}" font-size="9.8" font-weight="700" letter-spacing="1.5" fill="{col}">{tier}</text>'
        )
        sx = 530
        sy_box = sy + 7
        for item in items:
            pw = max(52, text_width(item, 6.1) + 18)
            if sx + pw > 866:
                sx = 530
                sy_box += 26
            skills_svg.append(
                f'<rect x="{sx}" y="{sy_box}" width="{pw}" height="21" rx="6" fill="{t["card"]}" stroke="{t["border"]}"/>'
                f'<text x="{sx + pw/2:.1f}" y="{sy_box + 14.3}" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.8" fill="{t["text"]}">{esc(item)}</text>'
            )
            sx += pw + 6
        sy = sy_box + 37

    # Recent AC compact footer inside right column
    rec_svg = [
        f'<text x="530" y="236" font-family="{FONT_MONO}" font-size="9.6" font-weight="700" letter-spacing="1.4" fill="{t["muted"]}">RECENT ACCEPTED</text>'
    ]
    ry = 252
    for title, date_txt in data["recent"][:2]:
        rec_svg.append(
            f'<circle cx="534" cy="{ry - 3.5}" r="2.8" fill="{t["green"]}"/>'
            f'<text x="544" y="{ry}" font-size="11" fill="{t["text"]}">{esc(title)}</text>'
            f'<text x="862" y="{ry}" text-anchor="end" font-family="{FONT_MONO}" font-size="10" fill="{t["muted"]}">{esc(date_txt)}</text>'
        )
        ry += 17

    # 3 metric tiles under the acceptance ring
    tiles = [
        ("ACTIVE", f"{data['active_days']}d", t["amber"], 36),
        ("STREAK", f"{data['streak']}d", t["green"], 104),
        ("SUBS", f"{data['total_subs']}", t["blue"], 172),
    ]
    tiles_svg = "".join(
        f'<rect x="{tx}" y="218" width="60" height="42" rx="9" fill="{t["card"]}" stroke="{t["border"]}"/>'
        f'<text x="{tx + 30}" y="237" text-anchor="middle" font-family="{FONT_MONO}" font-size="13" font-weight="700" fill="{col}">{val}</text>'
        f'<text x="{tx + 30}" y="251" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.6" letter-spacing="0.8" fill="{t["muted"]}">{lbl}</text>'
        for lbl, val, col, tx in tiles
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 310" font-family="{FONT_SANS}" role="img" aria-label="Live LeetCode stats for {esc(data['username'])}: {data['solved']} of {data['available']} solved, {data['acceptance']}% acceptance, {data['active_days']} active days, {data['streak']} max streak.">
<style>
.ring{{stroke-dasharray:{dash:.2f} {circ:.2f};stroke-dashoffset:0;animation:draw 1.1s ease-out both}}
@keyframes draw{{from{{stroke-dashoffset:{dash:.2f}}}to{{stroke-dashoffset:0}}}}
.grow{{transform-origin:left center;animation:grow .8s ease-out both}}
@keyframes grow{{from{{transform:scaleX(0)}}to{{transform:scaleX(1)}}}}
@media (prefers-reduced-motion:reduce){{.ring,.grow{{animation:none}}}}
</style>
<rect width="900" height="310" rx="18" fill="{t["bg"]}"/>
<text x="36" y="42" font-size="22" font-weight="800" fill="{t["text"]}" letter-spacing="-0.4">LeetCode · {esc(data['username'])}</text>
<text x="36" y="63" font-family="{FONT_MONO}" font-size="11.5" fill="{t["sub"]}">Primary: {esc(data['top_lang'])} · {data['solved']} / {data['available']:,} solved · Rank {esc(data['ranking'])}</text>
<g transform="translate(722 26)">
  <rect width="142" height="28" rx="14" fill="{t["card"]}" stroke="{t["border"]}"/>
  <circle cx="15" cy="14" r="3.8" fill="{t["amber"]}"/>
  <text x="26" y="18" font-family="{FONT_MONO}" font-size="11" fill="{t["text"]}">Level: {esc(data['level'])}</text>
</g>
<line x1="36" y1="80" x2="864" y2="80" stroke="{t["border"]}" opacity="0.7"/>
<line x1="252" y1="96" x2="252" y2="262" stroke="{t["border"]}" opacity="0.7"/>
<line x1="506" y1="96" x2="506" y2="262" stroke="{t["border"]}" opacity="0.7"/>

<!-- Left: Acceptance ring + tiles -->
<circle cx="134" cy="150" r="{r}" fill="none" stroke="{t["bar_bg"]}" stroke-width="8.5"/>
<circle class="ring" cx="134" cy="150" r="{r}" fill="none" stroke="{t["green"]}" stroke-width="8.5" stroke-linecap="round" transform="rotate(-90 134 150)"/>
<text x="134" y="147" text-anchor="middle" font-size="20.5" font-weight="800" fill="{t["text"]}">{data['acceptance']:.1f}%</text>
<text x="134" y="164" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.8" letter-spacing="1.2" fill="{t["sub"]}">ACCEPTANCE</text>
{tiles_svg}

<!-- Middle: Bars + 28-day heatmap -->
{"".join(bars_svg)}
<text x="274" y="226" font-family="{FONT_MONO}" font-size="9.5" letter-spacing="1.1" fill="{t["muted"]}">LAST 28 DAYS · {data['subs_year']} SUBS / YR</text>
{"".join(heat_svg)}

<!-- Right: DSA tags + recent AC -->
{"".join(skills_svg)}
{"".join(rec_svg)}

<text x="864" y="295" text-anchor="end" font-family="{FONT_MONO}" font-size="9.2" fill="{t["muted"]}">Auto-updated · {esc(data['updated'])}</text>
</svg>
'''


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--username", default="Soumabha100")
    parser.add_argument("--out-dir", default="assets")
    parser.add_argument("--seed", action="store_true")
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
