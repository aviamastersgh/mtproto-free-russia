#!/usr/bin/env python3
"""Builds the site (_site/) and llms.txt from docs/, site/site.json and scripts/home.py.

    pip install markdown==3.7 && python3 scripts/build_site.py

A page of docs/ starts with a comment: title, desc, short (menu name), group, date.
"""
import html
import json
import re
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).parent))
import home  # noqa: E402

CFG = json.loads((ROOT / "site" / "site.json").read_text(encoding="utf-8"))
NET = json.loads((ROOT / "site" / "projects.json").read_text(encoding="utf-8"))
OUT, NAME = ROOT / "_site", CFG["repo"]
HOST = "https://aviamastersgh.github.io/"
SITE, GH = f"{HOST}{NAME}/", f"https://github.com/aviamastersgh/{NAME}"
VPN = f"{HOST}vpn-free-russia/go/{CFG['code']}-site/"
E = html.escape
MARK = (ROOT / "assets" / "logo" / "mark.svg").read_text(encoding="utf-8").strip()
TODAY = datetime.now(timezone.utc).strftime("%Y-%m-%d")
MONTHS = "января февраля марта апреля мая июня июля августа сентября октября ноября декабря".split()


def theme():
    """Two colours of the project make the whole palette, light and dark."""
    a, b = CFG["accent"], CFG["accent_dark"]
    return f""":root{{--acc:{a};--on:#fff;--bg:#fff;--soft:color-mix(in srgb,{a} 6%,#fff);--line:color-mix(in srgb,{a} 16%,#dfe3e8);--text:color-mix(in srgb,{a} 12%,#10141b);--mut:color-mix(in srgb,{a} 10%,#556070);color-scheme:light}}
@media(prefers-color-scheme:dark){{:root{{--acc:{b};--on:#0c0f14;--bg:color-mix(in srgb,{a} 5%,#0e1116);--soft:color-mix(in srgb,{a} 12%,#171b22);--line:color-mix(in srgb,{a} 18%,#2b313b);--text:#eceff4;--mut:#a8b1bf;color-scheme:dark}}}}"""


def css(up):
    t = (ROOT / "site" / "site.css").read_text(encoding="utf-8").replace("url(fonts/", f"url({up}fonts/")
    return re.sub(r"\s*([{};,>])\s*", r"\1", re.sub(r"\s+", " ", re.sub(r"/\*.*?\*/", "", theme() + t, flags=re.S))).replace(";}", "}")


def human(day):
    y, m, d = day.split("-")
    return f"{int(d)} {MONTHS[int(m) - 1]} {y}"


def slug(text):
    return re.sub(r"[\s-]+", "-", re.sub(r"[^\w\s-]", "", text.lower())).strip("-")


class Doc:
    def __init__(self, file):
        raw = file.read_text(encoding="utf-8")
        head = re.match(r"<!-- page: (.*?) -->\n", raw)
        if not head:
            raise SystemExit(f"{file.name}: no page comment")
        self.meta = dict(x.split("=", 1) for x in head[1].split(" | "))
        self.file, self.text = file, raw[head.end():].strip()
        self.path, self.title, self.desc = file.stem + "/", self.meta["title"], self.meta["desc"]
        self.short, self.group, self.date = self.meta["short"], self.meta["group"], self.meta["date"]


DOCS = [Doc(f) for f in sorted((ROOT / "docs").glob("*.md")) if f.stem != "README"]
DOCS.sort(key=lambda d: (CFG["groups"].index(d.group), int(d.meta.get("n", 50)), d.short))


