---
name: theory/spine_potential/paid_excursion/L9020_ge_carry_and_complexity_dictionary
desc: "Exact GE carry normalization and a necessary complexity bound for an infinite positive source."
tags: []
sources: []
id: L9020
statement: |
  For the native-three block language M0=1101110, M1=1110110,
  an infinite positive integer itinerary, after its first block, has
  x_(7(n+1))=36v_n-5 with positive integers v_n and
  128v_(n+1)=243v_n-r_n, r_n in {8,9}.
  The residues of v_n are respectively 88 and 19 modulo 128.
  Writing rho=243/128, v_n=theta*rho^n+S_n, where theta>0 and
  S_n=(1/243)sum_(j>=0) r_(n+j)rho^(-j) lies in [8/115,9/115].
  If p(k) is the factor complexity of the carry word, then
  liminf p(k)/k>=log(128)/log(rho). Eventually periodic carry words
  and the Thue-Morse carry word cannot be infinite integer itineraries.
  The shift w_n=v_n-1 is a positive orbit of ceil(243w/128) whose
  carries 128w_(n+1)-243w_n lie in {106,107}, and conversely every
  such confined positive ceiling orbit gives a positive GE itinerary.
  No exclusion of arbitrary positive GE itineraries is asserted.
status: proved
tier: 0
lean: Collatz.L9020.claim
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-11-25T01:24:40Z
---

# theory/spine_potential/paid_excursion/L9020_ge_carry_and_complexity_dictionary

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L9020_ge_carry_and_complexity_dictionary/_proof|_proof]]: Author proof of L9020 with complete native admission and scope.

***

Author-recorded result. No independent verification is asserted.
Read [the proof](_proof.md); the uniform source price and L529 remain open.

**Standing.** The declaration named in the `lean:` field,
`Collatz.L9020.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of
that declaration are retained, so the tier stays as recorded (tier 0).

## Verification

Run `uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/paid_ancestry/evidence/main.py` from the repository root.
The [[research/spine_potential/paid_excursion/paid_ancestry/evidence/_index|evidence owner specifies the finite coverage and its limitations]].

## Roadmap

The [[research/spine_potential/paid_excursion/paid_ancestry/ge_language|GE analysis]] retains the open arbitrary-code
admission problem. The complexity bound is a proved necessary condition,
not a supplier of low complexity for an arbitrary hypothetical survivor.
