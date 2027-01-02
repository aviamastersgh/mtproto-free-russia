<div align="center">

<!-- LANG_SWITCH_START -->
<div align="center">

### 🇷🇺 Русский

[🇬🇧 English](README.en.md) · [🇸🇦 العربية](README.ar.md) · [🇨🇳 中文](README.zh.md)

</div>
<!-- LANG_SWITCH_END -->

<br/>

<img src="assets/logo/mark.svg" alt="" width="72" height="72">

# Бесплатные прокси для Telegram – рабочие MTProto на сегодня

<sub>Подключение в одно нажатие на телефоне и компьютере. Список проверяется каждые 2 часа.</sub>

<!-- STATS_START -->
<a href="https://raw.githubusercontent.com/aviamastersgh/mtproto-free-russia/main/all_proxies.txt"><img src="https://img.shields.io/badge/Все_прокси-417-4C8BF5?style=for-the-badge&logo=server&logoColor=white" alt="All proxies"/></a>
<a href="https://raw.githubusercontent.com/aviamastersgh/mtproto-free-russia/main/verified_proxies.txt"><img src="https://img.shields.io/badge/Проверенные-373-2ea44f?style=for-the-badge&logo=checkmarx&logoColor=white" alt="Verified proxies"/></a>
<img src="https://img.shields.io/badge/Обновлено-2027_01_02_21%3A00_UTC-f97316?style=for-the-badge&logo=clockify&logoColor=white" alt="Updated"/>
<!-- STATS_END -->

<h3><a href="https://aviamastersgh.github.io/mtproto-free-russia/#proxies">⚡ ПОДКЛЮЧИТЬ ПРОКСИ</a></h3>
<h3><a href="docs/ne-rabotaet.md">🔧 НЕ РАБОТАЕТ?</a></h3>
<h3><a href="https://aviamastersgh.github.io/vpn-free-russia/go/mt-readme/">🚀 НУЖЕН СТАБИЛЬНЫЙ VPN ДЛЯ TELEGRAM, YOUTUBE И САЙТОВ?</a></h3>

</div>

---

## 📑 Содержание

