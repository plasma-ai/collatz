---
name: research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/arithmetic_seeds
desc: "Source congruences select bounded arithmetic seeds and explicit closed rational targets; trapping, nontriviality and primitive-period control remain open for an ordinary source."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/arithmetic_seeds

***

The target is a changed positive nontrivial ordinary cycle below a least
hypothetical source in rank (primitive odd period, maximum). Arithmetic
selection can be performed before a target word is supplied. The constructions
below give actual closed rational examples, but no uniform ordinary return.
All proofs and finite results here have author standing.

## Source-first CRT selection

Write one literal source cycle as x_i=n_i/q with common reduced odd
denominator q. Choose a nonzero product difference divisible by q and a
nonzero phase gap, and put

    A=(n_i*n_j-n_k*n_l)/q,  B=n_r-n_s.

For a chosen prime p dividing q with p not dividing B, solve

    A+c*B=0 (mod p),  A+c*B=0 (mod 2^h).

Choose the two congruence-lattice representatives nearest -A/B, discard a
zero numerator, and use its absolute odd part divided by q, with the sign
of the source. At an ordinary source set p=q=1 and use the identical rule.
The coefficient c and seed are chosen before computing the target itinerary.
The actual source relation is

    x_i*x_j-x_k*x_l+c*(x_r-x_s)=(A+c*B)/q.

After division by the exact power of two, the target conductor divides q/p.
This arithmetic fact supplies no return equation by itself.

[[theory/g0_cycles/L2546_nearest_crt_seed_bound/_index|L2546 gives the exact finite residue orbits over all h]]
and proves that the ordinary seeds have absolute value at most half the
source diameter. Their first unit-forcing 3x+1 successor is also below the
source maximum. Neither statement bounds all subsequent iterates.

For the word w=(1^12,2,3,7), q=2428309=13*186793 and
M=2188171493/2428309. Taking h from zero through 24 gives 547496 lattice
candidates from 16905 base pairs, with fifteen distinct positive seeds below M:

    (2061,6183,10305,7263,2901,8703,1659,4917,11091,4977,
     1209,3627,10881,9319,6177)/13.

Here 1209/13=93, 3627/13=279 and 10881/13=837. All fifteen cancel 186793.
The all-height orbit computation is complete on the ordinary controls and
the eight-phase word 11311213; their seed sets do not enlarge. On w, it is
only partial: 11925 parameter pairs with reduced orbit modulus at most 100000
are saturated, while 4980 larger-modulus pairs are not. This partial result
is not used to claim the fifteen-seed set is complete over all h.

## Literal closed targets

The first closed source expression is

    (x_1^2-x_0*x_2+98312*(x_3-x_0))/2048 = 10305/13.

Its transient, suppressing denominator thirteen, is

    10305,1933,1453,1093,823,1241,467,707,1067,1607,2417,

followed by (227,347,527,797,601)/13, with word 11123 and primitive period 5.
The transient valuations are (4,2,2,2,1,3,1,1,1,1,5). All phases stay below
the original maximum, and all target edges and the seam are literal.

A second source expression is

    -(x_4^2-x_1*x_7+245216*(x_14-x_9))/8192 = 4917/13.

Its transient numerators are 4917,3691,5543,8321,1561,587,887,1337, followed by
(503,761,287,437,331)/13 with word 13121 and primitive period 5. Its transient
valuations are (2,1,1,4,3,1,1,3). This also cancels 186793, closes every edge,
and lowers rank against the primitive fifteen-phase source.

These expressions are not genuinely quadratic before source evaluation. The
first run of ones gives

    x_1^2-x_0*x_2=(x_0+1)/4,
    x_3-x_0=19*(x_0+1)/8,
    10305/13=5*186793*(x_0+1)/8192
            =5*186793*(x_1-x_0)/4096.

The large odd multiplier escapes the bounded dyadic two-phase class of L2392;
it does not supply an ordinary selector. Both quadratic witnesses have zero
formal quadratic coefficient. Their exact source expressions, trajectories
and exponent words are retained in `evidence/assets/arithmetic_returns.json`.

## Complete literal hulls and ordinary controls

Following a seed only for a fixed number of steps could miss a return. Instead
follow the literal map until a state repeats or its absolute value reaches the
strict source bound. The seed denominator divides q and is coprime to m,
so it stays fixed. Only finitely many signed odd numerators lie under that
bound, proving termination without any convergence conjecture. Add every
visited bounded state, then delete states whose successors are absent until
the remaining set is invariant. This is a finite verifier of actual cycles,
not a proof that a nontrivial cycle exists in the set.

For the eight-phase source 11311213, q=233 and M=4741/233. The complete
all-height CRT family is exactly the ordinary seeds 1,3,...,19. The edges
15->23 and 19->29 escape the source bound; the other eight seeds reach 1.
The completed and pruned hull therefore contains only the period-one cycle.
Increasing the dyadic height or transient cutoff cannot repair this family
on this rational source. It is not a counterexample on an ordinary source.

