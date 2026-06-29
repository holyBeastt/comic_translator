# 6. Requirements

## 6.1 Conventions

- `MUST`: required for MVP acceptance.
- `SHOULD`: important but may be deferred with documented reason.
- `COULD`: optional after the main flow is stable.
- Requirements use stable IDs so tests, issues, and pull requests can reference them.

## 6.2 Platform requirements

| ID | Requirement | Priority | Acceptance |
|---|---|---:|---|
| PLT-001 | The system MUST provide a Chromium desktop extension build. | MUST | Installs and passes supported desktop matrix. |
| PLT-002 | The system MUST provide a Firefox for Android extension build. | MUST | Installs and passes Android beta matrix. |
| PLT-003 | Shared business logic MUST be reused across desktop and Android. | MUST | Core modules do not import platform implementations. |
| PLT-004 | Browser-specific APIs MUST be accessed through typed adapters. | MUST | Architecture/lint review finds no uncontrolled platform calls. |
| PLT-005 | The client MUST recover from background-context restart. | MUST | Active server jobs resume after simulated restart. |
| PLT-006 | iOS, iPadOS, Safari, and Chrome Android extension support MUST remain out of scope. | MUST | No release claim or build target exists. |
| PLT-007 | A native Android application COULD be evaluated after MVP. | COULD | Requires new ADR. |

## 6.3 Activation and settings

| ID | Requirement | Priority | Acceptance |
|---|---|---:|---|
| ACT-001 | Translation MUST be user-initiated per tab/session. | MUST | No processing before activation. |
| ACT-002 | The user MUST select English or Vietnamese target. | MUST | Choice persists locally. |
| ACT-003 | Source language MUST support auto/Chinese/Japanese/Korean. | MUST | Invalid values rejected. |
| ACT-004 | The user MUST pause, resume, hide, and remove overlays. | MUST | Actions work without reloading host page. |
| ACT-005 | Android controls MUST use touch-friendly targets. | MUST | Device review passes accessibility criteria. |
| ACT-006 | The client SHOULD expose privacy and retention status. | SHOULD | User can inspect current processing mode. |

## 6.4 Discovery and acquisition

| ID | Requirement | Priority | Acceptance |
|---|---|---:|---|
| ACQ-001 | The extension MUST detect standard image-based comic pages. | MUST | Controlled `<img>` fixtures pass. |
| ACQ-002 | It MUST observe lazy-loaded/replaced images. | MUST | Long-strip fixture passes. |
| ACQ-003 | It MUST prioritize the most visible or selected page. | MUST | Scheduler test proves ordering. |
| ACQ-004 | Prefetch MUST be bounded. | MUST | In-flight and queued page limits enforced. |
| ACQ-005 | Direct image bytes SHOULD be used when safely available. | SHOULD | Original resolution submitted on allowed fixture. |
| ACQ-006 | Manual capture MUST be available when direct acquisition fails. | MUST | Canvas/cross-origin fixture has fallback. |
| ACQ-007 | Capture MUST NOT run continuously. | MUST | No capture loop without bounded event/user action. |
| ACQ-008 | Mobile upload SHOULD resize/compress only within configured quality rules. | SHOULD | OCR quality regression remains within threshold. |
| ACQ-009 | The system MUST NOT crawl or download whole chapters automatically. | MUST | Scheduler only processes bounded visible/nearby pages. |

## 6.5 Sessions and processing

| ID | Requirement | Priority | Acceptance |
|---|---|---:|---|
| JOB-001 | Page submission MUST create durable asynchronous work. | MUST | Job survives API restart. |
| JOB-002 | Submissions MUST support idempotency. | MUST | Duplicate key returns same effective resource. |
| JOB-003 | Processing MUST support partial region results. | MUST | First regions are readable before full page completion. |
| JOB-004 | Queue delivery MUST be safe when duplicated. | MUST | Duplicate task test creates no duplicate final state. |
| JOB-005 | Retry MUST distinguish transient and permanent failure. | MUST | Policy tests pass. |
| JOB-006 | User MUST be able to cancel queued/processing work when feasible. | MUST | State reaches terminal cancellation. |
| JOB-007 | OCR/translation providers MUST be replaceable. | MUST | Fake and real adapters satisfy same ports. |
| JOB-008 | Provider/model/prompt/profile versions MUST be recorded. | MUST | Result metadata contains versions. |

## 6.6 Overlay and review

| ID | Requirement | Priority | Acceptance |
|---|---|---:|---|
| UI-001 | Results MUST be displayed non-destructively. | MUST | Source image remains unchanged. |
| UI-002 | API bounding boxes MUST use normalized coordinates. | MUST | Contract and geometry tests pass. |
| UI-003 | Overlays MUST follow resize and scroll. | MUST | Desktop fixture matrix passes. |
| UI-004 | Android overlays MUST recover after orientation and viewport changes. | MUST | Device matrix passes threshold. |
| UI-005 | Overlay interaction MUST NOT block normal scroll/touch outside controls. | MUST | Gesture tests pass. |
| UI-006 | Users MUST inspect source and translated text. | MUST | Review surface available on both platforms. |
| UI-007 | Users SHOULD correct OCR and translation. | SHOULD | Revision is saved and overlay updates. |
| UI-008 | Failed regions SHOULD be retryable independently. | SHOULD | Other successful regions remain unchanged. |
| UI-009 | Side panel MUST NOT be required on Android. | MUST | Android workflow works with compact/in-page UI. |

