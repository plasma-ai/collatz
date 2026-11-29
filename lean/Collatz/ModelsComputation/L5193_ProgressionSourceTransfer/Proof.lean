/-
Collatz/ModelsComputation/L5193_ProgressionSourceTransfer/Proof.lean -- proof of
claim L5193.

Wiki claim: wiki/theory/models_computation/sparse_transport/L5193_progression_source_transfer
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Ancestor lift: for a positive tail of a class modulo `2^alpha 3^beta`, a base
  point `A` fixes the parity prefix of length `alpha`, so `T^alpha (A + 2^alpha s) =
  Z + 3^k s` (`carry_forward` of L5188); two generates the units modulo
  `3^(K+1)` (`two_pow_modEq_one`, by the lifting-the-exponent identity
  `v_3(4^m - 1) = 1 + v_3(m)`, then `units_cover`), which solves
  `2^g n = 1 + 3 (Z + 3^K t)` with `g` in an explicit window, and
  `ancestorLift_tail` assembles `y`, `d <= D`, `y + 1 <= C n` and the
  multiplicity bound.
* Superpositions: `comb w phi` is the pointwise sum `sum_x w x * phi x`; it is
  summable with `l1` norm at most `sum_x w x ||phi x||_1` and commutes with
  `pushL` (`comb_summable`, `comb_l1`, `pushL_comb`).
* The transfer: given a map `sigma` whose image paths merge with those of every
  state within `K` quotient steps and a pointwise comparison `r <= M a` of the
  reassigned source, the correction vectors of L5184 sum to a coboundary
  `G` with `c - r = (I - L) G`, and `transfer_abstract` gives
  `||w_N(c)||_2 <= M ||w_N(L^h a)||_2 + B` as in L5150
  (`occupation_telescope`, Minkowski, `occupation_le_add`).
* The progression of originals: a realization of L5188 gives a positive tail of a
  class modulo `2^(L+3q+r+1) 3` inside `originals p q r` (`tail_in_originals`);
  the state map is injective on originals (`burstAddr_inj_originals`); the
  injective unit `eta` of the canonical representatives (`eta_inj`, `eta_le`)
  is lifted by `ancestorLift_tail`, the lifts have bounded multiplicity and
  linear height, and `transfer_holds` applies `transfer_abstract`.
* The occupation criteria: `pushL^[t]` is the superposition of the path point
  masses (`iter_eq_comb`, `occupation_eq_comb`); a terminating path visits each
  state at most once (`iter_inj_of_term`), a non-terminating one gives
  diagonal energy `g^2 N` and either infinitely many states or an unbounded visit
  count (`not_sublinear_of_nonterm`, `not_totalInC0_of_nonterm`); if every
  state of the support terminates, a finite head plus a small tail give
  `sublinear_of_term` and `totalInC0_of_term`.
* Literal and quotient termination agree: the burst of an odd number is a literal
  stretch of its orbit (`T_iter_burst`, `burst_step`, `orbit_sample`), so
  `Q`-absorption of `pi n` is `ReachesOne n` (`reaches_of_quot`,
  `quot_of_reaches`); the ancestor lift reduces every positive integer to the
  progression (`allConverge_of_originals`), whence `equivalences_holds`.
-/
import Collatz.ModelsComputation.L5193_ProgressionSourceTransfer.Statement
import Mathlib
import Collatz.ModelsComputation.L5188_InjectiveShadowBoundary.Proof

namespace Collatz.L5193

open Collatz Collatz.L5150

/-! ## Units modulo powers of three -/

theorem val3_four_pow (m : ℕ) (hm : m ≠ 0) : padicValNat 3 (4 ^ m - 1) = 1 + padicValNat 3 m := by
  have : Fact (Nat.Prime 3) := ⟨by norm_num⟩
  have := padicValNat.pow_sub_pow (x := 4) (y := 1) (p := 3) (by decide) (by norm_num)
    (by norm_num) (by norm_num) hm
  simpa using this

