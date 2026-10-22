---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/uss_j0_unified_join
desc: |
  Open lead: one hypothesis-free seed-support statement (USS-J0)
  over the unit-gap depth>=2 grammar U — even values all 6 mod 8 —
  is exactly [L527 and L528 restricted to U-tail orbits], with the
  confinement dictionary free at unbounded depths. Carries the exact
  shell-signature separation, the valuation-ladder form (VL), the
  collar threshold reproduced on the unit-gap slice, THEOREM E-U
  (candidate transfer) with a certified H1-shaped family, and the
  complement census with owners. Tier 0.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-08-01T05:19:25Z
updated: 2026-10-18T10:04:43Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/uss_j0_unified_join

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/uss_j0_unified_join/evidence/_index|evidence/]]: Probe battery for the join: ledger identity, mod-8 orbit receipt,
the (VL) valuation ladder with break behavior, collar-threshold
margin receipts, pd-shape witnesses, twin exhibit, and the
certified H1-family design guards — 126,469 exit-determining
checks, exact integer arithmetic. Exit 0 = pass.

***

**Lead, tier 0 (author-recorded).** Let `U` be the unit-gap grammar: block
words with all gaps 1 and all depths `d_j ≥ 2` — concretely, the positive
orbits in which every even value is `≡ 6 (mod 8)` (machine receipt,
`evidence/main.py` P2; the final block's even value is rightly
unconstrained). **USS-J0** (the unified seed-support statement): *no word of
`U` has 2-adic seed `ν(W)` of finite binary support.* This entry records why
that one hypothesis-free statement is exactly the two open shells restricted
to `U`-tail orbits, what is free on `U`, what separates the shells inside
it, and the transfer instrument the join yields. L527-side material appears
here as cross-pointers only; nothing below edits L527-side pages.

## What is free on U (the load-bearing hinge)

For every word of `U`, with no hypothesis: `ρ_j ≥ j·log₂(9/8) → ∞` (NT
free); the convergent ledger free; `DIV*` free; and
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/confinement_digit_ledger/_index|confinement_digit_ledger]]'s
THEOREM D holds VERBATIM with depths unbounded (its transfer clause). Hence
the free dictionary on all of `U`:

> `Φ_j → ∞ ⟺ ν(W) has infinite binary support ⟺ no positive realizer.`

This is the anchor-coordinate form of the minimal tape demand on the
`U`-slice — which is precisely what the two existing carriers do NOT give:
[[theory/spine_potential/L687_tape_form_g1_horn_minimal/_index|L687]] (tier 0) is
the bare iff with no ledger machinery attached, and
[[theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/_index|L647]]
(tier 0) attaches the machinery only on its CORNER class, whose `H2_V`-word
clause excludes every H1 word of `U` (depths → ∞ make `3d_{j+1} ≤ 2 + 5V`
cofinally false). The unit-gap grammar is the one place currently known
where the L527-side residual gets L647-grade coordinates for free.

## The two-shell identification inside U

With records `M_j := sup_{j'≥j} σ_{j'}` of the deposit-gap score
`σ_j = 3p_j − 5p_{j−1} − 5`: zeros are never pd on `U`; a position is pd by
an exact record comparison; and the minimum pd depth of a record block is
`δ_min(j) = max(1, d_j − ⌊(σ_j − M_{j+1})/5⌋)`. Elementary wall: any word
with `limsup σ_j > −∞` is unrealizable outright (the linear depth cap
forces `σ_j → −∞` on realized words). On the potentially-realizable part of
`U` every word is EXACTLY one of: **L528 shape at some V**
(`liminf δ_min < ∞`; within it, bounded depth ⟺ syndetic bounded-depth pd —
the converse is
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/band_deficit_partition/_index|band_deficit_partition]]'s
THEOREM C, tier 0), or **H1 shape** (`δ_min → ∞`;
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]]'s enemy form). The two
shells' enemy shapes are complementary strata of `U`, decided by one
computable functional of the deposit ladder. **The signature is the
max-plus record geometry, never the gap trend**: shadow-dominated words
with `liminf d_j = 2` are H1 (witnessed exactly — min-pd-depth trends
8 → 182 and 4 → 454 with depth-2 filler cofinal in the word but never pd;
`evidence/main.py` P5/P8).

