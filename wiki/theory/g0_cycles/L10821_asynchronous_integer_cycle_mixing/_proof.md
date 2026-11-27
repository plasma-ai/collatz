---
name: theory/g0_cycles/L10821_asynchronous_integer_cycle_mixing/_proof
desc: "Full-source integer admission for asynchronous affine mixing and four unbounded literal word languages."
tags: []
sources: []
created: 2026-10-29T06:50:00Z
updated: 2026-10-29T06:50:00Z
---

# theory/g0_cycles/L10821_asynchronous_integer_cycle_mixing/_proof

***

For a nonempty word B of positive exponents define

    rho(B)=sum_(i=0)^(|B|-1) 3^(|B|-1-i) 2^(sum_(j<i)B_j).

Set rho(empty)=0. The proof is self-contained; a native source means one
actual positive odd integer cycle for S_c(x)=oddpart(3x+c), where c is
positive odd. Ordinary means c=1.

## Construction and admission

Fix a positive odd integer c. For a word B let F_B(x)=a_B*x+c*b_B, with
a_B=3^|B|/2^sum(B) and b_B=rho(B)/2^sum(B). Word concatenation is in
chronological order. Suppose the complete source is

    e = W U W V,

where U,V are nonempty and W is any finite positive-letter word, possibly
empty. The output connectors P,Q may be empty. Write the
connector maps as U(x)=u*x+c*b and V(x)=v*x+c*d. Let X be the source
state before the first W and Y the state before the second W. Thus

    U(F_W(X))=Y,  V(F_W(Y))=X.

Choose a rational r, put s=1-r, and suppose literal positive-letter words
P,Q have maps P(x)=p*x+c*h, Q(x)=q*x+c*j satisfying

    q=r*v+s*u,          p*q=u*v,
    j=r*d+s*b,          q*h=r*v*b+s*u*d.             (18)

The target word W P W Q has the same full counts as e. Indeed equality
of the products of slopes implies equality of the powers of3 and2
separately. Define

    Z=r*X+s*Y,
    Z'=(u*s/q)*X+(v*r/q)*Y.

The coefficients of each combination sum to one. Every affine F_W
therefore commutes with them. Direct substitution into (18) gives

    P(F_W(Z))=Z',  Q(F_W(Z'))=Z.                   (19)

There is no bound on W and no independent target-source assumption in
this identity. The two output connectors may have different odd lengths
from the input connectors. That change is essential in the examples.

**Whole determinant admission.** Let r=a/M in lowest terms, M>0, and
let h_0=|W|+|U|. Uniqueness of the affine fixed point gives the exact
integer numerator identity

    M*rho(WPWQ)=a*rho(e)+(M-a)*rho(rotation_(h_0)(e)).       (20)

If gcd(M,D)=1, the source's full divisibility D|c*rho(e), at every
rotation, pays D|c*rho(WPWQ). In particular all dyadic r are admitted.
This is a whole-D statement, not admission modulo separately chosen primes.

There is a useful nonunit repair. Put B_1=WU, B_2=WV, and

    g_i=gcd(2^sum(B_i)-3^|B_i|, rho(B_i)),
    g=lcm(g_1,g_2),    M_0=M/gcd(M,g).

Take positive gcds. The actual integral B_i rows imply g_i|(X-Y), hence
g|(X-Y): multiply the endpoint difference by the path's power of2 and
use gcd(g_i,2)=1. Consequently Z=Y+a(X-Y)/M has reduced denominator
dividing M_0. Equation (20) also makes its denominator divide D. Therefore

    gcd(M_0,D)=1                                      (21)

is sufficient for ordinary or native integer admission. The full prime
powers in M matter; replacing this test by an unsupported squarefree or
gcd(M,D) cancellation is not justified. The contents here are those of
the two complete actual connecting paths WU and WV. Connector contents
alone cannot replace them when W is nonempty.

For c>0,D>0 the literal target's fixed point c*rho(WPWQ)/D is positive,
even if r is signed. After admission, every rotated target numerator is
divisible by D, since D is odd and the affine rotation relation divides
only by powers of2. Every state is odd because c,rho,D are odd. The full
literal rows then give exact valuations and the cyclic seam. Positivity,
integrality, and legal target exponents are therefore all paid before the
primitive-rank consumer is invoked.

