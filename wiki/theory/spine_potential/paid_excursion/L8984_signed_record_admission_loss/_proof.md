---
name: theory/spine_potential/paid_excursion/L8984_signed_record_admission_loss/_proof
desc: "Proof of L8984."
tags: []
sources: []
created: 2026-10-28T02:25:59Z
updated: 2026-10-28T02:25:59Z
---

# theory/spine_potential/paid_excursion/L8984_signed_record_admission_loss/_proof

***

The exact shifted identity is

    Gamma_u=m+1+sum_(v<u, x_v even) 1/lambda_v.

It follows immediately from the two updates of x+1. At a run start,
2^a_i*c_i=Gamma_rho_i*lambda_rho_i. Taking logarithms and using
lambda_tau_i=lambda_rho_i*(3/2)^b_i gives the claimed recurrence.
The start is below the previous record by definition of a record-setting
run, so d_i>=0. Subtracting this identity from the proposed recursion
for B_i gives e_i=eta*e_(i-1)+eta*d_i exactly.

For the source family put x_(3j)+5=9^j*2^(3(r-j)). For j<r the
right side is divisible by eight. Thus x_(3j) is 3 mod 8, its next
two inputs are odd, the third is even, and
T^3(x)=(9x+5)/8. This proves the displayed state identity and the word
(110)^r by induction. At the block endpoints lambda_(3j)=(9/8)^j;
inside the block it first gains 3/2, then another 3/2, then loses 1/2.
Every prefix is live. Every odd run has length exactly two and sets a
new peak. The first drawdown is zero and every later drawdown is log 2.
Solving e_1=0, e_i=eta*e_(i-1)+eta*log 2 yields the formula.
The true peak grows only linearly in r on the logarithmic scale, while
the error grows geometrically. This disproves efficiency of this closure,
not an asymptotic assertion about one fixed source.
