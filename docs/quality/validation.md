# 4. Validation Strategy

## 4.1 Purpose

Validation must prove four things:

1. the product improves reading;
2. desktop and Android clients behave safely;
3. OCR/translation quality is measured rather than assumed;
4. the system is deployable, observable, private, and recoverable.

## 4.2 Environments

### Local

- synthetic reader fixtures;
- fake AI providers;
- Docker Compose infrastructure;
- unpacked Chromium build;
- Firefox desktop build;
- optional Android device connected for manual testing.

### CI

- formatting, lint, typing;
- unit/integration/contract tests;
- Chromium and Firefox builds;
- `web-ext lint` with Android metadata;
- generated manifest inspection;
- container/security scans;
- quality smoke corpus.

### Staging

- production-like backend;
- beta extension channels;
- synthetic content only;
- physical Android device matrix;
- load, provider-failure, retention, and rollback tests.

## 4.3 Fixture policy

Commit only synthetic, licensed, or public-domain material. Store expected regions, source text, reading order, and translations as versioned ground truth.

Fixtures cover:

- Chinese, Japanese, Korean;
- horizontal and vertical text;
- manga pages and long-strip manhwa;
- clean and noisy images;
- desktop and mobile viewport layouts;
- canvas/cross-origin/manual-capture fallbacks.

## 4.4 Product validation

Observe representative tasks:

- activate translation;
- understand loading state;
- read the first translated bubble;
- continue scrolling;
- toggle original/translated view;
- retry a failed region;
- use manual capture;
- rotate an Android device;
- recover after network interruption.

Measure completion, time to first useful text, fallbacks, corrections, and subjective usefulness.

## 4.5 Platform compatibility matrix

| Scenario | Chromium desktop | Firefox Android |
|---|---:|---:|
| Standard `<img src>` | Required | Required |
| Responsive `srcset/currentSrc` | Required | Required |
| Lazy-loaded long strip | Required | Required |
| Infinite-scroll reader | Required fixture | Required fixture |
| Cross-origin CDN image | Direct or fallback | Direct or fallback |
| Canvas reader | Manual capture | Manual capture |
| Page zoom | Required | Required |
| Orientation change | Not applicable | Required |
| Browser toolbar viewport change | Not applicable | Required |
| Background context restart | Required | Required |
| Offline cached page | Should | Should |
| Unsupported protected reader | Safe failure | Safe failure |

Supported release matrix records explicit browser versions and Android OS/device coverage. “Latest” is not stored as an eternal requirement; each release captures tested versions.

## 4.6 Android validation matrix

Minimum categories:

- one low/mid-memory phone;
- one modern phone;
- one Android tablet or large-screen emulator;
- portrait and landscape;
- touch, swipe, pinch zoom;
- Wi-Fi, throttled network, temporary offline;
- browser background/foreground transition;
- process recreation;
- long vertical chapter;
- page containing dynamic toolbar/visual viewport changes.

Android acceptance checks:

- overlay remains aligned after rotation and zoom;
- touch scrolling is not intercepted;
- controls have usable touch targets;
- memory does not grow without bound;
- upload compression does not make OCR unusable;
- a killed/restarted background context can resume from durable state;
- prefetch is bounded and respects constrained-network settings.

## 4.7 Extension test layers

### Unit

- candidate scoring;
- normalized geometry;
- platform capability resolution;
- mobile viewport conversion;
- reducers and state machines;
- cache keys and eviction;
- retry/backoff;
- message validation.

### Component

- desktop popup;
- Android compact controls;
- permission explanation;
- status/error/offline states;
- correction editor;
- overlay text sizing and accessibility.

### Integration/E2E

- activation and injection;
- page discovery;
- background restart;
- submit/poll/render flow;
- cache reuse;
- resize/scroll/rotation alignment;
- permission denial;
- backend outage;
- full UI removal.

Use Playwright for Chromium-controlled pages. Use Firefox desktop plus `web-ext` for compatibility, then physical Android smoke and regression tests for mobile-specific behavior.

## 4.8 API and domain validation

- state transitions;
- idempotency;
- owner scope;
- language/profile validation;
- client metadata validation;
- retention calculation;
- migrations;
- outbox/task publication;
- progressive region retrieval;
- duplicate task delivery;
- cleanup and deletion;
- API compatibility with old client versions.

## 4.9 Region and OCR evaluation

Region detection:

- precision, recall, F1;
- IoU threshold distribution;
- missed/merged/split region categories.

OCR:

- character error rate;
- exact-match rate for short labels;
- failure rate;
- confidence calibration;
- latency and memory.

Report by language, orientation, image quality, acquisition method, and processing profile.

## 4.10 Reading order and translation

Reading-order evaluation uses pairwise ordering accuracy and full-page sequence accuracy.

Translation is reviewed on a 1–5 rubric:

- meaning preservation;
- natural English/Vietnamese;
- consistency of names/terms;
- context use;
- readability inside the available region.

Machine metrics may support analysis but do not replace human review.

## 4.11 Overlay validation

### Geometry

- normalized coordinates map correctly;
- overlay follows responsive resize;
- Android rotation and visual viewport changes are handled;
- scroll and zoom do not create unacceptable drift;
- stale overlays are removed when an image is replaced.

### Readability

- contrast and opacity;
- text fit and overflow;
- vertical and horizontal source text;
- small mobile screens;
- user-controlled size/visibility.

### Host-page safety

- no global CSS leakage;
- no blocked scroll/tap outside controls;
- no broken navigation;
- complete cleanup on disable.

## 4.12 Performance and reliability

Client metrics:

- activation time;
- discovery time;
- overlay render time;
- cache lookup time;
- memory growth;
- dropped frames/scroll jank;
- Android upload bytes and battery-sensitive behavior.

Backend metrics:

- submission latency;
- queue wait;
- per-stage latency;
- first-region and page-ready latency;
- retry rate;
- provider cost;
- cleanup lag.

Test normal, burst, rapid-scroll, provider-throttle, worker-restart, API-restart, Redis disruption, and database-failover scenarios.

## 4.13 Security and privacy validation

- least-privilege manifest review per build;
- no remote executable code;
- malicious page/CSS isolation;
- filename/MIME/decode-bomb tests;
- authorization and owner isolation;
- SSRF prevention;
- prompt-injection tests;
- secret scanning;
- log/content leakage scanning;
- retention and deletion proof;
- Android local-storage and permission review.

## 4.14 Release gates

### Pull request

- quality checks pass;
- relevant platform tests pass;
- generated contracts/manifests have no unexplained drift;
- documentation is updated;
- no high-severity security finding.

### Desktop beta

- complete vertical slice;
- controlled reader matrix passes;
- latency and quality baselines recorded;
- rollback artifact available.

### Android beta

- Firefox Android compatibility lint passes;
- physical-device matrix passes;
- rotation/zoom/background recovery pass;
- touch scrolling remains smooth;
- Android-specific permissions and disclosure are reviewed;
- mobile telemetry is content-free.

## 4.15 Validation evidence

Store versioned reports under `tests/quality/reports/` or CI artifacts. Each report includes commit, browser/client version, device class, processing profile, dataset version, configuration, and date.
