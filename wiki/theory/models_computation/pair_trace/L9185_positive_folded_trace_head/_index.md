---
name: theory/models_computation/pair_trace/L9185_positive_folded_trace_head
desc: "Exact positive folding and a finite head equivalent to no divergent orbit."
tags: []
sources: []
id: L9185
statement: |
  Let nu_k be the squared-clock law of L9184, q=3^k, and a_r the unique
  positive odd representative of r modulo q in [1,2q]. For k>=1 set
  A_k=ceil(sqrt(k*q)) and J_k=q*sum_(odd 1<=x<=A_k)nu_k(x mod q)/x^2.
  The odd original-source trace H_k=sum_(odd y>0)L_k(y)^(-2) equals
  q*sum_r nu_k(r)*sum_(j>=0)(a_r+2q*j)^(-2), and
  0<=H_k-J_k<=1/k+1/(2q). Every fixed positive odd source eventually
  lies in this head. Using L6000 and L7552 at their recorded scope,
  J_k tends to zero if and only if no positive integer orbit diverges.
  The original all-source squared boundary is (4/3) times the odd one.
  The limit J_k->0 is not asserted.
status: proved
tier: 0
depends_on: [L9184, L6000, L7552]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:30:52Z
---

# theory/models_computation/pair_trace/L9185_positive_folded_trace_head

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L9185_positive_folded_trace_head/_proof|_proof]]: Complete argument and precise scope for L9185.

***

The [complete argument](_proof.md) is author-recorded at tier 0.
No independent review or formal verification is claimed.

**Dependency roles.** [[theory/models_computation/pair_trace/L9184_squared_clock_affine_law/_index|L9184 supplies the exact squared law and its full-conductor guards]]; [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 supplies finite completion on divergent fixed sources at its recorded scope]]; [[theory/models_computation/pair_trace/L7552_normalized_source_trace/_index|L7552 identifies the original surviving trace and local vanishing]].

## Verification

Read the proof with its exact scope. The [[research/spine_potential/reachable_pair_potential/trace_laws/evidence/_index|shared evidence retains the complete reproduction command and witnesses]]. Finite diagnostics do not supply an asymptotic estimate.

## Roadmap

The stated result is closed at author standing. The [[research/spine_potential/reachable_pair_potential/trace_laws/_index|positive-law construction retains the open reachable weighted-excursion estimate]]. L529 remains open.
