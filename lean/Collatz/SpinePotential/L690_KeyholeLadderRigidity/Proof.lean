/-
Collatz/SpinePotential/L690_KeyholeLadderRigidity/Proof.lean -- proof of
claim L690.

Wiki claim: wiki/theory/spine_potential/L690_keyhole_ladder_rigidity (see
Statement.lean for the statement transcription; the card's derivation
package carries the prose proof this module renders).

Proof route:

* Rung arithmetic: an admissible conductor is odd, hence a unit modulo
  `2 ^ a` and not a divisor of it; the canonical lifts of the residue `r`
  are `r + k D` for `k < ell`, which gives the closed form of `ell`, the
  bound `i < ell` and `ell <= ceil(2^a / D)`.
* Lemma 1 (`singleRungFiber`): the numerator satisfies
  `Xhat(nu) = D * R(nu)` in `ZMod (2 ^ a)`, so two seeds with the same
  residue differ by the lift-index difference `delta`, which stays in the
  window `[-i, ell - 1 - i]`; conversely a translate inside the window
  keeps the numerator on the lifts of `r`. The residue class count follows
  from injectivity of the translates modulo `2 ^ a`.
* Theorem 2 (`ladderRigidity`, `ladderRigidityLimit`): the per-rung
  translates `m_j` agree between consecutive rungs, since they are
  congruent modulo `2 ^ {A_j}` and (LC) puts their difference below that
  modulus; so a single `Delta` serves every rung and lies in the
  intersection of the windows. For `J = infinity`, divisibility by
  arbitrarily high powers of `2` forces equality in `ℤ_[2]`. The run-size
  bounds are the window arithmetic and `ell <= ceil`.
-/
import Collatz.SpinePotential.L690_KeyholeLadderRigidity.Statement

namespace Collatz.L690

lemma conductor_odd {a k : ℕ} (h : AdmissibleRung a k) : Odd (conductor a k) := by
  obtain ⟨-, h1, h2⟩ := h
  have ha : a ≠ 0 := by
    rintro rfl
    simp at h2
    omega
  unfold conductor
  rw [Int.natAbs_odd]
  have h3 : Odd ((3 : ℤ) ^ k) := Odd.pow (by decide)
  have h2 : Even ((2 : ℤ) ^ a) := Int.even_pow.2 ⟨even_two, ha⟩
  exact h2.sub_odd h3

/-- The closed form `Q + [r < S]` of the number of lifts of `r` below `N`
(`N = Q D + S`). -/
def liftBound (N D r : ℕ) : ℕ :=
  if r < N % D then N / D + 1 else N / D

lemma lift_lt_iff {N D r k : ℕ} (hD : 0 < D) (hr : r < D) :
    r + k * D < N ↔ k < liftBound N D r := by
  have h := Nat.mod_add_div N D
  have hS := Nat.mod_lt N hD
  unfold liftBound
  generalize N / D = Q at *
  generalize N % D = S at *
  split_ifs with hrS
  · constructor
    · intro h1
      by_contra hk
      have h2 : (Q + 1) * D ≤ k * D := Nat.mul_le_mul_right _ (by omega)
      nlinarith
    · intro h1
      have h2 : k * D ≤ Q * D := Nat.mul_le_mul_right _ (by omega)
      nlinarith
  · constructor
    · intro h1
      by_contra hk
      have h2 : Q * D ≤ k * D := Nat.mul_le_mul_right _ (by omega)
      nlinarith
    · intro h1
      have h2 : (k + 1) * D ≤ Q * D := Nat.mul_le_mul_right _ (by omega)
      nlinarith

