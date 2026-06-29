# 11. Observability and Operations

## 11.1 Operational goals

Operators should answer these questions without viewing comic content:

- Is the API accepting work?
- Are users receiving first regions quickly?
- Where is time spent: upload, queue, OCR, translation, or client polling?
- Which language/profile is failing?
- Is a provider throttling or returning invalid output?
- Are duplicate tasks or retries increasing cost?
- Are temporary artifacts being deleted?
- Did a deployment or model change cause regression?

## 11.2 Correlation model

Use identifiers consistently:

```text
request_id
trace_id
owner_id_hash or safe owner reference
session_id
page_id
job_id
attempt_id
region_id
provider_run_id
client_platform
browser_family
client_version
device_class
processing_profile_id
```

The extension creates a client request ID. The API returns the effective request ID and propagates trace context through job/task metadata. The worker starts or continues a trace using safe metadata.

Never use raw page URL, image bytes, OCR text, or translation as correlation data.

## 11.3 Structured logging

Example API log:

```json
{
  "timestamp": "2026-06-28T15:00:02Z",
  "level": "INFO",
  "event": "page_submission_accepted",
  "request_id": "req_01J...",
  "trace_id": "4f...",
  "session_id": "01J...",
  "page_id": "01J...",
  "job_id": "01J...",
  "source_kind": "DIRECT_IMAGE",
  "image_bytes": 2481023,
  "image_pixels": 3840000,
  "processing_profile_id": "default-cjk-v1",
  "duration_ms": 118
}
```

Example worker log:

```json
{
  "timestamp": "2026-06-28T15:00:05Z",
  "level": "INFO",
  "event": "processing_stage_completed",
  "job_id": "01J...",
  "attempt_id": "01J...",
  "stage": "OCR",
  "provider_id": "easyocr",
  "region_count": 7,
  "duration_ms": 1420,
  "worker_pool": "ocr-cpu"
}
```

Logging rules:

- stable event names;
- safe enums for error categories;
- no dialogue/content;
- no tokens, cookies, signed URLs, object keys, or provider payloads;
- sampling only for high-volume success logs, never for required audit/state events;
- exception stack traces stored only in restricted operational systems and sanitized.

## 11.4 Metrics

### API

```text
http_requests_total{route,method,status}
http_request_duration_seconds{route,method}
page_submissions_total{source_kind,language,profile,result,client_platform,browser_family}
page_upload_bytes
rate_limit_rejections_total{scope}
auth_failures_total{reason}
```

### Queue and worker

```text
jobs_created_total{profile}
jobs_terminal_total{status,stage,error_category}
job_queue_wait_seconds{queue}
processing_stage_duration_seconds{stage,provider,language}
processing_retries_total{stage,reason}
processing_inflight{queue}
provider_requests_total{provider,model,result}
provider_rate_limits_total{provider}
provider_units_total{provider,unit_type}
provider_estimated_cost_minor{provider,currency}
duplicate_task_claims_total{stage}
```

### Quality and product

Use aggregate, content-free metrics:

```text
regions_detected_per_page{language}
regions_translated_per_page{language}
partial_pages_total{reason}
manual_capture_fallback_total{reason}
local_cache_hits_total{profile}
server_cache_hits_total{profile}
time_to_first_region_seconds{language,profile}
time_to_page_ready_seconds{language,profile}
overlay_render_failures_total{reason,client_platform}
android_orientation_relayout_total{result}
android_background_resume_total{result}
```

### Retention

```text
temporary_artifacts_active
temporary_artifact_age_seconds
artifact_cleanup_total{result}
artifact_cleanup_lag_seconds
deletion_requests_total{status}
```

Avoid high-cardinality labels such as page ID, full error message, URL, or user ID in metrics.

## 11.5 Distributed traces

Suggested spans:

```text
page.submit
  ├─ image.validate
  ├─ artifact.store
  ├─ db.page_job.create
  └─ task.enqueue

page.process
  ├─ task.claim
  ├─ artifact.read
  ├─ image.normalize
  ├─ cache.lookup
  ├─ region.detect
  ├─ ocr.recognize
  ├─ reading_order.resolve
  ├─ translation.request
  ├─ db.regions.persist
  └─ artifact.cleanup_schedule
```

Trace attributes are safe and bounded. Do not attach source or translated text.

## 11.6 Service level indicators and objectives

Initial beta SLOs:

| SLI | SLO |
|---|---:|
| API availability | 99.5% monthly |
| Successful page submission latency | 95% under 500 ms excluding body transfer |
| Accepted jobs reaching terminal state | 99% within configured maximum processing window |
| First region latency on representative uncached page | 90% under 5 s |
| Temporary artifact cleanup | 99.9% within TTL + cleanup allowance |
| Cross-owner authorization correctness | 100% tested; zero known incidents |

AI quality metrics are release gates and product indicators, not conventional availability SLOs.

## 11.7 Dashboards

### Product experience

- active sessions and pages;
- time to first region;
- page completion latency;
- manual capture rate;
- local/server cache hit rate;
- page outcomes by source language and client version.

### Processing

- queue depth and oldest age;
- stage duration percentiles;
- worker concurrency and utilization;
- retries and duplicate claims;
- partial/failed pages by safe category.

### Providers and cost

- requests, latency, 429s, errors;
- unit consumption and estimated cost;
- model/profile version comparison;
- circuit-breaker state.

### Privacy and lifecycle

- active temporary artifacts;
- oldest artifact past TTL;
- cleanup success/failure;
- deletion backlog;
- log scanner/content-leak canary status.

### Release health

