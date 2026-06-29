# Project Context for Humans and AI Assistants

## Mission
Build a browser-extension-first, near-real-time comic reading assistant that translates Chinese, Japanese, and Korean comic text into English or Vietnamese while the user reads.

## Supported clients
- Desktop Chrome/Chromium and Microsoft Edge.
- Firefox for Android.
- Firefox desktop (for compatibility development).

## Out of scope
- iPhone, iPad, iOS, iPadOS, and Safari.
- Chrome Android extension support.
- Native Android app during MVP.
- DRM/paywall/access-control bypass.
- Automatic full-site scraping.

## Architecture (proposed — not yet implemented)
```text
Shared WebExtension core
├── Chromium desktop platform adapter
└── Firefox Android platform adapter
        ↓
FastAPI modular monolith
        ↓
PostgreSQL + Redis + temporary object storage
        ↓
Idempotent OCR and translation workers
```

## Current phase
**Planning and documentation.** No implementation code exists.

## Current milestone
Days 1–3: Repository and local development foundation (not started).

## Current implementation status
**Not implemented.** Documentation structure is complete. The first development task is `D01-T01` in `docs/planning/30-day-execution-plan.md`.

## Current blockers
None.

## Next recommended task
`D01-T01` — Initialize the monorepo with `pnpm` workspaces.
See `docs/planning/30-day-execution-plan.md`, Day 1.

## Last verified update
2026-06-29

## Source-of-Truth Map
| Concern | Source |
|---|---|
| Product scope | `PROJECT_CONTEXT.md` |
| Current implementation progress | `docs/planning/project-status.md` |
| Requirements | `docs/product/requirements.md` |
| Public API contract | Generated OpenAPI (does not exist yet) |
| Database schema | Migrations and ORM models (do not exist yet) |
| Architecture decisions | `docs/adr/` |
| Planned daily work | `docs/planning/30-day-execution-plan.md` |
| Completed work evidence | Code, tests, builds, commits, and daily log |
| Documentation policy | `docs/governance/documentation-policy.md` |

## Quick Links
- [DOCUMENT_INVENTORY.md](DOCUMENT_INVENTORY.md)
- [docs/README.md](docs/README.md)
- [docs/planning/project-status.md](docs/planning/project-status.md)
- [docs/planning/30-day-execution-plan.md](docs/planning/30-day-execution-plan.md)
