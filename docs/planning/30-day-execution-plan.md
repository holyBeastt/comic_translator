# 30-Day MVP Execution Plan

## Project objective

Build a working near-real-time comic reading assistant that translates Chinese, Japanese, and Korean comic text into English or Vietnamese. The browser extension detects visible comic images, submits them to a FastAPI backend, and progressively renders translated overlays while the user reads.

## MVP definition

The MVP is complete when a user can open a foreign-language comic chapter on a supported browser, activate Comic Translator, and read translated text within a few seconds while continuing to scroll — including on a real Firefox for Android device.

## Platform scope

| Platform | Required for MVP |
|---|---|
| Chrome/Chromium desktop | Yes — primary |
| Microsoft Edge desktop | Yes — compatibility target |
| Firefox desktop | Yes — compatibility build |
| Firefox for Android | Yes — required mobile milestone |

## Non-goals for this 30-day plan

- iPhone, iPad, iOS, iPadOS, Safari
- Chrome for Android extension
- Native Android application
- User accounts, subscriptions, or payments
- Social or community translation features
- Perfect original-text erasure or inpainting
- Custom model training or local LLMs
- Kubernetes or microservices
- Automatic full-chapter scraping
- Any feature not in `docs/product/requirements.md`

These belong in the Post-MVP section at the bottom of this document.

## Assumptions

1. One developer with occasional AI-agent assistance.
2. Access to at least one OCR API and one translation API with test tokens.
3. A real Android device with Firefox for Android available from Day 25.
4. Docker available for local development from Day 1.
5. A PostgreSQL instance and Redis instance available via Docker Compose.
6. No pre-existing code; all implementation begins on Day 1.

## Risks

| Risk | Mitigation |
|---|---|
| OCR API quality below threshold | Use mock provider first; integrate real provider with fallback |
| Firefox Android WebExtension API gaps | Validate API surface on Day 22–24; adjust adapter early |
| Scope creep | Strict non-goals list; Post-MVP section enforced |
| Blocked on AI provider access | Use deterministic fake providers for all automated tests |
| Underestimated Android work | Android work starts Day 25; Days 22–24 buffer |
| PostgreSQL migration complexity | Use Alembic from Day 8; never hand-edit schema |

## Definition of done

A task checkbox `[x]` requires ALL of:

1. Required code exists in the repository.
2. Acceptance criteria are satisfied.
3. Formatting passes (`ruff format --check` / `prettier --check`).
4. Linting passes (`ruff check` / `eslint`).
5. Type checking passes (`mypy` / `tsc --noEmit`).
6. Relevant automated tests pass (`pytest` / `vitest`).
7. The affected application builds successfully.
8. Required manual verification is recorded.
9. Relevant documentation is updated.
10. Evidence is recorded under the task.

If any condition is missing, the checkbox remains `[ ]`.

## Daily workload guidance

- Each day targets one shippable, testable increment.
- A day's tasks should be completable in 6–8 hours.
- If a day runs over, carry the remainder forward and note the blocker.
- Never mark a task done to meet a deadline.

## Weekly milestones

| Days | Milestone |
|---|---|
| 1–3 | Repository and local dev environment running |
| 4–7 | Desktop extension renders overlays with mock data |
| 8–11 | Backend pipeline accepts jobs, queues, and processes them |
| 12–15 | Real OCR returns region data |
| 16–18 | Real translation returns translated text |
| 19–21 | End-to-end desktop workflow complete |
| 22–24 | Firefox desktop compatibility confirmed |
| 25–27 | Firefox for Android confirmed on a real device |
| 28–29 | Security, rate limiting, and operational instrumentation |
| 30 | MVP release candidate produced and validated |

---

## Days 1–3: Repository and local development foundation

---

## Day 1 — Repository standards and monorepo skeleton

### Goal

A working monorepo with consistent tooling, a local development environment, and a controlled test reader page that the extension can target.

### Tasks

- [ ] D01-T01: Initialize the monorepo with `pnpm` workspaces and configure `apps/extension`, `apps/api`, `apps/worker`, `packages/contracts`
  - Status: NOT_STARTED
  - Acceptance criteria:
    - `pnpm install` succeeds from the repository root
    - Each workspace is recognized by `pnpm`
  - Required verification:
    - `pnpm install`
    - `pnpm ls -r`
  - Dependencies: none

- [ ] D01-T02: Configure TypeScript strict mode for `apps/extension` and `packages/contracts`
  - Status: NOT_STARTED
  - Acceptance criteria:
    - `tsconfig.json` sets `"strict": true`
    - `tsc --noEmit` exits 0
  - Required verification:
    - `pnpm --filter apps/extension tsc --noEmit`
  - Dependencies: D01-T01

- [ ] D01-T03: Configure Python environment for `apps/api` and `apps/worker` with `pyproject.toml` and `ruff`
  - Status: NOT_STARTED
  - Acceptance criteria:
    - `ruff check apps/api apps/worker` exits 0
    - `mypy apps/api apps/worker` exits 0
  - Required verification:
    - `ruff check apps/api apps/worker`
    - `mypy apps/api apps/worker`
  - Dependencies: D01-T01

- [ ] D01-T04: Create a controlled local test reader HTML page under `tests/fixtures/reader/`
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Page contains at least two `<img>` elements referencing public-domain or synthetic comic panels
    - Page opens without errors in Chrome and Firefox
  - Required verification:
    - Manual verification: open in both browsers
  - Dependencies: D01-T01

### Acceptance criteria

- `pnpm install` succeeds.
- TypeScript strict mode enabled.
- Python linting passes.
- Test reader page renders in Chrome and Firefox.

### Required verification

- `pnpm install`
- `pnpm ls -r`
- `pnpm --filter apps/extension tsc --noEmit`
- `ruff check apps/api apps/worker`
- Manual: open `tests/fixtures/reader/index.html` in Chrome and Firefox

### Documentation impact

- `docs/architecture/project-structure.md`: annotate actual structure once folders exist

### Dependencies

None

### End-of-day deliverable

A clean `pnpm install`, passing TypeScript and Python checks, and a test reader page that opens in both browsers.

---

## Day 2 — Docker Compose development environment

### Goal

A single `docker compose up` command starts all backend services needed for local development.

### Tasks

- [ ] D02-T01: Create `docker-compose.yml` with PostgreSQL, Redis, and placeholder `api` and `worker` services
  - Status: NOT_STARTED
  - Acceptance criteria:
    - `docker compose up -d` exits 0
    - PostgreSQL is reachable on `localhost:5432`
    - Redis is reachable on `localhost:6379`
  - Required verification:
    - `docker compose up -d`
    - `docker compose ps`
    - `pg_isready -h localhost -p 5432`
    - `redis-cli -h localhost ping`
  - Dependencies: none

