---
name: theory/g1_tower/L3475_complete_plateau_contacts/evidence
desc: Exact complete source sums, volume identities, guarded contact vectors and retained geometric-filter witnesses.
tags: []
sources: []
created: 2026-10-28T01:30:00Z
updated: 2026-10-28T01:31:09Z
---

# theory/g1_tower/L3475_complete_plateau_contacts/evidence

[[theory/g1_tower/L3475_complete_plateau_contacts/_index|..]]

[[theory/g1_tower/L3475_complete_plateau_contacts/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g1_tower/L3475_complete_plateau_contacts/evidence/main.py`.

The entry point checks ten complete plateau sums against the original
boundary recurrence and the parity/contact and finite volume formulas
through order 100. It reconstructs every primitive geometric filter for
A=1 through 16, checks its first remainder coefficient and every cancelled
coefficient, and verifies the polynomial cutoff for eventual negative gain.

The three JSON files under assets contain complete integer coefficient
pairs from the windows (n,m)=(8,32),(10,40),(16,80). They are exactly
Y^6(P_5,Q_5), Y^14(P_5,Q_5), Y^15(P_8,Q_8), up to sign. Every coefficient
and the paid norm are replayed from the defining formulas. These witnesses
require no particular reduction-algorithm output to verify.

The default also constructs saturated complete-plateau kernels at orders
1 through 4, verifies the guarded error, and reports full costs with only
odd content removed. Its returned negative gains are upper-bound witnesses,
not shortest-vector obstructions. --quick omits the geometric-witness replay
and uses contact orders 1 and 2 only. Expected runtime is under one minute.

All checks are author evidence. The infinite claims are established by
the written arguments; finite grids do not prove their asymptotics.
