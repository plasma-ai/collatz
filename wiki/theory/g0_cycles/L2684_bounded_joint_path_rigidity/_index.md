---
name: theory/g0_cycles/L2684_bounded_joint_path_rigidity
desc: "Bidirectional ordinary paths preserving the entire U and both height words cannot make a nonzero source-sized unit translation."
tags: []
sources: []
id: L2684
statement: |
  Let a positive rational closed 3x+1 source have a positive exponent word
  of length 2t and sum 2a, with every physical phase of 2-adic valuation
  zero. Define h,ell,r,H,alpha,P,Q,S,U as in the proof, and suppose every
  U phase is an integer. Extend the source through its half-swap seam.
  If two positive ordinary unit paths on phases -t through t follow these
  same prescribed physical words, have difference P'_0-Q'_0=U_0 in the
  normalized coordinates, and satisfy S'_0=P'_0+Q'_0<2S_0, then
  P'_j=P_j and Q'_j=Q_j on the entire window. Such paths exist only
  when the rational reference is itself ordinary.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T12:20:09Z
updated: 2026-10-27T12:20:09Z
---

# theory/g0_cycles/L2684_bounded_joint_path_rigidity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2684_bounded_joint_path_rigidity/_proof|_proof]]: Bidirectional ordinary paths preserving the entire U and both height words cannot make a nonzero source-sized unit translation.

***

The [proof](_proof.md) gives the complete argument.

**Standing.** Author-recorded, tier 0; no independent verification.

**Scope.** The rigid class keeps both physical words and the whole U flow fixed. General U-informed carry selection is outside this class.

Run the shared exact witness checks from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence/main.py
```

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence/_index|evidence owner]] states the finite coverage. The mathematical proof, rather than the finite checks, carries any universal conclusion.

## Roadmap

The rigidity statement is complete. [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/endpoint_selection|The endpoint construction]] permits changed target heights; its source-conditioned acceptance remains open.
