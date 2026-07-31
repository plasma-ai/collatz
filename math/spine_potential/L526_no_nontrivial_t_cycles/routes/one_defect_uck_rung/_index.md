---
name: spine_potential/L526_no_nontrivial_t_cycles/routes/one_defect_uck_rung
desc: |
  Open route: the cell-general one-defect exclusion -- every one-defect
  perturbation of a periodic comb collapses against its circuit conductor
  to a six-monomial 2-3-Mersenne relation that is m-free at fixed cell;
  the posed theorem (no such configuration is integral at any Delta > 0
  cell) would be the first uniform-in-m exclusion on a primitive word
  family, the bottom-band rung of the g3 instrument. Lead language
  throughout.
tags: []
sources: []
status: open
created: 2026-07-29T21:11:00Z
updated: 2026-07-30T06:29:45Z
---

# spine_potential/L526_no_nontrivial_t_cycles/routes/one_defect_uck_rung

[[spine_potential/L526_no_nontrivial_t_cycles/routes/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/routes/one_defect_uck_rung/evidence/_index|evidence/]]: Machine evidence for the one-defect rung: the identities the route's
material consumes, re-verified on freshly generated data (block
identity, six-monomial collapse display of record, the (7,11) twin
that makes the Delta > 0 fence load-bearing), the infinite-tail and
cyclic-invariance lemmas that make a bounded enumeration exhaustive,
the five-step exclusion battery run exhaustively at small cells, the
soundness of the size step's m-free regime inequality, and the exact
scan reproducing the one-defect census with the K-bounded-domain
infiniteness witness.

***

**Status: open.**

A researched approach to the g3 gap's uniformity demand from the bottom
band. Tier-0 throughout; tiers below are read live from `math/lemmas.md`.

## The block identity (the family's foundation)

For a word with blocks at positions `t_1 < ... < t_m`, excesses
`h_b >= 1`, and `e_b = t_b + (h_1 + ... + h_{b-1})`:

    S(w) = 3^K - 2^A + SUM_{b=1..m} 2^{e_b} (2^{h_b} - 1) 3^{K - t_b},

hence for a positive cycle minimum `n` at its cell,
`(n+1) Delta = SUM_b 2^{e_b} (2^{h_b} - 1) 3^{K - t_b}` with all `m` terms
positive, 2-adic valuations strictly increasing, 3-adic weights strictly
decreasing. Verified exact on 4000 random words plus the classical cycles
of both signs; `v_2(n+1) = t_1` falls out in one line (the first block's
position is the 2-adic depth of the minimum), and with `t_m = K` the mod-3
image bit reads off the last excess parity -- prefix data 2-adic, suffix
data 3-adic: the two-completion pinch is the identity's own anatomy. It
speaks through [[g0_cycles/L2_cycle_equation_admissibility/_index|L2]]
(tier 2). A false-mint guard rides the degenerate case: the balanced-comb
collapse `n + 1 = 2^k (2^h - 1)/D(C)` is m-free but comb words are
non-primitive, and the resulting "theorem" is Steiner's 1977 one-circuit
result plus the non-primitivity collapse -- never to be minted as new
mathematics.

## The one-defect collapse

