# Отчёт по SEO-ТЗ

Это измерения итогового файла и суждения независимого ревьюера. Совпадение слов само по себе не доказывает смысловую реализацию.

SHA-256 текста: `534408308b95ef7d3bee05b7b47d42262a2a395a155aefb1439c64203e79f6ed`.

Единицы исходника: source_item_count=3827, semantic_item_count=1922, context_item_count=1905, classified_source_item_count=3827, classified_item_count=1922, coverage_complete=True.
source_item_count включает семантические и контекстные элементы; context_item_count не задаёт обязанность вставлять их в текст.

coverage_complete относится к классификации исходных ID, а не к реализации всех строк в статье. Ниже измеряются только выбранные фразы и авторские реализации; исключения приведены отдельно.

| Зона | Элементов | Машинных совпадений | Остатков закрыто по смыслу | Пропущено | Не проверено |
| --- | ---: | ---: | ---: | ---: | ---: |
| A | 159 | 0 | 0 | 0 | 0 |
| BODY | 1195 | 29 | 53 | 0 | 0 |
| H | 159 | 0 | 0 | 0 | 0 |
| H1 | 159 | 0 | 0 | 0 | 0 |
| MEDIA | 159 | 0 | 0 | 0 | 0 |
| T | 159 | 0 | 0 | 0 | 0 |
| TXT | 159 | 0 | 0 | 0 | 0 |
| UI | 159 | 0 | 0 | 0 | 0 |

## Учёт всех исходных зон

