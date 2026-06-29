# 12. Glossary

## Product terms

**Comic Translator**  
The complete project: extension, backend, workers, providers, and operational platform.

**Near-real-time**  
Processing begins in response to visible pages or user action and returns progressive results within seconds. It is not continuous video/screen streaming.

**Reading session / Translation session**  
A temporary server-side context containing effective languages, processing profile, retention settings, and processed pages for one activation/reading period.

**Page**  
One comic image or manually captured crop submitted for processing.

**Text region**  
A detected area containing dialogue, narration, label text, or other recognized text.

**Overlay**  
Extension-rendered translated text positioned over or near the original comic without changing the source image.

**Side panel**  
Extension UI that lists source and translated regions outside the comic image, useful when an overlay is crowded.

**Manual capture**  
User-selected visible screen region used when direct image acquisition or automatic page detection fails.

## Browser-extension terms


**Firefox for Android**  
The supported Android browser target for the project. It can install compatible WebExtensions but has UI and API differences from desktop browsers.

**Event page / non-persistent background page**  
An extension background document that is loaded for events and may be unloaded when idle. The Firefox Android design must persist important state instead of relying on memory.

**Platform adapter**  
A typed implementation that isolates Chromium desktop or Firefox Android permissions, background lifecycle, capture, UI, and viewport behavior from the shared extension core.

**Visual viewport**  
The currently visible area after mobile browser toolbars, zoom, and on-screen keyboard effects. It may differ from the layout viewport.


**Manifest V3**  
The current Chrome extension architecture using a manifest, extension service worker, permissions, and packaged executable code.

**Content script**  
Extension code injected into a webpage to inspect DOM elements and render overlays. It normally runs in an isolated JavaScript world.

**Extension service worker**  
The event-driven background component that handles extension events, permissions, privileged browser APIs, and communication. It may be suspended when idle.

**`activeTab`**  
Temporary access to the user-invoked current tab, used to reduce persistent broad site permissions.

**Host permission**  
Permission allowing an extension to interact with a specified website origin. The project prefers optional, narrowly scoped permission.

**Shadow DOM**  
A browser mechanism used to isolate extension overlay styles and elements from host-page CSS.

**IntersectionObserver**  
Browser API used to determine whether and how much a page image intersects the viewport.

**ResizeObserver**  
Browser API used to update overlay geometry when an image changes displayed size.

**MutationObserver**  
Browser API used to detect lazy-loaded, added, removed, or replaced page elements.

**IndexedDB**  
Browser database used for larger local cached translation results and metadata.

## Image and AI terms

**Text-region detection**  
Locating areas that may contain text. Detection is distinct from recognizing the characters.

**OCR (Optical Character Recognition)**  
Converting text pixels into machine-readable characters.

**CER (Character Error Rate)**  
A recognition metric based on character insertions, deletions, and substitutions relative to reference text.

**IoU (Intersection over Union)**  
A geometry metric comparing predicted and expected regions.

**Reading order**  
The sequence in which regions should be interpreted. It may vary by language, orientation, page composition, and comic format.

**Translation provider**  
A local model or external service implementing the project translation interface.

**Processing profile**  
A versioned combination of normalization, detection, OCR, reading-order, translation model, prompt, language, and glossary settings.

**Prompt version**  
Identifier for the controlled translation instruction and output schema used with an LLM-based provider.

**Prompt injection**  
Untrusted input attempts to alter model instructions. Comic dialogue is treated as data and cannot activate tools or reveal secrets.

**Human-in-the-loop**  
The user can inspect and correct OCR or translation instead of treating machine output as automatically correct.

**Translation memory**  
Future feature that reuses approved previous translations or terminology. It differs from a raw technical cache because it reflects linguistic intent.

## Geometry terms

**Normalized coordinates**  
Coordinates represented as values from 0 to 1 relative to image width and height, allowing overlays to survive display resizing.

**Bounding box**  
Axis-aligned rectangle represented by x, y, width, and height.

