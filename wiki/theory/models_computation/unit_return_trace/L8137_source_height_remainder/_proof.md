---
name: theory/models_computation/unit_return_trace/L8137_source_height_remainder/_proof
title: "Source-height coefficient remainder \u2014 proof"
desc: "Argument, exact scope, and limitations for the stated claim."
created: "2026-10-28T00:06:08Z"
updated: 2026-10-28T00:12:00Z
---

# Source-height coefficient remainder — proof

***

For a word ending at y, the positive affine identity gives y=alpha*n+b,
alpha=3^k/2^A and b>=0. Hence its weight is R^k*alpha^s<=R^k*(y/n)^s.
Determinism and exact valuations give at most one word from each source at a
fixed depth, even if y is periodic. Sum over the omitted odd sources and use

    sum_{n>B,n odd}n^(-s) <= integral_0^infinity (B+2t)^(-s)dt
                           =B^(1-s)/(2(s-1)).

After division by rho^k the remainder is
E_(k,B)(y)=u^(sk)y^s B^(1-s)/(2(s-1)). Since B_(j+1)>2B_j and
2^(1-s)=2/3, successive bounds have ratio less than (2/3)u^(512s).
The exact inequalities 2^8>3^5 and

    16^5*3076^4096 < 21^5*3075^4096

give this ratio less than 7/8. No Green-series convergence or acyclicity is
used. Minus-three fails the positive-intercept inequality. A full rational
residue series may include negative paths, so the same bound is not asserted
there. Production-five positive-path packing is compatible with its cycles.
