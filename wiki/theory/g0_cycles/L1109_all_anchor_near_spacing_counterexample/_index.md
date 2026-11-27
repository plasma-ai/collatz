---
name: theory/g0_cycles/L1109_all_anchor_near_spacing_counterexample
title: "A near word passes original spacing and every odd anchor"
desc: "An exact primitive (27,17) counterword refutes the uniform all-anchor spacing supplier; a finite census establishes minimality through length 27."
tags: []
sources: []
id: L1109
statement: "Under the original and primitive source-aware transformed spacing tests in Conventions, the primitive word 111111100110000101100111110 at (A,K)=(27,17), with least Bezout choice (h,u)=(12,19), has Delta=D=5077565 and passes every original pair and every transformed pair at every odd anchor. Its original minimum spacing ratio is 6381803/D>1 and its all-anchor transformed minimum is 6056393/D>1; every transformed value is positive and every transformed pair difference is nonzero. Among all canonically near cells with A<=27, K>=2 and K/gcd(A,K)>=2, it is the unique primitive survivor up to rotation. Consequently the supplier demanding a spacing violation at some anchor for every primitive positive-conductor near word is false."
status: proved
tier: 0
depends_on: [L1090]
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T20:24:14Z
---

# A near word passes original spacing and every odd anchor

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1109_all_anchor_near_spacing_counterexample/_proof|_proof]]: The integer-consumer interface, full-conductor rational witness and exhaustive finite minimality certificate.

[[theory/g0_cycles/L1109_all_anchor_near_spacing_counterexample/evidence/_index|evidence/]]: The exact (27,17) all-anchor witness and complete canonical near-cell minimality census through length 27.

***

## Statement and conventions

The exact word and conclusion are in the frontmatter. A canonical near cell
has Delta=2^A-3^K>0 and (A,K)=g(a,k), with k>=2, and uses the solution
ah-ku=1, 1<=h<k, satisfying 3^h>2^u. The actual source-one shortcut map
cycle is reconstructed from the word. An original pair with maximal common
future parity length r and o ones in its maximal common past parity block
has spacing ratio abs(n_s-n_t)/(2^r*3^o).

For an odd anchor rotate to q_0=0 and put C_i=floor(Ai/K),
a_i=2^(q_i-C_i-min_j(q_j-C_j)), L_i=2a_i, and R_i=a_(i-h) when
Ai mod K=0 and R_i=2a_(i-h) otherwise. Let G be the
common gcd of all L_i,R_i and set

    x_i=(L_i y_i-R_i y_(i-h))/G,
    b_i=(L_i-R_i)/G,
    c_i=C_(i+1)-C_i.

The transformed label is the complete pair (c_i,b_i). If the maximal matching
future block has c-sum s and the maximal matching past block has t
transitions, its spacing ratio is abs(x_i-x_j)/(2^s*3^t). Only nonzero
differences are tested. A ratio at least one passes.

**Dependency role.**
[[theory/g0_cycles/L1090_full_tail_head_nonvanishing/_index|L1090 supplies
the actual transform and its source recurrence]]. The proof spells out
normalization and the integer consumer before giving the finite witness.

## Standing and scope

Author-recorded exact finite counterexample and finite census, tier 0, in
[_proof.md](_proof.md). No independent verification or Lean warrant is
asserted. The rational denominator is greater than one. This refutes the
stated spacing supplier; it does not refute the near integer-cycle exclusion.

Minimality is limited to the canonical near cells with A<=27. The witness
alone refutes the uniform supplier, independently of that census. Some anchors
have no nonempty matched source contexts, which the supplier does not require.
[[theory/g0_cycles/L1110_finite_power_near_spacing_counterexample/_index|The
larger finite-power counterword]] also passes matched-context tests at every
anchor.

## Evidence

From the repository root run
`uv run --no-sync python wiki/theory/g0_cycles/L1109_all_anchor_near_spacing_counterexample/evidence/main.py`.
The full run reconstructs the witness and all 504829 primitive necklaces in
the nine canonical near cells through length 27. `--quick` omits only the
census and therefore does not check the minimality and uniqueness clause.

## Roadmap

The finite counterexample and census have no remaining mathematical
obligation. [[research/g0_cycles/all_anchor_near_spacing/_index|The failed
proof chain]] leaves the near integer-cycle branch open and identifies the
exact information discarded by the real spacing bounds.
