#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Prepare icons, screenshots and OG images for one app site.

Usage:
    python3 tools/prepare_app_assets.py tase

Reads tools/apps/<id>/app.json plus tools/apps/<id>/assets.json, writes into
<id>/assets/. Requires Pillow; the build itself does not.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
FONT_SANS = "/System/Library/Fonts/Helvetica.ttc"
FONT_CJK = "/System/Library/Fonts/Hiragino Sans GB.ttc"
FONT_JA = "/System/Library/Fonts/ヒラギノ角ゴシック W6.ttc"


def font(size: int, locale: str = "en", bold: bool = False) -> ImageFont.FreeTypeFont:
    if locale == "ja":
        path = FONT_JA if Path(FONT_JA).exists() else FONT_CJK
    elif locale in ("zh-hans", "zh-hant"):
        path = FONT_CJK
    else:
        path = FONT_SANS
    if not Path(path).exists():
        path = FONT_SANS
    try:
        return ImageFont.truetype(path, size, index=0)
    except Exception:
        return ImageFont.load_default()


def rounded_icon(source: Path, size: int) -> Image.Image:
    image = Image.open(source).convert("RGBA")
    image = image.resize((size, size), Image.LANCZOS)
    mask = Image.new("L", (size, size), 0)
    draw = ImageDraw.Draw(mask)
    radius = int(size * 0.22)
    draw.rounded_rectangle((0, 0, size, size), radius=radius, fill=255)
    output = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    output.paste(image, (0, 0), mask)
    return output


def wrap(draw: ImageDraw.ImageDraw, text: str, fnt, max_width: int) -> list[str]:
    """Wrap by spaces, then by characters for scripts without spaces."""
    words = text.split(" ")
    lines: list[str] = []
    current = ""
    for word in words:
        candidate = f"{current} {word}".strip()
        if draw.textlength(candidate, font=fnt) <= max_width:
            current = candidate
            continue
        if current:
            if draw.textlength(current, font=fnt) < max_width * 0.3:
                # Keep a short lead-in (e.g. "TaSe") on the same line as a
                # long unbreakable CJK sentence instead of leaving it alone.
                word = f"{current} {word}"
                current = ""
            else:
                lines.append(current)
                current = ""
        # A single token can still be wider than the line (CJK paragraphs
        # have no spaces), so break it character by character.
        chunk = ""
        for char in word:
            if draw.textlength(chunk + char, font=fnt) <= max_width:
                chunk += char
            else:
                lines.append(chunk)
                chunk = char
        current = chunk
    if current:
        lines.append(current)
    return lines


def hex_rgb(value: str) -> tuple[int, int, int]:
    value = value.lstrip("#")
    return tuple(int(value[index:index + 2], 16) for index in (0, 2, 4))


def make_og(app, content, locale: str, output: Path, background, accent: str) -> None:
    width, height = 1200, 630
    base = tuple(background) if isinstance(background, list) else hex_rgb(background)
    image = Image.new("RGB", (width, height), base)
    draw = ImageDraw.Draw(image)
    accent_rgb = hex_rgb(accent)
    for index in range(height):
        ratio = index / height
        color = tuple(int(base[c] * (1 - 0.18 * ratio) + accent_rgb[c] * 0.18 * ratio) for c in range(3))
        draw.line((0, index, width, index), fill=color)
    draw.ellipse((width - 360, -180, width + 180, 360), fill=accent_rgb)
    icon = rounded_icon(Path(app.config["icon_source"]), 168)
    image.paste(icon, (96, 96), icon)
    page = content[locale]["home"]
    name_font = font(72, locale)
    tag_font = font(34, locale)
    small_font = font(24, locale)
    draw.text((96, 306), app.site_name, font=name_font, fill=hex_rgb(app.theme["ink"]))
    max_width = width - 240
    lines = wrap(draw, page["lede"], tag_font, max_width)
    if len(lines) > 3:
        # Keep the card readable: fall back to the first sentence instead of
        # cutting a long lede in the middle of a clause.
        first = re.split(r"(?<=[.。！？!?])\s*", page["lede"], maxsplit=1)[0]
        lines = wrap(draw, first, tag_font, max_width)[:3]
    y = 408
    for line in lines:
        draw.text((96, y), line, font=tag_font, fill=hex_rgb(app.theme["muted"]))
        y += 46
    draw.text((96, height - 64), "xiaoweidev.app" + app.base_path, font=small_font,
              fill=hex_rgb(app.theme["muted"]))
    output.parent.mkdir(parents=True, exist_ok=True)
    image.save(output, "JPEG", quality=88, optimize=True)


def main(app_id: str) -> None:
    app_dir = ROOT / "tools" / "apps" / app_id
    app_json = json.loads((app_dir / "app.json").read_text(encoding="utf-8"))
    assets = json.loads((app_dir / "assets.json").read_text(encoding="utf-8"))
    sys.path.insert(0, str(ROOT / "tools"))
    import appsite

    app = appsite.App(app_dir, ROOT)
    icon_source = Path(assets["icon"])
    if not icon_source.exists():
        raise SystemExit(f"icon not found: {icon_source}")
    app.config["icon_source"] = str(icon_source)

    icons_dir = ROOT / app_id / "assets" / "icons"
    icons_dir.mkdir(parents=True, exist_ok=True)
    for size in (180, 192, 512):
        rounded_icon(icon_source, size).save(icons_dir / f"icon-{size}.png")
    rounded_icon(icon_source, 180).save(icons_dir / "apple-touch-icon.png")
    rounded_icon(icon_source, 32).save(icons_dir / "favicon-32.png")

    screenshot_dir = ROOT / app_id / "assets" / "img" / "screens"
    for locale, spec in assets.get("screens", {}).items():
        target = screenshot_dir / locale
        target.mkdir(parents=True, exist_ok=True)
        for name, filename in spec["files"].items():
            source = Path(spec["dir"]) / f"{filename}.png"
            if not source.exists():
                raise SystemExit(f"screenshot not found: {source}")
            image = Image.open(source).convert("RGB")
            image = image.resize((720, round(image.height * 720 / image.width)), Image.LANCZOS)
            image.save(target / f"{name}.webp", "WEBP", quality=84, method=6)

    og_dir = ROOT / app_id / "assets" / "img" / "og"
    for locale in app.locale_by_id:
        make_og(app, app.content, locale, og_dir / f"{locale}.jpg",
                assets.get("og_background", app.theme["bg_alt"]),
                assets.get("og_accent", app.theme["brand"]))
    print(f"Prepared assets for {app_id}: icons, {len(assets.get('screens', {}))} screenshot sets, OG images.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: python3 tools/prepare_app_assets.py <app-id>")
    main(sys.argv[1])
