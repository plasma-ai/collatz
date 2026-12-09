---
name: theory/g0_cycles/L1060_signed_block_and_motif_calibration
desc: "Odd signed residuals on the extended rotation/block-quotient list cover all nontrivial one- and two-block words and every repeated-motif word."
tags: []
sources: []
id: L1060
statement: |
  For a positive odd-step word w with full conductor Delta>0,
  form its rotation values x_j=rho_j/Delta and block quotients
  a_i=(x_(s_i)+1)/2^(k_i). Suppose either w has at most two
  odd/even blocks, or w=V^p 1^q with V=(1^(h-1),3), h,p>=1
  and q>=0. Unless w is a power of (2), there is an odd set
  of distinct entries in the extended coordinate list, with
  coefficients in {-1,1}, whose sum R satisfies 0<abs(R)<1.
  At most five entries suffice in the one/two-block case, and
  at most three in the motif case. Delta*R is an odd integer,
  so full conductor divisibility is impossible. The proof uses
  L328's qualified published logarithm estimate for effective
  tails and exact finite remainders: 132 oriented two-block
  splits and 2394 motif cells. It does not establish coverage
  using the rotation coordinates alone or for arbitrary words.
status: proved
tier: 0
depends_on: [L328]
created: 2026-10-24T18:42:40Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L1060_signed_block_and_motif_calibration

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1060_signed_block_and_motif_calibration/_proof|_proof]]: Effective signed-residual calibration with explicit small-block and motif remainder certificates.

[[theory/g0_cycles/L1060_signed_block_and_motif_calibration/evidence/_index|evidence/]]: Complete finite small-block and motif remainders, exact signed witnesses, tail comparisons, and controls.

***

The [proof](_proof.md) calibrates the signed-residual mechanism. It uses
the small-block tail inequalities also appearing in
[[theory/g0_cycles/L1050_small_block_divisor_certificate/_index|L1050]],
then closes the remainder by explicit odd signed sums. For the family of
[[theory/g0_cycles/L1051_repeated_motif_divisor_exclusion/_index|L1051]],
a block quotient suffices except for three stated words, each with a
three-term residual. These are alternate certificates on known excluded
families, not new uniform cycle exclusion.

**Standing.** Author-recorded proof, tier 0. The sole external input is
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's explicit
two-logarithm estimate]], retaining its published-source qualification:
the corpus verifies the normalization, while Rhin's Proposition is
consumed as published and its proof is not re-derived here. No unrefereed
revision is used. The finite remainders are part of the stated proof.

**Evidence.** From the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1060_signed_block_and_motif_calibration/evidence/main.py
```

The selector and exact bounds use the word and its coordinate numerators;
they do not test gcds or reduced-denominator residues. The unbounded-word
supplier in the
[[research/g0_cycles/uniform_gcd_cycle_exclusion/signed_carry_residuals|whole-target
sketch]] remains open.

## Roadmap

The stated calibration on one-block, two-block, and repeated-motif words is closed at author standing (tier 0, inheriting L328's published-source qualification; no independent review or Lean formalization). Supplying odd signed residuals for unrestricted words in [[research/g0_cycles/uniform_gcd_cycle_exclusion/signed_carry_residuals|the whole-target sketch]] remains open.
