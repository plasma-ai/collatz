---
name: theory/g0_cycles/L2719_unit_return_bracketing/_refutation
desc: "Ordinary unit return defects can straddle zero at consecutive integer entrances without any fixed point."
tags: []
sources: []
created: 2026-10-28T06:56:07Z
updated: 2026-10-28T06:56:07Z
---

# theory/g0_cycles/L2719_unit_return_bracketing/_refutation

***

Take alpha=(1,1,3), H=(5,5,6), S=(151,243,381). The three
S forcing coefficients are 33,33,65, and the upper boundary exponents
are (1,2,2). Thus every stated structural hypothesis holds, with t=3,
a=5 and D=5. The exact unit paths

```text
24 -> 40 -> 64 -> 32,
25 -> 38 -> 58 -> 22
```

have defects +8 and -3 at consecutive integer entrances. All values
are inside their S intervals and satisfy the height bounds, including
both endpoints.

A fixed point would give a positive unit physical word v of length three
and total five: put q_i=v2(R_i) and
v_i=alpha_i+q_(i+1)-q_i. Exact valuation forces v_i>=1. Unrolling
gives 5*R_0=2^q_0*rho(v), so 5 divides rho(v). The six positive
compositions have numerators 19,23,31,29,37,49, none divisible by five.
There is therefore no fixed point anywhere in the strip.

This strip does not admit the required antiperiodic source sign seam:
H_i>alpha_i at every phase prohibits a boundary-track switch. The
result is an operation refutation, not an ordinary-cycle counterexample.
The research argument also gives an actual sign-profile example with
ordinary S and missing full U, and an all-phases-above-one unit branch
whose affine contraction still jumps past its fixed-point residue.
