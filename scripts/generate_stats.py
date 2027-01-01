"""Generates sleek native 840x300 assets/contributions.svg from live GitHub GraphQL data.

100% Python stdlib so GitHub Actions runs with zero extra packages.
Zero redundant 53x7 squares (GitHub already displays the green contribution grid below).
Features:
  - 4 high-contrast KPI columns (Contributions, Commits, Original Repos, Active Days)
  - Symmetrical 52-week audio-style commit waveform (perceptual power scaling + breathing stems)
  - Animated commit-to-language Bezier particle flow streams
  - High-legibility Top Languages panel (13px bold sans-serif, excl. HTML/CSS)
"""
import datetime as dt
import json
import os
import urllib.request
from pathlib import Path
from xml.sax.saxutils import escape

LOGIN = os.environ.get("GH_LOGIN", "naawal894")
OUT_FILE = Path(__file__).resolve().parent.parent / "assets" / "contributions.svg"

EXCLUDE_LANGS = {
    s.strip()
    for s in os.environ.get("EXCLUDE_LANGS", "HTML,CSS").split(",")
    if s.strip()
}
EXCLUDE_REPOS = {
    s.strip()
    for s in os.environ.get(
        "EXCLUDE_REPOS",
        "lucid,BSSE-A_242211_NAWAL_FATEH,Front-End-Web-Project,todo.application",
    ).split(",")
    if s.strip()
}

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"

BG = "#0D1117"
TRACK = "#18202C"
RULE = "#21262D"
INK = "#F0F6FC"
BODY = "#E6EDF3"
MUTED = "#9198A1"
DIM = "#7D8590"
CYAN = "#67E8F9"
BLUE = "#79C0FF"
LILAC = "#CBB5E8"
EMERALD = "#4ADE80"
LANG_RAMP = [BLUE, EMERALD, LILAC, CYAN, "#9198A1"]

QUERY = """
query($login:String!){
  user(login:$login){
    contributionsCollection{
      totalCommitContributions
      restrictedContributionsCount
      contributionCalendar{
        totalContributions
        weeks{
          firstDay
          contributionDays{
            contributionCount
            date
          }
        }
      }
    }
    repositories(ownerAffiliations:OWNER,isFork:false,first:100){
      totalCount
      nodes{
        name
        languages(first:8,orderBy:{field:SIZE,direction:DESC}){
          edges{
            size
            node{ name }
          }
        }
      }
    }
  }
}"""


def fetch():
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": LOGIN}}).encode("utf-8"),
        headers={
            "Authorization": f"bearer {os.environ['GH_TOKEN']}",
            "User-Agent": "profile-contributions-telemetry",
        },
    )
    with urllib.request.urlopen(req) as resp:
        payload = json.load(resp)
    if "errors" in payload:
        raise SystemExit(payload["errors"])
    return payload["data"]["user"]


def compute_streaks(days):
    longest = cur = run = active_days = 0
    for d in days:
        if d["contributionCount"] > 0:
            active_days += 1
            run += 1
            longest = max(longest, run)
        else:
            run = 0
    seq = list(reversed(days))
    if seq and seq[0]["contributionCount"] == 0:
        seq = seq[1:]
    for d in seq:
        if d["contributionCount"] > 0:
            cur += 1
        else:
            break
    return active_days, cur, longest


def compute_languages(repo_nodes):
    langs = {}
    for repo in repo_nodes:
        if repo["name"] in EXCLUDE_REPOS:
            continue
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            if name in EXCLUDE_LANGS:
                continue
            langs[name] = langs.get(name, 0) + edge["size"]
    total = sum(langs.values()) or 1
    top = sorted(langs.items(), key=lambda kv: -kv[1])[:5]
    return [(name, size / total) for name, size in top]


