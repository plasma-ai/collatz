---
name: theory/g0_cycles/L899_crossing_flux_scalar_obstruction
desc: |
  At the even-weight deep cell (24,14), no fixed real signed
  combination of the two actual crossing overlap profiles is
  nonincreasing at every scale. Two exact conductor refinements
  impose incompatible coefficient bounds; tier 0.
tags: []
sources: []
id: L899
statement: |
  Let S(w)=sum_{i:w_i=1}2^i 3^{sum_{h>i}w_h}, D=2^24-3^14=11994247,
  and let u,v be independent uniform binary words of lengths 10,12
  and weights 6,7. Let f_+ be the law of 6561 S(u)+2239488 modulo D,
  f_- the law of 2187 S(u)+6794285 modulo D, and g the law of
  -2048 S(v) modulo D. For P_s the nonempty intervals of integer
  residues with boundaries floor(iD/2^s), put
  Q_s^+=D sum_{I in P_s} f_+(I)g(I)/|I| and
  Q_s^-=D sum_{I in P_s} f_-(I)g(I)/|I|.
  For a real theta let V_s=theta Q_s^+ +(1-theta)Q_s^-.
  The condition V_14<=V_13 implies theta>=8591495/1075311,
  and V_17<=V_16 implies theta<=-4187/4323.
  Consequently no real theta satisfies both inequalities.
  The laws are the actual zero-closing products for 0u1v and 1u0v,
  respectively, with their literal offsets. The cell (A,K)=(24,14)
  satisfies 4/7<K/A<log_3(2) and D>=2^23. [map: shortcut T]
status: proved
tier: 0
lean: Collatz.L899.claim
depends_on: [L889]
created: 2026-10-21T00:31:17Z
updated: 2026-10-21T00:31:17Z
---

# theory/g0_cycles/L899_crossing_flux_scalar_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L899_crossing_flux_scalar_obstruction/_proof|_proof]]: Exact reconstruction of four crossing overlap tables at (24,14)
and the two incompatible real-coefficient constraints they impose.

[[theory/g0_cycles/L899_crossing_flux_scalar_obstruction/evidence/_index|evidence/]]: Exact full-domain reconstruction of the crossing-scalar obstruction.
The carry recurrence is compared with direct position sums;
all four tables and incompatible rational bounds are checked.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0.
The finite calculation is in [_proof.md](_proof.md), reproduced
from the complete half-word domains by `evidence/main.py`.
The declaration named in the `lean:` field, `Collatz.L899.claim`,
exists in the Lean corpus and passes the axiom audit (propext,
Classical.choice, Quot.sound; no sorry, no native_decide). The Lean statement and proof reuse [[theory/g0_cycles/L889_central_balanced_carry_envelope/_index|L889]]'s word vocabulary (`Word`,
`wt`, `S`, `half`) and its counting lemmas, so `depends_on` lists L889. No
`Fidelity.lean` pins and no independent whole-statement fidelity
audit of that declaration are retained, and there is no independent
review, so the card stays author-recorded (tier 0).

**Role.** The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/crossing_flux|crossing
flux argument]] gives two laws with the same total closing count.
This claim disproves the proposed repair that combines their coarse
profiles with one fixed signed coefficient. Even coefficients
outside `[0,1]`, chosen separately for this cell, do not work.
The claim does not consume the whole-orbit crossing
consumer, assert an eventual obstruction, or refute L526.

**Verification.** Run `uv run --no-sync python` followed by this
folder's `evidence/main.py` path. Default and `--quick` have the
same complete finite coverage. Integer and rational arithmetic
reconstruct the four occupancy tables and both coefficient bounds.
All inputs are stated on this card and in the proof; nothing is fetched.

## Roadmap

The counterexample is complete at author standing. A live
replacement retains the discrete rotation between crossings and
refines intervals on persistent coarse return orbits. Its
quantitative aggregate charge remains open on the research page.
