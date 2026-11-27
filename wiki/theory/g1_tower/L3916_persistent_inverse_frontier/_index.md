---
name: theory/g1_tower/L3916_persistent_inverse_frontier
desc: A saved inverse boundary under an increasing original-path envelope eventually includes every existing common-future source.
tags: []
sources: []
id: L3916
statement: |
  Fix a positive integer n for shortcut 3x+1 and write x_t=T^t(n).
  Let H_t be nondecreasing positive integers tending to infinity with
  H_t>=max_{0<=j<=t} x_j. Let V_t be the positive sources having a
  finite literal path to x_t whose every vertex is at most H_t.
  Then each V_t is finite, V_t is contained in V_(t+1), and their union
  consists exactly of all positive sources with a common future with n.
  Exhausting every inverse edge inside the current bound, saving every
  child above it, and seeding each new original endpoint enumerates V_t
  exactly. The same union equality holds along any cofinal subsequence
  of original times. In particular, for a divergent original orbit the
  envelope H_t=8*max_{0<=j<=t} x_j eventually includes every smaller
  source merger that exists.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T04:10:31Z
updated: 2026-10-28T04:10:31Z
---

# theory/g1_tower/L3916_persistent_inverse_frontier

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3916_persistent_inverse_frontier/_proof|_proof]]: Nested finite inverse closures retain every cut edge and eventually contain any fixed existing merger.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is elementary
and complete but not independently reviewed or formally verified.

Completeness here is conditional on the existence of the head being
enumerated. It supplies neither a smaller head nor a bound on its first
admission. It is valid for an arbitrary fixed ordinary source under the
stated unbounded-envelope hypothesis, not only for H1.

The [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/mixed_completion/persistent_frontier/_index|source-descent research]] uses the construction to
preserve all unresolved branches and exact original prices.
[[theory/g1_tower/L3915_deep_window_excursion_cutoff/_index|L3915 shows why deleting the boundary at a fixed eightfold ceiling is incomplete]].
That finite example is a test, not a premise of this theorem.

## How to verify

The [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/mixed_completion/persistent_frontier/evidence/_index|shared exact evidence]] compares persistent
state sets with fresh complete endpoint graphs, resumes a saved high
excursion, and replays complete incoming words at their original prices.
These tests exercise the construction; the unbounded conclusion uses the
written proof.

## Roadmap

The representation and its conditional fairness are closed at author
standing. Proving that H1 forces a new integral head below the same
original source remains open.
