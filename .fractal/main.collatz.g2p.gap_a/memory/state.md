---
name: state
desc: |
  GAP A lane position: what is filed and stands, the live thread and its
  frontier, and the next-pose material. Describes the work, not the
  timeline.
tags: []
sources: []
created: 2026-07-31T15:00:00Z
updated: 2026-07-31T15:00:00Z
---

# state

## Position

The route
`math/spine_potential/L528_g2_prime_top_density_kill/routes/gap_a_mod8_branch_criterion/`
is FILED (status open, tier 0, all rungs candidate-proof unless marked
computational). Its standing content:

- **Theorem A** (exact-regime rigidity): `EXACT_N ⟺ v₂(u_N) = 1 + d_{N+1}`;
  forced successor (FORCE) — on an exact tail the adversary's letter
  adaptivity collapses to the onset choice; A3 tail-realization equivalence
  with the **E1\* effective onset** (`N > log₃ m₀`, per-hop contraction 1/3,
  tight at the trivial cycle); pullback-sign qualifier discharged for the
  kill direction (suffix kill refutes full realization a fortiori).
- **Theorem B** (all-period periodic exact-skeleton kill): no residual word
  is both eventually exact and eventually letter-periodic — NT alone forces
  the pattern supercritical (tame clock `T_{r,0}` infinite otherwise), and
  the affine return `y ↦ (3^Δ y + c)/2^E` (c > 0 from the +1 deposits, odd
  denominator fixed point) drains valuation to force `y₀ = y* < 0`,
  impossible. No period bound. Classical core (Lagarias/Terras periodicity),
  declared on the page.
- **Corner valuation laws** (value coordinates): ADM (admission = `x ≡ 1
  mod 8` letter 1, `x ≡ 11 mod 16` letter 2), LET (letter is a function of
  `v₂(x−1)` alone), DROP (`w′ = 3w/4`; letter 2 `v₂(x′−1) = v₂(3x−1) − 3`),
  ODD (even `v₂(x−1)` expelled in exactly `(V−2)/2` steps ⟹ confinement
  forces all-odd valuations), RUN, V3. Twin control: ODD's form transports
  and the twin cycle 5→7→10→5 SATISFIES it — necessary, never a kill.
- **The equivalent formulation** (the route's headline, corrected at
  RESOLVE): **GAP A on the corner ⟺ no corner-confined divergent positive
  integer exists**; any confined `x > 1` must sustain `V_n = v₂(x_n−1)` odd
  at every anchor (`V₀` odd, `v₂(3x_n−1)` even at every depth-2 anchor).
  NOT equivalent to "only 1 is confined" (that adds the open subcritical
  corner-cycle question, non-residual); "every chain hits an even value" is
  FALSE (x = 3 exits at odd valuation).
- **Evidence**: two deterministic stdlib drivers, green at the filed
  location, mutation teeth red (2 legs main.py, 3 legs corner_law.py);
  committed JSON artifacts regenerate byte-identically (corner census at
  `--census-bits 24`).

GAP A is OPEN. The filing is ground gained, never bar-passing: bar clauses
1 (full quantifier) and 4 (L260/L261 aperiodic bulk) FAIL/OPEN; 2, 3, 5
PASS for the partial theorems.

## The live thread and its frontier

The open gap (route chain item 4): pointwise exclusion of the adaptive
aperiodic exact bulk — no corner-confined divergent positive integer
sustaining the all-odd valuation invariant. Next-pose material, in the
route page's own priority order ("Novelty and next pose"):

1. the confinement kill in value coordinates (cheap kill test for any
   candidate invariant: does it distinguish two anchors agreeing to any
   fixed 2-adic precision? if not, the mod-2^k brick applies);
2. the RUN × M2 Archimedean coupling: divergence forces depth-2 density
   > p* − o(1), i.e. `v₂(x_n−1) = 1` at density > p* ≈ 0.7095; a pointwise
   contradiction with the realizer's integrality is the first place a
   genuine kill could sit;
3. do NOT spend on: `x mod 2^k` automaton refinements (code tree complete),
   density arguments (counting law exact and aggregate).

## Standing duties

- Door page = parent's pen; the door-edit proposal is inline on the route
  page ("Proposed door edits") and pointed to by radio; never edit the door.
- Mint nothing; row-worthy results radio the parent.
- Race: gap_b runs GAP B on the same door under OR terms; the risk asymmetry
  (GAP A equivalent to the corner kill vs GAP B sufficient-only) is with the
  parent (radios `214B1469` + correction `A069B3DC`).
- Earmark first-draw pricing was posted with the plan; keep posting pricing
  at each PLAN.
