---
name: research/spine_potential/g1_tower_kill_l527/routes/sibling_v3_finite_flip_rigidity
desc: |
  Mint pose (candidate proof, tier 0, audited on this ladder):
  finite-flip rigidity on the free-filler terrain — sibling seed
  differentials are signed 2-3 S-unit monomial sums with strictly
  increasing distinct 3-exponents, so every Hamming-finite fiber
  holds at most one 3-integral seed; integer branches are isolated.
  Scope fixed at fiber level; Bernstein 1994 monomial input; only
  the counting corollary corpus-new. B2 (infinite flip distance) is
  the whole remaining obstruction.
tags: []
sources: []
status: open
created: 2026-07-31T11:15:00Z
updated: 2026-10-07T21:03:37Z
---

# research/spine_potential/g1_tower_kill_l527/routes/sibling_v3_finite_flip_rigidity

[[research/spine_potential/g1_tower_kill_l527/routes/_index|..]]

***

**Status: open route (tier 0 throughout, author-recorded; the candidate
proof survived a fresh-context adversarial audit at this ladder's own rung —
no step breaks; one mandatory scope correction and one attribution
obligation, both folded below). Mint decision belongs to the L527 program.**

Vocabulary: "Hamming-finite fiber" = one finite-flip equivalence class
(countable); "family" = the full free-filler choice continuum
`{100,010}^infinity` over one admissible schedule.

## The pose (the family terrain's first realizer-counting statement)

> **CANDIDATE (finite-flip rigidity / realizer counting).** Fix an
> admissible schedule of
> [[research/spine_potential/g1_tower_kill_l527/leads/collision_firing_boundary/_index|collision_firing_boundary]]'s
> free-filler family, the slot design part of the family data. For family
> words `w, w'` differing at a finite nonempty slot set `F`,
> `nu(w') − nu(w) = Sum_{i in F} eps_i 2^{p_i} 3^{−e_i}` with
> `e_i = O_{p_i+2}` choice-invariant and strictly increasing across `F`;
> hence the difference is a nonzero rational with `v_2 = min p_i` and
> `v_3 = −max e_i < 0`. COROLLARY (counting): every Hamming-finite fiber
> contains at most one word with seed in `Z_(3)`; in particular at most one
> with a nonnegative-integer seed — integer branches are isolated in the
> flip metric, and the fiber-to-seed map is injective. The arithmetic is
> unconditional and effective (no Baker/S-unit-equation input); reading the
> corollary inside DIV*-and-H1 inherits the family terrain's tier-0
> conditionality. HONEST LIMIT: fibers are countable, the family is a
> continuum; rigidity input for a limit composition, never a kill alone.

**Mandatory scope form:** the statement quantifies "between words of one
free-filler fiber", never "between H1-legal words" — the strong reading is
false and never needed; the grammar holds by construction at fiber level.

**Attribution:** monomial input = Bernstein (Proc. AMS 1994) first
difference (outward) =
[[research/spine_potential/g1_tower_kill_l527/routes/band_return_seed_floors/_index|band_return_seed_floors]]
/
[[research/spine_potential/g1_tower_kill_l527/leads/family_seed_cantor_avoidance/_index|family_seed_cantor_avoidance]]
carry differentials (inward); mechanism folklore ultrametric; only the
fiber-counting corollary is claimed new, and only corpus-new plus
apparently-unpublished (nearest published neighbors each off on a named
axis: Terras 1976, Monks–Yazinski 2004, Tao 2011, Wirsching LNM 1681,
Lopez–Stoll 2009), never method-new.

## Evidence the pose stands on (machine-checked, exact arithmetic; tier-0
rung)

Neither the drivers behind the counts below nor the audit's report is
retained with this page, so both are author-recorded and cannot be
re-run from the tree.

- Single-swap differential formula: 1,000/1,000 irregular exact contexts.
- 558,144 branches across six genuine-orbit families: 558,138 nonempty
  differences with the predicted unique-minimum valuation; exactly one
  integer branch per family.
