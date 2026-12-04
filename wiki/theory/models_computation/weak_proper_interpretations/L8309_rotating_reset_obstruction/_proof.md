---
name: theory/models_computation/weak_proper_interpretations/L8309_rotating_reset_obstruction/_proof
desc: "Stable source periods, expanding output modes, actual prefix differences and literal PSD faces exclude the rotating reset."
tags: []
sources: []
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:20:00Z
---

# theory/models_computation/weak_proper_interpretations/L8309_rotating_reset_obstruction/_proof

Write Z=A0, U=A1=I+N, e=(0,0,1), and Q(x)=||Rx||^2 for a real
matrix R. No invertibility of R is assumed. Suppose all native edges
with start at least three are weak. Words are read most significant
digit first, so P_001=UZ^2 and P_011=U^2 Z.

## Actual prefixes expose every linear direction

The state after k appended ones is

    f(k)=U^k s+(binom(k,3),binom(k,2),k).

Its three nonconstant coefficient vectors have degrees three, two and
one, respectively, and form a basis of R^3: their coordinates are
triangular, with diagonal entries 1/6,1/2,1. Thus f(k) has full affine
span, for every s. In particular the four states at prefixes
q=3,15,63,255 are f(1),f(3),f(5),f(7); their affine determinant is 64.
Their pairwise differences span R^3. Each q is a positive multiple of
three, so q=3p with an actual positive input prefix p.

## A bounded source and an expanding output

Direct multiplication gives

    det(tI-P_001)=t(t^2-(a+1)t+a(2-a)),
    det(tI-P_011)=t(t^2-2t-3a^2+5a-1).

For 0<a<1, both nonzero roots for P_001 have modulus less than one.
If nonreal, their squared modulus is a(2-a)<1. If real, they are
positive, their midpoint is (a+1)/2<1, and the quadratic at t=1
is a(1-a)>0, so its larger root is less than one. Consequently the
affine block 001 has bounded iterates, with any translations and seed.

For 0<a<2/3, P_011 has the real eigenvalue

    mu=1+sqrt((1-a)(2-3a))>1.

For 2/3<a<1, its two nonzero eigenvalues are conjugate and have
squared modulus -3a^2+5a-1=1+(1-a)(3a-2)>1.
Let v be an eigenvector for either growing eigenvalue. Its last
coordinate is nonzero: with h=(0,0,1),

    det([h; h P_011; h P_011^2])=a(a-1)^2 != 0.

An eigenvector with hv=0 would be in the kernel of all three rows.

## Exact carries force a literal readout face

For each b in {2,4,6} take the b-bit input suffix of integer value
u_b=(2^b-4)/3, allowing leading zeros. Its output suffix has value
w_b=2^b-2 and consists of b-1 ones followed by zero. For every
positive p and integer k>=1, literal arithmetic gives

    3([p][001]^k[u_b])+2=[3p][011]^k[w_b].

This is the target of the native edge from
2([p][001]^k[u_b])+1. Its source state is bounded as k grows, by
the preceding source-block calculation. Source and target lengths
differ by at most one. Weakness therefore bounds the output readout
uniformly in k, for each of the four fixed prefixes p=q/3 above.

Subtract two output states. Translations cancel, so the linear map
on their prefix difference is

    Z U^(b-1) P_011^k.

The four prefix states affinely span R^3. It follows that
R Z U^(b-1) P_011^k is bounded on every fixed vector. On a growing
complex eigenvector v this forces R Z U^(b-1)v=0. Complexifying
a real linear map here is legitimate; boundedness holds separately
on its real and imaginary parts.

If the third coordinate of v is v3, then

    det([Uv, U^3v, U^5v])=-8 v3^3 != 0.

Their Z-images span the complexification of im Z. Hence RZ=0.
This is a statement about the literal readout kernel, with no
claim that this kernel is invariant under U.

## The exceptional value a=2/3

Use the source block 00011, of value three, and output block
01001, of value nine. The same suffixes initialize carry zero:

    3([p][00011]^k[u_b])+2=[3p][01001]^k[w_b].

At a=2/3 their characteristic polynomials are

    t(27t^2-46t+27)/27,
    t(3t-2)(27t-32)/81,

respectively. The source roots are zero and two distinct unit-modulus
roots, neither equal to one. Its linear powers and affine iterates
are bounded: the translation sums equal (I-P^k)(I-P)^(-1)c.
The output has eigenvalue 32/27 with eigenvector (-11/2,-3/2,1).
The same actual-prefix and three-suffix argument therefore gives
RZ=0 at this value too.

## Even weakness finishes the contradiction

Since RZ=0, every even state satisfies Q(z(2n))=Q(c0). Weakness
of 2n->n yields

    Q(z(n))<=Q(c0)+1,  n>=2.

In particular Rf(k) is a bounded vector polynomial for k>=1.
All its positive-degree coefficients vanish. Those coefficients
span R^3, so R=0 and Q=0. But W=L then increases from 3 to 5.
This contradicts the assumed full native weakness.

## Scope and controls

The proof uses positive finite numerals, their actual leading states,
and native edges. Every limiting family changes its starting integer;
it is not a divergent orbit. The constant +2 in 3m+2 initializes
the displayed carries, so changing the map requires checking that
arithmetic again. Bounded cycles of 3x-1 and 5x+1 allow weak constant
values. Excluding this uniformly proper format establishes no
divergence claim for any map.