| Исходная зона | Элементов | Принято | Исключено | Неопределённо | Не классифицировано |
| --- | ---: | ---: | ---: | ---: | ---: |
| A | 268 | 159 | 109 | 0 | 0 |
| BODY | 1922 | 1152 | 770 | 0 | 0 |
| CONTEXT | 29 | 29 | 0 | 0 | 0 |
| H | 268 | 159 | 109 | 0 | 0 |
| H1 | 268 | 159 | 109 | 0 | 0 |
| MEDIA | 268 | 159 | 109 | 0 | 0 |
| T | 268 | 159 | 109 | 0 | 0 |
| TXT | 268 | 159 | 109 | 0 | 0 |
| UI | 268 | 159 | 109 | 0 | 0 |
- CONTEXT: rejected, 371 исходных ID. Function words, pronouns, generic fillers and author-voice verbs. They will occur naturally; they carry no semantic duty.
- T: rejected, 53 исходных ID. Function words, pronouns, generic fillers and author-voice verbs. They will occur naturally; they carry no semantic duty.
- H1: rejected, 53 исходных ID. Function words, pronouns, generic fillers and author-voice verbs. They will occur naturally; they carry no semantic duty.
- H: rejected, 53 исходных ID. Function words, pronouns, generic fillers and author-voice verbs. They will occur naturally; they carry no semantic duty.
- TXT: rejected, 53 исходных ID. Function words, pronouns, generic fillers and author-voice verbs. They will occur naturally; they carry no semantic duty.
- A: rejected, 53 исходных ID. Function words, pronouns, generic fillers and author-voice verbs. They will occur naturally; they carry no semantic duty.
- MEDIA: rejected, 53 исходных ID. Function words, pronouns, generic fillers and author-voice verbs. They will occur naturally; they carry no semantic duty.
- UI: rejected, 53 исходных ID. Function words, pronouns, generic fillers and author-voice verbs. They will occur naturally; they carry no semantic duty.
- CONTEXT: rejected, 42 исходных ID. Content/structure markers (review, conclusion, news, article, topic, read more), not semantic duties.
- T: rejected, 6 исходных ID. Content/structure markers (review, conclusion, news, article, topic, read more), not semantic duties.
- H1: rejected, 6 исходных ID. Content/structure markers (review, conclusion, news, article, topic, read more), not semantic duties.
- H: rejected, 6 исходных ID. Content/structure markers (review, conclusion, news, article, topic, read more), not semantic duties.
- TXT: rejected, 6 исходных ID. Content/structure markers (review, conclusion, news, article, topic, read more), not semantic duties.
- A: rejected, 6 исходных ID. Content/structure markers (review, conclusion, news, article, topic, read more), not semantic duties.
- MEDIA: rejected, 6 исходных ID. Content/structure markers (review, conclusion, news, article, topic, read more), not semantic duties.
- UI: rejected, 6 исходных ID. Content/structure markers (review, conclusion, news, article, topic, read more), not semantic duties.
- CONTEXT: rejected, 35 исходных ID. Other OS/platform vocabulary from the competitor mix (Android, macOS, Windows, Linux, desktop). The request is iPhone-only; a passing cross-platform mention is optional, never a duty.
- T: rejected, 5 исходных ID. Other OS/platform vocabulary from the competitor mix (Android, macOS, Windows, Linux, desktop). The request is iPhone-only; a passing cross-platform mention is optional, never a duty.
- H1: rejected, 5 исходных ID. Other OS/platform vocabulary from the competitor mix (Android, macOS, Windows, Linux, desktop). The request is iPhone-only; a passing cross-platform mention is optional, never a duty.
- H: rejected, 5 исходных ID. Other OS/platform vocabulary from the competitor mix (Android, macOS, Windows, Linux, desktop). The request is iPhone-only; a passing cross-platform mention is optional, never a duty.
- TXT: rejected, 5 исходных ID. Other OS/platform vocabulary from the competitor mix (Android, macOS, Windows, Linux, desktop). The request is iPhone-only; a passing cross-platform mention is optional, never a duty.
- A: rejected, 5 исходных ID. Other OS/platform vocabulary from the competitor mix (Android, macOS, Windows, Linux, desktop). The request is iPhone-only; a passing cross-platform mention is optional, never a duty.
- MEDIA: rejected, 5 исходных ID. Other OS/platform vocabulary from the competitor mix (Android, macOS, Windows, Linux, desktop). The request is iPhone-only; a passing cross-platform mention is optional, never a duty.
- UI: rejected, 5 исходных ID. Other OS/platform vocabulary from the competitor mix (Android, macOS, Windows, Linux, desktop). The request is iPhone-only; a passing cross-platform mention is optional, never a duty.
- CONTEXT: rejected, 15 исходных ID. Legal/compliance boilerplate.
- T: rejected, 2 исходных ID. Legal/compliance boilerplate.
- H1: rejected, 2 исходных ID. Legal/compliance boilerplate.
- H: rejected, 2 исходных ID. Legal/compliance boilerplate.
- TXT: rejected, 2 исходных ID. Legal/compliance boilerplate.
- A: rejected, 2 исходных ID. Legal/compliance boilerplate.
- MEDIA: rejected, 2 исходных ID. Legal/compliance boilerplate.
- UI: rejected, 2 исходных ID. Legal/compliance boilerplate.
- CONTEXT: rejected, 21 исходных ID. Tokenization debris/broken fragments with no standalone meaning.
- T: rejected, 3 исходных ID. Tokenization debris/broken fragments with no standalone meaning.
- H1: rejected, 3 исходных ID. Tokenization debris/broken fragments with no standalone meaning.
- H: rejected, 3 исходных ID. Tokenization debris/broken fragments with no standalone meaning.
- TXT: rejected, 3 исходных ID. Tokenization debris/broken fragments with no standalone meaning.
- A: rejected, 3 исходных ID. Tokenization debris/broken fragments with no standalone meaning.
- MEDIA: rejected, 3 исходных ID. Tokenization debris/broken fragments with no standalone meaning.
- UI: rejected, 3 исходных ID. Tokenization debris/broken fragments with no standalone meaning.
- CONTEXT: rejected, 84 исходных ID. Site navigation and interface chrome (menu, main page, search, media, right side), not article semantics.
- T: rejected, 12 исходных ID. Site navigation and interface chrome (menu, main page, search, media, right side), not article semantics.
- H1: rejected, 12 исходных ID. Site navigation and interface chrome (menu, main page, search, media, right side), not article semantics.
- H: rejected, 12 исходных ID. Site navigation and interface chrome (menu, main page, search, media, right side), not article semantics.
- TXT: rejected, 12 исходных ID. Site navigation and interface chrome (menu, main page, search, media, right side), not article semantics.
- A: rejected, 12 исходных ID. Site navigation and interface chrome (menu, main page, search, media, right side), not article semantics.
- MEDIA: rejected, 12 исходных ID. Site navigation and interface chrome (menu, main page, search, media, right side), not article semantics.
- UI: rejected, 12 исходных ID. Site navigation and interface chrome (menu, main page, search, media, right side), not article semantics.
- CONTEXT: rejected, 28 исходных ID. Unrelated technical context from competitor pages (cloud disk, shell commands, DDoS news).
- T: rejected, 4 исходных ID. Unrelated technical context from competitor pages (cloud disk, shell commands, DDoS news).
- H1: rejected, 4 исходных ID. Unrelated technical context from competitor pages (cloud disk, shell commands, DDoS news).
- H: rejected, 4 исходных ID. Unrelated technical context from competitor pages (cloud disk, shell commands, DDoS news).
- TXT: rejected, 4 исходных ID. Unrelated technical context from competitor pages (cloud disk, shell commands, DDoS news).
- A: rejected, 4 исходных ID. Unrelated technical context from competitor pages (cloud disk, shell commands, DDoS news).
- MEDIA: rejected, 4 исходных ID. Unrelated technical context from competitor pages (cloud disk, shell commands, DDoS news).
- UI: rejected, 4 исходных ID. Unrelated technical context from competitor pages (cloud disk, shell commands, DDoS news).
- CONTEXT: rejected, 49 исходных ID. Third-party brands and URL/domain fragments with no reader meaning for this task.
- T: rejected, 7 исходных ID. Third-party brands and URL/domain fragments with no reader meaning for this task.
- H1: rejected, 7 исходных ID. Third-party brands and URL/domain fragments with no reader meaning for this task.
- H: rejected, 7 исходных ID. Third-party brands and URL/domain fragments with no reader meaning for this task.
- TXT: rejected, 7 исходных ID. Third-party brands and URL/domain fragments with no reader meaning for this task.
- A: rejected, 7 исходных ID. Third-party brands and URL/domain fragments with no reader meaning for this task.
- MEDIA: rejected, 7 исходных ID. Third-party brands and URL/domain fragments with no reader meaning for this task.
- UI: rejected, 7 исходных ID. Third-party brands and URL/domain fragments with no reader meaning for this task.
- CONTEXT: rejected, 43 исходных ID. Commercial/marketing or review vocabulary unrelated to the requested how-to (no invented reviews, no top lists).
- T: rejected, 6 исходных ID. Commercial/marketing or review vocabulary unrelated to the requested how-to (no invented reviews, no top lists).
- H1: rejected, 6 исходных ID. Commercial/marketing or review vocabulary unrelated to the requested how-to (no invented reviews, no top lists).
- H: rejected, 6 исходных ID. Commercial/marketing or review vocabulary unrelated to the requested how-to (no invented reviews, no top lists).
- TXT: rejected, 6 исходных ID. Commercial/marketing or review vocabulary unrelated to the requested how-to (no invented reviews, no top lists).
- A: rejected, 6 исходных ID. Commercial/marketing or review vocabulary unrelated to the requested how-to (no invented reviews, no top lists).
- MEDIA: rejected, 6 исходных ID. Commercial/marketing or review vocabulary unrelated to the requested how-to (no invented reviews, no top lists).
- UI: rejected, 6 исходных ID. Commercial/marketing or review vocabulary unrelated to the requested how-to (no invented reviews, no top lists).
- CONTEXT: rejected, 77 исходных ID. English interface/navigation tokens that duplicate Russian terms or describe site chrome.
- T: rejected, 11 исходных ID. English interface/navigation tokens that duplicate Russian terms or describe site chrome.
- H1: rejected, 11 исходных ID. English interface/navigation tokens that duplicate Russian terms or describe site chrome.
- H: rejected, 11 исходных ID. English interface/navigation tokens that duplicate Russian terms or describe site chrome.
- TXT: rejected, 11 исходных ID. English interface/navigation tokens that duplicate Russian terms or describe site chrome.
- A: rejected, 11 исходных ID. English interface/navigation tokens that duplicate Russian terms or describe site chrome.
- MEDIA: rejected, 11 исходных ID. English interface/navigation tokens that duplicate Russian terms or describe site chrome.
- UI: rejected, 11 исходных ID. English interface/navigation tokens that duplicate Russian terms or describe site chrome.
- CONTEXT: rejected, 1 исходных ID. Discourse filler.
- CONTEXT: rejected, 1 исходных ID. Truncated fragment ('iphone пошаговая' lacks its head noun). The surviving meaning ('пошаговая инструкция для iPhone') is carried by c-install-app; do not quote the fragment.
- CONTEXT: rejected, 1 исходных ID. CTA/conversion copy. The request defines the CTA (signup URL and @threeSet_bot); it is not article semantics.
- CONTEXT: rejected, 2 исходных ID. Generic app-UI instructions. Realizing them would require inventing 3set app screens that the supplied sources do not establish.

