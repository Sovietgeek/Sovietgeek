from collections import Counter
from datetime import datetime, timezone, timedelta
from html import escape
from urllib.error import URLError
from calendar_graph import days, end, origin, request, json, urlopen, Request, Path

def github(fields):
    payload = json.dumps({"query": 'query {user(login:"Sovietgeek") {' + fields + '}}'}).encode()
    with urlopen(request, data=payload, timeout=45) as response:
        result = json.load(response)
    if result.get("errors"):
        raise ValueError(result["errors"])
    return result["data"]["user"]

def leetcode():
    query = 'query {matchedUser(username:"Utkarsh239"){submitStatsGlobal{acSubmissionNum{difficulty count}}}}'
    req = Request("https://leetcode.com/graphql/", json.dumps({"query": query}).encode(),
                  headers={"Content-Type":"application/json","Referer":"https://leetcode.com/u/Utkarsh239/"})
    try:
        with urlopen(req, timeout=20) as response:
            rows = json.load(response)["data"]["matchedUser"]["submitStatsGlobal"]["acSubmissionNum"]
        counts = {row["difficulty"]:row["count"] for row in rows}
        return [counts[key] for key in ("Easy","Medium","Hard")]
    except (URLError, TimeoutError, ValueError, KeyError, TypeError):
        with urlopen("https://alfa-leetcode-api.onrender.com/Utkarsh239/solved", timeout=30) as response:
            data = json.load(response)
        return [data[key] for key in ("easySolved","mediumSolved","hardSolved")]

