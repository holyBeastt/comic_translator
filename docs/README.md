# Documentation

This is the main documentation navigation page for the Comic Translator.

## Purpose

The documentation clarifies the product scope, requirements, architectural rules, and progress of the Comic Translator project.

## Folder Structure

```text
docs/
├── product/      - Product vision, scope, and requirements
├── architecture/ - Target system design, tech stack, data model
├── contracts/    - Public API specifications
├── quality/      - Validation routines and performance
├── operations/   - Security, privacy, observability, metrics
├── planning/     - Roadmap, project status, daily plans
├── governance/   - Documentation policies, impact reports, decisions
├── reference/    - Glossary and technical references
└── adr/          - Architecture Decision Records
```

## Recommended Reading Order (for AI Agents & Humans)

1. `../AGENTS.md`
2. `../PROJECT_CONTEXT.md`
3. `planning/project-status.md`
4. Relevant requirement document (in `product/`)
5. Relevant architecture document (in `architecture/`)
6. Relevant ADR (in `adr/`)
7. Existing implementation and tests when they exist

## Source-of-truth Hierarchy

- Product scope → `../PROJECT_CONTEXT.md`
- Current implementation progress → `planning/project-status.md`
- Requirements → `product/requirements.md`
- Public API contract → Generated OpenAPI after backend implementation exists
- Database schema → Migrations and ORM models after implementation exists
- Architecture decisions → `adr/`
- Planned daily work → `planning/30-day-execution-plan.md`
- Completed work evidence → Code, tests, builds, commits, and daily log
- Documentation policy → `governance/documentation-policy.md`

## Status-label Definitions

Because the repository currently contains no implementation code, documents describing the target system must prominently use:
**Status: Proposed**

Once implementation exists, status can be one of:
- `Status: Proposed`
- `Status: In progress`
- `Status: Partially implemented`
- `Status: Implemented`
- `Status: Deprecated`

## Documentation Update Rules
Update documentation in the same change when code affects product scope, public APIs, database schema, permissions, architecture, security behavior, UX, or operational procedures.

A full map of the documents is available at: [DOCUMENT_INVENTORY.md](../DOCUMENT_INVENTORY.md).
