/-
Collatz/SpinePotential/L11408_FiniteBinarySlabAndCarry/Proof.lean -- proof of
claim L11408.

Wiki claim: wiki/theory/spine_potential/paid_excursion/L11408_finite_binary_slab_and_carry
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Integer row recurrence: for admitted rows, `q S_(i+1) = p S_i + d R_i`
  (`stateS_succ`); with `R_i = 0` for `i < h` this gives
  `q^h S_h = p^h S_0` (`pow_stateS`), hence `q^h ∣ S_0` by coprimality.
* Real extension: the weighted tail `G f = (d/p) ∑ f_i beta^i` is bounded
  by a bound on `f` (`G_bound`) and satisfies the shift recurrence
  (`G_succ`); `Z_n = xi rho^n - T_n` on admitted states (`Z_eq`) and
  `S_0 - xi phi = -W_0` (`slab_error`), where `W_m` is the tail of the
  `R` sequence; `R_i = 0` below `h` gives `W_0 = beta^h W_h` and
  `|R_i| ≤ delta` finishes the slab bound.
* Carry depth: the virtual carry identity
  `q^j (S_(h+j) - u_j) = p^j S_h` (`virtual_carry`) gives `q^k ∣ S_h`;
  the first failure and the parity of `p` pin `nu_2(S_h) = a k + b`
  (`carry_valuation`), and `q^h S_h = p^h S_0` transfers it to `S_0`.
-/
import Collatz.SpinePotential.L11408_FiniteBinarySlabAndCarry.Statement

namespace Collatz.L11408

/-! ### Integer row recurrence -/

