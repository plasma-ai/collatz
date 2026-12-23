---
name: theory/models_computation/tao_power_rate/L14455_recovery_from_large_divisors
desc: |
  A fixed number of divisor reports determines the initial
  odd integer. Each successive odd site reveals any divisor
  whose square is at least one third of the site. The gaps
  are hidden. The fraction is sharp and the bound on the
  number of reports is ineffective.
tags: []
sources:
- J.-H. Evertse, On sums of S-units and linear recurrences, Compositio Math. 53 (1984), p. 227, Corollary 1.
- P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums, J. Théor. Nombres Bordeaux 17 (2005), p. 741, Subspace Theorem.
id: L14455
statement: |
  For positive odd x put S(x)=(3x+1)/2^(v_2(3x+1)), with
  S(1)=1. At odd date i a report is any positive divisor r_i
  of S^i(x) with r_i^2>=c S^i(x). Only the reports in order
  are given. Assume Evertse (1984), Corollary 1, and the
  finite-place rational Subspace Theorem for the recovery
  assertion. At c=1/3 there is an absolute integer N>=1
  such that for every pair of positive odd starts X,Y, if
  the same reports r_0,...,r_(N-1) are legal for both then
  X=Y. The bound is ineffective. Independently of those
  hypotheses, for every real 0<c<1/3 there are distinct
  positive odd starts admitting the same reports forever,
  with both starts reaching one after one odd return.
  [map: positive odd return S]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T04:20:13Z
updated: 2026-12-23T05:28:36Z
---

# theory/models_computation/tao_power_rate/L14455_recovery_from_large_divisors

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14455_recovery_from_large_divisors/_proof|_proof]]: Short steps and a conic obstruction force decay of the
heights. The finite-place rational Subspace Theorem bounds
the dimension of expressions divisible by one report.
A merger shows that the threshold is sharp.

***

**A bounded number of divisor reports determines the initial
odd integer when each divisor squared is at least one third of
the current site, even with all halving counts hidden.**

## Statement

Use the positive odd return
$$
 S(x)=\frac{3x+1}{2^{v_2(3x+1)}},\qquad S(1)=1.
$$
For $c>0$ a report at date $i$ for the positive odd start $X$
is any positive integer $r_i$ such that
$$
                 r_i\mid S^i(X),\qquad r_i^2\ge c S^i(X).
$$
The observer receives the ordered list of reports alone.
In particular the gaps $v_2(3S^i(X)+1)$ are hidden.

**Recovery.** Assume Evertse's Corollary 1 on sums of units and
the finite-place rational Subspace Theorem. At $c=1/3$ there is
an absolute integer $N\ge1$ such that for all positive odd
starts $X,Y$, any list $r_0,\ldots,r_{N-1}$ admissible for
both forces $X=Y$.

**Sharpness.** For every $0<c<1/3$ there exist distinct positive
odd starts $X,Y$ admitting the same infinite list of reports,
with $S(X)=S(Y)=1$. This assertion is elementary.

## What it says

At $c=1/3$ one can start with the finite list of candidates
$r_0u$ for odd $1\le u\le3r_0$. At each subsequent report
advance every remaining candidate by one odd return and
discard those failing either condition. For a genuine record
the list of initial candidates still possible becomes a
singleton by the $N$th report. The same $N$ works for all
choices of divisors, even when the initial integer has no
given size bound.

A common report at date $i$ is possible precisely when
$$
          3\gcd(S^i(X),S^i(Y))^2\ge\max(S^i(X),S^i(Y)).
$$
The greatest common divisor itself works in this case. Thus
one of the first $N$ dates must violate this inequality for
any two distinct positive odd starts.

## What it does not give

The bound is ineffective. The proof provides neither a
numerical cutoff nor the smallest sufficient number of
reports. Recovering the start does not decide whether its
trajectory reaches one. The two ambiguous starts below the
threshold can have the same fate.

## What was on file and what is new

[[theory/g2_divergence/L13893_common_divisors_on_odd_arcs/_index|L13893]]
bounds common divisors across dates on one trajectory. Here
the common divisor is across two trajectories at the same
odd date and may change from one date to the next.
[[theory/g0_cycles/unit_support/L14215_finite_collisions_of_consecutive_fields/_index|L14215]]
bounds collisions of ordered triples of rational square classes.
Sharing a large divisor does not require equal square classes.
[[theory/models_computation/tao_power_rate/L14379_revealing_the_largest_odd_prime/_index|L14379]]
recovers a random start in a given interval with high probability
from successive prime valuations of that start. The present
recovery holds for every start from one divisor per odd site.

Two related reconstruction questions use different observations.
[rStation 281, Theorem 1](https://rstation.ai/problems/collatz/papers/281)
uses the two endpoint classes modulo $n$th powers and the
halving count modulo $n$ for $n\ge3$.
[rStation 376, Section 5](https://rstation.ai/problems/collatz/papers/376)
studies square classes and the parity of the halving count on
segments with distinct sites and a height condition. Here each
report can be any qualifying divisor. All halving counts are
hidden, and sites may repeat.

**The search behind "new".** On 2026-12-23 the ledger, theory,
research, library and article were searched for divisor
reports, large divisors, common factors, recovery from
divisors, hidden gaps, hidden halvings and $3r_i^2\ge x_i$.
The outside search covered Collatz reconstructions, common
divisors and power classes on arXiv and rStation. The
comparison makes no claim of priority.

## Standing

Proved, tier 0. The statement and argument come from the
two working texts described in the
[[research/models_computation/tao_power_rate/recovery_from_large_divisors|report on divisor observations]].
The GPT-6 card author read the first text in full and sections
1 to 3 and 5 to 7 of the second. The author derived the step
inequalities, exclusion of an infinite pair, conic obstruction
by sums of units, reduction to an affine relation, dimension
bounds in the two cases and merger example. The alternative
projective calculation and finite certificate in the first
text were read but are not used or derived here.

The working texts do not specify their writers' models.
Two GPT-6 readers independent of the writers and the card
author checked separate parts. One checked the step bounds,
the short steps and the conic arguments. The other checked
the limiting heights, algebraic reduction and dimension count
on the stated block and step bounds. A separate GPT-6 reader
checked the combined derivation. Independent Opus 5.5 and
Fable 5.2 readers examined the proof with the two shorter
arguments, taking the two named inputs as given. No
independent verification record is filed.

**Dependency roles.** Only recovery uses the two imports.
[[../library/evertse_1984_sums_of_s_units/corollary_1|Evertse's Corollary 1]]
at $S_0=\{2,3\}$, with the source parameters $c=1,d=0$,
bounds the primitive tuples in each fixed length arising from
minimal vanishing subsums. This rules out arbitrarily long
sequences of centers on one conic.
The [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
at infinity and two bounds the dimension of the combinations
divisible by a shared report. The integer vectors need not be
primitive. Each application fixes the dimension at least two,
the independent rational forms at each place and a positive
exponent before taking limits. Both inputs are held at
**claims checked**. Their proofs are taken as given.

## How to verify

In the [proof](_proof.md), check the step with the larger
input having the smaller gap. Check the impossibility of a
further report after three consecutive short steps. In the
conic argument use the same quadratic coefficient in both
coordinate systems. In the affine case check why a proportional
relation gives a nonzero sum at date one, then check the
dimension lost on taking the quotient by its multiples.
For sharpness verify the two odd returns and the inequality
on the initial report.

## Roadmap

The two threshold assertions require no further inputs.
