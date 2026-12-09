---
name: theory/g2_divergence/L4751_shortcut_joint_count_consumer/_proof
title: Proof of the canonical cover and conditional consumer
desc: Exact inverse uniqueness, Fibonacci growth, a three-state measure law and positive ordinary growth give the conditional exclusion.
tags: []
sources: []
created: 2026-10-27T09:01:43Z
updated: 2026-12-09T08:21:53Z
---

# Proof of the canonical cover and conditional consumer

***

Use the definitions of
[[theory/g2_divergence/L4752_shortcut_joint_distortion/_index|L4752 for the count appearing in the hypothesis]].
All z are integers at least two unless a formal residue is being discussed.

## Exact past and uniqueness

For a fixed word, integrality of the inverse is equivalent to
2^T z=A modulo 3^K. This follows either by composition or by undoing the
last symbol and induction. An inverse E is 2z-1, which is odd; an inverse
O is 2z/3, which is even when integral. Thus the inverse has the prescribed
parities. Positivity is preserved, and any positive inverse O has value
at least two. Below 3^K the only possible endpoint is the least residue
r_w. A residue zero is discarded from a positive band.

The inverse is forced. If z=0 modulo three, the last symbol must be O:
a last E would have predecessor 2z-1=2 modulo three, incompatible with
its required preceding O. If z=1 modulo three, neither last symbol is
possible for a word starting O. If z=2 modulo three, the last symbol
must be E, and its predecessor is divisible by three. Repeat this rule,
rejecting EE and EOE, until exactly K inverse O's have been used. The
chronological word then begins O, as required. This proves uniqueness
and covers every actual past with at least K odd steps by taking its
terminal window. All of its cuts are from the same ordinary root.

Place an optional E after each of the K ordered O's. The occupied positions
cannot be adjacent. Conversely this condition gives exactly the words
starting O in G. The number is F_(K+2). Conditioning on the final occupied
position gives F_K words in state zero, F_(K-1) in state one, and F_K in
state two. The initial odd run may be a partial run of a longer orbit;
no extra condition is silently imposed at its left endpoint.

The exact residue updates are

```text
append O: r -> 3r/2 modulo 3^(o+1),
append E: r -> (r+1)/2 modulo 3^o.
```

Division means multiplication by the modular inverse of two and reduction
to the least residue. In particular the E update may wrap to zero.

## Future measure and the exponent

Each prescribed next parity word of length T is one dyadic residue class
modulo 2^T. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.) On a single parity branch the next coordinate is Haar uniform.
The legal transitions from states zero, one and two therefore give exactly

```text
H_0(T)=H_1(T-1)/2,
H_1(T)=H_2(T-1)/2,
H_2(T)=(H_2(T-1)+H_0(T-1))/2,
H_q(0)=1.
```

These are Haar identities, without a claim about the distribution of past
candidates. If theta>1 solves theta^3=theta^2+1, the positive vector
(1,theta,theta^2) is an eigenvector of this transition with eigenvalue
theta/2. Bounding the initial vector above by a multiple of it proves
H_q(T)=O((theta/2)^T), uniformly in q. Fibonacci growth gives
W_q(K)=O(phi^K), where phi=(1+sqrt(5))/2.

Write K=K_b=(b+1)log_3(2)+O(1). Assuming L4752 and setting T=b+1,

```text
M_b(b+1) = O(b^A 2^(-eta b)),
eta = 1-log_3(phi)-log_2(theta) > 9/1000.
```

For an exact sign certificate, put p=16181/10000 and t=14656/10000.
Their defining polynomials give phi<p and theta<t. Integer power
comparison gives p^1000<3^439 and t^1000<2^552, whence
log_3(phi)+log_2(theta)<991/1000. These finite inequalities are
recomputed by the evidence. Since M_b(b+1) is a nonnegative integer,
it is zero for all sufficiently large selected bands.

The selected bands are cofinal. The number log_2(3) is irrational by
unique factorization. Its multiples have fractional parts arbitrarily
close to zero from above, and do so at arbitrarily large indices. For
such K put b+1=floor(K log_2(3)); then
1<3^K/2^(b+1)<21/20 and 3^(K-1)<2^(b+1), so K=K_b.
This is the elementary density of an irrational rotation. It follows,
for example, from the pigeonhole construction of arbitrarily small
nonzero rotation increments and the resulting arbitrarily fine grids.

## Why one positive infinite orbit would contradict the empty bands

An ordinary positive orbit cannot have an infinite tail of O's: each O
reduces v_2(z) by one. In a G trajectory every complete odd run between
E's has length d>=2 and yields the anchor map

```text
z -> (3^d z+2^d)/2^(d+1).
```

The multiplier is at least 9/8 and the additive term is positive. Thus
successive anchors diverge. Intermediate O values grow, and the terminal
E value exceeds the preceding anchor, so the whole z trajectory diverges.
Every single upward shortcut step has factor 3/2<2 and every E step is
nonincreasing. Consequently the trajectory visits every sufficiently
large dyadic band.

It also has enough past at all sufficiently late times. Start just after
an E, so all subsequent completed runs have length at least two. With
2^s z_s=3^o z_0+A_s, set B_s=A_s/3^o. At a complete block, its new
contribution is at most

```text
(4/9)(8/9)^j
```

after j earlier complete blocks. Inside an odd run B_s is unchanged.
Therefore 0<=B_s<=4 at every cut. Hence

```text
o-log_3(z_s) = s log_3(2)-log_3(z_0+B_s) -> infinity.
```

Since K_b-log_3(z_s) is bounded on a dyadic band, the actual past
contains at least K_b odd steps at every sufficiently late band visit.
Taking its terminal window gives the canonical candidate above. Its
infinite actual future survives b+1 further steps in G. This supplies
a counted point in every sufficiently large band, contradicting cofinal
empty selected bands. The conditional conclusion follows.

## Controls and verification scope

For 3x-1 the coordinate is z=x-1. The cycle through x=5 repeats OOE.
Its E map is (z-1)/2, so the bank is negative and cancels the root;
the positive-growth and band-visit argument fails. For 5x+1 use z=3x+1.
The odd multiplier is 5/2, which can skip dyadic bands. Neither the
base-three correlation hypothesis nor this band-visit consumer is asserted
for that map. The exact affine and Haar identities alone exclude neither
control. The evidence replays both literal histories.

**Verification record.** The argument is author-recorded and conditional
on L4752. Canonical pasts, all three Haar states, explicit controls and
finite band counts are checked by executable evidence. No finite test
establishes the correlation hypothesis or unrestricted H2 coverage.
