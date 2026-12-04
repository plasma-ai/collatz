---
name: theory/models_computation/annular_gluing/L9307_binary_macro_reserve_bounds
title: "Bounded reserve variation on binary expanding blocks"
desc: "Two native block maps have uniformly bounded normalized carry and total positive W variation despite arbitrarily long finite integral realizations."
tags: []
sources: []
id: L9307
statement: "Let M0=1101110 and M1=1110110 be shortcut parity blocks, with 1=odd. On any finite native concatenation from one positive odd integer m with an odd terminal state, the corresponding odd-valuation blocks are (1,2,1,1,2) and (1,1,2,1,2). Put alpha=128/243, x_t=2^A_t/3^t, E_t=x_t*n_t-m and W_t=x_t*(n_t-1). After h complete blocks, x_(5h)=alpha^h and (251/115)(1-alpha^h)<=E_(5h)<=(287/115)(1-alpha^h). Also x_(5h)(n_(5h)+1)<m+287/115 and the sum over t<5h of max(W_(t+1)-W_t,0) is at most (402/115)(1-alpha^h)<402/115. Every finite block word has a positive integer realizer with terminal residue 3 modulo 4, and every odd state inside either block exceeds its block source."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T14:00:00Z
updated: 2026-12-04T03:10:46Z
---

# Bounded reserve variation on binary expanding blocks

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9307_binary_macro_reserve_bounds/_proof|_proof]]: Complete author-recorded argument at the exact scope of the owning statement.

[[theory/models_computation/annular_gluing/L9307_binary_macro_reserve_bounds/evidence/_index|evidence/]]: Deterministic exact checks with their finite domain and limitations stated by the shared evidence owner.

***

The [proof](_proof.md) keeps one actual original within every word. Finite
realizers for different words or lengths are not successive renewals.
The uniform variation bound leaves a cost of at least five units per
block. It does not prove [[theory/models_computation/L9568_binary_macro_exclusion/_index|GE_bin]],
the exclusion of one positive integer following such blocks forever.

The bounds also supply the native finite-realizer family used in
[[theory/models_computation/annular_gluing/L9312_fixed_affine_exchange_payment/_index|the refutation of fixed-coefficient affine payment]].

## Roadmap

The finite identities and bounds are complete. The
[[research/models_computation/annular_gluing/coupled_payment/continuation_clock|continuation argument]] needs a separate
integer source clock, even on this restricted binary language.


## Standing and verification

Author-recorded, tier 0. No independent review or Lean warrant. From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L9307_binary_macro_reserve_bounds/evidence/main.py
```

The [[research/models_computation/annular_gluing/coupled_payment/evidence/_index|evidence specification]] states the exact
finite coverage. Tests of a supplier do not prove its uniform version.
