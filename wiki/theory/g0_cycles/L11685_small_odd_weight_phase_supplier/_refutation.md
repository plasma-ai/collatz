---
name: theory/g0_cycles/L11685_small_odd_weight_phase_supplier/_refutation
desc: "Even floor-qualified primitive no-half words need not have a strict odd trinomial with coefficient magnitudes one or two."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# theory/g0_cycles/L11685_small_odd_weight_phase_supplier/_refutation

***

Use the literal `binary_small_weight_obstruction.json` in
`wiki/research/g0_cycles/nonaffine_words/phase_certificates/evidence/assets/`.
Exact reconstruction gives

    K=15601, A=24727, D=2^24727-3^15601>0,
    gcd(K,A)=1, gcd(D,C_0)=1,
    floor(min_i C_i/D)=346801.

A nontrivial repetition would divide both K and A, so the word is
primitive. K is odd, so there is no actual equal half. A<2K and D>0
give the stated slope conditions. Here g=1, X_i=C_i and d=D: this is
a native positive cycle, not an ordinary countercycle.

Up to a global sign and permutation, all odd-sum triples in the stated
coefficient set are

    C_i+C_j +/- C_k,
    C_i+2C_j +/- 2C_k,
    2C_i+2C_j +/- C_k.

The complete exact scans process 121703401, 243391201 and 121703401
pair indices, respectively, with all phase repetitions allowed. Their
candidate counts are 1,6481,0. None has core below D. The middle scan
has 6475 boundary candidates of core exactly D.

The [[research/g0_cycles/nonaffine_words/phase_certificates/finite_reduction|integer floor and residue-trie reduction]] proves completeness; full Python integers decide every emitted
candidate. The three scan classes are also compared with brute force
on 60 small words. L11683 guarantees oddness and nonvanishing; factors
of two cannot be silently removed from an odd candidate.

The scope stops at odd coefficient sums with magnitudes one or two.
The same word has exact even-sum (1,1,-2) certificates of dyadic
valuation one, transported by
[[theory/g0_cycles/L11686_mixed_clock_parity_transport/_index|the variable-clock identity]] to (1,2,-4). It also has five-unit-term certificates, filed in
[[research/g0_cycles/nonaffine_words/phase_certificates/cells|the cell construction]]. Thus no universal coefficient/support obstruction is claimed.
The ordinary-only supplier and L526 remain open.
