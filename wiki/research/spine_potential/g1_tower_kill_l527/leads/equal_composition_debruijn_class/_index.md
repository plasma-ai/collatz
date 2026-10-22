---
name: research/spine_potential/g1_tower_kill_l527/leads/equal_composition_debruijn_class
desc: |
  The equal-composition de Bruijn class W_dB: a HORN-B witness for the
  (H)-cap (candidate proof; derivation.md). De Bruijn coding of
  equal-composition gap cells pumps factor complexity past every
  polynomial while block geometry, the greedy band, DIV* and H1
  survive pointwise — the cap with arbitrary polynomial margin
  (H_infty); C1 proves the lift forced. Positional word-class result
  only: no integer realizer; closes nothing (L527, L529, TIF*,
  Collatz). H1 real but glacial; novelty owed.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-31T07:12:25Z
updated: 2026-10-19T07:40:08Z
---

# research/spine_potential/g1_tower_kill_l527/leads/equal_composition_debruijn_class

[[research/spine_potential/g1_tower_kill_l527/leads/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/equal_composition_debruijn_class/derivation|derivation]]: The full candidate-proof derivation (tier 0) that the de-Bruijn-coded greedy-band class W_dB satisfies the strong (H) cap (H_infty) — quantified target, class construction, preservation of the greedy band, polynomial height, DIV* and H1, the superpolynomial complexity lower bound, the appearance horizon, the concluding cap with THEOREM D' transfer to maximum window excess, and the adversarial obligations. No integer-realizer claim is made.

[[research/spine_potential/g1_tower_kill_l527/leads/equal_composition_debruijn_class/evidence/_index|evidence/]]: Stdlib-only exact-arithmetic drivers for the W_dB Horn-B construction — candidate_check.py (the construction battery), probe_families.py (exact (H)-coordinate probes on W-star, the coded word and a plateau family), adversarial_check.py (refutation-first pd audit recomputed from raw suffix scores) and word_tools.py (the shared exact-word library; log2 3 by rigorous rational interval). Finite checks only — the asymptotic claims are carried by derivation.md.

***

**Lead, tier 0 (author-recorded); candidate proof awaiting independent
adversarial audit.** Full derivation: `derivation.md`. Conventions are
`positional_height_complexity_fence`'s (λ, H*, E, R_w(K), h_K = R_w(K)+K)
and `pd_ladder_and_h1_reach`'s (the W★ greedy band, the two-arc rotation,
the pd criterion).

## The class and the theorem

Replace the first `100` cell of each W★ gap block by one of the
equal-composition cells `100, 010`, and on every constant-depth stretch
write two copies of a de Bruijn cycle: block geometry, the greedy band,
DIV*, and H1 are unchanged — both cells have equal length, equal
ones-count, and endpoint-attained height minima, so the height ledger,
the β-band, and the pd grammar are pointwise invariant — while the free
control bits carry
`2^{⌊√K/4⌋} ≤ p_w(K) ≤ poly(K)·2^{√K+3}` (lower bound for `K ≥ 1024`,
`derivation.md` (5.3)) and a five-type local-factor
classification gives `R_w(K) ≤ (12K+121)·2^{3K+10}` with
`log₂H*_w(h_K) ≤ (32K+222)/5`. Hence

> **(H∞) on W_dB (candidate proof).** For every fixed `A ≥ 0`,
> `K^A · log₂H*_w(R_w(K)+K) / p_w(K) → 0`, and by THEOREM D′ the same
> holds with the maximum supercritical window excess `E_w(h_K)` in place
> of `log₂H*`.

**Why this is the only possible shape (composition with
`h1_appearance_floor`):** COROLLARY C1 there proves `(H∞)` forces
`p_w(K)` past every polynomial on `DIV* ∩ H1`; the de Bruijn coding is
the move that delivers exactly that, at unchanged height, DIV*, H1, and
appearance. Horn A of the (H) dichotomy holds as a theorem in every
usable universal reading (COROLLARY C3 there); this class is Horn B —
the cap lives exactly on forced superpolynomial-complexity strata.

**Baseline, so the ladder does not record as new an inhabitation it
already had:** under the posed (H)'s weak reading — one fixed
polynomial — W★ itself already meets the cap (the `≤2`-segment templates
force `p_{W★}(K) ≥ 2K+1` against `log₂H*(h_K) = Θ(K)`; measured prefix
lower bounds reach `p/K² ≈ 0.205` at `K = 78`). The gain is the
arbitrary-polynomial margin. (The `Θ(K²)` LOWER bound on `p_{W★}` is a
named gap — proof sketch via the Sturmian m-word count, measurement to
`K = 78` — and nothing filed here leans on it.)

**Corrected Horn-A opening premise (partial result, filed here because
the construction uses its degrees of freedom):** `DIV*` does not force
cumulative prefix excess `log₂P_N → ∞` — the filed W★ greedy band keeps
`0 ≤ log₂P_{N_i} < γ` at every block boundary while `S_N` carries
`DIV*` — and H1 forces unbounded plus-runs but no rate relative to `K`
or `R_w(K)`. The compact-band + sluggish-H1 regime is exactly what the
class realizes.

## Scope (loud)

1. **Positional only.** No member is asserted to be the parity word of a
   positive integer orbit; no Collatz consequence is claimed.