def save(name, height, body):
    Path(f"assets/{name}.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="{height}" viewBox="0 0 1100 {height}">
<style>@media(prefers-color-scheme:light){{
rect[fill="#071225"]{{fill:#edf5ff}} text{{fill:#183457}} text[fill="#62efd5"]{{fill:#00695e}}
}}</style>
<rect width="1100" height="{height}" rx="22" fill="#071225"/>
<g font-family="Arial,sans-serif" fill="#e8f4ff">{body}</g></svg>''',encoding="utf8")

def metrics(values, caption):
    result = f'<text x="35" y="38" font-size="19" fill="#98bbdc">{escape(caption)}</text>'
    for index,(key,value) in enumerate(values):
        x = (index+.5)*1100/len(values)
        result += f'<text x="{x}" y="98" text-anchor="middle" font-size="43" font-weight="bold" fill="#62efd5">{value}</text><text x="{x}" y="132" text-anchor="middle" font-size="21">{key}</text>'
    return result

def stats():
    profile = github("""createdAt contributionsCollection { totalCommitContributions }
      repositories(first:100,privacy:PUBLIC,ownerAffiliations:[OWNER]) {
        totalCount nodes { name isFork isArchived primaryLanguage { name } defaultBranchRef { target { ... on Commit { committedDate url } } } stargazerCount languages(first:100){edges{size node{name}}} }
      }""")
    repos = profile["repositories"]
    if len(repos["nodes"]) != repos["totalCount"]:
        raise ValueError("Repository pagination required")
    projects = [r for r in repos["nodes"] if r["name"] != "Sovietgeek" and r["primaryLanguage"]
                and not r["isArchived"] and not r["isFork"] and r["defaultBranchRef"]]
    latest = max(projects, key=lambda r: r["defaultBranchRef"]["target"]["committedDate"])
    commit = latest["defaultBranchRef"]["target"]
    readme = Path("README.md")
    marker = "<!-- latest -->"
    parts = readme.read_text(encoding="utf8").split(marker)
    if len(parts) == 3:
        parts[1] = f'\n**Latest project update** · [{latest["name"]}]({commit["url"]}) · {commit["committedDate"][:10]}\n'
        readme.write_text(marker.join(parts), encoding="utf8")
    languages = Counter()
    for repo in repos["nodes"]:
        for edge in repo["languages"]["edges"]:
            languages[edge["node"]["name"]] += edge["size"]
    history = {}
    for year in range(int(profile["createdAt"][:4]), end.year+1):
        until = f',to:"{year}-12-31T23:59:59Z"' if year < end.year else ""
        data = github(f'contributionsCollection(from:"{year}-01-01T00:00:00Z"{until})' +
                      '{contributionCalendar{weeks{contributionDays{date contributionCount}}}}')
        for week in data["contributionsCollection"]["contributionCalendar"]["weeks"]:
            for day in week["contributionDays"]:
                history[day["date"]] = day["contributionCount"]
    current = best = 0
    for day,count in sorted(history.items()):
        if day == end.isoformat() and not count:
            continue
        current = current+1 if count else 0
        best = max(best,current)
    body = metrics([("Public repos",repos["totalCount"]),("Stars",sum(r["stargazerCount"] for r in repos["nodes"])),
                    ("Commits Â· 1 yr",profile["contributionsCollection"]["totalCommitContributions"]),
                    ("Streak Â· days",current),("Best Â· days",best)],f"GitHub   /   Sovietgeek     Â·     {end:%d %b %Y}")
    body += '<text x="35" y="186" font-size="19" fill="#98bbdc">Top languages by code size</text>'
    for i,(lang,size) in enumerate(languages.most_common(4)):
        body += f'<text x="{35+i*265}" y="225" font-size="21">{escape(lang)}  {size/sum(languages.values()):.1%}</text>'
    save("stats",255,body)

def snake():
    cells = {divmod((date-origin).days,7):level for date,level,_ in days}
    points = []
    for row in range(7):
        for col in (range(53) if row%2==0 else reversed(range(53))):
            if (col,row) in cells:
                points.append((30+20*col,25+20*row,cells[col,row]))
    path = "M"+" L".join(f"{x} {y}" for x,y,_ in points)
    colors = ["#172d4d","#2853ac","#418bfa","#34cbd9","#70f5ca"]
    body = '<style>@media(prefers-reduced-motion:reduce){.snake{display:none}.food{animation:none!important}}</style>'
    for i,(x,y,level) in enumerate(points):
        effect = ""
        if level:
            hit = 80*i/364 + 1
            body += f'<style>@keyframes eat{i}{{0%,{hit-.2:.2f}%{{opacity:1}}{hit:.2f}%,87%{{opacity:.12}}96%,100%{{opacity:1}}}}</style>'
            effect = f'class="food" style="animation:eat{i} 45s infinite"'
        body += f'<rect {effect} x="{x-8}" y="{y-8}" width="16" height="16" rx="4" fill="{colors[level]}"/>'
    body += f'<defs><path id="route" d="{path}"/></defs><g class="snake">'
    for segment in reversed(range(9)):
        delay = .45 + segment * .095
        body += f'<g opacity="0"><animate attributeName="opacity" dur="45s" begin="{delay}s" values="1;1;0;0" keyTimes="0;.8;.81;1" repeatCount="indefinite"/>'
        body += f'<animateMotion dur="45s" begin="{delay}s" keyPoints="0;1;1" keyTimes="0;.8;1" calcMode="linear" rotate="auto" repeatCount="indefinite"><mpath xmlns:xlink="http://www.w3.org/1999/xlink" xlink:href="#route"/></animateMotion>'
        body += f'<circle r="{10-segment*.55}" fill="rgb({140-segment*15},245,219)"/>'
        if segment == 0:
            body += '<circle cx="4" cy="-4" r="2.2" fill="#071225"/><circle cx="4" cy="4" r="2.2" fill="#071225"/>'
        body += '</g>'
    body += '</g>'
    save("snake",170,body)

stats()
snake()
try:
    easy,medium,hard = leetcode()
    assert all(type(n) is int and n >= 0 for n in (easy,medium,hard))
    save("leetcode",165,metrics([("Solved",easy+medium+hard),("Easy",easy),("Medium",medium),("Hard",hard)],
         f"LeetCode   /   Utkarsh239     Â·     {datetime.now(timezone.utc):%d %b %Y}"))
except Exception:
    if not Path("assets/leetcode.svg").exists():
        raise
    print("::warning::LeetCode unavailable. Retained the dated snapshot.")


def submission_calendar():
    query = 'query {matchedUser(username:"Utkarsh239"){userCalendar{submissionCalendar}}}'
    req = Request("https://leetcode.com/graphql/", json.dumps({"query":query}).encode(),
                  headers={"Content-Type":"application/json","Referer":"https://leetcode.com/u/Utkarsh239/"})
    try:
        with urlopen(req, timeout=25) as response:
            raw = json.loads(json.load(response)["data"]["matchedUser"]["userCalendar"]["submissionCalendar"])
    except (URLError, TimeoutError, ValueError, KeyError, TypeError):
        with urlopen("https://alfa-leetcode-api.onrender.com/Utkarsh239/calendar",timeout=25) as response:
            raw = json.loads(json.load(response)["submissionCalendar"])
    counts = {datetime.fromtimestamp(int(k),timezone.utc).date():int(v) for k,v in raw.items()}
    if not counts:
        raise ValueError("Empty calendar")
    colors = ["#41526c","#926130","#cb8735","#f9b949","#ffe394"]
    cells = []
    total = 0
    for day,_,_ in days:
        n = counts.get(day,0)
        total += n
        col,row = divmod((day-origin).days,7)
        color = colors[min(n.bit_length(),4)]
        cells.append(f'<rect x="{24+col*20}" y="{62+row*20}" width="16" height="16" rx="4" fill="{color}"><title>{day} · {n} submissions</title></rect>')
    title = f'<text x="25" y="38" font-size="24">LeetCode · {total} submissions over 365 days ending {end}</text>'
    save("submissions",220,title+"".join(cells))

try:
    submission_calendar()
except Exception:
    if not Path("assets/submissions.svg").exists():
        raise
    print("::warning::Submission calendar unavailable. Retained the dated snapshot.")
