---
name: g2_divergence/div/L546_gap_forced_cheapness_floor/evidence
desc: |
  Fresh exact checks for L546: exhaustive returned down-windows
  through level 17 (--full: through level 23), the transfer and
  carry-capacity bounds, the master inequality, the gap floor and
  cheapness contrapositive, exact coefficient certificates, the
  excess identity with its run-mass criterion and geometric/dip
  floors, and a sharpness probe. Exit 0 = green.
tags: []
sources: []
created: 2026-07-26T00:00:00Z
updated: 2026-07-27T15:17:28Z
---

# g2_divergence/div/L546_gap_forced_cheapness_floor/evidence

[[g2_divergence/div/L546_gap_forced_cheapness_floor/_index|..]]

[[g2_divergence/div/L546_gap_forced_cheapness_floor/evidence/main.py|main.py]]:
exhaustive exact census of returned down-windows with per-window checks of
every displayed inequality and identity, the certified coefficient bracket,
the corridor-slope comparisons under both live entrance constants, and the
above-floor/antecedent population split.

[[g2_divergence/div/L546_gap_forced_cheapness_floor/evidence/verify/_index|verify/]]: Independent second-route attack on the complete L546 returned-window row.

***

`main.py` is deterministic and uses Python exact integer and `Fraction`
arithmetic through the shared `tools` evidence harness; `util/excess_identity.py`
holds the clause (d)/(e)/(f) checks and both gap-floor computations.  The
default run exhausts every returned down-window at levels \(1\le j\le17\)
(17,791 windows) and checks the transfer identity, trailing-valuation
inequalities, carry capacity, master inequality, gap floor, cheapness
contrapositive, excess identity, pointwise pin, run-mass criterion, and
geometric floors on each, plus the two integer-power certificates and both
corridor-slope ratios.

```sh
python evidence/main.py --quick
python evidence/main.py
python evidence/main.py --full
```

`--quick` truncates the census at level 14; `--full` extends it through
level 23 (1,134,923 windows: antecedent emptiness, the global excess
maximum, and the fences' total count; no per-window clause checks there).
The default run finishes in seconds; `--full` in a few minutes on one
worker.  The \(D\ge2\) antecedent has no member anywhere in the censused
range, and the leg prints that count explicitly: the conditional clauses
are exercised by their unconditional parts only, exactly as the claim's
fences disclose.  Exit 0 means every stated finite check passes; it is not
an independent verification of the proof.  The executable, not a saved
transcript, is the evidence.
