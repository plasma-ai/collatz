---
name: theory/g0_cycles/L2122_forcing_modified_macro_minimum/_proof
desc: "Modulo-seven legal positions determine a global macro minimum, with exact primitive same-orbit controls at the first count."
tags: []
sources: []
created: 2026-10-26T20:13:56Z
updated: 2026-10-26T20:13:56Z
---

# theory/g0_cycles/L2122_forcing_modified_macro_minimum/_proof

***

Use p=3^12,q=2^17,s=3^10,r=2^16,K=111031013, with the two maps
specified on the claim card. For any word let its unreduced affine map
at unit forcing be (p_T X+c_T)/q_T; at forcing d its fixed point is
d*c_T/(q_T-p_T). The coordinate relation is 6487Y=288W+70025d.

Take n=59+6j for j>=0, m=4, D=q^4 r^n-p^4 s^n and d=D/7.
An exact comparison gives q^4*r^59>p^4*s^59, and r>s, so
D>0 throughout the family. Here 7 divides D, d is a positive odd integer, and the macro length
N=n+4 is divisible by three and odd. To compute the unit-offset
numerator c_T modulo seven, set forcing to one in the affine maps.
Their denominators are units and their reductions are

    A(W)=2W+4, B(W)=2W.

A word with its As at chronological positions j_0,...,j_3 has slope
one and zero unit-forcing offset modulo seven exactly when

    sum_i 2^(-j_i)=0 mod 7.                            (4)

This zero unit offset is precisely ordinary closure at forcing
d=D/7, because its fixed point is c_T/7. W and Y
give the same test: 6487 and 288 are units modulo seven, and their
offsets satisfy 6487 c_Y=288 c_W+70025D.

## No one-run or two-run target: proved for the whole count cell

A^3 is the identity modulo seven. In a two-run word with A-run sizes
1 and 3, the sole remaining A has nonzero offset, regardless of the B
placements. For run sizes 2 and 2, A^2(W)=4W+5. Its total offset is a
nonzero unit times

    5(4*2^b+1).

Since 2^b belongs to {1,2,4}, this never vanishes modulo seven. A single
A-run likewise reduces to one A because A^4=A. These exhaust the
positive splits of four As. Consequently **no rearrangement at these
counts and forcing has an ordinary closure with one or two A-runs**.

This does not classify the entire recursive grammar or exclude every
shorter-count target. It refutes the particular endpoint assertion that
fixed-count rearrangements always reach at most two A-runs, at arbitrary
forcing.

## An explicit global minimum: proved for the whole family

Every macro minimum precedes A. Cut there, so j_0=0. The three possible
weights 2^(-j) are 1,4,2 for j=0,1,2 modulo three. Among four weights,
one already equal to 1, condition (4) leaves only these four earliest
position tuples:

    (0,3,6,7), (0,3,4,6), (0,1,3,6), (0,2,5,8).

For a fixed residue tuple, greedy placement gives a componentwise lower
bound on all its positions. The tuple (0,1,3,6) is componentwise no
greater than each of the other three. In W, A increases positive
values and B decreases them. Their
Y closures are related by a strictly increasing affine map, so a
minimum precedes A there too. Moving an A earlier across a B strictly
decreases the unreduced offset: c_(BA)-c_(AB)=(r-s)K>0 in W and
288K>0 in Y. Inside a word this is multiplied by its positive prefix
denominator and suffix numerator. Intermediate permutations need not
be integral for this exact
offset comparison. Thus the unique minimum at a cut before A is

    A^2 B A B^2 A B^(n-3),
    equivalently gaps (0,1,2,n-3).                     (5)

It is integral at forcing d because its position weights are 1,4,1,1.
The source exists and has three A-runs, yet no integral fixed-count
permutation has a smaller cycle minimum. The obstruction therefore
survives allowing every rearrangement of the letters.

An independent exhaustive check at n=59 enumerates all
binomial(62,3)=37820 weak four-part gap compositions. Exactly 5320 cuts
are integral, their A-run counts are 3 or 4, and the minimum is
(0,1,2,56). At its preminimum cut there are five nonzero protected
bounded transports; each has a nonintegral target. This check agrees
with the general four-pattern proof instead of replacing it.

## A genuine single positive orbit and the lost unit premise

For n=59, both the original gaps (12,13,14,20) and the minimum gaps
(0,1,2,56) expand to one primitive positive ordinary 3x+d orbit. The
source starts at Y=d c_Y/D. Start with the light seed Y and alternate
the second and first physical words below while reading the macro word
twice (its length is odd):

    A first:  (2,1,2,1,2,3,1,3,1,1,2,1)
    A second: (1,1,1,1,1,2,2,1,1,1,1,1)
    B first:  (2,1,2,1,3,1,1,3,4,1)
    B second: (1,1,1,1,2,2,1,2,1,1).

The first traversal exchanges the seed orientation; the second closes
it. The [exact checker](evidence/main.py) verifies every valuation of 3x+d, positivity,
closure and all 1276 distinct orbit values, so no primitivity shortcut
is used. Both sources have

    (K_source,A_source)=(1276,2024),
    (t,a)=(638,1012), H_min=0, H_max=3.

Their unit differences U^(d)/d are nonzero ordinary integers, ranging
from -5 to 5. Their unit sums S^(d)/d are nonintegral. Thus the failure
is not explained away by rational U, lack of positivity, repeated
presentation, or two unrelated orbits. It **does** change literal
forcing: full ordinary unit S is absent. Neither source refutes H.
Nor was the full literal (638,1012) half cell asserted empty; the
nonexistence statement above concerns at most two A-runs in the macro
count cell only.

## Ordinary-source scope

All divisions used for the macro closures are explicit: D is positive
and divisible by seven, the selected offsets are divisible by seven,
and every phase is ordinary by the odd-conductor/dyadic-denominator
argument. The physical construction uses exact valuations at each
step, verifies closure and checks all values are distinct. Thus the
example does not rely on repeated presentations or unrelated orbits.

The absent premise is ordinary unit S. Requiring it restores the
original ordinary unit source, which this theorem does not construct.
The minimum statement concerns this fixed-count macro cell and forcing;
it supplies no proof or refutation of occupancy of the literal physical
half cell and no primitive-period descent for the original selector.
