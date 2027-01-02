#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Check the built site: markup, internal links, images, SEO metadata and sitemaps.

Covers the Modii site, every app site listed in tools/apps/*/app.json, the
developer portfolio and the root crawler files.
"""
from __future__ import annotations

import json
import re
from collections import defaultdict
from pathlib import Path
from urllib.parse import unquote, urlsplit

from lxml import etree, html

ROOT = Path(__file__).resolve().parent.parent
CONFIG = json.loads((ROOT / "tools" / "config.json").read_text(encoding="utf-8"))
LEGAL = json.loads((ROOT / "tools" / "legal" / "legal.json").read_text(encoding="utf-8"))
HUB = json.loads((ROOT / "tools" / "hub.json").read_text(encoding="utf-8"))
ORIGIN = CONFIG["origin"].rstrip("/")
BASE_PATH = CONFIG["base_path"]
if not BASE_PATH.startswith("/"):
    BASE_PATH = "/" + BASE_PATH
if not BASE_PATH.endswith("/"):
    BASE_PATH += "/"

errors: list[str] = []
warnings: list[str] = []


def err(message: str) -> None:
    errors.append(message)


def warn(message: str) -> None:
    warnings.append(message)


def load_app_specs() -> dict[str, dict]:
    specs: dict[str, dict] = {}
    apps_dir = ROOT / "tools" / "apps"
    if not apps_dir.is_dir():
        return specs
    for app_json in sorted(apps_dir.glob("*/app.json")):
        data = json.loads(app_json.read_text(encoding="utf-8"))
        locales = {item["id"]: item for item in data["locales"]}
        specs[data["id"]] = {
            "id": data["id"],
            "base": data["base_path"],
            "locales": {loc: item["prefix"] for loc, item in locales.items()},
            "langs": {loc: item["html_lang"] for loc, item in locales.items()},
            "hreflangs": {loc: item["hreflang"] for loc, item in locales.items()},
            "pages": data["pages"],
            "sitemap": f"{data['id']}/sitemap.xml",
            "config": data,
        }
    return specs


APP_SPECS = load_app_specs()
MODII_SPEC = {
    "id": "modii",
    "base": BASE_PATH,
    "locales": {item["id"]: item["prefix"] for item in CONFIG["locales"]},
    "langs": {item["id"]: item["html_lang"] for item in CONFIG["locales"]},
    "hreflangs": {item["id"]: item["hreflang"] for item in CONFIG["locales"]},
    "pages": None,
    "sitemap": "modii/sitemap.xml",
    "config": CONFIG,
}
ALL_SPECS = {"modii": MODII_SPEC, **APP_SPECS}


def spec_for(rel: str) -> dict | None:
    first = rel.split("/", 1)[0]
    return ALL_SPECS.get(first)


def local_target(current: Path, url: str) -> tuple[Path | None, str, bool]:
    """Return (local file, fragment, should check)."""
    if not url or url.startswith(("mailto:", "tel:", "data:", "javascript:")):
        return None, "", False
    parts = urlsplit(url)
    if parts.scheme or parts.netloc:
        return None, "", False
    path = unquote(parts.path)
    if not path:
        target = current
    elif path.startswith("/"):
        target = ROOT / path.lstrip("/")
    else:
        target = current.parent / path
    try:
        target = target.resolve()
        target.relative_to(ROOT.resolve())
    except Exception:
        return None, "", False
    if path.endswith("/") or target.is_dir():
        target = target / "index.html"
    elif not target.suffix:
        target = target / "index.html"
    return target, parts.fragment, True


def page_url(current: Path) -> str:
    rel = current.resolve().relative_to(ROOT.resolve()).as_posix()
    if rel == "index.html":
        return "/"
    if rel.endswith("/index.html"):
        return "/" + rel[: -len("index.html")]
    return "/" + rel


def locale_and_slug(rel: str, spec: dict) -> tuple[str, str]:
    parts = rel.split("/")[1:]
    locale = next(iter(spec["locales"]))
    if parts and parts[0] in spec["locales"] and spec["locales"][parts[0]]:
        locale = parts[0]
        parts = parts[1:]
    return locale, "/".join(parts[:-1])


