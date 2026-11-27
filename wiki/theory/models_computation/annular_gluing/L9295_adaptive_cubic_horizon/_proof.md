---
name: theory/models_computation/annular_gluing/L9295_adaptive_cubic_horizon/_proof
title: "Proof of the adaptive cubic horizon"
desc: "Monotonic thresholds, rational-constant comparisons, continued fractions and the surviving integer-source gap."
tags: []
sources: []
created: 2026-10-28T08:40:00Z
updated: 2026-10-28T08:40:00Z
---

# Proof of the adaptive cubic horizon

***

## Exact horizon

Use the card's K, beta, P*, M, h, x, tau and sigma. Set
E_t=C_t/3^t, so x_t n_t=p+E_t and
E_t=(1/3)sum_(i<t) x_i. In the crossing test put
x=2^(K_t+1)/3^t>1 and e=beta_t/3^t. Division by 3^(3t)p^3 gives

    x^2(1-t/p^2) >= (1+e/p)^3.

The left side increases and the right decreases with p. The pre-crossing
test is upward closed too, and both eventually hold. Thus P* exists.
For fixed p the pre-crossing test fails when t>=p^2. More sharply,
2^K_i/3^i>=1/2 implies e>=t/6. If t>=4p the last display would
require a left side below 4 and a right side at least (5/3)^3>4.
So h(p)<4p. For any fixed finite T all its thresholds are finite,
which proves h(p) tends to infinity with p.

Before tau, A_i<=K_i, x_i<1 and n_i=(p+E_i)/x_i>p. The
pre-crossing test bounds x_t<=1-t/p^2, exactly the required CCP.
If tau<=h(p), then C_tau<=beta_tau and
x_tau>=2^(K_tau+1)/3^tau. The crossing test implies

    x_tau n_tau^3=(p+E_tau)^3/x_tau^2 <=p^3-p tau.

Consequently n_tau<p and sigma=tau. If tau>h(p), every tested prefix
is pre-crossing. This proves both assertions, including sigma=infinity
in the first assertion. There is no reset of the original p.

## A sufficient threshold and continued fractions

Put d=||t log2(3)||, so 0<d<=1/2. Assume p>=3t/d. The bounds

    1-2^K_t/3^t >=d/2,
    e<=t/3,  e/p<=d/9,  t/p^2<=d/18

follow from ln(2)>1/2 and d<=1/2. For the first, if the fractional
part f=t log2(3)-K_t is at most 1/2, use
1-2^-f>=f/2 on [0,1/2]; if f>=1/2, use
1-2^-f>=1-2^-1/2>1/4>=d/2. The elementary first inequality follows,
for example, by concavity and the endpoint values.
The pre-crossing test follows from p^2>=2t/d. For the crossing test,
x>=2^d and x^2>=1+d, hence

    x^2(1-t/p^2)-(1+e/p)^3
      >=(1+d)(1-d/18)-(1+d/9)^3
      =d(11/18-5d/54-d^2/729)
      >=(823/1458)d>0.

For strictly increasing consecutive convergent denominators, the usual
best-approximation and complete-quotient identities give

    ||t theta|| >= ||Q_k theta|| >1/(Q_k+Q_(k+1))
    for 0<t<Q_(k+1),  theta=log2(3).

Combining with the sufficient threshold proves the card's continued-fraction
bound. The repeated denominator pair 1,1 is excluded from this norm estimate;
its asserted horizon bound is zero.

The evidence brackets ln(2)=2 atanh(1/3) and ln(3)=2 atanh(1/2)
using 600 positive series terms and an exact geometric tail. A continued-fraction digit is extracted only when both rational interval endpoints have
the same integer part; 220 digits are certified. On each resulting source
threshold interval, the comparison h_bound^1000>=p_max^363 certifies the
card's finite power estimate. The entry point fails on an unresolved digit,
uncovered endpoint or failed comparison.

All 6000 least thresholds and their predecessors are checked exactly.
The running-maximum records include

| t | M(t) |
| --- | --- |
| 2301 | 931428 |
| 2966 | 1262396 |
| 3631 | 1629303 |
| 5626 | 3015580 |

Thus h(2^20)=2965. The failure at 2966 is a failure of a sufficient
independent-source/carry majorant, not a counterexample to CCP.

## Exact remaining gap and rational control

No step above uses positive-integer source separation; the estimates also
apply to positive rational native orbits with odd denominator. In particular,
let T=3631, A_i=K_i for i<T, A_T=5755, and

    p=beta_T/(2^5755-3^T).

This is a positive rational native cycle with floor(p)=1086054 and
h(p)=2965. Every intermediate state exceeds p and the last equals p.
The evidence verifies all valuations and all comparisons exactly. Thus
its tau is 3631 and its sigma is infinite. It is not an integer
counterexample.

For odd integers p>=2^20 the proposed tau(p)<=h(p) remains unproved.
Equivalently, for every T>=2965 there must be no such p<M(T+1)
with A_i<=K_i for 1<=i<=T. The lower limit includes T=2965.
Changing the order of quantifiers in the sufficient majorant does not
exclude these compatible small originals. The proposed statement implies
termination by descent; neither its converse nor a strict weakening is proved.

## Verification record

Author-recorded derivation and exact arithmetic only. The continued-fraction
input is elementary best approximation; the explicit finite-range exponent
uses the retained coefficient/interval check. No independent verification is
claimed. Native 3n-1 and 5n+1 cycle tests in the shared evidence invalidate
any verbatim transfer of global CCP to those maps; positive carry and the
3n+1 descent consumer have map-specific hypotheses.
