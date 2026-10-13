/-
Collatz/G1Tower/L601_TapeInfinitudeForm/Proof.lean -- proof of L601.

The proof rebuilds every bridge from Core/L527/L529. Its dependency chain is:

1. the convergent seed series satisfies the two one-step Collatz equations;
2. `nu w = n` iff `w` realizes the complete parity vector of `n`;
3. the exact carry cylinder gives the fixed-factor divergence sandwich;
4. the `(x+1)` valuation run law identifies word depth, pd, and repaired H1;
5. `nu = 0` forces the all-even word, which fails `DIV*`;
6. finite binary support therefore corresponds exactly to a positive L527
   counterexample, in both directions.

The `+1` sign-site is not abstracted away: it is the term `bit w N * 2^N`
in `carry`, used in `cylinder_identity` and in the seed recurrences.
-/
import Collatz.G1Tower.L601_TapeInfinitudeForm.Statement

open Filter Topology
open scoped BigOperators

namespace Collatz.L601
lemma ones_tail (w : Word) (N : ℕ) :
    ones w (N + 1) = bit w 0 + ones (tail w) N := by
  induction N with
  | zero => simp [ones]
  | succ N ih =>
      calc
        ones w (N + 1 + 1) = ones w (N + 1) + bit w (N + 1) := ones_succ w (N + 1)
        _ = bit w 0 + ones (tail w) N + bit w (N + 1) := by rw [ih]
        _ = bit w 0 + (ones (tail w) N + bit (tail w) N) := by simp; omega
        _ = bit w 0 + ones (tail w) (N + 1) := by rw [ones_succ]

lemma nuTerm_zero_of_false {w : Word} (h : w 0 = false) : nuTerm w 0 = 0 := by
  simp [nuTerm, bit, h]

lemma nuTerm_zero_of_true {w : Word} (h : w 0 = true) :
    nuTerm w 0 = -(((threeUnit : ℤ_[2]ˣ)⁻¹ : ℤ_[2]ˣ) : ℤ_[2]) := by
  have ho : ones w 1 = 1 := by
    calc
      ones w 1 = ones w 0 + bit w 0 := by simpa using ones_succ w 0
      _ = 1 := by simp [ones, bit, h]
  simp [nuTerm, bit, h, ho]

lemma nuTerm_succ_of_false {w : Word} (h : w 0 = false) (k : ℕ) :
    nuTerm w (k + 1) = (2 : ℤ_[2]) * nuTerm (tail w) k := by
  rw [nuTerm, nuTerm, ones_tail, bit_tail]
  simp [bit, h, tail, pow_succ]
  ring_nf

lemma nuTerm_succ_of_true {w : Word} (h : w 0 = true) (k : ℕ) :
    nuTerm w (k + 1) =
      (2 : ℤ_[2]) * (((threeUnit : ℤ_[2]ˣ)⁻¹ : ℤ_[2]ˣ) : ℤ_[2]) *
        nuTerm (tail w) k := by
  rw [nuTerm, nuTerm, ones_tail, bit_tail]
  simp [bit, h, tail, pow_succ, pow_add]
  ring_nf

lemma nu_of_false {w : Word} (h : w 0 = false) :
    nu w = (2 : ℤ_[2]) * nu (tail w) := by
  rw [nu, ← (summable_nuTerm w).sum_add_tsum_nat_add 1]
  simp only [Finset.sum_range_one, Nat.add_one]
  rw [nuTerm_zero_of_false h, zero_add]
  have hs := ((summable_nuTerm (tail w)).hasSum.mul_left (2 : ℤ_[2]))
  have heq : (fun k => nuTerm w (k + 1)) =
      fun k => (2 : ℤ_[2]) * nuTerm (tail w) k := by
    funext k
    exact nuTerm_succ_of_false h k
  rw [heq, hs.tsum_eq]
  rfl

