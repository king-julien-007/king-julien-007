#!/usr/bin/env python3
"""
Builds the "title sequence" GitHub profile README:
  assets/title-sequence.svg   animated opening-credits banner
  assets/the-lead.svg         "The Lead" profile card
  README.md

Edit CONFIG, optionally drop a better photo next to this file as avatar.png
(square, >= 240x240), then run:  python3 build.py
"""
import base64, os

CONFIG = {
    "username": "king-julien-007",
    "name": "AJMAL MUHAMMED J N",
    "display_name": "Ajmal Muhammed J N",
    "tagline": "PYTHON · TYPESCRIPT DEVELOPER",
    "presents": "GITHUB PICTURES PRESENTS",
    "bio": [
        "Software Engineer | 3D Tech Enthusiast · Skilled in front-end",
        "(HTML, CSS, JS, React), 3D modeling. Working...",
    ],
    "location": "Thiruvananthapuram",
    "followers": 4,
    "repos_count": 28,
    "stars": 7,
    "contributions": 69,
    # (repo name, language icon: py | cs | js, stars)
    "credits": [
        ("CorridorKey-GUI", "py", 1),
        ("MiniProject-Heart-Rate-...", "py", 1),
        ("Heartbeat_tracker", "cs", 1),
        ("Render-Bender-5000", "js", 1),
    ],
}

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "assets")
os.makedirs(OUT, exist_ok=True)
C = CONFIG

SANS = "'Segoe UI','Helvetica Neue',Helvetica,Arial,sans-serif"
BLACK = "'Arial Black','Segoe UI Black','Helvetica Neue',Arial,sans-serif"

# ---------------------------------------------------------------- icons
def icon(kind, x, y):
    """18px language badge, top-left at (x, y)."""
    if kind == "py":
        return (f'<g transform="translate({x},{y})">'
                '<rect x="0" y="0" width="12" height="12" rx="3.5" fill="#3b78ad"/>'
                '<rect x="6" y="6" width="12" height="12" rx="3.5" fill="#ffd43b"/>'
                '<circle cx="4" cy="4" r="1.3" fill="#fff"/><circle cx="14" cy="14" r="1.3" fill="#3b2f00"/></g>')
    if kind == "cs":
        return (f'<g transform="translate({x},{y})">'
                '<polygon points="9,0 17.5,4.5 17.5,13.5 9,18 0.5,13.5 0.5,4.5" fill="#7b4fd6"/>'
                f'<text x="9" y="13" text-anchor="middle" font-family="{SANS}" font-size="10" '
                'font-weight="800" fill="#fff">C</text></g>')
    return (f'<g transform="translate({x},{y})">'
            '<rect width="18" height="18" rx="3" fill="#f0d94a"/>'
            f'<text x="16" y="15.5" text-anchor="end" font-family="{SANS}" font-size="9.5" '
            'font-weight="800" fill="#2b2400">JS</text></g>')

# ---------------------------------------------------------------- title SVG
W, H = 1000, 516
ROW = 33
rows = []
for i in range(len(C["credits"]) * 2):           # list twice -> seamless loop
    repo, lang, stars = C["credits"][i % len(C["credits"])]
    base = 352 + ROW * i
    est = 8 * 7.1 + len(repo) * 9.4 + 46           # rough text width for centring
    x = 500 - est / 2 + 14
    rows.append(
        f'<g>{icon(lang, round(x - 28, 1), base - 14)}'
        f'<text x="{round(x,1)}" y="{base}" font-family="{SANS}" font-size="17" fill="#d9c9a6">starring '
        f'<tspan font-weight="800" fill="#ffffff" font-size="18">{repo}</tspan>'
        f'<tspan fill="#cdbb92" font-size="14"> · </tspan>'
        f'<tspan fill="#f2b02e" font-size="14">★</tspan>'
        f'<tspan fill="#e8dcc0" font-size="14" font-weight="700"> {stars}</tspan></text></g>'
    )
roll_dist = ROW * len(C["credits"])

# 3-D extruded name: stack of darker copies behind the gold face
extrude = "".join(
    f'<use href="#nm" transform="translate({round(i*0.85,2)},{round(i*1.05,2)})" '
    f'fill="{c}"/>'
    for i, c in zip(range(8, 0, -1),
                    ["#2a1a02", "#3b2503", "#4d3004", "#603c05", "#734807", "#855409", "#97600c", "#a96d10"])
)

