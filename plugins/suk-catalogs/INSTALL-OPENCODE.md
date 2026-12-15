# СУК Каталоги 0.2.4 в OpenCode

Отдельный короткий SEOMEAT-плагин для каталогов магазинов: обучение магазину и
стилю, шаблоны посадок, тексты категорий и описания товаров. Не путать с
основным СУК (`seomeat-killer-copywriters`).

## Раскладка

| Путь | Назначение |
|---|---|
| `~/.config/opencode/suk-catalogs/` | Полное дерево плагина (этот каталог) |
| `~/.config/opencode/skills/suk-catalogs` | Симлинк на `suk-catalogs/skills/suk-catalogs` |
| `~/.local/share/suk-catalogs/` | Кэш магазинов по умолчанию (или `--cache` проекта) |

`ABS_PLUGIN` = `~/.config/opencode/suk-catalogs` (абсолютный путь, симлинк скилла
резолвится: SKILL.md лежит в `ABS_PLUGIN/skills/suk-catalogs/SKILL.md`).

## Команды

```sh
python3 -B "$HOME/.config/opencode/suk-catalogs/catalog.py" --help
```

## XLSX-ТЗ

`intake.py` использует канонический адаптер `vendor/seo_tz.py` и openpyxl,
положенный в `vendor/packages/`:

```sh
PYTHONPATH="$HOME/.config/opencode/suk-catalogs/vendor/packages" \
  python3 -B "$HOME/.config/opencode/suk-catalogs/intake.py" --source TZ.xlsx --output task.json
```

## Обновление

Распакуйте новый `suk-catalogs-0.2.x-codex.zip`, замените дерево
`~/.config/opencode/suk-catalogs/` и заново добавьте openpyxl и et_xmlfile в
`vendor/packages/`, если их там не будет. Симлинк скилла переживает замену.
