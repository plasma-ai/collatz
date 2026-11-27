---
name: theory/g0_cycles/L8622_paired_fragment_return_order
desc: "Open order preservation for equal contracting native paths in the 22,122,1122 fragment language; balanced antipodes give a conditional paired-cycle consumer."
tags: []
sources: []
id: L8622
statement: |
  Let E be all finite paths of the automaton B--1-->O1--1-->O2, B--2-->T, O1--2-->T, O2--2-->T, T--2-->B, with any state allowed initially and finally. For every k<a<2k with 2^a>3^k, positive odd integers x<y whose next k native odd 3x+1 exponent words both belong to E and each sum to a satisfy F^k(x)<F^k(y).
status: open
depends_on: []
created: 2026-10-28T07:00:00Z
updated: 2026-10-28T09:48:51Z
---

# theory/g0_cycles/L8622_paired_fragment_return_order

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8622_paired_fragment_return_order/evidence/_index|evidence/]]: Exact author checks for L8622, with its finite scope separated from the uniform question.

***

**Standing.** Open. The complete finite census through $k=36$ and the
finite inverse certificates below do not prove the uniform statement.
No verification tier is assigned.

The [[research/g0_cycles/nonone_returns/paired_return_order|balanced-antipode consumer]]
would use this statement to exclude an ordinary primitive paired cycle
with even counts. The least-rank normalizer supplies those even counts
in its residual. Both antipodes and both half-words come from the same
ordinary closed source; the consumer uses no independent prime choices.

The broader binary order statement is
[[theory/g0_cycles/L8620_binary_equal_count_return_order/_index|refuted by ordinary paths]],
and [[theory/g0_cycles/L8621_binary_sigma_exclusion/_index|equal-gap sigma exclusion fails even in the seven residual]].
Every retained counterexample violates the additional paired grammar.

The [[research/g0_cycles/nonone_returns/inverse_excursions|inverse excursion construction]]
reduces a possible reversal to positive debt and retains exact ternary
parameter history. Its uniform zero-refinement sign step is open.

The [[research/g0_cycles/nonone_returns/crossing_seeds|two-gap and crossing-seed reductions]]
also give a finite-length extension: complete inverse components for
terminal half-gap at most one million, combined with the exact suffix
budget, exclude reversing excursions shorter than 210. The same
account states the full finite domain and the extended replay command.
This leaves the all-length statement open. The
[[theory/g0_cycles/L8625_seeded_debt_height_bound/_index|seeded debt-height bound]]
is another sufficient strengthening, with a
[[theory/g0_cycles/L8624_inverse_paired_r2_chain/_index|parametric inverse reduction]]
covering one arithmetic family and
[[theory/g0_cycles/L8623_uniform_paired_seed_drop/_index|a phase-only repair explicitly refuted]].

## How to verify the finite scope

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L8622_paired_fragment_return_order/evidence/main.py
```

This recomputes all $258$ contracting cells with $2\le k\le36$ and
$k<a<2k$, comprising $6517183$ words. It checks all input heights via
native cylinders, $400$ exhausted inverse components for terminal gap
at most $200$, and all endpoint parameters through inverse depth $16$.
The three scopes are stated separately on the research pages.

## Roadmap

Prove paired order at all counts, for example by excluding the exact
zero-refinement sign crossing or by establishing uniform cylinder
separation. These are sufficient approaches, not proved reductions to
a fixed finite computation. A counterexample must retain both native
paths, ordinary inputs, internal grammar phases and equal contracting
counts.
