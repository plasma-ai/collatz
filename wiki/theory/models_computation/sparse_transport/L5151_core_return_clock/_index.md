---
name: theory/models_computation/sparse_transport/L5151_core_return_clock
title: "L5151: the induced core clock and its sparse source spikes"
desc: "Repeated core normalization has no consecutive zero time lags, but admits an explicit unbounded source-envelope ratio."
tags: []
sources: []
id: L5151
statement: "Use X,Q,L,a,D and the deterministic E-to-parent reassignment of L5150. For x in D, define R_*(x) by taking Qx and then reassigning until reaching D or the absorber; define delta(x) as one plus the sum of the reassignment time lags. Then delta(x)>=0, and if delta(x)=0, R_*(x) lies in D and delta(R_*(x))>=1. Termination of R_* from x is equivalent to termination of Q from x; when finite, tau_Q(x)=delta(x)+tau_Q(R_*(x)). Moreover Q restricted to D is injective: at (h,u) its only possible D predecessor is (j,N/3^j), where N=2^(h+1)u-1 and j=v3(N), and it exists exactly when j>=2. For every r>=5 with r=5 mod 32, R_*(r,1)=(2,(3^(r+1)+7)/32) with lag 2. In particular no finite C satisfies (R_*)_*a_D<=C a_D pointwise."
status: proved
tier: 0
lean: Collatz.L5151.claim
depends_on: [L5150]
created: 2026-10-26T12:31:46Z
updated: 2026-11-23T20:33:20Z
---

# L5151: the induced core clock and its sparse source spikes

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5151_core_return_clock/_proof|_proof]]: Alternating reassignment types force time progress, and an actual exponential progression disproves uniform renewal domination.

***

**Dependency role.**
[[theory/models_computation/sparse_transport/L5150_positive_core_reduction/_index|L5150]]
supplies the exact merger rules and the decreasing integer rank that makes
each reassignment stage finite. The [proof](_proof.md) uses their actual
time lags; R_* is not a literal Q first-return map.

The theorem rules out spurious infinite sequences of zero-time mergers
as an explanation of nontermination. It also refutes the proposed fixed
envelope for repeated transport. Neither conclusion proves that the core
occupation is sublinear. The one-step injection of Q on D does not
preclude later collisions.

The proof and finite arithmetic checks are author-recorded. The
declaration named in the `lean:` field, `Collatz.L5151.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide); its proof uses the Lean proof of
[[theory/models_computation/sparse_transport/L5150_positive_core_reduction/_index|L5150]].
No `Fidelity.lean` pins and no independent whole-statement fidelity audit
of that declaration are retained, so the card is author-recorded (tier 0).
No independent verification is claimed.

## Roadmap

The stated clock and envelope obstruction are proved. The
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/families|compatible sparse families]]
retain the next two layers; an all-depth estimate remains open in the
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/_index|global proof sketch]].

## Verification

From the repository root:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/main.py

The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/_index|shared evidence]]
checks induced transitions against independently iterated Q hitting times,
zero-lag edges, and exact representatives of the sparse progressions.
