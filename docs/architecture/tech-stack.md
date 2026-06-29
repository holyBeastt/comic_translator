# 2. Technology Stack

## 2.1 Selection strategy

Choose mature tools that solve clear requirements. Keep AI providers and browser-specific behavior replaceable. Pin versions in lockfiles and validate them in a platform compatibility matrix.

## 2.2 Stack summary

| Layer | Technology | Purpose |
|---|---|---|
| Extension framework | WXT | Multi-target builds, manifests, entrypoints, Vite development |
| Extension UI | React + TypeScript | Popup, mobile controls, settings, review, overlays |
| Desktop target | Chromium Manifest V3 | Chrome/Edge packaging and service-worker background |
| Android target | Firefox WebExtension | Firefox Android package and event-driven background page |
| Browser abstraction | WXT `browser` API / typed wrappers | Avoid browser-specific calls in shared core |
| Local storage | WebExtension storage + IndexedDB | Settings, durable state, and result cache |
| Extension tests | Vitest, Testing Library, Playwright, web-ext | Unit, component, desktop integration, Firefox lint/run |
| API | Python + FastAPI | Typed HTTP contracts, orchestration, OpenAPI |
| Persistence | SQLAlchemy 2 + Alembic | Transactions, repositories, and migrations |
| Database | PostgreSQL | Sessions, pages, jobs, regions, revisions, ownership |
| Async work | Celery | OCR/translation tasks, retries, routing, time limits |
| Broker/cache | Redis-compatible service | Task broker, locks, rate limits, short-lived coordination |
| Object storage | S3-compatible storage | Temporary images and explicit exports |
| Image processing | OpenCV + Pillow | Decode, normalize, crop, geometry, masks |
| OCR baseline | EasyOCR behind `OcrProvider` | Initial CJK baseline, replaceable later |
| Translation | `TranslationProvider` interface | Hosted provider for MVP, fake/local alternatives |
| JS package manager | pnpm workspaces | Reproducible monorepo dependencies |
| Python package manager | uv | Reproducible Python environment and lockfile |
| Local infrastructure | Docker Compose | API, worker, database, Redis, object storage |
| CI/CD | GitHub Actions | Quality gates, builds, scans, deployment, artifacts |
| Observability | OpenTelemetry + Prometheus-compatible metrics | Correlated traces, metrics, and structured logs |

## 2.3 Extension technology

### WXT

WXT is selected because one codebase can produce browser-specific builds. The project still owns its manifests, permissions, compatibility decisions, and tests. Generated output must be inspected in CI.

Required build targets:

```text
chromium-desktop-mv3
firefox-desktop-compat
firefox-android
```

Firefox desktop is a useful development step before Android because it catches Gecko/WebExtension incompatibilities with easier debugging.

### React and TypeScript

React is used where component state improves maintainability:

- popup and settings;
- Android compact control surface;
- side-panel/review UI where available;
- corrections and status;
- complex overlay content.

Plain TypeScript modules are preferred for DOM discovery, geometry, scheduling, image acquisition, messaging, and browser adapters.

Requirements:

- `strict: true`;
- discriminated unions for messages and states;
- runtime validation at every trust boundary;
- generated API types;
- no `any` in public contracts without documented reason.

### Cross-browser API rule

Shared code must not directly depend on `chrome.*`. Use the WXT `browser` abstraction or a project wrapper:

```ts
interface BrowserPlatform {
  readonly kind: 'chromium-desktop' | 'firefox-android';
  getCurrentTab(): Promise<TabRef>;
  requestHostAccess(origin: string): Promise<boolean>;
  captureVisibleArea(): Promise<CapturedImage>;
  getViewportContext(): Promise<ViewportContext>;
}
```

### Background execution

Chromium MV3 uses an extension service worker. Firefox Android uses an event-driven background script/page rather than assuming Chromium service-worker behavior.

Shared rules:

- listeners are registered at module startup;
- important state is persisted;
- long work is moved to the backend;
- timers use browser alarms where appropriate;
- reconnect and resume logic is explicit;
- no feature assumes the background context remains alive.

### Overlay and browser primitives

- Shadow DOM for style isolation;
- `IntersectionObserver` for viewport priority;
- `ResizeObserver` for overlay geometry;
- `MutationObserver` for lazy loading/navigation;
- IndexedDB for larger result cache;
- WebExtension storage for settings and small durable state.

### Permissions

Start with the smallest permission set. Request optional host access only when direct image acquisition requires it. A denied permission must lead to manual capture or a clear unsupported state.

Avoid continuous capture. Capture is user-initiated or triggered by a bounded page event.

## 2.4 Android-specific technology decisions

Android is delivered through Firefox for Android, not a native app.

