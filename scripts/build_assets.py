#!/usr/bin/env python3
"""SKMusyoka Profile Forge.

Configuration-driven generator for the GitHub profile identity. Reads
profile.config.json and regenerates the animated hero banner, then validates that
every asset referenced by README.md exists and parses as XML.

Usage:
    python3 scripts/build_assets.py            # regenerate + validate
    python3 scripts/build_assets.py --check    # validate only, fail on drift

Standard library only: no dependencies to install, no network access required.
"""

from __future__ import annotations

import argparse
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "profile.config.json"
ASSETS = ROOT / "assets"
README = ROOT / "README.md"

TAGLINE_SLOT_SECONDS = 2


def load_config() -> dict:
    with CONFIG.open(encoding="utf-8") as handle:
        return json.load(handle)


def tagline_keyframes(count: int) -> str:
    """One shared keyframe; items are offset by negative animation-delay."""
    cycle = count * TAGLINE_SLOT_SECONDS
    return f"""@keyframes tag{{0%,0.5%{{opacity:0;transform:translateY(9px)}}3%,13.5%{{opacity:1;transform:translateY(0)}}16.67%,100%{{opacity:0;transform:translateY(-9px)}}}}
    .tag{{opacity:0;animation:tag {cycle}s ease-in-out infinite}}
"""


def tagline_spans(taglines: list[str], palette: dict) -> str:
    lines = []
    for index, label in enumerate(taglines, start=1):
        safe = label.replace("&", "&amp;").replace("<", "&lt;")
        lines.append(
            f'    <text class="tag t{index}" x="88" y="296" fill="{palette["white"]}">{safe}</text>'
        )
    return "\n".join(lines)


def build_hero(config: dict) -> str:
    identity = config["identity"]
    palette = config["theme"]["palette"]
    taglines = config["tagline_rotation"]
    roles = " · ".join(identity["roles"][:2])
    delays = "\n".join(
        f'    .t{i}{{animation-delay:-{ (i - 1) * TAGLINE_SLOT_SECONDS }s}}'
        for i in range(1, len(taglines) + 1)
    )
    stars = [
        (112, 46, 1.4), (228, 82, 1.0), (336, 38, 1.6), (470, 64, 1.0),
        (588, 30, 1.3), (702, 72, 1.0), (820, 40, 1.5), (958, 66, 1.0),
        (1072, 34, 1.4), (1186, 78, 1.1), (64, 140, 1.0), (1240, 150, 1.2),
    ]
    star_nodes = "\n".join(
        f'  <circle class="tw" cx="{x}" cy="{y}" r="{r}" style="animation-delay:-{0.4 * i:.1f}s"/>'
        for i, (x, y, r) in enumerate(stars, start=1)
    )
    grid_h = "\n".join(
        f'    <line x1="0" y1="{y}" x2="1280" y2="{y}"/>' for y in range(274, 470, 26)
    )
    grid_v = "\n".join(
        f'    <line x1="640" y1="296" x2="{x}" y2="560"/>'
        for x in (-820, -500, -220, 20, 200, 340, 450, 540, 640, 740, 830, 940, 1080, 1260, 1500, 1780, 2100, 2420)
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 420" width="1280" height="420" role="img" aria-label="{identity['legal_name']} {identity['brand']} - {', '.join(identity['roles'])}, {identity['location']}">
<title>{identity['legal_name']} ({identity['brand']}) — {', '.join(config['specializations'])}</title>
<defs>
  <linearGradient id="bgSky" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{palette['midnight']}"/><stop offset="0.55" stop-color="#0B1120"/><stop offset="1" stop-color="{palette['navy']}"/></linearGradient>
  <linearGradient id="nameGrad" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{palette['white']}"/><stop offset="0.6" stop-color="#7FE9FF"/><stop offset="1" stop-color="{palette['electric_blue']}"/></linearGradient>
  <linearGradient id="ruleGrad" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{palette['cyan']}"/><stop offset="0.5" stop-color="{palette['purple']}"/><stop offset="1" stop-color="{palette['electric_blue']}" stop-opacity="0"/></linearGradient>
  <linearGradient id="fadeUp" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{palette['midnight']}" stop-opacity="0.95"/><stop offset="1" stop-color="{palette['midnight']}" stop-opacity="0"/></linearGradient>
  <linearGradient id="plateTop" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{palette['cyan']}" stop-opacity="0.22"/><stop offset="1" stop-color="{palette['purple']}" stop-opacity="0.10"/></linearGradient>
  <radialGradient id="coreGlow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{palette['cyan']}" stop-opacity="0.42"/><stop offset="0.45" stop-color="{palette['electric_blue']}" stop-opacity="0.14"/><stop offset="1" stop-color="{palette['electric_blue']}" stop-opacity="0"/></radialGradient>
  <radialGradient id="topLight" cx="0.5" cy="0.1" r="0.75"><stop offset="0" stop-color="{palette['purple']}" stop-opacity="0.20"/><stop offset="1" stop-color="{palette['purple']}" stop-opacity="0"/></radialGradient>
  <clipPath id="gridClip"><rect x="0" y="296" width="1280" height="124"/></clipPath>
  <style>
    text{{font-family:{config['theme']['typography']['display']}}}
    .mono{{font-family:{config['theme']['typography']['technical']}}}
    @keyframes gridMove{{from{{transform:translateY(0)}}to{{transform:translateY(26px)}}}}
    @keyframes twinkle{{0%,100%{{opacity:.12}}50%{{opacity:.95}}}}
    @keyframes drift{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-16px)}}}}
    @keyframes pulse{{0%,100%{{opacity:.30}}50%{{opacity:1}}}}
    @keyframes flow{{to{{stroke-dashoffset:-64}}}}
    @keyframes breathe{{0%,100%{{opacity:.22}}50%{{opacity:.52}}}}
    @keyframes scanline{{0%{{opacity:0;transform:translateY(0)}}12%{{opacity:.85}}88%{{opacity:.85}}100%{{opacity:0;transform:translateY(112px)}}}}
    {tagline_keyframes(len(taglines))}    .grid{{animation:gridMove 2.6s linear infinite}}
    .tw{{animation:twinkle 3.4s ease-in-out infinite}}
    .drift{{animation:drift 7s ease-in-out infinite}}
    .pulse{{animation:pulse 2.8s ease-in-out infinite}}
    .flow{{stroke-dasharray:6 10;animation:flow 2.2s linear infinite}}
    .breathe{{animation:breathe 5s ease-in-out infinite}}
    .scan{{animation:scanline 4.5s ease-in-out infinite}}
{delays}
    @media (prefers-reduced-motion: reduce){{*{{animation:none !important}}.tag{{opacity:0}}.t1{{opacity:1}}}}
  </style>
