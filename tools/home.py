"""Content of the home page. The lists are refreshed by the project's server every 2 hours, the page is built from them."""
import re
from urllib.parse import parse_qs, urlsplit

from build_site_text import readme_faq

RAW = "https://raw.githubusercontent.com/aviamastersgh/mtproto-free-russia/main/"
SHOW = 40


def kind(secret):
    return "ee, под сайт" if secret.lower().startswith("ee") else "dd" if secret.lower().startswith("dd") else "обычный"


def read(text):
    """Only well formed links get to the page: the list comes from other people's sources."""
    out = []
    for line in text.splitlines():
        q = parse_qs(urlsplit(line.strip()).query) if line.startswith(("tg://proxy?", "https://t.me/proxy?")) else {}
        host, port, secret = (q.get(x, [""])[0] for x in ("server", "port", "secret"))
        if re.fullmatch(r"[A-Za-z0-9.-]{4,80}", host) and port.isdigit() and 0 < int(port) < 65536 and re.fullmatch(r"[A-Za-z0-9_=+/-]{16,300}", secret):
            out.append((host, int(port), secret))
    return out


def home(k):
    text = (k.ROOT / "verified_proxies.txt").read_text(encoding="utf-8")
    m = re.search(r"(\d{4}-\d\d-\d\d) (\d\d:\d\d) UTC", text)
    day, at = (m[1], m[2]) if m else (k.TODAY, "")
    good, every = read(text), read((k.ROOT / "all_proxies.txt").read_text(encoding="utf-8"))
    first = sorted(good, key=lambda p: (not p[2].lower().startswith("ee"), p[1] != 443))[:SHOW]   # the kind that looks like a site goes first
    rows = "".join(f'<tr><td>{i}</td><td><code>{k.E(h)}</code></td><td>{p}</td><td>{kind(s)}</td><td><a class="btn small" href="tg://proxy?server={k.E(h)}&amp;port={p}&amp;secret={k.E(s)}" data-ev="deep_link_attempt-mt.list">Подключить</a></td></tr>' for i, (h, p, s) in enumerate(first, 1))
    table = f'<p>Не подключился первый – нажмите следующий. Сверху серверы, которые похожи на обычный сайт: они чаще проходят у мобильных операторов.</p><div class="t" tabindex="0"><table><thead><tr><th>№</th><th>Сервер</th><th>Порт</th><th>Ключ</th><th></th></tr></thead><tbody>{rows}</tbody></table></div><p><a href="{RAW}verified_proxies.txt">Все проверенные: {len(good)}</a>. <a href="{RAW}all_proxies.txt">Все найденные: {len(every)}</a>.</p>'
    return {
        "title": "Прокси для Telegram бесплатно: рабочие MTProto на сегодня", "h1": "Бесплатные прокси для Telegram",
        "desc": "Рабочие MTProto-прокси для Telegram: подключение в одно нажатие на телефоне и компьютере. Список проверяется каждые 2 часа.",
        "lead": "Нажмите «Подключить» – Telegram откроется сам. Ставить программы и регистрироваться не нужно.",
        "links": [("Подключить прокси", "#proxies"), ("Не работает?", "ne-rabotaet/")],
        "nums": [(len(good), "отвечают"), (len(every), "найдено всего"), ("2 часа", "между проверками"), (f"{k.human(day)}, {at}".strip(", "), "обновлено, UTC")],
        "steps_title": "Как подключить",
        "steps": [("Нажмите «Подключить»", "Выберите любой сервер в [списке](#proxies)."), ("Подтвердите в Telegram", "Приложение покажет адрес сервера. Нажмите «Подключить прокси»."), ("Добавьте запасные", "Повторите для трёх серверов: бесплатные часто отключаются.")],
        "sections": [("proxies", "Проверенные прокси", table)], "faq": readme_faq(k), "data_date": day,
        "llms": [f"Коротко: бесплатные MTProto-прокси для Telegram, {len(good)} отвечают на момент проверки {day} {at} UTC. Подключение: открыть ссылку tg://proxy и подтвердить. Прокси работает только внутри Telegram. Проверка идёт с зарубежного сервера, поэтому у части операторов отдельные серверы могут не открыться."],
        "files": [("Проверенные прокси", RAW + "verified_proxies.txt", "ссылки tg://proxy, по одной в строке, обновление каждые 2 часа"), ("Все прокси", RAW + "all_proxies.txt", "без отбора по ответу")],
        "ld": [{"@type": "HowTo", "name": "Как подключить прокси в Telegram", "step": [{"@type": "HowToStep", "name": n, "text": t} for n, t in (("Нажмите «Подключить»", "Выберите сервер в списке."), ("Подтвердите в Telegram", "Нажмите «Подключить прокси»."), ("Добавьте запасные", "Повторите для трёх серверов."))]},
               {"@type": "Dataset", "name": "MTProto-прокси для Telegram", "description": "Публичные MTProto-прокси, которые ответили при последней проверке. Обновление каждые 2 часа.", "url": k.SITE, "license": "https://opensource.org/license/mit", "isAccessibleForFree": True, "dateModified": day, "creator": {"@type": "Organization", "name": k.CFG["brand"], "url": k.SITE},
                "distribution": [{"@type": "DataDownload", "encodingFormat": "text/plain", "contentUrl": RAW + "verified_proxies.txt"}]}],
    }


def pages(k):
    return ()
