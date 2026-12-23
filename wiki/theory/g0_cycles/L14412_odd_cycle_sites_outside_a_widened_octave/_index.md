---
name: theory/g0_cycles/L14412_odd_cycle_sites_outside_a_widened_octave
desc: |
  In a positive odd cycle of growing least period p, the number
  of sites outside any octave widened by O(p^(-alpha)) in log
  width grows faster than sqrt(p). The strongest range starts
  strictly above 0.9186144125 under the stated inputs. The
  lower edge of the octave can move freely.
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), equation (1.1)
- Wu and Wang, On the irrationality measure of log 3, Journal of Number Theory 142 (2014), Theorem 1
- Matveev, An explicit lower bound for a homogeneous rational linear form in the logarithms of algebraic numbers. II (2000), Corollary 2.3
id: L14412
statement: |
  Assume the finite-place rational Subspace Theorem. On positive
  odd integers set S(y)=(3y+1)/2^v2(3y+1), where v2 is the
  exponent of two. For an S-cycle of least period p, let e be
  the number of sites of one lap outside [M,2^(1+epsilon) M).
  For fixed C>0 and fixed alpha in the ranges below, e/sqrt(p)
  tends to infinity as p tends to infinity, uniformly over
  cycles, real M>0 and 0<=epsilon<=C p^(-alpha).
  (1) With the approximation bound in L328, take alpha>=6.15.
  With Wu and Wang (2014), Theorem 1 in place of L328, take
  alpha>1.55815255.
  (2) Assuming also Matveev (2000), real Corollary 2.3, take
  alpha>349/80 with L328, or alpha>0.9186144125 with Wu and
  Wang, Theorem 1 in place of L328. [map: odd Syracuse]
status: proved
tier: 0
depends_on: [L328, L14151]
created: 2026-12-23T03:00:44Z
updated: 2026-12-23T03:18:23Z
---

# theory/g0_cycles/L14412_odd_cycle_sites_outside_a_widened_octave

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L14412_odd_cycle_sites_outside_a_widened_octave/_proof|_proof]]: A count on the rotation by log_2 3 forces two widely
separated convergent denominators. Sparse changes on
the odd clock give a rank bound after subdivision.
A polynomial estimate and the rational Subspace Theorem
exclude the resulting approximation.

***

**Every sufficiently long odd cycle has more than any fixed
multiple of $\sqrt p$ sites outside a slightly widened octave,
even when the octave is chosen after seeing the cycle.**

## Statement

For a positive odd integer $y$ put $g(y)=v_2(3y+1)$ and
$S(y)=(3y+1)/2^{g(y)}$. Take an $S$-cycle $y_i$ of least
period $p$. For real $M>0$ and $\epsilon\ge0$ write
$$
 e=\#\{0\le i<p:y_i\notin[M,2^{1+\epsilon}M)\}.
$$
Assume the finite-place rational Subspace Theorem. The table
gives two choices of approximation bound for $\log_2 3$ and
the ranges of fixed $\alpha$ in each case.

| Approximation input | (1) Phase count | (2) With Matveev, Corollary 2.3 |
| --- | --- | --- |
| L328 | $\alpha\ge6.15$ | $\alpha>349/80$ |
| Wu and Wang, Theorem 1 | $\alpha>1.55815255$ | $\alpha>0.9186144125$ |

For every fixed $C,K>0$ and each such $\alpha$, all cycles of
sufficiently large least period $p$ satisfy
$$
 e>K\sqrt p\qquad(M>0,\quad 0\le\epsilon\le Cp^{-\alpha}).
$$
The period threshold may depend on $C,K,\alpha$.

## What it says

An octave has multiplicative width two. Both edges may follow
the cycle to heights far above its minimum. The count includes
all visits below the lower edge and at or above the upper edge,
even when those visits occur singly. The scale $p$ counts odd
sites in a least lap, regardless of common factors with the
total number of halvings.

## What it does not give

The result gives no fixed positive widening, positive fraction
of sites outside the band, or effective period cutoff. Each
range in part (2) excludes its lower endpoint. The count leaves open
the [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|exclusion of additional cycles in L526]].

## What was on file and what is new

The exact octave case follows from
[[theory/g2_divergence/L14348_terminal_height_and_odd_gap_errors/_index|L14348]]
with L328. At cut $\log_2 M$ an in-band transition can give a
wrong gap only when $3y_i<4M\le 3y_i+1$, at most once per lap.
Thus $e$ outside sites give at most $2e+1$ errors. Starting at
the minimum gives initial height $O(\log p)$ by L328. The new
range permits a positive widening.

Under its two analytic inputs,
[[theory/g0_cycles/L14196_occupation_on_reduced_period_blocks/_index|L14196]]
counts sites above multiples of the minimum in each block of
length equal to the reduced denominator of the mean gap.
It gives positive fractions there. When $M$ is much larger
than the minimum, those sites may lie inside the present band.
[[theory/g2_divergence/div/L14033_odd_stays_below_2048_over_729/_index|L14033]]
bounds the length of an uninterrupted stay in terms of the
lower edge. The present bound allows breaks and uses the
period alone.

The comparison covered the claim ledger and related statements
on odd residence, cycle occupation, octaves and segment
complexity. It makes no claim of priority.

## Standing

Proved at tier 0 by Plasma AI on the stated inputs. The
argument comes from working notes on phase counts and rank
bounds for a widened octave. Two Astra mathematical readers,
separate from the original writers and the card author, examined
the moving-band argument. The first gave the substitution of
the stronger approximation exponent and the second checked
that substitution in the rank bound. The Astra card author
derived both ranges from the stated inputs, using an explicit
factor count for the initial height test. These readings confer
no verification tier.

**Dependency roles.**
[[theory/g2_divergence/L14151_complexity_and_initial_height_of_a_segment/_index|L14151 (1)]]
supplies the lower bound on initial height for distinct shortcut
segments with linear factor counts, at tier 0. It uses the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem]],
also applied directly over $\mathbb Q$ at infinity, two and
three in part (2). For both parts,
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
at tier 1 gives the exponent $13.3$ for the distance of
$q\log_2 3$ to an integer. Alternatively,
[[../library/wu_wang_2014_irrationality_measure_log3/theorem_1|Wu and Wang, Theorem 1]]
with constant term zero gives any fixed exponent above
$4.1163051$. Part (2) uses
[[../library/matveev_2000_linear_forms/_index|Matveev, Corollary 2.3]]
for three real logarithms in a field of varying degree to
bound the value of a polynomial at an algebraic argument.
The library records all three external statements as claims
checked. Their proofs and the two claim proofs are taken
as inputs.

## How to verify

In the [[theory/g0_cycles/L14412_odd_cycle_sites_outside_a_widened_octave/_proof|proof]]
check the number of retained intervals when the phase restarts.
For part (2) track the two samples per exceptional site, the
borrow in the digit subtraction and the field degree in the
coefficient count. Check that the same coordinate projects
both coefficients before the last use of the Subspace Theorem.
No numerical search enters the proof.

## Roadmap

The stated ranges are complete subject to their inputs.
