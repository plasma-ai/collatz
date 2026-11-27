---
name: theory/g0_cycles/L11681_native_reduced_phase_pair_supplier/_refutation
desc: "A literal floor-qualified native word has no reduced phase difference below its forcing."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# theory/g0_cycles/L11681_native_reduced_phase_pair_supplier/_refutation

***

Use `binary_small_weight_obstruction.json` under
`wiki/research/g0_cycles/nonaffine_words/phase_certificates/evidence/assets/`.
The word has K=15601, A=24727, D>0, gcd(K,A)=1 and gcd(D,C_0)=1.
It is primitive, has odd K and hence no equal half, and its normalized
minimum floor is 346801. Its positive odd native cycle is X_i=C_i
at forcing d=D; this is not an ordinary countercycle.

The [[research/g0_cycles/nonaffine_words/phase_certificates/finite_reduction|complete pair reduction]] uses L11680 to partition all possible qualifying pairs into exact
common-context and real-distance candidates. For this word it checks
151840 distinct candidates, 140248 produced by contexts, and none
satisfies core6(C_i-C_j)<D. Since the reduction includes every
qualifying pair, this refutes the quantified statement, even under
the additional normalized minimum floor and no-half conditions.
The entry point also retains three other literal pair counterexamples.

The result does not refute the conditional implication from a qualifying
pair to ordinary exclusion, nor does it give an ordinary cycle. The
stronger small-weight absence and its successful coefficient-four and
five-term repairs are stated separately in L11685 and L11686 and in
the phase-certificate research pages. No universal S-adic obstruction
is inferred.
