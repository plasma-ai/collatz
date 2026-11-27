---
name: theory/g0_cycles/L8624_inverse_paired_r2_chain/evidence
desc: "Native ordinary families, complete inverse branching, low-debt cone faces and optional full finite crossing-seed censuses."
created: 2026-10-28T09:48:51Z
updated: 2026-10-28T09:48:51Z
---

# theory/g0_cycles/L8624_inverse_paired_r2_chain/evidence

[[theory/g0_cycles/L8624_inverse_paired_r2_chain/_index|..]]

[[theory/g0_cycles/L8624_inverse_paired_r2_chain/evidence/main.py|main.py]]: ...

***

The entry point uses the shared implementation under
`wiki/research/g0_cycles/nonone_returns/evidence/util/seed_checks.py`.
All inputs are explicit integer formulas or finite declared domains;
no discovery output is consumed. Checks remain active under `python -O`.

Default coverage is the 128 ordinary debt-drop lifts, the complete
mixed-mode witness, six signed or multiplier cycle controls, 544
parametric inverse stages, both rank-reset family components through
$r=32$, 47328 inverse cone faces, 19242 cylinder-pinch comparisons,
and the exact suffix threshold at length 210.

With `--extended`, it also exhausts four million components with
terminal half-gap $1\le n\le10^6$, and all 1397952 crossing seeds
through initial debt 18 in both directions. A component guard raises
an error; it never produces a successful exclusion from a partial
component. The first command is normally under a minute; the extended
command takes several minutes. The symbolic proofs on the owning pages
remain separate from these finite checks.
