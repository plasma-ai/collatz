---
name: research/models_computation/source_arithmetic_tools/logarithms/lattice_scope
title: "Scope of transverse lattice bounds and real coding"
desc: "Necessary q-ary value bounds do not exclude quadratic suppliers; available-domain substitutions and separated real coding leave the fixed positive integer intersection open."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Scope of transverse lattice bounds and real coding

***

These are author derivations and finite scope checks for the
[[research/models_computation/source_arithmetic_tools/logarithms/homogeneous_contacts|useful-row construction]].
They do not prove a uniform useful bound or rule out all possible suppliers.
Use p=243,q=128,R=115,r=p/q,beta=q/p and alpha=1-beta.
Every actual native path has qy_(i+1)=py_i+R e_i with binary e_i
and y_0=106 modulo 115, y_0>=106.

## The transverse bound with matched norms

For d>=0, M>=1, N=d+1 and Q=q^M, take a legal prefix through
d+M and put Y=(y_d,...,y_0), H_(t,i)=e_(d+t-i). Define

    Lambda={a in Z^N: Ha=0 modulo Q}.

Iterating the endpoint recurrence gives

    Y_i=-R p^(-M) sum_(t<M)p^(M-1-t)q^t H_(t,i) modulo Q.

Thus Q divides <a,Y> on Lambda, and Y/Q lies in its dual lattice.
The full dual is Z^N+Q^(-1)H^T Z^M, by the annihilator identity
for the finite congruence group. If H has full row rank modulo two,
its Smith factors are odd, so det Lambda=Q^M and
Lambda=ker_Z H+QZ^N. Rational rank alone is not that hypothesis.

Let g>0 be the gcd of <a,Y>/Q on Lambda and let
U=Lambda intersect Y-perp. Projection onto the unit normal Y/||Y||
maps Lambda onto the one-dimensional lattice of spacing
delta=Qg/||Y||_2. A basis of U extended by a preimage of Qg gives

    det U=det Lambda ||Y||_2/(Qg),
    delta <= min_(useful a)||a||_2
          <= sqrt(delta^2+mu(U)^2),
    min_(useful a)||a||_1 >= Qg/||Y||_infinity.

Here mu(U) is its Euclidean covering radius. The upper bound is
for the full Lambda, by reducing one preimage modulo U; a sublattice
inherits the lower bound but not that upper bound. For d=0, use the
rank-zero lattice and covering radius zero.

Endpoint growth gives ||Y||_infinity<=(y_0+1)r^d. A useful row
cannot have l1 norm below Q/((y_0+1)r^d). This is a necessary
integer-value bound. Proving an incompatible upper bound under a
hypothetical infinite source remains a possible contradiction proof.
The Euclidean delta itself need not exceed that l1 threshold: the
retained d=M=8 word has g=1 and
||Y||_2^2/((y_0+1)^2r^(2d))>1.384.

When the prefix before d contains a one, native g=1: since
QZ^N is contained in Lambda, g divides gcd(y_0,...,y_d); that
gcd divides R by a recurrence with digit one, whereas y_0 is
coprime to 115. This still says nothing about mu(U).

The lower bound cannot be reversed using source size alone. For
d=0,M=3, word 111, the least native source is 159383551 and
Lambda=q^3 Z. Its useful minimum stays q^3=2097152 as the source
increases within that native residue class; here g=y_0. Dropping
g produces a lower estimate tending to zero, not a short vector.
In particular no equivalence of all finite-horizon suppliers follows.

## Quadratic lowering does not enter this linear lattice

[[theory/models_computation/L11241_integral_quadratic_source_quotient/_index|L11241 gives endpoint divisibility directly]]:
Q_quad(y)=115 L(y) and q^K divides L(y). It does not give
H L=0 modulo q^K for the linear binary windows. At J=2, word
0101110 and y_0=29373335653196416, a retained lowered row is

    L=(-73808,38976,1985553,-1045952).

Its four window values are

    (-1006976,865793,978577,1950721),

so it is outside that linear congruence lattice. Nonetheless
L(y)=-7413650458973044736 is nonzero and divisible by
128^4=268435456. The original is n=9195131161000615.
All 37 retained quadratic/control rows in the finite test have this
nonmembership, while retaining endpoint divisibility; 29 are useful
and eight vanish at their actual source. Their full quadratic rows
and complete endpoints are recomputed from the existing evidence.

This refutes the containment, not the direct integer lower bound or
the quadratic construction. The actual integral lift is instead
[[theory/models_computation/L11242_lift_index_and_useful_quotient/_index|the complete mixed source quotient of L11242]].
Its metric upper bound remains a separate open input.

## Available analytic domains and their paid pullbacks

For a hypothetical infinite ordinary source write F(z)=sum e_i z^i
and

    W(z)=sum q^i y_i z^i=(y_0+RzF(qz))/(1-pz).

