---
name: theory/models_computation/tao_power_rate/L14448_unweighted_ternary_quotient_densities
desc: |
  Fix the odd numerator root of a ternary quotient. Uniformly
  over odd denominator roots y divisible by three, replacing
  their inverse gaps by independent gaps costs at most a
  constant times p^(3/2)/sqrt(ln y) in L^p. Starts visiting
  five and starts missing five approach the same family.
tags: []
sources: []
id: L14448
statement: |
  Take the pointwise real density f of L13786. From a positive
  odd integer v follow inverse steps from u to u'=(2^g u-1)/3>0
  with probabilities f(u')/(3f(u)), g>=1 integral. Write
  H_i for the partial sums of the gaps, Z=sum_(i>=1)
  3^(i-1)2^(-H_i) in Z_3 and D_v=v-Z. Let Z_* use independent
  gaps with probabilities 3/4^g instead. Fix a positive odd
  integer x. For positive odd y divisible by three and a in
  3 Z_3, the quotients D_x/D_y and D_x/(a-Z_*) with independent
  samples have densities F_y and F^*_a for additive Haar
  probability on Z_3. Uniformly in y,a, for 2<=p<infinity
  either density F has norm O_x(p), and for any A>0 and
  integer m>=p the L^p error of its averages modulo 3^m
  is O_(A,x)(m exp(-c m/p)+m^(-A)) for an absolute c>0.
  The L^p distance of F_y from F^*_y is O_x(p^(3/2)/sqrt(ln y)).
  Sample y uniformly among such y<=Y conditioned on visiting x
  or conditioned on missing x, for an event of probability
  at least beta>0. There is one coupling to Haar probability
  on 3 Z_3 with expected L^p distance of F_y from F^*_a
  O_(x,beta)(p^(3/2)/sqrt(ln Y)) simultaneously for every
  2<=p<infinity. If 3 does not divide x then visits have
  positive lower probability, as do misses if any positive
  integer misses x. Both hold at five. Visits include time
  zero for T(2u)=u, T(2u+1)=3u+2. [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13786, L13795, L13897]
created: 2026-12-23T03:11:26Z
updated: 2026-12-23T03:18:23Z
---

# theory/models_computation/tao_power_rate/L14448_unweighted_ternary_quotient_densities

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14448_unweighted_ternary_quotient_densities/_proof|_proof]]: Count short gap lists between small numerator states. Split
the denominator word in two and estimate the character sums
uniformly over its real starting point. Center the weight
of the total duration and couple the initial ternary digits.

***

**The conditional law at a large denominator root can be
replaced in the quotient by independent gaps, with a uniform
error for the entire density.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. A visit
includes time zero. For positive integer gaps $g_i$ put
$$
 H_i=\sum_{j=1}^i g_j,\qquad
 Z=\sum_{i\ge1}3^{i-1}2^{-H_i}\quad\text{in }\mathbb Z_3 .
$$
Write $f$ for the left-continuous density in L13786 of the
**real** series with independent gaps of mass $2^{-g}$.
Extend it by zero on nonpositive arguments.

