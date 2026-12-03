# Awesome Local-First

[English](README.md) · **Русский**

[![Catalogue validation](https://github.com/Onmaynec/awesome-local-first/actions/workflows/validate.yml/badge.svg)](https://github.com/Onmaynec/awesome-local-first/actions/workflows/validate.yml)
[![License: CC0](https://img.shields.io/badge/license-CC0--1.0-lightgrey.svg)](LICENSE)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

Курируемый каталог инструментов и материалов по local-first и offline-first разработке.

Данные на устройстве должны оставаться полезными без сети. Синхронизация — не обязательное условие для работы. Здесь можно сравнить подходы, а не только собрать закладки: у каждой записи есть сведения о конфликтах, синхронизации, лицензии и состоянии проекта.

**16 записей · 2 категорий.**

## Содержание

- [CRDT-библиотеки](#crdt-libraries) (8)
- [Движки синхронизации БД](#sync-engines) (8)
- [Сравнение движков](docs/comparison.ru.md)
- [Как дополнить каталог](CONTRIBUTING.md#ru)
- [План развития](ROADMAP.md)

## Обозначения

**CRDT:** yes — встроены, no — не предусмотрены, optional — отдельная интеграция, unknown — не подтверждено, n/a — неприменимо.

**Sync:** модель синхронизации, а не гарантия полноценной офлайн-работы. Лицензия относится к указанному репозиторию или компоненту; сервисы могут иметь другие условия.

**Status:** active — недавняя активность, beta — экспериментальная стадия, stale — не было push более 365 дней, archived — архивирован, dead — ссылка возвращает 404/410. Это ориентиры, не оценка качества.

Источники метаданных доступны в [JSON](data/entries.json). Неизвестные данные обозначаются как unknown.

<a id="crdt-libraries"></a>

## CRDT-библиотеки

| Название | Описание | CRDT | Sync | Лицензия | Статус |
| --- | --- | --- | --- | --- | --- |
| [Automerge](https://github.com/automerge/automerge) | Совместно редактируемые JSON-подобные документы с автоматическим слиянием. | yes | Транспорт отдельно | MIT | active |
| [Collabs](https://github.com/composablesys/collabs) | Композиция совместно редактируемых структур данных в TypeScript. | yes | Своя сеть | Apache-2.0 | stale |
| [Diamond Types](https://github.com/josephg/diamond-types) | Экспериментальная Rust-библиотека для совместного редактирования текста. | yes | Транспорт отдельно | ISC | beta |
| [json-joy](https://github.com/streamich/json-joy) | Реализация JSON CRDT и инструменты редактирования. | yes | Транспорт отдельно | Apache-2.0 (package) | active |
| [Loro](https://github.com/loro-dev/loro) | CRDT для совместной работы с JSON, текстом и историей версий. | yes | Транспорт отдельно | MIT | active |
| [Rust CRDT](https://github.com/rust-crdt/rust-crdt) | Сериализуемые CRDT-примитивы Rust: множества, регистры, счётчики. | yes | Транспорт отдельно | Apache-2.0 | stale |
| [Yjs](https://github.com/yjs/yjs) | Общие типы для текста, массивов и словарей; много интеграций с редакторами. | yes | Провайдеры / P2P | MIT | active |
| [Yrs](https://github.com/y-crdt/y-crdt) | Реализация Yjs на Rust с привязками для других языков. | yes | Провайдеры / свой транспорт | MIT | active |

<a id="sync-engines"></a>

## Движки синхронизации БД

| Название | Описание | CRDT | Sync | Лицензия | Статус |
| --- | --- | --- | --- | --- | --- |
| [Apache CouchDB](https://github.com/apache/couchdb) | Документная JSON-БД с репликацией между независимыми узлами. | no | HTTP-репликация | Apache-2.0 | active |
| [Couchbase Sync Gateway](https://github.com/couchbase/sync_gateway) | Синхронизация и управление доступом для клиентов Couchbase Lite. | no | Клиент/сервер | Mixed incl. BUSL-1.1 | active |
| [cr-sqlite](https://github.com/vlcn-io/cr-sqlite) | Расширяет SQLite реплицируемыми таблицами для нескольких авторов. | yes | Транспорт отдельно | MIT | active |
| [Electric](https://github.com/neondatabase/electric) | Передаёт подмножества данных Postgres клиентам; только чтение. | no | Сервер → клиент (HTTP) | Apache-2.0 | active |
| [PowerSync](https://github.com/powersync-ja/powersync-service) | Синхронизация серверной БД с SQLite и клиентская очередь записи. | no | Сервер + очередь записи | Apache-2.0 (service) | active |
| [RxDB](https://github.com/pubkey/rxdb) | Реактивная клиентская БД с настраиваемой push/pull-репликацией. | optional | Свой сервер / плагины | Apache-2.0 (core) | active |
| [Triplit](https://github.com/aspen-cloud/triplit) | Общая база для сервера и клиента с подписками и слиянием полей. | yes | WebSocket, клиент/сервер | AGPL-3.0 | active |
| [Zero](https://github.com/rocicorp/mono) | Реактивные запросы и серверное согласование; после отключения только чтение. | no | Серверное согласование | Apache-2.0 (repo) | active |

## Участие

Предложите ссылку или исправление — см. [правила](CONTRIBUTING.md#ru). PR на русском или английском приветствуются.

## Лицензия

Содержимое каталога доступно по [CC0 1.0](LICENSE). Условия лицензирования сторонних проектов не меняются.

Хочется, чтобы выбирать архитектуру было проще, чем искать её по закладкам.