def md(text, up=""):
    """Markdown of the repository -> HTML of the site: links between files become links between pages."""
    text = re.sub(r"(?m)^<p><a href=\"\.\./README\.md\">.*$|^<sub>Ссылка на VPN партнёрская.*$", "", text)
    text = re.sub(r"\]\((?:docs/)?([\w-]+)\.md(#[^)]*)?\)", lambda m: f"]({up}{m[1]}/{m[2] or ''})" if any(d.file.stem == m[1] for d in DOCS) else m[0], text)
    text = re.sub(r"https://github\.com/aviamastersgh/(vpn-tv-router-russia|happ-vpn-russia|amnezia-vpn-russia|zapret-russia|n8n-russia|free-proxy-russia|mtproto-free-russia)/blob/main/docs/([\w-]+)\.md", rf"{HOST}\1/\2/", text)
    text = re.sub(r"https://github\.com/aviamastersgh/vpn-free-russia/blob/main/docs/ru/([\w-]+)\.md", rf"{HOST}vpn-free-russia/guides/ru/\1/", text)
    text = re.sub(r"\]\(\.\./README\.md(#[^)]*)?\)", lambda m: f"]({up + CFG.get('anchors', {}).get(m[1], '') or './'})", text)
    out = markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists", "toc", "md_in_html"], extension_configs={"toc": {"slugify": lambda v, s: slug(v)}})
    out = re.sub(r"vpn-free-russia/go/[a-z]+-(?:doc|readme)/", f"vpn-free-russia/go/{CFG['code']}-site/", out)
    out = re.sub(r"<pre>", '<div class="code"><button type="button" class="copy">Скопировать</button><pre tabindex="0">', out).replace("</pre>", "</pre></div>")
    return out.replace("<table>", '<div class="t" tabindex="0"><table>').replace("</table>", "</table></div>")


def faq(text):
    return re.findall(r"^\*\*(.+?\?)\*\* (.+)$", text, re.M)


def plain(x):
    return re.sub(r"\s+", " ", re.sub(r"[`*]|!?\[([^\]]+)\]\([^)]+\)|<[^>]+>", lambda m: m[1] or "", x)).strip()


