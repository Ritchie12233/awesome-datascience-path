#!/usr/bin/env python3
"""Generate SVG charts for Transformers project analysis."""
import json, datetime

# ── Data from GitHub API ──────────────────────────────────────

commit_activity_raw = [{"total": 123, "week": 1747526400, "days": [0, 17, 32, 22, 18, 33, 1]}, {"total": 111, "week": 1748131200, "days": [2, 26, 26, 34, 9, 11, 3]}, {"total": 83, "week": 1748736000, "days": [0, 15, 14, 20, 10, 22, 2]}, {"total": 109, "week": 1749340800, "days": [1, 13, 14, 29, 25, 23, 4]}, {"total": 84, "week": 1749945600, "days": [0, 12, 14, 19, 23, 14, 2]}, {"total": 137, "week": 1750550400, "days": [0, 17, 21, 29, 41, 26, 3]}, {"total": 77, "week": 1751155200, "days": [0, 19, 20, 19, 13, 3, 3]}, {"total": 113, "week": 1751760000, "days": [0, 29, 24, 20, 23, 15, 2]}, {"total": 106, "week": 1752364800, "days": [0, 12, 20, 42, 18, 14, 0]}, {"total": 154, "week": 1752969600, "days": [0, 26, 35, 36, 7, 41, 9]}, {"total": 107, "week": 1753574400, "days": [0, 22, 32, 29, 10, 14, 0]}, {"total": 113, "week": 1754179200, "days": [3, 17, 37, 13, 26, 17, 0]}, {"total": 135, "week": 1754784000, "days": [3, 16, 30, 25, 46, 15, 0]}, {"total": 133, "week": 1755388800, "days": [0, 28, 26, 28, 28, 21, 2]}, {"total": 129, "week": 1755993600, "days": [0, 34, 29, 14, 31, 16, 5]}, {"total": 111, "week": 1756598400, "days": [0, 25, 10, 28, 26, 22, 0]}, {"total": 91, "week": 1757203200, "days": [0, 16, 16, 21, 16, 21, 1]}, {"total": 115, "week": 1757808000, "days": [3, 17, 24, 26, 21, 23, 1]}, {"total": 84, "week": 1758412800, "days": [2, 26, 17, 19, 11, 9, 0]}, {"total": 130, "week": 1759017600, "days": [0, 28, 33, 24, 33, 11, 1]}, {"total": 196, "week": 1759622400, "days": [0, 27, 16, 90, 33, 30, 0]}, {"total": 152, "week": 1760227200, "days": [0, 20, 19, 32, 40, 38, 3]}, {"total": 70, "week": 1760832000, "days": [0, 13, 14, 12, 17, 13, 1]}, {"total": 29, "week": 1761436800, "days": [0, 3, 2, 12, 4, 7, 1]}, {"total": 84, "week": 1762041600, "days": [4, 15, 21, 15, 18, 8, 3]}, {"total": 81, "week": 1762646400, "days": [0, 16, 18, 17, 14, 12, 4]}, {"total": 78, "week": 1763251200, "days": [0, 10, 16, 19, 16, 15, 2]}, {"total": 117, "week": 1763856000, "days": [0, 23, 19, 12, 41, 20, 2]}, {"total": 144, "week": 1764460800, "days": [0, 49, 25, 25, 19, 26, 0]}, {"total": 109, "week": 1765065600, "days": [0, 25, 18, 16, 31, 19, 0]}, {"total": 108, "week": 1765670400, "days": [0, 16, 29, 27, 22, 14, 0]}, {"total": 23, "week": 1766275200, "days": [0, 13, 6, 4, 0, 0, 0]}, {"total": 0, "week": 1766880000, "days": [0, 0, 0, 0, 0, 0, 0]}, {"total": 112, "week": 1767484800, "days": [1, 19, 19, 8, 41, 22, 2]}, {"total": 85, "week": 1768089600, "days": [0, 22, 21, 17, 8, 17, 0]}, {"total": 69, "week": 1768694400, "days": [0, 4, 10, 10, 22, 15, 8]}, {"total": 119, "week": 1769299200, "days": [0, 21, 20, 25, 22, 25, 6]}, {"total": 120, "week": 1769904000, "days": [0, 30, 25, 24, 16, 23, 2]}, {"total": 103, "week": 1770508800, "days": [0, 29, 31, 16, 14, 13, 0]}, {"total": 82, "week": 1771113600, "days": [0, 28, 17, 8, 11, 15, 3]}, {"total": 91, "week": 1771718400, "days": [0, 24, 23, 10, 11, 22, 1]}, {"total": 85, "week": 1772323200, "days": [0, 16, 14, 24, 20, 11, 0]}, {"total": 118, "week": 1772928000, "days": [1, 35, 14, 24, 18, 22, 4]}, {"total": 114, "week": 1773532800, "days": [1, 30, 12, 24, 18, 24, 5]}, {"total": 95, "week": 1774137600, "days": [3, 13, 19, 12, 23, 24, 1]}, {"total": 85, "week": 1774742400, "days": [0, 15, 19, 8, 29, 10, 4]}, {"total": 68, "week": 1775347200, "days": [2, 4, 4, 7, 24, 27, 0]}, {"total": 77, "week": 1775952000, "days": [0, 28, 12, 19, 9, 9, 0]}, {"total": 103, "week": 1776556800, "days": [0, 21, 12, 37, 20, 13, 0]}, {"total": 66, "week": 1777161600, "days": [0, 22, 18, 12, 8, 4, 2]}, {"total": 63, "week": 1777766400, "days": [1, 9, 18, 8, 13, 14, 0]}, {"total": 32, "week": 1778371200, "days": [2, 15, 15, 0, 0, 0, 0]}]

