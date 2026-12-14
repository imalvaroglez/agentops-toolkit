# Roadmap and initial backlog

The first release is a local evidence checker. Release requires completion of A1–A4 and explicit owner approval. No release has been published by this change.

| Order | State | Work and acceptance evidence |
| --- | --- | --- |
| A1 | Implemented | Run both synthetic examples and verify JSON and exit codes. Reject malformed evidence without echoing it. |
| A2 | Implemented | Test every blocking reason independently and show multiple simultaneous failures. |
| A3 | Implemented | Exercise a full push, review dismissal and reapproval sequence. Test missing nested fields and unknown outcomes. Verify documented examples on a second Python minor version. |
| A4 | Open | Independently review the candidate diff for unsafe readiness and disclosure. Record tested revision, results and limitations in the PR. Obtain owner decision before tagging. |
| B1 | Next candidate | Build a read-only GitHub snapshot adapter using synthetic paginated responses. Reject mixed repositories, missing jobs, changed heads and revoked reviews. Demonstrate zero write requests. |
| B2 | Conditional | If adopters need multiple reviewers, support required roles. Reject missing roles and role reuse where separation is required. |
| C1 | Research | Simulate two processes claiming one resource, a lost reply, an expired worker and a crash during commit. Require one winner, safe replay, rejected stale writes and consistent recovery. |
| C2 | Deferred | Design board reconciliation only after proving preservation of concurrent edits and restart-safe retries. Require separate authorization for writes. |

## Open-source maintenance

Use the checker on real public contributions when available. Collect links to reviews, resolved issues, releases and voluntary downstream reports. Document failures and time saved only when measured. Keep private workloads and synthetic examples out of adoption counts.

Reassess [Codex for Open Source](https://openai.com/form/codex-for-oss/) when there is public evidence of active maintenance and meaningful use or ecosystem importance. A credible request would describe a demonstrated maintenance burden and how Codex could help reproduce reported failures and review policy regressions under human supervision. No application or adoption claim is part of this proposal.
