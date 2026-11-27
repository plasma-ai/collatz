---
name: theory/g0_cycles/L13062_paired_window_lift_graphs
desc: "Exact two-sided window lifts preserve the full conductor and reduce the whole paired positive-cycle branch to uniform finite-graph acyclicity."
tags: []
sources: []
id: L13062
statement: |
  Let F_j(z)=(q_j z+t_j)/p_j for j=0,1,2, with (p_j,q_j,t_j)
  respectively (16,9,0),(32,27,1),(64,81,5). For a word v write
  F_v=(Q_v z+tau_v)/P_v. For L>=1 and a context (b,f) of L past
  and L future blocks, let h=P_f Q_b and let r in [0,h) be the
  integer satisfying r=-tau_f Q_f^(-1) modulo P_f and
  r=tau_b P_b^(-1) modulo Q_b. These are its exact ordinary past
  and future cylinders. On a cyclic word, put M_i=P_(f_i)Q_(b_(i+1)).
  Then k_i=(p_i r_(i+1)-q_i r_i-t_i)/M_i is an integer in
  [-q_(i-L),p_(i+L)), and the ordinary recurrence for
  X_i=r_i+h_i n_i is equivalent to
  p_(i+L)n_(i+1)=q_(i-L)n_i-k_i. Its full-period P,Q and conductor
  D=P-Q equal the original ones; if its translation is T_L then
  tau-D r_0=h_0 T_L and gcd(D,T_L)=gcd(D,tau).
  Define G_L on all 2L-letter contexts by retaining an overlapping
  edge exactly when p_j r_next=q_j r+t_j for its central label j.
  Every G_L has no directed cycle except the all-zero base loop
  if and only if there is no nonbase positive ordinary 3x+1 cycle
  whose cyclic odd-exponent word lies in (22|122|1122)*.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T12:55:00Z
updated: 2026-10-30T13:05:27Z
---

# theory/g0_cycles/L13062_paired_window_lift_graphs

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13062_paired_window_lift_graphs/_proof|_proof]]: Exact image and input cylinders, overlap divisibility, conductor-preserving lifts, and the all-period finite-graph equivalence.

***

**Standing.** Author-recorded, tier 0. The representation theorem and
its equivalence are proved in [_proof.md](_proof.md). Uniform graph
acyclicity is not proved, and the paired branch remains open.

**Significance.** The graph keeps one specified integer on both ends
of every edge. The lift transform retains the entire conductor and
the denominator-one fixed point; it does not pay ordinary admission
by a change of coordinates.

The [[research/g0_cycles/paired_input_cylinders/window_lifts/_index|window-lift
argument uses this representation to formulate a uniform graph supplier]].
[[theory/g0_cycles/L13063_paired_window_graph_nilpotence/_index|L13063 proposes
a stronger path-length bound]], which remains open. The equivalence here
is a whole-branch reformulation, not a strictly weaker keystone.

**How to verify.** Read the proof and run the shared exact evidence:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/paired_input_cylinders/window_lifts/evidence/main.py
```

The [[research/g0_cycles/paired_input_cylinders/window_lifts/evidence/_index|evidence
account states the full-conductor tests, graph depths and controls]].
Finite graph checks do not verify uniform acyclicity.

## Roadmap

The representation theorem is complete at author standing. The linked
uniform graph supplier remains open; its induction must retain the
word-dependent forcing and the high lift digits.
