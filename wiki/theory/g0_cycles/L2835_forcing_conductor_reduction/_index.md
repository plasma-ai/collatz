---
name: theory/g0_cycles/L2835_forcing_conductor_reduction
desc: "Coprime forcing splits between the two half conductors and scales the complete half-target set."
tags: []
sources: []
id: L2835
statement: |
  Let d be positive odd and let a positive ordinary 3x+d cycle
  have a value x coprime to d, length 2t and total exponent 2a.
  Suppose D=2^a-3^t>0, and put M=2^a+3^t.
  Then d divides DM, gcd(D,M)=1, and, with d_D=gcd(d,D),
  d_M=gcd(d,M), one has d=d_D*d_M. For each positive word v
  of length t and total a, an ordinary 3x+d cycle of word v exists
  if and only if an ordinary 3x+d_D cycle of the same word exists.
  The former cycle is d_M times the latter, at every value.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T13:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2835_forcing_conductor_reduction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2835_forcing_conductor_reduction/_proof|_proof]]: Coprime forcing splits between the two half conductors and scales the complete half-target set.

***

Here being coprime to the forcing and having a primitive exponent word
are different conditions. Scaling all values changes the former and
preserves the latter. No word-period conclusion follows from the
factor $d_M$ alone. The theorem does not infer independence between
source and target counts.

**Standing.** Complete author-recorded arithmetic proof, tier 0. The [proof](_proof.md)
contains the argument. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/evidence/_index|exact evidence]] checks the retained witnesses
and finite domains without asserting the open unit exclusion.

```sh
uv run --no-sync python wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/evidence/main.py
```

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/_index|joint-defect and cyclic-phase sketch]] states the
remaining source-to-target gap and the scope of the controls.

## Roadmap

The stated forcing-conductor splitting identity is closed at author standing (tier 0; no independent review or Lean formalization). Closing the literal-unit exclusion and source-to-target gap in [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/_index|the joint-defect and cyclic-phase sketch]] remains open.
