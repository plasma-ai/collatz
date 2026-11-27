---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/cross_window_escape
desc: |
  Same-bank overlapping windows retain a live cofinal escape gap;
  exact disc boxes and formal H1 extensions delimit finite tests.
tags: []
sources: []
created: 2026-10-26T15:55:00Z
updated: 2026-10-26T18:50:12Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/cross_window_escape

***

The target remains L527. The
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/aligned_squarefree|fixed-degree aligned sketch]]
has two independent short polynomials in each of cofinally many
windows, with useful value and first-derivative divisibility. The
missing input is H1-specific escape from the fixed bank's repeated
root. Comparing different windows is one possible source of that
input, not a proved supplier.

## Long odd runs reduce the degree

[[theory/g1_tower/L3286_odd_run_quartic_normal_form/_index|The odd-run normal form]]
uses the H1 consequence that five consecutive odd states occur
arbitrarily late. Keep `L_s(X)=A_s X+B_s` in the original bank and
put `F=L_s+2^s`. Within the run,

    L_(s+r)=3^r F-2^(s+r), 0<=r<=4.

Set U=s+4, V=4U. The five aligned fourth powers, together with
2^V monomial padding, generate a lattice G satisfying

    2^15 B_4(rho;4U,U) subset G subset B_4(rho;4U,U).

The unpadded Vandermonde determinant is nonzero. Its dyadic index
exceeds the box index by exactly fifteen; padding can reduce that
excess. This is a different family from the original Hankel lattice.
It gives two independent quartics with norm at most `2^((5/2)U+8)`
and value/first-jet precisions 4U and 3U. The first-jet surplus grows
like U/2, before the fixed bank's evaluation cost.

A non-squarefree gcd of two independent quartics can only have a
repeated rational linear factor. L3286 also proves that a fixed such
factor, unless it vanishes at rho, can divide at most a one-dimensional
space of these sufficiently short quartics. The proof divides by the
fixed factor squared, uses a quadratic discriminant, and compares the
integer determinant of two remaining linear factors. Consequently
every tail union has squarefree gcd for an irrational rho, whereas a
rational rho forces its own double factor eventually. This identifies
the persistence obstruction exactly; it does not prove irrationality.

The exact six-window tests for the three-phase and automatic tapes
both have union rank five and constant gcd. Some individual windows
have gcd of degree two or three. Thus even these formal H1 fixtures
do not warrant a claim that every individual pair escapes. The
3x-1 fixed-point windows retain their cubic bank-one factor, and the
rational center -1/3 retains its rational repeated factor. The original
seed-seven exit has no eligible five-state run; its existing control
and its bank-one root are retained in the evidence.

## A positive quadratic and the exact linear gap

The Taylor box B_n(rho;nU,U) is the nth symmetric-power lattice of

    Lambda_U={bX+c in Z[X]:v2(b rho+c)>=U}.

A Gauss-reduced basis L_1,L_2 of Lambda_U has larger coefficient
1-norm at most `2*2^U/lambda_U`, where lambda_U is its shortest nonzero
Euclidean vector length. For a three-state odd window, n=2 and the
defect bound is two. Hence

    Q=4(L_1^2+L_2^2) belongs to G,
    Q(x)>0 for every real x,
    disc(Q)=-2^(2U+6),
    ||Q||_1<=2^(2U+5)/lambda_U^2.

This supplies nonvanishing through positivity, using value precision
2U rather than a derivative margin. The exact remaining input is
`lambda_U -> infinity`, equivalent to irrationality of rho. At an
integer bank M, the vector X-M instead bounds lambda_U by
sqrt(1+M^2). No H1-specific exclusion of this vector is proved.

The retained first test has quadratic value-height margins
65,73,82,90,98,105 on the six three-phase windows and
65,79,93,107,122,139 on the automatic windows. These are finite
diagnostics. The 3x-1 fixed point has constant lower-bound margin -3,
and rho=-1/3 has margin 0. The full bank cost is retained in the
positive multiplier-five finite prefix. A finite list of balanced
Gauss bases does not imply that their shortest lengths tend to infinity.

The whole-target sketch now has a low-degree replacement with closed
rank, volume, jet and positivity steps. Its missing arithmetic remains
rational or positive-integer seed exclusion under H1; no strict
weakness relative to L527 is asserted. The generic spaced-window
construction below remains useful when no long odd run is selected.

## Positive linear alternative

[[theory/g1_tower/L3288_positive_linear_cone/_index|The positive-cone criterion]]
uses the zero-defect degree-one odd-run lattice. For a fixed seed rho,
positive forms aX+b with v2(a*rho+b)>=U and a+b=o(2^U) exist
exactly when rho is not a nonnegative rational. This permits negative
rational centers that the positive-quadratic criterion excludes.
It supplies no H1-specific rational exclusion.

The [[research/spine_potential/g1_tower_kill_l527/normalized_tail/coupled_phase_escape|coupled-phase calibration]]
has explicit moment coefficients, proved cofinal rank and positive
sign, and useful finite combinations of shifts. Its open link is
the cofinal primitive coefficient-height estimate. Periodic sign
and coefficient structure must still be transported or replaced on
arbitrary H1 data; the full original bank remains fixed throughout.

## Exact local constraint

[[theory/g1_tower/L3285_disc_box_root_obstruction/_index|The disc-box identity]]
places every degree-n window lattice with jet bounds V-kU inside

    B_n(rho;V,U)
      =sum_(k=0)^n 2^max(0,V-kU) Z (X-N)^k,

where N is any integer congruent to rho modulo 2^U. At a fixed
integer bank M, a norm below
`2^(V-U)/(n max(1,abs(M))^n)` forces (X-M)^2 to divide every
polynomial. For degree 64 the union of any families below their own
thresholds consequently has dimension at most 63.

