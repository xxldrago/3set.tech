# Полный маршрут работы над 3set.tech в SEOMEAT

Проект: `~/Documents/3set-tech` · Плагин: SEOMEAT 1.5.43 (OpenCode) ·
Референс: white.3set.online · Дата: 11 декабря 2026

Документ описывает все этапы, которые поддерживает плагин, и то, как они
применяются к 3set.tech. Маршрут состоит из четырёх слоёв:

1. **Project Pack** — постоянные знания и обученные профили проекта.
2. **Director** — производство материалов (Run Pack на каждый материал).
3. **БАР** — анализ выдачи, зон и важности лемм; его XLSX-отчёт становится
   semantic-источником.
4. **Инфраструктура** — Firecrawl (сбор страниц) и E5
   (`multilingual-e5-large-instruct`, семантическое сходство фраз).

---

## Этап A. Фундамент Project Pack

| Шаг | Команда | Что делает |
|---|---|---|
| Создать проект | `init-project --root ROOT --name 3set.tech --language ru` | Project Pack в `project-pack/` |
| Проверить состояние | `project-status --root ROOT` | Компактный health-отчёт и manifest SHA |
| Записать факты брифа | `brief-save --root ROOT --brief UPDATE.json --expected-revision N --source-ref REF` | Компания, продукты, аудитории, офферы, доказательства, ограничения, конкуренты, конверсии |
| Индекс знаний | `knowledge-index --root ROOT --sources SOURCES.json` | Снимок источников в `project-pack/knowledge/sources/` с provenance |
| Поиск по знаниям | `knowledge-retrieve --root ROOT ...` | Короткий retrieval-контекст для research/writer |
| Онбординг | `onboarding-status`, `onboarding-checkpoint` | Готовность проекта и оставшиеся вопросы |
| Диагностика/ремонт | `project-diagnose`, `project-repair`, `migrate-project` | Проверка целостности и миграция пака |

Для 3set.tech уже сделано: Project Pack создан, бриф заполнен фактами
white.3set.online (ревизия 1), в Knowledge Base проиндексированы 8 страниц
референсного сайта.

---

## Этап B. Обучение профилей

Обучение меняет только `project_trainable`-поля. Каждый кандидат проходит
независимое ревью в fresh-контексте, а активация требует отдельного согласия.

| Scope | Что можно обучить | Где хранится |
|---|---|---|
| `style` | Полная Style Policy v2: 9 блоков (контекст, голос, лексика, предложения, абзацы, структура материала, хорошие примеры, антипаттерны, чек-листы) + format overlays | `profiles/style/default.yaml` |
| `humanization` | `watchlist`, `good_examples`, `bad_examples` | `profiles/humanization/default.yaml` |
| `research_citations` | Предпочитаемые/исключаемые домены, обязательные домены по типам утверждений, свежесть, языки и регионы поиска, `research_policy` | `profiles/research/default.yaml` |
| `visuals` | Палитра, типографика, растр, SVG, графики, правила логотипа | `profiles/visual/default.yaml` |

Цикл обучения одного scope:

1. `training-reference-import --scope SCOPE --source FILE` — снимок примера.
2. `project-learning-prepare --target-file ... --field ... --new-value ...`
   — кандидат + `review_orchestration` (это ещё не ревью).
3. Независимый сабагент `training-review-hash-check` → `training-review-record`.
4. `project-learning-review-submit` фиксирует pass/fail.
5. Отдельное согласие пользователя → `change-apply` активации.

Дополнительно:

- **Слепое A/B**: `ab-environment`, `ab-prepare`, `ab-record` — сравнение двух
  вариантов без знания, где какой.
- **Change management**: `change-preview` → `change-apply` → `change-rollback`
  для явных настроек (пунктуация, публичные ссылки, PDF-источники).
- **Style evidence**: `style-evidence-extract` для точного фрагмента-примера.

Для 3set.tech уже зафиксированы настройки: пунктуация `soft`, публичные ссылки
на источники выключены, PDF-источники разрешены при необходимости.

---

## Этап C. Производство: операции и маршруты Director

### 8 операций

| Операция | Когда применять | Что получается |
|---|---|---|
| `create` | Новая статья, лендинг, рейтинг, заметка | Готовый материал |
| `optimize` | Дожать существующую страницу по SEO-ТЗ | Улучшенный материал с сохранением baseline |
| `edit` | Точечная правка | Минимальное изменение + проверка |
| `audit` | Аудит существующего материала | `audit.md` + JSON с находками |
| `research` | Только сбор доказательств | `evidence_pack` |
| `structure` | Только семантика и структура | `semantic_brief` + blueprint |
| `collection` | Серия материалов (хаб/спицы) | Коллекция и её ревью |
| `project_transaction` | Обучение и администрирование проекта | Профили и изменения Project Pack |

`--content-kind rating` включает режим рейтинга (сравнение нескольких
сервисов с методологией).

### 15 маршрутов-пресетов

