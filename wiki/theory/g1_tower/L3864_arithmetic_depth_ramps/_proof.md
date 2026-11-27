---
name: theory/g1_tower/L3864_arithmetic_depth_ramps/_proof
desc: Explicit Gaussian correction, complete denominator price and least-residual valuation exclude arithmetic depth ramps.
tags: []
sources: []
created: 2026-10-28T02:10:00Z
updated: 2026-10-28T02:10:00Z
---

# theory/g1_tower/L3864_arithmetic_depth_ramps/_proof

## Statement and original-source identity

Fix integers b,g>=1. There is no positive integer shortcut orbit whose
successive maximal odd-run depths eventually have the form d_i=h+b*i and
whose intervening even gaps all have length g. The same prescribed-word
exclusion holds in the positive y=x-1 chart for the negative-toll control.

The first run may be rebased arbitrarily far down such an assumed tail, so
h can be as large as needed. For sign sigma in {+1,-1}, set C=2^g-1. The
complete anchor identity in the appropriate chart is

    2^(h+b(i+1)+g) u_(i+1)=3^(h+bi)u_i+sigma*C,

where every u_i is the odd bank of the same ordinary integer orbit. Define

    P_j=j*h+b*j(j-1)/2,
    K_j=P_j+(b+g)*j.

Iterating the actual affine rows, with every toll retained, gives

    2^K_j*u_j=3^P_j*u_0
             +sigma*C*sum_(0<=i<j)2^K_i*3^(P_j-P_(i+1)).       (1)

Let

    q=(2/3)^b, z=2^(h+b+g)/3^(h+b),
    F(z)=sum_(i>=0) q^(i(i-1)/2)*z^i.

The series converges 2-adically, and also in the real numbers. Equation (1)
becomes the **finite**, exact identity

    3^h*u_0+sigma*C*F_j(z)
       =2^K_j*3^(h-P_j)*u_j,                             (2)

where F_j includes indices 0 through j-1. Consequently an infinite integer
realizer would satisfy 3^h*u_0=-sigma*C*F(z) in Q_2. More usefully, every
length-j actual prefix supplies (2), with its original source and its complete
endpoint. No source is restarted when j changes.

## Explicit signed correction

For m>=n+1, define the polynomial

    A(t)=product_(l=m..m+n-1)(1-q^l*t)
        =sum_(j=0..n)a_j*t^j,
    Q(z)=sum_(j=0..n)a_j*q^(-j(j+1)/2)*z^j.

Its constant term is one. Write c_s=q^(s(s-1)/2). The coefficient of z^s
in Q(z)F(z), for s>=n, is

    c_s*A(q^(-s)).                                      (3)

Thus the coefficients for m<=s<m+n vanish exactly. If P(z) is the part
of QF of degree less than m, then R=QF-P starts at degree m+n. This
specifies every correction coefficient and its sign, rather than relabeling
one terminal interval without a correction.

Equivalently, define the Gaussian polynomials G_(n,j)(q) by

    G_(0,0)=1,
    G_(n,j)=G_(n-1,j)+q^(n-j)*G_(n-1,j-1),

with zero outside 0<=j<=n. Expanding A gives

    Q_j=(-1)^j*q^((m-1)j)*G_(n,j)(q).                    (4)

Induction on the recurrence shows that G_(n,j) is an integer polynomial
in q with nonnegative coefficients and degree j(n-j). These facts also
follow directly by grouping the subsets in the expansion of A. No
denominator other than a power of three has been hidden in (4).

The original support is explicit: the coefficient Q_j times the i-th toll
has tag (i,j), sign sigma*(-1)^j, and formal degree i+j. If g_(j,e) is the
coefficient of q^e in G_(n,j), its evaluated contribution, after multiplying
by 3^H, is

    sigma*(-1)^j*C*g_(j,e)
      *2^[b*(i(i-1)/2+(m-1)j+e)+(h+b+g)(i+j)]
      *3^[H-b*(i(i-1)/2+(m-1)j+e)-(h+b)(i+j)].

It retains the original toll index i; the source terms retain the same u_0
and have the analogous tags (source,j,e). Low formal degrees give the
polynomial P. The middle degrees cancel by (3), and all higher finite degrees
remain in (13). Some high-degree displayed ternary exponents may be negative;
these are the explicit odd denominators of the right-hand side of (13), not
integer terms to which an unproved norm bound is applied. The left side (7)
is separately proved integral, and its two absolute values are compared.
This is a complete signed arithmetic consumer. It makes no assertion that
these overlapping tags are disjoint binary intervals or possess a new source
rank; those capacity-transport obligations remain open outside this proof.

## Full denominator and height price

Every Q coefficient, viewed as a polynomial in q, has degree at most
n(m-1). A term in P_s, s<m, has degree at most

    j(m+n-j-1)+(s-j)(s-j-1)/2.

The maximum is attained at s=m-1,j=n and equals

    E=((m-1)(m-2)+n(n+1))/2.                            (5)

For m>=n+1, E>=n(m-1). Hence all coefficients of P and Q have denominator
dividing 3^(bE). Since deg P=m-1 and deg Q=n, evaluating at z clears with

    H=bE+(h+b)(m-1).                                   (6)

