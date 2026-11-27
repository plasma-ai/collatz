---
name: theory/spine_potential/paid_excursion/L8994_residue_coefficient_maximal_bound
desc: "Exact mean-one coefficient martingale gives a finite residue maximal bound, not a pointwise estimate."
tags: []
sources: []
id: L8994
statement: |
  For every integer H>=0 and real R>0, among residues m modulo 2^H,
  #{m:max_(0<=u<=H) 3^(o_u(m))/2^u >= R} <= 2^H/R.
  Here o_u(m) is the odd count of the first u native shortcut-three letters.
  Inside a residue cylinder modulo 2^j, 0<=j<=H, the corresponding bound
  for max_(j<=u<=H) lambda_u/lambda_j is 2^(H-j)/R.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T04:56:08Z
updated: 2026-10-28T04:56:08Z
---

# theory/spine_potential/paid_excursion/L8994_residue_coefficient_maximal_bound

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L8994_residue_coefficient_maximal_bound/_proof|_proof]]: Proof of L8994.

***

The statement is about a uniform finite residue law.
It supplies no bound for one ordinary source at all horizons. The
[[research/spine_potential/paid_excursion/distribution_tests|pointwise countermodels]] identify the native
arithmetic information that the martingale average alone does not retain.

## Verification

Author-recorded proof; no independent verification tier is asserted. Read [the complete argument](_proof.md). The [[research/spine_potential/paid_excursion/evidence/_index|shared exact evidence]]
checks the stated finite witnesses and controls; finite checks do not
replace the proof. From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/evidence/main.py --quick`.
This mode runs all retained witness and repetition checks, while reducing the
separate small-source and symbolic-source scans.

## Roadmap

The stated proposition has no open proof obligation at author standing. The [[research/spine_potential/paid_excursion/_index|whole-target sketch]] keeps the
unproved bound for one unchanged positive original separate from this result.
