# ADR-0003: Ephemeral Images and Versioned Cache by Default

- Status: Accepted
- Date: 2026-06-28

## Context

The product processes comic images and extracted dialogue, which may be private and copyrighted. The main use case is immediate reading, not hosting a personal comic library. Permanent storage increases privacy risk, legal exposure, storage cost, and deletion complexity.

At the same time, repeatedly processing an unchanged page wastes time and provider cost.

## Decision

- Original images and region crops are temporary by default.
- Every temporary object has an expiry and cleanup workflow.
- Permanent exports require explicit user action and a separately enabled feature.
- OCR/translation results may be cached for a bounded period.
- Cache validity includes image fingerprint plus normalization, detector, OCR, reading-order, translation model, prompt, target language, and glossary versions.
- Default server cache is owner-scoped.
- Extension IndexedDB stores bounded local results for fast repeat reading.
- Normal logs and metrics never contain image bytes or dialogue.

## Alternatives considered

### Permanently store every upload/result

Rejected because it does not serve the core reading workflow and increases risk and cost.

### No cache

Rejected because repeated visits and duplicate pages would create avoidable latency and provider cost.

### Global cross-user cache

Deferred because it requires a separate privacy, legal, isolation, and abuse analysis.

## Consequences

### Positive

- lower privacy and storage risk;
- faster repeated reading;
- reduced provider cost;
- explicit reproducibility through versioned profiles;
- easier product positioning as a reading aid rather than a hosting platform.

### Negative

- reliable cleanup and monitoring are mandatory;
- users cannot assume old cloud results remain forever;
- cache-key changes require invalidation/migration decisions;
- backup deletion limitations must be explained;
- local cache management is required.