An arithmetic theorem forcing more than 63 independent short vectors
across late windows, or a squarefree common gcd, would contradict this
bound on a hypothetical integer H1 orbit. The local bound does not
rule out proving such a theorem under H1. It supplies the closing
contradiction, not a meta-theorem against the method. Nor does box
containment identify an actual lattice with the box or recover its
short subspace.

Unbounded least residues are necessary for some of the desired
escape conclusions, but not sufficient. L3285's rational center -1/3
has unbounded least residues and two independent short polynomials in
every box B_4(-1/3;3U,U), while every sufficiently short polynomial
still has the repeated factor (3X+1)^2. This is an abstract box
counterexample, not an H1 counterexample.

## One bank through overlapping windows

Keep `L_t(X)=A_t X+B_t`, so `L_t(M)=2^t x_t`. If the exact shortcut
word between t and t+h contains o odd steps, its cocycle has an
integer toll tau and gives

    L_(t+h)(X)=3^o L_t(X)+2^t tau.

The identity includes every intervening shallow burst. It does not
replace M by a new bank. Under multiplier or sign transport, replace
3^o and the toll by those of the transported word.

The [[theory/g1_tower/L3285_disc_box_root_obstruction/evidence/_index|exact window test]]
uses degree n=12, three aligned rotation products and dyadic padding.
It forms nineteen selected odd-state times with minimum spacing seven,
then uses the six windows of fourteen consecutive samples beginning
at offsets zero through five. Every row transformation is checked
exactly. Taking two smallest returned rows per window gives:

| input | rank of the twelve-row union | common monic gcd |
| --- | --- | --- |
| original seed seven, bank M=1 | 10 | (X-1)^3 |
| 3x-1 fixed point, bank M=1 | 10 | (X-1)^3 |
| 5x+1 cycle, bank M=1 | 10 | (X-1)^3 |
| formal h=3 tape | 12 | 1 |
| formal binary-parity depth tape | 12 | 1 |

The respective final conservative margins V-U-H are
386,353,453,276,275, where H is the larger returned row-norm bit
length. At an actual integer bank these margins must also pay
`log2 n+n log2 max(1,abs(M))`. The formal tapes use compatible
finite residues, not an asserted infinite integer bank. These
overlapping samples are not independent statistical observations, and
the reduction is not a proof of global shortestness.

Primitive content division is recorded separately. If a returned row
has content c, its norm decreases by abs(c) and its jet divisibility
exponents decrease by v2(c). It need not remain in the original
lattice. Gcd and rational-span comparisons survive this scaling;
lattice membership does not automatically survive it.

## A finite prefix can be extended to formal H1

Every finite shortcut parity word can be followed, after any needed
finite transition to an odd time c_0, by odd runs of lengths
d_j=j+1, each followed by one even step. The resulting infinite word
has one compatible 2-adic seed: the successive affine congruences
determine nested residues modulo 2^t because their slopes are odd.
This says nothing about that seed being a positive integer.

The run anchors and their potential values are

    c_j=c_0+j(j+3)/2,
    B_(c_j)=3d_j-2c_j=3-2c_0-j^2.

They strictly decrease. Inside run j at offset r, the depth is d_j-r
and the potential is B_(c_j)-5r. Such a time can be present-dominated
only if its potential is at least the next anchor's, hence
`5r<=2j+1`. Its depth is therefore at least `(3j+4)/5`, which
tends to infinity. The intervening even time is not present-dominated:
the next anchor has potential larger by 3d_(j+1)-2. All sufficiently
late present-dominated times thus have tending depth. This proves H1
for the formal continuation, with every shallow and intermediate time
accounted for.

In particular one may copy the cyclic seed-seven word for an
arbitrarily long finite prefix before making this extension. Every
window contained in that prefix has exactly the cyclic affine data
and lattice, retaining its repeated root. The finite test splices at
c_0=256. Its six early windows end by time 208 and have exactly the
same twelve-row union and cubic factor as the cyclic control. Six
later windows have rank twelve and constant common gcd.

This excludes a uniform finite-horizon escape conclusion based only on
the assertion that the word has some formal H1 continuation. It does
not refute a cofinal theorem for each fixed H1 tape, a threshold
depending on the tape's depth behavior, or an argument using one
positive integer throughout.

There is also a counting consequence. Every binary word of length U
has a formal H1 continuation, so the unrestricted language of such
prefixes has size 2^U. Fixing the first parity leaves 2^(U-1)
possibilities. An entropy estimate below this rate must specify a
restricted origin, endpoint and depth condition.
[[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453 supplies mass between late present-dominated exits]],
not an entropy bound for all prefixes of all formal H1 words. Even
under an appropriate restricted count, cardinality alone gives no
exclusion of a prescribed small integer residue.

## Remaining argument

The held inputs are the one-bank affine cocycle,
[[theory/g1_tower/L3284_nonperiodic_padded_product_supply/_index|L3284's cofinal fixed-degree height and jet supply]],
and L3285's closing root bound. The missing statement is still an
arithmetic change of the sufficiently short polynomial subspace under
H1, at a height satisfying those same-bank bounds. Neither the
observed finite rank contrast nor unbounded dyadic residues proves it.

The next structural question is how a persistent common factor of the
actual short spaces constrains the reset word. Any proposed answer
must handle the arbitrarily delayed H1 continuations above, retain
the affine transport and primitive-height costs, and state a
tapewise cofinal conclusion. A theorem that persistence forces bounded
present-dominated depth would suffice, but is unproved and is not a
certified strict weakening of L527. The finite tests supply concrete
short subspaces to analyze; further tables alone do not discharge this
arithmetic obligation.
