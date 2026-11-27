---
name: theory/g1_tower/L3895_exact_prefix_quadratic_content/_proof
desc: "Local proof of the full content formula, exact all-carry optimizer, fixed-bank precision, adaptive determinant and cycle counterexample."
tags: []
sources: []
created: 2026-10-28T06:19:35Z
updated: 2026-10-28T06:19:35Z
---

# theory/g1_tower/L3895_exact_prefix_quadratic_content/_proof

***

## Complete local coefficient content

**Complete content.** Let

    a=3^sigma, sigma>=1, U=aX+b, q=2^N C, N>=1,
    b,C odd and prime to three, C!=0.

Let D>0 satisfy D=2 mod4, D=2 mod3 and gcd(D,C)=1. Put

    P_(k,D)=(kU+q)^2+D U^2,  k in Z,
    epsilon=1 if k is even, and 0 if k is odd,
    L=min(sigma,v3((kb+q)^2+D b^2)).

Then its COMPLETE integer coefficient content is

    cont(P_(k,D)) = 2^epsilon * 3^L * gcd(|C|,k^2+D).       (C1)

No squarefreeness hypothesis on D is needed in this statement. The
coprimality with C and the specified residue at three replace that
hypothesis. D=2 is the adjacent-prefix determinant-two family, with k=B+R.

Write h=k^2+D. Its coefficients in increasing degree are

    (b^2 h+2bkq+q^2, 2a(bh+kq), a^2 h).                  (C2)

Use the convention vp(0)=+infinity in local minima.

At two, an odd k makes the leading coefficient odd. For even k the
leading and constant coefficients are two modulo four and the middle
coefficient is divisible by four. This proves the exact binary factor.

At an odd prime p other than three, a is a unit. The invertible local
change from X to U preserves the coefficient ideal, so its valuation is

    min(vp(h),vp(2kq),2vp(q)).

If p does not divide C this is zero. If p divides C and h, the assumption
gcd(D,C)=1 makes k a p-adic unit. The displayed minimum is therefore
min(vp(h),vp(C)). This proves the entire extra carry factor in (C1),
including arbitrary prime powers of C.

At three, b and q are units. If the constant coefficient is a multiple
of three, let r=k+q/b modulo three. Then r^2=-D=1 modulo three, and

    (bh+kq)/b = kr+D = r(k-r) = -r*q/b   modulo three

is a unit. Thus the middle coefficient has valuation exactly sigma;
the leading coefficient has valuation at least 2sigma. The ternary
content is exactly min(sigma,v3(P(0))). If P(0) is a unit, the
ternary content is zero. This completes the all-prime proof.

The sigma=0 edge case is also covered, with L=0 and without requiring
b to be a ternary unit. Now a=1, and the same local change of variable
at three makes the constant coefficient q^2 a unit. Thus no ternary
content occurs. The only ternary congruence in this case is the empty
one; no inverse of b modulo three is taken.

For determinant two this strengthens the divisor bound c_B | C to the exact identity

    c_B=gcd(|C|,(B+R)^2+2).                                (C3)

In particular only divisors of C on which -2 has a square root can
occur. If none of the prime divisors of C admits that root, c_B=1 for
every B and equality with the ternary-only optimizer defined below holds even when C>1. For example
five and seven cannot occur in c_B. This is an exact statement about
the carry factor; it gives no rate for the ternary level L.

## Integer-state transport of the same root condition

**Proved, with the original bank retained.** Suppose additionally

    U(M)=2^N n,  M,n positive odd integers.

For sigma>=1, n is a unit modulo three. In every case,

    b = 2^N n-aM,
    F_(k,D)=(kn+C)^2+D n^2,
    P_(k,D)(M)=2^(2N) F_(k,D),
    L=min(sigma,v3(F_(k,D))).                             (C4)

Indeed b=2^N n modulo a; hence P(0)=2^(2N)F modulo a.
This transports exactly the original ternary class. It does not replace
M by a residue family. The parity calculation gives

    v2(F_(k,D))=k mod2,
    v2(primitive(P_(k,D))(M))=2N+2(k mod2)-1.              (C5)

