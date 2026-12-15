# Отчёт по SEO-ТЗ

Это измерения итогового файла и суждения независимого ревьюера. Совпадение слов само по себе не доказывает смысловую реализацию.

SHA-256 текста: `d4ba06051e56fe6f510cc3930232c7180837725122eecfc47938ab081fa3c8b3`.

Единицы исходника: source_item_count=2372, semantic_item_count=1288, context_item_count=1084, classified_source_item_count=2371, classified_item_count=1287, coverage_complete=False.
source_item_count включает семантические и контекстные элементы; context_item_count не задаёт обязанность вставлять их в текст.

coverage_complete относится к классификации исходных ID, а не к реализации всех строк в статье. Ниже измеряются только выбранные фразы и авторские реализации; исключения приведены отдельно.

| Зона | Элементов | Машинных совпадений | Остатков закрыто по смыслу | Пропущено | Не проверено |
| --- | ---: | ---: | ---: | ---: | ---: |
| A | 81 | 0 | 0 | 0 | 0 |
| BODY | 656 | 27 | 58 | 4 | 0 |
| H | 81 | 0 | 0 | 0 | 0 |
| H1 | 81 | 0 | 0 | 0 | 0 |
| MEDIA | 81 | 0 | 0 | 0 | 0 |
| T | 81 | 0 | 0 | 0 | 0 |
| TXT | 81 | 0 | 0 | 0 | 0 |
| UI | 81 | 0 | 0 | 0 | 0 |

## Учёт всех исходных зон

