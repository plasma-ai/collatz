---
name: theory/g2_divergence/L1022_mechanical_p5_seed_bound/_proof
title: Proof of the mechanical P5 seed bound
desc: Repeated depth factors force a large nonzero integer difference while the anchor map supplies an upper bound.
tags: []
sources: []
created: 2026-10-25T00:50:00Z
updated: 2026-12-09T08:21:53Z
---

# Proof of the mechanical P5 seed bound

***

Use the conventions of [[theory/g2_divergence/L1022_mechanical_p5_seed_bound/_index|the statement]].
A length-k factor of a mechanical binary word is determined by a
rotation phase cut by `0,-alpha,...,-k alpha` modulo one. There are
at most k+1 intervals and therefore at most k+1 factors. The floor
and ceiling conventions select the adjacent interval at an endpoint;
coincident cut points for rational alpha only reduce the count.

Set `k=floor((m-1)/2)`. The k+2 windows beginning at depth positions
0,...,k+1 fit inside the m-block word, since 2k+1<=m. Two agree,
at starts i<j<=k+1. Their parity words agree for at least 3k steps.

Equal length-l shortcut parity words imply equal residues of the
initial integers modulo 2^l: their affine branch numerator has odd
linear coefficient, and their common terminal integrality condition
determines a unique residue. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Thus the corresponding anchors obey
`z_j=z_i mod 2^(3k)`.

At depth d in {2,3}, one complete block has map

```text
f_d(z)=lambda_d z+1/2,
lambda_2=9/8, lambda_3=27/16.
```

Every positive anchor strictly increases, including the final
endpoint even when its next depth is not in {2,3}. Therefore

```text
2^(3k) <= z_j-z_i < z_j.
```

The difference is an ordinary nonzero integer; that is the essential
integrality input. If `P_j=product_(h<j)lambda_(d_h)`, iteration gives

```text
z_j=P_j(z_0+sigma_j),
sigma_j=(1/2)sum_(h=1)^j 1/P_h <4.
```

The last inequality follows by comparison with the geometric series
with ratio 8/9. Since j<=k+1, we obtain

```text
2^(3k)<(z_0+4)(27/16)^(k+1).
```

Put gamma=log_2(27/16). Then gamma<4/5, as `3^15<2^24`.
Also z_0>=4, `z_0+4<=2z_0`, `k>=(m-2)/2`, and T<=4m.
It follows that

```text
log_2 z_0 > (3-gamma)k-gamma-1
           >= (3-gamma)m/2-4
           >= (3-gamma)T/8-4
           > 11T/40-4.
```

For m=1,2 the same argument uses k=0 and the two equal empty
factors, giving the displayed bound without an endpoint exception.
Letting m grow proves the infinite-word exclusion. Shifting a
mechanical word changes its intercept, so all finite factors and
infinite shifts are covered.

More generally, if an infinite positive P5 orbit existed and p_d(k)
were its number of distinct depth factors of length k, comparing the
first p_d(k)+1 starts would give

```text
p_d(k) > (3k-log_2(z_0+4))/log_2(27/16).
```

This excludes sufficiently small linear complexity slopes. It does
not imply that zero entropy, or any arbitrary entropy bound, is
sufficient for exclusion.

## Controls

For 3x-1, z=x-1 changes the block map to `lambda_d z-1/2`.
The depth-two cycle at n=5 has constant z=4; repeated factors then
give a zero difference and do not yield the required nonvanishing.
For 5x+1 use z=3x+1. The same restricted depth-{2,3} unit-gap
argument has maximum block multiplier 125/16<8, and gives a
positive, smaller seed exponent. This does not exclude all 5x+1
orbits; their depth tapes need not belong to this mechanical P5
class. Two-adic trajectories and varying positive lifts likewise
lack the fixed ordinary integer comparison used above. ∎
