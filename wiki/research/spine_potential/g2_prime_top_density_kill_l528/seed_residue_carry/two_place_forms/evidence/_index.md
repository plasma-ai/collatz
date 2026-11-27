---
name: research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/evidence
title: Exact finite checks for two-place forms
desc: Deterministic inputs regenerate formal and ordinary histories, binary relation banks, least finite seeds, a pole counterexample and signed/quinary controls.
tags: []
sources: []
created: 2026-10-28T13:51:21Z
updated: 2026-10-28T14:43:26Z
---

# Exact finite checks for two-place forms

[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/evidence/main.py|main.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/evidence/paired_suppliers.py|paired_suppliers.py]]: ...

***

This evidence belongs to the
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/_index|two-place form diagnostics]]
and the alternative
[[theory/g2_divergence/L4700_square_band_seed_irrationality/canonical_period|canonical whole-period argument]].
It checks declared finite identities and witnesses. The written arguments
supply their infinite conclusions; the tests supply neither a general H2
supplier nor GE_bin, and award no independent verification tier.

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/evidence/main.py
```

The default run checks the full domain, takes about two minutes, and fits
within 4 GiB. It has no quick mode. Inputs are literal witnesses and
deterministic constructors in `util/`. All obligations use the shared
Checker with exact integers or fractions and remain active under Python
`-O`. Logarithms label results only. Generated tables go to ignored
`output/results.json`; no cached result or private path is read.

## Declared domains

- `hankel.py` constructs 72 stages of each L4901 fixture and canonical
  L4902. It samples deep and shallow cuts at stages
  0,1,2,4,8,16,32,64, using determinant orders two and three at odd-clock
  strides 1,2,3,4,8,16,32,64 and order four through stride eight. It
  checks affine source dependence, denominator clearing, full original
  pullback, complete gcd removal and exact valuations.
- The ordinary controls use sources 1,3,27,21845,2^30,7291 and
  `2^13*9-5`, `2^25*9-5`, `2^49*9-5`. Each is followed to a cycle,
  then through 800 extra steps. This supplies the true future depth
  envelope at the selected pre-cycle pd anchors. At those anchors the
  inverse search exhausts at most seven odd steps, each halving exponent
  at most eight, and independently replays retained smaller-source
  witnesses with their full price. Signed cycles through 5 and 17 and
  1200 shortcut steps from quinary source 7 are separate controls.
- `stage_period.py` checks the canonical first mismatch, raw and
  primitive precision, determinant closure and explicit raw-height
  estimate at m=1,2,3,4,6,8,12. It tests the signed and quinary versions
  at m=1,4,8,12. Its exact split-minimum search covers every binary
  choice word at m=1,2,3,4,6,8,12, with direct enumeration cross-checks
  through R=9. Each minimizing word is replayed literally and its fixed
  positive source is followed to 1. The largest split domain has
  33,554,432 words, without simulating that many orbits.
- `macro_relations.py` exhausts all 10,920 binary words for m=1,...,6.
  It checks 52 larger declared samples at m=4,8,12,16,24,32,64:
  constant, alternating, Thue--Morse and three explicitly seeded
  generator sequences, plus the freshly recomputed minimizing words
  where available. It also checks 24 signed/quinary samples. Kernel
  relations, Cramer coefficient bounds, raw height bounds and primitive
  divisibility are exact. Positive-integer common roots are tested by
  coefficient signs, exact division and rank, not by numerical roots.
- `exceptions.py` checks the pole prefix 0100111, the abstract positive
  source 1 and its entire nullspace, the repaired cubic at depths
  8,9,11,20,40,80,128 for 3x+1,3x-1,5x+1, and the zero closure forms
  of the genuine signed cycles through 5 and 17.
  It also recomputes the two literal GE_bin block maps, their normalized
  deposits, and the signed/quinary control slopes. Those identities
  do not exclude an infinite ordinary GE_bin history.

The complete arbitrary-swap proof already held by L4700 uses its own
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/evidence/_index|boundary-valuation evidence]].
The alternative local tests here must not be reported as a new solution
of that family or as a substitute for its preceding-stage hypothesis.

## Fixed-source paired suppliers

The separate enrolled entry point `paired_suppliers.py` supports the
[paired predecessor and primitive-form account](../paired_suppliers.md).
Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/evidence/paired_suppliers.py
```

This full check takes about one second and fits within 4 GiB; it has no
quick mode. It uses exact integers, fractions and python-flint, with the
repository's optimization-safe Checker. The literal least-realizer
inputs at K=12,24,36 are in `util/paired_suppliers.py`; no minimization
claim is rechecked here. The same sources are replayed through their
paired prefixes and to their positive cycles. The declared anchors and
orders on the owning page give 24 banks and 95 primitive forms.
`util/weighted_kernel.py` verifies saturated integer kernels, exact
source-zero quotient identities, full-prefix pullbacks and primitive
content costs. Inverse searches use depths 12 and 2k+8, exponent bounds
1 through 8, and a 50,000-node cap; reaching that cap fails the declared
completion check. Every supplied paid witness is independently replayed,
including 18 inherited gain-9/8 predecessors. Signed sources 5 and 17
and 1,200 steps from quinary source 7 supply the control histories.

The program writes only ignored `output/paired_suppliers.json`. Its
finite nonvanishing and bounded negative searches supply no cofinal
ordinary-source theorem, and no verification tier is awarded.
