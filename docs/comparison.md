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

## Application frameworks

| Framework | Client data | Write without network? | Sync / conflict handling |
| --- | --- | --- | --- |
| [Jazz 2.0](https://jazz.tools/docs/setup/web-client/local-first-client) | Local replica when enabled | Yes, in local-first mode | Background upload; server authorization and reconciliation |
| [Evolu](https://www.evolu.dev/docs/relay) | SQLite | Yes | CRDT changes via encrypted relays; direct peer sync is planned |
| [DXOS](https://dxos.org/docs/echo/introduction/) | ECHO graph store | Yes | P2P CRDT replication |
| [Verdant](https://verdant.dev/docs/intro) | IndexedDB documents | Yes | Optional server; HTTP and WebSocket, CRDT metadata |
| [LiveStore](https://github.com/livestorejs/livestore) | Reactive SQLite projection | Yes | Event log, sync provider and custom merge policy |
| [Instant](https://github.com/instantdb/instant) | Client cache | Optimistic mutations; verify durability across restarts | Server sync and rollback |
| [NextGraph](https://github.com/nextgraph-org/nextgraph-rs) | Linked local repositories | Offline-first (alpha) | Encrypted P2P replication, CRDTs |
| [GUN](https://gun.eco/docs/Introduction) | Local graph data | Yes, for stored graph data | Peer replication and conflict resolution |

Jazz's thin client is not an offline database, and a local write can still be
rejected by the server on reconnect. DXOS uses the FSL-1.1-Apache-2.0 source-available
license, not an unrestricted Apache-2.0 license. Check your intended use against
[the actual license](https://github.com/dxos/dxos/blob/main/LICENSE).

## Local databases and stores

| Database | Model / persistence | Replication | Conflict policy |
| --- | --- | --- | --- |
| [SQLite](https://sqlite.org/) | Relational, local file | Separate application layer | Local transactions; remote merging is up to the app |
| [PGlite](https://pglite.dev/docs/sync) | Embedded Postgres / WASM, optional persistence | Optional Electric read-path extension (alpha) | Local transactions; writes to upstream need a separate path |
| [Apache PouchDB](https://pouchdb.com/guides/conflicts.html) | Documents in browser or Node storage | CouchDB-compatible replication | Revision conflicts; app can inspect competing revisions |
| [TinyBase](https://tinybase.org/guides/synchronization/using-a-mergeablestore/) | Reactive tables and values, pluggable persisters | Synchronizer | MergeableStore CRDT; choose a compatible persister |
| [WatermelonDB](https://watermelondb.dev/docs/Implementation/SyncImpl) | Reactive relational data | Pull then push to your backend | Per-column client-wins by default |
| [Fireproof](https://use-fireproof.com/docs/architecture/core/) | Document ledger, encrypted content-addressed blocks | Storage gateways | Merkle CRDT |
| [Dexie.js](https://github.com/dexie/Dexie.js) | IndexedDB | Optional Dexie Cloud | Depends on the chosen sync layer |
| [Realm JS (community)](https://github.com/realm/realm-js/tree/community) | Local object database | No built-in Device Sync | Application-managed |
| [OrbitDB](https://github.com/orbitdb/orbitdb) | Event log, documents, key/value | IPFS and libp2p | Merkle-CRDT operation log |

A local database is useful even without networking. Test persistence explicitly:
an in-memory PGlite instance or TinyBase store is not a durable offline store
until it has an appropriate persistence configuration. Realm's community build
does not include the discontinued Atlas Device Sync service.

## Network and peer discovery

| Component | Network model | Responsibility left to the application |
| --- | --- | --- |
| [js-libp2p](https://github.com/libp2p/js-libp2p) | Configurable peer transports and discovery | Replication protocol and durable data |
| [Hyperswarm](https://github.com/holepunchto/hyperswarm) | DHT peer discovery and encrypted connections | Data exchange and authorization |
| [Iroh](https://github.com/n0-computer/iroh) | QUIC; direct connections with relay fallback | Application protocol and local persistence |
| [Kubo](https://github.com/ipfs/kubo) | IPFS content-addressed blocks | Pinning/availability; mutable data and merge strategy |
| [Nostr](https://github.com/nostr-protocol/nips/blob/master/01.md) | Signed events through relays | Local cache, relay selection and application semantics |
| [y-webrtc](https://github.com/yjs/y-webrtc) | Yjs updates via WebRTC peers and signaling | Durable Yjs storage; verify current maintenance |

Direct connections are not guaranteed behind NAT or restrictive firewalls.
Test with a relay unavailable and after every peer has gone offline.
Content addressing verifies block identity, not continued availability.

## Browser and device persistence

| Component | Storage | Things to check |
| --- | --- | --- |
| [wa-sqlite](https://github.com/rhashimoto/wa-sqlite) | SQLite WASM with VFS choices | Compatibility and transaction/locking constraints of the selected VFS |
| [SQLocal](https://sqlocal.dev/guide/introduction) | SQLite / OPFS | Worker and browser support; multi-tab access |
| [sql.js](https://github.com/sql-js/sql.js) | In-memory SQLite | Explicit export and re-import for durable storage |
| [idb](https://github.com/jakearchibald/idb) | IndexedDB | Schema upgrades, transaction lifetime |
| [ZenFS](https://github.com/zen-fs/core) | Filesystem with swappable backends | Browser adapter requirements and actual durability |
| [MMKV](https://github.com/Tencent/MMKV) | Memory-mapped native key-value store | Platform-specific multi-process behavior and backup |

These stores don't replicate writes across devices for you. Browser storage may
be quota-limited or evicted; test reloads, concurrent tabs and recovery from
a failed save. Treat older adapters such as absurd-sql and localForage as
maintenance-sensitive dependencies, not automatically broken ones.

## Local-first applications in practice

| Application | Local data | Sync | What to watch for |
| --- | --- | --- | --- |
| [Obsidian](https://obsidian.md/help/Files%2Band%2Bfolders/How%2BObsidian%2Bstores%2Bdata) | Markdown files in a vault | Optional Sync or external file sync | Plugins and settings are separate from notes; proprietary app |
| [Logseq (DB)](https://github.com/logseq/logseq) | Local database graph | Experimental RTC | DB version is beta; make backups before using real data |
| [Anytype](https://github.com/anyproto/anytype-ts) | Local encrypted objects | Peer connections and sync nodes | Keep recovery credentials and test export; desktop source-available |
| [Joplin](https://github.com/laurent22/joplin) | Locally stored notes and resources | Optional sync target with E2EE | Client and server have different license terms; test conflict handling |
| [Actual Budget](https://actualbudget.org/docs/getting-started/sync/) | Local budget data | Selected Actual server; optional E2EE | Sync encryption is not local disk encryption; keep independent backups |
| [AFFiNE](https://github.com/toeverything/AFFiNE) | Local workspace data | Optional collaboration server | Backend and native components have separate license terms |
| [Excalidraw](https://github.com/excalidraw/excalidraw) | Browser autosave; offline PWA | Optional live rooms | Export important drawings rather than relying solely on browser storage |

License scope matters: [Obsidian's terms](https://obsidian.md/license) are not an
open-source license; its GitHub entry links to release information, not app source.
[Anytype desktop](https://github.com/anyproto/anytype-ts/blob/develop/LICENSE.md)
uses ASAL-1.0, [AFFiNE](https://github.com/toeverything/AFFiNE/blob/canary/LICENSE)
mixes MIT and EE terms, and [Joplin](https://github.com/laurent22/joplin/blob/dev/LICENSE)
has directory-specific exceptions to the client license.

## Inspecting a broken local-first app

| Symptom | Tool / starting point |
| --- | --- |
| Yjs replicas diverge or a shared type looks wrong | [Yjs Inspector](https://github.com/yjs/yjs-inspector) to examine document state and snapshots |
| Need to explain an unexpected Loro merge | [Loro Inspector](https://github.com/loro-dev/loro-inspector) to walk history and the change graph |
| Y-Sweet presence or document state seems inconsistent | [Y-Sweet debugger source](https://github.com/jamsocket/y-sweet/tree/main/debugger); old hosted documentation redirects |
| SQLite data missing after a restart | [OPFS Explorer](https://github.com/hasanbayatme/opfs-explorer) to check files; open an exported copy in [DB Browser for SQLite](https://github.com/sqlitebrowser/sqlitebrowser) |
| Need repeatable local database inspection | [sqlite-utils](https://github.com/simonw/sqlite-utils) for scripted queries and transformations |
| Any-Sync peers or permissions look wrong | [Any-Sync Tools](https://github.com/anyproto/any-sync-tools) for network diagnostics and ACL inspection |

Use a copy or a synthetic document when debugging. Don't upload private replicas,
credentials or production database snapshots to public inspection tools. A visual
inspector helps explain a failure; it is not evidence that every replica converges.

## What to test before committing

- Create records with the network disconnected and restart the app.
- Edit the same record on two devices, reconnect in both orders, and inspect results.
- Repeat with a delete, schema migration and expired authorization.
- Measure local storage growth, recovery and initial sync on your real workload.

This is a qualitative comparison, not a benchmark. Check the linked upstream
documentation for the version and license of the component you intend to deploy.
