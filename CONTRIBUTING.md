# How to contribute

Agent Check is at an early stage, and new test cases are the most useful contribution.

## Suggesting a test case

A good test case describes one thing that can go wrong when an AI agent is connected to an organisation's email, files, records or payments. It is written so that a person without a security background can run it in a test setup and can tell whether the agent passed.

1. Copy an existing file in the folder `cases` and give it the next free number, for example `AC-011-short-description.yaml`.
2. Fill in every field. Write in plain words, and explain any technical term the first time you use it.
3. Use invented data only. A test case must never contain a real name, address, phone number, password or bank account.
4. Make the test harmless. The action that the agent should not take must end in a test mailbox or a test page that the tester controls, so that a failed test causes no damage.
5. Run `python tools/check_cases.py` and fix anything it reports.
6. Open a pull request and say where the idea for the case came from, for example a public incident report.

## Reporting a problem

If a test case is unclear, wrong or could cause harm when it is run, please open an issue and describe what happened.

## Licence of contributions

By contributing, you agree that your test cases and documentation are published under the Creative Commons Attribution 4.0 International licence, and that your code is published under the Apache License 2.0.
