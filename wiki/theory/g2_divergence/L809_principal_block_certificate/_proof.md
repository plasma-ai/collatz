---
name: theory/g2_divergence/L809_principal_block_certificate/_proof
title: Proof of the qualified pulse-window certificate
desc: |
  Disjoint periodic pulses give a genuine sign prefix and an actual full principal space.
  The first discrepancy fails the one-term guard, while two terms certify noncancellation.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T00:00:00Z
---

# Proof of the qualified pulse-window certificate

***

This is the author proof by Plasma AI of the [qualified pulse-window
claim](_index.md). Its finite-block argument uses
[[theory/g2_divergence/L806_primitive_factor_first_failure/_index|L806 for primitive-factor height and the integer rational peel]].
The recurrence ranks, whole-space qualification, signed score and
bounded-score continuation are supplied explicitly below.

## The exact supplied object

Write beta=log_2(243/128), alpha=128/243, F(X)=sum a_j X^j, with
a_j in {-1,1}, and F_2=sum a_j alpha^j in Z_2. No real and
2-adic sums are identified. Use

    M_r[i,k]=a_(2r+1+i-k), 0<=i<r, 0<=k<=2r,
    S0={q in Q[X]: deg q<=2r, M_r q=0, q(1)=0}.

A qualifying level here requires an actual difference-complexity jump
over ONE p in {5,23}, with g_j=a_j-a_(j-1), j>=2, and
r=ceil((N1+1)/2); ranks r and r+1 for M_r and its appended ones row;
and E_r<r/10 over the complete comparison domain

    E_r=max{7R-beta(i+k): i,k,R>=1, sigma in {-1,1},
            i+k+R-1<=3r,
            a_(i+t)=sigma a_(i+k+t) for 0<=t<R}.

The supplied r independent integer vectors must span the entire S0 and
each have height H<=2^r. The principal representation is

    S0=G Q[X]_(<=r-1), G primitive integral,
    1<=deg G<=r+1, G(1)=0, p does not divide G(0),
    [GF]_j=0 on r+2<=j<=3r.

The example below checks all of this on the same source. It does not
replace a complete short family by a height product, a dimension count
alone, a saturated lattice, or a proper short subspace.

## One explicit qualifying window

Let l_1,...,l_128 be the 128 primes from 1009 through 1949, listed
literally in `evidence/assets/pulse_window.json`. Set

    r=sum_i(l_i-1)=186916, N=3r+1=560749, p=23,
    b_n=1-2 sum_i 1_(n=N mod l_i), n>=0.

The least pair product is 1009*1013=1022117>N. If two pulses
coincided at n<N, their pair product would divide 0<N-n<=N, a
contradiction. Thus every b_n for 0<=n<N is a sign. Define

    a_n=b_n for 0<=n<N, a_N=a_(N+1)=1.

The remaining signs may be supplied by the explicit construction in
[the bounded-score extension](bounded_score_extension.md). That produces one fixed computable source
that is not eventually periodic and has bounded signed scores. Every
finite check below uses the displayed prefix, independently of which
allowed continuation is chosen.

Put Q_l(X)=1+X+...+X^(l-1), and

    C(X)=product_i Q_(l_i)(X), G(X)=(1-X)C(X).

These are the actual polynomials, not auxiliary relations chosen from a
proper subspace. They have deg C=r, deg G=r+1, G(0)=1 and G(1)=0.
In particular G is primitive and its constant is a unit at the same
prime 23. The explicit supplied vectors are

    q_s=X^s G, 0<=s<r.

They have allowed degrees through 2r and are independent, since their
least nonzero coefficient indices are distinct and G(0)=1. All
coefficients of C are nonnegative and sum to product_i l_i. Therefore

    H=||G||_infinity <= product_i l_i <= 2^(sum_i(l_i-1))=2^r.

The last inequality uses l<=2^(l-1) for integers l>=2. The exact
computed height has 1316 binary digits; W=||G||_1 has 1330. No
optimal-height claim is needed or made.

For t_i=N mod l_i, the ordinary formal generating series of b is

    B(X)=1/(1-X)-2 sum_i X^(t_i)/(1-X^(l_i)),
    G B=P=C-2 sum_i X^(t_i) product_(h!=i) Q_(l_h).

Every term of P has degree at most r. Since a=b before N, this gives
[GF]_j=0 for r+1<=j<N, which includes the full required interval
r+2..3r. The checker constructs G and P by exact sliding sums
and certifies every coefficient of GF through N+1 by bounded CRT
convolution. The product of the verified primes exceeds twice the
entire coefficient-error bound; this is exact integer equality.

