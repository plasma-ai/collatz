---
name: research/g0_cycles/nonaffine_words/source_admission
desc: "Exact source-admission obstructions, cyclic carry constructions and nonlinear product codes with open ordinary coverage."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-12-09T06:46:49Z
---

# research/g0_cycles/nonaffine_words/source_admission

[[research/g0_cycles/nonaffine_words/_index|..]]

[[research/g0_cycles/nonaffine_words/source_admission/binary_carries|binary_carries]]: Boolean and cyclic binary-carry folds have decorated inverses but do not force ordinary target admission.

[[research/g0_cycles/nonaffine_words/source_admission/evidence/_index|evidence/]]: Deterministic exact replay of native admission, fold controls, binary carries and nonlinear product-code tests.

[[research/g0_cycles/nonaffine_words/source_admission/fold_tests|fold_tests]]: Signed-mass obstruction, variable forcing and precise circuit and cyclotomic counterexamples.

[[research/g0_cycles/nonaffine_words/source_admission/product_codes|product_codes]]: Literal quadratic product rows, a complete zero-offset classification and the bounded-offset obstruction.

[[research/g0_cycles/nonaffine_words/source_admission/product_graph|product_graph]]: A finite source-relative product graph has a literal inverse and conditional height descent, with closure and primitive period open.

***

The target is
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526, the absence of nontrivial positive shortcut cycles]].
The argument below is incomplete. Exact algebra, two author-recorded
obstructions, finite controls and conditional constructions are separated
from the missing ordinary source-coverage implication.

## Whole-source sketch

If L526 fails, choose a positive ordinary cycle least in the original
lexicographic rank (K,M): actual primitive odd period, then odd maximum.
For its exponent word w=(e_i), put

    A=sum_i e_i,
    C(w)=sum_i 3^(K-1-i)2^(sum_(j<i)e_j),
    D(w)=2^A-3^K,    q(w)=|D(w)|/gcd(D(w),C(w)).

Every source phase is a positive odd integer, and full fixed-point
admission says D>0 and D|C. Multiplying the literal rows gives
log2(3)<A/K<2 because a nontrivial ordinary cycle has every odd phase
at least 3. No even totals or repeated presentation is assumed.

Split according to whether an original rotation has halves u,v with
length t and clock R, so K=2t,A=2R. Write

    D_h=2^R-3^t,  E=2^R+3^t,
    Sigma=C(u)+C(v),  Delta=C(u)-C(v).

At odd forcing d the literal opposite phases satisfy

    D_h(x+y)=d Sigma,       E(y-x)=d Delta.              (1)

Both D_h,E are odd and coprime. Composing the half words gives
C(uv)=3^t C(u)+2^R C(v). Reduction modulo each factor of
D(uv)=D_h E gives

    q(w)=[D_h/gcd(D_h,Sigma)] [E/gcd(E,Delta)].          (2)

Ordinary admission requires both full cancellations. Call E|Delta
plus linkage. The other cancellation cannot be omitted.

**[GAP8, open.]** From this complete ordinary half source, construct a
positive nontrivial ordinary target of smaller actual (K,M), or exclude
the source. Integer seeds such as oddpart(x_i+x_j) are genuine positive
integers below M, but their useful eventual returns are unproved.
Source-selected signed dyadic seeds permit much larger initial heights;
closure, nontriviality and rank still have to hold together.

**[GAP5, open.]** Construct such a target or exclude the source when no
original equal-count half exists, including coprime (K,A). The
[[theory/g0_cycles/L2829_cyclic_barycentric_desubstitution/_index|constant-odd-mass fold]]
has an exact literal consumer and full denominator guard on its stated
class, not uniform coverage. The
[[research/g0_cycles/nonaffine_words/source_admission/product_graph|source-relative product graph]]
can be defined without a common block divisor, but its closed-state and
primitive-period supplier is open.

A lower nontrivial target contradicts leastness. Closing both gaps proves
L526, while L526 makes their source domains empty. Thus their conjunction
on this least-source domain is equivalent to the target; it is not an
independently confirmed strictly weaker keystone. No implication to a separate
recognized published open problem is asserted.

## Forcing algebra and its exact scope

For odd d with 3 not dividing d and 3z+d nonzero,

    gcd(T_d(z),d)=gcd(3z+d,d)=gcd(z,d),
    T_d(gz)=g T_(d/g)(z),       g|d.

Division by a power of two preserves an odd gcd. In particular a seed
built from a scaled ordinary source N*x_i by signed dyadic pairs and odd
parts is N times an ordinary seed. A conductor-prime removal argument
has no such prime at d=1. This is an obstruction to that argument, not
to every native theorem specializing to d=1.