- [ ] D02-T02: Create `.env.example` listing every required environment variable with descriptions and safe placeholder values
  - Status: NOT_STARTED
  - Acceptance criteria:
    - All required variables documented
    - No real secrets present
  - Required verification:
    - Manual review of `.env.example`
  - Dependencies: D02-T01

- [ ] D02-T03: Create a `Makefile` (or `Taskfile.yml`) with `dev`, `test`, `lint`, `typecheck`, and `build` targets
  - Status: NOT_STARTED
  - Acceptance criteria:
    - `make dev` starts the development environment
    - `make lint` runs all linters
    - `make test` runs all test suites
  - Required verification:
    - `make lint`
    - `make test` (all suites pass with empty test stubs)
  - Dependencies: D02-T01

### Acceptance criteria

- All containers start cleanly.
- `.env.example` is complete and contains no real secrets.
- `make lint` and `make test` pass.

### Required verification

- `docker compose up -d && docker compose ps`
- `pg_isready -h localhost -p 5432`
- `redis-cli -h localhost ping`
- `make lint`
- `make test`

### Documentation impact

- `docs/architecture/tech-stack.md`: record Docker Compose as the local dev tool

### Dependencies

- D01-T01

### End-of-day deliverable

`docker compose up -d` starts all services. `make lint` and `make test` pass.

---

## Day 3 — Initial CI and documentation governance

### Goal

A CI pipeline validates code on every pull request. Documentation governance files are in their final locations.

### Tasks

- [ ] D03-T01: Create `.github/workflows/ci.yml` running lint, typecheck, and test on push and pull request
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Workflow file is valid YAML
    - CI passes on the main branch
  - Required verification:
    - Push to CI and observe green status
  - Dependencies: D01-T01, D01-T02, D01-T03, D02-T03

- [ ] D03-T02: Run `scripts/validate_progress.py` and confirm it exits 0 with a valid structure
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Script parses this file and reports correct task counts
    - No invalid checkboxes detected
  - Required verification:
    - `python scripts/validate_progress.py`
  - Dependencies: none (script already created as per this setup task)

- [ ] D03-T03: Confirm all documentation links resolve in the new folder structure
  - Status: NOT_STARTED
  - Acceptance criteria:
    - No link in any Markdown file points to a file path that does not exist
  - Required verification:
    - `python scripts/validate_progress.py --check-links`
  - Dependencies: none

### Acceptance criteria

- CI workflow passes.
- Progress validation script exits 0.
- No broken documentation links.

### Required verification

- Observe green CI on GitHub.
- `python scripts/validate_progress.py`

### Documentation impact

- `docs/planning/project-status.md`: update after CI passes

### Dependencies

- D01-T01 through D02-T03

### End-of-day deliverable

Green CI. Progress script exits cleanly. All documentation links valid.

---

## Days 4–7: Desktop extension vertical slice

---

## Day 4 — Chromium extension skeleton and build pipeline

### Goal

A loadable Chromium MV3 extension with a background service worker, content script, and popup that can be loaded into Chrome.

### Tasks

- [ ] D04-T01: Initialize the extension in `apps/extension` using WXT or equivalent, targeting Chromium MV3
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Extension loads in Chrome via `chrome://extensions`
    - No console errors on load
  - Required verification:
    - Manual: load extension in Chrome and check console
  - Dependencies: D01-T01

- [ ] D04-T02: Create the platform adapter structure: `src/core/`, `src/platforms/chromium-desktop/`, `src/platforms/firefox-android/`
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Directories and index files exist
    - `tsc --noEmit` passes
  - Required verification:
    - `pnpm --filter apps/extension tsc --noEmit`
  - Dependencies: D04-T01

- [ ] D04-T03: Wrap `chrome.tabs`, `chrome.storage`, and `chrome.scripting` behind typed browser-adapter interfaces in `src/core/`
  - Status: NOT_STARTED
  - Acceptance criteria:
    - No direct `chrome.*` calls outside the adapter
    - Adapter interface is unit-testable with a fake implementation
  - Required verification:
    - `pnpm --filter apps/extension vitest run`
  - Dependencies: D04-T02

### Acceptance criteria

- Extension loads in Chrome without errors.
- Browser adapter interfaces exist and are unit-tested.

### Required verification

- Manual: load in Chrome, check console
- `pnpm --filter apps/extension tsc --noEmit`
- `pnpm --filter apps/extension vitest run`

### Documentation impact

- None during skeleton phase; update `docs/architecture/architecture.md` once architecture choices are confirmed

### Dependencies

- D01-T01, D01-T02

### End-of-day deliverable

Extension loads cleanly in Chrome. Adapter pattern established with passing tests.

---

## Day 5 — Comic image detection and viewport observation

### Goal

The extension detects visible comic images on the test reader page and reports their bounding boxes in normalized coordinates.

### Tasks

- [ ] D05-T01: Implement `ImageDiscovery` in `src/core/` to find `<img>` and `<picture>` elements whose natural dimensions suggest comic panels
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Detects the test reader panels correctly
    - Returns normalized bounding boxes `[0,1]`
    - Unit tests cover discovery logic
  - Required verification:
    - `pnpm --filter apps/extension vitest run`
  - Dependencies: D04-T02

- [ ] D05-T02: Implement `ViewportObserver` using IntersectionObserver to emit visible-image events
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Emits events when images enter and leave the viewport
    - Unit tests verify emission with a fake observer
  - Required verification:
    - `pnpm --filter apps/extension vitest run`
  - Dependencies: D05-T01

- [ ] D05-T03: Wire detection and viewport observation into the content script; log detected images during development
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Development console shows detected images when the test page is open
  - Required verification:
    - Manual: open test reader page and check console output
  - Dependencies: D05-T02

### Acceptance criteria

- Content script correctly detects comic panels and reports bounding boxes.
- Viewport observation fires events on scroll.

### Required verification

- `pnpm --filter apps/extension vitest run`
- Manual: open test reader, scroll, confirm console events

### Documentation impact

- None yet

### Dependencies

- D04-T01, D04-T02

### End-of-day deliverable

Content script logs detected comic image bounding boxes and visibility changes on the test reader page.

---

## Day 6 — Shadow DOM overlay rendering with mock regions

### Goal

The extension renders mock translated text overlays on detected comic images using a Shadow DOM, positioned correctly over text regions.

