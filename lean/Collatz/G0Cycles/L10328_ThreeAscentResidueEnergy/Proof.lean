/-
Collatz/G0Cycles/L10328_ThreeAscentResidueEnergy/Proof.lean -- proof of
claim L10328.

Wiki claim: wiki/theory/g0_cycles/L10328_three_ascent_residue_energy (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* The least residue `v_c` exists, is below `M_c`, and is the only
  admissible solution below `M_c` (`vRes_spec`, `vRes_lt`,
  `eq_vRes`); `P` and `C` are odd.
* The exact lift (2): `w_c` even keeps `v`, `w_c` odd adds `M_c`
  (`step_even`, `step_odd`); the contraction (3) is the natural-number
  inequality `(w+P)^3 v^10 < w^3 (v+M)^10`.
* The large-solution estimate (4): `16 C < P B`, then the exponent
  comparison after `a, b, c, e, f` are shifted to their minima.
* The equivalence with the tail valuation: `v_c = r`, `2^c w_c = W`
  up to `c = ell`, then `v_c ≥ B`; the reduction of a failure divides
  `r` by its 3-part and moves it into `a`.
-/
import Collatz.G0Cycles.L10328_ThreeAscentResidueEnergy.Statement

namespace Collatz.L10328

theorem srcM_eq (b e f c : ℕ) : srcM b e f c = 2 ^ (b + e + f + c) := by
  simp [srcM, srcB, pow_add]

theorem srcP_odd (a b : ℕ) : Odd (srcP a b) := by
  unfold srcP
  exact Odd.pow (by decide)

theorem srcC_odd (b e f : ℕ) (he : 2 ≤ e) : Odd (srcC b e f) := by
  obtain ⟨k, rfl⟩ : ∃ k, e = k + 2 := ⟨e - 2, by omega⟩
  unfold srcC
  have h1 : 2 ^ (k + 2 - 1) = 2 * 2 ^ k := by
    rw [show k + 2 - 1 = k + 1 from rfl, pow_succ]; ring
  have h2 : 0 < 2 ^ k := by positivity
  have h3 : Odd (2 ^ (k + 2 - 1) - 1) := by
    rw [h1, Nat.odd_iff]; omega
  refine Odd.add_even (Odd.mul (Odd.pow (by decide)) h3) ?_
  exact Even.mul_left (Nat.even_pow.2 ⟨even_two, by omega⟩) _

theorem srcC_pos (b e f : ℕ) (he : 2 ≤ e) : 0 < srcC b e f :=
  (srcC_odd b e f he).pos

theorem srcM_even (b e f c : ℕ) (hb : 1 ≤ b) : Even (srcM b e f c) := by
  rw [srcM_eq]
  exact Nat.even_pow.2 ⟨even_two, by omega⟩

theorem srcB_pos (b e f : ℕ) : 0 < srcB b e f := by
  unfold srcB; positivity

theorem srcM_pos (b e f c : ℕ) : 0 < srcM b e f c := by
  unfold srcM srcB; positivity

theorem coprime_P_M (a b e f c : ℕ) : Nat.Coprime (srcP a b) (srcM b e f c) := by
  rw [srcM_eq]; unfold srcP
  exact Nat.Coprime.pow _ _ (by norm_num)

theorem exists_mem (a b e f c : ℕ) (hb : 1 ≤ b) (he : 2 ≤ e) :
    ∃ x : ℕ, 0 < x ∧ srcM b e f c ∣ srcP a b * x + srcC b e f := by
  have hM2 : 2 ≤ srcM b e f c := by
    obtain ⟨k, hk⟩ := srcM_even b e f c hb
    have := srcM_pos b e f c
    omega
  obtain ⟨m, -, hm⟩ := Nat.exists_mul_mod_eq_one_of_coprime (coprime_P_M a b e f c) hM2
  obtain ⟨N, hN⟩ : ∃ N, srcM b e f c = N + 1 := ⟨srcM b e f c - 1, by omega⟩
  have hmpos : 0 < m := by
    rcases Nat.eq_zero_or_pos m with h | h
    · subst h; simp at hm
    · exact h
  have hC := srcC_pos b e f he
  have hdiv := Nat.div_add_mod (srcP a b * m) (srcM b e f c)
  rw [hm] at hdiv
  generalize srcP a b * m / srcM b e f c = k at hdiv
  refine ⟨m * N * srcC b e f, by
    have : 0 < N := by omega
    positivity, ?_⟩
  refine ⟨k * N * srcC b e f + srcC b e f, ?_⟩
  rw [hN] at hdiv ⊢
  calc srcP a b * (m * N * srcC b e f) + srcC b e f
      = (srcP a b * m) * N * srcC b e f + srcC b e f := by ring
    _ = ((N + 1) * k + 1) * N * srcC b e f + srcC b e f := by rw [← hdiv]
    _ = (N + 1) * (k * N * srcC b e f + srcC b e f) := by ring

theorem vRes_spec (a b e f c : ℕ) (hb : 1 ≤ b) (he : 2 ≤ e) :
    0 < vRes a b e f c ∧ srcM b e f c ∣ srcP a b * vRes a b e f c + srcC b e f :=
  Nat.sInf_mem (s := {x : ℕ | 0 < x ∧ srcM b e f c ∣ srcP a b * x + srcC b e f})
    (exists_mem a b e f c hb he)

theorem vRes_le (a b e f c x : ℕ) (hx : 0 < x)
    (hd : srcM b e f c ∣ srcP a b * x + srcC b e f) : vRes a b e f c ≤ x :=
  Nat.sInf_le (s := {x : ℕ | 0 < x ∧ srcM b e f c ∣ srcP a b * x + srcC b e f}) ⟨hx, hd⟩

theorem dvd_sub_of_dvd (a b e f c x y : ℕ)
    (hx : srcM b e f c ∣ srcP a b * x + srcC b e f)
    (hy : srcM b e f c ∣ srcP a b * y + srcC b e f) :
    (srcM b e f c : ℤ) ∣ (x : ℤ) - y := by
  have h1 : (srcM b e f c : ℤ) ∣ (srcP a b : ℤ) * ((x : ℤ) - y) := by
    have := dvd_sub (Int.natCast_dvd_natCast.2 hx) (Int.natCast_dvd_natCast.2 hy)
    push_cast at this
    convert this using 1; ring
  exact (Nat.isCoprime_iff_coprime.2 (coprime_P_M a b e f c)).symm.dvd_of_dvd_mul_left h1

theorem vRes_lt (a b e f c : ℕ) (hb : 1 ≤ b) (he : 2 ≤ e) :
    vRes a b e f c < srcM b e f c := by
  obtain ⟨hv0, hvd⟩ := vRes_spec a b e f c hb he
  by_contra hge
  rw [not_lt] at hge
  have hC := srcC_odd b e f he
  have hP : srcP a b * vRes a b e f c + srcC b e f
      = (srcP a b * (vRes a b e f c - srcM b e f c) + srcC b e f)
        + srcM b e f c * srcP a b := by
    obtain ⟨k, hk⟩ := Nat.exists_eq_add_of_le hge
    rw [hk, Nat.add_sub_cancel_left]; ring
  rcases Nat.eq_zero_or_pos (vRes a b e f c - srcM b e f c) with h0 | h0
  · have h1 : vRes a b e f c = srcM b e f c := by omega
    rw [h1] at hvd
    have h2 : srcM b e f c ∣ srcC b e f :=
      (Nat.dvd_add_right (Dvd.intro_left _ rfl)).1 hvd
    have h3 : 2 ∣ srcC b e f := (srcM_even b e f c hb).two_dvd.trans h2
    rw [← even_iff_two_dvd] at h3
    exact (Nat.not_even_iff_odd.2 hC) h3
  · have hd : srcM b e f c ∣ srcP a b * (vRes a b e f c - srcM b e f c) + srcC b e f := by
      rw [hP] at hvd
      exact (Nat.dvd_add_left (Dvd.intro _ rfl)).1 hvd
    have := vRes_le a b e f c _ h0 hd
    have := srcM_pos b e f c
    omega

theorem eq_vRes (a b e f c x : ℕ) (hb : 1 ≤ b) (he : 2 ≤ e) (hx : 0 < x)
    (hlt : x < srcM b e f c) (hd : srcM b e f c ∣ srcP a b * x + srcC b e f) :
    x = vRes a b e f c := by
  obtain ⟨hv0, hvd⟩ := vRes_spec a b e f c hb he
  have hv2 := vRes_lt a b e f c hb he
  have h := dvd_sub_of_dvd a b e f c x _ hd hvd
  have : (x : ℤ) - vRes a b e f c = 0 := by
    apply Int.eq_zero_of_abs_lt_dvd h
    rw [abs_lt]
    constructor <;> omega
  omega

theorem srcM_succ (b e f c : ℕ) : srcM b e f (c + 1) = srcM b e f c * 2 := by
  simp [srcM, pow_succ, mul_assoc]

theorem wQuot_spec (a b e f c : ℕ) (hb : 1 ≤ b) (he : 2 ≤ e) :
    srcP a b * vRes a b e f c + srcC b e f = srcM b e f c * wQuot a b e f c :=
  (Nat.mul_div_cancel' (vRes_spec a b e f c hb he).2).symm

theorem wQuot_pos (a b e f c : ℕ) (hb : 1 ≤ b) (he : 2 ≤ e) : 0 < wQuot a b e f c := by
  have h := wQuot_spec a b e f c hb he
  have hC := srcC_pos b e f he
  rcases Nat.eq_zero_or_pos (wQuot a b e f c) with h0 | h0
  · rw [h0] at h; omega
  · exact h0

theorem step_even (a b e f c : ℕ) (hb : 1 ≤ b) (he : 2 ≤ e)
    (h : 2 ∣ wQuot a b e f c) :
    vRes a b e f (c + 1) = vRes a b e f c ∧
      wQuot a b e f (c + 1) = wQuot a b e f c / 2 := by
  obtain ⟨u, hu⟩ := h
  have hspec := wQuot_spec a b e f c hb he
  have hlt := vRes_lt a b e f c hb he
  have key : vRes a b e f c = vRes a b e f (c + 1) := by
    refine eq_vRes a b e f (c + 1) _ hb he (vRes_spec a b e f c hb he).1 ?_ ?_
    · rw [srcM_succ]; omega
    · exact ⟨u, by rw [hspec, hu, srcM_succ]; ring⟩
  refine ⟨key.symm, ?_⟩
  unfold wQuot
  rw [← key, hspec, srcM_succ, Nat.mul_div_mul_left _ _ (srcM_pos b e f c)]
  rw [Nat.mul_div_cancel_left _ (srcM_pos b e f c)]

theorem step_odd (a b e f c : ℕ) (hb : 1 ≤ b) (he : 2 ≤ e)
    (h : ¬ 2 ∣ wQuot a b e f c) :
    vRes a b e f (c + 1) = vRes a b e f c + srcM b e f c ∧
      2 * wQuot a b e f (c + 1) = wQuot a b e f c + srcP a b := by
  have hspec := wQuot_spec a b e f c hb he
  have hlt := vRes_lt a b e f c hb he
  have hPo := srcP_odd a b
  have hwo : Odd (wQuot a b e f c) := Nat.odd_iff.2 (by omega)
  obtain ⟨u, hu⟩ : Even (wQuot a b e f c + srcP a b) := hwo.add_odd hPo
  have hx : srcP a b * (vRes a b e f c + srcM b e f c) + srcC b e f
      = srcM b e f c * (wQuot a b e f c + srcP a b) := by
    rw [mul_add, add_right_comm, hspec]; ring
  have key : vRes a b e f c + srcM b e f c = vRes a b e f (c + 1) := by
    refine eq_vRes a b e f (c + 1) _ hb he (by omega) ?_ ?_
    · rw [srcM_succ]; omega
    · exact ⟨u, by rw [hx, srcM_succ, hu]; ring⟩
  refine ⟨key.symm, ?_⟩
  have h2 := wQuot_spec a b e f (c + 1) hb he
  rw [← key, hx, srcM_succ] at h2
  have := Nat.eq_of_mul_eq_mul_left (srcM_pos b e f c) (show srcM b e f c * (wQuot a b e f c + srcP a b) = srcM b e f c * (2 * wQuot a b e f (c + 1)) by rw [h2]; ring)
  exact this.symm

theorem vRes_mono (a b e f c : ℕ) (hb : 1 ≤ b) (he : 2 ≤ e) :
    vRes a b e f c ≤ vRes a b e f (c + 1) := by
  by_cases h : 2 ∣ wQuot a b e f c
  · rw [(step_even a b e f c hb he h).1]
  · rw [(step_odd a b e f c hb he h).1]; omega

theorem energyJ_eq (a b c v w : ℕ) :
    energyJ a b c v w
      = ((3 / 2 : ℚ) ^ ((b : ℤ) + c - 2 * a)) ^ 5 * (w : ℚ) ^ 3 / (v : ℚ) ^ 10 := by
  unfold energyJ ratioR
  rw [div_pow, ← pow_mul]
  ring

theorem zpow_succ_exp (a b c : ℕ) :
    (3 / 2 : ℚ) ^ ((b : ℤ) + ((c + 1 : ℕ) : ℤ) - 2 * a)
      = 3 / 2 * (3 / 2 : ℚ) ^ ((b : ℤ) + c - 2 * a) := by
  rw [show (b : ℤ) + ((c + 1 : ℕ) : ℤ) - 2 * a = ((b : ℤ) + c - 2 * a) + 1 by push_cast; ring,
    zpow_add_one₀ (by norm_num)]
  ring

theorem contraction_nat (v w M P : ℕ) (hv : 0 < v) (h : v * P < w * M) :
    (w + P) ^ 3 * v ^ 10 < w ^ 3 * (v + M) ^ 10 := by
  have h1 : v * (w + P) < w * (v + M) := by nlinarith
  have h2 : (v * (w + P)) ^ 3 < (w * (v + M)) ^ 3 :=
    Nat.pow_lt_pow_left h1 (by norm_num)
  have h3 : v ^ 7 ≤ (v + M) ^ 7 := Nat.pow_le_pow_left (Nat.le_add_right _ _) 7
  calc (w + P) ^ 3 * v ^ 10 = v ^ 7 * (v * (w + P)) ^ 3 := by ring
    _ < (v + M) ^ 7 * (w * (v + M)) ^ 3 :=
        mul_lt_mul' h3 h2 (Nat.zero_le _) (by positivity)
    _ = w ^ 3 * (v + M) ^ 10 := by ring

theorem part_one (a b e f c : ℕ) (hb : 1 ≤ b) (he : 2 ≤ e) :
    energyJ a b (c + 1) (vRes a b e f (c + 1)) (wQuot a b e f (c + 1)) ≤
        243 * energyJ a b c (vRes a b e f c) (wQuot a b e f c) / 256 ∧
      (vRes a b e f (c + 1) ≠ vRes a b e f c →
        energyJ a b (c + 1) (vRes a b e f (c + 1)) (wQuot a b e f (c + 1)) <
          243 * energyJ a b c (vRes a b e f c) (wQuot a b e f c) / 256) := by
  have hv := (vRes_spec a b e f c hb he).1
  have hw := wQuot_pos a b e f c hb he
  have hC := srcC_pos b e f he
  have hspec := wQuot_spec a b e f c hb he
  rw [energyJ_eq, energyJ_eq, zpow_succ_exp]
  have hvq : (0 : ℚ) < vRes a b e f c := by exact_mod_cast hv
  have ht : (0 : ℚ) < ((3 / 2 : ℚ) ^ ((b : ℤ) + c - 2 * a)) ^ 5 := by positivity
  generalize ((3 / 2 : ℚ) ^ ((b : ℤ) + c - 2 * a)) = t at ht ⊢
  by_cases h : 2 ∣ wQuot a b e f c
  · obtain ⟨hv', hw'⟩ := step_even a b e f c hb he h
    obtain ⟨u, hu⟩ := h
    have hw'' : wQuot a b e f (c + 1) = u := by rw [hw', hu]; omega
    have heq : (3 / 2 * t) ^ 5 * (wQuot a b e f (c + 1) : ℚ) ^ 3
          / (vRes a b e f (c + 1) : ℚ) ^ 10
        = 243 * (t ^ 5 * (wQuot a b e f c : ℚ) ^ 3 / (vRes a b e f c : ℚ) ^ 10) / 256 := by
      rw [hv', hw'', hu]; push_cast; field_simp; ring
    exact ⟨heq.le, fun hne => absurd hv' hne⟩
  · obtain ⟨hv', hw'⟩ := step_odd a b e f c hb he h
    have hlt : vRes a b e f c * srcP a b < wQuot a b e f c * srcM b e f c := by
      nlinarith
    have key := contraction_nat _ _ _ _ hv hlt
    have hq : (2 : ℚ) * (wQuot a b e f (c + 1) : ℚ)
        = (wQuot a b e f c : ℚ) + (srcP a b : ℚ) := by exact_mod_cast hw'
    have key' : ((wQuot a b e f c : ℚ) + srcP a b) ^ 3 * (vRes a b e f c : ℚ) ^ 10
        < (wQuot a b e f c : ℚ) ^ 3 * ((vRes a b e f c : ℚ) + srcM b e f c) ^ 10 := by
      exact_mod_cast key
    rw [← hq] at key'
    have hv'q : (vRes a b e f (c + 1) : ℚ) = (vRes a b e f c : ℚ) + srcM b e f c := by
      exact_mod_cast hv'
    have hlt2 : (3 / 2 * t) ^ 5 * (wQuot a b e f (c + 1) : ℚ) ^ 3
          / (vRes a b e f (c + 1) : ℚ) ^ 10
        < 243 * (t ^ 5 * (wQuot a b e f c : ℚ) ^ 3 / (vRes a b e f c : ℚ) ^ 10) / 256 := by
      rw [hv'q]
      have hp : (0 : ℚ) < ((vRes a b e f c : ℚ) + srcM b e f c) ^ 10 := by
        have := srcM_pos b e f c
        positivity
      rw [div_lt_iff₀ hp]
      have e1 : 243 * (t ^ 5 * (wQuot a b e f c : ℚ) ^ 3 / (vRes a b e f c : ℚ) ^ 10) / 256
          * ((vRes a b e f c : ℚ) + srcM b e f c) ^ 10
          = t ^ 5 * (243 / 256) * ((wQuot a b e f c : ℚ) ^ 3
              * ((vRes a b e f c : ℚ) + srcM b e f c) ^ 10 / (vRes a b e f c : ℚ) ^ 10) := by
        field_simp
      rw [e1]
      have e2 : (3 / 2 * t) ^ 5 * (wQuot a b e f (c + 1) : ℚ) ^ 3
          = t ^ 5 * (243 / 256) * (2 * (wQuot a b e f (c + 1) : ℚ)) ^ 3 := by ring
      rw [e2]
      have e3 : (2 * (wQuot a b e f (c + 1) : ℚ)) ^ 3
          < (wQuot a b e f c : ℚ) ^ 3
            * ((vRes a b e f c : ℚ) + srcM b e f c) ^ 10 / (vRes a b e f c : ℚ) ^ 10 := by
        rw [lt_div_iff₀ (by positivity)]; exact key'
      have : 0 < t ^ 5 * (243 / 256 : ℚ) := by positivity
      exact mul_lt_mul_of_pos_left e3 this
    exact ⟨hlt2.le, fun _ => hlt2⟩

theorem expo_left_eq (p q a' b' c' : ℕ) :
    p ^ 3 * (q ^ (b' + 1 + (c' + 1)) * p ^ (2 * (a' + 1))) ^ 5 * (q ^ (a' + 1 + (b' + 1) + 2)) ^ 3 * p ^ 28
      = (p ^ 41 * q ^ 22) * ((p ^ 10 * q ^ 3) ^ a' * ((q ^ 8) ^ b' * (q ^ 5) ^ c')) := by
  ring

theorem expo_right_eq (p q a' b' c' e' f' : ℕ) :
    (p ^ (b' + 1 + (c' + 1)) * q ^ (2 * (a' + 1))) ^ 5 *
          (p ^ (b' + 1 + (e' + 2) + (f' + 2)) * p ^ (c' + 1)) ^ 3 *
          (p ^ (b' + 1 + (e' + 2) + (f' + 2))) ^ 7
      = (p ^ 63 * q ^ 10) * ((q ^ 10) ^ a' * ((p ^ 15) ^ b' * (p ^ 8) ^ c')) * (p ^ 10) ^ e' * (p ^ 10) ^ f' := by
  ring

theorem expo_le (a' b' c' e' f' : ℕ) :
    2 ^ 3 * (3 ^ (b' + 1 + (c' + 1)) * 2 ^ (2 * (a' + 1))) ^ 5 * (3 ^ (a' + 1 + (b' + 1) + 2)) ^ 3 * 2 ^ 28
      ≤ (2 ^ (b' + 1 + (c' + 1)) * 3 ^ (2 * (a' + 1))) ^ 5 *
          (2 ^ (b' + 1 + (e' + 2) + (f' + 2)) * 2 ^ (c' + 1)) ^ 3 *
          (2 ^ (b' + 1 + (e' + 2) + (f' + 2))) ^ 7 := by
  rw [expo_left_eq 2 3, expo_right_eq 2 3]
  have h1 : (2 ^ 10 * 3 ^ 3) ^ a' ≤ (3 ^ 10) ^ a' := Nat.pow_le_pow_left (by norm_num) _
  have h2 : (3 ^ 8) ^ b' ≤ (2 ^ 15) ^ b' := Nat.pow_le_pow_left (by norm_num) _
  have h3 : (3 ^ 5) ^ c' ≤ (2 ^ 8) ^ c' := Nat.pow_le_pow_left (by norm_num) _
  have h4 : 1 ≤ (2 ^ 10) ^ e' := Nat.one_le_pow _ _ (by norm_num)
  have h5 : 1 ≤ (2 ^ 10) ^ f' := Nat.one_le_pow _ _ (by norm_num)
  calc (2 ^ 41 * 3 ^ 22) * ((2 ^ 10 * 3 ^ 3) ^ a' * ((3 ^ 8) ^ b' * (3 ^ 5) ^ c'))
      ≤ (2 ^ 63 * 3 ^ 10) * ((3 ^ 10) ^ a' * ((2 ^ 15) ^ b' * (2 ^ 8) ^ c')) * 1 * 1 := by
        rw [mul_one, mul_one]
        exact Nat.mul_le_mul (by norm_num) (Nat.mul_le_mul h1 (Nat.mul_le_mul h2 h3))
    _ ≤ _ := Nat.mul_le_mul (Nat.mul_le_mul le_rfl h4) h5

theorem bound16 (a b e f : ℕ) (ha : 1 ≤ a) (hb : 1 ≤ b) (he : 2 ≤ e) (hf : 2 ≤ f) :
    16 * srcC b e f < srcP a b * srcB b e f := by
  have hC : srcC b e f ≤ 3 ^ (b + 1) * 2 ^ (e - 1) + 2 ^ (f - 1) * 2 ^ (b + e) :=
    Nat.add_le_add (Nat.mul_le_mul_left _ (Nat.sub_le _ _))
      (Nat.mul_le_mul_right _ (Nat.sub_le _ _))
  obtain ⟨a', rfl⟩ : ∃ a', a = a' + 1 := ⟨a - 1, by omega⟩
  obtain ⟨b', rfl⟩ : ∃ b', b = b' + 1 := ⟨b - 1, by omega⟩
  obtain ⟨e', rfl⟩ : ∃ e', e = e' + 2 := ⟨e - 2, by omega⟩
  obtain ⟨f', rfl⟩ : ∃ f', f = f' + 2 := ⟨f - 2, by omega⟩
  have hX : 144 * (3 ^ (b' + 1 + 1) * 2 ^ (e' + 2 - 1))
      ≤ srcP (a' + 1) (b' + 1) * srcB (b' + 1) (e' + 2) (f' + 2) := by
    have hK : 144 ≤ 3 ^ (a' + 2) * 2 ^ (b' + f' + 4) :=
      calc 144 ≤ 3 ^ 2 * 2 ^ 4 := by norm_num
        _ ≤ _ := Nat.mul_le_mul (Nat.pow_le_pow_right (by norm_num) (by omega))
          (Nat.pow_le_pow_right (by norm_num) (by omega))
    calc 144 * (3 ^ (b' + 1 + 1) * 2 ^ (e' + 2 - 1))
        ≤ (3 ^ (a' + 2) * 2 ^ (b' + f' + 4)) * (3 ^ (b' + 1 + 1) * 2 ^ (e' + 2 - 1)) :=
          Nat.mul_le_mul_right _ hK
      _ = _ := by
        unfold srcP srcB
        rw [show e' + 2 - 1 = e' + 1 from rfl]
        ring
  have hY : 162 * (2 ^ (f' + 2 - 1) * 2 ^ (b' + 1 + (e' + 2)))
      ≤ srcP (a' + 1) (b' + 1) * srcB (b' + 1) (e' + 2) (f' + 2) := by
    have hK : 162 ≤ 3 ^ (a' + b' + 4) * 2 ^ 1 :=
      calc 162 ≤ 3 ^ 4 * 2 ^ 1 := by norm_num
        _ ≤ _ := Nat.mul_le_mul (Nat.pow_le_pow_right (by norm_num) (by omega)) le_rfl
    calc 162 * (2 ^ (f' + 2 - 1) * 2 ^ (b' + 1 + (e' + 2)))
        ≤ (3 ^ (a' + b' + 4) * 2 ^ 1) * (2 ^ (f' + 2 - 1) * 2 ^ (b' + 1 + (e' + 2))) :=
          Nat.mul_le_mul_right _ hK
      _ = _ := by
        unfold srcP srcB
        rw [show f' + 2 - 1 = f' + 1 from rfl]
        ring
  have hpos : 0 < srcP (a' + 1) (b' + 1) * srcB (b' + 1) (e' + 2) (f' + 2) := by
    unfold srcP srcB; positivity
  omega

theorem t_eq (a b c : ℕ) :
    (3 / 2 : ℚ) ^ ((b : ℤ) + c - 2 * a)
      = (3 ^ (b + c) * 2 ^ (2 * a)) / (2 ^ (b + c) * 3 ^ (2 * a)) := by
  rw [show (b : ℤ) + c - 2 * a = ((b + c : ℕ) : ℤ) - ((2 * a : ℕ) : ℤ) by push_cast; ring,
    zpow_sub₀ (by norm_num), zpow_natCast, zpow_natCast, div_pow, div_pow]
  field_simp

theorem energy_lt_one_nat (a b e f c v w : ℕ) (ha : 1 ≤ a) (hb : 1 ≤ b) (he : 2 ≤ e)
    (hf : 2 ≤ f) (hc : 1 ≤ c) (hB : srcB b e f ≤ 16 * v)
    (hsol : srcP a b * v + srcC b e f = srcM b e f c * w) :
    (3 ^ (b + c) * 2 ^ (2 * a)) ^ 5 * w ^ 3 < (2 ^ (b + c) * 3 ^ (2 * a)) ^ 5 * v ^ 10 := by
  have h16 := bound16 a b e f ha hb he hf
  have hCv : srcC b e f < srcP a b * v := by
    have : srcP a b * srcB b e f ≤ srcP a b * (16 * v) := Nat.mul_le_mul_left _ hB
    have : srcP a b * (16 * v) = 16 * (srcP a b * v) := by ring
    omega
  have hA : (srcM b e f c * w) ^ 3 < (2 * (srcP a b * v)) ^ 3 :=
    Nat.pow_lt_pow_left (by omega) (by norm_num)
  have hBv : srcB b e f ^ 7 ≤ 2 ^ 28 * v ^ 7 := by
    calc srcB b e f ^ 7 ≤ (16 * v) ^ 7 := Nat.pow_le_pow_left hB 7
      _ = 2 ^ 28 * v ^ 7 := by ring
  have hH : 2 ^ 3 * (3 ^ (b + c) * 2 ^ (2 * a)) ^ 5 * (srcP a b) ^ 3 * 2 ^ 28
      ≤ (2 ^ (b + c) * 3 ^ (2 * a)) ^ 5 * (srcM b e f c) ^ 3 * (srcB b e f) ^ 7 := by
    obtain ⟨a', rfl⟩ : ∃ a', a = a' + 1 := ⟨a - 1, by omega⟩
    obtain ⟨b', rfl⟩ : ∃ b', b = b' + 1 := ⟨b - 1, by omega⟩
    obtain ⟨c', rfl⟩ : ∃ c', c = c' + 1 := ⟨c - 1, by omega⟩
    obtain ⟨e', rfl⟩ : ∃ e', e = e' + 2 := ⟨e - 2, by omega⟩
    obtain ⟨f', rfl⟩ : ∃ f', f = f' + 2 := ⟨f - 2, by omega⟩
    unfold srcP srcM srcB
    exact expo_le a' b' c' e' f'
  have h1 : 2 ^ 3 * (3 ^ (b + c) * 2 ^ (2 * a)) ^ 5 * (srcP a b) ^ 3
      ≤ (2 ^ (b + c) * 3 ^ (2 * a)) ^ 5 * (srcM b e f c) ^ 3 * v ^ 7 := by
    apply Nat.le_of_mul_le_mul_right _ (show 0 < 2 ^ 28 by norm_num)
    calc 2 ^ 3 * (3 ^ (b + c) * 2 ^ (2 * a)) ^ 5 * (srcP a b) ^ 3 * 2 ^ 28
        ≤ (2 ^ (b + c) * 3 ^ (2 * a)) ^ 5 * (srcM b e f c) ^ 3 * (srcB b e f) ^ 7 := hH
      _ ≤ (2 ^ (b + c) * 3 ^ (2 * a)) ^ 5 * (srcM b e f c) ^ 3 * (2 ^ 28 * v ^ 7) :=
          Nat.mul_le_mul_left _ hBv
      _ = _ := by ring
  have hM3 : 0 < (srcM b e f c) ^ 3 := by have := srcM_pos b e f c; positivity
  have hN1 : 0 < (3 ^ (b + c) * 2 ^ (2 * a)) ^ 5 := by positivity
  apply Nat.lt_of_mul_lt_mul_right (a := (srcM b e f c) ^ 3)
  calc (3 ^ (b + c) * 2 ^ (2 * a)) ^ 5 * w ^ 3 * (srcM b e f c) ^ 3
      = (3 ^ (b + c) * 2 ^ (2 * a)) ^ 5 * (srcM b e f c * w) ^ 3 := by ring
    _ < (3 ^ (b + c) * 2 ^ (2 * a)) ^ 5 * (2 * (srcP a b * v)) ^ 3 :=
        Nat.mul_lt_mul_of_pos_left hA hN1
    _ = (2 ^ 3 * (3 ^ (b + c) * 2 ^ (2 * a)) ^ 5 * (srcP a b) ^ 3) * v ^ 3 := by ring
    _ ≤ ((2 ^ (b + c) * 3 ^ (2 * a)) ^ 5 * (srcM b e f c) ^ 3 * v ^ 7) * v ^ 3 :=
        Nat.mul_le_mul_right _ h1
    _ = (2 ^ (b + c) * 3 ^ (2 * a)) ^ 5 * v ^ 10 * (srcM b e f c) ^ 3 := by ring

theorem part_two (a b e f c v w : ℕ) (ha : 1 ≤ a) (hb : 1 ≤ b) (he : 2 ≤ e)
    (hf : 2 ≤ f) (hc : 1 ≤ c) (hv : 0 < v) (hw : 0 < w) (hB : srcB b e f ≤ 16 * v)
    (hsol : srcP a b * v + srcC b e f = srcM b e f c * w) :
    energyJ a b c v w < 1 ∧ ratioR a b c v < 1 := by
  have hnat := energy_lt_one_nat a b e f c v w ha hb he hf hc hB hsol
  have hq : ((3 : ℚ) ^ (b + c) * 2 ^ (2 * a)) ^ 5 * (w : ℚ) ^ 3
      < ((2 : ℚ) ^ (b + c) * 3 ^ (2 * a)) ^ 5 * (v : ℚ) ^ 10 := by
    exact_mod_cast hnat
  have hvq : (0 : ℚ) < v := by exact_mod_cast hv
  have hJ : energyJ a b c v w < 1 := by
    rw [energyJ_eq, t_eq, div_pow, div_mul_eq_mul_div, div_div,
      div_lt_one (by positivity)]
    exact hq
  refine ⟨hJ, ?_⟩
  by_contra hR
  rw [not_lt] at hR
  have h1 : (1 : ℚ) ≤ ratioR a b c v ^ 5 := one_le_pow₀ hR
  have h2 : ratioR a b c v ^ 5 ≤ energyJ a b c v w := by
    unfold energyJ
    have hw1 : (1 : ℚ) ≤ (w : ℚ) ^ 3 := one_le_pow₀ (by exact_mod_cast hw)
    exact le_mul_of_one_le_right (by positivity) hw1
  linarith

theorem stage (a b e f : ℕ) (hb : 1 ≤ b) (he : 2 ≤ e) :
    ∀ c : ℕ, c ≤ padicValNat 2 (wQuot a b e f 0) →
      vRes a b e f c = vRes a b e f 0 ∧ wQuot a b e f 0 = 2 ^ c * wQuot a b e f c := by
  intro c
  induction c with
  | zero => intro _; simp
  | succ c ih =>
    intro hc
    obtain ⟨ihv, ihw⟩ := ih (by omega)
    have hW0 : wQuot a b e f 0 ≠ 0 := (wQuot_pos a b e f 0 hb he).ne'
    have hdvd : 2 ^ (c + 1) ∣ wQuot a b e f 0 :=
      (pow_dvd_pow 2 hc).trans pow_padicValNat_dvd
    have h2 : 2 ∣ wQuot a b e f c := by
      rw [ihw, pow_succ] at hdvd
      exact Nat.dvd_of_mul_dvd_mul_left (by positivity) hdvd
    obtain ⟨hv', hw'⟩ := step_even a b e f c hb he h2
    refine ⟨hv'.trans ihv, ?_⟩
    rw [hw', ihw, pow_succ]
    obtain ⟨u, hu⟩ := h2
    rw [hu, show 2 * u / 2 = u by omega]
    ring

theorem odd_at_ell (a b e f : ℕ) (hb : 1 ≤ b) (he : 2 ≤ e) :
    ¬ 2 ∣ wQuot a b e f (padicValNat 2 (wQuot a b e f 0)) := by
  intro h2
  have hW0 : wQuot a b e f 0 ≠ 0 := (wQuot_pos a b e f 0 hb he).ne'
  obtain ⟨-, hw⟩ := stage a b e f hb he _ le_rfl
  have hdv : 2 ^ (padicValNat 2 (wQuot a b e f 0) + 1)
      ∣ 2 ^ padicValNat 2 (wQuot a b e f 0)
        * wQuot a b e f (padicValNat 2 (wQuot a b e f 0)) := by
    rw [pow_succ]
    exact Nat.mul_dvd_mul_left _ h2
  rw [← hw] at hdv
  have := (padicValNat_dvd_iff_le (p := 2) hW0).1 hdv
  omega

theorem large_residue (a b e f : ℕ) (hb : 1 ≤ b) (he : 2 ≤ e) :
    ∀ c : ℕ, padicValNat 2 (wQuot a b e f 0) < c → srcB b e f ≤ vRes a b e f c := by
  intro c hc
  induction c, hc using Nat.le_induction with
  | base =>
    obtain ⟨hv, -⟩ := stage a b e f hb he _ le_rfl
    obtain ⟨h1, -⟩ := step_odd a b e f _ hb he (odd_at_ell a b e f hb he)
    rw [h1]
    unfold srcM
    have : 1 ≤ 2 ^ padicValNat 2 (wQuot a b e f 0) := Nat.one_le_two_pow
    nlinarith [srcB_pos b e f]
  | succ c hc ih => exact ih.trans (vRes_mono a b e f c hb he)

theorem conv_le (d r : ℕ) : (3 / 2 : ℚ) ^ d ≤ (r : ℚ) ^ 2 ↔ 3 ^ d ≤ 2 ^ d * r ^ 2 := by
  rw [div_pow, div_le_iff₀ (by positivity), mul_comm]
  exact_mod_cast Iff.rfl

theorem ratioR_nat (a b c v : ℕ) (h : 2 * a ≤ b + c) :
    ratioR a b c v = (3 / 2 : ℚ) ^ (b + c - 2 * a) / (v : ℚ) ^ 2 := by
  unfold ratioR
  rw [show (b : ℤ) + c - 2 * a = ((b + c - 2 * a : ℕ) : ℤ) by omega, zpow_natCast]

theorem part_three (a b e f : ℕ) (ha : 1 ≤ a) (hb : 1 ≤ b) (he : 2 ≤ e) (hf : 2 ≤ f) :
    l10318Holds a b e f ↔ tailValuation a b e f := by
  constructor
  · intro H h1 h2
    have := H _ h1 h2
    rw [(stage a b e f hb he _ le_rfl).1] at this
    exact (conv_le _ _).1 this
  · intro V c hc h2a
    by_cases hcl : c ≤ padicValNat 2 (wQuot a b e f 0)
    · rw [(stage a b e f hb he c hcl).1]
      have h := (conv_le _ _).2 (V (by omega) (by omega))
      exact le_trans (pow_le_pow_right₀ (by norm_num) (by omega)) h
    · rw [not_le] at hcl
      have hB := large_residue a b e f hb he c hcl
      obtain ⟨hv0, -⟩ := vRes_spec a b e f c hb he
      have := (part_two a b e f c _ _ ha hb he hf hc hv0 (wQuot_pos a b e f c hb he)
        (by omega) (wQuot_spec a b e f c hb he)).2
      rw [ratioR_nat _ _ _ _ h2a.le, div_lt_one (by positivity)] at this
      exact this.le

theorem srcP_shift (a h b : ℕ) : srcP (a + h) b = 3 ^ h * srcP a b := by
  unfold srcP; ring

theorem part_four (a b e f : ℕ) (ha : 1 ≤ a) (hb : 1 ≤ b) (he : 2 ≤ e) (hf : 2 ≤ f)
    (hfail : ¬ tailValuation a b e f) :
    ∃ a' : ℕ, 1 ≤ a' ∧ ¬ tailValuation a' b e f ∧
      0 < vRes a' b e f 0 ∧ 16 * vRes a' b e f 0 < srcB b e f ∧
        ¬ 3 ∣ vRes a' b e f 0 := by
  simp only [tailValuation, not_imp, not_le] at hfail
  obtain ⟨h1, h2, h3⟩ := hfail
  obtain ⟨hr0, hrd⟩ := vRes_spec a b e f 0 hb he
  -- the failure has `16 r < B`
  have hsmall : 16 * vRes a b e f 0 < srcB b e f := by
    by_contra hB
    rw [not_lt] at hB
    obtain ⟨hv, hw⟩ := stage a b e f hb he _ le_rfl
    have hsol := wQuot_spec a b e f (padicValNat 2 (wQuot a b e f 0)) hb he
    rw [hv] at hsol
    have := (part_two a b e f _ _ _ ha hb he hf h1 hr0
      (wQuot_pos a b e f _ hb he) hB hsol).2
    rw [ratioR_nat _ _ _ _ h2.le, div_lt_one (by positivity)] at this
    have := (conv_le _ _).1 this.le
    omega
  -- split off the 3-part of `r`
  obtain ⟨h, r', h3r, hr⟩ := Nat.exists_eq_pow_mul_and_not_dvd hr0.ne' 3 (by norm_num)
  have hr'0 : 0 < r' := by
    rcases Nat.eq_zero_or_pos r' with h0 | h0
    · rw [h0] at hr; omega
    · exact h0
  have h3pos : 1 ≤ 3 ^ h := Nat.one_le_pow _ _ (by norm_num)
  have hr'le : r' ≤ vRes a b e f 0 := by rw [hr]; nlinarith
  have hPr : srcP (a + h) b * r' = srcP a b * vRes a b e f 0 := by
    rw [srcP_shift, hr]; ring
  have hv' : vRes (a + h) b e f 0 = r' := by
    symm
    apply eq_vRes (a + h) b e f 0 r' hb he hr'0
    · have := srcB_pos b e f
      unfold srcM; simp only [pow_zero, mul_one]; omega
    · rw [hPr]; exact hrd
  have hw' : wQuot (a + h) b e f 0 = wQuot a b e f 0 := by
    unfold wQuot
    rw [hv', hPr]
  refine ⟨a + h, by omega, ?_, by rw [hv']; exact hr'0, by rw [hv']; omega, by rw [hv']; exact h3r⟩
  intro hV
  simp only [tailValuation, hw', hv'] at hV
  have h2' : 2 * (a + h) < b + padicValNat 2 (wQuot a b e f 0) := by
    by_contra hcon
    rw [not_lt] at hcon
    have hsq : 3 ^ (b + padicValNat 2 (wQuot a b e f 0) - 2 * a)
        ≤ vRes a b e f 0 ^ 2 := by
      calc 3 ^ (b + padicValNat 2 (wQuot a b e f 0) - 2 * a) ≤ 3 ^ (2 * h) :=
            Nat.pow_le_pow_right (by norm_num) (by omega)
        _ = (3 ^ h) ^ 2 := by rw [pow_mul']
        _ ≤ vRes a b e f 0 ^ 2 := Nat.pow_le_pow_left (by rw [hr]; nlinarith) 2
    have : 1 ≤ 2 ^ (b + padicValNat 2 (wQuot a b e f 0) - 2 * a) := Nat.one_le_two_pow
    nlinarith
  have hV' := hV h1 h2'
  obtain ⟨d', hd'⟩ : ∃ d', b + padicValNat 2 (wQuot a b e f 0) - 2 * a = d' + 2 * h :=
    ⟨b + padicValNat 2 (wQuot a b e f 0) - 2 * (a + h), by omega⟩
  have hd'' : b + padicValNat 2 (wQuot a b e f 0) - 2 * (a + h) = d' := by omega
  rw [hd''] at hV'
  rw [hd', hr] at h3
  have e2 : (2 : ℕ) ^ (d' + 2 * h) = 2 ^ d' * (2 ^ h) ^ 2 := by rw [pow_add, pow_mul']
  have e3 : (3 : ℕ) ^ (d' + 2 * h) = 3 ^ d' * (3 ^ h) ^ 2 := by rw [pow_add, pow_mul']
  rw [e2, e3] at h3
  have hY : 0 < (3 ^ h) ^ 2 := by positivity
  have h4 : 2 ^ d' * (2 ^ h) ^ 2 * r' ^ 2 < 3 ^ d' := by
    apply Nat.lt_of_mul_lt_mul_right (a := (3 ^ h) ^ 2)
    calc 2 ^ d' * (2 ^ h) ^ 2 * r' ^ 2 * (3 ^ h) ^ 2
        = 2 ^ d' * (2 ^ h) ^ 2 * (3 ^ h * r') ^ 2 := by ring
      _ < _ := h3
  have h5 : 1 ≤ (2 ^ h) ^ 2 := Nat.one_le_pow _ _ (Nat.one_le_two_pow)
  nlinarith [Nat.mul_le_mul_right (2 ^ d' * r' ^ 2) h5]

theorem claim : statement := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro a b e f c ha hb he hf
    exact part_one a b e f c hb he
  · intro a b e f c v w ha hb he hf hc hv hw hB hsol
    exact part_two a b e f c v w ha hb he hf hc hv hw hB hsol
  · intro a b e f ha hb he hf
    exact part_three a b e f ha hb he hf
  · intro a b e f ha hb he hf
    exact part_four a b e f ha hb he hf

end Collatz.L10328