Thus the stated determinant hypotheses preserve the two determinant-two
binary precision values. The primitive polynomial is strictly positive
on the real line because q!=0 and D>0.

The quantity which must become favorable can now be written entirely
with the unchanged prefix and its actual odd state:

    2^(2N+p)*3^min(sigma,v3(F_(k,D)))*gcd(|C|,k^2+D)/H_D(k),
    p=k mod2.                                            (C6)

where

    H_D(k)=max(((a+b)k+q)^2+D(a+b)^2,
               ((b-a)k+q)^2+D(b-a)^2).

The constant and leading coefficients of P are positive. Hence its
coefficient norm is P(0)+[X^2]P+|[X]P|=max(P(1),P(-1)), which is
exactly H_D(k). The sign in the second evaluation is b-a.

This is the exact primitive ratio, not a guaranteed-divisor proxy. It
is at most M^2 by positive integer evaluation. Formula (C4) identifies
the extra input a useful norm estimate must use: information on the
actual n and C together with the ordinary norm-minimizing interval.
The source valuation and existence of ternary roots alone do not give it.

## The all-B optimizer can include every carry prime exactly

**Exact optimizer.** For fixed admissible D, use every
0<=L<=sigma and every positive divisor d of |C| for which -D has a
square root modulo d. For each such d and L choose all roots and impose

    k = rho_3-q/b modulo 3^L,  rho_3^2=-D modulo 3^L,
    k = rho_d modulo d,       rho_d^2=-D modulo d,
    k = p modulo 2,           p in {0,1}.                 (C7)

The modulus-one condition has one class. The three moduli are coprime,
so every combination defines one progression. Let H_min be the exact
minimum of the convex coercive function H_D on that progression. Then

    max_k 2^v2(primitive(P_(k,D))(M))/||primitive(P_(k,D))||_1
      = max_(L,d,rho_3,rho_d,p) 2^(2N+p)*3^L*d/H_min.      (C8)

For any integer k, choose its actual L and d=gcd(|C|,k^2+D).
Its ratio is bounded by the corresponding right-hand term. Conversely,
a minimizer in any class has at least the prescribed odd content 3^L d;
extra content only improves its true ratio. These two inequalities prove
equality. At least one of a+b and b-a is nonzero, so H_D is coercive.
Its minimum on each progression exists and can be found by exact
adjacent comparisons, using monotone adjacent differences. The content
is bounded by 2a|C| while H_D(k) tends to infinity, so the left-hand
maximum is also attained. No distribution assumption on the roots is used.

Let J_D denote the same maximum with d=1 only. Formula (C1) and
the optimizer equality give J_D<=E_D<=|C|J_D. In particular, if no
prime divisor of C admits a square root of -D, then E_D=J_D. A bound
log|C|=o(N) does not imply boundedness of C: bounded J_D need not bound
E_D, whereas unbounded J_D always forces unbounded E_D.

What (C8) does NOT do is force a good progression representative. The
all-order norm/root-distance input remains open even after every prime
weight has been made explicit.

## Adaptive determinant and carry content

The determinant-two family cannot collect an inert carry prime such as
five. Rather than declaring that loss unavoidable for positive
quadratics, change the determinant with its cost retained.

**Construction, proved.** For C>0 odd and prime to three, choose

    t=3 if C=1 mod4, and t=9 if C=3 mod4,
    D=tC-1.

Then D>0, D=2 mod4, D=2 mod3 and gcd(D,C)=1. All the preceding formulas
apply. The class k=1 modulo C or k=-1 modulo C collects the WHOLE
carry C, because k^2+D=0 modulo C. These classes can be combined with
either ternary root and either binary parity by CRT. The determinant
cost is explicit: D<=9C-1. On any sequence with log C=o(N), this choice also has log D=o(N). This is not a small-norm conclusion.

