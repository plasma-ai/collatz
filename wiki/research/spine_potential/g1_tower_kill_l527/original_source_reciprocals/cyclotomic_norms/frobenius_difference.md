---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/frobenius_difference
desc: A conjugate difference pays the entire content of multiple-deposit norms; a coupled binary and ternary family still has a bounded affine gain.
tags: []
sources: []
created: 2026-10-30T02:36:23Z
updated: 2026-10-30T04:30:06Z
---

# research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/frobenius_difference

The target is [[theory/spine_potential/L527_g1_tower_kill/_index|L527]],
with depths tending to infinity at all sufficiently late pd times.
The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/_index|complete-source norm argument]]
leaves a signed affine price open. Here two repairs are attempted:
retain several later deposits inside the norm, and force large signed
ternary content while also specifying the actual next binary depth.
The first has a uniform small-mass obstruction and, with real reciprocal
summability, an all-window reduction to affine prices; the second has an
explicit infinite family with a bounded paid gain.
Neither is an exclusion of an arbitrary H1 integer orbit.

All proofs and finite evidence here have author standing. No claim of
independent verification, strict weakening of L527, or target closure is
made. A supplier with unbounded gain on every hypothetical integer H1
orbit remains target-equivalent by the integer consumer and vacuity.

## The complete moving window

Fix the SAME positive ordinary source C=x0+1 throughout an orbit. Freeze
the complete prefix before a window at its rational value a>=0. For each
complete even block in the window, at odd ordinal l after E earlier even
letters, put

    b_l = 2^(l+E)(2^r-1)/3^l,  R(Z)=sum b_l Z^l,
    B=sum b_l.

Thus a+B is the complete positive prefix at the window's end. Each b_l
is positive, its binary valuation T_l=l+E is integral, and these clocks
strictly increase. No prefix is reset to a new seed.

For s>=2, put n=2^(s-1), let zeta be a primitive 2^s-th root of unity,
and set K=Q(zeta). Write alpha=a+R(zeta) in the power basis
1,zeta,...,zeta^(n-1). Let D=3^h be the least common denominator of its
rational coefficients and A=D alpha. Define

    H(X)=Norm_(K/Q)(D X+A),  c=content(H),  J=H/c.       (1)

The whole coefficient content c is a power of three, because the
leading coefficient of H is D^n. Whenever J(C) is nonzero, use the same
gain as the parent argument,

    g(J)=(v2(J(C))-log2 ||J||_1)/n.

The norm is taken over the primitive roots in this section, not over
all roots of Z^(2^s)-1. The latter product is addressed below.

## A difference that pays all ternary content

Let sigma(zeta)=zeta^3 and Delta=A-sigma(A). If R(zeta) is not rational,
then Delta is nonzero for every literal window above. Moreover

    c * 2^v2(J(C)) divides |Norm_(K/Q)(Delta)|.          (2)

Here are the full reasons, including the primes removed in (1).

First, the reduced coefficient of zeta^j is a signed sum of the b_l
with l congruent to j modulo n, the sign being (-1)^floor(l/n).
Every nonempty such sum is nonzero: its earliest summand has uniquely
least binary valuation. Distinct nonzero coefficients have distinct
binary valuations. On this basis sigma is a signed permutation,
j maps to 3j modulo n with its appropriate sign. In a fixed vector,
the nonzero coefficients on each permutation cycle must agree up to
sign, and hence have the same valuation. Distinct valuations exclude
every cycle of length greater than one. A positive signed singleton
would require 3j=j modulo 2n, which for 0<=j<n gives only j=0.
A negative signed singleton has zero fixed coefficient. Therefore the
only fixed literal tail is rational. This proves Delta!=0 in the
stated case without a generic-rank assumption.

Second, Phi_(2^s)(1+Z) is Eisenstein at two, so K has one place over
two and every automorphism preserves its valuation. For integer C,

    v2(A-sigma(A))
      =v2((D C+A)-sigma(D C+A)) >= v2(D C+A).

Taking the product over all n embeddings gives the binary divisibility
in (2). Dividing c changes no binary valuation. Nonrationality also
ensures D C+A!=0, so this value is not an unguarded root.

Third, three is unramified here. Explicitly, Z^(2^s)-1 is squarefree
modulo three, and its irreducible factors lift uniquely at each higher
power of three. On their roots the map zeta to zeta^3 is Frobenius, so
it preserves each lifted prime over three and preserves that prime's
valuation. Let e_P=v_P(A), normalized by v_P(3)=1, and let f_P be its
residue degree. Polynomial Gauss valuation gives

    v3(c)=sum_(P over 3) f_P min(h,e_P).                (3)