def expected_url(spec: dict, locale: str, slug: str) -> str:
    prefix = spec["locales"][locale]
    tail = f"{slug}/" if slug else ""
    return f"{ORIGIN}{spec['base']}{prefix}{tail}"


def expected_pages(spec: dict) -> int:
    if spec["id"] == "modii":
        import build

        return len(build.PAGE_META)
    return len(spec["pages"])


app_html_files: list[Path] = []
for app_id in APP_SPECS:
    app_html_files.extend(sorted((ROOT / app_id).rglob("index.html")))
modii_html_files = sorted((ROOT / "modii").rglob("index.html"))
portfolio_files = [ROOT / "index.html", ROOT / "zh-hans" / "index.html"]
html_files = modii_html_files + app_html_files + portfolio_files + [ROOT / "404.html"]

expected_html = (
    expected_pages(MODII_SPEC) * len(CONFIG["locales"])
    + sum(expected_pages(spec) * len(spec["locales"]) for spec in APP_SPECS.values())
    + 3
)
if len(html_files) != expected_html:
    err(f"expected {expected_html} HTML files, found {len(html_files)}")

PORTFOLIO_PATHS = {ROOT / "index.html": "en", ROOT / "zh-hans" / "index.html": "zh-hans"}

parsed: dict[Path, html.HtmlElement] = {}
ids: dict[Path, set[str]] = {}
for path in html_files:
    try:
        ids[path] = set(html.fromstring(path.read_text(encoding="utf-8")).xpath("//*[@id]/@id"))
    except Exception:
        ids[path] = set()
titles_by_lang: dict[str, dict[str, str]] = defaultdict(dict)
descriptions_by_lang: dict[str, dict[str, str]] = defaultdict(dict)
checked_links = 0
checked_images = 0
jsonld_count = 0

