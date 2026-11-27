---
name: theory/models_computation/burst_compression/L9971_repeated_complementary_macro_exclusion/_proof
title: "Long repeated or complementary macro blocks exclude a fixed positive source: proof"
desc: "Exact argument, controls, and scope of the stated proposition."
tags: []
sources: []
created: 2026-10-29T01:00:00Z
updated: 2026-10-29T01:00:00Z
---

# Long repeated or complementary macro blocks exclude a fixed positive source: proof

***

Put $D_0=P-Q$, $\rho=P/Q$, and $e_* =\max(e_0,e_1)$.
For two equal blocks define

$$W_r=D_0(\zeta_{j+r}-\zeta_{j+m+r}).$$

For complementary blocks define instead

$$W_r=D_0(\zeta_{j+r}+\zeta_{j+m+r})+e_0+e_1.$$

In either case, substituting the recurrence gives
$QW_{r+1}=PW_r$ for $0\le r<m$. In the complementary case the
additional constant cancels because $Q-P=-D_0$.
Integrality and $\gcd(P,Q)=1$ imply $Q^m\mid W_0$.

Every positive state strictly increases. Hence $W_0<0$ for equal halves
and $W_0>0$ for complementary halves. In particular it cannot vanish.
The elementary geometric recurrence bound is

$$\zeta_l\le\rho^l(\zeta_0+e_*/D_0).$$

Using it in either definition of $W_0$ gives

$$0<|W_0|\le(2D_0\zeta_0+4e_*)\rho^{j+m}.$$

The stated logarithmic condition contradicts the divisibility for all
sufficiently large selected lengths. The constant involves the same
$\zeta_0$ throughout; the entire initial segment of length $j$ has been
charged. A family of varying positive seeds does not prove this result.

## Literal grammars and controls

For a shortcut block with $r$ odd steps and length $l$, compute
$2^l x'=p^r x+c$. The positive change of coordinates
$\zeta=(p-2)x+1$ gives deposit $e=(p-2)c+2^l-p^r$.
Direct integer composition gives:

| Grammar | Blocks | $P,Q$ for $p=3$ | Deposits for $p=3$ | $P,Q$ for $p=5$ | Deposits for $p=5$ |
| --- | --- | --- | --- | --- | --- |
| GE3 | 110, 101 | 9, 8 | 4, 6 | 25, 8 | 4, 10 |
| GE11 | 11110111000, 11110110100 | 2187, 2048 | 2224, 2352 | 78125, 2048 | 3792, 4176 |
| GE_bin | 1101110, 1110110 | 243, 128 | 172, 136 | 3125, 128 | 564, 264 |

All six cases have positive deposits and $Q<P<Q^2$. In the fixed
Thue--Morse tape, the first two blocks of length $2^k$ are complementary,
since $\operatorname{popcount}(r+2^k)=1+\operatorname{popcount}(r)$
for $0\le r<2^k$. Taking $j=0$ proves the asserted special case.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/boundary_lifts/evidence/_index|the exact executable witnesses]] checks all literal deposits and 36 exact finite-prefix
examples, with integrality and original height. Those finite seeds vary
with the length; only the proof above establishes the fixed-source claim.
The quinary scope is explicitly restricted to these tapes. General
quinary divergence and the retained native cycles are not contradicted.
Arbitrary GE3, GE11 and GE_bin tapes remain open.
