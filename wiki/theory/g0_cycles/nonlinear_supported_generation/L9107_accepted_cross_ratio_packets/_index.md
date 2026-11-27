---
name: theory/g0_cycles/nonlinear_supported_generation/L9107_accepted_cross_ratio_packets
desc: "Four-state cross-ratios generate literal supported rows beyond source characters; native cyclic recipes and an ordinary path witness retain the integrality distinction."
tags: []
sources: []
id: L9107
statement: |
  Let q be 3 or 5, and d a nonzero odd integer coprime to q. For four
  distinct ordered positive states a<b<c<e, put A=(b-a)(e-c),
  B=(c-b)(e-a), g=gcd(A,B), U=A/g, V=B/g and W=U+V.
  For r(n)=(qn+d)/(qn), their cross-ratio is W/U. A primitive positive
  odd row ratio among W/U,W/V,U/W,V/W requires U=|d| or V=|d|;
  the corresponding input is the other summand divided by q when d>0,
  and W/q when d<0, subject to positive odd integral input prime to qd
  and positive top. Checking input and successor on a fixed prime support
  then gives an accepted literal row. Such operations and paid endpoint
  completion generate M5 from native M17 and the displayed smaller cycles
  from native offsets 137 and 313. The 313 recipe crosses the source
  Legendre character. On the ordinary path from 2639 to first 5, the
  operation generates the supported row 37->7 outside the original
  quadratic span. Four distinct consecutive states with a common exponent
  cannot generate an eligible primitive odd row by this operation.
  No ordinary positive cyclic-source supplier is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T13:33:06Z
updated: 2026-10-28T15:32:45Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9107_accepted_cross_ratio_packets

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9107_accepted_cross_ratio_packets/_proof|_proof]]: Reduced cross-ratio gaps, exact native recipes, an ordinary quadratic-class escape and the constant-exponent obstruction.

***

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md)
includes the exact acceptance conditions and witnesses. No independent
review or proof of L526 is asserted.

The [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/_index|source-selection sketch]]
explains the remaining ordinary cyclic-source obligation. These operations
lie outside the degree-one Laurent grammar of
[[theory/g0_cycles/nonlinear_supported_generation/L9106_source_characters_and_phase_obstructions/_index|L9106]];
their acceptance is checked afresh.

## How to verify

Read the proof and replay the
[[research/g0_cycles/nonlinear_supported_generation/cross_ratios/evidence/_index|exact witnesses]]:

    uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/cross_ratios/evidence/main.py

The replay checks these finite constructions, not the missing universal
source theorem. All target occupations are one per listed state.

## Roadmap

The stated identity, obstruction and examples are closed at author standing.
Forcing a useful accepted cross-ratio packet from an arbitrary hypothetical
nontrivial positive ordinary cycle remains open.
The [[theory/g0_cycles/nonlinear_supported_generation/L9109_anchored_cross_ratio_rows/_index|signed and anchored extension]]
supplies the all-six gap qualification, a broader same-run obstruction
and ordinary half-row candidates; it does not close this supplier.