**Exact actual-source witness.** Take the initial odd bank
M=12899, initial depth two, ordinary seed 51595. The complete word is

    O^2 (E O E E) O^3 (E O E E) O^4.

Both complete gaps have toll 15. The adjacent primitive forms are

    U=9X+5,  V=729X+1045=81U+2^7*5,
    N=7, N_next=15, C=5.

Every ordinary parity and both exact source valuations were checked
from that seed. Choose k=1, so B=-80 in the original B family. Keeping
the same bank and both complete prefixes gives:

| D | full content | primitive coefficients, constant first | primitive value valuation | exact primitive ratio |
| --- | --- | --- | --- | --- |
| 2 | 1 | (416075,11790,243) | 15 | 8192/107027 |
| 14 | 5 | (83275,2574,243) | 15 | 8192/21523 |

The determinant change improves this exact ordinary-norm ratio by a
factor 107027/21523, nearly five, without changing its source precision.
Both ratios remain below one. No global optimality or cofinal gain is
claimed. A contact or reciprocal use of either polynomial still has to
pay its corresponding lift; no bound on those separate costs is asserted.

This finite witness is a genuine repair of one missed prime in the direct
family. It does not supply the final estimate. Its remaining joint
problem is the location of (C7) when D is now a specified function of C,
with the D term included in H_D. Varying D cannot be treated as free
ternary content.

## An all-order exact control for the proposed norm estimate

**False without H1's growing-depth input:** short good cutoffs, a pure
carry, arbitrarily high primitive source precision, and complete
coefficient-content formulas force the best ratio to grow.

The actual positive 1 -> 2 -> 1 ordinary cycle is a counterexample.
In its original odd-bank convention M=1 and every depth is one. At
reset sigma>=1 its complete data are

    N=2sigma, a=3^sigma, q=4^sigma,
    U=aX+(q-a), R=3, C=1,
    K=2, D_reset=1, A=1, n=1.

These are the literal repeated O E word, not synthetic prefix rows.
Every reset is good and K+d=3=o(N). Both primitive source valuations
tend to infinity, and their excess over N_next tends to infinity as
well. Depth does not tend to infinity, so this is not an H1 example.

For determinant two take k=-1 (B=-4). The polynomial is

    P=(-U+q)^2+2U^2.

Its content is one by (C1). For every sigma>=2 all its coefficients
are nonnegative: the middle coefficient is 2a(2q-3a)>=0. Consequently

    ||P||_1=P(1)=2q^2=2^(2N+1).

Its primitive ratio is exactly one. The original-bank integer consumer
bounds every competitor by M^2=1. Thus the COMPLETE global optimizer is

    E_sigma=J_sigma=1 for every sigma>=2.                 (C9)

This is an all-order proof, not a bounded search. It scopes the missing
input more sharply than modular solvability: the inherited short-cutoff
conclusions by themselves cannot carry the direct norm step. A proof
must exploit growing H1 depths or another consequence not possessed by
this cycle. It does not refute the actual-H1 assertion.

**A bound for variable determinant.** A tempting generic
replacement is a dimension/volume estimate giving k^2+D=o(a), for
example O(a^(2/3)), while enforcing the whole ternary dividend a.
The same actual cycle rules out that estimate without further source
conditions. Here q/b=1 modulo a, so full ternary divisibility requires

    (k+1)^2+D=0 modulo a.

The left side is a positive integer. Therefore

    (k+1)^2+D>=a,  k^2+D >= (a-2)/2.                     (C10)

This lower bound holds even when D is unrestricted positive, hence also
when D=2 mod4 and D=2 mod3. It rules out any uniform sublinear bound.
The admissible choice k=1, D=2a-4 meets this order of cost. Its complete
content is a, but its primitive coefficient norm is still 2q^2 and its
primitive ratio is still exactly one. Full ternary content has not
escaped its ordinary price.

The adaptive D=3C-1 or 9C-1 construction is not refuted by (C10) on H1;
on this cycle C=1 makes it the original D=2. The counterexample only
removes the proposed dimension-only argument. The source-conditioned
replacement remains live but unproved.
