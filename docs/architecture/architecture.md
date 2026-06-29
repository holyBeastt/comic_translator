# 3. System Architecture

## 3.1 Architecture style

The system is a **shared browser-extension core plus platform adapters, FastAPI modular monolith, and independent processing workers**.

This avoids two bad extremes:

- a duplicated desktop app and Android app;
- premature microservices that are difficult for a small team to operate.

## 3.2 System context

```mermaid
flowchart LR
    D[Chromium Desktop Extension]
    A[Firefox Android Extension]
    Site[Comic Website]
    API[FastAPI API]
    DB[(PostgreSQL)]
    R[(Redis)]
    S[(Temporary Object Storage)]
    W[OCR and Translation Workers]
    P[AI Providers]

    D <--> Site
    A <--> Site
    D -->|HTTPS| API
    A -->|HTTPS| API
    API --> DB
    API --> R
    API --> S
    R --> W
    W --> DB
    W --> S
    W --> P
```

## 3.3 Extension architecture

```mermaid
flowchart TB
    subgraph SharedCore[Shared Core]
      Discovery[Page Discovery]
      Scheduler[Viewport Scheduler]
      Geometry[Normalized Geometry]
      State[Session State]
      Cache[Local Cache]
      ApiClient[API Client]
      Overlay[Overlay Engine]
    end

    subgraph Chromium[Chromium Desktop Adapter]
      CSW[MV3 Service Worker]
      CPerm[Chromium Permissions]
      CUI[Popup / Side Panel]
      CCapture[Desktop Capture]
    end

    subgraph Android[Firefox Android Adapter]
      FBG[Event-driven Background Page]
      FPerm[Firefox Permissions]
      FUI[Touch Compact UI]
      FCapture[Android Capture/Fallback]
      FViewport[Rotation and Mobile Viewport]
    end

    Chromium --> SharedCore
    Android --> SharedCore
```

### Shared core responsibilities

- candidate image detection and scoring;
- stable page identity;
- viewport priority and bounded prefetch;
- normalized coordinates;
- processing-state reducer;
- API contracts and polling;
- cache-key construction;
- provider-independent user states;
- overlay layout calculations.

### Chromium desktop adapter

- MV3 service worker integration;
- desktop toolbar/popup/side panel;
- Chromium permissions and capture;
- desktop keyboard/mouse interaction;
- Chromium-specific manifest generation.

### Firefox Android adapter

- Firefox manifest and `browser_specific_settings`;
- event-driven background context;
- touch-friendly activation and controls;
- dynamic toolbar/viewport compensation;
- portrait/landscape changes;
- mobile memory and bandwidth policy;
- Firefox Android capability checks.

The adapter is small. Do not fork discovery, state machines, API logic, or cache semantics.

## 3.4 Background lifecycle

Browser background contexts are disposable.

Rules:

- register listeners synchronously at startup;
- write resumable state to extension storage or IndexedDB;
- keep long work on the backend;
- use alarms instead of ordinary long timers;
- make messages idempotent;
- rebuild in-memory indexes after restart;
- tolerate tab closure and Android process termination.

## 3.5 UI architecture

### In-page overlay

The primary output is an isolated Shadow DOM overlay anchored to the source image.

For normalized box `(x, y, width, height)`:

```text
left   = x * displayedImageWidth
 top   = y * displayedImageHeight
width  = width * displayedImageWidth
height = height * displayedImageHeight
```

Recalculate on:

- image resize;
- page zoom/layout change;
- DOM replacement;
- responsive source change;
- Android orientation change;
- browser toolbar viewport change;
- display density changes when observable.

### Controls

Desktop may use popup and side-panel UI. Android must not require a side panel. It uses a compact in-page controller or popup with large touch targets.

Overlay pointer events are disabled except on explicit controls, so normal scrolling and taps continue to work.

## 3.6 Page discovery and priority

The generic adapter observes:

- `<img>` and responsive `currentSrc`;
- lazy-loading data attributes;
- repeated vertical images;
- dimensions/aspect ratios;
- reader containers;
- user-selected regions.

It excludes icons, avatars, ads, and small decorations.

Priority:

1. user-selected region;
2. most visible page;
3. next likely page;
4. no further work when hidden, paused, offline, or at concurrency limit.

Android prefetch defaults to one page and can be disabled on constrained networks.

## 3.7 Image acquisition

### Direct image bytes

Preferred when permission and browser policy allow it:

```text
identify current image source
→ platform adapter obtains bytes
→ validate media type and size
→ fingerprint
→ upload
```

### Visible-region capture