| Исходная зона | Элементов | Принято | Исключено | Неопределённо | Не классифицировано |
| --- | ---: | ---: | ---: | ---: | ---: |
| A | 153 | 81 | 62 | 10 | 0 |
| BODY | 1288 | 638 | 561 | 88 | 1 |
| CONTEXT | 13 | 7 | 6 | 0 | 0 |
| H | 153 | 81 | 62 | 10 | 0 |
| H1 | 153 | 81 | 62 | 10 | 0 |
| MEDIA | 153 | 81 | 62 | 10 | 0 |
| T | 153 | 81 | 62 | 10 | 0 |
| TXT | 153 | 81 | 62 | 10 | 0 |
| UI | 153 | 81 | 62 | 10 | 0 |
- CONTEXT: rejected, 4 исходных ID. competitor_serp_context_only_not_a_prose_obligation
- CONTEXT: rejected, 2 исходных ID. user_page_url_excluded_from_competitor_logic
- CONTEXT: rejected, 154 исходных ID. competitor_brand_or_third_party_product
- T: rejected, 18 исходных ID. competitor_brand_or_third_party_product
- H1: rejected, 18 исходных ID. competitor_brand_or_third_party_product
- H: rejected, 18 исходных ID. competitor_brand_or_third_party_product
- TXT: rejected, 18 исходных ID. competitor_brand_or_third_party_product
- A: rejected, 18 исходных ID. competitor_brand_or_third_party_product
- MEDIA: rejected, 18 исходных ID. competitor_brand_or_third_party_product
- UI: rejected, 18 исходных ID. competitor_brand_or_third_party_product
- CONTEXT: rejected, 86 исходных ID. openvpn_specific_not_offered
- T: rejected, 5 исходных ID. openvpn_specific_not_offered
- H1: rejected, 5 исходных ID. openvpn_specific_not_offered
- H: rejected, 5 исходных ID. openvpn_specific_not_offered
- TXT: rejected, 5 исходных ID. openvpn_specific_not_offered
- A: rejected, 5 исходных ID. openvpn_specific_not_offered
- MEDIA: rejected, 5 исходных ID. openvpn_specific_not_offered
- UI: rejected, 5 исходных ID. openvpn_specific_not_offered
- CONTEXT: rejected, 284 исходных ID. marketplace_boilerplate_or_broken_fragment
- T: rejected, 35 исходных ID. marketplace_boilerplate_or_broken_fragment
- H1: rejected, 35 исходных ID. marketplace_boilerplate_or_broken_fragment
- H: rejected, 35 исходных ID. marketplace_boilerplate_or_broken_fragment
- TXT: rejected, 35 исходных ID. marketplace_boilerplate_or_broken_fragment
- A: rejected, 35 исходных ID. marketplace_boilerplate_or_broken_fragment
- MEDIA: rejected, 35 исходных ID. marketplace_boilerplate_or_broken_fragment
- UI: rejected, 35 исходных ID. marketplace_boilerplate_or_broken_fragment
- CONTEXT: uncertain, 23 исходных ID. trial_or_new_user_offer_not_in_baseline
- T: uncertain, 3 исходных ID. trial_or_new_user_offer_not_in_baseline
- H1: uncertain, 3 исходных ID. trial_or_new_user_offer_not_in_baseline
- H: uncertain, 3 исходных ID. trial_or_new_user_offer_not_in_baseline
- TXT: uncertain, 3 исходных ID. trial_or_new_user_offer_not_in_baseline
- A: uncertain, 3 исходных ID. trial_or_new_user_offer_not_in_baseline
- MEDIA: uncertain, 3 исходных ID. trial_or_new_user_offer_not_in_baseline
- UI: uncertain, 3 исходных ID. trial_or_new_user_offer_not_in_baseline
- CONTEXT: uncertain, 30 исходных ID. unverified_traffic_or_configuration_claim
- T: uncertain, 3 исходных ID. unverified_traffic_or_configuration_claim
- H1: uncertain, 3 исходных ID. unverified_traffic_or_configuration_claim
- H: uncertain, 3 исходных ID. unverified_traffic_or_configuration_claim
- TXT: uncertain, 3 исходных ID. unverified_traffic_or_configuration_claim
- A: uncertain, 3 исходных ID. unverified_traffic_or_configuration_claim
- MEDIA: uncertain, 3 исходных ID. unverified_traffic_or_configuration_claim
- UI: uncertain, 3 исходных ID. unverified_traffic_or_configuration_claim
- CONTEXT: uncertain, 20 исходных ID. unverified_social_proof
- T: uncertain, 2 исходных ID. unverified_social_proof
- H1: uncertain, 2 исходных ID. unverified_social_proof
- H: uncertain, 2 исходных ID. unverified_social_proof
- TXT: uncertain, 2 исходных ID. unverified_social_proof
- A: uncertain, 2 исходных ID. unverified_social_proof
- MEDIA: uncertain, 2 исходных ID. unverified_social_proof
- UI: uncertain, 2 исходных ID. unverified_social_proof
- CONTEXT: rejected, 34 исходных ID. undocumented_location
- T: rejected, 4 исходных ID. undocumented_location
- H1: rejected, 4 исходных ID. undocumented_location
- H: rejected, 4 исходных ID. undocumented_location
- TXT: rejected, 4 исходных ID. undocumented_location
- A: rejected, 4 исходных ID. undocumented_location
- MEDIA: rejected, 4 исходных ID. undocumented_location
- UI: rejected, 4 исходных ID. undocumented_location
- CONTEXT: uncertain, 15 исходных ID. two_click_claim_conflicts_with_three_step_flow
- T: uncertain, 2 исходных ID. two_click_claim_conflicts_with_three_step_flow
- H1: uncertain, 2 исходных ID. two_click_claim_conflicts_with_three_step_flow
- H: uncertain, 2 исходных ID. two_click_claim_conflicts_with_three_step_flow
- TXT: uncertain, 2 исходных ID. two_click_claim_conflicts_with_three_step_flow
- A: uncertain, 2 исходных ID. two_click_claim_conflicts_with_three_step_flow
- MEDIA: uncertain, 2 исходных ID. two_click_claim_conflicts_with_three_step_flow
- UI: uncertain, 2 исходных ID. two_click_claim_conflicts_with_three_step_flow
- CONTEXT: unclassified, 1 исходных ID. Причина не указана.
- CONTEXT: rejected, 3 исходных ID. fragment_without_reader_meaning

Рекомендованные частоты не превращены в обязательную плотность. Обязательные количества и их фактические значения, метод сопоставления каждой фразы и точные ID доступны в [машинной таблице](seo-coverage.json).

Потерянных защит: 0. Проверка суждений по текущему тексту: да. Ошибок формата суждений: 0.

## Остатки и решения

