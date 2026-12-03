"""Keep both catalogues in step with data/entries.json."""
import argparse
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/entries.json"
LANGS = ("en", "ru")
STATUSES = ("active", "beta", "stale", "archived", "dead")
CRDT = ("yes", "no", "optional", "unknown", "n/a")
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
REPO = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")


def validate(data):
    categories = {}
    seen_ids, seen_urls = set(), set()
    for cat in data["categories"]:
        slug = cat["id"]
        if not SLUG.fullmatch(slug) or slug in categories:
            raise ValueError(f"Bad or duplicate category: {slug}")
        if any(not cat.get(lang, "").strip() for lang in LANGS):
            raise ValueError(f"Missing category translation: {slug}")
        categories[slug] = cat
    for entry in data["entries"]:
        ident = entry["id"]
        url = entry["url"]
        if not SLUG.fullmatch(ident) or ident in seen_ids:
            raise ValueError(f"Bad or duplicate id: {ident}")
        if entry["category"] not in categories:
            raise ValueError(f"Unknown category: {ident}")
        parsed = urlsplit(url)
        if parsed.scheme not in ("https", "http") or not parsed.hostname or parsed.username or parsed.password:
            raise ValueError(f"Bad URL: {url}")
        key = url.rstrip("/").lower()
        if key in seen_urls:
            raise ValueError(f"Duplicate URL: {url}")
        if entry["crdt"] not in CRDT or entry["status"] not in STATUSES:
            raise ValueError(f"Bad metadata: {ident}")
        if entry["stage"] not in ("active", "beta", "archived"):
            raise ValueError(f"Invalid stage: {ident}")
        if entry.get("repo") and not REPO.fullmatch(entry["repo"]):
            raise ValueError(f"Bad GitHub repository: {ident}")
        if any(not entry.get(field, "").strip() for field in ("name", "license", "source")):
            raise ValueError(f"Missing metadata: {ident}")
        source = urlsplit(entry["source"])
        if source.scheme not in ("http", "https") or not source.hostname:
            raise ValueError(f"Invalid source: {ident}")
        for field in ("description", "sync"):
            for lang in LANGS:
                if not entry[field].get(lang, "").strip():
                    raise ValueError(f"Missing {field}.{lang}: {ident}")
        seen_ids.add(ident)
        seen_urls.add(key)
    return data


def cell(value):
    return value.replace("|", r"\|").replace("\n", " ").strip()


