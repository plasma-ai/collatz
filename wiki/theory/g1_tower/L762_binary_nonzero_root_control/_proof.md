---
name: theory/g1_tower/L762_binary_nonzero_root_control/_proof
desc: |
  Exact finite linear algebra constructs the proper row; evaluation
  at its nonzero modular common root forces a factor in every certificate.
tags: []
sources: []
created: 2026-10-20T21:31:09Z
updated: 2026-10-20T21:31:09Z
---

# theory/g1_tower/L762_binary_nonzero_root_control/_proof

***

Let c_i be the 64 coefficients specified in
[[theory/g1_tower/L762_binary_nonzero_root_control/_index|L762]].
Form the 32 by 33 integer matrix

```text
A_(k,j)=c_(k-j),   32<=k<64,   0<=j<=32.
```

For a vector of denominator coefficients Q_j, these are
exactly the coefficient equations at indices 32 through 63.
The lower equations determine

```text
P_k=sum_(j=0)^k Q_j c_(k-j),   0<=k<32.
```

The retained exact calculation finds rank A=32. It clears
the nullspace vector to a primitive integer pair and chooses
Q(0)>0, which makes the pair unique. It then directly
recomputes QH-P and checks all 64 zero coefficients.
The same computation gives the stated degrees and height,

```text
Q(0)=4 mod 17,
gcd_(F_17[z])(P,Q)=z+5,
v_17(Res(P,Q))=1.
```

These assertions concern one fixed matrix and one fixed
pair. The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/finite_defect/evidence/_index|evidence
entry point]] is the complete computational proof of them;
it uses exact arithmetic and reads no stored success results.
In particular P and Q are coprime over the rationals.

At d=21, D=3^21 lies strictly between 2^33 and 2^34,
so a=31 is the required exponent. Since 3 is invertible
modulo 17, direct modular evaluation gives

```text
q=2^31/3^21=12=-5 mod 17.
```

Both homogeneous evaluations are therefore divisible by
17. Their exact gcd, after removing 2 and 3, is 17, as
checked by the same entry point. This is evaluated
cancellation, rather than a prime that appears only in
the resultant.

Finally reduce an identity UP+VQ=m z^s modulo 17 and
evaluate it at z=12. Its left side is zero. Since 12 is
nonzero in F_17, the right side vanishes only if 17 divides
m. Allowing arbitrary nonnegative s cannot remove this
factor. This conclusion is independent of a particular
Bezout construction.

The input word is binary and has one finite
defect at position 32. It is not a continuously
ratio-bounded nonbinary conductor. Its contact length 64
is much smaller than the commissioned window length at
d=21, so no asymptotic correction-price obstruction follows.
