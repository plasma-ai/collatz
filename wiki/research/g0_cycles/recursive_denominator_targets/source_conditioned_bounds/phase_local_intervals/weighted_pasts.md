---
name: research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/weighted_pasts
desc: "Nonbinary past packing by exponent mass, with exact failures of near-minimum localization."
tags: []
sources: []
created: 2026-10-29T17:03:17Z
updated: 2026-10-29T17:34:41Z
---

# research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/weighted_pasts

This is an author-recorded supporting argument for the
[[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/_index|nonbinary source gap]].
It replaces a bounded-alphabet count with a count by exponent sum.
It gives a range lower bound; a complementary ordinary-source upper
bound or a uniform useful-pair selection remains missing.

[[theory/g0_cycles/L12771_weighted_cyclic_past_packing/_index|L12771 states the mass-weighted width bound]],
while [[theory/g0_cycles/L12772_weighted_past_localization_failure/_index|L12772 states the exact failures of near-minimum localization]].

## Positive unit input

Exact iteration of each odd start $1,3,\ldots,31$ reaches one. Thus
every hypothetical nontrivial positive ordinary cycle has minimum at
least 33. Multiplying its complete rows gives

$$
2^A=\prod_{i=0}^{K-1}(3+1/X_i)
\le(100/33)^K<2^{8K/5}.
$$

The strict comparison is the integer inequality
$100^5=10000000000<2^8\cdot33^5=10018660608$.
Therefore $A/K<8/5$, without a bound on individual exponents.
This step uses positive unit three and the actual integer minimum;
it is not available by arbitrarily rescaling a rational source.

## Count and spacing

More generally take a primitive odd integer cycle of
$X\mapsto(3X+c)/2^{v_2(3X+c)}$, with positive exponents and
$A/K\le8/5$. Put $W=\max X_i-\min X_i$ and $L=8r$, $r\ge1$.
The sum of the masses of its $K$ cyclic pasts of length $L$ is $LA$.
At most $64K/65$ of these pasts can have mass greater than $13r$,
by the average bound. At least $K/65$ have mass at most $13r$.
There are exactly

$$P_r=\binom{13r}{8r}$$

positive words of length $8r$ with total at most $13r$, by summing
the composition counts. Two phases with the same past have difference
divisible by $3^L$, by subtracting the composed rows and canceling
their power of two. They are odd, so distinct phases in that class
are separated by $2\cdot3^L$. Primitivity makes the cycle phases
distinct. No assertion that different past words have different
residues is required. Consequently

$$
\frac K{65}\le\binom{13r}{8r}
 \left(1+\left\lfloor\frac W{2\cdot3^{8r}}\right\rfloor\right),
$$

and

$$
W\ge2\cdot3^{8r}\left(\frac K{65\binom{13r}{8r}}-1\right).
$$

The binomial theorem gives $P_r\le B^{8r}$, where

$$
B=\left(\frac{13^{13}}{8^8 5^5}\right)^{1/8}<3,
\qquad 3^8 8^8 5^5-13^{13}=41110250207747>0.
$$

For $K\ge130B^8$, choose the largest $r$ with $B^{8r}\le K/130$.
Then $W\ge2\cdot3^{8r}$ and

$$
W\ge\frac2{3^8}(K/130)^\gamma,\qquad
\gamma=\frac{\log3}{\log B}>1.
$$

Numerically $B\approx2.9526482187$ and
$\gamma\approx1.0146945446$; these approximations decide no
inequality. The exponent is weak, and a minimum bound is not an upper
bound on $W$. No contradiction with an ordinary source follows yet.

## Why the global count cannot simply be moved near the minimum

The
[[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/adaptive_excursions|two-swap complete source]]
has $K=15601$, $A=24727$, $G=1$, and
$260220<\min X_i/c<260221$. At $L=16$, exactly 7949 cyclic pasts
have mass at most 26. Exactly ten phases lie in $[m,2m]$, where
$m=\min X_i$, and none has such a past. Thus the mean exponent bound,
large normalized minimum and global good-past frequency do not force
good-past occupancy in that interval, even on a complete binary source
with the repeated-factor complexity specified in the companion page.

The short word $1^{17}2^{24}$ has $K=41$, $A=65$, $G=1$ and
$174<m/c<175$. It has 22 good length-sixteen pasts, four phases in
$[m,2m]$, and again empty intersection. The minimum follows a
contracting run, whose past mass can be large despite a low global
average. These rational examples refute the unqualified localization
step, not an ordinary-only version.

At length eight the large source has four good pasts in the low band,
but all its fully stripped raw pairs still exceed $35c$. Mere
occupancy also does not supply a repeated class and a useful size
comparison. An adequate replacement must control local multiplicity,
phase width and the complete ordinary-source restrictions together.

The `excursions` section of
[[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/evidence/_index|the evidence entry point]]
checks the exact count and spacing inequality on all 206 retained
sources and 206 retained targets after primitive reduction, plus
$111111324$, at lengths $1,2,4,8,16$ with the corresponding integer
mass threshold. It also reconstructs both localization failures,
the small unit trajectories and both constant inequalities. The
written argument supplies the general result; these 413 inputs are
finite checks only.
