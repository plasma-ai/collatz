---
name: theory/g1_tower/L12070_positive_polynomial_affine_ceiling/_proof
desc: "Author proof of L12070."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L12070_positive_polynomial_affine_ceiling/_proof

***

Let q=2^K, K>=1, and let rho be odd with 0<rho<q. Define

    h = min{a+b : a,b positive integers, a*rho+b == 0 mod q},
    t = min{max(p,s) : p,s positive integers, p == rho*s mod q}.

Do not impose gcd(p,s)=1 or s odd. The unreduced pair, including any
common binary factor, is part of its height and its congruence.

## The initially attempted odd-denominator comparison is false

The odd-denominator variant uses t_odd, with p,s odd, and sought h*t_odd<=C*q for
an absolute C. For K>=2, set rho=1+q/2. Then

    h=q/2,       t_odd=q/2+1,       h*t_odd/q=q/4+1/2.

For h, odd a<q/2 has b=q/2-a and sum q/2. Even a gives sum at least q;
odd a>q/2 gives a still larger sum. For t_odd, odd s<q/2 has its least
positive p=s+q/2; larger odd s already exceeds q/2. This proves the stated
minimum and refutes every fixed C. These are source-class counterexamples
to this comparison, not asserted H1 words.

The repair allows the even pair p=s=2, which here gives t=2. The next
lemma proves exactly how such a pair may be used without pretending
that p/s belongs to the original binary ball.

## Weighted rational evaluation lemma -- proved

Let P(X)=sum_(i=0)^e c_i X^i be a nonzero integer polynomial of degree
e>=1 with all c_i>=0, and H=sum c_i. Suppose 2^nu divides P(rho+qz)
for every integer z. For every positive pair p,s with p-rho*s=q*u,

    nu-log2 H <= e log2(max(p,s)) + v2(e!).               (8)

Proof. Write the exact Newton expansion

    P(rho+qz)=sum_(j=0)^e d_j binom(z,j).

Each d_j is an integral combination of P(rho+qk), hence is divisible
by 2^nu. Evaluate at z=u/s and multiply by e!*s^e. For each j,

    e!*s^e binom(u/s,j)
      = (e!/j!)*s^(e-j)*product_(0<=i<j)(u-i*s)

is an integer. Therefore 2^nu divides e!*A, where

    A=s^e P(p/s)=sum c_i p^i s^(e-i)

is a strictly positive integer. Consequently

    nu <= v2(e!)+v2(A) <= v2(e!)+log2 H+e log2(max(p,s)).

This proves (8). In particular the cost of removing the odd-denominator
restriction is at most v2(e!)/e<1 bit per degree. This is a fixed-divisor
argument; it is not an invocation of a rational realizer or of a second
orbit source. No coefficient content can evade it: apply it to the fully
primitive P after that content has been removed. QED.

## Positive-cone lattice comparison -- proved

The exact minima above satisfy

    q <= h*t < 2q.                                      (9)

For the lower bound, every admissible pair of pairs satisfies

    0 < a*p+b*s == s*(a*rho+b) == 0 mod q,
    a*p+b*s <= (a+b)*max(p,s).

For the upper bound, let (a,b) realize h and put

    J={(x,y) in Z^2 : x == rho*y mod q},
    u=(-b,a) in J.

The lattice J has determinant q and both coordinate axes first meet it
at distance q, because rho is a unit modulo q. Also h<=q, by the pair
(1,q-rho), so 0<a,b<q. The vector u is primitive **in J**: a nontrivial
integer division inside J would give a smaller positive pair. Extend u
to a lattice basis (u,v), choosing det(u,v)=-q. Explicitly, u has coprime
coordinates in any basis of J, and Bezout's identity completes those
coordinates to a unimodular matrix. Thus for v=(p,s),

    a*p+b*s=q.                                         (10)

By replacing v by v+k*u, arrange 1<=p<=b. First suppose a<=b. If s<0,
then -v=(-p,-s) is another negative/positive vector of J, and
p-s<a+b: indeed (10) gives -s<a*p/b<=a, while p<=b. This contradicts
minimality. If s=0, membership in J requires q|p, impossible for
p<=b<q. Thus s>0.

If p>s and p<b, then u+v=(-b+p,a+s) gives the smaller positive-pair
norm h+s-p, again impossible. If p=b, then u+v=(0,a+s) lies on the
vertical axis, so q divides a+s. Equation (10) becomes q=b(a+s),
forcing b=1; a<=b then gives a=1 and s=q-1>=p. In every case p<=s.
It follows that

    t <= s < q/b <= 2q/(a+b).

If a>b, exchange the two coordinates, equivalently replace rho by its
inverse modulo q and interchange a,b. The definitions of h and t are
unchanged by that exchange. This proves (9). All steps concern exact
rank-two lattices, with no asymptotic geometry-of-numbers input. QED.

## The best primitive affine price and the polynomial ceiling -- proved

Let B_1 be the supremum of nu-log2 H over primitive positive affine
forms A*X+B, with their **exact** uniform binary divisor on rho+qZ.
Then

    B_1=log2(q/h).                                      (11)

A primitive positive affine form with a positive binary divisor has
A and B odd, so nu<=K. Multiplying it by 2^(K-nu) puts its coefficient
pair in the defining lattice for h. This gives nu-log2 H<=log2(q/h).
Forms with nu=0 have a negative price and cannot improve it, since h<=q.

Conversely, a minimizing pair (a,b) has gcd g a power of two: division
by an odd common factor would preserve the congruence and reduce h.
Its primitive form has height h/g and divisor at least 2^(K-v2(g)),
giving the reverse inequality. The upper bound just proved then forces
equality. This pays the full coefficient gcd, including the possibility
that the optimum raw pair is even.

For every P in the weighted evaluation lemma, put B(P)=(nu-log2 H)/e. Combining (8)--(11) gives

    B(P) <= log2 t + v2(e!)/e
          < B_1+1+v2(e!)/e < B_1+2.                    (12)

Thus arbitrary degree and arbitrary positive polynomial selection add
at most an absolute constant to the best positive affine source-class
price. This includes every primitive determinant of a positive compressed
pencil in the live construction, regardless of how its isotropic choices
or integer compressor were obtained. It also controls individual compressions beyond the
single-covolume obstruction, and uses no rank or saturation hypothesis.

This is **not** a proof that an actual-word B_1 estimate, or an individual
compression family proving it, is unavailable. Nor does it apply to every
polynomial certified nonzero only on positive integers or only on its
positive source class: such polynomials may have negative coefficients.

Exact affine domination, with zero constant, is already false for the
larger class of nonnegative-coefficient polynomials. At q=32, rho=3,
the minimum is h=12 and B_1=log2(8/3), while

    P(X)=7X^2+1,    H=8,    nu=6,    B(P)=3/2.

Here 3/2-log2(8/3)=0.0849625... . The polynomial has nonreal roots,
so this small counterexample does not assert the same strict advantage
inside the more restrictive negative-real-root Gram class. That further
constant refinement is unnecessary for the cofinal question.