for path in html_files:
    try:
        raw = path.read_text(encoding="utf-8")
        doc = html.fromstring(raw)
    except Exception as exc:
        err(f"{path.relative_to(ROOT)}: cannot parse HTML: {exc}")
        continue
    parsed[path] = doc
    rel = path.relative_to(ROOT).as_posix()
    all_ids = doc.xpath("//*[@id]/@id")
    if len(all_ids) != len(set(all_ids)):
        duplicates = sorted({item for item in all_ids if all_ids.count(item) > 1})
        err(f"{rel}: duplicate element IDs: {duplicates}")
    for ref in doc.xpath("//*[@aria-labelledby]/@aria-labelledby | //*[@aria-describedby]/@aria-describedby"):
        for token in ref.split():
            if token not in ids[path]:
                err(f"{rel}: missing ARIA reference target {token!r}")
    lang = doc.get("lang") or ""
    body_class = " ".join(doc.xpath("//body/@class"))
    kind_match = re.search(r"page--([a-z_]+)", body_class)
    kind = kind_match.group(1) if kind_match else "root"
    spec = None
    page_locale = "en"
    page_slug = ""
    if path in PORTFOLIO_PATHS:
        kind = "portfolio"
        page_locale = PORTFOLIO_PATHS[path]
    elif path == ROOT / "404.html":
        kind = "root"
    else:
        spec = spec_for(rel)
        if spec:
            page_locale, page_slug = locale_and_slug(rel, spec)

    title_nodes = doc.xpath("//title/text()")
    if len(title_nodes) != 1:
        err(f"{rel}: expected one <title>, found {len(title_nodes)}")
    else:
        title = title_nodes[0].strip()
        if title in titles_by_lang[lang]:
            err(f"{rel}: duplicate title for {lang}: {title}")
        titles_by_lang[lang][title] = rel
        if len(title) > 70:
            warn(f"{rel}: title is {len(title)} characters")
    desc_nodes = doc.xpath("//meta[@name='description']/@content")
    if len(desc_nodes) != 1:
        err(f"{rel}: expected one meta description, found {len(desc_nodes)}")
    else:
        description = desc_nodes[0].strip()
        if not description:
            err(f"{rel}: empty meta description")
        if len(description) > 180:
            warn(f"{rel}: description is {len(description)} characters")
        if description in descriptions_by_lang[lang]:
            err(f"{rel}: duplicate meta description for {lang}")
        descriptions_by_lang[lang][description] = rel
    if len(doc.xpath("//h1")) != 1:
        err(f"{rel}: expected exactly one h1, found {len(doc.xpath('//h1'))}")

    if spec and kind in ("home", "landing", "guides_hub", "guide", "vlog_hub", "vlog_post", "pricing", "support", "privacy", "terms"):
        expected_lang = spec["langs"][page_locale]
        expected_canonical = expected_url(spec, page_locale, page_slug)
        if lang != expected_lang:
            err(f"{rel}: html lang is {lang}, expected {expected_lang}")
        canonical_nodes = doc.xpath("//link[@rel='canonical']")
        if len(canonical_nodes) != 1:
            err(f"{rel}: expected one canonical")
        canonical = canonical_nodes[0].get("href") if canonical_nodes else ""
        if canonical != expected_canonical:
            err(f"{rel}: canonical {canonical!r}, expected {expected_canonical!r}")
        og_url = doc.xpath("//meta[@property='og:url']/@content")
        if og_url != [canonical]:
            err(f"{rel}: og:url does not match canonical")
        if not canonical.startswith(ORIGIN + spec["base"]):
            err(f"{rel}: canonical is outside configured app base path: {canonical}")
        og_title = doc.xpath("//meta[@property='og:title']/@content")
        if title_nodes and og_title != [title_nodes[0].strip()]:
            err(f"{rel}: og:title does not match title")
        og_description = doc.xpath("//meta[@property='og:description']/@content")
        if desc_nodes and og_description != [desc_nodes[0].strip()]:
            err(f"{rel}: og:description does not match description")
        og_images = doc.xpath("//meta[@property='og:image']/@content")
        if len(og_images) == 1 and og_images[0].startswith(ORIGIN + spec["base"]):
            og_local = ROOT / unquote(urlsplit(og_images[0]).path).lstrip("/")
            if not og_local.exists():
                err(f"{rel}: og:image file missing: {og_images[0]}")
        lang_alternates = doc.xpath("//link[@rel='alternate'][@hreflang]")
        expected_alternates = {
            spec["hreflangs"][loc]: expected_url(spec, loc, page_slug)
            for loc in spec["locales"]
        }
        expected_alternates["x-default"] = expected_url(
            spec, next(iter(spec["locales"])), page_slug
        )
        if len(lang_alternates) != len(expected_alternates):
            err(f"{rel}: expected {len(expected_alternates)} language alternates, found {len(lang_alternates)}")
        actual_alternates = {link.get("hreflang"): link.get("href") for link in lang_alternates}
        if actual_alternates != expected_alternates:
            err(f"{rel}: hreflang set does not match the page's language mapping")
        if not doc.xpath("//meta[@name='apple-itunes-app']"):
            err(f"{rel}: missing apple-itunes-app")
        if not doc.xpath("//link[@rel='manifest']"):
            err(f"{rel}: missing manifest link")
        if not doc.xpath("//link[@rel='stylesheet']"):
            err(f"{rel}: missing stylesheet")
        if kind != "home" and not doc.xpath("//*[@class='breadcrumb']"):
            err(f"{rel}: missing visible breadcrumb")
        if kind in ("home", "landing", "guide", "vlog_hub", "vlog_post", "pricing", "support") and not doc.xpath("//*[@class='final-cta']"):
            err(f"{rel}: missing final app CTA")
        if not doc.xpath("//*[@class='skip-link']"):
            err(f"{rel}: missing skip link")

    if kind == "portfolio":
        expected_lang = {"en": "en", "zh-hans": "zh-Hans"}[page_locale]
        expected_home = ORIGIN + ("/" if page_locale == "en" else "/zh-hans/")
        if lang != expected_lang:
            err(f"{rel}: portfolio html lang is {lang}, expected {expected_lang}")
        canonical_nodes = doc.xpath("//link[@rel='canonical']")
        if len(canonical_nodes) != 1 or canonical_nodes[0].get("href") != expected_home:
            err(f"{rel}: portfolio canonical is wrong")
        robots = " ".join(doc.xpath("//meta[@name='robots']/@content"))
        if "noindex" in robots or "index" not in robots:
            err(f"{rel}: portfolio page should be indexable")
        if doc.xpath("//meta[@property='og:url']/@content") != [expected_home]:
            err(f"{rel}: portfolio og:url does not match canonical")
        og_images = doc.xpath("//meta[@property='og:image']/@content")
        if len(og_images) != 1 or not og_images[0].startswith(ORIGIN + "/assets/"):
            err(f"{rel}: portfolio og:image is missing or has the wrong base")
        elif not (ROOT / unquote(urlsplit(og_images[0]).path).lstrip("/")).exists():
            err(f"{rel}: portfolio og:image file is missing")
        if title_nodes and doc.xpath("//title/text()")[0].strip() != HUB["site"]["title"][page_locale]:
            err(f"{rel}: portfolio title does not match hub.json")
        if desc_nodes and desc_nodes[0].strip() != HUB["site"]["description"][page_locale]:
            err(f"{rel}: portfolio description does not match hub.json")
        alternates = {
            link.get("hreflang"): link.get("href")
            for link in doc.xpath("//link[@rel='alternate'][@hreflang]")
        }
        expected_alternates = {
            "en": ORIGIN + "/",
            "zh-Hans": ORIGIN + "/zh-hans/",
            "x-default": ORIGIN + "/",
        }
        if alternates != expected_alternates:
            err(f"{rel}: portfolio hreflang mapping is wrong")
        if not doc.xpath("//*[@class='studio-skip']"):
            err(f"{rel}: portfolio page has no skip link")
        if not doc.xpath("//link[@rel='stylesheet'][contains(@href,'/assets/hub.css')]"):
            err(f"{rel}: portfolio page does not load hub.css")
        if not doc.xpath("//link[@rel='stylesheet'][contains(@href,'/assets/hub-apps.css')]"):
            err(f"{rel}: portfolio page does not load generated hub-apps.css")
        cards = doc.xpath("//*[contains(concat(' ', normalize-space(@class), ' '), ' app-card ')]")
        if len(cards) != len(HUB["apps"]):
            err(f"{rel}: portfolio shows {len(cards)} app cards, expected {len(HUB['apps'])}")
        for card, app in zip(cards, HUB["apps"]):
            links = card.xpath(".//a[contains(concat(' ', normalize-space(@class), ' '), ' app-card__link ')]")
            expected_href = app["localPath"][page_locale] if app.get("localPath") else app["storeUrl"]
            if len(links) != 1 or links[0].get("href") != expected_href:
                err(f"{rel}: wrong destination for app {app['id']}")
                continue
            if app.get("localPath"):
                if links[0].get("target") is not None:
                    err(f"{rel}: internal card {app['id']} should not open a new tab")
            else:
                rels = set((links[0].get("rel") or "").split())
                if links[0].get("target") != "_blank" or not {"noopener", "noreferrer"} <= rels:
                    err(f"{rel}: external App Store card {app['id']} needs a safe new-tab link")
            names = [name.strip() for name in card.xpath(".//h3[contains(@class,'app-card__name')]/text()")]
            if names != [app["name"][page_locale]]:
                err(f"{rel}: app card name mismatch for {app['id']}: {names}")
        if not doc.xpath("//a[contains(@href,'/modii/')]"):
            err(f"{rel}: portfolio does not link to Modii")
        for app in HUB["apps"]:
            if app.get("localPath") and not doc.xpath(f"//a[@href='{app['localPath'][page_locale]}']"):
                err(f"{rel}: portfolio does not link to {app['id']}")

    if kind in ("guide", "vlog_post"):
        if not doc.xpath("//*[@class='article-body']"):
            err(f"{rel}: article has no article body")
        if not doc.xpath("//*[@class='toc']//a"):
            err(f"{rel}: article has no table of contents")
    if kind == "vlog_hub" and not doc.xpath("//*[@class='vlog-list']//a"):
        err(f"{rel}: Vlog hub has no article links")

    if spec and spec["id"] == "modii" and kind in ("privacy", "terms"):
        if not doc.xpath("//*[@class='legal-content']//h2"):
            err(f"{rel}: legal body has no headings")
        if not doc.xpath("//*[@class='legal-notice']"):
            err(f"{rel}: legal page has no website notice")
        if "{email}" in raw:
            err(f"{rel}: unreplaced email token")
        source_doc = LEGAL["locales"][page_locale][kind]
        content_nodes = doc.xpath("//*[@class='legal-content']/*")
        if len(content_nodes) != len(source_doc["blocks"]):
            err(f"{rel}: legal body has {len(content_nodes)} blocks, source has {len(source_doc['blocks'])}")
        for node, block in zip(content_nodes, source_doc["blocks"]):
            expected_tag = "h2" if block["type"] == "heading" else "p"
            if node.tag != expected_tag:
                err(f"{rel}: legal block tag mismatch in {block['text'][:60]!r}")
            actual_text = "".join(node.itertext()).strip()
            if actual_text != block["text"]:
                err(f"{rel}: legal text differs from source in {block['text'][:60]!r}")

    if spec and spec["id"] != "modii" and kind == "privacy":
        if not doc.xpath("//*[@class='legal-content']//h2"):
            err(f"{rel}: privacy body has no headings")
        if not doc.xpath("//*[@class='legal-notice']"):
            err(f"{rel}: privacy page has no website notice")

    if doc.xpath("//*[@style]"):
        err(f"{rel}: inline style attributes found (CSP blocks them)")
    if not raw.rstrip().endswith("</html>"):
        err(f"{rel}: document does not end with </html>")
    if kind != "root":
        scripts = doc.xpath("//script[@type='application/ld+json']/text()")
        if len(scripts) != 1:
            err(f"{rel}: expected one JSON-LD block, found {len(scripts)}")
        else:
            try:
                data = json.loads(scripts[0])
                jsonld_count += 1
                graph = data.get("@graph", [])
                types = [node.get("@type") for node in graph]
                if kind == "portfolio":
                    for required in ("WebSite", "Person", "WebPage", "ItemList"):
                        if required not in types:
                            err(f"{rel}: portfolio JSON-LD missing {required}")
                    item_list = next((node for node in graph if node.get("@type") == "ItemList"), None)
                    if item_list is not None:
                        if len(item_list.get("itemListElement", [])) != len(HUB["apps"]):
                            err(f"{rel}: portfolio JSON-LD app count does not match hub.json")
                        if item_list.get("numberOfItems") != len(HUB["apps"]):
                            err(f"{rel}: portfolio JSON-LD numberOfItems is wrong")
                else:
                    for required in ("Organization", "WebSite", "SoftwareApplication", "WebPage"):
                        if required not in types:
                            err(f"{rel}: JSON-LD missing {required}")
                    if kind == "guide" and "Article" not in types:
                        err(f"{rel}: guide JSON-LD missing Article")
                    if kind == "vlog_post" and "BlogPosting" not in types:
                        err(f"{rel}: Vlog article JSON-LD missing BlogPosting")
                    if kind != "home" and "BreadcrumbList" not in types:
                        err(f"{rel}: JSON-LD missing BreadcrumbList")
                    if doc.xpath("//*[@class='faq-item']") and "FAQPage" not in types:
                        err(f"{rel}: FAQ page missing FAQPage JSON-LD")
                    if spec and spec["id"] == "modii":
                        app_node = next((node for node in graph if node.get("@type") == "SoftwareApplication"), {})
                        if "HRV" not in app_node.get("featureList", []):
                            err(f"{rel}: SoftwareApplication featureList does not connect Modii with HRV")
                        if kind == "vlog_post":
                            article_node = next((node for node in graph if node.get("@type") == "BlogPosting"), {})
                            if article_node.get("about", {}).get("@id") != ORIGIN + BASE_PATH + "#app":
                                err(f"{rel}: Vlog article is not connected to the Modii app in JSON-LD")
                            if not article_node.get("keywords"):
                                err(f"{rel}: Vlog article JSON-LD has no keywords")
                            article_links = doc.xpath("//article[contains(@class,'article-body')]//a/@href")
                            for slug in ("hrv-tracker", "recovery-tracker"):
                                if not any(f"/{slug}/" in href for href in article_links):
                                    err(f"{rel}: Vlog article does not link to {slug}")
                if "aggregateRating" in json.dumps(data, ensure_ascii=False):
                    err(f"{rel}: unexpected aggregateRating in JSON-LD")
            except Exception as exc:
                err(f"{rel}: invalid JSON-LD: {exc}")

    for img in doc.xpath("//img"):
        alt = (img.get("alt") or "").strip()
        if not alt:
            err(f"{rel}: image without alt: {img.get('src', '')}")
        if not img.get("width") or not img.get("height"):
            err(f"{rel}: image without width/height: {img.get('src', '')}")
        checked_images += 1

    urls: list[str] = []
    urls += doc.xpath("//a[@href]/@href")
    urls += doc.xpath("//link[@href]/@href")
    urls += doc.xpath("//img[@src]/@src")
    urls += doc.xpath("//script[@src]/@src")
    for srcset in doc.xpath("//source[@srcset]/@srcset | //img[@srcset]/@srcset"):
        for candidate in srcset.split(","):
            candidate = candidate.strip().split(" ")[0]
            if candidate:
                urls.append(candidate)
    for url in urls:
        target, fragment, check = local_target(path, url)
        if not check:
            continue
        checked_links += 1
        if target is None or not target.exists():
            err(f"{rel}: broken internal target {url!r}")
            continue
        if fragment:
            if target not in ids and str(target).endswith(".html"):
                err(f"{rel}: fragment {fragment!r} on non-HTML target {url!r}")
            elif target in ids and fragment not in ids[target]:
                err(f"{rel}: missing fragment #{fragment} in {url!r}")
    for anchor in doc.xpath("//a[@href]"):
        href = anchor.get("href")
        if href.startswith(("http://", "https://")):
            rels = set((anchor.get("rel") or "").split())
            if anchor.get("target") == "_blank" and not {"noopener", "noreferrer"} <= rels:
                err(f"{rel}: external new-tab link without noopener/noreferrer: {href}")

