---
name: theory/spine_potential/paid_excursion/L8997_original_source_repetition_toll
desc: "Prefix-inclusive repetition payment excludes a Thue-Morse high-growth code at every rational source."
tags: []
sources: []
id: L8997
statement: |
  Write T_W(x)=(P_W*x+B_W)/Q_W for a finite native-three parity word,
  with Q_W=2^|W|. If one positive integer m literally admits U V^r,
  r>=2, and D=P_V-Q_V>0, then the positive integer
  R=D*(P_U*m+B_U)+Q_U*B_V is divisible by 2^(|U|+r|V|), and
  2^(|U|+r|V|)<=R<P_(UV)*m+B_(UV).
  For the infinite code obtained by replacing the Thue-Morse symbols 0,1
  by 1101,1110, its unique 2-adic source is irrational. A positive integer
  agreeing through H>=12 letters satisfies
  H<24*log(m+23/11)/log(4096/729).
status: proved
tier: 0
lean: Collatz.L8997.claim
depends_on: []
created: 2026-10-28T04:56:08Z
updated: 2026-11-25T01:24:40Z
---

# theory/spine_potential/paid_excursion/L8997_original_source_repetition_toll

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L8997_original_source_repetition_toll/_proof|_proof]]: Proof of L8997.

***

The prefix is paid at the original m. The
[[research/spine_potential/paid_excursion/repetition_limits|repetition analysis]] explains both the excluded
structured code and why this does not bound every excursion.

## Verification

Author-recorded proof; no independent verification tier is asserted. Read [the complete argument](_proof.md).
The declaration named in the `lean:` field, `Collatz.L8997.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). It states and proves all three
parts: the repetition toll, the unique irrational 2-adic source of the
Thue-Morse code, and the agreement bound. No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, so the tier stays as recorded (tier 0). The [[research/spine_potential/paid_excursion/evidence/_index|shared exact evidence]]
checks the stated finite witnesses and controls; finite checks do not
replace the proof. From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/evidence/main.py --quick`.
This mode runs all retained witness and repetition checks, while reducing the
separate small-source and symbolic-source scans.

## Roadmap

The stated proposition has no open proof obligation at author standing. The [[research/spine_potential/paid_excursion/_index|whole-target sketch]] keeps the
unproved bound for one unchanged positive original separate from this result.
