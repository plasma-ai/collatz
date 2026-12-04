---
name: research/models_computation/weak_proper_interpretations/necklace_boundaries
desc: "Odd-period padding and singular-group counterexamples delimit necklace rigidity; compact normalized quotients give a conditional persistent-prefix exclusion."
tags: []
sources: []
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T07:10:16Z
---

# research/models_computation/weak_proper_interpretations/necklace_boundaries

The [[research/models_computation/weak_proper_interpretations/signed_affine_construction|whole-target construction]] still requires actual affine digit maps and four
invariant sets. No such construction is supplied. The results below
decide specific repairs of that construction, not boundedness of an
integer orbit. All new arguments here are author-recorded.

## The rotating reset has an exact PSD obstruction

[[theory/models_computation/weak_proper_interpretations/L8309_rotating_reset_obstruction/_index|The nontriangular rotating-reset exclusion]] applies to

    A0=((1,-1,0),(0,a,-1),(a-1,1-a,0)), 0<a<1,
    A1=I+J3, c1=e3,

with arbitrary seed, zero translation and PSD readout. Its three-bit
source 001 is stable; the target 011 expands except at a=2/3. There,
00011->01001 supplies an eigenvalue 32/27. Actual prefix differences
and the three output suffixes 10,1110,111110 force the entire zero-map
image into the readout kernel. Even weakness then kills the remaining
readout. Finite-window fitting cannot repair this family by varying
c0 or choosing a singular quadratic form.

Damping the zero map also fails in four exact repairs at a=1/2.
For A0=eta Z, the choices eta=1/8,1/4,1/2,3/4 are excluded
by odd periods p=11,9,9,3, respectively. The source block of
value (2^p-2)/3 has product (eta Z U)^((p-1)/2) eta Z and
is strictly stable in each case; the output block 1^(p-1)0 has
an expanding product eta Z U^(p-1). The
[exact quadratic polynomials](necklace_checks/evidence/_index.md)
verify stability, expansion and nonzero last coordinates for
the expanding modes. The same literal-prefix and PSD-face
argument applies. This finite list does not exclude every damping
parameter or every nonidempotent map.

## What necklace equality does and does not say

[[theory/models_computation/weak_proper_interpretations/L8297_periodic_transport_and_phases/_index|Periodic transport]] gives rate equality on combined block/phase cycles.
For odd p and D=2^p-1, multiplication by two rotates a p-bit word
and multiplication by three permutes its nonzero residues. With the
claim's invertibility, positive-definite readout and residue-blindness
hypotheses, rates are constant on each <2,3>-orbit. A quotient by the
largest common invariant readout kernel does not establish those
hypotheses: the actual arithmetic suffix may still annihilate a
visible mode.

Even exact equality at every odd length does not control all products.
Consider

    A0=((0,2),(1/2,0)), A1=((0,1/2),(2,0)).

Each odd product is antidiagonal with determinant -1 and squares to
the identity, so its spectral radius is one. Nevertheless
P_01=diag(1/4,4). Under fair independent digits, the logarithmic
diagonal ratio of even products is a centered sum of independent
bounded variables. Its expected absolute value is O(sqrt(k)), so
the fair top exponent is zero. The joint spectral radius is at
least two. Multiplying both generators by a common r>1 gives the
same discrepancy above a positive exponent.

Thus padding a high-rate even word to an odd length can destroy its
spectral rate, despite invertibility of every padding matrix. A
spectral padding hypothesis is separate from actual-prefix visibility.
This example is not a weak Collatz value. Even periods detect it:
at length eight, multiplication by three sends the block of value
21 to that of value 63, with products diag(1/64,64) and I.
These residues lie on a genuine multiplication-three cycle modulo
255 after division by its factor three. Tracking such coprime
divisor cycles is a tested repair of the odd-period filter, not an
all-product rigidity theorem.

## Even periods close the common cyclic weighted-permutation class

[[theory/models_computation/weak_proper_interpretations/L8311_cyclic_phase_rate_rigidity/_index|The cyclic-phase rigidity theorem]] excludes every linear pair

    A_b e_j=a_(b,j)e_(j+1 mod d),  a_(b,j) nonzero,

