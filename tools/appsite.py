# -*- coding: utf-8 -*-
"""Generic static site generator for one App Store app.

Each app lives in tools/apps/<id>/ and supplies:
    app.json            app-level settings, locales, pages, theme and screens
    content/<loc>.py    UI and PAGES for one locale

The generated site keeps the same shape as the Modii site: a home page, one
landing page per keyword, support and privacy. Output goes to /<id>/.

Only the Python standard library is required at build time.
"""
from __future__ import annotations

import html as htmllib
import importlib.util
import json
import re
from pathlib import Path

HEX_COLOR = re.compile(r"^#[0-9a-fA-F]{6}$")
EMAIL_RE = re.compile(r"([A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,})")
SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
PAGE_LINK_RE = re.compile(r"\[([^\]\n]+)\]\(page:([a-z0-9-]+)\)")

# Minimal inline icon set. Everything is drawn with currentColor so the
# per-app theme controls the accent without extra files.
ICON_PATHS = {
    "grid": '<rect x="3" y="3" width="7" height="7" rx="2"/><rect x="14" y="3" width="7" height="7" rx="2"/><rect x="3" y="14" width="7" height="7" rx="2"/><rect x="14" y="14" width="7" height="7" rx="2"/>',
    "wallet": '<path d="M4 7.5A2.5 2.5 0 0 1 6.5 5H18a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H6.5A2.5 2.5 0 0 1 4 16.5Z"/><path d="M4 8h13"/><circle cx="16.5" cy="13" r="1.3"/>',
    "chart": '<path d="M4 20V10"/><path d="M10 20V4"/><path d="M16 20v-7"/><path d="M22 20H2"/>',
    "calendar": '<rect x="3" y="5" width="18" height="16" rx="3"/><path d="M3 10h18M8 3v4M16 3v4"/>',
    "widget": '<rect x="3" y="4" width="8" height="7" rx="2"/><rect x="13" y="4" width="8" height="7" rx="2"/><rect x="3" y="13" width="8" height="7" rx="2"/><rect x="13" y="13" width="8" height="7" rx="2"/>',
    "bell": '<path d="M6 9a6 6 0 0 1 12 0c0 5 2 6 2 6H4s2-1 2-6Z"/><path d="M10 19a2 2 0 0 0 4 0"/>',
    "lock": '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
    "shield": '<path d="M12 3 5 6v6c0 4.4 3 7.6 7 9 4-1.4 7-4.6 7-9V6Z"/><path d="m9 12 2 2 4-4"/>',
    "cloud": '<path d="M7 18a4 4 0 0 1-.5-8A5.5 5.5 0 0 1 17 9.5 4.5 4.5 0 0 1 17 18Z"/>',
    "clock": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
    "timer": '<circle cx="12" cy="13" r="7.5"/><path d="M12 13V9M9 2h6M18.5 6.5 20 5"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "search": '<circle cx="11" cy="11" r="6.5"/><path d="m16 16 4.5 4.5"/>',
    "layers": '<path d="m12 3 9 5-9 5-9-5Z"/><path d="m3 13 9 5 9-5"/>',
    "spark": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M18 6l-2.5 2.5M8.5 15.5 6 18"/>',
    "photo": '<rect x="3" y="4" width="18" height="16" rx="3"/><circle cx="9" cy="10" r="2"/><path d="m4 18 5-5 4 4 3-3 4 4"/>',
    "music": '<path d="M9 18V6l10-2v11"/><circle cx="7" cy="18" r="2.4"/><circle cx="17" cy="15" r="2.4"/>',
    "play": '<path d="M8 5.5v13l11-6.5Z"/>',
    "phone": '<rect x="6" y="2.5" width="12" height="19" rx="3"/><path d="M10.5 5.5h3"/>',
    "flip": '<rect x="6" y="2.5" width="12" height="19" rx="3"/><path d="M9 7h6M9 17h6"/><path d="M2 12h2M20 12h2"/>',
    "check": '<path d="m4 12 5 5L20 6"/>',
    "folder": '<path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2Z"/>',
    "apple": '<path d="M15.5 3.5c.3 1.5-.5 3-1.4 4-1 1-2.4 1.7-3.8 1.5-.2-1.4.6-2.9 1.5-3.8 1-1 2.5-1.6 3.7-1.7Z"/><path d="M18 13.6c0 2.8-2 3.8-2 3.8s1.1 1.5 3 2.1c-.6 1.4-1.6 2.5-2.8 3.3-.9.6-1.9.9-2.8.6-.7-.2-1.4-.6-2.2-.6s-1.5.4-2.2.6c-.9.3-1.9 0-2.8-.6C3.6 20.8 2 17.2 3.3 13.2c.8-2.5 2.7-4.2 4.8-4.2 1 0 2 .5 2.7.5s1.7-.6 3-.6c1.2 0 2.4.5 3.3 1.4-1.7 1-2.1 3.3-2.1 3.3Z"/>',
    "chevron": '<path d="m6 9 6 6 6-6"/>',
}


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def esc(value: str) -> str:
    return htmllib.escape(str(value), quote=True)


def email_link(text: str) -> str:
    return EMAIL_RE.sub(lambda m: f'<a href="mailto:{m.group(1)}">{m.group(1)}</a>', text)


def inline(text: str, line_breaks: bool = False, app: "App | None" = None, locale_id: str = "") -> str:
    value = esc(text)
    value = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", value)
    value = email_link(value)
    if app is not None:
        def page_link(match: re.Match[str]) -> str:
            label, key = match.group(1), match.group(2)
            meta = app.page_by_key.get(key)
            if meta is None:
                return match.group(0)
            return f'<a href="{esc(app.locale_path(locale_id, meta["slug"]))}">{label}</a>'
        value = PAGE_LINK_RE.sub(page_link, value)
    if line_breaks:
        value = value.replace("\n", "<br>")
    return value


def json_ld(data: dict) -> str:
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    payload = payload.replace("</", "<\\/")
    return f'<script type="application/ld+json">{payload}</script>'


def icon_svg(name: str, class_name: str = "icon") -> str:
    body = ICON_PATHS.get(name)
    if body is None:
        body = ICON_PATHS["spark"]
    return (
        f'<svg class="{esc(class_name)}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        f'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" '
        f'focusable="false">{body}</svg>'
    )


