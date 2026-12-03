# Awesome Local-First

**English** · [Русский](README.ru.md)

[![License: CC0](https://img.shields.io/badge/license-CC0--1.0-lightgrey.svg)](LICENSE)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

A curated list of tools and resources for local-first and offline-first software.

Data should remain useful on the device even without a connection. Sync is not a prerequisite for getting work done. This list puts the practical differences next to the links: conflict handling, sync, licensing and maintenance.

**8 entries · 1 categories.**

## Contents

- [CRDT libraries](#crdt-libraries) (8)
- [Engine comparison](docs/comparison.md)
- [Contributing](CONTRIBUTING.md)

## Legend

**CRDT:** yes — built in; no — not built in; optional — integration; unknown — not confirmed; n/a — not applicable.

**Sync:** the replication model, not a guarantee of full offline operation. Licenses refer to the linked component; hosted products may have separate terms.

**Status:** active — recent activity; beta — experimental; stale — no push for over 365 days; archived — retired; dead — link returned 404/410. These are signals, not quality ratings.

See [the JSON catalogue](data/entries.json) for metadata sources. Unknown values stay unknown.

<a id="crdt-libraries"></a>

## CRDT libraries

| Name | Description | CRDT | Sync | License | Status |
| --- | --- | --- | --- | --- | --- |
| [Automerge](https://github.com/automerge/automerge) | JSON-like collaborative documents with automatic merging. | yes | Transport separate | MIT | active |
| [Collabs](https://github.com/composablesys/collabs) | Composable collaborative data structures for TypeScript. | yes | Custom network | Apache-2.0 | stale |
| [Diamond Types](https://github.com/josephg/diamond-types) | Experimental Rust CRDT for collaborative text. | yes | Transport separate | ISC | beta |
| [json-joy](https://github.com/streamich/json-joy) | JSON CRDT implementation and editing utilities. | yes | Transport separate | Apache-2.0 (package) | active |
| [Loro](https://github.com/loro-dev/loro) | CRDTs for collaborative JSON, text and version history. | yes | Transport separate | MIT | active |
| [Rust CRDT](https://github.com/rust-crdt/rust-crdt) | Serializable Rust CRDT primitives (sets, registers, counters). | yes | Transport separate | Apache-2.0 | stale |
| [Yjs](https://github.com/yjs/yjs) | Shared types for text, arrays and maps; lots of editor bindings. | yes | Providers / P2P | MIT | active |
| [Yrs](https://github.com/y-crdt/y-crdt) | Rust implementation of Yjs, with bindings for other languages. | yes | Providers / custom | MIT | active |

## Contributing

Found something missing or misleading? See [CONTRIBUTING.md](CONTRIBUTING.md). PRs in either English or Russian are welcome.

## License

The catalogue's original material is dedicated to the public domain under [CC0 1.0](LICENSE). Third-party projects retain their own licenses.

The point is to spend less time digging through bookmarks and more time building offline-capable software.
