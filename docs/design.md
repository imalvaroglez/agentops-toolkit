# v0.1.0 proposal

A maintainer reviewing a handoff needs to know which evidence became stale after a push. The minimum useful operation is a deterministic decision over one candidate snapshot. This proposal targets local, advisory use.

1. The caller selects one repository and candidate, resolves the effective independent review and aggregates all required checks for that commit. Missing facts must remain missing.
2. The CLI decodes one JSON object, rejects duplicate keys and validates exact fields, types and commit format.
3. The pure evaluator checks stage, actor separation, review revision, verdict, CI revision and CI outcome in that order. It returns every failing reason in stable order. A new head requires a fresh evaluation.
4. The CLI emits a JSON decision and exit code. The human checks provenance, applicable specialist approvals and current authority. The command persists nothing and cannot change project state.

For example, after a push from A to B with green CI on B and approval on A, the only reason should be `stale_review`. Re-running CI cannot resolve it. Obtain a review of B. If the latest verdict is unavailable, omit the missing evidence and expect invalid input.

## Boundaries for later work

A future read-only adapter must bind inputs to one repository and PR, paginate all sources, handle dismissed reviews and recheck the head. On incomplete reads it must withhold readiness. Keep provider credentials outside the evaluator.

A future local coordination service would own reservations separately from issue lifecycle. Require a unique resource key, atomic acquisition, expiry, generation checks, idempotent retries and an event history committed with the updated state. Recovery must quarantine ambiguous external work before reassignment. Prove these properties with independent processes and fault injection before enabling a writer. No distributed lock or remote side effect is in scope for v0.1.0.
