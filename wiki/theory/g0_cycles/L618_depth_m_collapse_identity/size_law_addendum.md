---
name: theory/g0_cycles/L618_depth_m_collapse_identity/size_law_addendum
title: 'The size-law addendum: the two-sided growth law for the depth-m cofactor'
desc: |
  Candidate addendum to the L618 dossier (tier 0; its non-author audit
  returned refuted-as-stated, repairs open): a one-page Dirichlet-only
  derivation of the two-sided growth law for the normalized depth-m
  cofactor K_{r,j} -- the T-form statement of record (factor-two
  bracket, c <= 4), the F-cap ledger form as its equivalent dual, the
  exact valuation law (v_2 = 0, v_3 = q_r [m even]), and falsifier
  fixtures (the m = 8 j = 11 four-bit margin, the (14,11) wall).
  Independent 135-pair exact re-derivation GREEN, zero exceptions.
tags: []
sources: []
created: 2026-07-30T17:33:52Z
updated: 2026-10-07T20:29:18Z
---

# The size-law addendum: the two-sided growth law for the depth-m cofactor

***

**Standing: candidate, tier 0; a first batch adversarial verification
returned refuted-as-stated on this page's consequence and evidence
surfaces, repaired in place, and the non-author audit of the repaired
page returned refuted-as-stated, its repairs open.** The central
Dirichlet-only size law and the exact valuation law SURVIVED
independent derivation; the kills were the false empty-base-window
sentence (repaired below with the exact
(3,5) and (2,4) witnesses), the wrong unique-odd-term attribution in
the matchings argument (repaired: the 2-adic and 3-adic minima are
different terms), and checker-surface findings (75/135 sandwich
coverage, ungated exception lists, three absent manifest files, an
unreproducible default sign range) -- all repaired on the evidence
surface: the sandwich is checked on 135/135 pairs (zero
exceptions), the exception lists gate the exit code, the manifest
lists exactly the committed files, the default reproduces the
committed artifact in every mathematical field (not byte for byte: the
timing field differs), and the arithmetic backend version rides the
receipt. The non-author
audit of the repaired page has run (see
[[theory/g0_cycles/L618_depth_m_collapse_identity/verification_record|verification_record]])
and returned refuted-as-stated, the size law and all 135 exact rows
surviving by name; the open act before any tier motion is executing
the recorded repair shapes at the owner's pen -- define and prove (or
remove) the F-cap configuration inventory, derive the matching
expansion locally or wait for an admissible L618 grade in place of the
L618(ii) consumption, canonicalize the receipt by excluding timing or
stating an exact tested normalization, and replace the displayed
`O(3)` with a proved hard error or an honest `O(1)` -- then a further
independent verification.

The size law for the normalized depth-m cofactor `K_{r,j}` of
[[theory/g0_cycles/L618_depth_m_collapse_identity/_index|L618]] (proved, tier 0
-- read live), derived four ways independently and mutually consistent
where the derivations overlap. The normalization of record is the
**T-form** (strip the unit prefactor `2^{b_r}` mod `D_j`), with the
F-cap/two-column ledger form recorded beside it as the equivalent
ledger-optimum dual and the conversion stated -- both on this one page,
per the normalization ruling of record. Tier-0 throughout: this
addendum informs the dossier, never supports it; nothing here carries a
tier the tree cannot warrant.

This addendum is a separate candidate surface beside the proved
identity: L618's statement block is untouched by it, and that claim's
honesty line stays true -- no Archimedean bound on `K_{r,j}` is claimed
by the identity itself; the addendum carries the two-sided growth law
separately, at candidate standing.

## Setting (all Dirichlet-side; no effective irrationality measure)