| Маршрут | Цепочка узлов |
|---|---|
| `article` | semantic → architecture → architecture-review → research (опц.) → draft → edit → publication-review |
| `article-project` | project → semantic → architecture → architecture-review → research (опц.) → draft → edit → publication-review |
| `landing` | semantic → architecture → architecture-review → research (опц.) → draft → edit → publication-review |
| `landing-project` | project → semantic → architecture → architecture-review → research (опц.) → draft → edit → publication-review |
| `rating` | semantic → candidate-research → architecture → architecture-review → draft → edit → publication-review |
| `rating-project` | project → semantic → candidate-research → architecture → architecture-review → draft → edit → publication-review |
| `optimize` | semantic → change-plan → architecture-review → research (опц.) → edit → publication-review |
| `optimize-project` | project → semantic → change-plan → architecture-review → research (опц.) → edit → publication-review |
| `bar` | semantic → architecture → architecture-review → research (опц.) → draft → edit → publication-review |
| `bar-optimize` | semantic → change-plan → architecture-review → research (опц.) → edit → publication-review |
| `local-edit` | edit |
| `audit-existing` | audit |
| `research-only` | research |
| `partial-architecture` | semantic → architecture → architecture-review |
| `note` | draft → publication-review |

Выбор: `plan-template --run-root RUN --route ROUTE`, либо собственный план
`plan-custom --plan plan.json --reason REASON`.

### 10 модулей

| Модуль | Роль | Артефакт |
|---|---|---|
| `semantic-interpreter` | Читает SEO-ТЗ/отчёт БАР, группирует смыслы, считает дельты | `semantic_brief` |
| `content-architect` | Проектирует структуру страницы под читателя | `content_blueprint` |
| `blueprint-reviewer` | Проверяет все пары H2 и покрытие смыслов | `architecture_review` |
| `researcher` | Собирает доказательства по нужным блокам | `evidence_pack` |
| `writer` | Пишет полный черновик в чистом контексте | `draft_content` |
| `editor` | Редактирует/локально оптимизирует, сохраняя факты и структуру | `edited_content` |
| `semantic-auditor` | Проверяет фактическую реализацию смыслов в финале | `semantic_audit` |
| `publication-reviewer` | Независимое ревью публикации или аудит baseline | `quality_review` |
| `portfolio-reviewer` | Ревью всей коллекции и пар материалов | `collection_review` |
| `project-context` | Отбирает релевантные факты, знания и голос проекта | `project_context` |

---

## Этап D. Жизненный цикл одного материала (Run Pack)

```text
init → plan-template/plan-custom → prepare → (spawn воркера) → mark-spawned
     → complete → checkpoint (accept | accept_with_limits | repair | block)
     → [prepare --repair-issue ID → ... → checkpoint]
     → finish (scorecard / decision)
```

Ключевые команды:

| Команда | Назначение |
|---|---|
| `init` | Создать Run Pack: request, источники, baseline, операция, проект |
| `plan-template` / `plan-custom` | Зафиксировать маршрут или собственный план |
| `prepare` | Собрать полный worker packet для узла |
| `mark-spawned` | Привязать реальный ID запущенного воркера |
| `complete` | Проверить и сохранить результат узла |
| `checkpoint` | Решение директора: принять, принять с лимитами, ремонт, блок |
| `prepare --repair-issue ID` | Ремонт конкретной находки конкретным владельцем |
| `issue-decision` | Закрыть или понизить находку с обоснованием |
| `record-stop` | Зафиксировать остановку воркера без принятия partial |
| `extend-budget` | Продолжить бюджет только по явному запросу пользователя |
| `finish` | Выдача: `publication_ready`, `requested_deliverable_ready`, `best_effort_not_ready`, `blocked` и т.д. |

Проверки в процессе:

- `text-check` — объём, формат, пунктуация.
- `semantic-scan` / `lock-terms` — покрытие смыслов и закреплённые термины.
- `punctuation-scan` — пунктуация по выбранному пресету.
- `apply-patches` — точечные патчи HTML/Markdown.
- `import-artifact` / `bind-source` / `add-source` — привязка и добавление источников.
- `collection-plan`, `collection-members`, `bind-collection-member` — коллекции.

При финише с SEO-входами создаются отдельные `seo-report.md` и
`seo-coverage.json` с хешами текущего файла, счётчиками зон и остаточными
суждениями.

---

## Этап E. BAR-маршруты: отчёт релевантности как ТЗ

БАР собирает свою страницу и конкурентов из выдачи и отдаёт XLSX-отчёт
(«Скачать XLSX»). Директор принимает его как расширенный task-report:

```sh
python3 -X utf8 "$PLUGIN_ROOT/director/scripts/director_runtime.py" init \
  --workspace "$PWD" --request "$PWD/request.md" --run-id bar-run \
  --operation create --source /absolute/task-report-kupit-vpn.xlsx
```

- `bar` — создать страницу по отчёту.
- `bar-optimize` — дожать существующую страницу: нужны
  `--operation optimize --baseline FILE`.

Как читается отчёт:

- дельта в шкале плагина: `конкуренты − у нас` (плюс = добавить, минус = сократить);
- writer gate берёт TXT/H-леммы с importance строго выше 40;
- N-граммы и фразы БАР — semantic seeds, а не точные вхождения;
- корпус уже собран: повторно парсить выдачу запрещено.

