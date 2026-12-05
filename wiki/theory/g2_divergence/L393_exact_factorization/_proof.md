---
name: theory/g2_divergence/L393_exact_factorization/_proof
desc: |
  The exact factorization FLOOR <=> kill(DIV) AND kill(FD) from the
  R_p dichotomy, the fake-DIV cell emptied by the tame-value bound
  of the equivalence package (with the quantified dip cost, one
  line from the L325(c) constants), and the Z_2 realizability fence
  behind the V1 provability gap. The reduction clause (d) is a
  recorded composition; its cone is stated, not re-derived.
tags: []
sources: []
created: 2026-07-24T11:54:19Z
updated: 2026-12-05T09:38:20Z
---

# theory/g2_divergence/L393_exact_factorization/_proof

[[theory/g2_divergence/L393_exact_factorization/_index|..]]

***

Setting as in
[[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]]:
odd points x_0, x_1, ... of a positive T-orbit in Syracuse form,
R_p = 3^p/2^{e_p}, P_p = prod_{j<p}(1 + 1/(3 x_j)), y_p = x_p/R_p,
so x_p = y_p R_p and y_p = x_0 P_p exactly (L325(c)). Call the odd
index p W-TAME iff R_p <= 2^W; an orbit is cofinally tame iff some
W has infinitely many W-tame indices, which is exactly
liminf_p R_p < infinity. (This is the odd-point form of L325(e)'s
T-clock tameness: an odd index p is the T-time k with O_k = p,
N = e_p, and 3^{O_k} <= 2^{N+W} reads R_p <= 2^W.)

## (b) The fake-DIV cell is empty, with the dip cost

**Tame-value bound.** At a W-tame index p,

x_p = x_0 P_p R_p <= x_0 P_p 2^W.

If the orbit's reciprocal sum converges, then P_inf < infinity
(L325(c), equivalence (1) <=> (2)), so every W-tame value is a
positive integer below the fixed bound x_0 2^W P_inf. On an orbit
with pairwise distinct values (every divergent orbit, L325(a))
there are only finitely many such integers, hence finitely many
W-tame indices -- for every W. So a divergent orbit with convergent
reciprocal sum is NOT cofinally tame: the cell (cofinally tame,
convergent sum, divergent) is empty. Equivalently, on divergent
orbits cofinal tameness forces sum_j 1/x_j = infinity.

**Dip cost, quantified.** Let p be W-tame with x_p >= 2^d. From the
same identity, P_p >= x_p/(x_0 2^W) >= 2^{d-W}/x_0, so by the
L325(c) lower constant sum_{j<p} 1/x_j >= 3 ln P_p:

sum_{j<p} 1/x_j >= 3 ln 2 (d - W - log2 x_0).

A tame return at scale 2^d costs banked reciprocal mass linear in
d: the tame cell demands mass at the dip scale, which is what makes
the factorization's two cells genuinely disjoint attacks.

## (a) The exact factorization

Classify divergent orbits by the exhaustive dichotomy
(liminf R_p < infinity vs R_p -> infinity) crossed with
(sum 1/x_j = infinity vs < infinity). FLOOR says no divergent
orbit has divergent reciprocal sum, i.e. both divergent-sum cells
are empty. The tame divergent-sum cell is kill(DIV)'s cell; the
R_p -> infinity divergent-sum cell is kill(FD)'s. Hence

FLOOR <=> kill(DIV) AND kill(FD),

