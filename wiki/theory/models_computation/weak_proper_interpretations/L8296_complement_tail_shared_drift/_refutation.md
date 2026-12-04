---
name: theory/models_computation/weak_proper_interpretations/L8296_complement_tail_shared_drift/_refutation
desc: "A finite residue induction proves the entire infinite complement-tail equality and exhibits the nonfixed drift."
tags: []
sources: []
created: 2026-10-27T22:41:00Z
updated: 2026-10-27T22:41:00Z
---

# theory/models_computation/weak_proper_interpretations/L8296_complement_tail_shared_drift/_refutation

Index the standard basis of R^5 by residues r modulo five. Define
R1 e_r=e_(2r mod5) and R0 e_r=e_(2r+1 mod5). Both maps permute
the basis, hence are orthogonal. Put v=e_0. Then R1v=v and
R0v=e_1!=v.

Read a binary numeral from its most significant digit, starting at
e_0, but use R_(1-b) when the numeral digit is b. The two updates
are r->2r and r->2r+1. Induction on the finite numeral therefore gives

    P_bar(h)v=e_(h mod5).

Additional leading zeros do not matter because R1v=v. Since
multiplication by three permutes the nonzero residues modulo five,

    <v,P_bar(3h)v>=1_(3h=0 mod5)
                    =1_(h=0 mod5)=<v,P_bar(h)v>

for every h>=0. Thus the whole infinite premise holds, while its
conclusion fails.

This is not an artifact of a common fixed component. Put
v'=e_0-(1/5)sum_r e_r. Both matrices fix the subtracted vector.
Then R1v'=v', R0v'!=v', and

    <v',P_bar(h)v'>=1_(h=0 mod5)-1/5.

The same equality holds for h and 3h, now inside the orthogonal
complement of the common fixed line.

The counterexample concerns only the necessary scalar tail conditions.
It does not make W=L+||z||^2 weak on native Collatz edges. Additional
native covariance information excludes this very pair in L8295.
No statement about an unbounded native orbit, or about global weak
values for 3x-1 or 5x+1, follows from this matrix example.
