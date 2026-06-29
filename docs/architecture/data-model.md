# 9. Data Model and Lifecycle

## 9.1 Modeling principles

- PostgreSQL stores durable metadata and workflow state, not normal image binaries.
- Original images are temporary by default.
- Machine output and user corrections are versioned rather than overwritten without evidence.
- Provider/model/prompt versions are part of reproducibility and cache validity.
- Public IDs are opaque.
- Owner scope is included in every aggregate lookup and constraint where practical.
- Cache entries are derived data and may be rebuilt.

## 9.2 Conceptual model

```mermaid
flowchart LR
    Owner[Owner / Installation]
    Session[Translation Session]
    Page[Page]
    Job[Processing Job]
    Attempt[Job Attempt]
    Region[Text Region]
    Revision[Region Revision]
    Provider[Provider Run]
    Artifact[Artifact]
    Cache[Cache Entry]

    Owner --> Session
    Session --> Page
    Page --> Job
    Job --> Attempt
    Page --> Region
    Region --> Revision
    Attempt --> Provider
    Page --> Artifact
    Page --> Cache
```

## 9.3 Core entities

### Owner

Represents an authenticated user, workspace, or personal installation identity.

Suggested fields:

```text
id
external_subject
status
created_at
updated_at
```

Do not store identity-provider access tokens in this table.

### TranslationSession

A session also records bounded client compatibility metadata: `client_platform`, `browser_family`, `client_version`, `device_class`, and a small validated capability object. These fields support compatibility analysis; they must not become device fingerprints or authorization inputs.


Represents one active reading context.

```text
id
owner_id
status
source_language_requested
target_language
display_mode
processing_mode
processing_profile_id
temporary_artifact_ttl_seconds
save_results
site_origin_hash nullable
reader_adapter nullable
created_at
updated_at
expires_at
version
```

A raw page URL is not required for the core workflow. If diagnostic URL metadata is ever stored, remove query/fragment, apply privacy review, and use short retention.

### Page

Represents one acquired image/crop under one session.

```text
id
session_id
owner_id
client_page_id
fingerprint
fingerprint_version
source_kind
width
height
status
source_language_effective
target_language
processing_profile_id
latest_revision
priority
created_at
updated_at
expires_at
version
```

Recommended uniqueness:

```text
(session_id, client_page_id)
```

Optional deduplication index:

```text
(owner_id, fingerprint, processing_profile_id, target_language)
```

Deduplication logic must consider expiry and user privacy boundaries.

### ProcessingJob

Durable orchestration state.

```text
id
page_id
owner_id
status
current_stage
requested_profile_id
cancel_requested_at nullable
started_at nullable
completed_at nullable
last_error_code nullable
created_at
updated_at
version
```

### JobAttempt

One execution attempt, preserved for diagnosis.

```text
id
job_id
attempt_number
worker_task_id nullable
status
claimed_at nullable
heartbeat_at nullable
finished_at nullable
retry_reason nullable
safe_error_category nullable
trace_id nullable
created_at
```

Unique constraint:

```text
(job_id, attempt_number)
```

### TextRegion

Stable logical region identity for a page.

```text
id
page_id
stable_region_key
reading_order
region_type
orientation
polygon_json
bounding_box_json
status
current_revision_number
created_at
updated_at
version
```

Coordinates are normalized from 0 to 1 at the domain/API boundary. Provider pixel coordinates are converted before persistence.

### RegionRevision

Versioned OCR/translation/correction content.

```text
id
region_id
revision_number
source_text nullable
source_language nullable
ocr_confidence nullable
translated_text nullable
target_language nullable
translation_origin
source_origin
ocr_provider_run_id nullable
translation_provider_run_id nullable
correction_reason nullable
created_by_type
created_by_owner_id nullable
created_at
```

`created_by_type` examples:

```text
MACHINE
USER
SYSTEM
```

Unique constraint:

```text
(region_id, revision_number)
```

### ProviderRun

Safe operational record for one provider interaction.

```text
id
attempt_id
stage
provider_id
model_id
provider_profile_version
prompt_version nullable
status
request_units nullable
response_units nullable
estimated_cost_minor nullable
currency nullable
provider_request_reference nullable
latency_ms
safe_error_category nullable
started_at
finished_at nullable
```

Do not store raw provider request/response by default. A temporary encrypted debug payload requires explicit operational mode, restricted access, and short TTL.

### Artifact

Metadata for a temporary or saved object.

```text
id
owner_id
session_id
page_id nullable
artifact_type
storage_key
content_type
size_bytes
checksum
status
is_temporary
created_at
expires_at nullable
deleted_at nullable
```

`storage_key` is internal and never accepted from clients.

### CacheEntry

Maps a processing key to reusable results.

```text
id
owner_scope
cache_key
image_fingerprint
processing_profile_id
source_language
target_language
glossary_version nullable
page_result_reference
status
hit_count
created_at
last_hit_at
expires_at
```

A shared cross-user cache requires a separate privacy and legal decision. The safe default is owner-scoped cache.

### IdempotencyRecord

```text
id
owner_id
endpoint
idempotency_key
request_digest
response_status
response_reference
created_at
expires_at
```