## 6.7 Cache and retention

| ID | Requirement | Priority | Acceptance |
|---|---|---:|---|
| DAT-001 | Cache identity MUST include input fingerprint and all output-affecting versions. | MUST | Version change causes miss. |
| DAT-002 | Compatible results SHOULD be cached locally. | SHOULD | Reload uses IndexedDB result. |
| DAT-003 | Android cache MUST have configurable stricter limits. | MUST | Eviction respects mobile limit. |
| DAT-004 | Source image bytes MUST expire by default. | MUST | Cleanup test proves deletion. |
| DAT-005 | Users MUST be able to request deletion of durable session data. | MUST | Deletion workflow completes. |
| DAT-006 | Permanent saved artifacts require explicit user action. | MUST | No automatic permanent artifact. |

## 6.8 Authentication and ownership

| ID | Requirement | Priority | Acceptance |
|---|---|---:|---|
| AUTH-001 | Local development MAY use anonymous installation identity. | SHOULD | Clearly separated from production mode. |
| AUTH-002 | Hosted production MUST authenticate users/installations. | MUST | Invalid tokens rejected. |
| AUTH-003 | Every durable resource MUST be owner-scoped. | MUST | Cross-owner tests return 404/403 as policy defines. |
| AUTH-004 | Extension bundles MUST contain no provider secrets. | MUST | Secret scan and bundle inspection pass. |

## 6.9 Performance requirements

| ID | Requirement | Target |
|---|---|---:|
| PERF-001 | Client UI activation p95 | < 400 ms |
| PERF-002 | Cached overlay p95 | < 1 s |
| PERF-003 | First uncached region median | < 4 s on representative test profile |
| PERF-004 | Normal page p95 | < 12 s |
| PERF-005 | Page submission API p95 excluding transfer | < 500 ms |
| PERF-006 | Android interaction | no persistent scroll-blocking/jank in matrix |
| PERF-007 | In-flight pages per client | bounded and configurable |

These are initial validation targets, not guaranteed public SLAs.

## 6.10 Reliability requirements

- Durable job status MUST live in PostgreSQL.
- Client polling MUST be repeatable and resumable.
- Network loss MUST not corrupt state.
- Android foreground/background transitions MUST preserve recoverable session identifiers.
- Provider outage MUST produce clear partial/failed states.
- Temporary cleanup MUST be retried and monitored.
- Every terminal state MUST be explicit.

## 6.11 Security requirements

- least-privilege permissions per platform;
- no remote executable extension code;
- no arbitrary server-side URL fetch;
- strict image byte/pixel/decode limits;
- TLS for hosted traffic;
- rate limits and quotas;
- sanitized provider errors;
- prompt-injection-resistant translation contract;
- dependency, secret, and container scanning;
- no bypass of site controls.

## 6.12 Privacy requirements

- no raw dialogue or translation in logs/metrics/traces;
- no image bytes in telemetry;
- privacy disclosure for third-party providers;
- retention and deletion policy visible to users;
- Android local cache clear/delete action;
- data minimization for client telemetry;
- no browsing history collection beyond data required for the active session.

## 6.13 Maintainability requirements

- modular monolith boundaries;
- typed contracts;
- migrations for schema changes;
- deterministic fake providers;
- automated formatting/lint/type/test/build;
- ADR for major architecture changes;
- platform-specific behavior isolated;
- documentation updated with code changes.

## 6.14 Observability requirements

Metrics MUST include safe platform dimensions:

```text
client_platform = desktop | android
browser_family = chromium | edge | firefox
client_version
processing_profile
source_language
target_language
```

Never use user ID, page URL, OCR text, translation, or full exception message as metric labels.

## 6.15 Accessibility requirements

- keyboard operation for desktop controls;
- touch-friendly Android controls;
- visible focus;
- semantic labels;
- contrast and text-size controls;
- reduced-motion support where applicable;
- overlays can be disabled instantly.

## 6.16 Legal and acceptable use

- users process content they are authorized to access;
- the project does not redistribute source comics;
- the project does not bypass technical protections;
- fixtures must be synthetic, licensed, or public domain;
- provider terms and data-processing policies are reviewed.

## 6.17 MVP acceptance scenario

The MVP is accepted when:

1. A desktop user opens a controlled chapter, activates the extension, and receives progressive translated overlays.
2. The same shared processing behavior works in Firefox for Android.
3. Android rotation, zoom, scrolling, and background/foreground transitions do not lose recoverable state or break the page.
4. Permission denial and inaccessible images have a manual fallback.
5. Cached pages reappear within target.
6. Temporary images expire.
7. Logs contain no content.
8. CI builds separate Chromium and Firefox artifacts and validates both.