### Tasks

- [ ] D06-T01: Implement `OverlayRenderer` in `src/core/` using Shadow DOM, accepting a list of text regions with normalized boxes and translated text
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Overlay elements are attached to the host page without leaking styles
    - Positions recompute correctly after window resize
    - Unit tests verify overlay placement math
  - Required verification:
    - `pnpm --filter apps/extension vitest run`
  - Dependencies: D05-T01

- [ ] D06-T02: Define fake text regions for the test page panels and render overlays on activation
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Activating the extension popup renders visible overlays on the test page
    - Overlays remain positioned correctly after scroll and resize
  - Required verification:
    - Manual: activate extension on test page, scroll and resize
  - Dependencies: D06-T01

- [ ] D06-T03: Write unit tests for overlay coordinate de-normalization and resize handling
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Tests cover at least: normal case, zero-origin box, full-page box, resize event
  - Required verification:
    - `pnpm --filter apps/extension vitest run`
  - Dependencies: D06-T01

### Acceptance criteria

- Overlays render on activation with mock data.
- Overlays stay aligned after scroll and resize.

### Required verification

- `pnpm --filter apps/extension vitest run`
- Manual: activate on test reader, scroll and resize

### Documentation impact

- None yet

### Dependencies

- D05-T01, D05-T02

### End-of-day deliverable

Visible mock overlays appear on the test reader page and stay aligned after scroll and resize.

---

## Day 7 — Extension popup, settings, and extension-to-API communication stub

### Goal

The extension popup toggles translation on the current tab, reads user preferences from storage, and makes a stubbed HTTP call to the API.

### Tasks

- [ ] D07-T01: Implement the extension popup with an enable/disable toggle and a language-pair selector (English / Vietnamese target)
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Toggle persists state via the browser-adapter storage interface
    - Language selection persists
  - Required verification:
    - Manual: toggle, reload extension, confirm state persisted
    - `pnpm --filter apps/extension vitest run`
  - Dependencies: D04-T03

- [ ] D07-T02: Implement a typed `ApiClient` in `src/core/` that calls the FastAPI backend; for now, use a base URL from extension settings
  - Status: NOT_STARTED
  - Acceptance criteria:
    - `ApiClient` is injectable with a fake transport for tests
    - Sends the correct `Accept-Language` and `X-Client-Platform` headers
  - Required verification:
    - `pnpm --filter apps/extension vitest run`
  - Dependencies: D07-T01

- [ ] D07-T03: Wire the content script to call `ApiClient.submitPage(imageUrl)` for visible images; log the request and stub response
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Console shows the stub request and response on the test page
  - Required verification:
    - Manual: activate on test page, check console for API calls
  - Dependencies: D07-T02

### Acceptance criteria

- Popup persists settings.
- Content script makes typed API calls.
- Stub call logged correctly.

### Required verification

- `pnpm --filter apps/extension vitest run`
- Manual: verify popup toggle persistence and API stub log

### Documentation impact

- `docs/contracts/api-spec.md`: confirm client headers match the spec

### Dependencies

- D04-T03, D06-T01

### End-of-day deliverable

Extension popup works. API stub calls are logged. All extension unit tests pass.

---

## Days 8–11: Backend job pipeline

---

## Day 8 — FastAPI skeleton, health endpoint, and database setup

### Goal

A FastAPI application starts, passes health checks, and connects to the PostgreSQL database with Alembic migrations initialized.

### Tasks

- [ ] D08-T01: Create `apps/api/main.py` with a FastAPI application, `/health` endpoint, and structured logging (no user content in logs)
  - Status: NOT_STARTED
  - Acceptance criteria:
    - `GET /health` returns `{"status": "ok"}`
    - No user content in structured log output
    - `mypy apps/api` exits 0
  - Required verification:
    - `uvicorn apps.api.main:app --port 8000`
    - `curl -s http://localhost:8000/health`
    - `mypy apps/api`
  - Dependencies: D02-T01

- [ ] D08-T02: Initialize Alembic in `apps/api/alembic/` and create a baseline migration
  - Status: NOT_STARTED
  - Acceptance criteria:
    - `alembic upgrade head` exits 0 against the Docker Compose database
    - `alembic history` shows the baseline revision
  - Required verification:
    - `alembic upgrade head`
    - `alembic history`
  - Dependencies: D08-T01

- [ ] D08-T03: Write a `pytest` integration test for the health endpoint using `httpx.AsyncClient`
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Test uses a test database, not the dev database
    - Test passes
  - Required verification:
    - `pytest apps/api/tests/test_health.py -v`
  - Dependencies: D08-T01

### Acceptance criteria

- Health endpoint returns 200.
- Alembic migration applies cleanly.
- Integration test passes.

### Required verification

- `curl -s http://localhost:8000/health`
- `alembic upgrade head`
- `pytest apps/api/tests/test_health.py -v`

### Documentation impact

- `docs/contracts/api-spec.md`: add `/health` endpoint definition

### Dependencies

- D02-T01, D01-T03

### End-of-day deliverable

FastAPI running, health endpoint returning 200, database connected, one passing integration test.

---

## Day 9 — Translation session and page-job API endpoints

### Goal

The API creates a translation session, accepts a page-job submission with an image URL or direct bytes, and returns a job ID.

### Tasks

- [ ] D09-T01: Create `TranslationSession` and `PageJob` ORM models with an Alembic migration
  - Status: NOT_STARTED
  - Acceptance criteria:
    - `alembic upgrade head` applies without errors
    - Models have stable `id` (UUID), `created_at`, and `state` fields
  - Required verification:
    - `alembic upgrade head`
    - `pytest apps/api/tests/test_models.py -v`
  - Dependencies: D08-T02

- [ ] D09-T02: Implement `POST /sessions` and `POST /sessions/{session_id}/pages` endpoints
  - Status: NOT_STARTED
  - Acceptance criteria:
    - `POST /sessions` returns `{session_id, created_at}`
    - `POST /sessions/{session_id}/pages` returns `{job_id, state: "queued"}`
    - Requests with missing required fields return 422 with machine-readable error codes
    - `mypy apps/api` exits 0
  - Required verification:
    - `pytest apps/api/tests/test_jobs.py -v`
  - Dependencies: D09-T01

- [ ] D09-T03: Define shared request/response schemas in `packages/contracts` and validate the extension's `ApiClient` uses them
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Schemas exported from `packages/contracts`
    - `ApiClient` in extension imports types from `packages/contracts`
    - `tsc --noEmit` exits 0
  - Required verification:
    - `pnpm --filter apps/extension tsc --noEmit`
  - Dependencies: D09-T02, D07-T02

