"""Generate the four pages into docs/ from one shared shell. Run: python3 build.py

Links are relative, so the site works at a domain root and under a sub-path alike.
docs/style.css and docs/logo.jpg are maintained by hand; this script writes only the HTML.
"""
import pathlib

SITE = pathlib.Path(__file__).parent / "docs"
def icon(paths):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.2" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + paths + '</svg>')

ICONS = {
    "mail": icon('<rect x="3" y="5.5" width="18" height="13" rx="1.5"/><path d="M3.5 6.5l8.5 6.5 8.5-6.5"/>'),
    "structuring": icon('<path d="M12 3l9 4.5-9 4.5-9-4.5z"/><path d="M3 12l9 4.5 9-4.5"/><path d="M3 16.5L12 21l9-4.5"/>'),
    "advisory": icon('<circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/>'),
    "quant": icon('<path d="M3 20h18"/><path d="M4 20V4"/><path d="M5 16c3 0 4-9 7-9s3.5 6 7 6"/>'),
    "origination": icon('<circle cx="6" cy="7" r="2"/><circle cx="18" cy="7" r="2"/><circle cx="12" cy="17" r="2"/><path d="M8 7h8M7 8.8l4 6.4M17 8.8l-4 6.4"/>'),
}

DESC = ("NYLA PARTNERS serves clients globally, with an active network in the US, UAE, Hong Kong, and London. "
        "The company provides consulting and intermediary services while maintaining investments in alternative &amp; traditional assets.")

MENU = [("", "About", "about"), ("ethos/", "Our Ethos", "ethos"), ("services/", "Services", "services"), ("legal/", "Legal Notices", "legal")]

def page(key, title, body):
    root = "" if key == "about" else "../"   # path from this page back to the site root
    menu = "".join(
        f'<li><a href="{(root + href) or "./"}"{" aria-current=\"page\"" if k == key else ""}>{label}</a></li>'
        for href, label, k in MENU)
    t = "NYLA PARTNERS" if key == "about" else f"{title} | NYLA PARTNERS"
    return f"""<!DOCTYPE html>
<html lang="en" class="js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{DESC}">
<link rel="icon" href="{root}logo.jpg" type="image/jpeg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant:wght@400;500;600;700&family=Cormorant+SC:wght@500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}style.css?v=12">
</head>
<body class="{"home" if key == "about" else "inner"}">
<main>
  <header class="masthead reveal" style="--i:0">
    <a href="{root or "./"}" aria-label="NYLA PARTNERS home"><img src="{root}logo.jpg" alt="" width="222" height="224"></a>
    <h1>NYLA PARTNERS</h1>
    <div class="rule"></div>
  </header>{'' if key == 'about' else f'''
  <p class="page-title reveal" style="--i:1"><span>{title}</span></p>'''}
  <div class="content">
{body}
  </div>
</main>
<nav class="menu" aria-label="Main"><ul>{menu}</ul></nav>
<footer>©<span id="yr">2025</span> - All rights reserved</footer>
<script>
document.getElementById('yr').textContent = new Date().getFullYear();
setTimeout(() => document.documentElement.classList.add('done'), 1600);
document.querySelectorAll('.flip').forEach(f => {{
  const turn = () => f.setAttribute('aria-pressed', f.classList.toggle('on'));
  f.addEventListener('click', turn);
  f.addEventListener('keydown', e => {{ if (e.key === 'Enter' || e.key === ' ') {{ e.preventDefault(); turn(); }} }});
}});
</script>
</body>
</html>
"""

about = f"""  <div class="intro reveal" style="--i:1">
    <p>NYLA PARTNERS serves clients globally, with an active network in the US, UAE, Hong Kong, and London.</p>
    <p>The company provides consulting and intermediary services while maintaining investments in alternative &amp; traditional assets.</p>
  </div>
  <div class="contact reveal" style="--i:2">
    <a href="mailto:contact@nylapartners.com"><span class="ico">{ICONS['mail']}</span><span class="link">contact@nylapartners.com</span></a>
  </div>"""

