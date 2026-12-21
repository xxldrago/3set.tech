# Статус 3set.tech

Что сделано, что дальше и как продолжить на другом устройстве с того же места.

## Что сделано (11 страниц)

| # | Запрос | Страница | Материал Run Pack |
|---|---|---|---|
| 1 | купить впн | `pages/3set-tech-landing.html` | `materials/01-landing/` |
| 2 | впн для ютуба | `pages/3set-tech-youtube-article.html` + коммерческий лендинг `pages/3set-tech-youtube-landing.html` | `materials/02-vpn-dlya-youtube/` |
| 3 | впн не работает | `pages/3set-tech-vpn-not-working-article.html` + коммерческий лендинг `pages/3set-tech-vpn-not-working-landing.html` | `materials/03-vpn-ne-rabotaet/` |
| 4 | впн на айфон | `pages/3set-tech-iphone-article.html` + коммерческий лендинг `pages/3set-tech-iphone-landing.html` | `materials/04-vpn-na-iphone/` |
| 5 | впн на андроид | `pages/3set-tech-android-article.html` + коммерческий лендинг `pages/3set-tech-android-landing.html` | `materials/05-vpn-na-android/` |
| 6 | впн на виндовс | `pages/3set-tech-windows-article.html` + коммерческий лендинг `pages/3set-tech-windows-landing.html` | `materials/06-vpn-na-windows/` |
| 7 | впн на мак | `pages/3set-tech-macos-article.html` + коммерческий лендинг `pages/3set-tech-macos-landing.html` | `materials/07-vpn-na-macos/` |
| 8 | впн на телевизор | `pages/3set-tech-smart-tv-article.html` + коммерческий лендинг `pages/3set-tech-smart-tv-landing.html` | `materials/08-vpn-na-smart-tv/` |
| 9 | впн на роутер | `pages/3set-tech-router-article.html` + коммерческий лендинг `pages/3set-tech-router-landing.html` | `materials/09-vpn-na-router/` |
| 10 | vless reality | `pages/3set-tech-vless-reality-article.html` + коммерческий лендинг `pages/3set-tech-vless-reality-landing.html` | `materials/10-vless-reality/` |
| 11 | впн для телеграмма | `pages/3set-tech-telegram-article.html` + коммерческий лендинг `pages/3set-tech-telegram-landing.html` | `materials/11-vpn-dlya-telegram/` |

Все Run Pack завершались как `publication_ready_with_limits`.

### Пересборка внедрённых страниц в коммерческие лендинги

Пакетная пересборка завершена: коммерческие лендинги есть у всех 11 страниц
(основной лендинг, Telegram, YouTube, «VPN не работает», iPhone, Android,
Windows, macOS, Smart TV, роутер и VLESS Reality). У каждого пересобранного
лендинга проведён отдельный SEOMEAT-аудит и проверка BAR; каждый аудит закрыт
как `requested_deliverable_ready_with_limits`: находки исправлены после
неизменяемого снимка baseline.

Актуальные цены для всех лендингов: 400/600/2 000 ₽/мес; при оплате на 3 месяца
1 000/1 500/5 000 ₽ (по white.3set.online).

## Правило производства каждой новой страницы

1. **Статья.** Run Pack по маршруту `bar`: источник `bar/task-report-*.xlsx`
   (отчёт БАР — единственное SEO-ТЗ). Директор ведёт
   semantic → architecture → architecture-review → research → draft → edit →
   publication-review.
2. **Коммерческий лендинг.** Если запрос коммерческий, статья конвертируется
   по спеке `prompts/COMMERCIAL-PAGE-CONVERTER.md`: hero с офером и демо-виджетом,
   калькулятор, тарифы с переключателем периода, каталог серверов, табы настройки,
   сравнение, квиз, FAQ, чекаут-модалка, buy bar и остальные обязательные блоки.
3. **Проверка.** Лендинг проходит отдельный аудит SEOMEAT (маршрут
   `audit-existing`), найденные замечания исправляются, при необходимости —
   повторный аудит.

Правило также записано в Project Pack как editorial intent
`commercial-pages-converter-prompt`, поэтому SEOMEAT видит его в каждом прогоне.

## Что дальше по таблице запросов

Очередь: `NEXT-PAGES.md`, выдаётся из `bar/queries-with-intent.xlsx` скриптом
`scripts/next_page.py` (коммерческие запросы первыми, по приоритету P1 → P2 → P4,
внутри приоритета по частоте; готовые страницы пропускаются по `pages/done.json`).

Следующие в очереди: «скачать впн топ впн», «платный впн», «впн тип топ скачать»,
«какой впн сейчас работает в россии», «лучший впн». Коммерческих уникальных
запросов осталось 1053, информационных в таблице 274.

## Как продолжить на другом устройстве

```sh
git clone https://github.com/xxldrago/3set.tech.git
cd 3set.tech
python3 scripts/next_page.py --limit 10      # что делать следующим
```

1. Установите OpenCode и плагин SEOMEAT (`xxldrago/seomeat-opencode-plugin`);
   для новых отчётов БАР нужен анализатор `xxldrago/bar-relevance-analyzer`.
2. Возьмите отчёт БАР из `bar/` или соберите новый по запросу из очереди.
3. Запустите Run Pack по маршруту `bar` в Project Pack этого репозитория
   (`project-pack/`), затем конвертируйте статью в лендинг по промпту и
   проведите аудит.
4. Добавьте готовую страницу в `pages/`, а запрос — в `pages/done.json`.

## Чего нет в репозитории

- сырые BAR JSON (по 3–10 МБ) — остаются в рабочей папке `vpn-semantics`;
- машинное состояние Run Pack (`.seomeat-director/`) — финальные тексты и отчёты
  сохранены в `materials/`;
- кэши, логи, `.DS_Store`.
