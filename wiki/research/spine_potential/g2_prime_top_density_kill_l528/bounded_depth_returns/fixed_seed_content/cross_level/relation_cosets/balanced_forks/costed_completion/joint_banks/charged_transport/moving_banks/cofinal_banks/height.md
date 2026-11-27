---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/charged_transport/moving_banks/cofinal_banks/height
title: Delayed-bank height and exact gain accounting
desc: |
  Full-kernel price tests and the exact gap after cofinal genuine occurrence.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Delayed-bank height and exact gain accounting

***

The exact small-column construction was tested for R=0,1,2,4,8,12 on
ordinary sources 28, 704 and 63728128, on both cycles, and on the finite
quinary history from z=22. There were 35 constructed banks and one
explicit finite-bank exhaustion. Every noncycle construction had first
failure R+1 in these tests, but the theorem only guarantees some finite
J>R under DIV. No finite history is asserted to diverge.

The naive rational-coordinate weights are expensive. At source z=28,
R=1, exits (2,8,10,13), they have price 2952816670638846025812,
first failure two, and Q=65536/29975505023562385202419. At R=4 the
seven-exit construction has primitive precision 30 but Q about 2^-180.
Thus longer exact vanishing does not by itself provide a useful
height estimate for this particular construction.

This failure was repaired by adding another small dyadic column and
optimizing the FULL saturated rank-two kernel. The constraints remain
the moments and all evaluated zero shifts through R. Minimize original
price under A odd and nonzero evaluation at R+1. Weighted Gauss reduction
and a complete one-coordinate ellipsoid bound prove the price minimum.
The remaining coefficient is minimized over its required parity at the
convex breakpoints. This is a price minimum, not a maximum-Q assertion.

The zero-evaluation sublattice is one-dimensional in these tests. Its
primitive generator gives an exact minimum price for an A-odd zero
vector, if its A is odd; otherwise no A-odd zero vector exists. This
tests the actual separation from source-zero forms rather than discarding
them by a dimension count.

All 15 price optimizations were complete. In all 15, the selected
nonzero odd-A vector is cheaper than every odd-A vector with zero next
evaluation. For example, source z=28 gives:

| imposed R | exits | least nonzero odd-A price | primitive Q |
| --- | --- | ---: | --- |
| 0 | 2,8,10,13 | 107357302660 | 65536/1101426698239 |
| 1 | 2,8,10,13,17 | 43142275920613212 | 65536/8633572944425170771 |
| 2 | 2,8,10,13,17,22 | 8126595763657275914202676 | 4194304/1636584675724591746372882991 |

The shortening is substantial and still leaves a negative surplus.
This is a tested repair of the coefficient construction, not a theorem
that the optimal surplus on every larger bank is small. A genuine H2
height supplier remains outside both the finite minima and the recurrence
nonvanishing theorem.

### Exact accounting of the remaining gain

There is a useful exact way to state what is missing. For any nonzero
shift output of an odd-A bank let

    B=Pi(w),  span=T_max-T_min,  L=T_max+j+1,
    C_L=E_L/a_L,  M_L=a_L+E_L,
    g=gcd(F_A,j,F_B,j)=2^d*g_odd,
    Eextra=v2(F_j(z)/g)-(T_min+j)>=0,
    Gamma=B*M_L/(abs(F_A,j)+abs(F_B,j))>=1.

The last inequality is the triangle estimate in the original prefix
dictionary: a_t and E_t are nondecreasing for the positive main map.
Indeed M_L=a_L*(1+C_L)=2^L*z_L*(1+C_L)/(z+C_L), the raw height is
B*M_L/Gamma, and primitive precision is T_min+j+Eextra. Substituting
these exact identities, rather than an asymptotic estimate, gives

    Q = ((z+C_L)/(1+C_L))*2^(d+Eextra-span-1)*g_odd*Gamma/(B*z_L). (P11)

Both numerical content and real cancellation appear explicitly in
(P11); neither is replaced by a free normalization. The prefactor
(z+C_L)/(1+C_L) lies between 1 and z. Consequently a supplier in this
dictionary is exactly an unbounded gain in

    gain = Eextra+log2(g_odd)+log2(Gamma)-span-log2(B)-log2(z_L). (P12)

This equivalence is bookkeeping for the constrained family, not a
weaker keystone claim. Merely using the guaranteed precision and the
triangle height bound discards Eextra, g_odd and Gamma and yields only a
lower bound tending to zero under DIV. That proves the inadequacy of that
estimate; it does not prove that the actual Q tends to zero. The new
occurrence theorem supplies none of the compensating gains in (P12).

## Quantitative input still needed

A small coefficient matrix together with a prime-adic boundary mismatch is a
possible way to separate every small genuine vector from the source-zero
submodule. It succeeds for some prescribed macro grammars, but general H2
supplies neither a common macro slope, a zero-one normalization at unchanged
original price, nor such a mismatch. L4331 realizes unbounded residuals at
fixed shallow depth. The complete fifteen-case zero-module comparison above
is the first test of this mechanism on the actual exit dictionary. The
necessary asymptotic separation with both primitive coordinates remains open.
This is a proposed quantitative input, not a premise supplied by a grammar
result or by qualitative nonvanishing.