and the two factors have disjoint scopes by construction. The
partition and the two factor definitions alone make this
factorization exact. Clause (b) supplies the additional
identification of kill(DIV) with "no divergent orbit is cofinally
tame at all": it empties the convergent-sum tame cell, while
kill(DIV) empties the divergent-sum tame cell. Thus (b) removes
slack from the interpretation of the DIV factor, but is used in
neither direction of the displayed factorization. (For a divergent orbit
with R_p -> infinity and convergent sum nothing is demanded:
x_p = y_p R_p with y_inf < infinity is the escape-by-drift shape
the face's other instruments price; it violates no clause here.)

## (c) The provability gap and the Z_2 fence

**Provability.** A counterexample to "kill(DIV) => FLOOR" is a
divergent orbit (in the kill(FD) cell, by (a)+(b)). Exhibiting one
refutes the conjecture; so short of refuting the conjecture, the
converse can never be absolutely refuted, and only relative
(underivability) statements about it are attainable.

**The fence.** By the Terras bijection (for every N >= 1,
x mod 2^N determines and is determined by the parity vector of the
first N T-steps -- re-proved as Lemma 5 of
[[theory/g2_divergence/div/L343_dwell_cap_theorem/_proof|L343's proof]]),
every length-N parity prefix is realized by exactly one residue
class mod 2^N -- a full class of genuine positive integers whose
orbits execute that prefix. Never-tame words exist (e.g. the
all-odd tail: O_k = k gives 3^{O_k}/2^k = (3/2)^k > 2^W for all
k > W/log2(3/2); prefix arithmetic shifts but cannot destroy the
divergence of 3^{O_k} 2^{-k-W}). Fix any never-tame word w. For
every N its length-N prefix is realized by the class C_N mod 2^N,
and C_{N+1} refines C_N (the same prefix constraint plus one
letter), so the C_N nest and converge to a 2-adic point whose
formal T-itinerary is w. Consequently any argument whose inputs
are word-level facts, 2-adically stable facts, or finite-depth
3-adic data cannot distinguish "the never-tame behavior w is
realized cofinally by integers" from its failure -- each finite
stage IS realized by full integer classes -- so no such argument
derives the converse. The fence is disjunctive, not absolute: an
instrument escapes it exactly by consuming Archimedean seed-size
input. [[theory/g2_divergence/z/L346_balanced_word_kill/_index|L346]]'s
Proposition U is such an instrument (it prices near-critical words
against seed size), which is why every hypothetical fake-DIV
witness must be screened against it at all periods before any
census is called complete.

**+1-exclusivity (deficit-ledger layer).** For the twin map
3n - 1 the analogous gap closes by ledger positivity: the twin's
deficit ledger has a sign that makes the tame-side demand
unconditional, so the "kill(DIV) without FLOOR" phenomenon has no
minus-sign counterpart at that layer. (No claim is made at other
layers of the twin comparison.)

## (d) The reduction (recorded composition; cone stated)

kill(FD) reduces to exactly the two-band residual that owns
kill(S): every inhabitant of the (R_p -> infinity, divergent-sum)
cell carries its run mass on residuals (I) corridor middle band
and (II) far band up to a summable remainder, and closing both at
the 2^j/j^{2+eps} count shape yields FLOOR through
[[theory/g2_divergence/div/L343_dwell_cap_theorem/_index|L343]](c)'s
single-residual reduction and
[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/_index|L330]](a)'s
run-mass identity. Tameness-consuming routes are vacuous on the
kill(FD) cell (its inhabitants are never tame, so a sweeper-style
success would close kill(DIV) floor-free and leave the converse
open until G2' itself closes). This clause is a composition over
the band decomposition of the corridor weld and window-count rows
(the chain-pin weld
[[theory/g2_divergence/div/L535_chain_pin_weld/_index|L535]], which is
open: the tree holds its statement and no proof; and the filed
window census [[theory/g2_divergence/div/L341_spray_window_census/_index|L341]]);
the decomposition is NOT re-derived here, so (d) is conditional on
L535: it holds once a proof of L535 is filed, and if the weld falls, (d)
falls. (a)-(c) consume only filed claims and stand regardless. No
filed row asserts the band closure itself:
[[theory/g2_divergence/L565_ks_mass_closing_composite/_index|L565]],
refuted as stated and re-scoped in place, records its closing shape
only as a conditional cashing lemma under five named financing
hypotheses.
