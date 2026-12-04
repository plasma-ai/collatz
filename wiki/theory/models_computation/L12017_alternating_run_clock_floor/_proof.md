---
name: theory/models_computation/L12017_alternating_run_clock_floor/_proof
title: "Alternating-run clock floor: proof"
desc: "Exact run divisibility and rational height bounds prove R_*>=-4608 on B-r<=29."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: "2026-10-29T00:00:00Z"
---

# Alternating-run clock floor: proof

***

Use the actual GE partial map 128t'=243t-d, d in {8,9}, and m=115t-8.
Then m=128a+r maps to 243a+r with r=d-8 in {0,1}.
Set p=243, q=128 and beta=p/q. The intrinsic finite inverse history and its depth B
and switch count r are those of L9907; a digit denoted r_j is distinct
from the aggregate switch count r.

**Proposition.** On any actual GE
history of depth B and switch count r, with its original positive root
t_*, if B-r<=29, then

    R_*=bitlen(t_B^100)-200B+105r >= -4608.             (A1)

For B=0 it is immediate. For B>0, s=B-r is the number of maximal
alternating runs: one plus the number of equal adjacent digit pairs.
The hypothesis allows arbitrarily many switches and unbounded B. It
covers a different domain from a fixed bound on r.

**Divisibility per run.** In a run with alternating digits, set
c_j=q when its digit is 0, c_j=p when it is 1, continuing the alternating
phase at the endpoint. With Y_j=(p+q)m_j-c_j, the digit recurrence gives

    qY_(j+1)=pY_j.

Therefore an alternating run of length ell starting at m_L satisfies

    q^ell | ((p+q)m_L-c_0).                           (A2)

Its numerator is a positive integer, since m_L>=107. If
x=log2(t_*), alpha=log2(243/128), then

    (p+q)m_L-c_0 < 371*115*beta^L*t_*
                        < 2^(x+16+alpha L).

Combining this with A2 gives

    7ell < x+16+alpha L.                              (A3)

No independent endpoint or free choice of digits is made: every run is
cut from the one literal native history.

**Composition.** Use the exact rational upper bound a=9249/10000>alpha
and let

    C_s = ((1+a/7)^s-1)/a.

Applying A3 successively at the actual previous run endpoints proves
B<C_s(x+16). This follows by iterating
L_next<(1+a/7)L+(x+16)/7, starting from L=0.

The affine lower bound on the same history is

    t_B >= beta^B(t_*-9/115)+9/115
         > beta^B*t_* (106/115).

Exact inequalities 243^10000>2^79248 and (106/115)^100>2^-12 give

    R_* > 100x-107.52B+105r-12
        = 100x-2.52B-105s-12
        > (100-2.52C_s)x-40.32C_s-105s-12.             (A4)

For s<=29, x>=0 and C_s is increasing. Exact rational evaluation gives

    C_29 < 38.445,
    2.52C_29 < 100,
    40.32C_29+105*29+12 < 4608.

This proves A1. The upper logarithm bound a is certified by
243^10000<2^79249. All displayed finite numerical inequalities are
replayed exactly, with no floating-point premise.


## Scope and verification standing

At s=30 this same estimate has 2.52C_30>110.04>100 and fails to
eliminate the root-height term. This is a failure of the estimate, not
a negative actual clock witness. Uniform lower bounds with both many
switches and many equal adjacent digit pairs remain open.

The proof is author-recorded, with no independent examination or Lean
construction. The shared evidence checks the displayed exact power and
rational inequalities and replays the declared compatible words. The
universal result rests on the run divisibility and its composed bound.
