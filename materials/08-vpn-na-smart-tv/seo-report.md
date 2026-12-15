# Отчёт по SEO-ТЗ

Это измерения итогового файла и суждения независимого ревьюера. Совпадение слов само по себе не доказывает смысловую реализацию.

SHA-256 текста: `dcbb82d3f21cd684d10f77eb4c783e453778097954192c899868a006246fd4e2`.

Единицы исходника: source_item_count=4491, semantic_item_count=2256, context_item_count=2235, classified_source_item_count=4484, classified_item_count=2256, coverage_complete=True.
source_item_count включает семантические и контекстные элементы; context_item_count не задаёт обязанность вставлять их в текст.

coverage_complete относится к классификации исходных ID, а не к реализации всех строк в статье. Ниже измеряются только выбранные фразы и авторские реализации; исключения приведены отдельно.

| Зона | Элементов | Машинных совпадений | Остатков закрыто по смыслу | Пропущено | Не проверено |
| --- | ---: | ---: | ---: | ---: | ---: |
| A | 156 | 0 | 0 | 0 | 0 |
| BODY | 1281 | 118 | 66 | 5 | 0 |
| H | 156 | 0 | 0 | 0 | 0 |
| H1 | 156 | 0 | 0 | 0 | 0 |
| MEDIA | 156 | 0 | 0 | 0 | 0 |
| T | 156 | 0 | 0 | 0 | 0 |
| TXT | 156 | 0 | 0 | 0 | 0 |
| UI | 156 | 0 | 0 | 0 | 0 |

## Учёт всех исходных зон