**Polygon**  
Ordered points describing a more precise region shape.

**Device pixel ratio**  
Ratio between CSS pixels and physical/device pixels, important when cropping a visible-tab capture.

## Backend terms

**Modular monolith**  
One deployable backend codebase with explicit domain module boundaries. It avoids premature distributed services while preserving future extraction paths.

**Worker**  
Independent process that performs expensive OCR, image, and translation tasks outside the API request lifecycle.

**Task broker**  
Infrastructure that delivers background work messages to workers. Redis is the initial broker.

**At-least-once delivery**  
A task may be delivered more than once, so processing must be idempotent or guarded by durable claims.

**Idempotency**  
Repeating the same request or task produces the same effective result without unintended duplicate side effects.

**State machine**  
Explicit allowed states and transitions for sessions, pages, jobs, attempts, and regions.

**Transactional outbox**  
Pattern that records an event/task in the same database transaction as business state, then publishes it reliably after commit.

**Problem Details**  
Standard JSON error shape with HTTP status, human-readable detail, stable machine code, and request ID.

**Optimistic concurrency**  
Update strategy using a version/ETag to detect if another update occurred after a client read the resource.

## Storage and cache terms

**Object storage**  
Blob-oriented storage used for temporary image bytes and explicit exports, rather than putting large binaries in PostgreSQL.

**Temporary artifact**  
Short-lived source image, crop, or intermediate object with an expiry and cleanup policy.

**Fingerprint**  
Cryptographic hash of a documented image representation used to identify unchanged input.

**Cache key**  
Hash or canonical identifier including the image fingerprint and all processing-profile versions that affect output.

**TTL (Time to Live)**  
Duration after which data is considered expired and eligible for deletion.

**Source of truth**  
The authoritative durable record. PostgreSQL is the source of truth for jobs and results; Redis events are not.

## DevOps and operations terms

**CI (Continuous Integration)**  
Automated checks for every change: format, lint, type, test, build, scan, and contract validation.

**CD (Continuous Delivery/Deployment)**  
Automated creation and staged promotion of release artifacts.

**Immutable artifact**  
A container or extension package that is not modified after build and is identified by digest/version.

**SBOM (Software Bill of Materials)**  
Machine-readable inventory of dependencies included in a release.

**SLO (Service Level Objective)**  
Target reliability or performance level measured through a service-level indicator.

**SLI (Service Level Indicator)**  
The measured signal, such as API availability or time to first region.

**Error budget**  
Allowed unreliability implied by an SLO, used to balance feature delivery and reliability work.

**Trace**  
Correlated timing of work across API, queue, worker, storage, and provider calls.

**Runbook**  
Step-by-step operational response for a known incident or failure mode.

**RPO (Recovery Point Objective)**  
Maximum acceptable data-loss period after recovery.

**RTO (Recovery Time Objective)**  
Target time to restore service after failure.

## Security and privacy terms

**Least privilege**  
Grant only the permissions required for the current operation.

**SSRF (Server-Side Request Forgery)**  
Attack that tricks a server into requesting internal or unintended network resources. The MVP avoids arbitrary URL ingestion.

**CSP (Content Security Policy)**  
Rules restricting script and network execution, especially important for extension security.

**Data minimization**  
Collect and retain only information necessary for the translation and operation.

**Owner scope**  
Authorization boundary ensuring a user/installation can access only its own sessions, pages, regions, jobs, and artifacts.

**Workload identity**  
Cloud-managed service identity used instead of stored long-lived credentials.

## Git and architecture terms

**ADR (Architecture Decision Record)**  
Short document recording a major decision, context, alternatives, consequences, and status.

**Trunk-based development**  
Short-lived branches merged frequently into protected `main`.

**Conventional Commits**  
Structured commit-message format such as `feat(extension): ...`.

**Expand-and-contract migration**  
Backward-compatible database change introduced in stages before removing old schema behavior.
