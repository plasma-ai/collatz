---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung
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
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/evidence/_index|evidence/]]: Machine evidence for the one-defect rung: the identities the route
consumes, re-verified on freshly generated data (block identity,
six-monomial collapse, the (7,11) twin), the infinite-tail and
cyclic-invariance lemmas that make a bounded enumeration
exhaustive, the five-step exclusion battery at small cells, the
size step's soundness checks, the exact scan reproducing the
one-defect census with the K-bounded-domain infiniteness witness,
and the exact negative-conductor m-bound check behind S3.

***

**Status: open.**

A researched approach to the g3 gap's uniformity demand from the bottom
band. Tier-0 throughout; tiers below are read live from `collatz/lemmas.md`.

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
speaks through [[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2]]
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

[[theory/g0_cycles/L587_single_seam_shell_all_magnitudes/_index|L587]] (minted,
candidate proof awaiting audit; depends on tier-1 inputs
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] and
[[theory/g0_cycles/L372_area1_shell/_index|L372]], read live) excludes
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
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] — prospective,
not yet a proved closure on either home), which is the
s-unit ascent architecture itself. This route is that template's
bottom-band instantiation; the shell is its top-band one.

**Door transport note (the owning front's cross-reading).** In cell
coordinates this route is the one-defect instance of the
[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/_index|area_r_usable_depth_collapse]]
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

## The size step's regime inequalities (S1-S3, the complete m-story)