with arbitrary real signed weights, any seed, and a
positive-definite quadratic readout. Both digits must have the
same cyclic permutation; affine translations and singular
readouts are not included.

The all-ones native segments force the odd generator's geometric
mean magnitude above one. Odd periods coprime to d then compare
the near-all-ones words of values D-1 and D-3 and equate the two
generators' geometric mean magnitudes. At the even lengths
p=2d(3N+1), the power of three in D=2^p-1 is fixed. Sparse
isolated one bits, with a bounded bottom correction, can therefore
lie on genuine multiplication-three cycles while realizing any
nonnegative phase-count proportions. Multiplication by three
replaces each isolated one by 11.

Writing beta for the phase differences between the digit log
magnitudes and S for cyclic shift, the rate equalities imply
that the convex hull of the shifts of beta equals its image
under I+S. All distinct shifts are vertices of the same norm.
Thus (I+S)beta=S^k beta for some k. A nonzero Fourier mode would
require a root of unity zeta satisfying 1+zeta=zeta^k, which is
impossible. The two digits have equal magnitudes in each phase
and share an expanding quadratic norm; the actual all-odd
segments contradict weakness.

The proof supplies its own native visibility argument. The
support of an actual state rotates with its binary length, so
an arithmetic prefix class can excite every needed diagonal
coordinate. This is a property of this class, not a general
replacement for the masking hypothesis. No normality input N*
or group assertion for an arbitrary normalized semigroup is
used. For multiplication by five the sparse relation becomes
I+S^2; beta=(2,1,-1,-2,-1,1) satisfies (I+S^2)beta=S beta,
so this test correctly leaves a nonzero control mode.

The exact remaining link is to replace the additive phase-count
formula for a weighted cyclic permutation by a valid argument
for general matrix products. Different digit permutations and
affine translations change that formula. The general source
bound and PSD readout lower estimate remain open. This is a
proved repair for one class, not a surviving weak construction.

## Singular constant-radius semigroups need not be groups

In dimension two take

    R=((0,-1),(1,0)), P=((1,1),(0,0)).

The generated semigroup contains exactly twelve matrices. Four
are powers of R and eight have rank one. Indeed P=u v^T with
u=e1, v=(1,1), and v^T R^j u is always 1 or -1. Every product
containing P is consequently a signed R^i P R^j. All products
have spectral radius one and Frobenius norm squared two.
The algebra spans M_2(R), so the pair is irreducible. P is singular.

In dimension three the cyclic coordinate permutation R and
P=e1(1,1,-1) give the same phenomenon: a 21-element semigroup,
with full nine-dimensional matrix algebra. Thus even equality at
all lengths cannot force a normalized irreducible semigroup to
be a group. The [finite evidence](necklace_checks/_index.md) closes
these semigroups exactly. These examples are algebraic controls,
not candidate weak values. For the two-dimensional pair scaled
by r>1 and initialized at e1, the edge 3->5 already has slack
-1+(r^2-r^4)Q(e1)<0 for every PSD Q.