Рекомендованные частоты не превращены в обязательную плотность. Обязательные количества и их фактические значения, метод сопоставления каждой фразы и точные ID доступны в [машинной таблице](seo-coverage.json).

Потерянных защит: 0. Проверка суждений по текущему тексту: да. Ошибок формата суждений: 0.

## Остатки и решения

- c-install-app — covered_by_meaning: свое устройство [BODY]; мобильных устройствах [BODY]; нажмите кнопку [BODY]; выберите параметр [BODY]; программного обеспечения [BODY]; операционной системе [BODY]; своё устройство [BODY]; на мобильных устройствах [BODY]; операционная система [BODY]; программное обеспечение [BODY]; пошаговая инструкция [BODY]. App Store is named and the install job is carried in prose: «Начните с App Store… Установите приложение и откройте его с домашнего экрана», plus the store-card and iOS-compatibility checks and the step-by-step section order. The generic step words are realized as instructions without inventing 3set app screens.
- c-subscription-account — covered_by_meaning: учетную запись [BODY]; надёжный пароль [BODY]; копировать ссылку [BODY]; способ оплаты [BODY]; учётная запись [BODY]. «После оплаты бот или страница оплаты сразу выдаёт персональный ключ vless:// и QR-код… Скопируйте ссылку целиком или отсканируйте код. Храните ключ как пароль», followed by device limits and the signup CTA, realize the key/account job; no account screen is invented.
- c-vpn-connection — covered_by_meaning: vpn соединение [BODY]; включать vpn [BODY]; включите vpn [BODY]; подключается впн [BODY]; VPN-соединение [BODY]; включать VPN [BODY]; включите VPN [BODY]. «Включите её в настройках или в приложении», «VPN не подключается», the profile-removal path and the connected-state paragraph realize enabling, states and profile management.
- c-network — covered_by_meaning: мобильный интернет [BODY]; беспроводным сетям [BODY]; беспроводные сети [BODY]. «Проверьте те же сайты на Wi-Fi и в мобильной сети», «переключитесь на мобильную сеть» and the IP-check paragraph realize the Wi-Fi versus mobile-network meaning.
- c-troubleshooting — covered_by_meaning: веб сайт [BODY]; веб-сайт [BODY]. The text uses «сайт/сайты» throughout the symptom checks («Откройте другой сайт»), which carries the same meaning as the residual «веб-сайт» variants.
- c-background-battery — covered_by_meaning: автоматическое включение [BODY]. «Автоподключение (VPN On Demand) поднимает VPN при смене сети, если в конфигурации заданы правила» realizes automatic enabling.
- c-speed-server — covered_by_meaning: выбрал страну [BODY]; выбор страны сервера [BODY]. «Сервер и страну можно менять на всех тарифах» plus the protocol-switch and speed-limit paragraphs realize server/country choice.
- c-support — covered_by_meaning: служба поддержки [BODY]. «Каналы: @threeSet_bot, support@3set.online, чат на сайте» and the support-data checklist realize the support concept.
- c-security — covered_by_meaning: виртуальные частные сети [BODY]; частные сети [BODY]; виртуальные частные [BODY]; безопасности vpn [BODY]; средств защиты [BODY]; защиты данных [BODY]; персональных данных [BODY]; безопасность VPN [BODY]; защита данных [BODY]; персональные данные [BODY]; средства защиты [BODY]. «VPN шифрует трафик между iPhone и сервером: сайт видит IP сервера, а не ваш. Провайдер видит подключение к VPN, но не содержимое туннеля», plus the anonymity limits and legal paragraph, realize the security meaning; privacy terms appear as prose, not keywords.

## Метод

Visible publication units; metadata, body and UI zones are distinct. Morphological matching stays within each unit. URLs, scripts, styles and service reports do not add article coverage.
A lexical match is not proof of meaning or truth. Residual judgments are copied from the independent current-content review. Missing or ambiguous judgments remain unverified. Source deltas are advisory unless numeric_required was explicitly accepted.
