---
name: theory/g0_cycles/L10316_ordinary_ascent_envelope
desc: Literal ordinary integrality bounds gains through a prescribed number of ascent runs and excludes two-run prefixes from the unforced-row case.
tags: []
sources: []
id: L10316
statement: |
  Let x_0=n be a positive odd integer, let
  x_(i+1)=(3*x_i+1)/2^e_i with e_i=v2(3*x_i+1), and put
  u_j=3^j/2^(sum_(i<j) e_i) and alpha=log2(3). An ascent run
  is a nonempty consecutive run of e_i=1 in the chosen prefix.
  For every integer r>=0, if a prefix contains at most r ascent runs, then
  x_j+1<=2*((n+1)/2)^(alpha^r) and
  u_j<=((n+1)/2)^(alpha^r-1)<=n^(alpha^r-1).
  In particular r<=2 gives u_j<=n^(alpha^2-1), with
  alpha^2-1<2*alpha-1. Independently, if a nonempty prefix has
  total ascent length A and first ascent-run length a>=1 with A<=3a,
  then u_j<n^2, even if descents precede its first ascent.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T09:45:22Z
updated: 2026-10-28T09:45:22Z
---

# theory/g0_cycles/L10316_ordinary_ascent_envelope

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10316_ordinary_ascent_envelope/_proof|_proof]]: Integer divisibility limits each ascent run, and the shifted positive-unit recurrence bounds homogeneous gain by shifted height.

***

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md) uses
the valuation bound for an actual positive integer; it is not a rational
or 2-adic orbit argument.

Combined with [[theory/g0_cycles/L10315_shifted_gain_record_bounds/_index|L10315's necessary unforced-row gain]],
this forces an offending prefix to cross at least three ascent runs.
It also excludes the stated first-run-dominant region. An ordinary cycle
with at most two cyclic ascent runs is flat at every record; this does
not itself exclude such a cycle because the flat integrality input is open.

## How to verify

Read the proof. The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/evidence/_index|ordinary-trajectory evidence]]
checks its consequences on the ten stated starts and verifies a rational
one-run control that violates even a weaker source-gain bound.

```sh
uv run --no-sync python -O wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/evidence/main.py
```

## Roadmap

The restricted envelope is proved. The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/source_cost|joint residue calculation]]
isolates a possible next bound; arbitrary ascent-run counts remain open.
