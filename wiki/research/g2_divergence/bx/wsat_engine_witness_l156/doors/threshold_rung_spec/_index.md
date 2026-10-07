---
name: research/g2_divergence/bx/wsat_engine_witness_l156/doors/threshold_rung_spec
desc: |
  Open door: the threshold-rung successor spec -- an in-class
  windowed engine consuming the (2/3)s~ + C1 odd-step bound only
  above a size threshold T C1, float-scouted rungs ~0.495 (T = 6) to
  ~0.598 (T = 96), limit ~0.6055. Design complete, unbuilt: needs
  size-threshold boundary machinery and SL2 LOWER faces as explicit
  hypotheses, reported NOT entailed in-class -- so any rung is
  conditional-in-class or needs the witness-vs-hypothesis split
  stated.
tags: []
sources: []
status: open
created: 2026-07-23T21:50:00Z
updated: 2026-10-07T20:47:55Z
---

# research/g2_divergence/bx/wsat_engine_witness_l156/doors/threshold_rung_spec

[[research/g2_divergence/bx/wsat_engine_witness_l156/doors/_index|..]]

***

**Status: open.**

**The target.** Certify a threshold rung of the windowed engine
ladder recorded (as search data, not claims) on
[[theory/g2_divergence/bx/L130_windowed_level3_engine/_index|L130]]: book
O-children at factor (2/3 + eta) only where the parent's TRUE size
is >= T C1, on the same 18-class level-3 ray-block system. Float
scouting puts the certified rate at ~0.495 for T = 6, rising to
~0.598 at T = 96, with exact-(2/3) limit ~0.6055. The remaining
0.44-to-0.605 distance is carried entirely by the odd-step ADDITIVE
constant -- the same channel
[[theory/g2_divergence/bx/L156_wsat_engine_witness/_index|L156]]'s
witness proves the engine hypotheses do not pin.

**The recorded spec (design complete, unbuilt).** Required inputs,
all named:

- Size-threshold boundary machinery: above-threshold O-edges booked
  at factor (2/3 + eta) < 1 can lower booked heights, so heights can
  DESCEND and the stopped-forest extraction of L130 no longer
  terminates for free (L130's _proof.md section 3); below-threshold
  O-edges revert to the unconditional (4/3)-booking -- a
  kill-coordinate or two-zone certificate must handle the boundary.
- SL2 LOWER faces as EXPLICIT HYPOTHESES: s~(Ev) >= (15/8) s~ above
  16 C1 and s~(Ov) >= (21/32) s~ above 192 C1 (both reported as
  checked algebraically for the genuine systems; that check is not
  retained on L130, L156 or this page). These are reported NOT
  entailed by the class axioms plus BX, by a tiny-O-child variant of
  L156's surgery; that witness is not recorded on L156 or its
  evidence, so the non-entailment is unestablished here. Either way
  every rung that consumes them is CONDITIONAL-in-class, or must
  state the witness-vs-hypothesis split explicitly.

**Why it lives with L156.** The rung spec and L156's witness are
the two sides of one boundary: the rung CONSUMES lower-face
hypotheses beyond the engine set, and the witness family (L156's
W-SAT, and the unrecorded tiny-O-child variant named in the spec) is
what would certify that consumption as genuinely extra input. Building
the rung without stating the split would silently convert
witness-fenced input into assumed axioms -- the exact failure mode
L156 exists to prevent.
