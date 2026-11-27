---
name: theory/g2_divergence/L4700_square_band_seed_irrationality/canonical_period
title: Whole-period proof for the canonical square-band tape
desc: An alternative proof for the constant-choice subfamily uses the first mismatch with a whole-stage periodic continuation and pays the entire original prefix.
tags: []
sources: []
created: 2026-10-28T13:51:21Z
updated: 2026-10-28T13:51:21Z
---

# Whole-period proof for the canonical square-band tape

***

This is an alternative author-recorded argument for a proper subfamily of
[[theory/g2_divergence/L4700_square_band_seed_irrationality/_index|L4700]].
The main proof already covers arbitrary independent middle swaps. Here
every stage uses the middle order `(D+1,D+2)`. The simplification exposes
which repetition and height inputs a general actual-source argument would
need; H2 has not been shown to supply them.

## A nonzero original-source form

At stage j=m^2, put D=m+8 and R=2m+1. The entire stage word W_D repeats
R times before the depth increases. Write its affine data as

$$p x+c=qT_{W_D}(x),\qquad p=3^o,\quad q=2^\ell,\quad o=6D+8.$$

The padding rule gives `4/3<=p/q<256/3` and
`ell=7D+13+e_D>=7m+71`. Let the original prefix have data (t,O,B), so
`2^t x=3^O alpha+B` at the one two-adic source alpha. Set

$$\Delta=p-q,\qquad A=\Delta3^O,\qquad C=\Delta B+2^t c. \tag{1}$$

The periodic continuation W_D repeated forever has source `-c/Delta`.
The actual tail first disagrees with it after R full words and D further
odd bits: the next first deep run has length D+1. Compatible source
residues preserve this first disagreement valuation. Indeed the
next-bit law gives opposite new residue bits at the first unequal tape
bit. Since Delta and 3^O are odd, (1) consequently satisfies

$$v_2(A\alpha+C)=M=t+R\ell+D<\infty. \tag{2}$$

Thus nonvanishing is supplied by an actual first mismatch, not by the
small size of a real approximation.

## Height with the prefix paid

For any binary prefix write `P_t=3^O/2^t` and `S_t=B/3^O`. Within a
stage every partial multiplier is at least its stage-start value; each
whole stage expands by at least 4/3. The stage at index j has at most
56+6j odd bits, each contributing at most one third of the reciprocal
stage-start multiplier. Therefore

$$S_\infty\le\frac13\sum_{j\ge0}(56+6j)(3/4)^j=\frac{296}{3}.$$

All coefficients in (1) are positive. Their raw height H=A+C satisfies

$$
\frac{H}{3^{O+o}}
=(1-q/p)(1+S_t)+(S_{t+\ell}-S_t)
<1+S_{t+\ell}<100. \tag{3}
$$

There are m^2 earlier stages and `log_2(p/q)<7`, so
`log_2 P_t<7m^2`. Combining (2)--(3) gives

$$
\begin{aligned}
M-\log_2H
&>(R-1)\ell+D-7m^2-14\\
&\ge7m^2+143m-6\longrightarrow+\infty. \tag{4}
\end{aligned}
$$

No reduction by a favorable common divisor is needed. If alpha=u/v were
rational in the two-adic integers, take v positive and odd. Then
`Au+Cv` is a nonzero integer, has binary valuation M, and has absolute
value at most `max(|u|,v)H`. This contradicts (4) for that fixed u,v.
The canonical source is irrational.

## Relation to determinants and the general supplier

For two repeated stages the sampled partial sums are
`x, x+c/p, x+c/p+(q/p)(c/p)`. Their second-order Hankel determinant is

$$-\frac{c}{p^2}\bigl((p-q)x+c\bigr).$$

Thus sampling at the whole-stage odd count recovers exactly the closure
form (1). An adjacent sample can recover only a much shorter period.

More generally, suppose an actual divergent source supplies an expanding
word of length ell and o odd bits, with first mismatch from its periodic
continuation at `R ell+d`. The same proof gives raw surplus greater than

$$R\ell+d-\log_2P_t-o\log_2 3-\log_2(1+S_\infty). \tag{5}$$

Cofinal unbounded surplus would exclude the one rational source. The
missing input is a supply of such words, or equally effective
nonperiodic forms, on the actual H2 history. Equation (5) supplies no
repetition theorem. The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/variable_forms|variable-form construction]]
retains the nonperiodic alternative and its source-zero condition.

## Controls and exact finite checks

Replacing the offset +1 by -1 negates B and c and preserves the absolute
height estimate for this aperiodic tape. Signed cycles have zero closure
form for their own period and survive. For multiplier five on these same
words, the original prefix cost acquires
`O log_2(5/3)`, of order m^3; the band precision has order m^2. The
ternary estimate does not exclude quinary divergence.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/evidence/_index|portable finite checks]]
verify the first mismatch, exact valuation, determinant identity and raw
bound for m=1,2,3,4,6,8,12. For example, the raw surpluses are about
192.264, 945.806 and 4266.428 at m=1,4,12. These are labels for exact
integer forms; the infinite conclusion follows from (4). Signed cycles
through 5 and 17 are checked separately.