ETHOS = [
    ("Uphold the highest professional standards in all aspects of our work", [
        "Prioritize client interests above those of the firm",
        "Deliver exceptional service with uncompromising quality and diligence",
        "Act with integrity, adhering to the highest ethical standards",
        "Safeguard client confidentiality with absolute discretion",
        "Provide independent, objective insights free from any external influence"]),
    ("Drive meaningful, lasting improvements in our clients' performance", [
        "Engage with top-level leadership to address strategic priorities",
        "Deliver comprehensive, high-impact solutions creating long-term value",
        "Leverage our global network to drive the best possible outcomes for our clients",
        "Empower clients with capabilities to sustain and build on their success",
        "Foster long-term partnerships built on trust and mutual success"]),
    ("Create an unrivalled environment for exceptional people to thrive", [
        "Be inclusive, fostering a non-hierarchical, meritocratic culture",
        "Invest in growth by mentoring, challenging, and developing each other",
        "Uphold the obligation to engage and dissent: speak up, debate, refine ideas",
        "Embrace diversity, seeking out different perspectives with curiosity and respect",
        "Govern ourselves as a unified and collaborative partnership"]),
    ("Focus on long-term value creation with principal capital", [
        "Invest with conviction in high-quality opportunities with sustainable upside",
        "Blend traditional &amp; alternative assets: maximize value while upholding fundamentals",
        "Optimize risk-reward, seeking asymmetric returns from deals ambiguities",
        "Stay disciplined, using data-driven insights to navigate volatility and market shifts",
        "Create a meaningful impact by aligning investments to social and economic values"]),
]
ETHOS_ICONS = [
    icon('<path d="M12 3l7 3v5.5c0 4.2-3 7.7-7 9.5-4-1.8-7-5.3-7-9.5V6z"/><path d="M8.8 12.2l2.2 2.2 4.4-4.6"/>'),
    icon('<path d="M3 19h18"/><path d="M5 15l4.5-4.5 3.5 3L19.5 7"/><path d="M15 7h4.5v4.5"/>'),
    icon('<circle cx="9" cy="8" r="3"/><circle cx="17" cy="9.5" r="2.3"/><path d="M3.5 19c.6-3.3 2.8-5 5.5-5s4.9 1.7 5.5 5"/><path d="M14.8 14.6c.7-.4 1.4-.6 2.2-.6 2.2 0 3.7 1.4 4.2 4"/>'),
    icon('<path d="M12 3l8 6-8 12-8-12z"/><path d="M4 9h16"/><path d="M9 3.8L12 9l3-5.2M12 9v12"/>'),
]
FLIP = icon('<path d="M4 12a8 8 0 0 1 13.7-5.6L20 8.5"/><path d="M20 4v4.5h-4.5"/><path d="M20 12a8 8 0 0 1-13.7 5.6L4 15.5"/><path d="M4 20v-4.5h4.5"/>')
ethos = '  <p class="hint-line reveal" style="--i:1">' + FLIP + 'Select a principle to turn it over</p>\n  <div class="ethos">\n' + "\n".join(
    f'    <div class="flip reveal" style="--i:{i+2}" role="button" tabindex="0" aria-pressed="false"><div class="inner">'
    f'<div class="face front"><span class="num">0{i+1}</span><span class="eico">{ETHOS_ICONS[i]}</span><h2>{h}</h2><span class="turn">{FLIP}</span></div>'
    f'<div class="face back"><ul>' + "".join(f"<li>{x}</li>" for x in items) + f'</ul><span class="turn">{FLIP}</span></div>'
    '</div></div>'
    for i, (h, items) in enumerate(ETHOS)) + "\n  </div>"

# ---- Original line artwork for the service cards (no external images) ----
import math, random
def art(inner, key):
    return (f'<svg class="art" viewBox="0 0 320 140" preserveAspectRatio="xMidYMid meet" aria-hidden="true">'
            f'<defs><linearGradient id="bg-{key}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2c4178"/><stop offset="1" stop-color="#16244a"/></linearGradient></defs>'
            f'<rect width="320" height="140" fill="url(#bg-{key})"/>'
            f'<g fill="none" stroke="#fff" stroke-linecap="round" stroke-linejoin="round">{inner}</g></svg>')