From a positive odd integer $v$ start at $u=v$ and choose
successive inverse gaps with probabilities
$$
 \Pr(g\mid u)=\frac{f(u')}{3f(u)},\qquad
 u'=\frac{2^g u-1}{3},\qquad g=1,2,\ldots .
$$
Move to $u'$ after the choice. Put $D_v=v-Z$ for these gaps.
Let $Z_*$ use independent gaps of mass $3/4^g$.

Fix a positive odd integer $x$. For positive odd integers $y$
divisible by three and $a\in3\mathbb Z_3$, use independent
samples in each quotient
$$
                 \frac{D_x}{D_y},\qquad \frac{D_x}{a-Z_*}.
$$
Both denominators are ternary units. The respective laws have
densities $F_y,F^*_a$ for additive Haar probability on
$\mathbb Z_3$. For either $F$ let $\mathcal E_m F$ denote its averages on
residue classes modulo $3^m$. Uniformly in $y,a$, for
$2\le p<\infty$,
$$
 \|F\|_p\ll_x p,\qquad
 \|F-\mathcal E_m F\|_p\ll_{A,x} m e^{-cm/p}+m^{-A}
 \quad(m\ge p,\ A>0) .                                      \tag{1}
$$
Here $m$ is an integer and $c>0$ is absolute. With the same
translation $y$ in both denominators,
$$
              \|F_y-F^*_y\|_p\ll_x
                       \frac{p^{3/2}}{\sqrt{\ln y}}.           \tag{2}
$$

Take $y$ uniform among the odd multiples of three in $[1,Y]$.
Condition on visiting $x$ or on missing $x$, provided the
chosen event has probability at least $\beta>0$. There is a
coupling of this conditional sample with $a$ of Haar probability
on $3\mathbb Z_3$ such that
$$
       \mathbb E\|F_y-F^*_a\|_p\ll_{x,\beta}
                      \frac{p^{3/2}}{\sqrt{\ln Y}}
       \qquad (2\le p<\infty).                                \tag{3}
$$
The coupling is the same for every $p$. For $3\nmid x$ the
visit probability has positive lower limit. The miss probability
also has positive lower limit if any positive integer misses
$x$. This applies to both outcomes at five.

## What it says

The comparison in (2) has no factor $f(y)$ on the left.
In particular if $y$ grows in the reals and tends to $a$
in the ternary integers, $F_y$ tends to $F^*_a$ in every fixed
finite $L^p$, $p\ge1$. Indeed the independent histograms agree
at each fixed precision eventually, so (1) gives continuity
in $a$. This family is compact in the topology of all finite
norms by compactness of $3\mathbb Z_3$ and monotonicity in $p$.
Every member arises in this way since arbitrarily large odd
integers can match any finite prefix of $a$. For $3\nmid x$
one can even prescribe visits, or misses if any exist. Use
the two targets at the end of the proof and L13795 in the
prescribed class, taking the height large after fixing each
precision.

When both outcomes have positive lower probability, use the
same $a$ in (3) and sample the two roots conditionally on it.
For $p=o(\sqrt{\ln Y})$, $p\ge2$, the expected distance of
the two densities divided by $\sqrt p$ tends to zero. The
same holds for the absolute difference of their normalized
norms. At one the assertion for two populations requires a
miss.

## What it does not give

The metric comparison gives no total variation estimate for
the distributions of the scalar norms. It gives no lower
bound forcing a fixed integer to visit one as $p$ tends to
infinity.

## What was on file and what is new

The ledger search for multiplicative characters, quotient
laws and offset densities gives
[[theory/models_computation/tao_power_rate/L1166_multiplicative_character_bound/_index|the split into two gap lists in L1166]]
and
[[theory/models_computation/tao_power_rate/L13759_quadratic_multiplicative_syracuse_decay_and_dirichlet_balance/_index|the exponential estimate in L13759(a1)]]
for independent gaps of mass $2^{-g}$. L13786 gives the
real density for that gap law. Here the second list
can depend on the real state after the first. The proof
estimates the resulting character sums at each root and
compares the full densities before averaging over roots.
The residue estimate in L13897 then permits conditioning the
sample on an eventual visit.

## Standing

Proved, tier 0. The argument comes from working notes on
inverse gap laws and ternary quotients. Separate Astra readings
of the notes covered the character estimates, the short lists
of gaps and conditioning on visits. The readings preceded this
writeup. Independence from the original writers is unspecified.
The [proof](_proof.md) derives the estimates here from the three
stated inputs, whose proofs are taken as given. No independent
verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]]
gives the pointwise fixed density, its quadratic bounds and
uniform approximation from a smooth initial density.
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897(2)]]
separates a progression index from the shortcut endpoint for
the population coupling.
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]]
gives the positive lower probabilities in a specified ternary
class. All three inputs are used at tier 0.

## How to verify

Check the mesh after removing the valuation of a quotient
cell, the common stopping rule for nearby real arguments and
the duration bound after crossing a small state. In the
Fourier estimates check that all characters use one measure
and that both adjacent precisions use its projections. In
the signed comparison retain the factor $1/\sqrt{\ln y}$
also on exceptional totals.

## Roadmap

The estimates compare the two laws at the stated orders.
Separating a fixed miss from a visit by a bound valid beyond
this range remains open here.