Family: `m - 1` identical circuits `(k, h)`, one defective circuit
`(k + kappa, h + eta)` at block position `b0`, words `C^{b0-1} C' C^{m-b0}`
-- PRIMITIVE, cell `K = mk + kappa`, `A = m(k+h) + kappa + eta`. Against
the circuit conductor `D(C) = 2^{k+h} - 3^k` the sum collapses to a
bounded-term relation: `D(C) (n+1) Delta` equals six signed 2-3-Mersenne
monomials. The display of record (a machine-caught transcription repair of
the survey's original; verified exact on 8010 configurations,
`m <= 5`, `k, h <= 4`, `|kappa|, |eta| <= 3`, all `b0`):

    D(C) * S(w') =
        (3^k - 2^k) * [2^{(b0-1)(k+h)} 3^{(m-b0+1)k+kappa} - 3^{mk+kappa}] +
        D(C) * (3^{k+kappa} - 2^{k+kappa}) * 2^{(b0-1)(k+h)} 3^{(m-b0)k} +
        (3^k - 2^k) * 2^{(b0-1)(k+h)+k+kappa+h+eta} * [2^{(m-b0)(k+h)} - 3^{(m-b0)k}]

(add `D(C) * Delta'` for the `(n+1)` form). Structure to read off: `m`
enters ONLY through the exponents `mk` and `m(k+h)` -- that is, through
the cell `(K, A)` itself -- so at a fixed cell the deciding relation is
m-free; the defect position `b0` enters only through geometric-monomial
exponents, exactly as the area-1 proof's defect position entered its
rotation identity. Degenerate-subsum ties are impossible (distinct
bidegrees, unique factorization); conductor ties `D(C) | 2^s - 1` fall to
the Pillai-list closure of the comb case.

## Distinctness from the single-seam shell (the quantifier argument)

[[g0_cycles/L587_single_seam_shell_all_magnitudes/_index|L587]] (minted,
candidate proof awaiting audit; depends on tier-1 inputs
[[g1_tower/L328_rhin87_effective_measure/_index|L328]] and
[[g0_cycles/L372_area1_shell/_index|L372]], read live) excludes
single-seam moves at every magnitude -- at CONVERGENT-LEVEL cells, on
Christoffel-necklace base words that are letter-invalid after the move,
collapsing against the convergent conductor `D_{j-1}` whose Wronskian
right side is ONE monomial (three monomials total). This route's family is
CELL-GENERAL: periodic-comb base words in the bottom band, letter-valid
and primitive, collapsing against the circuit conductor `D(C)` whose
analogue identity has a TWO-monomial right side per comb segment (six
monomials total), with the cell itself moving with `(kappa, eta)`. The two
word families are essentially disjoint even where cells coincide -- at
convergent cells `gcd(p_j, q_j) = 1` forces `m = 1`, and the families
differ in letter-validity outright -- and no statement subsumes the other:
they share only the collapse TEMPLATE (multiply by an auxiliary conductor,
regime-split the defect position, aim the large-parameter closure at
[[g1_tower/L328_rhin87_effective_measure/_index|L328]] — prospective,
not yet a proved closure on either home), which is the
s-unit ascent architecture itself. This route is that template's
bottom-band instantiation; the shell is its top-band one.

**Door transport note (the owning front's cross-reading).** In cell
coordinates this route is the one-defect instance of the
[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/_index|area_r_usable_depth_collapse]]
door's collapse template: D(C) plays D_{j−1}, the six-monomial relation
plays the depth continuant's collapse, the regime split over b0 plays
the door's seam-spread frames, and the posed large-parameter
inequalities on both sides are INTENDED to be L328-closable — a
prospective closure, unproved: no committed leg on either home yet
consumes L328, and the wording is candidate-strength until the cover
predicates and their implications are proved. The door's 2.9 machinery does NOT transport as theorems (its
selector consumes the convergent ladder's (W)/(G) data, which has no
comb analogue yet); what transports is the battery ORDER — size first,
valuation second, gcd last — and the door's normalization lesson (the
T-form ruling on L618's size law). Cross-reading only; no mint rides
this note (the front's ruling: audit debt first, pool #6 horizon).

## Posed sub-problem

Prove: no one-defect configuration at any `Delta > 0` cell has
`S(w')/Delta` a positive integer -- uniform in `(m, cell, b0)`. Battery:
size bound, 3-adic pin (late `b0`), 2-adic pin (early `b0`), CRT join at
the seam (folded via `2^A == 3^K mod Delta`), head-fold with the pair
block; regime-cover conditions as inequalities in the cell data,
L328-closable for large cells, finite exact scans at failures. Empirical
state: exhaustive over all one-defect configurations with `m <= 8`,
`k, h <= 6`, `|kappa|, |eta| <= 4` at `Delta > 0` cells -- 52,921
configurations, ZERO integral fixed points of either sign. A K-bounded
extension of this scan is ILL-POSED: fixed `K` does not bound the
domain -- for every `h >= 1` the parameters
`(m, k, kappa, eta, b0) = (2, 1, 1, 0, 1)` give a valid primitive word
`(1, h+1, h+1)` at `K = 3`, `A = 3 + 2h`, `Delta > 0` (an infinite
family at fixed `K`; `evidence/parameter_bounded_scan/` verifies the
census reproduction, the family's validity over its first 100 members,
and the twin fixture exactly: `(K, A, Delta, S) = (7, 11, -139, 2363)`,
mirrored minimum 17) -- and the five battery steps carry no exact
predicates in this entry yet. First cheap probe, re-posed: state the
exact predicate of each battery step (size / PIN3 / PIN2 / CRT / fold),
then tabulate the cover table over a PARAMETER-bounded domain
(`m, k, h, kappa, eta, b0` bounds extended beyond the census box) --
never a K-bounded one; the cover table is the theorem's skeleton.

## What its landing buys

The first uniform-in-m cycle-exclusion theorem on a primitive word family
-- the correct first rung of a g3 instrument that consumes
`Delta = 2^A - 3^K > 0` uniformly in `m`, on ground where published
four-term S-unit theory is empty and counting is fenced off (the recorded
ineffectivity obstruction on the s-unit closer stands; this route attacks
member-by-member in closed strata, never by counting).

## Lens

Sign-site: `Delta > 0` cell selection; the mirror statement is FALSE at
`(7, 11)` -- the twin's 17-cycle inhabits the `Delta < 0` one-defect
family (machine-checked reconstruction) -- so the route is a genuine
sign-consumer, not a sign-blind scheme.
