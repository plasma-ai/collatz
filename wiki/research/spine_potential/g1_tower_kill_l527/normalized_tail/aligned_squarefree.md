---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/aligned_squarefree
desc: |
  Aligned and dyadically padded short-vector routes to the open squarefree
  supplier, with the common repeated-factor escape kept explicit.
tags: []
sources: []
created: 2026-10-26T08:39:05Z
updated: 2026-10-26T20:39:52Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/aligned_squarefree

***

The aligned construction supplies a separate candidate for the fixed-family
height link. At n=7b align the shifted primitive polynomials by

    V*=max_(0<=a<=n) V_a,
    S_a=2^(V*-V_a)P_(n,a),
    Lambda_n=sum_(a=0..n) Z S_a.

[[theory/g1_tower/L3000_aligned_hankel_lattice/_index|L3000 proves the aligned volume estimate]], for the integer coefficient matrix B_n,

    log2|det B_n| <= (n+1)V*-delta n^4+O(n^3),
    delta=55/588+25/72-(25/72-60281/823200)log2(3)>0,

with the nonlogarithmic statement also covering determinant zero.
Its one-integer ensemble argument is valid at the actual rank; using
this full-dimensional volume bound requires cofinal full rank, which
is open. [[theory/g1_tower/L3001_three_phase_first_jet/_index|L3001 gives value divisibility V* and derivative divisibility]]
V*-ell_n for all Q in Lambda_n, where ell_n=89b^2+45b-4.
If Q is nonzero and squarefree, Q(M) and Q'(M) cannot both vanish at
the same integer. A family with

    (V*-ell_n-log2(n||Q||_1))/n tending to infinity

