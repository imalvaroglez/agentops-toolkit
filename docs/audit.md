# Governance audit

This public report abstracts a reference development workflow. The review covered versioned policy, status and reconciliation helpers, CI and release definitions, memory configuration and a separate local ledger pilot. It excluded operational records, conversations, service credentials, live mutations and deployment. Source identifiers and private implementation details are intentionally omitted.

## What the evidence supports

| Area | Observed mechanism and evidence | Transfer decision |
| --- | --- | --- |
| Coordination | A shared ownership record includes role and candidate context. The configured graph exposes separate reads and writes. Two workers can both observe an unclaimed task unless a single atomic claim is enforced. | Adopt explicit ownership as a requirement. No proven exclusive lock in the configured interface. |
| Transactional memory | A separate SQLite pilot serializes writers, compares the expected revision, deduplicates requests by fingerprint and checks lease owner and generation for protected writes. Twelve isolated ledger tests passed, including races, interrupted writes, replay and recovery. | Promising pilot only. A database fence cannot stop a stale worker calling an external API. Defer integration. |
| GitHub state | One issue label is authoritative. A transition matrix, expected prior state and readback protect normal transitions. A queued reconciler checks the source again before updating a derived board. Tests inspected, not run. | Reuse the source/projection distinction. Replacing all labels can erase concurrent edits between read and write. A local JSON queue also needs crash and simultaneous writer tests. Defer writes. |
| Independent review | Policy separates implementation, testing, specialized reviewers and release. Reviewers receive limited context and verdicts bind to a commit. Actual independence was outside the audit. | Implement commit matching and reject identical actor IDs. Require human verification of identity and context. A single reported review covers only a subset of the original policy. |
| Quality and release | Required suites are evaluated together. The release workflow freezes a candidate and distinguishes dry runs. Nineteen isolated Node tests passed across required gates and partial recovery, including missing evidence and rollback uncertainty. | Reuse conservative evidence checks. Keep suite selection, exceptions, scheduling, rollback and publication verification outside the core. No live run was verified. |
| Human authority | Policy assigns exceptions and authority to a human owner. Technical success alone cannot establish permission. | Surface failed conditions together. End at a human decision. Include no override, merge or release action. |

Test counts refer to the reference mechanisms. They measure neither toolkit coverage nor production reliability. The ledger pilot was tested separately from the configured graph. No claim of production adoption follows from either suite.

## Dependencies, rights and exposure

The reference environment uses Node, GitHub CLI and APIs, Actions, a separately resolved memory server, and Python with SQLite for the pilot. Runtime package resolution without a pinned version complicates reproduction. Workflow credentials, provider permissions and local filesystem assumptions make direct extraction unsafe.

No root license grant was found in the reviewed reference tree. Rights to redistribute private sources, pilot files, third-party packages and workflow assets were not established. No source, templates, fixtures, prompts, logs or dependencies were imported. This repository retains its own Apache 2.0 license. The checker is newly written and uses only the Python standard library. It does not bundle an interpreter.

Before adding a dependency or adapting an asset, identify its origin, version, license, attribution and redistribution terms. Leave it out if rights are unclear. Review the actual diff and history for identifiers and secrets. Use synthetic fixtures and avoid retaining input. The checker emits fixed reasons only. Shell history, upstream exports and CI logs remain outside its control.
