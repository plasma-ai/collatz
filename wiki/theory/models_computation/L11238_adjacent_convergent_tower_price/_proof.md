---
name: theory/models_computation/L11238_adjacent_convergent_tower_price/_proof
title: "Adjacent convergents with the complete source price"
desc: "Exact contact and determinant normalization, a paid degree-jump alternative, and an effective restricted tower-delay bound."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T13:59:14Z
---

# Adjacent convergents with the complete source price

Standing: author-derived proof with exact author tests. This is a restricted
tower-delay theorem, not tower acquisition or arbitrary GE termination. The
formal continued-fraction inputs are rederived below.

Put p=243, q=128, R=115, u=q/p, alpha=log2(p/q), c=7-alpha.
The ordinary original is x=36t_0-5. Its native path obeys
q t_(j+1)=p t_j-(17+eta_j)/2, eta_j in {-1,1}, or equivalently
q b_(j+1)=p b_j-R eta_j, b_j=230t_j-17.

## 1. A single normalization and its coefficient price

For a nonrational sign series f(z)=sum eta_j z^j, apply polynomial-part
Euclidean continued fractions to F(X)=X^(-1)f(X^(-1)). Write A_k/B_k for
the convergents, with A_0=0, B_0=1 and d_k=deg B_k. Then d_0=0, d_1=1,
and the degrees strictly increase without bound. The recursion gives

    A_(k+1)B_k-A_k B_(k+1)=(-1)^k,
    deg A_k<=d_k-1,
    ord_(X^-1)(F-A_k/B_k)=d_k+d_(k+1).

Indeed, with xi the next complete quotient,
F=(A_k xi+A_(k-1))/(B_k xi+B_(k-1)) and deg xi=d_(k+1)-d_k.
The difference numerator is the nonzero constant determinant, while its
denominator has degree d_k+d_(k+1). This proves exact contact at jumps.

Reverse using precisely these degrees:
a_k(z)=-z^(d_k-1)A_k(1/z), b_k(z)=z^d_k B_k(1/z). Clear their common
rational denominator and divide their full integer coefficient content,
choosing b_k(0)>0. Then

    deg a_k<=d_k-1, deg b_k<=d_k, b_k(0)!=0,
    max(deg a_k+1,deg b_k)=d_k, gcd_Q[z](a_k,b_k)=1,
    ord(a_k+b_k f)=N_k=d_k+d_(k+1)-1,
    a_(k+1)b_k-a_k b_(k+1)=C_k z^N_k, C_k in Z\{0}.       (CF)

The exact type follows since A_k,B_k cannot both vanish at zero.
For B(d)=(d+1)d^(d/2), the primitive coefficients satisfy

    ||b_k||_1<=B(d_k), ||a_k||_1<=d_k||b_k||_1.            (H)

To prove this, impose the d equations in degrees d,...,2d-1 of
a+b f=0 on the d+1 coefficients of b. Every entry is a sign. The
kernel is one dimensional: another pair of the same type has
ord(ab'-a'b)>=2d, but degree at most 2d-1, hence is a polynomial
multiple of the coprime (a,b); its exact type permits only a constant
multiple. Cofactors of this rank-d matrix bound each primitive b
coefficient by d^(d/2). Each of the first d convolution coefficients
defining a has size at most ||b||_1. This proves (H).

## 2. Actual-source transport, full endpoint and full affine content

Suppose the actual infinite word decomposes as eta=X mu^i(y), where
mu(a)=(a,-a), m=length(X), K=2^i. Set
Q_X(z)=sum_(j<m)X_j z^j and B_i(z)=product_(j<i)(1-z^(2^j)).
Then f_eta=Q_X+z^m B_i f_y(z^K). For a convergent of f_y, define

    A(z)=3105 b_k(z^K),
    C(z)=(7263-230Q_X(z))b_k(z^K)+230z^m B_i(z)a_k(z^K),
    M=max(deg A,deg C), Phi_k(T)=p^M[A(u)T+C(u)].          (P)

