import json
import os
from datetime import date, timedelta
from pathlib import Path
from urllib.request import Request, urlopen

query = """
query {
  user(login: "Sovietgeek") {
    contributionsCollection {
      contributionCalendar {
        weeks { contributionDays { date contributionCount contributionLevel } }
      }
    }
  }
}
"""
request = Request("https://api.github.com/graphql", json.dumps({"query": query}).encode(),
                  headers={"Authorization": "Bearer " + os.environ["GH_TOKEN"],
                           "Content-Type": "application/json"})
with urlopen(request, timeout=30) as response:
    weeks = json.load(response)["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
levels = ["NONE", "FIRST_QUARTILE", "SECOND_QUARTILE", "THIRD_QUARTILE", "FOURTH_QUARTILE"]
days = [(date.fromisoformat(day["date"]), levels.index(day["contributionLevel"]), day["contributionCount"])
        for week in weeks for day in week["contributionDays"]][-365:]
start, end = days[0][0], days[-1][0]
if len(days) != 365 or any(day != start + timedelta(days=i) for i, (day, _, _) in enumerate(days)):
    raise ValueError("Incomplete GitHub calendar")
total = sum(count for _, _, count in days)
active = sum(count > 0 for _, _, count in days)
origin = start - timedelta(days=(start.weekday() + 1) % 7)
svg = [f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 310" width="1200" height="310">
<title>{total} contributions across {active} active days, {start} through {end}</title>
<style>
text {{font-family:Arial,sans-serif}}
@media (prefers-reduced-motion:no-preference) {{
.tower {{animation:wave 9s ease-in-out infinite}}
@keyframes wave {{0%,12%,100% {{transform:translateY(0)}} 6% {{transform:translateY(-5px)}}}}
.live {{animation:pulse 3s ease-in-out infinite}}
@keyframes pulse {{50% {{opacity:.3}}}}
}}
</style>
<rect width="1200" height="310" rx="16" fill="#071225"/>
<circle class="live" cx="770" cy="49" r="6" fill="#73f3cf"/>"""]

def label(x, y, value, points, color, bold=False):
    weight = 700 if bold else 400
    svg.append(f'<text x="{x}" y="{y + points * .8:.1f}" font-size="{points}" font-weight="{weight}" fill="{color}">{value}</text>')

def polygon(points, color):
    coords = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    svg.append(f'<polygon points="{coords}" fill="{color}"/>')

def project(week, weekday, height=0):
    return 132 + week * 19 - weekday * 13, 133 + week * 0.62 + weekday * 8.1 - height

def box(week, weekday, height, colors):
    corners = [(week, weekday), (week + .80, weekday), (week + .80, weekday + .76), (week, weekday + .76)]
    base = [project(x, y) for x, y in corners]
    top = [project(x, y, height) for x, y in corners]
    polygon([top[1], top[2], base[2], base[1]], colors[1])
    polygon([top[2], top[3], base[3], base[2]], colors[2])
    polygon(top, colors[0])

palette = [
    ("#203656", "#10233F", "#162D4C"),
    ("#416CC6", "#203B74", "#30549C"),
    ("#4B8FFF", "#2148AD", "#356FD3"),
    ("#35CDD8", "#117785", "#1B9AA6"),
    ("#73F3CF", "#219E89", "#38BDA6"),
]
positions = [(*divmod((day - origin).days, 7), level) for day, level, _ in days]
for week, weekday, level in sorted(positions, key=lambda position: project(*position[:2])[1]):
    if level:
        svg.append(f'<g class="tower" style="animation-delay:{week * .08:.2f}s">')
    box(week, weekday, (2, 8, 15, 24, 35)[level], palette[level])
    if level:
        svg.append('</g>')

label(37, 25, f"{total:,} contributions", 34, "#F1F6FF", bold=True)
label(38, 71, f"{active} active days", 17, "#A7BAD7")
label(796, 39, f"{start:%b %d, %Y}  to  {end:%b %d, %Y}", 19, "#CADAF1")
for index in range(1, 13):
    # Step through calendar months without assuming a month length.
    month_start = date(start.year + (start.month - 1 + index) // 12, (start.month - 1 + index) % 12 + 1, 1)
    if month_start > end:
        continue
    week = (month_start - origin).days // 7
    x, y = project(week, 7.6)
    label(x, y + 12, month_start.strftime("%b"), 15, "#A7BAD7")
label(38, 269, "Sun to Sat in each column", 15, "#A7BAD7")
label(878, 269, "Less", 15, "#A7BAD7")
label(1052, 269, "More", 15, "#A7BAD7")
for level, colors in enumerate(palette):
    x = 925 + level * 24
    polygon([(x, 270), (x + 16, 270), (x + 16, 284), (x, 284)], colors[0])

svg.append("</svg>")
Path("assets/calendar.svg").write_text("\n".join(svg) + "\n", encoding="utf-8")
print(total, active, start, end)