### Acceptance criteria

- Session and job endpoints return correct payloads.
- Schemas shared between backend and extension.

### Required verification

- `pytest apps/api/tests/test_jobs.py -v`
- `pnpm --filter apps/extension tsc --noEmit`

### Documentation impact

- `docs/contracts/api-spec.md`: document session and job endpoints

### Dependencies

- D08-T01, D08-T02, D07-T02

### End-of-day deliverable

Session and job creation endpoints work. Shared schemas consumed by the extension.

---

## Day 10 — Redis queue and worker execution model

### Goal

A submitted page job is enqueued to Redis and picked up by a worker process that runs a fake pipeline.

### Tasks

- [ ] D10-T01: Integrate `arq` (or equivalent) as the task queue; enqueue a job when `POST /sessions/{session_id}/pages` is called
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Job appears in Redis after submission
    - `arq` worker can be started with a single command
  - Required verification:
    - Manual: submit a job, inspect Redis queue with `redis-cli`
    - `pytest apps/api/tests/test_queue.py -v`
  - Dependencies: D09-T02, D02-T01

- [ ] D10-T02: Implement a `FakePipeline` worker in `apps/worker/` that returns three synthetic text regions after a short delay
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Worker dequeues the job and marks it `processing`, then `done`
    - `FakePipeline` is covered by unit tests
    - `mypy apps/worker` exits 0
  - Required verification:
    - `pytest apps/worker/tests/test_fake_pipeline.py -v`
  - Dependencies: D10-T01

- [ ] D10-T03: Implement `GET /sessions/{session_id}/pages/{job_id}` returning job state and any available regions
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Polling endpoint returns `{state, regions}` progressively
    - States cycle correctly: `queued` → `processing` → `done`
  - Required verification:
    - `pytest apps/api/tests/test_job_status.py -v`
  - Dependencies: D10-T02

### Acceptance criteria

- Job is enqueued, picked up, processed by fake pipeline, and polled to completion.

### Required verification

- Manual Redis inspection
- `pytest apps/api/tests/ -v`

### Documentation impact

- `docs/architecture/architecture.md`: confirm queue integration matches design

### Dependencies

- D09-T02, D02-T01

### End-of-day deliverable

End-to-end fake pipeline: submit a job, poll until done, receive synthetic regions.

---

## Day 11 — Job state machine, retry, and idempotency

### Goal

Jobs are idempotent by fingerprint, retry on transient failures, and expire unused artifacts.

### Tasks

- [ ] D11-T01: Compute a SHA-256 fingerprint of submitted image bytes; skip re-processing identical images within the same session
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Submitting the same image twice returns the same job ID
    - Tests verify idempotency
  - Required verification:
    - `pytest apps/api/tests/test_idempotency.py -v`
  - Dependencies: D10-T03

- [ ] D11-T02: Implement worker retry with exponential back-off on transient errors; cap at three attempts
  - Status: NOT_STARTED
  - Acceptance criteria:
    - A job that fails twice succeeds on the third attempt if the error was transient
    - A permanently failing job transitions to `failed` state
  - Required verification:
    - `pytest apps/worker/tests/test_retry.py -v`
  - Dependencies: D10-T02

- [ ] D11-T03: Schedule expiry metadata on temporary image objects; a background task marks them expired after the configured retention window
  - Status: NOT_STARTED
  - Acceptance criteria:
    - `expiry_at` field set on image records
    - Background task tested with a fake clock
  - Required verification:
    - `pytest apps/api/tests/test_expiry.py -v`
  - Dependencies: D09-T01

### Acceptance criteria

- Idempotent submission confirmed.
- Retry logic tested and capped.
- Expiry metadata applied.

### Required verification

- `pytest apps/api/tests/ apps/worker/tests/ -v`

### Documentation impact

- `docs/architecture/data-model.md`: confirm expiry field and retention policy

### Dependencies

- D10-T01, D10-T02, D10-T03

### End-of-day deliverable

Idempotent submissions. Retrying workers. Expiry metadata on records.

---

## Days 12–15: OCR implementation

---

## Day 12 — OCR provider interface and mock provider

### Goal

An OCR port abstraction exists. A deterministic fake provider returns synthetic regions for tests.

### Tasks

- [ ] D12-T01: Define the `OcrProvider` abstract interface in `apps/worker/providers/ocr.py` with explicit input/output types
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Interface is a Python abstract base class (or Protocol)
    - `mypy apps/worker` exits 0
  - Required verification:
    - `mypy apps/worker`
  - Dependencies: D10-T02

- [ ] D12-T02: Implement `FakeOcrProvider` returning deterministic synthetic regions for any input image
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Returns predictable regions for use in all integration tests
    - 100% branch coverage in unit tests
  - Required verification:
    - `pytest apps/worker/tests/test_fake_ocr.py -v --cov`
  - Dependencies: D12-T01

- [ ] D12-T03: Wire `FakeOcrProvider` into the worker pipeline; all pipeline tests use the fake by default
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Pipeline accepts an injected provider
    - Integration tests no longer call any real OCR API
  - Required verification:
    - `pytest apps/worker/tests/ -v`
  - Dependencies: D12-T02

### Acceptance criteria

- OCR interface defined. Fake provider injected and tested.

### Required verification

- `mypy apps/worker`
- `pytest apps/worker/tests/ -v`

### Documentation impact

- `docs/architecture/architecture.md`: note provider interface pattern

### Dependencies

- D10-T02

### End-of-day deliverable

OCR interface established. Fake provider powering all pipeline tests.

---

## Day 13 — Real OCR provider integration

### Goal

A real OCR provider returns text regions for Chinese, Japanese, and Korean comic panels.

### Tasks

- [ ] D13-T01: Implement a real `OcrProvider` adapter (e.g., Google Cloud Vision or equivalent); read API key from environment, never from code
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Provider calls real API when API key is present
    - No API key required for CI; fake provider used when key absent
    - `mypy apps/worker` exits 0
  - Required verification:
    - Integration test with real key (manual, not in CI)
  - Dependencies: D12-T01

- [ ] D13-T02: Run OCR against Chinese, Japanese, and Korean fixture images in `tests/fixtures/`
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Returns at least one region for each language fixture
    - Bounding boxes are normalized floats in [0, 1]
  - Required verification:
    - `pytest apps/worker/tests/test_real_ocr.py -v -m integration`
  - Dependencies: D13-T01

