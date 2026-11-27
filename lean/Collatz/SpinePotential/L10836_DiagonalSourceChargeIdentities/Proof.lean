/-
Collatz/SpinePotential/L10836_DiagonalSourceChargeIdentities/Proof.lean --
proof of claim L10836.

Wiki claim: wiki/theory/spine_potential/L10836_diagonal_source_charge_identities
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Explicit iterates: `lam_add` and `cf_succ` give `lambda_(tau_(g+1))^sigma =
  lambda_(tau_g)^sigma * r_sigma(R^g(m))`, so by `ee_eq` every `e_(K,g)` is
  the finite sum of point masses `c(m,g) 1_(R^g(m))` over `m` in `B_K`
  (`tsum_pm_mul`, `Hop_pm`); `EE_eq` makes `E_(K,g) = sum_m c(m,g)`.
* The identities: `identity_one` is the finite-boundary identity (3)
  (a telescoping sum over `g`), `identity_two` is the reindexing (6).
* Seed mass: the recursion `SS_rec` on multiples of 3 gives `sum_(N<=X)
  a^(v3 N) = O(X)` for `a = 2^p < 3`, hence `V_K = O(2^(-3K/4))` (`VV_le`).
* Positive-cycle occupation: `lam_return_le` (a return to `x` multiplies
  `lambda` by at most `3x/(3x+1)`), `visits_fin` and `visits_sampled` bound
  the sampled occupation of every endpoint `x`, and `core_occupation` pays
  the core `x < 2^H0` by `V_K` times a constant.
* First route: `main_bound` pairs the mass identity (`mass_identity`) with
  the core payment and the hypothesis on `delta` to bound every partial sum
  of `E_(K,g)` by a constant times `V_K` (`branch_one`).
* Second route: `partial_bound` is (7) from `identity_two`, and `EE_one_le`
  with `growth_eq` is (8); `branch_two` assembles the bound
  `O(2^(-eta K))`.
* L529: `summable_term_of_bound` turns the band bounds into finiteness of
  the diagonal sum of L10835 (`term`), and `L529_of_bound` applies
  `Collatz.L10835.claim`.
-/
import Collatz.SpinePotential.L10835_CompleteDiagonalGreenConsumer.Proof
import Collatz.SpinePotential.L10836_DiagonalSourceChargeIdentities.Statement

namespace Collatz.L10836

open Collatz.L10835

/-! ## Orbit bookkeeping -/

theorem lam_zero (m : ℕ) : lam 0 m = 1 := by
  simp [lam, oddCount]

theorem lam_pos (t m : ℕ) : 0 < lam t m := by
  unfold lam; positivity

theorem oddCount_add (a b m : ℕ) :
    oddCount (a + b) m = oddCount a m + oddCount b (collatzT^[a] m) := by
  induction b with
  | zero => simp [oddCount]
  | succ b ih =>
    rw [← add_assoc, oddCount_succ, oddCount_succ, ih,
      show collatzT^[b] (collatzT^[a] m) = collatzT^[a + b] m by
        rw [← Function.iterate_add_apply, add_comm]]
    ring

theorem lam_add (a b m : ℕ) :
    lam (a + b) m = lam a m * lam b (collatzT^[a] m) := by
  unfold lam
  rw [oddCount_add, pow_add, pow_add]
  field_simp

theorem oddCount_le (t m : ℕ) : oddCount t m ≤ t := by
  unfold oddCount
  calc _ ≤ (Finset.range t).card := Finset.card_filter_le _ _
    _ = t := Finset.card_range t

theorem lam_le_pow (t m : ℕ) : lam t m ≤ (3 / 2 : ℝ) ^ t := by
  unfold lam
  rw [div_pow, div_le_div_iff_of_pos_right (by positivity)]
  exact pow_le_pow_right₀ (by norm_num) (oddCount_le t m)

/-! ## The coefficients along windows -/

theorem ww_nonneg (m : ℕ) : 0 ≤ ww m := by
  unfold ww vv; positivity

/-- `c(m, g) = w(m) lambda_(tau_g(m))(m)^sigma`. -/
noncomputable def cf (m g : ℕ) : ℝ :=
  ww m * lam (tau m g) m ^ ((7 : ℝ) / 20)

theorem cf_nonneg (m g : ℕ) : 0 ≤ cf m g := by
  unfold cf
  exact mul_nonneg (ww_nonneg m) (Real.rpow_nonneg (lam_pos _ _).le _)

theorem cf_zero (m : ℕ) : cf m 0 = ww m := by
  simp [cf, tau, lam_zero]

theorem rr_nonneg (x : ℕ) : 0 ≤ rr x := by
  unfold rr; exact Real.rpow_nonneg (lam_pos _ _).le _

theorem cf_succ (m g : ℕ) : cf m (g + 1) = cf m g * rr (R^[g] m) := by
  unfold cf rr
  rw [tau_succ, lam_add, R_iter, Real.mul_rpow (lam_pos _ _).le (lam_pos _ _).le]
  ring

/-! ## Point-mass sums -/

theorem tsum_pm_mul {ι : Type} (s : Finset ι) (c : ι → ℝ) (p : ι → ℕ) (F : ℕ → ℝ) :
    ∑' x : ℕ, F x * (∑ i ∈ s, c i * if p i = x then (1 : ℝ) else 0) =
      ∑ i ∈ s, c i * F (p i) := by
  have h1 : ∀ x : ℕ, F x * (∑ i ∈ s, c i * if p i = x then (1 : ℝ) else 0) =
      ∑ i ∈ s, if p i = x then c i * F (p i) else 0 := by
    intro x
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    by_cases h : p i = x
    · subst h; simp; ring
    · simp [h]
  simp_rw [h1]
  rw [Summable.tsum_finsetSum]
  · refine Finset.sum_congr rfl fun i _ => ?_
    rw [tsum_eq_single (p i)]
    · simp
    · intro b hb; simp [Ne.symm hb]
  · intro i _
    refine summable_of_ne_finset_zero (s := {p i}) fun b hb => ?_
    simp at hb; simp [Ne.symm hb]

theorem Hop_pm {ι : Type} (s : Finset ι) (c : ι → ℝ) (p : ι → ℕ) (y : ℕ) :
    Hop (fun x => ∑ i ∈ s, c i * if p i = x then (1 : ℝ) else 0) y =
      ∑ i ∈ s, c i * if R (p i) = y then rr (p i) else 0 := by
  unfold Hop
  have h := tsum_pm_mul s c p (fun x => if R x = y then rr x else 0)
  rw [← h]
  refine tsum_congr fun x => ?_
  by_cases hx : R x = y <;> simp [hx]

