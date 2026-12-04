---
name: research/record_depth_duality/annular_cycles/carry_kernels
desc: |
  Complete fixed-return carry kernels, exact open-endpoint tuple transport,
  and the unpriced boundary defect in mixed characteristic blocks.
tags: []
sources: []
created: 2026-10-28T00:19:50Z
updated: 2026-10-28T02:15:44Z
---

# research/record_depth_duality/annular_cycles/carry_kernels

***

The [[research/record_depth_duality/annular_cycles/characteristic_composition|characteristic block recursion]]
retains the actual phase and the original source. The
[[theory/models_computation/L7971_characteristic_relative_return_exclusion/_index|fixed-return theorem]]
excludes relative triple returns for its blocks of lengths 41, 53, 306
and 665 at every diameter, and excludes every periodic power for the
first three. The next open link is an estimate for compatible open
segments under the nonperiodic mixture. The cyclic bound cannot be
used for those segments without pricing their boundary defect.

All results here are author-recorded. The
[[research/record_depth_duality/evidence/_index|evidence entry point]]
contains the complete finite checks. No independence, limiting
equidistribution or asymptotic inference from a finite census is used.

## Exact common-base counting

Use A(x)=2x/3 on 3Z and B(x)=floor((4x+1)/3), with corrections
delta(0,1,2)=(0,-1,1). A relative triple is (0,u,v), 0<u<v.
At B, one shared lower residue r in {0,1,2} maps it to

    (B(r+u)-B(r), B(r+v)-B(r)).

At A, r=0 and both offsets must be divisible by three. For a fixed
initial tuple, let each entering state have an integer mass. Send its
mass along every allowed residue edge and add masses that meet.
Starting with mass one on every 0<u<v<=M gives the exact number of
original base classes modulo 3^n whose whole triple stays within
diameter M for n letters. This is a count of classes together with
initial tuples, not a count of endpoints or a probability.

To see exactness, a prefix class rho+3^j h has current lower image
z+2^s h. Since 2^s is a unit modulo three, exactly one next digit
of h gives any prescribed current lower residue. At A the digit is
forced; at B there are three choices. Induction gives a bijection,
including at merging relative states. A sufficiently large positive
lift realizes the whole finite path as ordinary positive integers.
No infinite ordinary integer or prescribed small base is selected.

Let c_j=ceil((j+1)log2 3)-ceil(j log2 3), starting at j=0, and let
T3_c(M) be the greatest confined relative triple length under that
anchored driver. The exact finite values are:

| M | 6 | 12 | 24 | 48 | 96 | 192 | 384 | 768 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| T3_c(M) | 7 | 7 | 16 | 16 | 53 | 53 | 53 | 53 |

For each displayed M>=96, the masses at lengths 41,52,53,54 are
80,480,1440,0. The checker also compares the transfer count with
literal enumeration of every base modulo 3^n, for every binary word
of lengths 1 through 5 at M=5. These plateaus do not refute an
asymptotic diameter-dependent law.

There is an elementary lower family at every n. Start from
3^n t,3^n(t+1),3^n(t+2), t>=1. All first n divisions have zero
correction, and their diameter at time j is

    2 * 3^(n-j) * 2^ceil(j log2 3) < 4 * 3^n.

Thus T3_c(4*3^n)>=n. It is a family of finite ordinary sources,
not one source surviving forever.

## What local charges fail to measure

Treating three surviving paths as independent suggests the exponent
3(log2 3-1)-2=log2(27/32)<0. Shared residues and exact relative
cycles prevent that heuristic from being a uniform counting bound.
For example the anchored block BBABA has the native common-cut paths

    410,547,729,486,648,432;
    412,549,732,488,651,434;
    424,565,753,502,669,446.

All values lie in [410,820), and cut 615 selects the common word.
The relative offsets go through

    (2,14),(2,18),(3,24),(2,16),(3,21),(2,14).

Every path gains 22. Hence a strictly positive charge on every
return of the relative residue type is false. A charge retaining the
absolute original base has not been refuted by this relative return.
The repeating relative cycle also defeats a claim covering arbitrary
bounded pure-height periodic drivers; it is not the infinite critical
driver. The length-5 and length-12 characteristic blocks' rational
relative returns are retained in the fixed-kernel controls.