lemma nu_of_true {w : Word} (h : w 0 = true) :
    (3 : ℤ_[2]) * nu w = (2 : ℤ_[2]) * nu (tail w) - 1 := by
  rw [nu, ← (summable_nuTerm w).sum_add_tsum_nat_add 1]
  simp only [Finset.sum_range_one, Nat.add_one]
  rw [nuTerm_zero_of_true h]
  let u : ℤ_[2] := (((threeUnit : ℤ_[2]ˣ)⁻¹ : ℤ_[2]ˣ) : ℤ_[2])
  have hs := ((summable_nuTerm (tail w)).hasSum.mul_left ((2 : ℤ_[2]) * u))
  have heq : (fun k => nuTerm w (k + 1)) =
      fun k => ((2 : ℤ_[2]) * u) * nuTerm (tail w) k := by
    funext k
    simpa [u] using nuTerm_succ_of_true h k
  rw [heq, hs.tsum_eq]
  have hu : (3 : ℤ_[2]) * u = 1 := by
    dsimp [u]
    rw [← coe_threeUnit]
    norm_cast
    simp
  change (3 : ℤ_[2]) * (-u + (2 : ℤ_[2]) * u * nu (tail w)) =
    (2 : ℤ_[2]) * nu (tail w) - 1
  calc
    (3 : ℤ_[2]) * (-u + (2 : ℤ_[2]) * u * nu (tail w)) =
        ((3 : ℤ_[2]) * u) * ((2 : ℤ_[2]) * nu (tail w) - 1) := by ring
    _ = (2 : ℤ_[2]) * nu (tail w) - 1 := by rw [hu, one_mul]


lemma toZMod_two : PadicInt.toZMod (2 : ℤ_[2]) = 0 := by
  calc
    PadicInt.toZMod (2 : ℤ_[2]) = (2 : ZMod 2) := by rw [map_ofNat]
    _ = 0 := CharP.cast_eq_zero (ZMod 2) 2

lemma first_bit_and_tail_of_nu_eq_nat {w : Word} {n : ℕ}
    (hnu : nu w = (n : ℤ_[2])) :
    bit w 0 = n % 2 ∧ nu (tail w) = (Collatz.collatzT n : ℤ_[2]) := by
  cases h0 : w 0 with
  | false =>
      have heq : (n : ℤ_[2]) = (2 : ℤ_[2]) * nu (tail w) := by
        rw [← hnu]
        exact nu_of_false h0
      have hmod := congrArg (fun z : ℤ_[2] => PadicInt.toZMod z) heq
      have hmod' : (n : ZMod 2) = 0 := by
        rw [map_mul, toZMod_two, zero_mul] at hmod
        simpa only [map_natCast] using hmod
      have hdvd : 2 ∣ n := (ZMod.natCast_eq_zero_iff n 2).mp hmod'
      have hnpar : n % 2 = 0 := Nat.dvd_iff_mod_eq_zero.mp hdvd
      constructor
      · simp [bit, h0, hnpar]
      · rw [Collatz.collatzT_of_even hnpar]
        have hcast : (n : ℤ_[2]) = (2 : ℤ_[2]) * (n / 2 : ℕ) := by
          norm_cast
          omega
        have hmul : (2 : ℤ_[2]) * nu (tail w) =
            (2 : ℤ_[2]) * (n / 2 : ℕ) := heq.symm.trans hcast
        exact mul_left_cancel₀ (by norm_num : (2 : ℤ_[2]) ≠ 0) hmul
  | true =>
      have heq0 : (3 : ℤ_[2]) * (n : ℤ_[2]) =
          (2 : ℤ_[2]) * nu (tail w) - 1 := by
        rw [← hnu]
        exact nu_of_true h0
      have heq1 : (3 : ℤ_[2]) * (n : ℤ_[2]) + 1 =
          (2 : ℤ_[2]) * nu (tail w) := by
        linear_combination heq0
      have heq : ((3 * n + 1 : ℕ) : ℤ_[2]) =
          (2 : ℤ_[2]) * nu (tail w) := by
        simpa only [Nat.cast_add, Nat.cast_mul, Nat.cast_ofNat, Nat.cast_one] using heq1
      have hmod := congrArg (fun z : ℤ_[2] => PadicInt.toZMod z) heq
      have hmod' : ((3 * n + 1 : ℕ) : ZMod 2) = 0 := by
        rw [map_mul, toZMod_two, zero_mul] at hmod
        simpa only [map_natCast] using hmod
      have hdvd : 2 ∣ 3 * n + 1 :=
        (ZMod.natCast_eq_zero_iff (3 * n + 1) 2).mp hmod'
      have hnpar : n % 2 = 1 := by
        rcases Nat.mod_two_eq_zero_or_one n with h | h
        · have : 2 ∣ n := Nat.dvd_iff_mod_eq_zero.mpr h
          omega
        · exact h
      constructor
      · simp [bit, h0, hnpar]
      · rw [Collatz.collatzT_of_odd hnpar]
        have hcast : ((3 * n + 1 : ℕ) : ℤ_[2]) =
            (2 : ℤ_[2]) * ((3 * n + 1) / 2 : ℕ) := by
          norm_cast
          omega
        have hmul : (2 : ℤ_[2]) * nu (tail w) =
            (2 : ℤ_[2]) * ((3 * n + 1) / 2 : ℕ) := heq.symm.trans hcast
        exact mul_left_cancel₀ (by norm_num : (2 : ℤ_[2]) ≠ 0) hmul


