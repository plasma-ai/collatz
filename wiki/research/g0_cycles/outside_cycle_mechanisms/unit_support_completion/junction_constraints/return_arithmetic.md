---
name: research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_constraints/return_arithmetic
desc: |
  Exact return constraints, reduced norm ideals, monomial unit isolation, and the complete payment condition for block exchanges.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T20:46:02Z
---

# research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_constraints/return_arithmetic

***

The target is exclusion of nontrivial positive ordinary unit-3 cycles.
This page records the source half of the
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_constraints/_index|integral Pell-junction sketch]]. All results are author-recorded.
The integral consumer and source extraction are separate obligations.
A solved numerical curve, a finite parameter bound, or an ordinary open
path does not produce an admissible junction in a closed source.

## End-to-end sketch and current standing

Freeze a least-period positive odd countercycle, rotated to its minimum,
with literal rows 3n_i+1=2^a_i n_(i+1). For a descent argument choose
one with the least minimum among all countercycles. Let k be the length,
A the exponent sum and E_i the prefix sums. Then

    C_w=sum_i 3^(k-1-i)2^E_i, D_w=2^A-3^k>0,
    n_i=C_(rotation_i w)/D_w.

Every source state is an odd integer prime to three. Full unit indices
refer to the least positive integer-coefficient norm-one unit in each
squarefree field. They cannot be replaced by conic indices. An even
full index means a square successor, and needs separate treatment.

| Link | Standing | Exact obligation |
| --- | --- | --- |
| Actual row units and conditional conic/cubic identities | Proved identities | Retain the same integer endpoints and full indices. |
| Source extraction [GAP 1] | Open | Force a nonbase proportional junction with the prescribed odd full indices, or provide a paid ordinary descent target. |
| Matched separation and finite parameter ceiling | Provisional author results L10642 and L10643 | Their use remains conditional without independent examination; a finite ceiling is not emptiness. |
| Two numerical calibration pairs | Author result L10644 | Fixed-curve classifications only. |
| Uniform integral consumer [GAP 2] | Open | Exclude the remaining matched region and unequal powers with every index, square-class and divisibility guard. |
| Alternative descent [GAP 3] | Open | Construct a nontrivial positive ordinary target and prove a strict decrease of the cycle minimum. |
| Whole-target conclusion | Conditional only | GAP 1 plus a complete consumer, or a complete ordinary descent, would exclude the source. |

A nontrivial cycle has an exponent-one row because otherwise every state
greater than one decreases. That row has odd full index, but the index
can be one. Neither properness nor proportionality of adjacent cores is
forced. The hypothetical all-fundamental cycle is a remaining source
case; no example of such a native countercycle is asserted.

Conditional on L10642, the sharper supplier of a proper matched
incoming-exponent-one junction is equivalent to cycle exclusion: the
forward direction feeds that exclusion, and the reverse is vacuous. It
is not an independently confirmed weaker keystone. No additional recognized
published open problem with a proved implication to or from the source
supplier is identified here.

## What closure and finite itineraries actually imply

Writing n_i=d_i t_i^2, the weighted sum of row quadrics

    q_i(X,Y)=2^a_i d_(i+1)Y^2-3d_i X^2,
    lambda_i=3^(k-1-i)2^E_i

cancels every intermediate square and equals D_w d_0 t_0^2. At the
cycle each q_i equals one, giving C_w=D_w n_0. This is the same closed
linear system in the states. It does not show that nonlinear integer
consequences of that system are inaccessible.

[[theory/g0_cycles/unit_support/L10646_repeated_fundamental_itineraries/_index|L10646 supplies arbitrarily large all-fundamental ordinary representatives of every finite repeated word]].
The residue class is C_w/D_w modulo M=2^(RA+1), and a density-zero
Chebyshev count removes all nonfundamental traces in the fixed finite
window. Exact return is absent. For reduced positive C_w/D_w=c/d,
a nonperiodic representative satisfies d n_0-c=M z!=0. If M>c,
positivity forces n_0>=(M+c)/d. Thus this local obstruction leaves
return-dependent or height-dependent extraction open; it does not
exclude every arithmetic-geometric use of the actual closed source.

## Other closure reformulations and their limits

Let m>1 be odd, assume gcd(A,k)=1, and put theta^k=2. In this
paragraph C_w=sum_i m^(k-1-i)2^E_i. Since X^k-2 is Eisenstein,
theta has degree k. In Z[theta] set

    F_w(theta)=sum_i theta^[A(k-1-i)+kE_i].