A positive ternary-valuation credit has unbounded local refunds even
for triples. For odd h>=1, set d=(3^(h+1)-1)/4. Then B maps
(-d,0,d) to (-3^h,0,3^h). The minimum valuation of the three
pairwise gaps jumps from zero to h while diameter grows by a bounded
factor. A finite positive ordinary lift preserves this event. Since
log d is of order h, this is not a counterexample to a logarithmic
lifetime law; any repair must bound cumulative compatible refunds.

## Closed carry kernels

For a word w starting at B, put Q=3^q, P=2^s, D=Q-P and let h_i
be the correction weights at B positions. The
[[theory/models_computation/L7971_characteristic_relative_return_exclusion/_proof|complete reduction]]
identifies fixed relative triples with two vectors u,v in

    K_w={z in [-2,2]^b intersect Z^b : sum h_i z_i=0 mod D}

having distinct nonzero pole differences and satisfying

    max(0,u_i,v_i)-min(0,u_i,v_i)<=2 at every i.            (COMP)

A cyclic integer carry basis has diagonal coefficients 3^g and
adjacent coefficients -2^(g+1), where g is the distance to the next B.
Its determinant D makes it the full kernel lattice. The proved
closure bound permits a complete search even at length 665, with no
endpoint cutoff. Short-vector discovery alone would not certify
emptiness; the retained evidence instead enumerates every bounded
carry permitted by the derived bound.

For lengths 41,53,306 the full boundary graphs have only five loops
as cyclic components, one correction code per loop. Their closure
bound is unchanged under every power of the same word, so fixed
relative returns of all periods are excluded. A periodic driver can
still have arbitrarily large transient states. In particular the
absence of a bounded infinite path for that driver supplies neither
a logarithmic lifetime nor a bound for changing blocks.

## An exact open-endpoint interface

For a pair gap d at entry and d' at exit, with correction differences v,
the general equation is

    Q d' - P d = sum h_i v_i = D d + Q(d'-d).             (END)

The second term on the right is the boundary defect. Congruence (K)
belongs to d'=d and cannot silently discard this term in a transient.
Two simultaneous gap equations must retain (COMP), not just their
separate carry bounds.

There is a direct compressed transfer that keeps the defect. Group
the word into B A^(g-1) blocks. For an entering gap d, choose an
integer z with

    v=3^g z-4d in [-2,2].

The gap immediately after B is 3^(g-1)z; after the following A's it
is 2^(g-1)z. For entering offsets u,v, choose z_1,z_2 and let
eta_1=3^g z_1-4u, eta_2=3^g z_2-4v. They are jointly native precisely
when width=max(0,eta_1,eta_2)-min(0,eta_1,eta_2)<=2. There are
3-width possible common B corrections. Subsequent lower A digits
are forced by the common-base lifting argument, with no extra factor.

Enforce 0<z_1<z_2 and 3^(g-1)z_2<=M; the entering diameter was
already checked, and A only shrinks subsequent gaps. Transfer the
integer mass with multiplier 3-width to the actual endpoint offsets
(2^(g-1)z_1,2^(g-1)z_2). This retains complete endpoint masses and
intermediate confinement, not just a terminal scalar statistic.

The exact first test compares whole endpoint-mass dictionaries with
letterwise native transport in 522 cases: every word beginning with B
of lengths 1 through 8 at M=6,12, including words with AA, and the
characteristic blocks of lengths 5,12,41,53 at M=24,48,96. All agree.
This is a finite interface check, not the desired all-scale estimate.

## Controls and the remaining link

The three-map gap maps are odd, so reflecting all paths preserves
their relative dynamics. A sign-only claim therefore cannot exclude
the native 3x-1 cycle 5,7,10. Neither boundedness nor a restricted
critical-driver estimate is refuted by the existence of that cycle.

For the native multiplier-five blocks, use
F_e(x)=(2^e x-d)/5 with d=2^e x mod5 required to belong to
{2^j:0<=j<e}. At e=2 the pair (3,4) maps
to (2,3), and at e=3 the pair (2,3) maps to (3,4). A fresh base-five
digit selects the required lower residue at every step. Consequently
every finite word on {2,3} admits a positive native gap-one pair.
The checker tests all such words through length 6 and anchored words
of lengths 5,20,100. Also F_3 maps (3,4) to (4,6), so the output
gap is not determined by the input gap. The native cycle 1,3,8,4,2,1
is preserved. None of these finite varying-source constructions is a
divergence claim for one integer.

