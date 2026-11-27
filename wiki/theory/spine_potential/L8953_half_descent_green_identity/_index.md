---
name: theory/spine_potential/L8953_half_descent_green_identity
desc: "The first actual half descent gives a contracting completed transfer, a summable incoming source measure, and an exact full Green identity."
tags: []
sources: []
id: L8953
statement: |
  For positive shortcut Collatz T and lambda_t(n)=3^o_t(n)/2^t, put s=1/4, v(n)=2^v_3(n+1)/(n+1)^(5/4), sigma(n)=inf{t>=1:T^t(n)<=n/2}, allowing infinity, and g(n)=sum_(0<=t<sigma(n))lambda_t(n)^s. For completed descents define D(n)=T^sigma(n)(n), q(n)=lambda_sigma(n)(n)^s and (Qa)(y)=sum_(D(n)=y)a(n)q(n). Then 2D(n)<=n<4D(n), lambda_sigma(n)(n)<=D(n)/n<=1/2 and ||Q||_(l1->l1)=2^(-s). The resolvent b=sum_(j>=0)Q^j v is the unique l1 solution b=v+Qb, has tail sum_(n>=R)b(n)<=C_B R^(-s) for R>=1, C_B=4/[(1-2^(-s))(1-2^(-2s))], and satisfies ||b||_theta<=||v||_theta/(1-2^(-s-theta)) for 0<=theta<1/4, where ||a||_theta=sum_n n^theta|a(n)|. The exact finite-horizon partition gives sum_m v(m)sum_(t>=0)lambda_t(m)^s=sum_n b(n)g(n) as extended nonnegative sums. No finiteness of this last sum is asserted.
status: proved
tier: 0
lean: Collatz.L8953.claim
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-11-23T20:33:20Z
---

# theory/spine_potential/L8953_half_descent_green_identity

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L8953_half_descent_green_identity/_proof|_proof]]: The first actual half descent gives a contracting completed transfer, a summable incoming source measure, and an exact full Green identity. Complete argument and scope.

***

The completed transfer uses actual positive integer paths and retains
every odd predecessor guard and the even conjugation factor. Its norm
controls the mass entering heads, not their future cost. An unfinished
descent and every positive cycle keep their whole future in g.

The [[research/spine_potential/late_source_green/half_descent/_index|half-descent proof sketch]]
uses the identity to isolate the correlated head-cost estimate. The
[[theory/spine_potential/L8956_paid_half_descent_windows/_index|paid-window theorem]]
removes a finite initial part of every such head.

## Roadmap

The identity, source moments and complete source tails are proved. The
remaining global head norm is open.

The [complete argument](_proof.md) gives the stated scope.

## Verification

Author-recorded only. The analytic argument carries its universal
quantifiers; the
[[research/spine_potential/late_source_green/half_descent/evidence/_index|exact finite checks]]
reconstruct the specified witnesses and boundaries. They do not establish
any open global Green norm. The declaration named in the `lean:` field,
`Collatz.L8953.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide); it
states every part of the identity, including the extended nonnegative Green
equality with no finiteness asserted. No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are retained,
and no independent review is asserted, so the card stays author-recorded
(tier 0).
