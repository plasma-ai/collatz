---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/centered_states/affine_states
title: "Source-driven centered affine states"
desc: "An exact deterministic recurrence constructs edited itineraries and identifies the missing return input; native tails show why periodic input alone does not supply it."
created: 2026-10-28T15:45:00Z
updated: 2026-10-28T15:45:00Z
---

# Source-driven centered affine states

## Full-word arithmetic

At normalized offset 1, a block u has affine map
F_u(x)=(3^k x+S(u))/2^L and centered defect
e(u)=S(u)+3^k-2^L. For matching types and H_a(x)=1+a(x-1),

    F_v H_a=H_a F_u  iff  e(v)=a e(u).

The same identity composes around a whole word. In particular
G_m(x)=1+(x-1)/2^m gives

    2^m S(v)=S(w)+(2^m-1)D.

For an ordinary unit source, D is odd and divides S(w); hence it
divides S(v). Every target phase is native integral by the simultaneous
odd-denominator and dyadic-denominator argument in the
[[theory/models_computation/L9597_centered_expanding_grammars/_proof|full native proof]].
At corresponding source cuts, X=1+2^m(Y-1), so X is congruent to 1
modulo 2^m. The entire reduced odd denominator is preserved, since
multiplication by 2^m is a unit modulo D.

## Exact state recurrence

Write the relation between current source and target as y=ax+b,
initially a=4,b=-3. For a source bit epsilon, set

    eta = b modulo 2,
    a' = 3^(eta-epsilon) a,
    b' = (3^eta b + eta - a' epsilon)/2.                (1)

Parity here is numerator parity for a rational of odd denominator.
Inductively a=4 times an integral power of 3 and b belongs to Z[1/3].
The numerator of a remains even. Therefore the target parity is
determined by b independently of the source parity. The numerator in
the last expression of (1) is even modulo 2, so b' has no denominator
prime other than 3. Substituting x=(2x'-epsilon)/3^epsilon into the
target branch proves the recurrence.

Consequently the actual source letters generate a unique literal
target without a finite library. A finite source u returns to (4,-3)
exactly when its target v has the same type and

    S(v)=4S(u)-3(2^|u|-3^ones(u)).                    (2)

Return of a forces the same odd count; return of b supplies the
constant term. Conversely (2) supplies the same affine conjugacy,
so deterministic generation gives that target. The recurrence works
also from 2^m,1-2^m and from 2/3,1/3. Ordinary native source and
integer initial target give integer target iterates, but positivity,
return, and complete height remain separate obligations.

## Why input periodicity does not prove return

Use the rational unit cycle through 19/5 in its native offset-5 form:
(19,31,49,76,38), with word 11100. The K_s images at all five cuts
have strict tails into that same cycle:

| Source X | K_s(X)=4X-15 | Strict tail length |
| ---: | ---: | ---: |
| 19 | 61 | 12 |
| 31 | 109 | 16 |
| 49 | 181 | 10 |
| 76 | 289 | 19 |
| 38 | 137 | 8 |

For example the first tail is

    61,94,47,73,112,56,28,14,7,13,22,11,19.

Every initial target lies outside the final cycle. None can return to
itself, so no number of full source traversals at any cut closes the
initial K state. These finite orbit certificates prove an all-r
failure; they are not unsuccessful tests up to an arbitrary r cutoff.

Allowing a recurring state after the initial tail still gives only
the source cycle, with the same maximum 76. Eventual recurrence does
not imply strict descent. The terminal unit control supplies a related
warning: at source phase 2, K(2)=5 has tail 5,8,4 into (2,1); at phase
1 the state returns, but the output is terminal. These examples
refute dropping the nonterminal unit-specific missing input. They do
not refute the required supplier on such a source.

## Two states with global closure

For the words U,V0,V1 of L9597, the initial states 2 and 2/3 are
exchanged by U. The target odd count changes by minus or plus one,
respectively. Across U H^j U the states and total odd count close.
The paired source expands and the full phase certificate succeeds for
j=0,1. The explicit proof in
[[theory/models_computation/L9597_centered_expanding_grammars/_proof|L9597]]
therefore repairs the restriction to constant scale on individual
blocks. The remaining gap is a successful state path forced by the
ordinary source, not an unimplemented itinerary generator.
