#!/usr/bin/env python3
"""Fetch live LeetCode stats for Soumabha100 and render rich minimal dual-mode SVGs.

Zero third-party dependencies — runs automatically via GitHub Actions every day.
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
    problemsSolvedBeatsStats { difficulty percentage }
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
  recentAcSubmissionList(username: $username, limit: 20) {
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
        "easy": "#4FB8A8",
        "medium": "#D9A441",
        "hard": "#D9706F",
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
        "easy": "#0F7F72",
        "medium": "#946200",
        "hard": "#B83B3B",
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
        for b in (user.get("problemsSolvedBeatsStats") or [])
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
    # 26 full weeks, Sunday first, ending with the current week
    start = today - dt.timedelta(days=(today.weekday() + 1) % 7 + 25 * 7)
    heat = [day_counts.get(start + dt.timedelta(days=i), 0) for i in range((today - start).days + 1)]
    subs_year = sum(c for d, c in day_counts.items() if (today - d).days < 365)

    langs = sorted(user["languageProblemCount"], key=lambda x: x["problemsSolved"], reverse=True)
    top_lang = langs[0] if langs else {"languageName": "Java", "problemsSolved": 0}

    tags = user["tagProblemCounts"]
    every = tags["fundamental"] + tags["intermediate"] + tags["advanced"]
    topics = [(x["tagName"], x["problemsSolved"])
              for x in sorted(every, key=lambda x: -x["problemsSolved"]) if x["problemsSolved"] > 0][:6]

    recent, seen = [], set()
    for item in raw["data"].get("recentAcSubmissionList") or []:
        if item["title"] in seen:
            continue
        seen.add(item["title"])
        d = dt.datetime.fromtimestamp(int(item["timestamp"]), dt.timezone.utc).strftime("%b %d")
        recent.append((item["title"], d))

    return {
        "username": user["username"],
        "solved": total_solved,
        "easy": ac_map["Easy"]["count"], "easy_total": totals["Easy"],
        "med": ac_map["Medium"]["count"], "med_total": totals["Medium"],
        "hard": ac_map["Hard"]["count"], "hard_total": totals["Hard"],
        "acceptance": acceptance,
        "total_subs": total_subs,
        "subs_year": subs_year,
        "active_days": user["userCalendar"]["totalActiveDays"],
        "streak": user["userCalendar"]["streak"],
        "language": top_lang["languageName"],
        "heat": heat,
        "topics": topics,
        "recent": recent[:6],
        "updated": dt.datetime.now(dt.timezone.utc).strftime("%b %d, %Y"),
    }


def seed_snapshot() -> dict:
    """Offline preview data, taken from the card published on Dec 27, 2026."""
    today = dt.date(2026, 12, 27)
    start = today - dt.timedelta(days=(today.weekday() + 1) % 7 + 25 * 7)
    days = {dt.date(2026, 12, d): c for d, c in ((14, 1), (15, 2), (21, 3), (25, 1))}
    return {
        "username": "Soumabha100", "solved": 11,
        "easy": 9, "easy_total": 983, "med": 1, "med_total": 2168, "hard": 1, "hard_total": 1005,
        "acceptance": 91.67, "total_subs": 12, "subs_year": 8, "active_days": 5, "streak": 2,
        "language": "Java",
        "heat": [days.get(start + dt.timedelta(days=i), 0) for i in range((today - start).days + 1)],
        "topics": [("Array", 10), ("Dynamic Programming", 4), ("Two Pointers", 3),
                   ("Sorting", 2), ("Hash Table", 2), ("Math", 2)],
        "recent": [("Find Pivot Index", "Dec 25"), ("Squares of a Sorted Array", "Dec 21"),
                   ("Majority Element", "Dec 21")],
        "updated": "Dec 27, 2026",
    }


def render_svg(data: dict, mode: str) -> str:
    t = THEMES[mode]
    out: list[str] = []

    def text(x, y, value, size=12, fill="text", weight=400, extra=""):
        out.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" '
                   f'fill="{t.get(fill, fill)}" {extra}>{esc(value)}</text>')

    def label(x, y, value):
        text(x, y, value, 10.5, "muted", 700, 'letter-spacing="1.8"')

    def panel(x, y, w, h, delay):
        out.append(f'<g class="up" style="animation-delay:{delay}s"><rect x="{x}" y="{y}" width="{w}" '
                   f'height="{h}" rx="14" fill="{t["card"]}" stroke="{t["border"]}"/>')

    mono = f'font-family="{FONT_MONO}"'
    levels = (("Easy", "easy", t["easy"]), ("Medium", "med", t["medium"]), ("Hard", "hard", t["hard"]))

    # header
    text(32, 42, "LEETCODE", 11, "medium", 700, 'letter-spacing="2.6"')
    text(32, 70, data["username"], 25, weight=800, extra='letter-spacing="-0.5"')
    text(868, 46, f'Data structures & algorithms in {data["language"]}', 12.5, "sub", extra='text-anchor="end"')
    text(868, 68, f'Updated {data["updated"]}', 10.5, "muted", extra=f'text-anchor="end" {mono}')

    # solved ring, split by difficulty
    panel(32, 92, 176, 160, 0)
    r, cx, cy = 56, 120, 172
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{t["bar_bg"]}" stroke-width="9"/>')
    offset, total = 0.0, max(1, data["solved"])
    for i, (_, key, col) in enumerate(levels):
        share = data[key] / total * 100
        if share <= 0:
            continue
        seg = max(share - 1.6, 0.6)
        out.append(f'<circle class="seg" style="animation-delay:{0.3 + i * 0.2}s" cx="{cx}" cy="{cy}" r="{r}" fill="none" '
                   f'stroke="{col}" stroke-width="9" pathLength="100" stroke-dasharray="{seg:.2f} {100 - seg:.2f}" '
                   f'stroke-dashoffset="{-offset:.2f}" transform="rotate(-90 {cx} {cy})"/>')
        offset += share
    text(cx, cy + 6, str(data["solved"]), 34, weight=800, extra='text-anchor="middle"')
    text(cx, cy + 25, "solved", 11, "sub", extra='text-anchor="middle"')
    out.append("</g>")

    # one tile per difficulty
    for i, (name, key, col) in enumerate(levels):
        x = 220 + i * 138
        panel(x, 92, 126, 160, 0.1 + i * 0.1)
        out.append(f'<rect x="{x + 18}" y="112" width="26" height="3" rx="1.5" fill="{col}"/>')
        text(x + 18, 143, name, 13, col, 700)
        text(x + 16, 196, str(data[key]), 40, weight=800)
        text(x + 18, 226, f'of {data[key + "_total"]:,}', 11, "muted", extra=mono)
        out.append("</g>")

    # summary numbers
    panel(634, 92, 234, 160, 0.4)
    stats = (("ACCEPTANCE", f'{data["acceptance"]:.1f}%'), ("SUBMISSIONS", str(data["total_subs"])),
             ("ACTIVE DAYS", str(data["active_days"])), ("BEST STREAK", f'{data["streak"]} days'))
    for i, (name, value) in enumerate(stats):
        x, y = 650 + (i % 2) * 108, 128 + (i // 2) * 72
        label(x, y, name)
        text(x, y + 30, value, 22, weight=750)
    out.append("</g>")

    # activity: 26 weeks
    panel(32, 264, 404, 160, 0.5)
    label(50, 290, "ACTIVITY · LAST 26 WEEKS")
    ramp = (t["dot_dim"], t["heat_1"], t["heat_2"], t["heat_3"])
    last = len(data["heat"]) - 1
    for i, c in enumerate(data["heat"]):
        week, day = divmod(i, 7)
        cls = "today" if i == last else "cell"
        out.append(f'<rect class="{cls}" style="animation-delay:{0.6 + week * 0.03:.2f}s" x="{51 + week * 14.3:.1f}" '
                   f'y="{304 + day * 14.3:.1f}" width="11" height="11" rx="2.5" fill="{ramp[min(c, 3)]}"'
                   f'{f""" stroke="{t["sub"]}" """ if i == last else ""}/>')
    out.append("</g>")

    # topics
    panel(448, 264, 420, 160, 0.6)
    label(468, 290, "TOP TOPICS · PROBLEMS SOLVED")
    peak = max([n for _, n in data["topics"]] or [1])
    for i, (name, n) in enumerate(data["topics"]):
        y = 314 + i * 19
        text(468, y, name, 11.5, "sub")
        out.append(f'<rect x="608" y="{y - 7}" width="212" height="5" rx="2.5" fill="{t["bar_bg"]}"/>'
                   f'<rect class="grow" style="animation-delay:{0.7 + i * 0.08:.2f}s" x="608" y="{y - 7}" '
                   f'width="{212 * n / peak:.1f}" height="5" rx="2.5" fill="{t["blue"]}"/>')
        text(848, y, str(n), 11.5, weight=700, extra=f'text-anchor="end" {mono}')
    out.append("</g>")

    # recent solves, two columns
    rows = (len(data["recent"]) + 1) // 2
    height = 500 + max(rows, 1) * 24
    panel(32, 436, 836, height - 456, 0.7)
    label(50, 462, "RECENTLY SOLVED")
    for i, (title, date) in enumerate(data["recent"]):
        x, y = 50 + (i % 2) * 418, 488 + (i // 2) * 24
        out.append(f'<path d="M{x} {y - 4}l3.5 3.5 6-7" fill="none" stroke="{t["easy"]}" stroke-width="1.8" '
                   'stroke-linecap="round" stroke-linejoin="round"/>')
        text(x + 18, y, short_title(title, 38), 12.5)
        text(x + 382, y, date, 10.5, "muted", extra=f'text-anchor="end" {mono}')
    out.append("</g>")

    body = "\n".join(out)
    summary = (f'LeetCode {data["username"]}: {data["solved"]} solved ({data["easy"]} easy, {data["med"]} medium, '
               f'{data["hard"]} hard), {data["acceptance"]:.1f}% acceptance, {data["active_days"]} active days.')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 {height}" font-family="{FONT_SANS}" role="img" aria-label="{esc(summary)}">
<style>
.up{{animation:up .7s cubic-bezier(.2,.7,.2,1) both}}@keyframes up{{from{{opacity:0;transform:translateY(10px)}}}}
.seg{{animation:seg .9s ease-out both}}@keyframes seg{{from{{stroke-dasharray:0 100}}}}
.grow{{transform-box:fill-box;transform-origin:left;animation:grow .9s cubic-bezier(.2,.7,.2,1) both}}@keyframes grow{{from{{transform:scaleX(0)}}}}
.cell{{animation:fade .5s ease-out both}}@keyframes fade{{from{{opacity:0}}}}
.today{{animation:pulse 2.4s ease-in-out infinite}}@keyframes pulse{{50%{{opacity:.35}}}}
.edge{{stroke-dasharray:12 88;animation:edge 8s linear infinite}}@keyframes edge{{to{{stroke-dashoffset:-100}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.edge{{display:none}}}}
</style>
<rect width="900" height="{height}" rx="20" fill="{t["bg"]}"/>
<rect x=".5" y=".5" width="899" height="{height - 1}" rx="19.5" fill="none" stroke="{t["border"]}"/>
<rect class="edge" x=".75" y=".75" width="898.5" height="{height - 1.5}" rx="19.25" fill="none" stroke="{t["medium"]}" stroke-width="1.5" opacity=".7" pathLength="100"/>
{body}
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
