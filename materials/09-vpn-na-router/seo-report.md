# Отчёт по SEO-ТЗ

Это измерения итогового файла и суждения независимого ревьюера. Совпадение слов само по себе не доказывает смысловую реализацию.

SHA-256 текста: `047b4f37439a39dde10eddb7342c614b8380b8aeb6bf666207518ebc30d8cdf7`.

Единицы исходника: source_item_count=3932, semantic_item_count=1999, context_item_count=1933, classified_source_item_count=3925, classified_item_count=1999, coverage_complete=True.
source_item_count включает семантические и контекстные элементы; context_item_count не задаёт обязанность вставлять их в текст.

coverage_complete относится к классификации исходных ID, а не к реализации всех строк в статье. Ниже измеряются только выбранные фразы и авторские реализации; исключения приведены отдельно.

| Зона | Элементов | Машинных совпадений | Остатков закрыто по смыслу | Пропущено | Не проверено |
| --- | ---: | ---: | ---: | ---: | ---: |
| A | 26 | 0 | 0 | 0 | 0 |
| BODY | 429 | 95 | 53 | 0 | 0 |
| H | 44 | 0 | 0 | 0 | 0 |
| H1 | 2 | 0 | 0 | 0 | 0 |
| MEDIA | 45 | 0 | 0 | 0 | 0 |
| T | 2 | 0 | 0 | 0 | 0 |
| TXT | 137 | 0 | 0 | 0 | 0 |
| UI | 25 | 0 | 0 | 0 | 0 |

## Учёт всех исходных зон

