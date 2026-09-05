---
name: research/models_computation/threshold_boundary_resolved_l141/doors/escape_by_presentation
desc: |
  Walled door: escaping the (c-finite) kill by re-presenting a
  threshold form — infinitely many banks whose values glue into
  finitely many per-residue polynomials, exotic selection rules,
  reorganized thresholds — is closed by L141's collapse criterion,
  which is presentation-independent: the kill consumes the function
  phi, not its bank decomposition. The only exit is property (GM)
  itself, which is the seed_at_gm door, not this one.
tags: []
sources: []
status: walled
created: 2026-07-23T19:00:00Z
updated: 2026-09-05T00:54:50Z
---

# research/models_computation/threshold_boundary_resolved_l141/doors/escape_by_presentation

[[research/models_computation/threshold_boundary_resolved_l141/doors/_index|..]]

***

**Status: walled — by this claim's own collapse criterion
(_proof.md, Corollary).** The tempting escape: present a boundary
via an infinite certificate family — unboundedly many banks, an
automaton-selected key, thresholds reorganized so no single N*
exists — and argue the finite-bank hypothesis of the absorption
lemma no longer applies. The wall: the collapse criterion is
stated about the FUNCTION phi, not about any presentation of it.
If there exist N0 and M such that phi on [N0, oo) is per-residue
polynomial mod M — in particular whenever the coefficient
assignment factors above some threshold through n mod M — then no
MS certificate has boundary phi, however many banks the
presentation used. A presentation with infinitely many banks whose
values glue into finitely many per-residue polynomials is a
degenerate presentation of a (c-fin)-type function, and it is dead
for the (c-fin) reason.

The brick is a theorem (the collapse criterion follows from
[[theory/models_computation/L139_tie_forcing_theorem/_index|L139]] Corollary S plus
[[theory/models_computation/L138_ms_localization_theorem/_index|L138]] localization in
two lines), so this door is walled, not merely judged: reopening it requires
breaking one of those two, not finding a cleverer presentation. What the wall
does NOT close is the genuinely growing-modulus case — a phi that is not
eventually per-residue polynomial for any M as a function. That is property
(GM), and it is fenced (blocked, not decided) at the
[[research/models_computation/threshold_boundary_resolved_l141/doors/seed_at_gm/_index|seed_at_gm]]
door.
