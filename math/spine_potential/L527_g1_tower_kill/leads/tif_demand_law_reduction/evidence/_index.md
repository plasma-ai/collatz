---
name: spine_potential/L527_g1_tower_kill/leads/tif_demand_law_reduction/evidence
desc: |
  Three independent legs for the identification and the L614
  obstruction, every verdict-determining comparison exact integer
  (cross-multiplied counts, no float verdicts): the primary cylinder driver (unique lift at every
  hop of three word families to 4,096 hops, closed cylinder formula,
  affine iterate identity, both signs of the affine-square bridge,
  two-zero factor families at K = 261/300/512, the R_512 witness,
  seven firing mutation classes); a direct 2-adic series audit with
  raw T replay and no lift/carry code; and a third implementation
  from the corpus pages' own word rules, finding every representative
  by running T and reading parities. Exit 0 = green. Beside them, the
  standalone c4_cutoff.py certifies the sharpened K >= 193
  complexity-x-height line in exact integers.
tags: []
sources: []
created: 2026-07-30T18:45:00Z
updated: 2026-07-30T18:45:00Z
---

# spine_potential/L527_g1_tower_kill/leads/tif_demand_law_reduction/evidence

[[spine_potential/L527_g1_tower_kill/leads/tif_demand_law_reduction/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/tif_demand_law_reduction/evidence/c4_cutoff.py|c4_cutoff.py]]: ...

[[spine_potential/L527_g1_tower_kill/leads/tif_demand_law_reduction/evidence/main.py|main.py]]: ...

***

`main.py` runs the three legs in order and exits nonzero if any leg fails
(expected runtime ~40 s):

```sh
python main.py
```

1. `util/trajectory_checks.py` — the primary driver: three word families
   (L614 saturation, AP ramp `w_{1,2,1}`, near-critical greedy) to 4,096
   hops; at every hop exactly one of the two candidate lifts continues the
   parity prefix; agreement with `R_N = [−C_N 3^{−O_N}]_{2^N}`; the affine
   iterate identity `2^N x_N = 3^{O_N} r + C_N`; both signs of the
   affine-square bridge with conductor lift invariance; the two-zero factor
   families and the exact floor/ceiling arithmetic of the `K ≥ 261` leg; the
   `R_512 > 2^{511}` witness. Seven mutation classes must fire (wrong-sign
   carry, dropped parity clause, off-by-one lift, and kin), or the leg exits
   nonzero. Writes `output/report.json` and `output/summary.tsv`.
2. `util/independent_audit.py` — no lift or carry recurrence: evaluates the
   2-adic series `−Σ_{ω_k=1} 2^k 3^{−O_{k+1}} (mod 2^N)` directly, replays
   `T` raw from the resulting residue, tests the all-even, all-odd, and
   `1↔2` boundary words, and cross-reads leg 1's report. Includes a firing
   sign mutation.
3. `util/direct_t_replay_check.py` — built from the corpus pages' own word
   rules (L614's statement, the ramp lead's `1^{2ai+b}0^g`, the transfer
   page's transcription of `floor_forced_word_law`'s threshold), finding
   every cylinder representative by running `T` and reading parities; pins
   leg 1's word generators letter-for-letter and re-derives the same
   `R_512`.

The three legs share no generator or cylinder code path. Every number the
lead states is printed or written to `output/` by these drivers; nothing is
carried from a committed output. (Legs 1–2 are filed byte-identical to the
audited originals up to a scrubbed docstring line; leg 3's only content
change is taking its cross-read report path as an argument.)

Beside the three legs, `c4_cutoff.py` is a standalone stdlib certificate
for the sharpened complexity-x-height cutoff (run: `python c4_cutoff.py`;
prints `CHECKS=10 FAILURES=0`, exit 0 = green): the `K = 193` two-zero
rectangle count (2,576, pair-unique, every pattern a factor of the word),
the analytic cutoff pair (`K²/144 − K/3 > K` fails at 192, holds at 193),
`R_512` recomputed from the carry series `C_{k+1} = 3^{ω_k}C_k + ω_k2^k`
with a raw-`T` replay of all 512 letters and the affine iterate identity,
and `2^{192} + 1 < R_512`. It shares no code with the legs and writes no
output.