| Native source | Seeds | Lower nontrivial return | Other return | Escape |
| --- | ---: | ---: | ---: | ---: |
| 3x-1 through 5 | 1 | 0 | 1 | 0 |
| 3x-1 through 17 | 19 | 7 | 5 | 7 |
| 5x+1 through 13 | 4 | 1 | 0 | 3 |
| 5x+1 through 17 | 7 | 2 | 0 | 5 |
| 5x+1 through 1 | 1 | 0 | 0 | 1 |
| 3x+59 word 121213 | 86 | 0 | 23 | 63 |

The negative 3x+1 controls have sign-conjugate outcomes. Other return includes
fixed points and wrong-rank cycles. In the offset-59 case, seed 1 reaches

    1,31,19,29,73,139,119,13,49,103,23.

The maximum 139 is below the source maximum 559, but period 11 exceeds source
period 6. Strict height alone does not imply the required lexicographic descent.
No coprime control is regarded as passing merely because a divisor filter is
unavailable.

The fifteen retained CRT seeds have 133 bounded hull states and 105 trapped
states. Four seeds reach three lower-rank nontrivial cycles, five reach fixed
points, and six escape. Besides the two period-five targets, there is the
period-fifteen target displayed below. Removing the transient cutoff creates
no additional accepted return from these fifteen seeds.

## Genuine cubic correction

On w, a complete product check gives 161 quadratic pairs congruent modulo q,
all with equal formal quadratic coefficient. Among 4210 congruent cubic pairs,
twelve have different formal cubic coefficients. None of those twelve has
numerator divisible by q^2. The first such pair is

    x_14^3-x_3*x_12^2=P/q^3.

Set A=P/q and C=n_0^2, choose centered alpha0=-A*C^(-1) modulo q, and set
a0=(A+alpha0*C)/q. A sequential correction that tries only alpha0-q,
alpha0 and alpha0+q before a linear nearest-CRT correction, with h<=64,
has 5376 candidates; all fail the strict source maximum. That is a finite
size failure, not an obstruction to all cubic relations.

For a simultaneous repair let alpha=alpha0+q*t and B=n_1-n_0. Solve

    a0+t*C+beta*B=p*r

by choosing centered t modulo |B| and then beta exactly. Enumerate positive
odd r in increasing order below 13*M; the target word is not an input. At r=19,

    x_14^3-x_3*x_12^2+8725111797265*x_0^2
       -88938441747187*(x_1-x_0) = 19/13.

The transient numerators are 19,35,59,95,149,115, followed by the cycle

    (179,275,419,635,959,1445,1087,1637,1231,1853,1393,131,203,311,473)/13.

Its word is (1,1,1,1,1,2,1,2,1,2,5,1,1,1,3), of primitive period 15 and
total 24. Every edge is literal, including 473->179. Its maximum 1853/13
is smaller than the original maximum; the transient stays below that bound.
The free-root cubic coefficient is

    3^42/2^51-3^27/2^27=-q*3^27/2^51 != 0.

Lower-degree corrections cannot cancel it. This is a genuine cubic expression
with full conductor cancellation and literal closure on this rational source.

[[theory/g0_cycles/L2547_cubic_correction_reach/_index|L2547 explains the cost of this coefficient freedom]]:
unit forcing makes gcd(n_0^2,n_1-n_0)=1, so the correction can represent
every numerator u at denominator q. At q=1 it covers every odd integer below
the source bound. Thus formal degree gives no additional dynamic constraint.

The retained full bounded graph has 5857 seeds: 1496 reach lower nontrivial
returns, 1883 another return and 2478 escape. It contains two fixed points,
seven period-five cycles and the period-fifteen cycle above. Already the
first fifteen odd r give the accepted seeds 19/13 and 21/13. The same repair
on the eight-phase source gives 1,3,...,19 and no nontrivial bounded return.
On native controls it gives the lower returns from 3x-1 through 17 and the two larger
five cycles, none from the least controls or offset-59.

## Exact remaining link

The ordinary CRT seeds are integers with a proved initial bound and first-edge
bound. Still missing are trapping of a future orbit, a nontrivial return, and
the correct primitive-period bound. Each unrestricted inference has an exact
counterexample above; the simultaneous assertion on the least hypothetical
ordinary positive 3x+1 source is open. The free cubic correction supplies
arithmetic reach and an exhaustive finite target search, not that assertion.

The [[research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/window_selection|positive-window selector]]
retains an advantage at this gap: its incident rows already prove closure and
its small-carry consumer supplies rank once an ordinary changed target exists.
Its uniform coefficient and label supplier also remains open. None of the
arithmetic seed failures rules out that more constrained branch.

Reproduce the finite domains with the `arithmetic-seeds`, `seed-orbits` and
`cubic-seeds` groups of `evidence/main.py`, as documented on the
[[research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/evidence/_index|evidence page]].
The proofs are L2546 and L2547; no finite computation is extrapolated to a
uniform ordinary-source theorem.