Let `alpha = log2 3` with continued-fraction convergents `p_n/q_n`,
digits `a_n`, and `delta_n := p_n - alpha q_n` (so `|delta_n| <
1/q_{n+1}`, the Dirichlet/CF bracket -- the ONLY analytic input
anywhere on this page). Conductors `D_n = 2^{p_n} - 3^{q_n}`. The
depth-m cofactor `K_{r,j}` (m = j - r) is L618(i)'s deformed
continuant: `K_{r,n} = A_n K_{r,n-1} + B_n K_{r,n-2}` with
`A_n = 3^{q_{n-2}} H_n`, `H_n = (2^{a_n p_{n-1}} - 3^{a_n q_{n-1}})/
D_{n-1}` (odd, prime to 3), `B_n = 2^{a_n p_{n-1}}`, base
`(K_{r,r}, K_{r,r+1}) = (0, 1)`. The base-term unit prefactor is
`2^{b_r}`, `b_r = p_{r+1} + p_r - 2`.

## The law, T-form (statement of record)

With `N_{r,j}` the classical continuant of the digit window
`(a_{r+2}, ..., a_j)` (so `q_j = N_{r,j} q_{r+1} + N'_{r,j} q_r`, hence
`q_j/(q_{r+1}+q_r) <= N_{r,j} <= q_j/q_{r+1}`), and
`c := sum_n a_n |p_{n-1} - alpha q_{n-1}|` (log2-units; `<= 3.3`, safe
slot `c = 4`):

1. **Two-sided growth.**
   `3^(q_j - q_{r+1}) * 2^(-c) <= K_{r,j} <= N_{r,j} * 2^c *
   3^(q_j - q_{r+1})`.
2. **Valuation law.** `v_2(K_{r,j}) = 0`;
   `v_3(K_{r,j}) = q_r * [m even]` (so the T-form normalized cofactor
   is `T_{r,j} = K_{r,j} * 3^(-q_r [m even])`, odd and prime to 3;
   L618(iv) is the odd-m instance).
3. **Conductor size.** `log2 |D_j| = alpha q_j - log2 q_{j+1} +
   theta_j`, `theta_j in (-2.6, 0)`, from
   `1/(q_{j+1}+q_j) < |q_j alpha - p_j| < 1/q_{j+1}`.

**Derivation of (1) (telescoping matchings; Dirichlet only).** By
L618(ii), `K_{r,j}` is a sum over matchings of the path on vertices
`{r+2..j}` with all coefficients +1 -- no cancellation, so the largest
monomial lower-bounds `K`. Every matching monomial telescopes to
`~3^(q_j - q_{r+1})`: an unmatched `A_n` contributes `~3^(q_n -
q_{n-1})`, a matched `B_n` contributes `~3^(q_n - q_{n-2})` (writing
`2^e = 3^(e/alpha)`); the multiplicative slips are the
`|p - alpha q|` tails, absolutely summable to `c`. The count of
monomials is exactly `N_{r,j}`.

**Derivation of (2) (ultrametric induction / matchings minimum, two
independent arguments).** Ultrametric: `v_3(A_n) = q_{n-2}` exactly,
`v_3(B_n) = 0`, and strict ultrametric inequality propagates through
the recurrence from the base. Matchings: the 2-adic and 3-adic minima
are attained by DIFFERENT terms and the two arguments are separate --
at m odd the all-unmatched term `prod A_n` is the unique odd term
(every `A_n` is odd; e.g. at `(r,j,m) = (0,3,3)` the unique odd term
is `A_3 A_2 = 153`, while the perfect matching contributes `B_3 = 64`,
even), and the perfect matching is separately the unique
3-adic-minimal term; at m even every matching leaves an odd number of
vertices unmatched and the unique 3-adic-minimal term is the
near-perfect matching leaving exactly the first vertex `r+2` unmatched,
giving `v_3 = q_r` by uniqueness of the minimum.

**Consequences carried with the statement.**

- **Size clause law.** The parity-free weakest-normalization clause
  `4 K_{r,j} < |D_j|` holds whenever `alpha q_{r+1} >= log2 q_j +
  log2(q_j + q_{j+1}) - log2 q_{r+1} + c + 5` and fails whenever
  `alpha (q_{r+1} + q_r [m even]) <= log2 q_{j+1} - c - 3`.