lemma realizes_of_nu_eq_nat {w : Word} {n : ℕ} (hnu : nu w = (n : ℤ_[2])) :
    Realizes n w := by
  intro k
  induction k generalizing w n with
  | zero =>
      exact (first_bit_and_tail_of_nu_eq_nat hnu).1
  | succ k ih =>
      have hstep := first_bit_and_tail_of_nu_eq_nat hnu
      have htail := ih (w := tail w) (n := Collatz.collatzT n) hstep.2
      simpa [tail, Collatz.parityVec, Function.iterate_succ_apply] using htail

lemma realizes_tail {w : Word} {n : ℕ} (h : Realizes n w) :
    Realizes (Collatz.collatzT n) (tail w) := by
  intro k
  simpa [Realizes, tail, Collatz.parityVec, Function.iterate_succ_apply] using h (k + 1)



lemma two_pow_dvd_nu_sub_nat {w : Word} {n : ℕ} (hreal : Realizes n w) :
    ∀ N : ℕ, (2 : ℤ_[2]) ^ N ∣ nu w - (n : ℤ_[2]) := by
  intro N
  induction N generalizing w n with
  | zero => simp
  | succ N ih =>
      have htail : Realizes (Collatz.collatzT n) (tail w) := realizes_tail hreal
      obtain ⟨c, hc⟩ := ih htail
      cases h0 : w 0 with
      | false =>
          have hpar : n % 2 = 0 := by
            have := hreal 0
            simpa [bit, h0, Collatz.parityVec] using this.symm
          have hnat : n = 2 * Collatz.collatzT n := by
            rw [Collatz.collatzT_of_even hpar]
            omega
          have hnatcast : (n : ℤ_[2]) =
              (2 : ℤ_[2]) * (Collatz.collatzT n : ℕ) := by exact_mod_cast hnat
          refine ⟨c, ?_⟩
          rw [nu_of_false h0, hnatcast, ← mul_sub, hc, pow_succ]
          ring
      | true =>
          have hpar : n % 2 = 1 := by
            have := hreal 0
            simpa [bit, h0, Collatz.parityVec] using this.symm
          have hnat : 2 * Collatz.collatzT n = 3 * n + 1 := by
            rw [Collatz.collatzT_of_odd hpar]
            omega
          let u : ℤ_[2] := (((threeUnit : ℤ_[2]ˣ)⁻¹ : ℤ_[2]ˣ) : ℤ_[2])
          have hu : (3 : ℤ_[2]) * u = 1 := by
            dsimp [u]
            rw [← coe_threeUnit]
            norm_cast
            simp
          have hnatcast : (2 : ℤ_[2]) * (Collatz.collatzT n : ℕ) =
              (3 : ℤ_[2]) * (n : ℤ_[2]) + 1 := by exact_mod_cast hnat
          have hdiff : (3 : ℤ_[2]) * (nu w - (n : ℤ_[2])) =
              (2 : ℤ_[2]) * (nu (tail w) - (Collatz.collatzT n : ℕ)) := by
            have hrec := nu_of_true h0
            linear_combination hrec + hnatcast
          have hsolve : nu w - (n : ℤ_[2]) =
              u * ((2 : ℤ_[2]) * (nu (tail w) - (Collatz.collatzT n : ℕ))) := by
            apply mul_left_cancel₀ (by norm_num : (3 : ℤ_[2]) ≠ 0)
            rw [hdiff, ← mul_assoc, hu, one_mul]
          refine ⟨u * c, ?_⟩
          rw [hsolve, hc, pow_succ]
          ring

