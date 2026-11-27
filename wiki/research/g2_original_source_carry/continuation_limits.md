---
name: research/g2_original_source_carry/continuation_limits
title: Exact limits of finite-state, drift, and occupation shortcuts
desc: Completed-coordinate necessity, a prime-denominator finite-state obstruction, a geometric occupation countermodel, and the correct native control coordinates.
tags: []
sources: []
created: 2026-10-28T02:30:00Z
updated: 2026-10-28T02:30:00Z
---

# Exact limits of finite-state, drift, and occupation shortcuts

***

These author-derived observations concern proposed links in the
[[research/g2_original_source_carry/_index|original-source argument]].
They do not rule out its full supplier under a divergent minimum.

## Completed-coordinate necessity does not decide source selection

For two positive divergent originals, the
[[theory/g2_divergence/L4676_completed_carry_excess/_index|completed carry identity]]
gives b_t/P_y(t) tending to C=Lambda(m)-a0 Lambda(n). Therefore a
cofinally bounded carry requires C=0. A fixed clock shift multiplies a
completion by its rational prefix multiplier, so a fixed rational
comparison with bounded cofinal carry requires a rational completion
ratio. This supplies no existence or nonexistence of a paid source.
At C=0 the exact signed rate, and then complete output depth, remain
separate obligations.

For a0=p/q>0, |Delta|<=H and |b|<=B give a carry lattice of spacing
at least 1/(q*3^H). In an input odd run there are at most 2H output
even steps. Between them a nonzero carry is multiplied by 3/2, so each
such stretch is bounded by its lattice spacing and B. A sufficiently
long input odd run must therefore meet zero carry in a finite box.
This observation is conditional on the actual box bound.

The finite-state H2 consumer also extends to positive rational a0.
During an output odd run, no nonzero state can repeat: Delta is
nondecreasing and repetition at fixed Delta would multiply b by a
positive power of 3/2. There is at most one stretch of zero states.
Input odd steps keep it zero; its first input even step makes b negative,
and b stays negative while the output remains odd. If zero is first
reached after j nonzero states, its stretch has length at most the
current input depth plus one. For a state set of size M, j<=M-1,
and the total output run has length at most M+d_x(t+j). Hence
3d_y(t)<=D_x(t)+5M, and taking the whole future supremum gives
D_y(t)<=D_x(t)+5M. This is a conditional consumer, not an atlas.

## A finite full-choice carry box has zero Haar survival

Fix a0=43/64 and the actual carry recurrence. In a reachable state
(Delta,b), a=a0*3^Delta has two-adic valuation -6. Integrality of
y+1=a(x+1)+b fixes the input parity, while either output parity
determines a next state. Suppose a nonempty finite set of states were
closed under both output choices.

Follow output parity one forever. Delta is nondecreasing, so it is
eventually constant, forcing the input also to be odd forever. The
carry then multiplies by 3/2 at every step. Finiteness forces a
zero-carry state.

From this state follow output parity zero forever. The corresponding
two-adic output is zero, so the rational input is x=1/a-1. Its reduced
odd denominator contains 43. A ternary shortcut step cannot remove that
prime: multiplication by three and addition of an integer preserve its
nonzero numerator modulo 43, as does division by two after reduction.
Bounded Delta permits only finitely many input odd steps on this path.
The input would then be even forever, forcing this nonzero rational
to have infinite two-adic valuation, a contradiction.

Thus no such finite closed set exists. For independent fair output bits,
every state of a finite box has a bounded-length route out with positive
probability. A uniform finite-state lower bound on that escape probability
proves survival probability zero. This is an all-box Haar-null result.
It does not exclude any specified positive integer, or even a countable
collection of exceptional originals. The all-zero output used in the
argument is a formal two-adic path, not an allowed positive source.
The corresponding output bit in a binary input parameter can be
complemented by a prefix-dependent bit; it need not literally equal
the input bit six places later.

## Finite drift is not an infinite carry comparison

An input of depth two with one extra even step every four returns has
multiplier (9/8)^4/2<1. Thus a family allowing that spacing is not
uniformly drift-positive. A retained positive three-divisible completion
of this pattern, with full initial D=12, first violates its forward
J9 floor at clock 254. Its exact word, padding and least ternary lift
are reconstructed by the evidence.

Even on a finite positive-drift word, at horizon H the computable excess
is C_H=L_y(H)-a0 L_x(H), and the exact decomposition is

    b_t=C_H P_y(t)+a_t P_x(t)(L_x(H)-L_x(t))
                         -P_y(t)(L_y(H)-L_y(t)).

The terms can cancel. Without certified infinite tails these are not
the infinite excess and tail terms. Enlarging H while changing the
positive original is also not a limit on one original. No such finite
test refutes the supplier at a hypothetical divergent minimum.

## Three disjoint non-H2 schedules defeat a geometric density step

For j>=0 let l_j=floor((3/2)^j) and s_j=sum_(i<j) l_i. Partition
nonnegative integer clocks into [s_j,s_(j+1)). For each colour c in
{0,1,2}, set its parity to odd on the intervals j=c modulo three and
even elsewhere. The three odd sets are disjoint. Define d_c(t) to be
the length of the remaining odd run when t is odd, and zero otherwise,
and D_c(t)=sup_(u>=t)(3d_c(u)-2(u-t)).

For each fixed t the future run-start contributions tend to minus
infinity: s_j is asymptotic to 2l_j, so 3l_j-2s_j is asymptotic to
-l_j. Thus D_c(t) is finite. If j has colour c, its next same-colour
run at j+3 already contributes

    3l_(j+3)-2(s_(j+3)-s_j) = (5/8+o(1))*l_j

at s_j. This contribution only increases as t approaches s_(j+3).
Hence D_c(t) tends to infinity for each colour. Nevertheless, its
occupation fraction immediately before the next same-colour run tends
to

    [l_j/(1-(2/3)^3)]/[2*(3/2)^3*l_j] = 4/19 < 2/5.

Consequently D(t) tending to infinity does not imply lower odd density
at least 2/5, and does not force three such schedules to overlap.
This is a parity-schedule countermodel, not a realization by three
ordinary positive integer orbits or a counterexample to L527.
An arithmetic relation between actual originals would be additional
input and has not been supplied by this geometric argument.

## Native controls

For multiplier p and odd constant sigma, use Z=(p-2)x+sigma. Then
Z'=pZ/2 on an odd step and Z'=(Z+sigma)/2 on an even step.
The positive ternary coordinate is x+1; the signed ternary coordinate
is x-1 and reverses the even deposit; the quinary coordinate is 3x+1.
For the latter, (T5(7)+1)/(5/2)=38/5 differs from 8. An
even-deposit-only computation with initial x+1 therefore does not
evaluate the claimed quinary completed coordinate.

Native signed cycles through 1,5,17 have period multipliers
3/2,9/8,2187/2048; native quinary cycles through 1,13,17 have
25/32,125/128,125/128. A numerical factor greater than one in an
incorrectly transferred depth bound cannot make every quinary envelope
infinite: the cycle 1,3,8,4,2 has finite D5(1)=6 for depth v2(3x+1).
The ternary finiteness cutoff uses 27<32, and the distinct-integer
reciprocal input used by L4676 has a ternary compression threshold.
Neither is transferred to multiplier five.

The [[theory/g2_divergence/L4686_guarded_sparse_gap_descent/evidence/_index|retained exact evidence]]
replays the finite cases, native cycles and finite reference paths.
The all-box, all-clock and limit statements above use their stated
arguments. None supplies the original-source comparison and full-D
envelope required by the unrestricted descent.
