---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/parity_cosets/finite_boundaries
title: "Finite boundary persistence and cancellation"
desc: "Exact parity-coset brackets, dilation plateaus, and a costed alternate-minor repair."
tags: []
sources: []
created: "2026-10-29T03:00:00Z"
updated: 2026-10-29T03:01:43Z
---

# Finite boundary persistence and cancellation

***

## Degree monotonicity
Embed coefficient vectors by adjoining a zero top coefficient in each
coordinate. Then K_L is a primitive sublattice of K_(L+1), and the parity
characters agree on it. If t belongs to the half-character dual coset at
L+1, its orthogonal projection onto V_L belongs to the half-character
coset at L: it has the required half-integral pairings with every member
of K_L. Projection decreases norm. Consequently

    delta_(L+1) >= delta_L.

This includes degrees with zero parity character, for which delta_L=0.
Where odd vectors exist, their shortest norm r_L is nonincreasing under
the same embedding. These statements are exact; they do not justify a
strict increase, a convergence rate, or a uniform quadratic degree bound.

The finite certificates below bracket delta, rather than estimating a
closest-vector answer by LLL. An actual odd vector b gives

    delta >= 1/(2 ||b||),

by the half-integral pairing. The exact half-coset vector constructed by
the half-coset checker gives an upper bound. Every rational pairing and squared norm
is checked. Except for rank one, neither endpoint is asserted to be the
minimum.

## Actual-window persistence test: proved finite certificates

The global Thue--Morse word is epsilon_j=popcount(j) mod 2, with the same
original window M=18n and actual adjacent terminal support as before.
All entries in the next two distance columns are base-two logarithms;
rounded decimals report exact rational certificates recomputed by the exact evidence.
The last column is the integral index
[K_L : K_(L-1)+Y K_(L-1)] when it has full rank.

| n | L | rank K_L | lower log2 delta | upper log2 delta | two-sided index |
|---|---|---|---|---|---|
| 6 | 45 | 2 | -43.543126 | -43.516996 | not tested here |
| 6 | 46 | 4 | -24.726271 | -24.406038 | 32327699032050248409253 |
| 6 | 47 | 6 | -18.377508 | -17.953993 | 1 |
| 6 | 48 | 8 | -14.770823 | -14.092555 | 1 |
| 6 | 49 | 10 | -12.746582 | -11.770842 | 1 |
| 6 | 50 | 12 | -11.578096 | -10.493097 | 1 |
| 6 | 51 | 14 | -10.635282 | -9.344625 | 1 |
| 6 | 52 | 16 | -9.858925 | -8.205537 | 1 |
| 12 | 155 | 1 | -1401.172857 | -1401.172857 | not tested here |
| 12 | 156 | 7 | -207.003558 | -206.395210 | rank deficit 5 |
| 12 | 157 | 13 | -114.766137 | -113.635525 | 3 |
| 12 | 158 | 19 | -80.804691 | -79.100227 | 1 |

At n=12, L=155, a primitive basis consists of one odd vector b. Hence
the half-coset consists exactly of (k+1/2)b/||b||^2 and
delta=1/(2||b||). Thus the strong claim delta>=2^(-3n^2) **at the first
nonzero degree** is false on an actual binary window: -1401.17<-432.
This is a stronger version of the first-degree obstruction, not a
refutation of cofinal CP or of the same bound at a later allowed degree.
Indeed the n=12 degree-156 lower bound already exceeds 2^(-3n^2).

The real projection of the target unit coordinate is much larger:
log2 ||proj e|| is -14.597265 at n=12, L=155, and -11.490065 at L=158.
At n=6, L=47 it is -5.336854 while delta is below 2^(-17.953992).
The finite real lift therefore does not price the integer parity coset.

The rational kernel has six polynomial generators at n=12. The exact
dimensions 1 and 7 at degrees 155 and 156 imply that their minimal
indices are 155,156,156,156,156,156. Thus the jump in the table is also
the entry of five new polynomial directions; it is not evidence that a
single old direction acquired a uniformly cheap integer correction.

The period-ten word at n=9 supplies a second arithmetic check. At L=92
its saturated kernel has zero parity character, as checked by the exact evidence.
At L=93 an odd vector exists, and the exact certificates give

    -71.599785 <= log2 delta_93 <= -71.047104.

Odd existence here is verified on the integral kernel, not inferred from
the kernel modulo two. This does not supply a general bound at the
largest rational minimal index.

The exact evidence computes the two-sided index from embedded saturated bases using Hermite form; a rank deficit is reported separately.

## Arbitrarily long index-one plateaus: proved relaxed obstruction

The strongest algebra-only repair suggested by the successful flags was
that a full constant image and the two-sided index one force the small
coset to disappear rapidly. This is false for monomial polynomial
matrices even with the same numbers of rows and columns, unit monomial
coefficients, and the same Mahler bound.

Let A_s(Y)=A(Y^s), s>=2, and distinguish its lattices by a superscript s.
Set K_j=0 for j<0. Every polynomial vector has a unique decomposition

    R(Y)=sum_(a=0)^(s-1) Y^a R_a(Y^s).

Because equations preserve the coefficient-degree residue modulo s,

    K_L^s = orthogonal direct sum_(a=0)^(s-1)
              Y^a K_floor((L-a)/s)(Y^s).

This is an equality of integral lattices, not just rational spans.
Coefficient norm is preserved on every summand. The constant parity
character is the original character on a=0 and is zero on all the
other summands. Taking the orthogonal product of the dual lattices and
their character cosets therefore proves

    delta_L^s = delta_floor(L/s),
    r_L^s = r_floor(L/s) whenever an odd vector exists.

For L=s ell+a with 1<=a<s, there is also the exact integral equality

    K_L^s = K_(L-1)^s + Y K_(L-1)^s.

