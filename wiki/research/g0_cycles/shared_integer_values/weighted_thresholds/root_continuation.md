---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/root_continuation
desc: Integral cut roots realize their local prefixes, large closed-source affine classes can share one root, and global continuation or distinct-class incompatibility remains open.
tags: []
sources: []
created: 2026-10-27T15:00:00Z
updated: 2026-10-27T16:42:13Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/root_continuation

***

The target is to exclude every nontrivial positive integer cycle of
2^e_i y_(i+1)=3y_i+1. The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/certified_cuts|certified
cut construction]] supplies actual weighted rank cuts divisible by M
and of absolute value less than M. Such a cut must vanish on an
integer source. Its unique affine root then becomes a candidate for the
same actual vertex in both incident equations.

## Current implication and the exact open input

1. Retain a primitive connected source with all y_i>1 and its literal
   unit equations. Select two equal-size vertex subsets whose combined
   past and future residues agree, and compare their actual sums.
2. The modulus and size consumer is proved. At the first support each
   simple cut has F=(U*y_a+V)/2^S with gcd(U,6)=1. A same-sign
   affine representation or an inadmissible root proves nonvanishing.
3. If its root t=-V/U is a positive integer, continue that one integer
   through every literal row. A wrong exponent, failure of positivity,
   or unequal closing endpoint excludes the proposed word. A second
   genuinely different certified cut can instead force an incompatible
   value at a shared anchor. These are proved conditional consumers.
4. **[GAP]** For every nontrivial unit source, supply a certified cut
   with an inadmissible root, a forced continuation failure, or an
   incompatible root from a different cut. Positive-affine selection
   remains a parallel sufficient option. The uniform supplier is
   unknown and unproved here.
5. If a candidate instead follows all rows and closes at the same
   positive integer, the criterion accepts an integer cycle. Excluding
   all nontrivial instances of that case is the original target. No
   strictly weaker keystone or independent refutation of the target is
   claimed.

This adds an explicit root consumer to the earlier rectangle and
[[research/g0_cycles/shared_integer_values/weighted_thresholds/coupled_intervals|coupled
endpoint construction]]. The endpoint criterion L2588 retains its
target-equivalent zero gap. The new cut selection gap is not proved
strictly weaker or equivalent to that complete criterion.

## Integral roots cannot fail inside their supported prefix

[[theory/g0_cycles/L2589_integral_simple_cut_roots/_index|L2589 proves]]
that every integral root of a balanced simple affine form realizes all
prescribed odd rows through its last support, for any odd multiplier and
offset. Thus looking for a parity failure inside that prefix cannot
repair the gap. The elementary counterexamples on its proof page show
why arbitrary coefficient multiplicities and odd support size are
different cases.

Both-incidence certification protects more. For the unit map, suppose
F=(U*y_a+V)/2^S, M=2^g*3^h, and t=-V/U is an integer. Since
gcd(U,6)=1, the certified congruence gives

    y_a=t modulo 2^(S+g)*3^h.

The ordinary future residue then makes t realize every future block
whose cumulative exponent sum is at most S+g-1. To see this directly,
unroll a block of total exponent s below S+g. Its affine numerator
at t differs from that at y_a by a multiple of 2^(S+g), while its
actual rational endpoint is odd. The numerator at the integer t is
therefore divisible by exactly 2^s, giving an odd integer endpoint.

The same t realizes the h incoming rows. Repeatedly use
t_prev=(2^e*t-1)/3. The incoming residue makes every quotient
integral. Each is odd and positive for t a positive integer. For the
iteration of the congruence, remove its first incoming term and divide
the remaining residue by 3, reducing the prescribed ternary depth by
one. Each row acts on the same propagated integer, rather than on an
independently chosen residue representative.

Consequently the first failure must lie outside this protected
portion or at genuine closure. This is a structural restriction on the
zero handler, not evidence for its success on every source.

## Large classes and the repairs they permit

Associate to each equal-cardinality subset its affine point (A_T,B_T).
Two coordinatewise comparable distinct points give a same-sign affine
difference after choosing orientation. A tempting replacement for
nonvanishing is therefore a bound on the antichain size in one short
residue class.

[[theory/g0_cycles/L2590_closed_affine_antichains/_index|L2590 refutes
a subexponential width bound under weak positivity and rational closure]]:
the primitive coprime word (1,2,...,2) gives binomial(R-1,m)
distinct incomparable points in an interval shorter than 6, all with
one residue modulo 24. Their common root is 1, so the explicit domain
x>1 repairs this family.