In particular the following is an ordinary integer:

    L=3^H*(3^h*u_0*Q(z)+sigma*C*P(z)).                  (7)

This is the complete signed linear form that will be compared with itself
at the ordinary and the 2-adic absolute values.

Choose the initial tail so that 0<z<=1/8. This is possible because b>0 and
h tends to infinity while g is fixed. For q<=2/3,

    G_(n,j)(q)<=product_(l=1..j)(1-q^l)^(-1)<=3^j.

For completeness, the first inequality follows by writing the subset
polynomial as
product_(l=1..j)(1-q^(n-j+l))/(1-q^l), or by the elementary recurrence.
Since m>=3, 3*z*q^(m-1)<=1/6. Therefore

    sum_j |Q_j| z^j <=6/5,
    |P(z)| <= (6/5)*F(z) <=48/35.                      (8)

The second bound uses c_s<=1 and F(z)<=1/(1-z)<=8/7. These are uniform
ordinary bounds, with all signs and coefficient sizes paid. From (7)--(8),

    |L| <=2*3^H*(3^h*|u_0|+C).                         (9)

No estimate on a varying-dimensional S-unit constant is used.

## Exact binary price of the residual

For s>=m+n, (3) gives

    v2(R_s)=b*(s(s-1)/2+n*m+n(n-1)/2-n*s).              (10)

Indeed each factor 1-q^(l-s) has valuation b(l-s), as l-s<0.
After evaluation at z, the valuation increases strictly with s: its
successive difference is b(s-n)+h+b+g>0. The first residual term is
therefore uniquely least, with valuation

    V=b*(m(m-1)/2+m*n-n)+(m+n)*(h+b+g).                 (11)

This also follows from the exact leading coefficient

    R_(m+n)=(-1)^n*q^(m(m-1)/2+mn-n)*product_(j=1..n)(1-q^j).

There is no cancellation hidden in this valuation.

Take an actual prefix of length N=m+n. The omitted series F-F_N has
valuation K_N. The endpoint term in (2) likewise has valuation K_N,
because the actual endpoint bank is odd. Since

    K_N-V=b*n(n+1)/2>0,                                (12)

the exact *finite* identity

    L=3^H*Q(z)*2^K_N*3^(h-P_N)*u_N
          -sigma*C*3^H*(Q(z)F_N(z)-P(z))               (13)

has v2(L)=V. Here Q(z) is a 2-adic unit, C is odd, and all displayed
denominators are odd. Equation (13) keeps the complete terminal state;
its larger valuation is proved, not assumed away. The coefficients of
F_N are exactly the original tolls in (1). Thus the use of F as a convenient
formal series introduces no extra premise about the actual infinite orbit.

The comparison is now the elementary inequality for the *same nonzero
integer L*:

    2^V <= |L| <=2*3^H*(3^h*|u_0|+C).                 (14)

All common powers of three are accounted for in H. No changed bank,
unpriced signed complement, outside cofactor, or infinite terminal inventory
is used.

## Positive asymptotic margin

Set m=3r,n=2r, r>=1. Then

    E=(13r^2-7r+2)/2,
    H=b*(13r^2-7r+2)/2+(h+b)(3r-1),
    V=b*(21r^2-7r)/2+5r*(h+b+g).

Consequently

    V-log2(3)*H
       = (b/2)*(21-13log2(3))*r^2+O_(h,b,g)(r).        (15)

Its quadratic coefficient is positive, by the exact comparison

    2^21=2097152 >1594323=3^13.

For fixed u_0,h,b,g, (14) contradicts (15) as r tends to infinity.
This proves the stated prescribed-word exclusion. It also gives a finite
original-source height lower bound for a length-5r ramp prefix; it does not
exclude such prefixes with a different, larger source for each r.

For the exact L3591 word, b=g=1,h=16. In that case

    H=(13r^2+95r-32)/2,
    V=(21r^2+173r)/2.

The integer initial bank of a length-5r prefix must obey (14), with these
values and C=1. Thus the formal increasing-depth word in L3591 has no one
positive integer realizer. L3591's separate theorem about diffuse ranked
storage is unchanged; a family of finite realizers remains possible.

## Controls and exact standing

The sign sigma changes only the signed term in (7) and (13); the valuation
and absolute-height proofs remain valid. The negative-toll bounded cycles do
not have increasing depths, so this excludes none of them.

For multiplier five in y=3x+1, the same construction uses q=(2/5)^b,
z=2^(h+b+g)/5^(h+b), and denominator price 5^H. Its decisive coefficient
is (b/2)*(21-13log2(5))<0. This argument supplies no exclusion there.
The finite multiplier-five realizers are also required to satisfy
2^h*u_0=1 mod 3; the checker enforces that initial chart constraint, which
the actual letters then preserve. Delta(u)=9(u-7)/4096 is untouched.

This proof is author-recorded, tier 0. Its infinite conclusion is the proof
above, not the finite computations. The checker builds the
Gaussian coefficients, verifies every prescribed zero, denominator and
valuation, constructs a new finite ordinary-integer realizer for each test,
and replays its complete affine prefix. No theorem about arbitrary H1 depth
sequences, bounded perturbations of a ramp, or the whole L527 follows yet.
