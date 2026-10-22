---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/paired_inverse_transport/evidence
desc: |
  Exact paired inverse identities, complete smaller-origin trajectories,
  signed-shadow controls, and full finite inverse searches with only a
  proved height prune. The universal obstruction has a separate proof.
tags: []
sources: []
created: 2026-10-21T16:14:29Z
updated: 2026-10-21T16:14:29Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/paired_inverse_transport/evidence

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/paired_inverse_transport/_index|..]]

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/paired_inverse_transport/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/paired_inverse_transport/evidence/main.py
```

Full and quick modes have identical deterministic coverage. The driver
uses exact integers and fractions, stdlib and `tools`, writes no files,
and normally finishes within a few seconds. All checks remain active
under `python -O`.

- Literal positive paths check `421` and `209` meeting at `101`,
  the negative intermediate gain, the insufficient separator at `105`,
  the separate `61,7` merger, and a dead three-multiple after an
  otherwise legal inverse. The greedy comparison checks all `0<=t<32`
  in its displayed affine family.
- All inverse words of lengths one through four, with exponents one
  through four and targets `1,3,11,59`, give 1,360 exact rational
  controls of the height inequality and positive subtractive remainder.
- At odd targets `1<=y<64` and odd counts zero through six, all
  inverse outputs below `65` are compared with direct forward
  simulation of every smaller odd origin. These 224 comparisons check
  the complete output sets and exponent words. The inverse search has
  no imposed exponent bound; only the proved lower bound
  `(2/3)^r(y+1)-1` ends its enumeration and prunes its branches.
- Every positive origin `1<=m<111` is followed to its first `1`,
  then its `{1,2}` cycle is checked. Failure to terminate within the
  fail-closed guard is an error. Those complete trajectories prove
  the absence of all five named half-neighbors at every time and
  recompute the minimum odd counts and clocks for `319` and `911`.
  The explicit path from `103` to `319` is also replayed backwards.
- The exceptional-shadow argument's four-step negative-companion
  controls are evaluated exactly. The entire inverse shadow tree with
  exponent excess at most `16` is generated, merging identical states
  and ignoring no legal transition. This finite check supplements the
  universal proof; no negative-orbit convergence theorem is assumed.
- For each `J=0,...,5`, set `d=2J+4`. For second-run depths
  `D=2,4,8`, construct the stated CRT family with its least positive
  permitted `u` and with `u+3*2^(D+3)`. Test the distinct cuts in
  `{0,min(1,D-2),D-2}`. This gives 84 cut controls, all with the
  original prefix above its three-divisible seed and a literal local
  merger. For each cut every count from zero through `d+s+J` is
  searched with all legal exponents: 1,170 complete inverse trees.

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/paired_inverse_transport/separator_obstruction|uniform
separator obstruction]] rests on its written argument, not on these
finite controls. The tests provide no divergent witness, fixed-orbit
supplier, standing promotion, or SAT/CARRY exclusion.