The identification, both directions: I.5-L528 is held in-lead (confinement
I.5, tier 0). **I.5-L527 (candidate, proof sketch recorded):** L527
restricted to orbits with `U`-tails ⟺ every H1 word of `U` has `ν` of
infinite binary support — consumption: L601's finite-support fact
(confinement's (0.1)) + positionality (tier 0),
cylinder uniqueness (L260 T1, tier 0), block growth (elementary), L577(F)'s
pd recurrence (tier 1). **Bridge obligation named: TAIL TRANSPORT** (an
orbit enemy's word need only be eventually in `U`; the ledger applies from
the tail anchor — one page, standard, must be written before the join is
consumed). The join (candidate): USS-J0 ⟺ [L527 ∧ L528, both restricted to
`U`-tail orbits]. `U` covers neither shell's full residual; the boundary is
stated exactly below.

## The exact Diophantine form (VL)

With `ν_J` the truncated ledger, `v_2(ν − ν_J) = p_{J+1}` — the peeled-tail
valuations ARE the deposit positions — and realization of the whole word by
`n` is the exact-valuation ladder `v_2(G_J) = p_{J+1}` for every `J`, where
`G_J := 3^{D_{J+1}}(n − ν_J) = 2^{N_{J+1}} z_{J+1} > 0`. USS-J0 in one
sentence: for every ladder in the grammar and every `n ≥ 1`, the valuations
of the explicit two-power integer sums `G_J` eventually break the ladder
(for a non-realizer the break position equals the parity-agreement length
exactly; `evidence/main.py` P3). The P-HIT duty is met structurally — (VL)
couples unboundedly many rungs along ONE fixed seed. Fence note: two-term
instances of (VL) are Baker-type objects; the instrument lane must stay
digit/coset-geometric, never anchored linear forms.

## One dial, two shells; the collar threshold reproduced

For geometric depth growth `d_{j+1}/d_j → R` at unit gaps, the modulus
outruns the mantissa iff `R² > log₂3` — the collar threshold
`R > √(log₂3) ≈ 1.2589` reproduced exactly on the unit-gap slice (exact
integer margin receipts: divergent-negative at R = 1.20, 1.25;
locked-positive at 1.26, plastic, 1.45, 1.50; `evidence/main.py` P4). The
collar page's Lane-B digit-vanishing instances and the confinement family's
criterion are the same forced-window demand read at two ends of one dial —
an identity of mechanisms, not an analogy.

## THEOREM E-U (candidate transfer) and the certified family

> **E-U (candidate).** For ANY unit-gap block word with all `d_j ≥ 2`: if a
> positive integer `n` realizes `W`, every depth-2-run window `(j, r)`
> satisfies `3r ≤ ρ_j + log₂(2e²(n+1))`. Hence any word of `U` with windows
> `E'(j_m, r_m) = 3r_m − ρ_{j_m} → +∞` has `ν(W)` of infinite binary
> support.

Proof = confinement THEOREM E's verbatim, with two named obligations:
(i) L260(T3)'s defect floor is word-general (tier 0, read live);
(ii) the anchor size pin and `ρ_j ≥ 0` hold verbatim on `U` (the transfer
clause, tier 0). One page to write; cheap to audit. **The certified
candidate family** (design: depth-2 filler `F_i` blocks + one insertion of
depth `R_i`, `R_{i+1} = ⌊31R_i/20⌋`, `F_i = ⌈9R_i/20⌉`, `R_0 = 40`;
`evidence/main.py` P8, 126,469 exit-determining checks across the battery):
H1 shape (min pd depth 4 → 454 diverging), E' floors 54 → 774 firing, and
NON-REDUNDANT — the corpus's elementary depth cap is silent (margins
`⌊ρ⌋ − R_i` eventually positive and diverging to 1315; a first ratio-2
design killed by that cap is recorded as the redundant control). Position
checked against filed ground: outside L260's kill, L602's quasi-affine
cell, L647's corner class, the collar skeleton's ray cells, and the
sparse-twist family. If E-U survives independent audit, this is a
digit-currency family annexation inside L527's residual stratum obtained
by an L528-side instrument — and the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/carry_nonstabilization_principle/_index|carry_nonstabilization_principle]]
card supplies NO L527 instance (its own record), so E-U is currently the
only L528-side instrument aimed at an L527-shaped family. Honest reach
boundary: E-U eats H1 words with supercritical SHALLOW-RUN mass; pure rays
(the polynomial slice) stay with the collar/digit-window lane; the
sub-collar middle is unchanged.