Choose integers x,y with kx+Ay=1. Modulo D=2^A-m^k, both two and m
are units, and r=2^x m^y satisfies r^k=2,r^A=m. Evaluation at r
therefore maps Z[theta] onto Z/D and kills theta^A-m. Multiplication
by theta^A-m has determinant of absolute value |D|: the conjugates
of theta^A run through the k roots of X^k-2^A, since gcd(A,k)=1.
The ideal (theta^A-m) and the evaluation kernel have the same index,
so they are equal. Evaluation sends F_w to C_w. Consequently

    D divides C_w iff theta^A-m divides F_w in Z[theta].

This is ordinary numerator divisibility in another ring, with the
positive-state and exact-offset guards still needed for a cycle.
There is an explicit cofactor formula for actual unit-offset rows:

    F_w=(theta^A-m)G_w,
    G_w=sum_i n_i theta^[A(k-1-i)+kE_i].

Indeed, substitute 1=2^a_i n_(i+1)-m n_i in each term of F_w;
the first sum is theta^A G_w after cyclic reindexing. The exponents
modulo k are distinct. Thus each power-basis coordinate of G_w is
one actual state times a power of two. The quotient is not a new
smaller target. At offset q the same calculation gives qF_w instead
of F_w. The exact controls include the two native 5x+1 cycles,
whose coefficient vectors are (332,264,208) and (432,344,272), and
the trivial unit-3 row with vector (1).

An actual unit-3 triple has another row-local twist representation.
Write 3n_prev+1=c_in n and 3n+1=c_out n_next. Set

    x=3c_in n, y=3c_in,
    delta=3c_out n_prev n n_next.

Then (x-3,x,x+c_in)=(9n_prev,3c_in n,c_in c_out n_next), so

    delta y^2=x(x+c_in)(x-3).

This identity needs no proper index or proportional-core hypothesis.
Around a cycle, product delta_i has square class
3^k 2^A product n_i. The all-fundamental ordinary triple 7->11->17
already has such a point: c_in=c_out=2,delta=7854,(x,y)=(66,6).
This is the baseline cubic calibration after its stated scaling.
An interior point of an open path does not supply a periodic return.

Likewise, defining sinh^2 h_i=3n_i and cosh^2 h_i=3n_i+1 gives
sinh h_(i+1)=sqrt(3/2^a_i) cosh h_i. With eta_i=exp(2h_i),
the rows imply

    product coth^2 h_i
      =product (eta_i+1)^2/(eta_i-1)^2=2^A/3^k.

This necessary product identity contains no full index. Alone it is
not the individual row equations or the full cyclic system. Neither
this identity nor the twist identities prove that all nonlinear
consequences of exact ordinary closure are row-local. Fixed-word
rigidity already excludes a distinct completely matched Chebyshev
lift preserving the exponent word, without consuming a separation
conjecture for unequal or large-exponent junctions.

## Norm ideals and unit mixing: tested source repairs

[[theory/g0_cycles/unit_support/L10647_reduced_return_norm_ideals/_index|L10647 repairs conductor-prime splitting by first reducing the return fraction]].
For coprime c,d the norm element gamma=6c+d+2sqrt(3c(3c+d)) satisfies
(gamma)=a^2 and Norm(a)=d. The square-ideal condition holds for every
such rational word; gamma/d is integral exactly when d=1.
Principality alone is insufficient: the literal unit-3 cycle
(101,175,143,119)/47 has a principal norm-47 ideal but is not ordinary.
The raw unreduced assertion is false at w=(1,2,3,2), C=133,D=175,
where the divisor 7 is inert in the row field Q(sqrt(4674)).

At d=1 the ideal is already trivial and supplies no proper index. A
stronger simultaneous ideal invariant of all rows is not constructed.
The first tests decide against the individual-row class test as an
ordinary-target selector; they do not prove a barrier for every ideal
construction.

[[theory/g0_cycles/unit_support/L10648_quadratic_unit_monomial_isolation/_index|L10648 prevents monomial mixing of distinct quadratic norm-one units into a new quadratic unit]].
On a simple all-fundamental source the fields are distinct, since a
repeated least unit would repeat its state. Only a power of one original
unit survives the monomial test. If rowwise powers close with the same
word, fixed-word rigidity makes them the original tuple: differences
multiply by 3^k/2^A around the cycle. Sums and general correspondences
are outside this obstruction; no matched ordinary target from them is
supplied here.

## Single adjacent swaps cannot pay the whole conductor

Swapping adjacent a_i=a,a_(i+1)=b changes the numerator by

    3^(k-2-i)2^E_i(2^b-2^a).