Fallback for canvas, protected cross-origin rendering, or inaccessible image bytes. It is user-initiated or event-bounded, never continuous recording.

Capture geometry accounts for scroll offset, visual viewport, CSS pixels, device pixel ratio, and crop bounds.

### Manual upload harness

A development web page and API harness remain available for OCR/translation testing without the extension. They are not the main product.

## 3.8 Backend modules

```text
identity
translation_sessions
pages
processing_jobs
text_regions
provider_catalog
cache
artifacts
usage_and_quota
health
```

The API owns validation, ownership, orchestration, and persistence. Workers own CPU/GPU/AI execution. Browser platform metadata is recorded for compatibility analytics but does not change core domain semantics.

## 3.9 Processing pipeline

```text
validate bytes
→ safe decode and normalize
→ fingerprint
→ versioned cache lookup
→ detect text regions
→ OCR
→ reading-order resolution
→ contextual translation
→ persist progressive region revisions
→ client polling response
→ artifact cleanup
```

Each stage records provider/model/profile versions. Partial success is allowed: successful regions remain visible when another region fails.

## 3.10 State machines

### Page

```text
NEW → UPLOADING → QUEUED → PROCESSING → PARTIAL → READY
                              ├──────────────→ FAILED
                              └──────────────→ CANCELLED
```

### Region

```text
DETECTED → OCR_READY → TRANSLATING → READY
             ├───────────────→ FAILED
             └───────────────→ NEEDS_REVIEW
```

Transitions are validated in the domain layer and written transactionally.

## 3.11 Request sequence

```mermaid
sequenceDiagram
    participant E as Extension
    participant A as API
    participant D as PostgreSQL
    participant Q as Redis
    participant W as Worker
    participant O as Object Storage

    E->>A: Create session with client metadata
    A->>D: Persist session
    A-->>E: session_id
    E->>A: Submit page bytes + idempotency key
    A->>O: Store temporary object
    A->>D: Create page/job/outbox
    A-->>E: 202 Accepted
    A->>Q: Publish task after commit
    W->>Q: Claim task
    W->>O: Read image
    W->>W: Detect/OCR/translate
    W->>D: Persist progressive regions
    E->>A: Poll page/regions cursor
    A-->>E: New revisions
    E->>E: Render overlay
```

## 3.12 Idempotency

- client submissions include an idempotency key;
- page fingerprints and processing profile versions form cache identity;
- queue tasks use durable claims/attempt rows;
- retries do not create duplicate final regions;
- client polling can repeat safely;
- overlay updates use region revision/version.

## 3.13 Cache architecture

Cache key includes:

```text
image_fingerprint
+ normalization_version
+ detector_version
+ OCR_provider/model/version
+ reading_order_version
+ source_language
+ target_language
+ translation_provider/model/prompt_version
+ glossary_version
```

Tiers:

1. IndexedDB local cache;
2. Redis short-lived coordination/cache;
3. PostgreSQL cache metadata/result references;
4. object storage only when larger serialized artifacts are justified.

Mobile cache limits are smaller and eviction is more aggressive.

## 3.14 Failure handling

### Extension

- permission denied → manual capture or explanation;
- browser API unsupported → capability-specific fallback;
- background restart → restore persisted session;
- Android process killed → resume from server job ID;
- orientation/resize → recompute geometry;
- offline → show cached results and pause new submissions;
- backend unavailable → bounded retry with user-visible state.

### API

- invalid/oversized image → stable 4xx problem response;
- duplicate request → return existing resource;
- unavailable dependency → readiness failure and 503;
- quota exceeded → 429 with retry information.

### Worker

- transient provider failure → bounded retry/jitter;
- permanent content/provider failure → failed region/page category;
- timeout → cancelled attempt and safe retry policy;
- duplicate delivery → no duplicate final state.

## 3.15 Scaling

- API replicas scale with HTTP traffic.
- Worker pools scale independently by queue and hardware.
- PostgreSQL remains the durable source of truth.
- Redis is not used as the only job-status store.
- Multi-region deployment is deferred until real latency/residency needs exist.

## 3.16 Security boundaries

- extension never contains provider secrets;
- API never accepts arbitrary server-side URLs in MVP;
- image decode occurs under limits;
- object access uses short-lived references;
- owner scope protects all sessions/pages/results;
- OCR text is untrusted model input;
- logs and metrics never include content.

## 3.17 Evolution path

Possible future extraction points:

- GPU OCR service;
- translation gateway;
- terminology service;
- native Android reader.

Extraction requires measurements and an ADR. iOS/iPadOS/Safari remain out of scope unless the product scope changes formally.