def faq_ld(pairs):
    return [{"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in pairs]}] if pairs else []


def faq_html(pairs, up=""):
    return '<div class="faq">' + "".join(f"<details><summary>{E(plain(q))}</summary>{md(a, up)}</details>" for q, a in pairs) + "</div>"


def crumbs(path, name):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": CFG["brand"], "item": SITE}, {"@type": "ListItem", "position": 2, "name": name, "item": SITE + path}]}


def vpn_card(spot):
    c = CFG["vpn"]
    return f'<aside class="vpn"><div><b>{E(c["title"])}</b><p>{E(c["text"])}</p></div><a class="btn" href="{VPN}" rel="noopener sponsored" data-ev="bot_outbound-{CFG["code"]}.{spot}">{E(c["button"])}</a></aside>'


def star(spot):
    return f'<a class="btn ghost" href="{GH}" rel="noopener" data-ev="star_intent-{CFG["code"]}.{spot}">Поставить звезду на GitHub</a>'


def network(up):
    rows = "".join(f'<li><a href="{E(p["site"] or p["github"])}"><b>{E(p["name"])}</b><span>{E(p["what"])}</span></a></li>' for p in NET["projects"] if p["repo"] != NAME and p.get("show", True))
    return f'<section class="net"><h2>Другие наши проекты</h2><ul class="cards">{rows}</ul></section>'


def partners():
    rows = "".join(f'<li><a href="{VPN if p["id"] == "nosok" else E(p["url"])}" rel="noopener sponsored" data-ev="bot_outbound-{CFG["code"]}.partners"><b>{E(p["name"])}</b><span>{E(p["what"])}</span></a></li>' for p in NET["partners"])
    return f'<section class="net"><h2>Партнёры</h2><p>Их ссылки помогают нам держать проект бесплатным: с оплаты мы получаем процент.</p><ul class="cards">{rows}</ul></section>'


def layout(path, title, desc, body, ld, *, kind="website", noindex=False):
    up = "../" * path.count("/")
    menu = "".join(f'<a href="{up}{p}">{E(n)}</a>' for n, p in CFG["menu"])
    graph = json.dumps({"@context": "https://schema.org", "@graph": ld}, ensure_ascii=False).replace("</", "<\\/")
    js = (ROOT / "site" / "site.js").read_text(encoding="utf-8").replace("COUNTER", f"https://{CFG['goatcounter']}.goatcounter.com/count")
    verify = "".join(f'<meta name="{k}" content="{E(v)}">' for k, v in CFG.get("verify", {}).items()) if not path else ""
    return f"""<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(title)}</title><meta name="description" content="{E(desc)}"><meta name="robots" content="{'noindex,follow' if noindex else 'max-image-preview:large,max-snippet:-1'}">{verify}<link rel="canonical" href="{SITE}{path}"><link rel="icon" href="{up}mark.svg" type="image/svg+xml"><link rel="alternate" type="text/plain" title="llms.txt" href="{up}llms.txt">
<meta property="og:type" content="{kind}"><meta property="og:site_name" content="{E(CFG['brand'])}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{SITE}{path}"><meta property="og:image" content="{SITE}og.png"><meta property="og:image:width" content="1280"><meta property="og:image:height" content="640"><meta property="og:locale" content="ru_RU"><meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="{up}fonts/onest-cyrillic-400-normal.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="{up}fonts/onest-cyrillic-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<script type="application/ld+json">{graph}</script><style>{css(up)}</style></head><body><a class="skip" href="#main">К содержанию</a>
<header><div class="w"><a class="logo" href="{up or './'}">{MARK}<span>{E(CFG['brand'])}</span></a><nav aria-label="Разделы">{menu}</nav><a class="btn small" href="{GH}" rel="noopener" data-ev="github_outbound-{CFG['code']}.header">GitHub</a></div></header>
<main id="main" class="w">{body}</main>
<footer><div class="w"><p>{E(CFG['footer'])}</p><p><a href="{GH}" rel="noopener">GitHub</a><a href="{GH}/issues" rel="noopener">Сообщить об ошибке</a><a href="{up}vse-stranicy/">Все страницы</a><a href="{HOST}">Все проекты</a><a href="{HOST}vpn-free-russia/privacy/">Конфиденциальность</a></p><p>Ссылки на партнёров помечены. Посещения считаем без файлов cookie.</p></div></footer>
<script>{js}</script></body></html>"""


def toc(body):
    heads = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body)
    return "".join(f'<li><a href="#{i}">{re.sub("<[^>]+>", "", t)}</a></li>' for i, t in heads) if len(heads) > 2 else ""


def doc_page(d, i):
    up = "../"
    pairs = faq(d.text)
    body = md(re.sub(r"(?m)^\*\*(.+?\?)\*\* (.+)$", "", re.sub(r"(?ms)^## Вопросы и ответы.*", "", d.text)) if pairs else d.text, up)
    body = re.sub(r"<h3[^>]*><a href=\"[^\"]*vpn-free-russia/go/[^\"]*\">.*?</a></h3>", "", body)
    first = body.find("<h2")   # the partner card stands after the short answer, before the details
    if d.meta.get("vpn") != "no" and first > 0:
        body = body[:first] + vpn_card("guide") + body[first:]
    if pairs:
        body += '<h2 id="voprosy-i-otvety">Вопросы и ответы</h2>' + faq_html(pairs, up)
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", body, re.S)
    body = body.replace(h1[0], f'{h1[0]}<p class="date">Обновлено {human(d.date)}</p>', 1)
    items = toc(body)
    same = [x for x in DOCS if x is not d and x.group == d.group][:4] or [x for x in DOCS if x is not d][:4]
    more = '<h2>Читайте дальше</h2><ul class="cards">' + "".join(f'<li><a href="{up}{x.path}"><b>{E(x.short)}</b><span>{E(x.desc.split(". ")[0].rstrip(".:"))}</span></a></li>' for x in same) + "</ul>"
    prev, nxt = DOCS[i - 1] if i else None, DOCS[i + 1] if i + 1 < len(DOCS) else None
    step = '<nav class="step" aria-label="Соседние инструкции">' + (f'<a href="{up}{prev.path}"><small>Назад</small>{E(prev.short)}</a>' if prev else "<span></span>") + (f'<a href="{up}{nxt.path}"><small>Дальше</small>{E(nxt.short)}</a>' if nxt else "") + "</nav>"
    side = (f'<nav class="toc" aria-label="На этой странице"><b>На этой странице</b><ol>{items}</ol></nav>' if items else "")
    page = f'<nav class="crumbs" aria-label="Путь"><a href="{up}">{E(CFG["brand"])}</a> / <a href="{up}vse-stranicy/">{E(d.group)}</a></nav><div class="cols"><article>{body}{step}{more}<p class="thanks">Помогло? {star("guide")}</p></article><div class="side">{side}</div></div>'
    ld = [{"@type": "TechArticle", "headline": d.title, "description": d.desc, "url": SITE + d.path, "inLanguage": "ru", "datePublished": d.date, "dateModified": d.date, "image": SITE + "og.png", "author": {"@type": "Organization", "name": CFG["brand"], "url": SITE}, "publisher": {"@type": "Organization", "name": CFG["brand"], "url": SITE}}, crumbs(d.path, d.short), *faq_ld(pairs)]
    return layout(d.path, d.title, d.desc, page, ld, kind="article")


def home_page(h):
    links = "".join(f'<li><a class="btn{" ghost" if i else ""}" href="{E(u)}">{E(t)}</a></li>' for i, (t, u) in enumerate(h["links"]))
    nums = "".join(f"<div><b>{E(str(a))}</b>{E(b)}</div>" for a, b in h["nums"])
    steps = "".join(f"<li><b>{E(a)}</b>{md(b)}</li>" for a, b in h["steps"])
    guides = "".join(f'<h3>{E(g)}</h3><ul class="cards">' + "".join(f'<li><a href="{d.path}"><b>{E(d.short)}</b><span>{E(d.desc.split(". ")[0].rstrip(".:"))}</span></a></li>' for d in DOCS if d.group == g) + "</ul>" for g in CFG["groups"] if any(d.group == g for d in DOCS))
    parts = "".join(f'<section id="{i}"><h2>{E(t)}</h2>{b}</section>' for i, t, b in h["sections"])
    after = "".join(f'<section id="{i}"><h2>{E(t)}</h2>{b}</section>' for i, t, b in h.get("after", []))
    body = f"""<div class="hero"><h1>{E(h['h1'])}</h1><p class="lead">{E(h['lead'])}</p><ul class="go">{links}</ul><div class="nums">{nums}</div></div>
<section id="start"><h2>{E(h['steps_title'])}</h2><ol class="steps">{steps}</ol></section>{vpn_card("home")}{parts}<section id="guides"><h2>Инструкции</h2>{guides}</section>{after}
<section id="faq"><h2>Вопросы и ответы</h2>{faq_html(h['faq'])}</section>{partners()}{network("")}<p class="thanks">Список пригодился? {star("home")}</p>"""
    ld = [{"@type": "WebSite", "@id": SITE + "#site", "name": CFG["brand"], "url": SITE, "inLanguage": "ru", "description": h["desc"]},
          {"@type": "Organization", "name": CFG["brand"], "url": SITE, "logo": SITE + "og.png", "sameAs": [GH]}, *h.get("ld", []), *faq_ld(h["faq"])]
    return layout("", h["title"], h["desc"], body, ld)


def write(path, text):
    f = OUT / path / "index.html" if not path or path.endswith("/") else OUT / path
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(text, encoding="utf-8")


def llms(h, extra):
    """Short file for AI assistants: what the project is, direct answers, where the data is."""
    out = [f"# {CFG['brand']}", "", f"> {h['desc']}", "", *h.get("llms", []), "", "## Данные", "", *(f"- [{t}]({u}): {w}" for t, u, w in h["files"]), "", "## Инструкции", "", *(f"- [{d.title}]({SITE}{d.path}): {d.desc}" for d in DOCS)]
    if extra:
        out += ["", "## Страницы с данными", "", *(f"- [{t}]({SITE}{p})" for p, t in extra)]
    out += ["", "## Ответы на частые вопросы", "", *(f"- **{plain(q)}** {plain(a)}" for q, a in h["faq"]), "", "## Связанные проекты", "", *(f"- [{p['name']}]({p['site'] or p['github']}): {p['what']}" for p in NET["projects"] if p["repo"] != NAME), ""]
    full = "\n".join(out) + "\n" + "\n\n---\n\n".join(f"<!-- {SITE}{d.path} -->\n{d.text}" for d in DOCS) + "\n"
    return "\n".join(out), full


def main():
    shutil.rmtree(OUT, ignore_errors=True)
    OUT.mkdir()
    shutil.copytree(ROOT / "site" / "fonts", OUT / "fonts")
    shutil.copy(ROOT / "assets" / "logo" / "mark.svg", OUT)
    shutil.copy(ROOT / "assets" / "og.png", OUT)
    if (ROOT / "assets" / "schemes").exists():
        shutil.copytree(ROOT / "assets" / "schemes", OUT / "assets" / "schemes")
    (OUT / ".nojekyll").touch()
    kit = sys.modules[__name__]
    h = home.home(kit)
    pages = [("", h["data_date"])]
    write("", home_page(h))
    for i, d in enumerate(DOCS):
        write(d.path, doc_page(d, i))
        pages.append((d.path, d.date))
    extra = []
    for path, title, desc, body, ld, day in home.pages(kit):
        write(path, layout(path, title, desc, body, ld))
        pages.append((path, day))
        extra.append((path, title))
    rows = "".join(f"<h2>{E(g)}</h2><ul class=\"cards\">" + "".join(f'<li><a href="../{d.path}"><b>{E(d.title)}</b><span>{E(d.desc)}</span></a></li>' for d in DOCS if d.group == g) + "</ul>" for g in CFG["groups"] if any(d.group == g for d in DOCS))
    if extra:
        rows += "<h2>Данные</h2><ul class=\"links\">" + "".join(f'<li><a href="../{p}">{E(t)}</a></li>' for p, t in extra) + "</ul>"
    write("vse-stranicy/", layout("vse-stranicy/", f"Все страницы – {CFG['brand']}", f"Все инструкции и списки проекта {CFG['brand']} на одной странице.", f"<h1>Все страницы</h1>{rows}", [crumbs("vse-stranicy/", "Все страницы")]))
    pages.append(("vse-stranicy/", TODAY))
    write("404.html", layout("", "Страница не найдена", "Такой страницы нет.", f'<h1>Такой страницы нет</h1><p class="lead">Возможно, её переименовали.</p><p><a class="btn" href="{SITE}">На главную</a></p>', [], noindex=True))
    f = OUT / "404.html"   # served at any depth, so every address in it is full
    f.write_text(re.sub(r'(href="|url\()(?!https?:|#main)(?:\./)?', lambda m: m[1] + SITE, f.read_text(encoding="utf-8")), encoding="utf-8")
    short, full = llms(h, extra)
    for folder in (OUT, ROOT):
        (folder / "llms.txt").write_text(short, encoding="utf-8")
        (folder / "llms-full.txt").write_text(full, encoding="utf-8")
    (OUT / f"{CFG['indexnow']}.txt").write_text(CFG["indexnow"], encoding="utf-8")
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{SITE}{p}</loc><lastmod>{d}</lastmod></url>" for p, d in pages) + "</urlset>\n", encoding="utf-8")
    check()
    print("pages:", len(pages))


def check():
    """A broken inner link, a missing anchor, a repeated title or an empty description stops the deploy."""
    bad, titles = [], {}
    texts = {f: f.read_text(encoding="utf-8") for f in OUT.rglob("*.html")}
    ids = {f: set(re.findall(r'\bid="([^"]+)"', t)) for f, t in texts.items()}
    for f, t in texts.items():
        name = str(f.relative_to(OUT))
        for link in re.findall(r'href="([^"]+)"', t):
            link = html.unescape(link)
            if re.match(r"[a-z]+:", link):
                continue
            path, _, anchor = link.partition("#")
            x = (f.parent / path).resolve() if path else f
            x = x / "index.html" if x.is_dir() else x
            if not x.is_file() or (anchor and x in ids and anchor not in ids[x]):
                bad.append(f"{name}: {link}")
        if name != "404.html":
            titles.setdefault(re.search(r"<title>(.*?)</title>", t)[1], []).append(name)
            if len(re.findall(r"<h1", t)) != 1:
                bad.append(f"{name}: h1")
            if len(re.search(r'name="description" content="([^"]*)"', t)[1]) < 40:
                bad.append(f"{name}: description")
    bad += [f"same title: {v}" for v in titles.values() if len(v) > 1]
    if bad:
        raise SystemExit("\n".join(bad[:40]))


if __name__ == "__main__":
    main()