# Modii home should expose its six landing-page links.
home = parsed.get(ROOT / "modii" / "index.html")
if home is not None:
    home_links = " ".join(home.xpath("//a/@href"))
    for slug in (
        "recovery-tracker",
        "hrv-tracker",
        "apple-watch-sleep-tracker",
        "readiness-score",
        "health-trends",
        "daily-health-goals",
        "vlog",
    ):
        if slug not in home_links:
            err(f"home page does not link to {slug}")

# Every app sitemap.
def check_sitemap(spec: dict) -> None:
    sitemap_path = ROOT / spec["sitemap"]
    if not sitemap_path.exists():
        err(f"missing {spec['sitemap']}")
        return
    tree = etree.parse(str(sitemap_path))
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9", "x": "http://www.w3.org/1999/xhtml"}
    urls = tree.findall("s:url", ns)
    expected_count = expected_pages(spec) * len(spec["locales"])
    if len(urls) != expected_count:
        err(f"{spec['sitemap']}: expected {expected_count} URLs, found {len(urls)}")
    seen_locs = set()
    for item in urls:
        loc = item.findtext("s:loc", namespaces=ns)
        seen_locs.add(loc)
        if not loc or not loc.startswith(ORIGIN + spec["base"]):
            err(f"{spec['sitemap']}: URL outside configured base path: {loc}")
            continue
        local = ROOT / unquote(urlsplit(loc).path).lstrip("/")
        if not (local / "index.html").exists():
            err(f"{spec['sitemap']}: URL has no built page: {loc}")
        links = item.findall("x:link", ns)
        if len(links) != len(spec["locales"]) + 1:
            err(f"{spec['sitemap']}: {loc} has {len(links)} alternates, expected {len(spec['locales']) + 1}")
        for link in links:
            href = link.get("href")
            if not href or not href.startswith(ORIGIN + spec["base"]):
                err(f"{spec['sitemap']}: invalid alternate for {loc}: {href}")
    if len(seen_locs) != expected_count:
        err(f"{spec['sitemap']}: expected {expected_count} unique URLs, found {len(seen_locs)}")


