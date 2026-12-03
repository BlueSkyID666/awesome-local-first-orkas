# Contributing / Как помочь

English · [Русский](#ru)

## What belongs here

Tools that make offline use, local data ownership, synchronization or conflict resolution
practical; apps and learning materials with a clear connection to those ideas.
A repository with a local cache alone is not necessarily local-first. Commercial and
source-available tools are welcome if their restrictions are explicit.

- Add one entry (or a small related group) to `data/entries.json`, with original descriptions in English and Russian. A draft translation is fine.
- Use the canonical URL and a stable lowercase ID; avoid duplicate projects and referral links.
- Link to upstream documentation or source code for the license and technical claims. Don't guess; use `unknown`.
- Describe what the component actually does, including whether it needs a server and whether conflict resolution is built in.
- Choose `stage`: `active` for usable maintained projects, `beta` for explicit previews or work in progress, `archived` for formally discontinued projects.
- `status` may change after checks: `stale` means over 365 days without a GitHub push; `dead` means HTTP 404/410. Neither is grounds for silent removal.
- Run `python scripts/render.py` and `python -m unittest discover -s tests`. Include both README files in your PR.

Non-code resources use `n/a` for CRDT where appropriate. Never call something open source
merely because its source is on GitHub. See the [code of conduct](CODE_OF_CONDUCT.md).

<a id="ru"></a>

## На русском

Принимаются инструменты и материалы, непосредственно связанные с local-first: локальное хранение,
работа без сети, синхронизация, разрешение конфликтов и владение данными. Коммерческие решения допустимы,
если явно указать ограничения.

1. Добавьте запись в `data/entries.json`; коротко опишите её на обоих языках. Черновой перевод допустим.
2. Укажите каноническую ссылку, уникальный ID и первоисточник сведений о лицензии и возможностях.
3. Не дублируйте проекты и не используйте партнёрские ссылки. Если сведений нет, пишите `unknown`.
4. Укажите `stage`: `active` — поддерживаемый проект; `beta` — явно экспериментальный; `archived` — официально прекращённый.
5. Скрипт проверяет `status`: `stale` после 365 дней без push, `dead` при HTTP 404/410. Это не повод автоматически удалять запись.
6. Выполните `python scripts/render.py`, затем `python -m unittest discover -s tests` и приложите обе версии README.

Для статей и материалов CRDT может быть `n/a`. Доступный исходный код не равнозначен открытой лицензии.
Общение регулирует [кодекс поведения](CODE_OF_CONDUCT.md).