For an ordinary unit-offset source, exact payment requires
D_w|(2^|a-b|-1). But
[[theory/g0_cycles/unit_support/L10650_positive_conductor_gap/_index|L10650 proves D_w>2^(A-k)]],
while |a-b|<=A-k. Every nonidentity single swap therefore fails to
produce an ordinary target. This is a complete obstruction to that
operation, not a proof that the source does not exist. The theorem
uses the published Matveev Theorem 2.1, one rational logarithm
certificate, and 44 exact small cases; it is not an extrapolation
from a bounded scan. The two-edit rigidity assertion L2939 for presentations of length at
least 512 is contextual; this gap proof does not consume it.

## Longer block exchanges: exact repair and missing selector

For a nonempty block u define its length p, exponent sum U, numerator
C_u and conductor D_u; let v have corresponding q,V,C_v,D_v. Direct
composition gives

    C_(uv)=3^q C_u+2^U C_v,
    C_(vu)-C_(uv)=D_v C_u-D_u C_v=:Delta(u,v).

In a word sigma*u*v*tau, the full numerator change is

    C_(sigma*v*u*tau)-C_(sigma*u*v*tau)
      =3^len(tau) 2^sum(sigma) Delta(u,v).

The total conductor D_w is unchanged. Given a positive ordinary source,
D_w is prime to six, so the target is ordinary exactly when
D_w|Delta(u,v). This is payment of the whole conductor. Indeed the
rotated numerators obey 2^a_i C_(i+1)=3C_i+D_w; their oddness gives
odd integer target states and exact exponents. Positivity follows
from positive numerators and D_w>0.

A countercycle has an exponent one, and exchanges preserve that multiset;
therefore an ordinary target cannot be the trivial odd cycle or its
repetition. Strict decrease is still separate. If the source is anchored
at its minimum and the displayed target start decreases, the target's
minimum is smaller. Without that anchoring, a smaller numerator alone
need not decrease the minimum. Exchanging two blocks that make up the
entire word merely rotates the cycle and never decreases its minimum.

The finite first test checks 165656 exchanges of initial consecutive
nonempty blocks with a nonempty suffix, for positive-conductor words of
lengths three through eight on {1,2,3}. Eight have nonzero defect divisible
by the conductor. Four nonrotational negative-defect witnesses are
retained in the executable evidence. For example

    w=(3,1,2,1,1), w'=(1,2,3,1,1), D_w=13,
    C_w=761, C_w'=527, Delta=-26.

The two exact rational cycles are

    (761,287,437,331,503)/13,
    (527,797,601,227,347)/13.

Their minima fall from 287/13 to 227/13. These are rational unit-offset
cycles, or after clearing actual offset-13 cycles. They are not native
ordinary unit-offset sources. Conversely (2,1,3,1,1)->(1,3,1,2,1)
has conductor 13 and smaller numerator 581->503 but its minimum
increases from 251/13 to 287/13. This refutes the unanchored rank
inference, not the anchored conditional criterion.

The precise open repair is a selector, using the actual closed
least-minimum ordinary source, which produces a paid, nonrotational
block exchange or a realized sequence of exchanges with a strict
minimum decrease. No such selector is proved. Formal sums of signed
defects must be realized by one actual word; a count, support-generation
claim or zero-sum assertion without that construction is not a target.

## Controls and next mathematical input

The [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_constraints/evidence/_index|exact evidence]] retains both native 3x-1
cycles through 5 and 17, both native 5x+1 cycles through 13 and 17,
and literal unit-3 rational cycles through 5/7 and 19/5. Their offset
clearings are exactly seven and five. The ideal example clears to 47,
and block examples to 13 or 1631. No changed-offset cycle supplies
ordinary new-conductor divisibility for offset one.

The sign +1 and positivity make D_w positive. The multiplier three
enters the conductor gap. The literal unit offset makes the divisor
D_w, instead of D_w/gcd(D_w,offset). Unit mixing and fixed-word
rigidity work equally on the control maps, so they are method
obstructions only and carry no favorable cycle exclusion.

The best tested source repair is the larger block commutator, whose
first test escapes the single-swap obstruction. Its missing input is
a source-conditioned construction, not an additional finite census.
A successor attempt should derive the paid defect and strict rank
from exact ordinary closure, or state precisely why a proposed
construction cannot do so. On the separate integral side,
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_constraints/integral_lattice|signed defect tubes and dual vectors]] retain
the exact conic equations but still require uniform separation.
Neither next idea is an established keystone or a proof of L526.
