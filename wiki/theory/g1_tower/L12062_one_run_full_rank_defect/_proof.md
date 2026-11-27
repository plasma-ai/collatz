---
name: theory/g1_tower/L12062_one_run_full_rank_defect/_proof
desc: "Author proof of changing one run by one can change a normalized n-by-n Hankel matrix by rank n, even within a formal deep toll-one word."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L12062_one_run_full_rank_defect/_proof

***

Before L the two recurrences agree. At L the multiplier increases
from q^r_L to q^(r_L+1), while the additive term is unchanged. Thus

    v'_j-v_j=0 for j<L,
    v'_L-v_L=(q-1)q^r_L v_(L-1)=E q^sigma_L.

After L all multipliers and additive terms again agree, so propagation
gives v'_j-v_j=E q^sigma_j for j>=L. Positivity of M and of all
additive terms implies E>0.

In the n-by-n difference matrix, entries with i+j<n-1 vanish and
every anti-diagonal entry equals E q^sigma_(n-1). Reversing the columns
makes the matrix triangular. Its determinant is the displayed product,
with column-reversal sign (-1)^(n(n-1)/2). It is nonzero over Q(M) and
at every positive M.

The two increments around the changed run become 2 and 0 in place of
1 and 1. For d>=3, the inequality 3r_(j+1)<5r_j+2 continues to hold;
the sequence still tends to infinity. Every finite parity prefix has an
ordinary positive integer realizer, but the determinant computation does
not require these realizers to share a source.

This refutes only the bounded-rank perturbation premise for the whole
displayed matrix. The defect index L changes with n. A single fixed
defect leaves an eventually arithmetic schedule; no exclusion of a
charged selection that moves past it follows. Finite primitive-height
comparisons are retained in the research page, with their exact inputs,
and do not replace an asymptotic estimate.
