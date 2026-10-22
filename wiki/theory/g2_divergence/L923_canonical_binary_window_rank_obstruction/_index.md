---
name: theory/g2_divergence/L923_canonical_binary_window_rank_obstruction
desc: |
  Exact positive-step identities force the zero-loop charge of every
  weak signed binary-window rank with at most four bits of memory to
  be nonpositive. Such a rank cannot grow along the powers of two.
tags: []
sources: []
id: L923
statement: |
  Fix 1<=K<=4. Read the full canonical binary expansion b_1...b_l of
  each positive integer n from most to least significant bit, starting
  q_0=0 and setting q_i=(2q_(i-1)+b_i) mod 2^K. For arbitrary real
  numbers c_(q,b) and h_q define
  R(n)=sum_(i=1)^l c_(q_(i-1),b_i)+h_(q_l).
  If R(n)>=R(T(n)) for every n>=2 with n not congruent to 7 modulo 8,
  where T is the shortcut +1 map, then c_(0,0)<=0. Consequently R(n)
  does not tend to infinity as n tends to infinity: along n=2^r it is
  eventually affine in r with nonpositive slope. The same obstruction
  holds if weak decrease is required on every depth-B allowed positive
  step for any B>=2. No nonnegativity of individual charges is assumed.
  No assertion is made about longer windows, maxima of several such
  ranks, noncommutative word maps or a restriction proved only on whole
  divergent survivors. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-21T09:02:27Z
updated: 2026-10-21T09:02:27Z
---

# theory/g2_divergence/L923_canonical_binary_window_rank_obstruction

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L923_canonical_binary_window_rank_obstruction/_proof|_proof]]: Two rational identities on exact positive steps force a nonpositive
zero-loop cost; reduction modulo smaller powers and the binary
expansions of powers of two finish the obstruction.

[[theory/g2_divergence/L923_canonical_binary_window_rank_obstruction/evidence/_index|evidence/]]: Exact nonnegative combinations of actual depth-two step profiles at
memory three and four, with a shared rational checker.

***

This tests a repair that discards auxiliary rewrite inequalities and
works directly with canonical representations of actual integers.
The repair still fails in the stated additive window class, even with
signed charges and an arbitrary terminal charge. The obstruction
uses finitely many exact positive steps, rather than a hypothetical
residue path.

## Proof

The [[theory/g2_divergence/L923_canonical_binary_window_rank_obstruction/_proof|proof]]
gives exact nonnegative combinations of step drops equal to
`-c_(0,0)`. The retained witnesses use nine starts at memory three
and 25 starts at memory four. Reduction of the states modulo a
smaller power of two covers the smaller windows.

## How to verify

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L923_canonical_binary_window_rank_obstruction/evidence/main.py
```

The checker reconstructs the complete binary profiles and actual
successors, checks every start against the depth-two guard, and
replays both coefficient identities using exact rational arithmetic.
No feasibility solver is needed. The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/canonical_transducer|canonical transducer route]]
states the distinct signed-envelope construction still open.

## Current standing

Proved, tier 0: author-recorded by Plasma AI. This is an obstruction
to the specified rank class, not a bounded-depth divergent orbit
and not an exclusion of such orbits. No independent warrant is claimed.

## Roadmap

The stated identities and their consequence have no open proof gap.
Longer windows, coupled interpretations and actual-language restrictions
remain outside the conclusion. A larger finite window alone does not
supply the all-depth SAT construction.
