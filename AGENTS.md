# AGENTS.md

This file provides the minimum safe context for AI coding assistants.

## Mission

Build a browser-extension-first, near-real-time comic reading assistant. It translates visible Chinese, Japanese, or Korean comic text into English or Vietnamese and renders non-destructive overlays.

## Supported platforms

- Chromium-based desktop browsers.
- Firefox for Android.
- Firefox desktop for compatibility development.

Do not add iPhone, iPad, iOS, iPadOS, Safari, Chrome Android extension support, or a native Android application unless an accepted ADR changes the scope.

## Product priorities

1. Smooth reading and fast first result.
2. Correct overlays during scroll, resize, zoom, and Android orientation changes.
3. Safe manual fallback when direct image access fails.
4. Privacy and short-lived source images.
5. Replaceable OCR and translation providers.
6. Maintainable shared code with small platform adapters.
7. Advanced visual reconstruction only after the overlay workflow is reliable.

## Architecture boundaries

- `apps/extension/src/core`: platform-independent discovery, scheduling, state, cache keys, and geometry.
- `apps/extension/src/platforms/chromium-desktop`: Chromium permissions, capture, background integration, and desktop UI.
- `apps/extension/src/platforms/firefox-android`: Firefox Android manifest, event-page integration, touch UX, viewport handling, and capability checks.
- `apps/api`: contracts, identity, authorization, orchestration, persistence, and retention.
- `apps/worker`: CPU/GPU processing and AI provider adapters.
- `packages/contracts`: generated/shared wire contracts only.
- `tests/fixtures`: synthetic, licensed, or public-domain assets only.

## Mandatory rules

- TypeScript strict mode.
- Python public functions have explicit types.
- Domain code depends on interfaces, not vendors.
- Browser APIs are wrapped behind typed adapters.
- Do not assume a Chromium service worker exists on Firefox Android.
- Persist required extension state; background contexts may be unloaded.
- Every API error has a stable machine-readable code.
- Every state transition is explicit and tested.
- Database changes use migrations.
- Background tasks are idempotent or protected by a durable key.
- Bounding boxes are normalized at API boundaries.
- Temporary image objects have expiry metadata.
- AI output remains reviewable and correctable.
- No arbitrary server-side URL fetching.
- No remote executable code in extension packages.

## Forbidden behavior

Do not implement:

- paywall, DRM, authentication, anti-bot, or access-control bypasses;
- automatic crawling of complete sites or chapters;
- logging raw images, OCR text, translations, cookies, auth tokens, or provider secrets;
- permanent storage of every processed image;
- unbounded prefetching or capture loops;
- Kubernetes or microservices without an accepted ADR;
- separate duplicated business logic for desktop and Android.

## Processing order

```text
Acquire bytes
→ validate and normalize
→ fingerprint
→ check local/server cache
→ detect text regions
→ OCR
→ determine reading order
→ translate with page context
→ persist revisions
→ return progressive results
→ expire temporary artifacts
```

## Definition of done

A task checkbox `[x]` requires ALL of the following:

1. Required code exists.
2. Acceptance criteria satisfied.
3. Formatting passes.
4. Linting passes.
5. Type checking passes.
6. Relevant automated tests pass.
7. Application builds.
8. Manual verification recorded (where required).
9. Documentation updated (where required).
10. Evidence recorded under the task in `docs/planning/30-day-execution-plan.md`.

A `[ ]` must not become `[x]` if any condition is missing. Do not check a task to meet a deadline.

## Documentation and Agent Workflow Rules

Every AI agent must follow these rules:

1. Read `PROJECT_CONTEXT.md`.
2. Read `DOCUMENT_INVENTORY.md`.
3. Read `docs/README.md`.
4. Read `docs/planning/project-status.md`.
5. Locate the relevant document through the inventory.
6. Avoid scanning or editing every document unnecessarily.
7. Update the inventory when a maintained document is added, removed, renamed, or moved.
8. Update documentation links in the same change.
9. Never mark proposed behavior as implemented without code and verification.
10. Never create a duplicate document when an authoritative document already exists.

## Agent task-selection rules

Before starting work, an agent must:

1. Read `docs/planning/project-status.md` and identify the current day and milestone.
2. Read the current day's section in `docs/planning/30-day-execution-plan.md`.
3. Select only one task or a tightly related task group from the current day.
4. Confirm that all listed dependencies are already `[x]` checked before starting.
5. If a dependency is not done, work on that dependency first or record a blocker.

During implementation, an agent must:

6. Avoid unrelated refactoring or out-of-scope changes.
7. Run all required verification commands before marking any task done.
8. Never fabricate test results or command output.
9. Never mark a mock or fake implementation as a final real implementation.
10. Update documentation when contracts, schemas, or behaviors change.
11. Record blockers explicitly (`Status: BLOCKED`) rather than silently skipping them.

After completing work, an agent must:

12. Add evidence under each completed task in `docs/planning/30-day-execution-plan.md`.
13. Update `docs/planning/project-status.md` by running `python scripts/validate_progress.py --update-status`.
14. Append an entry to `docs/planning/daily-log.md`.
15. Update affected technical documentation.
16. Run `python scripts/validate_progress.py` and confirm it exits 0.
17. Produce a completion report listing: tasks completed, evidence, verification commands run, documentation updated, and any remaining blockers.
18. Stop and report if validation fails. Do not proceed past a failed check.

## Development Session Workflow

For every implementation session, the agent must follow:

`docs/governance/agent-development-workflow.md`

Before changing code, read these files in order:

1. `AGENTS.md`
2. `PROJECT_CONTEXT.md`
3. `DOCUMENT_INVENTORY.md`
4. `docs/planning/project-status.md`
5. `docs/planning/30-day-execution-plan.md`
6. The latest entries in `docs/planning/daily-log.md`
7. Relevant requirements, architecture documents, and ADRs
8. Relevant source code and tests

The agent must select the first eligible unchecked task whose dependencies are complete.

An unchecked task means incomplete.

The agent must not mark a task complete without implementation evidence, required validation, and synchronized documentation.

The detailed rules in `docs/governance/agent-development-workflow.md` are mandatory and must not be bypassed.
