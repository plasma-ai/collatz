---
name: research/models_computation/dk_machine_rederivation_l129/doors/refute_the_rederivation
desc: |
  Walled door: the adversarial program against L129's artifacts —
  hand re-derivation of the trichotomy, independent recounts of the
  piece inventory and survivor tables, adversarial certificate
  probing at threshold-straddling members and beyond-band lifts,
  independent minimality and stability scans, and corruption
  negative-tests — every prong terminates in a re-derivation. Walled
  by re-running, not by authority.
tags: []
sources: []
status: walled
created: 2026-07-23T17:40:00Z
updated: 2026-09-05T00:54:50Z
---

# research/models_computation/dk_machine_rederivation_l129/doors/refute_the_rederivation

[[research/models_computation/dk_machine_rederivation_l129/doors/_index|..]]

***

**The attack program.** A refutation of L129 would exhibit a k in
range and an n on which the certified automaton disagrees with the
orbit semantics, or a defect in the trichotomy, or a divergence from
the corpus-internal tables. The designed prongs:

1. **Re-derive the trichotomy by hand.** Clear the (positive)
   denominator in T^j(n) = (m^a n + rho)/2^j; check that d > 0 gives
   n >= floor(rho/d) + 1, that d < 0 flips the inequality to the
   finite piece n <= ceil(rho/d) - 1 nonempty only when rho < 0, that
   d = 0 is impossible, and that b = +1 makes every rho summand
   nonnegative — provable, not just asserted.
2. **Recount the piece inventory with fresh code.** Apply the piece
   definition (d < 0, rho < 0, bound >= 1) per class per level
   j <= 12 at (3, -1); the count must be exactly 1,755 with first
   witness class 2 mod 8 at level 3, bound 9, and the witness must
   verify semantically by direct orbit (T^3(2) = 1 < 2).
3. **Attack the certificates at the weak joint.** For every class at
   the largest k in range, test the automaton against pure orbit
   simulation at adversarial points: the leaf value itself, members
   straddling the ray threshold and the piece bound, small high
   parts, and lifts far beyond every committed exhaustive band
   (63-bit and larger), which no exhaustive check reaches.
4. **Re-verify minimality and stability independently.** Moore
   refinement with full reachability on every automaton; the
   stability levels must be reproduced as language equivalences, and
   the even-k sizes must match the DP table typed from an
   independent source, not read back from the artifact.
5. **Negative-test the checking apparatus.** Corrupted artifacts —
   an accept-bit flip, a transition reroute, a size lie, non-minimal
   padding — must each be rejected; a checker that passes a corrupt
   certificate proves nothing.

**Why it is walled.** Every prong terminates in a re-derivation.
The trichotomy re-derivation is Step 1 of [_proof.md](../../../../../theory/models_computation/L129_dk_machine_rederivation/_proof.md)
verbatim; the inventory recount, the adversarial certificate probes
(deterministic straddle-and-lift samples), the independent
minimality/stability scans, and the corruption probes are all
re-authored as permanent legs of `evidence/main.py`, green in both
modes. The wall is the re-run, not any recorded verdict: a future
attacker should rerun the evidence and extend prong 3 with deeper
lifts, which the comparator case analysis (_proof.md Step 3) predicts
harmless at every depth.
