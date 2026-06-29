# 7. API Specification

## 7.1 Status

This document defines the MVP HTTP contract. OpenAPI generated from code must match it. Breaking changes require a versioning decision and migration plan.

Base path:

```text
/api/v1
```

## 7.2 Principles

- JSON for metadata and multipart for image submission;
- opaque IDs;
- RFC-style problem responses with stable `code`;
- idempotent page submission;
- normalized coordinates;
- progressive region revisions;
- owner-scoped resources;
- platform metadata for compatibility, never for authorization.

## 7.3 Authentication

Development may use an installation token. Hosted production uses short-lived bearer tokens. The extension never stores provider secrets.

```http
Authorization: Bearer <token>
```

## 7.4 Common headers

Request:

```http
X-Request-Id: <uuid>
X-Client-Version: 0.1.0
X-Client-Platform: desktop|android
X-Browser-Family: chromium|edge|firefox
Idempotency-Key: <opaque-key>   # required for page submission
```

Response:

```http
X-Request-Id: <effective-id>
API-Version: 1
```

## 7.5 Error format

```json
{
  "type": "https://errors.example.invalid/image-too-large",
  "title": "Image is too large",
  "status": 413,
  "detail": "The decoded pixel count exceeds the configured limit.",
  "code": "IMAGE_TOO_LARGE",
  "request_id": "req_01J...",
  "retryable": false
}
```

## 7.6 Capability endpoint

### `GET /capabilities`

```json
{
  "api_version": "1",
  "source_languages": ["auto", "zh", "ja", "ko"],
  "target_languages": ["en", "vi"],
  "processing_profiles": [
    {
      "id": "default-cjk-v1",
      "supports_vertical_text": true
    }
  ],
  "supported_clients": [
    {"platform": "desktop", "browser_family": "chromium"},
    {"platform": "desktop", "browser_family": "edge"},
    {"platform": "android", "browser_family": "firefox"}
  ],
  "limits": {
    "max_upload_bytes": 12582912,
    "max_pixels": 30000000,
    "max_pages_in_flight": 2
  },
  "delivery": {
    "polling": true,
    "streaming": false
  }
}
```

## 7.7 Client metadata

Every session includes:

```json
{
  "platform": "android",
  "browser_family": "firefox",
  "browser_version": "<validated-version>",
  "os_family": "android",
  "os_version": "<major-version-or-null>",
  "extension_version": "0.1.0",
  "device_class": "phone",
  "locale": "vi-VN",
  "capabilities": {
    "direct_image_fetch": true,
    "visible_capture": true,
    "side_panel": false,
    "touch": true
  }
}
```

Metadata is validated, bounded, and content-free. It supports compatibility analysis, not device fingerprinting.

## 7.8 Translation sessions

### `POST /translation-sessions`

```json
{
  "source_language": "auto",
  "target_language": "vi",
  "processing_profile_id": "default-cjk-v1",
  "retention_mode": "ephemeral",
  "client": {
    "platform": "android",
    "browser_family": "firefox",
    "extension_version": "0.1.0",
    "device_class": "phone",
    "capabilities": {
      "side_panel": false,
      "touch": true
    }
  }
}
```

Response `201`:

```json
{
  "id": "ses_01J...",
  "status": "ACTIVE",
  "source_language": "auto",
  "target_language": "vi",
  "processing_profile_id": "default-cjk-v1",
  "created_at": "2026-06-28T15:00:00Z",
  "expires_at": "2026-06-28T17:00:00Z"
}
```

Other operations:

```text
GET    /translation-sessions/{session_id}
PATCH  /translation-sessions/{session_id}
DELETE /translation-sessions/{session_id}
```

## 7.9 Submit a page

### `POST /translation-sessions/{session_id}/pages`

`multipart/form-data`:

- `image`: binary image;
- `metadata`: JSON string.

Metadata:

```json
{
  "client_page_id": "local_01J...",
  "source_kind": "DIRECT_IMAGE",
  "image_fingerprint": "sha256:...",
  "display": {
    "css_width": 1080,
    "css_height": 1920,
    "device_pixel_ratio": 2.75,
    "orientation": "portrait",
    "visual_viewport_width": 393,
    "visual_viewport_height": 780
  },
  "processing_options": {
    "priority": "VISIBLE",
    "max_image_width": 1800,
    "prefer_compressed_upload": true
  }
}
```

`source_kind` values:

```text
DIRECT_IMAGE
VISIBLE_CAPTURE
MANUAL_UPLOAD
```

Response `202`:

