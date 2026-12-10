"""Build the BackupBattery GitHub Pages site from the Markdown reports.

Usage: python3 build.py  (requires pandoc on PATH)
"""
import pathlib
import re
import subprocess

ROOT = pathlib.Path(__file__).resolve().parent
REPORTS = ROOT / "reports"

PAGES = [
    ("asc.html", "asc-backup-battery-comparison.md", "Surgery Center Backup"),
    ("residential.html", "residential-ul9540-battery-comparison.md", "Residential Comparison"),
]

CSS = """
:root{--bg:#fbfaf7;--fg:#1d2321;--muted:#5d6763;--line:#dcd8cf;--accent:#1f5f8b;--accent2:#2f7d5b;--warn:#a5520f;--card:#fff}
@media (prefers-color-scheme:dark){:root{--bg:#141817;--fg:#e6e9e7;--muted:#9aa5a0;--line:#2c3431;--accent:#7db7de;--accent2:#7cc4a2;--warn:#e2a066;--card:#1b201f}}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.6 Charter,"Bitstream Charter","Iowan Old Style",Georgia,serif}
header.site{border-bottom:1px solid var(--line);background:var(--card);position:sticky;top:0;z-index:5}
header.site .wrap{display:flex;gap:1.25rem;align-items:baseline;flex-wrap:wrap;padding:.8rem 1.25rem}
header.site a.brand{font:600 1.05rem/1.2 ui-sans-serif,system-ui,-apple-system,"Segoe UI",sans-serif;color:var(--fg);text-decoration:none;letter-spacing:.01em}
nav a{font:500 .92rem ui-sans-serif,system-ui,-apple-system,"Segoe UI",sans-serif;color:var(--muted);text-decoration:none;margin-right:1rem}
nav a.active,nav a:hover{color:var(--accent)}
.wrap{max-width:1180px;margin:0 auto}
main{padding:1.5rem 1.25rem 4rem}
article{max-width:1180px}
h1,h2,h3{font-family:ui-sans-serif,system-ui,-apple-system,"Segoe UI",sans-serif;line-height:1.25;letter-spacing:-.01em}
h1{font-size:2rem;margin:.5rem 0 1rem}
h2{font-size:1.4rem;margin:2.4rem 0 .8rem;padding-top:.6rem;border-top:1px solid var(--line)}
h3{font-size:1.1rem;margin:1.6rem 0 .5rem}
p,li{max-width:78ch}
a{color:var(--accent)}
hr{border:0;border-top:1px solid var(--line);margin:2rem 0}
code{font:.88em ui-monospace,SFMono-Regular,Menlo,monospace;background:rgba(127,127,127,.12);padding:.1em .3em;border-radius:3px}
.table-wrap{overflow-x:auto;margin:1rem 0 1.5rem;border:1px solid var(--line);border-radius:6px;background:var(--card)}
table{border-collapse:collapse;width:100%;font:.86rem/1.45 ui-sans-serif,system-ui,-apple-system,"Segoe UI",sans-serif}
th,td{padding:.55rem .7rem;border-bottom:1px solid var(--line);vertical-align:top;text-align:left}
th{background:rgba(127,127,127,.08);font-weight:600;white-space:nowrap}
tr:last-child td{border-bottom:0}
blockquote{margin:1rem 0;padding:.2rem 1rem;border-left:3px solid var(--warn);color:var(--muted)}
.lede{font-size:1.1rem;color:var(--muted);max-width:70ch}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:1.25rem;margin:2rem 0}
.card{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:1.25rem 1.4rem}
.card h2{border:0;margin:0 0 .4rem;padding:0;font-size:1.2rem}
.card p{margin:.4rem 0}
.card a.go{display:inline-block;margin-top:.6rem;font:600 .95rem ui-sans-serif,system-ui,sans-serif;text-decoration:none}
.tag{display:inline-block;font:600 .72rem ui-sans-serif,system-ui,sans-serif;text-transform:uppercase;letter-spacing:.06em;color:var(--accent2)}
.note{font-size:.9rem;color:var(--muted);border-top:1px solid var(--line);padding-top:1rem;margin-top:3rem}
footer{border-top:1px solid var(--line);color:var(--muted);font:.85rem ui-sans-serif,system-ui,sans-serif;padding:1.2rem 1.25rem}
"""

TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | Backup Battery Review</title>
<meta name="description" content="{desc}">
<style>{css}</style>
</head>
<body>
<header class="site"><div class="wrap">
<a class="brand" href="index.html">Backup Battery Review</a>
<nav>{nav}</nav>
</div></header>
<main><div class="wrap">
{body}
</div></main>
<footer><div class="wrap">Planning-level review, December 2026. Not an engineering design or legal opinion. Verify certifications, codes, and prices with the manufacturer, the AHJ, and your engineer of record. Source Markdown is in <a href="https://github.com/dmhenke/BackupBattery/tree/main/reports">/reports</a>.</div></footer>
</body>
</html>
"""


def nav(active):
    items = [("index.html", "Overview")] + [(f, label) for f, _, label in PAGES]
    out = []
    for href, label in items:
        cls = ' class="active"' if href == active else ""
        out.append(f'<a href="{href}"{cls}>{label}</a>')
    return "".join(out)


def render(md_text):
    html = subprocess.run(["pandoc", "-f", "gfm-tex_math_dollars", "-t", "html5", "--wrap=none"],
                          input=md_text, capture_output=True, text=True, check=True).stdout
    html = re.sub(r"<table>", "<table>", html)
    html = re.sub(r"<table>", '<div class="table-wrap"><table>', html)
    html = html.replace("</table>", "</table></div>")
    html = re.sub(r'<a href="(https?://[^"]+)"', r'<a href="\1" rel="noopener" target="_blank"', html)
    return html


def first_heading(md_text):
    m = re.search(r"^#\s+(.+)$", md_text, re.M)
    return m.group(1).strip() if m else "Report"


def write(name, title, desc, body):
    (ROOT / name).write_text(
        TEMPLATE.format(title=title, desc=desc, css=CSS, nav=nav(name), body=body),
        encoding="utf-8",
    )


for out, src, label in PAGES:
    md = (REPORTS / src).read_text(encoding="utf-8")
    write(out, first_heading(md), label, f"<article>{render(md)}</article>")

index_body = """
<h1>Backup Battery Review</h1>
<p class="lede">Code review and product comparison of UL 9540 battery energy storage for backup power, written for two settings in the Salt Lake City area (Rocky Mountain Power territory): a licensed ambulatory surgery center and a single-family residence.</p>
<div class="cards">
  <div class="card">
    <span class="tag">Commercial / health care</span>
    <h2>Surgery Center Backup Power</h2>
    <p>Why a Utah-licensed ASC still needs an on-site generator, where batteries add value (OR ride-through, generator hybrid, demand shaving), illustrative sizing, and a comparison of commercial UL 9540 systems (Sol-Ark L3, Fortress eSpire, Sungrow PowerStack, Enphase IQ C80, EG4 XR 60, and others), plus business tax credits and rebates.</p>
    <a class="go" href="asc.html">Read the ASC review &rarr;</a>
  </div>
  <div class="card">
    <span class="tag">Residential</span>
    <h2>Residential UL 9540 Battery Comparison</h2>
    <p>Hardware cost per kWh, technical specs, and UL 9540 listing basis for 48 V DC and AC-coupled home batteries (EG4, Pytes, RUiXU, Discover, Tesla Powerwall 3, FranklinWH, Enphase, EcoFlow, and others). Also covers Utah IRC R328 / NFPA 855 limits and where to look up listings.</p>
    <a class="go" href="residential.html">Read the residential comparison &rarr;</a>
  </div>
</div>
<h2>Key takeaways</h2>
<ul>
<li><strong>UL 9540 is a system listing.</strong> A 48 V battery is compliant only with the inverter pairings, or the DC-ESS configuration, named on its certificate.</li>
<li><strong>Residential limits (Utah IRC R328):</strong> 20 kWh per unit; 40 kWh aggregate in utility spaces; 80 kWh in garages, on exterior walls, or outdoors.</li>
<li><strong>Commercial limits (2021 IFC &sect;1207):</strong> applies to lithium-ion ESS above 20 kWh. Nonresidential units are limited to 50 kWh with 3 ft spacing unless UL 9540A data supports otherwise.</li>
<li><strong>Health care:</strong> Utah licensing rules require an on-site generator for ambulatory surgery centers, so batteries supplement it rather than replace it.</li>
<li><strong>Business vs. homeowner incentives:</strong> a business-owned battery can still claim the 30% &sect;48E credit (+10% domestic content where eligible) plus 100% bonus depreciation and RMP's $200/kW commercial Wattsmart incentive. Homeowners lost &sect;25D after 2025. Example: an EG4 XR 60 (60 kWh) nets roughly $6k&ndash;$13k after incentives for a taxable business.</li>
<li><strong>Listing lookup:</strong> use UL Product iQ (category FTBW) together with the California Energy Commission Energy Storage System list, which accepts any OSHA-recognized testing lab.</li>
</ul>
<p class="note">Prepared December 2026. Prices and incentive terms change often. Each report cites its sources inline.</p>
"""
write("index.html", "Overview", "UL 9540 backup battery code review and comparison", index_body)
print("built:", ", ".join(["index.html"] + [p[0] for p in PAGES]))