## The complement, exactly, with owners

L528's enemy shape at V splits into bounded-depth (⟺ syndetic bounded-depth
pd) versus sparse strata; ownership as filed:

| stratum of L528's shape | slice | digit-ledger coverage | owner of record |
|---|---|---|---|
| bounded depth (syndetic pd) | `g ≡ 1, d ∈ {2,3}` | FULL (confinement I/C/D/A/E) | confinement_digit_ledger |
| bounded depth | `g ≥ 2` present, bounded `(d,g)` | NONE — unfilled flag; Φ-currency only (L647's word law; DICT at bounded depth; the `d ∈ {1,2}` corner sits below `U`'s depth floor with its own machinery) | flagged for this front: the Mersenne-run raw-column criterion is cheap to derive and unfiled |
| sparse, sub-critical | unit-gap | inside `U` — this join's grammar covers it | this entry's posed statement |
| sparse, super-critical | any gaps | archimedean channel — the [[research/spine_potential/g1_tower_kill_l527/leads/digit_forcing_alignment_bridge/_index\|digit_forcing_alignment_bridge]]'s N1(2)/R2 at tier-0 candidate standing, quoted in the repaired two-channel N1′ frame (`δ` and `δ̂` separate unboundedly; growth constant `4·log₂3 − 5`) | the bridge (cross-pointer only) |
| sparse, sub-critical | non-unit gaps | NONE — unfilled flag (NT + convergent ledger become hypotheses at this boundary) | none — second flag for this front |

The boundary, exactly: at `d = 1` the bank diverges and the dictionary
FAILS (witness `(10)^∞`: realizer 1); at half-gap (`2g_j ≤ d_j`) the
dictionary survives with Mersenne deposits (a small mintable theorem); at
per-block criticality the convergent ledger becomes a hypothesis — the
first boundary where the join statement acquires a corner-word clause.

## Lens

- **Sign-site:** the `+1` enters at the even step and IS the deposit
  stream: in (VL), `G_J` gains `+2^{p_J}` per block — delete it and
  `v_2(G_J) = 0 ≠ p_{J+1}`: the ladder never starts. E-U re-spends the same
  datum through L260's fixed point −5.
- **Twin, answered with an exhibit:** on `3x−1` the unit-gap word `(110)^∞`
  is REALIZED by 5 (the 5→7→10 cycle); on the plus lane the same word's
  seed is −5, infinite support as a negative integer (`evidence/main.py`
  P6). USS-J0 is twin-FALSE at its first periodic member; the aperiodic
  bulk inherits the sign-dependence through the ladder's positivity
  (`G_J > 0` needs positive deposits).
- **Ghost (L34, tier 1 read live):** everything here is valuations and
  residues of actual integers built from one concrete 2-adic seed; the
  mechanisms cannot be stated on the ghost. E-U additionally consumes an
  integer defect floor with no ghost analog.
- **Fenced non-finding (recorded so nobody re-walks it):** the apparent
  filler/insertion cylinder contradiction at a junction is NOT one — the
  two pins live at different orbit times and pull back to the SAME nested
  cylinder (I.3); every finite conjunction of forced windows is
  satisfiable; the kill lives only at the seed's tail, i.e. at (VL)'s
  infinite ladder. No path counting against seed supply anywhere.

## What would upgrade this lead

1. A fresh-context derivation of E-U's two stated proof obligations (one
   page) — surviving it, the certified family files as a claim.
2. The TAIL TRANSPORT bridge page (the join's named obligation).
3. The two unfilled complement flags above are free-standing filing
   targets; the half-gap dictionary is the cheapest.
