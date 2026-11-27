---
name: theory/g1_tower/L3523_quadratic_prescribed_precision_bound/_proof
title: "Proof: Quadratic control for prescribed precision"
desc: A bounded-digit noninteger value forces a quadratic height price for every prescribed image, independently of polynomial degree.
tags: []
sources: []
created: 2026-10-27T16:40:00Z
updated: 2026-10-27T16:40:00Z
---

# Proof: Quadratic control for prescribed precision

***

The derivative 2z+1 is odd, so the odd residue root modulo two lifts uniquely one bit at a time: adding 2^n changes the next residual bit. The discriminant 17 is not a rational square, proving irrationality. Starting from eta, choose its parity c_0, replace the state by 3(state-c_0)/2, and repeat. All states lie in Z_2, all digits are zero or one, and after n digits the remainder is (2/3)^n times a 2-adic integer. This proves the expansion; its first digit is one and its coefficients are bounded.

The monic m cannot divide V in Z[z], since modulo two it is z(z+1), which cannot divide z+1. Reduce V modulo m to u+vz. Its norm over the two roots is the nonzero integer

```text
R=(u+v eta)(u+v(-1-eta))=u^2-u*v-4v^2.
```

It is nonzero because otherwise m would divide V, using irreducibility. The second 2-adic root is integral, so 2^nu divides R. The two real roots are (-1 plus or minus sqrt(17))/2 and both have absolute value less than three. Evaluating the original polynomial at those conjugates therefore gives |R|<=W_3(V)^2. Combining the lower divisibility bound with the upper real bound proves the claim. Taking logarithms proves the asymptotic consequence. Increasing degree does not alter it; choosing adaptive precision at the limiting ratio in L3521 does not violate it.

## Verification record

Author-recorded proof; the finite evidence is an internal check and confers no independent tier. No external value theorem is imported.
