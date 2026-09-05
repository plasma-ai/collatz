---
name: research/models_computation/nonaffine_boundary_empty_l140/doors/beyond_the_seeded_shapes
desc: |
  Open reopening surface: the shapes L140 decides do not exhaust MS
  boundaries. Still undecided: uncapped v_2 keying (infinitely many
  banks, not eventually periodic), non-polynomial primaries
  (fractional powers, super-polynomial, mixed forms), secondaries
  consuming unbounded non-periodic data, and genuinely
  ordinal-valued primaries that do not factor through Q_{>=0}. Each
  escape route is catalogued with the exact hypothesis of the kill
  machinery it evades.
tags: []
sources: []
status: open
created: 2026-07-23T18:30:00Z
updated: 2026-09-05T00:54:50Z
---

# research/models_computation/nonaffine_boundary_empty_l140/doors/beyond_the_seeded_shapes

[[research/models_computation/nonaffine_boundary_empty_l140/doors/_index|..]]

***

**Open.** L140 decides the two seeded shapes; this door
catalogues what remains, with the exact hypothesis each escape
route evades. Any future MS boundary work should start here rather
than re-deriving the frontier.

1. **Uncapped 2-adic keying.** Coefficients keyed on v_2(n + 1)
   itself — infinitely many banks. The key is not eventually
   periodic and the resulting boundary is not eventually
   per-residue polynomial, so neither
   [[theory/models_computation/L139_tie_forcing_theorem/_index|L139]]
   Corollary S (shape (b) route) nor the capped-key corollary
   (shape (a) route) applies. Not seeded, not decided.
2. **Non-polynomial primaries.** Growth n^alpha for alpha outside
   N, super-polynomial primaries, or mixed forms. The tie-forcing
   machinery consumes per-residue polynomiality essentially (the
   -1 self-loop kills degree by comparing leading terms of
   polynomials); no kill is claimed.
3. **Secondaries on unbounded non-periodic data.** The
   generalized-secondary corollary covers g(n mod Q,
   min(v_2(n + 1), K)) — eventually-periodic-plus-capped-v_2 data
   only. Secondaries consuming n itself, or any datum that is
   neither, leave the shape. (B = n specifically dies on the -1
   self-loop family — recorded in the proof's scope note — but no
   general kill covers this class.)
4. **Ordinal-valued primaries.** Boundaries whose primary does not
   factor through Q_{>=0}: the tie-forcing theorem is a statement
   about maps into Q_{>=0} (its degree and constant arguments live
   in polynomial arithmetic), so genuinely ordinal-valued
   primaries are untouched. This proviso is inherited verbatim
   from
   [[theory/models_computation/L139_tie_forcing_theorem/_index|L139]]'s
   frontier.
5. **Threshold forms.** The remaining seeded family (per-bank
   values with thresholds) is split and resolved on
   [[theory/models_computation/L141_threshold_boundary_resolved/_index|L141]]:
   finitely
   many banks decided empty, the unbounded-bank property left
   blocked with its obstruction stated there. This door does not
   duplicate that frontier.

**Reading the frontier.** Routes 1-3 share a single theme: the
kill machinery runs exactly on data that is eventually periodic in
n (residues, capped valuations) — where boundaries consume
genuinely aperiodic data, tie locations can no longer be forced by
CRT arguments alone, and new number theory would be needed. A
reopening that prices this precisely (what is the weakest
aperiodicity that escapes?) would be a claim of independent value.