theorem stateS_succ {p q J n : ℕ} {c : Fin J → ℤ} {e : ℕ → ℕ} {Z : ℕ → ℤ}
    (hA : Admitted p q Z e n) {i : ℕ} (hi : i + J ≤ n) :
    (q : ℤ) * stateS c Z (i + 1) =
      p * stateS c Z i + ((p : ℤ) - q) * rowR c e i := by
  unfold stateS rowR
  rw [Finset.mul_sum, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun j _ => ?_
  have hj := j.2
  have h1 := hA.2 (i + j) (by omega)
  have h2 : i + 1 + (j : ℕ) = i + j + 1 := by omega
  rw [h2]
  linear_combination (c j) * h1

theorem pow_stateS {p q J h : ℕ} {c : Fin J → ℤ} {Z : ℕ → ℤ}
    (hS : ∀ i, i < h → (q : ℤ) * stateS c Z (i + 1) = p * stateS c Z i) :
    (q : ℤ) ^ h * stateS c Z h = (p : ℤ) ^ h * stateS c Z 0 := by
  induction h with
  | zero => simp
  | succ m ih =>
    have := ih (fun i hi => hS i (by omega))
    have h2 := hS m (by omega)
    calc (q : ℤ) ^ (m + 1) * stateS c Z (m + 1)
        = (q : ℤ) ^ m * ((q : ℤ) * stateS c Z (m + 1)) := by ring
      _ = (q : ℤ) ^ m * ((p : ℤ) * stateS c Z m) := by rw [h2]
      _ = (p : ℤ) * ((q : ℤ) ^ m * stateS c Z m) := by ring
      _ = (p : ℤ) ^ (m + 1) * stateS c Z 0 := by rw [this]; ring

/-! ### Carry depth -/

theorem virtual_carry {p q J h k : ℕ} {c : Fin J → ℤ} {e : ℕ → ℕ} {Z : ℕ → ℤ}
    {u : ℕ → ℤ}
    (hS : ∀ j, j < k → (q : ℤ) * stateS c Z (h + j + 1) =
      p * stateS c Z (h + j) + ((p : ℤ) - q) * rowR c e (h + j))
    (hu0 : u 0 = 0)
    (hu : ∀ j, j < k →
      (q : ℤ) * u (j + 1) = p * u j + ((p : ℤ) - q) * rowR c e (h + j)) :
    ∀ j, j ≤ k → (q : ℤ) ^ j * (stateS c Z (h + j) - u j) =
      (p : ℤ) ^ j * stateS c Z h := by
  intro j
  induction j with
  | zero => intro _; simp [hu0]
  | succ m ih =>
    intro hm
    have h1 := ih (by omega)
    have h2 := hS m (by omega)
    have h3 := hu m (by omega)
    calc (q : ℤ) ^ (m + 1) * (stateS c Z (h + (m + 1)) - u (m + 1))
        = (q : ℤ) ^ m * ((q : ℤ) * stateS c Z (h + m + 1) -
            (q : ℤ) * u (m + 1)) := by rw [← add_assoc]; ring
      _ = (q : ℤ) ^ m * ((p : ℤ) * (stateS c Z (h + m) - u m)) := by
          rw [h2, h3]; ring
      _ = (p : ℤ) * ((q : ℤ) ^ m * (stateS c Z (h + m) - u m)) := by ring
      _ = (p : ℤ) ^ (m + 1) * stateS c Z h := by rw [h1]; ring

theorem odd_of_coprime {p a : ℕ} (ha : 1 ≤ a) (hc : Nat.Coprime p (2 ^ a)) :
    IsCoprime ((2 : ℤ)) (p : ℤ) := by
  have h2 : Nat.Coprime p 2 :=
    Nat.Coprime.coprime_dvd_right (dvd_pow_self 2 (by omega)) hc
  have := Nat.isCoprime_iff_coprime.mpr h2.symm
  simpa using this

theorem carry_valuation {a k b h : ℕ} {p : ℕ} {S0 Sh X sk : ℤ}
    (hp : IsCoprime ((2 : ℤ)) (p : ℤ))
    (hSh : (2 : ℤ) ^ (a * k) * sk = Sh)
    (hSS : (2 : ℤ) ^ (a * h) * Sh = (p : ℤ) ^ h * S0)
    (hX : X ≠ 0) (hXb : padicValInt 2 X = b) (hba : b < a)
    (hdiv : (2 : ℤ) ^ a ∣ (p : ℤ) ^ (k + 1) * sk + X) :
    S0 ≠ 0 ∧ padicValInt 2 S0 = a * (h + k) + b := by
  have hXd : (2 : ℤ) ^ b ∣ X := by
    have := padicValInt_dvd (p := 2) X
    rwa [hXb] at this
  have hXn : ¬ (2 : ℤ) ^ (b + 1) ∣ X := by
    intro hd
    have := (padicValInt_dvd_iff (p := 2) (b + 1) X).mp (by exact_mod_cast hd)
    rcases this with h0 | h0
    · exact hX h0
    · omega
  have h2b : (2 : ℤ) ^ b ∣ (2 : ℤ) ^ a := pow_dvd_pow 2 hba.le
  have h2b' : (2 : ℤ) ^ (b + 1) ∣ (2 : ℤ) ^ a := pow_dvd_pow 2 hba
  have hpk : IsCoprime ((2 : ℤ)) ((p : ℤ) ^ (k + 1)) := hp.pow_right
  have hsb : (2 : ℤ) ^ b ∣ sk := by
    have h1 : (2 : ℤ) ^ b ∣ (p : ℤ) ^ (k + 1) * sk := by
      have := (h2b.trans hdiv)
      exact (dvd_add_left hXd).mp this
    exact (hpk.pow_left (m := b)).dvd_of_dvd_mul_left h1
  have hsn : ¬ (2 : ℤ) ^ (b + 1) ∣ sk := by
    intro hd
    apply hXn
    have h1 : (2 : ℤ) ^ (b + 1) ∣ (p : ℤ) ^ (k + 1) * sk := hd.mul_left _
    exact (dvd_add_right h1).mp (h2b'.trans hdiv)
  have hs0 : sk ≠ 0 := by
    rintro rfl
    exact hsn (dvd_zero _)
  have hS0 : S0 ≠ 0 := by
    rintro rfl
    have : (2 : ℤ) ^ (a * h) * ((2 : ℤ) ^ (a * k) * sk) = 0 := by
      rw [hSh, hSS]; simp
    simp [hs0] at this
  refine ⟨hS0, ?_⟩
  have hrel : (p : ℤ) ^ h * S0 = (2 : ℤ) ^ (a * (h + k)) * sk := by
    rw [← hSS, ← hSh, mul_add, pow_add]; ring
  have hph : IsCoprime ((2 : ℤ)) ((p : ℤ) ^ h) := hp.pow_right
  have hlo : (2 : ℤ) ^ (a * (h + k) + b) ∣ S0 := by
    have : (2 : ℤ) ^ (a * (h + k) + b) ∣ (p : ℤ) ^ h * S0 := by
      rw [hrel, pow_add]; exact mul_dvd_mul_left _ hsb
    exact (hph.pow_left (m := a * (h + k) + b)).dvd_of_dvd_mul_left this
  have hhi : ¬ (2 : ℤ) ^ (a * (h + k) + b + 1) ∣ S0 := by
    intro hd
    apply hsn
    have : (2 : ℤ) ^ (a * (h + k) + b + 1) ∣ (p : ℤ) ^ h * S0 := hd.mul_left _
    rw [hrel] at this
    have h3 : (2 : ℤ) ^ (a * (h + k)) * (2 : ℤ) ^ (b + 1) ∣
        (2 : ℤ) ^ (a * (h + k)) * sk := by
      rwa [← pow_add, ← add_assoc]
    exact (mul_dvd_mul_iff_left (pow_ne_zero _ two_ne_zero)).mp h3
  have h1 := (padicValInt_dvd_iff (p := 2) (a * (h + k) + b) S0).mp
    (by exact_mod_cast hlo)
  have h2 : ¬ (a * (h + k) + b + 1 ≤ padicValInt 2 S0) := by
    intro hle
    exact hhi (by exact_mod_cast
      (padicValInt_dvd_iff (p := 2) (a * (h + k) + b + 1) S0).mpr (Or.inr hle))
  rcases h1 with h1 | h1
  · exact absurd h1 hS0
  · omega

theorem carry_proof : carry := by
  intro p q hq2 hqp hcop h J hh hJ c e Z hbin a k b hqa hAd hR u hu0 hu hnd hX hXb hba
  have hq : (q : ℤ) = 2 ^ a := by rw [hqa]; push_cast; rfl
  have ha : 1 ≤ a := by
    rcases Nat.eq_zero_or_pos a with h0 | h0
    · rw [h0] at hqa; omega
    · exact h0
  have hrec : ∀ i, i ≤ h + k → (q : ℤ) * stateS c Z (i + 1) =
      p * stateS c Z i + ((p : ℤ) - q) * rowR c e i :=
    fun i hi => stateS_succ hAd (by omega)
  have hSlow : ∀ i, i < h → (q : ℤ) * stateS c Z (i + 1) = p * stateS c Z i := by
    intro i hi
    rw [hrec i (by omega), hR i hi]; ring
  have hpow := pow_stateS hSlow
  have hvc := virtual_carry (e := e) (u := u) (h := h) (k := k)
    (fun j hj => hrec (h + j) (by omega)) hu0 hu k le_rfl
  have hcq : IsCoprime ((q : ℤ)) ((p : ℤ)) := Nat.isCoprime_iff_coprime.mpr hcop.symm
  have hdk : (q : ℤ) ^ k ∣ stateS c Z h := by
    have : (q : ℤ) ^ k ∣ (p : ℤ) ^ k * stateS c Z h := ⟨_, hvc.symm⟩
    exact (hcq.pow (m := k) (n := k)).dvd_of_dvd_mul_left this
  obtain ⟨sk, hsk⟩ := hdk
  have hqk : (q : ℤ) ^ k ≠ 0 := pow_ne_zero _ (by omega)
  have hcancel : stateS c Z (h + k) - u k = (p : ℤ) ^ k * sk := by
    apply mul_left_cancel₀ hqk
    rw [hvc, hsk]; ring
  have hlast := hrec (h + k) le_rfl
  have hdiv : (2 : ℤ) ^ a ∣ (p : ℤ) ^ (k + 1) * sk +
      ((p : ℤ) * u k + ((p : ℤ) - q) * rowR c e (h + k)) := by
    rw [← hq]
    refine ⟨stateS c Z (h + k + 1), ?_⟩
    have : stateS c Z (h + k) = u k + (p : ℤ) ^ k * sk := by linarith
    rw [hlast, this]; ring
  refine carry_valuation (b := b) (h := h) (k := k) (p := p) (Sh := stateS c Z h) ?_ ?_ ?_ hX hXb hba hdiv
  · exact odd_of_coprime ha (hqa ▸ hcop)
  · rw [hq] at hsk; rw [← pow_mul] at hsk; exact hsk.symm
  · rw [hq] at hpow; rw [← pow_mul] at hpow; exact hpow

/-! ### Real extension -/

/-- The weighted tail `(d/p) ∑_i f_i beta^i` with `d = p - q`, `beta = q/p`. -/
noncomputable def tailG (p q : ℕ) (f : ℕ → ℝ) : ℝ :=
  (((p : ℝ) - q) / p) * ∑' i : ℕ, f i * ((q : ℝ) / p) ^ i

theorem beta_pos {p q : ℕ} (hq : 2 ≤ q) (hqp : q < p) : 0 < (q : ℝ) / p := by
  have : (0 : ℝ) < q := by exact_mod_cast (by omega : 0 < q)
  have : (0 : ℝ) < p := by exact_mod_cast (by omega : 0 < p)
  positivity

theorem beta_lt_one {p q : ℕ} (hq : 2 ≤ q) (hqp : q < p) : (q : ℝ) / p < 1 := by
  have : (0 : ℝ) < p := by exact_mod_cast (by omega : 0 < p)
  rw [div_lt_one this]
  exact_mod_cast hqp

theorem rate_eq {p q : ℕ} (hq : 2 ≤ q) (hqp : q < p) :
    ((p : ℝ) - q) / p = 1 - (q : ℝ) / p := by
  have : (p : ℝ) ≠ 0 := by exact_mod_cast (by omega : p ≠ 0)
  field_simp

theorem tail_summable {p q : ℕ} (hq : 2 ≤ q) (hqp : q < p) {f : ℕ → ℝ} {M : ℝ}
    (hf : ∀ i, |f i| ≤ M) : Summable (fun i => f i * ((q : ℝ) / p) ^ i) := by
  refine Summable.of_norm_bounded
    ((summable_geometric_of_lt_one (beta_pos hq hqp).le (beta_lt_one hq hqp)).mul_left M)
    (fun i => ?_)
  rw [Real.norm_eq_abs, abs_mul, abs_of_pos (pow_pos (beta_pos hq hqp) i)]
  exact mul_le_mul_of_nonneg_right (hf i) (pow_pos (beta_pos hq hqp) i).le

theorem tailG_bound {p q : ℕ} (hq : 2 ≤ q) (hqp : q < p) {f : ℕ → ℝ} {M : ℝ}
    (hf : ∀ i, |f i| ≤ M) : |tailG p q f| ≤ M := by
  have h0 := beta_pos hq hqp
  have h1 := beta_lt_one hq hqp
  have hr := rate_eq hq hqp
  have hsum := (hasSum_geometric_of_lt_one h0.le h1).mul_left M
  have hb : ‖∑' i : ℕ, f i * ((q : ℝ) / p) ^ i‖ ≤ M * (1 - (q : ℝ) / p)⁻¹ := by
    refine tsum_of_norm_bounded hsum (fun i => ?_)
    rw [Real.norm_eq_abs, abs_mul, abs_of_pos (pow_pos h0 i)]
    exact mul_le_mul_of_nonneg_right (hf i) (pow_pos h0 i).le
  unfold tailG
  rw [abs_mul, hr, abs_of_pos (by linarith)]
  rw [Real.norm_eq_abs] at hb
  calc (1 - (q : ℝ) / p) * |∑' i : ℕ, f i * ((q : ℝ) / p) ^ i|
      ≤ (1 - (q : ℝ) / p) * (M * (1 - (q : ℝ) / p)⁻¹) :=
        mul_le_mul_of_nonneg_left hb (by linarith)
    _ = M := by field_simp [(by linarith : (1 - (q : ℝ) / p) ≠ 0)]

theorem tailG_succ {p q : ℕ} (hq : 2 ≤ q) (hqp : q < p) {f : ℕ → ℝ} {M : ℝ}
    (hf : ∀ i, |f i| ≤ M) :
    tailG p q f = ((p : ℝ) - q) / p * f 0 +
      (q : ℝ) / p * tailG p q (fun i => f (i + 1)) := by
  unfold tailG
  rw [(tail_summable hq hqp hf).tsum_eq_zero_add]
  have : ∀ i : ℕ, f (i + 1) * ((q : ℝ) / p) ^ (i + 1) =
      (q : ℝ) / p * (f (i + 1) * ((q : ℝ) / p) ^ i) := fun i => by ring
  simp_rw [this]
  rw [tsum_mul_left]
  simp
  ring

/-- `T_n = (d/p) ∑_i e_(n+i) beta^i`. -/
noncomputable def tailE (p q : ℕ) (e : ℕ → ℕ) (n : ℕ) : ℝ :=
  tailG p q (fun i => (e (n + i) : ℝ))

theorem abs_digit_le {e : ℕ → ℕ} (hbin : ∀ i, e i ≤ 1) (i : ℕ) : |(e i : ℝ)| ≤ 1 := by
  rw [abs_of_nonneg (Nat.cast_nonneg _)]
  exact_mod_cast hbin i

theorem tailE_nonneg {p q : ℕ} (hq : 2 ≤ q) (hqp : q < p) (e : ℕ → ℕ) (n : ℕ) :
    0 ≤ tailE p q e n := by
  have h0 := beta_pos hq hqp
  have hr := rate_eq hq hqp
  have h1 := beta_lt_one hq hqp
  unfold tailE tailG
  rw [hr]
  exact mul_nonneg (by linarith)
    (tsum_nonneg (fun i => mul_nonneg (Nat.cast_nonneg _) (pow_nonneg h0.le i)))

theorem tailE_le_one {p q : ℕ} (hq : 2 ≤ q) (hqp : q < p) {e : ℕ → ℕ}
    (hbin : ∀ i, e i ≤ 1) (n : ℕ) : tailE p q e n ≤ 1 :=
  (le_abs_self _).trans (tailG_bound hq hqp (fun i => abs_digit_le hbin (n + i)))

theorem tailE_succ {p q : ℕ} (hq : 2 ≤ q) (hqp : q < p) {e : ℕ → ℕ}
    (hbin : ∀ i, e i ≤ 1) (n : ℕ) :
    tailE p q e n = ((p : ℝ) - q) / p * (e n : ℝ) + (q : ℝ) / p * tailE p q e (n + 1) := by
  unfold tailE
  rw [tailG_succ hq hqp (fun i => abs_digit_le hbin (n + i))]
  simp only [add_zero]
  congr 3
  funext i
  rw [show n + (i + 1) = n + 1 + i by omega]

theorem xi_eq (p q : ℕ) (Z : ℕ → ℤ) (e : ℕ → ℕ) :
    xi p q Z e = (Z 0 : ℝ) + tailE p q e 0 := by
  unfold xi tailE tailG
  simp

theorem xi_bracket {p q : ℕ} (hq : 2 ≤ q) (hqp : q < p) {e : ℕ → ℕ}
    (hbin : ∀ i, e i ≤ 1) (Z : ℕ → ℤ) :
    (Z 0 : ℝ) ≤ xi p q Z e ∧ xi p q Z e ≤ (Z 0 : ℝ) + 1 := by
  rw [xi_eq]
  have := tailE_nonneg hq hqp e 0
  have := tailE_le_one hq hqp hbin 0
  constructor <;> linarith

theorem Z_eq {p q N : ℕ} (hq : 2 ≤ q) (hqp : q < p) {e : ℕ → ℕ}
    (hbin : ∀ i, e i ≤ 1) {Z : ℕ → ℤ} (hA : Admitted p q Z e N) :
    ∀ n, n ≤ N → (Z n : ℝ) = xi p q Z e * ((p : ℝ) / q) ^ n - tailE p q e n := by
  have hq0 : (q : ℝ) ≠ 0 := by exact_mod_cast (by omega : q ≠ 0)
  have hp0 : (p : ℝ) ≠ 0 := by exact_mod_cast (by omega : p ≠ 0)
  intro n
  induction n with
  | zero => intro _; simp [xi_eq]
  | succ m ih =>
    intro hm
    have IH := ih (by omega)
    have hrec : (q : ℝ) * Z (m + 1) = p * Z m + ((p : ℝ) - q) * e m := by
      exact_mod_cast hA.2 m (by omega)
    have hT := tailE_succ hq hqp hbin m
    have hT2 : (p : ℝ) * tailE p q e m =
        ((p : ℝ) - q) * e m + q * tailE p q e (m + 1) := by
      rw [hT]; field_simp
    have hX : (q : ℝ) * (xi p q Z e * ((p : ℝ) / q) ^ (m + 1)) =
        p * (xi p q Z e * ((p : ℝ) / q) ^ m) := by
      rw [pow_succ]; field_simp
    apply mul_left_cancel₀ hq0
    linear_combination hrec + p * IH - hT2 - hX

/-- `W_m = (d/p) ∑_i R_(m+i) beta^i`. -/
noncomputable def tailR {J : ℕ} (p q : ℕ) (c : Fin J → ℤ) (e : ℕ → ℕ) (m : ℕ) : ℝ :=
  tailG p q (fun i => (rowR c e (m + i) : ℝ))

theorem abs_rowR_le {J : ℕ} (c : Fin J → ℤ) {e : ℕ → ℕ} (hbin : ∀ i, e i ≤ 1)
    (i : ℕ) : |(rowR c e i : ℝ)| ≤ (delta c : ℝ) := by
  have hup : rowR c e i ≤ delta c := by
    calc rowR c e i
        ≤ ∑ j : Fin J, (if 0 < c j then c j else 0) := by
          refine Finset.sum_le_sum fun j _ => ?_
          have := hbin (i + j)
          rcases Nat.le_one_iff_eq_zero_or_eq_one.mp this with h0 | h1
          · simp only [h0]; split_ifs with hc <;> simp_all <;> omega
          · simp only [h1]; split_ifs with hc <;> simp_all
      _ = ∑ j ∈ Finset.univ.filter (fun j => 0 < c j), c j := by
          rw [Finset.sum_filter]
      _ ≤ delta c := le_max_left _ _
  have hlo : -delta c ≤ rowR c e i := by
    have : ∑ j : Fin J, (if c j < 0 then c j else 0) ≤ rowR c e i := by
      refine Finset.sum_le_sum fun j _ => ?_
      have := hbin (i + j)
      rcases Nat.le_one_iff_eq_zero_or_eq_one.mp this with h0 | h1
      · simp only [h0]; split_ifs with hc <;> simp_all <;> omega
      · simp only [h1]; split_ifs with hc <;> simp_all
    have h2 : ∑ j : Fin J, (if c j < 0 then c j else 0) =
        ∑ j ∈ Finset.univ.filter (fun j => c j < 0), c j := by
      rw [Finset.sum_filter]
    have h3 : -(∑ j ∈ Finset.univ.filter (fun j => c j < 0), c j) ≤ delta c :=
      le_max_right _ _
    linarith
  rw [abs_le]
  constructor
  · exact_mod_cast (by linarith : -delta c ≤ rowR c e i)
  · exact_mod_cast hup

theorem sum_tailE {p q J : ℕ} (hq : 2 ≤ q) (hqp : q < p) (c : Fin J → ℤ) {e : ℕ → ℕ}
    (hbin : ∀ i, e i ≤ 1) :
    ∑ j : Fin J, (c j : ℝ) * tailE p q e j = tailR p q c e 0 := by
  unfold tailE tailR tailG
  have hs : ∀ j : Fin J, Summable (fun i : ℕ => (e (j + i) : ℝ) * ((q : ℝ) / p) ^ i) :=
    fun j => tail_summable hq hqp (fun i => abs_digit_le hbin (j + i))
  calc ∑ j : Fin J, (c j : ℝ) * (((p : ℝ) - q) / p *
        ∑' i : ℕ, (e (j + i) : ℝ) * ((q : ℝ) / p) ^ i)
      = ((p : ℝ) - q) / p * ∑ j : Fin J, ∑' i : ℕ,
          (c j : ℝ) * ((e (j + i) : ℝ) * ((q : ℝ) / p) ^ i) := by
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun j _ => ?_
        rw [tsum_mul_left]; ring
    _ = ((p : ℝ) - q) / p * ∑' i : ℕ, ∑ j : Fin J,
          (c j : ℝ) * ((e (j + i) : ℝ) * ((q : ℝ) / p) ^ i) := by
        rw [Summable.tsum_finsetSum (fun j _ => (hs j).mul_left (c j : ℝ))]
    _ = ((p : ℝ) - q) / p * ∑' i : ℕ, (rowR c e (0 + i) : ℝ) * ((q : ℝ) / p) ^ i := by
        congr 1
        refine tsum_congr fun i => ?_
        unfold rowR
        push_cast
        rw [Finset.sum_mul]
        refine Finset.sum_congr rfl fun j _ => ?_
        rw [zero_add, add_comm i]; ring

theorem tailR_zero {p q J h : ℕ} (hq : 2 ≤ q) (hqp : q < p) (c : Fin J → ℤ)
    {e : ℕ → ℕ} (hbin : ∀ i, e i ≤ 1) (hR : ∀ i, i < h → rowR c e i = 0) :
    ∀ m, m ≤ h → tailR p q c e 0 = ((q : ℝ) / p) ^ m * tailR p q c e m := by
  intro m
  induction m with
  | zero => intro _; simp
  | succ m ih =>
    intro hm
    have h1 := ih (by omega)
    have h2 : tailR p q c e m = ((p : ℝ) - q) / p * (rowR c e m : ℝ) +
        (q : ℝ) / p * tailR p q c e (m + 1) := by
      unfold tailR
      rw [tailG_succ hq hqp (fun i => abs_rowR_le c hbin (m + i))]
      simp only [add_zero]
      congr 3
      funext i
      rw [show m + (i + 1) = m + 1 + i by omega]
    rw [h1, h2, hR m (by omega)]
    simp only [Int.cast_zero, mul_zero, zero_add]
    ring

theorem slab_error {p q J h : ℕ} (hq : 2 ≤ q) (hqp : q < p) (hh : 1 ≤ h)
    (c : Fin J → ℤ) {e : ℕ → ℕ} (hbin : ∀ i, e i ≤ 1) {Z : ℕ → ℤ}
    (hA : Admitted p q Z e (h + J - 1)) :
    (stateS c Z 0 : ℝ) - xi p q Z e * phi p q c = -tailR p q c e 0 := by
  rw [← sum_tailE hq hqp c hbin]
  unfold stateS phi
  push_cast
  rw [Finset.mul_sum, ← Finset.sum_sub_distrib, ← Finset.sum_neg_distrib]
  refine Finset.sum_congr rfl fun j _ => ?_
  have hj := j.2
  have := Z_eq hq hqp hbin hA j (by omega)
  rw [zero_add, this]
  ring

theorem slab_proof : slab := by
  intro p q hq hqp hcop h J hh hJ c e Z hbin hA hR
  have hrec : ∀ i, i < h → (q : ℤ) * stateS c Z (i + 1) = p * stateS c Z i := by
    intro i hi
    rw [stateS_succ hA (by omega), hR i hi]; ring
  have hpow := pow_stateS hrec
  have hcq : IsCoprime ((q : ℤ) ^ h) ((p : ℤ) ^ h) :=
    (Nat.isCoprime_iff_coprime.mpr hcop.symm).pow
  refine ⟨?_, ?_, xi_bracket hq hqp hbin Z⟩
  · exact hcq.dvd_of_dvd_mul_left ⟨_, hpow.symm⟩
  · rw [slab_error hq hqp hh c hbin hA, abs_neg, tailR_zero hq hqp c hbin hR h le_rfl,
      abs_mul, abs_of_pos (pow_pos (beta_pos hq hqp) h), mul_comm]
    exact mul_le_mul_of_nonneg_right
      (tailG_bound hq hqp (fun i => abs_rowR_le c hbin (h + i))) (pow_pos (beta_pos hq hqp) h).le

theorem claim : statement := ⟨slab_proof, carry_proof⟩

end Collatz.L11408
