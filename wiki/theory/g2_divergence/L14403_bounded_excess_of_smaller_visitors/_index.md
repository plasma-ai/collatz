---
name: theory/g2_divergence/L14403_bounded_excess_of_smaller_visitors
desc: |
  On words built from 1, 110 and 111010, a smaller visitor to
  the trajectory of a multiple of 3^M needs at least M+1 extra
  odd departures. Bounded excess above M at arbitrarily large M
  detects a fixed escaping integer. A constrained affine merger
  gives the converse with explicit time and size bounds.
tags: []
sources: []
id: L14403
statement: |
  Use T(2v)=v, T(2v+1)=3v+2 on positive integers, with J_t
  counting odd departures in the first t steps. Call a word
  allowed if it is a concatenation of 1, 110 and 111010.
  For integer M>=1 consider integers 0<z<x with 3^M dividing x,
  integers t>=1 and s>=0, first t departure bits of x allowed
  and T^s z=T^t x. Always s>t and g=J_s(z)-J_t(x)-M>=1.
  Let m_M be the minimum g, using infinity for an empty set.
  For c=11 or 15 let m_M(c) be the same minimum restricted to
  v_3(x)=M, t=cM, s<=(c+2)M, x<=2^((c+2)M).
  Some positive integer has orbit tending to infinity iff m_M
  is bounded along an unbounded sequence of M, iff m_M(c) is
  bounded for all sufficiently large M for either specified
  choice of c. In the escape case one fixed g works for both
  choices at every sufficiently large M with separate witnesses.
  For integers e>=8 and D with 9/8<=(D+1)/3^e<9/4 there is an
  allowed word of length l<=(75/4)e+154 such that every positive
  realization X and Y=3^e X+D satisfy T^l X=T^l Y and
  J_l(X)-J_l(Y)=e. [map: shortcut T]
status: proved
tier: 0
depends_on: [L6000]
created: 2026-12-23T03:00:42Z
updated: 2026-12-23T05:28:36Z
---

# theory/g2_divergence/L14403_bounded_excess_of_smaller_visitors

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14403_bounded_excess_of_smaller_visitors/_proof|_proof]]: Compare remaining odd counts on an aligned suffix. Cut the
visitor before its last M+e odd departures up to the alignment.
In the converse a restricted affine merger turns a fixed escape
into two positive paths with prescribed clock bounds.

[[theory/g2_divergence/L14403_bounded_excess_of_smaller_visitors/evidence/_index|evidence/]]: Construct all three finite tables for the restricted merger.
Full mode replays the 65,227 base words on positive integer pairs.

***

**A fixed escape exists exactly when smaller visitors can keep
their extra odd count within a constant of the prescribed
power of three at arbitrarily large exponents.**

## Statement

Let $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers. A departure
bit is the parity of the site before the step. Write $J_t(x)$
for the number of ones among the first $t$ bits from $x$.
Allow all concatenations of $1,110,111010$.

For integer $M\ge1$ take integers $0<z<x$, $t\ge1$ and $s\ge0$
such that $3^M\mid x$, the first $t$ bits from $x$ are allowed
and $T^s z=T^t x$. Then
$$
             s>t,\qquad g=J_s(z)-J_t(x)-M\ge1.
$$
Minimize $g$ over these choices to get $m_M$, with empty minimum
$+\infty$. For $c\in\{11,15\}$ write $m_M(c)$ for the minimum
with the additional restrictions
$$
 v_3(x)=M,\quad t=cM,\quad s\le(c+2)M,\quad x\le2^{(c+2)M}.
$$

For each such $c$ the following are equivalent.

1. Some fixed positive integer $b$ satisfies $T^h b\to\infty$.
2. $m_M$ is bounded along an unbounded sequence of $M$.
3. $m_M(c)$ is bounded for all sufficiently large $M$.

In the first case one fixed $g$ is attained for both choices
of $c$ at every sufficiently large $M$, with separate witnesses.

**Constrained affine merger.** For any integers $e\ge8,D$ with
$9/8\le(D+1)/3^e<9/4$ there is an allowed word of length
$l\le(75/4)e+154$ such that for every positive $X$ realizing
that word, $Y=3^e X+D$ satisfies
$$
              T^l X=T^l Y,\qquad J_l(X)-J_l(Y)=e .
$$

## What it says

The two arrival dates $t,s$ count shortcut steps. The excess
compares odd departures, so it does not measure $s-t$.
Each finite test allows the reference start $x$, the smaller
visitor $z$ and the word to change with $M$. A uniform excess
bound on any unbounded sequence projects to one fixed positive
start with bounded corrected size at arbitrarily late dates.
The reverse construction uses the merger on two paths aligned
for the last $t$ steps of the visitor.

## What it does not give

No first meeting is required on either path. The construction
chooses a residue class of reference starts and gives no
prescribed word for a fixed start. The result neither proves
that the minima grow nor excludes a second positive cycle.

## What was on file and what is new

[[theory/g2_divergence/L14042_ternary_displacements_at_short_clocks/_index|L14042]]
detects escape through the zero ternary displacement at a short
clock. [[theory/models_computation/source_elimination/L5518_constructive_affine_corridors/_index|L5518]]
merges compact affine pairs with free choice of reference bits.
[[theory/models_computation/pair_trace/L6038_dense_word_geodesics/_index|L6038]]
and [[theory/models_computation/pair_trace/L6039_variable_dense_relaxed_tightness/_index|L6039]]
control incoming multipliers for words with at least two ones
in each completed run, with the ternary coordinate prescribed
separately. Here the merger preserves a run restriction that
forces a lower bound for every smaller visitor. The two words
lift simultaneously to positive integers with bounded excess
under the stated deadlines.

**The search behind "new".** The ledger, research and theory
pages and library cards were searched on 2026-12-23 for
“bounded odd excess”, “odd-count excess”, “excess odd steps”,
“compact affine pair”, “variable dense word”, “ternary displacement”,
$111010$ with smaller visitors and the difference $J_s-J_t-M$.
The comparison is internal. No literature search was made.

## Standing

Proved at tier 0. The argument comes from working notes on
smaller visitors and constrained mergers. Separate Astra readers
checked the run comparison, the finite recursions and the
shorter deadlines before this writeup. No independence from
the authors of the notes is assumed. The [proof](_proof.md)
derives both implications and the length estimate, with a
fresh integer replay of the three finite tables.

**Dependency roles.**
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000]]
at tier 0 supplies the uniform bound for the logarithmic
correction on distinct positive prefixes in §4. Its estimate
is taken as input. The projection in §§1 and 2 and the
merger in §3 do not use it.

## How to verify

Check the last negative remaining count on a suffix, then
the two different subtractions at the visitor cuts. In the
merger check that one bit covers every enclosed successor
and that the exceptional residue leaves the interval of
valuations at least five within the stated budget.
From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L14403_bounded_excess_of_smaller_visitors/evidence/main.py
~~~

The [[theory/g2_divergence/L14403_bounded_excess_of_smaller_visitors/evidence/_index|finite checks]]
cover the tables, the actual base words and the exponent
margin. The argument for unbounded $M$ is on paper.

## Roadmap

To exclude escape it would suffice to show
$$
 \limsup_{M\to\infty} m_M(11)=+\infty.
$$
This requires an estimate uniform over all the permitted
words and positive lifts at the same $M$.
