#!/usr/bin/env python3
"""Build the website's image assets from the Modii App Store material.

The generated WebP/PNG/JPG files are committed. This script is only needed when
the source screenshots or app icon change.

Example:
    python3 tools/prepare_assets.py \
      --screenshots /path/to/Modii/Docs/2026-12-28/app-store/screenshots \
      --icon /path/to/Modii/Modii/Assets.xcassets/AppIcon.appiconset/1024.png
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "modii" / "assets"
IMG = ASSETS / "img"
ICONS = ASSETS / "icons"
DEFAULT_SCREENSHOTS = Path("/Users/zhuangxiaowei/Projects/Modii/Docs/2026-12-28/app-store/screenshots")
DEFAULT_ICON = Path("/Users/zhuangxiaowei/Projects/Modii/Modii/Assets.xcassets/AppIcon.appiconset/1024.png")

LOCALES = ["en", "zh-hans", "zh-hant", "ja"]
SOURCE_LOCALE = {"en": "en-US", "zh-hans": "zh-Hans", "zh-hant": "zh-Hant", "ja": "ja"}
SCREENSHOTS = {
    "iphone": ["today", "insights", "sleep", "awards", "perfect-day"],
    "duo": ["today", "insights"],
    "watch": ["today", "perfect-day"],
}
OG_COPY = {
    "en": {
        "font": "/System/Library/Fonts/Supplemental/Baskerville.ttc", "index": 4,
        "title": ["Read your body", "a little better."],
        "subtitle": ["Move through the day", "a little more calmly."],
        "descriptor": "RECOVERY · SLEEP · DAILY RHYTHM",
    },
    "zh-hans": {
        "font": "/System/Library/Fonts/Supplemental/Songti.ttc", "index": 1,
        "title": ["读懂身体一点。", "把一天过得从容一点。"],
        "subtitle": [], "descriptor": "恢复 · 睡眠 · 每日节律",
    },
    "zh-hant": {
        "font": "/System/Library/Fonts/Supplemental/Songti.ttc", "index": 2,
        "title": ["讀懂身體一點。", "把一天過得從容一點。"],
        "subtitle": [], "descriptor": "恢復 · 睡眠 · 每日節律",
    },
    "ja": {
        "font": "/System/Library/Fonts/ヒラギノ明朝 ProN.ttc", "index": 2,
        "title": ["からだを、少しよく読む。", "一日を、静かに整える。"],
        "subtitle": [], "descriptor": "回復 · 睡眠 · 毎日のリズム",
    },
}


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser()
    p.add_argument("--screenshots", type=Path, default=DEFAULT_SCREENSHOTS)
    p.add_argument("--icon", type=Path, default=DEFAULT_ICON)
    return p.parse_args()


def webp(im: Image.Image, path: Path, quality: int = 84) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if im.mode not in ("RGB", "RGBA"):
        im = im.convert("RGB")
    im.save(path, "WEBP", quality=quality, method=6)


def resize_width(im: Image.Image, width: int, resample: int = Image.Resampling.LANCZOS) -> Image.Image:
    h = round(im.height * width / im.width)
    return im.resize((width, h), resample)


def rounded_mask(size: tuple[int, int], radius: int) -> Image.Image:
    mask = Image.new("L", size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, size[0] - 1, size[1] - 1), radius=radius, fill=255)
    return mask


def make_social_image(locale: str, hero_phone: Image.Image, watch_card: Image.Image) -> Image.Image:
    W, H = 1200, 630
    paper = (241, 240, 234)
    ink = (22, 35, 30)
    pine = (31, 91, 73)
    pine_deep = (20, 60, 48)
    brass = (122, 92, 40)
    brass_bright = (212, 169, 100)

    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    t = np.clip(0.15 + 0.6 * xx / W + 0.35 * yy / H, 0, 1)
    top = np.array((247, 244, 236), dtype=np.float32)
    bottom = np.array((233, 228, 215), dtype=np.float32)
    arr = top[None, None, :] * (1 - t[..., None]) + bottom[None, None, :] * t[..., None]
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    draw = ImageDraw.Draw(im)

    # Faint Day Knot geometry on the right, behind the devices.
    ring = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    rd = ImageDraw.Draw(ring)
    for cx, cy in ((1080, 165), (1140, 225), (1020, 225), (1080, 285)):
        rd.ellipse((cx - 202, cy - 202, cx + 202, cy + 202), outline=(31, 91, 73, 36), width=2)
    im.alpha_composite(ring)
    draw = ImageDraw.Draw(im)

    # Brass eyebrow rule.
    draw.rectangle((76, 76, 154, 79), fill=brass_bright)
    sans = "/System/Library/Fonts/HelveticaNeue.ttc"
    f_kicker = ImageFont.truetype(sans, 19)
    f_wordmark = ImageFont.truetype("/System/Library/Fonts/Supplemental/Baskerville.ttc", 50, index=4)
    f_sub = ImageFont.truetype(sans, 28)

    draw.text((78, 98), "QUIET INSTRUMENT", font=f_kicker, fill=brass)
    draw.text((56, 22), "modii", font=f_wordmark, fill=ink)

    copy = OG_COPY[locale]
    title_size = {"en": 74, "zh-hans": 65, "zh-hant": 65, "ja": 58}[locale]
    title_font = ImageFont.truetype(copy["font"], title_size, index=copy["index"])
    y = 205 if locale == "en" else 210
    for line in copy["title"]:
        draw.text((74, y), line, font=title_font, fill=pine)
        y += 88 if locale == "en" else 82

    if copy["subtitle"]:
        y += 14
        sub = ImageFont.truetype(sans, 26)
        for line in copy["subtitle"]:
            draw.text((78, y), line, font=sub, fill=ink)
            y += 34

    if locale == "en":
        f_bottom = ImageFont.truetype(sans, 17)
    else:
        f_bottom = ImageFont.truetype(copy["font"], 19, index=copy["index"])
    draw.text((78, 557), copy["descriptor"], font=f_bottom, fill=brass)

    # Phone crop is 970 x 1940; scale to 540 px tall.
    phone = resize_width(hero_phone, 310).copy()
    phone.putalpha(rounded_mask(phone.size, 26))
    px, py = 782, 42
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    sd.rounded_rectangle((px + 8, py + 20, px + phone.width + 8, py + phone.height + 20), radius=38, fill=(22, 35, 30, 52))
    shadow = shadow.filter(ImageFilter.GaussianBlur(22))
    im.alpha_composite(shadow)
    im.alpha_composite(phone.convert("RGBA"), (px, py))
    # Watch card, with its alpha rounded corners, overlaps the phone slightly.
    watch = watch_card.copy()
    watch.thumbnail((233, 280), Image.Resampling.LANCZOS)
    im.alpha_composite(watch, (949, 338))

    # Fine inner keyline for a finished, printed feel.
    draw = ImageDraw.Draw(im)
    draw.rounded_rectangle((22, 22, W - 23, H - 23), radius=2, outline=(122, 92, 40, 55), width=1)
    return im.convert("RGB")


def main() -> None:
    args = parse_args()
    src = args.screenshots
    if not src.is_dir():
        raise SystemExit(f"screenshots directory not found: {src}")
    if not args.icon.is_file():
        raise SystemExit(f"app icon not found: {args.icon}")
    for d in (IMG, ICONS):
        d.mkdir(parents=True, exist_ok=True)
    (IMG / "og").mkdir(parents=True, exist_ok=True)

    # Full app-store screens (for the gallery and page heroes) and clean crops.
    hero_phone = {}
    watch_cards = {}
    for locale in LOCALES:
        sl = SOURCE_LOCALE[locale]
        out = IMG / "screens" / locale
        out.mkdir(parents=True, exist_ok=True)
        for kind, names in SCREENSHOTS.items():
            for name in names:
                if kind == "watch":
                    source_name = {"today": "01-today.png", "perfect-day": "02-perfect-day.png"}[name]
                else:
                    source_name = {
                        "today": "01-today.png",
                        "insights": "02-insights.png",
                        "sleep": "03-sleep.png",
                        "awards": "04-awards.png",
                        "perfect-day": "05-perfect-day.png",
                    }[name]
                source_path = src / kind / sl / source_name
                im = Image.open(source_path).convert("RGB")
                if kind == "iphone":
                    target = resize_width(im, 720)
                elif kind == "duo":
                    target = resize_width(im, 900)
                else:
                    target = im
                webp(target, out / f"{kind}-{name}.webp", quality=86 if kind != "watch" else 90)

        # Clean iPhone hero crop: remove the marketing headline, keep the device.
        today = Image.open(src / "iphone" / sl / "01-today.png").convert("RGB")
        crop = today.crop((0, 590, 1206, 2622))
        hero_phone[locale] = crop
        for width in (640, 960):
            webp(resize_width(crop, width), IMG / "hero" / locale / f"iphone-today-{width}.webp", quality=84)

        # Clean Watch cards with transparent rounded corners.
        for name, file in (("today", "01-today.png"), ("perfect-day", "02-perfect-day.png")):
            watch = Image.open(src / "watch" / sl / file).convert("RGB")
            card = watch.crop((48, 112, 374, 504))
            card.putalpha(rounded_mask(card.size, 70))
            watch_cards[(locale, name)] = card
            webp(card, IMG / "hero" / locale / f"watch-{name}.webp", quality=90)
        hero_phone[locale] = crop

        # Open Graph image.
        make_social_image(locale, crop, watch_cards[(locale, "today")]).save(IMG / "og" / f"{locale}.jpg", "JPEG", quality=92, optimize=True, progressive=True)

    # App icon derivatives.
    icon = Image.open(args.icon).convert("RGB")
    for size, name in ((512, "icon-512.png"), (192, "icon-192.png"), (180, "apple-touch-icon.png"), (128, "app-icon-128.png"), (32, "favicon-32.png"), (16, "favicon-16.png")):
        icon.resize((size, size), Image.Resampling.LANCZOS).save(ICONS / name, "PNG", optimize=True)
    icon.resize((48, 48), Image.Resampling.LANCZOS).save(ICONS / "favicon.ico", format="ICO", sizes=[(16, 16), (32, 32), (48, 48)])
    (ICONS / "favicon.svg").write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
        '<rect width="64" height="64" rx="15" fill="#143C30"/>'
        '<g fill="none" stroke="#D4A964" stroke-width="3">'
        '<circle cx="24" cy="22" r="11"/><circle cx="40" cy="22" r="11"/>'
        '<circle cx="24" cy="40" r="11"/><circle cx="40" cy="40" r="11"/>'
        '</g></svg>\n', encoding="utf-8")

    print("Generated assets:")
    for folder in (IMG / "screens", IMG / "hero", IMG / "og", ICONS):
        files = [p for p in folder.rglob("*") if p.is_file()]
        print(f"  {folder.relative_to(ROOT)}: {len(files)} files, {sum(p.stat().st_size for p in files)/1024:.0f} KB")


if __name__ == "__main__":
    main()
