---
name: theory/g0_cycles/L2131_nonnegative_carry_sufficiency
desc: "An occupied ordinary forcing-5063 strip has one target lift, and that target exceeds the maximum source coordinate at six phases."
tags: []
sources: []
id: L2131
statement: |
  For every positive odd d and primitive positive ordinary 3x+d source
  of length 2t and total 2a with 3^t<2^a<4^t and nonconstant absolute
  half-height H, suppose its normalized strip admits a closed q with
  0<=q_i<=H_i, v_i=alpha_i+q_(i+1)-q_i>=1, and an ordinary literal
  forcing-d target y. Then some such ordinary target has normalized
  values R_i=2^q_i*y_i<=max(P_i,Q_i) at every phase, equivalently
  has all cyclic carries k_i=max(P_i,Q_i)-R_i nonnegative.
status: refuted
tier: 0
depends_on: [L2130]
created: 2026-10-27T03:11:31Z
updated: 2026-10-27T03:11:31Z
---

# theory/g0_cycles/L2131_nonnegative_carry_sufficiency

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2131_nonnegative_carry_sufficiency/_refutation|_refutation]]: A complete 4-by-4-by-3 residue calculation isolates the sole integral target and its six negative carries.

***

The [refutation](_refutation.md) gives a primitive ordinary source
and reduces all 48 admissible lifts to a three-block residue table.
Only one is integral; six of its seven carries are negative.

**Dependency role.** [[theory/g0_cycles/L2130_signed_cyclic_carry_identity/_index|L2130]]
identifies target integrality with the complete carry congruence and
keeps the full allowable interval for a negative carry.

**Standing.** Author-recorded refutation, tier 0, at general positive
odd forcing. The source uses forcing 5063. Neither the unit-source
specialization nor the original scoped selector is refuted.

From the repository root, the exact witness checks run with

```sh
uv run --no-sync python wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/evidence/main.py
```

## Roadmap

The stated general-forcing restriction is refuted. Retain signed
cyclic carries in the
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/_index|full selection argument]];
any unit-specific bound on those carries remains a separate theorem
to prove.