Use:

- Firefox-compatible WebExtension manifest;
- `browser_specific_settings.gecko` and `gecko_android` compatibility metadata;
- `web-ext lint` for Android compatibility checks;
- physical Android device testing plus emulator coverage;
- responsive/touch-first extension controls;
- capability detection instead of browser-name assumptions.

Do not depend on desktop-only UI such as a persistent side panel. The Android product must work with an in-page compact panel or popup/action flow.

## 2.5 Backend API

FastAPI provides typed validation, OpenAPI, async HTTP, dependency injection, and a natural Python boundary for image/AI services.

Heavy OCR and translation never run inside the request lifecycle. The API validates input, writes durable state, schedules work, and returns quickly.

Use Pydantic settings, SQLAlchemy, and Alembic. ORM entities are not API schemas. Migrations are immutable after release.

## 2.6 Asynchronous processing

Celery handles expensive work because it supports retries, routing, time limits, and worker scaling.

Rules:

- tasks receive IDs and object references, not image payloads;
- PostgreSQL is the source of truth;
- duplicate delivery is safe;
- retry only transient failures;
- provider quotas and concurrency are bounded;
- CPU, GPU, and rate-limited queues may be separated later.

## 2.7 AI and image processing

Define ports:

```python
class TextRegionDetector(Protocol): ...
class OcrProvider(Protocol): ...
class ReadingOrderResolver(Protocol): ...
class TranslationProvider(Protocol): ...
```

EasyOCR is an initial baseline, not a permanent commitment. OpenCV and Pillow handle safe decoding, resizing, normalization, crops, geometry, and optional masks.

Translation providers must return structured region IDs. OCR text is untrusted input and cannot modify system instructions, invoke tools, or access secrets.

## 2.8 Data storage

- PostgreSQL: durable business state.
- Redis: broker, short-lived locks, throttles, and coordination.
- Object storage: temporary source/intermediate bytes.
- IndexedDB: local compatible result cache.
- WebExtension storage: settings and resumable client state.

Mobile caches have stricter size limits and more aggressive eviction than desktop caches.

## 2.9 Delivery protocol

MVP uses HTTP submission plus polling because it is simpler across desktop and mobile lifecycle changes. Polling supports cursor/revision fields and adaptive backoff.

WebSocket or streaming can be introduced after measuring whether polling harms latency, battery, or server load. Android reconnect behavior must be designed before adopting a persistent connection.

## 2.10 Testing stack

### Extension

- Vitest for pure modules;
- Testing Library for React;
- Playwright for controlled Chromium flows;
- `web-ext lint` for Firefox compatibility;
- Firefox desktop integration testing;
- physical Firefox Android smoke tests;
- Android emulator/ADB automation where reliable.

### Backend

- pytest and pytest-asyncio;
- Compose or Testcontainers integration tests;
- migration tests;
- contract tests against generated OpenAPI;
- worker duplicate-delivery and retry tests.

### AI quality

- curated synthetic/licensed corpus;
- region precision/recall and IoU;
- OCR character error rate by language/orientation;
- human translation rubric;
- latency, memory, and cost benchmarks.

## 2.11 CI/CD

CI stages:

1. formatting, linting, typing;
2. unit and integration tests;
3. OpenAPI generation and contract drift check;
4. Chromium build;
5. Firefox build;
6. `web-ext lint`, including Android compatibility metadata;
7. container builds and vulnerability scanning;
8. SBOM and signed release artifacts;
9. staging deployment and smoke tests.

Publish separate extension artifacts. Never rename one package and assume it supports another browser.

## 2.12 Deployment model

Local development uses Docker Compose for infrastructure while the extension runs in the browser.

Hosted MVP:

- stateless FastAPI replicas;
- independent worker pools;
- managed PostgreSQL/Redis/object storage where affordable;
- TLS, workload identity, secret manager;
- staged extension channels: development, beta, stable.

## 2.13 Alternatives considered

| Alternative | Decision |
|---|---|
| Native Android app first | Deferred; more authentication, navigation, WebView, release, and security work |
| Chrome Android extension | Not a supported target |
| One Chromium-only codebase | Rejected because Android is required |
| Microservices per AI stage | Deferred until measured scaling requires extraction |
| In-process FastAPI background tasks | Rejected for heavy durable work |
| Store images in PostgreSQL | Rejected; use object storage |
| Perfect image reconstruction in MVP | Deferred; overlay value first |

## 2.14 Version policy

- pin dependencies and models;
- record browser minimum versions in release metadata;
- include `gecko_android.strict_min_version` where appropriate;
- test current supported stable releases before promotion;
- support at least one previous compatible API client version;
- document platform capability changes in release notes.