| Исходная зона | Элементов | Принято | Исключено | Неопределённо | Не классифицировано |
| --- | ---: | ---: | ---: | ---: | ---: |
| A | 272 | 26 | 245 | 1 | 0 |
| BODY | 1999 | 352 | 1636 | 11 | 0 |
| CONTEXT | 29 | 0 | 22 | 0 | 7 |
| H | 272 | 44 | 226 | 2 | 0 |
| H1 | 272 | 2 | 270 | 0 | 0 |
| MEDIA | 272 | 45 | 225 | 2 | 0 |
| T | 272 | 2 | 270 | 0 | 0 |
| TXT | 272 | 137 | 130 | 5 | 0 |
| UI | 272 | 25 | 246 | 1 | 0 |
- CONTEXT: rejected, 20 исходных ID. SERP/competitor context atom (URL or weighted-volume row). Context only: not a prose obligation.
- CONTEXT: rejected, 2 исходных ID. The analyzed user page (3set.tech homepage; its blitz-sheet row is literally labelled «blitz row 9») is excluded from the competitor set. It is the baseline page, not an obligation and not a competitor to imitate.
- CONTEXT: rejected, 1430 исходных ID. BAR priority=low (zonal importance <= 28.8) and not claimed by any concept: generic glue, UI/URL/boilerplate debris and low-priority zone copies of accepted topics. They are not prose obligations; exact-ID exceptions in concepts override this selector.
- MEDIA: rejected, 200 исходных ID. BAR priority=low (zonal importance <= 28.8) and not claimed by any concept: generic glue, UI/URL/boilerplate debris and low-priority zone copies of accepted topics. They are not prose obligations; exact-ID exceptions in concepts override this selector.
- T: rejected, 270 исходных ID. BAR priority=low (zonal importance <= 28.8) and not claimed by any concept: generic glue, UI/URL/boilerplate debris and low-priority zone copies of accepted topics. They are not prose obligations; exact-ID exceptions in concepts override this selector.
- H1: rejected, 270 исходных ID. BAR priority=low (zonal importance <= 28.8) and not claimed by any concept: generic glue, UI/URL/boilerplate debris and low-priority zone copies of accepted topics. They are not prose obligations; exact-ID exceptions in concepts override this selector.
- H: rejected, 186 исходных ID. BAR priority=low (zonal importance <= 28.8) and not claimed by any concept: generic glue, UI/URL/boilerplate debris and low-priority zone copies of accepted topics. They are not prose obligations; exact-ID exceptions in concepts override this selector.
- A: rejected, 220 исходных ID. BAR priority=low (zonal importance <= 28.8) and not claimed by any concept: generic glue, UI/URL/boilerplate debris and low-priority zone copies of accepted topics. They are not prose obligations; exact-ID exceptions in concepts override this selector.
- UI: rejected, 224 исходных ID. BAR priority=low (zonal importance <= 28.8) and not claimed by any concept: generic glue, UI/URL/boilerplate debris and low-priority zone copies of accepted topics. They are not prose obligations; exact-ID exceptions in concepts override this selector.
- TXT: rejected, 60 исходных ID. BAR priority=low (zonal importance <= 28.8) and not claimed by any concept: generic glue, UI/URL/boilerplate debris and low-priority zone copies of accepted topics. They are not prose obligations; exact-ID exceptions in concepts override this selector.
- CONTEXT: rejected, 65 исходных ID. Generic connective or boilerplate lemma that Russian grammar supplies naturally; no standalone reader concept.
- MEDIA: rejected, 11 исходных ID. Generic connective or boilerplate lemma that Russian grammar supplies naturally; no standalone reader concept.
- UI: rejected, 11 исходных ID. Generic connective or boilerplate lemma that Russian grammar supplies naturally; no standalone reader concept.
- H: rejected, 17 исходных ID. Generic connective or boilerplate lemma that Russian grammar supplies naturally; no standalone reader concept.
- CONTEXT: rejected, 67 исходных ID. Off-topic router features, marketing or site boilerplate (video, video surveillance, cloud, shop, legal pages, article meta). It would expand the assignment beyond VPN on a router.
- A: rejected, 11 исходных ID. Off-topic router features, marketing or site boilerplate (video, video surveillance, cloud, shop, legal pages, article meta). It would expand the assignment beyond VPN on a router.
- CONTEXT: rejected, 25 исходных ID. Interface chrome, article meta-navigation or generic UI verbs (menu/search/close/toggle/breadcrumb/share/views/TOC). Not a topic concept.
- TXT: rejected, 10 исходных ID. Interface chrome, article meta-navigation or generic UI verbs (menu/search/close/toggle/breadcrumb/share/views/TOC). Not a topic concept.
- H: rejected, 12 исходных ID. Off-topic router features, marketing or site boilerplate (video, video surveillance, cloud, shop, legal pages, article meta). It would expand the assignment beyond VPN on a router.
- MEDIA: rejected, 11 исходных ID. Off-topic router features, marketing or site boilerplate (video, video surveillance, cloud, shop, legal pages, article meta). It would expand the assignment beyond VPN on a router.
- CONTEXT: rejected, 26 исходных ID. Competitor router brands, model suffixes and vendor feature names (ASUS, TP-Link, Xiaomi, Huawei, Netcraze, Archer, AX3000, Giga, Ultra, Pro, Fusion). The user's supported scope is Keenetic, MikroTik, OpenWrt; these rows are context only, never obligations.
- H: rejected, 6 исходных ID. Competitor router brands, model suffixes and vendor feature names (ASUS, TP-Link, Xiaomi, Huawei, Netcraze, Archer, AX3000, Giga, Ultra, Pro, Fusion). The user's supported scope is Keenetic, MikroTik, OpenWrt; these rows are context only, never obligations.
- H: rejected, 4 исходных ID. Interface chrome, article meta-navigation or generic UI verbs (menu/search/close/toggle/breadcrumb/share/views/TOC). Not a topic concept.
- UI: rejected, 3 исходных ID. Interface chrome, article meta-navigation or generic UI verbs (menu/search/close/toggle/breadcrumb/share/views/TOC). Not a topic concept.
- MEDIA: rejected, 1 исходных ID. Competitor router brands, model suffixes and vendor feature names (ASUS, TP-Link, Xiaomi, Huawei, Netcraze, Archer, AX3000, Giga, Ultra, Pro, Fusion). The user's supported scope is Keenetic, MikroTik, OpenWrt; these rows are context only, never obligations.
- A: rejected, 9 исходных ID. Generic connective or boilerplate lemma that Russian grammar supplies naturally; no standalone reader concept.
- UI: rejected, 6 исходных ID. Off-topic router features, marketing or site boilerplate (video, video surveillance, cloud, shop, legal pages, article meta). It would expand the assignment beyond VPN on a router.
- CONTEXT: rejected, 13 исходных ID. URL, domain or protocol-string debris (com/ru/net/http/https/github/tplinkwifi/mail and domain-shaped phrases). Not reader language.
- TXT: rejected, 8 исходных ID. URL, domain or protocol-string debris (com/ru/net/http/https/github/tplinkwifi/mail and domain-shaped phrases). Not reader language.
- TXT: rejected, 26 исходных ID. Off-topic router features, marketing or site boilerplate (video, video surveillance, cloud, shop, legal pages, article meta). It would expand the assignment beyond VPN on a router.
- CONTEXT: uncertain, 1 исходных ID. AmneziaWG is a WireGuard fork; no supplied source confirms 3set or the target routers support it. Use only if the router firmware documentation says so.
- TXT: uncertain, 1 исходных ID. AmneziaWG is a WireGuard fork; no supplied source confirms 3set or the target routers support it. Use only if the router firmware documentation says so.
- TXT: rejected, 16 исходных ID. Generic connective or boilerplate lemma that Russian grammar supplies naturally; no standalone reader concept.
- CONTEXT: uncertain, 3 исходных ID. Сертификат may mean the router admin HTTPS certificate (a real warning source) or generic SSL boilerplate. Decide from the actual troubleshooting context.
- TXT: uncertain, 1 исходных ID. Сертификат may mean the router admin HTTPS certificate (a real warning source) or generic SSL boilerplate. Decide from the actual troubleshooting context.
- A: uncertain, 1 исходных ID. Сертификат may mean the router admin HTTPS certificate (a real warning source) or generic SSL boilerplate. Decide from the actual troubleshooting context.
- MEDIA: uncertain, 1 исходных ID. Сертификат may mean the router admin HTTPS certificate (a real warning source) or generic SSL boilerplate. Decide from the actual troubleshooting context.
- A: rejected, 4 исходных ID. Interface chrome, article meta-navigation or generic UI verbs (menu/search/close/toggle/breadcrumb/share/views/TOC). Not a topic concept.
- MEDIA: rejected, 1 исходных ID. Interface chrome, article meta-navigation or generic UI verbs (menu/search/close/toggle/breadcrumb/share/views/TOC). Not a topic concept.
- CONTEXT: rejected, 3 исходных ID. Client-OS-specific vocabulary (Android, Apple, Windows). The assignment is router-side setup, not per-OS VPN apps.
- TXT: rejected, 3 исходных ID. Client-OS-specific vocabulary (Android, Apple, Windows). The assignment is router-side setup, not per-OS VPN apps.
- CONTEXT: uncertain, 2 исходных ID. The token mac is ambiguous: MAC-адрес (relevant to device diagnostics) or Apple Mac (out of scope). Resolve only from real router context.
- TXT: uncertain, 1 исходных ID. The token mac is ambiguous: MAC-адрес (relevant to device diagnostics) or Apple Mac (out of scope). Resolve only from real router context.
- MEDIA: uncertain, 1 исходных ID. The token mac is ambiguous: MAC-адрес (relevant to device diagnostics) or Apple Mac (out of scope). Resolve only from real router context.
- CONTEXT: uncertain, 2 исходных ID. Раздельная most likely comes from раздельная маршрутизация (split routing), but only the adjective is supplied. Mention only if the routing topic is developed.
- H: uncertain, 1 исходных ID. Раздельная most likely comes from раздельная маршрутизация (split routing), but only the adjective is supplied. Mention only if the routing topic is developed.
- TXT: uncertain, 1 исходных ID. Раздельная most likely comes from раздельная маршрутизация (split routing), but only the adjective is supplied. Mention only if the routing topic is developed.
- TXT: rejected, 6 исходных ID. Competitor router brands, model suffixes and vendor feature names (ASUS, TP-Link, Xiaomi, Huawei, Netcraze, Archer, AX3000, Giga, Ultra, Pro, Fusion). The user's supported scope is Keenetic, MikroTik, OpenWrt; these rows are context only, never obligations.
- UI: rejected, 2 исходных ID. Competitor router brands, model suffixes and vendor feature names (ASUS, TP-Link, Xiaomi, Huawei, Netcraze, Archer, AX3000, Giga, Ultra, Pro, Fusion). The user's supported scope is Keenetic, MikroTik, OpenWrt; these rows are context only, never obligations.
- MEDIA: rejected, 1 исходных ID. URL, domain or protocol-string debris (com/ru/net/http/https/github/tplinkwifi/mail and domain-shaped phrases). Not reader language.
- A: rejected, 1 исходных ID. Competitor router brands, model suffixes and vendor feature names (ASUS, TP-Link, Xiaomi, Huawei, Netcraze, Archer, AX3000, Giga, Ultra, Pro, Fusion). The user's supported scope is Keenetic, MikroTik, OpenWrt; these rows are context only, never obligations.
- CONTEXT: uncertain, 3 исходных ID. Smart may refer to Smart TV (the user's TV-without-apps case) or a vendor model suffix. No stable meaning as a standalone token.
- H: uncertain, 1 исходных ID. Smart may refer to Smart TV (the user's TV-without-apps case) or a vendor model suffix. No stable meaning as a standalone token.
- TXT: uncertain, 1 исходных ID. Smart may refer to Smart TV (the user's TV-without-apps case) or a vendor model suffix. No stable meaning as a standalone token.
- UI: uncertain, 1 исходных ID. Smart may refer to Smart TV (the user's TV-without-apps case) or a vendor model suffix. No stable meaning as a standalone token.
- CONTEXT: rejected, 2 исходных ID. Zapret is a DPI-bypass utility, adjacent to but not the VPN topic; mentioning it would expand the assignment.
- H: rejected, 1 исходных ID. Zapret is a DPI-bypass utility, adjacent to but not the VPN topic; mentioning it would expand the assignment.
- TXT: rejected, 1 исходных ID. Zapret is a DPI-bypass utility, adjacent to but not the VPN topic; mentioning it would expand the assignment.
- CONTEXT: unclassified, 7 исходных ID. Причина не указана.
- CONTEXT: rejected, 5 исходных ID. Broken or partial extraction fragment that does not carry a complete reader meaning.

Рекомендованные частоты не превращены в обязательную плотность. Обязательные количества и их фактические значения, метод сопоставления каждой фразы и точные ID доступны в [машинной таблице](seo-coverage.json).

Потерянных защит: 0. Проверка суждений по текущему тексту: да. Ошибок формата суждений: 0.

## Остатки и решения

- vpn_core — covered_by_meaning: vpn server [BODY]; vpn client [BODY]; удаленного доступа [BODY]; функцию vpn [BODY]; использовать vpn [BODY]; включением vpn [BODY]; использовать VPN [BODY]. «VPN, или виртуальная частная сеть (ВПН), шифрует соединение между устройством и сервером сервиса»; «Различайте стороны подключения: сервис предоставляет VPN-сервер, а роутер выступает VPN-клиентом»; «Нет интернета после включения VPN»; «Используйте VPN в законных целях».
- router_device — covered_by_meaning: настройки роутера [BODY]; адрес роутера [BODY]; страница настроек [BODY]. «Войдите в веб-интерфейс роутера как администратор»; «Адрес входа и учётные данные зависят от платформы»; «названия пунктов в прошивках различаются»; «веб-интерфейсе маршрутизатора».
- supported_platforms — covered_by_meaning: роутере keenetic [BODY]; некоторые модели [BODY]; роутер Keenetic [BODY]; поддерживаемые модели [BODY]. «3set поддерживает три платформы: Keenetic, MikroTik и OpenWrt»; «Конкретные модели внутри платформ различаются, их списки ведут производители»; «если вашей модели среди них не оказалось, поддержку обещать нельзя».
- vpn_protocols — covered_by_meaning: выбор протокола [BODY]. Заголовок «Какой протокол выбрать»; «Для роутера выбирайте WireGuard как основной протокол».
- protocol_alternatives — covered_by_meaning: настроить openvpn [BODY]; конфигурации openvpn [BODY]; файл конфигурации openvpn [BODY]; другие протоколы [BODY]. «Прошивка может предлагать и другие клиенты: OpenVPN, L2TP, PPTP, SSTP, IKEv2. Это альтернативы конкретной прошивки, а не обещанный список возможностей 3set»; «Сервис не обязан выдавать конфигурацию под каждую из них». Концепт объявлен как optional_illustrative_examples: OpenVPN назван, но пошаговая настройка OpenVPN не требуется.
- connection_profile — covered_by_meaning: введите имя [BODY]; удалённому серверу [BODY]. «Типичный набор параметров: адрес сервера и доменное имя; номер порта; имя пользователя и пароль; файл конфигурации»; «введите данные из конфигурации: ключ, адрес сервера, порт, при необходимости DNS».
- home_network — covered_by_meaning: всем устройствам [BODY]; сетевое оборудование [BODY]; внутренней сети [BODY]; выберите устройства [BODY]; локальной сети [BODY]; ваше устройство [BODY]; локальная сеть [BODY]; все устройства [BODY]. «один туннель обслуживает всю домашнюю сеть, включая телевизор»; «Туннель работает одинаково для Wi-Fi и кабельных устройств»; «Повторите проверку с двух устройств, например с телефона по Wi-Fi и компьютера по кабелю, и отдельно проверьте телевизор»; «устройство в основной LAN, а не в гостевой сети».
- setup_workflow — covered_by_meaning: настройка vpn [BODY]; вкладку vpn [BODY]; вкладку vpn client [BODY]; нажмите кнопку [BODY]; выберите тип [BODY]; настройка vpn клиента [BODY]; странице настроек [BODY]; адресной строке [BODY]; откройте веб-интерфейс [BODY]; перейдите в раздел VPN [BODY]; выберите тип подключения [BODY]. «Войдите в веб-интерфейс роутера как администратор»; «Найдите раздел VPN или WireGuard»; «Создайте подключение и введите данные из конфигурации»; «Сохраните настройки и включите подключение».
- verification — covered_by_meaning: тест скорости [BODY]; скорость wi fi [BODY]. «Внешний IP. Откройте сервис проверки IP, например api.ipify.org»; «DNS. Сайты должны открываться по доменному имени»; «Скорость и пинг. Замерьте до и после»; «Статус соединения... handshake».
- security_access — covered_by_meaning: заблокированные ресурсы [BODY]; доступ к ресурсам [BODY]. «обхода любых блокировок: VPN-сервисы в России блокируются, а WireGuard не маскирует трафик от анализа»; «полной анонимности: туннель шифрует трафик до VPN-сервера, но не скрывает вас от сайтов и аккаунтов».
- troubleshooting — covered_by_meaning: работает впн [BODY]. «Сначала определите уровень проблемы: работает ли интернет без VPN, поднимается ли туннель, проходит ли трафик»; «Статус может показывать «подключено», а сайты не открываться».
- support_service — covered_by_meaning: обратитесь в поддержку [BODY]; купить подписку [BODY]. «Что собрать перед обращением в поддержку»; «Каналы 3set: support@3set.online, Telegram @threeSet_bot и чат на сайте»; «Оформить подписку можно на https://dash.3set.online/signup».

## Метод

Visible publication units; metadata, body and UI zones are distinct. Morphological matching stays within each unit. URLs, scripts, styles and service reports do not add article coverage.
A lexical match is not proof of meaning or truth. Residual judgments are copied from the independent current-content review. Missing or ambiguous judgments remain unverified. Source deltas are advisory unless numeric_required was explicitly accepted.
