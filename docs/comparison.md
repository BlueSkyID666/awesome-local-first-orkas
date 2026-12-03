# Comparing sync approaches

[Русский](comparison.ru.md) · [Catalogue](../README.md)

A read-through sync engine, a replicated database and a CRDT library solve different
parts of the problem. Before choosing one, decide what happens with an offline write:
where it is stored, how it is sent, and who resolves conflicting edits.

## Database replication and synchronization

| Engine | Local data | Offline writes | Conflict handling | Transport / backend |
| --- | --- | --- | --- | --- |
| [Electric](https://electric.ax/docs/sync/) | Postgres subsets delivered to clients | Not supplied by the read-path engine | Application write path | HTTP shapes; Postgres |
| [PowerSync](https://github.com/powersync-ja/powersync-service) | SQLite | Client queue | Backend/application policy | PowerSync service; supported backend DB |
| [cr-sqlite](https://github.com/vlcn-io/cr-sqlite) | SQLite | Local SQLite changes | Convergent replicated tables | Bring your own transport |
| [Triplit](https://github.com/aspen-cloud/triplit) | Pluggable client store | Yes | Field-level CRDT merge | Triplit server / WebSocket |
| [Zero](https://zero.rocicorp.dev/docs/connection) | Synced query data | Rejected once disconnected; short reconnect queue | Server reconciliation | Zero cache + application server |
| [CouchDB](https://github.com/apache/couchdb) | Documents in independent DB instances | Yes, on a local instance | Revision conflicts | HTTP replication |
| [RxDB](https://rxdb.info/replication.html) | Local document store | Yes | Conflict handler; optional CRDT plugin | Custom push/pull or adapter |
| [Sync Gateway](https://github.com/couchbase/sync_gateway) | Couchbase Lite | Client DB supports local writes | Component-specific conflict policy | Couchbase Sync Gateway / Server |

Not all rows are full local-first stacks. In particular, Electric delivers reads;
your application still needs a write strategy. Zero's offline limits are documented
in its connection guide. Treat a short disconnect differently from days offline.

## CRDT building blocks

| Library | Data model | What you still need |
| --- | --- | --- |
| [Automerge](https://github.com/automerge/automerge) | JSON-like document | Storage, transport and peer identity |
| [Yjs](https://github.com/yjs/yjs) | Shared types (text, maps, arrays) | A provider and persistence |
| [Loro](https://github.com/loro-dev/loro) | Collaborative JSON, text, history | A sync and persistence layer |
| [Yrs](https://github.com/y-crdt/y-crdt) | Yjs-compatible types in Rust | Bindings and transport for your platform |
| [Diamond Types](https://github.com/josephg/diamond-types) | Collaborative text | Storage and communication; still experimental |

CRDTs can converge at the data-structure level; they do not automatically enforce
business rules, protect private data or settle every semantic conflict.

## What to test before committing

- Create records with the network disconnected and restart the app.
- Edit the same record on two devices, reconnect in both orders, and inspect results.
- Repeat with a delete, schema migration and expired authorization.
- Measure local storage growth, recovery and initial sync on your real workload.

This is a qualitative comparison, not a benchmark. Check the linked upstream
documentation for the version and license of the component you intend to deploy.