## Four literal families

The following are identities for every allowed a,b and every common word
W. Here a,b are endpoint exponents, not slopes or affine offsets. The
replay verifies (18) as polynomial identities in 2^(-a),2^(-b), and the
displayed numerator identities give another direct check. Write R_U=rho(U)
and R_V=rho(V).

**Even K, odd A.** For a,b>=1 use

    U=(a,2,2,1,2,2,2,2,b),
    V=(a,1,2,2,2,1,2,2,b),
    P=(a+1,1,3,1,1,1,1,b+2),
    Q=(a,3,1,1,1,1,2,1,4,b).

Here v=2u, r=1/2, Z'=(X+2Y)/3,
rho(P)=(R_U+R_V)/6, rho(Q)=R_U+2R_V. The full source and target have
K=2|W|+18 and A=2sum(W)+2a+2b+25. The number of letters above1 falls by
5+1_(a>1)+1_(b>1).

For example R_U=3^8+33983*2^a, R_V=3^8+21109*2^a,
rho(P)=3^7+4591*2^(a+1), and rho(Q)=3^9+76201*2^a.
The identities follow from33983+21109=12*4591 and
33983+2*21109=76201. The last exponent b does not enter these numerators;
it enters the slopes and complete clock as required.

**Odd K, odd A.** For a,b>=2 use

    U=(a,2,2,1,2,1,b),
    V=(a,1,1,1,2,2,2,b),
    P=(a-1,1,1,5,1,b-1),
    Q=(a,1,2,1,2,2,1,2,b).

Here v=3u/2, r=1/4, Z'=(2X+Y)/3,
rho(P)=(R_U+R_V)/12 and rho(Q)=6R_U+R_V. The full counts are
K=2|W|+15, A=2sum(W)+2a+2b+17. The second rank coordinate falls by
3-1_(a>2)-1_(b>2), which is always positive.

**Odd K, even A.** For a>=2,b>=1 use

    U=(a,b+2),  V=(a,2,b),
    P=(a,1,b+2),  Q=(a+1,b).

Here v=3u, r=1/2, Z'=(X+3Y)/4,
rho(P)=(3R_U+R_V)/2 and rho(Q)=(R_U+R_V)/4. The full counts are
K=2|W|+5, A=2sum(W)+2a+2b+4. The second rank coordinate falls by one.
The connector U=(2,3) is a nonbinary instance of this family.

**Even K, even A.** For a,b>=1 use

    U=(a,1,2,2,1,2,2,2,b),
    V=(a,2,1,2,2,2,1,2,b),
    P=Q=(a+1,2,1,1,1,1,2,1,b+2).

Here u=v, r=1/2, rho(P)=rho(Q)=(R_U+R_V)/2. The source has
K=2|W|+18 and A=2sum(W)+2a+2b+24. The target is exactly (WP)^2,
so its primitive period is at most half the displayed period and its
first rank coordinate falls. This is a literal admitted half return;
parity coverage alone supplies no arbitrary-source selector.

All four statements allow nonbinary W. They concern specified complete
words WUWV, not arbitrary sources of the displayed parity. The input
cycle is not assumed to exist at forcing one. If it did, its full integer
closure would admit the indicated target before leastness is used.


The following table exposes all endpoint algebra. In each row the numerator
is C+E*2^a and the total exponent is a+b+t. Substitution into
F_B(x)=(3^k*x+c*rho(B))/2^(a+b+t) verifies all four identities (18),
including the positive endpoint exceptions. The numerator formula follows
by summing 3^(k-1-i)*2^(sum_(j<i)e_j); the last letter b never enters it.

| Family | word | k | t | C | E |
| --- | --- | ---: | ---: | ---: | ---: |
| even/odd | U | 9 | 13 | 6561 | 33983 |
| even/odd | V | 9 | 12 | 6561 | 21109 |
| even/odd | P | 8 | 11 | 2187 | 9182 |
| even/odd | Q | 10 | 14 | 19683 | 76201 |
| odd/odd | U | 7 | 8 | 729 | 1927 |
| odd/odd | V | 8 | 9 | 2187 | 2939 |
| odd/odd | P | 6 | 6 | 243 | 811/2 |
| odd/odd | Q | 9 | 11 | 6561 | 14501 |
| odd/even | U | 2 | 2 | 3 | 1 |
| odd/even | V | 3 | 2 | 9 | 7 |
| odd/even | P | 3 | 3 | 9 | 5 |
| odd/even | Q | 2 | 1 | 3 | 2 |
| even/even | U | 9 | 12 | 6561 | 19381 |
| even/even | V | 9 | 12 | 6561 | 24871 |
| even/even | P,Q | 9 | 12 | 6561 | 22126 |