That domain repair does not make common integral roots impossible.
[[theory/g0_cycles/L2592_integral_root_antichain_example/_index|L2592 gives
3242308 points with common root 31]] on a primitive source with
(K,E)=(63,100), gcd(K,E)=1 and every closed rational value greater
than five. All points lie on B=10014-31*A, their numerical values
occupy an interval shorter than 3, and their collective residues agree
modulo 12. Within that class, every pair imposes the same admissible
integer root. No number of repeated comparisons inside the class can
produce incompatible roots.

[[theory/g0_cycles/L2591_ordinary_prefix_rational_shadows/_index|L2591
explains the phenomenon for arbitrary fixed ordinary prefixes]] by
appending a long expanding run and one long division. Its sequence
makes local zero relations arbitrarily small and nonzero on actual
closed rational sources while retaining their integer roots. The theorem
does not assert coprimality of every resulting (K,E); the finite
63-state example separately meets that condition.

Both proposed repairs pass their first tests on the 63-state example.
The common root 31 reaches 53 after the 37-row prefix, but its next
proposed exponent one is wrong because 3*53+1=160 has valuation
five. A different class supplies y_37-y_1, between 6 and 7 and
divisible by 12, whose root at phase 37 is the noninteger
12023442669499/1170495537221. Thus the antichain controls rule out
the stated counting shortcuts, not whole-source selection or continuation.

## Reanchoring one cut recovers exactly the closing defect

Let F_a(x) unroll the cut from phase a for one full word without
imposing closure. Set T_a(x)=(3x+1)/2^e_a and
T_full,a(x)=rho*x+Phi_a. Moving the initial term to the end gives

    F_(a+1)(T_a(x))-F_a(x)=c_a*(T_full,a(x)-x).

All other terms are identical under the change of anchor. If t_a
and t_(a+1) are the roots and A_(a+1) the second slope, then

    A_(a+1)*(T_a(t_a)-t_(a+1))
      =c_a*(T_full,a(t_a)-t_a).

At an unsupported phase compatibility is automatic. At a supported
phase it is exactly the full closing defect. Repeated rotation of one
equation therefore does not supply an independent global constraint.
A genuinely different class or a literal continuation failure is needed.

## Finite continuation tests and controls

The deterministic selector in the
[[research/g0_cycles/shared_integer_values/weighted_thresholds/evidence/_index|evidence
specification]] rebuilds the following distinct certified forms. They
are its selected outputs, not every possible cut on those words.

| Word | Cuts | Nonintegral root | Nonpositive root | Exponent mismatch | Closing mismatch |
|---|---:|---:|---:|---:|---:|
| mismatch17 | 223 | 219 | 3 | 1 | 0 |
| zero12 | 67 | 63 | 1 | 3 | 0 |
| complement30 | 2300 | 2300 | 0 | 0 | 0 |
| coarse37 | 2070 | 1367 | 4 | 581 | 118 |
| patch306 | 186 | 116 | 0 | 70 | 0 |
| bridge1277 | 6 | 6 | 0 | 0 | 0 |
| excursion_left | 18 | 18 | 0 | 0 | 0 |
| excursion_right | 36 | 36 | 0 | 0 | 0 |
| shadow63 | 5330 | 4407 | 34 | 889 | 0 |

All 1662 positive integral roots satisfy their amplified incoming and
outgoing congruences. All 1544 exponent mismatches occur at or beyond
the support span. The other 118 roots pass the full exponent word and
fail only the final equality of actual integers. For example, positive
phases (1,21) and negative phases (8,12) in `coarse37` force root
41 at phase 1; it follows all 37 exponents but ends at 35.

On the full 63-state source, 612 of the selector's 5330 forms also
have a same-sign representation at some anchor. The large common-root
class therefore does not exhaust its available cuts.

Every anchor of all eight literal integer controls is accepted by root
continuation with its actual multiplier and offset. The parity theorem
also holds on 3x-1 and 5x+1; it makes no exclusion claim. For the
negative-offset cycles, the positive-forcing height and monotonicity
arguments do not apply, and the full multiplier-three gain is greater
than one. For multiplier five, the forward affine slopes and incoming
moduli use powers of five, not three. For an odd offset d greater than
one, the affine carries, roots and cut values scale by d; a unit cut
can lose its strict size bound after integer clearing. The seventeen-state
offset-five and six-state offset-59 controls do exactly what integer
divisibility requires. The trivial unit cycle has no nonzero balanced
simple form and legitimately admits root 1.

The unresolved input is a whole-source argument forcing a bad
continuation or an incompatible weighted equation. The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/cut_coupling|unequal-weight
and literal-unit repairs]] show that another equation need not come
from outside the protected prefix: integer multiplicities can leave
the simple family while retaining both incidences. They still require
a nonzero strict input. Local parity, single-class size and reanchoring
one equation do not supply that input. All retained proofs and finite
checks remain author-recorded; L526 remains open.