theorem four_pow_modEq (m K : ℕ) : 4 ^ m ≡ 1 [MOD 3 ^ (K + 1)] ↔ 3 ^ K ∣ m := by
  rcases Nat.eq_zero_or_pos m with rfl | hm
  · simp only [pow_zero, Nat.ModEq.refl, dvd_zero]
  have h1 : 1 ≤ 4 ^ m := Nat.one_le_pow _ _ (by norm_num)
  have hne : 4 ^ m - 1 ≠ 0 := by
    have : 4 ^ 1 ≤ 4 ^ m := Nat.pow_le_pow_right (by norm_num) hm
    omega
  rw [Nat.ModEq.comm, Nat.modEq_iff_dvd' h1,
    padicValNat_dvd_iff_le (p := 3) hne, val3_four_pow m hm.ne']
  rw [padicValNat_dvd_iff_le (p := 3) hm.ne']
  omega

theorem two_pow_modEq_one (K k : ℕ) : 2 ^ k ≡ 1 [MOD 3 ^ (K + 1)] ↔ 2 * 3 ^ K ∣ k := by
  constructor
  · intro h
    have h3 : 2 ^ k ≡ 1 [MOD 3] := h.of_dvd (by
      rw [pow_succ]; exact Dvd.intro_left _ rfl)
    have hev : k % 2 = 0 := by
      by_contra hk
      have hk1 : k % 2 = 1 := by omega
      have : 2 ^ k % 3 = 2 := by
        obtain ⟨j, hj⟩ : ∃ j, k = 2 * j + 1 := ⟨k / 2, by omega⟩
        rw [hj, pow_succ, pow_mul, Nat.mul_mod, Nat.pow_mod]; norm_num
      unfold Nat.ModEq at h3
      omega
    obtain ⟨m, rfl⟩ : ∃ m, k = 2 * m := ⟨k / 2, by omega⟩
    have : 4 ^ m ≡ 1 [MOD 3 ^ (K + 1)] := by
      rw [show (4 : ℕ) = 2 ^ 2 by norm_num, ← pow_mul]; exact h
    exact mul_dvd_mul_left 2 ((four_pow_modEq m K).1 this)
  · rintro ⟨m, rfl⟩
    have := (four_pow_modEq (3 ^ K * m) K).2 (dvd_mul_right _ _)
    rwa [show (4 : ℕ) = 2 ^ 2 by norm_num, ← pow_mul, ← mul_assoc] at this



theorem units_cover (K n c h0 : ℕ) (hn : ¬ 3 ∣ n) (hc : ¬ 3 ∣ c) :
    ∃ g : ℕ, h0 < g ∧ g < h0 + 4 * 3 ^ K ∧ 2 ^ g * n ≡ c [MOD 3 ^ (K + 1)] := by
  have hcop : ∀ x : ℕ, ¬ 3 ∣ x → Nat.Coprime x (3 ^ (K + 1)) := fun x hx =>
    Nat.Coprime.pow_right _ ((Nat.Prime.coprime_iff_not_dvd Nat.prime_three).2 hx).symm
  have h2 : Nat.Coprime 2 (3 ^ (K + 1)) := hcop 2 (by omega)
  set u : (ZMod (3 ^ (K + 1)))ˣ := ZMod.unitOfCoprime 2 h2 with hu
  have hupow : ∀ k : ℕ, u ^ k = 1 ↔ 2 * 3 ^ K ∣ k := fun k => by
    rw [← two_pow_modEq_one K k, Units.ext_iff, Units.val_pow_eq_pow_val, hu,
      ZMod.coe_unitOfCoprime, Units.val_one, ← ZMod.natCast_eq_natCast_iff]
    push_cast; rfl
  obtain ⟨o, ho⟩ : ∃ o, o = 2 * 3 ^ K := ⟨_, rfl⟩
  have hord : orderOf u = o := by
    rw [ho]
    exact Nat.dvd_antisymm (orderOf_dvd_iff_pow_eq_one.2 ((hupow _).2 dvd_rfl))
      ((hupow _).1 (pow_orderOf_eq_one u))
  have hcard : Nat.card (ZMod (3 ^ (K + 1)))ˣ = o := by
    have : NeZero (3 ^ (K + 1)) := ⟨by positivity⟩
    rw [Nat.card_eq_fintype_card, ZMod.card_units_eq_totient,
      Nat.totient_prime_pow_succ Nat.prime_three, ho]
    ring
  have htop : Subgroup.zpowers u = ⊤ :=
    Subgroup.eq_top_of_card_eq _ (by rw [Nat.card_zpowers, hord, hcard])
  have hgen : ∀ w : (ZMod (3 ^ (K + 1)))ˣ, ∃ i : ℕ, u ^ i = w := fun w => by
    have : w ∈ Subgroup.zpowers u := by rw [htop]; trivial
    exact mem_powers_iff_mem_zpowers.2 this
  obtain ⟨i, hi⟩ := hgen ((ZMod.unitOfCoprime n (hcop n hn))⁻¹ * ZMod.unitOfCoprime c (hcop c hc))
  have hord0 : 0 < o := by rw [ho]; positivity
  have ho4 : o + o = 4 * 3 ^ K := by rw [ho]; ring
  refine ⟨i % o + o * (h0 / o + 1), ?_, ?_, ?_⟩
  · exact lt_of_lt_of_le (Nat.lt_mul_div_succ h0 hord0) (Nat.le_add_left _ _)
  · have h1 := Nat.mul_div_le h0 o
    have h3 := Nat.mod_lt i hord0
    rw [mul_add, mul_one]
    omega
  · have hg : u ^ (i % o + o * (h0 / o + 1)) = u ^ i := by
      have h1 : u ^ o = 1 := by simpa [hord] using pow_orderOf_eq_one u
      have h2 : u ^ (i % o) = u ^ i := by simpa [hord] using pow_mod_orderOf u i
      rw [pow_add u, pow_mul u, h1, one_pow, mul_one, h2]
    have key : ZMod.unitOfCoprime n (hcop n hn) * u ^ (i % o + o * (h0 / o + 1)) =
        ZMod.unitOfCoprime c (hcop c hc) := by
      rw [hg, hi, mul_inv_cancel_left]
    have key2 := congrArg Units.val key
    rw [Units.val_mul, Units.val_pow_eq_pow_val, hu, ZMod.coe_unitOfCoprime,
      ZMod.coe_unitOfCoprime, ZMod.coe_unitOfCoprime] at key2
    rw [← ZMod.natCast_eq_natCast_iff]
    push_cast
    rw [mul_comm]
    exact key2

/-! ## The ancestor lift -/

theorem T_iter_double (j m : ℕ) : collatzT^[j] (2 ^ j * m) = m := by
  induction j with
  | zero => simp
  | succ j ih =>
    rw [Function.iterate_succ_apply, show 2 ^ (j + 1) * m = 2 * (2 ^ j * m) by ring,
      collatzT_of_even (by omega), Nat.mul_div_cancel_left _ two_pos]
    exact ih

theorem T_odd_descent (g z n : ℕ) (hz : z % 2 = 1) (h : 3 * z + 1 = 2 ^ (g + 1) * n) :
    collatzT^[g + 1] z = n := by
  rw [Function.iterate_succ_apply, collatzT_of_odd hz]
  rw [h, show 2 ^ (g + 1) * n = 2 * (2 ^ g * n) by ring, Nat.mul_div_cancel_left _ two_pos]
  exact T_iter_double g n

theorem ancestorLift_tail (α β a N : ℕ) : ancestorLift (progressionTail α β a N) := by
  obtain ⟨M, hMdef⟩ : ∃ M, M = 2 ^ α * 3 ^ β := ⟨_, rfl⟩
  have hM : 0 < M := by rw [hMdef]; positivity
  obtain ⟨A, hAdef⟩ : ∃ A, A = a % M + M * (N + 1) := ⟨_, rfl⟩
  have hAmod : A % M = a % M := by
    rw [hAdef, Nat.add_mul_mod_self_left, Nat.mod_mod]
  have hAN : N + 1 ≤ A := by
    have : N + 1 ≤ M * (N + 1) := Nat.le_mul_of_pos_left _ hM
    omega
  obtain ⟨w, hw⟩ : ∃ w, w = L5184.parityWord A α := ⟨_, rfl⟩
  have hwlen : w.length = α := by rw [hw, L5184.parityWord_length]
  have hAw : L5184.parityWord A w.length = w := by rw [hwlen, hw]
  obtain ⟨Z, hZdef⟩ : ∃ Z, Z = collatzT^[α] A := ⟨_, rfl⟩
  have hZ : 2 ^ α * Z = 3 ^ (w.count true) * A + L5188.cB w := by
    have := L5188.carry_forward w A hAw
    rwa [hwlen, ← hZdef] at this
  obtain ⟨k, hk⟩ : ∃ k, k = w.count true := ⟨_, rfl⟩
  obtain ⟨K, hK⟩ : ∃ K, K = k + β := ⟨_, rfl⟩
  obtain ⟨h0, hh0⟩ : ∃ h0, h0 = Nat.log 2 (3 * Z + 1) + 1 := ⟨_, rfl⟩
  obtain ⟨D, hD⟩ : ∃ D, D = α + h0 + 4 * 3 ^ K := ⟨_, rfl⟩
  have key : ∀ n : ℕ, IsThreeUnit n → ∃ y, y ∈ progressionTail α β a N ∧
      ∃ d : ℕ, d ≤ D ∧ collatzT^[d] y = n ∧ y + 1 ≤ (A + 1 + 2 ^ D) * n := by
    intro n ⟨hn0, hn3⟩
    have hc3 : ¬ 3 ∣ 1 + 3 * Z := by omega
    obtain ⟨g, hgh, hgD, hg⟩ := units_cover K n (1 + 3 * Z) h0 hn3 hc3
    have hlog : 3 * Z + 1 < 2 ^ h0 := by
      rw [hh0]; exact Nat.lt_pow_succ_log_self (by norm_num) _
    have h2g : 2 ^ h0 ≤ 2 ^ g := Nat.pow_le_pow_right (by norm_num) hgh.le
    have hm : 3 * Z + 1 < 2 ^ g * n := by
      have : 2 ^ g ≤ 2 ^ g * n := Nat.le_mul_of_pos_right _ hn0
      omega
    obtain ⟨t, ht⟩ := (Nat.modEq_iff_dvd' (by omega : 1 + 3 * Z ≤ 2 ^ g * n)).1 hg.symm
    have hmt : 2 ^ g * n = 1 + 3 * Z + 3 ^ (K + 1) * t := by omega
    obtain ⟨g', rfl⟩ : ∃ g', g = g' + 1 := ⟨g - 1, by omega⟩
    have hev : (2 ^ (g' + 1) * n) % 2 = 0 := by
      rw [show 2 ^ (g' + 1) * n = 2 * (2 ^ g' * n) by ring]; omega
    have hzodd : (Z + 3 ^ K * t) % 2 = 1 := by
      have h3 : 3 ^ (K + 1) * t = 3 * (3 ^ K * t) := by ring
      omega
    have h3z : 3 * (Z + 3 ^ K * t) + 1 = 2 ^ (g' + 1) * n := by
      rw [hmt]; ring
    have hT : collatzT^[g' + 1] (Z + 3 ^ K * t) = n := T_odd_descent g' _ n hzodd h3z
    obtain ⟨s, hs⟩ : ∃ s, s = 3 ^ β * t := ⟨_, rfl⟩
    obtain ⟨y, hy⟩ : ∃ y, y = A + 2 ^ α * s := ⟨_, rfl⟩
    have hyw : L5184.parityWord y w.length = w := by
      rw [hwlen, hw, L5184.parityWord_eq_iff]
      rw [hy, Nat.add_mul_mod_self_left]
    have hy1 := L5188.carry_forward w y hyw
    rw [hwlen, ← hk] at hy1
    rw [← hk] at hZ
    have hTy : collatzT^[α] y = Z + 3 ^ K * t := by
      apply Nat.eq_of_mul_eq_mul_left (show 0 < 2 ^ α by positivity)
      rw [hy1, hy, hK, pow_add, hs]
      have : 3 ^ k * (A + 2 ^ α * (3 ^ β * t)) + L5188.cB w =
          (3 ^ k * A + L5188.cB w) + 2 ^ α * (3 ^ k * 3 ^ β * t) := by ring
      rw [this, ← hZ]; ring
    have hyM : y = A + M * t := by rw [hy, hs, hMdef]; ring
    refine ⟨y, ⟨by omega, by omega, ?_⟩, g' + 1 + α, by omega, ?_, ?_⟩
    · show y % (2 ^ α * 3 ^ β) = a % (2 ^ α * 3 ^ β)
      rw [← hMdef, hyM, Nat.add_mul_mod_self_left, hAmod]
    · rw [Function.iterate_add_apply, hTy, hT]
    · have hst : s ≤ 2 ^ (g' + 1) * n := by
        have h1 : 3 ^ (K + 1) * t ≤ 2 ^ (g' + 1) * n := by omega
        have h2 : s ≤ 3 ^ (K + 1) * t := by
          rw [hs]; exact Nat.mul_le_mul_right t (Nat.pow_le_pow_right (by norm_num) (by omega))
        omega
      have hpow : 2 ^ α * 2 ^ (g' + 1) ≤ 2 ^ D := by
        rw [← pow_add]; exact Nat.pow_le_pow_right (by norm_num) (by omega)
      have hy2 : y ≤ A + 2 ^ D * n := by
        calc y = A + 2 ^ α * s := hy
          _ ≤ A + 2 ^ α * (2 ^ (g' + 1) * n) := by gcongr
          _ = A + (2 ^ α * 2 ^ (g' + 1)) * n := by ring
          _ ≤ A + 2 ^ D * n := by gcongr
      calc y + 1 ≤ A + 1 + 2 ^ D * n := by omega
        _ ≤ (A + 1) * n + 2 ^ D * n := by
          have : A + 1 ≤ (A + 1) * n := Nat.le_mul_of_pos_right _ hn0
          omega
        _ = (A + 1 + 2 ^ D) * n := by ring
  have hex : ∀ n : ℕ, ∃ y : ℕ, IsThreeUnit n → (y ∈ progressionTail α β a N ∧
      ∃ d : ℕ, d ≤ D ∧ collatzT^[d] y = n ∧ y + 1 ≤ (A + 1 + 2 ^ D) * n) := by
    intro n
    by_cases h : IsThreeUnit n
    · obtain ⟨y, hy⟩ := key n h
      exact ⟨y, fun _ => hy⟩
    · exact ⟨0, fun h' => absurd h' h⟩
  choose lift hlift using hex
  refine ⟨D, A + 1 + 2 ^ D, lift, hlift, fun y => ?_⟩
  have hsub : {n : ℕ | IsThreeUnit n ∧ lift n = y} ⊆
      ↑((Finset.range (D + 1)).image fun d => collatzT^[d] y) := by
    intro n ⟨hn, hly⟩
    obtain ⟨-, d, hd, hdn, -⟩ := hlift n hn
    rw [hly] at hdn
    simp only [Finset.coe_image, Finset.coe_range, Set.mem_image, Set.mem_Iio]
    exact ⟨d, by omega, hdn⟩
  calc {n : ℕ | IsThreeUnit n ∧ lift n = y}.encard
      ≤ (↑((Finset.range (D + 1)).image fun d => collatzT^[d] y) : Set ℕ).encard :=
        Set.encard_le_encard hsub
    _ = (((Finset.range (D + 1)).image fun d => collatzT^[d] y).card : ℕ∞) :=
        Set.encard_coe_eq_coe_finsetCard _
    _ ≤ ((D + 1 : ℕ) : ℕ∞) := by
        have := Finset.card_image_le (s := Finset.range (D + 1)) (f := fun d => collatzT^[d] y)
        rw [Finset.card_range] at this
        exact_mod_cast this

/-! ## Superpositions of vectors -/

/-- The superposition `y ↦ ∑' x, w x * φ x y`. -/
noncomputable def comb (w : State → ℝ) (φ : State → State → ℝ) : State → ℝ :=
  fun y => ∑' x, w x * φ x y

theorem l1norm_nonneg (g : State → ℝ) : 0 ≤ l1norm g :=
  tsum_nonneg (fun _ => abs_nonneg _)

theorem comb_prod_summable {w : State → ℝ} {φ : State → State → ℝ} (hw0 : ∀ x, 0 ≤ w x)
    (hφ : ∀ x, Summable (φ x)) (hs : Summable fun x => w x * l1norm (φ x)) :
    Summable fun p : State × State => w p.2 * φ p.2 p.1 := by
  have hs2 : Summable fun p : State × State => |w p.2 * φ p.2 p.1| := by
    rw [← (Equiv.prodComm State State).summable_iff]
    refine (summable_prod_of_nonneg (fun _ => abs_nonneg _)).2 ⟨fun x => ?_, ?_⟩
    · simp only [Equiv.prodComm_apply, Prod.fst_swap, Prod.snd_swap, abs_mul, abs_of_nonneg (hw0 _)]
      exact ((hφ x).abs).mul_left _
    · refine hs.congr (fun x => ?_)
      simp only [Equiv.prodComm_apply, Prod.fst_swap, Prod.snd_swap, abs_mul,
        abs_of_nonneg (hw0 _)]
      rw [tsum_mul_left]; rfl
  exact hs2.of_abs

theorem comb_summable {w : State → ℝ} {φ : State → State → ℝ} (hw0 : ∀ x, 0 ≤ w x)
    (hφ : ∀ x, Summable (φ x)) (hs : Summable fun x => w x * l1norm (φ x)) :
    Summable (comb w φ) :=
  (comb_prod_summable hw0 hφ hs).prod

theorem comb_l1 {w : State → ℝ} {φ : State → State → ℝ} (hw0 : ∀ x, 0 ≤ w x)
    (hφ : ∀ x, Summable (φ x)) (hs : Summable fun x => w x * l1norm (φ x)) :
    l1norm (comb w φ) ≤ ∑' x, w x * l1norm (φ x) := by
  have hP := comb_prod_summable hw0 hφ hs
  have hPa : Summable fun p : State × State => |w p.2 * φ p.2 p.1| := hP.abs
  have hPa' : Summable (Function.uncurry fun x y => |w x * φ x y|) :=
    (Equiv.summable_iff (Equiv.prodComm State State)).1 hPa
  unfold l1norm comb
  calc ∑' y, |∑' x, w x * φ x y| ≤ ∑' y, ∑' x, |w x * φ x y| :=
        Summable.tsum_le_tsum (fun y => by
          rw [← Real.norm_eq_abs]
          exact (norm_tsum_le_tsum_norm ((hPa.prod_factor y).congr fun _ => by simp)).trans
            (le_of_eq (by simp only [Real.norm_eq_abs])))
          hP.prod.abs hPa.prod
    _ = ∑' x, ∑' y, |w x * φ x y| := hPa'.tsum_comm
    _ = ∑' x, w x * ∑' y, |φ x y| := by
        congr 1; funext x
        rw [← tsum_mul_left]
        congr 1; funext y
        rw [abs_mul, abs_of_nonneg (hw0 x)]

theorem pushL_comb {w : State → ℝ} {φ : State → State → ℝ} (hw0 : ∀ x, 0 ≤ w x)
    (hφ : ∀ x, Summable (φ x)) (hs : Summable fun x => w x * l1norm (φ x)) :
    pushL (comb w φ) = comb w (fun x => pushL (φ x)) := by
  funext y
  have hP := comb_prod_summable hw0 hφ hs
  unfold pushL comb
  have h1 : ∀ z : State, (if burstSucc z.1 = y.1 then ∑' x, w x * φ x z else 0) =
      ∑' x, if burstSucc z.1 = y.1 then w x * φ x z else 0 := by
    intro z; split_ifs <;> simp
  simp_rw [h1]
  have hG : Summable (Function.uncurry fun (z : State) (x : State) =>
      if burstSucc z.1 = y.1 then w x * φ x z else 0) :=
    Summable.of_norm_bounded hP.norm (fun p => by
      simp only [Function.uncurry]; split_ifs <;> simp [abs_nonneg, mul_nonneg])
  rw [← hG.tsum_comm]
  congr 1; funext x
  rw [← tsum_mul_left]
  congr 1; funext z
  split_ifs <;> simp

theorem comb_apply_dl (cc : State → ℝ) (y : State) :
    comb cc (fun x => L5184.dl x.1) y = cc y := by
  unfold comb L5184.dl
  rw [tsum_eq_single y]
  · simp
  · intro x hx
    have : y.1 ≠ x.1 := fun h => hx (Subtype.ext h.symm)
    simp [this]

theorem l1norm_dl_le (c : ℕ × ℕ) : l1norm (L5184.dl c) ≤ 1 := by
  unfold l1norm
  have : ∀ y, |L5184.dl c y| = L5184.dl c y := fun y => abs_of_nonneg (L5184.dl_nonneg c y)
  simp only [this]
  exact L5184.dl_tsum_le c

theorem l1norm_eq_tsum {g : State → ℝ} (hg0 : 0 ≤ g) : l1norm g = ∑' x, g x := by
  unfold l1norm
  congr 1; funext x; exact abs_of_nonneg (hg0 x)

theorem l1norm_occupation_le {g : State → ℝ} (hg0 : 0 ≤ g) (hg : Summable g) (N : ℕ) :
    l1norm (occupation N g) ≤ N * l1norm g := by
  rw [l1norm_eq_tsum (occupation_nonneg hg0 N)]
  have : occupation N g = fun x => ∑ t ∈ Finset.range N, pushL^[t] g x :=
    funext (occupation_apply N g)
  rw [this, Summable.tsum_finsetSum (fun t _ => iter_summable hg t)]
  calc ∑ t ∈ Finset.range N, ∑' x, pushL^[t] g x ≤ ∑ t ∈ Finset.range N, l1norm g := by
        refine Finset.sum_le_sum (fun t _ => ?_)
        rw [← l1norm_eq_tsum (iter_nonneg hg0 t)]
        exact iter_l1 hg t
    _ = N * l1norm g := by simp

theorem occupation_le_add {a : State → ℝ} (ha0 : 0 ≤ a) (h N : ℕ) :
    occupation N a ≤ occupation h a + occupation N (pushL^[h] a) := by
  intro x
  rw [Pi.add_apply, occupation_apply, occupation_apply, occupation_apply]
  calc ∑ t ∈ Finset.range N, pushL^[t] a x
      ≤ ∑ t ∈ Finset.range (h + N), pushL^[t] a x :=
        Finset.sum_le_sum_of_subset_of_nonneg
          (Finset.range_subset_range.2 (Nat.le_add_left N h)) (fun t _ _ => iter_nonneg ha0 t x)
    _ = ∑ t ∈ Finset.range h, pushL^[t] a x + ∑ t ∈ Finset.range N, pushL^[t] (pushL^[h] a) x := by
        rw [Finset.sum_range_add]
        congr 1
        refine Finset.sum_congr rfl (fun t _ => ?_)
        rw [← Function.iterate_add_apply, add_comm]

theorem tsum_comb_sub {w : State → ℝ} {φ ψ : State → State → ℝ} (hw0 : ∀ x, 0 ≤ w x)
    (hφ : ∀ x, Summable (φ x)) (hs : Summable fun x => w x * l1norm (φ x))
    (hψ : ∀ x, Summable (ψ x)) (hs' : Summable fun x => w x * l1norm (ψ x)) (y : State) :
    ∑' x, w x * (φ x y - ψ x y) = comb w φ y - comb w ψ y := by
  simp_rw [mul_sub]
  exact Summable.tsum_sub ((comb_prod_summable hw0 hφ hs).prod_factor y)
    ((comb_prod_summable hw0 hψ hs').prod_factor y)

theorem transfer_abstract (cc a : State → ℝ) (hc0 : 0 ≤ cc) (hcs : Summable cc)
    (ha0 : 0 ≤ a) (has : Summable a) (h : ℕ) (σ : State → ℕ × ℕ)
    (hσ : ∀ x, L5184.Inv (σ x)) (K : ℕ)
    (hmerge : ∀ x : State, ∃ q1 q2 : ℕ, q1 + q2 ≤ K ∧
      burstSucc^[q1] x.1 = burstSucc^[q2] (σ x))
    (M : ℝ) (hM : 0 ≤ M)
    (hr : ∀ y, comb cc (fun x => L5184.dl (σ x)) y ≤ M * a y) :
    ∃ B : ℝ, 0 ≤ B ∧ ∀ N : ℕ, l2norm (occupation N cc) ≤
      M * l2norm (occupation N (pushL^[h] a)) + B := by
  choose q1 q2 hq hm using hmerge
  have hk : ∀ x : State, ∃ k : State → ℝ, Summable k ∧
      (∀ y, L5184.dl x.1 y - L5184.dl (σ x) y = k y - pushL k y) ∧ l1norm k ≤ K := fun x => by
    obtain ⟨k, h1, h2, h3⟩ := L5184.corr_exists (Or.inl ⟨x, rfl⟩) (hσ x) (hm x)
    exact ⟨k, h1, h2, h3.trans (by exact_mod_cast hq x)⟩
  choose k hks hkid hkl using hk
  have hs1 : Summable fun x => cc x * l1norm (k x) :=
    Summable.of_nonneg_of_le (fun x => mul_nonneg (hc0 x) (l1norm_nonneg _))
      (fun x => mul_le_mul_of_nonneg_left (hkl x) (hc0 x)) (hcs.mul_right (K : ℝ))
  have hs1' : Summable fun x => cc x * l1norm (pushL (k x)) :=
    Summable.of_nonneg_of_le (fun x => mul_nonneg (hc0 x) (l1norm_nonneg _))
      (fun x => mul_le_mul_of_nonneg_left ((pushL_summable (hks x)).2.trans (hkl x)) (hc0 x))
      (hcs.mul_right (K : ℝ))
  have hdls : ∀ x : State, Summable (L5184.dl x.1) := fun x => L5184.dl_summable _
  have hs0 : Summable fun x : State => cc x * l1norm (L5184.dl x.1) :=
    Summable.of_nonneg_of_le (fun x => mul_nonneg (hc0 x) (l1norm_nonneg _))
      (fun x => by simpa using mul_le_mul_of_nonneg_left (l1norm_dl_le x.1) (hc0 x)) hcs
  have hdls' : ∀ x : State, Summable (L5184.dl (σ x)) := fun x => L5184.dl_summable _
  have hs2 : Summable fun x : State => cc x * l1norm (L5184.dl (σ x)) :=
    Summable.of_nonneg_of_le (fun x => mul_nonneg (hc0 x) (l1norm_nonneg _))
      (fun x => by simpa using mul_le_mul_of_nonneg_left (l1norm_dl_le (σ x)) (hc0 x)) hcs
  set G : State → ℝ := comb cc k with hG
  set rr : State → ℝ := comb cc (fun x => L5184.dl (σ x)) with hrr
  have hGs : Summable G := comb_summable hc0 hks hs1
  have hrs : Summable rr := comb_summable hc0 hdls' hs2
  have hrr0 : 0 ≤ rr := fun y =>
    tsum_nonneg (fun x => mul_nonneg (hc0 x) (L5184.dl_nonneg _ y))
  have hpG : pushL G = comb cc (fun x => pushL (k x)) := pushL_comb hc0 hks hs1
  have hid : ∀ y, cc y - rr y = G y - pushL G y := fun y => by
    have e1 := tsum_comb_sub hc0 hks hs1 (fun x => (pushL_summable (hks x)).1) hs1' y
    have e2 := tsum_comb_sub hc0 hdls hs0 hdls' hs2 y
    rw [comb_apply_dl] at e2
    rw [hpG, ← e2, ← e1]
    congr 1; funext x
    rw [hkid x y]
  have hGl : l1norm G ≤ K * l1norm cc := by
    refine (comb_l1 hc0 hks hs1).trans ?_
    rw [l1norm_eq_tsum hc0, ← tsum_mul_left]
    refine Summable.tsum_le_tsum (fun x => ?_) hs1 (hcs.mul_left _)
    calc cc x * l1norm (k x) ≤ cc x * K := mul_le_mul_of_nonneg_left (hkl x) (hc0 x)
      _ = K * cc x := mul_comm _ _
  refine ⟨M * (h * l1norm a) + 2 * (K * l1norm cc), add_nonneg (mul_nonneg hM (mul_nonneg (Nat.cast_nonneg _) (l1norm_nonneg _)))
    (mul_nonneg two_pos.le (mul_nonneg (Nat.cast_nonneg _) (l1norm_nonneg _))), fun N => ?_⟩
  have hidf : cc - rr = G - pushL G := funext hid
  have hdiff : occupation N cc - occupation N rr = G - pushL^[N] G := by
    rw [← occupation_sub hcs hrs, hidf, occupation_telescope hGs]
  have hsplit : occupation N cc = occupation N rr + (G - pushL^[N] G) := by
    rw [← hdiff]; abel
  have hGN := iter_summable hGs N
  obtain ⟨hsE, hE⟩ := sq_summable (g := G - pushL^[N] G) (hGs.sub hGN)
  obtain ⟨hsr, -⟩ := sq_summable (occupation_summable hrs N)
  obtain ⟨hsa, -⟩ := sq_summable (occupation_summable has N)
  have hbs : Summable (pushL^[h] a) := iter_summable has h
  have hb0 : 0 ≤ pushL^[h] a := iter_nonneg ha0 h
  obtain ⟨hsb, -⟩ := sq_summable (occupation_summable hbs N)
  obtain ⟨hsh, hlh⟩ := sq_summable (occupation_summable has h)
  have hE1 : l1norm (G - pushL^[N] G) ≤ 2 * l1norm G := by
    have := L5184.l1norm_sub_le hGs hGN
    have := iter_l1 hGs N
    have h3 : l1norm (G - pushL^[N] G) = l1norm (G - pushL^[N] G) := rfl
    linarith
  -- `w_N(r) ≤ M w_N(a)`
  have hrM : l2norm (occupation N rr) ≤ M * l2norm (occupation N a) := by
    refine l2norm_le_mul hM (occupation_nonneg hrr0 N) (fun x => ?_) hsa
    have := occupation_mono hrs (has.mul_left M) hr N x
    rwa [show (fun y => M * a y) = M • a from rfl, occupation_smul] at this
  -- `w_N(a) ≤ w_h(a) + w_N(b)`
  have haN : l2norm (occupation N a) ≤ h * l1norm a + l2norm (occupation N (pushL^[h] a)) := by
    have hsum : Summable fun x => (occupation h a + occupation N (pushL^[h] a)) x ^ 2 :=
      (sq_summable ((occupation_summable has h).add (occupation_summable hbs N))).1
    have h1 : l2norm (occupation N a) ≤ l2norm (occupation h a + occupation N (pushL^[h] a)) := by
      have := l2norm_le_mul (g := occupation N a)
        (g' := occupation h a + occupation N (pushL^[h] a)) zero_le_one
        (occupation_nonneg ha0 N) (fun x => by
          rw [one_mul]; exact occupation_le_add ha0 h N x) hsum
      linarith
    refine h1.trans ?_
    refine (l2norm_add_le hsh hsb).trans ?_
    have := l1norm_occupation_le ha0 has h
    linarith
  rw [hsplit]
  calc l2norm (occupation N rr + (G - pushL^[N] G))
      ≤ l2norm (occupation N rr) + l2norm (G - pushL^[N] G) := l2norm_add_le hsr hsE
    _ ≤ M * l2norm (occupation N a) + 2 * l1norm G := by linarith
    _ ≤ M * (h * l1norm a + l2norm (occupation N (pushL^[h] a))) + 2 * (K * l1norm cc) := by
        have := mul_le_mul_of_nonneg_left haN hM
        linarith
    _ = M * l2norm (occupation N (pushL^[h] a)) + (M * (h * l1norm a) + 2 * (K * l1norm cc)) := by
        ring

/-! ## The progression of originals -/

theorem tail_in_originals (p q r : ℕ) (hp : 1 ≤ p) (hq : 1 ≤ q) (hr : r = 1 ∨ r = 2 ∨ r = 3) :
    ∃ a : ℕ, progressionTail (67 + 11 * p + 3 * q + r + 1) 1 a a ⊆ originals p q r := by
  obtain ⟨u0, n0, -, hP0, hE0⟩ := L5188.realization_holds p q r 0 hp hq hr
  have hr1 : 1 ≤ r := by omega
  have hn0 := L5188.exit_n_eq hP0 hE0
  have hN0 : L5188.N0 ≤ n0 := by
    obtain ⟨-, -, -, -, -, h, -⟩ := L5188.exit_core hP0 hE0; exact h
  have hcong := L5188.cong_of_exit hP0 hE0
  have hw := L5188.wordEq hP0 hE0
  refine ⟨n0, fun m ⟨hm0, hmn, hmod⟩ => ?_⟩
  have hdvd := (Nat.modEq_iff_dvd' hmn).1 hmod.symm
  obtain ⟨t, ht⟩ := hdvd
  have hmt : m = n0 + 2 ^ (67 + 11 * p + 3 * q + r + 1) * 3 ^ 1 * t := by omega
  -- the parameter `u_t`
  obtain ⟨u, hu⟩ : ∃ u, u = u0 + 2 * 3 ^ (44 + 7 * p + 1) * t := ⟨_, rfl⟩
  have hPu : L5188.Params p q r u := by
    obtain ⟨-, -, -, hu0, hu2⟩ := hP0
    have hu' : u = u0 + 2 * (3 ^ (44 + 7 * p + 1) * t) := by rw [hu]; ring
    refine ⟨hp, hq, hr, by omega, by omega⟩
  have hz0 := L5188.exitZ_add q r u0 hq hr1 hP0.2.2.2.1
  have hz := L5188.exitZ_add q r u hq hr1 hPu.2.2.2.1
  have hzu : L5188.exitZ q r u = L5188.exitZ q r u0 +
      2 ^ (3 * q + r + 1) * 3 ^ (44 + 7 * p + 1) * t := by
    have : L5188.exitZ q r u + 5 = L5188.exitZ q r u0 + 5 +
        2 ^ (3 * q + r + 1) * 3 ^ (44 + 7 * p + 1) * t := by
      rw [hz, hz0, hu]; ring
    omega
  have hsum : 3 ^ (44 + 7 * p) * m + L5188.carryB p = 2 ^ (67 + 11 * p) * L5188.exitZ q r u := by
    rw [hzu, mul_add, hw, hmt]; ring
  have hexN : L5188.exitN p q r u = m := by
    unfold L5188.exitN
    rw [← hsum, Nat.add_sub_cancel, Nat.mul_div_cancel_left _ (by positivity)]
  have hcong' : Nat.ModEq (3 ^ (44 + 7 * p + 1)) (u * 2 ^ (67 + 11 * p + 3 * q + r))
      (L5188.carryB p + 5 * 2 ^ (67 + 11 * p)) := by
    refine Nat.ModEq.trans ?_ hcong
    unfold Nat.ModEq
    rw [hu, add_mul, show 2 * 3 ^ (44 + 7 * p + 1) * t * 2 ^ (67 + 11 * p + 3 * q + r) =
      3 ^ (44 + 7 * p + 1) * (2 * t * 2 ^ (67 + 11 * p + 3 * q + r)) by ring,
      Nat.add_mul_mod_self_left]
  have hNm : L5188.N0 ≤ L5188.exitN p q r u := by rw [hexN]; omega
  have hE := L5188.exit_of_cong hPu hcong' hNm
  rw [hexN] at hE
  exact ⟨u, hPu, hE⟩

theorem originals_origin {n : ℕ} {p q r : ℕ} (hn : n ∈ originals p q r) :
    ∃ l, n = L5184.origin l := by
  obtain ⟨u, -, l, hl, -⟩ := hn
  exact ⟨l, hl⟩

theorem burstAddr_inj_originals {p q r p' q' r' : ℕ} {n n' : ℕ} (hn : n ∈ originals p q r)
    (hn' : n' ∈ originals p' q' r') (h : burstAddr n = burstAddr n') : n = n' := by
  obtain ⟨l, rfl⟩ := originals_origin hn
  obtain ⟨l', rfl⟩ := originals_origin hn'
  rw [L5184.burstAddr_origin, L5184.burstAddr_origin] at h
  have hv : L5184.vOf l = L5184.vOf l' := (Prod.mk.injEq _ _ _ _ ▸ h).2
  have : l = l' := by unfold L5184.vOf at hv; omega
  rw [this]

/-! ## The canonical representative and the injective three-unit map -/

/-- The canonical representative `H_x = 2^j v - 1` of a state `x = (j, v)`. -/
def Hrep (x : State) : ℕ :=
  2 ^ x.1.1 * x.1.2 - 1

theorem rho_pos (x : State) : 1 ≤ 2 ^ x.1.1 * x.1.2 :=
  Nat.mul_pos (by positivity) x.2.2.1

theorem Hrep_succ (x : State) : Hrep x + 1 = 2 ^ x.1.1 * x.1.2 := by
  have := rho_pos x
  unfold Hrep; omega

theorem rho_not3 (x : State) : ¬ 3 ∣ 2 ^ x.1.1 * x.1.2 := by
  intro h
  rcases (Nat.Prime.dvd_mul Nat.prime_three).1 h with h2 | h2
  · have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three h2
    omega
  · exact (L5150.coprime_six_iff.1 x.2.2.2.1).2 h2

theorem rho_ge3 (x : State) : 3 ≤ 2 ^ x.1.1 * x.1.2 := by
  obtain ⟨h1, h2, h3, h4⟩ := x.2
  have hj : 2 ≤ 2 ^ x.1.1 := by
    calc 2 = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ x.1.1 := Nat.pow_le_pow_right (by norm_num) h1
  by_contra hlt
  have hv : x.1.2 = 1 := by
    by_contra hv1
    have : 2 ≤ x.1.2 := by omega
    nlinarith
  have hj1 : x.1.1 = 1 := by
    by_contra hj1
    have : 4 ≤ 2 ^ x.1.1 := by
      calc 4 = 2 ^ 2 := by norm_num
        _ ≤ 2 ^ x.1.1 := Nat.pow_le_pow_right (by norm_num) (by omega)
    rw [hv] at hlt
    omega
  exact h4 (Prod.ext hj1 hv)

theorem Hrep_odd (x : State) : Hrep x % 2 = 1 := by
  have h := Hrep_succ x
  have : 2 ∣ 2 ^ x.1.1 * x.1.2 := Dvd.dvd.mul_right (dvd_pow_self 2 (by have := x.2.1; omega)) _
  omega

theorem Hrep_ge (x : State) : 2 ≤ Hrep x := by
  have := rho_ge3 x; have := Hrep_succ x; omega

theorem Hrep_mod3 (x : State) : Hrep x % 3 = 0 ∨ Hrep x % 3 = 1 := by
  have := rho_not3 x; have := Hrep_succ x; omega

theorem burstAddr_Hrep (x : State) : burstAddr (Hrep x) = x.1 := by
  rw [L5150.burstAddr_eq, Hrep_succ, show 2 ^ x.1.1 * x.1.2 = 2 ^ x.1.1 * 3 ^ 0 * x.1.2 by simp,
    L5150.addr_eq _ _ _ x.2.2.2.1]
  exact Prod.ext (by simp) rfl

theorem Hrep_inj {x x' : State} (h : Hrep x = Hrep x') : x = x' := by
  apply Subtype.ext
  rw [← burstAddr_Hrep x, ← burstAddr_Hrep x', h]

/-- The unit `η(H_x)`: `H_x` itself when prime to three, else one shortcut step. -/
def eta (x : State) : ℕ :=
  if 3 ∣ Hrep x then collatzT (Hrep x) else Hrep x

theorem eta_cases (x : State) :
    (3 ∣ Hrep x ∧ eta x = (3 * Hrep x + 1) / 2) ∨ (¬ 3 ∣ Hrep x ∧ eta x = Hrep x) := by
  unfold eta
  by_cases h : 3 ∣ Hrep x
  · left; refine ⟨h, ?_⟩; simp only [h, ↓reduceIte]; exact collatzT_of_odd (Hrep_odd x)
  · right; exact ⟨h, by simp only [h, ↓reduceIte]⟩

theorem eta_unit (x : State) : IsThreeUnit (eta x) := by
  have h2 := Hrep_ge x; have h1 := Hrep_odd x; have h3 := Hrep_mod3 x
  rcases eta_cases x with ⟨h, e⟩ | ⟨h, e⟩
  · exact ⟨by omega, by omega⟩
  · exact ⟨by omega, by omega⟩

theorem eta_inj : Function.Injective eta := by
  intro x x' hxx
  apply Hrep_inj
  have a1 := Hrep_odd x; have a2 := Hrep_odd x'
  have b1 := Hrep_mod3 x; have b2 := Hrep_mod3 x'
  rcases eta_cases x with ⟨h, e⟩ | ⟨h, e⟩ <;> rcases eta_cases x' with ⟨h', e'⟩ | ⟨h', e'⟩ <;>
    omega

theorem eta_le (x : State) : eta x ≤ 2 * (2 ^ x.1.1 * x.1.2) := by
  have := Hrep_succ x
  rcases eta_cases x with ⟨h, e⟩ | ⟨h, e⟩ <;> omega

theorem eta_iter (x : State) : ∃ t : ℕ, t ≤ 1 ∧ collatzT^[t] (Hrep x) = eta x := by
  unfold eta
  by_cases h : 3 ∣ Hrep x
  · exact ⟨1, le_rfl, by simp only [h, ↓reduceIte, Function.iterate_one]⟩
  · exact ⟨0, by omega, by simp only [h, ↓reduceIte, Function.iterate_zero, id]⟩

theorem qClock_le (x t : ℕ) : L5184.qClock x t ≤ t + 1 := by
  unfold L5184.qClock L5184.arrivals
  have : ((Finset.range t).filter fun i => collatzT^[i] x % 2 = 0 ∧
      collatzT^[i + 1] x % 2 = 1).card ≤ t := by
    calc _ ≤ (Finset.range t).card := Finset.card_filter_le _ _
      _ = t := Finset.card_range t
  split_ifs <;> omega

theorem merge_of_ancestor (x : State) {y d : ℕ} (hy : y % 2 = 1) (hd : collatzT^[d] y = eta x) :
    ∃ q1 q2 : ℕ, q1 ≤ 2 ∧ q2 ≤ d + 1 ∧ burstSucc^[q1] x.1 = burstSucc^[q2] (burstAddr y) := by
  obtain ⟨t, ht, hHt⟩ := eta_iter x
  refine ⟨L5184.qClock (Hrep x) t, L5184.qClock y d, ?_, qClock_le _ _, ?_⟩
  · have := qClock_le (Hrep x) t; omega
  · rw [← burstAddr_Hrep x, L5184.clockIsQ_holds _ _ (Hrep_odd x), L5184.clockIsQ_holds _ _ hy,
      hHt, hd]

theorem source_eq_origin (l : ℕ) (s : State) (hs : s.1 = burstAddr (L5184.origin l)) :
    source s = 1 / (4 * ((L5184.vOf l : ℝ)) ^ 2) := by
  rw [L5184.burstAddr_origin] at hs
  unfold source
  rw [hs]
  norm_num

theorem cSource_le (x : State) {l C : ℕ} {y : ℕ} (hy : y = L5184.origin l)
    (hC : y + 1 ≤ C * eta x) (s : State) (hs : s.1 = burstAddr y) :
    cSource x ≤ (C : ℝ) ^ 2 * source s := by
  subst hy
  rw [source_eq_origin l s hs]
  have h4 : L5184.origin l + 1 = 4 * L5184.vOf l := by
    rw [L5184.origin_eq_v]; have : 1 ≤ L5184.vOf l := by unfold L5184.vOf; omega
    omega
  have hη := eta_le x
  have hv : 2 * L5184.vOf l ≤ C * (2 ^ x.1.1 * x.1.2) := by
    have : C * eta x ≤ C * (2 * (2 ^ x.1.1 * x.1.2)) := Nat.mul_le_mul_left _ hη
    nlinarith
  have hv' : (2 : ℝ) * L5184.vOf l ≤ C * ((2 : ℝ) ^ x.1.1 * x.1.2) := by exact_mod_cast hv
  have hvpos : (0 : ℝ) < L5184.vOf l := by
    have : 1 ≤ L5184.vOf l := by unfold L5184.vOf; omega
    exact_mod_cast this
  have hρ : (0 : ℝ) < (2 : ℝ) ^ x.1.1 * x.1.2 := by
    have := rho_pos x
    have : (1 : ℝ) ≤ ((2 ^ x.1.1 * x.1.2 : ℕ) : ℝ) := by exact_mod_cast this
    push_cast at this; linarith
  unfold cSource
  rw [div_le_iff₀ (pow_pos hρ 2)]
  have h1 : (4 : ℝ) * (L5184.vOf l) ^ 2 ≤ ((C : ℝ) * ((2 : ℝ) ^ x.1.1 * x.1.2)) ^ 2 := by
    nlinarith
  have h2 : (C : ℝ) ^ 2 * (1 / (4 * (L5184.vOf l : ℝ) ^ 2)) * ((2 : ℝ) ^ x.1.1 * x.1.2) ^ 2 =
      ((C : ℝ) * ((2 : ℝ) ^ x.1.1 * x.1.2)) ^ 2 / (4 * (L5184.vOf l : ℝ) ^ 2) := by
    field_simp
  rw [h2, le_div_iff₀ (by positivity)]
  linarith

theorem cSource_nonneg (x : State) : 0 ≤ cSource x := by
  unfold cSource; positivity

theorem cSource_le_source (x : State) : cSource x ≤ source x := by
  unfold cSource source
  have hv : (1 : ℝ) ≤ x.1.2 := by exact_mod_cast x.2.2.1
  have hj : (1 : ℝ) ≤ 2 ^ x.1.1 := one_le_pow₀ (by norm_num)
  apply one_div_le_one_div_of_le (by positivity)
  calc (2 : ℝ) ^ x.1.1 * (x.1.2 : ℝ) ^ 2 = 1 * ((2 : ℝ) ^ x.1.1 * (x.1.2 : ℝ) ^ 2) := by ring
    _ ≤ 2 ^ x.1.1 * ((2 : ℝ) ^ x.1.1 * (x.1.2 : ℝ) ^ 2) := by gcongr
    _ = ((2 : ℝ) ^ x.1.1 * x.1.2) ^ 2 := by ring

theorem cSource_summable : Summable cSource :=
  Summable.of_nonneg_of_le cSource_nonneg cSource_le_source source_summable

theorem sourceP_nonneg (p q r : ℕ) : 0 ≤ sourceP p q r := fun x =>
  Set.indicator_nonneg (fun y _ => source_nonneg y) x

theorem sourceP_summable (p q r : ℕ) : Summable (sourceP p q r) :=
  source_summable.indicator _

theorem transfer_holds : transfer := by
  intro p q r hp hq hr
  obtain ⟨a, hsub⟩ := tail_in_originals p q r hp hq hr
  obtain ⟨D, C, lift, hlift, hmult⟩ := ancestorLift_tail (67 + 11 * p + 3 * q + r + 1) 1 a a
  have hlo : ∀ n, IsThreeUnit n → lift n ∈ originals p q r := fun n hn => hsub (hlift n hn).1
  have hodd : ∀ n, IsThreeUnit n → lift n % 2 = 1 := fun n hn => by
    obtain ⟨l, hl⟩ := originals_origin (hlo n hn)
    rw [hl]; exact L5184.origin_odd l
  have hM : (0 : ℝ) ≤ ((D : ℝ) + 1) * (C : ℝ) ^ 2 := by positivity
  have hr : ∀ y' : State, comb cSource (fun x => L5184.dl (burstAddr (lift (eta x)))) y' ≤
      (((D : ℝ) + 1) * (C : ℝ) ^ 2) * sourceP p q r y' := by
    intro y'
    by_cases hy' : y' ∈ sourceSet p q r
    · have hyS := hy'
      obtain ⟨n₀, hn₀, hb⟩ := hy'
      have hsP : sourceP p q r y' = source y' := Set.indicator_of_mem hyS _
      rw [hsP]
      set S : Set State := {x | burstAddr (lift (eta x)) = y'.1} with hS
      have hSenc : S.encard ≤ ((D + 1 : ℕ) : ℕ∞) := by
        rw [← eta_inj.encard_image]
        refine le_trans (Set.encard_le_encard ?_) (hmult n₀)
        rintro _ ⟨x, hx, rfl⟩
        refine ⟨eta_unit x, ?_⟩
        exact burstAddr_inj_originals (hlo _ (eta_unit x)) hn₀ (by rw [hx, hb])
      have hfin : S.Finite := Set.finite_of_encard_le_coe hSenc
      have hcard : hfin.toFinset.card ≤ D + 1 := by
        have := hfin.encard_eq_coe_toFinset_card
        rw [this] at hSenc
        exact_mod_cast hSenc
      have hterm : ∀ x : State, cSource x * L5184.dl (burstAddr (lift (eta x))) y' =
          if x ∈ S then cSource x else 0 := by
        intro x
        unfold L5184.dl
        by_cases hx : x ∈ S
        · have hx' : y'.1 = burstAddr (lift (eta x)) := hx.symm
          simp only [hx, hx', ↓reduceIte, mul_one]
        · have hne : ¬ y'.1 = burstAddr (lift (eta x)) := fun h => hx h.symm
          simp only [hx, hne, ↓reduceIte, mul_zero]
      unfold comb
      simp_rw [hterm]
      rw [tsum_eq_sum (s := hfin.toFinset) (fun x hx => by
        have : x ∉ S := fun h => hx (hfin.mem_toFinset.2 h)
        simp [this])]
      have hbound : ∀ x ∈ hfin.toFinset, (if x ∈ S then cSource x else 0) ≤
          (C : ℝ) ^ 2 * source y' := by
        intro x hx
        have hxS : x ∈ S := hfin.mem_toFinset.1 hx
        simp only [hxS, ↓reduceIte]
        obtain ⟨l, hl⟩ := originals_origin (hlo _ (eta_unit x))
        obtain ⟨-, d, hd, hT, hC⟩ := hlift (eta x) (eta_unit x)
        exact cSource_le x hl hC y' hxS.symm
      calc ∑ x ∈ hfin.toFinset, (if x ∈ S then cSource x else 0)
          ≤ ∑ x ∈ hfin.toFinset, (C : ℝ) ^ 2 * source y' := Finset.sum_le_sum hbound
        _ = hfin.toFinset.card * ((C : ℝ) ^ 2 * source y') := by simp
        _ ≤ ((D : ℝ) + 1) * ((C : ℝ) ^ 2 * source y') := by
            have : (hfin.toFinset.card : ℝ) ≤ (D : ℝ) + 1 := by exact_mod_cast hcard
            have h0 : 0 ≤ (C : ℝ) ^ 2 * source y' := mul_nonneg (by positivity) (source_nonneg y')
            exact mul_le_mul_of_nonneg_right this h0
        _ = ((D : ℝ) + 1) * (C : ℝ) ^ 2 * source y' := by ring
    · have hsP : sourceP p q r y' = 0 := Set.indicator_of_notMem hy' _
      rw [hsP, mul_zero]
      have : ∀ x : State, cSource x * L5184.dl (burstAddr (lift (eta x))) y' = 0 := by
        intro x
        unfold L5184.dl
        have hne : ¬ y'.1 = burstAddr (lift (eta x)) := fun h =>
          hy' ⟨lift (eta x), hlo _ (eta_unit x), h.symm⟩
        simp only [hne, ↓reduceIte, mul_zero]
      unfold comb
      simp_rw [this]
      simp

  obtain ⟨B, hB0, hB⟩ := transfer_abstract cSource (sourceP p q r) cSource_nonneg
    cSource_summable (sourceP_nonneg p q r) (sourceP_summable p q r) (19 + 2 * p + q)
    (fun x => burstAddr (lift (eta x)))
    (fun x => L5184.inv_burstAddr (hodd _ (eta_unit x))) (D + 3)
    (fun x => by
      obtain ⟨-, d, hd, hT, -⟩ := hlift (eta x) (eta_unit x)
      obtain ⟨q1, q2, h1, h2, h3⟩ := merge_of_ancestor x (hodd _ (eta_unit x)) hT
      exact ⟨q1, q2, by omega, h3⟩)
    (((D : ℝ) + 1) * (C : ℝ) ^ 2) hM hr
  exact ⟨_, B, hM, hB0, hB⟩

/-! ## Superposition of path occupations -/

theorem dl_summable_family (g : State → ℝ) (hg0 : 0 ≤ g) (hg : Summable g) (σ : State → ℕ × ℕ) :
    Summable fun x => g x * l1norm (L5184.dl (σ x)) :=
  Summable.of_nonneg_of_le (fun x => mul_nonneg (hg0 x) (l1norm_nonneg _))
    (fun x => by simpa using mul_le_mul_of_nonneg_left (l1norm_dl_le (σ x)) (hg0 x)) hg

theorem iter_eq_comb {g : State → ℝ} (hg0 : 0 ≤ g) (hg : Summable g) (t : ℕ) :
    pushL^[t] g = comb g (fun x => L5184.dl (burstSucc^[t] x.1)) := by
  induction t with
  | zero => funext y; exact (comb_apply_dl g y).symm
  | succ t ih =>
    rw [Function.iterate_succ_apply', ih,
      pushL_comb hg0 (fun x => L5184.dl_summable _)
        (dl_summable_family g hg0 hg (fun x => burstSucc^[t] x.1))]
    funext y
    unfold comb
    congr 1; funext x
    show g x * pushL (L5184.dl (burstSucc^[t] x.1)) y = g x * L5184.dl (burstSucc^[t + 1] x.1) y
    rw [L5184.pushL_dl (L5184.inv_iter (Or.inl ⟨x, rfl⟩) t), Function.iterate_succ_apply']

theorem occupation_eq_comb {g : State → ℝ} (hg0 : 0 ≤ g) (hg : Summable g) (N : ℕ) (y : State) :
    occupation N g y = ∑' x, g x * L5184.occ x.1 N y := by
  rw [occupation_apply]
  have h1 : ∀ t ∈ Finset.range N, pushL^[t] g y = ∑' x, g x * L5184.dl (burstSucc^[t] x.1) y :=
    fun t _ => by rw [iter_eq_comb hg0 hg t]; rfl
  rw [Finset.sum_congr rfl h1]
  have hsm : ∀ t ∈ Finset.range N, Summable fun x : State =>
      g x * L5184.dl (burstSucc^[t] x.1) y := fun t _ =>
    (comb_prod_summable hg0 (fun x => L5184.dl_summable (burstSucc^[t] x.1))
      (dl_summable_family g hg0 hg (fun x => burstSucc^[t] x.1))).prod_factor y
  rw [← Summable.tsum_finsetSum hsm]
  congr 1; funext x
  unfold L5184.occ
  rw [Finset.mul_sum]

/-! ## Terminating states -/

/-- The path of `x` reaches the absorbing point. -/
def Term (x : State) : Prop :=
  ∃ t : ℕ, burstSucc^[t] x.1 = (1, 1)

theorem iter_fixed_o (t : ℕ) : burstSucc^[t] (1, 1) = (1, 1) :=
  Function.iterate_fixed L5150.burstSucc_origin t

theorem iter_stable {c : ℕ × ℕ} {t : ℕ} (h : burstSucc^[t] c = (1, 1)) :
    ∀ s, t ≤ s → burstSucc^[s] c = (1, 1) := by
  intro s hs
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le hs
  rw [add_comm, Function.iterate_add_apply, h, iter_fixed_o]

theorem iter_periodic {c : ℕ × ℕ} {n p : ℕ} (h : burstSucc^[n + p] c = burstSucc^[n] c) :
    ∀ k, burstSucc^[n + k * p] c = burstSucc^[n] c := by
  intro k
  induction k with
  | zero => simp
  | succ k ih =>
    rw [show n + (k + 1) * p = (k * p) + (n + p) by ring, Function.iterate_add_apply, h,
      ← Function.iterate_add_apply, show k * p + n = n + k * p by ring, ih]

theorem iter_inj_of_term {x : State} (ht : Term x) {i j : ℕ}
    (h : burstSucc^[i] x.1 = burstSucc^[j] x.1) (hne : burstSucc^[i] x.1 ≠ (1, 1)) : i = j := by
  obtain ⟨t, ht⟩ := ht
  by_contra hij
  have key : ∀ i j : ℕ, i < j → burstSucc^[i] x.1 = burstSucc^[j] x.1 →
      burstSucc^[i] x.1 ≠ (1, 1) → False := by
    intro i j hlt h hne
    obtain ⟨p, rfl⟩ := Nat.exists_eq_add_of_lt hlt
    have hp : burstSucc^[i + (p + 1)] x.1 = burstSucc^[i] x.1 := by
      rw [← Nat.add_assoc]; exact h.symm
    have := iter_periodic hp (t + 1)
    have h2 : burstSucc^[i + (t + 1) * (p + 1)] x.1 = (1, 1) :=
      iter_stable ht _ (by nlinarith)
    rw [h2] at this
    exact hne this.symm
  rcases Nat.lt_or_gt_of_ne hij with hlt | hgt
  · exact key i j hlt h hne
  · exact key j i hgt h.symm (h ▸ hne)

theorem occ_eq_card (c : ℕ × ℕ) (q : ℕ) (y : State) :
    L5184.occ c q y = (((Finset.range q).filter fun i => y.1 = burstSucc^[i] c).card : ℝ) := by
  unfold L5184.occ L5184.dl
  rw [Finset.sum_boole]

theorem occ_le_one_of_term {x : State} (ht : Term x) (N : ℕ) (y : State) :
    L5184.occ x.1 N y ≤ 1 := by
  rw [occ_eq_card]
  have : ((Finset.range N).filter fun i => y.1 = burstSucc^[i] x.1).card ≤ 1 := by
    refine Finset.card_le_one.2 (fun a ha b hb => ?_)
    have ha' := (Finset.mem_filter.1 ha).2
    have hb' := (Finset.mem_filter.1 hb).2
    exact iter_inj_of_term ht (ha'.symm.trans hb') (by rw [← ha']; exact y.2.2.2.2)
  exact_mod_cast this

theorem dl_tsum_of_state (s : State) : ∑' y, L5184.dl s.1 y = 1 := by
  have : L5184.dl s.1 = fun y => if y = s then (1 : ℝ) else 0 := by
    funext y; unfold L5184.dl; simp [Subtype.ext_iff]
  rw [this, tsum_ite_eq]

theorem dl_tsum_o : ∑' y, L5184.dl (1, 1) y = 0 := by
  have : L5184.dl (1, 1) = fun _ => 0 := by
    funext y; unfold L5184.dl; simp [y.2.2.2.2]
  rw [this]; simp

theorem l1norm_occ_eq (c : ℕ × ℕ) (N : ℕ) :
    l1norm (L5184.occ c N) = ∑ i ∈ Finset.range N, ∑' y, L5184.dl (burstSucc^[i] c) y := by
  rw [l1norm_eq_tsum (L5184.occ_nonneg c N)]
  unfold L5184.occ
  rw [Summable.tsum_finsetSum (fun i _ => L5184.dl_summable _)]

theorem l1norm_occ_term {x : State} (ht : Term x) : ∃ τ : ℕ, ∀ N, l1norm (L5184.occ x.1 N) ≤ τ := by
  obtain ⟨t, htt⟩ := ht
  refine ⟨t, fun N => ?_⟩
  rw [l1norm_occ_eq]
  have hf : ∀ i ∈ Finset.range N, ∑' y, L5184.dl (burstSucc^[i] x.1) y ≤ if i < t then 1 else 0 := by
    intro i _
    by_cases hi : i < t
    · simp only [hi, ↓reduceIte]; exact L5184.dl_tsum_le _
    · simp only [hi, ↓reduceIte]
      rw [iter_stable htt i (by omega), dl_tsum_o]
  refine (Finset.sum_le_sum hf).trans ?_
  rw [Finset.sum_boole]
  have : ((Finset.range N).filter fun i => i < t).card ≤ t := by
    calc _ ≤ (Finset.range t).card := Finset.card_le_card (fun i hi => by
          simp only [Finset.mem_filter, Finset.mem_range] at hi ⊢; exact hi.2)
      _ = t := Finset.card_range t
  exact_mod_cast this

theorem l1norm_occ_nonterm {x : State} (ht : ¬ Term x) (N : ℕ) :
    l1norm (L5184.occ x.1 N) = N := by
  rw [l1norm_occ_eq]
  have hs : ∀ i : ℕ, ∃ s : State, s.1 = burstSucc^[i] x.1 := fun i => by
    rcases L5184.inv_iter (Or.inl ⟨x, rfl⟩ : L5184.Inv x.1) i with ⟨s, hs⟩ | h
    · exact ⟨s, hs⟩
    · exact absurd ⟨i, h⟩ ht
  have h1 : ∀ i ∈ Finset.range N, ∑' y, L5184.dl (burstSucc^[i] x.1) y = 1 := by
    intro i _
    obtain ⟨s, hs'⟩ := hs i
    rw [← hs', dl_tsum_of_state]
  rw [Finset.sum_congr rfl h1]
  simp

/-! ## Occupation criteria for a positive summable source -/

theorem occ_family_summable {g : State → ℝ} (hg0 : 0 ≤ g) (hg : Summable g) (N : ℕ) :
    Summable fun x : State => g x * l1norm (L5184.occ x.1 N) :=
  Summable.of_nonneg_of_le (fun x => mul_nonneg (hg0 x) (l1norm_nonneg _))
    (fun x => mul_le_mul_of_nonneg_left (L5184.l1norm_occ_le x.1 N) (hg0 x))
    (hg.mul_right (N : ℝ))

theorem occ_term_summable {g : State → ℝ} (hg0 : 0 ≤ g) (hg : Summable g) (N : ℕ) (y : State) :
    Summable fun x : State => g x * L5184.occ x.1 N y :=
  (comb_prod_summable hg0 (fun x => L5184.occ_summable x.1 N) (occ_family_summable hg0 hg N)).prod_factor y

theorem single_le_occupation {g : State → ℝ} (hg0 : 0 ≤ g) (hg : Summable g) (N : ℕ) (x0 y : State) :
    g x0 * L5184.occ x0.1 N y ≤ occupation N g y := by
  rw [occupation_eq_comb hg0 hg]
  exact (occ_term_summable hg0 hg N y).le_tsum x0
    (fun x _ => mul_nonneg (hg0 x) (L5184.occ_nonneg _ _ _))

theorem occupation_le_l1_of_term {g : State → ℝ} (hg0 : 0 ≤ g) (hg : Summable g)
    (hterm : ∀ x, 0 < g x → Term x) (N : ℕ) (y : State) :
    occupation N g y ≤ l1norm g := by
  rw [occupation_eq_comb hg0 hg, l1norm_eq_tsum hg0]
  refine Summable.tsum_le_tsum (fun x => ?_) (occ_term_summable hg0 hg N y) hg
  rcases (hg0 x).eq_or_lt with h | h
  · rw [← h]; simp
  · calc g x * L5184.occ x.1 N y ≤ g x * 1 :=
        mul_le_mul_of_nonneg_left (occ_le_one_of_term (hterm x h) N y) (hg0 x)
      _ = g x := mul_one _

theorem sq_tsum_eq (w : State → ℝ) : l2norm w ^ 2 = ∑' x, w x ^ 2 := by
  unfold l2norm
  exact Real.sq_sqrt (tsum_nonneg (fun _ => sq_nonneg _))

theorem not_sublinear_of_nonterm {g : State → ℝ} (hg0 : 0 ≤ g) (hg : Summable g) {x0 : State}
    (hpos : 0 < g x0) (hnt : ¬ Term x0) : ¬ sublinearEnergy g := by
  have key : ∀ N : ℕ, g x0 ^ 2 * N ≤ l2norm (occupation N g) ^ 2 := by
    intro N
    have hw := occupation_summable hg N
    obtain ⟨hsq, -⟩ := sq_summable hw
    rw [sq_tsum_eq]
    have hu : Summable fun y => g x0 ^ 2 * L5184.occ x0.1 N y :=
      (L5184.occ_summable x0.1 N).mul_left _
    calc g x0 ^ 2 * (N : ℝ) = ∑' y, g x0 ^ 2 * L5184.occ x0.1 N y := by
          rw [tsum_mul_left, ← l1norm_eq_tsum (L5184.occ_nonneg x0.1 N), l1norm_occ_nonterm hnt]
      _ ≤ ∑' y, occupation N g y ^ 2 := by
          refine Summable.tsum_le_tsum (fun y => ?_) hu hsq
          have h1 := single_le_occupation hg0 hg N x0 y
          have h2 : 0 ≤ g x0 * L5184.occ x0.1 N y :=
            mul_nonneg hpos.le (L5184.occ_nonneg _ _ _)
          have h3 : L5184.occ x0.1 N y ≤ L5184.occ x0.1 N y ^ 2 := by
            rw [occ_eq_card]
            have := Nat.le_mul_self ((Finset.range N).filter fun i => y.1 = burstSucc^[i] x0.1).card
            rw [sq]; exact_mod_cast this
          calc g x0 ^ 2 * L5184.occ x0.1 N y ≤ g x0 ^ 2 * L5184.occ x0.1 N y ^ 2 :=
                mul_le_mul_of_nonneg_left h3 (sq_nonneg _)
            _ = (g x0 * L5184.occ x0.1 N y) ^ 2 := by ring
            _ ≤ occupation N g y ^ 2 := pow_le_pow_left₀ h2 h1 2
  intro h
  have hev := h.eventually (Iio_mem_nhds (show (0 : ℝ) < g x0 ^ 2 by positivity))
  obtain ⟨N, hN, hN1⟩ := (hev.and (Filter.eventually_ge_atTop 1)).exists
  have hNpos : (0 : ℝ) < N := by exact_mod_cast hN1
  have := key N
  have h2 : g x0 ^ 2 ≤ l2norm (occupation N g) ^ 2 / N := by
    rw [le_div_iff₀ hNpos]; exact this
  exact absurd hN (not_lt.2 h2)

theorem exists_tail_finset {g : State → ℝ} {ε : ℝ} (hε : 0 < ε) :
    ∃ F : Finset State, ∑' x, (if x ∈ F then 0 else g x) < ε := by
  have h := tendsto_tsum_compl_atTop_zero g
  obtain ⟨F, hF⟩ := (h.eventually (Iio_mem_nhds hε)).exists
  refine ⟨F, ?_⟩
  have : ∑' b : {x // x ∉ F}, g b = ∑' x, (if x ∈ F then 0 else g x) := by
    refine Eq.trans (tsum_subtype {x : State | x ∉ F} g) ?_
    congr 1; funext x
    by_cases hx : x ∈ F <;> simp [Set.indicator, hx]
  rw [← this]; exact hF

theorem l2_le_sqrt_mul {w : State → ℝ} (hw0 : 0 ≤ w) (hws : Summable w) {e : ℝ} (he : 0 ≤ e)
    (N : ℕ) (hle : ∀ y, w y ≤ e) (hl1 : l1norm w ≤ N * e) : l2norm w ≤ √N * e := by
  obtain ⟨hsq, -⟩ := sq_summable hws
  unfold l2norm
  calc √(∑' y, w y ^ 2) ≤ √(N * e ^ 2) := by
        apply Real.sqrt_le_sqrt
        calc ∑' y, w y ^ 2 ≤ ∑' y, e * w y :=
              Summable.tsum_le_tsum (fun y => by
                have := mul_nonneg (hw0 y) (sub_nonneg.2 (hle y)); nlinarith) hsq (hws.mul_left e)
          _ = e * ∑' y, w y := tsum_mul_left
          _ = e * l1norm w := by rw [l1norm_eq_tsum hw0]
          _ ≤ e * (N * e) := mul_le_mul_of_nonneg_left hl1 he
          _ = N * e ^ 2 := by ring
    _ = √N * e := by rw [Real.sqrt_mul (Nat.cast_nonneg N), Real.sqrt_sq he]

theorem tendsto_of_bound {u : ℕ → ℝ} (hu0 : ∀ N, 0 ≤ u N)
    (hb : ∀ ε : ℝ, 0 < ε → ∃ C : ℝ, 0 ≤ C ∧ ∃ e : ℝ, 0 ≤ e ∧ e ≤ ε ∧
      ∀ N : ℕ, u N ≤ C + √N * e) :
    Filter.Tendsto (fun N : ℕ => u N ^ 2 / N) Filter.atTop (nhds 0) := by
  rw [Metric.tendsto_atTop]
  intro δ hδ
  obtain ⟨C, hC, e, he0, heε, hu⟩ := hb (√δ / 2) (by positivity)
  have hε2 : (√δ / 2) ^ 2 = δ / 4 := by
    rw [div_pow, Real.sq_sqrt hδ.le]; norm_num
  have he2 : e ^ 2 ≤ δ / 4 := by
    rw [← hε2]; exact pow_le_pow_left₀ he0 heε 2
  refine ⟨⌈4 * C ^ 2 / δ⌉₊ + 1, fun N hN => ?_⟩
  have hN1 : (1 : ℝ) ≤ N := by exact_mod_cast (by omega : 1 ≤ N)
  have hNpos : (0 : ℝ) < N := by linarith
  have hNbig : 4 * C ^ 2 / δ < N := by
    have := Nat.le_ceil (4 * C ^ 2 / δ)
    have h2 : ((⌈4 * C ^ 2 / δ⌉₊ + 1 : ℕ) : ℝ) ≤ N := by exact_mod_cast hN
    push_cast at h2
    linarith
  have hsqN : (√(N : ℝ)) ^ 2 = N := Real.sq_sqrt hNpos.le
  have hsq : u N ^ 2 ≤ 2 * C ^ 2 + 2 * N * e ^ 2 := by
    have h1 : u N ^ 2 ≤ (C + √N * e) ^ 2 := pow_le_pow_left₀ (hu0 N) (hu N) 2
    have h2 : (C + √N * e) ^ 2 ≤ 2 * C ^ 2 + 2 * (√N * e) ^ 2 := by
      nlinarith [sq_nonneg (C - √N * e)]
    have h3 : (√(N : ℝ) * e) ^ 2 = N * e ^ 2 := by rw [mul_pow, hsqN]
    nlinarith
  rw [Real.dist_eq, sub_zero, abs_of_nonneg (div_nonneg (sq_nonneg _) hNpos.le),
    div_lt_iff₀ hNpos]
  have h4 : 4 * C ^ 2 < δ * N := by
    rw [div_lt_iff₀ hδ] at hNbig; linarith
  nlinarith

theorem sublinear_of_term {g : State → ℝ} (hg0 : 0 ≤ g) (hg : Summable g)
    (hterm : ∀ x, 0 < g x → Term x) : sublinearEnergy g := by
  have hg0' : ∀ x, 0 ≤ g x := hg0
  have hτ : ∀ x : State, ∃ τ : ℕ, 0 < g x → ∀ N, l1norm (L5184.occ x.1 N) ≤ τ := fun x => by
    by_cases h : 0 < g x
    · obtain ⟨τ, hτ⟩ := l1norm_occ_term (hterm x h); exact ⟨τ, fun _ => hτ⟩
    · exact ⟨0, fun h' => absurd h' h⟩
  choose τ hτ using hτ
  refine tendsto_of_bound (u := fun N => l2norm (occupation N g))
    (fun N => Real.sqrt_nonneg _) ?_
  intro ε hε
  obtain ⟨F, hF⟩ := exists_tail_finset (g := g) hε
  set gt : State → ℝ := fun x => if x ∈ F then 0 else g x with hgt
  set gh : State → ℝ := fun x => if x ∈ F then g x else 0 with hgh
  have hgt0 : 0 ≤ gt := fun x => by simp only [hgt]; split_ifs <;> simp [hg0' x]
  have hgh0 : 0 ≤ gh := fun x => by simp only [hgh]; split_ifs <;> simp [hg0' x]
  have hgts : Summable gt := Summable.of_nonneg_of_le hgt0
    (fun x => by simp only [hgt]; split_ifs <;> simp [hg0' x]) hg
  have hghs : Summable gh := Summable.of_nonneg_of_le hgh0
    (fun x => by simp only [hgh]; split_ifs <;> simp [hg0' x]) hg
  have hsplit : gh = g - gt := funext fun x => by
    simp only [hgh, hgt, Pi.sub_apply]; split_ifs <;> simp
  have he0 : 0 ≤ ∑' x, gt x := tsum_nonneg hgt0
  refine ⟨∑ x ∈ F, g x * τ x, Finset.sum_nonneg (fun x _ => mul_nonneg (hg0 x) (Nat.cast_nonneg _)),
    ∑' x, gt x, he0, hF.le, fun N => ?_⟩
  have hocc : occupation N g = occupation N gh + occupation N gt := by
    rw [hsplit, occupation_sub hg hgts]; abel
  -- the finite part
  have hA : l2norm (occupation N gh) ≤ ∑ x ∈ F, g x * τ x := by
    obtain ⟨-, hl2⟩ := sq_summable (occupation_summable hghs N)
    refine hl2.trans ?_
    have hfun : occupation N gh = comb gh (fun x => L5184.occ x.1 N) :=
      funext fun y => occupation_eq_comb hgh0 hghs N y
    rw [hfun]
    refine (comb_l1 hgh0 (fun x => L5184.occ_summable x.1 N)
      (occ_family_summable hgh0 hghs N)).trans ?_
    have hfs : (∑ x ∈ F, g x * τ x) = ∑' x, (if x ∈ F then g x * τ x else 0) := by
      rw [tsum_eq_sum (s := F) (fun x hx => by simp [hx])]
      exact Finset.sum_congr rfl (fun x hx => by simp [hx])
    rw [hfs]
    refine Summable.tsum_le_tsum (fun x => ?_) (occ_family_summable hgh0 hghs N)
      (summable_of_ne_finset_zero (s := F) (fun x hx => by simp [hx]))
    by_cases hx : x ∈ F
    · simp only [hgh, hx, ↓reduceIte]
      rcases (hg0 x).eq_or_lt with h | h
      · rw [← h]; simp
      · exact mul_le_mul_of_nonneg_left (hτ x h N) (hg0 x)
    · simp [hgh, hx]
  -- the tail
  have hB : l2norm (occupation N gt) ≤ √N * ∑' x, gt x := by
    have hterm' : ∀ x, 0 < gt x → Term x := fun x hx => hterm x (by
      simp only [hgt] at hx; split_ifs at hx with h
      · exact absurd hx (lt_irrefl _)
      · exact hx)
    refine l2_le_sqrt_mul (occupation_nonneg hgt0 N) (occupation_summable hgts N) he0 N
      (fun y => ?_) ?_
    · rw [← l1norm_eq_tsum hgt0]; exact occupation_le_l1_of_term hgt0 hgts hterm' N y
    · rw [← l1norm_eq_tsum hgt0]; exact l1norm_occupation_le hgt0 hgts N
  rw [hocc]
  obtain ⟨hs1, -⟩ := sq_summable (occupation_summable hghs N)
  obtain ⟨hs2, -⟩ := sq_summable (occupation_summable hgts N)
  calc l2norm (occupation N gh + occupation N gt)
      ≤ l2norm (occupation N gh) + l2norm (occupation N gt) := l2norm_add_le hs1 hs2
    _ ≤ _ := by linarith

theorem path_finite {x : State} (ht : Term x) :
    {y : State | ∃ i, burstSucc^[i] x.1 = y.1}.Finite := by
  obtain ⟨t, htt⟩ := ht
  have hsub : {y : State | ∃ i, burstSucc^[i] x.1 = y.1} ⊆
      Subtype.val ⁻¹' ((fun i => burstSucc^[i] x.1) '' Set.Iio t) := by
    rintro y ⟨i, hi⟩
    refine ⟨i, ?_, hi⟩
    by_contra h
    have h' : t ≤ i := not_lt.1 h
    exact y.2.2.2.2 (hi ▸ iter_stable htt i h')
  exact Set.Finite.subset (Set.Finite.preimage (Subtype.val_injective.injOn)
    ((Set.finite_Iio t).image _)) hsub

theorem occ_eq_zero_of_not_path {x : State} {N : ℕ} {y : State}
    (hy : ¬ ∃ i, burstSucc^[i] x.1 = y.1) : L5184.occ x.1 N y = 0 := by
  rw [occ_eq_card]
  have : ((Finset.range N).filter fun i => y.1 = burstSucc^[i] x.1) = ∅ := by
    refine Finset.filter_eq_empty_iff.2 (fun i _ h => hy ⟨i, h.symm⟩)
  rw [this]; simp

theorem totalInC0_of_term {g : State → ℝ} (hg0 : 0 ≤ g) (hg : Summable g)
    (hterm : ∀ x, 0 < g x → Term x) : totalInC0 g := by
  have hg0' : ∀ x, 0 ≤ g x := hg0
  refine ⟨fun y => ⟨l1norm g, ?_⟩, fun ε hε => ?_⟩
  · rintro _ ⟨N, rfl⟩; exact occupation_le_l1_of_term hg0 hg hterm N y
  · obtain ⟨F, hF⟩ := exists_tail_finset (g := g) hε
    set A : Set State := ⋃ x ∈ F.filter (fun x => 0 < g x), {y | ∃ i, burstSucc^[i] x.1 = y.1}
      with hA
    have hAfin : A.Finite := Set.Finite.biUnion (Finset.finite_toSet _)
      (fun x hx => path_finite (hterm x (Finset.mem_filter.1 hx).2))
    refine hAfin.subset (fun y hy => ?_)
    obtain ⟨N, hN⟩ := hy
    by_contra hyA
    refine absurd hN (not_lt.2 ?_)
    rw [occupation_eq_comb hg0 hg]
    have hgts : Summable fun x : State => if x ∈ F then 0 else g x :=
      Summable.of_nonneg_of_le (fun x => by split_ifs <;> simp [hg0' x])
        (fun x => by split_ifs <;> simp [hg0' x]) hg
    calc ∑' x, g x * L5184.occ x.1 N y ≤ ∑' x : State, (if x ∈ F then 0 else g x) := by
          refine Summable.tsum_le_tsum (fun x => ?_) (occ_term_summable hg0 hg N y) hgts
          by_cases hx : x ∈ F
          · simp only [hx, ↓reduceIte]
            rcases (hg0' x).eq_or_lt with h | h
            · rw [← h]; simp
            · have : ¬ ∃ i, burstSucc^[i] x.1 = y.1 := fun hp =>
                hyA (Set.mem_biUnion (Finset.mem_filter.2 ⟨hx, h⟩) hp)
              rw [occ_eq_zero_of_not_path this, mul_zero]
          · simp only [hx, ↓reduceIte]
            rcases (hg0' x).eq_or_lt with h | h
            · rw [← h]; simp
            · calc g x * L5184.occ x.1 N y ≤ g x * 1 :=
                  mul_le_mul_of_nonneg_left (occ_le_one_of_term (hterm x h) N y) (hg0' x)
                _ = g x := mul_one _
      _ ≤ ε := hF.le

theorem not_totalInC0_of_nonterm {g : State → ℝ} (hg0 : 0 ≤ g) (hg : Summable g) {x0 : State}
    (hpos : 0 < g x0) (hnt : ¬ Term x0) : ¬ totalInC0 g := by
  rintro ⟨hbdd, hfin⟩
  have hst : ∀ i : ℕ, ∃ s : State, s.1 = burstSucc^[i] x0.1 := fun i => by
    rcases L5184.inv_iter (Or.inl ⟨x0, rfl⟩ : L5184.Inv x0.1) i with ⟨s, hs⟩ | h
    · exact ⟨s, hs⟩
    · exact absurd ⟨i, h⟩ hnt
  choose s hs using hst
  have hlow : ∀ i N : ℕ, i < N → g x0 ≤ occupation N g (s i) := by
    intro i N hiN
    have h1 := single_le_occupation hg0 hg N x0 (s i)
    have h2 : 1 ≤ L5184.occ x0.1 N (s i) := by
      rw [occ_eq_card]
      have : 0 < ((Finset.range N).filter fun j => (s i).1 = burstSucc^[j] x0.1).card :=
        Finset.card_pos.2 ⟨i, Finset.mem_filter.2 ⟨Finset.mem_range.2 hiN, hs i⟩⟩
      exact_mod_cast this
    have : g x0 ≤ g x0 * L5184.occ x0.1 N (s i) := by nlinarith
    linarith
  have hPfin : (Set.range s).Finite := (hfin (g x0 / 2) (by positivity)).subset
    (fun y ⟨i, hi⟩ => ⟨i + 1, by
      rw [← hi]; linarith [hlow i (i + 1) (Nat.lt_succ_self i)]⟩)
  have : Finite (Set.range s) := hPfin.to_subtype
  obtain ⟨y, hy⟩ := Finite.exists_infinite_fiber
    (fun i : ℕ => (⟨s i, ⟨i, rfl⟩⟩ : Set.range s))
  obtain ⟨B, hB⟩ := hbdd y.1
  obtain ⟨k, hk⟩ := exists_nat_gt (B / g x0)
  have hinf : Set.Infinite ((fun i : ℕ => (⟨s i, ⟨i, rfl⟩⟩ : Set.range s)) ⁻¹' {y}) :=
    Set.infinite_coe_iff.1 hy
  obtain ⟨T, hTsub, hTcard⟩ := hinf.exists_subset_card_eq k
  obtain ⟨N, hN⟩ : ∃ N, ∀ i ∈ T, i < N := ⟨T.sup id + 1, fun i hi =>
    Nat.lt_succ_of_le (Finset.le_sup (f := id) hi)⟩
  have hocc : (k : ℝ) ≤ L5184.occ x0.1 N y.1 := by
    rw [occ_eq_card]
    have : k ≤ ((Finset.range N).filter fun j => y.1.1 = burstSucc^[j] x0.1).card := by
      rw [← hTcard]
      refine Finset.card_le_card (fun i hi => Finset.mem_filter.2 ⟨Finset.mem_range.2 (hN i hi), ?_⟩)
      have := hTsub hi
      simp only [Set.mem_preimage, Set.mem_singleton_iff] at this
      rw [← this, hs i]
    exact_mod_cast this
  have h1 := single_le_occupation hg0 hg N x0 y.1
  have h2 : occupation N g y.1 ≤ B := hB ⟨N, rfl⟩
  have h3 : g x0 * k ≤ g x0 * L5184.occ x0.1 N y.1 := mul_le_mul_of_nonneg_left hocc hpos.le
  have h4 : B < g x0 * k := by
    rw [div_lt_iff₀ hpos] at hk; linarith
  linarith

/-! ## Quotient absorption is literal termination -/

theorem T_iter_burst (k M : ℕ) (hM : 1 ≤ M) :
    ∀ i, i ≤ k → collatzT^[i] (2 ^ k * M - 1) = 3 ^ i * 2 ^ (k - i) * M - 1 := by
  intro i
  induction i with
  | zero => intro _; simp
  | succ i ih =>
    intro hi
    have hik : i < k := hi
    rw [Function.iterate_succ_apply', ih hik.le]
    obtain ⟨X, hX⟩ : ∃ X, X = 3 ^ i * 2 ^ (k - (i + 1)) * M := ⟨_, rfl⟩
    have hXpos : 1 ≤ X := by
      rw [hX]; exact Nat.mul_pos (Nat.mul_pos (by positivity) (by positivity)) hM
    have e1 : 3 ^ i * 2 ^ (k - i) * M = 2 * X := by
      rw [hX, show k - i = (k - (i + 1)) + 1 by omega, pow_succ]; ring
    have e2 : 3 ^ (i + 1) * 2 ^ (k - (i + 1)) * M = 3 * X := by rw [hX]; ring
    rw [e1, e2]
    have hodd : (2 * X - 1) % 2 = 1 := by omega
    rw [collatzT_of_odd hodd]; omega

theorem burst_step {n : ℕ} (hn : n % 2 = 1) :
    ∃ e m : ℕ, collatzT^[e] n = m ∧ m % 2 = 1 ∧ burstSucc (burstAddr n) = burstAddr m := by
  obtain ⟨a, b, q, hq, hab⟩ := L5150.exists_decomp (show n + 1 ≠ 0 by omega)
  have hq1 := (L5150.coprime_six_mod hq).1
  have hq0 : 1 ≤ q := by omega
  have ha : 1 ≤ a := by
    by_contra h
    have : a = 0 := by omega
    subst this
    have : (3 ^ b * q) % 2 = 1 := by
      rw [Nat.mul_mod, Nat.pow_mod]; norm_num; omega
    simp at hab
    omega
  have hM : 1 ≤ 3 ^ b * q := Nat.mul_pos (by positivity) hq0
  have hn' : n = 2 ^ a * (3 ^ b * q) - 1 := by
    have : n + 1 = 2 ^ a * (3 ^ b * q) := by rw [hab]; ring
    omega
  have hbA : burstAddr n = (a + b, q) := by
    rw [L5150.burstAddr_eq, hab, L5150.addr_eq _ _ _ hq]
  have hT1 : collatzT^[a] n = 3 ^ (a + b) * q - 1 := by
    rw [hn', T_iter_burst a (3 ^ b * q) hM a le_rfl, Nat.sub_self, pow_zero, mul_one,
      pow_add]
    congr 1; ring
  have hge : 3 ≤ 3 ^ (a + b) * q := L5150.three_pow_mul_ge (by omega) hq0
  have hz0 : 3 ^ (a + b) * q - 1 ≠ 0 := by omega
  refine ⟨padicValNat 2 (3 ^ (a + b) * q - 1) + a, oddPart (3 ^ (a + b) * q - 1), ?_,
    Nat.odd_iff.1 (L5150.oddPart_odd hz0), ?_⟩
  · rw [Function.iterate_add_apply, hT1]
    have := T_iter_double (padicValNat 2 (3 ^ (a + b) * q - 1)) (oddPart (3 ^ (a + b) * q - 1))
    rwa [two_pow_padicValNat_mul_oddPart] at this
  · rw [hbA]; rfl

theorem orbit_sample : ∀ (t n : ℕ), n % 2 = 1 →
    ∃ e m : ℕ, collatzT^[e] n = m ∧ m % 2 = 1 ∧ burstSucc^[t] (burstAddr n) = burstAddr m
  | 0, n, hn => ⟨0, n, rfl, hn, rfl⟩
  | t + 1, n, hn => by
    obtain ⟨e1, m1, h1, hm1, hQ⟩ := burst_step hn
    obtain ⟨e2, m2, h2, hm2, hQ2⟩ := orbit_sample t m1 hm1
    refine ⟨e2 + e1, m2, ?_, hm2, ?_⟩
    · rw [Function.iterate_add_apply, h1, h2]
    · rw [Function.iterate_succ_apply, hQ, hQ2]

theorem eq_one_of_burstAddr_o {m : ℕ} (hm : m % 2 = 1) (h : burstAddr m = (1, 1)) : m = 1 := by
  obtain ⟨a, b, q, hq, hab⟩ := L5150.exists_decomp (show m + 1 ≠ 0 by omega)
  rw [L5150.burstAddr_eq, hab, L5150.addr_eq _ _ _ hq] at h
  simp only [Prod.mk.injEq] at h
  obtain ⟨h1, h2⟩ := h
  subst h2
  have ha : 1 ≤ a := by
    by_contra hh
    have : a = 0 := by omega
    subst this
    have : (3 ^ b) % 2 = 1 := by rw [Nat.pow_mod]; norm_num
    simp at hab
    omega
  have : a = 1 ∧ b = 0 := by omega
  obtain ⟨rfl, rfl⟩ := this
  simpa using hab

theorem reaches_of_quot {n : ℕ} (hn : n % 2 = 1) (h : ∃ t, burstSucc^[t] (burstAddr n) = (1, 1)) :
    ReachesOne collatzT n := by
  obtain ⟨t, ht⟩ := h
  obtain ⟨e, m, hT, hm, hQ⟩ := orbit_sample t n hn
  rw [ht] at hQ
  exact ⟨e, by rw [hT]; exact eq_one_of_burstAddr_o hm hQ.symm⟩

theorem quot_of_reaches {n : ℕ} (hn : n % 2 = 1) (h : ReachesOne collatzT n) :
    ∃ t, burstSucc^[t] (burstAddr n) = (1, 1) := by
  obtain ⟨k, hk⟩ := h
  exact ⟨L5184.qClock n k, by
    rw [L5184.clockIsQ_holds n k hn, hk, L5184.oddPart_of_odd (by norm_num)]
    exact L5150.burstAddr_one⟩

/-! ## Convergence of the progression is convergence of every positive integer -/

theorem reaches_of_step {m : ℕ} (h : ReachesOne collatzT (collatzT m)) : ReachesOne collatzT m := by
  obtain ⟨k, hk⟩ := h
  exact ⟨k + 1, by rw [Function.iterate_succ_apply]; exact hk⟩

theorem reaches_small {n : ℕ} (h : n = 1 ∨ n = 2) : ReachesOne collatzT n := by
  rcases h with rfl | rfl
  · exact ⟨0, rfl⟩
  · exact ⟨1, by simp [collatzT]⟩

theorem iter_one_small (j : ℕ) : collatzT^[j] 1 = 1 ∨ collatzT^[j] 1 = 2 := by
  induction j with
  | zero => left; rfl
  | succ j ih =>
    rw [Function.iterate_succ_apply']
    rcases ih with h | h <;> rw [h] <;> simp [collatzT]

theorem allConverge_of_originals (p q r : ℕ) (hp : 1 ≤ p) (hq : 1 ≤ q)
    (hr : r = 1 ∨ r = 2 ∨ r = 3) (h : ∀ n ∈ originals p q r, ReachesOne collatzT n) :
    AllConverge := by
  obtain ⟨a, hsub⟩ := tail_in_originals p q r hp hq hr
  obtain ⟨D, C, lift, hlift, -⟩ := ancestorLift_tail (67 + 11 * p + 3 * q + r + 1) 1 a a
  have hunit : ∀ n, IsThreeUnit n → ReachesOne collatzT n := by
    intro n hn
    obtain ⟨hy, d, hd, hT, -⟩ := hlift n hn
    obtain ⟨k, hk⟩ := h _ (hsub hy)
    rcases le_total d k with hdk | hkd
    · refine ⟨k - d, ?_⟩
      rw [← hT, ← Function.iterate_add_apply, Nat.sub_add_cancel hdk, hk]
    · apply reaches_small
      have : collatzT^[d] (lift n) = collatzT^[d - k] 1 := by
        rw [← hk, ← Function.iterate_add_apply, Nat.sub_add_cancel hkd]
      rw [← hT, this]
      exact iter_one_small _
  intro m hm
  induction m using Nat.strong_induction_on with
  | _ m ih =>
    by_cases h3 : 3 ∣ m
    · rcases Nat.mod_two_eq_zero_or_one m with he | ho
      · have hlt : collatzT m < m := by rw [collatzT_of_even he]; omega
        apply reaches_of_step
        apply ih _ hlt
        rw [collatzT_of_even he]; omega
      · apply reaches_of_step
        apply hunit
        rw [collatzT_of_odd ho]
        exact ⟨by omega, by omega⟩
    · exact hunit m ⟨hm, h3⟩

theorem boundarySource_nonneg (p q r : ℕ) : 0 ≤ boundarySource p q r :=
  iter_nonneg (sourceP_nonneg p q r) _

theorem boundarySource_summable (p q r : ℕ) : Summable (boundarySource p q r) :=
  iter_summable (sourceP_summable p q r) _

theorem sourceP_pos {p q r : ℕ} {x : State} (hx : 0 < sourceP p q r x) :
    ∃ n ∈ originals p q r, burstAddr n = x.1 := by
  by_contra h
  have : x ∉ sourceSet p q r := fun hm => h hm
  rw [sourceP, Set.indicator_of_notMem this] at hx
  exact lt_irrefl _ hx

theorem boundarySource_eq (p q r : ℕ) (y : State) :
    boundarySource p q r y =
      ∑' x, sourceP p q r x * L5184.dl (burstSucc^[19 + 2 * p + q] x.1) y := by
  unfold boundarySource
  rw [iter_eq_comb (sourceP_nonneg p q r) (sourceP_summable p q r)]
  rfl

theorem term_of_boundary_pos {p q r : ℕ} (hconv : AllConverge) {y : State}
    (hy : 0 < boundarySource p q r y) : Term y := by
  rw [boundarySource_eq] at hy
  obtain ⟨x, hx⟩ : ∃ x : State, sourceP p q r x * L5184.dl (burstSucc^[19 + 2 * p + q] x.1) y ≠ 0 := by
    by_contra h
    push Not at h
    simp only [h, tsum_zero] at hy
    exact lt_irrefl _ hy
  have hdl : y.1 = burstSucc^[19 + 2 * p + q] x.1 := by
    by_contra hne
    unfold L5184.dl at hx
    simp [hne] at hx
  have hxpos : 0 < sourceP p q r x := by
    rcases (sourceP_nonneg p q r x).eq_or_lt with h | h
    · rw [← h] at hx; simp at hx
    · exact h
  obtain ⟨n, hn, hb⟩ := sourceP_pos hxpos
  obtain ⟨l, rfl⟩ := originals_origin hn
  have hodd := L5184.origin_odd l
  have hreach := hconv (L5184.origin l) (by omega)
  obtain ⟨t, ht⟩ := quot_of_reaches hodd hreach
  rw [hb] at ht
  refine ⟨t, ?_⟩
  rw [hdl, ← Function.iterate_add_apply, add_comm, Function.iterate_add_apply, ht,
    iter_fixed_o]

theorem nonterm_of_not_converge {p q r : ℕ} (hp : 1 ≤ p) (hq : 1 ≤ q)
    (hr : r = 1 ∨ r = 2 ∨ r = 3) (hconv : ¬ AllConverge) :
    ∃ y : State, 0 < boundarySource p q r y ∧ ¬ Term y := by
  have : ∃ n ∈ originals p q r, ¬ ReachesOne collatzT n := by
    by_contra h
    push Not at h
    exact hconv (allConverge_of_originals p q r hp hq hr h)
  obtain ⟨n, hn, hnr⟩ := this
  obtain ⟨l, rfl⟩ := originals_origin hn
  have hodd := L5184.origin_odd l
  have hQ : ∀ t, burstSucc^[t] (burstAddr (L5184.origin l)) ≠ (1, 1) := fun t ht =>
    hnr (reaches_of_quot hodd ⟨t, ht⟩)
  have hInv := L5184.inv_burstAddr hodd
  obtain ⟨x, hx⟩ : ∃ x : State, x.1 = burstAddr (L5184.origin l) := by
    rcases hInv with h | h
    · exact h
    · exact absurd h (hQ 0)
  obtain ⟨y, hy⟩ : ∃ y : State, y.1 = burstSucc^[19 + 2 * p + q] x.1 := by
    rcases L5184.inv_iter (Or.inl ⟨x, rfl⟩ : L5184.Inv x.1) (19 + 2 * p + q) with h | h
    · exact h
    · exact absurd (hx ▸ h) (hQ _)
  have hxsrc : 0 < sourceP p q r x := by
    have hxs : x ∈ sourceSet p q r := ⟨_, hn, hx.symm⟩
    rw [sourceP, Set.indicator_of_mem hxs]
    exact L5150.source_pos x
  refine ⟨y, ?_, ?_⟩
  · rw [boundarySource_eq]
    have hs := (comb_prod_summable (sourceP_nonneg p q r)
      (fun x => L5184.dl_summable (burstSucc^[19 + 2 * p + q] x.1))
      (dl_summable_family _ (sourceP_nonneg p q r) (sourceP_summable p q r)
        (fun x => burstSucc^[19 + 2 * p + q] x.1))).prod_factor y
    have h1 := hs.le_tsum x (fun x' _ => mul_nonneg (sourceP_nonneg p q r x')
      (L5184.dl_nonneg _ _))
    have h2 : sourceP p q r x * L5184.dl (burstSucc^[19 + 2 * p + q] x.1) y =
        sourceP p q r x := by
      unfold L5184.dl; simp [hy]
    linarith
  · rintro ⟨t, ht⟩
    refine hQ (t + (19 + 2 * p + q)) ?_
    rw [← hx, Function.iterate_add_apply, ← hy]
    exact ht

theorem equivalences_holds : equivalences := by
  intro p q r hp hq hr
  have fwd := fun h : AllConverge => fun y : State => fun hy : 0 < boundarySource p q r y =>
    term_of_boundary_pos (p := p) (q := q) (r := r) h hy
  refine ⟨⟨fun h => ?_, fun h => sublinear_of_term (boundarySource_nonneg p q r)
    (boundarySource_summable p q r) (fun y hy => fwd h y hy)⟩,
    ⟨fun h => ?_, fun h => totalInC0_of_term (boundarySource_nonneg p q r)
    (boundarySource_summable p q r) (fun y hy => fwd h y hy)⟩⟩
  · by_contra hn
    obtain ⟨y, h1, h2⟩ := nonterm_of_not_converge hp hq hr hn
    exact not_sublinear_of_nonterm (boundarySource_nonneg p q r)
      (boundarySource_summable p q r) h1 h2 h
  · by_contra hn
    obtain ⟨y, h1, h2⟩ := nonterm_of_not_converge hp hq hr hn
    exact not_totalInC0_of_nonterm (boundarySource_nonneg p q r)
      (boundarySource_summable p q r) h1 h2 h

theorem claim : statement :=
  ⟨fun α β a N => ancestorLift_tail α β a N, transfer_holds, equivalences_holds⟩

end Collatz.L5193
