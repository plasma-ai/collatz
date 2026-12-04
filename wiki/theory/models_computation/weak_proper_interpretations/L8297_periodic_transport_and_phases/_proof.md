---
name: theory/models_computation/weak_proper_interpretations/L8297_periodic_transport_and_phases/_proof
desc: "Carry initialization, finite residue-span stabilization, and spectral transfer with its actual visibility condition."
tags: []
sources: []
created: 2026-10-27T22:41:00Z
updated: 2026-10-27T22:41:00Z
---

# theory/models_computation/weak_proper_interpretations/L8297_periodic_transport_and_phases/_proof

Use binary words from most significant to least significant digit.
For digit matrices B_b write B_w=B_(last)...B_(first).

## 1. Exact finite-integer transport

Let w have length t and value a, with D=2^t-1, 0<a<D and
3a not divisible by D. Let u be a fixed bottom word of length b.
For m=p w^k u, the value 3m+2 is read from below. The bottom
word initializes a carry j in {0,1,2}. One w block sends it to

    f(j)=floor((3a+j)/2^t).

This map is nondecreasing. Its iterates move monotonically after
the first step, so a fixed carry is reached after at most two
changes. Because 3a is not divisible by D, the unique fixed
carry is j*=floor(3a/D), and the fixed output block has value
a'=3a-j*D, lying strictly between 0 and D. Therefore for some
tau<=2 and a fixed bottom word u', independent of p and k,

    3(p w^k u)+2=(3p+j*) (w')^(k-tau) u',                    (1)

for every k>=tau. This is an identity of actual positive integers
with the displayed actual top prefix.

The excluded case 3a=0 mod D has two possible fixed carries
and outputs either an all-zero or an all-one block. It cannot be
replaced by the nonzero-residue formula. For odd t, gcd(3,D)=1,
so this boundary does not occur for 0<a<D.

## 2. Eventual residue spans

Let X(n) be a finite-dimensional digit representation whose two
matrices are invertible on V=span{X(n):n>=1}. For odd q define

    V(q,c)=intersection_N span{X(n):n>=N, n=c mod q}.

Each descending intersection stabilizes in finite dimension.
Appending digits gives

    B_w V(q,c) subset V(q,2^|w| c+value(w)).

If 2^t>=q, the t-bit suffixes send any fixed residue to every
residue modulo q. Invertibility forces all these subspaces to
have equal dimension. Thus every one-digit inclusion is equality:

    B_b V(q,c)=V(q,2c+b).                                    (2)

The common dimensions r_j for q=3^j form a nonincreasing sequence
of nonnegative integers. Choose J at its minimum. For j>=J,
inclusion in the parent residue space and equality of dimensions give

    V(3^j,c)=V(3^J,c mod 3^J).                               (3)

No effective bound on J follows from this argument, nor does a
finite observed plateau prove stabilization.

The global eventual span is V. Indeed, Cayley--Hamilton for the
invertible B_0 expresses X(n) in the span of arbitrarily long
zero extensions X(2^k n). Thus the union of the eventual residue
spaces spans V.

Automatic residue blindness is false. For X(n)=e_(n mod9), the
digit matrices permute r->2r+b mod9. The common dimensions at
moduli 1,3,9,27,... are 9,3,1,1,... . Each stabilized phase is
proper. This representation is not a weak value: L+||X||^2
already fails 3->5.

## 3. A sufficient condition for blindness

Suppose each B_b is a polynomial in B_b^k for every positive k.
Its action (2) permutes the finite family of residue spaces.
A suitable power preserves each member, so the polynomial
condition makes B_b itself preserve each member. Consequently

    V(q,c)=V(q,2c)=V(q,2c+1).

Because multiplication by two permutes residues modulo odd q,
all neighboring residue spaces agree. They all equal V.

For a unipotent B, the truncated series
B=(I+(B^k-I))^(1/k) is a polynomial because B^k-I is nilpotent.
More generally, the condition holds if no distinct nonzero
eigenvalues have a root-of-unity ratio. For each k their kth
powers are distinct; local inverse-power Taylor polynomials
on the Jordan blocks and Hermite interpolation give a polynomial
p with p(B^k)=B. Real coefficients follow by conjugation.
Thus an invertible residue-sensitive representation must have
a power resonance in at least one digit matrix.

## 4. Growth transfer and the combined phase map

Now let X(n)=(z(n),1) be the homogenization of actual affine
digit maps, invertible on V, with W(n)=L(n)+Q(z(n)) weak for
n>=2 and Q positive definite. A native edge 2m+1->3m+2,
together with (1), compares

    B_(u') B_(w')^(k-tau) X(3p+j*)
    and B_1 B_u B_w^k X(p).

The difference of integer lengths is bounded as k grows.
Positive definiteness therefore bounds the output norm by the
input norm plus a fixed constant in squared norm. Invertible
fixed factors and fixed shifts of k do not change exponential
growth rates. A singular fixed factor could destroy a growing
mode: diag(0,1) applied after diag(2,1)^k kills e_1. This is
why invertibility is explicit here.

Choose a stabilized modulus Q0=3^J from (3). A word w of length
t permutes its prefix phases by c->2^t c+a. If h is the order
of that permutation, B_w^h preserves V(Q0,c). Define

    r(w,c)=rho(B_w^h restricted to V(Q0,c))^(1/h).

This is independent of the chosen multiple h. The corresponding
output phase is c'=3c+j* mod Q0. The output prefixes 3p+j*
with p=c mod Q0 run through the residue 3c+j* modulo 3Q0.
By stabilization (3), their eventual span is the entire
V(Q0,c'), not an arbitrary proper subspace of it.

Choose finitely many such actual prefixes spanning V(Q0,c'),
past the finite thresholds at which both eventual spans stabilize.
At least one exposes a maximal-growth mode of B_(w') on that
phase; otherwise their span would miss that mode. All matching
input prefixes have phase c and rate at most r(w,c). The
native norm comparison therefore gives

    r(w',3c+j*) <= r(w,c).                                   (4)

For cyclic permutations of blocks, the usual invertible-product
conjugacy applies with the transported phase. Iterating (4)
gives equality only on cycles of the combined block/phase map.
The prefix update c->3c+j* need not be invertible, even if the
block update a->3a mod D is periodic. A block cycle alone does
not remove this qualification.

When all residue spans equal V, the phase label disappears.
The spectral radii of the homogeneous word matrices then agree
around every nonzero multiplication-three cycle. For odd t
multiplication by three is a permutation modulo D. Homogeneous
radii include the eigenvalue one and so already incorporate
the clipping max(1,rho) for linear parts.

The boundary block 01 also carries information. With bottom
suffix 00 its initial carry is zero and its repeated output is
11, with top prefix 3p. With bottom suffix 0 the carry is one
and its output is 00, with top prefix 3p+1. In actual integers,

    3(p (01)^k 00)+2=(3p) 1^(2k) 10,
    3(p (01)^k 0)+2=(3p+1) 0^(2k) 0.

Under residue blindness the same norm comparison therefore gives

    rho(B_01 restricted to V) >= max(rho(B_0|V),rho(B_1|V))^2.

In particular an expanding pure-one mode forces expansion on the
alternating boundary word too. It cannot simply be omitted from
an analysis restricted to nonzero block cycles. The pointwise
norm comparison also orders polynomial Jordan degrees when the
exponential rates agree; it supplies no bound on arbitrary word
products from cycle rates alone.

## 5. An exact finite test and its scope

For three-state weighted permutations let digit b send
e_r to 2^w_(b,r)e_(2r+b mod3), with six weights in {-1,0,1}.
The evidence exhausts all 729 choices and imposes equality of
the unclipped linear word radii on cycles at lengths
3,5,7,8,10,12. Its survivor counts are 171,34,11,11,11,11.
Every final survivor has

    w_(b,r)=c+h_(2r+b)-h_r.

A diagonal conjugacy therefore turns both maps into a common
scalar times permutations. Cycle means of integer edge weights
compute every tested logarithmic radius exactly.

This enumeration tests the unclipped equality system. Negative
rates could be hidden by homogenized clipping, so it is not an
exclusion of the original unshifted critical box. Adding a
sufficiently large common constant to all weights makes every
word expanding and leaves the equality tests unchanged. In that
explicitly rescaled expanding family it is a valid first test
of the proposed conformal-flag rigidity under whole-space cycle
equalities. Rescaling does not establish residue blindness:
without it, only the combined-phase comparisons in (4) are
known to follow from weakness. This test is not a theorem about
unrestricted real matrix pairs or all word lengths.

## Controls and remaining input

The carry identities retain an actual finite prefix, fixed bottom
suffix, and one positive integer. No 2-adic tail or ensemble replaces
them. A density assertion alone cannot make an output mode visible.
The finite phase reduction does not construct the four required
joint invariant sets. Nor do periodic rate equalities alone prove
a uniform norm bound or polynomial growth of every product.
Bounded 3x-1 and 5x+1 cycles admit constant weak values; no matrix
word or finite expanding segment here asserts native divergence.
