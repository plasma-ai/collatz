---
name: research/spine_potential/no_divergent_orbit_l529/routes/entry_ceiling_ladder
desc: |
  Route candidate: kill the sub-linear score band from the bottom up
  by an occupancy-ceiling ladder. Through the occupancy dictionary
  (L327, L343 and L547 tier 0) rung A kills every profile
  beta < 1/(A+2), and the full ceiling ("O(log X) odd points below
  X") is equivalent modulo the score dichotomy to "the band is
  seedless" — a strengthening of Garcia-Tal's power-saving count
  (their window bound (6)); no o(X^epsilon) count was found in print.
  Fixed-modulus sieves cannot close it (L327 fence): the closer must
  couple occupancy across scales. Tier 0.
tags: []
sources: []
status: open
created: 2026-08-01T01:00:00Z
updated: 2026-10-07T22:36:13Z
---

# research/spine_potential/no_divergent_orbit_l529/routes/entry_ceiling_ladder

[[research/spine_potential/no_divergent_orbit_l529/routes/_index|..]]

***

**Status: open.** Route candidate, tier-0 throughout. The target
stratum is the
sub-linear score band: E-words (theta -> +infinity, summable deficit)
whose odd-point count below the p-th odd time grows like p^beta,
beta < 1 -- the residual enemy ground after the score dichotomy
narrows E and the linear strata fall to their own instruments.
Corrected 2026-10-07: the desc had called the full ceiling a
strengthened Garcia-Tal "with no published partial"; the held paper's
window bound (6) and Corollary 1 (p. 249) already give a power-saving
count of a divergent orbit's points below X, so what print lacks is
an o(X^epsilon) count.

## The coordinate (band = occupancy)

The band-D form of seedlessness reads on one rational series at two
completions: for every n >= 1 and strictly increasing (k_p) with the
named profile, n + Sigma_p 2^{k_p} 3^{-p} != 0 in Z_2 while the series
converges in R. The R-side term profile is the grade. The occupancy
dictionary (read live: L327, L343 and L547 tier 0):
L327 (occupancy criterion and capacity),
L343 (dwell cap), L547 (logarithmic corset) convert the band's profile
into cumulative dyadic occupancy Sigma_{j<=y} V_j of the blocks
B_j = [2^j, 2^{j+1}): a band realizer at profile f(p) = p^beta forces
return counts R_j >~ j^{1/beta - 2}.

## The ladder (each rung an increment with named prey)

- **Rung A.** (X-SUB-A): every divergent positive T-orbit has
  R_j <= j^A for all sufficiently large j (equivalently, with L343's
  dwell cap, V_j <= (4/3) j^{A+1} + O(j^A)). Rung A kills every
  profile beta < 1/(A+2); the rungs exhaust the band's polynomial
  bottom.
- **The full ceiling.** (X-SUB-full): every divergent positive T-orbit
  has Sigma_{j<=y} V_j = O(y) -- equivalently O(log X) odd points
  below X. By the occupancy dictionary this is EQUIVALENT, modulo the
  score dichotomy (tier 0, its held inputs at their ledger tiers -- see
  [[research/spine_potential/no_divergent_orbit_l529/leads/realized_score_dichotomy/_index|realized_score_dichotomy]]),
  to "E-SUB is seedless": the whole band in one orbit-side sentence,
  and exactly the ghost's own count (L34, tier 1: the ray has O(log N)
  points below N).

**The honest price.** FLOOR (L683, tier 0, read live) gives
Sigma V_j 2^{-j} < infinity; the ceiling demands an EXPONENTIAL
strengthening of the only global occupancy theorem the corpus holds.
This is not an estimate to sharpen but a mechanism to find, and L327's
structural-localization fence (tier 0) prices the mechanism class: any
fixed-modulus sieve caps per-block density at a constant and can never
deliver even summability -- the closer must couple occupancy across
scales.

**Coupling candidates, cheapest first.** (1) The induced-map
bootstrap: apply the FLOOR/dichotomy argument to the first-return
system on B_j -- the return orbit is again a deterministic integer
sequence; the posed question is the induced map's deposit product.
(2) The return law: consecutive in-block values satisfy
2^e x' = 3^a x + rho exactly (L146(P3), tier 0) with e ~ a log2 3 on
near-critical excursions, so R_j large means many near-solutions of
2^e x' - 3^a x = rho with x, x' in B_j -- a per-scale rigidity
question to be posed WITHOUT anchored linear-forms input (the
non-anchored lane is the 2-adic digit/coset geometry).