To see the content assertion, split H into its linear factors over a
three-adic splitting field. Each factor has coefficient valuation
min(h,e_P). The least coefficient valuation of a product is the sum of
those valuations: divide each factor by its minimum and reduce modulo
the residue field; the product of the nonzero reductions is nonzero.
There are f_P embeddings for each unramified prime. This proves (3),
including the possible case e_P>h. At the same prime,
v_P(A-sigma(A))>=e_P. Thus the norm of Delta is divisible by
3^(sum f_P e_P), and in particular by the ENTIRE c. This completes (2).

For every complex embedding tau, the rational prefix cancels and

    |tau(Delta)| <= 2 D B.

If B<1+a, evaluation at X=1 also gives

    ||J||_1 >= |J(1)| >= D^n(1+a-B)^n/c.

Combining both bounds with (2) proves the uniform estimate

    g(J) <= log2(2B/(1+a-B)).                           (4)

There is no discarded odd factor, fixed-order assumption, or constant
depending on the norm degree in (4). The number of deposits may grow.
The proof uses the literal separation of binary clocks only to rule
out Delta=0; the content calculation itself is a full norm calculation.

## What remains of the full dyadic norm

When R(zeta) is rational, (1) is exactly the n-th power of its primitive
affine form. For example this happens when every occupied l is divisible
by n. Conversely, the nonzero grouped-coefficient argument shows that
this divisibility is necessary. Let g0 be the largest power of two
dividing every positive occupied l, if one is present. The rational
components over all dyadic orders give at most the two affine forms
with rational constants

    a+B,   a+sum (-1)^(l/g0) b_l.                       (5)

An l=0 deposit has positive sign in both. Orders at most g0 give only
the first form. At order 2g0 the second form appears, and higher
primitive orders are nonrational. A tail supported only at l=0 is
entirely affine.

If a>=B, every conjugate of alpha has nonnegative real part. A real
factor X+alpha and every conjugate pair
X^2+2 Re(alpha) X+|alpha|^2 then have nonnegative coefficients.
Consequently every primitive component has nonnegative coefficients.
Gauss's lemma makes the full primitive norm the product of its
primitive components; their coefficient norms multiply at X=1.
Its gain is therefore the degree-weighted average of their gains.
Equations (4) and (5) imply that, when B<=a/4, every nonrational
component has gain less than log2(2/3), and any unbounded full-norm
supplier must already occur in one of the two signed affine forms.

Without a>=B, cancellation between factors costs at most ONE bit of
degree-normalized gain. For any nonzero polynomial f of degree d,
write M(f)=|leading(f)| product_roots max(1,|root|). Expanding its
linear factors gives ||f||_1<=2^d M(f). Also M(f)<=||f||_1: the mean
of log|exp(it)-rho| is log max(1,|rho|), obtained by integrating the
power series of log(1-z) inside the unit disk and taking the boundary
limit; hence log M(f) is the mean of log|f(exp(it))|, bounded by
log||f||_1. Since M is multiplicative, for the primitive components
J_i of any full norm J of degree m,

    product ||J_i||_1 <= 2^m ||J||_1,
    g(J) <= 1 + sum (deg J_i/m) g(J_i).                 (5a)

Gauss's lemma again gives the exact primitive product, and the value
orders add whenever J(C)!=0. Thus an unbounded full-norm gain ALWAYS
requires unbounded gain in an individual primitive component or affine
factor. Cross-factor cancellation is not a missing unbounded allowance.

This covers arbitrarily many deposits and variable dyadic degrees. It
also covers every window containing a bounded number of complete even
blocks at sufficiently late times of a divergent positive orbit. After
the first positive deposit, for an individual block with odd endpoint y,

    b/a < (1+C/a0)/y -> 0.

For k successive blocks, B/a is the product of their k factors
1+b_j/a_j, minus one. It tends to zero uniformly for bounded k.
This is where divergence of one ordinary integer orbit enters. A
family of finite realizers does not justify that limiting statement.

There is a stronger all-window fact at primitive order four. Its image
is

    (D X+A0)^2+A1^2,

where A1!=0. The least denominator ensures that A0,A1 are not both
divisible by three when h>0. Since -1 is not a square modulo three,
the entire content is one. For any integer C, a sum of two squares has
binary valuation at most 2v2(A1)+1. Its coefficient norm is at least
A1^2, so

    g(J)<=1/2.                                         (6)

This bound does not require a>=B. It rules out unbounded gain from
primitive order four even for long, large-mass windows.

## Large mass and the complete-source bound