lemma card_lifts {N D r : ℕ} (hD : 0 < D) (hr : r < D) :
    ((Finset.range N).filter (fun x => x % D = r)).card = liftBound N D r := by
  have himg : (Finset.range N).filter (fun x => x % D = r)
      = (Finset.range (liftBound N D r)).image (fun k => r + k * D) := by
    ext x
    simp only [Finset.mem_filter, Finset.mem_range, Finset.mem_image]
    constructor
    · rintro ⟨hx, hmod⟩
      refine ⟨x / D, ?_, ?_⟩
      · rw [← lift_lt_iff hD hr]
        have := Nat.mod_add_div x D
        rw [hmod] at this
        have h2 : r + x / D * D = x := by rw [mul_comm]; exact this
        rw [h2]; exact hx
      · have := Nat.mod_add_div x D
        rw [hmod] at this
        rw [mul_comm]; exact this
    · rintro ⟨k, hk, rfl⟩
      refine ⟨(lift_lt_iff hD hr).2 hk, ?_⟩
      rw [Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt hr]
  rw [himg, Finset.card_image_of_injective, Finset.card_range]
  intro k k' hkk
  have : k * D = k' * D := by simpa using hkk
  exact Nat.eq_of_mul_eq_mul_right hD this

lemma conductor_pos {a k : ℕ} (h : AdmissibleRung a k) : 0 < conductor a k := by
  have := h.2.1
  omega

lemma keyholeResidue_lt {a k : ℕ} (h : AdmissibleRung a k) (nu : ℤ_[2]) :
    keyholeResidue a k nu < conductor a k :=
  Nat.mod_lt _ (conductor_pos h)

lemma liftCount_eq {a k : ℕ} (h : AdmissibleRung a k) (nu : ℤ_[2]) :
    liftCount a k nu = liftBound (2 ^ a) (conductor a k) (keyholeResidue a k nu) :=
  card_lifts (conductor_pos h) (keyholeResidue_lt h nu)

lemma bridge_eq (a k : ℕ) (nu : ℤ_[2]) :
    bridgeNumerator a k nu
      = keyholeResidue a k nu + liftIndex a k nu * conductor a k := by
  unfold keyholeResidue liftIndex
  rw [mul_comm]
  exact (Nat.mod_add_div _ _).symm

lemma bridge_lt {a k : ℕ} (nu : ℤ_[2]) : bridgeNumerator a k nu < 2 ^ a :=
  Nat.mod_lt _ (by positivity)

lemma liftIndex_lt_liftCount {a k : ℕ} (h : AdmissibleRung a k) (nu : ℤ_[2]) :
    liftIndex a k nu < liftCount a k nu := by
  rw [liftCount_eq h, ← lift_lt_iff (conductor_pos h) (keyholeResidue_lt h nu),
    ← bridge_eq]
  exact bridge_lt nu

lemma two_pow_coprime {a k : ℕ} (h : AdmissibleRung a k) :
    Nat.Coprime (conductor a k) (2 ^ a) :=
  Nat.Coprime.pow_right _ (Nat.coprime_two_right.2 (conductor_odd h))

lemma conductor_unit {a k : ℕ} (h : AdmissibleRung a k) :
    IsUnit ((conductor a k : ℕ) : ZMod (2 ^ a)) :=
  (ZMod.isUnit_iff_coprime _ _).2 (two_pow_coprime h)

lemma liftCount_le_two_pow {a k : ℕ} (h : AdmissibleRung a k) (nu : ℤ_[2]) :
    liftCount a k nu ≤ 2 ^ a := by
  rw [liftCount_eq h]
  have h1 := h.2.1
  have h2 : 2 ≤ conductor a k := h1
  have h3 : 2 ^ a / conductor a k ≤ 2 ^ a / 2 := Nat.div_le_div_left h2 (by norm_num)
  have h4 : 2 ≤ 2 ^ a := by
    have := h.2.2
    omega
  unfold liftBound
  split_ifs <;> omega