Для 3set.tech это единственный SEO-источник: в Project Pack активен
editorial intent `bar-only-seo-source` — отчёт БАР вместо SEO-ТЗ seomeat.app.
Если отчёта нет, производство останавливается и запрашивает его.

---

## Этап F. Коллекции и серии

- `collection-plan` / `collection-members` / `bind-collection-member` в Director.
- `portfolio-reviewer` проверяет всю коллекцию и пары страниц.
- Legacy-команды серий: `series-check`, `series-structure-check`,
  `series-resolve-requests`, `series-bind-reports`, `series-structure-diff`,
  `series-state-commit`, `series-review-*`, `series-finalize`.

Когда применять: хаб «VPN для устройств» + спицы (iOS, Android, Windows,
macOS, TV, роутер) или серия статей блога.

---

## Этап G. Полный маршрут для 3set.tech: рекомендуемая последовательность

### Фаза 1. Фундамент (сделано)

- [x] Project Pack `~/Documents/3set-tech`.
- [x] Бриф с фактами white.3set.online (ревизия 1).
- [x] Knowledge Base: 8 страниц референса.
- [x] Настройки: пунктуация `soft`, без публичных ссылок, PDF разрешены.

### Фаза 2. Обучение всех профилей

1. `style` — 9 блоков Style Policy v2 по образцам white.3set.online.
2. `humanization` — watchlist и примеры хорошего/плохого текста.
3. `research_citations` — приоритет первичных источников (протоколы,
   регуляторы), исключения для агрегаторов.
4. `visuals` — палитра и типографика сайта.
5. Опционально: слепое A/B двух вариантов style-политики.

### Фаза 3. Пилотная страница

- `create` + маршрут `article-project` для статьи блога
  («VPN не работает: диагностика»).
- Или `landing-project` для главной 3set.tech.
- После выдачи: аудит `audit-existing` по готовой странице.

### Фаза 4. Масштабирование

- Устройства: `landing-project` (iOS, Android, Windows, macOS, TV, роутер).
- Протоколы: `article-project` (VLESS Reality, Shadowsocks, WireGuard).
- Диагностика: `article-project`.
- Цены и сравнения: `article-project` / `rating-project`.
- Хаб устройств: `collection` + `portfolio-reviewer`.

### Фаза 5. Поддержка

- `optimize-project` для дожима по свежим данным.
- `bar` / `bar-optimize` для страниц под конкретные запросы.
- `local-edit` для мелких правок.
- `audit-existing` по расписанию.
- Повторное обучение профилей по фидбеку.

---

## Быстрые примеры команд

```sh
# Статья по отчёту БАР
python3 -X utf8 "$PLUGIN_ROOT/director/scripts/director_runtime.py" init \
  --workspace "$PWD" --request request.md --run-id bar-article \
  --operation create --source /abs/task-report.xlsx --route bar

# Дожим существующей страницы
python3 -X utf8 "$PLUGIN_ROOT/director/scripts/director_runtime.py" init \
  --workspace "$PWD" --request request.md --run-id bar-opt \
  --operation optimize --baseline page.html --source /abs/task-report.xlsx \
  --route bar-optimize

# Аудит готовой страницы
python3 -X utf8 "$PLUGIN_ROOT/director/scripts/director_runtime.py" init \
  --workspace "$PWD" --request request.md --run-id audit-1 \
  --operation audit --baseline page.html --route audit-existing --prepare-first

# Локальная правка
python3 -X utf8 "$PLUGIN_ROOT/director/scripts/director_runtime.py" init \
  --workspace "$PWD" --request request.md --run-id fix-1 \
  --operation edit --baseline page.md --route local-edit --prepare-first
```

`$PLUGIN_ROOT` = `~/.config/opencode/seomeat-killer-copywriters`.

---

## Текущее состояние обучения (11 декабря 2026)

| Профиль | Кандидат | Независимое ревью | Активация |
|---|---|---|---|
| `style` | Style Policy v2: 12 правил, 11 evidence, 3 источника | pass (`training-review-ec55b586…`) | **active**, v2 |
| `humanization` | watchlist из 9 категорий клише | pass (`training-review-74e7bdbf…`) | **trained**, v2 |
| `research_citations` | 13 приоритетных доменов | pass (`training-review-b849267a…`) | **trained**, v4 |
| `visuals` | палитра из 10 цветов сайта | pass (`training-review-e56dc784…`) | **trained**, v2 |

Пилотный лендинг 3set.tech прошёл полный маршрут `landing-project`:
публикационное ревью 91/100 → точечный ремонт ссылок устройств → повторное
ревью 88/100 → финиш `publication_ready_with_limits`. Итоговый файл:
`pilot-landing/.seomeat-director/runs/landing-3set-pilot/outputs/final.md`,
отчёт: `.../reports/material-report.json`.

Осталось для полной готовности проекта: завершить онбординг до
`production_readiness` (полный набор подтверждённых бизнес-фактов и
sufficiency-ревью брифа).