Only residue a acquires new coefficients at this step. The unshifted
old lattice already contains every other residue; multiplying the
residue-(a-1) copy of K_ell by Y supplies the whole new residue. This
proves the equality without a determinant estimate or an index bound.
The constant-image lattice is exactly the original constant-image
lattice at ell throughout the interval s ell,...,s ell+s-1.

Apply this to the actual n=6 TM matrix at ell=47. Its free constant
image is Z^2, as checked exactly, and

    2^(-18.377509) < delta_47 < 2^(-17.953992).

After dilation the same positive small distance persists for s degrees,
the constant image stays Z^2, and each of the s-1 intermediate flags
has index one. The real target-coordinate projection is unchanged too.
The Pluecker Mahler measure is unchanged by Y -> Y^s. To see that no
primitive polynomial factor was hidden, apply the substitution to a
Bezout identity for the primitive Pluecker coordinates: their gcd remains
one. Coefficient content also stays the same.

The first test s=3, ell=47 verifies the full lattice by original
equations, a matching modular rank, and integral saturation:

| L | rank | constant-image index | two-sided index |
|---|---|---|---|
| 141 | 14 | 1 | not needed |
| 142 | 16 | 1 | 1 |
| 143 | 18 | 1 | 1 |

The exact equality of the coset minima follows from the proved orthogonal
decomposition; no numerical closest-vector computation is substituted.
The exact evidence verifies the residue decomposition and indices.

**Scope of the counterexample.** The dilated matrices are not binary
windows. Their exponents have been multiplied by s. This construction
refutes a degree-persistence estimate based only on the listed lattice
indices, dimensions, monomial column counts, constant image, and Mahler
bound, with no dependence on the exponent scale. It does not refute a
bound that retains that scale, a bound using the actual consecutive
binary exponents, or CP. In particular, the table is not a divergent
positive orbit or even an alternative fixed binary source.

## Repair using binary curvature: tested, then open at its cost

The actual exponents contain an input absent from the dilation model:

    u_(h+1)-u_h = h+epsilon_(M+h),
    u_(h+1)-2u_h+u_(h-1)
      =1+epsilon_(M+h)-epsilon_(M+h-1) in {0,1,2}.

Thus an adjacent 2 by 2 determinant is a monomial times
1-Y^d with d in {0,1,2}, up to the choice of the monomial and sign.
This suggests eliminating adjacent rows, retaining small cyclotomic
factors instead of making a degree-free appeal to the flags.

The first test of a purely cyclotomic continuation is negative already
at the next determinant. Take n=6, M=108, all bits zero except
epsilon_105=epsilon_106=1. The adjacent support starts at c=4. Rows
1,2,3 and columns 4,5,6 have exponent matrix

    [ 4  8 13 ]
    [ 2  4  8 ]
    [ 1  2  4 ].

Its exact determinant is

    Y^12(1-2Y^2+2Y^5-Y^6)
      =Y^12(1-Y)^2(1+Y+Y^2)(1+Y-Y^2).

The local binary block is 0011. The factor 1+Y-Y^2 has the real root
(1+sqrt(5))/2>1 and hence is not cyclotomic. The claim that adjacent
binary curvature keeps all normalized elimination factors cyclotomic is
therefore FALSE on an actual allowed window. The evidence recomputes all determinants are exact
integer polynomials.

This does not say that the factor divides all maximal minors of the
terminal matrix, or survives in the saturated kernel, or causes a
particular parity obstruction. Those are distinct questions. It prevents
silently pricing every intermediate divisor as cyclotomic. A repaired
adjacent-row method must retain the noncyclotomic factors, account for
cancellation in the actual saturated kernel, and prove a degree and
coefficient bound for the resulting odd vector.

The best immediate cancellation repair was then tested on the SAME n=6
word, using all original terminal columns 4,...,12. It succeeds locally:

| rows | nonzero maximal minors | minors divisible by 1+Y-Y^2 | gcd of the raw maximal minors, up to sign |
|---|---|---|---|
| 1,...,3 | 84 | 1 | Y^12(1-Y)^2 |
| 1,...,6 | 84 | 0 | Y^24(1-Y)^5 |

All determinants and gcds are exact. In particular this local
noncyclotomic factor is not a rank-drop obstruction for the full matrix.
The first bypassing column sets are (4,5,7) and (4,5,6,7,8,9),
respectively. Put f=1+Y-Y^2 and let d be the RAW determinant on the
indicated columns, with its monomial factor retained. Exact polynomial
Euclidean identities, with all rational denominators cleared, give

    S f + T d = D,       S,T in Z[Y],

with the following retained costs:

| rows | D | max(deg S,deg T) | coefficient height of S,T, in bits |
|---|---|---|---|
| 1,...,3 | 5 | 23 | 14 |
| 1,...,6 | 757579 | 62 | 41 |

Both clearing constants are odd. The literal integer coefficients are
retained in evidence/assets/curvature.json and rechecked by the evidence entry point. These constants
are attained by the displayed Euclidean construction; no minimality is
claimed. Their oddness permits this local cancellation without an even
scalar, but neither the identity nor the gcd computation constructs the
required paid full odd kernel vector. The other equations, degree bounds,
coefficient growth, and actual terminal character still have to be tracked.

Thus the cyclotomic-only premise is false, while cancellation by alternate
minors is a tested repair with a real arithmetic cost. No uniform
quantitative bound for that repair is proved here. Dropping its odd
clearing constants or its coefficient and degree costs would repeat the
original grouping error in a new representation.


**Evidence and standing.** Run [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/parity_cosets/evidence/_index|the exact finite checker]]. These are author-recorded certificates and mathematical obstructions at their stated scopes. They do not prove L11429 or L528, and carry no independent verification.
