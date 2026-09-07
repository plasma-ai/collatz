---
name: research/spine_potential/g1_tower_kill_l527/routes/pair_rigidity_saturation
desc: |
  A candidate elementary supply of the saturation demand on designed
  schedules: double-gap failure at one block forces a pure form
  a·3^d ≡ −1 (mod 2^(g+1+d')) with small a (a determinant identity in
  the toll constants 2^g − 1), and two pure forms at the designed
  spacing force an exact 3-power relation killed by size. Composes
  with the toll-corrected deficit criterion toward a designed-word
  kill strictly outside the parametric wedge. Lead language
  throughout.
tags: []
sources: []
status: open
created: 2026-08-01T02:05:00Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g1_tower_kill_l527/routes/pair_rigidity_saturation

[[research/spine_potential/g1_tower_kill_l527/routes/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/pair_rigidity_saturation/evidence/_index|evidence/]]: Exact-integer legs for the pair-rigidity lead: the two-gap forced
factorization on real toll residues, the full-period pure-form
census with exact 3-power rigidity of close pairs, the
designed-schedule scan, and the design-freedom statistics; stdlib
only, exit 0 = green.

***

**Status: open. Tier 0 — an author-recorded exploratory lead, not a
claim of record. Consumes at live tiers:
[[theory/g1_tower/L604_toll_transfer_seed_lift/_index|L604]] (tier 0,
candidate proof — the least toll residue, the seed lift, and the
adjacent-gap lemma this generalizes); serves the one open input of the
toll-corrected deficit criterion on
[[research/spine_potential/g1_tower_kill_l527/routes/tracking_dictionary_excess_census/_index|tracking_dictionary_excess_census]]
(the saturation demand). Map placement: like
[[theory/g1_tower/L605_toll_selected_subcritical_family/_index|L605]], the
conclusion is a designed-word kill — the clearance-rate map's rate-law
gap (g1) demands REALIZED divergent orbits and does not move; no map
entry moves on this entry alone.**

## The posed sub-problem

Prove the pair-rigidity saturation lemma: let `α = log₂3`, fix
`(R, β) = (6/5, 3/10)` and `c = 3/20`, define the designed word by
`d_{i+1} = ⌈R·d_i⌉`, `G_i = ⌈β·d_i⌉`, `d₀ ≥ 24`, with gap
`g_i ∈ {G_i, G_i+1}` chosen saturation-first (a gap with
`r ≥ 2^{g+⌈c·d_{i+1}⌉}` if one exists, else `G_i`). Then no two
consecutive blocks are unsaturated past an explicit threshold — the
saturation demand `ρ_i ≥ g_i + c·d_{i+1}` at at least every other
block, with all constants effective. Then compose with the
toll-corrected deficit criterion at the fixed shape (the L605-pattern
bookkeeping: DIV*, sub-criticality, carry contraction, anchor-pd in
the TENDING form) into: the designed `(6/5, 3/10)` word — the corpus
rent-schedule shape, strictly outside the parametric wedge
(`R(1+β) = 1.56 < α`), where L605, THEOREM R2, and N1 are provably
silent — has no nonnegative realizer.

## Mechanism

**Same-`d` two-gap elimination.** Failure of the saturation threshold
at BOTH gaps `g, g+1` of one block `(d, g, d')`, threshold
`j = ⌈c·d'⌉`, gives two instances of L604's law:
`m₁·2^{g+d'} = ρ₁·3^d + (2^g − 1)` and
`m₂·2^{g+1+d'} = ρ₂·3^d + (2^{g+1} − 1)` with `ρ₁ < 2^{g+j}`,
`ρ₂ < 2^{g+1+j}`. Eliminating `3^d` leaves
`Δ' = ρ₂(2^g − 1) − ρ₁(2^{g+1} − 1)` divisible by `2^{g+d'}` while
`|Δ'| < 2^{2g+j+2}`, so for `j ≤ d' − g − O(1)` the determinant
vanishes; `gcd(2^g−1, 2^{g+1}−1) = 1` then forces one shared odd
`a < 2^{j+1}` with `ρ₁ = a(2^g−1)`, `ρ₂ = a(2^{g+1}−1)`, and
back-substitution yields the PURE FORM
`a·3^d ≡ −1 (mod 2^{g+1+d'})`. At `j = 0` this forces `a = 1` and
recovers L604's adjacent-gap lemma (`v₂(3^d + 1) ≤ 2`) with a
strengthened modulus — the elimination is the exact `j > 0`
generalization of that lemma.

**Cross-`d` rigidity (the gap principle).** Two pure forms at depths
`d < e = d + s` reduce (mod the smaller modulus `2^{κ_d}`,
`κ = g+1+d'`) to `a ≡ 3^s·b (mod 2^{κ_d})`; when both sides are below
the modulus (no wrap — at the shape, `sα + cRd + O(1) ≈ 0.53d` against
`κ_d ≈ 1.5d`) the congruence is an exact integer equation
`a = 3^s·b`, forcing `3^s ≤ a < 2^{⌈cd'⌉+1}`, i.e.
`s·α ≤ cR·d + O(1)`. The designed consecutive spacing
`s = ⌈Rd⌉ − d ≈ 0.2d` violates this — `(R−1)α = 0.317 > cR = 0.18` —
so consecutive double failures are impossible. The three strict
inequalities at the shape: `(R−1)α = 0.317 > 0.18 = cR` (inner-branch
kill), `β + cR = 0.48` against the Δ'-forcing window `d' − g ≈ 0.9d`
(comfortable), `(R−1)α + cR² = 0.533 < 1.5 = β + R` (no wrap).

**The forbidden annulus (quantifier honesty).** The elimination does
NOT exclude 3-power towers of failures at spacings `≤ (cR/α)d ≈ 0.11d`
(clusters riding `a, 3a, 9a, …`); the lemma wins because the designed
spacing `0.2d` exceeds the tower span, not because failures are rare.
Named verification points before any mint: (i) the `O(1)` terms in the
three inequalities under exact `⌈⌉` bookkeeping; (ii) the both-gap
forcing when `j` is at its ceiling; (iii) the criterion's consumption
at the taken gap (`δ̂_i ≥ 0` holds at all large `i` at this shape:
`δ̂_i/d_i → 0.4248`; saturated blocks give
`ρ_i − δ_i ≥ (β + cR − 0.4248)d_i − O(1) → ∞`, meeting the door's
per-word ledger figure `j/d = 0.125` for this shape with margin).

## Sign-site

The `+1` of `3x+1` enters three times and the mechanism spends at it
twice: the input class is nonempty only because the toll constants
`2^g − 1` are nonzero (delete the `+1` and `m·2^{g+d'} = ρ·3^d` is
impossible by parity); the determinant `Δ'` is bilinear in the toll
constants, and the coprimality of adjacent-gap carries pins the shared
factor; the pure form's `−1` is the descendant of `2^g − 1` after the
odd part factors out, and at `a = 3^u` it is what makes
`v₂(3^{d+u} + 1) ≤ 2` bite. The instrument excludes PAIRS at designed
spacings — a two-point 2-adic digit statement for `3^{−d}`, inside the
instrument class the
[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|break_ledger_rate]]
door's saturation-demand record names as the proven path; the door's
escape-(ii) wall on SINGLE events stands untouched, and the
fixed-look-ahead ceiling on `w*` (`g ≡ 1`, where `β → 0` and this
shape's algebra fails) stands untouched.

## Published-shelf context (the demand's field sweep, recorded)

The saturation demand's published shelf was swept field by field and
confirms the door's assessment; the durable verdicts: Stewart-class digit
bounds die three ways (count-vs-run shortfall by a factor
`C·log d/(1−c) → ∞`; no bottom-window transfer — the positive-power
representative of `3^{−d} mod 2^k` has exponent exponential in the
digit height; the (*) coefficients carry unboundedly many digit
blocks); Furstenberg ×2/×3 rigidity (Shmerkin, Wu) emits polynomial
counts for FIXED invariant targets and exceptional-parameter
dimensions, never statements about the diagonal family of shrinking
cylinders the demand poses — though ineffectivity per se would not
block schedulability (a density-1-over-`d` statement, even
ineffective, would suffice: the designer chases good depths inside
windows `[Rd, (R+ε)d]`); the tower-sparse full-avoidance construction
(Lagarias, ternary expansions of powers of 2, Thm 1.2) is the standing
caution that thin exponent sequences can be uniformly bad — a proof
must consume the designed depths' geometric density, which is exactly
what the pair elimination does; Gelfond/Mauduit–Rivat digit
correlation and subgroup exponential sums both sit in regimes
(polynomial density; segment length `≥ q^δ`) unboundedly far from the
demand's logarithmic-length segments; the full-period census is exact
and elementary (`#{d in a period : residue < 2^A} = 2^{A−2}`) — all
hardness is localization, and pairs localize for free.

## Standing obligation — DISCHARGED (survey-level novelty pass)

The owed literature pass keyed to `3^n ≡ −a (mod 2^k)` with small `a`
was swept across five lanes (generalized Ramanujan–Nagell; order/dlog
structure; two-instance gap principles; covering congruences; the
same-`d` two-form elimination). Verdicts: the cross-`d` rigidity's
ENGINE is printed in three costumes — Bennett 2001 ("On some
exponential Diophantine equations of S. S. Pillai", display (3.5) +
Lemma 4.1: the v₂-side two-instance modulus forcing), Beukers 1981
(Acta Arith., generalized Ramanujan–Nagell I, Lemmas 4/6/8: the 2-adic
gap principle and Padé determinant), de Weger (CWI Tract 65, §3.9/3.11:
the pure-form frame, digit-randomness assumed) — but its STATEMENT (two
pure-form hits with free small cofactors at spacing `s` force
`a_d = 3^s·a_e` exactly) is located in no print; the same-`d` two-gap
elimination (nested moduli, coprime Mersenne coordinates, pure-form
conclusion) is unlocated in any costume and is the more distinctive
step; no print supplies the threshold both-gap forcing free (the p-adic
two-log shelf misses the bulk event by a structural factor ≈ 330 with
the two-log `E` parameter pinned at 3). Novelty risk for the mint: LOW
as posed — with the wording caution that the bare arithmetic core, if
ever stated in isolation, is assemblable from printed standard moves:
the mint should present the core as elementary-and-assembled, in the
toll frame, with the citation set above attached. Both halves of the
original caution sentence are confirmed: the engine exists in costume,
the composition with the toll machinery has no print trace.

## Evidence

[evidence/pair_rigidity_probe.py](evidence/pair_rigidity_probe.py) —
exact integers: TEST1, the forced factorization + pure form on all 28
double-failure instances in the scanned box (`d ≤ 35`, `g ≤ 10`,
`d' ≤ 43`, relaxed threshold `j = d'−g−3`), zero exceptions; TEST2,
the full-period census at `κ = 22`, `A = 9` (exactly `128 = 2^{A−2}`
pure-form depths) with all 61 no-wrap close pairs satisfying the exact
3-power relation `a_d = 3^{e−d}·a_e`, zero violations; TEST3, the
designed schedule from `d₀ = 20` through `d = 12,629` with zero
totally-failing blocks (min best-margin `ρ−(g+j) = 19`).
[evidence/design_freedom_stats.py](evidence/design_freedom_stats.py) —
the demand's measured slack on rigid schedules (both shapes,
`d = 24..1500`): zero failures at every `c ≤ 1/2`, min margin
`(ρ−g)/d' ≥ 0.8667`, design-window statistics at `c ≥ 7/8` (`W ≤ 5`
recovers all failures), longest in-window zero-run within
`log₂d' + 13` bits.
