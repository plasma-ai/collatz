---
name: theory/g1_tower/L11046_positive_paired_cancellation
desc: "Two quadratic cancellations retain the complete source and every Hankel determinant of four associated entry families is positive on nonnegative real seeds."
tags: []
sources: []
id: L11046
statement: |
  Use the source and paired forcing of L11045, and put
  G_k=sum_(j>=k)qbar^[binom(j,2)-binom(k,2)]g_j in Q_2,
  T_k=G_k-g_k, Z_k=(U_k+B_k)^2-A_k^2, and
  W_j=(U_(2j)+B_(2j))(U_(2j+1)+B_(2j+1))+A_(2j)A_(2j+1).
  At the original source xi=-(35+c sum f_j)/27 in Z_2,
  Z_k(xi)=2t_k A_k T_k+T_k^2 and
  W_j(xi)=t_(2j)A_(2j)T_(2j+1)+t_(2j+1)A_(2j+1)T_(2j)
  +T_(2j)T_(2j+1). For each of the four entry sequences
  U_k(X), r^(-epsilon_k)U_k(X), Z_k(X), W_k(X), every finite
  Hankel matrix starting at a nonnegative index is positive definite
  for every real X>=0. Thus each determinant is a nonzero polynomial
  with no nonnegative real root.
status: proved
tier: 0
depends_on: ["L11045"]
created: 2026-10-28T23:02:30Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L11046_positive_paired_cancellation

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11046_positive_paired_cancellation/_proof|_proof]]: Complete author proof at the exact stated scope.

***

**Standing.** Author-recorded, tier 0. The complete
[[theory/g1_tower/L11046_positive_paired_cancellation/_proof|proof]] has no independent whole-statement review or formal warrant.

**Significance.** The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/_index|complete-source construction sketch]]
uses only the stated scope. The cofinal gain and arbitrary-H1 acquisition
problems remain open; no weaker-keystone classification is asserted.

**Integrality and controls.** The eventual integer consumer requires one
positive ordinary source, a nonzero value, the actual degree, full content
and full coefficient norm. A two-adic word or changing finite realizers do
not supply that source. The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/finite_prices|finite tests and controls]]
retain the source-seven zero and signed/quinary cycle checks at their scopes.

**How to verify.** Read the written proof and the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/evidence/_index|portable evidence scope]]. From the repository root run

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/evidence/main.py
```

Finite replay does not prove an all-order statement. The proposition above
is closed at author standing; the [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/specialization_gap|source-value,
content and original-height requirements]] remain open.

## Roadmap

The stated quadratic cancellations and Hankel positivity are closed at author standing (tier 0; no independent review or Lean formalization). Closing the source-value, content, and original-height obligations in [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/specialization_gap|the specialization-gap note]] and arbitrary-H1 acquisition in [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/_index|the complete-source sketch]] remains open.
