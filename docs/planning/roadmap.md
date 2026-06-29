# 8. Delivery Roadmap and Learning Plan

## 8.1 Principles

- Build vertical slices with visible reading value.
- Keep desktop and Android in one shared architecture.
- Use desktop first for faster debugging, then validate Android as an MVP platform.
- Use fake providers before paid/nondeterministic providers.
- Validate overlays before advanced reconstruction.
- Measure quality, latency, memory, and cost.
- Add infrastructure only for a real requirement.
- Record major decisions in ADRs.

## 8.2 Phase 0 — Product and repository foundation

Outcome: clean monorepo, documented scope, fixture policy, Git workflow, and CI basics.

Tasks:

- accept desktop + Firefox Android platform scope;
- define supported fixture readers;
- create UX wireframes for desktop and touch controls;
- initialize pnpm/uv monorepo;
- add formatting, linting, typing, tests, secret/dependency scans;
- add README, AGENTS, PROJECT_CONTEXT, CONTRIBUTING, SECURITY, ADRs;
- create synthetic fixture generator.

Learning: Git branches, pull requests, Conventional Commits, CI, ADRs, scope, dependency hygiene.

Exit: clean clone passes checks and docs contain no iOS/iPadOS/Safari plan.

## 8.3 Phase 1 — Desktop walking skeleton

Outcome: Chromium extension safely injects UI and calls FastAPI capabilities.

Tasks:

- WXT + React + strict TypeScript;
- Chromium MV3 build;
- popup, content script, Shadow DOM root;
- typed messages and local settings;
- FastAPI health/capabilities;
- PostgreSQL/Redis/object storage Compose;
- OpenAPI TypeScript generation;
- structured logs and request IDs.

Exit: one command starts infrastructure; extension activation does not alter host layout; CI builds the desktop artifact.

## 8.4 Phase 2 — Manual one-page vertical slice

Outcome: select one image/region and receive fake progressive translated regions.

Tasks:

- visible capture/crop;
- image validation and fingerprint;
- session/page/job schema;
- idempotent submit API;
- Celery task and fake provider;
- progressive region persistence;
- polling and basic overlay;
- temporary object cleanup;
- complete E2E test.

Learning: capture geometry, multipart upload, transactions, queues, idempotency, object lifecycle.

Exit: job survives API restart; duplicate submission is safe; source image expires.

## 8.5 Phase 3 — Real OCR and translation

Outcome: CJK text is detected, recognized, ordered, and translated into English/Vietnamese.

Tasks:

- provider ports;
- safe decode/normalization;
- EasyOCR adapter;
- reading-order heuristic;
- structured translation output;
- provider timeouts, retries, rate limits;
- quality corpus and reports;
- model/prompt/profile versioning;
- cost estimation.

Exit: representative fixtures produce measurable results; provider changes do not change domain contracts.

## 8.6 Phase 4 — Automatic desktop reading flow

Outcome: visible desktop pages translate automatically after activation.

Tasks:

- generic/long-strip adapters;
- observers for viewport, resize, and DOM changes;
- direct image acquisition;
- optional permissions and manual fallback;
- bounded page scheduler;
- pause hidden tabs;
- cache and correction UI;
- desktop compatibility matrix.

Exit: current viewport wins priority; rapid scroll remains bounded; overlays remain aligned.

## 8.7 Phase 5 — Firefox compatibility foundation

Outcome: shared extension core builds and runs in Firefox desktop before mobile testing.

Tasks:

- browser API abstraction;
- Firefox-specific manifest;
- event-driven background integration;
- `web-ext lint`;
- Firefox desktop controlled E2E tests;
- replace desktop-only UI assumptions;
- capability negotiation.

Learning: WebExtensions differences, background event pages, manifest compatibility, AMO packaging.

Exit: Firefox desktop completes the controlled one-page and automatic discovery flows using shared core modules.

## 8.8 Phase 6 — Firefox Android MVP

Outcome: readers translate visible pages on Firefox for Android.

Tasks:

- `gecko_android` compatibility metadata;
- touch compact controls;
- Android viewport/orientation adapter;
- background/foreground recovery;
- mobile cache limits;
- upload resize/compression profile;
- bounded/optional mobile prefetch;
- physical phone smoke matrix;
- manual capture fallback;
- content-free platform telemetry.

Learning: mobile browser lifecycle, touch UX, Android debugging, bandwidth/memory constraints, mobile release testing.

Exit:

- extension installs in supported Firefox Android;
- one-page and scroll workflows pass;
- rotation/zoom keep overlays within tolerance;
- touch scrolling is not blocked;
- interrupted jobs resume from durable state.

## 8.9 Phase 7 — Security, privacy, and operations

Outcome: hosted beta is safe and diagnosable.

Tasks:

- production authentication and owner scope;
- rate/concurrency limits;
- signed temporary artifact access;
- retention/deletion workflows;
- threat model and security tests;
- OpenTelemetry metrics/traces;
- dashboards, alerts, and runbooks;
- backup/restore and rollback tests;
- SBOM and release evidence.

Exit: no content in telemetry; cross-owner tests pass; cleanup SLO and rollback are demonstrated.

## 8.10 Phase 8 — Desktop and Android beta delivery

Outcome: reproducible, staged releases for backend, Chromium desktop, and Firefox Android.

Tasks:

- immutable API/worker images;
- separate signed/versioned extension artifacts;
- staging deployment and smoke tests;
- browser-store or signed beta distribution workflow;
- development/beta/stable channels;
- minimum-client compatibility policy;
- Android device release checklist;
- release health dashboards;
- rollback artifacts.

Exit: releases reproduce from Git tags and tested artifacts are promoted unchanged.

## 8.11 Post-MVP tracks

### Site adapters

Add only for high-value readers not handled by the generic adapter.

### Visual reconstruction

Bubble segmentation, text masks, inpainting, font/layout, export.

### Local AI

Local OCR/translation workers, model download verification, hardware capability checks.

### Native Android application

Consider only after extension validation. A native reader/WebView approach needs a separate ADR covering login, cookies, navigation, security, store release, and maintenance cost.

### Translation memory

Approved names, terminology, and correction reuse with privacy/versioning controls.

### Explicitly excluded track

No iPhone, iPad, iOS, iPadOS, or Safari track is planned under the current scope.

## 8.12 Portfolio evidence

For each phase, keep non-sensitive evidence:

- ADR and design notes;
- issue/PR history;
- CI artifacts;
- OpenAPI changes;
- quality and performance reports;
- Android device matrix;
- threat model excerpt;
- synthetic dashboard screenshots;
- release notes and rollback exercise.

The strongest story is not the number of tools. It is evidence that a real reading problem was reduced to measurable workflows, tested AI quality, safe releases, and operational learning.

## 8.13 Learning sequence

```text
Git and repository standards
→ TypeScript/WebExtension fundamentals
→ FastAPI/PostgreSQL
→ Docker Compose
→ queues and idempotency
→ image processing/OCR
→ translation and AI safety
→ desktop overlays and observers
→ cross-browser compatibility
→ Firefox Android lifecycle and touch UX
→ caching and corrections
→ security/privacy
→ observability/SLOs
→ CI/CD and releases
```
