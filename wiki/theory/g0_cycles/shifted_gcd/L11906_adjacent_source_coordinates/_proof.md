---
name: theory/g0_cycles/shifted_gcd/L11906_adjacent_source_coordinates/_proof
title: "Proof of the adjacent-source identities"
desc: "Full-context CRT, neighboring denominators, the five-divisible source filter and the period-radius coboundary."
tags: []
sources: []
created: 2026-10-29T07:59:09Z
updated: 2026-10-29T07:59:09Z
---

# Proof of the adjacent-source identities

***

Put

\[
a=3^{266},\quad b=2^{422},\quad
\alpha=a/b,\quad\beta=3a/(2b),\quad K_0=K/5,
\]

where

```text
K = 1551848006402113504948370330097145984603738386486617026684794267558205.
```

For \(C\in\{K,K_0\}\), write
\(T_x^C(z)=3^{266+x}z/2^{422+x}+C\), with letters
\(x=0\) (A) and \(x=1\) (B). Put \(s(x)=422+x\),
\(r(x)=266+x\). For a nonempty binary word, start at
\(P=Q=1,S=0\) and append letters by

\[
P\leftarrow3^{r(x)}P,\qquad
S\leftarrow3^{r(x)}S+2^{s(x)}Q,\qquad
Q\leftarrow2^{s(x)}Q,
\]

where the right sides use the old values. Then
\(T_w^C(z)=(Pz+CS)/Q\). Put \(D=Q-P\). A positive-closing
word means \(D>0\); its unique positive rational closed phase is
\(z=CS/D\). A primitive word has no smaller cyclic period.

## Full contexts and ordinary points

A context has \(p\ge0\) past letters and \(f\ge1\) future letters,
including the input letter at the current phase. Its modulus is

\[
M(c)=2^{1+\sum_{h=0}^{f-1}s(w_h)}
     3^{266+\sum_{h=-p}^{-1}r(w_h)}.
\]

The dyadic residue is obtained from the exact valuation at the last
future input, then inverting the previous future rows. The triadic residue
starts at \(C\pmod a\) before the prescribed past, then passes those
past rows forward. The least simultaneous residue is \(\rho_C(c)\).
This defines one residue modulo the full product, not separate choices
of future and past inputs. A symmetric radius \(j\) means \(p=j,f=j+1\).

Every rational closed phase has denominator prime to six. Its numerator
has the exact dyadic valuation of its input letter: in the formula for
\(S\), its first summand has strictly smaller dyadic valuation than all
later summands. Also \(CS/D\equiv C\pmod a\), since
\(S\equiv Q\pmod a\) and \(D\equiv Q\pmod a\).
Rotation and iteration give both full-context residues at every phase.
The maps preserve the common reduced denominator, since it is prime to six.
Thus one ordinary phase forces every rotated phase to be ordinary, with
its exact prescribed valuation. This proves

\[
\text{ordinary closure at offset }C\quad\Longleftrightarrow\quad D\mid CS.
\]

Two ordinary phases with the same complete context differ by a multiple
of \(M(c)\). In a primitive closed word the phases are distinct: equal
values would have equal exact valuations and equal deterministic futures,
forcing a smaller cyclic word period. These facts also explain why local
rational compatibility alone cannot substitute for an ordinary source.

## Adjacent transition

Let c'=(w_-j+1,...,w_j,x). An edge requires that the same ordinary rho(c)
follow all j+1 old future inputs and then the appended input x. Put

    rho=rho(c), M=M(c), rho'=rho(c'), M'=M(c'),
    h'=(T_(w_0)(rho)-rho')/M'.

The full new context gives h' an integer; positivity gives h'>=0. A zero
edge has h'=0. Neither an independent lift nor the projection of a finer
zero is being substituted for this edge.

For any periodic reference V compatible with c, write its phase-zero fixed
value zeta=p/q in lowest terms, q>0. D_V is prime to six, so q is too.
The periodic value has both context residues. Hence

    q*rho-p=M*k,  k in Z.                             (A1)

Here k may be negative or larger than q for a general long reference.
The restricted bounds for a short periodic reference require its specific periodic-radius
enclosure; they are not automatic for arbitrary references.