check_sitemap(MODII_SPEC)
for spec in APP_SPECS.values():
    check_sitemap(spec)

# Root files.
root_robots = ROOT / "robots.txt"
if not root_robots.exists() or f"Sitemap: {ORIGIN}/sitemap.xml" not in root_robots.read_text(encoding="utf-8"):
    err("robots.txt is missing the sitemap index")
root_index = ROOT / "index.html"
if root_index.exists():
    root_doc = html.fromstring(root_index.read_text(encoding="utf-8"))
    robots = " ".join(root_doc.xpath("//meta[@name='robots']/@content"))
    if "noindex" in robots or "index" not in robots:
        err("portfolio root should be indexable")
    if not root_doc.xpath("//a[contains(@href, '/modii/')]"):
        err("portfolio root does not link to Modii")
    if not root_doc.xpath("//a[@href='/zh-hans/']"):
        err("portfolio root does not link to its Chinese version")
root_sitemap = ROOT / "sitemap.xml"
if not root_sitemap.exists():
    err("missing root sitemap.xml")
else:
    tree = etree.parse(str(root_sitemap))
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    children = tree.findall("s:sitemap", ns)
    child_locs = {child.findtext("s:loc", namespaces=ns) for child in children}
    expected_children = {ORIGIN + "/sitemap-hub.xml", ORIGIN + BASE_PATH + "sitemap.xml"}
    expected_children |= {ORIGIN + spec["base"] + "sitemap.xml" for spec in APP_SPECS.values()}
    if len(children) != len(expected_children) or child_locs != expected_children:
        err(f"root sitemap children should be {sorted(expected_children)}, found {sorted(child_locs)}")

