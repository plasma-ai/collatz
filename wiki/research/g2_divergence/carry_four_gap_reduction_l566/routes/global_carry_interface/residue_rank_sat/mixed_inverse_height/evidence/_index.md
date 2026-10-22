---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/mixed_inverse_height/evidence
desc: |
  Exact positive inverse blocks, eighteen valuation-preserving lifts,
  four convergent replenishments and bounded mixed-height controls.
  Mutations test the prime-139 return and positive input boundary.
tags: []
sources: []
created: 2026-10-21T22:03:33Z
updated: 2026-10-21T22:03:33Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/mixed_inverse_height/evidence

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/mixed_inverse_height/_index|..]]

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/mixed_inverse_height/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/mixed_inverse_height/evidence/main.py
```

The exact inputs in `assets/controls.json` specify three constructions.
The first uses valuations at two, three, five and seven. The second
includes the polynomial `139x+3767`, which vanishes at the first
rational fixed point and forces a different block. The third includes
the prime 139, where that first fixed point is not integral: the
affine permutation must be returned 139 times. This checks the two
different local constructions in the proof, rather than treating
every prime as a neighborhood of the rational fixed point.

At each construction the checker builds one compatible progression
and chooses representatives at six consecutive binary lengths. It
replays all actual shortcut steps, their parities, positivity and
every depth guard, including the endpoint. It checks that the full
valuation/residue datum is fixed on both ends and that the binary
length grows by the declared positive amount. The prime-139 mutation
omits one return and must change that residue. Changing the initial
low bit must break the declared actual word.

Further controls check every valid inverse block at B=1,...,5 and
capped endpoints 1,...,128, the explicit two-valuation construction,
and four renewal words at r=1,...,4. Their endpoints are checked to
be exact powers of two; their halving tails are supplied by that
elementary fact and are not traversed in the driver. The uniform
height bound is tested at B=2,...,5 and starts 1,...,512, for at most
twelve blocks and three nonmaximal blocks, stopping at one or the
first cap exit. No uncompleted prefix is declared a convergent orbit.

The sign control uses the positive 3x-1 cycle `(5,7,10)` with
`v_2(x-1)=(2,1,0)` under negation. Its `v_2(x+1)` values are
`(1,3,0)`. Negative starts are rejected by the positive-word replay.

All arithmetic is integral or rational. Dependencies are the standard
library and `tools`; no solver, external certificate, private path or
saved success output is required. Full and quick scopes are identical,
the driver writes no files, and the expected runtime is a few seconds.
It exits nonzero on failure, including under optimized Python.
The uniform finite-valuation obstruction and the height theorem are
the written arguments; this finite evidence establishes no all-B
divergence exclusion and confers no independent tier.