def art_structuring():
    s = []
    # portfolio of private deals on the left
    for r in range(4):
        for c in range(4):
            x, y = 26 + c * 22, 26 + r * 22
            s.append(f'<rect x="{x}" y="{y}" width="14" height="14" stroke-opacity=".55" stroke-width="1"/>')
    # flows into the tranche stack
    for r in range(4):
        y = 33 + r * 22
        s.append(f'<path class="flow" d="M118 {y} C150 {y}, 160 70, 190 70" stroke-opacity=".35" stroke-width="1"/>')
    # capital stack: senior tranche on top, filled
    tranches = [(28, 1.0, True), (22, .7, False), (18, .5, False), (16, .35, False)]
    y = 22
    for h, op, fill in tranches:
        s.append(f'<rect x="200" y="{y}" width="92" height="{h}" stroke-width="1.2" stroke-opacity="{op}"'
                 + (' fill="#fff" fill-opacity=".92"' if fill else '') + '/>')
        y += h + 6
    s.append('<path d="M300 22v28" stroke-opacity=".6" stroke-width="1"/><path d="M297 22h6M297 50h6" stroke-opacity=".6" stroke-width="1"/>')
    return art("".join(s), "structuring")

def art_advisory():
    rnd = random.Random(7)
    s = ['<path d="M28 120H300M28 120V18" stroke-opacity=".45" stroke-width="1"/>']
    pts = []
    for _ in range(46):
        x = rnd.uniform(40, 290)
        fx = 120 - 92 * math.sqrt((x - 28) / 272)
        y = fx + rnd.uniform(6, 70)
        if y < 116:
            pts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.6" fill="#fff" fill-opacity=".45" stroke="none"/>')
    s += pts
    d = "M" + " L".join(f"{x:.1f} {120 - 92 * math.sqrt((x - 28) / 272):.1f}" for x in range(34, 300, 6))
    s.append(f'<path class="draw" d="{d}" stroke-width="1.6"/>')
    tx = 150; ty = 120 - 92 * math.sqrt((tx - 28) / 272)
    s.append(f'<path d="M28 96 L{tx + 120} {ty - 40}" stroke-dasharray="3 5" stroke-opacity=".55" stroke-width="1"/>')
    s.append(f'<circle cx="{tx}" cy="{ty:.1f}" r="4.5" fill="#fff" stroke="none"/><circle class="pulse" cx="{tx}" cy="{ty:.1f}" r="10" stroke-opacity=".6" stroke-width="1"/>')
    return art("".join(s), "advisory")

def art_quant():
    s = []
    for k in range(11):
        off = k * 7
        pts = []
        for i in range(0, 61):
            u = i / 60
            x = 20 + u * 220 + off * 1.3
            z = 18 * math.exp(-((u - .45) ** 2) / .04) * (1 - k / 14) + 6 * math.sin(u * 7 + k * .6)
            y = 112 - off - z
            pts.append(f"{x:.1f} {y:.1f}")
        s.append(f'<path d="M{" L".join(pts)}" stroke-width="1" stroke-opacity="{.25 + .06 * k:.2f}"/>')
    for i in range(0, 61, 10):
        u = i / 60
        pts = []
        for k in range(11):
            off = k * 7
            x = 20 + u * 220 + off * 1.3
            z = 18 * math.exp(-((u - .45) ** 2) / .04) * (1 - k / 14) + 6 * math.sin(u * 7 + k * .6)
            pts.append(f"{x:.1f} {112 - off - z:.1f}")
        s.append(f'<path d="M{" L".join(pts)}" stroke-width=".8" stroke-opacity=".3"/>')
    s.append('<text x="262" y="46" fill="#fff" fill-opacity=".85" stroke="none" font-family="Cormorant, Georgia, serif" font-size="30" font-style="italic">σ</text>')
    s.append('<text x="284" y="62" fill="#fff" fill-opacity=".55" stroke="none" font-family="Cormorant, Georgia, serif" font-size="16" font-style="italic">(K,T)</text>')
    return art("".join(s), "quant")

def art_origination():
    s = []
    rnd = random.Random(3)
    for y in range(16, 132, 9):          # faint dot field, suggesting a map
        for x in range(12, 316, 9):
            if rnd.random() < .42:
                s.append(f'<circle cx="{x}" cy="{y}" r=".9" fill="#fff" fill-opacity=".18" stroke="none"/>')
    hubs = {"US": (70, 58), "LDN": (152, 44), "UAE": (205, 74), "HK": (262, 68)}
    pairs = [("US", "LDN"), ("LDN", "UAE"), ("UAE", "HK"), ("US", "UAE"), ("LDN", "HK"), ("US", "HK")]
    for a, b in pairs:
        (x1, y1), (x2, y2) = hubs[a], hubs[b]
        mx, my = (x1 + x2) / 2, min(y1, y2) - abs(x2 - x1) * .28
        s.append(f'<path class="flow" d="M{x1} {y1} Q{mx:.0f} {my:.0f} {x2} {y2}" stroke-width="1.1" stroke-opacity=".7"/>')
    for name, (x, y) in hubs.items():
        s.append(f'<circle cx="{x}" cy="{y}" r="3.6" fill="#fff" stroke="none"/><circle class="pulse" cx="{x}" cy="{y}" r="8" stroke-width="1" stroke-opacity=".5"/>')
        s.append(f'<text x="{x}" y="{y + 20}" text-anchor="middle" fill="#fff" fill-opacity=".7" stroke="none" font-family="-apple-system, Helvetica, Arial, sans-serif" font-size="7.5" letter-spacing="1.5">{name}</text>')
    return art("".join(s), "origination")