2. **Not the SPI reopening condition.** `signed_presentation_inequality`
   §6 asks for a *universal* theorem on `DIV* ∩ H1`; this is a *class*
   statement. The universal route stays dead (and per
   `h1_appearance_floor` COROLLARY C3, unmeetable in every usable
   reading).
3. **H1 is real but glacial.** Depth grows like `(1/10)·log₂ i` along
   the blocks; divergence is analytic (`⌈h_i/5⌉ > (d_i/2−8)/5`), and no
   finite computation displays a large depth — a small measured depth on
   this class is not a defect.
4. **Named gaps.** The complexity UPPER bound (5.4)'s constants are
   unverified (its shape is verified; load-bearing only for the closing
   remark that COROLLARY 3 fires on the class); the `Θ(K²)` lower bound
   on `p_{W★}` remains a sketch.

## Evidence

Stdlib-only exact-arithmetic drivers (`log₂3` enclosed by rational
bounds; no float decides a verdict); each takes an output directory
(landing zone `evidence/output/`, regenerate on demand):

- `evidence/candidate_check.py` — construction battery: exact
  block-coordinate preservation, boundary band, cell minima, m-bounds,
  H1 clearance, de Bruijn coverage and factor injection through `q = 8`,
  sampled two-arc m-language bounds, three firing mutation controls
  (`CHECKS=26`).
- `evidence/probe_families.py` — global `p_w(K)`, `R_w(K)`, exact
  maximizing pairs `E = a·log₂3 − b`, and rigorous cap-ratio intervals
  for polynomial degrees 0–3 on W★ and W_dB (`K = 4..16`) and a
  regenerated presentation-delay plateau family (`K = 4..12`,
  `p(K) = 2^K` certified) (`CHECKS=28`). These small scales do NOT
  exercise the asymptotic mechanism (the first factor-injection scale is
  `K₁ = 93`); they verify the construction's coordinates. The support
  for (H∞) is analytic.
- `evidence/adversarial_check.py` — hostile finite check: brute
  suffix-score pd flags vs the analytic criterion (139,815 positions,
  zero mismatches), language stability, two firing mutations
  (`CHECKS=4`). Its language-stability row compares at depth ≈ 23–24,
  not the theory's `3K+30` cutoff; a confirmation of the §6
  classification by synthetic-depth probes at `d = 3K+30` is
  author-recorded only — no retained check or verification record in
  this folder carries it.
- `evidence/word_tools.py` — the shared exact-word library.

Run: `python3 evidence/<driver>.py evidence/output/<name>`

## Targeted prior art (novelty owed)

No published theorem was found coupling (1) maximum weighted window
excess before a first-appearance horizon, (2) factor complexity, and
(3) the appearance horizon, in the shape
`E_w(R_w(K)+K) ≪ p_w(K)/poly(K)`. Bounded pass; novelty of the
combination remains owed.

| contact | relation |
|---|---|
| Espinoza–Popoli–Stipulanti, arXiv:2602.03746 (factor-balancedness, linear recurrence, factor complexity) | closest complexity/discrepancy contact; frequency-centered balance, not horizon-localized supercritical weight — no collision |
| Burns, arXiv:2210.14719 (appearance function, paper-folding) | explicit appearance, no weighted excess/complexity comparison |
| Cassaigne–Chekhova, Ann. Inst. Fourier 56 (2006) (recurrence of Arnoux–Rauzy) | language ↔ recurrence, no signed Birkhoff maximum at the horizon |
| Durand, ETDS 20 (2000) (linear recurrence) | recurrence hypothesis far stronger than DIV*∩H1; no excess estimate |
| Berthé–Carton–Chevallier–Steiner–Yassawi, arXiv:2405.08532 (low-discrepancy codings) | low discrepancy + controlled complexity coexist; no horizon pricing |
| Cassaigne–Gheeraert–Restivo–Romana–Sciortino–Stipulanti, JCTA 208 (2024) (string-attractor complexities) | attractor geometry, not weighted discrepancy — no (H)-shape implication |
| Laarhoven–de Weger, arXiv:1209.3495, Indag. Math. 24 (2013) (Collatz and de Bruijn graphs) | nearest de Bruijn ∩ Collatz precedent: there the de Bruijn graph IS the mod-2^k dynamics; here a de Bruijn cycle is a coding device pumping factor complexity of a positional word — not a collision |

## Standing on the front

**The settled (H)-gap record, class-local horn.** `W_dB` inhabits the (H) cap exactly where
[[research/spine_potential/g1_tower_kill_l527/leads/h1_appearance_floor/_index|h1_appearance_floor]]'s
COROLLARY C1 says survival is possible at all — forced
superpolynomial complexity — at candidate-proof rung, one hostile walk
survived (`evidence/adversarial_check.py`: brute suffix-score pd flags
against the analytic criterion, 139,815 positions, zero mismatches)
and the independent adversarial audit still owed. Together with the
universal horn's kill there, the (H) gap is settled on both horns:
universal dead in every usable reading, class-local alive exactly at
forced superpolynomial complexity. Consequence, binding on every
future pose: the storage/height lane on this shell prices construction
data NECESSARILY — the design law of record — so the
polynomial-complexity stratum can never carry an (H)-shape cap, and
poses there are pre-killed. Verification standing: this `W_dB` candidate
and the F″/C1/C3 chain await independent verification — no
self-promotion; their rungs move only by an independent pass.
