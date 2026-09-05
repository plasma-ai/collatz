/-
Collatz/Wall/L175_WindowedFormatInfeasibility/Proof.lean -- the proof
of claim L175: the successor theorems per gauge (13-corner chain from
the pin to 21/20 + potential-conjugated tail), the consequences
(boundedness discharged, sup and gammaZ two-sided, (B) unconditional,
K-L comparison as arithmetic), and the packaged `claim`.
-/
import Collatz.Wall.L175_WindowedFormatInfeasibility.Statement
import Collatz.Wall.L175_WindowedFormatInfeasibility.TailEngine
import Collatz.Wall.L175_WindowedFormatInfeasibility.CornerCertsPos
import Collatz.Wall.L175_WindowedFormatInfeasibility.CornerCertsNeg
import Collatz.Wall.L175_WindowedFormatInfeasibility.GammaFacts

/-!
# L175: the successor theorem -- C1 = 0 infeasible at every q ≥ 100663/10^5

Claim card `collatz/theory/wall/format/L175_windowed_format_infeasibility/`
(ledger row L175 in `collatz/lemmas.md`; machine leg the card's
`evidence/main.py`).  Everything is stated against the (T3R) objects
of `Windows.lean` (`winTransfer`, `T3RFeasible`, `feasSet`, `gammaW`,
`gammaZ` -- the format definitions of claim L160,
`collatz/theory/wall/format/L160_windowed_format_recomputation/`); the
L160-side facts consumed here are proved in `Certificates.lean` and
`GammaFacts.lean`.