</defs>
<rect width="1280" height="420" fill="url(#bgSky)"/>
<rect width="1280" height="420" fill="url(#topLight)"/>
<g fill="{palette['white']}">
{star_nodes}
</g>
<g clip-path="url(#gridClip)">
  <g class="grid" stroke="{palette['electric_blue']}" stroke-width="1" opacity="0.42">
{grid_h}
  </g>
  <g stroke="{palette['cyan']}" stroke-width="1" opacity="0.22">
{grid_v}
  </g>
  <rect x="0" y="296" width="1280" height="124" fill="url(#fadeUp)"/>
</g>
<g class="breathe"><ellipse cx="930" cy="212" rx="300" ry="190" fill="url(#coreGlow)"/></g>
<g stroke="{palette['purple']}" stroke-width="1" fill="none" opacity="0.5">
  <polyline class="flow" points="640,296 700,296 736,262 736,214" style="animation-delay:-0.4s"/>
  <polyline class="flow" points="1216,300 1150,300 1114,266 1114,224" style="animation-delay:-1.2s"/>
</g>
<g class="drift" style="animation-delay:-1.5s">
  <rect x="676" y="70" width="128" height="74" rx="8" fill="#0B1120" fill-opacity="0.92" stroke="{palette['electric_blue']}" stroke-opacity="0.5"/>
  <g stroke="{palette['cyan']}" stroke-opacity="0.72" stroke-width="2.6" stroke-linecap="round"><line x1="688" y1="99" x2="726" y2="99"/><line x1="688" y1="109" x2="752" y2="109"/><line x1="688" y1="119" x2="712" y2="119"/></g>
</g>
<g fill="none" stroke="{palette['electric_blue']}" stroke-opacity="0.55"><ellipse cx="930" cy="212" rx="248" ry="104" class="flow" style="animation-delay:-0.7s"/></g>
<g fill="none" stroke="{palette['purple']}" stroke-opacity="0.4"><ellipse cx="930" cy="212" rx="186" ry="150" class="flow" style="animation-delay:-1.5s"/></g>
<g>
  <polygon points="930,132 1046,190 930,248 814,190" fill="url(#plateTop)" stroke="{palette['cyan']}" stroke-opacity="0.85" stroke-width="1.4"/>
  <polygon points="930,180 1046,238 930,296 814,238" fill="#0B1120" fill-opacity="0.85" stroke="{palette['electric_blue']}" stroke-opacity="0.7" stroke-width="1.2"/>
  <polygon points="930,228 1046,286 930,344 814,286" fill="{palette['midnight']}" fill-opacity="0.9" stroke="{palette['purple']}" stroke-opacity="0.55" stroke-width="1.2"/>
  <line class="scan" x1="838" y1="188" x2="1022" y2="188" stroke="{palette['cyan']}" stroke-width="1.6"/>
  <circle class="pulse" cx="930" cy="132" r="4.6" fill="{palette['cyan']}"/>
  <circle class="pulse" style="animation-delay:-1s" cx="814" cy="190" r="3.6" fill="{palette['electric_blue']}"/>
  <circle class="pulse" style="animation-delay:-1.9s" cx="1046" cy="190" r="3.6" fill="{palette['purple']}"/>
  <circle class="pulse" style="animation-delay:-2.3s" cx="814" cy="286" r="3.4" fill="{palette['electric_blue']}"/>
  <circle class="pulse" style="animation-delay:-1.5s" cx="1046" cy="286" r="3.4" fill="{palette['cyan']}"/>
