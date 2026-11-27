---
name: theory/models_computation/tao_power_rate/L1181_fixed_height_core_restart
title: "L1181: an exact fixed-height core restart"
desc: "A cut-set bijection makes the residual depth hypergeometric and reduces one endpoint coefficient to one remaining-height band."
tags: []
sources: []
id: "L1181"
statement: "Let H>k>=0, H>=L>=1, u an ordinary integer, h=H-k, and choose a uniform positive L-composition of H. Let B be the number of its cut positions at most k and r=L-B. Then B is Hypergeom(H-1,k,L-1); conditional on B, the early B-subset and the remaining r-composition of h are independent and uniform. For the Syracuse offset characters, the exact identity f^-_(L,H)(2^k u)=sum_B P(B) P_B f^-_(L-B,h)(u) holds, with the explicitly defined prefix character P_B of modulus at most one. Consequently, if H=2L+O(1), k=aL+O(1), 0<a<2, and for some fixed 0<delta<1-a/2 and gamma>0 the conditional coefficients at the single height h satisfy |f^-_(r,h)(u)|<=C exp(-gamma r) throughout |r-[L-k(L-1)/(H-1)]|<=delta L, then |f^-_(L,H)(2^k u)|<=C_prime exp(-c L) for every 0<c<min(gamma(1-a/2-delta),2delta^2/a)."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-25T02:00:00Z"
updated: 2026-10-25T02:14:24Z
---

# L1181: an exact fixed-height core restart

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L1181_fixed_height_core_restart/_proof|_proof]]: Uniform cut sets give the exact character decomposition; factorial moments give its hypergeometric tail.

[[theory/models_computation/tao_power_rate/L1181_fixed_height_core_restart/evidence/_index|evidence/]]: Exact composition identities, integer phase enclosures, 225 finite-height bounds, 59 all-twist bounds and seven paired-apex censuses.

[[theory/models_computation/tao_power_rate/L1181_fixed_height_core_restart/finite_bounds|finite_bounds]]: A reverse-word recurrence and explicit integer error enclosures certify finite fixed-height and all-twist bounds without an asymptotic extrapolation.

***

## Statement and conventions

For iid positive geometric letters, let A_r be their total height and
X_r=sum_(j<=r)3^(j-1)2^(-A_j) modulo 3^r. Write
c_r(h;v)=E[e(-v X_r/3^r);A_r=h], p_r(h)=binom(h-1,r-1)2^(-h), and
f^-_(r,h)(v)=c_r(h;v)/p_r(h). This is the conjugate of the positive-character
convention, so its absolute value agrees with that of L1178.

For S={s_1<...<s_B} contained in {1,...,k}, define
C_S=u sum_(j<=B)3^(j-1)2^(k-s_j). The prefix factor P_B is the uniform
average of e(-C_S/3^L) over such S. Impossible composition sizes contribute
zero. The statement is the exact identity and its conditional rate consequence;
it does not assert the hypothesized band estimate.

The [proof](_proof.md) supplies the bijection and the exponential tail.
The [[research/models_computation/tao_power_rate/quotient_core_bounds|quotient-core application]]
uses the actual family from L1179, where h is fixed once its parameter is fixed.
The [finite bounds](finite_bounds.md) and
[[theory/models_computation/tao_power_rate/L1181_fixed_height_core_restart/evidence/_index|runnable evidence]]
test that family without extrapolating to every parameter.

## Standing and verification

**Proved, author-recorded (tier 0).** This is a self-contained combinatorial
identity and conditional implication. No independent review or Lean proof is
retained. The finite certificates have their own integer-error argument and
precise finite scope; they do not prove the asymptotic hypothesis.

The words and cuts are ordinary positive integers. Negation conjugates the
characters. The useful family parameters use log_2(3)<2; the identical
combinatorial algebra alone gives no base-five mixing rate or individual-orbit
conclusion.

## Roadmap

The restart implication is complete. A uniform-in-parameter actual phase
estimate on the remaining-height band is open. Neither this conditional
event estimate nor its positive marked analogue alone proves global mixing.
