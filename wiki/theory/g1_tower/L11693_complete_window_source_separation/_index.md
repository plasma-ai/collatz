---
name: theory/g1_tower/L11693_complete_window_source_separation
desc: |
  Equal complete future windows force dyadic separation of distinct banks
  and give an exact primitive form in the unchanged original source.
tags: []
sources: []
id: L11693
statement: |
  Consider a positive integral 3x+1 chain of complete rows
  3^D_i u_i+A_i=2^k_i u_(i+1), with positive odd banks and odd
  positive A_i. Include the starting native depth in each window label.
  If the m-row labels at a<b agree and have clock M, then
  2^M divides u_a-u_b. If their full starting states differ, then
  2^M<=abs(u_a-u_b)<max(u_a,u_b). For N pairwise distinct starting
  states with banks at most U, N<=sum_w ceil(U/2^M(w)), the sum
  ranging over the distinct complete labels. Write P_i,K_i,C_i for
  the prefix identity 3^P_i u_0+C_i=2^K_i u_i. Then the integer
  form F(X)=3^P_a(2^(K_b-K_a)-3^(P_b-P_a))X
  +2^(K_b-K_a)C_a-C_b satisfies F(u_0)=2^K_b(u_a-u_b).
  Its full coefficient content is odd, so primitive division preserves
  the lower valuation K_b+M when the value is nonzero.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L11693_complete_window_source_separation

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11693_complete_window_source_separation/_proof|_proof]]: Exact subtraction, residue-class capacity, and original-source pullback.

***

The [proof](_proof.md) is elementary and author-recorded. No independent
review or formal verification is claimed. The finite tests in the
[[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/evidence/_index|shared exact evidence]]
check actual complete rows, primitive contents and control cycles.

This is a necessary arithmetic restriction, not a bound on the height of
the source form. Its first application is
[[theory/g1_tower/L11694_slow_phase_source_escape/_index|slow-phase source escape]].
The [[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/carry_extension|complete-carry extension]]
explains why equal multipliers alone do not give the stated precision.

The same divisibility holds for any odd multiplier. Positive ternary
arithmetic enters applications through the native labels and bank bounds;
this lemma by itself excludes neither a signed cycle nor a quinary orbit.

## Roadmap

The stated complete-window dyadic separation and primitive source form are closed at author standing (tier 0; no independent review or Lean formalization). Bounding the height of the source form and extending beyond small carry alphabets in [[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/carry_extension|the carry-extension analysis]] remain open.