lemma nu_eq_nat_of_realizes {w : Word} {n : ℕ} (hreal : Realizes n w) :
    nu w = (n : ℤ_[2]) := by
  apply eq_of_sub_eq_zero
  apply norm_eq_zero.mp
  apply le_antisymm ?_ (norm_nonneg _)
  by_contra hpos
  have hpositive : 0 < ‖nu w - (n : ℤ_[2])‖ := lt_of_not_ge hpos
  obtain ⟨N, hN⟩ := PadicInt.exists_pow_neg_lt 2 hpositive
  have hle : ‖nu w - (n : ℤ_[2])‖ ≤ (2 : ℝ) ^ (-(N : ℤ)) :=
    (PadicInt.norm_le_pow_iff_mem_span_pow _ _).2
      (Ideal.mem_span_singleton.mpr (two_pow_dvd_nu_sub_nat hreal N))
  exact (not_lt_of_ge hle) hN

lemma nu_eq_nat_iff_realizes (w : Word) (n : ℕ) :
    nu w = (n : ℤ_[2]) ↔ Realizes n w :=
  ⟨realizes_of_nu_eq_nat, nu_eq_nat_of_realizes⟩


lemma two_mul_collatzT (x : ℕ) :
    2 * Collatz.collatzT x = 3 ^ (x % 2) * x + x % 2 := by
  rcases Nat.mod_two_eq_zero_or_one x with h | h
  · rw [h, Collatz.collatzT_of_even h]
    simp
    omega
  · rw [h, Collatz.collatzT_of_odd h]
    norm_num
    omega

