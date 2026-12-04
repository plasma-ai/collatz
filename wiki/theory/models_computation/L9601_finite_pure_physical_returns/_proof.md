---
name: theory/models_computation/L9601_finite_pure_physical_returns/_proof
title: "Proof of L9601"
desc: "Finite ordinary labels decide pure returns, their initial odd value excludes the unit terminal cycle, and exact native graphs separate physical closure from equal-density closure."
created: 2026-10-28T18:40:00Z
updated: 2026-10-28T18:40:00Z
---

# Proof of L9601

## Ordinary seeds, finite decision, and complete height

The minimum X is odd: an even minimum would be followed by a smaller
positive label. Every nonterminal unit phase exceeds 1. Since
n_i-b>=X-R>=1, each stated seed numerator is a positive integer and
has a unique factorization 2^e y with e>=0 and y odd. This is where
the construction uses one ordinary source, rather than a formal
rational or 2-adic word.

There are at most k(2R+1) seeds. The odd successor of y is
(3y+1)/2^t with the actual t=v2(3y+1). It is a positive odd integer.
Only (N-1)/2 odd labels lie strictly below N. Thus each trajectory
exits or repeats after at most that many distinct accepted labels.
Determinism makes a first return to the initial y exactly a pure
cycle. A repetition after a nonempty tail is not accepted.

In a shortcut cycle, the largest value after an odd phase z is
(3z+1)/2, followed only by halvings until the next odd phase. This
quantity is at least z. Thus the source complete maximum is
M=(3N+1)/2. Every target odd z<N has every ensuing shortcut phase
strictly below M. Unhalved intermediate values 3z+1 are not additional
shortcut phases.

An accepted cycle contains its initial odd y>1. The unit terminal
cycle has only the odd label 1, so the target is nonterminal. Literal
composition of its complete word v gives

    (2^q-3^l)y=S(v).

This is the full divisor identity, with every parity already checked
by native iteration. Neither equal density nor auxiliary exponent
return is needed. If increased displayed length is desired, repeat
v; its numerator and divisor both acquire the factor
sum_(j=0..a-1) Q^(a-1-j) A^j, with Q=2^q and A=3^l.
Its phases and least period remain unchanged.

Every nonterminal full-state return of the ordinary-error collar at
the maximum is among these maximum-anchor pure returns: its seed
is in the same range and its physical label returns. Removing the
continued collar and zero drift can enlarge the family. This
comparison is not an existence argument.

## Native normalization for the exact certificate

At positive odd offset s, use integral b with

    |b|<=floor(min(X/s-1,(N/s-1)/2)),
    n_i-sb=2^e y.

At s=1 this is the stated unit domain. A pure normalized fixed-point
relation gives 2^e D S_v=D_v(S_w-bD); L9600 proves its entire
integrality transfer. For a native calibration separately check that
every normalized target phase exceeds 1. Physical nonterminality at
an arbitrary offset does not supply that condition.

For s=5 the complete source is

    187,283,427,643,967,1453,2182,1091,1639,2461,3694,
    1847,2773,4162,2081,3124,1562,781,1174,587,883,1327,
    1993,2992,1496,748,374.

Its word is 111111011101101001011110000, D=5077565 and
S=189900931. The normalized radius is 36. At the minimum phase,
b=19 and e=2 give 187-5*19=4*23. The pure target is

    23,37,58,29,46,
    v=11010, D_v=5, S_v=23.

The complete word identity is

    4*5077565*23=5*(189900931-19*5077565).

Both normalized minima exceed 3 and the maximum decreases from
4162 to 58. The source and target reduced denominators are both 5.
Positive odd simultaneous scaling of the offset and every label
preserves these native certificates, without changing that denominator.

The source type is (27,17), the target type (5,3). Synchronizing odd
indices uses three source laps and seventeen target laps, with
exponent drift 17*5-3*27=4. Therefore formal exponent closure would
reject this physical output.

## Complete finite scopes

The evidence tests all 73 integral normalized translations at the
maximum odd source phase 2773. The initial positivity and odd-cap
test admits 54; 32 have tails and 22 exit, with no pure return.
Over all 17 odd source phases the same range yields 886 tails,
313 exits and 18 pure returns. These are counts of seeds, not of
distinct cycles. The displayed (187,19,2,23) seed is checked explicitly.

Independently, traverse every vertex 1,...,4161 of the literal
offset-5 shortcut map, stopping each path on exit, an already resolved
vertex, or its first repeated label. A repeated label in that path
identifies its unique cycle. This visits every vertex and loses no
cycle. The resulting list, as (minimum,maximum,length,odd count), is

    (1,4,3,1), (5,10,2,1), (19,76,5,3), (23,58,5,3).

None has density 17/27. No smaller same-density cycle exists at any
winding or collar radius for this supplied native source.

The maximum-anchor normalized seed b=-35, e=2 gives 737, whose tail is

    737,1108,554,277,418,209,316,158,79,121,184,92.

It then cycles through 46,23,37,58,29. At the source maximum cut,
the prefix identity of L9600 has C=16384, A=243 and B=15965.
This is a full-divisor eventual return; the minimum-cut certificate
instead gives a pure return and its simpler terminal exclusion.

The general decision proof is mathematical. The finite counts and
complete graph above are computational claims supported by the
retained exact checker and explicit map, cap and word inputs. No
search cutoff is used in any of these finite decisions.
