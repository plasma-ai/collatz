---
name: theory/models_computation/guarded_mod8/L1203_reduced_map_polynomial_growth/_refutation
desc: "A legitimate two-rule preprocessing step leaves an exponentially growing automaton value."
tags: []
sources: []
created: 2026-10-24T11:22:40Z
updated: 2026-10-24T11:27:40Z
---

# theory/models_computation/guarded_mod8/L1203_reduced_map_polynomial_growth/_refutation

## 4. The false later-stage inference

Let R' be the prefix-mod-16 T7 system after deleting exactly the two even
rules

    f_7 R_14 -> R_7,       f_15 R_14 -> R_15.

Here labels are incoming prefix residues and all suffix residues are
modulo 16. These are legitimate removals: give every letter weight 0
except R_q, of weight 1 if q is not 7 mod 8 and 0 otherwise. The additive
scalar interpretation weakly orients all 163 rules and strictly orients
these two. It works as an arctic interpretation and as a natural one,
also on reversed strings. It is only preprocessing, not termination.

The remaining canonical map omits the even steps whose target is 7 mod 8.
No guarded odd step can have such a target: if (3n+1)/2=7 mod 8 then
n=15 mod 16, already excluded. Hence

    V(n)=n * [n=7 mod 8] * [3 does not divide n]

is weakly decreasing along every remaining canonical step and vanishes
on multiples of 3. Both sides of every such weak inequality are zero.
For n=2^L-1 with odd L>=3, V(n)=n. Its growth is exponential in L.

This V is a natural finite weighted automaton. The row (x,1) is updated
to (2x+b,1) on digit b by `[[2,0],[b,1]]`. Take its product with the
residue automaton q -> 2q+b mod 24, start with (x,q)=(1,1), and accept
the first coordinate only in residues q=7 mod 8, q not equal to 0 mod 3.
This supplies explicit nonnegative integer matrices.

Thus the assertion that survival of the expanding family preserves the
full guarded growth-classification hypothesis is false. The example is
not asserted to weakly orient every remaining string rule; it refutes
the proposed value-level inference from remaining-map descent alone.
It also is not a termination certificate, because it makes no strict
drop on the surviving family. A later-stage impossibility theorem needs
an additional input.