therefore excludes the fixed tape. This is [[theory/g1_tower/L3002_three_phase_squarefree_supplier/_index|L3002's open supplier]],
not a proof of L1467 or L527. No converse or strict weakness is known.

The squarefree-pencil repair requires two short polynomials whose COMMON divisor is
squarefree, rather than a small spanning family or that every short
polynomial be squarefree. The two elementary facts of L3164 specify
exactly what this does and does not gain.

The [[theory/g1_tower/L3164_two_vector_squarefree_selection/_index|two-vector counting criterion and bounded squarefree pencil]] apply as follows.
For N=n+1, let d=|det B_n| and choose an integer B with
log2 B=V*-(delta/2)n^3+O(1). The criterion is (B+1)^n>d.
The required inequality follows for all sufficiently large full-rank
orders: its logarithmic surplus is (delta/2)n^4-V*+O(n^3)>0,
since V*=O(n^3). The latter bound follows from the raw valuation and
odd-denominator clearing formulas before primitive division. Full rank
also makes V*-(delta/2)n^3 positive eventually, by det B_n>=1.
Converting to coefficient 1-norm costs only log2(n+1). This proves
the conditional two-vector bound

    max(log2||p||_1,log2||q||_1)
       <=V*-(delta/2)n^3+O(log n).                         (25)

If p,q have squarefree gcd, L3164 selects a squarefree p+tq with
0<=t<=2n-2 and norm at most (2n-1)max(||p||_1,||q||_1). (26)

Combining (25)-(26) with the quadratic derivative loss would close
L3002 if a pair with squarefree gcd could be selected at that height
on a cofinal full-rank sequence. These are the two missing inputs for
this unpadded construction. Volume does not supply the gcd condition: L3001's full-rank
countermodel has squarefree generators and exact first-jet control,
yet every sufficiently short polynomial is divisible by (X-1)^2.
Even arbitrarily many independent short vectors can share this factor.
This rules out a generic counting inference of the needed escape.
Additional arithmetic of the actual aligned lattice is required.
[[theory/g1_tower/L3285_disc_box_root_obstruction/_index|The explicit disc-box root bound]]
records the local obstruction but does not rule out an H1-specific
escape argument: such an argument would provide the intended
contradiction under an integer-bank hypothesis.

[[theory/g1_tower/L3281_three_phase_higher_jets/_index|L3281 bounds every Hasse derivative]]
by a partial-packet profile, in particular
`v2(Q^[k](rho))>=max(0,V*-k ell_n)`. It does not assume concavity
of the exact losses, which can fail. At a hypothetical integer bank,
the bound forces higher multiplicity for sufficiently short vectors.
A replacement using K jets needs more than `n+1-K` independent
vectors at their common height threshold; the jet inequality itself
does not supply these vectors or repeated-factor escape.

The finite test uses the actual shifts 0,...,n at n=7 and 14.
Exact unimodular lattice transformations give two independent rows with
smallest returned 1-norms of (456,456) and (2979,2979) bits. In both
cases their gcd is constant and the first row is squarefree. The
common precisions are 523 and 3284, and the derivative losses are 130
and 442. These rows do not yet give a positive derivative-adjusted
margin. The evidence checks the exact basis transformation, never a
claim that the reduction found the globally shortest vectors.

[[theory/g1_tower/L3282_stable_partial_packet_valuations/_index|L3282 resolves incomplete final Fourier packets]]
and gives exact raw tail valuations at every order at least 112, for
all nonnegative shifts. The correction depends only on the order modulo
seven, the shift modulo three, and the multiplier. This supplies the
consecutive tail minors in a cofactor-based rank argument; the tail
formula by itself is not a full-rank result.

[[theory/g1_tower/L3283_padded_three_phase_short_supply/_index|L3283 supplies a replacement for the rank premise]]
by adjoining `2^V*` times every monomial of degree at most n. For

    G_n=Lambda_n+2^V* Z[X]_(degree<=n),
    alpha=1483/3528,

the index is a power of two and satisfies

    log2[Z^(n+1):G_n]<=(n+1)V*-alpha n^4+O(n^3).

A strictly Monge bulk Taylor minor proves both this bound and
`rank_Q B_n>=n-119` for n>=126. The padding preserves every Hasse
bound because the compatible seed is in Z_2. Consequently two
independent vectors in G_n have 1-norm logarithms at most
`V*-alpha n^3+O(n^2)`, without a full-rank assumption on B_n.
No equality between G_n and an odd saturation is used.

The next arithmetic input is a pair of such short vectors in G_n whose
common gcd is squarefree, or another argument giving a nonzero value
or first derivative at the same hypothetical integer. Extra finite
orders do not prove cofinal escape. The original full-rank question
remains open, but is unnecessary for this padded replacement. The
dyadic short-supply theorem also holds for multiplier five and both
signs, so an orbit exclusion must obtain its arithmetic distinction
from the escape step or from additional structure. Transfer from this
three-phase tape to arbitrary H1 remains a separate open link.

The padded family has a weaker sufficient escape condition than
squarefreeness: a polynomial congruent to 1 modulo three cannot vanish
at any integer. A full integer basis of G_n reduces to an invertible
matrix modulo three. Solving for the constant residue vector and
lifting the solution coefficients to {-1,0,1} gives such a polynomial
of norm at most the sum of the basis-row norms. Thus a sufficiently
short full basis would supply integer-root escape directly.
The [retained finite test](../../../../theory/g1_tower/L3283_padded_three_phase_short_supply/evidence/_index.md)
finds constant-residue representatives with norm-log bounds 270 and
1652 at n=7 and 14, against V*=523 and 3284. The same test includes
multiplier five and both signs at order seven. The cofinal bound on
these coset representatives, or on the last successive minimum,
is open; the two-vector theorem does not imply it.

The many-vector repair has an exact quantitative obstruction at the
proved constants. Write

    F(t)=89t/49-61t^2/49+247t^3/882,
    v=F(1)=751/882.

Here `Gamma_(n,n,tn)=n^3 F(t)+O(n^2)` and
`V*=v n^3+O(n^2)`. The latter follows because every raw coefficient
has valuation at least `-sum_i phi(2i+a)` and the leading coefficient
exceeds that lower bound by at most two, by L3283's homogeneous
formula. To get more than `n+1-tn` independent short vectors by
cube-coset counting at the height forcing tn jets to vanish would
require `alpha>(1-t)v+t F(t)`: a coset in the coefficient cube must
have more than `(B+1)^(n+1-tn)` points, since a subspace of that
dimension injects into that many coordinate axes. The degree-four Bernstein coefficients
of the right side minus alpha are

    (1521,770,1087,1374,1521)/3528,

all positive. This rules out that inference from the present index
bound, not a stronger estimate for the actual successive minima.
Degree restriction with only the uniform high-coefficient projection
bound also falls short. Taylor translation preserves the high-coefficient
projection. Its index is at least the product of the uniform jet
divisors there; dividing the full index by this lower bound gives an
upper bound on the index of the low-degree intersection. Its resulting
sufficient inequality is
`alpha>integral_t^1 F(s)ds+t F(t)`, whose right side is increasing
and starts at `1987/3528=alpha+1/7`. Arithmetic escape or additional
information on the short subspace is still required.

There is also an orbit-selected replacement that does not need periodic
Fourier packets. [[theory/g1_tower/L3284_nonperiodic_padded_product_supply/_index|L3284 uses individually aligned affine products]]
at 69 spaced odd-state times. Six rotation products and dyadic padding
give two independent polynomials of degree at most 64 with

    log2 norm <= V-(1+137/12500)U+8,
    value divisibility V, first-derivative divisibility V-U.

Here U is the largest selected clock and tends to infinity along
successive windows. The sampling proof uses the positive-orbit bound
`x_t+1<=(3/2)^t(x_0+1)`; every intervening step, including shallow
bursts, remains in the exact affine cocycle. It does not require H1.
This closes the volume-and-jet transfer for the replacement product
family. H1 must supply the missing arithmetic escape, which cannot be
inferred from the sampling or the lattice count. Actual positive cycles
for both signs, and a multiplier-five cycle, retain their common double
root in the finite checks. The original seed-seven case keeps M=1.
The [[research/spine_potential/g1_tower_kill_l527/normalized_tail/cross_window_escape|overlapping-window argument]]
retains exact affine transport and the finite rank comparison, while
keeping its cofinal arithmetic obligation open.

Under H1, a more specialized replacement selects consecutive states
inside one deep odd run.
[[theory/g1_tower/L3286_odd_run_quartic_normal_form/_index|L3286 gives a bounded-defect Taylor normal form]]
with two short quartics and first-jet surplus U/2-O(1). Their only
possible common repeated irreducible factor is rational linear.
Persistence of one such factor through all late windows characterizes
a rational compatible seed. A second construction gives an explicitly
positive squarefree quadratic from the shortest linear congruence
basis; a growing value-height surplus is equivalent to irrationality
of that seed. These are replacements for the original Hankel supplier,
not proofs of L3002. The arithmetic exclusion under H1 remains open.

The [[research/spine_potential/g1_tower_kill_l527/normalized_tail/coupled_phase_escape|coupled-phase alternative]]
constructs positive linear forms through explicit Vandermonde moments.
L3287 proves its eventual point-alignment rank and sign. L3288
identifies the exact positive-cone exception as nonnegative rationality.
The primitive height/content estimate and the arbitrary-H1 arithmetic
transfer remain open; neither result identifies the new family with
the original aligned squarefree supplier.

The calibration has a distinct author-recorded exclusion:
[[theory/g1_tower/L3335_three_phase_mixed_grid_supplier/_index|L3335's mixed-grid determinant]]
has a positive cubic primitive margin and a nonzero value at the
three-phase seed. It proves irrationality of that seed directly.
[[theory/g1_tower/L3289_one_sided_three_phase_supplier/_index|L3289 gives an alternate proof at d=1]]
for the identical primitive polynomial, after transposition and scaling.
It does not prove membership in the original aligned lattice or
settle L3002 or L1467. The whole-target obligation is still an
arithmetic supplier on arbitrary H1 words, with all shallow bursts
and the same integer bank retained.