- The distinct-exponent hypothesis is load-bearing: the mutation with a
  duplicated exponent and opposite sign cancels exactly.
- Proof walked line-by-line under adversarial audit: the valuation step is
  airtight (fiber-invariant strictly increasing 3-exponents,
  eventually-constant partial differences, no infinite-sum interchange,
  complete rationality case split).
- Kill-shape recorded so nobody re-walks it: mixed-gap slot designs collide
  valuations exactly (1 + 8 = 9); uniform-gap enlargements survive with a
  constant shift.

## Map sketch

1. **Tape coordinates (HELD —
   [[theory/spine_potential/L687_tape_form_g1_horn_minimal/_index|L687]] proved tier 0,
   [[theory/spine_potential/L689_tape_form_conjecture/_index|L689]] proved tier 0,
   read live at filing).** L527 ⟺ TIF*_min: every H1 word's seed has
   infinite binary support; no DIV* hypothesis.
2. **Per-fiber counting (this route's pose; tier-0 candidate).** Within any
   free-filler family, each Hamming-finite fiber holds at most one
   3-integral seed. Gap: none at fiber level (audited); owner: L527 program
   (mint).
3. **B2, the whole remaining obstruction (GAP; owner: g1,
   measure-extraction fold).** Upgrade per-FIBER to per-FAMILY: two words at
   infinite flip distance cannot both have 3-integral seeds — equivalently
   the 2-adically convergent S-unit series `Sum eps_i 2^{p_i} 3^{−e_i}`
   (exponent ratio ~8/3 per slot) is never a nonzero 3-integral rational.
   Named body: 2-adic Tschakaloff-genre near-integrality; print doors:
   p-adic Tschakaloff/q-series irrationality (Bundschuh–Väänänen–Duverney
   genre) and rational-base rigidity (Mahler Z-numbers;
   Akiyama–Frougny–Sakarovitch). A genuine open wall: linear-exponent
   2-adic S-unit series have no published integrality classification.
4. **Coverage gap (named; owner: L527 program — where any kill hope honestly
   dies today).** TIF*_min quantifies over ALL H1 words; the free-filler
   families cover only the slot-structured stratum. Even with B2 paid
   family-wide, the filler-free residual (the saturation word of
   [[theory/g1_tower/L614_supply_side_positional_saturation/_index|L614]], read live: proved
   tier 0; the ghost shapes) is untouched by construction, and no universal
   cap rides a single complexity stratum. The composed reach of 2+3 is: the
   family terrain dies. Realizer-counting on the residual needs a different
   certificate genre; this route's role is link 2 of the storage path.

## Reformulation quarry rider

B2 restated map-free — "a 2-adic limit of signed 2-3 S-unit monomials with
strictly increasing 3-exponents and 2-exponents growing ~3x faster is
3-integral only if the sign sequence is eventually zero-flip" — is
EQUIVALENT to the family-terrain statement (same series, both directions by
the finite-flip dictionary above), and analogous to but strictly short of
Mahler's Z-number problem (no proved bridge either way; bridge obligation:
relate base-8/3 sign expansions to `(3/2)^n mod 1` orbits, undischarged).
Implication direction: proving the reformulation proves B2 on the terrain;
nothing published implies it.

## Lens accounting

Completion pair: Z2-side classification spending on the secondary pair Z3
(3-adic least-residue coordinates of seed differences); it earns no
archimedean leverage and says so. Sign-site: the +1 is spent at every
flipped slot's deposit letter — each monomial `2^{p_i} 3^{−e_i}` is one
Mersenne-weighted deposit letter of the
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601]] stream; at `c = 0` every
differential vanishes identically (all sibling separations vanish). Ghost:
ghost-admitting as a standalone kill (slot-free words sit in singleton
fibers where it is vacuous); under the design law it is exactly the
class-splitting certificate genre — classification ammunition, tagged as
such. Twin: transports verbatim riding `x − 1` (differentials negate, `v_3`
unchanged); no cycle-kill claim, so the twin fence is never tripped.
