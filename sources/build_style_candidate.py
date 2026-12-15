#!/usr/bin/env python3
"""Build the 3set.tech Style Policy v2 candidate from white.3set.online samples."""
import hashlib
import json
from pathlib import Path

ROOT = Path("/Users/alekseimikhalkin/Documents/3set-tech")
SOURCES = ROOT / "sources" / "white-3set-online"
OUT = ROOT / "sources" / "style-policy-candidate.json"


def sha256_text(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


TEXTS = {
    "src-home": SOURCES / "home.txt",
    "src-diagnostic": SOURCES / "blog-vpn-ne-rabotaet.txt",
    "src-editorial": SOURCES / "editorial-policy.txt",
}
TEXT = {key: path.read_text(encoding="utf-8") for key, path in TEXTS.items()}

SOURCES_META = [
    {
        "source_id": "src-home",
        "source_type": "reference_text",
        "role": "Лендинг VPN-сервиса: оффер, тарифы, FAQ, тон бренда",
        "contexts": {
            "formats": ["landing_page"],
            "channels": ["website"],
            "platforms": ["web"],
            "audiences": ["ru_vpn_users"],
            "authors": ["3set_editorial"],
        },
        "locator": "home.txt",
    },
    {
        "source_id": "src-diagnostic",
        "source_type": "reference_text",
        "role": "Статья-диагностика: структура решения проблемы и ограничения",
        "contexts": {
            "formats": ["blog_article"],
            "channels": ["website"],
            "platforms": ["web"],
            "audiences": ["ru_vpn_users"],
            "authors": ["3set_editorial"],
        },
        "locator": "blog-vpn-ne-rabotaet.txt",
    },
    {
        "source_id": "src-editorial",
        "source_type": "reference_text",
        "role": "Редакционная политика: правила фактов, ограничений и запретов",
        "contexts": {
            "formats": ["editorial_policy"],
            "channels": ["website"],
            "platforms": ["web"],
            "audiences": ["ru_vpn_users"],
            "authors": ["3set_editorial"],
        },
        "locator": "editorial-policy.txt",
    },
]

EVIDENCE_SPEC = [
    ("ev-home-lead", "src-home", "Приватный и стабильный доступ. Виртуальная частная сеть нового поколения: VLESS Reality, Shadowsocks, WireGuard", "home.txt:13"),
    ("ev-home-offer", "src-home", "Серверы держат до 1 Гбит/с, а ключ выдаётся автоматически через 1 минуту после оплаты", "home.txt:13"),
    ("ev-home-support", "src-home", "Отвечаем в Telegram и в чате на сайте за ~5 минут.", "home.txt:54"),
    ("ev-diag-lead", "src-diagnostic", "Подписка не добавляется, серверы красные, подключено без интернета? Определите симптом и почините.", "blog-vpn-ne-rabotaet.txt:23"),
    ("ev-diag-limits", "src-diagnostic", "Диагностика основана на типовых ошибках клиентов и сообщениях пользователей.", "blog-vpn-ne-rabotaet.txt:122"),
    ("ev-diag-steps", "src-diagnostic", "Отключите второй VPN или прокси.", "blog-vpn-ne-rabotaet.txt:42"),
    ("ev-ed-limits", "src-editorial", "Указывать ограничения: когда совет не работает.", "editorial-policy.txt:16"),
    ("ev-ed-task", "src-editorial", "Отвечать на задачу пользователя, а не пересказывать ключевые фразы.", "editorial-policy.txt:15"),
    ("ev-ed-fact", "src-editorial", "Отделять факт, интерпретацию и гипотезу.", "editorial-policy.txt:18"),
    ("ev-ed-no-invent", "src-editorial", "Не выдумывать цитаты, тесты, частотность и результаты.", "editorial-policy.txt:17"),
    ("ev-ed-no-promises", "src-editorial", "Не обещать позиции, трафик, обход всех блокировок или полную анонимность.", "editorial-policy.txt:19"),
]

for evidence_id, source_id, excerpt, locator in EVIDENCE_SPEC:
    if excerpt not in TEXT[source_id]:
        raise SystemExit(f"excerpt not found: {evidence_id} in {source_id}")


def rule(
    rule_id,
    instruction,
    description,
    applies_to,
    strength,
    evidence_refs,
    check,
    *,
    origin="reference_pattern",
    exceptions=None,
    pattern_steps=None,
    replaces_rule_ids=None,
):
    return {
        "rule_id": rule_id,
        "instruction": instruction,
        "description": description,
        "applies_to": applies_to,
        "exceptions": exceptions or [],
        "pattern_steps": pattern_steps or [],
        "strength": strength,
        "evidence_refs": evidence_refs,
        "origin": origin,
        "check": check,
        "replaces_rule_ids": replaces_rule_ids or [],
    }


style_core = {
    "context": [
        rule(
            "ctx-practical-reader",
            "Писать для русскоязычного читателя, который решает практическую задачу с VPN.",
            "Материал объясняет задачу и даёт применимые шаги; теория и термины служат только объяснению решения.",
            ["ru_vpn_users"],
            "preferred",
            ["ev-home-lead", "ev-diag-lead"],
            "Понятно ли из первого абзаца, какую задачу читателя решает материал?",
        ),
    ],
    "voice": [
        rule(
            "voice-calm-expert",
            "Держать спокойный экспертный тон: уверенность без хайпа и восклицаний.",
            "Автор говорит как инженер поддержки: коротко объясняет причину, называет границы применимости и не продаёт любой ценой.",
            ["all_materials"],
            "preferred",
            ["ev-home-lead", "ev-diag-lead"],
            "Нет ли рекламного давления, обещаний и восклицаний ради эмоции?",
        ),
        rule(
            "voice-honest-limits",
            "Честно называть ограничения и не обещать невозможного.",
            "Вместо гарантий обхода блокировок или полной анонимности автор пишет, что проверено, а что зависит от сети и клиента.",
            ["all_materials"],
            "preferred",
            ["ev-ed-limits", "ev-diag-limits"],
            "Названо ли, когда совет не работает и что остаётся за пределами проверки?",
        ),
        rule(
            "voice-task-first",
            "Отвечать на задачу пользователя, а не пересказывать ключевые фразы.",
            "Ключевые слова встраиваются в ответ по смыслу; текст не превращается в набор запросов.",
            ["all_materials"],
            "preferred",
            ["ev-ed-task", "ev-diag-lead"],
            "Можно ли убрать ключевую фразу без потери ответа? Если нет, она встроена не по смыслу.",
        ),
    ],
    "language_rules": [
        rule(
            "lang-plain-terms",
            "Объяснять термины простыми словами и называть протоколы точно.",
            "Названия протоколов и клиентов остаются точными, а механизм объясняется бытовым языком рядом.",
            ["technical_materials"],
            "situational",
            ["ev-home-lead"],
            "Поймёт ли термин читатель без технического бэкграунда?",
        ),
        rule(
            "lang-fact-vs-hypothesis",
            "Отделять факт, интерпретацию и гипотезу и не выдумывать доказательства.",
            "Числовое утверждение либо подтверждено, либо явно помечено как предположение; вымышленные примеры и замеры не приводятся.",
            ["all_materials"],
            "situational",
            ["ev-ed-fact", "ev-ed-no-invent"],
            "Каждое числовое утверждение подтверждено или помечено как предположение?",
        ),
    ],
    "sentence_rules": [
        rule(
            "sent-short-action",
            "В инструкциях использовать короткие императивные предложения.",
            "Один шаг на предложение: сначала действие, затем при необходимости пояснение в отдельной фразе.",
            ["instructions", "troubleshooting"],
            "preferred",
            ["ev-diag-steps", "ev-home-support"],
            "Можно ли выполнить шаг сразу, не разбирая длинную конструкцию?",
        ),
    ],
    "paragraph_patterns": [
        rule(
            "para-answer-first",
            "Начинать абзац с ответа или симптома, детали давать после.",
            "Лид называет проблему словами читателя и сразу показывает, что будет дальше; предыстория не откладывает решение.",
            ["blog_article", "landing_page"],
            "situational",
            ["ev-diag-lead"],
            "Первый абзац уже отвечает или только подводит к ответу?",
        ),
    ],
    "article_patterns": [
        rule(
            "art-problem-to-fix",
            "Строить диагностический материал как «симптом → проверка → что делать → когда в поддержку → FAQ → ограничения».",
            "Каждый раздел отвечает на один вопрос читателя; переходы связаны с предыдущим шагом проверки.",
            ["blog_article"],
            "situational",
            ["ev-diag-lead", "ev-diag-limits"],
            "Можно ли по структуре восстановить последовательность действий читателя?",
        ),
        rule(
            "art-faq-close",
            "Завершать материал FAQ и явным блоком ограничений.",
            "FAQ снимает типовые сомнения, а блок ограничений честно говорит, что материал не проверил.",
            ["blog_article", "editorial_policy"],
            "preferred",
            ["ev-diag-limits", "ev-ed-limits"],
            "Есть ли после FAQ честный блок ограничений?",
        ),
    ],
    "good_examples": [
        {
            "example_id": "gex-diag-lead",
            "text": "Подписка не добавляется, серверы красные, подключено без интернета? Определите симптом и почините.",
            "function": "Лид диагностики: называет симптомы словами читателя и обещает конкретное действие",
            "evidence_ref": "ev-diag-lead",
            "supports_rule_ids": ["para-answer-first", "art-problem-to-fix"],
        },
        {
            "example_id": "gex-home-offer",
            "text": "Серверы держат до 1 Гбит/с, а ключ выдаётся автоматически через 1 минуту после оплаты",
            "function": "Оффер с измеримыми преимуществами вместо оценочных прилагательных",
            "evidence_ref": "ev-home-offer",
            "supports_rule_ids": ["voice-calm-expert", "lang-fact-vs-hypothesis"],
        },
    ],
    "anti_patterns": [
        {
            "anti_pattern_id": "anti-hype-promises",
            "description": "Обещания обхода любых блокировок, полной анонимности или гарантированных позиций вместо проверяемых утверждений.",
            "repair": "Заменить обещание на проверяемый факт и явно назвать ограничение.",
            "origin": "derived_from_positive_rule",
            "rule_refs": ["voice-honest-limits"],
            "evidence_refs": ["ev-ed-limits", "ev-diag-limits"],
        },
        {
            "anti_pattern_id": "anti-keyword-retelling",
            "description": "Пересказ ключевых фраз вместо ответа на задачу читателя.",
            "repair": "Сформулировать ответ на вопрос, затем встроить ключевые слова по смыслу.",
            "origin": "derived_from_positive_rule",
            "rule_refs": ["voice-task-first"],
            "evidence_refs": ["ev-ed-task", "ev-diag-lead"],
        },
    ],
    "quality_checks": [
        {
            "check_id": "qc-limits",
            "question": "Названы ли ограничения совета: когда он не работает?",
            "repair": "Добавить честную границу применимости рядом с советом.",
            "severity": "advisory",
            "rule_refs": ["voice-honest-limits"],
        },
        {
            "check_id": "qc-facts",
            "question": "Все цифры и утверждения проверяемы и отделены от гипотез?",
            "repair": "Убрать выдуманные тесты и показатели, пометить предположения.",
            "severity": "advisory",
            "rule_refs": ["lang-fact-vs-hypothesis"],
        },
        {
            "check_id": "qc-task-first",
            "question": "Первый абзац отвечает на задачу читателя?",
            "repair": "Переписать лид от симптома к обещанному решению.",
            "severity": "advisory",
            "rule_refs": ["para-answer-first", "voice-task-first"],
        },
    ],
}

style_policy = {
    "style_core": style_core,
    "format_overlays": [],
    "sources": [],
    "evidence": [],
}

for meta in SOURCES_META:
    path = TEXTS[meta["source_id"]]
    style_policy["sources"].append(
        {
            "source_id": meta["source_id"],
            "source_ref": f"training/style-sources/{sha256_file(path)}.txt",
            "source_type": meta["source_type"],
            "content_sha256": sha256_file(path),
            "role": meta["role"],
            "contexts": meta["contexts"],
        }
    )

for evidence_id, source_id, excerpt, locator in EVIDENCE_SPEC:
    style_policy["evidence"].append(
        {
            "evidence_id": evidence_id,
            "source_id": source_id,
            "excerpt": excerpt,
            "locator": locator,
            "excerpt_sha256": sha256_text(excerpt),
        }
    )

OUT.write_text(json.dumps(style_policy, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"wrote {OUT} ({len(json.dumps(style_policy))} bytes)")
