---
name: theory/models_computation/L14105_states_for_the_register_relation
desc: |
  The minimum complete binary automaton at depth r has
  order sqrt(r) times 3^r states, for either sign.
  Nondeterminism saves no live state. One automaton
  cannot handle unbounded depths even with arbitrary
  parameter codes.
tags: []
sources: []
id: L14105
statement: |
  For each fixed sign c in {1,-1} use the realized
  pairs (2^E,R) of L274 for r>=1 odd steps. Read both
  binary tracks synchronously from the low end, with
  arbitrary trailing zero columns. The minimum complete
  deterministic size D is Theta(sqrt(r) 3^r).
  The minimum complete nondeterministic size is also D.
  Allowing missing transitions gives D-1 in either case.
  Over any field the least dimension of a linear
  representation nonzero exactly on accepted words
  is D-1. The lower bounds are elementary.
  For any set of depth and sign pairs and any assignment
  of codes in a fixed finite number of natural number
  tracks, require the union of those relations assigned
  to the supplied code, only on codes in the image.
  A single finite automaton exists exactly when the
  depths are bounded. This includes omitting the code.
  [map: signed odd chains into 1]
status: proved
tier: 0
depends_on: [L274, L14031]
created: 2026-12-19T02:19:02Z
updated: 2026-12-19T02:20:28Z
---

# theory/models_computation/L14105_states_for_the_register_relation

[[theory/models_computation/_index|..]]

[[theory/models_computation/L14105_states_for_the_register_relation/_proof|_proof]]: Separate the live states by a triangular matrix.
Count carry and residue pairs using equal durations
below and a mean neighborhood bound above.

***

**The minimum number of states grows as $\sqrt r\,3^r$
up to constant factors.** In particular dividing by $3^r$
leaves a quantity tending to infinity.

## Statement

Fix $r\ge1$ and one sign $c\in\{1,-1\}$. Use the pairs
$(X,R)$ of [[theory/models_computation/L274_per_r_buchi_definability/_index|L274]].
For integers $0=E_0<E_1<\cdots<E_r=E$ put
$$
 X=2^E,\qquad R=\sum_{i=0}^{r-1}3^{r-1-i}2^{E_i}.
$$
Require the backward walk
$v_i=(2^{E_{i+1}-E_i}v_{i+1}-c)/3$ from $v_r=1$
to stay in the positive odd integers. Earlier visits to
one are allowed. Read the two binary tracks in parallel,
least significant bits first, padding with zeros and
allowing arbitrarily many trailing all-zero columns.

Let $D$ count the states of a smallest complete deterministic
finite automaton for these words, including its dead state.
Then
$$
                    D\asymp\sqrt r\,3^r.
$$
A complete nondeterministic automaton needs exactly $D$
states as well. Complete means that each state has a move
on every letter. With missing transitions allowed the exact
minimum in both models is $D-1$.

Over any field, assign a square matrix $M_a$ to each letter
and use a row and column $\lambda,\nu$. Require
$\lambda M_{a_1}\cdots M_{a_n}\nu$ to be nonzero exactly
on the accepted words. The least matrix dimension is $D-1$,
even if one requires the value one on every accepted word.

## Depth as a parameter

Take any set $I$ of pairs $(r,c)$ and any function
$f:I\to\mathbb N^m$ with $m\ge0$ fixed. Read the $m$
extra binary tracks by the same convention. At each code
$z\in f(I)$ require precisely the union of the languages
whose pairs have code $z$. Impose no condition at other
codes. One automaton works exactly when the depths in $I$
are bounded. Codes may have unbounded length and need
neither be injective nor computable. Taking $m=0$ removes
the depth track entirely.

## Significance

This answers Gap A in the
[[research/models_computation/per_r_buchi_definability_l274/doors/the_uniform_sentence/_index|uniform sentence question]].
The measurements of L274 and
[[theory/models_computation/L275_per_r_decider_artifact/_index|L275]]
stand. The pattern through those depths does not extend
to a constant upper bound on $D/3^r$.

The order of two already gives an exponential lower bound
using the register $3^r-2^r$ of
[[theory/wall/wallk/L185_blind_bar_attainment/_index|L185]] and
[[theory/wall/chains/L216_direction_b_confinement/_index|L216]].
Counting different carries as well as residues gives the
extra factor $\sqrt r$. The crossed computations in
[[theory/models_computation/L7713_regular_level_and_reachability_bounds/_index|L7713]]
concern starting integers with a bound on odd steps.
Here the inputs are the power and register. No sharp
count for a relation keeping only minimum registers follows.

## Standing

Proved, tier 0, recorded by the author. L274 supplies the
convention. The proof derives the congruence, lower bounds
and parameter obstruction directly. The upper bound uses
the unrestricted average in
[[theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_proof|L14031 proof §2]].

## How to verify

Check the suffix equation including bits of $R$ above the
power bit. Order the prefixes by their carries and then by
the number of remaining placements. Count the rectangles
separately at each such number. For the parameter statement
check that no shorter depth accepts the register used there.

## Roadmap

- [x] Determine the order of the minimum size for either sign.
- [x] Decide uniform recognition for arbitrary parameter codes.
- [ ] Determine whether $D/(\sqrt r\,3^r)$ has a limit.
- [ ] Independent adversarial verification for tier 1.
