# ADR-0001: Browser Extension as the Primary Product Client

- Status: Accepted
- Date: 2026-06-28

## Context

The original project concept used a web application where users uploaded comic pages, waited for OCR/translation/rendering, and saved a translated image. The actual user problem is different: the reader wants to understand a newly released chapter immediately while reading it on a website.

An upload-first workflow forces repeated download, upload, and context switching. It does not satisfy the main value proposition.

## Decision

The primary product client will be a browser extension with Chromium desktop and Firefox Android builds. Chromium desktop is the first debugging target; Firefox Android is a required MVP platform.

The extension will:

- activate only after user action;
- detect visible image-based comic pages;
- prioritize the current viewport;
- acquire image bytes or use a selected visible capture;
- submit pages to the backend;
- poll for progressive region results;
- display non-destructive overlays and a side panel;
- cache compatible results locally.

A manual upload/test page remains as a fallback and development tool.

## Alternatives considered

### Upload-first web application

Rejected as the primary experience because it interrupts reading and requires repeated manual actions. Retained as a test/fallback surface.

### Native desktop screen translator

Deferred because it requires broader operating-system capture, packaging, permissions, and cross-platform work before validating the core reading workflow.

### Native mobile application first

Deferred because a native reader adds navigation, cookies, authentication, embedded-browser security, and store-release responsibilities. Android support is instead delivered first through Firefox for Android, as defined in ADR-0004.

## Consequences

### Positive

- directly solves the user's actual problem;
- enables viewport prioritization and progressive reading;
- overlays remain reversible;
- creates meaningful browser-extension learning;
- allows local cache and reader-specific adapters.

### Negative

- browser permissions and service-worker lifecycle add complexity;
- websites vary widely in image delivery and layout;
- some readers require capture fallback or remain unsupported;
- extension and backend compatibility must be managed;
- store review/release becomes part of operations.

## Guardrails

- least-privilege permissions;
- no automatic whole-chapter scraping;
- no access-control, DRM, paywall, or anti-bot bypass;
- no remote executable code;
- host page must continue working if extension fails;
- content and tokens must not leak through logs.