The battery's step 1 carries exact per-regime inequalities in the cell
data and the two circuit conductors — the skeleton the posed sub-problem
asks for — with the `m`-dependence resolved on both conductor signs.
Blocks of the displayed rotation are `(l_c, g_c)` with
`t_b = l_1 + ... + l_b`, `H_b = g_1 + ... + g_b`, `e_b = t_b + H_{b-1}`;
each block carries its own circuit conductor
`D_c = 2^{l_c+g_c} - 3^{l_c}` (for the repeated circuit this is the
route's `D(C)`), and certificates are issued on the rotation carrying a
maximum-excess block last, `H = g_m = max(h, h')` — the infinite-tail
lemma's rotation.

**S1 (exact sufficient condition).** From the positive block identity,
`rho = 3^K - 2^{A-H} + Head` with
`Head = SUM_{b<m} 2^{e_b}(2^{g_b} - 1) 3^{K-t_b}`, so `rho < 3^K + V`
with `V := SUM_{b<m} 2^{e_b+g_b} 3^{K-t_b}`. If `3^K + V <= 2 Delta`
then `0 < rho < 2 Delta`; and `rho = Delta` would say the fixed point is
`n = 1`, i.e. the word traverses the trivial cycle, forcing it to be a
power of the single letter `(2)` — excluded by primitivity for
`K >= 2`. Hence `Delta` does not divide `rho`: the size step's
conclusion.

**S2 (the m-free form, at `D(C) > 0`).** `V` telescopes: with
`r_c := 3^{l_c}/2^{l_c+g_c} = 3^{l_c}/(3^{l_c} + D_c)`,
`v_b := 2^{e_b+g_b} 3^{K-t_b} = 2^A PROD_{c>b} r_c`, and every block but
one is `C`, so `D(C) > 0` — equivalently `r_C < 1` — makes the head sum
geometric and its bound loses every trace of `m`. Cleared of
denominators (`D := D(C) > 0`, `N := 2^{k+h}`): the size step's
conclusion holds whenever either

    (A)  h' >= h  and
         3^K 2^{k'+h'} D + 2^A 3^{k'} N <= 2 Delta 2^{k'+h'} D

    (B)  h' < h  and
         3^K N 2^{k'+h'} D + 2^A (3^k 2^{k'+h'} D + 3^{k'} 3^k N)
             <= 2 Delta N 2^{k'+h'} D

holds. No `m` occurs in either inequality; the dependence is on the cell
`(K, A, Delta)` and the two circuits `(k, h)`, `(k', h')` only.
Structurally `D(C) > 0` is what makes the head geometric, and the defect
block's own conductor sign controls `r_{C'}` — `r_{C'} > 1` exactly when
`D(C') < 0`, the obstruction to (A)/(B) biting.

**S3 (the negative-conductor m-bound, at `D(C) < 0`).** Fix circuits
`C = (k, h)`, `C' = (k', h')` with `k, k', h, h' >= 1`. If `D(C) < 0`,
then `Delta > 0` forces `D(C') > 0` and

    m - 1 <= M(k, h, k', h')
           := max{ j >= 0 : 3^{jk+k'} < 2^{j(k+h)+k'+h'} },

and `M` is finite. (`Delta > 0` is exactly the `j = m-1` membership in
`M`'s defining set; with `q := 3^k/2^{k+h} > 1` membership reads
`q^j < 2^{k'+h'}/3^{k'}`, increasing and unbounded on the left, so the
set is finite and `M` attained; at `j = m-1 >= 1` membership forces the
right side `> 1`, i.e. `D(C') > 0`. `D(C) = 0` is impossible, so the
sign of `D(C)` partitions the family.) So at `D(C) < 0` no m-free
statement is NEEDED: each circuit pair admits only finitely many `m`,
explicitly bounded in the circuit data — the route's "uniform in m"
content lives entirely in the `D(C) > 0` stratum, where S2 is the m-free
tool, and the open remainder after S1-S3 is purely residue-location
(battery steps 2-5) at cells failing S1/S2.
`evidence/m_bound_negative_conductor/` checks S3 exhaustively over the
census rule at `K = 2..40`: 5,705,210 tuples, 325,684 in the negative
stratum, zero violations of either conclusion, the bound attained on
39,048 tuples (exact where it bites), max `m` in the stratum 20 —
RESULT SOUND.

**Machine state, and what S1/S2 do not close.** Soundness is checked,
never argued — a certification of a configuration whose carry lies
outside `(0, 2 Delta)` is a hard failure. The committed `evidence/main.py`
re-checks both conditions' soundness exhaustively at `K <= 14`; the
recorded fit/held-out aggregates (author-recorded; their generating scan
is not committed) are: fit `K = 2..26`, 906,067 tuples, the size step
fires on 893,616, S1 certifies 99.894% of firings, S2 certifies 99.741%
of the `D(C) > 0` firings, zero unsound; held out `K = 27..40` with the
definitions frozen, 4,799,143 tuples, S1 99.969%, S2 99.911%, zero
unsound. S2's share of the size step's firings is flat in `m` — 99.51%
at `m = 2`, 99.8-99.9% across `m = 3..25`, 100% at `m = 26` — which is
what an m-free bound must look like: the `m` cancelled rather than hid.
This does not close the route's all-`K` theorem: it certifies the step
that decides ~98.7% of the census, not the residue-location steps
(~1.3% of census mass) at cells failing S1/S2.

**Two fences on reading the skeleton.** (i) Rotation transport: S1/S2/S3
certificates are issued at the named rotation and extend to every defect
position by the cyclic divisibility lemma
(`2^{A_v} rho(uv) == 3^{K_v} rho(vu) (mod Delta)`, `gcd(6, Delta) = 1`)
— any skeleton statement built from a cover table reads per cyclic word,
never per rotation (~2.8% of the size column fails the inequality at its
own rotation). (ii) `delta = A - K log2 3` is NOT the regime coordinate.
The natural reading of "L328-closable for large cells" — that `delta`
separates the size regime from the p-adic regime — is false: measured
exactly at `K <= 30`, configurations surviving the size step occur at
`floor(delta)` from 0 out to 102, with no threshold. L328 bounds `delta`
below and so bounds the `3^K/Delta` term, but the term that decides the
split is the conductor ratio `r_{C'}/(1 - r_C)`, which L328 does not see
— L328 enters as width control only, and any large-cell closure built on
this step must control the conductors, not only the cell.

## The census of record (K <= 60) and the published-ground fence

The one-defect census at `Delta > 0` cells stands clean through
`K <= 60`: over the census rule (`m >= 2`; `k, k' >= 1`;
`K = (m-1)k + k'`; `h, h' in [1, floor(log2 3^K)]`, the cap supplied by
the infinite-tail lemma; `(k', h') != (k, h)`; `Delta > 0`; all defect
positions), 32,049,847 tuples / 349,923,254 configurations, ZERO
integral fixed points of either sign and zero battery residuals, with
the battery frozen on `K = 2..50` and held out against `51..60`
(author-recorded aggregates; the committed scans reproduce the census
rule at their own bounds). "Regular cover" means exactly that — zero
residuals persisting on unseen `K` — and no per-K pattern rule is
claimed or known. The exclusion itself is PUBLISHED ground and never
mintable: `K = (m-1)k + k'` forces `m <= K`, and Hercher ("There are no
Collatz m-cycles with m <= 91", J. Integer Seq. 26 (2023), Art. 23.3.5,
Theorem 23 — crediting Simons-de Weger with `m >= 68` (2005) and
`m >= 76` (2010)) excludes all m-cycles with `m <= 91`, covering every
`K <= 91` one-defect scan at `Delta > 0` via the hit-to-cycle bridge
(each block is one increasing run plus one decreasing run; hits give
exact-valuation positive odd orbits; triviality is excluded by the
defect condition). A bounded one-defect scan presented as a theorem
candidate is therefore a false-novelty defect, the same genus as the
Steiner-1977 comb guard above. The route's novelty threshold is exact:
uniform in `m` with `K` UNBOUNDED.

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
