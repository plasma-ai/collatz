---
name: research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/reference_selection
title: "Complete references and their arithmetic cost"
desc: "Exact failures of simple reference selectors retain both ordinary sources, complete futures and the unresolved closing case."
tags: []
sources: []
created: 2026-10-29T10:36:19Z
updated: 2026-10-29T13:27:53Z
---

# Complete references and their arithmetic cost

***

The [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/_index|ordinary-source exclusion sketch]]
needs a paid inequality using both neighboring source coordinates. This
note tests choices of compatible periodic reference. It does not replace
the target by nonexistence of rational words or of every graph edge.

Use a=3^266, b=2^422, C=K/5 and the complete P,Q,S,D of that sketch.
Every finite ordinary control below explicitly changes C. Such a control
can refute a statement using only its structural hypotheses; it is not
an ordinary cycle for the actual constant or an actual physical source.

## Reference response is not monotone

[[theory/g0_cycles/shifted_gcd/L11910_reference_interchange_arithmetic/_index|L11910 gives the complete response to an AB-to-BA interchange]].
With unchanged R=P/Q<1 and block exit e, every unchanged boundary has

\[
z'_i-z_i=-\frac{Ca}{2b}\frac{R_{(e,i)}}{1-R}.
\]

The full raw D is retained. For the complete actual-C rational words

```text
0110110110100101101101
0110110111000101101101
```

the changed block starts at index nine. All 21 unchanged boundary
identities and all 210 pair differences are checked. Among pairs sharing
an unchanged full radius-one context, 31 absolute gaps increase and one
decreases. Context 101 at phases (0,3) has an increasing gap, while the
same context at phases (0,20) has a decreasing gap. Uniform improvement
is therefore false on this rational reference class. The ordinary-source
selection problem is not refuted by that test.

## What retaining the source costs

At radius j=m-1, a reference of the cycle's own length has no editable
letter outside the context: the whole future already spells a period.
To test a genuine completion choice, use w^3 and edit only the union's
unprotected block, indices m+1,...,2m. Both neighboring period-radius
contexts remain unchanged.

For equal-count references U,V, let
S_V-S_U=2^u*3^v*H with H prime to six. Conditional on the U-phase being
ordinary, [[theory/g0_cycles/shifted_gcd/L11910_reference_interchange_arithmetic/_index|L11910 gives the exact coordinate]]

\[
g=\gcd(D,CH),\qquad q_V=D/g,\qquad
k_V=-\frac{CH}{g}2^{u-e_2}3^{v-e_3}.
\]

The first and last differing letters determine u and v exactly. One
adjacent interchange has H=+1 or -1; it cannot harvest factors of D
outside C. Several interchanges can. The remaining unit CH/g and both
endpoint valuations must be controlled together. A canceled divisor by
itself does not measure the coordinate.

For w=0011,00101,001011, set the changed offset to
d=D(w)/gcd(D(w),S(w)). Both actual neighboring phases are then integers,
equal to their full-context least residues and less than M/5. The same
source is followed through the entire old future, the first actual row,
and the entire new future. Every equal-weight completion of the free
block in w^3 is checked:

| Primitive word | Radius | Reference length | Nontrivial completions | Smallest pair of coordinate bit lengths |
|---|---:|---:|---:|---|
| 0011 | 3 | 12 | 5 | (1686,1685) |
| 00101 | 4 | 15 | 9 | (2109,2109) |
| 001011 | 5 | 18 | 19 | (2531,2530) |

The objective here is the smaller value of max(abs(k_old),abs(k_next)).
The two coordinates use the same reference and its rotation, so they
satisfy the exact zero-defect edge identity. This is a local identity;
it does not pay the cost of changing the chosen reference on later edges.

For the first source, the original reference is 001100110011. Both
001100011011 and 001101100011 gain an extra factor seven in g beyond
gcd(D,C). Their complete words, changed offset and residual H are retained
in `evidence/assets/reference_witnesses.json`. Thus a one-interchange
denominator restriction cannot be extended to all rearrangements.

Maximizing that cancellation is also insufficient: both factor-seven
candidates have larger maximum coordinate than the factor-one candidate
001101001011. This is an exact retained-source control for the failure of
that optimization rule. No universal bound at the actual C follows from
the finite minimum in the table.

## Real approximation by complete repetition

[[theory/g0_cycles/shifted_gcd/L11911_repeated_reference_cost/_index|L11911 analyzes the repair by repeated complete continuations]].
Let w fix the integer z, let V be a different completion, and put
Delta=(P_V-Q_V)z+CS_V. For w^l V w^t, with l>=2 and t>=1,

\[
\zeta-z=\frac{P^tQ^l\Delta}{Q^{l+t}Q_V-P^{l+t}P_V},
\qquad q_\zeta|\zeta-z|\ge P^tQ^l
\]

when Delta is nonzero and the reference closes positively. Two prefix
copies protect the next context's appended input as well as the old
future; one copy does not always do so.

If V is a single interchange of w, and C<min(P,Q), every added copy
strictly increases the nonzero integer coordinate at either fixed context.
Adding suffix copies simultaneously decreases the real error. The actual
C satisfies this small-offset condition for every nonempty w.

The changed-offset actual-slope control w=00101, with l=2 and
t=1,2,3,4, has coordinate bit lengths 4222,6333,8444,10555. Its real
errors decrease. Both sources, contexts, complete futures and full closing
divisors are replayed. The toy AB control and l=3 give the same contrast.
This disproves the proposed completion rule as a way to reduce the
integer cost, not every possible reference construction.