- [ ] D13-T03: Validate region output schema against the shared contract in `packages/contracts`
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Schema validation passes for all real provider outputs
  - Required verification:
    - `pytest apps/worker/tests/test_ocr_schema.py -v`
  - Dependencies: D13-T02, D09-T03

### Acceptance criteria

- Real OCR returns correctly normalized regions for all three languages.

### Required verification

- `pytest apps/worker/tests/test_real_ocr.py -v -m integration` (with real key)
- `pytest apps/worker/tests/test_ocr_schema.py -v`

### Documentation impact

- `docs/architecture/tech-stack.md`: record chosen OCR provider

### Dependencies

- D12-T01, D12-T02, D09-T03

### End-of-day deliverable

Real OCR returning regions for CJK fixtures with validated schema.

---

## Day 14 — Text region output and reading-order determination

### Goal

Detected text regions are ordered correctly for CJK reading direction.

### Tasks

- [ ] D14-T01: Implement `ReadingOrderSorter` that orders regions right-to-left, top-to-bottom for Japanese/Chinese manga and left-to-right for Korean manhwa
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Correct order for both manga and manhwa fixtures
    - Unit tested with synthetic region arrays
  - Required verification:
    - `pytest apps/worker/tests/test_reading_order.py -v`
  - Dependencies: D13-T02

- [ ] D14-T02: Ensure reading direction is part of the job request and propagated through the pipeline
  - Status: NOT_STARTED
  - Acceptance criteria:
    - `reading_direction` field included in `POST /sessions/{id}/pages` schema
    - Worker uses the field
  - Required verification:
    - `pytest apps/api/tests/ apps/worker/tests/ -v`
  - Dependencies: D14-T01, D09-T02

### Acceptance criteria

- Reading order correct for manga and manhwa fixtures.

### Required verification

- `pytest apps/worker/tests/test_reading_order.py -v`

### Documentation impact

- `docs/architecture/data-model.md`: note `reading_direction` field

### Dependencies

- D13-T02, D09-T02

### End-of-day deliverable

Regions returned in correct reading order.

---

## Day 15 — OCR quality validation and fixture library

### Goal

OCR quality meets a defined minimum threshold on the fixture library. Fixtures are documented.

### Tasks

- [ ] D15-T01: Define minimum OCR quality thresholds: region recall ≥ 0.80 and character accuracy ≥ 0.85 per fixture
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Thresholds documented in `docs/quality/validation.md`
    - Validation script checks thresholds
  - Required verification:
    - `pytest apps/worker/tests/test_ocr_quality.py -v -m integration`
  - Dependencies: D13-T02

- [ ] D15-T02: Add at least three public-domain or synthetic fixtures per language (Chinese, Japanese, Korean)
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Nine or more fixture images in `tests/fixtures/`
    - Each fixture has a metadata file recording source and license
  - Required verification:
    - `ls tests/fixtures/ | wc -l`
    - Manual review of metadata files
  - Dependencies: none

### Acceptance criteria

- Quality thresholds defined and documented.
- Nine or more licensed fixtures present.

### Required verification

- Manual: check fixture metadata
- `pytest apps/worker/tests/test_ocr_quality.py -v -m integration`

### Documentation impact

- `docs/quality/validation.md`: add OCR quality thresholds

### Dependencies

- D13-T02

### End-of-day deliverable

OCR quality thresholds documented and met on the fixture library.

---

## Days 16–18: Translation implementation

---

## Day 16 — Translation provider interface and fake provider

### Goal

Translation port abstraction and deterministic fake provider established.

### Tasks

- [ ] D16-T01: Define `TranslationProvider` abstract interface in `apps/worker/providers/translation.py`
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Interface accepts source text, source language, and target language
    - Returns translated text and confidence
    - `mypy apps/worker` exits 0
  - Required verification:
    - `mypy apps/worker`
  - Dependencies: D12-T01

- [ ] D16-T02: Implement `FakeTranslationProvider` returning predictable translations for use in tests
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Returns consistent output per input text
    - 100% branch coverage
  - Required verification:
    - `pytest apps/worker/tests/test_fake_translation.py -v --cov`
  - Dependencies: D16-T01

### Acceptance criteria

- Translation interface defined. Fake provider tested.

### Required verification

- `mypy apps/worker`
- `pytest apps/worker/tests/test_fake_translation.py -v`

### Documentation impact

- None at this stage

### Dependencies

- D12-T01

### End-of-day deliverable

Translation interface and fake provider ready for pipeline wiring.

---

## Day 17 — Real translation provider integration

### Goal

A real translation provider returns English and Vietnamese output for CJK source text.

### Tasks

- [ ] D17-T01: Implement a real `TranslationProvider` adapter (e.g., DeepL or Google Translate); read API key from environment
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Returns English translation for Chinese input
    - Returns Vietnamese translation for Japanese input
    - `mypy apps/worker` exits 0
  - Required verification:
    - `pytest apps/worker/tests/test_real_translation.py -v -m integration`
  - Dependencies: D16-T01

- [ ] D17-T02: Implement context passing: send the previous panel's translated text with each new request to improve consistency
  - Status: NOT_STARTED
  - Acceptance criteria:
    - `context` field sent to provider when previous translated text available
    - Tested with a fake provider verifying context parameter
  - Required verification:
    - `pytest apps/worker/tests/test_translation_context.py -v`
  - Dependencies: D17-T01

### Acceptance criteria

- Real translation returns correct English and Vietnamese for CJK fixtures.

### Required verification

- `pytest apps/worker/tests/test_real_translation.py -v -m integration`

### Documentation impact

- `docs/architecture/tech-stack.md`: record chosen translation provider

### Dependencies

- D16-T01, D16-T02

### End-of-day deliverable

Real translation returning correct target language output.

---

## Day 18 — Translation quality validation

### Goal

Translation quality meets a defined minimum threshold on the fixture library.

### Tasks

- [ ] D18-T01: Define minimum translation quality thresholds: BLEU ≥ 30 or equivalent human review for English output; verify Vietnamese output is grammatically correct
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Thresholds documented in `docs/quality/validation.md`
    - At least English BLEU check automated
  - Required verification:
    - `pytest apps/worker/tests/test_translation_quality.py -v -m integration`
  - Dependencies: D17-T01

- [ ] D18-T02: Implement terminology-consistency check: the same source term should produce the same target term within a page
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Tested with synthetic repeated terms
  - Required verification:
    - `pytest apps/worker/tests/test_terminology.py -v`
  - Dependencies: D17-T02

### Acceptance criteria

- Translation quality thresholds documented and met.

### Required verification

- `pytest apps/worker/tests/test_translation_quality.py -v -m integration`