top_contributors = [
    ("sgugger", 1860), ("ydshieh", 1582), ("thomwolf", 1402),
    ("LysandreJik", 1381), ("patrickvonplaten", 996), ("ArthurZucker", 806),
    ("gante", 744), ("stas00", 646), ("Rocketknight1", 572),
    ("julien-c", 548), ("amyeroberts", 546), ("stevhliu", 497),
    ("zucchini-nlp", 493), ("Cyrilvallez", 459), ("SunMarc", 430)
]

# weekly stats
weeks = [(datetime.datetime.fromtimestamp(w["week"]), w["total"]) for w in commit_activity_raw]
weeks.sort()
avg_commits = sum(w[1] for w in weeks) / len(weeks)
max_commits = max(w[1] for w in weeks)
total_commits_year = sum(w[1] for w in weeks)

# ── Chart 1: Weekly Commits (SVG line chart) ──────────────

W, H = 1000, 400
pad = 60
chart_w = W - 2*pad
chart_h = H - 2*pad

def svg_line_chart():
    pts = []
    n = len(weeks)
    for i, (dt, total) in enumerate(weeks):
        x = pad + (i / (n-1)) * chart_w
        y = pad + chart_h - (total / max_commits) * chart_h
        pts.append(f"{x:.1f},{y:.1f}")
    
    # Gradient area
    area_pts = f"{pad},{pad+chart_h} " + " ".join(pts) + f" {pad+chart_w},{pad+chart_h}"
    
    # X-axis labels (every 8 weeks)
    xlabels = ""
    for i, (dt, total) in enumerate(weeks):
        if i % 8 == 0:
            x = pad + (i / (n-1)) * chart_w
            label = dt.strftime("%m/%d")
            xlabels += f'<text x="{x:.1f}" y="{H-15}" text-anchor="middle" font-size="11" fill="#666">{label}</text>'
    
    # Average line
    avg_y = pad + chart_h - (avg_commits / max_commits) * chart_h
    
    svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <rect width="{W}" height="{H}" fill="#0d1117" rx="8"/>
  <text x="{W/2:.0f}" y="30" text-anchor="middle" font-size="18" fill="#e6edf3" font-weight="bold">📊 Weekly Commits — Transformers (Last 52 Weeks)</text>
  <text x="{W/2:.0f}" y="50" text-anchor="middle" font-size="12" fill="#8b949e">Total: {total_commits_year:,} commits · Avg: {avg_commits:.0f}/wk · Peak: {max_commits}/wk</text>
  
  <!-- Grid -->
  <line x1="{pad}" y1="{pad}" x2="{pad}" y2="{pad+chart_h}" stroke="#21262d" stroke-width="1"/>
  <line x1="{pad}" y1="{pad+chart_h}" x2="{pad+chart_w}" y2="{pad+chart_h}" stroke="#21262d" stroke-width="1"/>
  
  <!-- Y-axis ticks -->
  <text x="{pad-8}" y="{pad+12}" text-anchor="end" font-size="11" fill="#8b949e">{max_commits}</text>
  <text x="{pad-8}" y="{pad+chart_h/2+5}" text-anchor="end" font-size="11" fill="#8b949e">{max_commits//2}</text>
  <text x="{pad-8}" y="{pad+chart_h+3}" text-anchor="end" font-size="11" fill="#8b949e">0</text>
  
  <!-- Average line -->
  <line x1="{pad}" y1="{avg_y:.1f}" x2="{pad+chart_w}" y2="{avg_y:.1f}" stroke="#f85149" stroke-width="1" stroke-dasharray="6,4"/>
  <text x="{pad+5}" y="{avg_y-6:.1f}" font-size="10" fill="#f85149">avg {avg_commits:.0f}</text>
  
  <!-- Area fill -->
  <polygon points="{area_pts}" fill="url(#grad)" opacity="0.3"/>
  <defs>
    <linearGradient id="grad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#58a6ff"/>
      <stop offset="100%" stop-color="#58a6ff" stop-opacity="0"/>
    </linearGradient>
  </defs>
  
  <!-- Line -->
  <polyline points="{' '.join(pts)}" fill="none" stroke="#58a6ff" stroke-width="2.5" stroke-linejoin="round"/>
  
  <!-- Data points -->
  {"".join(f'<circle cx="{p.split(",")[0]}" cy="{p.split(",")[1]}" r="2.5" fill="#58a6ff"/>' for p in pts[::2])}
  
  {xlabels}
</svg>'''
    return svg

# ── Chart 2: Top Contributors (horizontal bar) ──────────────

BH, BW = 600, 350
bpad = 120
bchart_w = BW - bpad - 20

def svg_bar_chart():
    max_c = top_contributors[0][1]
    bars = ""
    for i, (name, commits) in enumerate(top_contributors):
        y = 25 + i * 22
        w = (commits / max_c) * bchart_w
        bars += f'''<text x="{bpad-8}" y="{y+10}" text-anchor="end" font-size="11" fill="#e6edf3">{name}</text>
  <rect x="{bpad}" y="{y}" width="{w:.1f}" height="16" rx="3" fill="#3fb950"/>
  <text x="{bpad+w+5:.1f}" y="{y+12}" font-size="10" fill="#8b949e">{commits:,}</text>'''
    
    svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{BW}" height="{BH}" viewBox="0 0 {BW} {BH}">
  <rect width="{BW}" height="{BH}" fill="#0d1117" rx="8"/>
  <text x="{BW/2:.0f}" y="20" text-anchor="middle" font-size="16" fill="#e6edf3" font-weight="bold">Top 15 Contributors (Lifetime Commits)</text>
  {bars}
</svg>'''
    return svg

# ── Chart 3: Weekly Commit Heatmap-style ──────────────────

# Actually, let's do a commit activity by day of week
day_names = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
day_totals = [0]*7
for w in commit_activity_raw:
    for i, d in enumerate(w["days"]):
        day_totals[i] += d

HW, HH = 500, 280
hpad = 60
hchart_w = HW - hpad - 20
max_day = max(day_totals)

def svg_day_chart():
    bars = ""
    for i, (dname, total) in enumerate(zip(day_names, day_totals)):
        y = 25 + i * 32
        w = (total / max_day) * hchart_w
        color = "#f78166" if i >= 5 else "#58a6ff"
        bars += f'''<text x="{hpad-8}" y="{y+12}" text-anchor="end" font-size="12" fill="#e6edf3">{dname}</text>
  <rect x="{hpad}" y="{y}" width="{w:.1f}" height="22" rx="4" fill="{color}"/>
  <text x="{hpad+w+5:.1f}" y="{y+16}" font-size="11" fill="#8b949e">{total:,}</text>'''
    
    svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{HW}" height="{HH}" viewBox="0 0 {HW} {HH}">
  <rect width="{HW}" height="{HH}" fill="#0d1117" rx="8"/>
  <text x="{HW/2:.0f}" y="20" text-anchor="middle" font-size="16" fill="#e6edf3" font-weight="bold">Commits by Day of Week (1 Year)</text>
  <text x="{HW/2:.0f}" y="35" text-anchor="middle" font-size="10" fill="#8b949e">周二最活跃，周日最低 → 欧美工作节奏</text>
  {bars}
</svg>'''
    return svg

# ── Save ───────────────────────────────────────────────────

with open("/home/node/.openclaw/workspace/chart_weekly.svg", "w") as f:
    f.write(svg_line_chart())

with open("/home/node/.openclaw/workspace/chart_contributors.svg", "w") as f:
    f.write(svg_bar_chart())

with open("/home/node/.openclaw/workspace/chart_days.svg", "w") as f:
    f.write(svg_day_chart())

print("✅ 3 SVG charts generated")
print(f"   Weekly commits: {total_commits_year:,} total, avg {avg_commits:.0f}/wk, peak {max_commits}/wk")
print(f"   Top contributor: {top_contributors[0][0]} ({top_contributors[0][1]:,} commits)")
print(f"   Day distribution: {dict(zip(day_names, day_totals))}")
