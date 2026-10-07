---
name: research/models_computation/certificate_validity_decidable_l91/doors/refute_validity_decision
desc: |
  Walled door: the refutation program against the cycle-reduction
  theorem and its procedure — dual independent deciders on seeded
  fuzz, from-scratch witness re-verification, exact-length sweeps
  to length 20 behind every VALID verdict, and adversarial
  families at each edge of the case analysis (near-critical
  cycles by log2(3), the 95-length pump, the q - 1 boundary,
  pure-cycle and empty-word acceptors). Walled by the complete
  minimal-word case analysis; every attack agrees with the
  theorem.
tags: []
sources: []
status: walled
created: 2026-07-23T17:20:00Z
updated: 2026-10-07T21:09:46Z
---

# research/models_computation/certificate_validity_decidable_l91/doors/refute_validity_decision

[[research/models_computation/certificate_validity_decidable_l91/doors/_index|..]]

***

**Walled** (by the claim's own [_proof](../../../../../theory/models_computation/L91_certificate_validity_decidable/_proof.md): the
cycle-reduction theorem is a complete case analysis on a minimal
violating word, with no analytic step for an adversarial input to
exploit; every attack below is reproduced green in
[evidence/main.py](../../../../../theory/models_computation/L91_certificate_validity_decidable/evidence/main.py)).

**The attack design.** Refute the theorem or its procedure where
each would break if unsound, in four prongs. (i) Dual deciders:
decide many machine-generated NFAs (seeded, deterministic; m in
{3, 5, 7}) with TWO independently implemented exact deciders — the
Bellman-Ford procedure and a from-scratch simple-cycle enumerator
(sound because cycle values add, so a positive cycle exists iff a
positive simple cycle does) — and hunt a disagreement. (ii) Witness
audit: re-verify every INVALID verdict's witness from scratch (own
NFA simulation plus the dip inequality); an unsound extraction
surfaces here. (iii) VALID-side attack: behind every VALID verdict,
sweep the language exhaustively to length 20 (14 in quick mode) by
exact-length DP; a single violating word under a VALID verdict
refutes the theorem itself.
(iv) Edge families, one per joint of the case analysis:
near-critical cycles by log2(3) ((12, 19), at the convergent
19/12, and (19, 30) expanding, (11, 18) and (18, 29) contracting —
the ratio test at its tightest); the pump 0^5 (110)* whose SHORTEST
violation has length exactly 95 (a bounded search below depth 95
misses it, while the theorem decides it from the cycle ratio 9/8 —
confirmed by exact-length DP: nothing at <= 94, hit at 95);
violations at length exactly q - 1 (the boundary of case (a));
pure-cycle automata with initial = accepting (the nonempty-witness
edge in case (b)'s pumping); the empty-word-only acceptor (the
vacuous boundary).

**Why it is walled.** Every prong agrees with the theorem's
verdicts. The reason is structural: part (ii) is a well-founded
minimality argument — a minimal violating word either fits in case
(a) or contains a cycle, and a contracting cycle would splice out
to a shorter violation — so there is no approximation, no bound to
straddle, and no analytic constant to attack; the procedure
fail-closes (raises rather than emit an unverified cycle or
witness), so an implementation slip converts to a crash, not a
wrong verdict. The mutation legs prove the attacks can catch a
false machine: corrupted witnesses are rejected, and a
depth-capped search that wrongly passes the boundary chain is
exposed by the exact-length sweep.
