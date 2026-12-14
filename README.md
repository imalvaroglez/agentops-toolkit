# AgentOps Toolkit

Check whether a software change has enough reported evidence to put in front of a human reviewer. A new commit invalidates prior review and CI evidence.

**Status** — pre-release. This checkout provides one offline Python command. It has no network client, credentials, database or third-party packages. Tested on CPython 3.9 and 3.11.

## Try it

From the repository root, run each example separately.

```sh
python3 agentops.py < examples/ready.json
# {"decision": "ready_for_human_review", "reasons": []}
python3 agentops.py < examples/hold.json
# {"decision": "hold", "reasons": ["self_review", "ci_unsuccessful"]}
```

Exit 0 means the snapshot passes the checks. Exit 1 lists failed checks. Exit 2 means the input is invalid. Treat every unexpected result as a stop.

## Input contract

Send one small, trusted UTF-8 JSON object on standard input. Use [this complete example](examples/ready.json). All fields are required. Extra or duplicate keys are invalid.

| Object | Required fields | Passing values |
| --- | --- | --- |
| candidate | sha, author, status | Current commit, stable actor ID, testing |
| review | sha, reviewer, verdict | Same commit, different actor ID, approved |
| ci | sha, result | Same commit, success |

Use full 40-character lowercase hexadecimal Git IDs. Other values are 1–64 lowercase ASCII letters, digits, underscores or hyphens. Supply opaque actor IDs from the same namespace. Keep names, tokens, paths and logs out of snapshots.

An author and reviewer with different IDs can still be the same person. The command cannot authenticate actors, detect shared context, find revoked approvals, or determine whether all required jobs ran. Supply the latest effective review and the complete required CI result. Verify those facts and the live head before acting. Never wire exit 0 directly to merge or deployment.

## Development

Run `python3 -B -m unittest -v`. Include a synthetic failing case with policy changes. Report reproducible problems with redacted inputs and expected outcomes. Avoid posting sensitive material in public issues.

Read the [audit](docs/audit.md), [v0.1.0 design](docs/design.md) and [roadmap and backlog](docs/roadmap.md). Licensed under [Apache 2.0](LICENSE).
