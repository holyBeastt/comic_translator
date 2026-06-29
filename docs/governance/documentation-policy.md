# Documentation Policy

## Status: DONE

This policy governs how documentation is maintained in this repository. All contributors and AI agents must follow these rules.

## Checkbox rules

Use only standard Markdown checkboxes:

- `[ ]` means NOT DONE
- `[x]` means DONE

Do not use:
- `[-]`, `[~]`, or any other symbol
- Percentage symbols inside checkboxes
- A checked box for in-progress or partial work

An unchecked checkbox always means the task is incomplete.

## In-progress and blocked status

Represent non-done status using text beneath the task:

| Label | Meaning |
|---|---|
| `Status: NOT_STARTED` | No work has begun |
| `Status: IN_PROGRESS` | Work is underway but not done |
| `Status: BLOCKED` | Cannot proceed; blocker documented |
| `Status: DONE` | All definition-of-done criteria met |

Only `Status: DONE` may have every checkbox checked.

## Definition of done

A `[ ]` may only become `[x]` when ALL of the following are true:

1. The required code exists in the repository.
2. Acceptance criteria are satisfied.
3. Formatting passes.
4. Linting passes.
5. Type checking passes.
6. Relevant automated tests pass.
7. The application builds successfully.
8. Required manual verification is recorded.
9. Relevant documentation is updated.
10. Evidence is recorded under the task in the tracker.

If any condition is missing, the checkbox remains `[ ]`.

## Evidence format for completed tasks

```markdown
- [x] TASK-ID: Task description
  - Completed: YYYY-MM-DD
  - Files:
    - `path/to/file`
  - Verification:
    - `command`: PASS
  - Tests:
    - Test name or file
  - Documentation:
    - `path/to/doc`
  - Evidence:
    - Factual explanation
  - Commit/PR:
    - Hash, branch, or PR reference
```

## Incomplete task format

```markdown
- [ ] TASK-ID: Task description
  - Status: NOT_STARTED
  - Acceptance criteria:
    - ...
  - Required verification:
    - ...
```

## Blocked task format

```markdown
- [ ] TASK-ID: Task description
  - Status: BLOCKED
  - Blocker:
    - ...
  - Required resolution:
    - ...
```

## Progress calculation

```text
Progress % = count([x]) / (count([x]) + count([ ])) × 100
```

Only top-level task checkboxes count. Headings, notes, acceptance-criteria sub-bullets, and optional items do not count.

## Synchronization rules

Update documentation in the same change when code affects:

- Product scope or supported platforms
- Public API request/response schemas
- Database schema
- Environment variables
- Extension permissions
- Architecture decisions
- Security or privacy behavior
- Deployment or development commands
- User-visible behavior
- Operational procedures

Documentation typically does not need updating for:

- Private variable renaming
- Code formatting
- Internal refactoring with no behavior change
- Additional tests that do not change behavior

## Status labels for design documents

Use these labels in architecture and requirements documents to distinguish design from implementation:

- `Status: Proposed` — documented but no code exists
- `Status: In progress` — code partially written
- `Status: Partially implemented` — some paths complete
- `Status: Implemented` — all paths complete and tested
- `Status: Deprecated` — replaced; kept for history
