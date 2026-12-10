"""Build profile SVGs: uv run --with fonttools python scripts/build-profile-assets.py."""

import base64
import hashlib
from html import escape
from pathlib import Path
import re
import xml.etree.ElementTree as ET

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
FONT = TTFont(ASSETS / "fonts/Anton-Regular.ttf")
GLYPHS = FONT.getGlyphSet()
CMAP = FONT.getBestCmap()
UPM = FONT["head"].unitsPerEm
GREEN = "#c4ff00"
WHITE = "#eeefe8"
BLACK = "#0a0c0a"
VA_PATHS = [node.attrib["d"] for node in ET.parse(ASSETS / "source/va-mark.svg").iter("{http://www.w3.org/2000/svg}path")]


def title(value, x, y, size, fill=WHITE, width=None):
    """Outline display lettering so GitHub needs no external font requests."""
    positions, cursor = [], 0
    for char in value:
        glyph = GLYPHS[CMAP[ord(char)]]
        pen = SVGPathPen(GLYPHS)
        glyph.draw(pen)
        positions.append(f'<path transform="translate({cursor} 0)" d="{pen.getCommands()}"/>')
        cursor += glyph.width
    sx = width / cursor if width else size / UPM
    return f'<g aria-label="{escape(value)}" fill="{fill}" transform="translate({x} {y}) scale({sx:.6f} {-size / UPM:.6f})">{"".join(positions)}</g>'


def label(value, x, y, size=14, fill=WHITE, extra=""):
    return f'<text x="{x}" y="{y}" font-family="ui-monospace, SFMono-Regular, Consolas, monospace" font-weight="600" font-size="{size}" fill="{fill}" {extra}>{escape(value)}</text>'


def symbol(x, y, size, fill=BLACK):
    # Original VA geometry from the portfolio; preserve both paths exactly.
    paths = ''.join(f'<path d="{path}"/>' for path in VA_PATHS)
    return f'<g transform="translate({x} {y}) scale({size / 280})" fill="{fill}">{paths}</g>'


def barcode(x, y, width=1, height=18):
    return ''.join(f'<rect x="{x+i*width}" y="{y}" width="{width * (1 if i % 3 else 2)}" height="{height}"/>' for i in [0, 3, 5, 8, 12, 15, 17, 21, 24, 27, 29, 33, 37, 40, 44, 47, 49, 53, 56, 60])


def banner(mobile=False):
    w, h = (720, 640) if mobile else (1200, 480)
    art = base64.b64encode((ASSETS / "source/destroyer.webp").read_bytes()).decode()
    art_x, art_y, art_w = (285, 18, 460) if mobile else (650, -10, 600)
    baseline = 442 if mobile else 328
    name_width = 650 if mobile else 690
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc">
<title id="title">Ch1mpleo — Do Huu Viet Anh</title>
<desc id="desc">Software developer and visual builder in Vietnam. A monochrome Marathon Destroyer, acid-green identity card, bold lettering, and Viet Anh's original VA mark.</desc>
<defs>
  <clipPath id="frame"><rect width="{w}" height="{h}"/></clipPath>
  <filter id="mono" color-interpolation-filters="sRGB"><feColorMatrix type="saturate" values="0"/></filter>
  <linearGradient id="shade"><stop stop-color="{BLACK}"/><stop offset=".48" stop-color="{BLACK}" stop-opacity=".94"/><stop offset=".78" stop-color="{BLACK}" stop-opacity="0"/></linearGradient>
  <linearGradient id="bottom" x1="0" y1="0" x2="0" y2="1"><stop offset=".15" stop-color="{BLACK}" stop-opacity="0"/><stop offset="1" stop-color="{BLACK}"/></linearGradient>
  <pattern id="dots" width="23" height="23" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.5" fill="{GREEN}"/></pattern>