- **Upper-interval anchoring (why T-form is the form of record).** In
  the T-form the size-passing depth set is an UPPER interval
  `[r*(j), j-2]` in r -- equivalently the depth window is
  `m in [2, j - r*(j)]`: all but the last few depths pass, and
  selectors anchor at SHALLOW m, exactly where the live consumers sit
  (the adjacent-depth pincer kills at depth r+1; the collapse-cell
  window and two-legged selector assembly consume shallow anchors).
  The falsified fixed-small-window family aimed at the wrong end of
  this interval.
- **Base honesty.** The windows at `j = 4, 5` are NOT empty: the raw
  pass clause `4 K_{r,j} < |D_j|` is satisfied at `(r, j) = (3, 5)`
  (`K_{3,5} = 203132346531219`, `4 K_{3,5} = 812529386124876 <
  |D_5| = 420491770248316829`) and, under the stripped convention, at
  `(r, j) = (2, 4)` (`4 T_{2,4} = 1996 < 7153 = |D_4|`). What the law's
  sufficient condition predicts at these `j` is only that the
  CONDITION fails -- failure of a sufficient pass condition does not
  imply failure of the clause. The recorded base failures of the
  sufficient condition are predicted; the windows themselves are
  inhabited.

## The dual: F-cap / two-column ledger form (equivalent; conversion stated)

**Rescaled law.** With `kappa_{r,j} := K_{r,j} * 2^(p_{r+1} - p_j)`:
`kappa` obeys the CLASSICAL continuant recurrence with perturbed digits
`a*_n` (each within a multiplicative `2^(±sigma)` of `a_n`,
`sigma <= 7/q_{r+1}`), whence

    log2 K_{r,j} = (p_j - p_{r+1}) + log2(q_j/q_{r+1}) + theta,
    |theta| <= 1 + 7/(q_{r+1} ln 2).

**Conversion T-form <-> rescaled form.** `p_n = alpha q_n + delta_n`
gives `(p_j - p_{r+1}) = alpha (q_j - q_{r+1}) + (delta_j -
delta_{r+1})` with `|delta_j - delta_{r+1}| < 1/q_{j+1} + 1/q_{r+2}`;
and `log2 N_{r,j} = log2(q_j/q_{r+1}) - log2(1 + (N'q_r)/(N q_{r+1}))`
with the bracket above. So the two exponents agree within the two
stated error bars -- the forms are the same law in two normalizations,
and every consumer must name which normalization it reads.

**The F-cap (what the dual is FOR).** In the depth-free frame, per-term
lattice shifts along `(e2, e3) -> (e2 + k p_j, e3 - k q_j)` are
size-neutral to within `k/q_{j+1}` bits; the whole certifiable gain is
the extracted common mass `F := m2 + alpha m3`, and for every
configuration

    F <= b_r = p_{r+1} + p_r - 2

(the base term's own exponent mass is the ceiling: its 3-exponent is 0
and its cofactor is odd and, at even m, stripped by the valuation law).
**Excess ledger (M-formula).** `M(r,j) := bits(2^{b_r} K_{r,j}) -
bits|D_j| = p_r + log2 q_j - log2 q_{r+1} + log2 q_{j+1} + O(3)`.
Excess and trade room BOTH grow with r (excess as `log2|D_r| +
log2(q_j q_{j+1})`-scale; room because expanding `D_r` against defect
monomials creates admissible sites) -- the frame rule is the optimum of
this two-column ledger. Under the F-cap frame the anchoring optimum
sits at the ledger balance; under the T-form the size-passing set is
the upper interval above. The normalization ruling of record: the
T-form governs the size-law statement; this dual is recorded as the
ledger-optimum form with the conversion above.

## Fixtures of the law (not anomalies)

