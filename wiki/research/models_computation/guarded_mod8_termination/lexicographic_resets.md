---
name: research/models_computation/guarded_mod8_termination/lexicographic_resets
desc: "Triangular priorities are obstructed; matrix priorities remain open at compatible heavy support."
tags: []
sources: []
created: 2026-10-24T17:40:00Z
updated: 2026-10-24T19:52:16Z
---

# research/models_computation/guarded_mod8_termination/lexicographic_resets

## The scalar-priority test is closed at its stated scope

[[theory/models_computation/guarded_mod8/L1208_triangular_lexicographic_obstruction/_index|The triangular lexicographic obstruction]] proves that
positive-diagonal lower-triangular affine symbol maps cannot strictly remove
an A, B or live D rule while those rules remain weak. It applies in every
finite number of scalar priorities, in either composition direction, and
to the specified polynomial extension linear in its own coordinate.
It uses direct affine recurrences and finite positive endpoint families,
without the natural polynomial-configuration premise.

The two-coordinate class is

    F_s(x,y)=(a_s*x+b_s, c_s*x+d_s*y+e_s),
    a_s,d_s>=1; b_s,c_s,e_s>=0, all integral.

Positive diagonal makes these maps context-monotone for strict and weak
lexicographic order. The order on N^2 is well founded: an infinite strict
descent would eventually fix x and then descend infinitely in y.
Internal matrix-state priorities lie outside the scalar-coordinate theorem.

## Exact branch conditions

For a rule, compose its two words into affine maps and write their difference
as

    Delta(x,y) = (A x+B, C x+D y+E),   x,y in N.

The difference coefficients may be negative although letter coefficients
are nonnegative. Weak lexicographic orientation for every argument requires
A>=0 and B>=0, followed by exactly these alternatives:

| first-coordinate case | condition on the second-coordinate difference |
|---|---|
| B>0 | no condition |
| B=0 and A>0 | D>=0 and E>=0; C is unrestricted |
| B=0 and A=0 | C>=0, D>=0 and E>=0 |

For strict orientation at every argument, replace E>=0 by E>=1 in the
last two rows; the first row is already strict. Indeed, if B>0 the first
coordinate always drops. If B=0 and A>0 it is equal only at x=0, leaving
D y+E. If A=B=0 the second affine difference must have the indicated sign
for all x,y. Setting variables to zero and letting each grow proves necessity
as well as sufficiency. These elementary conditions are the specification
for an exact checker; no bounded sampling is a substitute for them.

A diagnostic reset is the rule with left map (x+1,y) and right map (x,2y).
It is strictly lexicographic although its second difference is -y. This
checks that an encoder allows resets. It is not a Collatz certificate and
does not prove that the target requires a lexicographic order. Conversely,
a cycle of weakly oriented rules containing a strict step is impossible;
the cyclic 3x-1 and 5x+1 controls must keep this consequence.

## What finite reset witnesses establish

The retained exact assignments in `evidence/assets/lexicographic_models.json`
cover the full system with selected forced-hit exits strict, in both
composition directions, and the B-free remainder with all 50 live D copies
strict, in both directions. The B-free witnesses are controls for the
remaining-system distinction; no preceding stage deleting all B is provided.
The full-system witnesses remove only forced-hit copies. The checker
recomposes every word over unbounded integers and verifies the branch
conditions, not sampled arguments. No UNSAT or DRAT conclusion is inferred
from these satisfiable witnesses.

## A constant lexicographic rank does not bound descent length

The implication from a constant starting configuration to a uniform finite
bound on strict uses is false for general lexicographic and ordinal orders:

    (1,0) >lex (0,N) >lex (0,N-1) >lex ... >lex (0,0)

for every N. The starting height is omega. A scalar unit-drop argument
needs exact higher-priority equality, a finite height bound on the relevant
interval, or another order-specific input before it extends to resets.
Also the last stage need not be weak on rules deleted earlier. Combining
stages into a tuple requires a fresh soundness argument that includes resets.
Neither observation refutes the target conjecture or every possible
obstruction theorem; it refutes the indicated broad inference.

## Matrix priorities: the live gap

The lower natural value may have internal paths that grow on rare words
but are killed by common words. Ordinary short-window frequencies do not
control their contribution. [[theory/models_computation/guarded_mod8/L1209_bounded_automatic_zero_run_obstruction/_index|The zero-run heavy-window theorem]]
solves one such lower value with every bounded automatic upper priority.
[[theory/models_computation/guarded_mod8/L1210_periodic_guarded_source_tail/_index|The periodic source-tail construction]] controls the
source for general lower automata whose surviving components have bounded
internal products. An accepted heavy output path at a compatible minimum
configuration is still missing in the general case.
[[research/models_computation/guarded_mod8_termination/heavy_windows|The support test and conditional marker repairs]]
state that gap and its actual-marker relevance condition. The
[[theory/models_computation/guarded_mod8/L1212_zero_count_mask_chain_obstruction/_index|zero-count-mask chain theorem]]
excludes every finite-range upper reset for that family. The
[[research/models_computation/guarded_mod8_termination/chain_pumping|general chain construction]]
isolates the remaining eventual-support problem for noncommuting trackers.

## Other order tests and their precise limits

- A nonlinear letter need not have doubly exponential typical growth.
  Iterating F(x,y)=(x+1,y+x^2) from zero gives
  y=L(L-1)(2L-1)/6. L1208 covers that particular polynomial shape under
  the retained weak-rule hypotheses, not self-nonlinearity or all
  polynomial orders. This example is not a weak T7 interpretation.
- A contracting rational component need not have bounded total detour
  contribution. For N with rows (1,1,0), (0,1/2,1), (0,0,1),
  (N^L)_(1,3)=2L-4+2^(2-L), L>=1. A rational delta-order route still owes
  a valid accumulated-detour comparison and a compatible sound order.
- On R x Q_2 x Q_3 the diagonal integers are closed and discrete;
  disjoint real-coordinate bumps extend any real function on them
  continuously. Bare continuity therefore imposes no useful rank bound.
  In the compact quotient by diagonal Z[1/6], every diagonal integer is
  the same point. A different compact embedding with a continuous real
  scalar is bounded and cannot pay a fixed positive drop for arbitrarily
  many B uses. Unbounded cocycles, singular functions and nonuniform
  decreases are outside that observation and need a concrete construction.

An eventual certificate must still remove all B or all D by sound stages
and invoke [[theory/models_computation/guarded_mod8/L1200_guarded_mod8_rewriting_equivalence/_index|the corresponding terminating remainder]].
No successful sequence or general frame obstruction is known here. The
cyclic controls remain uncertified. All complete arguments have author
standing only.
