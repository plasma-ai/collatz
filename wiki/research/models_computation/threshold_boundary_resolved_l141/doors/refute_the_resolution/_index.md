---
name: research/models_computation/threshold_boundary_resolved_l141/doors/refute_the_resolution
desc: |
  Open attack brief against the (c-finite) kill: re-derive the
  certificate identity with an independent stepper, stress the
  absorption lemma's key-map generality (the coverage-agnostic
  claim and the N* bound), attack the theorem chain at its L138 and
  L139 consumption points, and probe the DC1 layer with exact
  arithmetic. Each attack names what a hit would break. No prior
  verification outcome is carried; the surfaces recorded here are
  designs, not verdicts.
tags: []
sources: []
status: open
created: 2026-07-23T19:00:00Z
updated: 2026-10-07T21:12:34Z
---

# research/models_computation/threshold_boundary_resolved_l141/doors/refute_the_resolution

[[research/models_computation/threshold_boundary_resolved_l141/doors/_index|..]]

***

**Open.** L141's kill is a short theorem chain over two
ingredients L141 adds (the certificate identity and the
absorption lemma) and two it consumes (L138 localization, L139
Corollary S). A refutation hits one of four surfaces:

1. **The certificate identity.** Re-derive (s_p, a_p, rho_p) with
   an independent stepper — direct T iteration on class members,
   no affine recurrence — and check T^j(n) = (3^{a_p} n + rho_p)
   / 2^j and the threshold equivalence T^j(n) < n iff n >= N_p on
   both sides of N_p. The evidence does this to j = 10 with 50
   members per class; an attacker should push j and the member
   count, and hunt for classes where s_p >= 1 and N_p > s_p (the
   converse direction is only testable there — a systematic gap in
   instance coverage would weaken leg 2). A hit breaks the datum
   itself and everything downstream.
2. **The absorption lemma's generality.** The lemma claims every
   finite threshold form — any key map determined above N_m by
   (n mod M, finitely many indicators), any finite completion of
   uncovered classes — freezes to one polynomial per residue mod M
   above N0 = max(N_m, N*) + 1. Attack the quantifier: construct a
   key map within the definition whose induced beta is NOT a
   function of n mod M above every finite threshold (e.g. via
   indicator interactions below N*), or a finite completion the
   freeze misses. A hit shows the definition is narrower than the
   seeded shape, reopening (c-finite) for the missed forms —
   emptiness of the covered forms would stand, but the resolution
   claim would not.
3. **The consumption points.** The kill quantifies over Q_{>=0} boundaries via
   L138's margin/Q form and consumes L139 Corollary S at full generality (any
   modulus, any degrees). If either upstream surface moves — localization
   failing for some well-founded codomain reachable by threshold forms, or a
   Corollary S escape — this page inherits the hole; the attack briefs live on
   those pages' own doors
   ([[research/models_computation/ms_localization_theorem_l138/doors/refute_localization/_index|refute_localization]],
   [[research/models_computation/tie_forcing_theorem_l139/doors/refute_tie_forcing/_index|refute_tie_forcing]]).
   Recorded here so an attacker prices the full chain.
4. **The DC1 layer.** Three exact-arithmetic claims: rho'_p <= 0
   for every word on the 3n-1 recurrence (attack: push past
   j = 10; a positive rho' would make D' thresholds non-vacuous
   and the sign story wrong), every parity prefix read from the
   minimum 5 of the (5 7 10) cycle invalid (attack: push past
   j = 60 — a valid prefix would give the cycle minimum a descent
   certificate, contradicting the coverage reading; the phases 7
   and 10 dip and are matched by short valid certificates, so the
   claim is about the minimum only), and the vacuousness inference
   N'_p = 1 itself.

Independent-implementation discipline applies throughout: an
attacker should build their own recurrence, their own stepper, and
their own threshold check rather than re-running the evidence, and
should treat the evidence's constants (j = 10, 50 members, N0
bookkeeping ranges) as the surface to exceed, not the standard to
match.