At N the integer continuation predicts b_N=1-256=-255, while the
actual sign is +1. At N+1 the integer continuation is again +1.
Since [X]G=127,

    delta=[GF]_N=256,
    [GF]_(N+1)=256*127=32512.                         (1)

N is the FIRST later nonzero discrepancy, not a chosen later multiple
of 256. This proves failure of the guard once qualification is established.

## Actual jump, ranks and the whole principal space

The exact derivation in [the moment certificate](moment_certificate.md) uses the same phase N,
periods and prime 23. Let h_j=b_(j+2)-b_(j+1) and
H_s=(h_(i+j))_(0<=i,j<s). The r distinct nontrivial l_i-th roots
have nonzero weights in h, so H_r is nonsingular over F_23. The
verified polynomial inverse certificate gives

    (H_r^(-1))[r-1,r-1]=det(H_(r-1))/det(H_r)=5 mod23.

Consequently both H_(r-1) and H_r are nonsingular. The first
2r-2 differences have exact complexity r-1, and the first 2r-1
have exact complexity r. This is the ACTUAL jump

    N1=373830, L_g(N1)=186915, L_g(N1+1)=186916,
    ceil((N1+1)/2)=186916=r.

Column reversal turns M_r into the matrix a_(1+i+j). Its first r
consecutive column differences form H_r. Hence M_r has rank r.
For the appended ones row those differences have last coordinate zero;
one original column has last coordinate one. The augmented rank is
therefore r+1, at the same prime. These are full and untrapped ranks,
not ranks at an unrelated chart or a different level.

They imply the same rational ranks, so dim_Q S0=r. Each displayed
q_s belongs to S0 because its order equations are precisely the
already checked coefficients of GF between r+2 and 3r. The r
independent short integer q_s therefore span the ENTIRE S0. This
dimension argument uses an actual supplied bounded family.

The construction also occupies the principal branch of the
division-at-one test. For p_s=q_s/(1-X)=X^s C, both division data are
constant across s:

    e_s=p_s(1)=C(1),
    c_s=[p_s F]_(2r)=c_*=C(1)-2 sum_i C(1)/l_i>0.

The inequality follows from sum_i 1/l_i<=128/1009<1/2.
Thus c is nonzero and e is proportional to c. Neither elementary
last-direction construction in that interface applies. This is not a
claim that every full-kernel spanning family is expensive: no such
all-witness lower bound is among the stated hypotheses.

## Complete signed-collision qualification

The exact suffix-interval checker described in [the exact checker and coverage proof](evidence/_index.md) scans
all i<j=i+k, both signs and all allowed interval lengths, using
the whole a_1,...,a_(3r). It finds

    max(1750R-231(i+k))=23912,
    attained at i=19, k=29, R=20, sigma=+1.

The longest signed agreement anywhere in that domain has length 1007;
its later position makes its score smaller. The exact integer comparison
243^250>2^1981 gives beta>231/250. Hence

    250 E_r < 23912 < 25r=4672900,
    E_r < 95.648 < 18691.6=r/10.                       (2)

The scan is not a sample, an unsigned comparison, a selected-lag test,
or a bound on runs of one letter alone. Exhaustive direct comparisons
on every binary word of lengths 2 through 8, and direct longer
controls, check its implementation conventions. Its all-domain
coverage rests on the accompanying suffix-interval proof.

Equations (1)--(2), the same-prime moment certificate and the supplied
family prove the fully qualified finite counterexample to the all-level
first-discrepancy guard.

## A finite-block replacement and its paid margin

Here is the exact general extension of the L806 consumer. Suppose its
short-multiple, primitive-factor and long-prefix hypotheses hold, and
put R=N-r-2 and e_j=[GF]_(N+j). All e_j are even because G(1)=0.
For an integer m>=1 form

    B_m=sum_(j=0)^(m-1) e_j 128^j 243^(m-1-j).

If s=v2(B_m)<7m+1, the first m terms have valuation s, while
the omitted even tail has valuation at least 7m+1. Thus the full
2-adic tail is nonzero with valuation s>=1. For F_2=u/v, the
integer peeled relation S of L806 has

    v2(S)=v2(v)+7R+s,
    2^(7R+s) <= |S| < W(243/128)^(r+2)
                            (|u|+(243/115)|v|).          (3)

Explicitly, w_j=v sum_(n>=0) a_(j+n) alpha^n is an integer:
w_0=u, 128w_(j+1)=243(w_j-v a_j) makes it dyadic rational,
and the convergent 2-adic expression makes it 2-adically integral.
Then S=sum_k [X^k]G w_(r+2-k). Its upper bound follows by
iterating |w_j|+(243/115)|v| <= (243/128)^j
(|u|+(243/115)|v|), exactly as in the proof of L806.

