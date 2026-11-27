---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/evidence
desc: Rerunnable exact controls for full-prefix raw images, complete paid groups, rational normal gaps, tracking and approximation repairs.
tags: []
sources: []
created: 2026-10-27T13:27:35Z
updated: 2026-10-27T13:27:35Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/evidence

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/evidence/main.py|main.py]]: ...

***

From the repository root, run the local entry point with the repository's
Python environment:

    uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/evidence/main.py

The default is the full check. Adding --quick runs the algebra, compressed
clock groups, one tracking witness and one small rational gap only. It does
not certify the large-domain tables. Full reconstruction can take tens of
minutes, dominated by exact coefficient arithmetic at the largest normal cuts.
The quick domain is much smaller.

The code uses integer and rational arithmetic, including python-flint from
the retained environment. Floating logarithms are displays only; comparisons
deciding pass or fail use exact rationals. Local obligations use Checker,
remain active under Python optimization, and return nonzero on failure.
All output is disposable and written to the ignored output directory.
Required inputs are the word formulas and explicit finite domains below,
not saved output or a private source residue.

## Checked domains

- Eight actual-orbit controls: positive seeds 7,27,703,63728127 under
  multiplier three; seeds 5,17 under negative offset; and seeds 13,1 under
  multiplier five. Their complete affine recurrences, good-reset full gcd,
  exact value valuation and coordinate filters are checked. The seed-seven
  root is preserved.
- The raw-bank quotient calculation checks 1440 nonzero targets across
  3,5,9,21 rows. Five compressed arithmetic-ramp groups check prefix and
  straddler removal, parity disjointness and bounded length/depth ratio.
  Three cubic-depth counterword exits violate the one-run concentration
  threshold. These are combinatorial clock tests, not integer H1 realizations.
- Complete raw toll reconstruction on Thue–Morse, burst and slow-multiplier
  words checks three original-prefix identities and 2460 phase comparisons.
- Full raw/optimal comparisons at Thue–Morse anchors 12,20 and burst anchors
  4,8 retain least kernel clearing and exact valuation. The Thue–Morse anchor
  40 and burst anchor 16 have schedule/raw-bound checks only.
- Four rational-gap fixtures are empty prefix with depth/repetitions
  (4,8),(8,96), alternating 20-letter prefix with (4,16), and the whole
  128-letter seed-63728127 prefix plus even separator with (8,32).
  The coprime rational approximants, exact discrepancy orders, endpoint
  normal cuts, absence of interior normal cuts and full primitive lifts
  are reconstructed. Thirty-six further periodic forms use three full
  prefixes, depths 4,8,16 and repetitions 4,16,64,128.
- Eleven paid groups use the 128-letter prefix plus separator, tail anchor
  1 as source, ramp endpoints 2,3,5,8,12,20, and burst endpoints 2,3,5,8,12.
  They retain the prefix-expansion control and its later contraction repair.
- Ten slow-multiplier groups use depths 16+i and exact gaps
  floor(log2(3^(16+i)))-(16+i)-1, with empty or 128-letter-plus-separator
  prefix, source anchor 8 and endpoints 9,12,16,20,28. Four additional
  operators cross the rational gaps above. Each of these fourteen cases
  checks the whole source/correction operator and the exact bound
  C <= coupled bound <= 2^(-ceil(contained phase mass/32)).
  Phase mass includes only complete windows inside the block.
- The root diagnostic reconstructs all 224 normal cases at cuts
  20,24,...,320 on the three specified increment words. It verifies the
  exact tracking loss from even slope and the factor-two paired parity
  bound. The four periodic rational controls and the fifteen substituted
  positive-source controls have the scope stated in the limitations page.
- Explicit approximation tests reconstruct 48 two-track and 80 scalar forms.
  A separate direct parity-prefix lift checks all 128 forms' full primitive
  gcd, exact valuation and height. The four-run and twisted-series identities
  are checked on 100 blocks and 200 coefficients.

The portable helpers reuse the complete norm, source chart, saturation and
least-lift implementation under the neighboring guarded_blocks and
block_exchange evidence directories. They preserve the original source
through every call. The explicit approximation helpers use their own rational
construction and a distinct direct-bit verification leg.

## Scope of the evidence

The
[[theory/g1_tower/L3210_good_reset_primitive_image/_index|raw-gcd theorem]],
[[theory/g1_tower/L3211_complete_good_window_groups/_index|infinite group-selection theorem]]
and
[[theory/g1_tower/L3212_rational_stretch_normal_gap/_index|normal-gap theorem]]
rest on their written proofs. These finite checks test their implementations
and named counterexamples. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/_index|uniform coefficient estimate]]
is open even when all fourteen charged examples pass. No finite word is
asserted to have one infinite positive-integer realization, and no check
confers an independent verification tier.
