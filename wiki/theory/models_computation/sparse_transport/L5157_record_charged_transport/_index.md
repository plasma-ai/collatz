---
name: theory/models_computation/sparse_transport/L5157_record_charged_transport
title: "L5157: summable corrections from per-source height records"
desc: "A logarithmic record budget bounds all-time occupation error for countable integer merger rules, without estimating the surviving positive occupation."
tags: []
sources: []
id: L5157
statement: "Use X,Q,L,a,D from L5150 and H(j,v)=2^j v-1. Follow actual killed Q time with each original source label and its unchanged weight. At each label initialize R=H(x)+1. Allow any finite or countable collection of reset rules z to p in X having delta_z-delta_p=(I-L)k, ||k||_1<=8c, and positive integer charge c, provided the reset is admitted only when H(p)+1<=(8/9)^c R; then replace R by H(p)+1. Keep records separate when labels coalesce. Each label has total charge at most log(H(x)+1)/log(9/8). For the resulting positive projected sources f_t, with finitely many admitted resets per label initially and after each actual Q step, allowing countably many labels to reset, sup_N ||sum_(t<N)L^t a-sum_(t<N)f_t||_2<=16 J(a)/log(9/8)<=16(4 log 2+2)/log(9/8), where J(a)=sum_x a(x)log(H(x)+1). The W rule of L5155 with charge one, the excursion rule of L5156 with charge d, and the literal (OOE)^k rule with charge k all satisfy the correction hypotheses, and each has H(p)+1<(8/9)^c(H(z)+1) at its source z, with c its charge, so its guard holds whenever the label's stored record is at least H(z)+1; at an evolved state the guard is checked against the stored record. The bound includes every source, valuation tail, and unequal-time merger, but makes no sublinear-energy assertion about sum f_t."
status: proved
tier: 0
lean: Collatz.L5157.claim
depends_on: [L5150, L5155, L5156]
created: 2026-10-26T16:40:00Z
updated: 2026-11-23T20:33:20Z
---

# L5157: summable corrections from per-source height records

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5157_record_charged_transport/_proof|_proof]]: Per-label integer record descent pays every correction and yields an absolutely convergent Duhamel identity.

***

**Dependency roles.**
[[theory/models_computation/sparse_transport/L5150_positive_core_reduction/_index|L5150]]
supplies the source, quotient and killed pushforward definitions.
[[theory/models_computation/sparse_transport/L5155_shifted_head_transport/_index|L5155]]
supplies the eight-unit W correction, and
[[theory/models_computation/sparse_transport/L5156_excursion_head_family/_index|L5156]]
supplies the unbounded-depth excursion corrections. The [proof](_proof.md)
also derives the (OOE)^k rule and proves the abstract summation identity.

This author-recorded result is tier 0. It controls correction cost for
evolved positive forcings. It does not control the eventual positive Q tail
of a label after its last reset, and hence does not prove convergence.

The declaration named in the `lean:` field, `Collatz.L5157.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are retained,
so the card stays author-recorded (tier 0). The Lean proof uses the burst
quotient, the pushforward contraction and the mergers of
[[theory/models_computation/sparse_transport/L5150_positive_core_reduction/_index|L5150]],
the W head of
[[theory/models_computation/sparse_transport/L5155_shifted_head_transport/_index|L5155]]
and the excursion head of
[[theory/models_computation/sparse_transport/L5156_excursion_head_family/_index|L5156]],
and proves the (OOE)^k rule and the source moment bound directly.

## Roadmap

All correction-summation obligations in the statement are proved.
The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/_index|full source sketch]]
still requires sublinear energy for the positive projected occupation.

[[theory/models_computation/sparse_transport/L5162_paid_excursion_extension/_index|L5162]]
gives an enlarged paid rule family and a separate eighth-power guard.
It multiplies this theorem's charges by eight, rather than treating new
qualitative contractions as if they already met the charge-c hypothesis.

## Verification

From the repository root run:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/main.py

The finite check compares exact rational occupation vectors at 400 horizons
on ten labels, with initial and later excursion resets, an initial W reset,
and coalescing labels. Its validity does not depend on the panel terminating.
The (OOE)^k rule is offered in that run, but its record guard never admits
it; the separate 300-horizon block panel on thirteen labels checks the
occupation identity with (OOE)^k resets.
