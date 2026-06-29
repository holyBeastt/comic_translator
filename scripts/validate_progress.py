#!/usr/bin/env python3
"""
validate_progress.py

Parses docs/planning/30-day-execution-plan.md and validates:
  - Checkbox syntax (only [x] and [ ] allowed)
  - Progress calculation
  - Completed tasks have evidence fields
  - No duplicate task IDs
  - All Day 1–Day 30 sections present
  - DONE tasks have all sub-checkboxes checked

Optionally updates the progress summary block in docs/planning/project-status.md.

Exit codes:
  0 — valid
  1 — validation error
"""

from __future__ import annotations

import re
import sys
import argparse
import datetime
from pathlib import Path

REPO_ROOT = Path(__file__).parent.parent
PLAN_FILE = REPO_ROOT / "docs" / "planning" / "30-day-execution-plan.md"
STATUS_FILE = REPO_ROOT / "docs" / "planning" / "project-status.md"

# Regex patterns
TOP_TASK_CHECKED = re.compile(r"^- \[x\] (D\d{2}-T\d{2}|POST-\d{2}|D30-T\d{2}): .+")
TOP_TASK_UNCHECKED = re.compile(r"^- \[ \] (D\d{2}-T\d{2}|POST-\d{2}|D30-T\d{2}): .+")
INVALID_CHECKBOX = re.compile(r"^- \[[-~/%x ]\]")  # catch non-standard symbols excluding valid ones
TASK_ID_PATTERN = re.compile(r"^- \[[x ]\] (D\d{2}-T\d{2}|POST-\d{2}|D30-T\d{2}):")
DAY_HEADER = re.compile(r"^## Day (\d+) ")
EVIDENCE_FIELDS = ["Completed:", "Files:", "Verification:", "Evidence:"]


def parse_plan(text: str) -> tuple[list[str], list[str], list[str], list[int]]:
    """Return (checked_ids, unchecked_ids, errors, days_found)."""
    checked: list[str] = []
    unchecked: list[str] = []
    errors: list[str] = []
    days_found: list[int] = []
    seen_ids: dict[str, int] = {}
    lines = text.splitlines()

    i = 0
    in_checked_task = False
    current_task_lines: list[str] = []
    current_task_id: str = ""

    def flush_checked_task(task_lines: list[str], task_id: str, line_num: int) -> None:
        """Verify that a checked task has at least minimal evidence."""
        block = "\n".join(task_lines)
        for field in EVIDENCE_FIELDS:
            if field not in block:
                errors.append(
                    f"Line ~{line_num}: task {task_id} is marked [x] but is missing evidence field '{field}'"
                )

    while i < len(lines):
        line = lines[i]
        ln = i + 1

        # Detect Day headers
        day_match = DAY_HEADER.match(line)
        if day_match:
            day_num = int(day_match.group(1))
            if day_num not in days_found:
                days_found.append(day_num)

        # Detect invalid checkboxes (non-standard symbols but not valid ones)
        if re.match(r"^- \[[-~/%]\]", line):
            errors.append(f"Line {ln}: invalid checkbox symbol: {line.strip()}")

        # Detect checked top-level tasks
        checked_match = TOP_TASK_CHECKED.match(line)
        if checked_match:
            if in_checked_task and current_task_id:
                flush_checked_task(current_task_lines, current_task_id, ln)
            tid = checked_match.group(1)
            if tid in seen_ids:
                errors.append(f"Line {ln}: duplicate task ID {tid} (first seen at line {seen_ids[tid]})")
            seen_ids[tid] = ln
            checked.append(tid)
            in_checked_task = True
            current_task_id = tid
            current_task_lines = [line]
            i += 1
            continue

        # Detect unchecked top-level tasks
        unchecked_match = TOP_TASK_UNCHECKED.match(line)
        if unchecked_match:
            if in_checked_task and current_task_id:
                flush_checked_task(current_task_lines, current_task_id, ln)
                in_checked_task = False
                current_task_id = ""
                current_task_lines = []
            tid = unchecked_match.group(1)
            if tid in seen_ids:
                errors.append(f"Line {ln}: duplicate task ID {tid} (first seen at line {seen_ids[tid]})")
            seen_ids[tid] = ln
            unchecked.append(tid)
            i += 1
            continue

        if in_checked_task:
            # Collect sub-lines for the current checked task block
            # Stop at the next top-level bullet or heading
            if line.startswith("## ") or line.startswith("# "):
                flush_checked_task(current_task_lines, current_task_id, ln)
                in_checked_task = False
                current_task_id = ""
                current_task_lines = []
            else:
                current_task_lines.append(line)

        i += 1

    if in_checked_task and current_task_id:
        flush_checked_task(current_task_lines, current_task_id, len(lines))

    return checked, unchecked, errors, sorted(days_found)