- **The m = 8 falsifier at j = 11**: fails size by exactly 4 bits in
  the T-form -- the law at its margin (`alpha (q_4 + q_3) = 26.9` vs
  `log2 q_12 + log2(q_11/q_4) = 16.8 + 12.7`). Precision note (from
  the evidence leg): the j = 11 slack ladder
  24706 / 1514 / 459 / 120 / 36 / -4 (m = 3..8) is
  `bits|D_11| - bits(T_{r,11})` for the valuation-STRIPPED cofactor
  `T = K * 3^(-q_r [m even])`; the literal raw-K clause `4 K_{3,11} <
  |D_11|` has bit-length slack -14. Consumers quote T, never raw K,
  when citing this ladder.
- **The (14,11) wall**: excess 125,771 bits exact;
  `bits(K_{11,14}) = 16,609,676` (the L618 card figure);
  `bits(2^{b_11} K_{11,14}) = 16,911,668` vs `bits|D_14| =
  16,785,897`. At `r = 2` the same level's excess collapses to 46
  bits (unit conductors `|D_2| = 1`; depth r = 2 is universally
  gcd-clean by L618(iii)).

## What the addendum buys the dossier

UC_mS clause 2 ("every coefficient under a proved bound") converts from
open to mechanical; clause 3 is exposed as the only genuine content.
The area_r door's first obituary named "any proved Archimedean bound on
the normalized cofactor" as its reopen condition -- this law is that
bound, at the base-coefficient level (the per-configuration
normalization residue stays with the frame interface, which this
package does not claim).

## Evidence leg (GREEN; receipts under `evidence/size_law_135/`)

The independent exact re-derivation of the whole numeric ground (the
recorded refine condition on this law) is on record and green, from a
fresh definition-level reimplementation:

- **135/135 pairs** (`2 <= j <= 16`, `0 <= r < j`, the degenerate
  (0,1) excluded): the rescaled ratio
  `R = K_{r,j} q_{r+1} / (2^(p_j - p_{r+1}) q_j)` satisfies the exact
  factor-two bracket `1/2 <= R <= 2` by integer cross-multiplication --
  so `|log2 R| <= 1`, strictly inside the stated allowance
  `1 + 7/(q_{r+1} ln 2)`, with no floating-point verdict anywhere.
- **Zero exceptions** on the `c = 4` sandwich, the classical-continuant
  splitting identities, and the valuation law (all 135 rows; each
  positive 3-valuation checked by exact division and a mod-3
  nondivisibility check; every K odd).
- **The (14,11) fixture reproduces exactly**: bits(K_{11,14}) =
  16,609,676; b_11 = 301,992; bits(2^(b_11) K_{11,14}) = 16,911,668;
  bits|D_14| = 16,785,897; excess 125,771; unit-depth (r = 2) excess
  46; gcd(K_{2,14}, D_14) = 1.
- **Precision corrections folded into this page** (they change wording,
  never the law): the descriptive maximum of the actual logarithmic
  deviation is 0.7769 bits at (r,j) = (11,13) -- the earlier "~0.999
  bits" display came from integer `bits(K)` and must not be conflated
  with `log2 K`; and the j = 11 slack ladder is T-form (see Fixtures).

CF ladder certified through index 17 (unimodularity + conductor sign
alternation, exact). Receipts: `evidence/size_law_135/` (`probe.py`,
`pairs.tsv`, `result.json`); deterministic, re-runnable.

## Lens, twin, fences

Lens: the Archimedean leg of the completion pair -- a size statement
about a held identity's cofactor; it consumes the finite places only
through the strippable unit 2-power and the exact 3-valuation.
Twin: excludes nothing alone (sign-blind by design); it acquires
exclusion force only inside the frame where rho-term positivity and
`Delta > 0` cell selection enter; the twin's (7,11) cell is
off-ladder. Fences: L5/L118 (read live, both author-recorded at
tier 0) answered at assembly divisibility; L167 clean (no descent
language); the area_r door's obituary is REOPENED at its stated
condition, never violated; Bajpai-Bennett untouched (no S-unit
theorem invoked -- bare ladder arithmetic).
