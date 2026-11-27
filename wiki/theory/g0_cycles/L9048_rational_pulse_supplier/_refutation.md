---
name: theory/g0_cycles/L9048_rational_pulse_supplier/_refutation
desc: "The rational full-gcd zero/one-pulse supplier fails on a complete 21-letter binary source."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L9048_rational_pulse_supplier/_refutation

***

The source

    w=112111121212222222222,
    K=21, A=34, N=30346556155, D=6719515981,
    G=200063, delta=33587

is primitive and positive. At each rotation use H_0=H_K=1. A zero-pulse
profile permits H_i in {0,1} for i=1,...,K-1. A one-pulse profile chooses
1<=q<=K-3 with w_q=2, sets H_q=2, H_i=1 for i<q and i=q+1,
and H_i in {0,1} for i>=q+2. Retain only positive exponents
f_i=w_i+H_(i+1)-H_i, a nonbinary target, and N(f)<N(w).

The exact evidence enumerates every such literal profile at every one
of the 21 rotations and tests its numerator modulo the complete G.
No profile is admitted. At rotation zero there are 34586 legal
decreasing nonbinary profiles. The recurrence used is
N_new=3N+2^A; only a nonpositive exponent prunes a partial profile.
Thus every allowed profile is checked. Neither a residue heuristic nor
a maximal-weight representative is used in this refutation.

There is no conclusion that the source has no same-cell target:

    t=(2,3,1,3,3,5,3,1^14)

has exact gcd G and primitive rank (13,6), below the source's (13,13).
The evidence verifies this witness by direct numerator evaluation.

The source is not ordinary, since D/G=33587. Consequently the ordinary
selector L9040 is not refuted. The broader complete-block repair and
its exact original-rank witness are given in
[[research/g0_cycles/recursive_denominator_targets/block_suppliers|the
block supplier account]]. The source also fails the size condition in
L9049: at its valley following ten twos, C=400126, T=1, so
T/delta=1/33587. No proof of either restricted supplier follows.