For any positive literal target word f at forcing d, q(f)|d. If
D(f) is coprime to d, this implies q(f)=1. Conversely q(f)|d and
the required sign realize the full integer cycle: the initial point is
d C(f)/D(f), and the word's successive odd rational phases have the
same odd denominator. No condition merely on the radical suffices.

Both cancellations in (2) imply x+y and y-x are multiples of d.
Since d is odd, d divides x,y, then every source phase. Thus both
cancellations characterize reduced conductor 1, including scaled
ordinary cycles at ambient d>1. They do not characterize d=1 itself.

If a seed z follows n letters u of clock U and enters a primitive
cycle f, its exact certificate is

    (3^n z+d C(u))/2^U=d C(f)/D(f).

This is a necessary return equation. It does not prove that every
possible selection proof must prescribe f in advance; an invariant
finite integer set could force a return without a preselected word.
No such useful set is constructed here.

A presented word f!=(2) need not be nontrivial: (2,2) has D=C=7 and
phases (1,1). Test the actual primitive target. On the half-count
consumer R/t<2 already excludes every presentation (2)^j.

## Native counterexample and live guard

[[theory/g0_cycles/L11647_plus_linked_native_minimum/_index|L11647 classifies the native forcing-191 control]].
Its plus-linked word has counts (24,46), minimum 47 and maximum 1519,
and is least among all non-distinguished positive cycles at that forcing
in the original rank. No method can supply a lower non-distinguished
target there. This refutes unguarded native useful-return coverage.

The minimum is below 3d. The supplier with minimum at least 3d remains
open; neither this counterexample nor A/K<2 removes that guard. The
specified 60-forcing search in the evidence recomputes the least
non-distinguished periods with cap 160 using complete minimum bounds. It finds 45 least-period cycles at
42 forcings, with 18 forcings having no nontrivial cycle in that range.
Four least cycles are plus-linked, at d=977,1459,2311,2441. None of
all 45 has minimum at least 3d. This finite absence is no uniform
native theorem and is no ordinary-source exclusion.

## What the tested replacements establish

The [[research/g0_cycles/nonaffine_words/source_admission/fold_tests|fold tests]]
prove an alternating-sign obstruction and retain exact circuit-count,
cyclotomic and ramification failures. Their conclusions apply to the
displayed formulas; no universal classification of non-affine operations
is inferred.

The [[research/g0_cycles/nonaffine_words/source_admission/binary_carries|Boolean and cyclic-carry transducers]]
have literal word outputs and decorated inverses. The successful native
outputs pass complete conductor checks. Target admission does not follow
uniformly from source admission, and the prime rational controls expose
that gap. Half-carry midpoint decoding remains a separate membership
problem.

The [[research/g0_cycles/nonaffine_words/source_admission/product_codes|nonlinear product-code analysis]]
uses the actual source value and exact inverse quadratic equations.
[[theory/g0_cycles/L11648_bounded_offset_product_code/_index|L11648 excludes the equal-clock, bounded-offset subclass]].
Its tested repair allows source-relative offsets and unequal clocks;
finite valid prefixes do not establish closed-state coverage.

The primary remaining test is useful-return selection on guarded whole
ordinary sources, using both cancellations in (1). The nonlinear repair
has the distinct, precise obligation that some closed source-derived
state have an actual factor period at most K. Neither missing input is
false on an ordinary nontrivial cycle here; both are unknown.

## Evidence and controls

The [[research/g0_cycles/nonaffine_words/source_admission/evidence/_index|deterministic evidence]]
retains every finite domain used on these pages. All conclusions are
author-recorded, with no independent tier. Required controls retain their
actual primitive words, signs and forcing: 3x-1 through 5 and 17,
5x+1 through 13 and 17, negative unit cycles, changed-forcing ordinary
cycles, and the rational source of conductor 13*186793. The failed
inverse and denominator-7/3/139 projections remain in
[[research/g0_cycles/primitive_parity_bridge/phase_gap_closure|the parity-bridge failure record]].
L2392 is cited for context only: its bounded dyadic-pair obstruction is
not a theorem about every non-affine operation.

The [[research/g0_cycles/nonaffine_words/residue_lag_transport/_index|residue-conditioned word construction]]
provides a separate conditional consumer: source-residue lag interpolation,
full modular phase-image matching and constructive carry-lap lifts. Its
[[research/g0_cycles/nonaffine_words/residue_lag_transport/supplier_limits|supplier limits]]
distinguish necessary target admission from unsupported claims that every
nondyadic or dynamical construction must be circular. Neither the pair-return
supplier nor the product graph is discharged by these identities.
