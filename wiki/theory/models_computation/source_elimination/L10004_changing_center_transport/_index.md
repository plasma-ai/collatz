---
name: theory/models_computation/source_elimination/L10004_changing_center_transport
desc: "A finite floor crossing gives positive carry within O(b log A), using bounded rational heights throughout that native phase; successor-center bounds keep the original exponent."
tags: []
sources: []
id: "L10004"
statement: "Let A>=6 with A=2 modulo 4, x0=3^A-10, and let 2^t*T^t(x0)=3^(A+o_t)+c_t define the native affine constants. If b=min{t:c_t>=-2^t} is finite, then tau=min{t:c_t>0} exists and tau<3*2^31*b*log A+1, where log is natural. For b<=t<tau, H(-c_t/3^(o_t))<3^(3b), with H(P/Q)=max(|P|,Q) in lowest terms. Any O at a clock t>=4b with negative c_t makes c_(t+1)>0. The first positive constant C=c_tau satisfies 0<C<2^(tau-1)."
status: "proved"
tier: 0
depends_on: ["L10001"]
created: "2026-10-28T10:00:00Z"
updated: 2026-10-28T11:05:44Z
---

# theory/models_computation/source_elimination/L10004_changing_center_transport

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10004_changing_center_transport/_proof|_proof]]: A finite floor crossing gives positive carry within O(b log A), using bounded rational heights throughout that native phase; successor-center bounds keep the original exponent.

[[theory/models_computation/source_elimination/L10004_changing_center_transport/evidence/_index|evidence/]]: Original-preserving successor-center replay and bounded negative carry after finite crossing.

***

Let A>=6 with A=2 modulo 4, x0=3^A-10, and let 2^t*T^t(x0)=3^(A+o_t)+c_t define the native affine constants. If b=min{t:c_t>=-2^t} is finite, then tau=min{t:c_t>0} exists and tau<3*2^31*b*log A+1, where log is natural. For b<=t<tau, H(-c_t/3^(o_t))<3^(3b), with H(P/Q)=max(|P|,Q) in lowest terms. Any O at a clock t>=4b with negative c_t makes c_(t+1)>0. The first positive constant C=c_tau satisfies 0<C<2^(tau-1).

The bound is conditional on finite b. It proves transport across
the negative-carry phase after floor crossing, without changing A or
choosing later bits. It does not prove finite crossing or a merger.

**Dependency roles.** [[theory/models_computation/source_elimination/L10001_monotone_floor_blocking/_index|L10001 supplies the monotone E-sum identity and first crossing]].
The proof specializes the published
[[../library/yu_1999_padic_logarithmic_forms_ii/_index|Yu Theorem 1]] directly;
its field parameters are displayed in full below. Only the source's
statement and setup are used; no re-derivation of its full proof is claimed.

The proof also records an auxiliary bound for each actual successor
O^kE shadow against the same exponent. This controls any fixed number
of changes but not the number required before payment.


Standing is author-recorded, tier 0. The [proof](_proof.md) and
[executable evidence](evidence/_index.md) have not received an independent
adversarial examination.

**Research role.** [[research/models_computation/recursive_source_guards/changing_centers/_index|The changing-center sketch]] states
which conditional implication this supplies and which coverage gaps remain.

## Roadmap

- [x] State and prove the scoped result, with replayable author evidence.
- [ ] Obtain independent scrutiny before using this as a settled premise of a
  candidate solution.