theorem ee_eq (K g : ℕ) : ee K g = fun x => ∑ m ∈ band K,
    cf m g * if R^[g] m = x then (1 : ℝ) else 0 := by
  induction g with
  | zero =>
    funext x
    simp only [ee, seed, Function.iterate_zero_apply, cf_zero]
    by_cases hx : x ∈ band K
    · rw [Finset.sum_eq_single_of_mem x hx] <;> simp [hx]
      intro b _ hb; simp [hb]
    · simp only [hx, ↓reduceIte]
      symm
      refine Finset.sum_eq_zero fun m hm => ?_
      have : m ≠ x := fun h => hx (h ▸ hm)
      simp [this]
  | succ g ih =>
    funext y
    have : ee K (g + 1) = Hop (ee K g) := by
      unfold ee; rw [Function.iterate_succ_apply']
    rw [this, ih, Hop_pm]
    refine Finset.sum_congr rfl fun m _ => ?_
    rw [cf_succ, Function.iterate_succ_apply']
    by_cases h : R (R^[g] m) = y <;> simp [h]

theorem ee_nonneg (K g x : ℕ) : 0 ≤ ee K g x := by
  rw [ee_eq]
  refine Finset.sum_nonneg fun m _ => mul_nonneg (cf_nonneg m g) ?_
  split_ifs <;> norm_num

theorem EE_eq (K g : ℕ) : EE K g = ∑ m ∈ band K, cf m g := by
  unfold EE
  have h : ∀ x, |ee K g x| = 1 * ee K g x := fun x => by
    rw [abs_of_nonneg (ee_nonneg K g x), one_mul]
  simp_rw [h]
  rw [ee_eq]
  simp only
  rw [tsum_pm_mul (band K) (fun m => cf m g) (fun m => R^[g] m) (fun _ => 1)]
  simp

theorem EE_nonneg (K g : ℕ) : 0 ≤ EE K g := by
  rw [EE_eq]; exact Finset.sum_nonneg fun m _ => cf_nonneg m g

theorem VV_eq (K : ℕ) : VV K = ∑ m ∈ band K, ww m := by
  unfold VV; rw [EE_eq]; simp [cf_zero]

theorem VV_nonneg (K : ℕ) : 0 ≤ VV K := EE_nonneg K 0

/-! ## The exact finite-boundary identity -/

theorem AA_eq (K n : ℕ) : AA K n = fun x => ∑ gm ∈ Finset.range n ×ˢ band K,
    cf gm.2 gm.1 * if R^[gm.1] gm.2 = x then (1 : ℝ) else 0 := by
  funext x
  unfold AA
  rw [Finset.sum_product]
  refine Finset.sum_congr rfl fun g _ => ?_
  rw [ee_eq]

theorem sum_ee_succ (K n y : ℕ) :
    ∑ g ∈ Finset.range n, ee K (g + 1) y =
      ∑ g ∈ Finset.range n, ee K g y - ee K 0 y + ee K n y := by
  induction n with
  | zero => simp
  | succ n ih => rw [Finset.sum_range_succ, ih, Finset.sum_range_succ]; ring

theorem identity_one (K n : ℕ) :
    Hop (AA K n) = fun x => AA K n x - seed K x + ee K n x := by
  funext y
  have hA := AA_eq K n
  conv_lhs => rw [hA]
  rw [Hop_pm]
  have h : ∑ gm ∈ Finset.range n ×ˢ band K,
      cf gm.2 gm.1 * (if R (R^[gm.1] gm.2) = y then rr (R^[gm.1] gm.2) else 0) =
      ∑ g ∈ Finset.range n, ee K (g + 1) y := by
    rw [Finset.sum_product]
    refine Finset.sum_congr rfl fun g _ => ?_
    rw [ee_eq]
    refine Finset.sum_congr rfl fun m _ => ?_
    rw [cf_succ, Function.iterate_succ_apply']
    by_cases h : R (R^[g] m) = y <;> simp [h]
  rw [h, sum_ee_succ]
  have h0 : ee K 0 y = seed K y := by simp [ee]
  have hAy : AA K n y = ∑ g ∈ Finset.range n, ee K g y := rfl
  rw [h0, hAy]

/-! ## The two-window identity -/

theorem identity_two (K n : ℕ) :
    (1 - cc) * ∑ g ∈ Finset.range n, EE K g =
      EE K 0 + EE K 1 - EE K n - EE K (n + 1) + ∑ g ∈ Finset.range n, Del K g := by
  unfold Del
  rw [Finset.sum_sub_distrib, ← Finset.mul_sum]
  have : ∀ n : ℕ, ∑ g ∈ Finset.range n, EE K (g + 2) =
      ∑ g ∈ Finset.range n, EE K g - EE K 0 - EE K 1 + EE K n + EE K (n + 1) := by
    intro n
    induction n with
    | zero => simp; ring
    | succ n ih => rw [Finset.sum_range_succ, ih, Finset.sum_range_succ]; ring
  rw [this n]
  ring

/-! ## The constants -/

theorem phi_pos : 0 < phi := by
  unfold phi; positivity

theorem phi_lt_one : phi < 1 := by
  have h0 : (2 : ℝ) ^ (-((7 : ℝ) / 20)) < 0.79 := by
    refine lt_of_pow_lt_pow_left₀ 20 (by norm_num) ?_
    have : ((2 : ℝ) ^ (-((7 : ℝ) / 20))) ^ 20 = 1 / 128 := by
      rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
      norm_num
    rw [this]; norm_num
  have h1 : (3 / 2 : ℝ) ^ ((7 : ℝ) / 20) < 1.2 := by
    refine lt_of_pow_lt_pow_left₀ 20 (by norm_num) ?_
    have : ((3 / 2 : ℝ) ^ ((7 : ℝ) / 20)) ^ 20 = (3 / 2) ^ 7 := by
      rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
      norm_num
    rw [this]; norm_num
  unfold phi; linarith

theorem cc_pos : 0 < cc := by
  unfold cc; positivity

theorem cc_lt_one : cc < 1 := by
  unfold cc
  exact Real.rpow_lt_one (by norm_num) (by norm_num) (by norm_num)

theorem logb_nonneg' : 0 ≤ Real.logb 2 (3 / 2) :=
  Real.logb_nonneg (by norm_num) (by norm_num)

theorem logb_lt_one' : Real.logb 2 (3 / 2) < 1 := by
  rw [Real.logb_lt_iff_lt_rpow (by norm_num) (by norm_num)]
  norm_num

theorem eta_pos : 0 < eta := by
  unfold eta; linarith [logb_lt_one']

theorem eta_le : eta ≤ 3 / 4 := by
  unfold eta; linarith [logb_nonneg']

/-! ## The seed mass `V_K` -/

/-- `a = 2^p` with `p = 7/5`. -/
noncomputable def aa : ℝ := (2 : ℝ) ^ ((7 : ℝ) / 5)

theorem aa_one_le : 1 ≤ aa := Real.one_le_rpow (by norm_num) (by norm_num)

theorem aa_lt_three : aa < 3 := by
  refine lt_of_pow_lt_pow_left₀ 5 (by norm_num) ?_
  have : aa ^ 5 = 128 := by
    unfold aa
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
    norm_num
  rw [this]; norm_num

theorem ww_eq (m : ℕ) :
    ww m = aa ^ padicValNat 3 (m + 1) / ((m : ℝ) + 1) ^ ((7 : ℝ) / 4) := by
  unfold ww vv aa
  have h0 : (0 : ℝ) < (m : ℝ) + 1 := by positivity
  rw [Real.div_rpow (by positivity) (by positivity), ← Real.rpow_mul h0.le,
    ← Real.rpow_natCast, ← Real.rpow_natCast, ← Real.rpow_mul (by norm_num),
    ← Real.rpow_mul (by norm_num)]
  congr 2 <;> norm_num [mul_comm]

/-- `S(X) = sum_(N <= X) a^(v3(N))`. -/
noncomputable def SS (X : ℕ) : ℝ :=
  ∑ N ∈ Finset.Icc 1 X, aa ^ padicValNat 3 N

theorem SS_rec (X : ℕ) : SS X ≤ X + aa * SS (X / 3) := by
  classical
  unfold SS
  rw [← Finset.sum_filter_add_sum_filter_not (Finset.Icc 1 X) (fun N => 3 ∣ N)]
  have h1 : ∑ N ∈ (Finset.Icc 1 X).filter (fun N => ¬ 3 ∣ N), aa ^ padicValNat 3 N ≤ X := by
    have : ∀ N ∈ (Finset.Icc 1 X).filter (fun N => ¬ 3 ∣ N), aa ^ padicValNat 3 N = 1 := by
      intro N hN
      rw [Finset.mem_filter] at hN
      rw [padicValNat.eq_zero_of_not_dvd hN.2]; simp
    rw [Finset.sum_congr rfl this]
    simp only [Finset.sum_const, nsmul_eq_mul, mul_one]
    have : ((Finset.Icc 1 X).filter (fun N => ¬ 3 ∣ N)).card ≤ X := by
      calc _ ≤ (Finset.Icc 1 X).card := Finset.card_filter_le _ _
        _ = X := by simp
    exact_mod_cast this
  have h2 : ∑ N ∈ (Finset.Icc 1 X).filter (fun N => 3 ∣ N), aa ^ padicValNat 3 N =
      aa * ∑ N ∈ Finset.Icc 1 (X / 3), aa ^ padicValNat 3 N := by
    have himg : (Finset.Icc 1 X).filter (fun N => 3 ∣ N) =
        (Finset.Icc 1 (X / 3)).image (fun N => 3 * N) := by
      ext N
      simp only [Finset.mem_filter, Finset.mem_Icc, Finset.mem_image]
      constructor
      · rintro ⟨⟨h1, h2⟩, k, rfl⟩
        exact ⟨k, ⟨by omega, by omega⟩, rfl⟩
      · rintro ⟨k, ⟨h1, h2⟩, rfl⟩
        exact ⟨⟨by omega, by omega⟩, k, rfl⟩
    rw [himg, Finset.sum_image (fun a _ b _ h => by simpa using h), Finset.mul_sum]
    refine Finset.sum_congr rfl fun N hN => ?_
    have hN0 : N ≠ 0 := by
      simp only [Finset.mem_Icc] at hN; omega
    have : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
    rw [padicValNat.mul (by norm_num) hN0, padicValNat_self, pow_add, pow_one, mul_comm]
  linarith

theorem SS_le (X : ℕ) : SS X ≤ 3 / (3 - aa) * X := by
  have h3 : 0 < 3 - aa := by linarith [aa_lt_three]
  induction X using Nat.strong_induction_on with
  | _ X ih =>
    rcases Nat.eq_zero_or_pos X with rfl | hX
    · simp [SS]
    · have h1 := SS_rec X
      have h2 := ih (X / 3) (by omega)
      have h4 : ((X / 3 : ℕ) : ℝ) ≤ (X : ℝ) / 3 := Nat.cast_div_le
      have h5 : 3 / (3 - aa) * ((X / 3 : ℕ) : ℝ) ≤ 3 / (3 - aa) * ((X : ℝ) / 3) :=
        mul_le_mul_of_nonneg_left h4 (by positivity)
      have h6 : (0 : ℝ) ≤ aa := by linarith [aa_one_le]
      have h7 : aa * SS (X / 3) ≤ aa * (3 / (3 - aa) * ((X : ℝ) / 3)) :=
        mul_le_mul_of_nonneg_left (h2.trans h5) h6
      have h8 : (X : ℝ) + aa * (3 / (3 - aa) * ((X : ℝ) / 3)) = 3 / (3 - aa) * X := by
        field_simp; ring
      linarith

theorem two_pow_div_rpow (K : ℕ) :
    (2 : ℝ) ^ K / ((2 : ℝ) ^ K) ^ ((7 : ℝ) / 4) = (2 : ℝ) ^ (-((3 : ℝ) / 4) * K) := by
  rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num), ← Real.rpow_sub (by norm_num)]
  congr 1; ring

theorem band_sum_le (K : ℕ) :
    ∑ m ∈ band K, aa ^ padicValNat 3 (m + 1) ≤ SS (2 ^ (K + 1)) := by
  have h : ∑ m ∈ band K, aa ^ padicValNat 3 (m + 1) =
      ∑ N ∈ (band K).image (fun m => m + 1), aa ^ padicValNat 3 N := by
    rw [Finset.sum_image (fun a _ b _ h => by simpa using h)]
  rw [h]
  unfold SS
  refine Finset.sum_le_sum_of_subset_of_nonneg ?_ (fun _ _ _ => by
    have := aa_one_le; positivity)
  intro N hN
  simp only [band, Finset.mem_image, Finset.mem_Ico, Finset.mem_Icc] at hN ⊢
  obtain ⟨m, ⟨h1, h2⟩, rfl⟩ := hN
  have : 1 ≤ 2 ^ K := Nat.one_le_two_pow
  omega

theorem VV_le (K : ℕ) :
    VV K ≤ 6 / (3 - aa) * (2 : ℝ) ^ (-((3 : ℝ) / 4) * K) := by
  have h3 : 0 < 3 - aa := by linarith [aa_lt_three]
  have hu : (0 : ℝ) < ((2 : ℝ) ^ K) ^ ((7 : ℝ) / 4) := by positivity
  have h1 : ∀ m ∈ band K, ww m ≤ aa ^ padicValNat 3 (m + 1) / ((2 : ℝ) ^ K) ^ ((7 : ℝ) / 4) := by
    intro m hm
    rw [ww_eq]
    have hm' : (2 : ℝ) ^ K ≤ (m : ℝ) + 1 := by
      simp only [band, Finset.mem_Ico] at hm
      have : 2 ^ K ≤ m + 1 := by omega
      exact_mod_cast this
    have h2 : ((2 : ℝ) ^ K) ^ ((7 : ℝ) / 4) ≤ ((m : ℝ) + 1) ^ ((7 : ℝ) / 4) :=
      Real.rpow_le_rpow (by positivity) hm' (by norm_num)
    have := aa_one_le
    exact div_le_div_of_nonneg_left (by positivity) hu h2
  rw [VV_eq]
  calc ∑ m ∈ band K, ww m
      ≤ ∑ m ∈ band K, aa ^ padicValNat 3 (m + 1) / ((2 : ℝ) ^ K) ^ ((7 : ℝ) / 4) :=
        Finset.sum_le_sum h1
    _ = (∑ m ∈ band K, aa ^ padicValNat 3 (m + 1)) / ((2 : ℝ) ^ K) ^ ((7 : ℝ) / 4) := by
        rw [Finset.sum_div]
    _ ≤ (3 / (3 - aa) * (2 ^ (K + 1) : ℕ)) / ((2 : ℝ) ^ K) ^ ((7 : ℝ) / 4) := by
        refine div_le_div_of_nonneg_right ?_ hu.le
        exact (band_sum_le K).trans (SS_le _)
    _ = 6 / (3 - aa) * ((2 : ℝ) ^ K / ((2 : ℝ) ^ K) ^ ((7 : ℝ) / 4)) := by
        push_cast; rw [pow_succ]; field_simp; norm_num
    _ = _ := by rw [two_pow_div_rpow]

/-! ## Returns to an endpoint -/

theorem carry_succ' (t m : ℕ) :
    carry (t + 1) m = carry t m *
      if collatzT^[t] m % 2 = 1 then 1 + 1 / (3 * ((collatzT^[t] m : ℕ) : ℝ)) else 1 := by
  unfold carry
  rw [Finset.prod_range_succ]

theorem carry_ge_one (t m : ℕ) : 1 ≤ carry t m := by
  induction t with
  | zero => simp [carry]
  | succ t ih =>
    rw [carry_succ']
    split_ifs
    · have h1 : (0 : ℝ) ≤ 1 / (3 * ((collatzT^[t] m : ℕ) : ℝ)) := by positivity
      nlinarith
    · linarith

theorem carry_mono (m : ℕ) : Monotone (fun t => carry t m) := by
  refine monotone_nat_of_le_succ fun t => ?_
  have h1 := carry_ge_one t m
  show carry t m ≤ carry (t + 1) m
  rw [carry_succ']
  split_ifs
  · have h2 : (0 : ℝ) ≤ 1 / (3 * ((collatzT^[t] m : ℕ) : ℝ)) := by positivity
    nlinarith
  · linarith

theorem mul_lam_le {m : ℕ} (hm : 1 ≤ m) (t : ℕ) :
    (m : ℝ) * lam t m ≤ (collatzT^[t] m : ℝ) := by
  have h := orbit_formula hm t
  have hc := carry_ge_one t m
  have h0 : 0 ≤ (m : ℝ) * lam t m := mul_nonneg (by positivity) (lam_pos t m).le
  rw [h]
  nlinarith

theorem lam_le_of_visit {m x t : ℕ} (hm : 1 ≤ m) (h : collatzT^[t] m = x) : lam t m ≤ x := by
  have h1 := mul_lam_le hm t
  rw [h] at h1
  have : (1 : ℝ) ≤ m := by exact_mod_cast hm
  nlinarith [lam_pos t m]

theorem collatzT_two_pow_succ_mul (a w : ℕ) : collatzT (2 ^ (a + 1) * w) = 2 ^ a * w := by
  have h : 2 ^ (a + 1) * w = 2 * (2 ^ a * w) := by ring
  rw [h, collatzT_of_even (by omega)]
  omega

theorem iter_two_pow_mul (k w i : ℕ) (hi : i ≤ k) :
    collatzT^[i] (2 ^ k * w) = 2 ^ (k - i) * w := by
  induction i with
  | zero => simp
  | succ i ih =>
    rw [Function.iterate_succ_apply', ih (by omega)]
    obtain ⟨a, ha⟩ : ∃ a, k - i = a + 1 := ⟨k - i - 1, by omega⟩
    rw [ha, collatzT_two_pow_succ_mul]
    congr 2
    omega

/-- A positive integer that returns to itself after `n ≥ 1` shortcut steps has
return coefficient at most `3x/(3x+1)`. -/
theorem lam_return_le {x n : ℕ} (hx : 1 ≤ x) (hn : 0 < n) (h : collatzT^[n] x = x) :
    lam n x ≤ 3 * (x : ℝ) / (3 * x + 1) := by
  obtain ⟨k, w, hw, hxw⟩ := Nat.exists_eq_two_pow_mul_odd (by omega : x ≠ 0)
  have hwpos : 0 < w := hw.pos
  have hkn : k < n := by
    by_contra hcon
    have h1 := iter_two_pow_mul k w n (by omega)
    rw [← hxw, h] at h1
    have h2 : 2 ^ (k - n) * w = 2 ^ k * w := by rw [← h1, hxw]
    have h3 : 2 ^ (k - n) = 2 ^ k := Nat.eq_of_mul_eq_mul_right hwpos h2
    have h4 : k - n = k := Nat.pow_right_injective (le_refl 2) h3
    omega
  have hz : collatzT^[k] x = w := by
    rw [hxw, iter_two_pow_mul k w k (le_refl k)]
    simp
  have hwx : w ≤ x := by rw [hxw]; exact Nat.le_mul_of_pos_left w (by positivity)
  have hwodd : collatzT^[k] x % 2 = 1 := by rw [hz]; exact Nat.odd_iff.mp hw
  have hcar : 1 + 1 / (3 * (x : ℝ)) ≤ carry n x := by
    have h1 : carry (k + 1) x ≤ carry n x := carry_mono x (by omega)
    refine le_trans ?_ h1
    rw [carry_succ']
    simp only [hwodd, ↓reduceIte]
    rw [hz]
    have h2 := carry_ge_one k x
    have h3 : 1 + 1 / (3 * (x : ℝ)) ≤ 1 + 1 / (3 * (w : ℝ)) := by
      have : (w : ℝ) ≤ x := by exact_mod_cast hwx
      have hw0 : (0 : ℝ) < w := by exact_mod_cast hwpos
      have : 1 / (3 * (x : ℝ)) ≤ 1 / (3 * (w : ℝ)) :=
        one_div_le_one_div_of_le (by positivity) (by linarith)
      linarith
    have h4 : (0 : ℝ) ≤ 1 + 1 / (3 * (x : ℝ)) := by positivity
    nlinarith
  have hid := orbit_formula hx n
  rw [h] at hid
  have hxr : (0 : ℝ) < x := by exact_mod_cast hx
  have hlc : lam n x * carry n x = 1 := by
    have : (x : ℝ) * (lam n x * carry n x) = x * 1 := by rw [mul_one]; linarith
    exact mul_left_cancel₀ hxr.ne' this
  have hcpos : 0 < carry n x := by linarith [carry_ge_one n x]
  have hlam : lam n x = 1 / carry n x := by field_simp; linarith
  rw [hlam]
  have : 1 / carry n x ≤ 1 / (1 + 1 / (3 * (x : ℝ))) :=
    one_div_le_one_div_of_le (by positivity) hcar
  refine le_trans this (le_of_eq ?_)
  field_simp

/-! ## Occupation at an endpoint -/

/-- The return ratio `((3x)/(3x+1))^sigma`. -/
noncomputable def theta (x : ℕ) : ℝ := (3 * (x : ℝ) / (3 * x + 1)) ^ ((7 : ℝ) / 20)

theorem theta_pos {x : ℕ} (hx : 1 ≤ x) : 0 < theta x := by
  unfold theta
  have : (0 : ℝ) < x := by exact_mod_cast hx
  positivity

theorem theta_lt_one {x : ℕ} (hx : 1 ≤ x) : theta x < 1 := by
  unfold theta
  have : (0 : ℝ) < x := by exact_mod_cast hx
  exact Real.rpow_lt_one (by positivity) (by rw [div_lt_one (by positivity)]; linarith)
    (by norm_num)

theorem lam_rpow_return {m x a t : ℕ} (hx : 1 ≤ x) (hat : a < t)
    (ha : collatzT^[a] m = x) (ht : collatzT^[t] m = x) :
    lam t m ^ ((7 : ℝ) / 20) ≤ lam a m ^ ((7 : ℝ) / 20) * theta x := by
  have h1 : collatzT^[t - a] x = x := by
    have := Function.iterate_add_apply collatzT (t - a) a m
    rw [Nat.sub_add_cancel hat.le, ht, ha] at this
    exact this.symm
  have h2 := lam_return_le hx (by omega : 0 < t - a) h1
  have h3 : lam t m = lam a m * lam (t - a) x := by
    conv_lhs => rw [← Nat.add_sub_cancel' hat.le, lam_add, ha]
  rw [h3, Real.mul_rpow (lam_pos _ _).le (lam_pos _ _).le]
  refine mul_le_mul_of_nonneg_left ?_ (Real.rpow_nonneg (lam_pos _ _).le _)
  exact Real.rpow_le_rpow (lam_pos _ _).le h2 (by norm_num)

theorem visits_fin {m x : ℕ} (hx : 1 ≤ x) (F : Finset ℕ) :
    (∀ t ∈ F, collatzT^[t] m = x) → ∀ B : ℝ, (∀ t ∈ F, lam t m ^ ((7 : ℝ) / 20) ≤ B) →
      ∑ t ∈ F, lam t m ^ ((7 : ℝ) / 20) ≤ B * ∑ j ∈ Finset.range F.card, theta x ^ j := by
  have hθ := theta_pos hx
  induction F using Finset.induction_on_min with
  | empty => intro _ B _; simp
  | insert a s hlt ih =>
    intro hF B hB
    have has : a ∉ s := fun h => lt_irrefl _ (hlt a h)
    rw [Finset.sum_insert has, Finset.card_insert_of_notMem has, Finset.sum_range_succ',
      mul_add, pow_zero, mul_one, add_comm]
    have ha : collatzT^[a] m = x := hF a (Finset.mem_insert_self _ _)
    have hs := ih (fun t ht => hF t (Finset.mem_insert_of_mem ht)) (theta x * B) (fun t ht => by
      have h1 := lam_rpow_return hx (hlt t ht) ha (hF t (Finset.mem_insert_of_mem ht))
      have h2 := hB a (Finset.mem_insert_self _ _)
      calc _ ≤ _ := h1
        _ ≤ B * theta x := mul_le_mul_of_nonneg_right h2 hθ.le
        _ = _ := mul_comm _ _)
    have h3 : ∑ j ∈ Finset.range s.card, theta x ^ (j + 1) =
        theta x * ∑ j ∈ Finset.range s.card, theta x ^ j := by
      rw [Finset.mul_sum]
      exact Finset.sum_congr rfl fun j _ => by ring
    have h4 : theta x * B * ∑ j ∈ Finset.range s.card, theta x ^ j =
        B * ∑ j ∈ Finset.range s.card, theta x ^ (j + 1) := by
      rw [h3]; ring
    have h5 := hB a (Finset.mem_insert_self _ _)
    rw [h4] at hs
    have h6 : (0 : ℝ) ≤ ∑ j ∈ Finset.range s.card, theta x ^ j := Finset.sum_nonneg
      fun j _ => pow_nonneg hθ.le j
    linarith

theorem geom_le {x : ℕ} (hx : 1 ≤ x) (N : ℕ) :
    ∑ j ∈ Finset.range N, theta x ^ j ≤ (1 - theta x)⁻¹ := by
  have h0 := theta_pos hx
  have h1 := theta_lt_one hx
  have h2 := mul_neg_geom_sum (theta x) N
  have h3 : 0 ≤ theta x ^ N := pow_nonneg h0.le N
  have h4 : 0 < 1 - theta x := by linarith
  calc ∑ j ∈ Finset.range N, theta x ^ j
      = (1 - theta x)⁻¹ * ((1 - theta x) * ∑ j ∈ Finset.range N, theta x ^ j) := by
        field_simp
    _ ≤ (1 - theta x)⁻¹ * 1 := by
        rw [h2]; exact mul_le_mul_of_nonneg_left (by linarith) (by positivity)
    _ = _ := mul_one _

/-- `sum_(g<n) [R^g m = x] lambda_(tau_g(m))^sigma <= x^sigma / (1 - theta_x)`. -/
theorem visits_sampled {m x : ℕ} (hm : 1 ≤ m) (hx : 1 ≤ x) (n : ℕ) :
    ∑ g ∈ Finset.range n, (if R^[g] m = x then lam (tau m g) m ^ ((7 : ℝ) / 20) else 0) ≤
      (x : ℝ) ^ ((7 : ℝ) / 20) * (1 - theta x)⁻¹ := by
  classical
  set F := (Finset.range n).filter (fun g => R^[g] m = x) with hF
  have h1 : ∑ g ∈ Finset.range n, (if R^[g] m = x then lam (tau m g) m ^ ((7 : ℝ) / 20) else 0) =
      ∑ t ∈ F.image (tau m), lam t m ^ ((7 : ℝ) / 20) := by
    rw [Finset.sum_image (fun a _ b _ h => (tau_strictMono m).injective h), hF,
      Finset.sum_filter]
  rw [h1]
  have hvis : ∀ t ∈ F.image (tau m), collatzT^[t] m = x := by
    intro t ht
    obtain ⟨g, hg, rfl⟩ := Finset.mem_image.mp ht
    rw [← R_iter]; exact (Finset.mem_filter.mp hg).2
  have h2 := visits_fin hx (F.image (tau m)) hvis ((x : ℝ) ^ ((7 : ℝ) / 20)) (fun t ht =>
    Real.rpow_le_rpow (lam_pos _ _).le (lam_le_of_visit hm (hvis t ht)) (by norm_num))
  refine h2.trans (mul_le_mul_of_nonneg_left (geom_le hx _) (by positivity))

/-! ## The finite-boundary balance -/

theorem R_iter_pos {m : ℕ} (hm : 1 ≤ m) (g : ℕ) : 1 ≤ R^[g] m := by
  rw [R_iter]; exact iter_pos hm _

theorem mass_identity (K n : ℕ) :
    ∑ m ∈ band K, ∑ g ∈ Finset.range n, cf m g * (1 - rr (R^[g] m)) = VV K - EE K n := by
  rw [VV_eq, EE_eq, ← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun m _ => ?_
  have : ∀ n : ℕ, ∑ g ∈ Finset.range n, cf m g * (1 - rr (R^[g] m)) = cf m 0 - cf m n := by
    intro n
    induction n with
    | zero => simp
    | succ n ih =>
      rw [Finset.sum_range_succ, ih, cf_succ]; ring
  rw [this, cf_zero]

theorem deltaS_eq (K H0 g : ℕ) :
    deltaS K H0 g = ∑ m ∈ band K, cf m g *
      (if 2 ^ H0 ≤ R^[g] m then rr (R^[g] m) - phi ^ ell (R^[g] m) else 0) := by
  unfold deltaS
  have h := tsum_pm_mul (band K) (fun m => cf m g) (fun m => R^[g] m)
    (fun x => if 2 ^ H0 ≤ x then rr x - phi ^ ell x else 0)
  have h2 : ∀ x : ℕ, (if 2 ^ H0 ≤ x then ee K g x * (rr x - phi ^ ell x) else 0) =
      (if 2 ^ H0 ≤ x then rr x - phi ^ ell x else 0) *
        ∑ m ∈ band K, cf m g * if R^[g] m = x then (1 : ℝ) else 0 := by
    intro x
    have := congrFun (ee_eq K g) x
    rw [← this]
    by_cases hx : 2 ^ H0 ≤ x <;> simp [hx, mul_comm]
  simp_rw [h2]
  rw [h]

theorem pair_ineq (c r q κ M : ℝ) (lt : Prop) [Decidable lt] (hc : 0 ≤ c)
    (h1 : lt → r - 1 ≤ M) (h2 : ¬ lt → q ≤ 1 - κ) :
    κ * (if lt then 0 else c) ≤
      c * (1 - r) + M * (if lt then c else 0) + (if lt then 0 else c * (r - q)) := by
  by_cases h : lt
  · simp only [h, ↓reduceIte]
    have := h1 h
    nlinarith
  · simp only [h, ↓reduceIte]
    have := h2 h
    nlinarith

/-- The constant of the core occupation bound. -/
noncomputable def UU (H0 : ℕ) : ℝ :=
  ∑ x ∈ Finset.Ico (1 : ℕ) (2 ^ H0), (x : ℝ) ^ ((7 : ℝ) / 20) * (1 - theta x)⁻¹

theorem core_occupation (K n H0 : ℕ) :
    ∑ m ∈ band K, ∑ g ∈ Finset.range n,
      (if R^[g] m < 2 ^ H0 then cf m g else 0) ≤ VV K * UU H0 := by
  rw [VV_eq, UU, Finset.sum_mul]
  refine Finset.sum_le_sum fun m hm => ?_
  have hm1 : 1 ≤ m := by
    simp only [band, Finset.mem_Ico] at hm
    have : 1 ≤ 2 ^ K := Nat.one_le_two_pow
    omega
  have h1 : ∀ g, (if R^[g] m < 2 ^ H0 then cf m g else 0) =
      ∑ x ∈ Finset.Ico 1 (2 ^ H0), ww m * (if R^[g] m = x then lam (tau m g) m ^ ((7 : ℝ) / 20)
        else 0) := by
    intro g
    have hpos := R_iter_pos hm1 g
    by_cases h : R^[g] m < 2 ^ H0
    · simp only [h, ↓reduceIte]
      rw [Finset.sum_eq_single_of_mem (R^[g] m) (Finset.mem_Ico.mpr ⟨hpos, h⟩)]
      · simp [cf]
      · intro b _ hb; simp [Ne.symm hb]
    · simp only [h, ↓reduceIte]
      symm
      refine Finset.sum_eq_zero fun x hx => ?_
      have : R^[g] m ≠ x := by
        have := (Finset.mem_Ico.mp hx).2; omega
      simp [this]
  simp_rw [h1]
  rw [Finset.sum_comm, Finset.mul_sum]
  refine Finset.sum_le_sum fun x hx => ?_
  have hx1 : 1 ≤ x := (Finset.mem_Ico.mp hx).1
  rw [← Finset.mul_sum]
  have := visits_sampled hm1 hx1 n
  have hw := ww_nonneg m
  calc ww m * ∑ g ∈ Finset.range n, (if R^[g] m = x then lam (tau m g) m ^ ((7 : ℝ) / 20) else 0)
      ≤ ww m * ((x : ℝ) ^ ((7 : ℝ) / 20) * (1 - theta x)⁻¹) :=
        mul_le_mul_of_nonneg_left this hw
    _ = _ := by ring

/-! ## Core and tail -/

/-- `M = (3/2)^(sigma H0)`, the bound of `r_sigma` on the core. -/
noncomputable def MM (H0 : ℕ) : ℝ := ((3 / 2 : ℝ) ^ H0) ^ ((7 : ℝ) / 20)

/-- `kappa = 1 - phi^H0`. -/
noncomputable def kap (H0 : ℕ) : ℝ := 1 - phi ^ H0

theorem kap_pos {H0 : ℕ} (hH : 1 ≤ H0) : 0 < kap H0 := by
  unfold kap
  have := pow_lt_one₀ phi_pos.le phi_lt_one (by omega : H0 ≠ 0)
  linarith

theorem rr_le_MM {u H0 : ℕ} (hu : 1 ≤ u) (hlt : u < 2 ^ H0) : rr u ≤ MM H0 := by
  unfold rr MM
  have h1 : ell u ≤ H0 := by
    have : Nat.log 2 u < H0 := Nat.log_lt_of_lt_pow (by omega) hlt
    have h0 : 1 ≤ H0 := by
      by_contra h
      have : H0 = 0 := by omega
      subst this; simp at hlt; omega
    unfold ell; omega
  refine Real.rpow_le_rpow (lam_pos _ _).le ?_ (by norm_num)
  exact (lam_le_pow _ _).trans (pow_le_pow_right₀ (by norm_num) h1)

theorem phi_pow_le {u H0 : ℕ} (hu : 2 ^ H0 ≤ u) : phi ^ ell u ≤ phi ^ H0 := by
  have : H0 ≤ ell u := by
    have h := Nat.le_log_of_pow_le (by norm_num : 1 < 2) hu
    exact h.trans (le_max_right _ _)
  exact pow_le_pow_of_le_one phi_pos.le phi_lt_one.le this

theorem main_bound (K n H0 : ℕ) (hH : 1 ≤ H0) (C : ℝ)
    (hS : ∑ g ∈ Finset.range n, deltaS K H0 g ≤ C * VV K) :
    ∑ g ∈ Finset.range n, EE K g ≤
      (UU H0 + (1 + MM H0 * UU H0 + |C|) / kap H0) * VV K := by
  have hκ := kap_pos hH
  have hV := VV_nonneg K
  have hpos : ∀ m ∈ band K, 1 ≤ m := by
    intro m hm
    simp only [band, Finset.mem_Ico] at hm
    have : 1 ≤ 2 ^ K := Nat.one_le_two_pow
    omega
  have hEn := EE_nonneg K n
  -- the three pieces
  have T1 := mass_identity K n
  have T2 := core_occupation K n H0
  have T3 : ∑ g ∈ Finset.range n, deltaS K H0 g =
      ∑ m ∈ band K, ∑ g ∈ Finset.range n,
        (if R^[g] m < 2 ^ H0 then 0 else
          cf m g * (rr (R^[g] m) - phi ^ ell (R^[g] m))) := by
    rw [Finset.sum_congr rfl fun g _ => deltaS_eq K H0 g, Finset.sum_comm]
    refine Finset.sum_congr rfl fun m _ => Finset.sum_congr rfl fun g _ => ?_
    by_cases h : R^[g] m < 2 ^ H0
    · simp [h, not_le.mpr h]
    · simp [h, not_lt.mp h]
  -- pointwise inequality, summed
  have key : kap H0 * ∑ m ∈ band K, ∑ g ∈ Finset.range n,
      (if R^[g] m < 2 ^ H0 then 0 else cf m g) ≤
      ∑ m ∈ band K, ∑ g ∈ Finset.range n, cf m g * (1 - rr (R^[g] m)) +
      MM H0 * ∑ m ∈ band K, ∑ g ∈ Finset.range n, (if R^[g] m < 2 ^ H0 then cf m g else 0) +
      ∑ m ∈ band K, ∑ g ∈ Finset.range n,
        (if R^[g] m < 2 ^ H0 then 0 else
          cf m g * (rr (R^[g] m) - phi ^ ell (R^[g] m))) := by
    rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
    refine Finset.sum_le_sum fun m hm => ?_
    rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
    refine Finset.sum_le_sum fun g _ => ?_
    exact pair_ineq _ _ _ _ _ _ (cf_nonneg m g)
      (fun h => by
        have := rr_le_MM (R_iter_pos (hpos m hm) g) h
        linarith)
      (fun h => by
        have := phi_pow_le (not_lt.mp h)
        unfold kap; linarith)
  have split : ∑ m ∈ band K, ∑ g ∈ Finset.range n, cf m g =
      ∑ m ∈ band K, ∑ g ∈ Finset.range n, (if R^[g] m < 2 ^ H0 then cf m g else 0) +
      ∑ m ∈ band K, ∑ g ∈ Finset.range n, (if R^[g] m < 2 ^ H0 then 0 else cf m g) := by
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun m _ => ?_
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun g _ => ?_
    split_ifs <;> simp
  have hsum : ∑ g ∈ Finset.range n, EE K g = ∑ m ∈ band K, ∑ g ∈ Finset.range n, cf m g := by
    simp_rw [EE_eq]
    rw [Finset.sum_comm]
  have hMM : 0 ≤ MM H0 := by unfold MM; positivity
  have hC : C * VV K ≤ |C| * VV K := mul_le_mul_of_nonneg_right (le_abs_self C) hV
  set A2 := ∑ m ∈ band K, ∑ g ∈ Finset.range n, (if R^[g] m < 2 ^ H0 then cf m g else 0)
  set A3 := ∑ m ∈ band K, ∑ g ∈ Finset.range n, (if R^[g] m < 2 ^ H0 then 0 else cf m g)
  have hA3 : A3 ≤ (VV K + MM H0 * (VV K * UU H0) + |C| * VV K) / kap H0 := by
    rw [le_div_iff₀ hκ, mul_comm]
    have h5 : MM H0 * A2 ≤ MM H0 * (VV K * UU H0) := mul_le_mul_of_nonneg_left T2 hMM
    linarith
  rw [hsum, split]
  have : (VV K + MM H0 * (VV K * UU H0) + |C| * VV K) / kap H0 =
      (1 + MM H0 * UU H0 + |C|) / kap H0 * VV K := by ring
  rw [this] at hA3
  nlinarith

/-! ## From the band bounds to the diagonal sum -/

theorem sum_Ico_two_pow (F : ℕ → ℝ) (J : ℕ) :
    ∑ m ∈ Finset.Ico 1 (2 ^ J), F m = ∑ K ∈ Finset.range J, ∑ m ∈ band K, F m := by
  induction J with
  | zero => simp
  | succ J ih =>
    rw [← Finset.sum_Ico_consecutive F (m := 1) (n := 2 ^ J) (k := 2 ^ (J + 1))
      Nat.one_le_two_pow (Nat.pow_le_pow_right (by norm_num) (by omega)),
      ih, Finset.sum_range_succ]
    rfl

theorem term_eq (q : ℕ × ℕ) : term q = cf (q.1 + 1) q.2 := rfl

theorem summable_term_of_bound (C' ρ : ℝ) (hρ0 : 0 ≤ ρ) (hρ1 : ρ < 1)
    (h : ∀ K n : ℕ, ∑ g ∈ Finset.range n, EE K g ≤ C' * ρ ^ K) : Summable term := by
  have hC' : 0 ≤ C' := by
    have := h 0 0
    simpa using this
  refine summable_of_sum_le (c := C' * (1 - ρ)⁻¹) (fun q => by
    rw [term_eq]; exact cf_nonneg _ _) fun u => ?_
  -- a box containing `u`
  obtain ⟨J, n, hJ⟩ : ∃ J n : ℕ, ∀ q ∈ u, q.1 + 1 < 2 ^ J ∧ q.2 < n := by
    refine ⟨(u.sup fun q => q.1) + 1, (u.sup fun q => q.2) + 1, fun q hq => ⟨?_, ?_⟩⟩
    · have h1 : q.1 ≤ u.sup fun q => q.1 := Finset.le_sup (f := fun q => q.1) hq
      have h2 : (u.sup fun q => q.1) + 1 < 2 ^ ((u.sup fun q => q.1) + 1) :=
        Nat.lt_two_pow_self
      omega
    · have h1 : q.2 ≤ u.sup fun q => q.2 := Finset.le_sup (f := fun q => q.2) hq
      omega
  have hsub : u ⊆ Finset.range (2 ^ J - 1) ×ˢ Finset.range n := by
    intro q hq
    have := hJ q hq
    simp only [Finset.mem_product, Finset.mem_range]
    omega
  calc ∑ q ∈ u, term q
      ≤ ∑ q ∈ Finset.range (2 ^ J - 1) ×ˢ Finset.range n, term q :=
        Finset.sum_le_sum_of_subset_of_nonneg hsub (fun q _ _ => by
          rw [term_eq]; exact cf_nonneg _ _)
    _ = ∑ g ∈ Finset.range n, ∑ a ∈ Finset.range (2 ^ J - 1), cf (a + 1) g := by
        rw [Finset.sum_product_right]
        rfl
    _ = ∑ g ∈ Finset.range n, ∑ m ∈ Finset.Ico 1 (2 ^ J), cf m g := by
        refine Finset.sum_congr rfl fun g _ => ?_
        rw [Finset.sum_Ico_eq_sum_range]
        exact Finset.sum_congr rfl fun a _ => by rw [add_comm]
    _ = ∑ K ∈ Finset.range J, ∑ g ∈ Finset.range n, EE K g := by
        simp_rw [sum_Ico_two_pow (fun m => cf m _)]
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun K _ => ?_
        simp_rw [EE_eq]
    _ ≤ ∑ K ∈ Finset.range J, C' * ρ ^ K := Finset.sum_le_sum fun K _ => h K n
    _ = C' * ∑ K ∈ Finset.range J, ρ ^ K := by rw [Finset.mul_sum]
    _ ≤ C' * (1 - ρ)⁻¹ := by
        refine mul_le_mul_of_nonneg_left ?_ hC'
        have h2 := mul_neg_geom_sum ρ J
        have h3 : 0 ≤ ρ ^ J := pow_nonneg hρ0 J
        have h4 : 0 < 1 - ρ := by linarith
        calc ∑ K ∈ Finset.range J, ρ ^ K
            = (1 - ρ)⁻¹ * ((1 - ρ) * ∑ K ∈ Finset.range J, ρ ^ K) := by field_simp
          _ ≤ (1 - ρ)⁻¹ * 1 := by
              rw [h2]; exact mul_le_mul_of_nonneg_left (by linarith) (by positivity)
          _ = _ := mul_one _

theorem L529_of_bound (C' ρ : ℝ) (hρ0 : 0 ≤ ρ) (hρ1 : ρ < 1)
    (h : ∀ K n : ℕ, ∑ g ∈ Finset.range n, EE K g ≤ C' * ρ ^ K) : Collatz.L529.statement := by
  have hs := summable_term_of_bound C' ρ hρ0 hρ1 h
  exact fun n hn => ((Collatz.L10835.claim).1 hs).2 n hn

/-! ## The conclusions -/

theorem conclude (e : ℝ) (he : 0 < e) (C' : ℝ)
    (h : ∀ K n : ℕ, ∑ g ∈ Finset.range n, EE K g ≤ C' * (2 : ℝ) ^ (-e * K)) :
    (∃ C'' : ℝ, ∀ K : ℕ, Summable (EE K) ∧ DD K ≤ C'' * (2 : ℝ) ^ (-e * K)) ∧
      Collatz.L529.statement := by
  refine ⟨⟨C', fun K => ⟨summable_of_sum_range_le (fun n => EE_nonneg K n) (h K), ?_⟩⟩, ?_⟩
  · exact Real.tsum_le_of_sum_range_le (fun n => EE_nonneg K n) (h K)
  · have hρ : ((2 : ℝ) ^ (-e)) < 1 := Real.rpow_lt_one_of_one_lt_of_neg (by norm_num) (by linarith)
    refine L529_of_bound C' ((2 : ℝ) ^ (-e)) (by positivity) hρ fun K n => ?_
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
    exact h K n

theorem UU_nonneg (H0 : ℕ) : 0 ≤ UU H0 := by
  unfold UU
  refine Finset.sum_nonneg fun x hx => ?_
  have hx1 : 1 ≤ x := (Finset.mem_Ico.mp hx).1
  have := theta_lt_one hx1
  have : 0 < (1 - theta x)⁻¹ := inv_pos.mpr (by linarith)
  positivity

theorem branch_one (H0 : ℕ) (C : ℝ) (hH : 1 ≤ H0)
    (h : ∀ K n : ℕ, ∑ g ∈ Finset.range n, deltaS K H0 g ≤ C * VV K) :
    (∃ C' : ℝ, ∀ K : ℕ, Summable (EE K) ∧
        DD K ≤ C' * (2 : ℝ) ^ (-((3 : ℝ) / 4) * K)) ∧
      Collatz.L529.statement := by
  have hκ := kap_pos hH
  have hMM : 0 ≤ MM H0 := by unfold MM; positivity
  have hKc : 0 ≤ UU H0 + (1 + MM H0 * UU H0 + |C|) / kap H0 := by
    have := UU_nonneg H0
    have : 0 ≤ (1 + MM H0 * UU H0 + |C|) / kap H0 := by positivity
    linarith
  refine conclude ((3 : ℝ) / 4) (by norm_num)
    ((UU H0 + (1 + MM H0 * UU H0 + |C|) / kap H0) * (6 / (3 - aa))) fun K n => ?_
  calc ∑ g ∈ Finset.range n, EE K g
      ≤ (UU H0 + (1 + MM H0 * UU H0 + |C|) / kap H0) * VV K := main_bound K n H0 hH C (h K n)
    _ ≤ (UU H0 + (1 + MM H0 * UU H0 + |C|) / kap H0) *
          (6 / (3 - aa) * (2 : ℝ) ^ (-((3 : ℝ) / 4) * K)) :=
        mul_le_mul_of_nonneg_left (VV_le K) hKc
    _ = _ := by ring

/-! ## The two-window route -/

theorem EE_one_le (K : ℕ) :
    EE K 1 ≤ ((3 / 2 : ℝ) ^ (K + 1)) ^ ((7 : ℝ) / 20) * VV K := by
  rw [EE_eq, VV_eq, Finset.mul_sum]
  refine Finset.sum_le_sum fun m hm => ?_
  have hm' : m < 2 ^ (K + 1) := (Finset.mem_Ico.mp hm).2
  have hm0 : m ≠ 0 := by
    have : 2 ^ K ≤ m := (Finset.mem_Ico.mp hm).1
    have : 1 ≤ 2 ^ K := Nat.one_le_two_pow
    omega
  have h1 : tau m 1 = ell m := by simp [tau]
  have h2 : ell m ≤ K + 1 := by
    have : Nat.log 2 m < K + 1 := Nat.log_lt_of_lt_pow hm0 hm'
    unfold ell; omega
  have h3 : lam (tau m 1) m ^ ((7 : ℝ) / 20) ≤ ((3 / 2 : ℝ) ^ (K + 1)) ^ ((7 : ℝ) / 20) := by
    rw [h1]
    exact Real.rpow_le_rpow (lam_pos _ _).le
      ((lam_le_pow _ _).trans (pow_le_pow_right₀ (by norm_num) h2)) (by norm_num)
  unfold cf
  calc ww m * lam (tau m 1) m ^ ((7 : ℝ) / 20)
      ≤ ww m * ((3 / 2 : ℝ) ^ (K + 1)) ^ ((7 : ℝ) / 20) :=
        mul_le_mul_of_nonneg_left h3 (ww_nonneg m)
    _ = _ := mul_comm _ _

theorem growth_eq (K : ℕ) :
    ((3 / 2 : ℝ) ^ (K + 1)) ^ ((7 : ℝ) / 20) * (2 : ℝ) ^ (-((3 : ℝ) / 4) * K) =
      (2 : ℝ) ^ ((7 : ℝ) / 20 * Real.logb 2 (3 / 2)) * (2 : ℝ) ^ (-eta * K) := by
  have h : (3 / 2 : ℝ) = (2 : ℝ) ^ (Real.logb 2 (3 / 2)) :=
    (Real.rpow_logb (by norm_num) (by norm_num) (by norm_num)).symm
  conv_lhs => rw [h]
  rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num), ← Real.rpow_mul (by norm_num),
    ← Real.rpow_add (by norm_num), ← Real.rpow_add (by norm_num)]
  congr 1
  unfold eta
  push_cast
  ring

theorem two_pow_mono {a b : ℝ} (h : a ≤ b) : (2 : ℝ) ^ a ≤ (2 : ℝ) ^ b :=
  Real.rpow_le_rpow_of_exponent_le (by norm_num) h

theorem partial_bound (C : ℝ) (K n : ℕ)
    (hQ : Summable (fun g => max (Del K g) 0) ∧ QQ K ≤ C * VV K) :
    (1 - cc) * ∑ g ∈ Finset.range n, EE K g ≤ (1 + |C|) * VV K + EE K 1 := by
  have h1 := identity_two K n
  have h2 : ∑ g ∈ Finset.range n, Del K g ≤ ∑ g ∈ Finset.range n, max (Del K g) 0 :=
    Finset.sum_le_sum fun g _ => le_max_left _ _
  have h3 : ∑ g ∈ Finset.range n, max (Del K g) 0 ≤ QQ K :=
    hQ.1.sum_le_tsum _ (fun g _ => le_max_right _ _)
  have h4 := hQ.2
  have h5 := EE_nonneg K n
  have h6 := EE_nonneg K (n + 1)
  have h7 : C * VV K ≤ |C| * VV K := mul_le_mul_of_nonneg_right (le_abs_self C) (VV_nonneg K)
  have h8 : EE K 0 = VV K := rfl
  rw [h1, h8]
  linarith

theorem branch_two (C : ℝ)
    (h : ∀ K : ℕ, Summable (fun g => max (Del K g) 0) ∧ QQ K ≤ C * VV K) :
    ((∃ C' : ℝ, ∀ K : ℕ, Summable (EE K) ∧
        DD K ≤ C' * (2 : ℝ) ^ (-eta * K)) ∧ 0 < eta) ∧
      Collatz.L529.statement := by
  have hc0 := cc_pos
  have hc1 := cc_lt_one
  have hv0 : 0 ≤ 6 / (3 - aa) := by
    have : 0 < 3 - aa := by linarith [aa_lt_three]
    positivity
  have hg : 0 ≤ (2 : ℝ) ^ ((7 : ℝ) / 20 * Real.logb 2 (3 / 2)) := by positivity
  obtain ⟨hC, hL⟩ := conclude eta eta_pos
    (((1 + |C|) * (6 / (3 - aa)) + 6 / (3 - aa) *
      (2 : ℝ) ^ ((7 : ℝ) / 20 * Real.logb 2 (3 / 2))) / (1 - cc)) fun K n => by
    have hp := partial_bound C K n (h K)
    have hV := VV_le K
    have hE1 := EE_one_le K
    have hV0 := VV_nonneg K
    have hmono : (2 : ℝ) ^ (-((3 : ℝ) / 4) * K) ≤ (2 : ℝ) ^ (-eta * K) :=
      two_pow_mono (by
        have := eta_le
        have : (0 : ℝ) ≤ K := Nat.cast_nonneg K
        nlinarith)
    have hG := growth_eq K
    have hE1' : EE K 1 ≤ 6 / (3 - aa) *
        ((2 : ℝ) ^ ((7 : ℝ) / 20 * Real.logb 2 (3 / 2)) * (2 : ℝ) ^ (-eta * K)) := by
      rw [← hG]
      calc EE K 1 ≤ ((3 / 2 : ℝ) ^ (K + 1)) ^ ((7 : ℝ) / 20) * VV K := hE1
        _ ≤ ((3 / 2 : ℝ) ^ (K + 1)) ^ ((7 : ℝ) / 20) *
            (6 / (3 - aa) * (2 : ℝ) ^ (-((3 : ℝ) / 4) * K)) :=
          mul_le_mul_of_nonneg_left hV (by positivity)
        _ = _ := by ring
    have hV' : VV K ≤ 6 / (3 - aa) * (2 : ℝ) ^ (-eta * K) :=
      hV.trans (mul_le_mul_of_nonneg_left hmono hv0)
    have hfin : (1 - cc) * ∑ g ∈ Finset.range n, EE K g ≤
        ((1 + |C|) * (6 / (3 - aa)) + 6 / (3 - aa) *
          (2 : ℝ) ^ ((7 : ℝ) / 20 * Real.logb 2 (3 / 2))) * (2 : ℝ) ^ (-eta * K) := by
      have : (1 + |C|) * VV K ≤ (1 + |C|) * (6 / (3 - aa) * (2 : ℝ) ^ (-eta * K)) :=
        mul_le_mul_of_nonneg_left hV' (by positivity)
      nlinarith
    rw [div_mul_eq_mul_div, le_div_iff₀ (by linarith)]
    linarith
  exact ⟨⟨hC, eta_pos⟩, hL⟩

/-! ## The statement -/

theorem claim : statement := by
  refine ⟨identity_one, phi_lt_one, ?_, identity_two, ?_⟩
  · intro H0 C hH h
    exact branch_one H0 C hH h
  · intro C h
    exact branch_two C h

end Collatz.L10836