- buy-access-commercial — covered_by_meaning: личный vpn [BODY]; личный впн [BODY]; купить впн [BODY]; впн подписка [BODY]; выберите тариф затем [BODY]; тариф затем откройте [BODY]; тариф затем [BODY]; затем откройте [BODY]; затем откройте ссылку [BODY]; VPN-подписка с ценой в рублях и понятной оплатой [BODY]. Покупка реализована: «Купить высокоскоростной VPN для России», «3set.tech продаёт VPN-подписку для России… Тарифы от 400 ₽/мес, оплата в рублях», «Выберите тариф на dash.3set.online или в Telegram-боте @threeSet_bot», «создать аккаунт можно по ссылке dash.3set.online/signup». «Личный vpn/личный впн» покрыты личной подпиской: «Одна подписка работает…», «в личном кабинете».
- key-account-activation — covered_by_meaning: учетная запись [BODY]; общая учетная запись [BODY]; получаете ключ [BODY]; активации ключа [BODY]; автоматически получаете ключ [BODY]; автоматически получаете [BODY]; откройте ссылку [BODY]; привязанным telegram [BODY]; способ активации [BODY]; проверяем сессию [BODY]; автоматическая выдача ключа [BODY]. Активация и кабинет описаны: «ключ выдаётся автоматически», «Управлять подпиской и платежами можно в личном кабинете dash.3set.online», «создать аккаунт можно по ссылке dash.3set.online/signup», «проверьте сессию и войдите в аккаунт заново», «QR-кодом для импорта».
- key-account-activation — missing: проверьте срок действия [BODY]; срок действия [BODY]; проверьте срок [BODY]; срок действия ключа [BODY]. Срок действия ключа не назван: «Цены указаны за месяц» задаёт период оплаты, но не срок действия ключа или подписки; в объявленных входах подтверждённого срока нет, поэтому выдумывать его нельзя.
- telegram-bot — covered_by_meaning: впн телеграм [BODY]; Telegram-бот @threeSet_bot [BODY]. Канал назван точно: «Telegram-бот @threeSet_bot», «Выберите тариф… в Telegram-боте @threeSet_bot», «Да, @threeSet_bot». «Впн телеграм» покрыто смыслом бота как второго канала покупки, выдачи ключа и поддержки.
- devices-routers — covered_by_meaning: кинетик впн [BODY]; работает кинетик [BODY]; кинетик впн телеграм [BODY]; телеграм роутер [BODY]; работает кинетик впн [BODY]; личный работает кинетик [BODY]; приложение для телефона и компьютера [BODY]. «3set работает на iOS, Android, Windows, macOS, Smart TV и роутерах Keenetic, MikroTik и OpenWrt», «iOS и Android: установите приложение», «Windows и macOS: ключ импортируется в отдельное приложение для компьютера». «Кинетик» покрыт точным именем Keenetic.
- protocols-security — covered_by_meaning: wireguard vless vpn [BODY]; частной сети [BODY]; безопасное подключение [BODY]; wireguard подходит [BODY]. «В сервисе три протокола: WireGuard, VLESS Reality и Shadowsocks 2022», «Приватный и стабильный доступ», «Reality работает на TLS, WireGuard - на ChaCha20-Poly1305», «Современное шифрование».
- locations — covered_by_meaning: vpn швеция [BODY]; впн польша [BODY]; впн швеция [BODY]; германия личный vpn [BODY]; личный vpn швеция [BODY]; личный впн швеция [BODY]; личный впн польша [BODY]; германия личный [BODY]. Локации названы и сведены в таблицу: «Локации в Европе, Азии и США: Нидерланды, Германия, Польша, Швеция, Финляндия…», строки «| Швеция | Стокгольм |», «| Польша | Варшава |», «| Германия | Франкфурт |»; «Все серверы доступны на всех тарифах».
- reliability-support — covered_by_meaning: надёжный vpn [BODY]; надёжный vpn доступ [BODY]; личный vpn работает [BODY]; месяцев надёжный vpn [BODY]; месяцев надёжный [BODY]; получите техническую помощь [BODY]; получите техническую [BODY]; гарантируем работоспособность сервиса [BODY]; гарантируем работоспособность [BODY]; работоспособность сервиса [BODY]; проблем обращайтесь [BODY]; проблем поможем [BODY]; случае проблем поможем [BODY]; пожалуйста помогите [BODY]; возникновения проблем обращайтесь [BODY]; гарантия возврата 7 дней [BODY]. Надёжность и поддержка раскрыты: «аптайм 99.98% за 90 дней», «Поддержка 24/7», «типичное время ответа около 5 минут», «Гарантия возврата действует 7 дней после оплаты», «Если платёж не прошёл, напишите в поддержку», «Поддержка 24/7 поможет разобраться».

## Метод

Visible publication units; metadata, body and UI zones are distinct. Morphological matching stays within each unit. URLs, scripts, styles and service reports do not add article coverage.
A lexical match is not proof of meaning or truth. Residual judgments are copied from the independent current-content review. Missing or ambiguous judgments remain unverified. Source deltas are advisory unless numeric_required was explicitly accepted.