### Documentation impact

- `docs/quality/validation.md`: add translation quality thresholds

### Dependencies

- D17-T01, D17-T02

### End-of-day deliverable

Translation quality thresholds met and documented.

---

## Days 19–21: Complete desktop reading workflow

---

## Day 19 — End-to-end page processing on desktop

### Goal

Opening the test reader page with the extension active causes real OCR and translation to run and overlays to appear.

### Tasks

- [ ] D19-T01: Wire the extension content script to call the real API, poll for results, and hand normalized regions to `OverlayRenderer`
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Overlays appear within 10 seconds on the test reader page with the extension active
    - No real image URLs sent to the server; only bytes or a server-controlled reference
  - Required verification:
    - Manual: activate extension on test reader, wait for overlays
  - Dependencies: D07-T02, D10-T03, D06-T01

- [ ] D19-T02: Implement progressive rendering: render each region as soon as it is done, not after all regions complete
  - Status: NOT_STARTED
  - Acceptance criteria:
    - First overlay appears before all regions are complete
  - Required verification:
    - Manual: observe progressive appearance
  - Dependencies: D19-T01

### Acceptance criteria

- Real overlays appear on the desktop test page within 10 seconds.
- Progressive rendering confirmed visually.

### Required verification

- Manual observation

### Documentation impact

- None at this stage

### Dependencies

- D10-T03, D06-T01, D07-T02

### End-of-day deliverable

Real translated overlays on the test reader page.

---

## Day 20 — Caching and duplicate prevention

### Goal

Repeated visits to the same page return cached results without re-processing.

### Tasks

- [ ] D20-T01: Implement a server-side cache keyed on image fingerprint and target language; return cached results on cache hit
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Second submission of the same image returns cached regions
    - Cache key format defined in `docs/architecture/data-model.md`
  - Required verification:
    - `pytest apps/api/tests/test_cache.py -v`
  - Dependencies: D11-T01

- [ ] D20-T02: Implement an extension-side memory cache to avoid re-polling for pages within the same browsing session
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Re-navigating to the same page uses cached overlays immediately
  - Required verification:
    - Manual: navigate away and back, confirm no extra API calls
    - `pnpm --filter apps/extension vitest run`
  - Dependencies: D19-T01

### Acceptance criteria

- Server cache returns results for repeated submissions.
- Extension cache avoids redundant API calls.

### Required verification

- `pytest apps/api/tests/test_cache.py -v`
- Manual: confirm cache hits in network tab

### Documentation impact

- `docs/architecture/data-model.md`: document cache key format

### Dependencies

- D11-T01, D19-T01

### End-of-day deliverable

Cached results on repeated visits; no redundant API calls.

---

## Day 21 — Multi-page scrolling, loading states, and failure states

### Goal

The extension handles multiple panels, loading indicators, and graceful errors.

### Tasks

- [ ] D21-T01: Implement scroll-triggered processing: when a new comic panel enters the viewport, submit it automatically
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Scrolling the test page triggers automatic submission of newly visible panels
  - Required verification:
    - Manual: scroll test page, confirm new panels processed
  - Dependencies: D05-T02, D19-T01

- [ ] D21-T02: Implement a loading-state overlay placeholder while a panel is being processed
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Spinner or similar placeholder visible while job is in `processing` state
  - Required verification:
    - Manual: observe placeholder on slow connection
  - Dependencies: D21-T01

- [ ] D21-T03: Implement a failure state: show a "retry" prompt if the job fails, and fall back to manual capture prompt if images are not directly accessible
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Failure state visible in the popup
    - Retry submits the job again
  - Required verification:
    - Manual: trigger a controlled failure and observe state
  - Dependencies: D21-T01

### Acceptance criteria

- Scroll-triggered processing works.
- Loading placeholder visible.
- Failure and retry states functional.

### Required verification

- Manual verification of all three states

### Documentation impact

- None at this stage

### Dependencies

- D05-T02, D19-T01

### End-of-day deliverable

Full desktop reading workflow: scroll triggers processing, loading placeholder shown, failure handled gracefully.

---

## Days 22–24: Firefox compatibility

---

## Day 22 — Firefox build and browser API abstraction

### Goal

The extension builds for Firefox (MV2/MV3 as supported) and all browser API calls go through the adapter.

### Tasks

- [ ] D22-T01: Add a Firefox build target to the extension build pipeline
  - Status: NOT_STARTED
  - Acceptance criteria:
    - `pnpm --filter apps/extension build:firefox` produces a valid extension
    - Extension loads in Firefox desktop without errors
  - Required verification:
    - Manual: load in Firefox desktop
  - Dependencies: D04-T01

- [ ] D22-T02: Verify that no content script, service worker, or popup file contains a direct `chrome.*` call outside the platform adapter
  - Status: NOT_STARTED
  - Acceptance criteria:
    - `grep -r "chrome\." apps/extension/src/core` returns no matches
  - Required verification:
    - `grep -rn "chrome\." apps/extension/src/core`
  - Dependencies: D04-T03

- [ ] D22-T03: Test all extension features on Firefox desktop; document any behavioral differences
  - Status: NOT_STARTED
  - Acceptance criteria:
    - All features from Days 4–21 work on Firefox desktop
    - Any differences documented in `docs/architecture/android-client.md` or a new Firefox note
  - Required verification:
    - Manual: reproduction of Day 19 end-to-end on Firefox desktop
  - Dependencies: D22-T01, D22-T02

### Acceptance criteria

- Firefox build succeeds.
- No direct `chrome.*` calls in core.
- End-to-end works on Firefox desktop.

### Required verification

- `grep -rn "chrome\." apps/extension/src/core` → no results
- Manual: Firefox desktop end-to-end

### Documentation impact

- `docs/architecture/tech-stack.md`: note Firefox build configuration

### Dependencies

- D04-T01, D04-T03

### End-of-day deliverable

Working Firefox desktop build with end-to-end test confirmed.

---

## Day 23 — Manifest differences and shared extension-core validation

### Goal

Manifest V2 and V3 differences are handled in the platform adapters with no duplication in core logic.

### Tasks

- [ ] D23-T01: Implement the `firefox-android` platform adapter stub in `src/platforms/firefox-android/`, mirroring the structure of `chromium-desktop`
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Adapter exists and implements the same interfaces as the Chromium adapter
    - No business logic duplicated between adapters
  - Required verification:
    - `pnpm --filter apps/extension tsc --noEmit`
  - Dependencies: D04-T02