Its two coefficients are integers. The complete degree bound is
M<=m+Kd_k; for m>=1 it improves to m+Kd_k-1. The improvement must
NOT be used for an empty prefix. Actual polynomial cancellation can
reduce M only after being checked.

At the unchanged original x,

    v2(Phi_k(x))>=1+7L, L=m+KN_k.                         (V2)

All endpoint terms are retained: the actual L-step identity is
b_0=u^L b_L+(R/p)sum_(j<L)eta_j u^j, and
3105x+7263=2p b_0. The difference between the source expression and
the finite sign prefix is exactly 2p u^L b_L. The remaining contact
terms start at N_k. Clearing the odd p denominator preserves the
factor 2q^L. This proves (V2) without requiring b_L to be a unit.

If (A_0,C_0) are the integral coefficients in (P), set
g=gcd(A_0,C_0)>0. The primitive pair is (A_0/g,C_0/g); its precision
is 1+7L-v2(g), and its magnitude bound is the raw bound divided by g.
Thus the full original chart, denominator, coefficient cost and content
are paid. For a nonzero value, the raw floor 2q^L is valid. Ignoring
the possible odd-content improvement only weakens the following bound.

For every real T,

    |Phi_k(T)|<=p^M 8235 B(d_k)(|T|+1).                   (SIZE)

In fact one may use actual ||b_k||_1. We have |Q_X(u)|<=p/R,
0<B_i(u)<=1, |b_k(u^K)|<=||b_k||_1 and
|a_k(u^K)|<=||b_k||_1/(1-u^K)<=||b_k||_1 p/R, by the initial
convolution formula for a. The bracket is at most
(3105|T|+7263+486+486)||b_k||_1. This proves the constant 8235.

Write h(d)=log2(8235 B(d)). A useful form therefore gives

    log2(|x|+1)>=1-alpha m
      +K[7(d_k+d_(k+1)-1)-(7+alpha)d_k]-h(d_k).          (GAIN)

The safe degree m+Kd was used, so this also covers m=0.

## 3. Adjacent nonvanishing and the actual degree-jump price

The real sign-series seed is x_R=-269/115+(2/27)f_eta(u), hence
-287/115<=x_R<=-251/115. Its distance from every integer is at least
21/115. This does not identify the ordinary source with the real seed.

By (CF), adjacent Phi have a nonzero affine cross determinant, a
nonzero multiple of u^(m+KN_k)B_i(u), so have no common rational root.
If Phi_k(x)=0, then b_k(u^K)!=0 by coprimality, and integrality gives
|b_k(u^K)|>=p^(-Kd_k). With E=a_k+b_k f_y, exact contact gives
|E(u^K)|<=B(d_k)u^(KN_k)/(1-u^K). The exact root difference is
x-x_R=-(2/27)u^m B_i(u)E(u^K)/b_k(u^K). Thus

    21/115<=|x-x_R|<=(18/115)B(d_k)p^(Kd_k)u^(m+KN_k).

With a=m/K, a zero at an integer consequently forces

    d_(k+1)<=V(d_k),
    V(d)=(7/alpha)d+1-a
                 +(log2 B(d)-log2(7/6))/(alpha K).        (JUMP)

For a positive native source, replace 7/6 by b_0-1: the sharper gap
is |x-x_R|>=18(b_0-1)/115. The weaker universal integer gap suffices
below. The next convergent is not acquired without its degree price.

## 4. A useful-pair selection lemma

For real d>=1 put psi(d)=1-alpha m+(7-alpha)Kd-h(d).
If an integer D>=1 satisfies that psi is nondecreasing on
[D,max(D+1,V(D))], then

    log2(|x|+1)>=psi(D).                                 (SELECT)