/-- Exact cylinder identity, including the injected `ω_N 2^N` carry. -/
lemma cylinder_identity {w : Word} {n : ℕ} (hreal : Realizes n w) :
    ∀ N : ℕ,
      2 ^ N * Collatz.collatzT^[N] n =
        3 ^ ones w N * n + carry w N := by
  intro N
  induction N with
  | zero => simp [ones, carry]
  | succ N ih =>
      have hbit : bit w N = Collatz.collatzT^[N] n % 2 := hreal N
      rw [Function.iterate_succ_apply']
      calc
        2 ^ (N + 1) * Collatz.collatzT (Collatz.collatzT^[N] n) =
            2 ^ N * (2 * Collatz.collatzT (Collatz.collatzT^[N] n)) := by
              rw [pow_succ]
              ring
        _ = 2 ^ N *
            (3 ^ (Collatz.collatzT^[N] n % 2) * Collatz.collatzT^[N] n +
              Collatz.collatzT^[N] n % 2) := by
              rw [two_mul_collatzT]
        _ = 3 ^ bit w N * (2 ^ N * Collatz.collatzT^[N] n) +
              bit w N * 2 ^ N := by rw [hbit]; ring
        _ = 3 ^ bit w N * (3 ^ ones w N * n + carry w N) +
              bit w N * 2 ^ N := by rw [ih]
        _ = 3 ^ ones w (N + 1) * n + carry w (N + 1) := by
              rw [ones_succ]
              simp only [carry]
              rw [pow_add]
              ring


lemma divScale_le_orbit {w : Word} {n : ℕ} (hn : 1 ≤ n)
    (hreal : Realizes n w) (N : ℕ) :
    divScale w N ≤ (Collatz.collatzT^[N] n : ℚ) := by
  have hden : (0 : ℚ) < (2 ^ N : ℕ) := by positivity
  apply (div_le_iff₀ hden).2
  have hcyl := cylinder_identity hreal N
  have hcylQ : ((2 ^ N : ℕ) : ℚ) * (Collatz.collatzT^[N] n : ℚ) =
      ((3 ^ ones w N * n + carry w N : ℕ) : ℚ) := by
    exact_mod_cast hcyl
  rw [mul_comm (Collatz.collatzT^[N] n : ℚ), hcylQ]
  have hnat : 3 ^ ones w N + carry w N ≤
      3 ^ ones w N * n + carry w N := by
    have hp : 0 < 3 ^ ones w N := pow_pos (by norm_num) _
    have : 3 ^ ones w N ≤ 3 ^ ones w N * n := by nlinarith
    omega
  exact_mod_cast hnat

lemma orbit_le_n_mul_divScale {w : Word} {n : ℕ} (hn : 1 ≤ n)
    (hreal : Realizes n w) (N : ℕ) :
    (Collatz.collatzT^[N] n : ℚ) ≤ (n : ℚ) * divScale w N := by
  have hden : (0 : ℚ) < (2 ^ N : ℕ) := by positivity
  rw [divScale, ← mul_div_assoc]
  apply (le_div_iff₀ hden).2
  have hcyl := cylinder_identity hreal N
  have hcylQ : ((2 ^ N : ℕ) : ℚ) * (Collatz.collatzT^[N] n : ℚ) =
      ((3 ^ ones w N * n + carry w N : ℕ) : ℚ) := by
    exact_mod_cast hcyl
  change (Collatz.collatzT^[N] n : ℚ) * ((2 ^ N : ℕ) : ℚ) ≤
    (n : ℚ) * ((3 ^ ones w N + carry w N : ℕ) : ℚ)
  rw [mul_comm (Collatz.collatzT^[N] n : ℚ), hcylQ]
  have hnat : 3 ^ ones w N * n + carry w N ≤
      n * (3 ^ ones w N + carry w N) := by
    have : carry w N ≤ n * carry w N := by nlinarith
    nlinarith
  exact_mod_cast hnat

lemma divergentOrbit_iff_cast_tendsto (n : ℕ) :
    Collatz.L529.DivergentOrbit n ↔
      Filter.Tendsto (fun k => (Collatz.collatzT^[k] n : ℚ))
        Filter.atTop Filter.atTop := by
  constructor
  · intro h
    exact (tendsto_natCast_atTop_atTop (R := ℚ)).comp h
  · intro h
    rw [Collatz.L529.DivergentOrbit]
    apply Filter.tendsto_atTop.2
    intro b
    have hb := Filter.tendsto_atTop.1 h (b : ℚ)
    filter_upwards [hb] with k hk
    exact_mod_cast hk

/-- The cylinder scale and orbit divergence agree for every realized positive tape. -/
lemma divStar_iff_divergentOrbit {w : Word} {n : ℕ} (hn : 1 ≤ n)
    (hreal : Realizes n w) :
    DivStar w ↔ Collatz.L529.DivergentOrbit n := by
  rw [divergentOrbit_iff_cast_tendsto]
  constructor
  · intro hdiv
    exact Filter.tendsto_atTop_mono (divScale_le_orbit hn hreal) hdiv
  · intro horb
    have hnQ : (0 : ℚ) < (n : ℚ) := by exact_mod_cast (Nat.zero_lt_of_lt hn)
    have hscaled : Filter.Tendsto
        (fun k => (n : ℚ)⁻¹ * (Collatz.collatzT^[k] n : ℚ))
        Filter.atTop Filter.atTop := horb.const_mul_atTop (inv_pos.mpr hnQ)
    apply Filter.tendsto_atTop_mono _ hscaled
    intro k
    have h := orbit_le_n_mul_divScale hn hreal k
    have hinv : (n : ℚ)⁻¹ * (Collatz.collatzT^[k] n : ℚ) ≤ divScale w k := by
      calc
        (n : ℚ)⁻¹ * (Collatz.collatzT^[k] n : ℚ) ≤
            (n : ℚ)⁻¹ * ((n : ℚ) * divScale w k) :=
              mul_le_mul_of_nonneg_left h (le_of_lt (inv_pos.mpr hnQ))
        _ = divScale w k := by field_simp
    exact hinv


lemma padicVal_collatzT_add_one_of_odd {x : ℕ} (hodd : x % 2 = 1) :
    padicValNat 2 (Collatz.collatzT x + 1) = padicValNat 2 (x + 1) - 1 := by
  have hdvd : 2 ∣ x + 1 := by omega
  have hform : Collatz.collatzT x + 1 = 3 * ((x + 1) / 2) := by
    rw [Collatz.collatzT_of_odd hodd]
    omega
  have hx : 1 ≤ x := by omega
  have hq : (x + 1) / 2 ≠ 0 := by omega
  rw [hform, padicValNat.mul (by norm_num) hq]
  have hthree : padicValNat 2 3 = 0 :=
    padicValNat.eq_zero_of_not_dvd (by norm_num)
  rw [hthree, zero_add, padicValNat.div hdvd]

/-- Up to the first even step, valuation is exactly elapsed ones-run depth. -/
lemma padicVal_iterate_before_depth (x j : ℕ)
    (hj : j ≤ padicValNat 2 (x + 1)) :
    padicValNat 2 (Collatz.collatzT^[j] x + 1) =
      padicValNat 2 (x + 1) - j := by
  induction j with
  | zero => simp
  | succ j ih =>
      have hj' : j ≤ padicValNat 2 (x + 1) := Nat.le_trans (Nat.le_succ j) hj
      have hval := ih hj'
      have hlt : j < padicValNat 2 (x + 1) := Nat.lt_of_succ_le hj
      have hone : 1 ≤ padicValNat 2 (Collatz.collatzT^[j] x + 1) := by
        rw [hval]
        omega
      have hdvd : 2 ∣ Collatz.collatzT^[j] x + 1 :=
        dvd_of_one_le_padicValNat hone
      have hodd : Collatz.collatzT^[j] x % 2 = 1 := by omega
      rw [Function.iterate_succ_apply', padicVal_collatzT_add_one_of_odd hodd, hval]
      omega

lemma parityVec_eq_one_before_depth (x j : ℕ)
    (hj : j < padicValNat 2 (x + 1)) :
    Collatz.parityVec x j = 1 := by
  have hval := padicVal_iterate_before_depth x j (Nat.le_of_lt hj)
  have hone : 1 ≤ padicValNat 2 (Collatz.collatzT^[j] x + 1) := by
    rw [hval]
    omega
  have hdvd : 2 ∣ Collatz.collatzT^[j] x + 1 :=
    dvd_of_one_le_padicValNat hone
  simp only [Collatz.parityVec]
  omega

lemma parityVec_eq_zero_at_depth (x : ℕ) :
    Collatz.parityVec x (padicValNat 2 (x + 1)) = 0 := by
  let d := padicValNat 2 (x + 1)
  have hval := padicVal_iterate_before_depth x d (by simp [d])
  have hzero : padicValNat 2 (Collatz.collatzT^[d] x + 1) = 0 := by
    simpa [d] using hval
  have hnotdvd : ¬ 2 ∣ Collatz.collatzT^[d] x + 1 := by
    intro hdvd
    have hone : 1 ≤ padicValNat 2 (Collatz.collatzT^[d] x + 1) :=
      one_le_padicValNat_of_dvd (by positivity) hdvd
    omega
  simp only [Collatz.parityVec]
  rcases Nat.mod_two_eq_zero_or_one (Collatz.collatzT^[d] x) with h | h
  · exact h
  · exfalso
    apply hnotdvd
    omega


lemma parityVec_add (n k r : ℕ) :
    Collatz.parityVec n (k + r) =
      Collatz.parityVec (Collatz.collatzT^[k] n) r := by
  simp only [Collatz.parityVec]
  rw [Nat.add_comm, Function.iterate_add_apply]

/-- Realized words have finite run depth, exactly the orbit's `(x+1)` valuation. -/
lemma runDepth_eq_padicVal {w : Word} {n : ℕ} (hreal : Realizes n w) (k : ℕ) :
    runDepth w k =
      (padicValNat 2 (Collatz.collatzT^[k] n + 1) : WithTop ℕ) := by
  classical
  let d := padicValNat 2 (Collatz.collatzT^[k] n + 1)
  have hzero : bit w (k + d) = 0 := by
    rw [hreal, parityVec_add]
    exact parityVec_eq_zero_at_depth (Collatz.collatzT^[k] n)
  have hex : ∃ r : ℕ, bit w (k + r) = 0 := ⟨d, hzero⟩
  rw [runDepth, dif_pos hex]
  congr 1
  apply Nat.le_antisymm
  · exact Nat.find_min' hex hzero
  · by_contra hnot
    have hlt : Nat.find hex < d := Nat.lt_of_not_ge hnot
    have hone : bit w (k + Nat.find hex) = 1 := by
      rw [hreal, parityVec_add]
      exact parityVec_eq_one_before_depth (Collatz.collatzT^[k] n) (Nat.find hex) hlt
    have hz := Nat.find_spec hex
    omega


lemma l527_isPd_iff_terms_le (x : ℕ) :
    Collatz.L527.IsPd x ↔
      ∀ j : ℕ, Collatz.L527.d3Term x j ≤ Collatz.L527.pdVal x := by
  constructor
  · intro h j
    rw [Collatz.L527.IsPd] at h
    calc
      Collatz.L527.d3Term x j ≤ Collatz.L527.d3 x :=
        (Collatz.L527.d3_isGreatest x).2 ⟨j, rfl⟩
      _ = Collatz.L527.pdVal x := h
  · intro h
    rw [Collatz.L527.IsPd]
    apply le_antisymm
    · rcases (Collatz.L527.d3_isGreatest x).1 with ⟨j, hj⟩
      rw [← hj]
      exact h j
    · have hz : Collatz.L527.d3Term x 0 ≤ Collatz.L527.d3 x :=
        (Collatz.L527.d3_isGreatest x).2 ⟨0, rfl⟩
      simpa only [Collatz.L527.d3Term_zero] using hz

lemma iterate_add_orbit (n k j : ℕ) :
    Collatz.collatzT^[k + j] n =
      Collatz.collatzT^[j] (Collatz.collatzT^[k] n) := by
  rw [Nat.add_comm, Function.iterate_add_apply]

/-- Word pd agrees exactly with L527 pd at every realized position. -/
lemma wordIsPd_iff_isPd {w : Word} {n : ℕ} (hreal : Realizes n w) (k : ℕ) :
    WordIsPd w k ↔ Collatz.L527.IsPd (Collatz.collatzT^[k] n) := by
  rw [WordIsPd, l527_isPd_iff_terms_le]
  constructor
  · intro h j
    have hw := h j
    rw [runDepth_eq_padicVal hreal (k + j),
      runDepth_eq_padicVal hreal k, iterate_add_orbit] at hw
    norm_cast at hw
    simp only [Collatz.L527.d3Term, Collatz.L527.pdVal]
    omega
  · intro h j
    have hj := h j
    simp only [Collatz.L527.d3Term, Collatz.L527.pdVal] at hj
    rw [runDepth_eq_padicVal hreal (k + j),
      runDepth_eq_padicVal hreal k, iterate_add_orbit]
    norm_cast
    omega

/-- Word H1 agrees exactly with L527 H1 under realization. -/
lemma wordH1_iff_pdDepths {w : Word} {n : ℕ} (hreal : Realizes n w) :
    WordH1 w ↔ Collatz.L527.PdDepthsTendToInfinity n := by
  constructor
  · intro h V
    obtain ⟨K, hK⟩ := h V
    refine ⟨K, ?_⟩
    intro k hk hpd
    have hwpd : WordIsPd w k := (wordIsPd_iff_isPd hreal k).2 hpd
    have hd := hK k hk hwpd
    rw [runDepth_eq_padicVal hreal k] at hd
    exact_mod_cast hd
  · intro h V
    obtain ⟨K, hK⟩ := h V
    refine ⟨K, ?_⟩
    intro k hk hwpd
    have hpd : Collatz.L527.IsPd (Collatz.collatzT^[k] n) :=
      (wordIsPd_iff_isPd hreal k).1 hwpd
    have hd := hK k hk hpd
    rw [runDepth_eq_padicVal hreal k]
    exact_mod_cast hd


lemma realizes_wordOf (n : ℕ) : Realizes n (wordOf n) := by
  intro k
  rcases Nat.mod_two_eq_zero_or_one (Collatz.collatzT^[k] n) with h | h
  · simp [wordOf, bit, Collatz.parityVec, h]
  · simp [wordOf, bit, Collatz.parityVec, h]

lemma iterate_zero (k : ℕ) : Collatz.collatzT^[k] 0 = 0 := by
  induction k with
  | zero => rfl
  | succ k ih => rw [Function.iterate_succ_apply', ih]; rfl

lemma realizes_zero_eq_zeroWord {w : Word} (hreal : Realizes 0 w) :
    w = fun _ => false := by
  funext k
  have hk := hreal k
  rw [Collatz.parityVec, iterate_zero] at hk
  cases h : w k
  · rfl
  · simp [bit, h] at hk

@[simp] lemma ones_zeroWord (N : ℕ) : ones (fun _ => false) N = 0 := by
  simp [ones, bit]

@[simp] lemma carry_zeroWord (N : ℕ) : carry (fun _ => false) N = 0 := by
  induction N with
  | zero => rfl
  | succ N ih => simp [carry, bit, ih]

lemma not_divStar_zeroWord : ¬ DivStar (fun _ => false) := by
  intro hdiv
  have hev := Filter.tendsto_atTop.1 hdiv (2 : ℚ)
  obtain ⟨N, hN⟩ := hev.exists
  have hpowNat : 1 ≤ 2 ^ N := (pow_pos (by norm_num : 0 < (2 : ℕ)) N)
  have hpow : (1 : ℚ) ≤ ((2 ^ N : ℕ) : ℚ) := by exact_mod_cast hpowNat
  have hscale : divScale (fun _ => false) N ≤ 1 := by
    rw [divScale, ones_zeroWord, carry_zeroWord]
    change (1 : ℚ) / ((2 ^ N : ℕ) : ℚ) ≤ 1
    exact (div_le_one (by positivity)).2 hpow
  linarith

lemma positive_of_divStar_of_realizes {w : Word} {n : ℕ}
    (hdiv : DivStar w) (hreal : Realizes n w) : 1 ≤ n := by
  by_contra hn
  have hn0 : n = 0 := by omega
  subst n
  rw [realizes_zero_eq_zeroWord hreal] at hdiv
  exact not_divStar_zeroWord hdiv

/-- The unrestricted tape-infinitude assertion TIF*. -/

theorem claim : statement := by
  constructor
  · intro hL527 w hdiv hH1 hfinite
    obtain ⟨n, hnu⟩ := (finiteBinarySupport_iff_exists_nat (nu w)).1 hfinite
    have hreal : Realizes n w := (nu_eq_nat_iff_realizes w n).1 hnu
    have hn : 1 ≤ n := positive_of_divStar_of_realizes hdiv hreal
    have horbit : Collatz.L529.DivergentOrbit n :=
      (divStar_iff_divergentOrbit hn hreal).1 hdiv
    have hpd : Collatz.L527.PdDepthsTendToInfinity n :=
      (wordH1_iff_pdDepths hreal).1 hH1
    exact (hL527 n hn horbit) hpd
  · intro hTIF n hn horbit hpd
    let w := wordOf n
    have hreal : Realizes n w := realizes_wordOf n
    have hdiv : DivStar w := (divStar_iff_divergentOrbit hn hreal).2 horbit
    have hH1 : WordH1 w := (wordH1_iff_pdDepths hreal).2 hpd
    apply hTIF w hdiv hH1
    apply (finiteBinarySupport_iff_exists_nat (nu w)).2
    exact ⟨n, nu_eq_nat_of_realizes hreal⟩


end Collatz.L601