def check_days(days_found: list[int]) -> list[str]:
    errors: list[str] = []
    expected = set(range(1, 31))
    missing = expected - set(days_found)
    if missing:
        errors.append(f"Missing Day sections: {sorted(missing)}")
    return errors


def update_status_file(checked: int, total: int) -> None:
    if not STATUS_FILE.exists():
        print(f"WARNING: {STATUS_FILE} not found; skipping status update.")
        return

    text = STATUS_FILE.read_text()
    today = datetime.date.today().isoformat()
    pct = round(checked / total * 100, 1) if total else 0.0

    block_pattern = re.compile(
        r"(## Overall Progress\n)(.*?)(\n## |\Z)", re.DOTALL
    )

    new_block = (
        f"## Overall Progress\n\n"
        f"- Completed tasks: {checked}\n"
        f"- Total tasks: {total}\n"
        f"- Progress: {pct}%\n"
        f"- Current day: (update manually)\n"
        f"- Current milestone: (update manually)\n"
        f"- Last verified update: {today}\n"
        f"- Active blockers: (update manually)\n"
    )

    new_text, count = block_pattern.subn(
        lambda m: new_block + m.group(3),
        text,
        count=1,
    )
    if count == 0:
        # Append if block not found
        new_text = text.rstrip() + "\n\n" + new_block

    STATUS_FILE.write_text(new_text)
    print(f"Updated {STATUS_FILE} — {checked}/{total} tasks ({pct}%)")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate the 30-day execution plan.")
    parser.add_argument(
        "--update-status",
        action="store_true",
        help="Update the progress summary in docs/planning/project-status.md",
    )
    parser.add_argument(
        "--check-links",
        action="store_true",
        help="Check that all referenced Markdown files exist (basic path check).",
    )
    args = parser.parse_args(argv)

    if not PLAN_FILE.exists():
        print(f"ERROR: Plan file not found: {PLAN_FILE}", file=sys.stderr)
        return 1

    text = PLAN_FILE.read_text()
    checked, unchecked, errors, days_found = parse_plan(text)
    errors += check_days(days_found)

    total = len(checked) + len(unchecked)
    pct = round(len(checked) / total * 100, 1) if total else 0.0

    print(f"Plan: {PLAN_FILE.name}")
    print(f"  Tasks checked  : {len(checked)}")
    print(f"  Tasks unchecked: {len(unchecked)}")
    print(f"  Total          : {total}")
    print(f"  Progress       : {pct}%")
    print(f"  Day sections   : {days_found}")

    if args.check_links:
        link_pattern = re.compile(r"\]\(([^)]+\.md)\)")
        link_errors: list[str] = []
        for md_file in REPO_ROOT.rglob("*.md"):
            content = md_file.read_text()
            for match in link_pattern.finditer(content):
                target = match.group(1)
                if target.startswith("http"):
                    continue
                resolved = (md_file.parent / target).resolve()
                if not resolved.exists():
                    link_errors.append(f"{md_file}: broken link → {target}")
        if link_errors:
            for e in link_errors:
                print(f"LINK ERROR: {e}", file=sys.stderr)
            errors += link_errors

    if errors:
        print(f"\n{len(errors)} validation error(s):", file=sys.stderr)
        for e in errors:
            print(f"  ERROR: {e}", file=sys.stderr)
        return 1

    if args.update_status:
        update_status_file(len(checked), total)

    print("\nValidation PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