title_svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img"
     aria-label="{C['display_name']} - {C['tagline'].title()}">
  <defs>
    <radialGradient id="glow" cx="50%" cy="44%" r="62%">
      <stop offset="0" stop-color="#3d2907"/><stop offset="0.45" stop-color="#1c1305"/>
      <stop offset="1" stop-color="#070502"/>
    </radialGradient>
    <linearGradient id="gold" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#f1ac26"/><stop offset="0.45" stop-color="#ffd674"/>
      <stop offset="1" stop-color="#fff2d2"/>
    </linearGradient>
    <linearGradient id="sheen" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="0.5" stop-color="#fff" stop-opacity="0.85"/>
      <stop offset="1" stop-color="#fff" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="0.28" stop-color="#fff" stop-opacity="0.5"/>
      <stop offset="0.45" stop-color="#fff" stop-opacity="1"/><stop offset="0.78" stop-color="#fff" stop-opacity="0.95"/>
      <stop offset="1" stop-color="#fff" stop-opacity="0.12"/>
    </linearGradient>
    <mask id="creditMask" maskUnits="userSpaceOnUse" x="0" y="326" width="{W}" height="142">
      <rect x="0" y="326" width="{W}" height="142" fill="url(#fade)"/>
    </mask>
    <clipPath id="frame"><rect width="{W}" height="{H}" rx="20"/></clipPath>
    <text id="nm" x="500" y="274" text-anchor="middle" textLength="930" lengthAdjust="spacingAndGlyphs"
          font-family="{BLACK}" font-weight="900" font-size="84">{C['name']}</text>
    <clipPath id="nameClip"><use href="#nm"/></clipPath>
    <style>
      .pres   {{ animation: pres 16s ease-in-out infinite; }}
      .name   {{ animation: name 16s cubic-bezier(.2,.7,.2,1) infinite; transform-box: fill-box; transform-origin: 50% 60%; }}
      .sweep  {{ animation: sweep 16s ease-in-out infinite; }}
      .sub    {{ animation: sub 16s ease-out infinite; }}
      .credits{{ animation: credits 16s ease-in-out infinite; }}
      .roll   {{ animation: roll 9s linear infinite; }}
      .foot   {{ animation: foot 16s ease-out infinite; }}
      .breath {{ animation: breath 6s ease-in-out infinite; }}
      @keyframes pres   {{ 0%,3%{{opacity:0}} 10%{{opacity:1}} 90%{{opacity:1}} 96%,100%{{opacity:0}} }}
      @keyframes name   {{ 0%,9%{{opacity:0;transform:scale(1.14);filter:blur(14px)}}
                           21%{{opacity:1;transform:scale(1);filter:blur(0)}}
                           90%{{opacity:1;transform:scale(1.015);filter:blur(0)}}
                           96%,100%{{opacity:0;transform:scale(1.03);filter:blur(6px)}} }}
      @keyframes sweep  {{ 0%,23%{{transform:translateX(-260px)}} 36%,100%{{transform:translateX(1240px)}} }}
      @keyframes sub    {{ 0%,22%{{opacity:0;transform:translateY(10px)}} 31%{{opacity:1;transform:translateY(0)}}
                           90%{{opacity:1}} 96%,100%{{opacity:0}} }}
      @keyframes credits{{ 0%,32%{{opacity:0}} 42%{{opacity:1}} 90%{{opacity:1}} 96%,100%{{opacity:0}} }}
      @keyframes roll   {{ from{{transform:translateY(0)}} to{{transform:translateY(-{roll_dist}px)}} }}
      @keyframes foot   {{ 0%,38%{{opacity:0}} 48%{{opacity:1}} 90%{{opacity:1}} 96%,100%{{opacity:0}} }}
      @keyframes breath {{ 0%,100%{{opacity:.85}} 50%{{opacity:1}} }}
      @media (prefers-reduced-motion: reduce) {{ .pres,.name,.sweep,.sub,.credits,.roll,.foot,.breath{{animation:none}} .sweep{{display:none}} }}
    </style>
  </defs>

  <g clip-path="url(#frame)">
    <rect width="{W}" height="{H}" fill="#050403"/>
    <rect class="breath" y="0" width="{W}" height="{H}" fill="url(#glow)"/>

    <!-- letterbox bars -->
    <rect width="{W}" height="56" fill="#000"/>
    <rect y="470" width="{W}" height="46" fill="#030302"/>
    <rect y="470" width="{W}" height="1" fill="#2a2210"/>

    <!-- presents -->
    <text class="pres" x="504" y="136" text-anchor="middle" font-family="{SANS}" font-size="13"
          font-weight="600" letter-spacing="7" fill="#bd9a5c">{C['presents']}</text>

    <!-- name -->
    <g class="name">
      {extrude}
      <use href="#nm" fill="url(#gold)"/>
      <g clip-path="url(#nameClip)"><rect class="sweep" x="0" y="190" width="170" height="110" fill="url(#sheen)"
         transform="skewX(-18)"/></g>
    </g>

    <!-- tagline -->
    <text class="sub" x="503" y="316" text-anchor="middle" font-family="{SANS}" font-size="20"
          font-weight="500" letter-spacing="5" fill="#eadfc4">{C['tagline']}</text>

    <!-- scrolling credits -->
    <g class="credits"><g mask="url(#creditMask)"><g class="roll">
      {"".join(rows)}
    </g></g></g>

    <!-- footer -->
    <g class="foot" font-family="{SANS}" font-size="11.5" letter-spacing="1.2" fill="#8f805d">
      <text x="44" y="497">{C['contributions']} contributions · {C['followers']} followers · ★ {C['stars']}</text>
      <text x="956" y="497" text-anchor="end">github.com/{C['username']}</text>
    </g>
  </g>
  <rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="20" fill="none" stroke="#2c2412"/>
