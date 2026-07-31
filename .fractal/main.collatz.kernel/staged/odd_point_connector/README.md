# Staged correspondence — the odd-point extraction connector (70.5)

Statement-correspondence notes for the five plain-declaration modules
landed at `lean/Collatz/G2Divergence/` in iteration 70.5:

- `OddPointExtraction.lean` — the Syracuse odd-point extraction of
  actual positive shortcut orbits: oddness/positivity/recurrence,
  odd-time enumeration completeness (`ℕ ≃ OddTOrbitTime n`),
  divergence + distinctness discharge, the two concrete L393(b)
  instantiation faces, the two L683 odd-time reindex bridges.
- `OddPointFullOrbit.lean` — the filed L683 row's two conjuncts proved
  equivalent (full-orbit reciprocal summability ⟺ odd-point reciprocal
  summability) + the 1×/2× quantitative sandwich.
- `OrbitDivergence.lean` — divergent ⟺ unbounded for iterates of any
  `f : ℕ → ℕ`; `TOrbitDiverges` specializations; injective ⇒ divergent.
- `L581OrbitInstance.lean` — the landed L581-PI core's
  `hpos`/`hT`/`haper` premises discharged from an actual divergent
  positive shortcut orbit; only `L581TameCofinal` remains.
- `L393ActualOrbits.lean` — the L393 staging's two prose disclosures as
  kernel theorems: `TOrbitDiverges n ↔ L393Divergent (oddPointValue n)`
  (both directions) and clause (b)'s kill(DIV) identification
  instantiated on the concrete family of all actual positive starts.

All five modules are zero claim surface (claims stay 27): plain
`namespace Collatz` declarations, no `lean:` pin, no grant application
consumed, no tier motion anywhere. Tier language throughout the notes
is Tier-0 author-recorded.

## The notes

- `l393_odd_point_discharge_correspondence.md` — per-hypothesis map
  from the concrete definitions to every L393 fragment hypothesis;
  names `oddPointValue_diverges` as the theorem discharging the prior
  L325(a) prose identification.
- `l683_odd_point_reindex_correspondence.md` — the odd-time subtype
  sum mapped to the live L683 row's Syracuse odd-point sum, with exact
  scope exclusions.
- `l683_full_orbit_correspondence.md` — the second-conjunct
  equivalence against row 466's text.
- `divergence_notion_correspondence.md` — the "divergent" =
  "unbounded" word bridge against L325(a)'s filed sentence.
- `l581_orbit_instance_correspondence.md` — the three discharged
  premises against the landed
  `l581_pi_supercritical_count_escape_of_orbit` signature and the
  L581 row's own eventually-periodic prose.
- `l393_actual_orbits_correspondence.md` — the two staging disclosures
  closed, with the no-L325-import discipline stated.
- `integration_obligation.md` — the connector/L683-reduction-draft
  vocabulary collision, settled as a pure deletion of four duplicate
  declarations plus one identifier rename; binding whenever the
  reduction lands.

## Why this surface (and not `staged/l393/`)

Root radio `A7353AE3` (2026-07-31) holds `staged/l393/` frozen until
the `verify_l393_fidelity` steward's verdict lands; the `lean/` landing
lane is explicitly not frozen. The L393-facing notes here therefore
live on this separate surface; cross-link into `staged/l393/` only
after the freeze lifts. The `staged/l582/` and `staged/l581_pi/`
surfaces are untouched by this iteration.

## Verification pointers (scratch, re-runnable)

The landing-shape gate and probe kit ride the 70.5 promote package at
`tmp/resolve/promote/odd_point_connector/` (`RESULT.txt`, `kit/`,
`SHA256SUMS` — 35/35 OK at REVIEW). The REVIEW seat's own audit probe
and negative control: `tmp/review/ReviewProbe.lean` /
`ReviewNegative.lean` with printed outputs beside them. Scratch is
git-excluded; the notes above are self-contained without it.
