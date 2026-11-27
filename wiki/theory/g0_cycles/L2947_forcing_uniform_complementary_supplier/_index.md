---
name: theory/g0_cycles/L2947_forcing_uniform_complementary_supplier
desc: "A primitive nine-letter positive integer source has no admitted target on its entire complementary composition face."
tags: []
sources: []
id: L2947
statement: |
  For every primitive mixed binary word e of length K and sum A with
  D=2^A-3^K>0, and every positive odd integer b for which
  3x_i+b=2^e_i x_(i+1) has a positive odd integer cyclic solution,
  there exists a positive integer word f of the same length K and
  sum A, with f_i=1 at every old source-two position, such that
  3y_i+b=2^f_i y_(i+1) has a positive integer cyclic solution.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T14:49:34Z
---

# theory/g0_cycles/L2947_forcing_uniform_complementary_supplier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2947_forcing_uniform_complementary_supplier/_refutation|_refutation]]: All 28 complementary compositions miss the full source admission residue; freeing one old exit supplies an exact repair.

***

**Standing.** Refuted as stated, author tier 0. The refuting forcing is 2617, so the ordinary forcing-one assertion and L526 remain open.

Read [_refutation.md](_refutation.md) for the complete author argument.
The [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/cyclic_filters/_index|cyclic-filter route]] states how this result is
used, its finite tests, and the unresolved ordinary-source selection step.

**How to verify.** From the repository root run `uv run --no-sync python -O wiki/research/g0_cycles/ordinary_cycle_surgery/source_profiles/cyclic_filters/evidence/main.py`.
The entry point checks the declared finite inputs and controls. The general
statement is justified by the written algebra, not by the finite replay.

## Roadmap

The stated result is complete at author standing. Ordinary full-determinant
selection and coverage of arbitrary nonbinary least sources remain open.
