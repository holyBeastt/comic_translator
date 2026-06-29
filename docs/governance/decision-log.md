# Decision Log

Use this file to record minor architectural or workflow decisions that do not warrant a full ADR.
Full ADRs are in `docs/adr/`.

## Entry format

```
### YYYY-MM-DD — Topic

**Decision:** One sentence.
**Motivation:** Why this was chosen.
**Consequences:** What changes or what is affected.
**Revisit when:** Condition under which to reconsider.
```

---

### 2026-06-29 — Documentation structure

**Decision:** Reorganize `docs/` into categorical subfolders (`product/`, `architecture/`, `contracts/`, `quality/`, `operations/`, `planning/`, `governance/`, `reference/`, `adr/`).
**Motivation:** Flat `docs/` directory with numeric prefixes was hard to navigate for both humans and AI agents. Categorical structure allows targeted reading via `DOCUMENT_INVENTORY.md`.
**Consequences:** All internal Markdown links updated. `DOCUMENT_INVENTORY.md` maintained at repository root.
**Revisit when:** Folder count exceeds maintainability or a distinct documentation site is needed.

---

### 2026-06-29 — 30-day execution plan checkbox discipline

**Decision:** Only `[x]` and `[ ]` checkboxes allowed in the 30-day plan. In-progress and blocked states expressed in text (`Status: IN_PROGRESS`, `Status: BLOCKED`).
**Motivation:** Tools that parse Markdown checkboxes expect only standard symbols. Non-standard symbols cause silent parsing failures and inaccurate progress counts.
**Consequences:** `scripts/validate_progress.py` enforces this and fails CI when non-standard checkboxes are found.
**Revisit when:** A Markdown parser with richer checkbox semantics is adopted.
