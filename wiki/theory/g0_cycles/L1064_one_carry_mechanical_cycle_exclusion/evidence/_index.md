---
name: theory/g0_cycles/L1064_one_carry_mechanical_cycle_exclusion/evidence
desc: "Exact effective-tail comparisons, exhaustive finite one-carry remainder, sparse norm identities, and integer map controls."
tags: []
sources: []
created: 2026-10-24T18:20:00Z
updated: 2026-10-24T18:21:39Z
---

# theory/g0_cycles/L1064_one_carry_mechanical_cycle_exclusion/evidence

[[theory/g0_cycles/L1064_one_carry_mechanical_cycle_exclusion/_index|..]]

[[theory/g0_cycles/L1064_one_carry_mechanical_cycle_exclusion/evidence/main.py|main.py]]: ...

***

Run `main.py` from the repository root with `uv run --no-sync python`.
All inputs are generated in that file from the displayed theorem's
parameters. It uses exact integers, fractions, and fraction-free
determinants; expected runtime is a few seconds.

The executable finite remainder is part of the proof: it checks every
admissible interior carry in the 305 coprime first-positive cells with
$2\le K<500$, exactly 89423 words. The proof excludes every other
cell and length. The driver checks the two cutoff comparisons, the
energy constant, direct modified-word numerator identities, sparse
polynomial compression and sample exact norms. All required integer
controls are reconstructed, including the norm 9 exceeding the
conductor 3 for the $5x+1$ cycle through 17.

The transcendence input is L328 with its published-source qualification;
the evidence does not purport to re-prove it. These are author checks,
not an independent verification record.