def render(data, lang):
    ru = lang == "ru"
    categories = data["categories"]
    entries = data["entries"]
    counts = {c["id"]: sum(e["category"] == c["id"] for e in entries) for c in categories}
    published = [c for c in categories if counts[c["id"]]]
    intro = (
        "Курируемый каталог инструментов и материалов по local-first и offline-first разработке."
        if ru else "A curated list of tools and resources for local-first and offline-first software."
    )
    lines = [
        "# Awesome Local-First",
        "",
        "[English](README.md) · **Русский**" if ru else "**English** · [Русский](README.ru.md)",
        "",
        "[![Catalogue validation](https://github.com/Onmaynec/awesome-local-first/actions/workflows/validate.yml/badge.svg)](https://github.com/Onmaynec/awesome-local-first/actions/workflows/validate.yml)",
        "[![License: CC0](https://img.shields.io/badge/license-CC0--1.0-lightgrey.svg)](LICENSE)",
        "[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)",
        "",
        intro, "",
        ("Данные на устройстве должны оставаться полезными без сети. Синхронизация — не обязательное условие для работы. "
         "Здесь можно сравнить подходы, а не только собрать закладки: у каждой записи есть сведения о конфликтах, синхронизации, лицензии и состоянии проекта."
         if ru else "Data should remain useful on the device even without a connection. Sync is not a prerequisite for getting work done. "
         "This list puts the practical differences next to the links: conflict handling, sync, licensing and maintenance."),
        "",
        (f"**{len(entries)} записей · {len(published)} категорий.**" if ru else f"**{len(entries)} entries · {len(published)} categories.**"),
        "",
        "## Содержание" if ru else "## Contents", "",
    ]
    lines.extend(f"- [{c[lang]}](#{c['id']}) ({counts[c['id']]})" for c in published)
    lines += [
        "- [Сравнение движков](docs/comparison.ru.md)" if ru else "- [Engine comparison](docs/comparison.md)",
        "- [Как дополнить каталог](CONTRIBUTING.md#ru)" if ru else "- [Contributing](CONTRIBUTING.md)",
        "- [План развития](ROADMAP.md)" if ru else "- [Roadmap](ROADMAP.md)",
        "",
        "## Обозначения" if ru else "## Legend", "",
        ("**CRDT:** yes — встроены, no — не предусмотрены, optional — отдельная интеграция, unknown — не подтверждено, n/a — неприменимо."
         if ru else "**CRDT:** yes — built in; no — not built in; optional — integration; unknown — not confirmed; n/a — not applicable."),
        "",
        ("**Sync:** модель синхронизации, а не гарантия полноценной офлайн-работы. Лицензия относится к указанному репозиторию или компоненту; сервисы могут иметь другие условия."
         if ru else "**Sync:** the replication model, not a guarantee of full offline operation. Licenses refer to the linked component; hosted products may have separate terms."),
        "",
        ("**Status:** active — недавняя активность, beta — экспериментальная стадия, stale — не было push более 365 дней, archived — архивирован, dead — ссылка возвращает 404/410. Это ориентиры, не оценка качества."
         if ru else "**Status:** active — recent activity; beta — experimental; stale — no push for over 365 days; archived — retired; dead — link returned 404/410. These are signals, not quality ratings."),
        "",
        ("Источники метаданных доступны в [JSON](data/entries.json). Неизвестные данные обозначаются как unknown."
         if ru else "See [the JSON catalogue](data/entries.json) for metadata sources. Unknown values stay unknown."),
        "",
    ]
    for cat in published:
        lines += [f'<a id="{cat["id"]}"></a>', "", f"## {cat[lang]}", "",
                  "| Название | Описание | CRDT | Sync | Лицензия | Статус |" if ru
                  else "| Name | Description | CRDT | Sync | License | Status |",
                  "| --- | --- | --- | --- | --- | --- |"]
        for e in sorted((e for e in entries if e["category"] == cat["id"]), key=lambda e: e["name"].casefold()):
            values = [f"[{cell(e['name'])}]({e['url']})", e["description"][lang], e["crdt"], e["sync"][lang], e["license"], e["status"]]
            lines.append("| " + " | ".join(cell(v) for v in values) + " |")
        lines.append("")
    lines += [
        "## Участие" if ru else "## Contributing", "",
        ("Предложите ссылку или исправление — см. [правила](CONTRIBUTING.md#ru). PR на русском или английском приветствуются."
         if ru else "Found something missing or misleading? See [CONTRIBUTING.md](CONTRIBUTING.md). PRs in either English or Russian are welcome."),
        "",
        "## Лицензия" if ru else "## License", "",
        ("Содержимое каталога доступно по [CC0 1.0](LICENSE). Условия лицензирования сторонних проектов не меняются."
         if ru else "The catalogue's original material is dedicated to the public domain under [CC0 1.0](LICENSE). Third-party projects retain their own licenses."),
        "",
        ("Хочется, чтобы выбирать архитектуру было проще, чем искать её по закладкам." if ru
         else "The point is to spend less time digging through bookmarks and more time building offline-capable software."),
        "",
    ]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="fail if a README differs from the catalogue")
    args = parser.parse_args()
    data = validate(json.loads(DATA.read_text(encoding="utf-8")))
    stale = []
    for lang, filename in (("en", "README.md"), ("ru", "README.ru.md")):
        path = ROOT / filename
        expected = render(data, lang)
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != expected:
                stale.append(filename)
        else:
            path.write_text(expected, encoding="utf-8")
    if stale:
        parser.exit(1, "Run python scripts/render.py: " + ", ".join(stale) + "\n")


if __name__ == "__main__":
    main()