The published study of constant-radius semigroups explicitly
distinguishes nonsingular and singular cases and treats the
low-dimensional singular classes. It is contextual literature;
the counterexamples and conditional proof here are derived
directly. [Protasov and Voynov, Linear Algebra and its Applications
513 (2017), 376--408](https://doi.org/10.1016/j.laa.2016.10.013).

## A repair that needs no group or arithmetic equidistribution

[[theory/models_computation/weak_proper_interpretations/L8310_compact_normalized_prefix_obstruction/_index|The compact normalized prefix theorem]] replaces the group inference.
For a bounded irreducible normalized semigroup with zero fair
exponent, a contracting word would force negative exponent by
independent block occurrences. Hence every product has radius one.
A minimal-rank image in the compact closure survives every
continuation with a uniform lower bound. Irreducibility lets the
actual seed enter a neighborhood of such an image after a fixed
prefix. All words beginning with that prefix retain expansion.

With an all-source upper bound and a readout lower bound on this
quotient, choose a target numeral in that leading-prefix interval
congruent to -1 modulo 3^K. The interval can have width 4^K, so
such a target exists by elementary counting. The finite climb
2^K m-1 -> 3^K m-1 gains K log_2(3/2)+O(1) binary digits,
contradicting weak expansion. The theorem allows singular
normalized maps and closes this conditional case without a
uniform lower bound on every product applied to every vector.

The remaining inputs are exact: derive the all-word source bound
and normalized zero exponent, and prove the actual readout lower
bound. For PSD Q the latter is independent. For example
X(n)=2^L(n)e_(n mod3), with digit maps twice the residue
permutations and Q(x)=x0^2, has no nonzero common invariant
subspace in ker Q, yet Q(X(3m+1))=0 identically. This is a
counterexample to automatic comparability, not a weak value.

An irreducible real matrix semigroup with bounded spectral radii
is bounded: in its finite-dimensional irreducible real algebra
the trace pairing is nondegenerate, by the simple-algebra
classification. Choose a basis S_i from the semigroup. The
coordinates tr(X S_i) are bounded by the spectral-radius bound
because X S_i is again a semigroup member, and they determine X.
This elementary trace argument applies only after an all-word
spectral bound has been proved. Odd-period equality leaves that
input open, as the antidiagonal example shows.

## Number-theory input remains separate

One proposed input asks for infinitely many odd p such that each
<2,3>-orbit modulo 2^p-1 contains a p-bit cyclic word with fair
frequencies of every fixed block length. Density of a multiplicative
orbit in the circle is not that statement. The literature check
on 2026-10-28 found quantitative orbit-density results and
entropy-dependent distribution bounds in [Bourgain, Lindenstrauss,
Michel and Venkatesh, Some effective results for x a x b,
Sections 1.4--1.10](https://math.stanford.edu/~akshay/research/blmv.pdf).
Their stated hypotheses do not supply the proposed uniform
word-normality conclusion for this Mersenne family.

For prime moduli, small-subgroup exponential-sum estimates consume
a subgroup-size hypothesis; composite versions require additional
conditions. No uniform power-size bound for the <2,3> subgroup
at the required Mersenne moduli is established here. The prime-field
scope is explicit in [Bourgain, Glibichuk and Konyagin,
Estimates for the number of sums and products and for exponential
sums in fields of prime order](https://doi.org/10.1112/S0024610706022721).
These sources are scope checks, not imported premises of an exclusion.

There is an elementary obstruction to using all odd p. If 3 divides
p, the orbit of (2^p-1)/7 consists of repetitions of three-bit
words in the six nonzero classes modulo seven. Each such word
omits 00 or 11 as a cyclic two-bit block. Its two-bit discrepancy
is at least 1/4, uniformly in p. This does not refute an infinite
subsequence formulation avoiding those lengths.

Finite cyclic-block tests through p=19 and exact optimal
three-block witnesses in all three orbits at p=31 do not prove
the asymptotic input. At p=31 the discrepancy is 7/248,
optimal by integrality of the eight three-bit counts. The
[replay](necklace_checks/_index.md) records the precise finite
coverage and witnesses. No exhaustive test of p=21,23,25,27,29
is claimed.

## Other attempted bridges

For the rotating reset at a=1/2, s=c0=0, the homogeneous single
state span has dimension four, whereas the joint companion span
of (z(m),z(3m),z(3m+1),z(3m+2),1) has dimension thirteen already
for m<=256. Thus no affine maps of this three-dimensional state
alone implement all three base-three companions. An exact
simultaneous-base linearization is not present in that family.

Negative-integer transport is a valid finite identity: if r_j
follows shortcut 3x-1 and o_j counts its odd steps, then the
3x+1 orbit from 2^N-r_0 has

    n_j=3^o_j 2^(N-j)-r_j,  j<N,

as long as these integers are positive. The cycles beginning at
5 and 17 give factors 9/8 and 2187/2048 after their respective
periods. These finite comparisons still leave their actual
leading-prefix readouts dependent on o_j. They do not provide
a phase-independent lower bound for a signed readout, nor a
divergent positive orbit.