The available domains are meromorphic |z|<1/q at the real place,
holomorphic |z|_2<q from integrality, and at least unit disks at odd
places. The product of these specified radii is one. This does not
classify all analytic continuations.

For a power substitution z^k the specified radii become q^(-1/k),
q^(1/k), and one elsewhere. A rational scaling az^k leaves their
product one after its other-place costs, by the rational product
formula. Thus these pullbacks supply no gain from the given domains.

A rational Mobius map fixing zero and 1/p has form
phi(z)=az/(1+bz), b=p(a-1), a!=0. For a parametrized disk
psi at zero mapping into the pullback of a known disk of size R_v,
the disk derivative bound applied to phi composed with psi gives
|psi'(0)|_v<=R_v/|a|_v. Multiplying over all places again gives
one. Restricting an inverse image that contains infinity to a finite
chart cannot enlarge this upper bound.

For integer a!=0, the centered disks certified directly have radii

    1/(q|a|+|b|) at infinity,
    min(q*2^v2(a),2^v2(b)) at two,
    l^min(v_l(a),v_l(b)) at each odd prime l,

with b=0 interpreted by the limiting infinite pole radius. Their
product is at most one, with equality only at a=1 in this integer
family. The finite check covers every nonzero a in [-128,128].
No claim about all substitutions or unknown larger domains is made.

Fixed polynomial filters and fixed residue-class extractions of
(1-pz)W=y_0+RzF(qz), after fixed denominator clearance and a
finite initial segment, have form G=sum q^(kn)h_n z^n with h_n
in a fixed finite rational set. If h_n is not eventually zero,
the root test gives exact Taylor radii q^(-k),q^k,1 at the
respective places, again with product one. If it is eventually
zero, G is a polynomial; that alone does not reconstruct F.
A different auxiliary series or genuinely extra domains remains
outside this calculation and open.

## Separated real coding still leaves the arithmetic intersection

Put D_i=alpha sum_(k>=0)e_(i+k)beta^k. The two inverse branches
overlap on I=[alpha,beta]. A finite suffix through B confines all
continuations to

    alpha sum_(k<B-i)e_(i+k)beta^k+[0,beta^(B-i)].

The evidence uses these intervals, never a chosen zero continuation.
Across 8190 short native histories it records 4517 forced visits,
69424 forced nonvisits and 16371 undecided positions. These are
finite words with changing native originals; no density statement
about a hypothetical infinite ordinary source follows.

Even zero overlap does not force simple coding. If an infinite word
avoids 000 and 111, then for e_i=0 a zero among the next three
positions gives

    D_i <= beta(1-alpha beta^2)=alpha-eta,
    eta=alpha(1+beta^3)-beta=54636689/3486784401>0.

Complementation gives D_i>=beta+eta for e_i=1. Arbitrary
concatenations of 01 and 10 avoid triples and give at least 2^m
words of length 2m. Distinct infinite words give distinct D_0,
since the separated branches determine each subsequent digit.
Thus positive symbolic entropy and aperiodic codes coexist with
zero overlap. They supply no positive ordinary native source;
the coupled real and binary arithmetic intersection remains open.

## Exact scope and reproducibility

On legal native inputs the step equals ceil(243y/128), and the
native coset persists. The whole ceiling map does not preserve it:
106 is native but illegal, and its ceiling image 202 is 87 modulo
115. On arbitrary 2-adic inputs the proper digit rule is algebraic,
a(z)=(-pz) modulo q in {0,...,q-1}, followed by (pz+a(z))/q.
Its expansion is z=-(1/p)sum a_i beta^i; a real ceiling has no
meaning on an arbitrary 2-adic number. Native digits are 115e_i.

Divergence of the minimum positive native K-step source is
equivalent to native termination, by nested survivor sets. A
specific exponential lower rate or lifetime linear in bit length
is stronger and is not acquired by that equivalence. The complete
selected ordinary/complementary tuple estimate with source-dependent
constants and positive slack remains independent of these constructions.

The 3x-1 cycles through 5 and 17 have defects -1,-139, failing the
positive-defect two-log application, and zero reflected growing
source. The displayed overlap margin fails at their beta values
8/9 and 2048/2187. The 5x+1 cycles through 13 and 17 have
125/128<1, failing the expanding and beta<1 hypotheses.

Run
`uv run --no-sync python wiki/research/models_computation/source_arithmetic_tools/logarithms/evidence/scope_main.py`.
It checks exact q-ary lattices, 66 full linear prices, 37 quadratic
rows, the complete short-word interval census, ten length-512
words and 256 integer Mobius maps. Inputs either have explicit
enumeration recipes or are already retained with L11234/L11241;
no disposable search output is needed. These are author checks,
not independent verification or an infinite acquisition theorem.
