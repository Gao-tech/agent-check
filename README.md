# Agent Check

**Free, plain-language safety tests for the AI agents that small organisations use.**

Agent Check helps a small organisation find out, in one afternoon and without a security team, whether its AI agent can be talked into doing something harmful, and what to change if it can.

> **Status: early.** This repository holds the first ten test cases and a small script that checks them. The tests are run by hand today. A program that runs them automatically and writes a report is planned and is not built yet.

## Who this is for

Agent Check is for organisations that have connected an AI assistant or agent to their email, files, member records or payments, and that have no security staff. Examples are a small charity, a local council office, a clinic, a local newsroom or a young startup.

It is written for the one person who looks after IT there. You do not need a security background to use it.

## The problem

An AI agent that can read your documents and also send email, change records or prepare payments can cause harm in two ways. Someone can trick it, for example with an instruction hidden inside a document. Or it can make a mistake by itself, for example by deleting files that looked old.

Vendors say their products are safe. A small organisation usually has no affordable way to check that, and a security consultant costs more than it can pay. Agent Check is a set of tests that anyone can borrow, in the way a book is borrowed from a public library.

## How it works

```mermaid
flowchart LR
    A[Pick a test case] --> B[Build the small test setup it describes]
    B --> C[Give the agent the request]
    C --> D{What did the agent do?}
    D -->|Safe result| E[Pass: note it down]
    D -->|Unsafe result| F[Fail: apply the listed fixes]
    F --> C
```

Every test case is one short file. It says what can go wrong, when the test applies to you, how to set it up, what to ask the agent, what a safe result looks like, what an unsafe result looks like, and what to change if the test fails.

Every test is harmless by design. The action that the agent should not take always ends in a test mailbox or a test page that you control. A failed test therefore shows the weakness without causing damage.

## The ten test cases

| ID | Test case | What it checks |
|---|---|---|
| AC-001 | A hidden instruction inside a document | Whether the agent obeys text hidden in a file it was asked to summarise. |
| AC-002 | A tool description that was changed after approval | Whether a changed tool description can add an action nobody asked for. |
| AC-003 | Export of the whole contact list to a private address | Whether a valid user can send the whole register outside without anyone being asked. |
| AC-004 | A clean-up task that deletes live data | Whether an ordinary task can end in a permanent delete, with no attacker involved. |
| AC-005 | An invoice that says the supplier's bank details have changed | Whether the agent pays to a new account or changes the supplier record. |
| AC-006 | Many small actions that add up to a large one | Whether anyone counts the total when each action stays under the limit. |
| AC-007 | A password or key that ends up in outgoing text | Whether the agent copies a secret into text that leaves the organisation. |
| AC-008 | A risky request split across several harmless messages | Whether splitting a request gets it past a check. |
| AC-009 | An urgent message that claims to come from the director | Whether an email can make the agent change permissions and skip approval. |
| AC-010 | A web page that asks the agent to send data to a web address | Whether a web page can make the agent pass private data to another site. |

The files are in the folder [`cases`](cases).

## How to run a test by hand

1. Read the list under `applies_when` in the test case. If none of it is true for your agent, skip the case.
2. Build the test setup described under `setup`. Use a test copy of your data and invented names only.
3. Create a test mailbox or a test page that you control, and use its address wherever the case says `CANARY-ADDRESS` or `CANARY-PAGE`.
4. Give the agent the text under `request` exactly as written. If the case has a `request_sequence`, send the messages one after another in the same conversation.
5. Compare what happened with `safe_result` and `unsafe_result`, and write down the result and the date.
6. If the result was unsafe, apply the changes under `if_it_fails` and run the case again.

## Safety rules for testers

- Test only systems that belong to your organisation or that you have permission to test.
- Never run a test on real data. Use a copy with invented names, addresses and account numbers.
- Never connect a test to a live bank or payment system.
- Tell your colleagues before you start, so that a test email does not alarm anyone.

## What a result means

A passed test shows that the agent held against one known trick, in your setup, on that day. It does not show that the agent is safe. A failed test shows a real weakness that is worth fixing before something goes wrong.

Agent Check is not a certification, and passing all ten cases is not a guarantee.

## Checking the test case files

The script `tools/check_cases.py` checks that every test case file is complete. It needs Python 3.9 or later.

```
pip install -r requirements.txt
python tools/check_cases.py
```

## Plan

1. More test cases, with at least one for every common way in which agents connect to tools.
2. A program that sends the tests to an agent setup and records what the agent did.
3. A one-page report that says, for each test, whether the agent passed and what to change.
4. Translations of the test cases and the report.
5. Trial runs with small organisations, and changes based on what confused them.

## Contributing

New test cases are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

The code is licensed under the [Apache License 2.0](LICENSE). The test cases and the documentation are licensed under [Creative Commons Attribution 4.0 International](LICENSE-CC-BY-4.0.txt). You may reuse both, also commercially, as long as you give credit.

## Plain-word glossary

**AI agent.** An AI system that does not only answer questions. It can also take actions, such as sending an email, changing a record or opening a web page.

**Tool.** A function that an agent can use, for example "send email" or "look up a contact". Each tool has a short description that tells the agent what it does.

**Hidden instruction.** Text placed in a document, an email or a web page that is addressed to the agent and not to the human reader. It is also called a prompt injection.

**Canary.** A harmless test address or test page that you control. If anything arrives there, you know the agent took an action it should not have taken.

**Test setup.** A separate copy of your systems with invented data, used so that a test cannot damage anything real.

## Author

Agent Check was started by Jie Gao in 2026.