## Lifting the observed seven-factor

For w=0011, P=3^1066 and Q=2^1690. Direct modular arithmetic gives
P/Q=2 modulo seven and v7(Q^3-P^3)=1. Binomial expansion then gives

\[
v_7(Q^{3\cdot7^k}-P^{3\cdot7^k})=k+1.
\]

If X-Y has exact seven-adic valuation e>=1, with X,Y units at seven,
the first term in (Y+(X-Y))^7-Y^7 has valuation e+1 and all later
terms have larger valuation. This proves the induction. Modular
exponentiation tests k=0,...,12 without expanding the long words.

The available power of seven is (7/3)N for repeat count N=3*7^k,
only linear in N. It cannot alone pay the exponential P^t Q^l cost
when padding length grows proportionally to N. No bound is asserted
for cancellation at other primes, or for other reference families.

## The shortest reference and q=1

For a primitive m-word, any periodic reference agreeing on its
radius-(m-1) context has period at least m. Otherwise a period ell<m
on those 2m-1 letters gives w_i=w_(i+ell) in all m residue classes:
the overlap has at least m positions. Translation by ell then gives
the smaller cyclic period gcd(m,ell), a contradiction. A period-m
reference is the original rotated word itself.

Thus selecting the shortest compatible reference gives the original
phase of a hypothetical ordinary cycle, with q=1 and both coordinates
zero. It produces no strict rank. The changed-offset ordinary controls
check this case exactly. A theorem restricted to nonintegral periodic
references cannot exclude this closing case.

## Open input and controls

The minimum-cost continuation rule and a localized-edit repair have
different outcomes. Let d_i be the least nonzero absolute reference
coordinate over all positive periodic references protecting both adjacent
period-radius contexts. The source and one rotated reference obey
k_(i+1)=gamma_i*k_i with
gamma_i=3^(266+w_(i+1))/2^(422+w_i). Eligibility for the next pair
also requires the next unprotected future input. The exact costs
B_i=d_(i+1)/(gamma_i*d_i) satisfy product_i B_i=Q/P>1.
This identifies a payment obligation; it is not a contradiction to the
source cycle.

At changed c=d0(00101), the phase-three reference 010010011001001
gains a factor nineteen beyond gcd(D,c) in its canceled divisor and
fails the next required future. The phase-four candidate 100101010010010
has no such extra factor. Both retain their two full contexts; their
absolute coordinates satisfy abs(k_4)>137*gamma_3*abs(k_3).
The evidence checks these full words and both least ordinary sources.
This comparison is between the stated candidates, without asserting
that they minimize over every reference.

[[theory/g0_cycles/shifted_gcd/L11916_minimum_reference_continuation_control/_index|L11916 settles the unrestricted minimum-continuation rule at changed offsets]].
Every nonzero compatible coordinate satisfies v2(k)>=843+w_i;
continuation requires the stronger v2(k)>=843+w_i+422+w_(i+1).
At c=d0(00101), phase zero and the complete reference 0010101 have
k=-2^843. At c=d0(001011), phase two and references 1011001100
and 1011001101001100 both have k=2^844. Both neighboring least
sources lie in the lowest fifth and both complete contexts are retained.
These attained divisibility floors prove global minimality over every
reference length and count. Every minimum at those phases fails the
next required future. Adding longer references cannot repair that rule.
At the actual C these source words are nonordinary, so an actual-C
repair would need extra arithmetic or explicit payment for the switch.

[[theory/g0_cycles/shifted_gcd/L11917_localized_repetition_changes/_index|L11917 gives a restricted actual-C exclusion]]
for a different repair. For any positive-closing m-word w, replace a
nonempty equal-count window of at most m letters in w^3, obtaining
a distinct V. Write F=Q^2+PQ+P^2 and
S(V)-S(w^3)=2^u*3^v*H with H prime to six. The full divisor is
(Q-P)*F, including noncoprime-count cases, and

\[
q_C(V)\ge F/\gcd(F,CH)\ge F/(C|H|)>b^4/C>2^{1460}.
\]

The proof bounds abs(H)<=b^(2m-4) while F>b^(2m). It allows
several changes and preserves both contexts when the changed window
is m+1,...,2m. Thus these canonical completions cannot themselves
be ordinary at C. The unchanged w^3 has H=0 and is outside the
theorem; a hypothetical ordinary w still has q=1 there. A denominator
bound alone also does not pay q*abs(z-reference)/M. Shorter references
with unequal counts lie outside this factorization.

The still missing input is an actual-C arithmetic estimate for abs(CH)/g,
with a bound paying reference changes around an entire closed itinerary.
The response identities, local zero defect, denominator gains and small
real errors do not supply that estimate. The
[[theory/g0_cycles/shifted_gcd/L11908_unbounded_height_difference_pairs/_index|source-conditioned difference repair remains separate and unrefuted]].

Positive-three arithmetic appears concretely in the interchange factor
3-2=1. For a five multiplier it is 5-2=3. The five-base control with
(s0,r0)=(3,1), changed offset 133 and words 001,010 has D=399:
both phases are ordinary, with denominator D/gcd(D,3C)=1; the
incorrect three-formula would give three. Native 3x-1 and 5x+1 cycles
are separately replayed. No nonexistence theorem is extended to them.

All results and controls here are author-recorded. The
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/evidence/_index|shared evidence describes the exact finite replay]].
