#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the Modii website and the root site index.

Usage:
    python3 tools/build.py
    python3 tools/check_site.py
"""
from __future__ import annotations

import html as htmllib
import importlib.util
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
CONFIG = json.loads((ROOT / "tools" / "config.json").read_text(encoding="utf-8"))
LEGAL = json.loads((ROOT / "tools" / "legal" / "legal.json").read_text(encoding="utf-8"))

ORIGIN = CONFIG["origin"].rstrip("/")
BASE_PATH = CONFIG["base_path"]
if not BASE_PATH.startswith("/"):
    BASE_PATH = "/" + BASE_PATH
if not BASE_PATH.endswith("/"):
    BASE_PATH += "/"
SITE_URL = ORIGIN + BASE_PATH
EMAIL = CONFIG["email"]
APP_STORE_URL = CONFIG["app_store_url"]
APP_STORE_ID = CONFIG["app_store_id"]
LAST_MODIFIED = CONFIG["last_modified"]
LOCALES = CONFIG["locales"]
LOCALE_BY_ID = {locale["id"]: locale for locale in LOCALES}
DEFAULT_LOCALE = CONFIG["default_locale"]
EMAIL_RE = re.compile(r"([A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,})")

CONTENT_FILES = {
    "en": "en.py",
    "zh-hans": "zh_hans.py",
    "zh-hant": "zh_hant.py",
    "ja": "ja.py",
}

PAGE_META = [
    {"key": "home", "slug": "", "kind": "home"},
    {"key": "recovery-tracker", "slug": "recovery-tracker", "kind": "landing"},
    {"key": "hrv-tracker", "slug": "hrv-tracker", "kind": "landing"},
    {"key": "apple-watch-sleep-tracker", "slug": "apple-watch-sleep-tracker", "kind": "landing"},
    {"key": "readiness-score", "slug": "readiness-score", "kind": "landing"},
    {"key": "health-trends", "slug": "health-trends", "kind": "landing"},
    {"key": "daily-health-goals", "slug": "daily-health-goals", "kind": "landing"},
    {"key": "guides", "slug": "guides", "kind": "guides_hub"},
    {"key": "what-is-hrv", "slug": "guides/what-is-hrv", "kind": "guide"},
    {"key": "recovery-vs-readiness", "slug": "guides/recovery-vs-readiness", "kind": "guide"},
    {"key": "pricing", "slug": "pricing", "kind": "pricing"},
    {"key": "support", "slug": "support", "kind": "support"},
    {"key": "privacy", "slug": "privacy", "kind": "privacy"},
    {"key": "terms", "slug": "terms", "kind": "terms"},
]
META_BY_KEY = {meta["key"]: meta for meta in PAGE_META}
LANDING_KEYS = [meta["key"] for meta in PAGE_META if meta["kind"] == "landing"]
GUIDE_KEYS = [meta["key"] for meta in PAGE_META if meta["kind"] == "guide"]
KEY_ORDER = [meta["key"] for meta in PAGE_META]


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_content() -> None:
    global UI_BY_LOCALE, PAGES_BY_LOCALE
    UI_BY_LOCALE = {}
    PAGES_BY_LOCALE = {}
    for locale in LOCALES:
        loc = locale["id"]
        module = load_module(ROOT / "tools" / "content" / CONTENT_FILES[loc], f"modii_content_{loc.replace('-', '_')}")
        UI_BY_LOCALE[loc] = module.UI
        PAGES_BY_LOCALE[loc] = module.PAGES

    base_ui = set(UI_BY_LOCALE["en"])
    base_pages = set(PAGES_BY_LOCALE["en"])
    for locale in LOCALES:
        loc = locale["id"]
        missing_ui = base_ui - set(UI_BY_LOCALE[loc])
        extra_ui = set(UI_BY_LOCALE[loc]) - base_ui
        missing_pages = base_pages - set(PAGES_BY_LOCALE[loc])
        extra_pages = set(PAGES_BY_LOCALE[loc]) - base_pages
        if missing_ui or extra_ui or missing_pages or extra_pages:
            raise SystemExit(
                f"content mismatch for {loc}: ui missing={sorted(missing_ui)} extra={sorted(extra_ui)}, "
                f"pages missing={sorted(missing_pages)} extra={sorted(extra_pages)}"
            )
        if set(PAGES_BY_LOCALE[loc]) != set(KEY_ORDER):
            raise SystemExit(f"unexpected page keys for {loc}: {sorted(PAGES_BY_LOCALE[loc])}")


def esc(value: str) -> str:
    return htmllib.escape(str(value), quote=True)


def email_link(text: str) -> str:
    return EMAIL_RE.sub(lambda m: f'<a href="mailto:{m.group(1)}">{m.group(1)}</a>', text)


def inline(text: str, line_breaks: bool = False) -> str:
    value = esc(text)
    value = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", value)
    value = email_link(value)
    if line_breaks:
        value = value.replace("\n", "<br>")
    return value


def plain(text: str) -> str:
    return str(text).replace("*", "").replace("\n", " ")


def json_ld(data: dict) -> str:
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    payload = payload.replace("</", "<\\/")
    return f'<script type="application/ld+json">{payload}</script>'


def locale_path(locale_id: str, slug: str) -> str:
    prefix = LOCALE_BY_ID[locale_id]["prefix"]
    tail = f"{slug}/" if slug else ""
    return f"{BASE_PATH}{prefix}{tail}"


def absolute(locale_id: str, slug: str) -> str:
    return ORIGIN + locale_path(locale_id, slug)


def asset(path: str) -> str:
    return f"{BASE_PATH}{path.lstrip('/')}"


def image_abs(relative_path: str) -> str:
    return ORIGIN + asset(relative_path)


def locale_lang(locale_id: str) -> str:
    return LOCALE_BY_ID[locale_id]["html_lang"]


def alternate_links(slug: str) -> str:
    lines = []
    for locale in LOCALES:
        lines.append(
            f'<link rel="alternate" hreflang="{esc(locale["hreflang"])}" href="{esc(absolute(locale["id"], slug))}">'
        )
    lines.append(
        f'<link rel="alternate" hreflang="x-default" href="{esc(absolute(DEFAULT_LOCALE, slug))}">'
    )
    return "\n".join(lines)


def head(locale_id: str, meta: dict, page: dict, kind: str) -> str:
    ui = UI_BY_LOCALE[locale_id]
    slug = meta["slug"]
    canonical = absolute(locale_id, slug)
    og_type = "article" if kind == "guide" else "website"
    og_image = image_abs(f"assets/img/og/{locale_id}.jpg")
    title = esc(page["title"])
    description = esc(page["description"])
    lines = [
        "<!doctype html>",
        f'<html lang="{esc(locale_lang(locale_id))}">',
        "<head>",
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        f"<title>{title}</title>",
        f'<meta name="description" content="{description}">',
        '<meta name="robots" content="index,follow,max-image-preview:large">',
        f'<meta name="author" content="Modii">',
        f'<meta name="theme-color" content="#143C30">',
        f'<link rel="canonical" href="{esc(canonical)}">',
        alternate_links(slug),
        f'<meta name="apple-itunes-app" content="app-id={esc(APP_STORE_ID)}">',
        '<link rel="icon" href="/modii/assets/icons/favicon.ico" sizes="any">',
        '<link rel="icon" href="/modii/assets/icons/favicon.svg" type="image/svg+xml">',
        '<link rel="icon" href="/modii/assets/icons/favicon-32.png" sizes="32x32" type="image/png">',
        '<link rel="icon" href="/modii/assets/icons/favicon-16.png" sizes="16x16" type="image/png">',
        '<link rel="apple-touch-icon" href="/modii/assets/icons/apple-touch-icon.png">',
        f'<link rel="manifest" href="{esc(asset("site.webmanifest"))}">',
        f'<link rel="stylesheet" href="{esc(asset("assets/css/site.css"))}">',
        f'<meta property="og:type" content="{og_type}">',
        f'<meta property="og:site_name" content="Modii">',
        f'<meta property="og:title" content="{title}">',
        f'<meta property="og:description" content="{description}">',
        f'<meta property="og:url" content="{esc(canonical)}">',
        f'<meta property="og:image" content="{esc(og_image)}">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        '<meta property="og:image:type" content="image/jpeg">',
        f'<meta property="og:locale" content="{esc(LOCALE_BY_ID[locale_id]["og_locale"])}">',
    ]
    for other in LOCALES:
        if other["id"] != locale_id:
            lines.append(f'<meta property="og:locale:alternate" content="{esc(other["og_locale"])}">')
    if kind == "guide":
        lines += [
            f'<meta property="article:published_time" content="{esc(page["published"])}">',
            f'<meta property="article:modified_time" content="{esc(page["updated"])}">',
        ]
    lines += [
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{title}">',
        f'<meta name="twitter:description" content="{description}">',
        f'<meta name="twitter:image" content="{esc(og_image)}">',
    ]
    lines.append(schema(locale_id, meta, page, kind))
    lines += ["</head>", f'<body class="page page--{kind}">']
    return "\n".join(lines)


def breadcrumb_items(locale_id: str, meta: dict, page: dict, kind: str) -> list[tuple[str, str]]:
    ui = UI_BY_LOCALE[locale_id]
    key = meta["key"]
    slug = meta["slug"]
    items: list[tuple[str, str]] = [(ui["home"], absolute(locale_id, ""))]
    if kind == "home":
        return []
    if kind == "guide":
        items.append((ui["nav_guides"], absolute(locale_id, META_BY_KEY["guides"]["slug"])))
        items.append((page.get("nav_label", plain(page["h1"])), absolute(locale_id, slug)))
    elif kind == "guides_hub":
        items.append((ui["nav_guides"], absolute(locale_id, slug)))
    elif kind == "landing":
        items.append((page.get("nav_label", plain(page["h1"])), absolute(locale_id, slug)))
    elif kind == "pricing":
        items.append((ui["nav_pricing"], absolute(locale_id, slug)))
    elif kind == "support":
        items.append((ui["nav_support"], absolute(locale_id, slug)))
    elif kind == "privacy":
        items.append((ui["privacy_label"], absolute(locale_id, slug)))
    elif kind == "terms":
        items.append((ui["terms_label"], absolute(locale_id, slug)))
    return items


def schema(locale_id: str, meta: dict, page: dict, kind: str) -> str:
    ui = UI_BY_LOCALE[locale_id]
    slug = meta["slug"]
    canonical = absolute(locale_id, slug)
    page_id = canonical + "#webpage"
    site_id = SITE_URL + "#website"
    org_id = SITE_URL + "#organization"
    app_id = SITE_URL + "#app"
    og_image = image_abs(f"assets/img/og/{locale_id}.jpg")
    icon = image_abs("assets/icons/icon-512.png")
    article = kind == "guide"
    date_modified = page.get("updated", LAST_MODIFIED) if article else LAST_MODIFIED
    graph = [
        {
            "@type": "Organization",
            "@id": org_id,
            "name": "Modii",
            "url": SITE_URL,
            "logo": {"@type": "ImageObject", "url": icon, "width": 512, "height": 512},
        },
        {
            "@type": "WebSite",
            "@id": site_id,
            "url": SITE_URL,
            "name": "Modii",
            "inLanguage": locale_lang(locale_id),
            "publisher": {"@id": org_id},
        },
        {
            "@type": "SoftwareApplication",
            "@id": app_id,
            "name": "Modii",
            "url": SITE_URL,
            "downloadUrl": APP_STORE_URL,
            "applicationCategory": "HealthApplication",
            "operatingSystem": "iOS, watchOS",
            "inLanguage": locale_lang(locale_id),
            "description": ui["app_description"],
            "image": {"@type": "ImageObject", "url": og_image, "width": 1200, "height": 630},
            "publisher": {"@id": org_id},
        },
    ]
    webpage = {
        "@type": "WebPage",
        "@id": page_id,
        "url": canonical,
        "name": plain(page["h1"]),
        "description": page["description"],
        "inLanguage": locale_lang(locale_id),
        "isPartOf": {"@id": site_id},
        "about": {"@id": app_id},
        "primaryImageOfPage": {"@type": "ImageObject", "url": og_image, "width": 1200, "height": 630},
        "dateModified": date_modified,
    }
    crumbs = breadcrumb_items(locale_id, meta, page, kind)
    if crumbs:
        webpage["breadcrumb"] = {"@id": canonical + "#breadcrumb"}
    if article:
        webpage["mainEntity"] = {"@id": canonical + "#article"}
    graph.append(webpage)
    if article:
        graph.append(
            {
                "@type": "Article",
                "@id": canonical + "#article",
                "headline": plain(page["h1"]),
                "description": page["description"],
                "inLanguage": locale_lang(locale_id),
                "datePublished": page["published"],
                "dateModified": page["updated"],
                "author": {"@id": org_id},
                "publisher": {"@id": org_id},
                "image": {"@type": "ImageObject", "url": og_image, "width": 1200, "height": 630},
                "mainEntityOfPage": {"@id": page_id},
                "isPartOf": {"@id": site_id},
                "articleSection": ui["guides_label"],
            }
        )
    if crumbs:
        graph.append(
            {
                "@type": "BreadcrumbList",
                "@id": canonical + "#breadcrumb",
                "itemListElement": [
                    {"@type": "ListItem", "position": index + 1, "name": name, "item": url}
                    for index, (name, url) in enumerate(crumbs)
                ],
            }
        )
    if page.get("faq"):
        graph.append(
            {
                "@type": "FAQPage",
                "@id": canonical + "#faq",
                "inLanguage": locale_lang(locale_id),
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": item["q"],
                        "acceptedAnswer": {"@type": "Answer", "text": item["a"]},
                    }
                    for item in page["faq"]
                ],
            }
        )
    return json_ld({"@context": "https://schema.org", "@graph": graph})


# SVG ----------------------------------------------------------------------

APPLE_PATH = (
    "M16.365 1.43c0 1.14-.42 2.2-1.26 3.03-.85.84-1.88 1.32-3.03 1.24-.14-1.09.39-2.23 "
    "1.18-3.05.85-.9 2.1-1.52 3.11-1.57.06.11.04.24 0 .35zm3.79 15.67c-.55 1.25-.82 1.8-1.52 "
    "2.9-.99 1.54-2.38 3.45-4.11 3.46-1.54.02-1.94-.99-4.03-.98-2.09.01-2.53 1-4.07.98-1.73-.02-"
    "3.05-1.74-4.04-3.27-2.78-4.31-3.07-9.37-1.36-12.06 1.22-1.91 3.14-3.03 4.94-3.03 1.83 0 2.98 1 "
    "4.49 1 1.47 0 2.36-1 4.48-1 1.61 0 3.31.88 4.52 2.39-3.97 2.18-3.33 7.84.68 9.61z"
)


def knot_svg(class_name: str = "icon knot", label: str = "") -> str:
    title = f"<title>{esc(label)}</title>" if label else ""
    return (
        f'<svg class="{class_name}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        f'stroke-width="1.55" aria-hidden="true" focusable="false">{title}'
        '<circle cx="9.2" cy="8.8" r="5.7"/><circle cx="14.8" cy="8.8" r="5.7"/>'
        '<circle cx="9.2" cy="14.8" r="5.7"/><circle cx="14.8" cy="14.8" r="5.7"/></svg>'
    )


def icon_svg(name: str, class_name: str = "icon") -> str:
    if name == "knot":
        return knot_svg(f"{class_name} knot")
    paths = {
        "recovery": '<path d="M4 15a8 8 0 0 1 16 0"/><path d="M2.5 19h19"/><circle cx="12" cy="15.2" r="2.1"/>',
        "pulse": '<path d="M2 12h5l2-6 4 12 2-6h7"/>',
        "moon": '<path d="M20.4 14.6A8.6 8.6 0 0 1 9.4 3.6a7 7 0 1 0 11 11Z"/>',
        "compass": '<circle cx="12" cy="12" r="9"/><path d="m15.2 8.8-2 4.4-4.4 2 2-4.4 4.4-2Z"/>',
        "trend": '<path d="m3 17 6-6 4 4 7-8"/><path d="M15 7h5v5"/>',
        "arrow": '<path d="M4 12h16"/><path d="m14 6 6 6-6 6"/>',
        "check": '<path d="m20 6-11 11-5-5"/>',
        "apple": f'<path d="{APPLE_PATH}" fill="currentColor" stroke="none"/>',
    }
    body = paths.get(name)
    if body is None:
        body = paths["recovery"]
    return (
        f'<svg class="{class_name}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        f'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" '
        f'focusable="false">{body}</svg>'
    )


def store_button(ui: dict, class_name: str = "store-button") -> str:
    return (
        f'<a class="{class_name}" href="{esc(APP_STORE_URL)}" target="_blank" rel="noopener noreferrer">'
        f'<span class="store-button-mark">{icon_svg("apple", "icon icon--apple")}</span>'
        f'<span class="store-button-text"><span class="store-button-kicker">{esc(ui["store_kicker"])}</span>'
        f'<span class="store-button-label">{esc(ui["store_label"])}</span></span></a>'
    )


def email_button(ui: dict, label: str, subject: str) -> str:
    href = f"mailto:{EMAIL}?subject={quote(subject)}"
    return f'<a class="button button--light" href="{esc(href)}">{esc(label)}</a>'


def brand(ui: dict, class_name: str = "brand", header: bool = False) -> str:
    return (
        f'<a class="{class_name}" href="{esc(locale_path(CURRENT_LOCALE, ""))}" '
        f'aria-label="{esc(ui["brand_home"])}">{knot_svg("brand-mark")}<span class="brand-word">modii</span></a>'
    )


# NOTE: CURRENT_LOCALE is set by render_page / render_root before brand() is used.
CURRENT_LOCALE = DEFAULT_LOCALE


def breadcrumb(locale_id: str, meta: dict, page: dict, kind: str) -> str:
    items = breadcrumb_items(locale_id, meta, page, kind)
    if not items:
        return ""
    ui = UI_BY_LOCALE[locale_id]
    lis = []
    for index, (label, url) in enumerate(items):
        if index == len(items) - 1:
            lis.append(f'<li aria-current="page">{esc(label)}</li>')
        else:
            lis.append(f'<li><a href="{esc(locale_path(locale_id, ""))}">{esc(label)}</a></li>' if index == 0 else f'<li><a href="{esc(url)}">{esc(label)}</a></li>')
    return (
        f'<nav class="breadcrumb" aria-label="{esc(ui["breadcrumb"])}"><ol>'
        + "".join(lis)
        + "</ol></nav>"
    )


def language_links(locale_id: str, slug: str, class_name: str = "language-links") -> str:
    items = []
    for locale in LOCALES:
        current = locale["id"] == locale_id
        current_attr = ' aria-current="true"' if current else ""
        items.append(
            f'<li><a href="{esc(locale_path(locale["id"], slug))}" lang="{esc(locale["html_lang"])}" '
            f'hreflang="{esc(locale["hreflang"])}"{current_attr}>'
            f'{esc(locale["label"])}</a></li>'
        )
    return f'<ul class="{class_name}">' + "".join(items) + "</ul>"


def header(locale_id: str, meta: dict, page: dict, kind: str) -> str:
    ui = UI_BY_LOCALE[locale_id]
    slug = meta["slug"]
    current_key = meta["key"]
    nav_links = [
        (ui["nav_features"], locale_path(locale_id, "") + "#features", False),
        (ui["nav_guides"], locale_path(locale_id, META_BY_KEY["guides"]["slug"]), kind in ("guide", "guides_hub")),
        (ui["nav_pricing"], locale_path(locale_id, META_BY_KEY["pricing"]["slug"]), kind == "pricing"),
        (ui["nav_support"], locale_path(locale_id, META_BY_KEY["support"]["slug"]), kind == "support"),
    ]
    nav_parts = []
    for label, href, active in nav_links:
        active_attr = ' aria-current="page"' if active else ""
        nav_parts.append(f'<li><a href="{esc(href)}"{active_attr}>{esc(label)}</a></li>')
    nav_html = "".join(nav_parts)
    mobile_landings = "".join(
        f'<li><a href="{esc(locale_path(locale_id, META_BY_KEY[key]["slug"]))}">'
        f'{esc(PAGES_BY_LOCALE[locale_id][key].get("nav_label", PAGES_BY_LOCALE[locale_id][key]["h1"]))}</a></li>'
        for key in LANDING_KEYS
    )
    mobile_sections = "".join(
        f'<li><a href="{esc(href)}">{esc(label)}</a></li>' for label, href, _active in nav_links[1:]
    )
    return (
        '<header class="site-header">'
        '<div class="container header-inner">'
        + brand(ui, header=True)
        + f'<nav class="primary-nav" aria-label="{esc(ui["primary_nav"])}"><ul>{nav_html}</ul></nav>'
        '<div class="header-tools">'
        '<details class="language-menu">'
        f'<summary aria-label="{esc(ui["language"])}"><span>{esc(LOCALE_BY_ID[locale_id]["short_label"])}</span>'
        f'{icon_svg("arrow", "icon icon--chevron")}</summary>'
        f'<div class="language-panel">{language_links(locale_id, slug)}</div>'
        '</details>'
        + store_button(ui, "store-button store-button--header")
        + '<details class="mobile-menu">'
        f'<summary class="mobile-toggle"><span class="sr-only">{esc(ui["menu"])}</span>'
        '<span class="mobile-toggle-bars"><span></span><span></span><span></span></span></summary>'
        '<div class="mobile-panel">'
        f'<p class="eyebrow">{esc(ui["nav_features"])}</p><ul class="mobile-link-grid">{mobile_landings}</ul>'
        '<hr>'
        f'<ul class="mobile-link-list">{mobile_sections}</ul>'
        '<hr>'
        '<div class="mobile-language">'
        f'<p class="eyebrow">{esc(ui["language"])}</p>{language_links(locale_id, slug)}'
        '</div>'
        + store_button(ui)
        + '</div></details>'
        '</div>'
        '</div>'
        '</header>'
    )


def footer(locale_id: str, meta: dict, page: dict, kind: str) -> str:
    ui = UI_BY_LOCALE[locale_id]
    pages = PAGES_BY_LOCALE[locale_id]
    explore = "".join(
        f'<li><a href="{esc(locale_path(locale_id, META_BY_KEY[key]["slug"]))}">'
        f'{esc(pages[key].get("nav_label", pages[key]["h1"]))}</a></li>'
        for key in LANDING_KEYS
    )
    modii_links = [
        (ui["nav_guides"], locale_path(locale_id, META_BY_KEY["guides"]["slug"])),
        (ui["nav_pricing"], locale_path(locale_id, META_BY_KEY["pricing"]["slug"])),
        (ui["nav_support"], locale_path(locale_id, META_BY_KEY["support"]["slug"])),
        ("App Store", APP_STORE_URL),
    ]
    modii_parts = []
    for label, href in modii_links:
        target_attr = ' target="_blank" rel="noopener noreferrer"' if href.startswith("http") else ""
        modii_parts.append(f'<li><a href="{esc(href)}"{target_attr}>{esc(label)}</a></li>')
    modii_html = "".join(modii_parts)
    legal_links = [
        (ui["privacy_label"], locale_path(locale_id, META_BY_KEY["privacy"]["slug"])),
        (ui["terms_label"], locale_path(locale_id, META_BY_KEY["terms"]["slug"])),
    ]
    legal_html = "".join(f'<li><a href="{esc(href)}">{esc(label)}</a></li>' for label, href in legal_links)
    return (
        '<footer class="site-footer">'
        '<div class="container footer-grid">'
        '<div class="footer-brand">'
        + brand(ui)
        + f'<p class="footer-tagline">{esc(ui["footer_tagline"])}</p>'
        f'<p class="footer-contact"><a href="mailto:{esc(EMAIL)}">{esc(EMAIL)}</a></p>'
        '</div>'
        '<div class="footer-col">'
        f'<h2 class="footer-heading">{esc(ui["footer_explore"])}</h2><ul>{explore}</ul>'
        '</div>'
        '<div class="footer-col">'
        f'<h2 class="footer-heading">{esc(ui["footer_modii"])}</h2><ul>{modii_html}</ul>'
        '</div>'
        '<div class="footer-col">'
        f'<h2 class="footer-heading">{esc(ui["footer_legal"])}</h2><ul>{legal_html}</ul>'
        '</div>'
        '</div>'
        '<div class="container footer-bottom">'
        f'<p>{esc(ui["rights"])}</p><p>{esc(ui["footer_wellness"])}</p>'
        '</div>'
        '</footer>'
    )


# Shared page components ----------------------------------------------------

SCREEN_DIMENSIONS = {
    "iphone": (720, 1565),
    "duo": (900, 1279),
    "watch": (422, 514),
}


def screen_img(locale_id: str, key: str, alt: str, card: bool = False, eager: bool = False, css_class: str = "") -> str:
    kind = key.split("-", 1)[0]
    if card and kind == "watch":
        rel = f"assets/img/hero/{locale_id}/{key}.webp"
        width, height = 326, 392
    else:
        rel = f"assets/img/screens/{locale_id}/{key}.webp"
        width, height = SCREEN_DIMENSIONS[kind]
    loading = "eager" if eager else "lazy"
    priority = ' fetchpriority="high"' if eager else ""
    cls = f' class="{esc(css_class)}"' if css_class else ""
    return (
        f'<img{cls} src="{esc(asset(rel))}" width="{width}" height="{height}" alt="{esc(alt)}" '
        f'loading="{loading}" decoding="async"{priority}>'
    )


def hero_phone_picture(locale_id: str, alt: str) -> str:
    base = asset(f"assets/img/hero/{locale_id}/iphone-today")
    return (
        '<picture>'
        f'<source type="image/webp" srcset="{esc(base)}-640.webp 640w, {esc(base)}-960.webp 960w" '
        'sizes="(max-width: 760px) 68vw, 400px">'
        f'<img src="{esc(base)}-640.webp" width="640" height="1078" alt="{esc(alt)}" '
        'loading="eager" fetchpriority="high" decoding="async">'
        '</picture>'
    )


def faq_section(locale_id: str, page: dict) -> str:
    ui = UI_BY_LOCALE[locale_id]
    items = []
    for index, item in enumerate(page.get("faq", [])):
        opened = " open" if index == 0 else ""
        items.append(
            f'<details class="faq-item"{opened}>'
            f'<summary><span>{inline(item["q"])}</span><span class="faq-icon" aria-hidden="true"></span></summary>'
            f'<div class="faq-answer"><p>{inline(item["a"])}</p></div>'
            '</details>'
        )
    if not items:
        return ""
    return (
        '<section class="faq-section" id="faq" aria-labelledby="faq-heading">'
        '<div class="container narrow">'
        '<div class="section-heading section-heading--center">'
        f'<h2 id="faq-heading">{esc(ui["faq_title"])}</h2>'
        '</div>'
        '<div class="faq-list">' + "".join(items) + '</div>'
        '</div></section>'
    )


def related_section(locale_id: str, page: dict, heading: str | None = None) -> str:
    ui = UI_BY_LOCALE[locale_id]
    related = page.get("related", [])
    if not related:
        return ""
    pages = PAGES_BY_LOCALE[locale_id]
    cards = []
    for index, key in enumerate(related, 1):
        target = pages[key]
        meta = META_BY_KEY[key]
        cards.append(
            f'<article class="related-card">'
            f'<p class="related-number">{index:02d}</p>'
            f'<p class="eyebrow">{inline(target.get("eyebrow", ""))}</p>'
            f'<h3><a href="{esc(locale_path(locale_id, meta["slug"]))}">'
            f'{inline(target.get("card_title", plain(target["h1"])))}</a></h3>'
            f'<p>{inline(target.get("card_text", target["description"]))}</p>'
            f'<a class="text-link" href="{esc(locale_path(locale_id, meta["slug"]))}">'
            f'{esc(ui["learn_more"])}{icon_svg("arrow", "icon icon--arrow")}</a>'
            '</article>'
        )
    return (
        '<section class="related-section" aria-labelledby="related-heading">'
        '<div class="container">'
        '<div class="section-heading">'
        f'<h2 id="related-heading">{esc(heading or ui["related_title"])}</h2>'
        '</div>'
        '<div class="related-grid">' + "".join(cards) + '</div>'
        '</div></section>'
    )


def wellness_note(locale_id: str) -> str:
    ui = UI_BY_LOCALE[locale_id]
    return (
        '<aside class="wellness-note" aria-label="' + esc(ui["wellness_title"]) + '">'
        '<div class="container narrow"><div class="wellness-note-inner">'
        f'<span class="wellness-mark">{icon_svg("recovery")}</span>'
        f'<div><p class="wellness-title">{esc(ui["wellness_title"])}</p>'
        f'<p>{esc(ui["wellness_text"])}</p></div>'
        '</div></div></aside>'
    )


def final_cta(locale_id: str, page: dict, kind: str) -> str:
    ui = UI_BY_LOCALE[locale_id]
    final = page.get("final") or {
        "eyebrow": ui["final_eyebrow"],
        "title": ui["final_title"],
        "text": ui["final_text"],
    }
    secondary = ""
    if kind != "pricing":
        secondary = (
            f'<a class="text-link text-link--light" href="{esc(locale_path(locale_id, META_BY_KEY["pricing"]["slug"]))}">'
            f'{esc(ui["explore_pro"])}{icon_svg("arrow", "icon icon--arrow")}</a>'
        )
    return (
        '<section class="final-cta" aria-labelledby="final-heading">'
        '<div class="final-rain" aria-hidden="true">' + knot_svg("final-rain-mark") + '</div>'
        '<div class="container final-inner">'
        '<div class="final-copy">'
        f'<p class="eyebrow eyebrow--light">{esc(final.get("eyebrow", ui["final_eyebrow"]))}</p>'
        f'<h2 id="final-heading">{inline(final["title"])}</h2>'
        f'<p>{inline(final["text"])}</p>'
        '<div class="final-actions">' + store_button(ui) + secondary + '</div>'
        '</div>'
        '</div></section>'
    )


def quick_band(locale_id: str, points: list[str]) -> str:
    ui = UI_BY_LOCALE[locale_id]
    items = "".join(
        f'<li>{icon_svg("check", "icon icon--check")}<span>{inline(point)}</span></li>' for point in points
    )
    return (
        '<section class="quick-band" aria-label="' + esc(ui["quick_answer"]) + '">'
        '<div class="container narrow"><div class="quick-card">'
        f'<p class="eyebrow">{esc(ui["quick_answer"])}</p><ul class="quick-list">{items}</ul>'
        '</div></div></section>'
    )


def section_header(eyebrow: str, title: str) -> str:
    eyebrow_html = f'<p class="eyebrow">{inline(eyebrow)}</p>' if eyebrow else ""
    return f'<div class="section-heading">{eyebrow_html}<h2>{inline(title)}</h2></div>'


def hero_art(locale_id: str, key: str, alt: str) -> str:
    kind = key.split("-", 1)[0]
    cls = "page-shot" + (" page-shot--watch" if kind == "watch" else "")
    return (
        '<div class="page-art">'
        '<div class="page-art-orbit" aria-hidden="true">' + knot_svg("orbit-mark") + '</div>'
        f'<figure class="{cls}">' + screen_img(locale_id, key, alt, card=(kind == "watch"), eager=True) + '</figure>'
        '<span class="art-shadow" aria-hidden="true"></span>'
        '</div>'
    )


def render_home(locale_id: str, page: dict) -> str:
    ui = UI_BY_LOCALE[locale_id]
    points = "".join(
        f'<li>{icon_svg("check", "icon icon--check")}<span>{esc(point)}</span></li>'
        for point in page["hero_points"]
    )
    strip = "".join(f'<li>{esc(item)}</li>' for item in page["strip"])
    features = "".join(
        f'<article class="feature-card">'
        f'<div class="feature-icon">{icon_svg(feature["icon"])}</div>'
        f'<p class="eyebrow">{esc(feature["kicker"])}</p>'
        f'<h3>{esc(feature["title"])}</h3>'
        f'<p>{esc(feature["text"])}</p>'
        f'<a class="text-link" href="{esc(locale_path(locale_id, META_BY_KEY[feature["link"]]["slug"]))}">'
        f'{esc(feature["link_label"])}{icon_svg("arrow", "icon icon--arrow")}</a>'
        '</article>'
        for feature in page["features"]
    )
    gallery_items = "".join(
        f'<figure class="gallery-card gallery-card--{esc(item["device"])}" role="listitem">'
        f'<div class="gallery-media">{screen_img(locale_id, item["screen"], item["alt"], css_class="gallery-img")}</div>'
        f'<figcaption><span>{esc(item["kicker"])}</span><strong>{esc(item["title"])}</strong></figcaption>'
        '</figure>'
        for item in page["gallery"]["items"]
    )
    values = "".join(
        f'<article class="value-item"><span class="value-number">{index:02d}</span>'
        f'<h3>{esc(item["title"])}</h3><p>{esc(item["text"])}</p></article>'
        for index, item in enumerate(page["values"]["items"], 1)
    )
    trust_points = "".join(
        f'<article class="trust-point"><h3>{esc(item["title"])}</h3><p>{esc(item["text"])}</p></article>'
        for item in page["trust"]["points"]
    )
    pro_bullets = "".join(
        f'<li>{icon_svg("check", "icon icon--check")}<span>{esc(item)}</span></li>' for item in page["pro"]["bullets"]
    )
    hero_section = (
        '<section class="hero hero--home">'
        '<div class="container hero-grid">'
        '<div class="hero-copy">'
        f'<p class="eyebrow"><span class="eyebrow-line" aria-hidden="true"></span>{esc(page["eyebrow"])}</p>'
        f'<h1>{inline(page["h1"], line_breaks=True)}</h1>'
        f'<p class="lede">{inline(page["lede"])}</p>'
        '<div class="hero-actions">' + store_button(ui) +
        f'<a class="text-link" href="#features">{esc(page["hero_secondary"])}{icon_svg("arrow", "icon icon--arrow")}</a>'
        '</div>'
        f'<ul class="hero-points">{points}</ul>'
        '</div>'
        '<div class="hero-art">'
        '<div class="hero-orbit" aria-hidden="true">' + knot_svg("orbit-mark") + '</div>'
        '<figure class="hero-phone">' + hero_phone_picture(locale_id, page["hero_alt_phone"]) + '</figure>'
        f'<figure class="hero-watch">{screen_img(locale_id, "watch-today", page["hero_alt_watch"], card=True, eager=True)}</figure>'
        '<span class="hero-shadow" aria-hidden="true"></span>'
        '</div>'
        '</div></section>'
    )
    feature_section = (
        '<section class="features-section" id="features" aria-labelledby="features-heading">'
        '<div class="container">'
        '<div class="section-heading section-heading--split">'
        f'<div><p class="eyebrow">{esc(page["features_intro"]["eyebrow"])}</p>'
        f'<h2 id="features-heading">{esc(page["features_intro"]["title"])}</h2></div>'
        f'<p class="section-note">{esc(page["features_intro"]["text"])}</p>'
        '</div>'
        f'<div class="feature-grid">{features}</div>'
        '</div></section>'
    )
    gallery_section = (
        '<section class="gallery-section" id="inside" aria-labelledby="gallery-heading">'
        '<div class="container">'
        '<div class="section-heading section-heading--split">'
        f'<div><p class="eyebrow">{esc(page["gallery"]["eyebrow"])}</p>'
        f'<h2 id="gallery-heading">{esc(page["gallery"]["title"])}</h2></div>'
        f'<p class="section-note">{esc(page["gallery"]["text"])}</p>'
        '</div>'
        '</div>'
        '<div class="gallery-viewport">'
        f'<div class="gallery-track" role="list" aria-label="{esc(page["gallery"]["title"])}">{gallery_items}</div>'
        f'<p class="gallery-hint container">{esc(ui["gallery_swipe"])}<span aria-hidden="true">→</span></p>'
        '</div>'
        '</section>'
    )
    values_section = (
        '<section class="values-section" aria-labelledby="values-heading">'
        '<div class="values-rain" aria-hidden="true">' + knot_svg("values-rain-mark") + '</div>'
        '<div class="container">'
        '<div class="values-head">'
        f'<div><p class="eyebrow eyebrow--light">{esc(page["values"]["eyebrow"])}</p>'
        f'<h2 id="values-heading">{esc(page["values"]["title"])}</h2></div>'
        f'<p>{esc(page["values"]["text"])}</p>'
        '</div>'
        f'<div class="values-grid">{values}</div>'
        '</div></section>'
    )
    pro_section = (
        '<section class="pro-section" aria-labelledby="pro-heading">'
        '<div class="container pro-grid">'
        '<div class="pro-copy">'
        f'<p class="eyebrow">{esc(page["pro"]["eyebrow"])}</p>'
        f'<h2 id="pro-heading">{esc(page["pro"]["title"])}</h2>'
        f'<p>{esc(page["pro"]["text"])}</p>'
        f'<ul class="check-list">{pro_bullets}</ul>'
        f'<a class="text-link" href="{esc(locale_path(locale_id, META_BY_KEY["pricing"]["slug"]))}">'
        f'{esc(page["pro"]["link_label"])}{icon_svg("arrow", "icon icon--arrow")}</a>'
        '</div>'
        '<div class="pro-panel" aria-label="' + esc(page["pro"]["panel"]["kicker"]) + '">'
        '<p class="eyebrow eyebrow--light">' + esc(page["pro"]["panel"]["kicker"]) + '</p>'
        '<div class="pro-number">' + esc(page["pro"]["panel"]["big"]) + '</div>'
        '<p class="pro-unit">' + esc(page["pro"]["panel"]["unit"]) + '</p>'
        '<div class="pro-rule" aria-hidden="true"></div>'
        '<p class="pro-caption">' + esc(page["pro"]["panel"]["caption"]) + '</p>'
        '</div>'
        '</div></section>'
    )
    trust_section = (
        '<section class="trust-section" aria-labelledby="trust-heading">'
        '<div class="container">'
        '<div class="trust-head">'
        f'<p class="eyebrow">{esc(page["trust"]["eyebrow"])}</p>'
        f'<h2 id="trust-heading">{esc(page["trust"]["title"])}</h2>'
        f'<p class="trust-lede">{esc(page["trust"]["text"])}</p>'
        '</div>'
        f'<div class="trust-grid">{trust_points}</div>'
        f'<a class="text-link" href="{esc(locale_path(locale_id, META_BY_KEY["privacy"]["slug"]))}">'
        f'{esc(page["trust"]["link_label"])}{icon_svg("arrow", "icon icon--arrow")}</a>'
        '</div></section>'
    )
    strip_section = f'<div class="signal-strip"><div class="container"><ul>{strip}</ul></div></div>'
    return "".join(
        [
            hero_section,
            strip_section,
            feature_section,
            gallery_section,
            values_section,
            pro_section,
            trust_section,
            faq_section(locale_id, page),
            wellness_note(locale_id),
            final_cta(locale_id, page, "home"),
        ]
    )


def simple_hero(locale_id: str, meta: dict, page: dict, kind: str, actions: str = "", meta_html: str = "") -> str:
    return (
        '<section class="hero hero--simple">'
        '<div class="container simple-hero-inner">'
        '<div class="simple-hero-copy">'
        + breadcrumb(locale_id, meta, page, kind) +
        f'<p class="eyebrow">{esc(page["eyebrow"])}</p>'
        f'<h1>{inline(page["h1"], line_breaks=True)}</h1>'
        f'<p class="lede">{inline(page["lede"])}</p>'
        + meta_html
        + (f'<div class="hero-actions">{actions}</div>' if actions else "")
        + '</div>'
        '<div class="simple-hero-art" aria-hidden="true">' + knot_svg("simple-mark") + '</div>'
        '</div></section>'
    )


def paragraphs_html(paragraphs: list[str], css_class: str = "") -> str:
    cls = f' class="{esc(css_class)}"' if css_class else ""
    return "".join(f"<p{cls}>{inline(paragraph)}</p>" for paragraph in paragraphs)


def bullets_html(bullets: list[str], css_class: str = "") -> str:
    if not bullets:
        return ""
    cls = f' class="{esc(css_class)}"' if css_class else ""
    items = "".join(f"<li>{inline(item)}</li>" for item in bullets)
    return f"<ul{cls}>{items}</ul>"


def mid_figure(locale_id: str, mid: dict) -> str:
    key = mid["screen"]
    kind = key.split("-", 1)[0]
    figure_class = "mid-figure mid-figure--watch" if kind == "watch" else "mid-figure"
    return (
        f'<figure class="{figure_class}">'
        '<div class="mid-media">' + screen_img(locale_id, key, mid["alt"], card=(kind == "watch"), css_class="mid-img") + '</div>'
        f'<figcaption>{esc(mid["caption"])}</figcaption>'
        '</figure>'
    )


def render_landing(locale_id: str, meta: dict, page: dict) -> str:
    ui = UI_BY_LOCALE[locale_id]
    hero = (
        '<section class="hero hero--page">'
        '<div class="container hero-grid">'
        '<div class="hero-copy">'
        + breadcrumb(locale_id, meta, page, "landing") +
        f'<p class="eyebrow">{esc(page["eyebrow"])}</p>'
        f'<h1>{inline(page["h1"], line_breaks=True)}</h1>'
        f'<p class="lede">{inline(page["lede"])}</p>'
        '<div class="hero-actions">' + store_button(ui) + '</div>'
        '</div>'
        + hero_art(locale_id, page["hero_screen"], page["hero_alt"])
        + '</div></section>'
    )
    parts = [hero, quick_band(locale_id, page["quick"])]
    for index, section in enumerate(page["sections"]):
        inner = (
            section_header(section.get("eyebrow", ""), section["h2"])
            + '<div class="prose">' + paragraphs_html(section["paragraphs"]) + bullets_html(section.get("bullets", [])) + '</div>'
        )
        parts.append(
            '<section class="content-section"><div class="container narrow">' + inner + '</div></section>'
        )
        if index == 0 and page.get("signals"):
            chips = "".join(f'<li>{esc(signal)}</li>' for signal in page["signals"])
            note = f'<p class="signal-note">{esc(page["signals_note"])}</p>' if page.get("signals_note") else ""
            parts.append(
                '<aside class="signal-panel" aria-label="' + esc(ui["signals_title"]) + '"><div class="container narrow">'
                f'<p class="eyebrow">{esc(ui["signals_title"])}</p><ul class="signal-list">{chips}</ul>{note}'
                '</div></aside>'
            )
        if index == 1 and page.get("mid"):
            parts.append('<div class="container narrow">' + mid_figure(locale_id, page["mid"]) + '</div>')
    parts.append(wellness_note(locale_id))
    parts.append(faq_section(locale_id, page))
    parts.append(related_section(locale_id, page))
    parts.append(final_cta(locale_id, page, "landing"))
    return "".join(parts)


def guide_card(locale_id: str, key: str) -> str:
    ui = UI_BY_LOCALE[locale_id]
    page = PAGES_BY_LOCALE[locale_id][key]
    meta = META_BY_KEY[key]
    href = locale_path(locale_id, meta["slug"])
    return (
        '<article class="guide-card">'
        '<div class="guide-media">' + screen_img(locale_id, page["hero_screen"], page["hero_alt"], css_class="guide-img") + '</div>'
        '<div class="guide-copy">'
        f'<p class="eyebrow">{esc(page["eyebrow"])}</p>'
        f'<h3><a href="{esc(href)}">{inline(page.get("card_title", plain(page["h1"])))}</a></h3>'
        f'<p>{inline(page.get("card_text", page["description"]))}</p>'
        f'<p class="guide-meta">{esc(page["reading_time"])}</p>'
        f'<a class="text-link" href="{esc(href)}">{esc(ui["read_guide"])}{icon_svg("arrow", "icon icon--arrow")}</a>'
        '</div></article>'
    )


def render_guides_hub(locale_id: str, meta: dict, page: dict) -> str:
    ui = UI_BY_LOCALE[locale_id]
    hero = simple_hero(locale_id, meta, page, "guides_hub", actions=store_button(ui))
    cards = "".join(guide_card(locale_id, key) for key in GUIDE_KEYS)
    guides_section = (
        '<section class="guides-section" aria-labelledby="guides-list-heading">'
        '<div class="container"><div class="section-heading">'
        f'<h2 id="guides-list-heading">{esc(ui["guides_label"])}</h2>'
        '</div>'
        f'<div class="guide-list">{cards}</div></div></section>'
    )
    return "".join(
        [
            hero,
            guides_section,
            related_section(locale_id, page, heading=ui["related_title"]),
            final_cta(locale_id, page, "guides_hub"),
        ]
    )


def render_guide(locale_id: str, meta: dict, page: dict) -> str:
    ui = UI_BY_LOCALE[locale_id]
    meta_html = (
        '<p class="article-meta">'
        f'<span>{esc(page["reading_time"])}</span><span aria-hidden="true">·</span>'
        f'<span>{esc(ui["updated_label"])} <time datetime="{esc(page["updated"])}">{esc(page["updated_display"])}</time></span>'
        '</p>'
    )
    hero = (
        '<section class="hero hero--page hero--article">'
        '<div class="container hero-grid">'
        '<div class="hero-copy">'
        + breadcrumb(locale_id, meta, page, "guide") +
        f'<p class="eyebrow">{esc(page["eyebrow"])}</p>'
        f'<h1>{inline(page["h1"], line_breaks=True)}</h1>'
        f'<p class="lede">{inline(page["lede"])}</p>'
        + meta_html
        + '<div class="hero-actions">' + store_button(ui) + '</div>'
        '</div>'
        + hero_art(locale_id, page["hero_screen"], page["hero_alt"])
        + '</div></section>'
    )
    parts = [hero, quick_band(locale_id, page["key_points"])]
    toc_items = "".join(
        f'<li><a href="#section-{index}">{inline(section["h2"])}</a></li>'
        for index, section in enumerate(page["sections"], 1)
    )
    article_sections = "".join(
        f'<section class="article-section" id="section-{index}">'
        + section_header(section.get("eyebrow", ""), section["h2"])
        + '<div class="prose">' + paragraphs_html(section["paragraphs"]) + bullets_html(section.get("bullets", [])) + '</div>'
        '</section>'
        for index, section in enumerate(page["sections"], 1)
    )
    article = (
        '<section class="article-wrap"><div class="container"><div class="article-layout">'
        '<aside class="article-aside"><nav class="toc" aria-label="' + esc(ui["in_this_guide"]) + '">'
        f'<p class="eyebrow">{esc(ui["in_this_guide"])}</p><ol>{toc_items}</ol></nav></aside>'
        f'<article class="article-body">{article_sections}</article>'
        '</div></div></section>'
    )
    parts += [article, wellness_note(locale_id), faq_section(locale_id, page), related_section(locale_id, page), final_cta(locale_id, page, "guide")]
    return "".join(parts)


def render_pricing(locale_id: str, meta: dict, page: dict) -> str:
    ui = UI_BY_LOCALE[locale_id]
    hero = simple_hero(locale_id, meta, page, "pricing", actions=store_button(ui))
    price_note = (
        '<section class="price-note-band"><div class="container narrow"><div class="price-note">'
        + icon_svg("recovery", "icon icon--note")
        + f'<p>{esc(page["price_note"])}</p></div></div></section>'
    )
    plans = []
    for index, plan in enumerate(page["plans"]):
        modifier = " plan-card--lifetime" if index == len(page["plans"]) - 1 else ""
        plans.append(
            f'<article class="plan-card{modifier}">'
            f'<p class="eyebrow">{esc(plan["period"])}</p>'
            f'<h2 class="plan-name">{esc(plan["name"])}</h2>'
            f'<p class="plan-description">{esc(plan["description"])}</p>'
            f'<p class="plan-renewal">{esc(plan["renewal"])}</p>'
            f'<a class="button button--plan" href="{esc(APP_STORE_URL)}" target="_blank" rel="noopener noreferrer">'
            f'{esc(page["plan_cta"])}{icon_svg("arrow", "icon icon--arrow")}</a>'
            '</article>'
        )
    plans_section = (
        '<section class="plans-section">'
        '<div class="container"><div class="plan-grid">' + "".join(plans) + '</div>'
        '</div></section>'
    )
    pro_list = "".join(
        f'<li>{icon_svg("check", "icon icon--check")}<span>{esc(feature)}</span></li>'
        for feature in page["pro_features"]
    )
    pro_section = (
        '<section class="pro-features-section" aria-labelledby="pro-features-heading">'
        '<div class="container pro-features-grid">'
        '<div>'
        f'<p class="eyebrow">{esc(ui["pricing_label"])}</p>'
        f'<h2 id="pro-features-heading">{esc(page["pro_title"])}</h2>'
        f'<p>{esc(page["pro_intro"])}</p>'
        '</div>'
        f'<ul class="check-list check-list--large">{pro_list}</ul>'
        '</div></section>'
    )
    terms_section = (
        '<section class="pricing-terms" aria-labelledby="pricing-terms-heading">'
        '<div class="container narrow">'
        '<div class="section-heading">'
        f'<h2 id="pricing-terms-heading">{esc(page["terms_title"])}</h2></div>'
        '<div class="prose">' + paragraphs_html(page["terms"]) + '</div>'
        '<p class="trial-note">' + icon_svg("recovery", "icon icon--note") + f'<span>{esc(page["trial_note"])}</span></p>'
        '</div></section>'
    )
    return "".join(
        [
            hero,
            price_note,
            plans_section,
            pro_section,
            terms_section,
            faq_section(locale_id, page),
            final_cta(locale_id, page, "pricing"),
        ]
    )


def render_support(locale_id: str, meta: dict, page: dict) -> str:
    ui = UI_BY_LOCALE[locale_id]
    contact = page["contact"]
    hero = simple_hero(locale_id, meta, page, "support")
    contact_section = (
        '<section class="contact-section" aria-labelledby="contact-heading">'
        '<div class="container"><div class="contact-card">'
        '<div class="contact-copy">'
        f'<p class="eyebrow eyebrow--light">{esc(contact["eyebrow"])}</p>'
        f'<h2 id="contact-heading">{esc(contact["title"])}</h2>'
        f'<p>{esc(contact["text"])}</p>'
        '<div class="contact-actions">'
        + email_button(ui, contact["email_label"], contact["subject"]) +
        f'<a class="contact-email" href="mailto:{esc(EMAIL)}">{esc(EMAIL)}</a>'
        '</div></div>'
        '<div class="contact-mark" aria-hidden="true">' + knot_svg("contact-mark-svg") + '</div>'
        '</div></div></section>'
    )
    cards = "".join(
        '<article class="support-card">'
        f'<p class="eyebrow">{esc(section.get("eyebrow", ""))}</p>'
        f'<h2>{esc(section["h2"])}</h2>'
        '<div class="prose">' + paragraphs_html(section["paragraphs"]) + bullets_html(section.get("bullets", [])) + '</div>'
        '</article>'
        for section in page["sections"]
    )
    support_section = (
        '<section class="support-section" aria-label="' + esc(ui["nav_support"]) + '">'
        '<div class="container"><div class="support-grid">' + cards + '</div></div></section>'
    )
    return "".join(
        [
            hero,
            contact_section,
            support_section,
            faq_section(locale_id, page),
            final_cta(locale_id, page, "support"),
        ]
    )


def legal_notice_paragraph(text: str) -> str:
    link = f'<a href="mailto:{esc(EMAIL)}">{esc(EMAIL)}</a>'
    return link.join(esc(part) for part in text.split("{email}"))


def render_legal(locale_id: str, meta: dict, page: dict, kind: str) -> str:
    ui = UI_BY_LOCALE[locale_id]
    document = LEGAL["locales"][locale_id][kind]
    meta_html = f'<p class="legal-updated">{esc(document["updated"])}</p>'
    hero = simple_hero(locale_id, meta, page, kind, meta_html=meta_html)
    notice = page["website_notice"]
    notice_html = "".join(
        f"<p>{legal_notice_paragraph(paragraph)}</p>" for paragraph in notice["paragraphs"]
    )
    notice_section = (
        '<section class="legal-notice-section"><div class="container narrow"><div class="legal-notice">'
        f'<p class="eyebrow">{esc(ui["footer_legal"])}</p><h2>{esc(notice["title"])}</h2>{notice_html}'
        '</div></div></section>'
    )
    blocks = []
    for block in document["blocks"]:
        if block["type"] == "heading":
            blocks.append(f'<h2>{esc(block["text"])}</h2>')
        else:
            blocks.append(f'<p>{esc(block["text"])}</p>')
    legal_section = (
        '<section class="legal-section"><div class="container"><div class="legal-content">'
        + "".join(blocks)
        + '</div></div></section>'
    )
    return "".join([hero, notice_section, legal_section])


def render_page(locale_id: str, meta: dict, page: dict) -> str:
    global CURRENT_LOCALE
    CURRENT_LOCALE = locale_id
    kind = meta["kind"]
    if kind == "home":
        main = render_home(locale_id, page)
    elif kind == "landing":
        main = render_landing(locale_id, meta, page)
    elif kind == "guides_hub":
        main = render_guides_hub(locale_id, meta, page)
    elif kind == "guide":
        main = render_guide(locale_id, meta, page)
    elif kind == "pricing":
        main = render_pricing(locale_id, meta, page)
    elif kind == "support":
        main = render_support(locale_id, meta, page)
    elif kind in ("privacy", "terms"):
        main = render_legal(locale_id, meta, page, kind)
    else:
        raise RuntimeError(f"unknown page kind: {kind}")
    ui = UI_BY_LOCALE[locale_id]
    return "\n".join(
        [
            head(locale_id, meta, page, kind),
            f'<a class="skip-link" href="#main">{esc(ui["skip"])}</a>',
            header(locale_id, meta, page, kind),
            '<main id="main" tabindex="-1">',
            main,
            "</main>",
            footer(locale_id, meta, page, kind),
            "</body>",
            "</html>",
        ]
    )


def output_path(locale_id: str, slug: str) -> Path:
    target = ROOT / "modii" / LOCALE_BY_ID[locale_id]["prefix"]
    if slug:
        target = target / slug
    return target / "index.html"


# Root hub, 404, crawler files and manifest --------------------------------

def root_hub() -> str:
    return "\n".join(
        [
            "<!doctype html>",
            '<html lang="en">',
            "<head>",
            '<meta charset="utf-8">',
            '<meta name="viewport" content="width=device-width, initial-scale=1">',
            "<title>Websites — Modii</title>",
            '<meta name="description" content="A small home for independent websites, including Modii.">',
            '<meta name="robots" content="noindex,follow">',
            '<meta name="theme-color" content="#F1F0EA">',
            '<link rel="stylesheet" href="/assets/hub.css">',
            '</head>',
            '<body class="hub-page">',
            '<main class="hub-main">',
            '<header class="hub-header"><p class="hub-kicker">Website index</p>'
            '<p class="hub-wordmark">websites</p></header>',
            '<section class="hub-hero">',
            '<p class="hub-overline">One home, a few useful places</p>',
            '<h1>Independent sites,<br><em>quietly kept.</em></h1>',
            '<p class="hub-lede">This is the index for the websites published from this repository. '
            'Each site lives in its own folder so it can grow, change and be deployed on its own terms.</p>',
            '</section>',
            '<section class="hub-list" aria-labelledby="hub-list-heading">',
            '<h2 id="hub-list-heading" class="hub-section-title">Sites</h2>',
            '<article class="hub-card">',
            '<span class="hub-number">01</span>',
            '<div class="hub-icon"><img src="/modii/assets/icons/app-icon-128.png" width="128" height="128" '
            'alt="Modii app icon" loading="lazy"></div>',
            '<div class="hub-card-copy">',
            '<p class="hub-label">Health &amp; Fitness · iPhone &amp; Apple Watch</p>',
            '<h3>Modii</h3>',
            '<p>A quiet instrument for recovery, sleep and the small things that make a day feel whole. '
            'Read the signals you already track more calmly.</p>',
            '<p class="hub-link-row"><a class="hub-button" href="/modii/">Visit Modii</a>'
            '<a class="hub-text-link" href="/modii/support/">Support</a>'
            '<a class="hub-text-link" href="/modii/privacy/">Privacy</a></p>',
            '</div>',
            '</article>',
            '<p class="hub-note">More sites can be added here without disturbing the ones already live.</p>',
            '</section>',
            '</main>',
            '<footer class="hub-footer"><p>© 2026 Websites. Modii is a product of its independent developer.</p>'
            '<p>Modii is a wellness tool, not a medical device.</p></footer>',
            '</body>',
            '</html>',
        ]
    )


def root_404() -> str:
    return "\n".join(
        [
            "<!doctype html>",
            '<html lang="en">',
            "<head>",
            '<meta charset="utf-8">',
            '<meta name="viewport" content="width=device-width, initial-scale=1">',
            "<title>Page not found — Websites</title>",
            '<meta name="robots" content="noindex">',
            '<meta name="description" content="The page you were looking for could not be found.">',
            '<meta name="theme-color" content="#F1F0EA">',
            '<link rel="stylesheet" href="/assets/hub.css">',
            '</head>',
            '<body class="hub-page hub-page--error">',
            '<main class="hub-error">',
            '<p class="hub-kicker">404</p>',
            '<h1>This page is not here.</h1>',
            '<p class="hub-lede">The address may have changed, or it may have never existed. '
            'There is still a small index, and Modii is close by.</p>',
            '<p class="hub-link-row"><a class="hub-button" href="/">The website index</a>'
            '<a class="hub-text-link" href="/modii/">Visit Modii</a></p>',
            '</main>',
            '</body>',
            '</html>',
        ]
    )


def robots_txt() -> str:
    return f"User-agent: *\nAllow: /\n\nSitemap: {ORIGIN}/sitemap.xml\n"


def sitemap_xml() -> tuple[str, str]:
    url_entries = []
    for meta in PAGE_META:
        for locale in LOCALES:
            locale_id = locale["id"]
            page = PAGES_BY_LOCALE[locale_id][meta["key"]]
            lastmod = page.get("updated", LAST_MODIFIED) if meta["kind"] == "guide" else LAST_MODIFIED
            alternates = "".join(
                f'    <xhtml:link rel="alternate" hreflang="{esc(item["hreflang"])}" '
                f'href="{esc(absolute(item["id"], meta["slug"]))}"/>\n'
                for item in LOCALES
            )
            alternates += (
                f'    <xhtml:link rel="alternate" hreflang="x-default" '
                f'href="{esc(absolute(DEFAULT_LOCALE, meta["slug"]))}"/>\n'
            )
            url_entries.append(
                "  <url>\n"
                f"    <loc>{esc(absolute(locale_id, meta['slug']))}</loc>\n"
                f"    <lastmod>{esc(lastmod)}</lastmod>\n"
                + alternates
                + "  </url>\n"
            )
    site_map = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "".join(url_entries)
        + "</urlset>\n"
    )
    index = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"  <sitemap>\n    <loc>{esc(SITE_URL)}sitemap.xml</loc>\n"
        f"    <lastmod>{esc(LAST_MODIFIED)}</lastmod>\n  </sitemap>\n"
        "</sitemapindex>\n"
    )
    return site_map, index


def headers_file() -> str:
    return "\n".join(
        [
            "/*",
            "  X-Content-Type-Options: nosniff",
            "  Referrer-Policy: strict-origin-when-cross-origin",
            "  Permissions-Policy: geolocation=(), microphone=(), camera=(), payment=(), usb=(), browsing-topics=()",
            "  X-Frame-Options: DENY",
            "  Cross-Origin-Opener-Policy: same-origin",
            "  Content-Security-Policy: default-src 'self'; img-src 'self' data:; style-src 'self'; script-src 'self' 'unsafe-inline'; font-src 'self'; connect-src 'none'; media-src 'none'; object-src 'none'; base-uri 'self'; form-action 'none'; frame-ancestors 'none'; manifest-src 'self'; upgrade-insecure-requests",
            "  Cache-Control: public, max-age=0, must-revalidate",
            "",
            "/modii/assets/*",
            "  Cache-Control: public, max-age=86400, stale-while-revalidate=86400",
            "",
            "/assets/*",
            "  Cache-Control: public, max-age=86400, stale-while-revalidate=86400",
            "",
        ]
    )


def redirects_file() -> str:
    return "\n".join(
        [
            "# Keep the public surface to the website itself.",
            "/modii /modii/ 301",
            "/tools /modii/ 301",
            "/tools/* /modii/ 301",
            "/docs /modii/ 301",
            "/docs/* /modii/ 301",
            "/README.md /modii/ 301",
            "",
        ]
    )


def manifest_file() -> str:
    ui = UI_BY_LOCALE[DEFAULT_LOCALE]
    payload = {
        "name": "Modii",
        "short_name": "Modii",
        "description": ui["app_description"],
        "lang": "en",
        "start_url": BASE_PATH,
        "scope": BASE_PATH,
        "display": "standalone",
        "background_color": "#F1F0EA",
        "theme_color": "#143C30",
        "icons": [
            {"src": asset("assets/icons/icon-192.png"), "sizes": "192x192", "type": "image/png", "purpose": "any"},
            {"src": asset("assets/icons/icon-512.png"), "sizes": "512x512", "type": "image/png", "purpose": "any"},
        ],
    }
    return json.dumps(payload, ensure_ascii=False, indent=2) + "\n"


def write(relative: str, content: str) -> None:
    path = ROOT / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.rstrip() + "\n", encoding="utf-8")


def check_human_copy() -> None:
    for locale in LOCALES:
        loc = locale["id"]
        seen = set()
        for meta in PAGE_META:
            page = PAGES_BY_LOCALE[loc][meta["key"]]
            if page["title"] in seen:
                raise SystemExit(f"duplicate title in {loc}: {page['title']}")
            seen.add(page["title"])
            if len(page["title"]) > 70:
                print(f"note: long title ({len(page['title'])}) [{loc}] {meta['key']}: {page['title']}")
            if len(page["description"]) > 180:
                print(f"note: long description ({len(page['description'])}) [{loc}] {meta['key']}")


def build() -> None:
    load_content()
    check_human_copy()

    for locale in LOCALES:
        locale_id = locale["id"]
        for meta in PAGE_META:
            page = PAGES_BY_LOCALE[locale_id][meta["key"]]
            document = render_page(locale_id, meta, page)
            path = output_path(locale_id, meta["slug"])
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(document, encoding="utf-8")

    write("index.html", root_hub())
    write("404.html", root_404())
    write("robots.txt", robots_txt())
    site_map, sitemap_index = sitemap_xml()
    write("modii/sitemap.xml", site_map)
    write("sitemap.xml", sitemap_index)
    write("_headers", headers_file())
    write("_redirects", redirects_file())
    write("modii/site.webmanifest", manifest_file())

    count = len(LOCALES) * len(PAGE_META)
    print(f"Built {count} localized pages ({len(PAGE_META)} pages × {len(LOCALES)} locales).")
    print("Built root index, 404, robots.txt, sitemaps, _headers, _redirects and site.webmanifest.")
    if "example.com" in ORIGIN:
        print("NOTE: origin is still the reserved placeholder https://example.com.")
        print("      Set tools/config.json → origin, then run python3 tools/build.py again.")


if __name__ == "__main__":
    build()
