/-
Collatz/ModelsComputation/L8176_AffineHankelSourceRows/Proof.lean -- proof of
claim L8176.

Wiki claim: wiki/theory/models_computation/growing_burst_arithmetic/L8176_affine_hankel_source_rows
(see Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Complete bursts of an odd number stay odd and satisfy the recurrence
  `2^(e_t + k_{t+1}) v_{t+1} + 1 = 3^(k_t) v_t + 2^(e_t)` (`burst_relation`,
  `orbit_relation`); summation gives `W_t = V + q_t = 2^(a_t) v_t / 3^(K_t)`
  (`W_identity`) and `3^(K_t) q_t` is an integer (`qSeq_mul_three_pow`).
* Affine degree: subtracting the first row from the others leaves the
  all-ones column in one row, so `det (M + x J)` is affine in `x`
  (`det_add_const_affine`); evaluation at every rational gives
  `D = A X + B` (`hankelPoly_affine`).
* Coefficients: `D(0)` and `D(1)` are integer determinants over a power of
  three (`hankelPoly_eval_int`), so `A`, `B` have a power of three as common
  denominator (`hankelPoly_den`) and the least one, being a divisor of it by
  a gcd/Bezout argument, is a power of three (`least_denominator_pow_three`).
* Primitive row: coprimality of `(a, c)` makes `eta` a divisor of `2^(k_0)`
  with integer coprime quotients (`integer_row`).
* Precision: every Leibniz term of `det (V + q_(b+i+j))` has two-adic
  valuation at least `nu` (`term_two_adic`, `hankelPoly_two_adic`); the
  identity `g eta L(n_0) = 2^(k_0) m D(V)` (inside `claim`) transports this
  to `v_2(L(n_0))`, and for `D(V)` nonzero `L(n_0)` is a nonzero integer, so
  `2^(v_2 L(n_0)) <= |L(n_0)| <= H n_0`.
-/
import Collatz.ModelsComputation.L8176_AffineHankelSourceRows.Statement

namespace Collatz.L8176

open Polynomial

/-! ### Complete bursts of an odd number -/

lemma two_pow_kExp_mul_vOdd (n : ℕ) : 2 ^ kExp n * vOdd n = n + 1 := by
  unfold vOdd kExp
  exact Nat.mul_div_cancel' pow_padicValNat_dvd

lemma vOdd_odd (n : ℕ) : Odd (vOdd n) := by
  by_contra h
  rw [Nat.not_odd_iff_even] at h
  obtain ⟨w, hw⟩ := h
  have hd : 2 ^ (kExp n + 1) ∣ n + 1 := by
    rw [← two_pow_kExp_mul_vOdd n, pow_succ, hw]
    exact ⟨w, by ring⟩
  exact pow_succ_padicValNat_not_dvd (p := 2) (by omega) hd

lemma one_le_kExp {n : ℕ} (hn : Odd n) : 1 ≤ kExp n := by
  unfold kExp
  exact one_le_padicValNat_of_dvd (by omega) (by obtain ⟨w, hw⟩ := hn; exact ⟨w + 1, by omega⟩)

lemma three_pow_mul_vOdd_odd {n : ℕ} : Odd (3 ^ kExp n * vOdd n) :=
  (Odd.pow (by decide)).mul (vOdd_odd n)

lemma three_le_three_pow_mul_vOdd {n : ℕ} (hn : Odd n) : 3 ≤ 3 ^ kExp n * vOdd n := by
  have h1 : 3 ≤ 3 ^ kExp n := by
    calc 3 = 3 ^ 1 := by norm_num
      _ ≤ 3 ^ kExp n := Nat.pow_le_pow_right (by norm_num) (one_le_kExp hn)
  have h2 : 1 ≤ vOdd n := by
    obtain ⟨w, hw⟩ := vOdd_odd n; omega
  calc 3 = 3 * 1 := by norm_num
    _ ≤ 3 ^ kExp n * vOdd n := Nat.mul_le_mul h1 h2

lemma two_pow_eExp_mul_burst (n : ℕ) :
    2 ^ eExp n * burst n = 3 ^ kExp n * vOdd n - 1 := by
  unfold burst
  refine Nat.mul_div_cancel' ?_
  unfold eExp
  exact pow_padicValNat_dvd

lemma burst_odd {n : ℕ} (hn : Odd n) : Odd (burst n) := by
  by_contra h
  rw [Nat.not_odd_iff_even] at h
  obtain ⟨w, hw⟩ := h
  have h3 := three_le_three_pow_mul_vOdd hn
  have hd : 2 ^ (eExp n + 1) ∣ 3 ^ kExp n * vOdd n - 1 := by
    rw [← two_pow_eExp_mul_burst n, pow_succ, hw]
    exact ⟨w, by ring⟩
  exact pow_succ_padicValNat_not_dvd (p := 2) (by omega) hd

lemma burst_relation {n : ℕ} (hn : Odd n) :
    2 ^ eExp n * (burst n + 1) + 1 = 3 ^ kExp n * vOdd n + 2 ^ eExp n := by
  have h3 := three_le_three_pow_mul_vOdd hn
  have h := two_pow_eExp_mul_burst n
  rw [mul_add, mul_one]
  omega

lemma orbit_succ (n0 t : ℕ) : orbit n0 (t + 1) = burst (orbit n0 t) := by
  unfold orbit
  rw [Function.iterate_succ_apply']

lemma orbit_odd {n0 : ℕ} (h0 : Odd n0) (t : ℕ) : Odd (orbit n0 t) := by
  induction t with
  | zero => exact h0
  | succ t ih => rw [orbit_succ]; exact burst_odd ih

lemma orbit_relation {n0 : ℕ} (h0 : Odd n0) (t : ℕ) :
    2 ^ (eSeq n0 t + kSeq n0 (t + 1)) * vSeq n0 (t + 1) + 1
      = 3 ^ kSeq n0 t * vSeq n0 t + 2 ^ eSeq n0 t := by
  have h := burst_relation (orbit_odd h0 t)
  have h2 := two_pow_kExp_mul_vOdd (burst (orbit n0 t))
  unfold kSeq vSeq eSeq
  rw [orbit_succ, pow_add, mul_assoc, h2]
  exact h

/-! ### The identity `W_t = V + q_t` and integrality of `q_t` -/

lemma bigK_succ (n0 t : ℕ) : bigK n0 (t + 1) = bigK n0 t + kSeq n0 t := by
  unfold bigK; rw [Finset.sum_range_succ]

lemma aSeq_succ (n0 t : ℕ) :
    aSeq n0 (t + 1) = aSeq n0 t + (eSeq n0 t + kSeq n0 (t + 1)) := by
  unfold aSeq; rw [Finset.sum_range_succ]

lemma qSeq_succ (n0 t : ℕ) :
    qSeq n0 (t + 1) = qSeq n0 t
      + ((2 : ℚ) ^ eSeq n0 t - 1) * 2 ^ aSeq n0 t / 3 ^ bigK n0 (t + 1) := by
  unfold qSeq; rw [Finset.sum_range_succ]

lemma bigK_mono (n0 : ℕ) : Monotone (bigK n0) :=
  monotone_nat_of_le_succ fun t => by rw [bigK_succ]; omega

lemma W_identity {n0 : ℕ} (h0 : Odd n0) (t : ℕ) :
    (vSeq n0 0 : ℚ) + qSeq n0 t = 2 ^ aSeq n0 t * vSeq n0 t / 3 ^ bigK n0 t := by
  induction t with
  | zero =>
    simp [qSeq, aSeq, bigK]
  | succ t ih =>
    have hrel : (2 : ℚ) ^ (eSeq n0 t + kSeq n0 (t + 1)) * vSeq n0 (t + 1)
        = 3 ^ kSeq n0 t * vSeq n0 t + 2 ^ eSeq n0 t - 1 := by
      have := congrArg (fun x : ℕ => (x : ℚ)) (orbit_relation h0 t)
      push_cast at this
      linarith
    rw [qSeq_succ, ← add_assoc, ih, aSeq_succ, bigK_succ]
    rw [pow_add (2 : ℚ) (aSeq n0 t), pow_add (3 : ℚ) (bigK n0 t), mul_assoc, hrel]
    field_simp
    ring

lemma qSeq_mul_three_pow (n0 t : ℕ) : ∃ z : ℤ, qSeq n0 t * 3 ^ bigK n0 t = z := by
  induction t with
  | zero => exact ⟨0, by simp [qSeq, bigK]⟩
  | succ t ih =>
    obtain ⟨z, hz⟩ := ih
    refine ⟨z * 3 ^ kSeq n0 t + (2 ^ eSeq n0 t - 1) * 2 ^ aSeq n0 t, ?_⟩
    rw [qSeq_succ, bigK_succ, add_mul, pow_add]
    push_cast
    rw [← hz]
    field_simp

/-! ### Affine dependence of the determinant on the constant shift -/

lemma det_add_const_affine {n : Type} [Fintype n] [DecidableEq n] (i0 : n)
    (M : Matrix n n ℚ) :
    ∃ A B : ℚ, ∀ x : ℚ, (Matrix.of fun i j => M i j + x).det = A * x + B := by
  let u : n → ℚ := fun i => if i = i0 then 0 else -1
  let v : n → ℚ := fun j => if j = i0 then 1 else 0
  let T : Matrix n n ℚ := 1 + Matrix.replicateCol Unit u * Matrix.replicateRow Unit v
  have hT : T.det = 1 := by
    have h := Matrix.det_one_add_replicateCol_mul_replicateRow (ι := Unit) u v
    rw [show T = _ from rfl, h]
    simp only [dotProduct]
    rw [add_eq_left]
    refine Finset.sum_eq_zero fun x _ => ?_
    by_cases hx : x = i0 <;> simp [hx, u, v]
  have hTN : ∀ (N : Matrix n n ℚ) i j, (T * N) i j = N i j + u i * N i0 j := by
    intro N i j
    simp [T, Matrix.mul_apply, Matrix.replicateCol, Matrix.replicateRow, v, add_mul,
      Finset.sum_add_distrib, Matrix.one_apply]
  refine ⟨(Matrix.updateRow (T * M) i0 (fun _ => 1)).det, M.det, fun x => ?_⟩
  have hdet : (Matrix.of fun i j => M i j + x).det
      = (Matrix.updateRow (T * M) i0 ((T * M) i0 + x • fun _ => 1)).det := by
    rw [← one_mul (Matrix.det _), ← hT, ← Matrix.det_mul]
    congr 1
    ext i j
    rw [hTN, Matrix.updateRow_apply]
    by_cases hi : i = i0
    · subst hi; simp [hTN, u, hT]
    · simp [hi, hTN, u]
  rw [hdet, Matrix.det_updateRow_add, Matrix.det_updateRow_smul, Matrix.updateRow_eq_self,
    Matrix.det_mul, hT, one_mul]
  ring

lemma hankelPoly_eval (n0 r b : ℕ) (x : ℚ) :
    (hankelPoly n0 r b).eval x
      = (Matrix.of fun i j : Fin r => qSeq n0 (b + (i : ℕ) + (j : ℕ)) + x).det := by
  unfold hankelPoly
  rw [← Polynomial.coe_evalRingHom, RingHom.map_det]
  congr 1
  ext i j
  simp [add_comm]

lemma hankelPoly_affine (n0 r b : ℕ) (hr : 1 ≤ r) :
    ∃ A B : ℚ, hankelPoly n0 r b = C A * X + C B := by
  obtain ⟨A, B, h⟩ := det_add_const_affine (⟨0, hr⟩ : Fin r)
    (Matrix.of fun i j : Fin r => qSeq n0 (b + (i : ℕ) + (j : ℕ)))
  refine ⟨A, B, Polynomial.funext fun x => ?_⟩
  rw [hankelPoly_eval]
  simpa using h x

/-! ### The coefficients of `D` have powers of three as denominators -/

lemma hankelPoly_eval_int (n0 r b : ℕ) (x : ℤ) :
    ∃ Z : ℤ, (hankelPoly n0 r b).eval (x : ℚ) * 3 ^ (bigK n0 (b + 2 * r) * r) = Z := by
  choose z hz using qSeq_mul_three_pow n0
  let K' := bigK n0 (b + 2 * r)
  let Zmat : Matrix (Fin r) (Fin r) ℤ := Matrix.of fun i j =>
    z (b + (i : ℕ) + (j : ℕ)) * 3 ^ (K' - bigK n0 (b + (i : ℕ) + (j : ℕ))) + x * 3 ^ K'
  refine ⟨Zmat.det, ?_⟩
  have hmap : Zmat.map (Int.cast : ℤ → ℚ)
      = (3 ^ K' : ℚ) • (Matrix.of fun i j : Fin r =>
          qSeq n0 (b + (i : ℕ) + (j : ℕ)) + (x : ℚ)) := by
    ext i j
    have hle : bigK n0 (b + (i : ℕ) + (j : ℕ)) ≤ K' :=
      bigK_mono n0 (by have := i.2; have := j.2; omega)
    have h3 : (3 : ℚ) ^ K' = 3 ^ (K' - bigK n0 (b + (i : ℕ) + (j : ℕ)))
        * 3 ^ bigK n0 (b + (i : ℕ) + (j : ℕ)) := by
      rw [← pow_add]; congr 1; omega
    simp only [Zmat, Matrix.map_apply, Matrix.of_apply, Matrix.smul_apply, smul_eq_mul]
    push_cast
    rw [← hz, h3]
    ring
  have hdet := congrArg Matrix.det hmap
  have e : ((Zmat.det : ℤ) : ℚ) = (Zmat.map (Int.cast : ℤ → ℚ)).det :=
    RingHom.map_det (Int.castRingHom ℚ) Zmat
  rw [← e] at hdet
  rw [hankelPoly_eval]
  rw [Matrix.det_smul] at hdet
  simp only [Fintype.card_fin] at hdet
  rw [hdet, pow_mul]
  ring

lemma hankelPoly_den {n0 r b : ℕ} {A B : ℚ} (h : hankelPoly n0 r b = C A * X + C B) :
    ∃ N : ℕ, (∃ ZA : ℤ, (3 : ℚ) ^ N * A = ZA) ∧ ∃ ZB : ℤ, (3 : ℚ) ^ N * B = ZB := by
  obtain ⟨Z0, h0⟩ := hankelPoly_eval_int n0 r b 0
  obtain ⟨Z1, h1⟩ := hankelPoly_eval_int n0 r b 1
  refine ⟨bigK n0 (b + 2 * r) * r, ⟨Z1 - Z0, ?_⟩, ⟨Z0, ?_⟩⟩
  · rw [h] at h0 h1
    simp at h0 h1
    push_cast
    rw [← h0, ← h1]
    ring
  · rw [h] at h0
    simp at h0
    rw [← h0]
    ring

/-! ### The least common denominator is a power of three -/

lemma gcd_mul_int (m m' : ℕ) (A : ℚ) (hm : ∃ z : ℤ, (m : ℚ) * A = z)
    (hm' : ∃ z : ℤ, (m' : ℚ) * A = z) : ∃ z : ℤ, ((Nat.gcd m m' : ℕ) : ℚ) * A = z := by
  obtain ⟨z, hz⟩ := hm
  obtain ⟨z', hz'⟩ := hm'
  refine ⟨z * Nat.gcdA m m' + z' * Nat.gcdB m m', ?_⟩
  have h := congrArg (fun y : ℤ => (y : ℚ)) (Nat.gcd_eq_gcd_ab m m')
  push_cast at h ⊢
  rw [h, ← hz, ← hz']
  ring

lemma least_denominator_pow_three {A B : ℚ} {N : ℕ}
    (hA : ∃ z : ℤ, (3 : ℚ) ^ N * A = z) (hB : ∃ z : ℤ, (3 : ℚ) ^ N * B = z) {m : ℕ}
    (hm : IsLeast {m : ℕ | 0 < m ∧ (∃ z : ℤ, (m : ℚ) * A = z) ∧
      ∃ z : ℤ, (m : ℚ) * B = z} m) : ∃ s : ℕ, m = 3 ^ s := by
  obtain ⟨⟨hmpos, hmA, hmB⟩, hmin⟩ := hm
  have h3 : (3 ^ N : ℕ) ∈ {m : ℕ | 0 < m ∧ (∃ z : ℤ, (m : ℚ) * A = z) ∧
      ∃ z : ℤ, (m : ℚ) * B = z} := by
    refine ⟨by positivity, ?_, ?_⟩ <;> simpa using ‹_›
  have hd : Nat.gcd m (3 ^ N) ∈ {m : ℕ | 0 < m ∧ (∃ z : ℤ, (m : ℚ) * A = z) ∧
      ∃ z : ℤ, (m : ℚ) * B = z} :=
    ⟨Nat.gcd_pos_of_pos_left _ hmpos, gcd_mul_int _ _ _ hmA h3.2.1, gcd_mul_int _ _ _ hmB h3.2.2⟩
  have hle := hmin hd
  have hdvd : m ∣ 3 ^ N := by
    have : Nat.gcd m (3 ^ N) = m := le_antisymm (Nat.gcd_le_left _ hmpos) hle
    rw [← this]; exact Nat.gcd_dvd_right _ _
  obtain ⟨s, -, hs⟩ := (Nat.dvd_prime_pow Nat.prime_three).1 hdvd
  exact ⟨s, hs⟩

/-! ### The primitive integer row -/

lemma integer_row {a c : ℤ} (k : ℕ) (hac : Int.gcd a c = 1) {eta : ℕ}
    (heta : eta = Int.gcd a (a + 2 ^ k * c)) :
    0 < eta ∧ (∃ s : ℕ, eta = 2 ^ s) ∧ (eta : ℤ) ∣ a ∧ (eta : ℤ) ∣ a + 2 ^ k * c ∧
      Int.gcd (a / (eta : ℤ)) ((a + 2 ^ k * c) / (eta : ℤ)) = 1 := by
  have hda : (eta : ℤ) ∣ a := by rw [heta]; exact Int.gcd_dvd_left _ _
  have hdb : (eta : ℤ) ∣ a + 2 ^ k * c := by rw [heta]; exact Int.gcd_dvd_right _ _
  have hpos : 0 < eta := by
    rcases Nat.eq_zero_or_pos eta with h0 | h0
    · exfalso
      have ha : a = 0 := by rw [h0] at hda; simpa using hda
      have hb : a + 2 ^ k * c = 0 := by rw [h0] at hdb; simpa using hdb
      have hc : c = 0 := by
        rw [ha] at hb
        simpa using hb
      rw [ha, hc] at hac
      simp at hac
    · exact h0
  refine ⟨hpos, ?_, hda, hdb, ?_⟩
  · have hcop : IsCoprime (eta : ℤ) c := by
      rw [Int.isCoprime_iff_gcd_eq_one]
      have := Int.gcd_dvd_gcd_of_dvd_left c hda
      rw [hac] at this
      exact Nat.dvd_one.1 this
    have h2 : (eta : ℤ) ∣ 2 ^ k * c := by
      have := dvd_sub hdb hda
      simpa using this
    have h3 : (eta : ℤ) ∣ 2 ^ k := hcop.dvd_of_dvd_mul_right h2
    have h4 : eta ∣ 2 ^ k := by exact_mod_cast h3
    obtain ⟨s, -, hs⟩ := (Nat.dvd_prime_pow Nat.prime_two).1 h4
    exact ⟨s, hs⟩
  · rw [Int.gcd_div hda hdb, ← heta]
    exact Nat.div_self hpos

/-! ### Two-adic precision of the determinant at the source -/

lemma term_two_adic {r ν K' : ℕ} (t : Fin r → ℕ) (n0 : ℕ)
    (hν : ν ≤ ∑ i, aSeq n0 (t i)) (hK : ∀ i, bigK n0 (t i) ≤ K') :
    ∃ Z : ℤ, (∏ i, ((2 : ℚ) ^ aSeq n0 (t i) * vSeq n0 (t i) / 3 ^ bigK n0 (t i)))
      * 3 ^ (K' * r) = 2 ^ ν * Z := by
  have hsum : ∑ i, bigK n0 (t i) ≤ K' * r := by
    calc ∑ i, bigK n0 (t i) ≤ ∑ _i : Fin r, K' := Finset.sum_le_sum fun i _ => hK i
      _ = K' * r := by simp [mul_comm]
  refine ⟨2 ^ (∑ i, aSeq n0 (t i) - ν) * (∏ i, (vSeq n0 (t i) : ℤ))
    * 3 ^ (K' * r - ∑ i, bigK n0 (t i)), ?_⟩
  rw [Finset.prod_div_distrib, Finset.prod_mul_distrib, Finset.prod_pow_eq_pow_sum,
    Finset.prod_pow_eq_pow_sum]
  have h2 : (2 : ℚ) ^ (∑ i, aSeq n0 (t i)) = 2 ^ ν * 2 ^ (∑ i, aSeq n0 (t i) - ν) := by
    rw [← pow_add]; congr 1; omega
  have h3 : (3 : ℚ) ^ (K' * r) = 3 ^ (∑ i, bigK n0 (t i)) * 3 ^ (K' * r - ∑ i, bigK n0 (t i)) := by
    rw [← pow_add]; congr 1; omega
  push_cast
  rw [h2, h3]
  field_simp

lemma hankelPoly_two_adic {n0 r b ν : ℕ} (h0 : Odd n0)
    (hν : ∀ π : Equiv.Perm (Fin r), ν ≤ ∑ i : Fin r, aSeq n0 (b + (i : ℕ) + (π i : ℕ))) :
    ∃ Z : ℤ, (hankelPoly n0 r b).eval (vSeq n0 0 : ℚ) * 3 ^ (bigK n0 (b + 2 * r) * r)
      = 2 ^ ν * Z := by
  have hentry : ∀ i j : Fin r, qSeq n0 (b + (i : ℕ) + (j : ℕ)) + (vSeq n0 0 : ℚ)
      = 2 ^ aSeq n0 (b + (i : ℕ) + (j : ℕ)) * vSeq n0 (b + (i : ℕ) + (j : ℕ))
        / 3 ^ bigK n0 (b + (i : ℕ) + (j : ℕ)) := fun i j => by
    rw [add_comm]; exact W_identity h0 _
  set M : Matrix (Fin r) (Fin r) ℚ :=
    Matrix.of fun i j : Fin r => qSeq n0 (b + (i : ℕ) + (j : ℕ)) + (vSeq n0 0 : ℚ) with hM
  have hsymm : M.transpose = M := by
    ext i j
    simp only [hM, Matrix.transpose_apply, Matrix.of_apply]
    rw [show b + (j : ℕ) + (i : ℕ) = b + (i : ℕ) + (j : ℕ) by omega]
  have hterm : ∀ σ : Equiv.Perm (Fin r), ∃ Z : ℤ,
      (∏ i, M i (σ i)) * 3 ^ (bigK n0 (b + 2 * r) * r) = 2 ^ ν * Z := by
    intro σ
    have := term_two_adic (K' := bigK n0 (b + 2 * r)) (ν := ν)
      (fun i => b + (i : ℕ) + (σ i : ℕ)) n0 (hν σ) (fun i => by
        refine bigK_mono n0 ?_
        have := i.2; have := (σ i).2; omega)
    simpa only [hM, Matrix.of_apply, hentry] using this
  choose Z hZ using hterm
  refine ⟨∑ σ, (Equiv.Perm.sign σ : ℤ) * Z σ, ?_⟩
  rw [hankelPoly_eval]
  show M.det * _ = _
  rw [← Matrix.det_transpose, Matrix.det_apply', Finset.sum_mul]
  push_cast
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun σ _ => ?_
  simp only [Matrix.transpose_apply]
  rw [mul_assoc, hZ σ]
  ring

/-! ### The claim -/

theorem claim : statement := by
  intro n0 h0
  refine ⟨W_identity h0, ?_⟩
  intro r b hr
  obtain ⟨A0, B0, hAB⟩ := hankelPoly_affine n0 r b hr
  refine ⟨by rw [hAB]; exact natDegree_linear_le, ?_⟩
  intro A B hD hne m hm MA MB hMA hMB g hg
  obtain ⟨N, hAN, hBN⟩ := hankelPoly_den hD
  have hmpos : 0 < m := hm.1.1
  have hgpos : 0 < g := by
    rw [hg, Int.gcd_pos_iff]
    by_contra hcon
    rw [not_or, not_not, not_not] at hcon
    have hm0 : (m : ℚ) ≠ 0 := by positivity
    have hA : A = 0 := by
      have : (m : ℚ) * A = 0 := by rw [hMA, hcon.1]; simp
      exact (mul_eq_zero.1 this).resolve_left hm0
    have hB : B = 0 := by
      have : (m : ℚ) * B = 0 := by rw [hMB, hcon.2]; simp
      exact (mul_eq_zero.1 this).resolve_left hm0
    exact hne (by rw [hD, hA, hB]; simp)
  refine ⟨hgpos, ?_⟩
  intro a c hMa hMc eta heta
  have hg0 : (g : ℤ) ≠ 0 := by exact_mod_cast hgpos.ne'
  have hac : Int.gcd a c = 1 := by
    have h := Int.gcd_div_gcd_div_gcd (i := MA) (j := MB) (by rw [← hg]; exact hgpos)
    rw [← hg, hMa, hMc, Int.mul_ediv_cancel_left _ hg0, Int.mul_ediv_cancel_left _ hg0] at h
    exact h
  obtain ⟨hepos, ⟨s, hs⟩, hda, hdb, hprim⟩ := integer_row (kSeq n0 0) hac heta
  refine ⟨least_denominator_pow_three hAN hBN hm, ⟨s, hs⟩, hda, hdb, hprim, ?_⟩
  intro ν hν H hH hV
  -- the row `L` and its coefficients
  set α : ℤ := a / (eta : ℤ) with hαdef
  set β : ℤ := (a + 2 ^ kSeq n0 0 * c) / (eta : ℤ) with hβdef
  have hα : a = eta * α := (Int.mul_ediv_cancel' hda).symm
  have hβ : a + 2 ^ kSeq n0 0 * c = eta * β := (Int.mul_ediv_cancel' hdb).symm
  have hn0 : 1 ≤ n0 := by obtain ⟨w, hw⟩ := h0; omega
  -- the source relation `2 ^ k_0 V = n_0 + 1`
  have hV2 : (2 : ℚ) ^ kSeq n0 0 * (vSeq n0 0 : ℚ) = n0 + 1 := by
    have := two_pow_kExp_mul_vOdd n0
    have h' := congrArg (fun x : ℕ => (x : ℚ)) this
    simpa [kSeq, vSeq, orbit] using h'
  -- `g * eta * L(n_0) = 2 ^ k_0 * m * D(V)`
  have hmA : (m : ℚ) * A = g * a := by rw [hMA, hMa]; push_cast; ring
  have hmB : (m : ℚ) * B = g * c := by rw [hMB, hMc]; push_cast; ring
  have hαq : (a : ℚ) = eta * α := by exact_mod_cast hα
  have hβq : (a : ℚ) + 2 ^ kSeq n0 0 * c = eta * β := by exact_mod_cast hβ
  have hDV : (hankelPoly n0 r b).eval (vSeq n0 0 : ℚ) = A * vSeq n0 0 + B := by
    rw [hD]; simp
  have hkey : (g : ℚ) * eta * (α * n0 + β)
      = 2 ^ kSeq n0 0 * m * (hankelPoly n0 r b).eval (vSeq n0 0 : ℚ) := by
    rw [hDV]
    linear_combination (-(2 ^ kSeq n0 0 * (vSeq n0 0 : ℚ))) * hmA - 2 ^ kSeq n0 0 * hmB
      + (-(g : ℚ) * a) * hV2 + (-(g : ℚ) * n0) * hαq + (-(g : ℚ)) * hβq
  -- `L(n_0)` is a nonzero integer
  have hLne : α * n0 + β ≠ 0 := by
    intro hL
    apply hV
    have hm0 : (m : ℚ) ≠ 0 := by positivity
    have h2 : (2 : ℚ) ^ kSeq n0 0 * m * (hankelPoly n0 r b).eval (vSeq n0 0 : ℚ) = 0 := by
      rw [← hkey]
      have : ((α * n0 + β : ℤ) : ℚ) = 0 := by rw [hL]; simp
      push_cast at this
      rw [this]; simp
    rcases mul_eq_zero.1 h2 with h | h
    · exact absurd h (by positivity)
    · exact h
  -- two-adic precision
  obtain ⟨Z, hZ⟩ := hankelPoly_two_adic (n0 := n0) (r := r) (b := b) (ν := ν) h0
    (fun π => hν.2 ⟨π, rfl⟩)
  have hint : (g : ℤ) * eta * (α * n0 + β) * 3 ^ (bigK n0 (b + 2 * r) * r)
      = 2 ^ (kSeq n0 0 + ν) * (m * Z) := by
    have : ((g : ℤ) * eta * (α * n0 + β) * 3 ^ (bigK n0 (b + 2 * r) * r) : ℚ)
        = ((2 ^ (kSeq n0 0 + ν) * (m * Z) : ℤ) : ℚ) := by
      push_cast
      rw [hkey, mul_assoc (2 ^ kSeq n0 0 * (m : ℚ)), hZ, pow_add]
      ring
    exact_mod_cast this
  have hdvd : (2 : ℤ) ^ (kSeq n0 0 + ν) ∣ (g : ℤ) * eta * (α * n0 + β) := by
    have h1 : (2 : ℤ) ^ (kSeq n0 0 + ν) ∣ (g : ℤ) * eta * (α * n0 + β)
        * 3 ^ (bigK n0 (b + 2 * r) * r) := ⟨m * Z, hint⟩
    have hcop : IsCoprime ((2 : ℤ) ^ (kSeq n0 0 + ν)) (3 ^ (bigK n0 (b + 2 * r) * r)) :=
      IsCoprime.pow (by rw [Int.isCoprime_iff_gcd_eq_one]; rfl)
    exact hcop.dvd_of_dvd_mul_right h1
  have hge0 : (g : ℤ) * eta * (α * n0 + β) ≠ 0 := by
    have : (eta : ℤ) ≠ 0 := by exact_mod_cast hepos.ne'
    exact mul_ne_zero (mul_ne_zero hg0 this) hLne
  have hval : kSeq n0 0 + ν ≤ padicValNat 2 g + padicValNat 2 eta
      + padicValInt 2 (α * n0 + β) := by
    have : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩
    have h1 := (padicValInt_dvd_iff (p := 2) (kSeq n0 0 + ν)
      ((g : ℤ) * eta * (α * n0 + β))).1 (by push_cast; exact hdvd)
    rcases h1 with h1 | h1
    · exact absurd h1 hge0
    · rw [padicValInt.mul (mul_ne_zero hg0 (by exact_mod_cast hepos.ne')) hLne,
        padicValInt.mul hg0 (by exact_mod_cast hepos.ne')] at h1
      simpa [padicValInt.of_nat] using h1
  refine ⟨by omega, ?_⟩
  -- the paid integer inequality
  have : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩
  have h2dvd : ((2 : ℤ) ^ padicValInt 2 (α * n0 + β)) ∣ (α * n0 + β) := by
    exact_mod_cast padicValInt_dvd (p := 2) (α * n0 + β)
  have hle1 : 2 ^ padicValInt 2 (α * n0 + β) ≤ (α * n0 + β).natAbs := by
    refine Nat.le_of_dvd (Int.natAbs_pos.2 hLne) ?_
    have := Int.natAbs_dvd_natAbs.2 h2dvd
    simpa using this
  have hle2 : (α * n0 + β).natAbs ≤ H * n0 := by
    calc (α * n0 + β).natAbs ≤ (α * n0).natAbs + β.natAbs := Int.natAbs_add_le _ _
      _ = α.natAbs * n0 + β.natAbs := by rw [Int.natAbs_mul]; simp
      _ ≤ α.natAbs * n0 + β.natAbs * n0 := by
        have := Nat.le_mul_of_pos_right β.natAbs hn0
        omega
      _ = H * n0 := by rw [hH]; ring
  have hHpos : 0 < H := by
    rcases Nat.eq_zero_or_pos H with h | h
    · exfalso
      rw [hH] at h
      have h1 : α = 0 := by omega
      have h2 : β = 0 := by omega
      exact hLne (by rw [h1, h2]; simp)
    · exact h
  rw [div_le_iff₀ (by exact_mod_cast hHpos)]
  have : 2 ^ padicValInt 2 (α * n0 + β) ≤ n0 * H :=
    (hle1.trans hle2).trans_eq (Nat.mul_comm _ _)
  exact_mod_cast this

end Collatz.L8176