ART = {"structuring": art_structuring(), "advisory": art_advisory(), "quant": art_quant(), "origination": art_origination()}

SERVICES = [
    ("structuring", "Structuring", "Nyla Partners' founders bring deep experience in private deal structuring. Examples include the design of a CDO-style senior tranche on a portfolio of private equity transactions, or the application of crypto-miners to absorb excess renewable energy capacity."),
    ("advisory", "Investment Advisory", "With substantial track record in delivering capital-efficient strategies across traditional and digital asset classes, Nyla Partners works with world-class investment advisors developing investment products, with a tailored risk profile and high Sortino."),
    ("quant", "Quantitative Consulting", "Nyla Partners brings world-class expertise in delivering quantitative solutions. Its founders lectured at leading institutions including Imperial College, Cambridge, and LSE, and presented at industry-leading conferences such as QuantMinds."),
    ("origination", "Deal Origination", "Backed by two decades of experience at leading investment banks and hedge funds, Nyla Partners’ leadership unlocks a global network for top consultancies and fintech firms, accelerating growth through targeted introductions and deal origination."),
]
services = f"""  <div class="intro reveal" style="--i:1">
    <p>We specialize in Quantitative Investment Management and Private Deal Structuring.</p>
    <p>Leveraging a global network, we partner with top consulting and fin-tech firms to drive innovation and growth.</p>
  </div>
  <p class="hint-line reveal" style="--i:2">{FLIP}Select a service to turn it over</p>
  <div class="ethos svc-grid">
""" + "\n".join(
    f'    <div class="flip svc reveal" style="--i:{i+3}" role="button" tabindex="0" aria-pressed="false"><div class="inner">'
    f'<div class="face front"><div class="img">{ART[k]}</div><div class="cap"><span class="eico">{ICONS[k]}</span><h2>{t}</h2></div><span class="turn">{FLIP}</span></div>'
    f'<div class="face back"><p>{p}</p><span class="turn">{FLIP}</span></div>'
    '</div></div>'
    for i, (k, t, p) in enumerate(SERVICES)) + "\n  </div>"

LEGAL = [
    ("No Investment Advice", "The information provided on this website is for general informational purposes only and should not be construed as investment, financial, legal, or tax advice. Users should conduct their own due diligence and seek independent professional advice before making any business decisions."),
    ("Electronic Communications", "Any communication from Nyla, including emails, is confidential and intended solely for the recipient. If you receive a message in error, please delete it and notify the sender immediately. Nyla makes no representation regarding the accuracy, completeness, or reliability of information shared via electronic communication. No email or message constitutes an offer to buy or sell any asset, nor should it be relied upon as professional advice."),
    ("Privacy &amp; Data Protection", "NYLA PARTNERS may collect and store personal data as necessary to respond to inquiries, conduct business operations, and comply with legal obligations. We do not sell or share personal data with third parties except where required by law or necessary for business functions. Users have the right to request access, correction, or deletion of their personal information by contacting us."),
    ("Compliance", 'Any business conducted by the company is subject to the relevant laws of the jurisdictions in which we operate. For any compliance-related inquiries, please contact <a class="link" href="mailto:compliance@nylapartners.com">compliance@nylapartners.com</a>.'),
]
legal = '  <div class="legal">\n' + "\n".join(
    f'    <section class="reveal" style="--i:{i+1}"><h2>{h}</h2><p>{p}</p></section>' for i, (h, p) in enumerate(LEGAL)) + "\n  </div>"

for key, title, body in [("about", "About", about), ("ethos", "Our Ethos", ethos), ("services", "Services", services), ("legal", "Legal Notices", legal)]:
    out = SITE / "index.html" if key == "about" else SITE / key / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(page(key, title, body))
    print("wrote", out.relative_to(SITE))
