---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/nested_antiperiodic/three_block_transfer
title: A three-block forcing transfer beyond pair balance
desc: |
  Substituting 223 and 322 for source signs gives contraction
  1024/2187, an exact affine seed formula and a 1163-modulus
  forcing criterion. Height-one selectors exclude an aperiodic
  class outside pair balance. Variable total block depth remains open.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T00:00:00Z
---

# A three-block forcing transfer beyond pair balance

**Standing.** Author-recorded derivation by Plasma AI. This is a
separate application of the source selectors, not an assertion that
the original 115-modulus criterion applies to a different germ.
The finite affine and congruence checks are in the accompanying
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/nested_antiperiodic/evidence/_index|evidence]].

The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/steady_drift_return_residual/_index|P5
return map]] on an anchor of depth d is

```text
f_d(z)=(3^d z+2^d)/2^(d+1),   d in {2,3}.
```

For a sign source a_n in {-1,1}, replace +1 by the ordered
depth word 223 and -1 by 322. Every depth block has gap one.
Both three-block words have total depth seven, but their
translations differ:

```text
f_3(f_2(f_2(z)))=(2187z+2348)/1024,
f_2(f_2(f_3(z)))=(2187z+1736)/1024.
```

Writing z_n for anchors at the start of these three-block
words, an integral realizer must satisfy

```text
1024 z_(n+1)=2187 z_n+2042+306 a_n.                (T1)
```

No claim that arbitrary sign choices give integral forward
orbits is used: (T1) is a necessary equation for a realizer.

## The seed and modular forcing identities

Put alpha_3=1024/2187 and F_3=sum a_n alpha_3^n in Q_2.
Multiply (T1) by alpha_3^(n+1)/1024 and telescope in its
equivalent form

```text
alpha_3^(n+1) z_(n+1)
  =alpha_3^n z_n+(2042+306a_n)alpha_3^n/2187.
```

For integral z_n the left endpoint term tends to zero
2-adically. The geometric series converges because
v_2(alpha_3)=10. It follows that

```text
z_0=-2042/1163-(34/243)F_3,
F_3=A/B,
A=-243(1163z_0+2042),   B=34*1163.                 (T2)
```

This identity is derived directly from the return recursion.
It consumes no pair-balance identity or floor theorem.

Use the same formal sign series F(X)=sum a_n X^n and the
integer order kernel Lambda_r as in the sum-modulus lead.
For Q in Lambda_r, let P be the degree-2r truncation of QF,
and put

```text
N_Q=2187^(2r)Q(alpha_3),
N_P=2187^(2r)P(alpha_3).
```

They are integers. The remainder has order at least 3r+1.
Using (T2) and v_2(B)=1 gives

```text
v_2(A N_Q-B N_P)>=30r+11.                         (T3)
```

If ||Q||_infinity<=H then

```text
|A N_Q-B N_P|
  <=(|A|+B)(2r+1)(2r+2)H*2187^(2r).              (T4)
```

For a fixed proposed realizer z_0 and H<=2^(cr) with fixed
c<7, (T3) exceeds the binary logarithm of (T4) for all
sufficiently large r: `2187^2<2^23` leaves
`(7-c)r-O(log r)` bits of margin. Thus the integer vanishes.

But gcd(A,1163)=1, since gcd(243,1163)=gcd(2042,1163)=1.
Reducing its vanishing modulo 1163 forces 1163 to divide
N_Q. As `2187=1024 (mod 1163)` and 1024 is a unit,

```text
1163 divides Q(1).                               (T5)
```

Consequently, if for infinitely many r some Q in Lambda_r
has height at most 2^(cr), for one fixed c<7, and
1163 does not divide Q(1), then the substituted depth word
has no positive integer realizer. This is the direct-vector
criterion; no assertion about lifting a vector modulo 1163
is needed. The analogous rational-spanning implication
follows by linearity, with an arbitrary-height integral
escaping vector, exactly as in SM(b).

## A class outside pair balance, and the remaining extension

The selectors in
[[theory/g2_divergence/L773_nested_antiperiodic_selection/_index|L773]]
have height one and sum four at unbounded levels. They
therefore satisfy this criterion with c=0. Every source in
its positive-probability good class, including its specified
computable source, gives an excluded three-block germ.
The selector part of
[[theory/g2_divergence/L798_complement_splice_modular_selection/_index|L798]]
also transfers: its Q has height one and sum two. The two
results enter at different standings: L773 is author-recorded at tier 0,
while L798's selector statement is independently verified at tier 1.
The three-block transfer proved here remains author-recorded at tier 0.

Every aperiodic binary source has infinitely many transitions
from -1 to +1. Otherwise its tail could only stay constant
or make one transition from +1 to -1, hence would be
eventually constant. Such a transition gives the six-depth
word

```text
322223.
```

It contains four consecutive depth-two blocks. A pair-balanced
depth word, in either phase, has no three consecutive equal
depths. Thus these aperiodic substituted germs lie outside
the pair-balanced class; the injective fixed-length
substitution preserves uncountability. A periodic substituted
depth word would induce an eventually periodic sign word
when sampled at its three-block boundaries, so the germs
are themselves aperiodic.

This extends named-class exclusion beyond pair balance.
It still fixes both the number of depth blocks and their
total depth in each substituted symbol. With different
counts, for example 222 and 322, the slopes become
729/512 and 2187/1024. Both translations in this example
equal 217/128. If eta_n records the choice of 322 and
`S_n=sum_(j<n) eta_j`, telescoping instead gives the exact
necessary identity

```text
z_0=-(217/128) sum_(n>=1) (512/729)^n (2/3)^(S_n).
```

The seed weights depend on cumulative choices and are no
longer powers of a single alpha_3. In particular, a four-term
relation among the signs is not automatically a relation
among these weighted terms. Neither (T3) for the same
Toeplitz kernel nor (T5) may be reused without a new
construction.

A next extension must handle that varying contraction or
prove that its relevant source class reduces to the fixed
composition setting with controlled cost. That is a new
arithmetic obligation. This page proves no such transfer,
and proves neither all P5 nor L528.
