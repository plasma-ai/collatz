/-
Collatz/Wall/L182_EngineGaugeTransport/Proof.lean -- proof of claim L182.

Wiki claim: wiki/theory/wall/wallk/L182_engine_gauge_transport (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Level arithmetic: for `k ≥ 2`, `3^k = 3 * 3^(k-1)` and `3 ∣ 3^(k-1)`
  (`three_pow_eq`, `three_dvd_pow_pred`).
* Units: on `0 < x < 3^k` the gauge is `nu x = 3^k - x` (`nu_eq`), so
  `nu` maps units to units and is an involution there (`nu_unit`,
  `nu_nu`).
* E-equivariance: `nu (eMap a) = eMap (nu a)` by congruence algebra
  modulo `3^k` (`nu_eMap`).
* Determined class: writing `2a - eps = 3q`, the class of `a` is
  `q mod 3^(k-1)` and the class of `nu a` in the (-eps)-system is
  `(2 3^(k-1) - q) mod 3^(k-1)` (`detClass_eq`, `detClass_nu_eq`), which
  is `≡ -c` (`detClass_nu`); `3 ∣ 3^(k-1)` carries the unit clause, so
  liveness transports (`isLive_nu`).
* Lift trios: for a live `a` with reduced class `0 < c < 3^(k-1)`, the
  class of `nu a` is `3^(k-1) - c` (`detClass_nu_live`), and
  `nu (c + t 3^(k-1)) = (3^(k-1) - c) + (2 - t) 3^(k-1)` (`nu_lift`); the
  set image follows (`image_liftTrio`).
* Feasibility transport: the (-eps)-inequality for `u ∘ nu` at `a` is
  literally the eps-inequality for `u` at `nu a` (`ineq_transport`), and
  `nu` is a bijection of the units (`feasible_iff`); the feasible-rate
  sets coincide (`feasibleRates_eq`), hence their suprema and the
  exponents `gamma_k`.
-/
import Collatz.Wall.L182_EngineGaugeTransport.Statement
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace Collatz.L182

/-! ### Level arithmetic -/

theorem three_pow_eq {k : ℕ} (hk : 1 ≤ k) : (3 : ℤ) ^ k = 3 * 3 ^ (k - 1) := by
  rw [← pow_succ']
  congr 1
  omega

theorem three_dvd_pow_pred {k : ℕ} (hk : 2 ≤ k) : (3 : ℤ) ∣ 3 ^ (k - 1) :=
  dvd_pow_self 3 (by omega)

theorem pow_pred_pos (k : ℕ) : (0 : ℤ) < 3 ^ (k - 1) := by positivity

/-- `3 ∣ x % 3^(k-1)` iff `3 ∣ x`, at `k ≥ 2`. -/
theorem three_dvd_emod_iff {k : ℕ} (hk : 2 ≤ k) (x : ℤ) :
    (3 : ℤ) ∣ x % 3 ^ (k - 1) ↔ (3 : ℤ) ∣ x := by
  rw [Int.dvd_iff_emod_eq_zero, Int.dvd_iff_emod_eq_zero,
    Int.emod_emod_of_dvd x (three_dvd_pow_pred hk)]

/-! ### Units and the involution -/

/-- On `0 < x < 3^k` the gauge is `nu x = 3^k - x`. -/
theorem nu_eq {k : ℕ} {x : ℤ} (h0 : 0 < x) (h1 : x < 3 ^ k) : nu k x = 3 ^ k - x := by
  unfold nu
  have hx : -x = (3 ^ k - x) + 3 ^ k * (-1) := by ring
  rw [hx, Int.add_mul_emod_self_left, Int.emod_eq_of_lt (by omega) (by omega)]

theorem IsUnitLabel.pos {k : ℕ} {a : ℤ} (ha : IsUnitLabel k a) : 0 < a := by
  obtain ⟨h0, -, h3⟩ := ha
  rcases h0.lt_or_eq with h | h
  · exact h
  · exact absurd (h ▸ dvd_zero 3) h3

theorem nu_unit_eq {k : ℕ} {a : ℤ} (ha : IsUnitLabel k a) : nu k a = 3 ^ k - a :=
  nu_eq ha.pos ha.2.1

theorem nu_unit {k : ℕ} (hk : 1 ≤ k) {a : ℤ} (ha : IsUnitLabel k a) :
    IsUnitLabel k (nu k a) := by
  rw [nu_unit_eq ha]
  have hpos := ha.pos
  obtain ⟨-, h1, h3⟩ := ha
  have hM := three_pow_eq hk
  refine ⟨by omega, by omega, ?_⟩
  rw [hM]
  omega

theorem nu_nu {k : ℕ} (hk : 1 ≤ k) {a : ℤ} (ha : IsUnitLabel k a) : nu k (nu k a) = a := by
  have hn := nu_unit hk ha
  rw [nu_unit_eq hn, nu_unit_eq ha]
  ring

/-! ### E-equivariance -/

theorem nu_eMap (k : ℕ) (a : ℤ) : nu k (eMap k a) = eMap k (nu k a) := by
  unfold nu eMap
  have h1 : -(2 * a % 3 ^ k) ≡ -(2 * a) [ZMOD 3 ^ k] := (Int.mod_modEq _ _).neg
  have h2 : 2 * (-a % 3 ^ k) ≡ 2 * (-a) [ZMOD 3 ^ k] := (Int.mod_modEq _ _).mul_left 2
  have h3 : -(2 * a) = 2 * (-a) := by ring
  rw [h3] at h1
  exact h1.trans h2.symm

/-! ### The determined class and liveness -/

theorem detClass_eq {k : ℕ} {ε a q : ℤ} (hq : 2 * a - ε = 3 * q) :
    detClass k ε a = q % 3 ^ (k - 1) := by
  unfold detClass
  rw [hq, Int.mul_ediv_cancel_left q (by norm_num)]

theorem exists_q {ε a : ℤ} (h : a ≡ 2 * ε [ZMOD 3]) : ∃ q : ℤ, 2 * a - ε = 3 * q := by
  unfold Int.ModEq at h
  exact ⟨(2 * a - ε) / 3, by omega⟩

/-- The class of `nu a` in the (-eps)-system, from `2a - eps = 3q`. -/
theorem detClass_nu_eq {k : ℕ} (hk : 2 ≤ k) {ε a q : ℤ} (ha : IsUnitLabel k a)
    (hq : 2 * a - ε = 3 * q) :
    detClass k (-ε) (nu k a) = (2 * 3 ^ (k - 1) - q) % 3 ^ (k - 1) := by
  apply detClass_eq
  rw [nu_unit_eq ha, three_pow_eq (by omega)]
  linear_combination (-1 : ℤ) * hq

theorem detClass_nu {k : ℕ} (hk : 2 ≤ k) {ε a : ℤ} (ha : IsUnitLabel k a)
    (hc : a ≡ 2 * ε [ZMOD 3]) :
    detClass k (-ε) (nu k a) ≡ -detClass k ε a [ZMOD 3 ^ (k - 1)] := by
  obtain ⟨q, hq⟩ := exists_q hc
  rw [detClass_nu_eq hk ha hq, detClass_eq hq]
  have h1 : 2 * 3 ^ (k - 1) - q ≡ -q [ZMOD 3 ^ (k - 1)] :=
    Int.modEq_iff_dvd.mpr ⟨-2, by ring⟩
  exact ((Int.mod_modEq _ _).trans h1).trans ((Int.mod_modEq q _).neg.symm)

theorem isLive_nu {k : ℕ} (hk : 2 ≤ k) (ε : ℤ) {a : ℤ} (ha : IsUnitLabel k a) :
    IsLive k ε a ↔ IsLive k (-ε) (nu k a) := by
  have hM := three_pow_eq (k := k) (by omega)
  have hcong : a ≡ 2 * ε [ZMOD 3] ↔ nu k a ≡ 2 * -ε [ZMOD 3] := by
    rw [nu_unit_eq ha, hM]
    unfold Int.ModEq
    omega
  unfold IsLive
  constructor
  · rintro ⟨hc, hd⟩
    obtain ⟨q, hq⟩ := exists_q hc
    refine ⟨hcong.mp hc, ?_⟩
    rw [detClass_nu_eq hk ha hq, three_dvd_emod_iff hk]
    rw [detClass_eq hq, three_dvd_emod_iff hk] at hd
    obtain ⟨N, hN⟩ := three_dvd_pow_pred hk
    rw [hN]
    omega
  · rintro ⟨hc', hd⟩
    have hc := hcong.mpr hc'
    obtain ⟨q, hq⟩ := exists_q hc
    refine ⟨hc, ?_⟩
    rw [detClass_eq hq, three_dvd_emod_iff hk]
    rw [detClass_nu_eq hk ha hq, three_dvd_emod_iff hk] at hd
    obtain ⟨N, hN⟩ := three_dvd_pow_pred hk
    rw [hN] at hd
    omega

/-! ### Lift trios and the index action -/

/-- The reduced class of a live label lies strictly inside `(0, 3^(k-1))`. -/
theorem detClass_bounds {k : ℕ} {ε a : ℤ} (hl : IsLive k ε a) :
    0 < detClass k ε a ∧ detClass k ε a < 3 ^ (k - 1) := by
  have hM := pow_pred_pos k
  have h0 : 0 ≤ detClass k ε a := Int.emod_nonneg _ hM.ne'
  have h1 : detClass k ε a < 3 ^ (k - 1) := Int.emod_lt_of_pos _ hM
  refine ⟨?_, h1⟩
  rcases h0.lt_or_eq with h | h
  · exact h
  · exact absurd (h ▸ dvd_zero 3) hl.2

/-- For a live label with reduced class `c`, the reduced class of `nu a`
in the (-eps)-system is `3^(k-1) - c`. -/
theorem detClass_nu_live {k : ℕ} (hk : 2 ≤ k) {ε a : ℤ} (ha : IsUnitLabel k a)
    (hl : IsLive k ε a) :
    detClass k (-ε) (nu k a) = 3 ^ (k - 1) - detClass k ε a := by
  obtain ⟨q, hq⟩ := exists_q hl.1
  have hb := detClass_bounds hl
  rw [detClass_eq hq] at hb ⊢
  rw [detClass_nu_eq hk ha hq]
  have hsplit : 2 * 3 ^ (k - 1) - q
      = (3 ^ (k - 1) - q % 3 ^ (k - 1)) + 3 ^ (k - 1) * (2 - 1 - q / 3 ^ (k - 1)) := by
    have := Int.emod_def q (3 ^ (k - 1))
    linear_combination this
  rw [hsplit, Int.add_mul_emod_self_left, Int.emod_eq_of_lt (by omega) (by omega)]

theorem nu_lift {k : ℕ} (hk : 2 ≤ k) {ε a : ℤ} (ha : IsUnitLabel k a)
    (hl : IsLive k ε a) {t : ℕ} (ht : t < 3) :
    nu k (lift k ε a t) = lift k (-ε) (nu k a) (2 - t) := by
  have hb := detClass_bounds hl
  have hM := three_pow_eq (k := k) (by omega)
  have hP := pow_pred_pos k
  unfold lift
  rw [detClass_nu_live hk ha hl]
  interval_cases t
  · rw [nu_eq (by push_cast; omega) (by push_cast; omega), hM]
    push_cast
    ring
  · rw [nu_eq (by push_cast; omega) (by push_cast; omega), hM]
    push_cast
    ring
  · rw [nu_eq (by push_cast; omega) (by push_cast; omega), hM]
    push_cast
    ring

theorem image_liftTrio {k : ℕ} (hk : 2 ≤ k) {ε a : ℤ} (ha : IsUnitLabel k a)
    (hl : IsLive k ε a) :
    nu k '' liftTrio k ε a = liftTrio k (-ε) (nu k a) := by
  ext y
  constructor
  · rintro ⟨x, ⟨t, ht, rfl⟩, rfl⟩
    exact ⟨2 - t, by omega, nu_lift hk ha hl ht⟩
  · rintro ⟨s, hs, rfl⟩
    refine ⟨lift k ε a (2 - s), ⟨2 - s, by omega, rfl⟩, ?_⟩
    rw [nu_lift hk ha hl (by omega)]
    congr 1
    omega

/-! ### Part (i) -/

theorem gaugeOnTables_holds : gaugeOnTables := by
  intro k hk ε _hε
  refine ⟨fun a ha => ⟨nu_unit (by omega) ha, nu_nu (by omega) ha⟩,
    fun a _ => nu_eMap k a, fun a ha => isLive_nu hk ε ha,
    fun a ha hc => detClass_nu hk ha hc, fun a ha hl => image_liftTrio hk ha hl,
    fun a ha hl t ht => nu_lift hk ha hl ht, fun t ht => by omega⟩

/-! ### Part (ii): feasibility transport -/

open Classical in
/-- The (-eps)-inequality for `u ∘ nu` at `a` is the eps-inequality for
`u` at `nu a`. -/
theorem ineq_transport {k : ℕ} (hk : 2 ≤ k) (ε : ℤ) {a : ℤ} (ha : IsUnitLabel k a)
    (ρ : ℝ) (u : ℤ → ℝ) :
    (ρ * (u ∘ nu k) a ≤ (u ∘ nu k) (eMap k a)
        + (if IsLive k (-ε) a then trioMin k (-ε) (u ∘ nu k) a else 0)) ↔
      (ρ * u (nu k a) ≤ u (eMap k (nu k a))
        + (if IsLive k ε (nu k a) then trioMin k ε u (nu k a) else 0)) := by
  have hn := nu_unit (by omega) ha
  have hlive : IsLive k (-ε) a ↔ IsLive k ε (nu k a) := by
    rw [isLive_nu hk ε hn, nu_nu (by omega) ha]
  simp only [Function.comp, nu_eMap]
  by_cases hl : IsLive k (-ε) a
  · simp only [hl, hlive.mp hl, ↓reduceIte]
    have htrio : trioMin k (-ε) (u ∘ nu k) a = trioMin k ε u (nu k a) := by
      unfold trioMin
      simp only [Function.comp]
      rw [nu_lift hk ha hl (by norm_num), nu_lift hk ha hl (by norm_num),
        nu_lift hk ha hl (by norm_num), neg_neg]
      simp only [Nat.sub_zero, Nat.sub_self]
      rw [min_comm, min_comm (u (lift k ε (nu k a) 1)), min_assoc]
    rw [htrio]
  · have hl' : ¬ IsLive k ε (nu k a) := fun h => hl (hlive.mpr h)
    simp only [hl, hl', ↓reduceIte]

/-- Feasibility transports across the gauge: `nu` is a bijection of the
units, so the inequalities match one for one. -/
theorem feasible_iff {k : ℕ} (hk : 2 ≤ k) (ε : ℤ) (ρ : ℝ) (u : ℤ → ℝ) :
    Feasible k ε ρ u ↔ Feasible k (-ε) ρ (u ∘ nu k) := by
  constructor
  · rintro ⟨hpos, hineq⟩
    refine ⟨fun a ha => hpos _ (nu_unit (by omega) ha), fun a ha => ?_⟩
    exact (ineq_transport hk ε ha ρ u).mpr (hineq _ (nu_unit (by omega) ha))
  · rintro ⟨hpos, hineq⟩
    refine ⟨fun b hb => ?_, fun b hb => ?_⟩
    · have h := hpos _ (nu_unit (by omega) hb)
      rwa [Function.comp_apply, nu_nu (by omega) hb] at h
    · have h := (ineq_transport hk ε (nu_unit (by omega) hb) ρ u).mp
        (hineq _ (nu_unit (by omega) hb))
      rwa [nu_nu (by omega) hb] at h

/-- The feasible-rate sets of the two signs coincide. -/
theorem feasibleRates_eq {k : ℕ} (hk : 2 ≤ k) : feasibleRates k 1 = feasibleRates k (-1) := by
  ext ρ
  constructor
  · rintro ⟨u, hu⟩
    exact ⟨u ∘ nu k, (feasible_iff hk 1 ρ u).mp hu⟩
  · rintro ⟨u, hu⟩
    have h := (feasible_iff hk (-1) ρ u).mp hu
    rw [neg_neg] at h
    exact ⟨u ∘ nu k, h⟩

/-! ### Part (ii) and the claim -/

theorem signBlindRate_holds : signBlindRate := by
  refine ⟨fun k hk ε _hε ρ u => feasible_iff hk ε ρ u, fun k hk => ?_⟩
  have hset := feasibleRates_eq hk
  have hrho : rhoStar k 1 = rhoStar k (-1) := by
    unfold rhoStar
    rw [hset]
  refine ⟨hset, hrho, ?_⟩
  unfold gammaK
  rw [hrho]

theorem claim : statement :=
  ⟨gaugeOnTables_holds, signBlindRate_holds⟩

end Collatz.L182
