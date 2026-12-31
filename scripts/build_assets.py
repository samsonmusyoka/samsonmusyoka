#!/usr/bin/env python3
"""SKMusyoka Profile Forge.

Configuration-driven generator for the GitHub profile hero banner, plus validators for the
whole asset set. Reads profile.config.json and substitutes values into
assets/hero.template.svg to produce assets/hero.svg.

Usage:
    python3 scripts/build_assets.py            # regenerate hero.svg, then validate
    python3 scripts/build_assets.py --check     # validate only, no writes (used by CI)

Standard library only. No dependencies, no network access, no build step.

The template approach is deliberate: the hero layout is hand-tuned composition, while the
identity strings, palette, fonts and tagline rotation are configuration. Substituting tokens
keeps the design stable while the content stays editable, and avoids the brace-escaping that an
f-string would require around the embedded CSS.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = ROOT / "profile.config.json"
TEMPLATE_PATH = ROOT / "assets" / "hero.template.svg"
HERO_PATH = ROOT / "assets" / "hero.svg"
README_PATH = ROOT / "README.md"
ASSETS_DIR = ROOT / "assets"
SIZE_BUDGET = 90_000
SLOT_SECONDS = 2
# The template legitimately contains placeholder tokens, so it is excluded from those checks.
TEMPLATE_NAME = "hero.template.svg"


def xml_escape(value: str) -> str:
    return value.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def tagline_css(count: int) -> str:
    """Build the rotation keyframes, base rule and per-item delays for `count` taglines."""
    if count < 1:
        raise ValueError("tagline_rotation must contain at least one entry")
    cycle = count * SLOT_SECONDS
    slot = 100.0 / count
    fade_in = min(3.0, slot * 0.18)
    hold_end = slot - min(3.0, slot * 0.18)
    keyframes = (
        f"    @keyframes tag{{0%,0.5%{{opacity:0;transform:translateY(9px)}}"
        f"{fade_in:.2f}%,{hold_end:.2f}%{{opacity:1;transform:translateY(0)}}"
        f"{slot:.2f}%,100%{{opacity:0;transform:translateY(-9px)}}}}\n"
    )
    base = f"    .tag{{opacity:0;animation:tag {cycle}s ease-in-out infinite}}\n"
    delays = (
        "    "
        + "".join(
            f".t{i}{{animation-delay:-{(i - 1) * SLOT_SECONDS}s}}"
            for i in range(1, count + 1)
        )
        + "\n"
    )
    return keyframes + base + delays


def tagline_spans(taglines: list[str]) -> str:
    return "\n".join(
        f'    <text class="tag t{i}" x="88" y="296">{xml_escape(label)}</text>'
        for i, label in enumerate(taglines, start=1)
    )


def validate_config(config: dict) -> list[str]:
    """Validate the configuration without adding a third-party schema dependency."""
    problems: list[str] = []
    required = {"identity", "theme", "tagline_rotation", "specializations", "verified_metrics"}
    missing = sorted(required - config.keys())
    if missing:
        problems.append(f"profile.config.json is missing: {', '.join(missing)}")

    identity = config.get("identity", {})
    for key in ("legal_name", "brand", "github_login", "display_name_upper", "location", "roles"):
        if not identity.get(key):
            problems.append(f"identity.{key} is required")
    if len(identity.get("roles", [])) < 3:
        problems.append("identity.roles needs at least three entries")

    palette = config.get("theme", {}).get("palette", {})
    for key in ("midnight", "navy", "electric_blue", "cyan", "purple", "white", "muted"):
        if not re.fullmatch(r"#[0-9A-Fa-f]{6}", str(palette.get(key, ""))):
            problems.append(f"theme.palette.{key} must be a six-digit hex colour")

    taglines = config.get("tagline_rotation", [])
    if not 1 <= len(taglines) <= 8:
        problems.append("tagline_rotation must contain between one and eight entries")
    if any(not isinstance(item, str) or not item.strip() for item in taglines):
        problems.append("tagline_rotation entries must be non-empty strings")

    metrics = config.get("verified_metrics", {})
    for key in ("as_of", "source", "public_repositories", "stars_earned", "member_since"):
        if key not in metrics:
            problems.append(f"verified_metrics.{key} is required")
    return problems


def build_hero(config: dict, template: str) -> str:
    identity = config["identity"]
    palette = config["theme"]["palette"]
    fonts = config["theme"]["typography"]
    roles = identity["roles"]
    taglines = config["tagline_rotation"]

    if len(roles) < 3:
        raise ValueError("identity.roles needs at least three entries for the hero layout")

    substitutions = {
        "__ARIA_LABEL__": xml_escape(
            f"{identity['legal_name']} {identity['brand']} - "
            f"{', '.join(roles)}, {identity['location']}"
        ),
        "__TITLE__": xml_escape(
            f"{identity['legal_name']} ({identity['brand']}) — "
            f"{', '.join(config['specializations'])}"
        ),
        "__NAME__": xml_escape(identity["display_name_upper"]),
        "__BRAND__": xml_escape(identity["brand"].upper()),
        "__ROLE_1__": xml_escape(roles[0]),
        "__ROLE_2__": xml_escape(roles[1]),
        "__ROLE_3__": xml_escape(roles[2]),
        "__LOCATION__": xml_escape(identity["location"].upper()),
        "__MIDNIGHT__": palette["midnight"],
        "__NAVY__": palette["navy"],
        "__BLUE__": palette["electric_blue"],
        "__CYAN__": palette["cyan"],
        "__PURPLE__": palette["purple"],
        "__WHITE__": palette["white"],
        "__MUTED__": palette["muted"],
        "__DISPLAY_FONT__": fonts["display"],
        "__MONO_FONT__": fonts["technical"],
        "__TAGLINE_CSS__": tagline_css(len(taglines)).rstrip("\n"),
        "__TAGLINE_SPANS__": tagline_spans(taglines),
    }

    output = template
    for token, value in substitutions.items():
        output = output.replace(token, value)

    leftovers = [token for token in substitutions if token in output]
    if leftovers:
        raise ValueError(f"template tokens left unsubstituted: {leftovers}")
    return output


def versioned_hero_path(config: dict) -> Path:
    version = config.get("meta", {}).get("version", "unversioned")
    return ASSETS_DIR / f"hero-{version}.svg"


def readme_asset_references() -> list[str]:
    markdown = README_PATH.read_text(encoding="utf-8")
    references = []
    for chunk in markdown.split('src="')[1:]:
        target = chunk.split('"', 1)[0]
        if not target.startswith(("http://", "https://", "mailto:")):
            references.append(target.split("?", 1)[0].split("#", 1)[0])
    return sorted(set(references))


def validate() -> list[str]:
    """Check config-driven output and every committed asset.

    Motion policy: an asset that animates must ship a prefers-reduced-motion fallback.
    Deliberately static assets (hero-static.svg and any file with no animation) are not
    required to declare one, because there is no motion to reduce.
    """
    problems: list[str] = []

    markdown = README_PATH.read_text(encoding="utf-8")
    if re.search(r'src=["\']https?://', markdown):
        problems.append("README contains an external image dependency; commit required images locally")

    for reference in readme_asset_references():
        path = ROOT / reference
        if not path.exists():
            problems.append(f"README references a missing asset: {reference}")

    for asset in sorted(ASSETS_DIR.glob("*.svg")):
        body = asset.read_text(encoding="utf-8")
        try:
            ET.fromstring(body)
        except ET.ParseError as error:
            problems.append(f"{asset.name} is not well-formed XML: {error}")
        if len(body.encode("utf-8")) > SIZE_BUDGET:
            problems.append(f"{asset.name} exceeds the {SIZE_BUDGET // 1000} KB size budget")
        if asset.name == TEMPLATE_NAME:
            continue
        if "__" in body:
            problems.append(f"{asset.name} still contains unsubstituted template tokens")
        animates = "animation:" in body or "@keyframes" in body
        if animates and "prefers-reduced-motion" not in body:
            problems.append(f"{asset.name} animates but has no prefers-reduced-motion fallback")

    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description="SKMusyoka Profile Forge")
    parser.add_argument(
        "--check",
        action="store_true",
        help="validate config, assets and README references without writing",
    )
    args = parser.parse_args()

    try:
        config = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        print(f"::error::could not read profile.config.json: {error}", file=sys.stderr)
        return 1

    problems = validate_config(config)
    if problems:
        for problem in problems:
            print(f"::error::{problem}", file=sys.stderr)
        return 1

    if args.check:
        try:
            template = TEMPLATE_PATH.read_text(encoding="utf-8")
            expected = build_hero(config, template)
        except (OSError, ValueError) as error:
            print(f"::error::could not build hero for staleness check: {error}", file=sys.stderr)
            return 1
        if HERO_PATH.read_text(encoding="utf-8") != expected:
            problems.append("assets/hero.svg is stale; run scripts/build_assets.py")
        versioned = versioned_hero_path(config)
        if not versioned.exists() or versioned.read_text(encoding="utf-8") != expected:
            problems.append(f"{versioned.name} is missing or stale; run scripts/build_assets.py")
        problems.extend(validate())
        if problems:
            for problem in problems:
                print(f"::error::{problem}", file=sys.stderr)
            return 1
        print("OK: config valid, hero current, assets well-formed, README references intact.")
        return 0

    try:
        template = TEMPLATE_PATH.read_text(encoding="utf-8")
        hero = build_hero(config, template)
    except (OSError, ValueError) as error:
        print(f"::error::generation failed: {error}", file=sys.stderr)
        return 1

    HERO_PATH.write_text(hero, encoding="utf-8")
    versioned = versioned_hero_path(config)
    versioned.write_text(hero, encoding="utf-8")
    print(f"generated assets/hero.svg and {versioned.name} ({len(hero.encode('utf-8')):,} bytes)")

    problems = validate()
    if problems:
        for problem in problems:
            print(f"::error::{problem}", file=sys.stderr)
        return 1
    print("OK: assets valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
