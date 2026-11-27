---
name: theory/models_computation/L11239_finite_block_source_price/_proof
title: "Finite blocks with fully paid useful source forms"
desc: "Capped adjacent contacts and common indicator denominators give two finite-block source bounds while retaining the native occurrence gap."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Finite blocks with fully paid useful source forms

Author-derived, not independently reviewed. Put p=243, q=128, R=115,
u=q/p, alpha=log2(p/q). The same ordinary original x=36t0-5 supplies
all endpoints, b_j=230t_j-17, q b_(j+1)=p b_j-R eta_j, eta_j in {-1,1}.

## A. The adjacent-convergent theorem needs a finite block only

Suppose the actual word is known through X mu^i(Y), where m=|X|,
K=2^i and T=|Y|. Choose any nonrational sign extension y of Y. This is
an auxiliary formal series; it is not asserted to be the native tail.
Use
[[theory/models_computation/L11238_adjacent_convergent_tower_price/_proof|L11238's primitive reversed convergents]] (a_k,b_k), degrees d_k,
contacts N_k=d_k+d_(k+1)-1, height B(d)=(d+1)d^(d/2), and physical
forms Phi_k. All real-root and adjacent-determinant conclusions concern
these actual polynomials and remain valid for this auxiliary extension.

Only the conductor changes. Its guaranteed contact is

    ell_k=min(N_k,T), L_k=m+K ell_k,
    v2(Phi_k(x))>=1+7L_k.                         (A1)

To prove this, truncate the auxiliary identity at the actual supplied
length m+KT. The native identity retains its integer endpoint there.
The formal residual starts at m+KN_k; every difference between the
auxiliary word and the supplied native word starts at m+KT. Both are
therefore divisible by q^(m+K min(N_k,T)), after the entire odd
denominator is cleared. No continuation or endpoint after that length
is used. The original-chart factor2 and full affine gcd are as in L11238.

Define a=m/K,

    V(d)=(7/alpha)d+1-a
         +(log2 B(d)-log2(7/6))/(alpha K),
    psi(d)=1-alpha m+(7-alpha)Kd-log2(8235 B(d)),
    U=max(D+1,V(D)).

If D>=1 is an integer, psi is nondecreasing on [D,U], and

    T>=2U,                                        (A2)

then log2(|x|+1)>=psi(D).

Indeed, take the first degree d_k>=D+1 and its predecessor d'<=D.
If Phi_(k-1)(x) is useful, both N_(k-1)>=d'+D and T>=2D imply
ell_(k-1)>=d'+D. Its full magnitude and contact give at least psi(D).
If it vanishes, the purely real zero bound gives d_k<=V(d')<=V(D).
The adjacent determinant makes Phi_k useful. Both N_k>=2d_k and
T>=2U imply ell_k>=2d_k, so its gain is at least psi(d_k)>=psi(D).
This proves the selection statement with no full-tail assumption.
It also gives a finite implementation: degrees at most U and all
required contact tests need only the supplied initial 2U coefficients.
In the useful-predecessor case only its capped contact is needed; a
later huge jump is never acquired without paying it.

In particular, K>=64, m/K<=2^(111K/10),

    D=ceil(2m/K+2), T>=30D

give the same bound as L11238:

    log2(|x|+1)>=(K/16-5/2)D+37K/40-13.             (A3)

Its proof already shows V(D)<15D and monotonicity through15D.
The condition is on a finite actual block of length KT. One may take
T=30D, whose whole acquired prefix length is at most61m+90K.
Thus cofinal such finite blocks, with the stated paid delays, are
impossible at one fixed ordinary original. The original bound tending
to infinity is the contradiction; finite changing lifts are not.

More generally for every gamma<2(7-alpha), choose kappa as in L11238
and a constant C_(gamma,kappa) with U<=C_(gamma,kappa)D for all
sufficiently large K. Finite blocks with
T>=2C_(gamma,kappa)D and m/K<=2^(gamma K) suffice. All thresholds
are effective from the displayed functions. No native acquisition of
these finite blocks has been proved.

## B. Replace one substituted pattern by a bounded block dictionary

Let K be any positive integer. Suppose an actual finite prefix is X
followed by T consecutive blocks of length K. Each block is one of r
specified sign patterns P_1,...,P_r, of degree at most K-1. The full
patterns, including every coefficient, are part of the input. The type
sequence sigma_0,...,sigma_(T-1) belongs to {1,...,r}.

Extend the type sequence arbitrarily using the same dictionary, and put
f_j(z)=sum_n 1_(sigma_n=j) z^n. Then

    sum_j f_j(z)=1/(1-z),
    f_eta(z)=Q_X(z)+z^m sum_j P_j(z) f_j(z^K).      (B1)

The extension is used only for real estimates. All transported contact
and all integer endpoints remain inside the actual finite prefix.

### B1. An integer common denominator with the dimension cost paid

Choose integers d0,c>=1 with T>=d0+c and

    nu=d0+1, s=(r-1)c+1<nu.

Impose b(1)=0 and the c coefficient equations in powers d0 through
d0+c-1 of b f_j, for j<r, on the nu integer coefficients of b.
Every matrix entry is0 or1. Choose an integer A>=1 with

    A^(nu-s)>=(3nu)^s, H=nu A.                    (B2)

The box {0,...,A}^nu has (A+1)^nu points; its image has at most
(nu A+1)^s points. The first is strictly larger, by (B2). Subtract
two colliding points. This yields a nonzero b with coefficient
absolute values at most A and norm1 at most H. For each j cancel
the first d0 coefficients of b f_j with a polynomial a_j of degree
at most d0-1.

The omitted rth stream also has contact at least d0+c: the sum of
all b f_j equals b/(1-z), a polynomial of degree at most d0-1.
Thus one constraint pays the entire rational dependency between the
indicator streams. Treating r streams as free independent inputs
would discard that useful dependency; treating all of them as one
would be an unpaid compression.

Let v be the order of b at zero. Every a_j is divisible by z^v.
Divide all of them by that monomial, and, optionally, their full
integer content. With d=d0-v and N=d+c, one has

    b(0)!=0, b(1)=0, d>=1,
    deg b<=d, deg a_j<=d-1, norm1(b)<=H,
    a_j+b f_j=O(z^N) for every j.                  (B3)

The equality d>=1 follows because a nonzero constant cannot vanish
at1. The entire d0+c-letter source prefix was available to construct
the rows. Its initial N<=d0+c letters suffice for transport.

### B2. A common real guard without an extra dictionary multiplier

Put zeta=u^K. Assume

    (4H+1)q^K<=p^K.                               (B4)

Then H zeta/(1-zeta)<=1/4, hence |b(zeta)|>=3/4.
Let E_j=a_j+b f_j. Since the streams are one-hot, for every l>=N

    |sum_j P_j(u) [z^l] E_j(z)|
      =|sum_(k=0)^d b_k P_(sigma_(l-k))(u)|
      <=(p/R) norm1(b) <=(p/R)H.

Thus

    |sum_j P_j(u) E_j(zeta)|
       <=(p/R)H zeta^N/(1-zeta).                  (B5)

This is where the joint binary compatibility is used. Multiplying
the estimate by r would be an avoidable additional price. A real
binary shadow has centered seed (R/p)f_eta(u) in [-1,1]. The real
centered root of the constructed form differs from it by at most
(4/3)u^m H zeta^N/(1-zeta)<=1/3. Therefore the root lies in
[-4/3,4/3]. Under the original chart b=(115x+269)/18 the physical
root lies in [-293/115,-245/115], entirely between -3 and -2. The
form is nonzero at every ordinary integer x, in particular the
unchanged positive native original.

### B3. Full finite source, denominator, coefficient and content price

Define integer polynomials

    A(z)=3105 b(z^K),
    C(z)=(7263-230Q_X(z))b(z^K)
                       +230z^m sum_j P_j(z)a_j(z^K).

Put M=m+Kd and Phi(t)=p^M[A(u)t+C(u)]. This is an integral affine
form. The safe degree M also handles the empty prefix; actual degree
cancellation is not silently assumed. For L=m+KN the actual finite
identity, with its nonunit endpoint b_L, is

    2p b0=2p u^L b_L+230 sum_(l<L) eta_l u^l.

Substitution and (B3) give

    v2(Phi(x))>=1+7L.                              (B6)

No endpoint or correction coefficient is replaced by a unit. At
l<d the numerator coefficients are initial convolution sums. Using
the one-hot property again gives

    |sum_j P_j(u)a_j(zeta)| <= (p/R)H/(1-zeta).

Since |Q_X(u)|<=p/R and 1/(1-zeta)<=p/R, the raw magnitude is

    |Phi(t)| <=9000 H(|t|+1)p^M.                   (B7)

Indeed the constant term in brackets is bounded by
7263+230p/R+230(p/R)^2<9000, and the slope coefficient is3105.
If g is the complete gcd of the two integer coefficients of Phi,
the primitive pair has precision1+7L-v2(g) and magnitude bound
(9000H/g)(|x|+1)p^M. This charges the same full g on both sides.
The original affine chart is already built into A,C, so no unpaid
inverse lift is involved.

Nonvanishing and (B6)--(B7) give the explicit finite-source bound

    log2(|x|+1) >= 1-alpha m+K(7c-alpha d)-log2(9000H)
                 >= 1-alpha m+K(7c-alpha d0)-log2(9000H).  (B8)

All inequalities hold also with actual norm1(b) in place of H if
the guard is checked at that smaller norm. The box bound supplies
existence; a lattice algorithm finding a cheaper row is not assumed
to achieve an optimum.

### B4. The paid rank threshold and a cofinal finite-block consequence

Write t=r-1. For r between2 and8, t alpha<7. Given

    0<=gamma<alpha(1-t alpha/7),                    (B9)

choose a fixed theta with alpha/7<theta<1/t and
gamma/(1-t theta)<alpha. Take a=m/K,

    d0=ceil((alpha a+8)/(7theta-alpha)), c=floor(theta d0).

If a<=2^(gamma K), then d0=O_(theta)(a+1), and s<nu for
s=t c+1. The exact choice of A in (B2) yields

    log2 H <= [1/(1-t theta)+o(1)]log2(d0+1)+O_theta(1)
             <= [gamma/(1-t theta)+o(1)]K+O_theta(1).

Here the asymptotic is valid uniformly in a: split d0 below a fixed
cutoff (where H is bounded) from d0 above it (where the displayed
coefficient is uniformly close to its limit). This matters when a
stays bounded rather than tending to infinity. The strict margin in
(B9) makes (B4) hold for all sufficiently large K; all thresholds
are effective from the finite integer inequality (B2).

Also 7c-alpha d0>=alpha a+1. Hence (B8) is at least
1+K-log2(9000H), tending to infinity because the upper coefficient
for log2 H is strictly below alpha<1. Consequently one fixed
ordinary original cannot supply these finite dictionary blocks at
unbounded K, with T>=d0+c and the displayed delay. A dictionary,
its patterns and its type sequence may vary at every K; every
coefficient and source price above remains uniform in them.

For r=8 the sufficient delay range is gamma<alpha(1-alpha), about
0.0695. This is much smaller than L11238's rank-one substituted-tail
range, but it covers dictionaries not of that special substitution
form and requires only finite blocks. It is not an optimality claim.

### B5. What fails in the attempt to cover arbitrary binary words

Split an arbitrary binary word into K-letter blocks. There may be
2^K different patterns, or affine rank K. Removing the one rational
indicator relation still leaves t=r-1 independent streams in the
generic common-denominator construction. Its free-variable budget
requires t c<d0. Even before coefficient height, source delay or
nonvanishing is paid, the contact gain is at most

    K(7/t-alpha)d0.

For t>=8 this upper budget has nonpositive leading coefficient:
8alpha>7, certified exactly by p^8>q^9. This is a limitation of the
generic common-denominator dimension count, not an impossibility
theorem for every source form or a lower bound on actual height.
Special extra relations can give more contact and lie outside this
count; acquiring and pricing them is a remaining input.

An exact finite counterexample to free rank-seven compression takes
K=8 and the nine patterns consisting of all minus signs and its
eight single-coordinate sign flips. Their augmented affine rank is9.
Put these patterns in the order0,...,8. For d0=8,c=1 the eight
indicator equations plus b(1)=0 form a9 by9 matrix of determinant1.
There is no nonzero common denominator at those parameters. The
entire72-letter word has a positive ordinary native CRT source,
whose full endpoints are checked by the evidence. This refutes a word-uniform
finite compression assertion. It does NOT refute a cofinal
source-conditioned bounded-rank supplier on a hypothetical infinite
ordinary native path.

## Scope, first tests and next input

The [evidence entry point](evidence/main.py) checks (A1) on an actual 60-letter
desubstituted block whose auxiliary convergent has contact80. Both
positive source lifts satisfy the capped conductor, and both fail
the unacquired contact80 conductor. It checks all ordinary endpoints,
full affine content, guards and magnitudes for six source forms on
dictionaries of sizes2,4,8, and the exact nine-pattern rank witness.
The common rows have actual norm1 equal to6,10,12 in these fixtures.
Their originals change; these computations supply no infinite path.
The retained positive ordinary zero is also a common indicator
approximant, but fails the real guard; it does not refute the guarded
construction. Its complete denominator and original source are checked.

The 3x-1 cycles through 5 and 17 have respective multipliers 9/8
and 2187/2048 and zero homogeneous expanding coordinate, so fail
the positive p=243,q=128 native chart. The 5x+1 cycles through 13
and 17 have total multiplier125/128<1 and
fail the same expanding chart and price. The floor243/128 control
has more than the two signs: the real shadow and one-hot sign-pattern
bounds do not apply. The ceiling3/2 control has q=2, changing the
coefficient7 in the rank budget to1. None is excluded by a formal
finite-rank statement alone. Integrality enters (A1), (B6), the full
primitive pair and the nonzero integer lower bound at one ordinary
source; formal 2-adic sources or changing finite lifts cannot replace it.

The native finite-block acquisition, or a separate useful-height
estimate outside these classes, remains OPEN. So do the complete
selected ordinary/complementary tuple estimate and the other source
interfaces. No unrestricted native termination or Collatz conclusion
is claimed. The restricted finite-block theorems have complete author proofs.
Their unrestricted application still needs a native occurrence or
rank estimate, with the whole original price retained.
