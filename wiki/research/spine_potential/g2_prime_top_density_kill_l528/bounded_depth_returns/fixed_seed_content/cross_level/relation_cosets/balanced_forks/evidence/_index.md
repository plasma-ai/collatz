---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/evidence
title: Exact phase and balanced-fork evidence
desc: |
  Reconstructs phase expansions, split ideals, complete two-failure pairs, bounded mixtures and signed/quinary controls from retained inputs.
tags: []
sources: []
created: 2026-10-26T22:00:00Z
updated: 2026-12-04T04:00:12Z
---

# Exact phase and balanced-fork evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/evidence/main.py|main.py]]: ...

***

Run the complete evidence from the repository root:

    uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/evidence/main.py

The same command with `python -O` retains every obligation. The full
replay passes in that mode. It uses exact Python integers, fractions,
and SymPy integer matrices and polynomials, one CPU thread, less than
4 GiB and normally less than fifteen minutes. No Lean or downloaded
input is needed.

The entry point uses the shared `Checker` and runs the helpers
sequentially, failing immediately on a worker's nonzero exit. Their
checks use explicit `require` calls and remain active under optimization.
JSON and logs are written only to ignored `output/`. Successful cached
output is never accepted as evidence.

## Inputs and mathematical coverage

The phase fixtures are the retained files
`cross_level/evidence/assets/crosslevel_slow.json` and
`cross_level/evidence/assets/crosslevel_distinct.json`, relative to
the fixed-seed-content research directory. Their selectors are
reconstructed by the existing fixed-seed evidence helpers. Other
inputs are explicit seeds, cut tuples and deterministic bounded
enumerations in this directory's `util/` programs. All dependencies
are retained in the corpus and resolved relative to the entry point.

| Helper | Exact coverage |
| --- | --- |
| `phase_and_split.py` | 150 phase expansions; all 15,876 pairs of nonempty words of length at most six; eleven split banks and 295 genuine representatives; singleton polynomial and rational-consumer counterexamples |
| `coupled_shifts.py` | Shared-coefficient joint images and polynomial determinants on the four specified original banks |
| `branch_balance.py` | Nine zero-branch-mass reconstructions, including original-prefix pair comparisons |
| `pair_dominance.py` | Deterministic search stopping at the first pair-dominance counterexample for each of sources 28 and 704 |
| `deflated_eliminants.py` | 96 shift choices on six banks, including six polynomial zeros and eight source-root deflations |
| `genuine_controls.py` | Formal-initial source-4092 control and small-local identifications of deflated factors |
| `balanced_shifts.py` | 15,000 globally-pd four-cut banks; 7187 with distinct nonzero signed exponent differences; full two-row content restrictions |
| `pd_forks.py` | 23,367 consecutive pd transitions on sources 2 through 1001; 8321 canonical banks on seven sources; 1572 identical depth-padded representations |
| `bounded_mixtures.py` | Seven deterministically selected canonical banks, every coprime raw-row coefficient pair of l1 norm at most 32 up to common sign |
| `map_controls.py` | All-prefix local identifications for those mixtures, the signed cycle, and finite signed/quinary two-failure identities |

The complete globally-pd checks follow each finite source into its
repeated $2,3$ cycle, whose infinite continuation is explicit. The
signed/quinary fork checks make no global-pd claim for those banks.

These are finite algebra and counterexample checks. The formal-series
theorem [[theory/g2_divergence/L4313_phase_eliminant_contact/_index|L4313]],
the image-ideal theorem [[theory/g2_divergence/L4314_balanced_split_image/_index|L4314]],
the infinite conditional occurrence theorem
[[theory/g2_divergence/L4315_cofinal_genuine_pd_forks/_index|L4315]],
and the two-failure identity
[[theory/g2_divergence/L4316_two_failure_fork_precision/_index|L4316]]
have their written proofs on the respective cards. No number of
finite convergent controls proves divergence exclusion or supplies
the missing moving-bank primitive-height bound. All standing is
author-recorded, not independently verified.

`util/README.md` describes the files in `util/`.