## Posed sub-problems (in order)

1. **The sub-linear ghost calibration (the first cheap probe; decides
   the route's floor).** Build the L34(d)-style ghost ray at profile
   p^{1/3} and decide its L32 class-A membership (L34 and L32 tier 1,
   read live). Either verdict re-prices the band: membership
   means the band's kill MUST consume an input the ghost lacks beyond
   the axioms' slack (naming exactly which occupancy statements are
   ghost-blind); non-membership locates the axiom the sub-linear
   profile already violates -- a free fence.
2. **The epsilon-ceiling demonstration.** The weakest nontrivial rung
   (any A) proved by either coupling candidate -- the proof-of-concept
   that scale coupling is achievable.
3. **The rung ladder to the full ceiling**, with the strengthened-GT
   statement (see
   [[research/spine_potential/no_divergent_orbit_l529/leads/strengthened_gt_ceiling/_index|strengthened_gt_ceiling]])
   as the terminal form.

## Map (the band's death, end to end)

1. HELD -- L315 (tier 2, read live): L529 read on words through the
   three-kill decomposition.
2. HELD -- L683 (tier 0, read live): FLOOR on every divergent positive
   T-orbit.
3. HELD -- L146(P3)/L147(c) (tier 0, read live): the affine channel and
   the side law.
4. GAP (small) -- mint the
   realized score dichotomy as a claim of record: L529 iff no E-word is
   seeded; E isolated, everything below the band dead. (Absorbs the
   greedy block-band family's kill target; the mutual-redundancy flag
   is recorded on both entries.)
5. GAP (the linear strata; owners as filed) -- periodic cells PAID
   elementary (a periodic DIV* word's seed is the cycle rational
   C/(2^H - 3^D) with negative denominator: the L147(c) side law read
   on the tape); quasi-affine cells conditional on the standing VW
   import inside its density window; structured non-QA families on
   their own routes (corridor, drift rungs, rent bridge); unstructured
   linear -- NO OWNER, a named hole, strictly easier than the band
   (exponential per-block thinness, fixed effective modulus per
   rational density; every X-SUB instrument below also serves it).
6. GAP (the band; owner: THIS route) -- the entry-ceiling ladder:
   calibration probe, epsilon-ceiling, rungs, full ceiling.
7. ASSEMBLY -- 4 + 5 + 6 give "no E-word is seeded", the realized half
   of the tape form; with link 1 the kernel closes L529.

Honesty clause: links 5 and 6 each contain a no-instrument cell
(unstructured-LIN; the meso-band short of the full ceiling) -- the map
does not shorten the war, it names where the war is in one coordinate
(the score/occupancy profile) with the dead ground subtracted.

## Fences

Fixed-modulus sieves are dead for the closer (L327's localization
fence, tier 0) -- do not re-walk. No anchored effective engine: no
linear-forms lower bounds on |2^e - 3^a| anywhere in the route; the
rigidity question of coupling candidate (2) must be posed in the
2-adic digit/coset lane. The band is not the integer slice of any
fixed-rotation coding statement (band words are unbalanced), so
Sturmian/rotation-theoretic bridges to the band are pre-killed at
statement level.

## Lens

Completion pair: one rational series read at two completions -- the
band-D form's Z_2 sum against its R-side convergence, the grade being
the R-side profile. Sign-site: rho-positivity orients the returns (the
return law's rho > 0, L146(P3) tier 0), and the fence arithmetic
spends L683 (tier 0) and L147(c) (tier 0). Ghost: the ladder's
statements count DISTINCT INTEGERS in dyadic blocks and consume the
exact return identity -- block capacity over actual integers is the
input the ghost ray's abstract points lack (L34, tier 1); the
calibration probe makes this fence quantitative before the route
spends on rungs. Twin: the occupancy dictionary transports (identity
side), but FLOOR has no twin counterpart (L683's scope note) and the
side law flips -- the kill is divergence-side, wall-scoped; no cycle
content.