- error/latency by release version;
- extension client version distribution;
- API compatibility rejections;
- migration and deployment status.

## 11.8 Alerts

Page only on actionable user impact or security risk.

Examples:

- API availability/error budget burn;
- oldest queue item exceeds threshold;
- first-region latency burn rate;
- provider failure/rate-limit spike with no fallback;
- artifact cleanup lag beyond policy;
- deletion backlog beyond target;
- database connection exhaustion;
- worker crash loop;
- unexpected provider cost spike;
- cross-owner/security canary failure;
- secret/content leakage detector alert.

Ticket-level alerts:

- gradual cache-hit decline;
- one low-volume language quality regression;
- nonurgent dependency vulnerability;
- old client-version usage.

## 11.9 Health checks

### API liveness

Proves process/event loop can respond. It does not call all dependencies.

### API readiness

Checks required dependencies with short timeouts:

- database connection/query;
- broker connectivity;
- required configuration;
- optional object storage based on deployment policy.

### Worker readiness

- broker connectivity;
- database connectivity;
- object storage access;
- model loaded or loadable;
- provider configuration present.

A remote translation provider outage may mark a profile degraded rather than kill all API readiness.

## 11.10 Runbooks

### Queue backlog

1. confirm queue and oldest message age;
2. identify stage/language/profile concentration;
3. check worker health and recent deployment;
4. check provider throttling;
5. pause prefetch or lower per-user concurrency if needed;
6. scale appropriate worker pool;
7. avoid purging jobs without preserving durable state;
8. communicate expected degradation;
9. verify recovery and cost.

### Provider outage

1. verify safe provider status and error category;
2. open circuit breaker if configured;
3. stop unbounded retries;
4. preserve queued/partial state;
5. enable approved fallback profile if quality/privacy/cost policy allows;
6. surface temporary unavailable status to clients;
7. reconcile jobs after recovery;
8. review provider incident and retry cost.

### Temporary artifact cleanup failure

1. identify oldest object and affected bucket/prefix;
2. check cleanup worker and lifecycle policy;
3. verify storage permissions/credentials;
4. prevent creation of permanent objects by mistake;
5. run bounded idempotent cleanup;
6. validate deletion evidence;
7. assess privacy incident threshold;
8. fix alert/permission gap.

### Bad model/profile release

1. disable profile through configuration/feature flag;
2. stop new jobs using it;
3. preserve existing evidence;
4. roll back provider/model/prompt config;
5. invalidate incompatible cache entries;
6. run quality corpus;
7. selectively reprocess affected user pages only with consent/policy;
8. document regression.

### Android client regression

1. Compare error/latency by Android, Firefox version, extension version, and device class.
2. Disable Android-only feature flags such as prefetch or aggressive compression.
3. Roll back the Firefox package if the regression is release-specific.
4. Keep cached reading available and surface a clear limitation.
5. Add the device/browser scenario to the regression matrix.

### Extension release regression

1. confirm client version concentration;
2. disable risky server feature for that client if possible;
3. publish rollback/hotfix artifact;
4. keep API backward-compatible with previous version;
5. update minimum-client version only for security-critical cases;
6. review manifest/permission and browser test gap.

### Suspected content leakage

1. restrict access to affected telemetry/storage;
2. stop or filter the leaking pipeline;
3. preserve security evidence without spreading content;
4. rotate credentials if involved;
5. determine scope and retention;
6. execute incident notification/legal process as applicable;
7. delete leaked content where possible;
8. add automated regression test and post-incident actions.

## 11.11 Backup and restore

Back up durable metadata, not replaceable temporary images by default.

Requirements:

- encrypted managed PostgreSQL backups;
- documented retention and restore point objectives;
- regular restore test to isolated environment;
- restore procedure includes schema/application compatibility;
- object-storage versioning only for explicitly saved artifacts if required;
- Redis is not treated as the only backup of business state;
- deletion policy explains delayed removal from rolling backups.

Initial targets to validate:

```text
RPO: 24 hours or better for beta metadata
RTO: 4 hours or better for beta service
```

Tighten only when product impact justifies cost.

## 11.12 Deployment operations

Recommended sequence:

1. build and scan immutable artifacts;
2. apply backward-compatible database expansion migration;
3. deploy API/worker to staging;
4. run synthetic translation and cleanup canaries;
5. promote same digests to production;
6. monitor release metrics by version;
7. complete data backfill if needed;
8. remove old schema only in later release.

Worker shutdown:

- stop accepting new tasks;
- allow bounded graceful completion;
- requeue/mark interrupted tasks safely;
- do not acknowledge work before durable result/state is written.

## 11.13 Capacity and cost management

Track:

- average bytes and pixels per page;
- regions per page;
- OCR CPU/GPU seconds;
- translation units/tokens/characters;
- temporary storage byte-hours;
- database growth by table;
- cache hit savings;
- cost per successful page and source language.

Controls:

- page and concurrency limits;
- viewport-only processing;
- stop prefetch on hidden tabs;
- cache compatible results;
- batch translation context without exceeding provider limits;
- autoscale workers based on queue age, not CPU alone;
- budget alerts and provider circuit breakers;
- retention cleanup.

## 11.14 Operational readiness checklist

- dashboards exist and have owners;
- SLOs and alert thresholds are documented;
- logs/traces are content-free;
- synthetic page canary runs;
- queue, provider, cleanup, and deployment runbooks are tested;
- backup restore is tested;
- production credentials use least privilege;
- feature flags and rollback are available;
- provider quota and budget alerts are enabled;
- on-call/contact process is documented for public beta;
- known limitations are visible to users.
