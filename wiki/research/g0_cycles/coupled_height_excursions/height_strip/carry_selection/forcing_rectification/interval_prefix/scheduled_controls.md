---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/interval_prefix/scheduled_controls
desc: "Matched conductors, exact schedule normalization and the limits of residue filters."
tags: []
sources: []
created: 2026-10-28T12:45:56Z
updated: 2026-10-28T12:45:56Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/interval_prefix/scheduled_controls

***

The full-source scheduled generalization is refuted by
[[theory/g0_cycles/L7933_scheduled_half_target_supplier/_index|L7933]].
For weights c_j=(product_(k>j)m_k)2^A_j the correct nonseam recurrence
is m_(j+1)c_(j+1)=2^alpha_j c_j. The principal counterexample has
alpha=(3,9,2), c=(703,152,4096); using m_j instead gives3496 versus5624.
Neither that witness nor the local failures below refutes the full
constant-3 ordinary unit antecedent.

## Match both conductors and the slope window


**First test completed; no counterexample to a half supplier was found.**
To test whether the scope defect was merely cosmetic, replace a pair of
3 multipliers by 9,1. At t=5, try each of the four positions of 1 relative
to a fixed 9, and both admissible exponents a=8,9. This is eight fixed
cells, each with 5005 or 24310 full exponent words, not a larger open-ended
census. Require a primitive value period ten, nonconstant absolute height
and every value greater than 1. Keep the exact product 3^5, hence the
original 3-conductors.

There is exactly one source up to the retained half-swap choice:

    m=(9,1,3,3,3), t=5, a=8, D=13, M=499,
    e=(1,1,1,1,2,2,3,1,3,1),
    x=(17,77,39,59,89,67,151,19,29,11),
    h=(-2,-1,1,1,3),
    S=(135,305,77,117,177), U=(1,3,1,1,1).

It HAS three ordinary scheduled half targets:

| v | rho(v) | target values |
| --- | --- | --- |
| (1,2,2,2,1) | 377 | (29,131,33,25,19) |
| (1,4,1,1,1) | 689 | (53,239,15,23,35) |
| (3,1,1,2,1) | 611 | (47,53,27,41,31) |

Every listed rho is divisible by full D=13. Every target is positive,
ordinary, avoids 1 and has primitive value period five and exponent total
eight, compared with ten and sixteen at the source. These are targets
for the displayed variable multiplier schedule; they are not 3x+1 targets.

Thus this attempted repair of the schedule refutation did not produce the
required counterexample. The stronger scheduled implication with the
original numerical window is unrefuted by these tests. No general theorem
is inferred from the positive example.

### Attempt to rectify the multipliers themselves

A periodic diagonal substitution z_i=lambda_i x_i can change the slopes
to 3 only if

    lambda_(i+1) m_i = 3 lambda_i,
    product m_i = 3^t.

The product condition follows by multiplication and rules out this
substitution on the principal (23,37,19) witness, regardless of translation
terms added to the substitution. Translations do not change slopes.

The repaired example meets the product condition. Set

    lambda=(3,1,3,3,3),
    z=(51,77,117,177,267,201,151,57,87,33).

Every transformed equation is exactly

    2^e_i z_(i+1) = 3z_i + c_i,
    c=(1,3,3,3,3), repeated after five phases.

The source remains ordinary, but the forcing is variable. The constant-3,
literal-unit half cell (t,a)=(5,8) is empty: the checker enumerates all 35
positive words. Thus slope normalization does not supply literal-unit
rectification even when the conductors and numerical window match.
For a diagonal substitution alone, retaining forcing one forces every
lambda_(i+1)=1 and hence every m_i=3. An additional affine/nonlinear
correction still needs the unsupplied ordinary cyclic endpoint; no such
correction was constructed here.

**Standing:** diagonal slope normalization is proved; its claimed
literal-unit conclusion is false on this example. The more general
rectification remains open, not excluded by this diagonal argument.

## Constancy has a distinct local order law

Constancy supplies more than freedom to reorder multipliers. An explicit
scheduled adjacent strip reverses order: Define

    F_(m,alpha)(n) = (m n + low(n))/2^alpha.

For m=(5,3,1), alpha=(3,1,1), the cyclic adjacent pairs are

    {3,4} -> {2,3} -> {4,5} -> {3,4}.