</g>
<g fill="{palette['cyan']}">
  <circle class="drift" cx="704" cy="196" r="3" style="animation-delay:-3.2s"/>
  <circle class="drift" cx="1160" cy="196" r="3" style="animation-delay:-1.1s"/>
  <circle class="drift" cx="754" cy="330" r="2.6" style="animation-delay:-5.1s"/>
  <circle class="drift" cx="1120" cy="318" r="2.6" style="animation-delay:-2.2s"/>
</g>
<g><rect x="40" y="40" width="1200" height="340" rx="18" fill="none" stroke="{palette['electric_blue']}" stroke-opacity="0.18" stroke-dasharray="3 9"/></g>
<g>
  <rect x="64" y="80" width="6" height="26" fill="{palette['cyan']}"/>
  <text x="86" y="104" font-size="46" font-weight="800" letter-spacing="3.4" fill="url(#nameGrad)">{identity['display_name_upper']}</text>
  <text x="88" y="140" class="mono" font-size="16" font-weight="600" letter-spacing="11" fill="{palette['cyan']}">{identity['brand'].upper()}</text>
  <rect x="88" y="158" width="330" height="2" fill="url(#ruleGrad)"/>
  <text x="88" y="192" font-size="14" font-weight="600" letter-spacing="2.4" fill="{palette['muted']}">{roles}</text>
  <text x="88" y="218" font-size="14" font-weight="600" letter-spacing="2.4" fill="{palette['muted']}">{identity['roles'][2]}</text>
  <text x="88" y="262" class="mono" font-size="12" letter-spacing="3" fill="{palette['electric_blue']}">&#9656; SPECIALIZATION</text>
  <g font-size="25" font-weight="700">
{tagline_spans(taglines, palette)}
  </g>
  <rect x="88" y="318" width="214" height="34" rx="17" fill="{palette['navy']}" stroke="{palette['cyan']}" stroke-opacity="0.45"/>
  <circle cx="110" cy="335" r="4.5" fill="none" stroke="{palette['cyan']}" stroke-width="1.5"/>
  <circle class="pulse" cx="110" cy="335" r="1.8" fill="{palette['cyan']}"/>
  <text x="126" y="340" class="mono" font-size="13" letter-spacing="2.2" fill="{palette['white']}">{identity['location'].upper()}</text>
</g>
</svg>
"""


def readme_references() -> list[str]:
    text = README.read_text(encoding="utf-8")
    return sorted(
        {src for src in extract_srcs(text) if not src.startswith(("http://", "https://", "mailto:"))}
    )


def extract_srcs(markdown: str) -> list[str]:
    results = []
    for chunk in markdown.split('src="')[1:]:
        results.append(chunk.split('"', 1)[0])
    for chunk in markdown.split("](")[1:]:
        target = chunk.split(")", 1)[0]
        if target.startswith("assets/"):
            results.append(target)
    return results


def validate() -> list[str]:
    problems = []
    for reference in readme_references():
        path = ROOT / reference
        if not path.exists():
            problems.append(f"README references missing asset: {reference}")
            continue
        try:
            ET.fromstring(path.read_text(encoding="utf-8"))
        except ET.ParseError as error:
            problems.append(f"{reference} is not well-formed XML: {error}")
    for asset in sorted(ASSETS.glob("*.svg")):
        try:
            ET.fromstring(asset.read_text(encoding="utf-8"))
        except ET.ParseError as error:
            problems.append(f"{asset.name} is not well-formed XML: {error}")
        body = asset.read_text(encoding="utf-8")
        if len(body) > 90_000:
            problems.append(f"{asset.name} exceeds the 90 KB budget")
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description="SKMusyoka Profile Forge")
    parser.add_argument("--check", action="store_true", help="validate only, do not write")
    args = parser.parse_args()

    config = load_config()

    if args.check:
        problems = validate()
        if problems:
            print("::error::validation failed", file=sys.stderr)
            for problem in problems:
                print(f"  - {problem}", file=sys.stderr)
            return 1
        print("OK: config parsed, assets well-formed, README references intact.")
        return 0

    ASSETS.mkdir(parents=True, exist_ok=True)
    hero = build_hero(config)
    (ASSETS / "hero.svg").write_text(hero, encoding="utf-8")
    print(f"generated assets/hero.svg ({len(hero):,} bytes)")

    problems = validate()
    if problems:
        for problem in problems:
            print(f"warning: {problem}", file=sys.stderr)
        return 1
    print("OK: assets valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