| Исходная зона | Элементов | Принято | Исключено | Неопределённо | Не классифицировано |
| --- | ---: | ---: | ---: | ---: | ---: |
| A | 314 | 156 | 155 | 3 | 0 |
| BODY | 2256 | 1144 | 1091 | 21 | 0 |
| CONTEXT | 37 | 0 | 30 | 0 | 7 |
| H | 314 | 156 | 155 | 3 | 0 |
| H1 | 314 | 156 | 155 | 3 | 0 |
| MEDIA | 314 | 156 | 155 | 3 | 0 |
| T | 314 | 156 | 155 | 3 | 0 |
| TXT | 314 | 156 | 155 | 3 | 0 |
| UI | 314 | 156 | 155 | 3 | 0 |
- CONTEXT: rejected, 15 исходных ID. Competitor URLs are SERP context only. They are not obligations and must not be published in the article.
- CONTEXT: rejected, 15 исходных ID. Analyzed competitor volumes are weighting context for the SERP. The two exclude_user_page rows identify 3set.tech's own baseline page, not the target article; no prose obligation follows.
- CONTEXT: rejected, 70 исходных ID. Commercial puffery and competitor marketing (best, popular, premium, pro, plus, ultra, views, subscribe, reviews, ads). Not supported by project evidence and reviews must not be invented.
- T: rejected, 10 исходных ID. Commercial puffery and competitor marketing (best, popular, premium, pro, plus, ultra, views, subscribe, reviews, ads). Not supported by project evidence and reviews must not be invented.
- H1: rejected, 10 исходных ID. Commercial puffery and competitor marketing (best, popular, premium, pro, plus, ultra, views, subscribe, reviews, ads). Not supported by project evidence and reviews must not be invented.
- H: rejected, 10 исходных ID. Commercial puffery and competitor marketing (best, popular, premium, pro, plus, ultra, views, subscribe, reviews, ads). Not supported by project evidence and reviews must not be invented.
- TXT: rejected, 10 исходных ID. Commercial puffery and competitor marketing (best, popular, premium, pro, plus, ultra, views, subscribe, reviews, ads). Not supported by project evidence and reviews must not be invented.
- A: rejected, 10 исходных ID. Commercial puffery and competitor marketing (best, popular, premium, pro, plus, ultra, views, subscribe, reviews, ads). Not supported by project evidence and reviews must not be invented.
- MEDIA: rejected, 10 исходных ID. Commercial puffery and competitor marketing (best, popular, premium, pro, plus, ultra, views, subscribe, reviews, ads). Not supported by project evidence and reviews must not be invented.
- UI: rejected, 10 исходных ID. Commercial puffery and competitor marketing (best, popular, premium, pro, plus, ultra, views, subscribe, reviews, ads). Not supported by project evidence and reviews must not be invented.
- CONTEXT: rejected, 791 исходных ID. Generic function words / connectives with no distinct reader concept. Natural Russian prose uses them without an SEO obligation, so they are not retained as concepts.
- T: rejected, 113 исходных ID. Generic function words / connectives with no distinct reader concept. Natural Russian prose uses them without an SEO obligation, so they are not retained as concepts.
- H1: rejected, 113 исходных ID. Generic function words / connectives with no distinct reader concept. Natural Russian prose uses them without an SEO obligation, so they are not retained as concepts.
- H: rejected, 113 исходных ID. Generic function words / connectives with no distinct reader concept. Natural Russian prose uses them without an SEO obligation, so they are not retained as concepts.
- TXT: rejected, 113 исходных ID. Generic function words / connectives with no distinct reader concept. Natural Russian prose uses them without an SEO obligation, so they are not retained as concepts.
- A: rejected, 113 исходных ID. Generic function words / connectives with no distinct reader concept. Natural Russian prose uses them without an SEO obligation, so they are not retained as concepts.
- MEDIA: rejected, 113 исходных ID. Generic function words / connectives with no distinct reader concept. Natural Russian prose uses them without an SEO obligation, so they are not retained as concepts.
- UI: rejected, 113 исходных ID. Generic function words / connectives with no distinct reader concept. Natural Russian prose uses them without an SEO obligation, so they are not retained as concepts.
- CONTEXT: rejected, 105 исходных ID. Broken fragments, split lemmas, spec tokens and platform version numbers with no standalone meaning (e.g. 1g, 2g, 3g, 4.4, 6.0, ai, arm, cli, os, www, com, ru).
- T: rejected, 15 исходных ID. Broken fragments, split lemmas, spec tokens and platform version numbers with no standalone meaning (e.g. 1g, 2g, 3g, 4.4, 6.0, ai, arm, cli, os, www, com, ru).
- H1: rejected, 15 исходных ID. Broken fragments, split lemmas, spec tokens and platform version numbers with no standalone meaning (e.g. 1g, 2g, 3g, 4.4, 6.0, ai, arm, cli, os, www, com, ru).
- H: rejected, 15 исходных ID. Broken fragments, split lemmas, spec tokens and platform version numbers with no standalone meaning (e.g. 1g, 2g, 3g, 4.4, 6.0, ai, arm, cli, os, www, com, ru).
- TXT: rejected, 15 исходных ID. Broken fragments, split lemmas, spec tokens and platform version numbers with no standalone meaning (e.g. 1g, 2g, 3g, 4.4, 6.0, ai, arm, cli, os, www, com, ru).
- A: rejected, 15 исходных ID. Broken fragments, split lemmas, spec tokens and platform version numbers with no standalone meaning (e.g. 1g, 2g, 3g, 4.4, 6.0, ai, arm, cli, os, www, com, ru).
- MEDIA: rejected, 15 исходных ID. Broken fragments, split lemmas, spec tokens and platform version numbers with no standalone meaning (e.g. 1g, 2g, 3g, 4.4, 6.0, ai, arm, cli, os, www, com, ru).
- UI: rejected, 15 исходных ID. Broken fragments, split lemmas, spec tokens and platform version numbers with no standalone meaning (e.g. 1g, 2g, 3g, 4.4, 6.0, ai, arm, cli, os, www, com, ru).
- CONTEXT: rejected, 72 исходных ID. Off-topic competitor content: PC/laptop VPN setup (Windows, macOS, Linux, SSH, computer), games, news/market/ads, and WhatsApp. Outside the Smart TV article scope; router admin is covered by router-level items.
- T: rejected, 10 исходных ID. Off-topic competitor content: PC/laptop VPN setup (Windows, macOS, Linux, SSH, computer), games, news/market/ads, and WhatsApp. Outside the Smart TV article scope; router admin is covered by router-level items.
- H1: rejected, 10 исходных ID. Off-topic competitor content: PC/laptop VPN setup (Windows, macOS, Linux, SSH, computer), games, news/market/ads, and WhatsApp. Outside the Smart TV article scope; router admin is covered by router-level items.
- H: rejected, 10 исходных ID. Off-topic competitor content: PC/laptop VPN setup (Windows, macOS, Linux, SSH, computer), games, news/market/ads, and WhatsApp. Outside the Smart TV article scope; router admin is covered by router-level items.
- TXT: rejected, 10 исходных ID. Off-topic competitor content: PC/laptop VPN setup (Windows, macOS, Linux, SSH, computer), games, news/market/ads, and WhatsApp. Outside the Smart TV article scope; router admin is covered by router-level items.
- A: rejected, 10 исходных ID. Off-topic competitor content: PC/laptop VPN setup (Windows, macOS, Linux, SSH, computer), games, news/market/ads, and WhatsApp. Outside the Smart TV article scope; router admin is covered by router-level items.
- MEDIA: rejected, 10 исходных ID. Off-topic competitor content: PC/laptop VPN setup (Windows, macOS, Linux, SSH, computer), games, news/market/ads, and WhatsApp. Outside the Smart TV article scope; router admin is covered by router-level items.
- UI: rejected, 10 исходных ID. Off-topic competitor content: PC/laptop VPN setup (Windows, macOS, Linux, SSH, computer), games, news/market/ads, and WhatsApp. Outside the Smart TV article scope; router admin is covered by router-level items.
- CONTEXT: uncertain, 7 исходных ID. Ambiguous between screen resolution and app permission.
- T: uncertain, 1 исходных ID. Ambiguous between screen resolution and app permission.
- H1: uncertain, 1 исходных ID. Ambiguous between screen resolution and app permission.
- H: uncertain, 1 исходных ID. Ambiguous between screen resolution and app permission.
- TXT: uncertain, 1 исходных ID. Ambiguous between screen resolution and app permission.
- A: uncertain, 1 исходных ID. Ambiguous between screen resolution and app permission.
- MEDIA: uncertain, 1 исходных ID. Ambiguous between screen resolution and app permission.
- UI: uncertain, 1 исходных ID. Ambiguous between screen resolution and app permission.
- CONTEXT: uncertain, 7 исходных ID. Ambiguous between a TV channel and a Telegram/support channel.
- T: uncertain, 1 исходных ID. Ambiguous between a TV channel and a Telegram/support channel.
- H1: uncertain, 1 исходных ID. Ambiguous between a TV channel and a Telegram/support channel.
- H: uncertain, 1 исходных ID. Ambiguous between a TV channel and a Telegram/support channel.
- TXT: uncertain, 1 исходных ID. Ambiguous between a TV channel and a Telegram/support channel.
- A: uncertain, 1 исходных ID. Ambiguous between a TV channel and a Telegram/support channel.
- MEDIA: uncertain, 1 исходных ID. Ambiguous between a TV channel and a Telegram/support channel.
- UI: uncertain, 1 исходных ID. Ambiguous between a TV channel and a Telegram/support channel.
- CONTEXT: uncertain, 7 исходных ID. Ambiguous: 'карта памяти' (USB/SD installation) or 'карты' as a maps service. The projection gives no row context.
- T: uncertain, 1 исходных ID. Ambiguous: 'карта памяти' (USB/SD installation) or 'карты' as a maps service. The projection gives no row context.
- H1: uncertain, 1 исходных ID. Ambiguous: 'карта памяти' (USB/SD installation) or 'карты' as a maps service. The projection gives no row context.
- H: uncertain, 1 исходных ID. Ambiguous: 'карта памяти' (USB/SD installation) or 'карты' as a maps service. The projection gives no row context.
- TXT: uncertain, 1 исходных ID. Ambiguous: 'карта памяти' (USB/SD installation) or 'карты' as a maps service. The projection gives no row context.
- A: uncertain, 1 исходных ID. Ambiguous: 'карта памяти' (USB/SD installation) or 'карты' as a maps service. The projection gives no row context.
- MEDIA: uncertain, 1 исходных ID. Ambiguous: 'карта памяти' (USB/SD installation) or 'карты' as a maps service. The projection gives no row context.
- UI: uncertain, 1 исходных ID. Ambiguous: 'карта памяти' (USB/SD installation) or 'карты' as a maps service. The projection gives no row context.
- CONTEXT: rejected, 16 исходных ID. Legal/footer boilerplate from competitor sites (privacy policy, terms). Not article semantics; the page's own legal links are not part of this task.
- T: rejected, 2 исходных ID. Legal/footer boilerplate from competitor sites (privacy policy, terms). Not article semantics; the page's own legal links are not part of this task.
- H1: rejected, 2 исходных ID. Legal/footer boilerplate from competitor sites (privacy policy, terms). Not article semantics; the page's own legal links are not part of this task.
- H: rejected, 2 исходных ID. Legal/footer boilerplate from competitor sites (privacy policy, terms). Not article semantics; the page's own legal links are not part of this task.
- TXT: rejected, 2 исходных ID. Legal/footer boilerplate from competitor sites (privacy policy, terms). Not article semantics; the page's own legal links are not part of this task.
- A: rejected, 2 исходных ID. Legal/footer boilerplate from competitor sites (privacy policy, terms). Not article semantics; the page's own legal links are not part of this task.
- MEDIA: rejected, 2 исходных ID. Legal/footer boilerplate from competitor sites (privacy policy, terms). Not article semantics; the page's own legal links are not part of this task.
- UI: rejected, 2 исходных ID. Legal/footer boilerplate from competitor sites (privacy policy, terms). Not article semantics; the page's own legal links are not part of this task.
- CONTEXT: rejected, 37 исходных ID. UI/navigation extraction debris (search, toggle, breadcrumbs, logo). These are interface fragments from competitor pages, not article semantics.
- T: rejected, 5 исходных ID. UI/navigation extraction debris (search, toggle, breadcrumbs, logo). These are interface fragments from competitor pages, not article semantics.
- H1: rejected, 5 исходных ID. UI/navigation extraction debris (search, toggle, breadcrumbs, logo). These are interface fragments from competitor pages, not article semantics.
- H: rejected, 5 исходных ID. UI/navigation extraction debris (search, toggle, breadcrumbs, logo). These are interface fragments from competitor pages, not article semantics.
- TXT: rejected, 5 исходных ID. UI/navigation extraction debris (search, toggle, breadcrumbs, logo). These are interface fragments from competitor pages, not article semantics.
- A: rejected, 5 исходных ID. UI/navigation extraction debris (search, toggle, breadcrumbs, logo). These are interface fragments from competitor pages, not article semantics.
- MEDIA: rejected, 5 исходных ID. UI/navigation extraction debris (search, toggle, breadcrumbs, logo). These are interface fragments from competitor pages, not article semantics.
- UI: rejected, 5 исходных ID. UI/navigation extraction debris (search, toggle, breadcrumbs, logo). These are interface fragments from competitor pages, not article semantics.
- CONTEXT: unclassified, 7 исходных ID. Причина не указана.

