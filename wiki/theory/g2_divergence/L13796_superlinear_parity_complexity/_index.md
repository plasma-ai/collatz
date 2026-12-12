---
name: theory/g2_divergence/L13796_superlinear_parity_complexity
desc: |
  The number of different parity words of length m divided
  by m tends to infinity on every escaping shortcut orbit.
  There are also square root bounds for finite observations
  and for cycles. The results allow odd denominators.
tags: []
sources: []
id: L13796
statement: |
  For the positive shortcut orbit with odd denominator z, keep
  denominator z and write x_j for the numerator. Write p_N(m)
  for the number of distinct length-m parity words starting
  at 0 through N-1 and p(m) for the count on the whole orbit.
  Use binary logs and beta=log(3)-1. As m tends to infinity
  suppose log z=o(m). For N distinct initial numerators with
  limsup (log x_0)/m<1 and N/m tending to infinity, p_N(m)/m
  tends to infinity. Hence p(m)/m tends to infinity on each
  fixed escaping orbit. In each base b>=2 a fixed orbit has
  automatic parities iff it eventually cycles. For fixed
  0<alpha<=1 and N distinct initial numerators, log x_0=o(m)
  and alpha N<=m<=N give
  p_N(m)>=min(N,(sqrt(m^2+4Nm/beta)-m)/2)-o(N).
  On cycles of least period P with alpha P<=m<=P,
  p(m)>=min(P,sqrt(Pm/beta))-o(P).
  [map: shortcut T on positive rationals of odd denominator]
status: proved
tier: 0
depends_on: []
created: 2026-12-12T12:42:17Z
updated: 2026-12-12T12:51:32Z
---

# theory/g2_divergence/L13796_superlinear_parity_complexity

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13796_superlinear_parity_complexity/_proof|_proof]]: Compress the graph of overlapping parity words. A bound on
  the number of words forces regular visits to small states.
  Distinct small states need different parity words.

[[theory/g2_divergence/L13796_superlinear_parity_complexity/support|support]]: The Subspace Theorem bounds the age of a contributing term
  using each distinct rational generator just once.

***

**Every escaping positive integer orbit has superlinear
parity complexity.** For any constant $C$, all sufficiently
large $m$ give more than $Cm$ different strings of $m$
successive parities. In particular, a positive integer orbit
has an automatic parity sequence if and only if it eventually
cycles.

## Statement

Take the shortcut map $x\mapsto x/2$ on even inputs and
$x\mapsto(3x+1)/2$ on odd inputs. Include positive rationals
of odd denominator $z$ by testing parity on the numerator.
Keep the denominator fixed on each orbit. Write $x_j$ for
the numerator at time $j$. All logarithms are binary.

Let $p_N(m)$ count the different length-$m$ words of parities
starting at $0,\ldots,N-1$, with the orbit continued as needed.
Let $p(m)$ count them over the whole orbit. Put
$\beta=\log 3-1$. In the following limits $m\to\infty$
and $\log z=o(m)$. Orbits may vary with $m$.

1. Suppose $x_0,\ldots,x_{N-1}$ are distinct,
   $\limsup (\log x_0)/m<1$ and $N/m\to\infty$. Then
   $p_N(m)/m\to\infty$. In particular $p(m)/m\to\infty$
   on any fixed escaping orbit. For every base $b\ge2$ a
   fixed orbit has a $b$-automatic parity sequence exactly
   when it eventually cycles.
2. For fixed $0<\alpha\le1$, if the same $N$ numerators are
   distinct, $\log x_0=o(m)$ and $\alpha N\le m\le N$, then

$$
p_N(m)\ge\min\left\{N,\frac{\sqrt{m^2+4Nm/\beta}-m}{2}\right\}-o(N).
$$

3. On cycles of least period $P$, if $\alpha P\le m\le P$,
   then

$$
p(m)\ge\min\{P,\sqrt{Pm/\beta}\}-o(P).
$$

A sequence is $b$-automatic here if its symbol at $n$ is
the output of a finite automaton on the base-$b$ digits of
$n$, read most significant first. Escape means tending to
positive infinity.

## Comparison

[[theory/g2_divergence/L4717_orbit_factor_complexity/_index|L4717]]
gives a linear bound from residues and maximal growth.
[[theory/g2_divergence/L13623_stammering_and_linear_complexity_two_block/_index|L13623]]
studies expanding pairs of blocks and gives superlinear
complexity at critical upper odd density.
[[theory/models_computation/burst_compression/L13723_morphic_toeplitz_and_linear_complexity_macro_exclusions/_index|L13723]]
uses a graph of overlapping words and the Subspace Theorem
in particular for the pair $110,101$, with a common multiplier.
[[theory/g0_cycles/L13629_circular_factor_complexity_cycle_ceilings/_index|L13629]]
gives effective cycle bounds under complexity or discrepancy
conditions. The
[[../library/stephan_2026_steering_word_complexity/theorem_1_1|steering word theorem]]
treats a different sequence with constant multiplier.

Here the multiplier depends on both the length and the
number of ones. We use products of powers of two and three
and keep track of when each contribution occurs. Regular
returns to small states replace any assumption on growth.
The comparison comes from searches of the ledger, theory,
research and library for parity words, repetitions, automatic
sequences, factor complexity and Subspace Theorem arguments.

## Standing

Proved, tier 0, recorded by Plasma AI.

**Dependency roles.** The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
supplies the product inequality for bases, the independence
of distinct monomials and the bound on the least state of a
cycle. The proof derives the translation argument and the
word counts. The results in the comparison supply context.

**Scope.** The bounds are ineffective. They leave open
escape with higher complexity and the existence of any
nontrivial positive integer cycle. They imply no positive
lower bound on entropy.

## How to verify

Check the fixed dimension before each use of the Subspace
Theorem. In the proof of the integral sum lemma, check both
triangular changes of basis in the same space, then follow
one surviving term at two and at infinity. In the graph
proof check how the walks through short arcs are divided,
how the terminal vertex is marked and how the last interval
is counted when a return is missing.

## Roadmap

- [x] Prove superlinear complexity at all sufficiently large lengths.
- [x] Bound the word counts on finite prefixes and cycles.
- [ ] Independent adversarial verification for tier 1.
- [ ] Exclude escape with higher complexity.
