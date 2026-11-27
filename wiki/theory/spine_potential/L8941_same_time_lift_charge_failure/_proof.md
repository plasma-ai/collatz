---
name: theory/spine_potential/L8941_same_time_lift_charge_failure/_proof
desc: "Proof of L8941: All matching binary lifts together have vanishing initial price relative to a fixed source."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/spine_potential/L8941_same_time_lift_charge_failure/_proof

***

Write alpha=5/4, theta=log_3 2, a(x)=2^v_3(x+1), and N=2^t>m.
For Q=2^h and Q<=q<2Q, the number m+qN+1 is at most 2NQ.
The divisor expansion of a and the coprimality of N with three give

```text
sum_(Q<=q<2Q) a(m+qN) <= 2Q+(2NQ)^theta.               (1)
```

Indeed each condition 3^j divides m+qN+1 selects at most Q/3^j+1
integers in that interval. Summing the coefficients 2^(j-1) bounds the
progression main terms by Q and the endpoint terms by (2NQ)^theta;
the unweighted count contributes another Q. Since m+qN+1>=NQ,
division by (NQ)^alpha and summation over h>=0 gives

```text
B_t(m) <= 2 N^(-alpha)/(1-2^(1-alpha))
          +2^theta N^(theta-alpha)/(1-2^(theta-alpha)).  (2)
```

Both powers of N decay and v(m) is fixed and positive. This proves the
claimed limit. The parity-word induction, or the affine formula,
gives exactly

```text
lambda_t(m+q2^t)=lambda_t(m),
T^t(m+q2^t)=T^t(m)+q3^o_t(m).                          (3)
```

Thus the common coefficient cancels when comparing the total matched
lift payment with v(m)lambda_t(m)^s. If nonnegative charge multipliers
are bounded by a fixed constant, their total payment is at most that
constant times B_t(m)/v(m), which tends to zero. This is the precise
charge scheme refuted. Cross-time charges, signed corrections, and
potentials using different futures are not covered. Equation (3) does
not identify the trajectories after time t.
