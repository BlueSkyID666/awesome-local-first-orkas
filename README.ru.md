# Awesome Local-First

[English](README.md) · **Русский**

[![Catalogue validation](https://github.com/Onmaynec/awesome-local-first/actions/workflows/validate.yml/badge.svg)](https://github.com/Onmaynec/awesome-local-first/actions/workflows/validate.yml)
[![License: CC0](https://img.shields.io/badge/license-CC0--1.0-lightgrey.svg)](LICENSE)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

Курируемый каталог инструментов и материалов по local-first и offline-first разработке.

Данные на устройстве должны оставаться полезными без сети. Синхронизация — не обязательное условие для работы. Здесь можно сравнить подходы, а не только собрать закладки: у каждой записи есть сведения о конфликтах, синхронизации, лицензии и состоянии проекта.

**72 записей · 8 категорий.**

## Содержание

- [CRDT-библиотеки](#crdt-libraries) (8)
- [Движки синхронизации БД](#sync-engines) (8)
- [Full-stack фреймворки](#full-stack-frameworks) (8)
- [Локальные базы данных](#local-databases) (9)
- [P2P и сети](#p2p-networking) (9)
- [Хранение и сохранность данных](#storage-persistence) (11)
- [Приложения](#applications) (11)
- [Инструменты разработчика](#developer-tools) (8)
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

<a id="full-stack-frameworks"></a>

## Full-stack фреймворки

| Название | Описание | CRDT | Sync | Лицензия | Статус |
| --- | --- | --- | --- | --- | --- |
| [DXOS](https://github.com/dxos/dxos) | SDK децентрализованных приложений с графовым хранилищем ECHO и совместной работой. | yes | P2P / WebRTC | FSL-1.1-Apache-2.0 | active |
| [Evolu](https://github.com/evoluhq/evolu) | Слой данных на SQLite с шифрованной репликацией изменений и собственными ретрансляторами. | yes | Шифрованные ретрансляторы | MIT | active |
| [GUN](https://github.com/amark/gun) | Децентрализованный граф данных с офлайн-хранением и модулями идентификации и безопасности. | yes | P2P / узлы-ретрансляторы | Zlib OR MIT OR Apache-2.0 | active |
| [Instant](https://github.com/instantdb/instant) | Реляционные запросы, офлайн-кэширование, оптимистичные изменения, авторизация и presence. | unknown | Клиент/сервер | Apache-2.0 | active |
| [Jazz](https://github.com/garden-co/jazz) | Реляционный слой данных с подключаемым офлайн-клиентом и декларативными правами (2.0 beta). | unknown | Серверное согласование | MIT | beta |
| [LiveStore](https://github.com/livestorejs/livestore) | Реактивное состояние SQLite на основе синхронизируемого журнала событий. | no | Журнал событий / провайдер | Apache-2.0 | beta |
| [NextGraph](https://github.com/nextgraph-org/nextgraph-rs) | Шифрованный P2P-фреймворк для RDF, форматированного текста и документов; зеркало GitHub. | yes | P2P / брокеры | MIT OR Apache-2.0 | beta |
| [Verdant](https://github.com/a-type/verdant) | Типизированные документы в IndexedDB, опциональный сервер синхронизации и presence. | yes | HTTP / WebSocket | MIT | beta |

<a id="local-databases"></a>

## Локальные базы данных

| Название | Описание | CRDT | Sync | Лицензия | Статус |
| --- | --- | --- | --- | --- | --- |
| [Apache PouchDB](https://github.com/apache/pouchdb) | Документная БД для браузера, совместимая с протоколом репликации CouchDB. | no | Репликация CouchDB | Apache-2.0 | active |
| [Dexie.js](https://github.com/dexie/Dexie.js) | Обёртка IndexedDB с реактивными запросами; синхронизация через опциональный Dexie Cloud. | no | Опциональный Dexie Cloud | Apache-2.0 (library) | active |
| [Fireproof](https://github.com/fireproof-storage/fireproof) | Встраиваемая документная БД с Merkle CRDT и шифрованной контентно-адресуемой синхронизацией. | yes | Шлюзы хранилищ | Apache-2.0 | active |
| [OrbitDB](https://github.com/orbitdb/orbitdb) | Распределённые журналы, документы и key-value хранилища на Merkle CRDT. | yes | IPFS / libp2p | MIT | active |
| [PGlite](https://github.com/electric-sql/pglite) | PostgreSQL в WebAssembly с опциональным постоянным хранилищем и реактивными запросами. | no | Опциональная доставка чтений Electric | Apache-2.0 (wrapper) | beta |
| [Realm JS (community)](https://github.com/realm/realm-js/tree/community) | Локальная объектная БД для JS/TS; community-сборка не включает прекращённый Atlas Device Sync. | no | Нет в community-сборке | Apache-2.0 | active |
| [SQLite](https://sqlite.org/) | Встраиваемый SQL-движок и формат файлов приложения; без встроенной сетевой репликации. | no | Нет; реализуется приложением | Public domain | active |
| [TinyBase](https://github.com/tinyplex/tinybase) | Реактивное хранилище таблиц и ключей с CRDT MergeableStore и адаптерами сохранения. | yes | Синхронизаторы / адаптеры | MIT | active |
| [WatermelonDB](https://github.com/Nozbe/WatermelonDB) | Реактивная БД на основе SQLite для React и React Native; нужен собственный сервер синхронизации. | no | Push/pull API | MIT | active |

<a id="p2p-networking"></a>

## P2P и сети

| Название | Описание | CRDT | Sync | Лицензия | Статус |
| --- | --- | --- | --- | --- | --- |
| [Hypercore](https://github.com/holepunchto/hypercore) | Реплицируемые подписанные журналы с добавлением в конец. | no | Репликация журнала | MIT | active |
| [Hyperswarm](https://github.com/holepunchto/hyperswarm) | Поиск узлов и шифрованные соединения через DHT. | n/a | P2P-транспорт | MIT | active |
| [Iroh](https://github.com/n0-computer/iroh) | QUIC-соединения по публичным ключам с обходом NAT. | n/a | Прямое / ретранслятор | MIT OR Apache-2.0 | active |
| [js-libp2p](https://github.com/libp2p/js-libp2p) | Комбинируемые транспорты, поиск узлов и мультиплексирование потоков. | n/a | P2P-транспорт | Apache-2.0 | active |
| [Kubo (IPFS)](https://github.com/ipfs/kubo) | IPFS-узел на Go для обмена контентно-адресуемыми блоками. | no | P2P / Bitswap | MIT OR Apache-2.0 | active |
| [Nostr NIPs](https://github.com/nostr-protocol/nips) | Спецификации подписанных событий, передаваемых через ретрансляторы. | n/a | Клиент / ретранслятор | Public domain | active |
| [PeerJS](https://github.com/peers/peerjs) | Упрощённый API WebRTC для передачи данных и медиа. | n/a | WebRTC / сигнализация | MIT | active |
| [WebTorrent](https://github.com/webtorrent/webtorrent) | BitTorrent для браузеров (WebRTC) и Node.js. | no | P2P-передача файлов | MIT | active |
| [y-webrtc](https://github.com/yjs/y-webrtc) | Соединяет документы Yjs по WebRTC; нужна сигнализация. | optional | WebRTC-узлы | MIT | stale |

<a id="storage-persistence"></a>

## Хранение и сохранность данных

| Название | Описание | CRDT | Sync | Лицензия | Статус |
| --- | --- | --- | --- | --- | --- |
| [absurd-sql](https://github.com/jlongster/absurd-sql) | Хранит блоки базы SQLite в IndexedDB. | no | Только локально | MIT | stale |
| [idb](https://github.com/jakearchibald/idb) | API IndexedDB на промисах с поддержкой TypeScript. | no | Только локально | ISC | active |
| [idb-keyval](https://github.com/jakearchibald/idb-keyval) | Небольшое асинхронное key-value хранилище на IndexedDB. | no | Только локально | Apache-2.0 | active |
| [Level](https://github.com/Level/level) | Упорядоченное key-value хранилище для Node.js и браузеров. | no | Только локально | MIT | active |
| [LightningFS](https://github.com/isomorphic-git/lightning-fs) | Файловая система браузера на IndexedDB, полезна с isomorphic-git. | no | Только локально | MIT | active |
| [localForage](https://github.com/localForage/localForage) | Асинхронное хранилище браузера с запасными API. | no | Только локально | Apache-2.0 | stale |
| [MMKV](https://github.com/Tencent/MMKV) | Key-value хранилище на mmap для мобильных и других нативных платформ. | no | Только локально | BSD-3-Clause | active |
| [sql.js](https://github.com/sql-js/sql.js) | SQLite в памяти через WASM; импорт и экспорт файла базы. | no | Ручной экспорт | MIT | active |
| [SQLocal](https://github.com/DallasHoff/sqlocal) | SQLite в веб-воркере с сохранением в OPFS. | no | Локально / между вкладками | MIT | active |
| [wa-sqlite](https://github.com/rhashimoto/wa-sqlite) | SQLite WASM с JavaScript VFS для хранения в браузере. | no | Только локально | MIT | active |
| [ZenFS](https://github.com/zen-fs/core) | Файловая система в стиле Node.js со сменными бэкендами, включая браузер. | no | Зависит от бэкенда | LGPL-3.0-or-later | active |

<a id="applications"></a>

## Приложения

| Название | Описание | CRDT | Sync | Лицензия | Статус |
| --- | --- | --- | --- | --- | --- |
| [Actual Budget](https://github.com/actualbudget/actual) | Личный бюджет с локальной копией данных и синхронизацией через сервер. | yes | Свой сервер; опциональное E2EE | MIT | active |
| [AFFiNE](https://github.com/toeverything/AFFiNE) | Рабочее пространство для документов, баз и досок с офлайн-режимом. | yes | Облако / свой сервер | MIT + AFFiNE EE License | active |
| [Anytype (desktop)](https://github.com/anyproto/anytype-ts) | Шифрованное пространство знаний на локальных объектах и any-sync. | yes | P2P / узлы синхронизации | ASAL-1.0 | active |
| [AppFlowy](https://github.com/AppFlowy-IO/AppFlowy) | Рабочее пространство с офлайн-режимом и слоем совместных данных на Yrs. | yes | AppFlowy Cloud / свой сервер | AGPL-3.0 | active |
| [Excalidraw](https://github.com/excalidraw/excalidraw) | Доска для набросков с автосохранением в браузере и офлайн-PWA. | unknown | Опциональная совместная работа | MIT | active |
| [Joplin (clients)](https://github.com/laurent22/joplin) | Офлайн-заметки и задачи, несколько способов синхронизации и E2EE. | unknown | Сервер / облачное хранилище | AGPL-3.0-or-later | active |
| [Logseq (DB version)](https://github.com/logseq/logseq) | Аутлайнер и граф знаний; версия с БД и новый RTC экспериментальны. | unknown | RTC (alpha) | AGPL-3.0 | beta |
| [Obsidian](https://github.com/obsidianmd/obsidian-releases) | Локальные хранилища Markdown с опциональной встроенной или внешней синхронизацией. | unknown | Опциональная Sync / файлы | Proprietary | active |
| [Orkas](https://github.com/Orkas-AI/Orkas) | Рабочая среда для координации ИИ-агентов. Файлы проектов, история и результаты по умолчанию хранятся на устройстве. | unknown | Опциональная облачная синхронизация | MIT | active |
| [SiYuan](https://github.com/siyuan-note/siyuan) | Локальная база знаний с блочными ссылками и снимками данных. | unknown | Опциональная облачная синхронизация | AGPL-3.0 | active |
| [Trilium Notes](https://github.com/TriliumNext/Trilium) | Иерархические заметки и граф знаний; настольный клиент и свой сервер синхронизации. | unknown | Свой сервер синхронизации | AGPL-3.0 | active |

<a id="developer-tools"></a>

## Инструменты разработчика

| Название | Описание | CRDT | Sync | Лицензия | Статус |
| --- | --- | --- | --- | --- | --- |
| [Any-Sync Tools](https://github.com/anyproto/any-sync-tools) | Настройка сети, диагностика соединений и просмотр ACL пространства. | n/a | Диагностика Any-Sync | MIT | active |
| [DB Browser for SQLite](https://github.com/sqlitebrowser/sqlitebrowser) | Настольный интерфейс для просмотра и редактирования файлов SQLite. | n/a | Локальный просмотр | MPL-2.0 OR GPL-3.0-or-later | active |
| [Loro Inspector](https://github.com/loro-dev/loro-inspector) | Просмотр снимков Loro, истории документа и графа изменений. | n/a | Просмотр документа | MIT | stale |
| [OPFS Explorer](https://github.com/hasanbayatme/opfs-explorer) | Панель DevTools для просмотра, экспорта и редактирования файлов OPFS. | n/a | Локальный просмотр | MIT | active |
| [SQLite Viewer](https://github.com/inloop/sqlite-viewer) | Просмотр файлов SQLite в браузере. | n/a | Локальный просмотр | Apache-2.0 | stale |
| [sqlite-utils](https://github.com/simonw/sqlite-utils) | CLI и Python-библиотека для просмотра, импорта и преобразования данных SQLite. | n/a | Локальный просмотр | Apache-2.0 | active |
| [Y-Sweet debugger](https://github.com/jamsocket/y-sweet/tree/main/debugger) | Просмотр содержимого Yjs-документов и состояния присутствия в Y-Sweet. | n/a | Диагностика Y-Sweet | MIT | stale |
| [Yjs Inspector](https://github.com/yjs/yjs-inspector) | Загрузка документа, изучение внутреннего состояния Yjs и экспорт снимка. | n/a | Просмотр документа | MIT | active |

## Участие

Предложите ссылку или исправление — см. [правила](CONTRIBUTING.md#ru). PR на русском или английском приветствуются.

## Лицензия

Содержимое каталога доступно по [CC0 1.0](LICENSE). Условия лицензирования сторонних проектов не меняются.

Хочется, чтобы выбирать архитектуру было проще, чем искать её по закладкам.