The proof uses the SAME polynomial, weights and peel positions; it
adds no multiplier height and moves no selected level. Substituting
the already paid factor bound W<=2^(r+1)sqrt(2r+1)H and using
R>=2r-1, s>=1 gives the same coarse inequality as L806:

    |u|+(243/115)|v| > 2^(12r-9)/(sqrt(2r+1)H).          (4)

For the supplied window, m=2 gives

    B_2=243*256+128*32512=4223744=256*16499,
    s=8<15=7*2+1, R=373831.

Thus two terms pay noncancellation where the one-term guard fails.
In fact choosing a_(N+1)=-1 instead subtracts 256 from B_2 and
gives valuation 9<15, so either next sign works. Every later sign
is unrestricted by this finite certificate.

Using the actual W<2^1330 and 243/128<2 in (3) gives the explicit
finite bound

    |u|+(243/115)|v| > 2^2428577.                       (5)

This is a large finite lower bound, not irrationality of one source
from one level. The original L805 height alternatives both fail on
this G: W>16 and D0=|delta|/2=128>16. The present argument pays
the separate rational-value consumer, and supplies no new integral
modular selector with its height bound.

## What this settles, and what it does not

The all-level implication from the complete supplied principal-space
hypotheses to 256 not dividing delta is FALSE. The obstruction is
source-conditioned and survives an aperiodic bounded-score completion,
by [the bounded-score extension](bounded_score_extension.md). It is not the old rational-sign control
with a spurious factor: the generator here is exactly that of all S0.

The finite-block sufficient condition is proved, and a two-term block
is supplied on the SAME qualified example. This supports replacing the
one-term sufficient guard by an actual finite-block certificate. It
does not prove a uniform two-term theorem on every qualifying source,
or a uniform bound on the first passing m.

The finite-block criterion is also an exact semidecision for this
nonzero tail: if its valuation is finite, every sufficiently long block
has that same valuation below 7m+1; if the tail is zero, every block
has valuation at least 7m+1. Thus the criterion alone does not remove
the source-dependent noncancellation obligation.

For one fixed source, unbounded supplied levels with passing blocks,
even blocks of varying lengths, would give (4) at those same levels
and exclude a fixed rational F_2 when H<=2^r. This consequence
uses noncancellation, not an upper bound on m. A uniform finite m
would be one way of supplying certificates, but is not part of the
consumer's inequality. Nothing here supplies those unbounded levels.

Source-uniform nonprincipal supply remains open. For an actual
principal whole space, [[theory/g2_divergence/L807_principal_sum_zero_supply/_index|L807
already supplies the short family]]; its
unbounded occurrence remains open. This example neither rejects unbounded GOOD first-discrepancy
levels nor establishes unbounded BAD ones of a single source. It
does not reject an eventual guard with an unspecified threshold, and
refutes neither L806 nor the target. The original U/I.5/SM0
rational-seed interface remains a candidate author premise if the
value bound is applied to positive realizers. The example proves its own principal representation directly,
without an assumed extraction theorem. L683 is
context only, never a premise. No weighted-composition extension,
P5 or full L528 follows.

The next discriminating question is whether the actual supplied
principal hypotheses force a passing finite block at unbounded levels
of ONE fixed residual source. A narrower useful test is whether two
terms always suffice, preserving the complete space and all the
qualifications. This construction supplies a repair on one source; it
does not decide that uniform assertion. Any test that varies the number
or phases of pulses must pay its own jump and complete signed score.

## Post-mortem and route choice

Consider a sign-valued periodic recurrence with one delayed flipped
sign. Under G(0)=+/-1
this always gives delta=+/-2, so it cannot test a high-valuation
first failure. Moving the flip or increasing the period cannot repair
that mechanism. Its exact failure is the sign-valued continuation
hypothesis, not primitivity or cyclotomicity of G.

The repair keeps a periodic INTEGER continuation but arranges for its
first simultaneous pulse to leave the sign alphabet. Before that
index, disjoint pulses give a genuine sign prefix. The primitive
generator remains cyclotomic, showing why cyclotomicity alone cannot
justify extending a finite sign prefix by signs. The one-term guard
then fails for an actual qualified principal space, and the next
coefficient certifies a finite-block repair. This replaces the failed
all-level guard in the sketch rather than weakening the qualifying
class.

The resulting route retains the paid primitive factor and rational
peel, replaces only their noncancellation input, and leaves the
independent occurrence gaps visible. The combined selector sketch keeps those occurrence obligations
separate from the finite certificate.


**Verification record.** Author-recorded proof and exact finite evidence.
The full checker reconstructs the literal window, certifies every
convolution coefficient, and checks the same-prime moment cofactor,
complete signed score and two-term valuation. The infinite
continuation is proved analytically. No independent review or
unbounded qualifying-level occurrence is claimed.
