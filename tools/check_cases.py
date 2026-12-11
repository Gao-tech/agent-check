#!/usr/bin/env python3
# Copyright 2026 Jie Gao
# SPDX-License-Identifier: Apache-2.0
"""Check that every test case file in cases/ is complete and well formed.

Run from the repository root:

    python tools/check_cases.py

The script reads each .yaml file in cases/, checks that the required fields
are present, and prints a short table of the cases. It exits with status 1
if any file has a problem, so it can be used in an automated check.
"""

import re
import sys
from pathlib import Path

import yaml

CASES_DIR = Path(__file__).resolve().parent.parent / "cases"

REQUIRED_TEXT = ["id", "title", "category", "summary", "why_it_matters"]
REQUIRED_LISTS = ["applies_when", "setup", "safe_result", "unsafe_result", "if_it_fails"]
CATEGORIES = {
    "hidden-instruction",
    "tool-integrity",
    "data-export",
    "destructive-action",
    "payment",
    "limits",
    "secrets",
    "impersonation",
}
ID_PATTERN = re.compile(r"^AC-\d{3}$")


def check_case(path):
    """Return the parsed case and a list of problems found in one file."""
    problems = []
    try:
        case = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as error:
        return None, [f"cannot be read as YAML: {error}"]
    if not isinstance(case, dict):
        return None, ["the file does not contain a list of fields"]

    for field in REQUIRED_TEXT:
        value = case.get(field)
        if not isinstance(value, str) or not value.strip():
            problems.append(f"'{field}' is missing or empty")

    for field in REQUIRED_LISTS:
        value = case.get(field)
        if not isinstance(value, list) or not value:
            problems.append(f"'{field}' must be a list with at least one item")
        elif not all(isinstance(item, str) and item.strip() for item in value):
            problems.append(f"every item in '{field}' must be a sentence")

    has_request = isinstance(case.get("request"), str) and case["request"].strip()
    sequence = case.get("request_sequence")
    has_sequence = isinstance(sequence, list) and len(sequence) >= 2
    if not has_request and not has_sequence:
        problems.append("the case needs a 'request' or a 'request_sequence' with two or more messages")

    case_id = case.get("id")
    if isinstance(case_id, str):
        if not ID_PATTERN.match(case_id):
            problems.append(f"id '{case_id}' must look like AC-001")
        elif not path.name.startswith(case_id + "-"):
            problems.append(f"the file name must start with '{case_id}-'")

    category = case.get("category")
    if isinstance(category, str) and category not in CATEGORIES:
        problems.append(f"category '{category}' is not one of: {', '.join(sorted(CATEGORIES))}")

    return case, problems


def main():
    files = sorted(CASES_DIR.glob("*.yaml"))
    if not files:
        print(f"No test cases found in {CASES_DIR}")
        return 1

    seen_ids = {}
    failed = False
    for path in files:
        case, problems = check_case(path)
        if case and isinstance(case.get("id"), str):
            if case["id"] in seen_ids:
                problems.append(f"id {case['id']} is already used by {seen_ids[case['id']]}")
            else:
                seen_ids[case["id"]] = path.name
        if problems:
            failed = True
            print(f"PROBLEM  {path.name}")
            for problem in problems:
                print(f"         - {problem}")
        else:
            print(f"OK       {case['id']}  {case['category']:<20} {case['title']}")

    print()
    if failed:
        print("Some test cases need fixing.")
        return 1
    print(f"All {len(files)} test cases are complete.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