def render_svg(stats: dict) -> str:
    # ─── Top KPI Strip (y=18..96) ────────────────────────────────────────
    kpi_x = [24, 228, 432, 636]
    kpis = [
        ("Contributions (12m)", str(stats["contributions"]), "rolling 52 weeks"),
        ("Total Commits", str(stats["commits"]), "public + private"),
        ("Original Repos", str(stats["repos"]), "non-fork repositories"),
        ("Active Days", str(stats["active_days"]), f"{stats['longest']}d max streak · {stats['cur']}d cur"),
    ]
    kpi_elems = []
    for x, (label, val, sub) in zip(kpi_x, kpis):
        kpi_elems.append(
            f'<text x="{x}" y="38" font-family="{SANS}" font-size="12" font-weight="500" fill="{MUTED}">{escape(label)}</text>'
            f'<text x="{x}" y="74" font-family="{SANS}" font-size="31" font-weight="700" fill="{INK}">{escape(val)}</text>'
            f'<text x="{x}" y="92" font-family="{SANS}" font-size="11.5" fill="{DIM}">{escape(sub)}</text>'
        )

    # ─── Bottom Left: Symmetrical 52-Week Commit Waveform (x=24..424) ───
    weeks = stats["weeks"]
    week_dates = stats["week_dates"]
    n = max(1, len(weeks))
    wx0 = 28.0
    ww = 392.0
    center_y = 204.0
    max_half = 48.0
    step = ww / max(1, n - 1) if n > 1 else ww
    peak = max(stats["peak"], 1)

    stems = []
    months = []
    last_month = None
    last_lx = -999.0
    peak_x = wx0

    for i, val in enumerate(weeks):
        cx = wx0 + i * step
        if val == stats["peak"] and val > 0:
            peak_x = cx

        if val == 0:
            stems.append(
                f'<rect x="{cx - 1.7:.1f}" y="{center_y - 1.5:.1f}" width="3.4" height="3" rx="1.5" fill="{RULE}"/>'
            )
        else:
            half_h = max(4.5, ((val / peak) ** 0.55) * max_half)
            if val >= 0.5 * peak:
                col = CYAN
            elif val >= 10:
                col = "#58A6FF"
            else:
                col = "#2E6B9E"
            delay = (i * 0.09) % 2.8
            stems.append(
                f'<rect x="{cx - 1.7:.1f}" y="{center_y - half_h:.1f}" width="3.4" height="{half_h * 2:.1f}" rx="1.7" fill="{col}">'
                f'<animate attributeName="fill-opacity" values="0.72;1;0.72" begin="{delay:.2f}s" dur="3.0s" repeatCount="indefinite"/>'
                f'<title>{escape(week_dates[i]) if i < len(week_dates) else ""}: {val}</title></rect>'
            )

        if i < len(week_dates):
            d = dt.date.fromisoformat(week_dates[i])
            if d.month != last_month:
                last_month = d.month
                if cx - last_lx >= 48.0 and cx <= 398.0:
                    months.append(
                        f'<text x="{cx:.1f}" y="276" font-family="{SANS}" font-size="10.5" fill="{MUTED}">{d.strftime("%b")}</text>'
                    )
                    last_lx = cx

    # ─── Center: Animated Commit-to-Language Bezier Particle Flow ─────────
    top_langs = stats["top_langs"]
    row_centers = [155.0, 180.0, 205.0, 230.0, 255.0]
    emit_x, emit_y = 434.0, center_y
    end_x = 524.0

    flow_defs = []
    flow_ribbons = []
    flow_particles = []
    lang_rows = []

    bar_x, bar_w = 638.0, 114.0

    for i, (name, pct) in enumerate(top_langs):
        yc = row_centers[i]
        col = LANG_RAMP[i % len(LANG_RAMP)]
        sw = max(1.3, pct * 8.5)
        pid = f"flow{i}"
        d_path = f"M{emit_x:.1f},{emit_y:.1f} C476.0,{emit_y:.1f} 482.0,{yc:.1f} {end_x:.1f},{yc:.1f}"

        flow_defs.append(f'<path id="{pid}" d="{d_path}"/>')
        flow_ribbons.append(
            f'<path d="{d_path}" fill="none" stroke="{col}" stroke-width="{sw:.2f}" stroke-opacity="0.28" stroke-linecap="round"/>'
        )
        dur = 2.1 + i * 0.42
        begin = i * 0.35
        flow_particles.append(
            f'<circle r="2.3" fill="{col}">'
            f'<animateMotion dur="{dur:.2f}s" begin="{begin:.2f}s" repeatCount="indefinite"><mpath href="#{pid}"/></animateMotion>'
            f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.15;0.85;1" dur="{dur:.2f}s" begin="{begin:.2f}s" repeatCount="indefinite"/>'
            f'</circle>'
        )
        # Second staggered particle on dominant language stream
        if i == 0:
            flow_particles.append(
                f'<circle r="2.0" fill="{INK}">'
                f'<animateMotion dur="{dur:.2f}s" begin="{dur / 2:.2f}s" repeatCount="indefinite"><mpath href="#{pid}"/></animateMotion>'
                f'<animate attributeName="opacity" values="0;0.95;0.95;0" keyTimes="0;0.15;0.85;1" dur="{dur:.2f}s" begin="{dur / 2:.2f}s" repeatCount="indefinite"/>'
                f'</circle>'
            )

        # High-legibility Right Language Row
        fw = max(4.0, pct * bar_w)
        lang_rows.append(
            f'<rect x="530" y="{yc - 4.5:.1f}" width="9" height="9" rx="2.5" fill="{col}"/>'
            f'<text x="546" y="{yc + 4.5:.1f}" font-family="{SANS}" font-size="13" font-weight="600" fill="{INK}">{escape(name)}</text>'
            f'<rect x="{bar_x:.1f}" y="{yc - 3.5:.1f}" width="{bar_w:.1f}" height="7" rx="3.5" fill="{TRACK}"/>'
            f'<rect x="{bar_x:.1f}" y="{yc - 3.5:.1f}" width="{fw:.1f}" height="7" rx="3.5" fill="{col}">'
            f'<animate attributeName="fill-opacity" values="0.82;1;0.82" begin="{i * 0.35:.2f}s" dur="3.4s" repeatCount="indefinite"/>'
            f'</rect>'
            f'<text x="816" y="{yc + 4.5:.1f}" text-anchor="end" font-family="{SANS}" font-size="12.5" font-weight="600" fill="{BODY}">{pct * 100:.1f}%</text>'
        )

    aria = (
        f"GitHub activity for {LOGIN}: {stats['contributions']} contributions, "
        f"{stats['commits']} commits, {stats['repos']} original repositories, "
        f"{stats['active_days']} active days in the past 12 months."
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 300" width="840" height="300" role="img" aria-label="{escape(aria)}">
  <defs>
    {''.join(flow_defs)}
  </defs>

  <!-- Outer card -->
  <rect x="0.5" y="0.5" width="839" height="299" rx="6" fill="{BG}" stroke="{RULE}" stroke-width="1"/>

  <!-- Top KPI strip -->
  <line x1="210" y1="18" x2="210" y2="96" stroke="{RULE}" stroke-width="1"/>
  <line x1="414" y1="18" x2="414" y2="96" stroke="{RULE}" stroke-width="1"/>
  <line x1="618" y1="18" x2="618" y2="96" stroke="{RULE}" stroke-width="1"/>
  {''.join(kpi_elems)}
  <line x1="24" y1="106" x2="816" y2="106" stroke="{RULE}" stroke-width="1"/>

  <!-- Left: Symmetrical 52-Week Commit Waveform -->
  <text x="24" y="130" font-family="{SANS}" font-size="13" font-weight="600" fill="{BODY}">52-Week Commit Waveform</text>
  <text x="424" y="130" text-anchor="end" font-family="{SANS}" font-size="12" font-weight="600" fill="{BLUE}">Peak: {stats['peak']} / wk</text>

  <line x1="24" y1="156" x2="424" y2="156" stroke="{RULE}" stroke-width="0.8" stroke-dasharray="2 4"/>
  <line x1="24" y1="{center_y:.1f}" x2="434" y2="{center_y:.1f}" stroke="{RULE}" stroke-width="1"/>
  <line x1="24" y1="252" x2="424" y2="252" stroke="{RULE}" stroke-width="0.8" stroke-dasharray="2 4"/>
  {''.join(stems)}

  <!-- Subtle pulsing peak ring on top of highest week -->
  <circle cx="{peak_x:.1f}" cy="{center_y - max_half:.1f}" r="3.5" fill="none" stroke="{CYAN}" stroke-width="1.2">
    <animate attributeName="r" values="3;8.5;3" dur="2.6s" repeatCount="indefinite"/>
    <animate attributeName="stroke-opacity" values="0.9;0;0.9" dur="2.6s" repeatCount="indefinite"/>
  </circle>
  {''.join(months)}

  <!-- Center: Commit-to-Language Bezier particle flow streams -->
  {''.join(flow_ribbons)}
  {''.join(flow_particles)}
  <circle cx="{emit_x:.1f}" cy="{emit_y:.1f}" r="6.5" fill="{CYAN}" fill-opacity="0.16">
    <animate attributeName="r" values="5;8;5" dur="2.4s" repeatCount="indefinite"/>
  </circle>
  <circle cx="{emit_x:.1f}" cy="{emit_y:.1f}" r="3.2" fill="{CYAN}"/>

  <!-- Right: High-legibility Top Languages -->
  <text x="530" y="130" font-family="{SANS}" font-size="13" font-weight="600" fill="{BODY}">Top Languages</text>
  <text x="816" y="130" text-anchor="end" font-family="{SANS}" font-size="11.5" fill="{DIM}">excl. HTML/CSS</text>
  {''.join(lang_rows)}
</svg>
"""


def main():
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    user = fetch()
    cc = user["contributionsCollection"]
    cal = cc["contributionCalendar"]
    week_objs = cal["weeks"]
    weeks = [sum(d["contributionCount"] for d in w["contributionDays"]) for w in week_objs]
    week_dates = [w["firstDay"] for w in week_objs]
    days = [d for w in week_objs for d in w["contributionDays"]]
    active_days, cur, longest = compute_streaks(days)

    stats = {
        "contributions": cal["totalContributions"],
        "commits": cc["totalCommitContributions"] + cc["restrictedContributionsCount"],
        "repos": user["repositories"]["totalCount"],
        "active_days": active_days,
        "cur": cur,
        "longest": longest,
        "weeks": weeks,
        "week_dates": week_dates,
        "peak": max(weeks) if weeks else 0,
        "top_langs": compute_languages(user["repositories"]["nodes"]),
    }

    svg = render_svg(stats)
    OUT_FILE.write_text(svg, encoding="utf-8")
    print(f"Wrote {OUT_FILE.name} ({len(svg)} bytes)")
    print(
        f"Stats: contrib={stats['contributions']} commits={stats['commits']} "
        f"repos={stats['repos']} active={stats['active_days']} "
        f"streak={stats['longest']}/{stats['cur']} peak={stats['peak']} "
        f"langs={[(n, round(v * 100, 1)) for n, v in stats['top_langs']]}"
    )


if __name__ == "__main__":
    main()