hub_sitemap_path = ROOT / "sitemap-hub.xml"
if not hub_sitemap_path.exists():
    err("missing sitemap-hub.xml")
else:
    tree = etree.parse(str(hub_sitemap_path))
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9", "x": "http://www.w3.org/1999/xhtml"}
    hub_urls = tree.findall("s:url", ns)
    if len(hub_urls) != 2:
        err(f"hub sitemap: expected 2 URLs, found {len(hub_urls)}")
    hub_locs = {item.findtext("s:loc", namespaces=ns) for item in hub_urls}
    if hub_locs != {ORIGIN + "/", ORIGIN + "/zh-hans/"}:
        err(f"hub sitemap has unexpected URLs: {sorted(hub_locs)}")
    for item in hub_urls:
        if len(item.findall("x:link", ns)) != 3:
            err(f"hub sitemap: {item.findtext('s:loc', namespaces=ns)} should have 3 language alternates")

for required in (
    "404.html", "_headers", "_redirects", "sitemap-hub.xml", "assets/hub.css",
    "assets/hub-apps.css", "assets/app.css", "modii/site.webmanifest", "modii/assets/css/site.css",
):
    if not (ROOT / required).exists():
        err(f"missing root file: {required}")
for app_id in APP_SPECS:
    for required in ("site.webmanifest", "assets/theme.css", "assets/icons/icon-192.png",
                     "assets/icons/icon-512.png", "assets/img/og/en.jpg"):
        if not (ROOT / app_id / required).exists():
            err(f"missing {app_id} file: {required}")