Unique constraint:

```text
(owner_id, endpoint, idempotency_key)
```

### DeletionRequest

Tracks asynchronous deletion.

```text
id
owner_id
resource_type
resource_id
status
requested_at
started_at nullable
completed_at nullable
safe_error_category nullable
```

## 9.4 Suggested relationships

```text
Owner 1 ── * TranslationSession
TranslationSession 1 ── * Page
Page 1 ── * ProcessingJob
ProcessingJob 1 ── * JobAttempt
Page 1 ── * TextRegion
TextRegion 1 ── * RegionRevision
JobAttempt 1 ── * ProviderRun
Page 1 ── * Artifact
Owner 1 ── * IdempotencyRecord
```

A page may have multiple jobs because it may be retried or reprocessed with a new profile. One job is marked as the latest/effective job through state or a reference.

## 9.5 Cache key

Recommended canonical input:

```json
{
  "image_fingerprint": "sha256:...",
  "fingerprint_version": "1",
  "normalization_version": "1",
  "detector_id": "easyocr",
  "detector_version": "...",
  "ocr_id": "easyocr",
  "ocr_model_version": "...",
  "reading_order_version": "1",
  "source_language": "ja",
  "translation_provider_id": "provider-alias",
  "translation_model_version": "...",
  "prompt_version": "1",
  "target_language": "vi",
  "glossary_version": null
}
```

Serialize with stable ordering and hash to produce `cache_key`.

Never include secrets. Avoid using raw dialogue as a cache key component.

## 9.6 Lifecycle

### Session lifecycle

```text
ACTIVE
→ PAUSED
→ ACTIVE
→ EXPIRING
→ DELETION_QUEUED
→ DELETED
```

Expiry may trigger automatic deletion. Paused sessions do not submit new pages but can display valid local cache.

### Temporary artifact lifecycle

```text
CREATED
→ AVAILABLE
→ EXPIRING
→ DELETED
```

Failure alternatives:

```text
DELETE_FAILED → retry cleanup
QUARANTINED → restricted manual review
```

### Page lifecycle

```text
DISCOVERED
→ ACQUIRING
→ QUEUED
→ PROCESSING
→ PARTIAL
→ READY
→ EXPIRED
```

Alternative terminals:

```text
FAILED
CANCELLED
UNSUPPORTED
```

Expired source artifacts do not necessarily remove cached text results immediately. Text-result retention follows session/cache policy.

## 9.7 Revision rules

- Machine OCR creates revision 1 or the next system revision.
- Translation may update the same logical revision through a transaction or create a new revision; choose one consistent implementation.
- User correction always creates a new immutable revision.
- Correcting source text marks an existing machine translation stale unless translated text is also corrected.
- Re-translation creates a new machine revision linked to the corrected source revision.
- API exposes the effective revision and may expose history to authorized users.

## 9.8 Transaction boundaries

### Submit page

One database transaction:

1. validate session ownership/status;
2. validate idempotency record;
3. create/reuse page;
4. create job;
5. create artifact metadata;
6. commit;
7. enqueue task using an outbox pattern or reliable post-commit mechanism.

A production-hardening phase should use a transactional outbox if enqueue loss between database commit and broker publish becomes a material risk.

### Worker progressive result

One small transaction per logical result batch:

1. verify active attempt claim;
2. upsert region identities;
3. create region revisions;
4. advance page revision;
5. update job/page status;
6. commit;
7. publish non-durable progress hint if enabled.

Small transactions allow progressive visibility and reduce lock duration.

## 9.9 Indexes

Likely indexes:

```text
translation_sessions(owner_id, status, expires_at)
pages(session_id, status)
pages(owner_id, fingerprint, processing_profile_id, target_language)
processing_jobs(page_id, created_at desc)
processing_jobs(status, created_at)
job_attempts(job_id, attempt_number)
text_regions(page_id, reading_order)
region_revisions(region_id, revision_number desc)
artifacts(status, expires_at)
cache_entries(owner_scope, cache_key, expires_at)
idempotency_records(owner_id, endpoint, idempotency_key)
```

Measure query plans before adding broad indexes. Expiry and cleanup queries require efficient indexes.

## 9.10 Retention categories

| Data | Default retention concept |
|---|---|
| Temporary source image | minutes or hours |
| Temporary region crop | no longer than source image; preferably deleted immediately after stage |
| Session metadata | short configurable period |
| OCR/translation result cache | bounded days, owner-scoped |
| User correction | retained with saved session or deleted with session |
| Provider operational metadata | longer than content, but content-free |
| Application logs/traces | operational retention with no dialogue |
| Backups | documented rolling retention and delayed deletion limitation |

Exact durations are deployment configuration and privacy-policy values, not hard-coded domain constants.

## 9.11 Database migration policy

- use Alembic;
- released migrations are immutable;
- test upgrade from previous released version;
- use expand-and-contract for zero/low-downtime changes;
- large backfills are resumable and observable;
- destructive cleanup occurs only after compatible application versions are deployed;
- rollback is application/artifact rollback plus forward corrective migration where necessary.