```json
{
  "id": "pag_01J...",
  "session_id": "ses_01J...",
  "job_id": "job_01J...",
  "status": "QUEUED",
  "region_revision": 0,
  "poll_after_ms": 500,
  "created_at": "2026-06-28T15:00:01Z"
}
```

Repeated idempotency keys return the existing page if the request is compatible. A conflicting payload returns `409 IDEMPOTENCY_CONFLICT`.

## 7.10 Page resource

### `GET /translation-sessions/{session_id}/pages/{page_id}`

```json
{
  "id": "pag_01J...",
  "status": "PARTIAL",
  "source_language": "ja",
  "target_language": "vi",
  "progress": {
    "detected_regions": 8,
    "ocr_ready": 8,
    "translated": 4,
    "failed": 0
  },
  "region_revision": 6,
  "retryable": false,
  "updated_at": "2026-06-28T15:00:05Z"
}
```

Actions:

```text
POST /translation-sessions/{session_id}/pages/{page_id}/cancel
POST /translation-sessions/{session_id}/pages/{page_id}/retry
```

## 7.11 Incremental regions

### `GET /translation-sessions/{session_id}/pages/{page_id}/regions?after_revision=5`

```json
{
  "page_id": "pag_01J...",
  "current_revision": 8,
  "page_status": "PARTIAL",
  "regions": [
    {
      "id": "reg_01J...",
      "revision": 7,
      "status": "READY",
      "box": {
        "x": 0.16,
        "y": 0.12,
        "width": 0.24,
        "height": 0.18
      },
      "source_language": "ja",
      "source_text": "まだ終わっていない",
      "translated_text": "Vẫn chưa kết thúc đâu.",
      "ocr_confidence": 0.91,
      "reading_order": 3,
      "provider_profile": "default-cjk-v1"
    }
  ],
  "poll_after_ms": 700
}
```

Coordinates are relative to the processed image, from 0 to 1. The client maps them to its current displayed image geometry.

## 7.12 Correct a region

### `PATCH /translation-sessions/{session_id}/pages/{page_id}/regions/{region_id}`

```json
{
  "expected_revision": 7,
  "source_text": "corrected source",
  "translated_text": "corrected translation",
  "reason": "OCR_ERROR"
}
```

Returns the new revision. Conflicts return `409 REVISION_CONFLICT`.

## 7.13 Retry a region

```text
POST /translation-sessions/{session_id}/pages/{page_id}/regions/{region_id}/retry
```

```json
{
  "stage": "OCR",
  "expected_revision": 7
}
```

## 7.14 Health

```text
GET /health/live
GET /health/ready
GET /health/providers
```

Provider health is protected from unauthenticated detail leakage.

## 7.15 Status enums

Session:

```text
ACTIVE PAUSED EXPIRED DELETING DELETED
```

Page:

```text
NEW UPLOADING QUEUED PROCESSING PARTIAL READY FAILED CANCELLED DELETING DELETED
```

Job:

```text
QUEUED CLAIMED RUNNING RETRY_WAIT SUCCEEDED PARTIAL FAILED CANCELLED
```

Region:

```text
DETECTED OCR_READY TRANSLATING READY NEEDS_REVIEW FAILED
```

## 7.16 Error codes

```text
INVALID_REQUEST
UNSUPPORTED_CLIENT
CLIENT_VERSION_TOO_OLD
UNSUPPORTED_MEDIA_TYPE
IMAGE_TOO_LARGE
IMAGE_DECODE_FAILED
UNSUPPORTED_SOURCE
PERMISSION_REQUIRED
QUOTA_EXCEEDED
RATE_LIMITED
IDEMPOTENCY_CONFLICT
REVISION_CONFLICT
PAGE_NOT_FOUND
PROVIDER_UNAVAILABLE
PROCESSING_TIMEOUT
INTERNAL_ERROR
```

## 7.17 Polling

Clients respect `poll_after_ms`, use capped exponential backoff on network failures, and stop polling terminal resources. Android pauses aggressive polling while the app/browser is backgrounded and resumes using server revision cursors.

## 7.18 Streaming evolution

WebSocket or HTTP streaming may be added later. It must preserve the same region revision model and support reconnect/resume. Polling remains a fallback.

## 7.19 Rate limits

Limits may apply by owner/installation, IP risk signal, pages per minute, bytes, pixels, concurrent jobs, and provider units. `429` responses include safe retry guidance.

## 7.20 Compatibility

- additive fields may appear;
- clients ignore unknown fields;
- enum additions require tolerant parsing or capability negotiation;
- minimum client versions are advertised;
- desktop and Android clients share API contracts;
- platform behavior is selected through client capabilities, not separate APIs.
