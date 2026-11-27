---
name: theory/g1_tower/L3349_weighted_pade_h1_reduction/evidence
desc: Exact specialized Pade contact, weighted primitive minima and distinct-positive-orbit source bounds, including finite integer-root controls.
tags: []
sources: []
created: 2026-10-27T03:05:00Z
updated: 2026-10-27T03:12:36Z
---

# theory/g1_tower/L3349_weighted_pade_h1_reduction/evidence

[[theory/g1_tower/L3349_weighted_pade_h1_reduction/_index|..]]

[[theory/g1_tower/L3349_weighted_pade_h1_reduction/evidence/main.py|main.py]]: ...

***

The driver reuses the explicit quotient implementation retained with
L3348, with a distinct specialized cancellation matrix and the exact
weights 2^l a^(n-l). It also recomputes the positive normalization
identity along finite injective orbit prefixes. The complete contact
coefficient and its odd part are checked, without factoring it.

These finite cases test the reduction and its controls. They do not
prove the cofinal upper estimate required by L527.
