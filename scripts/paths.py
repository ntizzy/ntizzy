#!/usr/bin/env python3
"""Draw my last 52 weeks of GitHub contributions as a price path, then a Monte Carlo
forecast of the next 12 weeks, bootstrapped from the weeks already seen.

Run daily by .github/workflows/paths.yml with the workflow's own GITHUB_TOKEN.
Standard library only. Set FAKE=1 to draw with made-up data (for testing).
"""
import datetime as dt, json, os, random, urllib.request

USER = os.environ.get("GH_USER") or os.environ.get("GITHUB_REPOSITORY_OWNER", "ntizzy")
TOKEN = os.environ.get("GH_TOKEN", "")
OUT = os.environ.get("OUT", "assets/paths.svg")

BG, PANEL, EDGE = "#07090d", "#0d1119", "#1c2230"
TEXT, SUB, MUTED, ACCENT = "#f2f4f8", "#c8d0dc", "#8b95a8", "#ff7a59"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
W, H = 1000, 340
LEFT, RIGHT, TOP, BOTTOM = 60, 960, 120, 290
AHEAD, SIMS = 12, 80

QUERY = """query($login: String!, $from: DateTime!, $to: DateTime!) {
  user(login: $login) { contributionsCollection(from: $from, to: $to) {
    contributionCalendar { weeks { contributionDays { date contributionCount } } } } } }"""


def fetch_weeks():
    if os.environ.get("FAKE"):
        rng = random.Random(1)
        start = dt.date.today() - dt.timedelta(weeks=52)
        return [(start + dt.timedelta(weeks=i), max(0, int(rng.gauss(4 + i * 0.5, 6)))) for i in range(52)]
    today = dt.date.today()
    body = json.dumps({"query": QUERY, "variables": {
        "login": USER, "from": f"{today - dt.timedelta(days=364)}T00:00:00Z", "to": f"{today}T23:59:59Z"}}).encode()
    req = urllib.request.Request("https://api.github.com/graphql", data=body, headers={
        "Authorization": f"bearer {TOKEN}", "Content-Type": "application/json", "User-Agent": "paths-svg"})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    if data.get("errors"):
        raise SystemExit(f"GitHub API error: {data['errors']}")
    weeks = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    out = [(dt.date.fromisoformat(w["contributionDays"][0]["date"]),
            sum(d["contributionCount"] for d in w["contributionDays"])) for w in weeks]
    return out[-52:]


def render(weeks):
    counts = [c for _, c in weeks]
    path = [0]
    for c in counts:
        path.append(path[-1] + c)
    total = path[-1]
    rng = random.Random(f"{USER}{dt.date.today()}")
    recent = counts[-16:] or [0]
    sims = []
    for _ in range(SIMS):
        p = [total]
        for _ in range(AHEAD):
            p.append(p[-1] + rng.choice(recent))
        sims.append(p)
    finals = sorted(s[-1] for s in sims)
    p50 = finals[len(finals) // 2]
    top = max(max(finals), 1) * 1.05
    n = len(path) - 1 + AHEAD
    X = lambda i: LEFT + (RIGHT - LEFT) * i / n
    Y = lambda v: BOTTOM - (BOTTOM - TOP) * v / top
    today_x = X(len(path) - 1)

    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
         f'aria-label="{total} contributions in the last 52 weeks, with a 12-week Monte Carlo forecast">',
         f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="16" fill="{BG}" stroke="{EDGE}" stroke-width="2"/>',
         f'<text x="{LEFT-20}" y="52" font-family="{MONO}" font-size="16" fill="{ACCENT}" letter-spacing="2">CONTRIBUTIONS AS A RANDOM WALK</text>',
         f'<text x="{LEFT-20}" y="80" font-family="{MONO}" font-size="16" fill="{SUB}">52 weeks · {SIMS} simulated paths for the next {AHEAD}</text>',
         f'<text x="{RIGHT}" y="52" text-anchor="end" font-family="{SANS}" font-size="28" font-weight="700" fill="{TEXT}">{total:,}</text>',
         f'<text x="{RIGHT}" y="80" text-anchor="end" font-family="{MONO}" font-size="16" fill="{MUTED}">median in 12 wks: {p50:,}</text>',
         f'<line x1="{LEFT}" y1="{BOTTOM}" x2="{RIGHT}" y2="{BOTTOM}" stroke="{EDGE}" stroke-width="2"/>',
         f'<line x1="{today_x:.1f}" y1="{TOP-6}" x2="{today_x:.1f}" y2="{BOTTOM}" stroke="{EDGE}" stroke-width="2" stroke-dasharray="4 5"/>',
         f'<text x="{today_x:.1f}" y="{BOTTOM+28}" text-anchor="middle" font-family="{MONO}" font-size="16" fill="{MUTED}">TODAY</text>',
         f'<text x="{LEFT}" y="{BOTTOM+28}" font-family="{MONO}" font-size="16" fill="{MUTED}">{weeks[0][0].strftime("%b %Y").upper()}</text>',
         f'<text x="{RIGHT}" y="{BOTTOM+28}" text-anchor="end" font-family="{MONO}" font-size="16" fill="{MUTED}">+{AHEAD} WKS</text>']
    for sim in sims:
        d = " L".join(f"{X(len(path)-1+i):.1f},{Y(v):.1f}" for i, v in enumerate(sim))
        s.append(f'<path d="M{d}" fill="none" stroke="#c8d3e6" stroke-opacity="0.12" stroke-width="1"/>')
    d = " L".join(f"{X(i):.1f},{Y(v):.1f}" for i, v in enumerate(path))
    s.append(f'<path d="M{d}" fill="none" stroke="{ACCENT}" stroke-width="2.5"/>')
    s.append(f'<circle cx="{today_x:.1f}" cy="{Y(total):.1f}" r="5" fill="{ACCENT}"/>')
    s.append("</svg>")
    os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
    with open(OUT, "w") as f:
        f.write("\n".join(s))


if __name__ == "__main__":
    render(fetch_weeks())
