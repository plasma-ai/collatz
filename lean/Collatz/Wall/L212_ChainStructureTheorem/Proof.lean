/-
Collatz/Wall/L212_ChainStructureTheorem/Proof.lean -- the proof of
claim L212, following the wiki proof page
(collatz/theory/wall/chains/L212_chain_structure_theorem/_proof.md).

Route notes (statements exact; the proof follows the page):

* The margin identity, letter positivity, and the suffix value
  formula are Wall/Common's `margin` / `Realized.e_pos` and
  Tower.lean's `suffix_margin` -- the page's per-step induction,
  already banked.
* Theorem D: the value recovery is the margin identity solved for
  `v_0`; injectivity runs the page's remark route (margins pin `v_0`
  via the identity, and the forward map is deterministic: the step
  numerator's exact odd factorization forces letter and successor,
  `two_pow_odd_cancel`). The peel display is the strict 2-adic
  staircase of the page: bottom-splitting `rho`'s word sum gives the
  `R_1` identity and the subtraction recursion, and each `R_i`
  factors as `2^{E_{i-1}}` times (odd leading `3`-cofactor + even
  tail), the page's `v2(R_i) = E_{i-1}`.
* Theorem T is Tower.lean's `realized_iff_tower` bridged from the
  congruence spelling (`Int.modEq_iff_dvd` + `dvd_sub_comm`);
  uniqueness is the page's forward determinism, run backward from
  `v_r = 1` (the word is shared, so values propagate down);
  level 0 iff the completion congruence is the `c^2 = 1`
  transposition.
* Theorem V reads the margin identity in `ZMod (2^k)` (where `3^r`
  is a unit: `ZMod.isUnit_iff_coprime`), in `Int` emod/ediv at
  `3^{r+j}` (`Int.mul_emod_mul_of_pos`), and exactly
  (`Int.mul_ediv_cancel_left`). The simplified-form fence is exact:
  the two (V.1) forms differ by the unit multiple `3^{-r} 2^E`,
  which vanishes in `ZMod (2^k)` iff `2^k | 2^E` iff `k <= E`.
* Corollary VR: each collapse iff is the substitution the page
  names -- `v0Of` evaluated on the chain's margin data IS `v 0`
  (the value formula), so floor and translated floor are the same
  proposition. The mu characterization is `Nat.sInf_mem`/`sInf_le`.
* Corollary A: the margin identity in `ZMod (2^k)` with `2^E = 0`
  (k <= E), the `c^2 = 1` transposition, and unit cancellation at
  `3^r`; bar-attainers land in the k <= r <= E window with
  `3^r - rho = 2^r`.
-/
import Collatz.Wall.L212_ChainStructureTheorem.Statement
import Mathlib.Algebra.BigOperators.Intervals

namespace Collatz

namespace L212

/-! ### Helpers: word-sum monotonicity, exact odd factorization,
casts, units -/

/-- Word sums are monotone. -/
theorem wE_mono (e : ℕ → ℕ) {i k : ℕ} (h : i ≤ k) : wE e i ≤ wE e k :=
  Finset.sum_le_sum_of_subset fun _x hx =>
    Finset.mem_range.mpr (lt_of_lt_of_le (Finset.mem_range.mp hx) h)

/-- Odd naturals cast to odd integers. -/
theorem odd_natCast {n : ℕ} (h : Odd n) : Odd (n : ℤ) := by
  obtain ⟨t, ht⟩ := h
  exact ⟨t, by exact_mod_cast ht⟩