## Unbounded normalized minima and the consumer guard

Each family has a complete native example with minimum above33c:

| Family | a,b | W | K,A | exact source minimum divided by c |
| --- | --- | --- | --- | --- |
| even/odd | 1,1 | 1,2 | 22,35 | 117413123441/2978678759 |
| odd/odd | 2,2 | 1 | 17,27 | 5915449/71515 |
| odd/even | 2,1 | 1^6 2^6 | 29,46 | 205086958508051/1738366812781 |
| even/even | 1,1 | 1^3 2^5 | 34,54 | 97334578838371213/1337216809815415 |

These are not merely bounded-height languages. For each fixed connector
pair take W=1^p 2^q and put

    lambda=(3/2)^p(3/4)^q,  mu=(3/4)^q,
    F_W(x)=lambda*x+c*(lambda+1-2mu).

Put alpha=log(3/2), beta=log(4/3) and theta=log(1/sqrt(uv))/beta.
The ratio alpha/beta is irrational, by unique factorization. The fractional
parts of p*alpha/beta-theta are dense. Choose p tending to infinity so
that q=ceil(p*alpha/beta-theta) has positive error tending to zero. Then
q also tends to infinity and lambda tends from below to lambda_*=1/sqrt(uv). Thus the full return slope
uv*lambda^2 tends to1 from below, while beta_W=lambda+1-2mu tends to lambda_*+1>0. Explicitly,

    X/c=(v*lambda*(u*beta_W+b)+v*beta_W+d)/(1-u*v*lambda^2),
    Y/c=u*lambda*(X/c)+u*beta_W+b.

Both X/c and Y/c therefore tend to infinity.
During a one-run values increase; during the following two-run they
decrease toward c. Every intermediate W state is at least
min(1,lambda) times its entering value. Every fixed connector prefix has
a fixed positive slope and positive offset. Consequently the entire
source minimum divided by c tends to infinity. Clearing each reduced odd
denominator gives an integer native calibration. This argument supplies
no ordinary source and no source-coverage theorem.

The rank/minimum distinction is essential. In the even/odd family with
a=b=1 and W=2^8 1^6, the native source has

    c=581794846086789331463,
    minimum=32386146223395842675705>33c.

The target minimum is36854718777604885287161, strictly larger, and its
maximum is also strictly larger. Its second rank coordinate nevertheless
falls by five. This is a counterexample to treating these new templates
as universal minimum or maximum descents. Their rank consumer remains
valid. The opposite order 1^p2^q in the preceding paragraph does not
justify changing the consumer for arbitrary W.

## Primitive-rank consumer

Suppose an ordinary nontrivial positive cycle exists and choose a primitive
source of globally least lexicographic rank R=(A-K,mu), where mu counts
letters greater than one. The exact positive source rows give
3^K<2^A<4^K: all odd states exceed 1, and 3<3+1/x_i<4. In particular
A-K is a positive integer and A<2K. This makes the rank well founded.

Each of the first three families gives an admitted target with the same
K,A and strictly smaller mu. If its displayed word is primitive, its
second rank coordinate falls. Otherwise primitive reduction by a repetition
factor d>1 gives first coordinate (A-K)/d<A-K. In the fourth family the
displayed target is a square, so the latter conclusion applies directly.
The same-count target cannot be the ordinary base in repeated form, because
that form has A=2K. Hence a least-rank source cannot belong to any of these
four languages, even when W contains letters above two.

This is a conditional source-class exclusion. No assertion says every
least ordinary source has one of these forms. A target minimum or maximum
need not decrease, as the explicit separator above demonstrates.

**Verification record.** Author-recorded proof, with no independent review
or formal verification. The construction, admission and rank consumer are
proved algebraically above. The high-minimum examples and exact finite
boundary tests are reproduced by the linked evidence; no finite census
supplies an arbitrary-source theorem.