Рекомендованные частоты не превращены в обязательную плотность. Обязательные количества и их фактические значения, метод сопоставления каждой фразы и точные ID доступны в [машинной таблице](seo-coverage.json).

Потерянных защит: 0. Проверка суждений по текущему тексту: да. Ошибок формата суждений: 0.

## Остатки и решения

- vpn-core — covered_by_meaning: работает впн [BODY]; ВПН [BODY]. «VPN» используется как центральный термин: «VPN на телевизоре поставить можно», «VPN не работает и на телефоне». «ВПН» и «работает впн» – кириллическая запись и глагольная форма того же смысла.
- vpn-clients — covered_by_meaning: сторонний VPN-клиент [BODY]. «OpenVPN и похожие клиенты приведены как примеры сторонних клиентов» – сторонний VPN-клиент назван по смыслу.
- smart-tv — covered_by_meaning: использовать smart [BODY]; смарт тв [BODY]; смарт-ТВ [BODY]. «3set настраивает Smart TV и роутеры», «Настройка на Smart TV». «Smart TV» – английская форма термина; «смарт тв»/«смарт-ТВ»/«использовать smart» – его альтернативные записи, а не отдельный смысл.
- tv-box — covered_by_meaning: tv box [BODY]; TV box [BODY]; ТВ-бокс [BODY]. «ТВ-приставка: если телевизор старый или магазин закрыт...» и таблица «Роутер | ТВ-приставка» – тот же класс устройств, что TV box/ТВ-бокс.
- android-tv — covered_by_meaning: андроид тв [BODY]; Андроид ТВ [BODY]. «Android TV и Google TV», «инструкции для Android TV» – платформа названа в латинской форме; «Андроид ТВ» – та же платформа кириллицей.
- samsung-tizen — covered_by_meaning: телевизоре samsung [BODY]; телевизор Samsung [BODY]. «Samsung и Tizen», «У Samsung собственная платформа Tizen», «Универсальной пошаговой инструкции для Samsung нет» – телевизор Samsung разобран по смыслу.
- tv-platforms-other — covered_by_meaning: телевизор philips [BODY]; телевизор яндекс [BODY]; телевизор Philips [BODY]; телевизор Яндекс [BODY]. «Philips, Яндекс ТВ и другие марки обычно идут теми же путями» – оба бренда названы, «телевизор» подразумевается контекстом.
- install-apps — covered_by_meaning: apk файл [BODY]; использовать приложение [BODY]; скачать apk [BODY]; скачать последнюю [BODY]; скачать последнюю версию [BODY]; сторонние приложения [BODY]; установка vpn [BODY]; установка сторонних [BODY]; установка сторонних приложений [BODY]; установки приложений [BODY]; установка приложений [BODY]; скачать APK [BODY]. «Скачайте APK только с официального сайта разработчика», «Разрешите установку из неизвестных источников», «файловый менеджер», «USB-флешку», «подойдёт последняя версия приложения» – процедурный смысл всех перечисленных форм раскрыт.
- subscription-account — covered_by_meaning: импортировать профиль [BODY]; учётную запись [BODY]; учётная запись [BODY]; войти в аккаунт [BODY]; регистрация [BODY]. «Профиль импортируют по ссылке, ключу или QR-коду», «аккаунт, если клиент его требует», «Для новой подписки есть страница https://dash.3set.online/signup» – импорт, учётная запись и регистрация переданы синонимами.
- pricing — covered_by_meaning: покупка подписки [BODY]; ограничения бесплатных версий [BODY]. «Бесплатные приложения обычно ограничивают скорость, серверы, число устройств или показывают рекламу» и «Оформить подписку» – покупка подписки и ограничения бесплатных версий раскрыты.
- setup-connection — covered_by_meaning: откройте настройки [BODY]; настроить подключение [BODY]. «Откройте VPN-приложение на телевизоре», «В настройках сети телевизора DNS можно задать вручную», раздел «Как добавить ключ подписки и подключиться».
- home-network — covered_by_meaning: локальной сети [BODY]; локальная сеть [BODY]; кабель Ethernet [BODY]; 2,4/5 ГГц [BODY]. «домашняя сеть», «домашней сети», «Ethernet для телевизора стабильнее всего», «Wi-Fi 2,4 ГГц», «5 ГГц» – локальная сеть, Ethernet и диапазоны переданы.
- streaming — missing: смотреть ютуб [BODY]; Ютуб [BODY]; IPTV [BODY]; видео [BODY]; плееры [BODY]. Есть «YouTube и Кинопоиск приведены лишь как примеры» и «стриминговое приложение», но нет форм «смотреть ютуб», «Ютуб», «IPTV», «видео», «плееры».
- troubleshooting — covered_by_meaning: код ошибки [BODY]. «Коды ошибок здесь не приводятся», «точный текст ошибки или скриншот», «Замерьте скорость без VPN и с ним» – тема ошибок и диагностики раскрыта.
- speed-traffic — covered_by_meaning: производительность [BODY]. «скорость» использована многократно, например «Скорость тоже не гарантирована»; «производительность» – синоним того же смысла.
- support — covered_by_meaning: Телеграм [BODY]; ответ [BODY]. «Telegram-бот @threeSet_bot», «поддержка доступна в @threeSet_bot»; на вопросы отвечает раздел «Частые вопросы (FAQ)» – «Телеграм» и «ответ» переданы по смыслу.
- guide-structure — covered_by_meaning: руководство [BODY]; ответ [BODY]; обзор [BODY]; статья [BODY]; блог [BODY]; подготовка [BODY]; автор [BODY]; совет [BODY]; содержание [BODY]. Структурный смысл реализован: заголовок «Частые вопросы (FAQ)», нумерованные шаги, чек-лист и раздел подготовки к поддержке; ярлыки «обзор», «блог», «автор», «содержание» заменены самой структурой, а не филлером.
- devices-compat — covered_by_meaning: модели телевизоров [BODY]. «Списка гарантированно совместимых моделей телевизоров нет» – та же фраза в другом падеже.
- remote-ui — covered_by_meaning: нажмите кнопку [BODY]; кнопка [BODY]; интерфейс [BODY]; окна [BODY]; панели [BODY]; навигация [BODY]. «пульт» использован шесть раз, есть «меню», «экранную клавиатуру» и «Нажмите «Подключить»»; «интерфейс», «навигация», «окна», «панели» в UI-значении переданы этими формами.
- privacy-security — covered_by_meaning: защита [BODY]; приватность [BODY]. «VPN создаёт шифрованный туннель», «не даёт полной анонимности», «Сайт всё равно может узнать вас по аккаунту, куки и отпечатку браузера», «Ключ стоит хранить как пароль» – защита и приватность обсуждены честно.

## Метод

Visible publication units; metadata, body and UI zones are distinct. Morphological matching stays within each unit. URLs, scripts, styles and service reports do not add article coverage.
A lexical match is not proof of meaning or truth. Residual judgments are copied from the independent current-content review. Missing or ambiguous judgments remain unverified. Source deltas are advisory unless numeric_required was explicitly accepted.