</defs>
<g clip-path="url(#frame)">
<rect width="{w}" height="{h}" fill="{BLACK}"/>
<circle cx="{w-190}" cy="210" r="180" fill="none" stroke="#30372a"/>
<path d="M{w-398} 210H{w-12}M{w-190} 8V422" stroke="#20271c"/>
<image href="data:image/webp;base64,{art}" x="{art_x}" y="{art_y}" width="{art_w}" height="{art_w*2}" filter="url(#mono)"/>
<rect width="{w}" height="{h}" fill="url(#shade)"/>
<rect y="{baseline-85}" width="{w}" height="{h-baseline+85}" fill="url(#bottom)"/>
<rect x="{w-120}" y="26" width="92" height="115" fill="url(#dots)" opacity=".7"/>
<rect x="32" y="32" width="168" height="148" rx="2" fill="{GREEN}"/>
{symbol(48,54,94)}
{label('VN',150,108,23,BLACK)}
<g fill="{BLACK}">{barcode(44,166,2,6)}</g>
{label('DO HUU',224,54,19)}
{label('VIET ANH',224,79,19)}
{label('BASED IN VIETNAM',224,110,12,'#a3ab99')}
{label('SOFTWARE + VISUALS',224,132,12,'#a3ab99')}
{title('CH1MPLEO',29,baseline,138 if mobile else 132,width=name_width)}
{label('SOFTWARE DEVELOPER',34,baseline+38,24)}
{label('WEB, MOBILE & CREATIVE CODE',34,baseline+69,17,'#a3ab99')}
<path d="M34 {h-66}H{370 if mobile else 690}" stroke="{GREEN}" stroke-width="2"/>
{label('BUILD. EXPERIMENT. REPEAT.',34,h-36,15,GREEN)}
{label('DESTROYER / MARATHON',w-23,176,11,GREEN,extra=f'transform="rotate(90 {w-23} 176)"')}
<path d="M{w-60} {h-73}v26m-13-13h26" stroke="{GREEN}" stroke-width="2"/>
<rect x=".5" y=".5" width="{w-1}" height="{h-1}" fill="none" stroke="#30372a"/>
</g></svg>'''


def section(number, name, end):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="720" height="60" viewBox="0 0 720 60" role="img" aria-label="{number}. {name}">
<style>@media(max-width:500px){{.detail{{display:none}}}}</style>
<rect width="720" height="60" fill="{BLACK}"/>
<rect x="0" y="11" width="38" height="38" fill="{GREEN}"/>
{label(number,7,38,21,BLACK)}
{title(name,52,41,28)}
<g class="detail"><path d="M360 30H550" stroke="#343c2c"/>
{label(end,706,34,10,'#a3ab99',extra='text-anchor="end"')}</g>
</svg>'''


def link_button(name, width, email=False):
    x = width - 12
    icon = (f'<path d="M{x} 7h10v7h-10z m0 0 5 4 5-4"/>' if email else
            f'<path d="M{x} 14l7-7m-6 0h6v6"/>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="20" viewBox="0 0 {width} 20" role="img" aria-label="{name.title()}">
<rect width="{width}" height="20" fill="{BLACK}"/>
<rect x="1" y="9" width="2" height="2" fill="{GREEN}"/>
{label(name,8,14,10)}
<path d="M8 19H{width-3}" stroke="#343c2c"/>
<g fill="none" stroke="{GREEN}" stroke-width="1">{icon}</g>
</svg>'''


ASSETS.mkdir(exist_ok=True)
for name, value in {
    "profile-header.svg": banner(),
    "profile-header-mobile.svg": banner(True),
    "section-profile.svg": section("01", "WHO I AM", "PERSONAL FILE"),
    "section-toolkit.svg": section("02", "TOOLKIT", "WORKING MATERIALS"),
    "section-after-hours.svg": section("03", "AFTER HOURS", "OFF THE CLOCK"),
    "section-contributions.svg": section("04", "CONTRIBUTION LOG", "BUILD HISTORY"),
    "link-portfolio.svg": link_button("PORTFOLIO", 82),
    "link-projects.svg": link_button("PROJECTS", 74),
    "link-email.svg": link_button("EMAIL", 54, email=True),
    "deku-label.svg": f'''<svg xmlns="http://www.w3.org/2000/svg" width="300" height="34" viewBox="0 0 300 34" role="img" aria-label="Keep moving forward">
<rect width="300" height="34" fill="{BLACK}"/><rect width="5" height="34" fill="{GREEN}"/>{label('KEEP MOVING FORWARD',19,23,17,GREEN)}<path d="M277 8v18m-9-9h18" stroke="{GREEN}"/></svg>''',
    "section-divider.svg": f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="24" viewBox="0 0 1200 24" role="img" aria-label="Section divider"><path d="M0 12H1200" stroke="#343c2c"/><path d="M0 12H110" stroke="{GREEN}" stroke-width="3"/>{symbol(1170,2,21,GREEN)}</svg>''',
}.items():
    (ASSETS / name).write_text(value + "\n", encoding="utf-8", newline="\n")
    print(f"Built assets/{name}")

# GitHub caches raw image URLs. Change the URL only when the banner bytes change.
readme_path = ROOT / "README.md"
readme = readme_path.read_text(encoding="utf-8")
for name in ("profile-header.svg", "profile-header-mobile.svg"):
    version = hashlib.sha256((ASSETS / name).read_bytes()).hexdigest()[:12]
    pattern = r"\./assets/" + re.escape(name) + r"(?:\?v=[\da-f]+)?"
    readme = re.sub(pattern, f"./assets/{name}?v={version}", readme)
readme_path.write_text(readme, encoding="utf-8", newline="\n")
