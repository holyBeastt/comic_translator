# Contributing Guide

## Working model

Use trunk-based development with short-lived branches and protected `main`.

Suggested branch names:

```text
feat/viewport-image-detection
fix/overlay-resize-drift
chore/update-ocr-fixtures
docs/clarify-retention-policy
```

Do not keep long-lived environment branches. Deployments are created from immutable commits or tags.

## Commit messages

Use Conventional Commits:

```text
feat(extension): detect images entering viewport
fix(worker): prevent duplicate OCR provider calls
test(api): add idempotency conflict coverage
docs(adr): choose temporary object retention
```

Each commit should represent one understandable change and leave the repository in a valid state whenever practical.

## Pull requests

A pull request should include:

- problem and intended behavior;
- implementation summary;
- screenshots or recordings for UI changes;
- tests and validation evidence;
- migration and rollback notes;
- security, privacy, performance, and cost impact;
- documentation or ADR updates;
- known limitations.

Keep pull requests small enough to review. Separate mechanical refactors from behavioral changes.

## Required checks

### TypeScript and extension

- formatting;
- ESLint;
- TypeScript strict check;
- unit and component tests;
- extension build for supported targets;
- manifest and permission review;
- Playwright smoke tests on controlled test pages.

### Python and backend

- Ruff formatting and linting;
- mypy or equivalent strict type checks on application modules;
- pytest unit and integration tests;
- Alembic migration consistency;
- OpenAPI schema generation and compatibility check;
- container build and vulnerability scan.

### Repository

- secret scan;
- dependency review;
- software bill of materials generation for releases;
- license policy check for new dependencies;
- documentation link validation.

## Test data policy

Use only:

- generated images and text;
- public-domain material;
- explicitly licensed test pages;
- small private fixtures that are excluded from Git and CI artifacts.

Never commit complete copyrighted chapters, authentication cookies, provider payloads containing private content, or real user images.

## Architecture changes

Create or update an ADR when changing:

- primary product client;
- module or service boundaries;
- persistence technology;
- queue technology;
- authentication model;
- extension permission model;
- data retention policy;
- AI provider strategy;
- public API compatibility rules.

## Database changes

- Use forward-only Alembic migrations in shared environments.
- Test migration from the previous released schema.
- Use expand-and-contract for changes that cannot be deployed atomically.
- Never edit an already released migration.
- Include data backfill and rollback considerations.

## API changes

- Additive changes are preferred.
- Do not rename or remove fields in `/api/v1` without a versioning plan.
- Error `code` values are public contracts.
- Regenerate the TypeScript client after contract changes.
- Add contract tests for extension and API compatibility.

## Security review triggers

Request focused review when a change touches:

- extension permissions or content script injection;
- image acquisition or browser capture;
- authentication or token storage;
- server-side networking;
- file parsing and image decoding;
- AI prompts or provider data sharing;
- retention or deletion;
- secrets and deployment identity.

## Release process

1. Merge to protected `main` after required checks.
2. Build immutable API, worker, and extension artifacts.
3. Deploy backend to staging automatically.
4. Run smoke, migration, and synthetic processing checks.
5. Promote the same container digests to production after approval.
6. Publish extension artifacts through a controlled release workflow.
7. Create a changelog entry and Git tag.
8. Monitor release health and retain rollback artifacts.


## Platform-impact checklist

For extension changes, state explicitly:

- shared core impact;
- Chromium desktop impact;
- Firefox Android impact;
- permission/manifest changes;
- background lifecycle assumptions;
- touch/viewport/orientation impact;
- test evidence for each affected platform.

Do not merge a browser-specific shortcut into shared code when a platform adapter is appropriate.
