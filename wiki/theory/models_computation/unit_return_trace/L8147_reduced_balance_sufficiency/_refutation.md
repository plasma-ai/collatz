---
name: theory/models_computation/unit_return_trace/L8147_reduced_balance_sufficiency/_refutation
title: "Reduced phase constraints force local balance — refutation"
desc: "Exact argument, hypotheses, and limitations."
created: "2026-10-28T02:56:41Z"
updated: 2026-10-28T02:56:41Z
---

# Reduced phase constraints force local balance — refutation

***

Take

    x=(149680391,1042680203,2382179921,1016509).

These are distinct odd integers above 1025. Direct integer arithmetic
checks the site valuations, pair valuations, and congruences in the
statement. The only nonempty common forward factor of distinct phases
is the one-letter factor at phases 0 and 1; its required identity is

    2(x_2-x_1)=3(x_1-x_0).

It holds, as does 4x_0+4x_1-2x_2-5x_3=-11. Every cyclic length-20
factor has multiplicative walk range at most

    8589934592/387420489 < 2382179921/1016509=max(x)/min(x).

The length-20 factors are distinct, and 20 is the least l with
2*3^l>max(x)-min(x). Nevertheless the four local defects are

    q_i*x_(i+1)-3*x_i-1
      =(1636319232,1636319232,-7142473728,1194393600).

The actual first edge goes to 224520587 rather than 1042680203.
The evidence checks every asserted property without floating logarithms.

The construction chooses z0,z3 in the appropriate rational residue classes
modulo 2^10*3^6 and puts z1=7z0-5z3+11 and
z2=(32z0-25z3+55)/2. These force the two linear identities, while
large z0/z3 supplies the required range. The simpler word (1,1,3)
also admits x=(87095,1965779,1642301) with the rotation identity,
site and pair valuations and range condition but nonzero defects.
This refutes the aggregate implication, not phase separation or Collatz.
The missing input is the actual collection of zero-defect local equations.