</svg>
'''

# ---------------------------------------------------------------- lead card
avatar_path = os.path.join(HERE, "avatar.png")
avatar_b64 = base64.b64encode(open(avatar_path, "rb").read()).decode()

lead_svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 1000 230"
     width="1000" height="230" role="img" aria-label="The lead: {C['display_name']}">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#2a1d09"/><stop offset="0.55" stop-color="#140e05"/><stop offset="1" stop-color="#090704"/>
    </linearGradient>
    <linearGradient id="shine" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#ffd674" stop-opacity="0"/><stop offset="0.5" stop-color="#ffd674" stop-opacity="0.16"/>
      <stop offset="1" stop-color="#ffd674" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="card"><rect width="1000" height="230" rx="20"/></clipPath>
    <clipPath id="photo"><circle cx="880" cy="115" r="66"/></clipPath>
    <style>
      .in1 {{ animation: slide 1.1s cubic-bezier(.2,.7,.2,1) .15s both; }}
      .in2 {{ animation: slide 1.1s cubic-bezier(.2,.7,.2,1) .35s both; }}
      .in3 {{ animation: slide 1.1s cubic-bezier(.2,.7,.2,1) .55s both; }}
      .in4 {{ animation: slide 1.1s cubic-bezier(.2,.7,.2,1) .75s both; }}
      .pop {{ animation: pop 1.2s cubic-bezier(.2,.9,.3,1.2) .4s both; transform-box: fill-box; transform-origin: center; }}
      .ring{{ animation: ring 3.2s ease-in-out infinite; }}
      .band{{ animation: band 7s ease-in-out 1.5s infinite; }}
      @keyframes slide {{ from{{opacity:0;transform:translateX(-26px)}} to{{opacity:1;transform:translateX(0)}} }}
      @keyframes pop   {{ from{{opacity:0;transform:scale(.7)}} to{{opacity:1;transform:scale(1)}} }}
      @keyframes ring  {{ 0%,100%{{stroke-opacity:.75}} 50%{{stroke-opacity:1}} }}
      @keyframes band  {{ 0%{{transform:translateX(-300px) skewX(-18deg)}} 45%,100%{{transform:translateX(1300px) skewX(-18deg)}} }}
      @media (prefers-reduced-motion: reduce) {{ .in1,.in2,.in3,.in4,.pop,.ring,.band{{animation:none}} .band{{display:none}} }}
    </style>
  </defs>
  <g clip-path="url(#card)">
    <rect width="1000" height="230" fill="url(#bg)"/>
    <rect class="band" x="0" y="0" width="200" height="230" fill="url(#shine)"/>

    <text class="in1" x="42" y="52" font-family="{SANS}" font-size="12" font-weight="700" letter-spacing="5.5" fill="#c9a24a">THE LEAD</text>
    <text class="in2" x="42" y="108" font-family="{SANS}" font-size="42" font-weight="800" fill="#fff3d8">{C['display_name']}</text>
    <g class="in3" font-family="{SANS}" font-size="19" fill="#cfc1a1">
      <text x="42" y="146">{C['bio'][0]}</text>
      <text x="42" y="173">{C['bio'][1]}</text>
    </g>
    <text class="in4" x="42" y="206" font-family="{SANS}" font-size="12.5" letter-spacing="0.6" fill="#8f8160">{C['location']} · {C['followers']} followers · {C['repos_count']} repositories · ★ {C['stars']} stars</text>

    <g class="pop">
      <circle cx="880" cy="115" r="73" fill="none" stroke="#f0b52f" stroke-opacity="0.18" stroke-width="10"/>
      <image href="data:image/png;base64,{avatar_b64}" xlink:href="data:image/png;base64,{avatar_b64}"
             x="814" y="49" width="132" height="132" clip-path="url(#photo)" preserveAspectRatio="xMidYMid slice"/>
      <circle class="ring" cx="880" cy="115" r="68" fill="none" stroke="#f0b52f" stroke-width="5"/>
    </g>
  </g>
  <rect x="0.5" y="0.5" width="999" height="229" rx="20" fill="none" stroke="#3a2d14"/>
</svg>
'''

readme = f'''<div align="center">

<img src="assets/title-sequence.svg" alt="{C['display_name']} - {C['tagline'].title()}" width="100%" />

<a href="https://github.com/{C['username']}">
  <img src="assets/the-lead.svg" alt="The Lead: {C['display_name']}" width="100%" />
</a>

</div>
'''

for name, data in [("assets/title-sequence.svg", title_svg), ("assets/the-lead.svg", lead_svg), ("README.md", readme)]:
    with open(os.path.join(HERE, name), "w", encoding="utf-8") as f:
        f.write(data)
print("built")
