---
name: theory/g2_divergence/L4893_signed_lag_mass_decomposition/evidence
title: "Exact signed-mass and preparation evidence"
desc: "Recompute finite identities, complete ordinary controls, preparation minima and every retained original lift."
tags: []
sources: []
created: 2026-10-28T12:30:00Z
updated: 2026-10-28T13:04:14Z
---

# Exact signed-mass and preparation evidence

[[theory/g2_divergence/L4893_signed_lag_mass_decomposition/_index|..]]

[[theory/g2_divergence/L4893_signed_lag_mass_decomposition/evidence/main.py|main.py]]: ...

***

From the repository root run:

    uv run --no-sync python -O wiki/theory/g2_divergence/L4893_signed_lag_mass_decomposition/evidence/main.py

The entry point uses tools.Checker. All arithmetic is integral or exact
rational, and explicit failure checks remain active under -O. No files
are written. The five retained assets are exact witnesses and expected
finite outputs, each compared with a fresh computation. Later checks
read the preceding assets only after the same entry point recomputes
their contents; any discrepancy makes the whole entry point fail.

The helpers use the arithmetic helper and controller table under
L4887_bounded_lag_formal_carry_controls/evidence/, and the accepted
blocks, ordinary control and length-thirty extension under
L4890_coupled_quiet_burst_blocks/evidence/assets/. Paths resolve from
the repository tree. No private artifact is required.

- assets/attack_checks.json records exact lag recurrences and finite
  sums, a4096-block formal feedback replay, the fast merged control,
  five complete ordinary histories,49 burst masses, excursion signs
  and39 binary-truncation identities.
- assets/preparation_mass.json retains literal selected words through
  burst length28, every exact minimum at its fixed start, search
  coverage and22 positive least-original extension lifts.
- assets/repair_checks.json retains the847-bit ordinary n and h,
  initial padding, complete pair length, all23 full-future cut depths
  and exact native3x-1 cycle potentials.
- assets/normalized_selection_20.json and
  assets/normalized_selection_28.json retain the complete finite
  normalized-objective searches, terminal candidates, selected literal
  words, multiplier fractions, source prices and disagreement with the
  fixed ordinary control.

Search deduplication is proved at its finite objective in controls.md.
The state ceilings are explicit failures, never certificates of
nonexistence. The selected starting states are fixed by earlier
choices; the search makes no global optimality assertion over those
earlier choices. Largest-odd-count dominance is valid for the carry
objective but not for a joint original-price objective.

The prose proves the infinite identity under its stated completion
premises. No finite replay establishes an infinite ordinary H1/H2
pair, zero-defect selection, original stabilization or L528. The
formal and convergent ordinary controls keep their separate scopes.
