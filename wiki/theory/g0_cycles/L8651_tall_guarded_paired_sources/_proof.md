---
name: theory/g0_cycles/L8651_tall_guarded_paired_sources/_proof
desc: "Infinite balanced-tail construction with exact guarded crossing and a uniform linear lower bound on every source phase."
tags: []
sources: []
created: 2026-10-30T03:35:48Z
updated: 2026-10-30T03:35:48Z
---

# theory/g0_cycles/L8651_tall_guarded_paired_sources/_proof

***

## Fixed prefixes and a variable balanced tail

Use label words

```text
alpha = 00020020110102102
beta  = 21220200100110000
```

Each expands to counts (46,80), with four isolated one-runs. Remove
the final 22 to obtain x,y with counts (44,76). They form a strict
positive-debt excursion. Put U=2^76, V=3^44 and G=rho(x)-rho(y).

Choose p,r>0, with r divisible by three, such that

$$1\le\mu=(16/9)^p(64/81)^r\le17/16.$$

There are infinitely many with p+r unbounded. Indeed
a=log(16/9) and b=log(81/64) have irrational ratio: a rational
relation would equate a positive power of three and a positive power
of two. The irrational rotation by 3b/a visits the nonempty interval
corresponding to 0<pa-rb<log(17/16) infinitely often.

For n=p+r, let tau's j-th label be zero when
floor((j+1)p/n)>floor(jp/n), and two otherwise. Form the complete word

$$W=\alpha\,\tau\,\beta\,\tau.$$

It has positive conductor, even counts and S=24+4r divisible by six.
It is primitive: the expanded cyclic word has exactly eight isolated
one-runs, so a repetition number divides eight. Any nontrivial such
number is even and would make the equal-length halves identical,
contrary to alpha!=beta. The one-runs anchor the paired parsing.

Every positive-conductor exponent word determines a positive native
rational cycle. The affine fixed point is rho(W)/(2^A-3^K). At each
phase the rotated numerator and the common denominator are odd;
the affine rotation identity gives precisely the stated valuation.

## The actual same-source crossing

At the beginning of x,y in W the antipodal starting gap is

$$L_0=\frac{G}{(16/9)U\mu+V}.$$

This follows by taking the difference of the two half numerators;
their common tau contribution cancels. The first 44 rows give

$$N=\frac{G-VL_0}{U},\qquad M=\frac{4N-1}{3}.$$

The row-five carry L_5 is affine increasing in L_0. Exact endpoint
substitution at mu=1 and 17/16, with monotonicity, gives

$$\frac{14}{5}<L_0<\frac{16}{5},\qquad
\frac{626}{243}<L_0<\frac{2390}{729},\qquad
1<L_5<\frac73,\qquad 5<M<7.$$

The debt at row five is three, so 3L_5+1<8 and the next carry is
negative. It stays negative at positive debt until the return.
The final debt-one cut is row 43. Thus these are actual crossing
and final values of the same complete source. A balanced gap of native
odd rationals, if integral, is even: its numerator is even over an odd
common denominator. The displayed interval contains no even integer.
Thus the noninteger balanced gap explicitly prevents ordinary admission.

## A uniform height bound

Set T=pa-rb in [0,log(17/16)]. At j blocks of tau its log
division/multiplier ratio is

$$\frac jnT+\left(\left\lfloor\frac{jp}n\right\rfloor-\frac{jp}n\right)(a+b).$$

Hence every block-prefix ratio lies between 4/9 and 17/16.
Inside a block, each multiplier prefix of tau lies in [9/17,81/16].
The fixed alpha,beta prefixes therefore give constants m0,M0>0,
independent of p,r, such that every multiplier prefix P_j of W is
in [m0,M0]. The whole multiplier lies in a fixed interval
0<lambda_min<=P_K<=lambda_max<1: each fixed prefix has multiplier
lambda0=3^46/2^80<1, and P_K=lambda0^2/mu^2.

The full affine forcing satisfies

$$I=\sum_{j<K}2^{-e_j}\frac{P_K}{P_{j+1}}
\ge\frac{K\lambda_{\min}}{4M_0}.$$

Its fixed point X_0=I/(1-P_K)>=I, and every phase obeys
X_j>=P_jX_0>=m0X_0. Consequently

$$\min_jX_j\ge\frac{m_0\lambda_{\min}}{4M_0}K,$$

with a positive constant independent of the unbounded tail length.
This proves arbitrary height, not merely the finite examples below.

## Verification and limitation

The evidence evaluates the crossing endpoint inequalities exactly,
constructs explicit m0,M0,lambda_min, and checks six full primitive
native sources at (p,r)=(5,12),(16,39),(43,105),(129,315),
(414,1011),(1232,3009). Their periods are
208,468,1104,3128,9836,29092. Every native phase and closure is
replayed, together with the exact height bound and same-source guard.
The current verification record is author proof and exact author replay.

The theorem uses positive unit forcing three throughout. Multiplying
by the odd denominator changes the forcing and does not give an
ordinary unit-forcing countercycle. The required ordinary payment
comparison remains open.