- [Как подключить](#-как-подключить)
- [Инструкции по устройствам](#-инструкции-по-устройствам)
- [Какой файл взять](#-какой-файл-взять)
- [Если не работает](#-если-не-работает)
- [Прокси или VPN](#-прокси-или-vpn)
- [Частые вопросы](#-частые-вопросы)
- [Зеркала](#-зеркала-если-github-не-открывается)
- [Другие наши проекты](#-другие-наши-проекты)

---

## ⚡ Как подключить

1. Откройте [страницу со списком](https://aviamastersgh.github.io/mtproto-free-russia/#proxies) на устройстве, где стоит Telegram.
2. Нажмите **«Подключить»** у любого сервера.
3. Telegram покажет адрес. Нажмите **«Подключить прокси»**.
4. Повторите для двух-трёх серверов: бесплатные часто отключаются, запасной пригодится.

Страница не открывается? Возьмите строку из файла, отправьте её себе в «Избранное» и нажмите там:

```text
https://raw.githubusercontent.com/aviamastersgh/mtproto-free-russia/main/verified_proxies.txt
```

> [!TIP]
> **Кроме Telegram, не открываются YouTube и сайты?** Возьмите [стабильный VPN](https://aviamastersgh.github.io/vpn-free-russia/go/mt-mid/): серверы не нужно искать и менять, подключение через бота в Telegram.
>
> Страница пригодилась? [Поставьте ⭐](https://github.com/aviamastersgh/mtproto-free-russia), чтобы не искать её заново.

---

## 📱 Инструкции по устройствам

| Устройство | Где настройка |
|---|---|
| [Android](docs/android.md) | Настройки → Данные и память → Настройки прокси |
| [iPhone и iPad](docs/iphone.md) | Настройки → Данные и память → Прокси |
| [Windows, macOS, Linux](docs/komputer.md) | Настройки → Продвинутые настройки → Тип соединения |
| Telegram Web | MTProto не поддерживает, нужен VPN |

При ручном вводе выберите тип **MTProto** и перенесите из ссылки три значения: `server`, `port` и `secret`.

---

## 📂 Какой файл взять

| Файл | Что внутри | Когда брать |
|---|---|---|
| [`verified_proxies.txt`](https://raw.githubusercontent.com/aviamastersgh/mtproto-free-russia/main/verified_proxies.txt) | Прокси, которые ответили при проверке | Почти всегда |
| [`all_proxies.txt`](https://raw.githubusercontent.com/aviamastersgh/mtproto-free-russia/main/all_proxies.txt) | Все найденные без повторов | Если из первого ничего не подошло |

Каждая строка – готовая ссылка `tg://proxy?server=…&port=…&secret=…`. Строки с `#` – пояснения.

Скачать в терминале:

```bash
curl -sL https://raw.githubusercontent.com/aviamastersgh/mtproto-free-russia/main/verified_proxies.txt | grep '^tg://' | head -5
```

---

## 🔧 Если не работает

| Что видно | Что сделать |
|---|---|
| «Недоступен» | Взять другой сервер, проверить пять разных |
| «Подключение…» без конца | Скопировать ссылку целиком, вместе с `secret` |
| Работает по Wi-Fi, не работает с мобильного | Взять ключ, который начинается с `ee`, и порт 443 |
| Не грузятся фото | Выбрать сервер с меньшим временем ответа |
| Telegram работает, остальное нет | Прокси тут не поможет, нужен [стабильный VPN](https://aviamastersgh.github.io/vpn-free-russia/go/mt-fix/) |

[Все шесть проверок по порядку](docs/ne-rabotaet.md) · [Что значат dd и ee в ключе](docs/klyuch.md)

---

## ⚖️ Прокси или VPN

MTProto-прокси проводит через другой сервер **только Telegram**. Ставить ничего не нужно, банки и другие приложения он не затрагивает. Если не открываются ещё и сайты или видео, нужен VPN. [Сравнение и три ситуации](docs/proksi-ili-vpn.md).

| | MTProto-прокси | VPN |
|---|---|---|
| Что открывает | Telegram | Все приложения |
| Установка | Одна ссылка | Приложение |
| Звонки в Telegram | Не всегда | Обычно да |

Хотите прокси, о котором никто не знает? [Поставьте свой за 10 минут](https://github.com/aviamastersgh/telegram-proxy-russia).

---

## ❓ Частые вопросы

**Где взять рабочий прокси для Telegram бесплатно?** В [списке на сайте](https://aviamastersgh.github.io/mtproto-free-russia/#proxies): прокси проверяются каждые 2 часа, подключение в одно нажатие.

**Добавил прокси, но Telegram не подключается. Что делать?** Возьмите другой сервер из `verified_proxies.txt`, попробуйте не меньше пяти. Проверьте, что ссылка скопирована целиком, включая `secret`, и обновите список. [Остальные проверки](docs/ne-rabotaet.md).

**Почему прокси работал вчера, а сегодня нет?** Бесплатный сервер могли выключить, перегрузить или заблокировать. Поэтому список обновляется каждые 2 часа: возьмите из него новый.

**Безопасно ли использовать публичные прокси?** Переписку владелец прокси не прочитает: она зашифрована. Он видит ваш IP-адрес и время подключения. [Подробнее](docs/bezopasnost.md).

**Может ли прокси украсть аккаунт Telegram?** Нет. Аккаунты крадут через поддельные страницы входа. Никому не сообщайте код из СМС.

**MTProto-прокси и VPN – это одно и то же?** Нет. Прокси работает только внутри Telegram, VPN – для всего устройства.

**Чем MTProto лучше SOCKS5?** Он создан для Telegram, использует ключ и умеет маскироваться под обычный сайт. SOCKS5 подходит и другим программам, но его легче узнать и заблокировать.

**Что такое «Спонсор прокси» вверху списка чатов?** Канал, который рекламирует владелец сервера. Он исчезнет, если сменить прокси.

**Ускорит ли прокси загрузку видео в Telegram?** Если оператор замедляет Telegram – да. Если медленный сам сервер, возьмите другой с меньшим временем ответа.

**Что делать, если GitHub заблокирован?** Откройте список через зеркало: адреса ниже.

---

## 🌍 Зеркала, если GitHub не открывается

| Зеркало | Проверенные | Все |
|---|---|---|
| Сайт проекта | [Открыть](https://aviamastersgh.github.io/mtproto-free-russia/) | – |
| GitHack, всегда свежий | [Открыть](https://raw.githack.com/aviamastersgh/mtproto-free-russia/main/verified_proxies.txt) | [Открыть](https://raw.githack.com/aviamastersgh/mtproto-free-russia/main/all_proxies.txt) |
| jsDelivr, может отставать на сутки | [Открыть](https://cdn.jsdelivr.net/gh/aviamastersgh/mtproto-free-russia@main/verified_proxies.txt) | [Открыть](https://cdn.jsdelivr.net/gh/aviamastersgh/mtproto-free-russia@main/all_proxies.txt) |

---

## ⚙️ Как собирается список

Каждые 2 часа программа собирает прокси из открытых источников, убирает повторы, проверяет ответ каждого сервера и публикует два файла. Проверка идёт с зарубежного сервера: она показывает, что прокси включён, но не знает вашего оператора.

---

<!-- network:start -->
## 🤝 Партнёры

Если оплатите по этой ссылке, проект получит процент. Цена для вас не меняется.

| Партнёр | Что предлагает |
|---|---|
| [Носок VPN](https://aviamastersgh.github.io/vpn-free-russia/go/mt-partner/) | Платный VPN в Telegram: до 10 устройств, трафик без ограничений, отдельные режимы для YouTube и мобильного интернета |

---

## 🔗 Другие наши проекты

| Проект | Что внутри |
|---|---|
| [Бесплатный VPN для России](https://github.com/aviamastersgh/vpn-free-russia) | Подписка с проверкой серверов каждые 2 часа и инструкции для любых устройств |
| [Happ: скачать и настроить](https://github.com/aviamastersgh/happ-vpn-russia) | Официальные файлы без Google Play, бесплатная подписка, ключи и разбор ошибок |
| [AmneziaVPN: скачать и подключить](https://github.com/aviamastersgh/amnezia-vpn-russia) | Официальные файлы, проверенные ключи каждые 3 часа, свой сервер и расшифровка кодов ошибок |
| [Zapret: установка и ошибки](https://github.com/aviamastersgh/zapret-russia) | Discord и YouTube без VPN на компьютере: выбор стратегии, обновление, удаление, что делать, если не работает |
| [VPN на телевизоре и роутере](https://github.com/aviamastersgh/vpn-tv-router-russia) | Инструкции по маркам: Samsung, LG, Android TV, Keenetic, OpenWrt и другие. Свежие версии программ |
| [Бесплатные прокси HTTP и SOCKS5](https://github.com/aviamastersgh/free-proxy-russia) | Список с проверкой через HTTPS каждые 2 часа, по типам и странам |
| [Нейросети в России](https://github.com/aviamastersgh/free-ai-russia) | Чаты и API, которые работают без VPN, боты, промпты, модели на своём компьютере |
| [Бесплатные LLM API](https://github.com/aviamastersgh/awesome-free-llm-apis-ru) | Где дают бесплатный ключ: модели, лимиты, адреса и примеры кода |
| [n8n на русском](https://github.com/aviamastersgh/n8n-russia) | Готовые схемы автоматизации: Telegram, GigaChat, 1С, ВКонтакте, таблицы и ИИ-агенты |
| [VPN без лишних слов](https://github.com/aviamastersgh/vpn-articles) | Короткие разборы: почему VPN отваливается и что проверить |
| [VLESS и Reality](https://github.com/aviamastersgh/vless-russia) | Как устроена ссылка vless://, какие программы подходят, ошибки и свой сервер |
| [Конфиги по протоколам](https://github.com/aviamastersgh/vpn-configs-russia) | Отдельные файлы VLESS, Trojan, Shadowsocks, VMess и Hysteria2 |
| [VPN с нуля за 7 шагов](https://github.com/aviamastersgh/vpn-guides-russia) | Курс для новичка: от выбора программы до раздельного трафика |
| [Проверка VPN-подписки](https://github.com/aviamastersgh/vpn-tools-russia) | Программа на Python: какие серверы из подписки отвечают с вашего компьютера |
| [Свой прокси для Telegram](https://github.com/aviamastersgh/telegram-proxy-russia) | MTProto и SOCKS5 на своём сервере через Docker |
<!-- network:end -->

---

## ⭐ Сохраните список

Прокси меняются каждый день. Поставьте звезду, чтобы не искать страницу заново.

<p align="center">
<a href="https://github.com/aviamastersgh/mtproto-free-russia"><strong>⭐ Поставить звезду</strong></a>
&nbsp; · &nbsp;
<a href="https://github.com/aviamastersgh/mtproto-free-russia/issues/new/choose"><strong>Сообщить об ошибке</strong></a>
&nbsp; · &nbsp;
<a href="CONTRIBUTING.md"><strong>Как помочь</strong></a>
</p>

## 💙 Поддержать проект
**Проект живёт только на энтузиазме и донатах. Тесты серверов, время на проверку, зеркала, ускорение обновлений — всё это стоит денег и сил.**
Если прокси сегодня выручили — будет очень приятно получить от тебя поддержку ❤️

Самые удобные способы:
- USDT (TRC-20) → ```TLkat7EH1LZ6aZB3nQ3yScJD1a9CSkYV1d```
- Solana (SOL) → ```H8dJ9wJmCzYqBjvPW5fXkA8dTFngmpvLfNvQcn2mJGdS```
- Bitcoin → ```bc1q376tjzk663f3kkrkvtgnqy2p9xat5klk5dytag```
> Даже небольшая сумма от многих людей = стабильные обновления и новые зеркала.
Спасибо! 🙏

Также не забывайте ставить звезду ⭐ и поделитесь с теми, кому нужен бесплатный доступ к Telegram в России.

<a href="https://github.com/aviamastersgh/mtproto-free-russia"><img src="https://img.shields.io/github/stars/aviamastersgh/mtproto-free-russia?style=social" alt="Stars"/></a>

---

## ‼️ Дисклеймер

*Автор не является владельцем, разработчиком или поставщиком перечисленных MTProto-прокси. Репозиторий — независимый информационный агрегатор публично доступных данных.*

*Материал предназначен для граждан тех стран, где эта информация законна, в том числе в исследовательских и образовательных целях.*

*Автор не побуждает и не поощряет использование прокси в целях нарушения законодательства. Ответственность за использование — на пользователе.*

*Используйте прокси только в законных целях: защита личных данных, безопасный удалённый доступ, приватность в сети.*

*Вся информация предоставлена «как есть» без гарантий точности и актуальности.*

<p align="center"><sub>Ссылка на VPN партнёрская: проект получает процент, если вы оплатите.</sub></p>

<p align="center"><a href="LICENSE">MIT</a></p>
