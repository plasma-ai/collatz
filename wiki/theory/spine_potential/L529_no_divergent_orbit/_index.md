---
name: theory/spine_potential/L529_no_divergent_orbit
desc: |
  L529 (no divergent orbit, G-div): no positive T-orbit tends to
  infinity. Equivalent to the conjunction of the two horn kills
  (L527 + L528); the divergence notion the spine shells share lives
  here. Open; map: T.
tags: []
sources: []
id: L529
statement: |
  No positive T-orbit diverges: there is no n >= 1 with
  T^k(n) -> infinity as k -> infinity. [map: T]
status: open
lean: Collatz.L529.statement
depends_on: []
created: 2026-07-23T20:35:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/spine_potential/L529_no_divergent_orbit

[[theory/spine_potential/_index|..]]

***

**Significance.** The no-divergence target (G-div) in one piece: the
charter conjecture fails if some orbit escapes to infinity, and this
claim says none does. It is classically equivalent to the conjunction of
the two horn kills -- the tower kill
([[theory/spine_potential/L527_g1_tower_kill/_index|L527]]) and the top-density
kill ([[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]]) --
because the horns partition divergence (H1 is literally not-H2,
kernel-proved as `Collatz.L527.h1_iff_not_h2`). The
[[theory/spine_potential/L315_reaching_one_iff_kills/_index|L315]] decomposition
uses the two-horn form; this claim is the assembled target the horns
factor. The problem itself is tracked at
[[problems/collatz/no_divergent_orbit/_index|the no-divergent-orbit problem
page]].

**Shared vocabulary.** The Lean divergence notion
(`Collatz.L529.DivergentOrbit`, the orbit tending to `Filter.atTop`)
lives in this claim's statement module and is consumed by the L315, L527,
and L528 statement shells -- one definition, four claims reading it.

**Standing.** Open. The Lean statement shell is the declaration named in
the `lean:` field; it passes the axiom audit, and no tier rides a
statement shell. The mathematics of the two fronts this disjunction spans
lives in the [[theory/g1_tower/_index|g1_tower]] and
[[theory/g2_divergence/_index|g2_divergence]]
area chapters.

**Area frame.** [[theory/spine_potential/_index|The spine_potential chapter
frames this claim as the assembled no-divergence target the two horn
shells factor: open by design, entering the decomposition in its
two-horn form]].

## Roadmap

- [x] Statement shell kernel-held: `Collatz.L529.statement` passes the
  axiom audit; the shared divergence notion
  (`Collatz.L529.DivergentOrbit`) is consumed by the L315, L527, and
  L528 shells; no tier rides a statement shell.
- [x] Classically equivalent to the conjunction of the two horn kills through
  the kernel-proved partition (`Collatz.L527.h1_iff_not_h2`). Walled:
  [[research/spine_potential/no_divergent_orbit_l529/doors/recorded_ideation_kills_divergence/_index|recorded_ideation_kills_divergence]].
- [ ]
  [[research/spine_potential/no_divergent_orbit_l529/doors/two_horn_factoring/_index|two_horn_factoring]]
  -- the only known route: kill both horns and assemble this claim from the
  partition.
- [ ]
  [[research/spine_potential/no_divergent_orbit_l529/routes/cross_horn_live_board/_index|cross_horn_live_board]]
  -- the draft cross-horn end-to-end sketch through the kernel-held partition:
  five held links and five gaps, the G1 demand rate law its first gap; its G1
  branch is restated on L527's clearance_rate_path and its G2' branch on
  L528's sketches, and it stays here as the assembled view of both.
- [ ] Dormant:
  [[research/spine_potential/no_divergent_orbit_l529/doors/derandomization_transfer/_index|derandomization_transfer]]
  -- the a.e.-to-everywhere compiler, not yet built: it would convert one
  external invariant-measure certificate into no-divergence through the
  kernel-proved equivalence; both kill tests unrun, build recipe and erratum
  rider carried.
- [ ] Dormant:
  [[research/spine_potential/no_divergent_orbit_l529/doors/unexplored_leads_cross_gap/_index|unexplored_leads_cross_gap]].

**Next:**

1. Advance the horns along their own roadmaps --
   [[theory/spine_potential/L527_g1_tower_kill/_index|L527]] and
   [[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]] --
   and assemble this claim from the partition.
2. Build the derandomization transfer from its carried recipe and run its
   two kill tests; a survivor would turn one external invariant-measure
   certificate into no-divergence.

## Research

Approaches and exploratory work concerning L529 are collected in
[[research/spine_potential/no_divergent_orbit_l529/_index|its research collection]].