- [ ] D23-T02: Verify all important state survives background suspension on Firefox by persisting it via the browser-adapter storage interface
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Session state and in-flight job IDs survive a forced background page unload
    - Tested with a fake suspension cycle
  - Required verification:
    - `pnpm --filter apps/extension vitest run`
  - Dependencies: D23-T01

### Acceptance criteria

- Firefox Android adapter stub complete.
- State persistence tested against background suspension.

### Required verification

- `pnpm --filter apps/extension tsc --noEmit`
- `pnpm --filter apps/extension vitest run`

### Documentation impact

- None at this stage

### Dependencies

- D04-T02

### End-of-day deliverable

Firefox Android adapter stub with verified state persistence.

---

## Day 24 — Firefox desktop end-to-end validation

### Goal

The complete desktop workflow confirmed working on Firefox with all features from Day 21.

### Tasks

- [ ] D24-T01: Run the full Day 21 acceptance test on Firefox desktop and record results in the daily log
  - Status: NOT_STARTED
  - Acceptance criteria:
    - All Day 21 acceptance criteria pass on Firefox desktop
    - Results recorded in `docs/planning/daily-log.md`
  - Required verification:
    - Manual: reproduce each Day 21 verification step on Firefox
  - Dependencies: D22-T03, D21-T03

### Acceptance criteria

- Firefox desktop acceptance confirmed and logged.

### Required verification

- Manual: all Day 21 steps on Firefox desktop

### Documentation impact

- `docs/planning/daily-log.md`: record Day 24 verification results

### Dependencies

- D22-T03, D21-T03

### End-of-day deliverable

Firefox desktop acceptance signed off and logged.

---

## Days 25–27: Firefox for Android

---

## Day 25 — Firefox for Android setup and initial validation

### Goal

The extension installs and activates on a real Firefox for Android device.

### Tasks

- [ ] D25-T01: Build the Firefox for Android extension package and sideload it onto a real device (not an emulator)
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Extension appears in Firefox for Android extensions list
    - Popup opens on the device
  - Required verification:
    - Manual: on a real Android device
  - Dependencies: D22-T01

- [ ] D25-T02: Verify image discovery works on the Android Firefox viewport; confirm IntersectionObserver is available
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Comic images are detected on the test reader page opened on the device
    - Detection events logged
  - Required verification:
    - Manual: USB debugging console output on device
  - Dependencies: D25-T01, D05-T01

### Acceptance criteria

- Extension sideloaded and active on a real Android device.
- Image discovery confirmed.

### Required verification

- Manual: real device testing

### Documentation impact

- `docs/architecture/android-client.md`: update with real device observations

### Dependencies

- D22-T01, D05-T01

### End-of-day deliverable

Extension loaded on a real Android Firefox device with image discovery working.

---

## Day 26 — Mobile touch controls and viewport handling

### Goal

Overlays render correctly in portrait and landscape, and the popup is usable with touch.

### Tasks

- [ ] D26-T01: Implement touch-friendly overlay controls (tap to dismiss, tap to view source text) in the `firefox-android` adapter
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Overlays survive 90° rotation
    - Touch targets meet minimum 44×44 dp
  - Required verification:
    - Manual: rotate device, tap overlay controls
  - Dependencies: D25-T01

- [ ] D26-T02: Handle Android viewport resize from orientation changes: recompute normalized coordinates after `resize` events
  - Status: NOT_STARTED
  - Acceptance criteria:
    - After rotation, overlays snap back to correct positions
  - Required verification:
    - Manual: rotate during active translation session
  - Dependencies: D26-T01

### Acceptance criteria

- Overlays correct in portrait and landscape.
- Touch controls functional.

### Required verification

- Manual: rotate device during active session

### Documentation impact

- `docs/architecture/android-client.md`: document viewport resize handling

### Dependencies

- D25-T01

### End-of-day deliverable

Correctly positioned overlays with working touch controls in both orientations.

---

## Day 27 — Network recovery, reduced memory, and Android acceptance

### Goal

The Android experience handles network interruptions gracefully and meets the memory budget.

### Tasks

- [ ] D27-T01: Implement network-loss recovery on Android: when the connection drops mid-job, retry when connectivity is restored
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Job retries automatically after network recovery
    - Tested in Chrome DevTools offline mode or device airplane mode
  - Required verification:
    - Manual: toggle airplane mode during active job
  - Dependencies: D26-T01

- [ ] D27-T02: Reduce extension memory footprint: release blob URLs after use, limit in-memory region cache size on Android
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Memory usage measured and within target (< 50 MB extension heap budget)
  - Required verification:
    - Manual: Firefox Android memory tool after processing 10 pages
  - Dependencies: D26-T01

- [ ] D27-T03: Run the full Day 21 acceptance test on the real Android device and record results
  - Status: NOT_STARTED
  - Acceptance criteria:
    - All Day 21 criteria met on the real Android device
    - Results recorded in the daily log
  - Required verification:
    - Manual: real device
  - Dependencies: D27-T01, D27-T02

### Acceptance criteria

- Network recovery tested.
- Memory within budget.
- Full Android acceptance test passed and logged.

### Required verification

- Manual: real device tests

### Documentation impact

- `docs/planning/daily-log.md`: record Android acceptance

### Dependencies

- D26-T01, D26-T02

### End-of-day deliverable

Android acceptance signed off. Network recovery and memory usage validated.

---

## Days 28–29: Security and operational readiness

---

## Day 28 — Input validation, rate limiting, and secret management

### Goal

The API rejects invalid uploads, rate-limits abusive clients, and stores no secrets in source code.

### Tasks

- [ ] D28-T01: Validate uploaded image dimensions and file size in the API; reject images exceeding configured limits with a 422 response
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Images > 10 MB rejected with machine-readable error
    - Images with dimensions > 8000×8000 rejected
  - Required verification:
    - `pytest apps/api/tests/test_upload_validation.py -v`
  - Dependencies: D09-T02

- [ ] D28-T02: Implement rate limiting per client identifier; return 429 with `Retry-After` header when exceeded
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Rate limit tested with a rapid request loop
  - Required verification:
    - `pytest apps/api/tests/test_rate_limit.py -v`
  - Dependencies: D08-T01

- [ ] D28-T03: Audit environment variable usage; confirm no secrets appear in logs, source code, or Docker images
  - Status: NOT_STARTED
  - Acceptance criteria:
    - `grep -rn "sk-\|AIza\|secret" apps/` returns no real secrets
    - All secrets sourced from environment
  - Required verification:
    - `grep -rn "sk-\|AIza\|secret" apps/`
  - Dependencies: D08-T01

### Acceptance criteria

