---
name: research/g0_cycles/dyadic_hole_lifting/reset_height/bounded_runs/evidence
desc: "Complete grouped-block remainder, exact bounded-run rational controls and the fixed guarded switching counterexample."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T03:18:31Z
---

# research/g0_cycles/dyadic_hole_lifting/reset_height/bounded_runs/evidence

[[research/g0_cycles/dyadic_hole_lifting/reset_height/bounded_runs/_index|..]]

[[research/g0_cycles/dyadic_hole_lifting/reset_height/bounded_runs/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/dyadic_hole_lifting/reset_height/bounded_runs/evidence/main.py
```

The default entry point runs all obligations with exact integers and
fractions and the repository Checker. It normally takes seconds,
writes no files, and retains every check under optimization.

The L2925 portion checks all 2047 least positive-defect pairs,
the exact minimum ratio 5077565/6487 at (1,2), the analytic-tail
constants and direct fixed-point identities. Monotonicity and the
infinite tail are proved on the claim page; L2921 is its explicit
premise, not established by sampling here.

The L2924 controls have (r,t)=(323,407),(673,848),(1496,1885).
Every phase, run quotient and raw reset row is checked. Their minima
have floors 67916,113557,66329, and their maximum/minimum ratios
exceed 2^31,2^64,2^142. Exact comparisons place their logarithmic
defects between 1/2500 and 1/1250. The written density argument
proves the infinite family; these three members are controls.

The switching witness uses the retained parent
`evidence/assets/run_quotients.json` with swaps at indices 3,5,10,66.
That fixed mathematical input is reconstructed without any discovery
search. All phases, primitivity, quotient guards, the cancellation
gcd and the unsupported prime are recomputed.

Reset products are verified through every exact transfer row and
the telescoping exponent totals, avoiding enormous unreduced products.
Seven signed or multiplier-five cycles retain the exclusion's scope.
The shared literal-phase and comparison-cycle routines are imported
from the parent reset-height evidence by repository path. No private
artifact, external solver or network input is required.

Each claim's entry point runs its relevant portion and the comparison
cycles. The research entry point additionally checks the switching
witness. The complete run comprises 159558 explicit checks.