Choose any compatible V' for c', write zeta'=p'/q', and define k' by
q'*rho'-p'=M'*k'. Then, with zeta^1=T_(w_0)(zeta),

    k'/q' + h'
      = [3^r(w_-j)/2^s(x)] k/q + (zeta^1-zeta')/M'.   (A2)

Proof: subtract the two reference values from the actual affine row and
use

    [3^r(w_0)/2^s(w_0)] M/M' = 3^r(w_-j)/2^s(x).

All appearances of K, both moduli, and the appended valuation remain.
For continuation of V with V' its rotation, the defect is zero. Otherwise
it must be kept, with no presumed real-size bound.

At the old future endpoint the reference error is

    2*a*P_past*P_future*k/q,

of dyadic valuation 1+v2(k). If V's next letter has exponent sigma,
continuing that letter is equivalent to k=0 or v2(k)>=sigma. Switching
requires v2(k)=421. A reference B then switches to A automatically; a
reference A switches to B only if the canceled sum has exact valuation
423. Cancellation above 423 leaves the slice. This is the boundary case
which an inequality v2(k)>=421 alone does not decide.

For a switch the defect in (A2) is triadically integral and has dyadic
valuation -1-x. Indeed the two references agree on the j initial future
letters at the new phase and disagree at the next one; their difference
there has valuation 422. Transporting back and dividing by M' gives
422-1-s(x)=-1-x. This valuation is not a bound on its real magnitude.

The elementary carry ranges under the actual small K are also retained:
dropped A forces h'=0 whenever the edge exists; dropped B and appended A
permit h'=0,1,2; dropped B and appended B permit h'=0,1. They follow from
T(rho)/M' < 3^r(w_-j)/2^s(x)+K/M' and the actual constants.

## Adjacent wrap divisors

The wrap reference of c is

    W=(w_0,...,w_j,w_-j,...,w_-1).

The next wrap reference is a rotation of W with the dropped letter
w_-j replaced by x. If this is a switch, their *raw* closing divisors are
coprime, including negative-closing references.

For A replaced by B the products change from (P,Q) to (3P,2Q), so

    gcd(Q-P, 2Q-3P)=gcd(Q-P,P)=1.

For B replaced by A, write P=3P0,Q=2Q0. Then

    gcd(2Q0-3P0, Q0-P0)=1.

Consequently their reduced denominators q_W,q_W' are coprime as well.
This proof is independent of reference numerator cancellations.

Now let a rational closed itinerary have common reduced denominator d,
prime to six, and phase values z,z'. Define its coordinates with these
two compatible references by

    k_W(z)=(q_W*z-p_W)/M,
    k_W'(z')=(q_W'*z'-p_W')/M'.

Because they are integral at two and three, their reduced denominators
are exactly

    d/gcd(d,q_W),  d/gcd(d,q_W'),

respectively. Their least common multiple is d. Thus

    both adjacent coordinates are integers  <=>  d=1.       (A3)

The forward map preserves d, so this argument uses adjacent values of one
sequence. It does not compare independently chosen rational points.

The case d=1 is retained. Coprimality proves an exact integer condition,
not its impossibility; both coordinates of an ordinary source are integral.

## The five-divisible subset of the same source

Let rho(c) be the actual-K zero source of a fixed radius-j context and let
eta(c) be its K0 zero source. Their moduli M are identical, and gcd(M,5)=1.
Multiplying an orbit for K0 by five gives the same exact valuations and the
actual-K orbit; both past and future residues therefore scale by five.
Consequently

    5*eta = rho + mu*M,  mu=floor(5*eta/M) in {0,1,2,3,4},
    5 divides rho  <=>  mu=0  <=>  eta<M/5.             (A4)

In the qualified case rho=5*eta, so this uses one source, not two lifts.
At any source with mu!=0, the two actual-K inputs rho and 5*eta share the
old context but their values after the j+1 prescribed future inputs differ by

    2*a*P_past*P_future*mu.

That difference has valuation 1+v2(mu)<=3. They cannot both follow an
additional input with valuation 422 or 423. Thus scaling a nonqualified
least source and silently discarding its old carry would lose the actual
future obligation; (A4) is the required correction.

For a qualified source, if the next prescribed input exists, the reduced
source eta has next carry zero. Indeed its next normalized value is below

    (3a/b)/5 + K0/M' < 1,

using eta/M<1/5, the largest possible modulus ratio gamma=3a/b<3,
and the actual small constant. Write the next reduced zero source eta'.
The actual-K next carry is then

    h_actual=floor(5*eta'/M') in {0,1,2}.

The actual edge remains a zero-to-zero edge in the qualified subset exactly
when eta'<M'/5, equivalently when its actual destination rho' is divisible
by five. The complete future was checked before using this assertion.
No implication from a fine zero to a coarse zero is used.


## The period-radius wrap coordinate

This is an exact identity, including the closing q=1 case. It is useful
both for preserving the integer obligation and for avoiding a false rank.

At phase i write w=(x,U) for one full rotated period. Its full products
are P,Q, its multiplier is R=P/Q, and lambda=3^r(x)/2^s(x).
At radius m-1 the wrap reference and context modulus are

    W=wU,  P_W=P^2/3^r(x), Q_W=Q^2/2^s(x),
    M_i=2*P*Q/3^x.

Use the signed raw divisor D_W=Q_W-P_W, rather than prematurely reducing
its numerator and denominator. For the actual rational closed phase Z_i,

    kappa_i=(D_W*Z_i-K*S_W)/M_i
           =(Z_(i+1)-Z_i)/(2*a).                       (A5)

Proof: if T_w(z)=R*z+F, then F=(1-R)*Z_i. The map T_U has slope
R/lambda and intercept F-(R/lambda)*K. Evaluating T_W=T_U o T_w
at its fixed point zeta_W gives

    Z_i-zeta_W=R*(Z_(i+1)-Z_i)/(lambda-R^2).

Also D_W=(Q^2/3^r(x))*(lambda-R^2). Multiplication and division by
M_i proves (A5). None of these identities assumes D_W>0. Its
nonvanishing follows from multiplicative independence of two and three.

For an ordinary cycle put g_i=gcd(|D_W|,K*S_W). Since D_W is a unit
modulo M_i, (A5) gives

    g_i=gcd(|D_W|,|kappa_i|),
    k_i=sign(D_W)*kappa_i/g_i,                         (A6)

where k_i is the reduced, positive-denominator reference coordinate of
the adjacent-transition section. In particular the raw coordinates telescope:

    sum_i kappa_i=0.

They are negative at an A phase and positive at a B phase in the high
ordinary domain. A sum of these signed coordinates therefore supplies
no strictly positive payment by itself. A nonlinear rank would have to
prove its extra inequality; the coordinate change does not supply it.

There is a sharp integer distinction even in this simple form. Let d be
the common reduced denominator of Y_i=Z_i/5, and set

    c_A=b-a, c_B=3a-2b,  gcd(c_A,c_B)=1.

The reduced denominator of kappa_i/5 is exactly

    d/gcd(d,c_(w_i)).                                 (A7)

Indeed DeltaY_i=(lambda_i-1)*Y_i+K0 has that denominator away from two
and three. Dividing by 2a introduces none: the complete closed word
already gives DeltaY_i in 2a times the local integers at two and three.
As d is a unit at both primes, this accounts for the whole denominator.
The gcd assertion is gcd(b-a,3a-2b)=gcd(b-a,a)=1.

At an A/B turn the two adjacent scaled raw coordinates are therefore
both integers if and only if d=1. Their denominator lcm is d. This
uses consecutive values of the same closed word and the actual K/5,
not independent references or rational context consistency alone.
It retains the ordinary alternative d=1. It does not exclude that alternative.


## Controls and verification scope

The exact checks retain the 844-bit lift from A to AAA and changed-offset
next carries 0, 1 and 2. The lift has positive old carry, so a fine zero
has not been projected to a coarse zero. The source filter is checked on
all 170 contexts of radii zero through three; 25 are qualified. The wrap
identities are checked on 1209 rational phases of positive mixed words of
lengths two through seven. These are finite checks of the formulas.

A changed-offset cycle with toy slopes 3/4 and 9/8 and offset 25 is
\(Z=(340,280)=5(68,56)\). Its period-radius moduli are \((1728,576)\);
both sources lie in the lowest fifth after scaling and every carry is zero.
Thus the one-fifth enclosure alone is no exclusion theorem.

The generic identity \(\kappa=\Delta Z/(2p)\) also holds in the native
controls: the 3x−1 cycle \((14,20)\) gives \((1,-1)\), and the 5x+1
cycles \((66,166,416)\), \((86,216,136)\) give \((10,25,-35)\),
\((13,-8,-5)\). Their zero sums are respected. The positive-three
constants enter the actual carry bounds and the five-divisible source
condition; the algebraic identities alone distinguish no cycle class.

**Verification record.** Author-recorded proof and exact finite replay,
tier 0. No independent or kernel verification is claimed. In particular,
no arbitrary-switch exclusion follows from the identities.
