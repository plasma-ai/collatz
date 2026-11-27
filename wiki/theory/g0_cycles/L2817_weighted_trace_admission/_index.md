---
name: theory/g0_cycles/L2817_weighted_trace_admission
desc: "Weighted and translated half traces preserve the complete conductor when their value is an actual shorter word carry."
tags: []
sources: []
id: L2817
statement: |
  For a positive-exponent word w put C(w)=sum_i 3^(length(w)-1-i)
  2^(sum_(j<i) w_j), D(w)=2^(sum w)-3^(length(w)), and
  q(w)=abs(D(w))/gcd(D(w),C(w)). Let u,v have length t and totals
  R+h,R-h, respectively, with h>=0 and D=2^R-3^t>0. Put E=2^R+3^t,
  Sigma=C(u)+2^h C(v), Delta=C(u)-2^h C(v). Then
  q(uv)=[D/gcd(D,Sigma)][E/gcd(E,Delta)]. Suppose E divides Delta,
  kappa is an integer, Sigma+kappa D>0, s=v2(Sigma+kappa D), and
  (Sigma+kappa D)/2^s=C(f) for a positive-exponent word f of length t
  and total R. Then q(uv)=q(f). For every positive odd integer d,
  uv and f are positive odd integer cycles at forcing d exactly when
  q(f) divides d. Their anchors satisfy z=(x+2^h y+kappa d)/2^s,
  x=(2^s z-(kappa+Delta/E)d)/2, and
  y=(2^s z-(kappa-Delta/E)d)/2^(h+1). These formulas, with the
  retained words and phase, give a decorated inverse on admitted pairs.
  If uv is primitive and log2(3)<R/t<2, f is nonconstant and has
  strictly smaller actual primitive odd period. No availability of
  kappa or f for arbitrary sources is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T20:12:26Z
updated: 2026-10-28T20:12:26Z
---

# theory/g0_cycles/L2817_weighted_trace_admission

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2817_weighted_trace_admission/_proof|_proof]]: Literal word admission, weighted half equations, full conductor cancellation and original-period decrease.

***

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md) checks
full prime powers and all literal phases. There is no independent review
or Lean warrant. Word membership is a hypothesis, not a consequence of an
integral trace.

The [[research/g0_cycles/nonaffine_words/state_rewrites/_index|state-rewrite sketch]]
uses this consumer to distinguish target construction from source coverage.
Its [[research/g0_cycles/nonaffine_words/state_rewrites/evidence/_index|exact evidence]]
checks explicit unequal-clock examples and complete native orbits.

## Roadmap

The conditional statement is proved; unrestricted membership and source
coverage remain outside its scope.
