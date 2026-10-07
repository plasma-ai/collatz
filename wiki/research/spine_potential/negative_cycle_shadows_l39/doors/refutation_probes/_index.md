---
name: research/spine_potential/negative_cycle_shadows_l39/doors/refutation_probes
desc: |
  Door (walled): the adversarial probes designed to break the claim
  -- full re-derivation with sharpness attacks on the depth ledger,
  odd-modulus CRT refinements, the 2-adic-phantom objection, and the
  arrival-at-1 circularity probe -- with each design preserved as a
  standing evidence leg.
tags: []
sources: []
status: walled
created: 2026-07-23T13:00:00Z
updated: 2026-10-07T21:14:20Z
---

# research/spine_potential/negative_cycle_shadows_l39/doors/refutation_probes

[[research/spine_potential/negative_cycle_shadows_l39/doors/_index|..]]

***

Walled: each probe lands green, and the designs are preserved as
evidence legs so the wall is re-checkable, not archival. Corrected
2026-10-07: the depth ledger is tight per phase, at the max-t-closing
phases only, as the claim's proof states.

**The approach.** Break the claim by attacking its weakest joints:

- *Depth-ledger slack.* If d_L = sigma L + t_max + 1 carried hidden
  slack, an accounting error could hide inside it. Probe: verify
  forcing at d_L for many depths and members, then verify it BREAKS
  at d_L - 1 at the max-t-closing phases, where the per-phase ledger
  max_j (s_j + t_j + 1) attains d_L -- a tight ledger has no room for
  error.
- *Odd-modulus rescue.* The pigeonhole is simplest for 2-power
  moduli; perhaps a mod-3 (or general odd) refinement excludes the
  shadow members from the classes a certificate uses. Probe: realize
  shadow members inside every class mod 3 at every probed depth via
  CRT.
- *The 2-adic phantom.* The shadows are cylinder neighborhoods of a
  NEGATIVE 2-adic point; perhaps positive integers only impersonate
  the word briefly and the kill needs an integer following it
  forever. Probe: press the proof on where realization-at-every-depth
  is used versus realization-forever.
- *Circularity.* The claim remarks that unbounded (O1) follows from
  the conjecture; if the proof secretly used that remark, the kill
  would be circular. Probe: scan all arrivals at 1 in range and check
  the proof consumes the arrival fact nowhere.
- *Cycle-fact corruption.* All constants (profiles, sigma, ratios,
  densities) recomputed from scratch, every phase, with mutation
  probes confirming the scans would catch an injected fire or a
  corrupted affine endpoint.

**The wall.** Every probe lands exactly where the claim says: the
ledger is tight at max-t-closing phases (forcing breaks one bit below
there, evidence leg 5; phases closing at t < t_max carry slack below
d_L), CRT
members exist in every mod-3 class carrying the non-firing prefix
(leg 6), and the phantom objection dissolves because the kill needs
only every-depth realization -- prong (a) quantifies over bounds B,
never over infinite orbits -- with explicit integer members realized
by direct iteration (legs 3-4). The circularity probe confirms the
arrival-at-1 fact appears only inside prong (b)'s "follows from the
conjecture" remark, which the proof never consumes (leg 7 checks the
fact itself: every arrival fires, valuation even and >= 2). Honest
judgment on residual risk: the probes are finite and the theorem's
claims are for all depths -- but the load-bearing steps ((B1)/(B2)
accounting of L26, proved at tier 1; symbol determinacy of L37, proved
and author-recorded at tier 0) are cited theorems, and the finite
probes include the sharpness direction, which detects padding as well
as error.

**What survives.** The probe designs themselves, as
`evidence/main.py` legs 5, 6, 7, and 9 -- any later doubt re-runs
them rather than re-deriving them.
