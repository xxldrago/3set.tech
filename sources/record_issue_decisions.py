#!/usr/bin/env python3
"""Record the Director's final issue decisions for the landing pilot."""
import subprocess
import sys

RUNTIME = (
    "/Users/alekseimikhalkin/.config/opencode/seomeat-killer-copywriters/"
    "director/scripts/director_runtime.py"
)
PYTHON = "/opt/homebrew/opt/python@3.14/bin/python3.14"
RUN = (
    "/Users/alekseimikhalkin/Documents/3set-tech/pilot-landing/"
    ".seomeat-director/runs/landing-3set-pilot"
)

DECISIONS = [
    (
        "PUB-DEVICE-LINKS-01",
        "resolve",
        "Повторный ремонт редактора добавил внутренние якорные ссылки из перечня устройств и футера на подразделы настройки; остальной текст сохранён байт-в-байт.",
    ),
    (
        "checkpoint-publication-review-semantic-residual-missing",
        "resolve",
        "Это тот же дефект ссылок устройств; он исправлен и принят в checkpoint узла edit.",
    ),
    (
        "checkpoint-semantic-semantic-duplicates",
        "downgrade_note",
        "Несколько нормализованных фраз встречаются в двух концептах; это не влияет на покрытие и читателя, оставлено как замечание.",
    ),
    (
        "PUB-TELEMETRY-ABSENCE-01",
        "downgrade_minor",
        "Реальная ограниченная формулировка: на странице нет live-показателей; статичный аптайм 99.98% атрибутирован сервису с датой.",
    ),
    (
        "PUB-ROUTER-PLAN-01",
        "downgrade_minor",
        "Доступность настройки роутера по тарифам не уточнена; это ограничение исходных данных, а не выдуманный факт.",
    ),
    (
        "PUB-LOCATION-COUNT-01",
        "downgrade_minor",
        "«Ещё 29 стран» выведено из 41 сервера; число помечено как данные сайта, но требует сверки перед публикацией.",
    ),
    (
        "PUB-GEO-PROXIMITY-01",
        "downgrade_minor",
        "Рейтинг близости не подкреплён замером; формулировку нужно смягчить при следующей правке.",
    ),
]


def main() -> int:
    for issue, decision, reason in DECISIONS:
        result = subprocess.run(
            [
                PYTHON, "-X", "utf8", RUNTIME, "issue-decision",
                "--run-root", RUN, "--issue", issue,
                "--decision", decision, "--reason", reason,
            ],
            capture_output=True,
            text=True,
        )
        print(issue, "->", decision, "exit", result.returncode)
        if result.returncode != 0:
            print(result.stdout[-500:], result.stderr[-500:])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
