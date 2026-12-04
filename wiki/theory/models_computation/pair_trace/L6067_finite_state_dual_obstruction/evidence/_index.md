---
name: theory/models_computation/pair_trace/L6067_finite_state_dual_obstruction/evidence
desc: "Exact executable checks and scope for L6067."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T08:11:19Z
---

# theory/models_computation/pair_trace/L6067_finite_state_dual_obstruction/evidence

[[theory/models_computation/pair_trace/L6067_finite_state_dual_obstruction/_index|..]]

[[theory/models_computation/pair_trace/L6067_finite_state_dual_obstruction/evidence/main.py|main.py]]: ...

***

Run from the repository root:
`uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6067_finite_state_dual_obstruction/evidence/main.py`.
Full and quick modes coincide; expected runtime is under one minute and
memory below 1 GiB. Required inputs are the explicit finite parameters
and witnesses in the checker, not private files or cached outputs.
The checker uses integers and fractions for every decisive comparison;
decimal displays are diagnostics. It writes disposable output only under
ignored `output/`. Failed obligations raise exceptions under `python -O`.
No independent verification or infinite-range conclusion is claimed by
the finite calculation; see the owning mathematical argument.

Coverage: the six dyadic-bin certificates at moduli3^k, k=1,...,6,
and the quarter-bin certificate with v3(x+1), all at s=2,a=3/10.
Strict coefficient inequalities are checked by tenth powers. The
complete positive source guards and every intermediate parity are
replayed. The 3x-1 cycle, a five-map folded head and the corrected
five-map shift are controls. Critical-root decimal approximations
are diagnostic only; convexity in the written multiplier argument
establishes their scope.