/-- Exact odd factorizations at base 2 are unique (the page's
"forward determinism" engine): `2^a x = 2^b y` with `x, y` odd forces
`a = b` and `x = y`. -/
theorem two_pow_odd_cancel {a b : ℕ} {x y : ℤ} (hx : Odd x) (hy : Odd y)
    (h : (2 : ℤ) ^ a * x = 2 ^ b * y) : a = b ∧ x = y := by
  -- reduce to the a ≤ b case
  suffices hle : ∀ {a b : ℕ} {x y : ℤ}, a ≤ b → Odd x → Odd y →
      (2 : ℤ) ^ a * x = 2 ^ b * y → a = b ∧ x = y by
    rcases Nat.le_total a b with hab | hab
    · exact hle hab hx hy h
    · obtain ⟨hba, hyx⟩ := hle hab hy hx h.symm
      exact ⟨hba.symm, hyx.symm⟩
  intro a b x y hab hx hy h
  have hb : b = a + (b - a) := by omega
  rw [hb, pow_add, mul_assoc] at h
  have hx' : x = 2 ^ (b - a) * y := mul_left_cancel₀ (by positivity) h
  have hba : b - a = 0 := by
    by_contra hne
    obtain ⟨d, hd⟩ : ∃ d, b - a = d + 1 := ⟨b - a - 1, by omega⟩
    rw [hd, pow_succ] at hx'
    have hev : x = 2 * (2 ^ d * y) := by rw [hx']; ring
    obtain ⟨s, hs⟩ := hx
    omega
  rw [hba, pow_zero, one_mul] at hx'
  exact ⟨by omega, hx'⟩

/-- The margin identity read in `ZMod m`. -/
theorem margin_zmod {c : ℤ} {r : ℕ} {v e : ℕ → ℕ}
    (h : Realized c r v e) (m : ℕ) :
    (2 : ZMod m) ^ wE e r
      = 3 ^ r * ((v 0 : ℕ) : ZMod m) + (c : ZMod m) * ((rho r e : ℕ) : ZMod m) := by
  have hm := congrArg (fun z : ℤ => (z : ZMod m)) (margin h)
  simp only [Int.cast_add, Int.cast_mul, Int.cast_pow, Int.cast_ofNat,
    Int.cast_natCast] at hm
  exact hm

/-- `3^r` is a unit at every 2-power modulus. -/
theorem isUnit_three_pow (k r : ℕ) : IsUnit ((3 : ZMod (2 ^ k)) ^ r) := by
  refine IsUnit.pow r ?_
  have h3 : ((3 : ℕ) : ZMod (2 ^ k)) = 3 := by push_cast; rfl
  rw [← h3, ZMod.isUnit_iff_coprime]
  exact Nat.Coprime.pow_right k (by decide)

/-- `Int.ModEq` at the statement's modulus `(2 : ℤ)^k` is equality in
`ZMod (2^k)`. -/
theorem modEq_two_pow_iff (k : ℕ) (a b : ℤ) :
    a ≡ b [ZMOD (2 : ℤ) ^ k] ↔ ((a : ZMod (2 ^ k)) = (b : ZMod (2 ^ k))) := by
  have hmodulus : ((2 ^ k : ℕ) : ℤ) = (2 : ℤ) ^ k := by push_cast; rfl
  rw [← hmodulus, ← ZMod.intCast_eq_intCast_iff]

/-- `2^E` vanishes in `ZMod (2^k)` exactly when `k ≤ E`. -/
theorem two_pow_eq_zero_iff (k E : ℕ) :
    ((2 : ZMod (2 ^ k)) ^ E = 0) ↔ k ≤ E := by
  have hcast : ((2 : ZMod (2 ^ k)) ^ E) = ((2 ^ E : ℕ) : ZMod (2 ^ k)) := by
    push_cast; rfl
  rw [hcast, ZMod.natCast_eq_zero_iff]
  exact Nat.pow_dvd_pow_iff_le_right (by norm_num : (1 : ℕ) < 2)

/-! ### The conventions parts -/

theorem letterPos_holds : letterPos := by
  intro c r v e hc h i hi
  have hodd : Odd c := by
    rcases hc with rfl | rfl
    · exact odd_one
    · exact ⟨-1, by ring⟩
  exact h.e_pos hodd hi

theorem marginIdentity_holds : marginIdentity :=
  fun _c _r _v _e _hc h => margin h

/-! ### Theorem D -/

theorem determination_holds : determination := by
  intro c r v e v' e' hc _hr h h' hE hrho
  -- margins pin the start value
  have hm := margin h
  have hm' := margin h'
  rw [hE, hrho] at hm
  have hv0 : (v 0 : ℤ) = v' 0 := by
    have h3 : ((3 : ℤ) ^ r) ≠ 0 := by positivity
    have hmm : (3 : ℤ) ^ r * v 0 = 3 ^ r * v' 0 := by linarith
    exact mul_left_cancel₀ h3 hmm
  -- forward determinism propagates values
  have hval : ∀ i, i ≤ r → v i = v' i := by
    intro i
    induction i with
    | zero => intro _; exact_mod_cast hv0
    | succ n ih =>
      intro hn
      have hvn := ih (by omega)
      have hs := h.2.2 n (by omega)
      have hs' := h'.2.2 n (by omega)
      have heq : (2 : ℤ) ^ e n * v (n + 1) = 2 ^ e' n * v' (n + 1) := by
        rw [← hs, ← hs', hvn]
      have hov := odd_natCast (h.1 (n + 1) hn)
      have hov' := odd_natCast (h'.1 (n + 1) hn)
      exact_mod_cast (two_pow_odd_cancel hov hov' heq).2
  refine ⟨fun i hi => ?_, hval⟩
  -- ... and letters
  have hs := h.2.2 i hi
  have hs' := h'.2.2 i hi
  have heq : (2 : ℤ) ^ e i * v (i + 1) = 2 ^ e' i * v' (i + 1) := by
    rw [← hs, ← hs', hval i (le_of_lt hi)]
  have hov := odd_natCast (h.1 (i + 1) hi)
  have hov' := odd_natCast (h'.1 (i + 1) hi)
  exact (two_pow_odd_cancel hov hov' heq).1

theorem peelRecursion_holds : peelRecursion := by
  intro r e hr
  refine ⟨?_, fun i hi => ?_, ?_⟩
  · -- R_1 + 3^{r-1} = rho: split rho's bottom term
    have h0 : rho r e
        = 3 ^ (r - 1 - 0) * 2 ^ wE e 0
          + ∑ k ∈ Finset.Ico 1 r, 3 ^ (r - 1 - k) * 2 ^ wE e k := by
      show (∑ i ∈ Finset.range r, 3 ^ (r - 1 - i) * 2 ^ wE e i) = _
      rw [Finset.range_eq_Ico,
        Finset.sum_eq_sum_Ico_succ_bot (by omega : 0 < r)]
    have hw0 : wE e 0 = 0 := by simp [wE]
    rw [h0, hw0]
    show (∑ k ∈ Finset.Ico 1 r, 3 ^ (r - 1 - k) * 2 ^ wE e k) + 3 ^ (r - 1) = _
    simp only [Nat.sub_zero, pow_zero, mul_one]
    ring
  · -- the subtraction recursion, subtraction-free
    show peelR r e (i + 1) + 3 ^ (r - 1 - i) * 2 ^ wE e i = peelR r e i
    unfold peelR
    rw [Finset.sum_eq_sum_Ico_succ_bot hi]
    ring
  · -- termination
    show peelR r e r = 0
    unfold peelR
    simp

theorem peelValuation_holds : peelValuation := by
  intro r e he i hi1 hir
  refine ⟨∑ k ∈ Finset.Ico i r, 3 ^ (r - 1 - k) * 2 ^ (wE e k - wE e i), ?_, ?_⟩
  · -- the cofactor is odd: leading 3-power + even tail
    rw [Finset.sum_eq_sum_Ico_succ_bot hir, Nat.sub_self, pow_zero, mul_one]
    refine Odd.add_even (Odd.pow (Nat.odd_iff.mpr rfl : Odd 3)) ?_
    have hdvd : 2 ∣ ∑ k ∈ Finset.Ico (i + 1) r,
        3 ^ (r - 1 - k) * 2 ^ (wE e k - wE e i) := by
      refine Finset.dvd_sum fun k hk => ?_
      obtain ⟨hik, _⟩ := Finset.mem_Ico.mp hk
      have h1 : wE e i + e i ≤ wE e k := by
        rw [← wE_succ]
        exact wE_mono e hik
      have hei := he i hir
      exact Dvd.dvd.mul_left
        (dvd_pow_self 2 (by omega : wE e k - wE e i ≠ 0)) _
    obtain ⟨t, ht⟩ := hdvd
    exact ⟨t, by omega⟩
  · -- the exact factorization R_i = 2^{E_{i-1}} * cofactor
    unfold peelR
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun k hk => ?_
    obtain ⟨hik, _⟩ := Finset.mem_Ico.mp hk
    have hle : wE e i ≤ wE e k := wE_mono e hik
    have hpow : wE e i + (wE e k - wE e i) = wE e k := by omega
    calc 3 ^ (r - 1 - k) * 2 ^ wE e k
        = 3 ^ (r - 1 - k) * 2 ^ (wE e i + (wE e k - wE e i)) := by rw [hpow]
      _ = 2 ^ wE e i * (3 ^ (r - 1 - k) * 2 ^ (wE e k - wE e i)) := by
          rw [pow_add]; ring

theorem letterRecovery_holds : letterRecovery :=
  fun e => ⟨by simp [wE], fun i => wE_succ e i⟩

theorem valueFormula_holds : valueFormula := by
  intro c r v e _hc h
  have hm := margin h
  have hnum : (2 : ℤ) ^ wE e r - c * rho r e = 3 ^ r * v 0 := by linarith
  rw [hnum, Int.mul_ediv_cancel_left _ (by positivity : ((3 : ℤ) ^ r) ≠ 0)]

/-! ### Theorem T -/

/-- The congruence spelling of the tower is Tower.lean's
divisibility spelling. -/
theorem towerHolds_iff_towerOK (c : ℤ) (r : ℕ) (e : ℕ → ℕ) :
    towerHolds c r e ↔ TowerOK c r e := by
  unfold towerHolds TowerOK
  refine forall_congr' fun i => imp_congr_right fun _hi => ?_
  rw [Int.modEq_iff_dvd, dvd_sub_comm]

theorem towerCharacterization_holds : towerCharacterization := by
  intro c hc r e he
  rw [towerHolds_iff_towerOK]
  exact realized_iff_tower hc he

theorem towerValues_holds : towerValues := by
  intro c r v e _hc h i hi
  have hsm := suffix_margin h hi
  linarith

theorem towerUnique_holds : towerUnique := by
  intro c r v v' e _hc h h'
  have key : ∀ d i, i + d = r → v i = v' i := by
    intro d
    induction d with
    | zero =>
      intro i hi
      have hir : i = r := by omega
      rw [hir, h.2.1, h'.2.1]
    | succ n ih =>
      intro i hi
      have hnext := ih (i + 1) (by omega)
      have hs := h.2.2 i (by omega)
      have hs' := h'.2.2 i (by omega)
      rw [hnext] at hs
      have h3v : 3 * (v i : ℤ) = 3 * v' i := by linarith
      exact_mod_cast mul_left_cancel₀ (by norm_num : (3 : ℤ) ≠ 0) h3v
  intro i hi
  exact key (r - i) i (by omega)

theorem completionCongruence_holds : completionCongruence := by
  intro c hc r e _hr
  simp only [eSh_zero, Nat.sub_zero]
  rcases hc with rfl | rfl
  · simp only [one_mul]
    rw [Int.modEq_iff_dvd, Int.modEq_iff_dvd]
    exact dvd_sub_comm
  · rw [Int.modEq_iff_dvd, Int.modEq_iff_dvd,
      show (-1 : ℤ) * (rho r e : ℕ) - 2 ^ wE e r
          = -1 * 2 ^ wE e r - (rho r e : ℕ) by ring]

/-! ### Theorem V -/

theorem v1Unconditional_holds : v1Unconditional := by
  intro c r v e _hc h k _hk
  have hu := isUnit_three_pow k r
  have hm := margin_zmod h (2 ^ k)
  have h2 : (3 : ZMod (2 ^ k)) ^ r * ((v 0 : ℕ) : ZMod (2 ^ k))
      = 2 ^ wE e r - (c : ZMod (2 ^ k)) * ((rho r e : ℕ) : ZMod (2 ^ k)) := by
    rw [hm]; ring
  calc ((v 0 : ℕ) : ZMod (2 ^ k))
      = ((3 : ZMod (2 ^ k)) ^ r)⁻¹
          * ((3 : ZMod (2 ^ k)) ^ r * ((v 0 : ℕ) : ZMod (2 ^ k))) := by
        rw [← mul_assoc, ZMod.inv_mul_of_unit _ hu, one_mul]
    _ = ((3 : ZMod (2 ^ k)) ^ r)⁻¹
          * (2 ^ wE e r - (c : ZMod (2 ^ k)) * ((rho r e : ℕ) : ZMod (2 ^ k))) := by
        rw [h2]

theorem v1SimplifiedIff_holds : v1SimplifiedIff := by
  intro c r v e hc h k hk
  have hu := isUnit_three_pow k r
  have huncond := v1Unconditional_holds c r v e hc h k hk
  have key : ((v 0 : ℕ) : ZMod (2 ^ k))
      = -((c : ZMod (2 ^ k)) * ((3 : ZMod (2 ^ k)) ^ r)⁻¹ * ((rho r e : ℕ) : ZMod (2 ^ k)))
      ↔ ((2 : ZMod (2 ^ k)) ^ wE e r = 0) := by
    rw [huncond]
    constructor
    · intro hs
      have h0 : ((3 : ZMod (2 ^ k)) ^ r)⁻¹ * ((2 : ZMod (2 ^ k)) ^ wE e r) = 0 := by
        calc ((3 : ZMod (2 ^ k)) ^ r)⁻¹ * ((2 : ZMod (2 ^ k)) ^ wE e r)
            = ((3 : ZMod (2 ^ k)) ^ r)⁻¹
                * (2 ^ wE e r - (c : ZMod (2 ^ k)) * ((rho r e : ℕ) : ZMod (2 ^ k)))
              - -((c : ZMod (2 ^ k)) * ((3 : ZMod (2 ^ k)) ^ r)⁻¹
                * ((rho r e : ℕ) : ZMod (2 ^ k))) := by ring
          _ = 0 := sub_eq_zero.mpr hs
      have hmul := congrArg (fun z => (3 : ZMod (2 ^ k)) ^ r * z) h0
      simpa [← mul_assoc, ZMod.mul_inv_of_unit _ hu] using hmul
    · intro h0
      rw [h0]
      ring
  rw [key, two_pow_eq_zero_iff]

theorem v2Triadic_holds : v2Triadic := by
  intro c r v e _hc h j _hj
  have hm := margin h
  have hnum : (2 : ℤ) ^ wE e r - c * rho r e = 3 ^ r * v 0 := by linarith
  rw [hnum, pow_add,
    Int.mul_emod_mul_of_pos _ _ (by positivity : (0 : ℤ) < 3 ^ r),
    Int.mul_ediv_cancel_left _ (by positivity : ((3 : ℤ) ^ r) ≠ 0)]

/-! ### Corollary VR -/

/-- The one translation formula evaluates to the start value on the
chain's own margin data -- the substitution all four collapses run. -/
theorem v0Of_eq {c : ℤ} {r : ℕ} {v e : ℕ → ℕ} (hc : c = 1 ∨ c = -1)
    (h : Realized c r v e) : v0Of c r (wE e r) (rho r e) = (v 0 : ℤ) :=
  (valueFormula_holds c r v e hc h).symm

theorem vr1Collapse_holds : vr1Collapse := by
  intro g k c r v e hc h
  rw [v0Of_eq hc h]

theorem vr2Collapse_holds : vr2Collapse := by
  intro g j c r v e hc h
  rw [v0Of_eq hc h]

theorem vr3Collapse_holds : vr3Collapse := by
  intro g m c r v e hc h
  rw [v0Of_eq hc h]

theorem vr4Collapse_holds : vr4Collapse := by
  intro g hg m c r v e hc h
  rw [v0Of_eq hc h]

theorem muCharacterization_holds : muCharacterization := by
  intro c r E hne
  refine ⟨Nat.sInf_mem hne, fun b => ⟨fun hb => hb _ (Nat.sInf_mem hne),
    fun hb R hR => le_trans hb (Nat.sInf_le hR)⟩⟩

/-! ### Corollary A -/

theorem anchor_holds : anchor := by
  intro c r v e hc h k hkE
  have hu := isUnit_three_pow k r
  have hm := margin_zmod h (2 ^ k)
  have h2E : (2 : ZMod (2 ^ k)) ^ wE e r = 0 :=
    (two_pow_eq_zero_iff k (wE e r)).mpr hkE
  have hkey : (3 : ZMod (2 ^ k)) ^ r * ((v 0 : ℕ) : ZMod (2 ^ k))
      = -((c : ZMod (2 ^ k)) * ((rho r e : ℕ) : ZMod (2 ^ k))) := by
    rw [h2E] at hm
    linear_combination -hm
  have hc2 : (c : ZMod (2 ^ k)) * (c : ZMod (2 ^ k)) = 1 := by
    rcases hc with rfl | rfl <;> push_cast <;> ring
  rw [modEq_two_pow_iff, modEq_two_pow_iff]
  simp only [Int.cast_natCast, Int.cast_neg, Int.cast_one, Int.cast_mul,
    Int.cast_pow, Int.cast_ofNat]
  constructor
  · intro hv
    linear_combination (c : ZMod (2 ^ k)) * hkey
      - ((rho r e : ℕ) : ZMod (2 ^ k)) * hc2
      - (c : ZMod (2 ^ k)) * 3 ^ r * hv
  · intro hrho
    have h30 : (3 : ZMod (2 ^ k)) ^ r * ((v 0 : ℕ) : ZMod (2 ^ k))
        = (3 : ZMod (2 ^ k)) ^ r * (-1) := by
      linear_combination hkey - (c : ZMod (2 ^ k)) * hrho
        - (3 : ZMod (2 ^ k)) ^ r * hc2
    exact hu.mul_left_cancel h30

theorem anchorBar_holds : anchorBar := by
  intro r v e h hbar k hk
  have hE : r ≤ wE e r := h.wE_ge odd_one le_rfl
  rw [anchor_holds 1 r v e (Or.inl rfl) h k (le_trans hk hE)]
  rw [Int.modEq_iff_dvd]
  have hbz : (rho r e : ℤ) + 2 ^ r = 3 ^ r := by exact_mod_cast hbar
  rw [show (1 : ℤ) * 3 ^ r - (rho r e : ℕ) = 2 ^ r by linarith]
  exact pow_dvd_pow 2 hk

/-! ### Assembly -/

theorem claim : L212.statement :=
  ⟨letterPos_holds, marginIdentity_holds, determination_holds,
    peelRecursion_holds, peelValuation_holds, letterRecovery_holds,
    valueFormula_holds, towerCharacterization_holds, towerValues_holds,
    towerUnique_holds, completionCongruence_holds, v1Unconditional_holds,
    v1SimplifiedIff_holds, v2Triadic_holds, vr1Collapse_holds,
    vr2Collapse_holds, vr3Collapse_holds, vr4Collapse_holds,
    muCharacterization_holds, anchor_holds, anchorBar_holds⟩

end L212

end Collatz