class App:
    def __init__(self, app_dir: Path, root: Path):
        self.dir = app_dir
        self.root = root
        self.config = json.loads((app_dir / "app.json").read_text(encoding="utf-8"))
        self.id = self.config["id"]
        self.base_path = self._normalize_base(self.config["base_path"])
        self.locales = self.config["locales"]
        self.locale_by_id = {item["id"]: item for item in self.locales}
        self.default_locale = self.config.get("default_locale", self.locales[0]["id"])
        self.origin = self.config["origin"].rstrip("/")
        self.email = self.config["email"]
        self.store_url = self.config["app_store_url"]
        self.store_id = self.config["app_store_id"]
        self.site_name = self.config["site_name"]
        self.site_names = self.config.get("site_names", {})
        self.theme = self.config["theme"]
        self.screens = self.config.get("screens", {})
        self.screen_fallback = self.config.get("screen_fallback", self.default_locale)
        self.pages = self.config["pages"]
        self.page_by_key = {page["key"]: page for page in self.pages}
        self.has_vlog = any(page["kind"] in ("vlog_hub", "vlog_post") for page in self.pages)
        self.ui = {}
        self.content = {}
        self._load_content()

    @staticmethod
    def _normalize_base(value: str) -> str:
        if not value.startswith("/"):
            value = "/" + value
        if not value.endswith("/"):
            value += "/"
        return value

    def _load_content(self) -> None:
        base_pages = None
        base_ui = None
        for locale in self.locales:
            loc = locale["id"]
            filename = locale["content"]
            module = load_module(
                self.dir / "content" / filename,
                f"app_{self.id}_{loc.replace('-', '_')}",
            )
            self.ui[loc] = module.UI
            self.content[loc] = module.PAGES
            keys = set(module.PAGES)
            expected = {page["key"] for page in self.pages}
            if keys != expected:
                raise SystemExit(
                    f"{self.id} [{loc}]: page keys mismatch, missing={sorted(expected - keys)} "
                    f"extra={sorted(keys - expected)}"
                )
            if base_pages is None:
                base_pages = set(module.UI)
                base_ui = set(module.PAGES)
            elif set(module.UI) != base_pages:
                missing = sorted(base_pages - set(module.UI))
                extra = sorted(set(module.UI) - base_pages)
                raise SystemExit(f"{self.id} [{loc}]: UI keys mismatch, missing={missing} extra={extra}")

    # Paths ----------------------------------------------------------------

    def name(self, locale_id: str) -> str:
        """Localized app name; falls back to the app-level site name."""
        return self.site_names.get(locale_id, self.site_name)

    def locale_path(self, locale_id: str, slug: str) -> str:
        prefix = self.locale_by_id[locale_id]["prefix"]
        tail = f"{slug}/" if slug else ""
        return f"{self.base_path}{prefix}{tail}"

    def absolute(self, locale_id: str, slug: str) -> str:
        return self.origin + self.locale_path(locale_id, slug)

    def asset(self, path: str) -> str:
        return f"{self.base_path}{path.lstrip('/')}"

    def image_abs(self, relative_path: str) -> str:
        return self.origin + self.asset(relative_path)

    def output_path(self, locale_id: str, slug: str) -> Path:
        target = self.root / self.id / self.locale_by_id[locale_id]["prefix"]
        if slug:
            target = target / slug
        return target / "index.html"

    # Rendering helpers ----------------------------------------------------

    def head(self, locale_id: str, meta: dict, page: dict) -> str:
        ui = self.ui[locale_id]
        slug = meta["slug"]
        canonical = self.absolute(locale_id, slug)
        og_image = self.image_abs(f"assets/img/og/{locale_id}.jpg")
        alternates = []
        for locale in self.locales:
            alternates.append(
                f'<link rel="alternate" hreflang="{esc(locale["hreflang"])}" '
                f'href="{esc(self.absolute(locale["id"], slug))}">'
            )
        alternates.append(
            f'<link rel="alternate" hreflang="x-default" '
            f'href="{esc(self.absolute(self.default_locale, slug))}">'
        )
        other = "zh-hans" if locale_id == "en" else "en"
        if other not in self.locale_by_id:
            other = self.default_locale if locale_id != self.default_locale else self.locales[-1]["id"]
        og_type = "article" if meta["kind"] == "vlog_post" else "website"
        article_meta = []
        if meta["kind"] == "vlog_post":
            article_meta = [
                f'<meta property="article:published_time" content="{esc(page["published"])}">',
                f'<meta property="article:modified_time" content="{esc(page["updated"])}">',
                f'<meta property="article:section" content="{esc(self.ui[locale_id]["nav_vlog"])}">',
            ]
            for tag in page.get("keywords", "").split(",")[:5]:
                tag = tag.strip()
                if tag:
                    article_meta.append(f'<meta property="article:tag" content="{esc(tag)}">')
        vlog_css = '<link rel="stylesheet" href="/assets/vlog.css">' if self.has_vlog else ""
        return "\n".join(
            [
                "<!doctype html>",
                f'<html lang="{esc(self.locale_by_id[locale_id]["html_lang"])}">',
                "<head>",
                '<meta charset="utf-8">',
                '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">',
                f"<title>{esc(page['title'])}</title>",
                f'<meta name="description" content="{esc(page["description"])}">',
                f'<meta name="keywords" content="{esc(page.get("keywords", ""))}">',
                f'<meta name="author" content="Xiaowei Zhuang">',
                '<meta name="robots" content="index,follow,max-image-preview:large">',
                '<meta name="theme-color" content="' + esc(self.theme["bg"]) + '">',
                f'<link rel="canonical" href="{esc(canonical)}">',
                "\n".join(alternates),
                f'<meta name="apple-itunes-app" content="app-id={esc(self.store_id)}">',
                f'<meta property="og:type" content="{og_type}">',
                f'<meta property="og:site_name" content="{esc(self.name(locale_id))}">',
                f'<meta property="og:title" content="{esc(page["title"])}">',
                f'<meta property="og:description" content="{esc(page["description"])}">',
                f'<meta property="og:url" content="{esc(canonical)}">',
                f'<meta property="og:image" content="{esc(og_image)}">',
                '<meta property="og:image:width" content="1200">',
                '<meta property="og:image:height" content="630">',
                '<meta property="og:image:type" content="image/jpeg">',
                f'<meta property="og:locale" content="{esc(self.locale_by_id[locale_id]["og_locale"])}">',
                f'<meta property="og:locale:alternate" content="{esc(self.locale_by_id[other]["og_locale"])}">',
                '<meta name="twitter:card" content="summary_large_image">',
                f'<meta name="twitter:title" content="{esc(page["title"])}">',
                f'<meta name="twitter:description" content="{esc(page["description"])}">',
                f'<meta name="twitter:image" content="{esc(og_image)}">',
                f'<link rel="icon" href="{esc(self.asset("assets/icons/favicon-32.png"))}" sizes="32x32" type="image/png">',
                f'<link rel="apple-touch-icon" href="{esc(self.asset("assets/icons/apple-touch-icon.png"))}">',
                f'<link rel="manifest" href="{esc(self.asset("site.webmanifest"))}">',
                f'<link rel="stylesheet" href="/assets/app.css">',
                f'<link rel="stylesheet" href="{esc(self.asset("assets/theme.css"))}">',
                *([vlog_css] if vlog_css else []),
                *article_meta,
                self.schema(locale_id, meta, page),
                "</head>",
                f'<body class="app-page page--{esc(meta["kind"])}">',
            ]
        )

    def breadcrumb_items(self, locale_id: str, meta: dict) -> list[tuple[str, str]]:
        items = [(self.ui[locale_id]["home"], self.locale_path(locale_id, ""))]
        if meta["kind"] in ("vlog_hub", "vlog_post"):
            hub = next(page for page in self.pages if page["kind"] == "vlog_hub")
            items.append((self.ui[locale_id]["nav_vlog"], self.locale_path(locale_id, hub["slug"])))
            if meta["kind"] == "vlog_post":
                page = self.content[locale_id][meta["key"]]
                items.append((page.get("nav_label") or self.ui[locale_id]["nav_vlog"],
                              self.locale_path(locale_id, meta["slug"])))
        elif meta["slug"]:
            page = self.content[locale_id][meta["key"]]
            items.append((page.get("nav_label") or page.get("eyebrow") or self.site_name,
                          self.locale_path(locale_id, meta["slug"])))
        return items

    def schema(self, locale_id: str, meta: dict, page: dict) -> str:
        home = self.absolute(locale_id, "")
        page_url = self.absolute(locale_id, meta["slug"])
        app_id = home + "#app"
        org_id = self.origin + "/#organization"
        site_id = home + "#website"
        graph = [
            {
                "@type": "Organization",
                "@id": org_id,
                "name": "Xiaowei Zhuang",
                "url": self.origin + "/",
            },
            {
                "@type": "WebSite",
                "@id": site_id,
                "url": home,
                "name": self.name(locale_id),
                "inLanguage": self.locale_by_id[locale_id]["html_lang"],
                "publisher": {"@id": org_id},
            },
            {
                "@type": "SoftwareApplication",
                "@id": app_id,
                "name": self.name(locale_id),
                "operatingSystem": self.config["operating_system"],
                "applicationCategory": self.config["category"],
                "url": home,
                "downloadUrl": self.store_url,
                "image": self.image_abs("assets/icons/icon-512.png"),
                "author": {"@id": org_id},
            },
            {
                "@type": "WebPage",
                "@id": page_url + "#webpage",
                "url": page_url,
                "name": page["title"],
                "description": page["description"],
                "inLanguage": self.locale_by_id[locale_id]["html_lang"],
                "isPartOf": {"@id": site_id},
                "about": {"@id": app_id},
                "primaryImageOfPage": {
                    "@type": "ImageObject",
                    "url": self.image_abs(f"assets/img/og/{locale_id}.jpg"),
                    "width": 1200,
                    "height": 630,
                },
            },
        ]
        if meta["slug"]:
            graph.append(
                {
                    "@type": "BreadcrumbList",
                    "@id": page_url + "#breadcrumb",
                    "itemListElement": [
                        {
                            "@type": "ListItem",
                            "position": index,
                            "name": name,
                            "item": self.origin + url,
                        }
                        for index, (name, url) in enumerate(self.breadcrumb_items(locale_id, meta), start=1)
                    ],
                }
            )
        if meta["kind"] == "vlog_post":
            graph.append(
                {
                    "@type": "BlogPosting",
                    "@id": page_url + "#article",
                    "headline": page["title"],
                    "description": page["description"],
                    "url": page_url,
                    "mainEntityOfPage": {"@id": page_url + "#webpage"},
                    "datePublished": page["published"],
                    "dateModified": page["updated"],
                    "keywords": page.get("keywords", ""),
                    "inLanguage": self.locale_by_id[locale_id]["html_lang"],
                    "about": {"@id": app_id},
                    "author": {"@id": org_id},
                    "publisher": {"@id": org_id},
                    "image": self.image_abs(f"assets/img/og/{locale_id}.jpg"),
                }
            )
        if page.get("faq"):
            graph.append(
                {
                    "@type": "FAQPage",
                    "@id": page_url + "#faq",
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

    def brand(self, locale_id: str, header: bool = False) -> str:
        ui = self.ui[locale_id]
        suffix = "brand__mark" if header else "brand__mark brand__mark--large"
        return (
            f'<a class="brand" href="{esc(self.locale_path(locale_id, ""))}" '
            f'aria-label="{esc(ui["brand_home"])}">'
            f'<img class="{suffix}" src="{esc(self.asset("assets/icons/icon-180.png"))}" '
            f'width="40" height="40" alt="{esc(self.name(locale_id))}" decoding="async">'
            f'<span class="brand__name">{esc(self.name(locale_id))}</span></a>'
        )

    def store_button(self, locale_id: str, class_name: str = "store-button") -> str:
        ui = self.ui[locale_id]
        return (
            f'<a class="{esc(class_name)}" href="{esc(self.store_url)}" target="_blank" '
            f'rel="noopener noreferrer">'
            f'<span class="store-button__icon">{icon_svg("apple", "icon store-button__svg")}</span>'
            f'<span class="store-button__text"><small>{esc(ui["store_kicker"])}</small>'
            f'<strong>{esc(ui["store_label"])}</strong></span></a>'
        )

    def header(self, locale_id: str, meta: dict) -> str:
        ui = self.ui[locale_id]
        links = [
            f'<a href="{esc(self.locale_path(locale_id, ""))}#features">{esc(ui["features"])}</a>',
        ]
        if self.has_vlog:
            hub = next(page for page in self.pages if page["kind"] == "vlog_hub")
            current = ' aria-current="page"' if meta["kind"] in ("vlog_hub", "vlog_post") else ""
            links.append(
                f'<a href="{esc(self.locale_path(locale_id, hub["slug"]))}"{current}>'
                f'{esc(ui["nav_vlog"])}</a>'
            )
        links += [
            f'<a href="{esc(self.locale_path(locale_id, "support"))}">{esc(ui["support"])}</a>',
            f'<a href="{esc(self.locale_path(locale_id, "privacy"))}">{esc(ui["privacy"])}</a>',
        ]
        lang_items = []
        for locale in self.locales:
            active = locale["id"] == locale_id
            lang_items.append(
                f'<a href="{esc(self.locale_path(locale["id"], meta["slug"]))}" '
                f'hreflang="{esc(locale["hreflang"])}" lang="{esc(locale["html_lang"])}"'
                + (' aria-current="true"' if active else "")
                + f'>{esc(locale["label"])}</a>'
            )
        current = self.locale_by_id[locale_id]
        return (
            '<header class="site-header"><div class="shell site-header__inner">'
            + self.brand(locale_id, header=True)
            + f'<nav class="site-nav" aria-label="{esc(ui["primary_nav"])}">'
            + "".join(links)
            + "</nav>"
            + '<details class="lang-menu"><summary aria-label="'
            + esc(ui["language"])
            + f'">{esc(current["short_label"])}'
            + icon_svg("chevron", "icon lang-menu__chevron")
            + "</summary>"
            + f'<div class="lang-menu__list" role="group" aria-label="{esc(ui["language"])}">'
            + "".join(lang_items)
            + "</div></details>"
            + self.store_button(locale_id, "store-button store-button--compact")
            + "</div></header>"
        )

    def footer(self, locale_id: str) -> str:
        ui = self.ui[locale_id]
        explore = []
        if self.has_vlog:
            hub = next(page for page in self.pages if page["kind"] == "vlog_hub")
            explore.append(
                f'<a href="{esc(self.locale_path(locale_id, hub["slug"]))}">{esc(ui["nav_vlog"])}</a>'
            )
        for page in self.pages:
            if page["kind"] != "landing":
                continue
            content = self.content[locale_id][page["key"]]
            explore.append(
                f'<a href="{esc(self.locale_path(locale_id, page["slug"]))}">'
                f'{esc(content.get("card_title", content.get("nav_label", page["key"])))}</a>'
            )
        legal = [
            f'<a href="{esc(self.locale_path(locale_id, "support"))}">{esc(ui["support"])}</a>',
            f'<a href="{esc(self.locale_path(locale_id, "privacy"))}">{esc(ui["privacy"])}</a>',
            f'<a href="{esc(self.store_url)}" target="_blank" rel="noopener noreferrer">'
            f'{esc(ui["store_label"])}</a>',
        ]
        return (
            '<footer class="site-footer"><div class="shell site-footer__grid">'
            '<div class="site-footer__brand">'
            + self.brand(locale_id)
            + f'<p>{esc(ui["footer_tagline"])}</p>'
            + f'<a class="site-footer__mail" href="mailto:{esc(self.email)}">{esc(self.email)}</a>'
            + "</div>"
            f'<div class="site-footer__col"><h2>{esc(ui["footer_explore"])}</h2>'
            + "".join(explore)
            + "</div>"
            f'<div class="site-footer__col"><h2>{esc(ui["footer_legal"])}</h2>'
            + "".join(legal)
            + "</div></div>"
            f'<div class="shell site-footer__base"><p>{esc(ui["rights"])}</p>'
            f'<p><a href="{esc(self.origin + "/")}">xiaoweidev.app</a></p></div></footer>'
        )

    # Shared blocks --------------------------------------------------------

    def breadcrumb(self, locale_id: str, meta: dict) -> str:
        ui = self.ui[locale_id]
        items = self.breadcrumb_items(locale_id, meta)
        parts = []
        for index, (name, url) in enumerate(items):
            if index < len(items) - 1:
                parts.append(f'<a href="{esc(url)}">{esc(name)}</a>')
                parts.append('<span aria-hidden="true">/</span>')
            else:
                parts.append(f'<span aria-current="page">{esc(name)}</span>')
        return (
            f'<nav class="breadcrumb" aria-label="{esc(ui["breadcrumb"])}">'
            + "".join(parts)
            + "</nav>"
        )

    def screen_meta(self, name: str) -> dict:
        return self.screens.get(name, {"width": 720, "height": 1565})

    def screen_img(
        self,
        locale_id: str,
        name: str,
        alt: str,
        class_name: str = "",
        eager: bool = False,
        sizes: str = "(max-width: 720px) 88vw, 380px",
    ) -> str:
        meta = self.screen_meta(name)
        screen_locale = locale_id
        if not (self.root / self.id / "assets" / "img" / "screens" / screen_locale / f"{name}.webp").exists():
            screen_locale = self.screen_fallback
        src = self.asset(f"assets/img/screens/{screen_locale}/{name}.webp")
        loading = "eager" if eager else "lazy"
        fetch = ' fetchpriority="high"' if eager else ""
        return (
            f'<img class="{esc(class_name)}" src="{esc(src)}" alt="{esc(alt)}" '
            f'width="{meta["width"]}" height="{meta["height"]}" loading="{loading}" '
            f'decoding="async"{fetch} sizes="{esc(sizes)}">'
        )

    def faq_section(self, locale_id: str, items: list[dict], title: str = "") -> str:
        if not items:
            return ""
        ui = self.ui[locale_id]
        blocks = []
        for index, item in enumerate(items, start=1):
            open_attr = " open" if index == 1 else ""
            blocks.append(
                f'<details class="faq-item"{open_attr}><summary>{esc(item["q"])}</summary>'
                f'<div class="faq-item__body"><p>{inline(item["a"], app=self, locale_id=locale_id)}</p></div></details>'
            )
        return (
            '<section class="section section--faq" id="faq"><div class="shell">'
            f'<div class="section-head"><p class="eyebrow">{esc(ui["faq_eyebrow"])}</p>'
            f'<h2>{esc(title or ui["faq_title"])}</h2></div>'
            f'<div class="faq-list">{"".join(blocks)}</div>'
            "</div></section>"
        )

    def related_section(self, locale_id: str, keys: list[str]) -> str:
        ui = self.ui[locale_id]
        cards = []
        for key in keys:
            page = self.page_by_key.get(key)
            if page is None or page["kind"] not in ("landing", "vlog_post", "vlog_hub"):
                continue
            content = self.content[locale_id][key]
            cards.append(
                f'<a class="related-card" href="{esc(self.locale_path(locale_id, page["slug"]))}">'
                f'<p class="eyebrow">{esc(content["eyebrow"])}</p>'
                f'<h3>{esc(content.get("card_title", content.get("h1", "")))}</h3>'
                f'<p>{esc(content.get("card_text", content.get("description", "")))}</p>'
                f'<span class="related-card__more">{esc(ui["learn_more"])} '
                f'{icon_svg("check", "icon")}</span></a>'
            )
        if not cards:
            return ""
        return (
            '<section class="section section--related"><div class="shell">'
            f'<div class="section-head"><p class="eyebrow">{esc(ui["related_title"])}</p></div>'
            f'<div class="related-grid">{"".join(cards)}</div>'
            "</div></section>"
        )

    def final_cta(self, locale_id: str, page: dict) -> str:
        ui = self.ui[locale_id]
        final = page.get("final", {})
        return (
            '<section class="final-cta"><div class="shell final-cta__inner">'
            f'<img class="final-cta__icon" src="{esc(self.asset("assets/icons/icon-180.png"))}" '
            f'width="72" height="72" alt="{esc(self.name(locale_id))}" loading="lazy" decoding="async">'
            f'<p class="eyebrow">{esc(final.get("eyebrow", ui["final_eyebrow"]))}</p>'
            f'<h2>{esc(final.get("title", ui["final_title"]))}</h2>'
            f'<p class="final-cta__text">{esc(final.get("text", ui["final_text"]))}</p>'
            f'<div class="final-cta__actions">{self.store_button(locale_id)}</div>'
            "</div></section>"
        )

    def simple_hero(self, locale_id: str, meta: dict, page: dict, extra: str = "") -> str:
        ui = self.ui[locale_id]
        return (
            '<section class="page-hero"><div class="shell">'
            + self.breadcrumb(locale_id, meta)
            + f'<p class="eyebrow">{esc(page["eyebrow"])}</p>'
            + f'<h1>{inline(page["h1"], True, self, locale_id)}</h1>'
            + f'<p class="page-hero__lede">{inline(page["lede"], app=self, locale_id=locale_id)}</p>'
            + extra
            + "</div></section>"
        )

    # Vlog -----------------------------------------------------------------

    def ordered_vlog_keys(self, locale_id: str) -> list[str]:
        entries = [
            (meta["key"], index)
            for index, meta in enumerate(self.pages)
            if meta["kind"] == "vlog_post"
        ]
        entries.sort(
            key=lambda item: (self.content[locale_id][item[0]].get("published", ""), item[1]),
            reverse=True,
        )
        return [key for key, _ in entries]

    def vlog_card(self, locale_id: str, key: str, index: int) -> str:
        ui = self.ui[locale_id]
        meta = self.page_by_key[key]
        page = self.content[locale_id][key]
        href = self.locale_path(locale_id, meta["slug"])
        return (
            '<li class="vlog-list-item">'
            '<article class="vlog-card">'
            '<div class="vlog-card-copy">'
            '<div class="vlog-card-top">'
            f'<span class="vlog-card-index" aria-hidden="true">{index:02d}</span>'
            f'<p class="eyebrow">{esc(page["eyebrow"])}</p>'
            "</div>"
            f'<h3><a href="{esc(href)}">{inline(page.get("card_title", page["h1"]), app=self, locale_id=locale_id)}</a></h3>'
            f'<p class="vlog-card-text">{inline(page.get("card_text", page["description"]), app=self, locale_id=locale_id)}</p>'
            f'<p class="vlog-card-meta"><span>{esc(page["reading_time"])}</span><span aria-hidden="true">·</span>'
            f'<span>{esc(page["updated_display"])}</span></p>'
            f'<a class="text-link" href="{esc(href)}">{esc(ui["vlog_read_more"])}{icon_svg("check", "icon")}</a>'
            "</div>"
            f'<a class="vlog-card-art" href="{esc(href)}" tabindex="-1" aria-hidden="true">'
            + self.screen_img(locale_id, page["hero_screen"], page["hero_alt"], class_name="vlog-card-img")
            + "</a></article></li>"
        )

    def render_vlog_hub(self, locale_id: str, meta: dict, page: dict) -> str:
        ui = self.ui[locale_id]
        hero = (
            '<section class="vlog-hero"><div class="shell vlog-hero__grid">'
            '<div class="vlog-hero__copy">'
            + self.breadcrumb(locale_id, meta)
            + f'<p class="eyebrow">{esc(page["eyebrow"])}</p>'
            + f'<h1>{inline(page["h1"], True, self, locale_id)}</h1>'
            + f'<p class="vlog-hero__lede">{inline(page["lede"], app=self, locale_id=locale_id)}</p>'
            "</div>"
            '<div class="vlog-hero-art" aria-hidden="true">'
            '<div class="vlog-cover">'
            f'<div class="vlog-cover-top"><span>{esc(self.name(locale_id).upper())}</span>'
            f'<span>{esc(ui["nav_vlog"])}</span></div>'
            f'<p class="vlog-cover-kicker">{esc(page["issue_label"])}</p>'
            f'<div class="vlog-cover-number">{esc(page["issue_number"])}</div>'
            '<div class="vlog-cover-bottom">'
            f'<span class="vlog-cover-topic">{esc(page["issue_topic"])}</span>'
            f'<span class="vlog-cover-note">{esc(page["issue_note"])}</span>'
            "</div></div></div></div></section>"
        )
        cards = "".join(
            self.vlog_card(locale_id, key, index)
            for index, key in enumerate(self.ordered_vlog_keys(locale_id), 1)
        )
        list_section = (
            '<section class="vlog-list-section" id="vlog-list" aria-labelledby="vlog-list-heading">'
            '<div class="shell">'
            '<div class="vlog-list-head">'
            f'<div><p class="eyebrow">{esc(page["list_eyebrow"])}</p>'
            f'<h2 id="vlog-list-heading">{esc(page["list_title"])}</h2></div>'
            "</div>"
            f'<ol class="vlog-list">{cards}</ol>'
            "</div></section>"
        )
        return "".join(
            [
                hero,
                list_section,
                self.related_section(locale_id, page.get("related", [])),
                self.final_cta(locale_id, page),
            ]
        )

    def render_vlog_post(self, locale_id: str, meta: dict, page: dict) -> str:
        ui = self.ui[locale_id]
        meta_html = (
            '<p class="article-meta">'
            f'<span>{esc(page["reading_time"])}</span><span aria-hidden="true">·</span>'
            f'<span>{esc(ui["vlog_updated"])} <time datetime="{esc(page["updated"])}">'
            f'{esc(page["updated_display"])}</time></span>'
            "</p>"
        )
        hero = (
            '<section class="hero hero--page"><div class="shell hero__grid">'
            '<div class="hero__copy">'
            + self.breadcrumb(locale_id, meta)
            + f'<p class="eyebrow">{esc(page["eyebrow"])}</p>'
            + f'<h1>{inline(page["h1"], True, self, locale_id)}</h1>'
            + f'<p class="hero__lede">{inline(page["lede"], app=self, locale_id=locale_id)}</p>'
            + meta_html
            + "</div>"
            '<div class="hero__art"><div class="hero__blob"></div>'
            '<div class="hero__phone">'
            + self.screen_img(locale_id, page["hero_screen"], page["hero_alt"], eager=True)
            + "</div></div></div></section>"
        )
        quick_items = "".join(
            f'<li>{icon_svg("check", "icon")}<span>{inline(item, app=self, locale_id=locale_id)}</span></li>'
            for item in page["key_points"]
        )
        quick = (
            '<section class="quick-band"><div class="shell"><div class="quick-card">'
            f'<p class="eyebrow">{esc(ui["quick_answer"])}</p>'
            f'<ul class="quick-list">{quick_items}</ul>'
            "</div></div></section>"
        )
        toc_items = "".join(
            f'<li><a href="#section-{index}">{inline(section["h2"], app=self, locale_id=locale_id)}</a></li>'
            for index, section in enumerate(page["sections"], 1)
        )
        article_sections = "".join(
            f'<section class="article-section" id="section-{index}">'
            + (f'<p class="eyebrow">{esc(section["eyebrow"])}</p>' if section.get("eyebrow") else "")
            + f'<h2>{inline(section["h2"], app=self, locale_id=locale_id)}</h2>'
            + '<div class="prose">'
            + "".join(
                f'<p>{inline(paragraph, app=self, locale_id=locale_id)}</p>'
                for paragraph in section["paragraphs"]
            )
            + (
                "<ul>"
                + "".join(
                    f'<li>{inline(bullet, app=self, locale_id=locale_id)}</li>'
                    for bullet in section.get("bullets", [])
                )
                + "</ul>"
                if section.get("bullets")
                else ""
            )
            + "</div></section>"
            for index, section in enumerate(page["sections"], 1)
        )
        article = (
            '<section class="article-wrap"><div class="shell article-layout">'
            '<aside class="article-aside"><nav class="toc" aria-label="'
            + esc(ui["vlog_in_this"])
            + f'"><p class="eyebrow">{esc(ui["vlog_in_this"])}</p><ol>{toc_items}</ol></nav></aside>'
            f'<article class="article-body">{article_sections}</article>'
            "</div></section>"
        )
        note = (
            '<section class="vlog-note"><div class="shell narrow">'
            '<div class="vlog-note-card">'
            '<p class="eyebrow">' + esc(ui["vlog_note_title"]) + "</p>"
            '<p>' + esc(ui["vlog_note_text"]) + "</p>"
            "</div></div></section>"
        )
        return "".join(
            [
                hero,
                quick,
                article,
                note,
                self.faq_section(locale_id, page["faq"]),
                self.related_section(locale_id, page.get("related", [])),
                self.final_cta(locale_id, page),
            ]
        )

    def vlog_home_section(self, locale_id: str) -> str:
        if not self.has_vlog:
            return ""
        ui = self.ui[locale_id]
        hub = next(page for page in self.pages if page["kind"] == "vlog_hub")
        hub_url = self.locale_path(locale_id, hub["slug"])
        cards = []
        for key in self.ordered_vlog_keys(locale_id)[:3]:
            meta = self.page_by_key[key]
            page = self.content[locale_id][key]
            cards.append(
                f'<a class="vlog-home__card" href="{esc(self.locale_path(locale_id, meta["slug"]))}">'
                f'<p class="eyebrow">{esc(page["eyebrow"])}</p>'
                f'<h3>{esc(page.get("card_title", page["h1"]))}</h3>'
                f'<p>{esc(page.get("card_text", page["description"]))}</p>'
                "</a>"
            )
        return (
            '<section class="vlog-home" id="vlog"><div class="shell">'
            '<div class="vlog-home__head"><div>'
            f'<p class="eyebrow">{esc(ui["vlog_home_eyebrow"])}</p>'
            f'<h2>{esc(ui["vlog_home_title"])}</h2>'
            f'<p class="section-head__text">{esc(ui["vlog_home_text"])}</p></div>'
            f'<a class="text-link" href="{esc(hub_url)}">{esc(ui["vlog_home_all"])}'
            f'{icon_svg("check", "icon")}</a></div>'
            f'<div class="vlog-home__grid">{"".join(cards)}</div>'
            "</div></section>"
        )

    # Page renderers -------------------------------------------------------

    def render_home(self, locale_id: str, meta: dict, page: dict) -> str:
        ui = self.ui[locale_id]
        hero = (
            '<section class="hero hero--home"><div class="shell hero__grid">'
            '<div class="hero__copy">'
            f'<p class="eyebrow">{esc(page["eyebrow"])}</p>'
            f'<h1>{inline(page["h1"], True, self, locale_id)}</h1>'
            f'<p class="hero__lede">{inline(page["lede"], app=self, locale_id=locale_id)}</p>'
            f'<div class="hero__actions">{self.store_button(locale_id)}'
            f'<a class="text-link" href="#features">{esc(page.get("hero_secondary", ui["learn_more"]))}'
            f'{icon_svg("check", "icon")}</a></div>'
            '<ul class="hero__points">'
            + "".join(f'<li>{icon_svg("check", "icon")}<span>{esc(point)}</span></li>'
                      for point in page["hero_points"])
            + "</ul></div>"
            '<div class="hero__art">'
            '<span class="hero__blob" aria-hidden="true"></span>'
            f'<figure class="hero__phone">{self.screen_img(locale_id, page["hero_screen"], page["hero_alt"], eager=True)}</figure>'
            f'<div class="hero__badge">{icon_svg(page.get("hero_icon", "spark"), "icon")}'
            f'<span>{esc(page.get("hero_badge", self.site_name))}</span></div>'
            "</div></div></section>"
        )
        strip = ""
        if page.get("strip"):
            strip = (
                '<div class="strip"><div class="shell strip__inner">'
                + "".join(f"<span>{esc(item)}</span>" for item in page["strip"])
                + "</div></div>"
            )
        features_intro = page["features_intro"]
        feature_cards = []
        for feature in page["features"]:
            feature_cards.append(
                '<a class="feature-card" href="'
                + esc(self.locale_path(locale_id, self.page_by_key[feature["link"]]["slug"]))
                + '">'
                f'<span class="feature-card__icon">{icon_svg(feature.get("icon", "spark"), "icon")}</span>'
                f'<p class="eyebrow">{esc(feature["kicker"])}</p>'
                f'<h3>{esc(feature["title"])}</h3>'
                f'<p>{esc(feature["text"])}</p>'
                f'<span class="feature-card__link">{esc(feature["link_label"])} '
                f'{icon_svg("check", "icon")}</span>'
                "</a>"
            )
        features = (
            '<section class="section section--features" id="features"><div class="shell">'
            f'<div class="section-head"><p class="eyebrow">{esc(features_intro["eyebrow"])}</p>'
            f'<h2>{esc(features_intro["title"])}</h2>'
            f'<p class="section-head__text">{esc(features_intro["text"])}</p></div>'
            f'<div class="feature-grid">{"".join(feature_cards)}</div>'
            "</div></section>"
        )
        gallery = ""
        if page.get("gallery"):
            data = page["gallery"]
            items = []
            for index, item in enumerate(data["items"]):
                items.append(
                    '<figure class="shot-card">'
                    + self.screen_img(locale_id, item["screen"], item["alt"],
                                       class_name="shot-card__img", eager=index == 0)
                    + '<figcaption>'
                    f'<p class="eyebrow">{esc(item["kicker"])}</p>'
                    f'<h3>{esc(item["title"])}</h3>'
                    "</figcaption></figure>"
                )
            gallery = (
                '<section class="section section--gallery"><div class="shell">'
                f'<div class="section-head"><p class="eyebrow">{esc(data["eyebrow"])}</p>'
                f'<h2>{esc(data["title"])}</h2>'
                f'<p class="section-head__text">{esc(data["text"])}</p></div>'
                f'<div class="shot-row">{"".join(items)}</div>'
                "</div></section>"
            )
        values = ""
        if page.get("values"):
            data = page["values"]
            items = "".join(
                f'<article class="value-card"><h3>{esc(item["title"])}</h3>'
                f'<p>{esc(item["text"])}</p></article>'
                for item in data["items"]
            )
            values = (
                '<section class="section section--values"><div class="shell">'
                f'<div class="section-head"><p class="eyebrow">{esc(data["eyebrow"])}</p>'
                f'<h2>{esc(data["title"])}</h2>'
                f'<p class="section-head__text">{esc(data["text"])}</p></div>'
                f'<div class="value-grid">{items}</div>'
                "</div></section>"
            )
        pro = ""
        if page.get("pro"):
            data = page["pro"]
            pro = (
                '<section class="section section--pro"><div class="shell pro-panel">'
                '<div class="pro-panel__copy">'
                f'<p class="eyebrow">{esc(data["eyebrow"])}</p>'
                f'<h2>{esc(data["title"])}</h2>'
                f'<p>{esc(data["text"])}</p>'
                '<ul class="pro-panel__list">'
                + "".join(f'<li>{icon_svg("check", "icon")}<span>{esc(item)}</span></li>'
                          for item in data["bullets"])
                + "</ul>"
                f'<a class="text-link" href="{esc(self.store_url)}" target="_blank" '
                f'rel="noopener noreferrer">{esc(data["link_label"])}{icon_svg("check", "icon")}</a>'
                "</div>"
                f'<div class="pro-panel__mark">{icon_svg(data.get("icon", "spark"), "icon pro-panel__svg")}</div>'
                "</div></section>"
            )
        trust = ""
        if page.get("trust"):
            data = page["trust"]
            points = "".join(
                f'<article class="trust-point"><h3>{esc(point["title"])}</h3>'
                f'<p>{esc(point["text"])}</p></article>'
                for point in data["points"]
            )
            trust = (
                '<section class="section section--trust"><div class="shell">'
                f'<div class="section-head"><p class="eyebrow">{esc(data["eyebrow"])}</p>'
                f'<h2>{esc(data["title"])}</h2>'
                f'<p class="section-head__text">{esc(data["text"])}</p></div>'
                f'<div class="trust-grid">{points}</div>'
                f'<p class="section-foot"><a class="text-link" '
                f'href="{esc(self.locale_path(locale_id, "privacy"))}">{esc(data["link_label"])}'
                f'{icon_svg("check", "icon")}</a></p>'
                "</div></section>"
            )
        return "".join([hero, strip, features, gallery, values, pro, trust,
                        self.vlog_home_section(locale_id),
                        self.faq_section(locale_id, page.get("faq", []), page.get("faq_title", "")),
                        self.final_cta(locale_id, page)])

    def render_landing(self, locale_id: str, meta: dict, page: dict) -> str:
        ui = self.ui[locale_id]
        hero = (
            '<section class="hero hero--page"><div class="shell hero__grid hero__grid--page">'
            '<div class="hero__copy">'
            + self.breadcrumb(locale_id, meta)
            + f'<p class="eyebrow">{esc(page["eyebrow"])}</p>'
            + f'<h1>{inline(page["h1"], True, self, locale_id)}</h1>'
            + f'<p class="hero__lede">{inline(page["lede"], app=self, locale_id=locale_id)}</p>'
            + f'<div class="hero__actions">{self.store_button(locale_id)}</div>'
            + "</div>"
            '<div class="hero__art hero__art--page">'
            '<span class="hero__blob" aria-hidden="true"></span>'
            f'<figure class="hero__phone">{self.screen_img(locale_id, page["hero_screen"], page["hero_alt"], eager=True)}</figure>'
            "</div></div></section>"
        )
        quick = ""
        if page.get("quick"):
            quick = (
                '<section class="quick-band"><div class="shell">'
                f'<p class="eyebrow">{esc(ui["quick_answer"])}</p><ul>'
                + "".join(f'<li>{icon_svg("check", "icon")}<span>{esc(item)}</span></li>'
                          for item in page["quick"])
                + "</ul></div></section>"
            )
        sections = []
        for index, section in enumerate(page.get("sections", [])):
            paragraphs = "".join(f"<p>{inline(item, app=self, locale_id=locale_id)}</p>" for item in section["paragraphs"])
            bullets = ""
            if section.get("bullets"):
                bullets = (
                    '<ul class="article-list">'
                    + "".join(f'<li>{icon_svg("check", "icon")}<span>{inline(item, app=self, locale_id=locale_id)}</span></li>'
                              for item in section["bullets"])
                    + "</ul>"
                )
            media = ""
            if index == 0 and page.get("section_screen"):
                media = (
                    '<figure class="section-figure">'
                    + self.screen_img(locale_id, page["section_screen"], page["section_alt"])
                    + f'<figcaption>{esc(page.get("section_caption", ""))}</figcaption></figure>'
                )
            sections.append(
                '<section class="article-section"><div class="shell article-section__grid'
                + (" article-section__grid--media" if media else "")
                + '"><div class="article-section__body">'
                f'<p class="eyebrow">{esc(section["eyebrow"])}</p>'
                f'<h2>{esc(section["h2"])}</h2>{paragraphs}{bullets}'
                "</div>" + media + "</div></section>"
            )
        return "".join([
            hero,
            quick,
            "".join(sections),
            self.faq_section(locale_id, page.get("faq", []), page.get("faq_title", "")),
            self.related_section(locale_id, page.get("related", [])),
            self.final_cta(locale_id, page),
        ])

    def render_support(self, locale_id: str, meta: dict, page: dict) -> str:
        contact = (
            '<section class="support-contact"><div class="shell support-contact__inner">'
            f'<div><p class="eyebrow">{esc(page["contact_eyebrow"])}</p>'
            f'<h2>{esc(page["contact_title"])}</h2>'
            f'<p>{inline(page["contact_text"], app=self, locale_id=locale_id)}</p></div>'
            f'<a class="support-contact__mail" href="mailto:{esc(self.email)}">'
            f'{icon_svg("bell", "icon")}<span>{esc(self.email)}</span></a>'
            "</div></section>"
        )
        sections = []
        for section in page.get("sections", []):
            paragraphs = "".join(f"<p>{inline(item, app=self, locale_id=locale_id)}</p>" for item in section["paragraphs"])
            sections.append(
                '<section class="article-section article-section--plain"><div class="shell narrow">'
                f'<h2>{esc(section["h2"])}</h2>{paragraphs}</div></section>'
            )
        return "".join([
            self.simple_hero(locale_id, meta, page),
            contact,
            "".join(sections),
            self.faq_section(locale_id, page.get("faq", []), page.get("faq_title", "")),
            self.final_cta(locale_id, page),
        ])

    def render_privacy(self, locale_id: str, meta: dict, page: dict) -> str:
        ui = self.ui[locale_id]
        blocks = []
        for block in page["blocks"]:
            if block["type"] == "heading":
                blocks.append(f'<h2>{esc(block["text"])}</h2>')
            else:
                blocks.append(f'<p>{esc(block["text"])}</p>')
        notice = page["website_notice"]
        notice_html = "".join(f"<p>{inline(item, app=self, locale_id=locale_id)}</p>" for item in notice["paragraphs"])
        return "".join([
            self.simple_hero(locale_id, meta, page,
                             extra=f'<p class="legal-updated">{esc(ui["updated_label"])}: {esc(page["updated"])}</p>'),
            '<section class="legal-notice-section"><div class="shell narrow"><div class="legal-notice">'
            f'<p class="eyebrow">{esc(ui["footer_legal"])}</p>'
            f'<h2>{esc(notice["title"])}</h2>{notice_html}</div></div></section>',
            '<section class="legal-section"><div class="shell narrow"><div class="legal-content">'
            + "".join(blocks)
            + "</div></div></section>",
        ])

    def render_page(self, locale_id: str, meta: dict) -> str:
        page = self.content[locale_id][meta["key"]]
        kind = meta["kind"]
        if kind == "home":
            main = self.render_home(locale_id, meta, page)
        elif kind == "landing":
            main = self.render_landing(locale_id, meta, page)
        elif kind == "support":
            main = self.render_support(locale_id, meta, page)
        elif kind == "privacy":
            main = self.render_privacy(locale_id, meta, page)
        elif kind == "vlog_hub":
            main = self.render_vlog_hub(locale_id, meta, page)
        elif kind == "vlog_post":
            main = self.render_vlog_post(locale_id, meta, page)
        else:
            raise RuntimeError(f"{self.id}: unknown page kind {kind}")
        ui = self.ui[locale_id]
        return "\n".join([
            self.head(locale_id, meta, page),
            f'<a class="skip-link" href="#main">{esc(ui["skip"])}</a>',
            self.header(locale_id, meta),
            '<main id="main" tabindex="-1">',
            main,
            "</main>",
            self.footer(locale_id),
            "</body>",
            "</html>",
        ])

    # Outputs --------------------------------------------------------------

    def sitemap_xml(self) -> str:
        entries = []
        for meta in self.pages:
            for locale in self.locales:
                locale_id = locale["id"]
                page = self.content[locale_id][meta["key"]]
                alternates = "".join(
                    f'    <xhtml:link rel="alternate" hreflang="{esc(item["hreflang"])}" '
                    f'href="{esc(self.absolute(item["id"], meta["slug"]))}"/>\n'
                    for item in self.locales
                )
                alternates += (
                    f'    <xhtml:link rel="alternate" hreflang="x-default" '
                    f'href="{esc(self.absolute(self.default_locale, meta["slug"]))}"/>\n'
                )
                entries.append(
                    "  <url>\n"
                    f"    <loc>{esc(self.absolute(locale_id, meta['slug']))}</loc>\n"
                    f"    <lastmod>{esc(page.get('updated', self.config['last_modified']))}</lastmod>\n"
                    + alternates
                    + "  </url>\n"
                )
        return (
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
            + "".join(entries)
            + "</urlset>\n"
        )

    def manifest_file(self) -> str:
        page = self.content[self.default_locale]["home"]
        payload = {
            "name": self.site_name,
            "short_name": self.site_name,
            "description": page["description"],
            "lang": self.locale_by_id[self.default_locale]["html_lang"],
            "start_url": self.base_path,
            "scope": self.base_path,
            "display": "standalone",
            "background_color": self.theme["bg"],
            "theme_color": self.theme["brand"],
            "icons": [
                {"src": self.asset("assets/icons/icon-192.png"), "sizes": "192x192",
                 "type": "image/png", "purpose": "any"},
                {"src": self.asset("assets/icons/icon-512.png"), "sizes": "512x512",
                 "type": "image/png", "purpose": "any"},
            ],
        }
        return json.dumps(payload, ensure_ascii=False, indent=2) + "\n"

    def theme_css(self) -> str:
        theme = self.theme
        lines = [
            f"/* Generated from tools/apps/{self.id}/app.json. Do not edit by hand. */",
            ":root {",
        ]
        for key in ("bg", "bg_alt", "surface", "ink", "muted", "brand", "brand_deep",
                    "brand_soft", "accent", "line", "radius", "shadow"):
            if key in theme:
                lines.append(f"  --{key}: {theme[key]};")
        lines += ["}", ""]
        return "\n".join(lines)

    def write(self, relative: str, content: str) -> None:
        path = self.root / self.id / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content.rstrip() + "\n", encoding="utf-8")

    def validate(self) -> None:
        if not SLUG_RE.fullmatch(self.id):
            raise SystemExit(f"invalid app id: {self.id}")
        if self.base_path.strip("/") != self.id:
            raise SystemExit(f"{self.id}: base_path should be /{self.id}/")
        for key in ("bg", "surface", "ink", "brand", "brand_deep"):
            if not HEX_COLOR.fullmatch(self.theme.get(key, "")):
                raise SystemExit(f"{self.id}: invalid theme color {key}")
        if not self.store_url.startswith("https://apps.apple.com/"):
            raise SystemExit(f"{self.id}: invalid App Store URL")
        if not self.pages or self.pages[0]["key"] != "home" or self.pages[0]["slug"]:
            raise SystemExit(f"{self.id}: first page must be home with an empty slug")
        seen_slugs = set()
        for page in self.pages:
            if page["kind"] not in ("home", "landing", "support", "privacy", "vlog_hub", "vlog_post"):
                raise SystemExit(f"{self.id}: unsupported page kind {page['kind']}")
            if page["slug"] in seen_slugs:
                raise SystemExit(f"{self.id}: duplicate slug {page['slug']}")
            seen_slugs.add(page["slug"])
            if page["kind"] == "vlog_post" and not page["slug"].startswith("vlog/"):
                raise SystemExit(f"{self.id}: vlog_post slug must start with vlog/: {page['slug']}")
        if self.has_vlog and not any(page["kind"] == "vlog_hub" for page in self.pages):
            raise SystemExit(f"{self.id}: vlog posts require a vlog hub page")
        landing_slugs = {page["slug"] for page in self.pages if page["kind"] == "landing"}
        for locale in self.locales:
            loc = locale["id"]
            seen_titles = set()
            seen_desc = set()
            for meta in self.pages:
                page = self.content[loc][meta["key"]]
                if page["title"] in seen_titles:
                    raise SystemExit(f"{self.id} [{loc}]: duplicate title {page['title']!r}")
                seen_titles.add(page["title"])
                if page["description"] in seen_desc:
                    raise SystemExit(f"{self.id} [{loc}]: duplicate description")
                seen_desc.add(page["description"])
                if len(page["title"]) > 70:
                    print(f"note: {self.id} [{loc}] long title ({len(page['title'])}): {meta['key']}")
                if len(page["description"]) > 180:
                    print(f"note: {self.id} [{loc}] long description ({len(page['description'])}): {meta['key']}")
                if meta["kind"] == "home":
                    for feature in page["features"]:
                        if feature["link"] not in landing_slugs:
                            raise SystemExit(
                                f"{self.id} [{loc}]: home feature links to unknown landing page {feature['link']}"
                            )
                for related in page.get("related", []):
                    if related not in self.page_by_key:
                        raise SystemExit(f"{self.id} [{loc}]: unknown related page {related}")
                if meta["kind"] == "vlog_post":
                    for field in ("published", "updated", "updated_display", "reading_time",
                                  "eyebrow", "keywords", "h1", "lede", "card_title", "card_text",
                                  "hero_screen", "hero_alt", "key_points", "sections", "faq", "final"):
                        if field not in page:
                            raise SystemExit(f"{self.id} [{loc}] {meta['key']}: missing {field}")
                    if len(page["sections"]) < 4 or len(page["key_points"]) < 3 or not page["faq"]:
                        raise SystemExit(f"{self.id} [{loc}] {meta['key']}: thin article content")
                    body = " ".join(
                        [page["lede"]]
                        + [p for s in page["sections"] for p in s["paragraphs"]]
                        + page["key_points"]
                        + [item["a"] for item in page["faq"]]
                    )
                    for _, key in PAGE_LINK_RE.findall(body):
                        if key not in self.page_by_key:
                            raise SystemExit(f"{self.id} [{loc}] {meta['key']}: unknown page link {key}")
                for screen in self._page_screens(page):
                    if screen not in self.screens:
                        raise SystemExit(f"{self.id} [{loc}]: unknown screen {screen!r}")
        for locale in self.locales:
            for key in ("content",):
                if key not in locale:
                    raise SystemExit(f"{self.id}: locale {locale.get('id')} missing {key}")

    @staticmethod
    def _page_screens(page: dict) -> list[str]:
        screens = []
        if page.get("hero_screen"):
            screens.append(page["hero_screen"])
        if page.get("section_screen"):
            screens.append(page["section_screen"])
        for item in page.get("gallery", {}).get("items", []):
            screens.append(item["screen"])
        return screens

    def build(self) -> int:
        self.validate()
        for locale in self.locales:
            locale_id = locale["id"]
            for meta in self.pages:
                document = self.render_page(locale_id, meta)
                path = self.output_path(locale_id, meta["slug"])
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(document, encoding="utf-8")
        self.write("sitemap.xml", self.sitemap_xml())
        self.write("site.webmanifest", self.manifest_file())
        self.write("assets/theme.css", self.theme_css())
        return len(self.pages) * len(self.locales)


def build_all(root: Path) -> list[App]:
    apps = []
    apps_dir = root / "tools" / "apps"
    if not apps_dir.is_dir():
        return apps
    for app_json in sorted(apps_dir.glob("*/app.json")):
        app = App(app_json.parent, root)
        app.build()
        apps.append(app)
    return apps