- Upload validation tests pass.
- Rate limiting tested.
- No secrets in source.

### Required verification

- `pytest apps/api/tests/test_upload_validation.py apps/api/tests/test_rate_limit.py -v`
- `grep -rn "sk-\|AIza\|secret" apps/` → no real secrets

### Documentation impact

- `docs/operations/security-privacy.md`: confirm limits match threat model

### Dependencies

- D09-T02, D08-T01

### End-of-day deliverable

Validation, rate limiting, and secret hygiene confirmed by tests.

---

## Day 29 — Logging, metrics, CI security checks, and release artifacts

### Goal

Structured logs emit operational events (no user content). Metrics are exported. CI produces release artifacts.

### Tasks

- [ ] D29-T01: Confirm structured logs emit job IDs, latencies, error categories, and provider versions — but no image bytes, OCR text, or translations
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Log output inspected and confirmed free of user content
    - Log schema documented in `docs/operations/observability-operations.md`
  - Required verification:
    - Manual: inspect log output of a full pipeline run
  - Dependencies: D08-T01

- [ ] D29-T02: Export Prometheus-compatible metrics for job queue depth, processing latency, and OCR / translation error rates
  - Status: NOT_STARTED
  - Acceptance criteria:
    - `GET /metrics` returns a valid Prometheus text format response
  - Required verification:
    - `curl -s http://localhost:8000/metrics | grep comic_`
  - Dependencies: D08-T01

- [ ] D29-T03: Add a CI job that runs `bandit` on Python code and `npm audit` on Node packages; fail on high-severity findings
  - Status: NOT_STARTED
  - Acceptance criteria:
    - CI security check passes with no high-severity issues
  - Required verification:
    - Observe CI output
  - Dependencies: D03-T01

- [ ] D29-T04: Produce extension release artifacts (signed zip for Chromium; signed xpi for Firefox) from CI
  - Status: NOT_STARTED
  - Acceptance criteria:
    - CI produces artifact files available for download
  - Required verification:
    - Download and manually inspect CI artifacts
  - Dependencies: D03-T01, D22-T01

### Acceptance criteria

- Logs are clean of user content.
- Metrics endpoint functional.
- Security CI passes.
- Release artifacts produced by CI.

### Required verification

- Manual: log inspection
- `curl -s http://localhost:8000/metrics | grep comic_`
- CI security check ✓

### Documentation impact

- `docs/operations/observability-operations.md`: confirm log schema and metrics

### Dependencies

- D08-T01, D03-T01, D22-T01

### End-of-day deliverable

Operational instrumentation confirmed. CI producing and signing release artifacts.

---

## Day 30 — MVP validation and release candidate

### Goal

All acceptance criteria met on both platforms. Release candidate produced. Documentation current. Final deferred-work report complete.

### Tasks

- [ ] D30-T01: Run all automated test suites and confirm all pass
  - Status: NOT_STARTED
  - Acceptance criteria:
    - `make test` exits 0 with zero failures across all workspaces
  - Required verification:
    - `make test`

- [ ] D30-T02: Perform the desktop acceptance test: open a real foreign-language comic chapter in Chrome, activate the extension, and read translated text
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Translated overlays appear within 10 seconds on a real comic chapter
    - Overlays stay aligned after scroll and resize
    - No user content in logs
  - Required verification:
    - Manual: record the session in `docs/planning/daily-log.md`

- [ ] D30-T03: Perform the Android acceptance test on a real Firefox for Android device with a real comic chapter
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Same overlay quality as desktop
    - Works in portrait and landscape
    - Network recovery works
  - Required verification:
    - Manual: record in `docs/planning/daily-log.md`

- [ ] D30-T04: Resolve all critical defects found during acceptance testing
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Zero open critical defects
  - Required verification:
    - Issue tracker

- [ ] D30-T05: Tag the release candidate in version control
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Git tag `v0.1.0-rc1` present and CI passes on that commit
  - Required verification:
    - `git tag --list v0.1.0-rc1`

- [ ] D30-T06: Update `docs/planning/project-status.md` to record MVP completion with evidence
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Progress block updated to 100% with links to test runs and acceptance records
  - Required verification:
    - `python scripts/validate_progress.py`

- [ ] D30-T07: Produce an implemented-versus-deferred report in `docs/planning/daily-log.md`
  - Status: NOT_STARTED
  - Acceptance criteria:
    - Lists every MVP feature and its status
    - Lists every deferred feature and the rationale
  - Required verification:
    - Manual review

### Acceptance criteria

- All automated tests pass.
- Desktop and Android manual acceptance complete.
- Zero critical defects.
- Release candidate tagged.
- Documentation current.
- Implemented vs. deferred report written.

### Required verification

- `make test`
- Manual: desktop and Android acceptance
- `python scripts/validate_progress.py`
- `git tag --list v0.1.0-rc1`

### Documentation impact

- `docs/planning/project-status.md`: final progress update
- `docs/planning/daily-log.md`: acceptance records and deferred report

### Dependencies

- D29-T04, D27-T03, D24-T01

### End-of-day deliverable

A release candidate artifact for Chrome and Firefox for Android. All acceptance criteria confirmed. Final implemented vs. deferred report available.

---

## Post-MVP (deferred, unchecked)

The following features are planned but explicitly excluded from the 30-day MVP:

- [ ] POST-01: User accounts, authentication, and subscription management
- [ ] POST-02: iPhone, iPad, iOS, iPadOS, and Safari support
- [ ] POST-03: Native Android application
- [ ] POST-04: Perfect original-text erasure and inpainting
- [ ] POST-05: Automatic font detection and recreation
- [ ] POST-06: Custom model fine-tuning
- [ ] POST-07: Local large-language model support
- [ ] POST-08: Kubernetes deployment
- [ ] POST-09: Microservices split
- [ ] POST-10: Automatic full-chapter scraping
- [ ] POST-11: Social or community translation overlay features
- [ ] POST-12: Payment processing

These must not be implemented during the 30-day MVP build.

---

## Final acceptance test

All of the following must be true before declaring the MVP complete:

1. `make test` exits 0.
2. `python scripts/validate_progress.py` exits 0.
3. Desktop Chrome: real comic chapter translated within 10 seconds.
4. Desktop Firefox: same as Chrome result.
5. Firefox for Android: overlays correct in portrait and landscape on a real device.
6. Network recovery confirmed on Android.
7. No user content (image bytes, OCR text, translations) in any log line.
8. `GET /metrics` returns Prometheus-format data.
9. CI security scan passes.
10. Release artifacts available from CI.