lemma liftCount_le_ceil {a k : ℕ} (h : AdmissibleRung a k) (nu : ℤ_[2]) :
    (liftCount a k nu : ℤ) ≤ liftCeil a k := by
  have hnd : ¬ conductor a k ∣ 2 ^ a := fun hd =>
    absurd ((Nat.Coprime.eq_one_of_dvd (two_pow_coprime h) hd)) (by have := h.2.1; omega)
  have hD := conductor_pos h
  have hq : ((2 ^ a / conductor a k : ℕ) : ℚ) < (2 : ℚ) ^ a / conductor a k := by
    rw [lt_div_iff₀ (by exact_mod_cast hD)]
    have : 2 ^ a / conductor a k * conductor a k < 2 ^ a := by
      rcases lt_or_eq_of_le (Nat.div_mul_le_self (2 ^ a) (conductor a k)) with h1 | h1
      · exact h1
      · exact absurd ⟨_, h1.symm.trans (mul_comm _ _)⟩ hnd
    exact_mod_cast this
  have hc : ((2 ^ a / conductor a k : ℕ) : ℤ) < liftCeil a k := by
    unfold liftCeil
    rw [Int.lt_ceil]
    exact_mod_cast hq
  rw [liftCount_eq h]
  unfold liftBound
  split_ifs <;> omega

lemma cast_bridge (a k : ℕ) (nu : ℤ_[2]) :
    ((bridgeNumerator a k nu : ℕ) : ZMod (2 ^ a))
      = (conductor a k : ZMod (2 ^ a)) * PadicInt.toZModPow a nu := by
  unfold bridgeNumerator seedResidue
  rw [ZMod.natCast_mod, Nat.cast_mul, ZMod.natCast_zmod_val]

