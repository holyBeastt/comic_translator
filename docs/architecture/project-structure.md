# 5. Project Structure and Engineering Conventions

## 5.1 Monorepo

```text
comic-translator/
├── apps/
│   ├── extension/
│   ├── api/
│   └── worker/
├── packages/
│   ├── contracts/
│   ├── ui/
│   ├── config/
│   └── test-fixtures/
├── infra/
│   ├── docker/
│   ├── terraform/
│   └── scripts/
├── tests/
│   ├── e2e/
│   ├── android/
│   ├── performance/
│   └── quality/
├── docs/
│   └── adr/
├── .github/
├── AGENTS.md
├── PROJECT_CONTEXT.md
├── CONTRIBUTING.md
├── compose.yaml
├── pnpm-workspace.yaml
├── package.json
├── pyproject.toml
└── README.md
```

A monorepo keeps contracts, documentation, clients, backend, and release artifacts synchronized. It does not permit arbitrary cross-imports.

## 5.2 Extension structure

```text
apps/extension/
├── entrypoints/
│   ├── background.ts
│   ├── content.ts
│   ├── popup/
│   └── options/
├── src/
│   ├── core/
│   │   ├── acquisition/
│   │   ├── discovery/
│   │   ├── scheduling/
│   │   ├── geometry/
│   │   ├── sessions/
│   │   ├── cache/
│   │   ├── messaging/
│   │   └── types/
│   ├── overlay/
│   ├── api/
│   ├── settings/
│   ├── telemetry/
│   ├── platforms/
│   │   ├── platform.ts
│   │   ├── chromium-desktop/
│   │   │   ├── adapter.ts
│   │   │   ├── permissions.ts
│   │   │   ├── capture.ts
│   │   │   └── ui.ts
│   │   └── firefox-android/
│   │       ├── adapter.ts
│   │       ├── permissions.ts
│   │       ├── capture.ts
│   │       ├── viewport.ts
│   │       ├── lifecycle.ts
│   │       └── mobile-ui.ts
│   └── adapters/
│       ├── generic-image-adapter.ts
│       ├── long-strip-adapter.ts
│       └── manual-capture-adapter.ts
├── tests/
│   ├── unit/
│   ├── component/
│   ├── chromium/
│   └── firefox/
├── public/
├── wxt.config.ts
└── package.json
```

### Dependency rules

- `core` must not import a platform implementation.
- platform adapters implement `BrowserPlatform`.
- `discovery` does not call the network.
- `api` does not access the DOM.
- `overlay` consumes normalized contracts and geometry.
- entrypoints compose modules; they do not contain business logic.
- site adapters do not import each other.
- Android and desktop share reducers, contracts, cache semantics, and scheduling policies.

## 5.3 API structure

```text
apps/api/src/comic_translator_api/
├── main.py
├── bootstrap.py
├── config.py
├── common/
└── modules/
    ├── identity/
    ├── translation_sessions/
    ├── pages/
    ├── processing_jobs/
    ├── text_regions/
    ├── artifacts/
    ├── cache/
    ├── providers/
    ├── usage/
    └── health/
```

Each module contains domain, application, infrastructure, and HTTP layers where justified. Domain code does not import FastAPI or ORM models.

Dependency direction:

```text
HTTP/infrastructure → application → domain
```

## 5.4 Worker structure

```text
apps/worker/src/comic_translator_worker/
├── bootstrap.py
├── tasks/
├── pipeline/
│   ├── validate.py
│   ├── normalize.py
│   ├── detect.py
│   ├── ocr.py
│   ├── reading_order.py
│   ├── translate.py
│   └── persist.py
├── providers/
│   ├── detection/
│   ├── ocr/
│   └── translation/
└── common/
```

Tasks orchestrate application services. Provider adapters do not leak vendor payloads into domain entities.

## 5.5 Shared packages

### `packages/contracts`

- OpenAPI-generated TypeScript types;
- stable enums and message contracts;
- no business logic;
- regenerated and drift-checked in CI.

### `packages/ui`

Reusable extension UI primitives. Components must remain responsive and touch-accessible.

### `packages/config`

Shared ESLint, TypeScript, formatting, and test configuration.

### `packages/test-fixtures`

Synthetic/public-domain images, expected annotations, and controlled reader pages.

## 5.6 Test structure

```text
tests/
├── e2e/
│   ├── chromium/
│   └── firefox-desktop/
├── android/
│   ├── device-matrix.md
│   ├── smoke/
│   └── manual-regression/
├── performance/
└── quality/
    ├── corpus/
    ├── ground-truth/
    ├── evaluators/
    └── reports/
```

Android device tests can begin manually and become automated incrementally. Manual evidence must still record app/browser version, device, OS, commit, and result.

## 5.7 Naming

TypeScript:

- files: `kebab-case.ts`;
- types/classes/components: `PascalCase`;
- functions/variables: `camelCase`;
- constants: `UPPER_SNAKE_CASE` only for true constants.

Python:

- modules/functions: `snake_case`;
- types: `PascalCase`;
- constants: `UPPER_SNAKE_CASE`.

API:

- JSON fields: `snake_case`;
- URLs: plural nouns and kebab-free stable segments;
- enums: documented uppercase strings;
- IDs: opaque strings/UUID/ULID, never sequential public integers.

## 5.8 Configuration

Configuration precedence:

1. code defaults for safe local behavior;
2. checked-in non-secret environment config;
3. environment variables;
4. secret manager/workload identity.

Client build-time configuration contains only public values. Provider secrets never enter extension bundles.

Platform configuration includes:

- target browser;
- manifest version;
- minimum browser version;
- permissions;
- Android cache/upload limits;
- feature flags based on verified capabilities.

## 5.9 Commands

Recommended top-level commands:

```text
make dev
make check
make test
make test-e2e-chromium
make build-extension-chromium
make build-extension-firefox
make lint-extension-firefox-android
make test-android-smoke
make generate-contracts
make quality-report
make compose-up
make compose-down
```

## 5.10 Code conventions

- use typed result/error objects at boundaries;
- use UTC timestamps and ISO 8601;
- use injected clocks in tests;
- structured logs only;
- never log dialogue or images;
- comments explain why, not obvious syntax;
- state machines have one transition service;
- retry policy is centralized;
- browser capability checks are centralized;
- platform limitations are documented near the adapter and in release notes.

## 5.11 Feature flags

Flags may control:

- Android prefetch;
- direct acquisition versus capture;
- experimental OCR/translation profiles;
- streaming versus polling;
- correction UI.

Flags do not permanently replace clean architecture or tests.

## 5.12 Generated code

Generated contracts, manifests, and lockfiles are reviewed. CI fails on unexplained drift.

## 5.13 Documentation ownership

Every behavior-changing pull request updates requirements, API, architecture, ADR, or platform documentation as applicable. Android-specific behavior belongs in `docs/architecture/android-client.md` and the Firefox Android adapter README.
