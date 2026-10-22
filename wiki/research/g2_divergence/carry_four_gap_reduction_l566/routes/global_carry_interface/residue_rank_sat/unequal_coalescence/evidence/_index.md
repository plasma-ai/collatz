---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/unequal_coalescence/evidence
desc: |
  Complete smaller-start forward forests certify three endpoint
  obstructions at every horizon. Modular and actual-word controls
  check positive cone lifting, long capped blocks and carry boundaries.
tags: []
sources: []
created: 2026-10-21T20:38:45Z
updated: 2026-10-21T20:38:45Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/unequal_coalescence/evidence

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/unequal_coalescence/_index|..]]

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/unequal_coalescence/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/unequal_coalescence/evidence/main.py
```

The retained exact inputs are `assets/controls.json`. The driver
checks all smaller positive starts for the three specified endpoint
pairs. Their complete stopping counts are:

| n,y | Starts reaching one | Starts exiting the cap | Maximum path vertices | Maximum visited value |
| --- | --- | --- | --- | --- |
| 2043,2299 | 469 | 1573 | 50 | 5012 |
| 59,67 | 36 | 22 | 19 | 116 |
| 7163,7651 | 1143 | 6019 | 55 | 18944 |

Every start `1<=m<n` is included. Its literal path reaches one or
a forbidden value without encountering y. The subsequent `{1,2}`
cycle misses every y, and the first forbidden value ends any capped
path. This is why these finite forests exclude arbitrary horizons
for their particular endpoints. An unfinished path causes failure;
a length cutoff is never reported as absence. The driver also
replays each displayed prefix and checks that the starts 59 and
7163 have complete capped futures reaching one, while 2043 exits.
The endpoint five is a positive detection control: a smaller
capped ancestor exists and must be found.

For the power control, the input records r=1,e=6,j=36 and
`S=6438065019674566696797594902310393`. Exponent lifting and
modular exponentiation check `2^(S+6)=35 mod 9^36`. Only this
congruence and the gain inequality are checked computationally;
the driver neither constructs `2^S` nor traverses that enormous
orbit. The owning page's proof gives the positive-word consequence.
Shifting S by one breaks the congruence and is a negative control.
L964's separate driver reconstructs twelve moderate integer
coalescences and replays their complete paths.

The fixed-endpoint criterion is checked on B=2,3,4, every allowed
`1<=y<=128`, block counts `2<=k<=4` and tail lengths `0<=e<=20`.
Exactly 29,3,4 integral candidates occur at the respective caps.
All 36 are replayed as actual positive capped words, without an
extra binary congruence on y. Exact multiplication checks the
strict size boundary at thresholds m and m+1, and the uniform
height bound at threshold m+1. This finite domain tests the
algebra and lifting; it proves no orbit-arrival statement.

The remaining finite controls are the actual `110` families at
S=8 and r=1,...,32, and both constant continuations of lengths
1,...,64 from the carry-one state, each extended by an input one
and followed by the complete output carry. The sign control uses
`v_2(x-1)` on the positive `3x-1` cycle 5,7,10; its `v_2(x+1)`
values are 1,3,0. The corresponding negative `+1` cycle is rejected
by the positive-start guard.

These are author checks using exact integers, the standard library
and `tools`. Full and quick modes have identical scope, run in a
few seconds and write no files. Failures remain nonzero under
`python -O`. The analytic local-coupling and terminal-spacer
obstructions rest on their written proofs, not these finite
controls. No divergent positive orbit is constructed or excluded.
