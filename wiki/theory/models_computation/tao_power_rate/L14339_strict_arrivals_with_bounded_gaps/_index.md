---
name: theory/models_computation/tao_power_rate/L14339_strict_arrivals_with_bounded_gaps
desc: |
  For a fixed cap of at least six on every odd return time,
  the minimum number of strict arrivals from a multiplicative
  interval has an exact power exponent. The upper estimate
  allows the target to vary.
tags: []
sources: []
id: L14339
statement: |
  On positive integers let T(2v)=v and T(2v+1)=3v+2. Call a
  positive odd integer prime to three a unit. Fix an integer
  G>=6 and a real w>1. For R>1 and each unit y count distinct
  units x in [Ry,wRy] for which some integer 1<=h<=6 log_2 R
  satisfies T^h x=y, T^i x>2^((h-i)/128)y for all 0<=i<h and
  v_2(3T^i x+1)<=G at every odd T^i x with 0<=i<h. Write
  A(y,R) for the count. Let sigma be the unique root in (0,1)
  of sum_(g=1)^G (3/2^g)^sigma=3. Then as R tends to infinity,
  R^(sigma-o(1)) <= min_y A(y,R) = O_(G,w)(R^sigma).
  In particular log(min_y A(y,R))/log R tends to sigma.
  The upper bound is for the minimum over targets.
  [map: odd returns of shortcut T]
status: proved
tier: 0
depends_on: [L13847]
created: 2026-12-23T00:45:26Z
updated: 2026-12-23T01:03:31Z
---

# theory/models_computation/tao_power_rate/L14339_strict_arrivals_with_bounded_gaps

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14339_strict_arrivals_with_bounded_gaps/_proof|_proof]]: Control the conditional entropy of ternary digits for a
truncated geometric law. Transfer typical lists of inverse
words to every target, adjust the duration in blocks of six
and average over target classes for the upper bound.

[[theory/models_computation/tao_power_rate/L14339_strict_arrivals_with_bounded_gaps/evidence/_index|evidence/]]: Check strict parameter bounds and the five durations of a
six-gap completion on every unit class modulo 2187.

***

**A fixed bound on every gap gives a sharp power law for the
fewest strict arrivals at an odd target prime to three.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers and binary
logarithms. Call a positive integer coprime to six a unit. Fix
an integer $G\ge6$ and a real $w>1$. Let $\sigma\in(0,1)$ solve
$$
                \sum_{g=1}^G (3/2^g)^\sigma=3.
$$
For $R>1$ and a unit $y$, let $A(y,R)$ count distinct units
$x\in[Ry,wRy]$ reaching $y$ at an integer time
$1\le h\le6\log R$ with
$$
  T^i x>2^{(h-i)/128}y\quad(0\le i<h),\qquad
  v_2(3T^i x+1)\le G\quad(0\le i<h,\ T^i x\text{ odd}).
$$
Then
$$
 R^{\sigma-o(1)}\le \min_y A(y,R)\ll_{G,w} R^\sigma
                  \qquad(R\longrightarrow\infty).
$$

## What it says

The lower bound holds at every unit, even for intervals of
arbitrarily small fixed relative width. The strict inequality
makes the visit the first one at $y$. Each odd return takes at
most $G$ shortcut steps, including the returns used to adjust
the duration. At $G=6$ the exponent lies between $0.935$ and
$0.936$.

## What it does not give

The target giving the upper bound may change with $R$. The
argument gives neither a matching upper estimate at a specified
target nor a count for a cutoff below six.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13848_strict_arrivals_at_a_prescribed_duration/_index|L13848]]
states a minimum at prescribed duration with unrestricted gaps
under the finite-place rational Subspace Theorem.
[[theory/models_computation/tao_power_rate/L14048_geometric_gaps_by_entropy/_index|L14048]]
compares ternary digit errors for a geometric law on all positive
gaps. Here a truncated law gives enough inverse words and a
six-gap calculation supplies the final adjustment inside the
same alphabet.
[[theory/models_computation/tao_power_rate/L14147_uniform_counts_of_strict_first_arrivals/_index|L14147]]
gives uniform strict counts near twice the odd count without a
cap on each return.
[[theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks/_index|L14301]]
bounds norms for concatenations with fixed counts per block.
Such upper bounds alone do not give a list of admissible words
at every target.

**The search behind "new".** A search on 2026-12-23 covered the
ledger, theory, research and library pages for strict arrivals,
bounded gaps, gap caps, halving counts, L13847, L13848 and L14048.
The comparison concerns these results. No outside literature
search was made.

## Standing

Author-recorded at tier 0. The statement and argument come from
working notes on bounded inverse gaps. Two Astra readers independent
of the writer and the card author examined the argument separately.
They checked the entropy transfer and the exact duration adjustment.
The card author derived the argument below and checked the finite
bounds. No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13847_entropy_weights_on_inverse_words/_index|L13847]]
is used at tier 0 with entropy weight one. For each fixed list of
permitted blocks it transfers the lower bound on the limiting mean
score to the limiting minimum. Its proof is taken as given. The
digit estimates and the bounded adjustments are proved here.

## How to verify

Read the [[theory/models_computation/tao_power_rate/L14339_strict_arrivals_with_bounded_gaps/_proof|proof]]
with the [[theory/models_computation/tao_power_rate/L14339_strict_arrivals_with_bounded_gaps/evidence/_index|finite checks]]
for Sections 1 and 5. Check that the additional trit tests the unit
at the far end, that the block length stays fixed in the transfer
and that every intermediate doubling preserves strictness. For
the upper estimate average over one common modulus.

## Roadmap

The minimum exponent is determined. Controlling the count at one
fixed unit would require an upper bound that keeps that unit.