# Page count by app and language.
counts_by_app: dict[str, dict[str, int]] = {}
for path in modii_html_files + app_html_files:
    rel = path.relative_to(ROOT).as_posix()
    spec = spec_for(rel)
    if spec is None:
        continue
    locale, _ = locale_and_slug(rel, spec)
    counts_by_app.setdefault(spec["id"], defaultdict(int))
    counts_by_app[spec["id"]][locale] += 1
for app_id, counts in counts_by_app.items():
    spec = ALL_SPECS[app_id]
    expected = {loc: expected_pages(spec) for loc in spec["locales"]}
    if dict(counts) != expected:
        err(f"{app_id}: unexpected per-language page counts: {dict(counts)}")

print(f"Checked {len(html_files)} HTML files, {checked_links} internal links/assets, {checked_images} images, {jsonld_count} JSON-LD blocks.")
print("Pages by app/language: " + ", ".join(
    f"{app_id}={dict(counts)}" for app_id, counts in counts_by_app.items()
))
print("Titles/descriptions are unique within each language.")
if warnings:
    print(f"\n{len(warnings)} non-blocking warnings:")
    for message in warnings:
        print("  -", message)
if errors:
    print(f"\n{len(errors)} ERRORS:")
    for message in errors:
        print("  -", message)
    raise SystemExit(1)
print("\nOK: no broken internal links, missing assets or structural SEO errors.")