Without a bound on the complete real source, (4) alone would leave
large-mass windows. The ordinary seed x0=26, with initial word
E O E^2 and C=27, gives a=0, R(Z)=1+4Z and the primitive component
J(X)=(X+1)^4+256. Its binary order is9 and coefficient norm272, so
its gain is positive. It is outside B<1+a and prevents a universal
negative bound on finite windows.

The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/summable_sources|complete-source argument]]
pays these windows by combining (2) with the primitive leading
coefficient. Since ||J||_1>=D^n/c, every nonrational component satisfies

    g(J)<=log2(2B),

without B<1+a. L6000's finite nonrepeating reciprocal estimate makes
the entire real source mass S finite on one divergent integer orbit.
Thus every such component has gain at most log2(2S), and the bound
tends to minus infinity uniformly over all ends and degrees as the
window's start tends to infinity. No large-mass nonlinear supplier
remains in this family. Equation (5a) pays cancellation between
components; the signed affine prices (5) remain open.

The complete-source page also retains two attempted repairs. Literal
formal H1 timing admits summable source mass, so it does not itself
contradict the reciprocal estimate. Primitive traces produce exact
affine filters with a first-mismatch binary order, but still need a
bound on their full ternary denominator and original coefficient price.

## Coupling ternary content to actual binary depths

The signed affine price in (5) remains separate. The following family
tests whether large ternary cancellation and a deep following odd run
are locally incompatible. They are compatible, even with small b/a,
but this family never supplies unbounded gain.

For any kappa>=1 choose even r>=2 with

    v3(2^(r+2)-7)=kappa+1.                             (8)

Such r exist: powers of four have order 3^(j-1) modulo 3^j.
The class 7/4 is 1 modulo three. Solve its unique even exponent class
at modulus 3^(kappa+1); of its three lifts to the next modulus,
exactly one raises the valuation. Either of the other two gives (8).
In particular r=2 modulo six and v3(2^r-1)=1.

Choose H=4r+8 and any d>=1. The finite word

    E O^H E O E^r O^d E                                (9)

has an ordinary positive integer realizer: induction on parity letters
gives its unique residue modulo 2^(length), and a positive representative
realizes every letter. At the displayed E^r block the actual run length
is r and its odd endpoint has depth exactly d. Different (r,H,d) use
different finite realizers; they are never one infinite H1 source.

For its complete old prefix and this block,

    a=1+2^(H+1)/3^H,
    b=2^(H+3)(2^r-1)/3^(H+1),  T=H+3.

Let k=(2^(r+2)-7)/3^(kappa+1), a positive odd integer prime to three.
Since H>kappa,

    a-b=1-2^(H+1)k/3^(H-kappa),
    U_-(X)=3^(H-kappa)(X+1)-2^(H+1)k.                 (10)

This is the entire primitive affine image. It removes exactly the
signed content 3^kappa from denominator 3^H. At the original C,
v2(U_-(C))=T+1=H+4, independently of d. Nevertheless the triangle
inequality for its two coefficients gives

    ||U_-||_1 >= 2^(H+1)k,
    g(U_-) <= 3-log2 k <= 3.                           (11)

The price includes the complete earlier prefix. Increasing kappa or d
therefore does not create an unbounded supplier in this family. In
fact b/a<1/4 for the stated H: b<(8/3)(2/3)^8(32/81)^r<1/4.
The failure is the full original coefficient price, not an inability
to realize the two congruence conditions simultaneously.

## Evidence, controls and consequence

The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/evidence/_index|finite checker]]
reconstructs full words and primitive norms, verifies (2) with the whole
content, compares the norm algorithms with resultants, and checks the
family (8)--(11). A small-tail eighth-root witness uses
E O^24 E O E^2 O E^6 O and C=98616475647. Its common denominator is
3^24 and its ENTIRE quartic content is 81; its binary order is 109.
Thus (4) has been tested where odd cancellation really occurs, not
only on content-one examples. These finite checks do not prove its
uniform statement, whose argument is above.

The arithmetic specifically uses the denominator prime three. For
q=2/5 the corresponding automorphism is zeta to zeta^5; at primitive
order four it fixes i. The difference of a nonrational i-component
then vanishes, and -1 is a square modulo five. Neither (6) nor the
nonvanishing proof can be imported unchanged. Signed ternary cycles
retain the same conditional norm inequalities; no unbounded supplier
has been asserted for them. The signed fixed point remains a rational
root, and the prescribed 9(M-7)/4096 still vanishes at seven.

The attempted multi-deposit repair is settled for every window on a
summable complete source, with all dyadic orders and all content paid.
An actual divergent integer source has precisely that summability.
The exact remaining issue is a useful signed affine selection, or a
different complete original-source construction. Neither an enlarged
norm-degree census nor an unpriced trace supplies it. L527 remains open.