Choose the first convergent degree d_k>=D+1. Its predecessor d'
lies in [1,D]. If the preceding form is useful, (GAIN) and the
monotonicity of h give directly
1-alpha m+7K(d_k-1)-alpha Kd'-h(d')>=psi(D).
No upper bound on d_k is needed in this case. If the preceding form
vanishes, (JUMP) gives d_k<=V(d')<=V(D), since V is increasing.
The cross determinant makes Phi_k useful. Its next degree is at least
d_k+1, so its gain is at least psi(d_k)>=psi(D). If V(D)<D+1, this
second case is impossible. This proves (SELECT); the proposed
twofold V(V(D)) bound and its numerical shortcut are unnecessary.

## 5. The uniform restricted tower-delay theorem

For every 0<=gamma<2(7-alpha), a positive infinite native path cannot
have the decompositions in section 2 at unbounded K=2^i satisfying

    m/K<=2^(gamma K).                                    (DELAY)

Choose kappa>alpha/(7-alpha-gamma/2) and
D=max(1,ceil(kappa(a+1))). Then log2 D<=gamma K+O_kappa(1), and

    psi(D)>=[7-alpha-gamma/2-alpha/kappa]KD-O_kappa(D+log(D+1)).

The leading bracket is positive. Also V(D)<=C_(gamma,kappa)D for
large K. Since
psi'(d)=(7-alpha)K-[log2(d)/2+(1/2+1/(d+1))/ln2], it is positive
through max(D+1,V(D)) for sufficiently large K. These explicit bounds
give an effective threshold. Now psi(D) tends to infinity, contradicting
the fixed finite log2(|x|+1) via (SELECT).

Each y is nonrational under the hypothetical native infinite path.
A rational bounded sign series satisfies an eventual rational
recurrence; finitely many possible consecutive sign states force an
eventually periodic tail. Applying mu^i and adding a finite prefix
preserves eventual periodicity. That is impossible natively: a repeated
block of length r makes the same positive integer
(p^r-q^r)b_j-R sum_(s<r)p^(r-1-s)q^s eta_(j+s) divisible by q^(rk)
for all k. Positivity follows from b_j>1 and the geometric bound on
the sign sum. Thus no periodic-tail exception was omitted.

### Explicit version with gamma=111/10

For K>=64 and 0<=a=m/K<=2^(111K/10), set D=ceil(2a+2). Then

    log2(|x|+1)>=(K/16-5/2)D+37K/40-13.                  (EXPLICIT)

Use .924<alpha<.925, log2 8235<14, log2 D<=111K/10+3 and
log2(D+1)<=D. They give
log2 B(D)<=(111K/20+5/2)D and the displayed lower bound on psi(D).
They also imply V(D)<15D. For d<=15D, log2 d<=111K/10+7 and
(1/2+1/(d+1))/ln2<3/2, so psi'(d)>=(21/40)K-5>0.
Apply (SELECT). The alpha bounds have exact integer certificates:
p^250>2^231 q^250 and p^40<2^37 q^40.

The strict asymptotic threshold is 2(7-alpha)=28-10log2(3), about
12.150375. It is a sufficient range of this proof, not a necessary
thickness, an obstruction to stronger methods, or a ceiling on actual
convergent gains.

## 6. First tests, controls and the unresolved consumer

The exact probe checks 241 convergent contacts and primitive cofactor
bounds on four tails, with adjacent cross determinants wherever both
convergents are retained. Jumps include 1 to 80 and 89 to 143. It
checks 42 transported forms on seven word horizons and three source lifts:
both signs,
three lifts, nonempty and empty prefixes, every endpoint, full gcd and
magnitude. All tested forms are useful; (JUMP)'s zero case is established
by its proof, not by a populated numerical zero-convergent sample.

The 3x-1 cycles through 5 and 17 fail this native physical chart and
positive expanding coordinate. The 5x+1 cycles through 13 and 17 have
ratio 125/128<1 and fail both this multiplier and real integer-gap
chart. Their periodic sources are not subjected to a nonperiodic-tail
conclusion. The larger-alphabet floor control fails the bounded sign
estimates. A ceiling-3/2 control has a different q and fails the stated
128-adic height margin. All four complete cycles are replayed by the
retained fixture checker.

Arbitrary GE still needs acquisition of these actual decompositions
with a paid delay, or another cofinal affordable useful form. A finite
mu-block is insufficient unless it reaches every contact used. Neither
an almost-sure construction nor changing finite CRT sources supplies
the infinite native word. The full ordinary/complementary tuple bound,
other source-index rows, and other L528 languages remain open.