* **The successor theorem** (`successor_pos/neg`): the C1 = 0
  windowed level-3 format (`G = -37` booking) admits NO feasible
  vector at ANY rate `q ≥ 100663/100000`, both gauges -- the upward
  transfer that weight monotonicity cannot supply, CLOSED.  Two legs:
  - INTERVAL `[100663/10^5, 21/20]`: 13 frozen worst-corner
    certificates (`cornerCert1..13_pos/neg`).  On `[ql, qh]` the
    corner operator (p = 0 weight at `qh`, p ≥ 1 weights at `ql`,
    geometric tail at `ql`) dominates `winTransfer` entrywise; the
    frozen positive integer vector `w` beats it strictly on all 18
    rows (`CornerCertM37`, cleared-integer form, kernel-checked), so
    the max-ratio argument kills every `q` in the subinterval
    (`not_t3rFeasible_Icc_of_cornerCertM37`).  The 13 subintervals
    chain exactly from the pin to `21/20`.
  - TAIL `q ≥ 21/20`: the depth-perturbed potentials `beta' = beta -
    depth` (Lemma 1 of the card's _proof.md), rendered here as
    `pot = -beta'` (tables `potP/potM`) with the argmin-pot lift
    routing (`selRtP/selRtM`).  Conjugating by `v_q(a) = q^pot(a)`
    makes every surviving exponent ≥ 1 (`2496 - 64p + pot(rt) ≤
    2459 + pot(a)`, all 720 window slots, by `decide`), so the
    single exact row evaluation at `Q0 = 21/20` (cleared 21/20-power
    rows, kernel-checked) covers ALL `q ≥ Q0` by the scaled-power
    comparison `q^e · Q0^E ≤ Q0^e · q^E` (`e ≤ E`, `q ≥ Q0`) -- the
    conjugation restores the q-monotonicity the raw weights lack
    (_proof.md Lemma 2), symbolically in `q`.

* **Consequences.**
  - `BddAbove (feasSet (-37) eps)` PROVED (`feasSetM37_bddAbove_*`):
    the explicit boundedness hypothesis of the L160-side gamma facts
    discharged; the `gammaZ` lower bounds instantiate
    unconditionally.
  - sup two-sided (`supZ_bracket_*`): `100662/10^5 ≤ sup ≤
    100663/10^5` (lower = L160's W3 feasibility pin `50331/50000`).
  - `gammaZ ∈ [0.6092, 0.6102]` (`gammaZ_two_sided_*`): lower from
    `gammaZ_lower_*`, upper from the ceiling digit cert
    `100663^320000 ≤ 2^3051 · 10^5^320000`.
  - `(B) = gammaZ - gammaW ∈ [0.1597, 0.1708]` UNCONDITIONAL
    (`priceB_unconditional_*`): the conditional two-sided form
    instantiated with the successor theorem + its `0.1708` digit
    cert.
  - K-L comparison AS PURE ARITHMETIC (`klGap_arith_*`):
    `gammaZ + 0.001062 ≤ 0.6112620` -- the right side is the
    six-decimal constant QUOTED by the card (literature data);
    no semantic claim about the Krasikov-Lagarias value is made in
    Lean (a tree-internal certified separation is the card's
    `kl_separation` door, not claimed).

Certificate mechanics: corner certificates cleared by
`qhd^37 · qld^37 · qln^2459 · (qln^64 - qld^64)`; the p ≥ 1 weights
factor as `qhd^37 (qld^64)^p (qln^64)^(39-p)`, the p = 0 weight as
`qhn^37 qld^37 qln^2459`, and the exact geometric TAIL clears to
`qhd^37 · qld^2560 · vmax` (also supplying strictness).  All frozen
data (13 interval endpoints, selections, integer vectors, potential
tables) committed as integer literals; every inequality
kernel-checked (`decide +kernel`), no extra-logical evaluation
anywhere.

The packaged theorem is `Collatz.L175.claim`; its statement-level
defs resolve to the format definitions of `Windows.lean`, no local
shadowing.  The ledger row (`collatz/lemmas.md` row L175) records the
claim's current tier.
-/

namespace Collatz.L175
/-! ## The successor theorem -/
/-- **The successor theorem, gauge +1** (the card's THEOREM): the C1 = 0
windowed level-3 format is infeasible at EVERY `q ≥ 100663/100000`.
The 13 corner certificates chain from the pin to `21/20`; the
potential-conjugated tail covers `q ≥ 21/20`. -/
theorem successor_pos :
    ∀ q : ℚ, (100663 / 100000 : ℚ) ≤ q → ¬ T3RFeasible (-37) q 1 := by
  intro q hq
  by_cases h1 : q ≤ (10066400663 : ℚ) / 10000000000
  · exact not_t3rFeasible_Icc_of_cornerCertM37 (by norm_num) (by norm_num)
      (by norm_num) selPos_valid cornerCert1_pos q
      (by push_cast; linarith [hq])
      (by push_cast; linarith [h1])
  by_cases h2 : q ≤ (503330099550663 : ℚ) / 500000000000000
  · exact not_t3rFeasible_Icc_of_cornerCertM37 (by norm_num) (by norm_num)
      (by norm_num) selPos_valid cornerCert2_pos q
      (by push_cast; linarith [(not_le.mp h1).le])
      (by push_cast; linarith [h2])
  by_cases h3 : q ≤ (12583755818866125663 : ℚ) / 12500000000000000000
  · exact not_t3rFeasible_Icc_of_cornerCertM37 (by norm_num) (by norm_num)
      (by norm_num) selPos_valid cornerCert3_pos q
      (by push_cast; linarith [(not_le.mp h2).le])
      (by push_cast; linarith [h3])
  by_cases h4 : q ≤ (157309531491645436913163 : ℚ) / 156250000000000000000000
  · exact not_t3rFeasible_Icc_of_cornerCertM37 (by norm_num) (by norm_num)
      (by norm_num) selPos_valid cornerCert4_pos q
      (by push_cast; linarith [(not_le.mp h3).le])
      (by push_cast; linarith [h4])
  by_cases h5 : q ≤ (983341881354275626144181913 : ℚ) / 976562500000000000000000000
  · exact not_t3rFeasible_Icc_of_cornerCertM37 (by norm_num) (by norm_num)
      (by norm_num) selPos_valid cornerCert5_pos q
      (by push_cast; linarith [(not_le.mp h4).le])
      (by push_cast; linarith [h5])
  by_cases h6 : q ≤ (1536963360556732803663356330019 : ℚ) / 1525878906250000000000000000000
  · exact not_t3rFeasible_Icc_of_cornerCertM37 (by norm_num) (by norm_num)
      (by norm_num) selPos_valid cornerCert6_pos q
      (by push_cast; linarith [(not_le.mp h5).le])
      (by push_cast; linarith [h6])
  by_cases h7 : q ≤ (4806084428460903477055315243969413 : ℚ) / 4768371582031250000000000000000000
  · exact not_t3rFeasible_Icc_of_cornerCertM37 (by norm_num) (by norm_num)
      (by norm_num) selPos_valid cornerCert7_pos q
      (by push_cast; linarith [(not_le.mp h6).le])
      (by push_cast; linarith [h7])
  by_cases h8 : q ≤ (15038238176654166979706081398380293277 : ℚ) / 14901161193847656250000000000000000000
  · exact not_t3rFeasible_Icc_of_cornerCertM37 (by norm_num) (by norm_num)
      (by norm_num) selPos_valid cornerCert8_pos q
      (by push_cast; linarith [(not_le.mp h7).le])
      (by push_cast; linarith [h8])
  by_cases h9 : q ≤ (47114800207457505147419153021125458836841 : ℚ) / 46566128730773925781250000000000000000000
  · exact not_t3rFeasible_Icc_of_cornerCertM37 (by norm_num) (by norm_num)
      (by norm_num) selPos_valid cornerCert9_pos q
      (by push_cast; linarith [(not_le.mp h8).le])
      (by push_cast; linarith [h9])
  by_cases h10 : q ≤ (147987587451624023668043559639355066206517581 : ℚ) / 145519152283668518066406250000000000000000000
  · exact not_t3rFeasible_Icc_of_cornerCertM37 (by norm_num) (by norm_num)
      (by norm_num) selPos_valid cornerCert10_pos q
      (by push_cast; linarith [(not_le.mp h9).le])
      (by push_cast; linarith [h10])
  by_cases h11 : q ≤ (467196813584777042720013517781443944013976003217 : ℚ) / 454747350886464118957519531250000000000000000000
  · exact not_t3rFeasible_Icc_of_cornerCertM37 (by norm_num) (by norm_num)
      (by norm_num) selPos_valid cornerCert11_pos q
      (by push_cast; linarith [(not_le.mp h10).le])
      (by push_cast; linarith [h11])
  by_cases h12 : q ≤ (1489890638521853989234123108205024737460569474259013 : ℚ) / 1421085471520200371742248535156250000000000000000000
  · exact not_t3rFeasible_Icc_of_cornerCertM37 (by norm_num) (by norm_num)
      (by norm_num) selPos_valid cornerCert12_pos q
      (by push_cast; linarith [(not_le.mp h11).le])
      (by push_cast; linarith [h12])
  by_cases h13 : q ≤ (21 : ℚ) / 20
  · exact not_t3rFeasible_Icc_of_cornerCertM37 (by norm_num) (by norm_num)
      (by norm_num) selPos_valid cornerCert13_pos q
      (by push_cast; linarith [(not_le.mp h12).le])
      (by push_cast; linarith [h13])
  · exact tail_pos q (not_le.mp h13).le
/-- **The successor theorem, gauge -1** (mirror data). -/
theorem successor_neg :
    ∀ q : ℚ, (100663 / 100000 : ℚ) ≤ q → ¬ T3RFeasible (-37) q (-1) := by
  intro q hq
  by_cases h1 : q ≤ (10066400663 : ℚ) / 10000000000
  · exact not_t3rFeasible_Icc_of_cornerCertM37 (by norm_num) (by norm_num)
      (by norm_num) selNeg_valid cornerCert1_neg q
      (by push_cast; linarith [hq])
      (by push_cast; linarith [h1])
  by_cases h2 : q ≤ (503330099550663 : ℚ) / 500000000000000
  · exact not_t3rFeasible_Icc_of_cornerCertM37 (by norm_num) (by norm_num)
      (by norm_num) selNeg_valid cornerCert2_neg q
      (by push_cast; linarith [(not_le.mp h1).le])
      (by push_cast; linarith [h2])
  by_cases h3 : q ≤ (12583755818866125663 : ℚ) / 12500000000000000000
  · exact not_t3rFeasible_Icc_of_cornerCertM37 (by norm_num) (by norm_num)
      (by norm_num) selNeg_valid cornerCert3_neg q
      (by push_cast; linarith [(not_le.mp h2).le])
      (by push_cast; linarith [h3])
  by_cases h4 : q ≤ (157309531491645436913163 : ℚ) / 156250000000000000000000
  · exact not_t3rFeasible_Icc_of_cornerCertM37 (by norm_num) (by norm_num)
      (by norm_num) selNeg_valid cornerCert4_neg q
      (by push_cast; linarith [(not_le.mp h3).le])
      (by push_cast; linarith [h4])
  by_cases h5 : q ≤ (983341881354275626144181913 : ℚ) / 976562500000000000000000000
  · exact not_t3rFeasible_Icc_of_cornerCertM37 (by norm_num) (by norm_num)
      (by norm_num) selNeg_valid cornerCert5_neg q
      (by push_cast; linarith [(not_le.mp h4).le])
      (by push_cast; linarith [h5])
  by_cases h6 : q ≤ (1536963360556732803663356330019 : ℚ) / 1525878906250000000000000000000
  · exact not_t3rFeasible_Icc_of_cornerCertM37 (by norm_num) (by norm_num)
      (by norm_num) selNeg_valid cornerCert6_neg q
      (by push_cast; linarith [(not_le.mp h5).le])
      (by push_cast; linarith [h6])
  by_cases h7 : q ≤ (4806084428460903477055315243969413 : ℚ) / 4768371582031250000000000000000000
  · exact not_t3rFeasible_Icc_of_cornerCertM37 (by norm_num) (by norm_num)
      (by norm_num) selNeg_valid cornerCert7_neg q
      (by push_cast; linarith [(not_le.mp h6).le])
      (by push_cast; linarith [h7])
  by_cases h8 : q ≤ (15038238176654166979706081398380293277 : ℚ) / 14901161193847656250000000000000000000
  · exact not_t3rFeasible_Icc_of_cornerCertM37 (by norm_num) (by norm_num)
      (by norm_num) selNeg_valid cornerCert8_neg q
      (by push_cast; linarith [(not_le.mp h7).le])
      (by push_cast; linarith [h8])
  by_cases h9 : q ≤ (47114800207457505147419153021125458836841 : ℚ) / 46566128730773925781250000000000000000000
  · exact not_t3rFeasible_Icc_of_cornerCertM37 (by norm_num) (by norm_num)
      (by norm_num) selNeg_valid cornerCert9_neg q
      (by push_cast; linarith [(not_le.mp h8).le])
      (by push_cast; linarith [h9])
  by_cases h10 : q ≤ (147987587451624023668043559639355066206517581 : ℚ) / 145519152283668518066406250000000000000000000
  · exact not_t3rFeasible_Icc_of_cornerCertM37 (by norm_num) (by norm_num)
      (by norm_num) selNeg_valid cornerCert10_neg q
      (by push_cast; linarith [(not_le.mp h9).le])
      (by push_cast; linarith [h10])
  by_cases h11 : q ≤ (467196813584777042720013517781443944013976003217 : ℚ) / 454747350886464118957519531250000000000000000000
  · exact not_t3rFeasible_Icc_of_cornerCertM37 (by norm_num) (by norm_num)
      (by norm_num) selNeg_valid cornerCert11_neg q
      (by push_cast; linarith [(not_le.mp h10).le])
      (by push_cast; linarith [h11])
  by_cases h12 : q ≤ (1489890638521853989234123108205024737460569474259013 : ℚ) / 1421085471520200371742248535156250000000000000000000
  · exact not_t3rFeasible_Icc_of_cornerCertM37 (by norm_num) (by norm_num)
      (by norm_num) selNeg_valid cornerCert12_neg q
      (by push_cast; linarith [(not_le.mp h11).le])
      (by push_cast; linarith [h12])
  by_cases h13 : q ≤ (21 : ℚ) / 20
  · exact not_t3rFeasible_Icc_of_cornerCertM37 (by norm_num) (by norm_num)
      (by norm_num) selNeg_valid cornerCert13_neg q
      (by push_cast; linarith [(not_le.mp h12).le])
      (by push_cast; linarith [h13])
  · exact tail_neg q (not_le.mp h13).le
/-! ## Consequences: boundedness discharged, `gammaZ` two-sided, `(B)`
unconditional, the K-L comparison as arithmetic -/
private lemma feasSetM37_ub (eps : ℤ)
    (hpoint : ∀ q : ℚ, (100663 / 100000 : ℚ) ≤ q →
      ¬ T3RFeasible (-37) q eps) :
    ∀ x ∈ feasSet (-37) eps, x ≤ (100663 : ℝ) / 100000 := by
  rintro x ⟨q, rfl, hq1, hfeas⟩
  by_contra hgt
  rw [not_le] at hgt
  have hq : (100663 / 100000 : ℚ) ≤ q := by
    have h1 : ((100663 / 100000 : ℚ) : ℝ) < (q : ℝ) := by push_cast; linarith
    exact_mod_cast h1.le
  exact hpoint q hq hfeas
/-- The explicit boundedness hypothesis of the L160-side gamma facts,
DISCHARGED (gauge +1): the C1 = 0 feasible-rate set is bounded
above. -/
theorem feasSetM37_bddAbove_pos : BddAbove (feasSet (-37) 1) :=
  ⟨(100663 : ℝ) / 100000, fun x hx => feasSetM37_ub 1 successor_pos x hx⟩
/-- The boundedness hypothesis discharged, gauge -1. -/
theorem feasSetM37_bddAbove_neg : BddAbove (feasSet (-37) (-1)) :=
  ⟨(100663 : ℝ) / 100000,
    fun x hx => feasSetM37_ub (-1) successor_neg x hx⟩
private lemma supZ_bracket (eps : ℤ)
    (hmem : ((50331 / 50000 : ℚ) : ℝ) ∈ feasSet (-37) eps)
    (hub : ∀ x ∈ feasSet (-37) eps, x ≤ (100663 : ℝ) / 100000) :
    (100662 : ℝ) / 100000 ≤ sSup (feasSet (-37) eps) ∧
      sSup (feasSet (-37) eps) ≤ (100663 : ℝ) / 100000 := by
  constructor
  · have h1 := le_csSup ⟨_, fun x hx => hub x hx⟩ hmem
    have hcast : ((50331 / 50000 : ℚ) : ℝ) = (100662 : ℝ) / 100000 := by
      push_cast
      norm_num
    rwa [hcast] at h1
  · exact csSup_le ⟨_, hmem⟩ hub
/-- `sup{feasible q}` two-sided (the "sup-binding" hypothesis is
PROVED, not assumed): `100662/10^5 ≤ sup ≤ 100663/10^5`, gauge +1. -/
theorem supZ_bracket_pos :
    (100662 : ℝ) / 100000 ≤ sSup (feasSet (-37) 1) ∧
      sSup (feasSet (-37) 1) ≤ (100663 : ℝ) / 100000 :=
  supZ_bracket 1 w3_pin_mem_pos (feasSetM37_ub 1 successor_pos)
/-- The two-sided sup bracket, gauge -1. -/
theorem supZ_bracket_neg :
    (100662 : ℝ) / 100000 ≤ sSup (feasSet (-37) (-1)) ∧
      sSup (feasSet (-37) (-1)) ≤ (100663 : ℝ) / 100000 :=
  supZ_bracket (-1) w3_pin_mem_neg (feasSetM37_ub (-1) successor_neg)
private lemma gammaZ_le_ceiling (eps : ℤ)
    (hmem : ((50331 / 50000 : ℚ) : ℝ) ∈ feasSet (-37) eps)
    (hub : ∀ x ∈ feasSet (-37) eps, x ≤ (100663 : ℝ) / 100000) :
    gammaZ eps ≤ (6102 : ℝ) / 10 ^ 4 := by
  obtain ⟨hlo, hhi⟩ := supZ_bracket eps hmem hub
  have hsupPos : (0 : ℝ) < sSup (feasSet (-37) eps) :=
    lt_of_lt_of_le (by norm_num) hlo
  have hdigit : Real.logb 2 ((100663 : ℝ) / 100000) ≤ (3051 : ℝ) / 320000 := by
    have hN : (100663 : ℕ) ^ 320000 ≤ 2 ^ 3051 * 100000 ^ 320000 := by
      decide +kernel
    exact_mod_cast logb_le_of_pow (by norm_num) (by norm_num)
      (by norm_num) hN
  have hmono : Real.logb 2 (sSup (feasSet (-37) eps)) ≤
      Real.logb 2 ((100663 : ℝ) / 100000) :=
    Real.logb_le_logb_of_le one_lt_two hsupPos hhi
  unfold gammaZ
  nlinarith [hdigit, hmono]
/-- `gamma(C1=0)` is TWO-SIDED, gauge +1: `0.6092 ≤ gammaZ ≤ 0.6102`
(4th-decimal certs; lower = `gammaZ_lower_pos` instantiated at the
now-proved boundedness). -/
theorem gammaZ_two_sided_pos :
    (6092 : ℝ) / 10 ^ 4 ≤ gammaZ 1 ∧ gammaZ 1 ≤ (6102 : ℝ) / 10 ^ 4 :=
  ⟨(gammaZ_lower_pos feasSetM37_bddAbove_pos).1,
    gammaZ_le_ceiling 1 w3_pin_mem_pos (feasSetM37_ub 1 successor_pos)⟩
/-- `gamma(C1=0)` two-sided, gauge -1. -/
theorem gammaZ_two_sided_neg :
    (6092 : ℝ) / 10 ^ 4 ≤ gammaZ (-1) ∧ gammaZ (-1) ≤ (6102 : ℝ) / 10 ^ 4 :=
  ⟨(gammaZ_lower_neg feasSetM37_bddAbove_neg).1,
    gammaZ_le_ceiling (-1) w3_pin_mem_neg
      (feasSetM37_ub (-1) successor_neg)⟩
/-- `(B)` is UNCONDITIONAL, gauge +1: `0.1597 ≤ gammaZ - gammaW ≤
0.1708` (the conditional two-sided form instantiated with the
successor theorem; upper endpoint via `priceB_upper_digits`). -/
theorem priceB_unconditional_pos :
    (1597 : ℝ) / 10 ^ 4 ≤ gammaZ 1 - gammaW 1 ∧
      gammaZ 1 - gammaW 1 ≤ (1708 : ℝ) / 10 ^ 4 := by
  have h := priceB_conditional_pos successor_pos
  exact ⟨h.1, h.2.trans priceB_upper_digits.2.le⟩
/-- `(B)` unconditional, gauge -1. -/
theorem priceB_unconditional_neg :
    (1597 : ℝ) / 10 ^ 4 ≤ gammaZ (-1) - gammaW (-1) ∧
      gammaZ (-1) - gammaW (-1) ≤ (1708 : ℝ) / 10 ^ 4 := by
  have h := priceB_conditional_neg successor_neg
  exact ⟨h.1, h.2.trans priceB_upper_digits.2.le⟩
/-- The published-constant comparison AS PURE ARITHMETIC (gauge +1):
`gammaZ + 0.001062 ≤ 0.6112620`.  The number `6112620/10^7` is the
six-decimal constant quoted by the card for the untruncated K-L
level-3 value -- literature DATA; this decl asserts arithmetic
about that NUMBER only, no claim about the K-L value itself (a
tree-internal certified separation is the card's `kl_separation`
door, not claimed). -/
theorem klGap_arith_pos :
    gammaZ 1 + (1062 : ℝ) / 10 ^ 6 ≤ (6112620 : ℝ) / 10 ^ 7 := by
  have h := gammaZ_two_sided_pos.2
  norm_num at h ⊢
  linarith
/-- The published-constant comparison, gauge -1 (same disclaimer as
`klGap_arith_pos`: arithmetic on the quoted number only). -/
theorem klGap_arith_neg :
    gammaZ (-1) + (1062 : ℝ) / 10 ^ 6 ≤ (6112620 : ℝ) / 10 ^ 7 := by
  have h := gammaZ_two_sided_neg.2
  norm_num at h ⊢
  linarith
/-! ## The packaged claim -/

/-- **Claim L175**: the four named parts -- the successor theorem
(both gauges), the sup/gammaZ brackets, the unconditional budget
bracket, and the K-L separation arithmetic -- each delivered by its
theorem above. -/
theorem claim : L175.statement := by
  refine ⟨fun eps heps => ?_, fun eps heps => ?_, fun eps heps => ?_,
    fun eps heps => ?_⟩ <;> rcases heps with rfl | rfl
  · exact successor_pos
  · exact successor_neg
  · exact ⟨supZ_bracket_pos, gammaZ_two_sided_pos.1, gammaZ_two_sided_pos.2⟩
  · exact ⟨supZ_bracket_neg, gammaZ_two_sided_neg.1, gammaZ_two_sided_neg.2⟩
  · exact priceB_unconditional_pos
  · exact priceB_unconditional_neg
  · exact klGap_arith_pos
  · exact klGap_arith_neg

end Collatz.L175