lemma fiber_iff {a k : ℕ} (h : AdmissibleRung a k) (nu nu' : ℤ_[2]) :
    keyholeResidue a k nu' = keyholeResidue a k nu ↔
      ∃ δ : ℤ, -(liftIndex a k nu : ℤ) ≤ δ ∧
        δ ≤ (liftCount a k nu : ℤ) - 1 - liftIndex a k nu ∧
        PadicInt.toZModPow a nu' = PadicInt.toZModPow a nu + δ := by
  have u := conductor_unit h
  have e1 := cast_bridge a k nu'
  have e2 := cast_bridge a k nu
  rw [bridge_eq a k nu'] at e1
  rw [bridge_eq a k nu] at e2
  constructor
  · intro hr
    have hl : liftCount a k nu' = liftCount a k nu := by
      rw [liftCount_eq h, liftCount_eq h, hr]
    have hi := liftIndex_lt_liftCount h nu'
    have hi0 := liftIndex_lt_liftCount h nu
    rw [hl] at hi
    refine ⟨(liftIndex a k nu' : ℤ) - liftIndex a k nu, by omega, by omega, ?_⟩
    rw [hr] at e1
    push_cast at e1 e2 ⊢
    apply u.mul_left_cancel
    linear_combination -e1 + e2
  · rintro ⟨δ, hlo, hhi, he⟩
    have hi0 := liftIndex_lt_liftCount h nu
    have hk : ((((liftIndex a k nu : ℤ) + δ).toNat : ℕ) : ℤ) = (liftIndex a k nu : ℤ) + δ :=
      Int.toNat_of_nonneg (by omega)
    set k' := ((liftIndex a k nu : ℤ) + δ).toNat with hk'
    have hlt : k' < liftBound (2 ^ a) (conductor a k) (keyholeResidue a k nu) := by
      rw [← liftCount_eq h]
      omega
    have hY := (lift_lt_iff (conductor_pos h) (keyholeResidue_lt h nu)).2 hlt
    have hkc : ((k' : ℕ) : ZMod (2 ^ a)) = (liftIndex a k nu : ZMod (2 ^ a)) + δ := by
      have := congrArg (fun z : ℤ => (z : ZMod (2 ^ a))) hk
      push_cast at this
      exact this
    have hX : bridgeNumerator a k nu' = keyholeResidue a k nu + k' * conductor a k := by
      have hc : ((bridgeNumerator a k nu' : ℕ) : ZMod (2 ^ a))
          = ((keyholeResidue a k nu + k' * conductor a k : ℕ) : ZMod (2 ^ a)) := by
        rw [cast_bridge, he]
        push_cast
        rw [hkc]
        push_cast at e2
        linear_combination -e2
      have hm := (ZMod.natCast_eq_natCast_iff _ _ _).1 hc
      unfold Nat.ModEq at hm
      rwa [Nat.mod_eq_of_lt (bridge_lt nu'), Nat.mod_eq_of_lt hY] at hm
    show bridgeNumerator a k nu' % conductor a k = keyholeResidue a k nu
    rw [hX, Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt (keyholeResidue_lt h nu)]

lemma two_pow_dvd_iff (a : ℕ) (x : ℤ_[2]) :
    (2 : ℤ_[2]) ^ a ∣ x ↔ PadicInt.toZModPow a x = 0 := by
  rw [← RingHom.mem_ker, PadicInt.ker_toZModPow, Ideal.mem_span_singleton]
  simp

lemma fiber_dvd_iff {a k : ℕ} (h : AdmissibleRung a k) (nu nu' : ℤ_[2]) :
    keyholeResidue a k nu' = keyholeResidue a k nu ↔
      ∃ δ : ℤ, -(liftIndex a k nu : ℤ) ≤ δ ∧
        δ ≤ (liftCount a k nu : ℤ) - 1 - liftIndex a k nu ∧
        (2 : ℤ_[2]) ^ a ∣ nu' - (nu + δ) := by
  rw [fiber_iff h]
  refine exists_congr fun δ => and_congr_right fun _ => and_congr_right fun _ => ?_
  rw [two_pow_dvd_iff, map_sub, map_add, map_intCast, sub_eq_zero]

lemma singleRungFiber : SingleRungFiber := by
  intro a k h nu
  refine ⟨liftCount_eq h nu, ?_, ?_, ?_⟩
  · have := liftIndex_lt_liftCount h nu
    rw [Int.card_Icc]
    omega
  · ext nu'
    exact fiber_dvd_iff h nu nu'
  · have himg : (fun nu' : ℤ_[2] => PadicInt.toZModPow a nu') ''
        {nu' : ℤ_[2] | keyholeResidue a k nu' = keyholeResidue a k nu}
        = (fun δ : ℤ => PadicInt.toZModPow a nu + (δ : ZMod (2 ^ a))) ''
          (Finset.Icc (-(liftIndex a k nu : ℤ))
            ((liftCount a k nu : ℤ) - 1 - liftIndex a k nu) : Set ℤ) := by
      ext ρ
      constructor
      · rintro ⟨nu', hnu', rfl⟩
        obtain ⟨δ, hlo, hhi, he⟩ := (fiber_iff h nu nu').1 hnu'
        exact ⟨δ, by simp [hlo, hhi], he.symm⟩
      · rintro ⟨δ, hδ, rfl⟩
        obtain ⟨nu', hnu'⟩ := ZMod.ringHom_surjective (PadicInt.toZModPow a)
          (PadicInt.toZModPow a nu + (δ : ZMod (2 ^ a)))
        refine ⟨nu', ?_, hnu'⟩
        simp only [Finset.coe_Icc, Set.mem_Icc] at hδ
        exact (fiber_iff h nu nu').2 ⟨δ, hδ.1, hδ.2, hnu'⟩
    rw [himg, Set.InjOn.ncard_image, Set.ncard_coe_finset]
    · have := liftIndex_lt_liftCount h nu
      rw [Int.card_Icc]
      omega
    · intro δ hδ δ' hδ' hee
      simp only [Finset.coe_Icc, Set.mem_Icc] at hδ hδ'
      have h1 : ((δ - δ' : ℤ) : ZMod (2 ^ a)) = 0 := by
        push_cast
        exact sub_eq_zero.2 (add_left_cancel hee)
      rw [ZMod.intCast_zmod_eq_zero_iff_dvd] at h1
      have h2 := liftCount_le_two_pow h nu
      have h3 := liftIndex_lt_liftCount h nu
      have h4 : (((2 ^ a : ℕ) : ℤ)) ≥ liftCount a k nu := by exact_mod_cast h2
      have : |δ - δ'| < ((2 ^ a : ℕ) : ℤ) := by
        rw [abs_lt]; constructor <;> omega
      have := Int.eq_zero_of_abs_lt_dvd h1 this
      omega

lemma ladder_mono {A K : ℕ → ℕ} {J : ℕ} (h : LadderAdmissible A K J) {i j : ℕ}
    (hij : i ≤ j) (hj : j ≤ J) : A i ≤ A j := by
  induction j, hij using Nat.le_induction with
  | base => exact le_rfl
  | succ j hij ih => exact (ih (by omega)).trans (h.2 j (by omega)).le

lemma int_dvd_of_dvd (a : ℕ) {m m' : ℤ} (h : (2 : ℤ_[2]) ^ a ∣ (m : ℤ_[2]) - m') :
    (2 : ℤ) ^ a ∣ m - m' := by
  rw [two_pow_dvd_iff, map_sub, map_intCast, map_intCast, sub_eq_zero] at h
  have h1 : ((m - m' : ℤ) : ZMod (2 ^ a)) = 0 := by
    push_cast
    exact sub_eq_zero.2 h
  rw [ZMod.intCast_zmod_eq_zero_iff_dvd] at h1
  exact_mod_cast h1

lemma step_eq {A K : ℕ → ℕ} {nu nu' : ℤ_[2]} {j : ℕ} {m m' : ℤ}
    (hA : A j ≤ A (j + 1)) (hj : AdmissibleRung (A j) (K j))
    (hj' : AdmissibleRung (A (j + 1)) (K (j + 1)))
    (hlc : (liftCount (A j) (K j) nu : ℤ) + liftCount (A (j + 1)) (K (j + 1)) nu - 2
      < 2 ^ A j)
    (hb : -(liftIndex (A j) (K j) nu : ℤ) ≤ m ∧
      m ≤ (liftCount (A j) (K j) nu : ℤ) - 1 - liftIndex (A j) (K j) nu)
    (hb' : -(liftIndex (A (j + 1)) (K (j + 1)) nu : ℤ) ≤ m' ∧
      m' ≤ (liftCount (A (j + 1)) (K (j + 1)) nu : ℤ) - 1
        - liftIndex (A (j + 1)) (K (j + 1)) nu)
    (hd : (2 : ℤ_[2]) ^ A j ∣ nu' - (nu + m))
    (hd' : (2 : ℤ_[2]) ^ A (j + 1) ∣ nu' - (nu + m')) : m' = m := by
  have hd'' : (2 : ℤ_[2]) ^ A j ∣ nu' - (nu + m') := (pow_dvd_pow 2 hA).trans hd'
  have h1 : (2 : ℤ_[2]) ^ A j ∣ (m' : ℤ_[2]) - m := by
    have := dvd_sub hd hd''
    rwa [show (nu' - (nu + m)) - (nu' - (nu + m')) = (m' : ℤ_[2]) - m by ring] at this
  have h2 := int_dvd_of_dvd _ h1
  have i1 := liftIndex_lt_liftCount hj nu
  have i2 := liftIndex_lt_liftCount hj' nu
  have h3 : |m' - m| < 2 ^ A j := by
    rw [abs_lt]
    constructor <;> omega
  have := Int.eq_zero_of_abs_lt_dvd h2 h3
  omega

lemma eq_zero_of_forall_pow_dvd {x : ℤ_[2]} (h : ∀ n : ℕ, (2 : ℤ_[2]) ^ n ∣ x) :
    x = 0 := by
  by_contra hx
  have := (PadicInt.mem_span_pow_iff_le_valuation x hx (x.valuation + 1)).1
    (by rw [Ideal.mem_span_singleton]; simpa using h _)
  omega

theorem ladderRigidity : LadderRigidity := by
  intro A K J hadm nu hlc
  have hadj : ∀ j ≤ J, AdmissibleRung (A j) (K j) := hadm.1
  have hi : ∀ j ≤ J, (liftIndex (A j) (K j) nu : ℤ) < liftCount (A j) (K j) nu :=
    fun j hj => by exact_mod_cast liftIndex_lt_liftCount (hadj j hj) nu
  refine ⟨fun nu' => ⟨fun hr => ?_, ?_⟩, ?_, ?_, ?_, ?_⟩
  · have hex : ∀ j ≤ J, ∃ m : ℤ, (-(liftIndex (A j) (K j) nu : ℤ) ≤ m ∧
        m ≤ (liftCount (A j) (K j) nu : ℤ) - 1 - liftIndex (A j) (K j) nu) ∧
        (2 : ℤ_[2]) ^ A j ∣ nu' - (nu + m) := by
      intro j hj
      obtain ⟨δ, h1, h2, h3⟩ := (fiber_dvd_iff (hadj j hj) nu nu').1 (hr j hj)
      exact ⟨δ, ⟨h1, h2⟩, h3⟩
    choose! m hm using hex
    have hchain : ∀ j ≤ J, m j = m 0 := by
      intro j
      induction j with
      | zero => intro _; rfl
      | succ j ih =>
        intro hj
        rw [← ih (by omega)]
        exact step_eq (ladder_mono hadm (Nat.le_succ j) hj) (hadj j (by omega))
          (hadj (j + 1) hj) (hlc j (by omega)) (hm j (by omega)).1 (hm (j + 1) hj).1
          (hm j (by omega)).2 (hm (j + 1) hj).2
    refine ⟨m J, ?_, ?_, (hm J le_rfl).2⟩
    · obtain ⟨j0, hj0, hj0e⟩ := Finset.exists_mem_eq_inf' (Finset.nonempty_range_add_one (n := J))
        (fun j => (liftIndex (A j) (K j) nu : ℤ))
      have hj0' : j0 ≤ J := Nat.lt_succ_iff.1 (Finset.mem_range.1 hj0)
      unfold runLower
      rw [hj0e]
      have := (hm j0 hj0').1.1
      have := hchain j0 hj0'
      have := hchain J le_rfl
      omega
    · unfold runUpper
      refine Finset.le_inf' _ _ fun j hj => ?_
      have hj' : j ≤ J := Nat.lt_succ_iff.1 (Finset.mem_range.1 hj)
      have := (hm j hj').1.2
      have := hchain j hj'
      have := hchain J le_rfl
      omega
  · rintro ⟨Δ, hlo, hhi, hd⟩ j hj
    refine (fiber_dvd_iff (hadj j hj) nu nu').2 ⟨Δ, ?_, ?_, ?_⟩
    · have := Finset.inf'_le (fun j => (liftIndex (A j) (K j) nu : ℤ)) (Finset.mem_range.2 (by omega : j < J + 1))
      unfold runLower at hlo
      omega
    · have := Finset.inf'_le (fun j => (liftCount (A j) (K j) nu : ℤ) - 1 - liftIndex (A j) (K j) nu)
        (Finset.mem_range.2 (by omega : j < J + 1))
      unfold runUpper at hhi
      omega
    · exact (pow_dvd_pow 2 (ladder_mono hadm hj le_rfl)).trans hd
  · unfold runLower
    rw [neg_nonpos]
    exact Finset.le_inf' _ _ fun j _ => by positivity
  · unfold runUpper
    refine Finset.le_inf' _ _ fun j hj => ?_
    have := hi j (Nat.lt_succ_iff.1 (Finset.mem_range.1 hj))
    omega
  · unfold runUpper runLower runLiftCount
    refine Finset.le_inf' _ _ fun j hj => ?_
    have h1 := Finset.inf'_le (fun j => (liftIndex (A j) (K j) nu : ℤ)) hj
    have h2 := Finset.inf'_le
      (fun j => (liftCount (A j) (K j) nu : ℤ) - 1 - liftIndex (A j) (K j) nu) hj
    omega
  · unfold runLiftCount runCeil
    refine Finset.le_inf' _ _ fun j hj => ?_
    exact (Finset.inf'_le _ hj).trans
      (liftCount_le_ceil (hadj j (Nat.lt_succ_iff.1 (Finset.mem_range.1 hj))) nu)

theorem ladderRigidityLimit : LadderRigidityLimit := by
  intro A K hadm nu hlc
  have hadj : ∀ j, AdmissibleRung (A j) (K j) := fun j => (hadm j).1 j le_rfl
  have hstep : ∀ j, A j < A (j + 1) := fun j => (hadm (j + 1)).2 j (Nat.lt_succ_self j)
  have hsm : StrictMono A := strictMono_nat_of_lt_succ hstep
  have hi : ∀ j, (liftIndex (A j) (K j) nu : ℤ) < liftCount (A j) (K j) nu :=
    fun j => by exact_mod_cast liftIndex_lt_liftCount (hadj j) nu
  have bdd1 : BddBelow (Set.range fun j => (liftIndex (A j) (K j) nu : ℤ)) :=
    ⟨0, by rintro _ ⟨j, rfl⟩; positivity⟩
  have bdd2 : BddBelow (Set.range fun j =>
      (liftCount (A j) (K j) nu : ℤ) - 1 - liftIndex (A j) (K j) nu) :=
    ⟨0, by rintro _ ⟨j, rfl⟩; have := hi j; simp only; omega⟩
  have bdd3 : BddBelow (Set.range fun j => (liftCount (A j) (K j) nu : ℤ)) :=
    ⟨0, by rintro _ ⟨j, rfl⟩; positivity⟩
  refine ⟨fun nu' => ⟨fun hr => ?_, ?_⟩, ?_, ?_, ?_, ?_⟩
  · have hex : ∀ j, ∃ m : ℤ, (-(liftIndex (A j) (K j) nu : ℤ) ≤ m ∧
        m ≤ (liftCount (A j) (K j) nu : ℤ) - 1 - liftIndex (A j) (K j) nu) ∧
        (2 : ℤ_[2]) ^ A j ∣ nu' - (nu + m) := by
      intro j
      obtain ⟨δ, h1, h2, h3⟩ := (fiber_dvd_iff (hadj j) nu nu').1 (hr j)
      exact ⟨δ, ⟨h1, h2⟩, h3⟩
    choose m hm using hex
    have hchain : ∀ j, m j = m 0 := by
      intro j
      induction j with
      | zero => rfl
      | succ j ih =>
        rw [← ih]
        exact step_eq (hstep j).le (hadj j) (hadj (j + 1)) (hlc (j + 1) j (Nat.lt_succ_self j)) (hm j).1 (hm (j + 1)).1
          (hm j).2 (hm (j + 1)).2
    refine ⟨m 0, ?_, ?_, ?_⟩
    · unfold limitLower
      have : -(m 0) ≤ ⨅ j, (liftIndex (A j) (K j) nu : ℤ) :=
        le_ciInf fun j => by have := (hm j).1.1; have := hchain j; omega
      omega
    · unfold limitUpper
      exact le_ciInf fun j => by have := (hm j).1.2; have := hchain j; omega
    · have := eq_zero_of_forall_pow_dvd (x := nu' - (nu + m 0)) fun n => by
        have h1 := (hm n).2
        rw [hchain n] at h1
        exact (pow_dvd_pow 2 (hsm.id_le n)).trans h1
      exact (sub_eq_zero.1 this).trans (by ring)
  · rintro ⟨Δ, hlo, hhi, rfl⟩ j
    refine (fiber_dvd_iff (hadj j) nu _).2 ⟨Δ, ?_, ?_, by simp⟩
    · have := ciInf_le bdd1 j
      unfold limitLower at hlo
      omega
    · have := ciInf_le bdd2 j
      unfold limitUpper at hhi
      omega
  · unfold limitLower
    rw [neg_nonpos]
    exact le_ciInf fun j => by positivity
  · unfold limitUpper
    exact le_ciInf fun j => by have := hi j; omega
  · unfold limitUpper limitLower limitLiftCount
    refine le_ciInf fun j => ?_
    have h1 := ciInf_le bdd1 j
    have h2 := ciInf_le bdd2 j
    omega
  · unfold limitLiftCount limitCeil
    exact le_ciInf fun j => (ciInf_le_of_le bdd3 j le_rfl).trans
      (liftCount_le_ceil (hadj j) nu)

theorem claim : statement :=
  ⟨singleRungFiber, ladderRigidity, ladderRigidityLimit⟩

end Collatz.L690