**Open link.** Bound the accumulated boundary defects of two compatible
open chains through the actual characteristic recursion
S_n=S_(n-1)^a_n S_(n-2), with the initial B handled separately.
A logarithmic diameter-dependent lifetime would supply generic gap
survival; the weaker effective anchored estimate described in
[[research/record_depth_duality/annular_cycles/relative_paths|the quantitative supplier]]
could suffice for exceptional cut windows. Applying either to CUT
must keep the original source and every comparison against its cut.
The tested open transfer is an exact starting point for this estimate;
no cumulative inequality has been proved. The independent FAST gap
still needs a coefficient-three, fixed-original-integer argument.

## Source audit and two restricted quantitative consequences

Under n=d-1, the B pair relation becomes3n'=4n+a with
a in{-1,0,1,2,3}. This is the span-automaton digit set in
[[../library/akiyama_marsault_sakarovitch_2018_subtrees_rational_base/_index|the rational-base source]],
not its ordinary representation tree with digits0,1,2,3. For d=2
the pair permits d'=2 or3, while the ordinary tree permits only3.
The A rule becomes3n'=2n-1 and is contracting, outside the source's
fixed expanding-base hypothesis. Its printed interval theorem supplies
no mixed-driver, shared-base triple estimate. The exact dictionary and
all62 binary words through length5 at diameter8 are checked against
literal lower bases in `util/transport_checks.py`.

Let N_n(M) be the exact mass of confined anchored triples. It is positive
exactly when a path exists, and at most M^2*3^n. For fixed kappa>0,

    N_n(M)<=M^2 * 3^(-kappa*(n-A-B log3 M))

would imply T3_c(M)<=A+(B+2/kappa)log3 M. Conversely an estimate
T3_c(M)<=a+b log3 M implies this mass bound with
A=(1+1/kappa)a and B=(1+1/kappa)b: while a path exists, the
right side dominates M^2*3^n, and afterwards the mass is zero.
Thus this mass proposal merely restates logarithmic lifetime up to
constants; no decay theorem is supplied by the source import.

There is a useful exact repeated-pattern bound. If r copies of a word
of length q use the same vector of gap corrections, their boundary
increments obey Delta_j=(P/3^q)^j Delta_0. Integrality and coprimality
force3^(q(r-1)) to divide each coordinate of Delta_0. Either it is
zero, giving a fixed relative tuple, or confinement to diameter M gives
3^(q(r-1))<=||Delta_0||_infinity<=M-1. The bound prices one
unchanged pattern run. Coalescing histories and local refunds in the
[[research/record_depth_duality/annular_cycles/induced_returns|induced-return analysis]]
prevent it from automatically pricing all pattern switches.

For each fixed q=41,53,306, L7971's all-power exclusion gives a
logarithmic confined transient bound under the periodic driver W_q.
Write the outer gap recursion v'=lambda v+e, |e|<=c, and put
H=c/|1-lambda|, R=ceil(H)+1. If lambda<1, the region v<=R
is invariant and is entered in O_q(log(M+1)) blocks. Its at most
R(R-1)/2 relative triples cannot repeat. If lambda>1, v>=R is
invariant and grows geometrically away from H; time below R is finite
by the same acyclicity, and time above R while confined is logarithmic.
This proves K_q+K'_q log(M+1) for that fixed periodic driver. The
single-block q=665 result is not an all-power input. No bound for
changing blocks follows.

Every critical factor has pure multiplier between1/2 and2. Since a B
pair correction has magnitude at most2/3, a successful n-letter path
satisfies d_0/2-4n/3<=d_n<=2d_0+4n/3. Thus a logarithmic confined
triple bound is equivalent, after constants, to an exponential floor
on the initial diameter of arbitrarily long critical triple paths:
apply the confined bound in the box2D+4n/3 and absorb log n.
This finite-speed reduction does not prove either rate.

The exact A-return maps and their full triple masks in
[[theory/models_computation/L7972_native_a_return_maps/_index|L7972]]
remove endpoint branching at A boundaries. Their
[[research/record_depth_duality/annular_cycles/return_rank|finite rank-loss construction]]
retains original source domains across true first returns; its native
quantitative rate, including the terminal wait, remains open.