The ordered images are (2,3), (4,5), (4,3). Every edge is ordinary and
total on its pair. The final edge reverses order, and the three-step map
swaps 3 and 4. It has no fixed point on the pair.

For constant m=3 this cannot occur. On an adjacent pair the numerator
difference is 3+low(n+1)-low(n). If n is odd with k=nu_2(n+1), it is
2+2^k, a power of two only at k=1. If n is even with k=nu_2(n), it is
4-2^k; a negative power of two occurs only at k=3 and alpha=2. Therefore
a total reversing edge starts at n=16h+8 and lands at a pair whose lower
endpoint is 12h+7, which is 3 mod 4. The odd case excludes ANY total next
edge from that pair. A cyclic total constant-3 strip has no reversing
edge and hence a fixed row, as L7925 proves.

The finite first test checks n through 4096 and alpha through 13: all 256
reversals have exactly this form, and none has a total outgoing successor
in the tested range. The all-exponent conclusion is the algebra above,
not an extrapolation of that enumeration.

Constancy also identifies the ordinary successor of a value independently
of phase. In the small scheduled source the value 3 is followed by 5 at
one phase and by 1 at another. Permuting its multipliers does not give it
the autonomous successor relation of literal 3x+1.

**Standing:** the constant-3 strip consumer remains proved. Its supplier
is still open: no construction takes the arbitrary-width exchanged source
rows P,Q into a total adjacent strip. The principal schedule witness and
the small reversing strip do not refute that source-conditioned
constant-3 construction. Nor do they supply it.

### First repair: add the common 3-unit condition

Every ordinary literal unit edge lands at a number coprime to 3:
3B+low(B) is nonzero mod 3, and division by a power of two preserves this.
The same holds at a forcing d coprime to 3, so it is not a unit-forcing
distinction by itself.

Adding this condition to a cyclic binary relation cannot create a nonzero
diagonal. It only deletes states; every state of an already successful
cyclic assignment was a 3-unit by its incoming equation. On L7928's
alpha=(2,1,2), floor row (9,7,11), the original matrices are

    I, diag(1,0), diag(0,1).

The product is zero. Filtering both endpoints by coprimality to 3 gives

    diag(0,1), diag(1,0), 0,

whose product is still zero. Thus this proposed local filter is not the
missing repair of [GAP B]. It adds no successful cyclic assignments.

### Second repair: impose the 3-unit condition on the ordering argument

The strengthened source-free bracketing premise is also false. The
[[theory/g0_cycles/L7931_nontrivial_unit_diagonal_bracketing/_refutation|counterexample refuting L7931]]
has alpha=(1,1,1,1,2,2,1,2,1,1,2,1,1,1,2,3,4), of total27.
Take the even k=36. The starts and ends are exactly

    starts = (2130303778816,2130303778817),
    ends   = (2156073582592,2049712667264).

Both paths are ordinary literal unit paths. Every normalized coordinate
is coprime to 3, and every odd core is greater than 1. Nevertheless the
ends strictly bracket the starts in the wrong order, while the (17,27)
fixed cell is empty. The same exact inequality

    601^17 < 2^27 * 200^17

reduces a hypothetical cycle minimum to 1 or the 99 odd values 3..199;
all 99 descend below themselves in at most 37 odd steps. The checker
reruns this complete finite reduction.

The actual exchanged-seam defects are
(25769803775,-80591111552), not zero. Therefore the example refutes only
the source-free repair. It is still not a closed ordinary unit source and
does not refute [GAP I] with that source retained.

**Post-mortem on these repairs:** 3-specific local structure exists, so the
schedule argument does not eliminate it. Merely imposing its necessary
residue filter does not turn it into a supplier, and the stronger finite
ordering premise remains false. A source-to-total-strip or genuinely
cyclic product construction still has to propagate both exact exchanged
endpoints; no successful propagation was obtained in these tests.


Unconditional residue scarcity also supplies no source-conditioned target law.
For uniform z in [0,1], the events T={z<10^-6}, S={z<10^-12} have
P(T|S)=1 although T is rare. In the arithmetic setting rotation ties word
integrality, and rho(vv)=M rho(v). No conditional distribution is proved.
