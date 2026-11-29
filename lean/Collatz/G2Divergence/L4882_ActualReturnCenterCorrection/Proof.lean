/-
Collatz/G2Divergence/L4882_ActualReturnCenterCorrection/Proof.lean --
proof of claim L4882.

Wiki claim: wiki/theory/g2_divergence/L4882_actual_return_center_correction
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* The plus-coordinate action of a length-`L` word: `2^L (T^L x + 1) =
  3^s (x + 1) + Cplus` (`word_action`), by induction through
  `cplus_succ`.
* Equal lag gives equal weights (`weight_add`), and multiplying the two
  word actions by `q`, `p` and subtracting gives the carry recurrence
  `2^L c' = 3^s c + E` (`carry_return`); `2^L - 3^s` is odd, so the
  center has odd denominator (`affineReturn_holds`).
* Dyadic rigidity: for a common center `N/D`, `d = D c - N` satisfies
  `2^L d' = 3^s d` per return (`step_dvd`), so `2^(elapsed) | d_0` along a
  chain (`chain_dvd`); this gives the `v2` bound (`clockBound_holds`)
  and, for infinite chains, `d_i = 0`, so every carry equals the
  center, which is an integer (`commonCenter_holds`).
* The witness: kernel evaluation of the displayed orbit (`witness_holds`),
  with the complete `D_n` handled by a finite check up to the orbit's
  arrival at one and the bound `d <= 1` on the `1, 2` cycle afterwards.
-/
import Collatz.G2Divergence.L4882_ActualReturnCenterCorrection.Statement

namespace Collatz.L4882

open Finset

theorem par_le_one (x j : ℕ) : par x j ≤ 1 := by
  unfold par; omega

theorem weight_succ (x L : ℕ) : weight x (L + 1) = weight x L + par x L := by
  unfold weight; rw [sum_range_succ]

theorem par_add (x m j : ℕ) : par (collatzT^[m] x) j = par x (m + j) := by
  unfold par; rw [← Function.iterate_add_apply, add_comm]

theorem weight_add (x m L : ℕ) :
    weight x (m + L) = weight x m + weight (collatzT^[m] x) L := by
  induction L with
  | zero => simp [weight]
  | succ L ih => rw [← add_assoc, weight_succ, ih, weight_succ, par_add]; ring

theorem cplus_succ (x L : ℕ) :
    cplus x (L + 1) = 3 ^ par x L * cplus x L + if par x L = 0 then 2 ^ L else 0 := by
  unfold cplus
  rw [sum_range_succ, mul_sum]
  have h : ∀ j ∈ range L,
      (if par x j = 0 then (2 : ℤ) ^ j * 3 ^ (∑ i ∈ Ico (j + 1) (L + 1), par x i) else 0) =
        3 ^ par x L *
          if par x j = 0 then (2 : ℤ) ^ j * 3 ^ (∑ i ∈ Ico (j + 1) L, par x i) else 0 := by
    intro j hj
    rw [sum_Ico_succ_top (by simpa [Nat.succ_le_iff] using mem_range.mp hj)]
    split_ifs <;> simp [pow_add]; ring
  rw [sum_congr rfl h]
  simp

theorem step_double (y : ℕ) :
    2 * ((collatzT y : ℤ) + 1) = 3 ^ (y % 2) * ((y : ℤ) + 1) + if y % 2 = 0 then 1 else 0 := by
  unfold collatzT
  rcases Nat.even_or_odd' y with ⟨m, rfl | rfl⟩
  · simp [Nat.mul_mod_right]; omega
  · have : (3 * (2 * m + 1) + 1) / 2 = 3 * m + 2 := by omega
    simp [this, Nat.add_mod]; ring

theorem word_action (x L : ℕ) :
    (2 : ℤ) ^ L * ((collatzT^[L] x : ℕ) + 1) = 3 ^ weight x L * ((x : ℤ) + 1) + cplus x L := by
  induction L with
  | zero => simp [weight, cplus]
  | succ L ih =>
    rw [weight_succ, cplus_succ, Function.iterate_succ_apply']
    have h := step_double (collatzT^[L] x)
    have hp : par x L = collatzT^[L] x % 2 := rfl
    rw [← hp] at h
    calc (2 : ℤ) ^ (L + 1) * ((collatzT (collatzT^[L] x) : ℤ) + 1)
        = 2 ^ L * (2 * ((collatzT (collatzT^[L] x) : ℤ) + 1)) := by ring
      _ = _ := by
        rw [h, mul_add, ← mul_assoc, mul_comm ((2 : ℤ) ^ L), mul_assoc, ih]
        rw [pow_add]; split_ifs <;> simp <;> ring

theorem inStart_add (n t L : ℕ) : inStart n (t + L) = collatzT^[L] (inStart n t) := by
  unfold inStart; rw [← Function.iterate_add_apply]; congr 1; omega

theorem outStart_add (n t L : ℕ) : outStart n (t + L) = collatzT^[L] (outStart n t) := by
  unfold outStart; rw [← Function.iterate_add_apply]; congr 1; omega

theorem lag_add (n t L : ℕ) :
    lag n (t + L) = lag n t + weight (inStart n t) L - weight (outStart n t) L := by
  have h1 := weight_add n (t + 1) L
  have h2 := weight_add (half n) t L
  have e1 : collatzT^[t + 1] n = inStart n t := rfl
  have e2 : collatzT^[t] (half n) = outStart n t := rfl
  rw [e1] at h1
  rw [e2] at h2
  unfold lag
  rw [show t + L + 1 = (t + 1) + L by ring, h1, h2]
  push_cast; ring

theorem carry_return (n t L : ℕ) (hl : lag n (t + L) = lag n t) :
    weight (inStart n t) L = weight (outStart n t) L ∧
    (2 : ℤ) ^ L * carry n (t + L) =
      3 ^ weight (inStart n t) L * carry n t + windowE n t (t + L) := by
  have hw : weight (inStart n t) L = weight (outStart n t) L := by
    have := lag_add n t L
    omega
  refine ⟨hw, ?_⟩
  have h1 := word_action (inStart n t) L
  have h2 := word_action (outStart n t) L
  unfold carry windowE
  rw [hl, inStart_add, outStart_add, Nat.add_sub_cancel_left]
  rw [← hw] at h2
  generalize ((-lag n t).toNat) = a at *
  generalize ((lag n t).toNat) = b at *
  linear_combination (3 : ℤ) ^ a * h1 - 3 ^ b * h2

theorem two_pow_ne (L s : ℕ) (hL : 1 ≤ L) : (2 : ℤ) ^ L - 3 ^ s ≠ 0 := by
  intro h
  have h2 : (2 : ℤ) ∣ 3 ^ s := by
    have : (2 : ℤ) ∣ 2 ^ L := dvd_pow_self 2 (by omega)
    rw [sub_eq_zero.mp h] at this; exact this
  have := Int.Prime.dvd_pow' (by norm_num : Nat.Prime 2) h2
  omega

theorem odd_two_pow_sub (L s : ℕ) (hL : 1 ≤ L) : Odd ((2 : ℤ) ^ L - 3 ^ s) := by
  have h2 : Even ((2 : ℤ) ^ L) := (Even.pow_of_ne_zero (by decide) (by omega))
  have h3 : Odd ((3 : ℤ) ^ s) := Odd.pow (by decide)
  exact h2.sub_odd h3

theorem center_eq (n t L : ℕ) :
    center n t (t + L) =
      ((windowE n t (t + L) : ℤ) : ℚ) / (((2 : ℤ) ^ L - 3 ^ weight (inStart n t) L : ℤ) : ℚ) := by
  unfold center
  rw [Nat.add_sub_cancel_left]
  push_cast; rfl

theorem affineReturn_holds : affineReturn := by
  intro n _ t t' ht hl
  obtain ⟨L, rfl⟩ := Nat.exists_eq_add_of_le ht.le
  have hL : 1 ≤ L := by omega
  obtain ⟨hw, hc⟩ := carry_return n t L hl.symm
  rw [Nat.add_sub_cancel_left]
  refine ⟨hw, ?_, ?_⟩
  · have hne : ((2 : ℚ) ^ L - 3 ^ weight (inStart n t) L) ≠ 0 := by
      have := two_pow_ne L (weight (inStart n t) L) hL
      exact_mod_cast this
    have hq : (2 : ℚ) ^ L * (carry n (t + L) : ℚ) =
        3 ^ weight (inStart n t) L * carry n t + windowE n t (t + L) := by
      exact_mod_cast hc
    have h2 : (2 : ℚ) ^ L ≠ 0 := by positivity
    have hcen : center n t (t + L) =
        (windowE n t (t + L) : ℚ) / ((2 : ℚ) ^ L - 3 ^ weight (inStart n t) L) := by
      unfold center; rw [Nat.add_sub_cancel_left]
    have hdiv : (carry n (t + L) : ℚ) =
        (3 ^ weight (inStart n t) L * carry n t + windowE n t (t + L)) / 2 ^ L := by
      rw [eq_div_iff h2, mul_comm]; exact hq
    rw [hcen, hdiv]
    field_simp
  · rw [center_eq]
    rw [← Rat.divInt_eq_div]
    have hd := Rat.den_dvd (windowE n t (t + L)) ((2 : ℤ) ^ L - 3 ^ weight (inStart n t) L)
    have ho := odd_two_pow_sub L (weight (inStart n t) L) hL
    obtain ⟨k, hk⟩ := hd
    rw [hk] at ho
    have h3 := (Int.odd_mul.mp ho).1
    exact_mod_cast h3

theorem step_dvd (n : ℕ) (hn : n % 2 = 1) (t t' : ℕ) (ht : t < t') (hl : lag n t = lag n t')
    (θ : ℚ) (hθ : center n t t' = θ) :
    ∃ s : ℕ, (2 : ℤ) ^ (t' - t) * ((θ.den : ℤ) * carry n t' - θ.num) =
      3 ^ s * ((θ.den : ℤ) * carry n t - θ.num) := by
  obtain ⟨_, h2, _⟩ := affineReturn_holds n hn t t' ht hl
  refine ⟨weight (inStart n t) (t' - t), ?_⟩
  rw [hθ] at h2
  have h2L : (2 : ℚ) ^ (t' - t) ≠ 0 := by positivity
  have hθd : θ * (θ.den : ℚ) = θ.num := Rat.mul_den_eq_num θ
  have : (2 : ℚ) ^ (t' - t) * ((θ.den : ℚ) * carry n t' - θ.num) =
      3 ^ weight (inStart n t) (t' - t) * ((θ.den : ℚ) * carry n t - θ.num) := by
    rw [← hθd, h2]
    field_simp
    ring
  exact_mod_cast this

theorem chain_dvd (n : ℕ) (hn : n % 2 = 1) (A : ℤ) (θ : ℚ) (ts : ℕ → ℕ) (k : ℕ)
    (hm : ∀ i < k, ts i < ts (i + 1)) (hA : ∀ i ≤ k, lag n (ts i) = A)
    (hc : ∀ i < k, center n (ts i) (ts (i + 1)) = θ) :
    ts 0 + k ≤ ts k ∧ ∃ S : ℕ, (2 : ℤ) ^ (ts k - ts 0) * ((θ.den : ℤ) * carry n (ts k) - θ.num) =
      3 ^ S * ((θ.den : ℤ) * carry n (ts 0) - θ.num) := by
  induction k with
  | zero => exact ⟨by simp, 0, by simp⟩
  | succ k ih =>
    obtain ⟨hk, S, hS⟩ := ih (fun i hi => hm i (by omega)) (fun i hi => hA i (by omega))
      (fun i hi => hc i (by omega))
    have hlt := hm k (by omega)
    obtain ⟨s, hs⟩ := step_dvd n hn (ts k) (ts (k + 1)) hlt
      ((hA k (by omega)).trans (hA (k + 1) le_rfl).symm) θ (hc k (by omega))
    refine ⟨by omega, S + s, ?_⟩
    have e : ts (k + 1) - ts 0 = (ts k - ts 0) + (ts (k + 1) - ts k) := by omega
    rw [e, pow_add, mul_assoc, hs, pow_add]
    calc (2 : ℤ) ^ (ts k - ts 0) * (3 ^ s * ((θ.den : ℤ) * carry n (ts k) - θ.num))
        = 3 ^ s * ((2 : ℤ) ^ (ts k - ts 0) * ((θ.den : ℤ) * carry n (ts k) - θ.num)) := by ring
      _ = _ := by rw [hS]; ring

theorem dvd_of_chain (n : ℕ) (hn : n % 2 = 1) (A : ℤ) (θ : ℚ) (ts : ℕ → ℕ) (k : ℕ)
    (hm : ∀ i < k, ts i < ts (i + 1)) (hA : ∀ i ≤ k, lag n (ts i) = A)
    (hc : ∀ i < k, center n (ts i) (ts (i + 1)) = θ) :
    ts 0 + k ≤ ts k ∧
      (2 : ℤ) ^ (ts k - ts 0) ∣ ((θ.den : ℤ) * carry n (ts 0) - θ.num) := by
  obtain ⟨hk, S, hS⟩ := chain_dvd n hn A θ ts k hm hA hc
  refine ⟨hk, ?_⟩
  have h1 : (2 : ℤ) ^ (ts k - ts 0) ∣ 3 ^ S * ((θ.den : ℤ) * carry n (ts 0) - θ.num) :=
    ⟨_, hS.symm⟩
  have hcop : IsCoprime ((2 : ℤ) ^ (ts k - ts 0)) (3 ^ S) :=
    IsCoprime.pow (by norm_num [Int.isCoprime_iff_gcd_eq_one])
  exact hcop.dvd_of_dvd_mul_left h1

theorem clockBound_holds : clockBound := by
  intro n hn A θ ts k hm hA hc hne
  obtain ⟨_, hd⟩ := dvd_of_chain n hn A θ ts k hm hA hc
  have := (padicValInt_dvd_iff (p := 2) (ts k - ts 0) _).mp hd
  rcases this with h | h
  · exact absurd h hne
  · exact h

theorem commonCenter_holds : commonCenter := by
  intro n hn A θ ts hts hA hc
  have hzero : ∀ i, (θ.den : ℤ) * carry n (ts i) - θ.num = 0 := by
    intro i
    by_contra hne
    set d := (θ.den : ℤ) * carry n (ts i) - θ.num with hd
    obtain ⟨hk, hdv⟩ := dvd_of_chain n hn A θ (fun j => ts (i + j)) (padicValInt 2 d + 1)
      (fun j _ => hts (by omega)) (fun j _ => hA _) (fun j _ => by
        have := hc (i + j); rwa [show i + (j + 1) = i + j + 1 by ring])
    have h2 := (padicValInt_dvd_iff (p := 2) _ d).mp (by simpa using hdv)
    simp only [Nat.add_zero] at hk
    rcases h2 with h | h
    · exact hne h
    · have := hk
      omega
  have hcar : ∀ i, (carry n (ts i) : ℚ) = θ := by
    intro i
    have h := hzero i
    have hq : ((θ.den : ℤ) * carry n (ts i) - θ.num : ℤ) = 0 := h
    have h' : ((θ.den : ℚ)) * carry n (ts i) = θ.num := by
      have := congrArg (fun z : ℤ => (z : ℚ)) hq
      push_cast at this
      linarith
    have hden : (θ.den : ℚ) ≠ 0 := by positivity
    rw [← Rat.num_div_den θ]
    field_simp
    linarith
  exact ⟨hcar, carry n (ts 0), (hcar 0).symm⟩

theorem w_odd : witnessN % 2 = 1 := by decide +kernel
theorem w_lag : lag witnessN 250 = 1 ∧ lag witnessN 262 = 1 ∧ lag witnessN 274 = 1 := by
  unfold lag weight par half witnessN
  decide +kernel
theorem w_floor : ∀ k ≤ 275, witnessN ≤ collatzT^[k] witnessN := by
  unfold witnessN
  decide +kernel
theorem w_carry : carry witnessN 250 = -727117344 ∧ carry witnessN 262 = -14379030 ∧
    carry witnessN 274 = -284352 := by
  unfold carry lag inStart outStart weight par half witnessN
  decide +kernel
theorem w_words : (List.range 12).map (par (inStart witnessN 250)) = [0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1] ∧
    (List.range 12).map (par (inStart witnessN 262)) = [0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1] := by
  unfold inStart par witnessN
  decide +kernel
theorem w_E : windowE witnessN 250 (250 + 12) = -2016 ∧ windowE witnessN 262 (262 + 12) = -4362 ∧
    weight (inStart witnessN 250) 12 = 4 ∧ weight (inStart witnessN 262) 12 = 4 := by
  unfold windowE cplus lag inStart outStart weight par half witnessN
  decide +kernel
theorem w_centers : center witnessN 250 262 = -2016 / 4015 ∧ center witnessN 262 274 = -4362 / 4015 := by
  obtain ⟨h1, h2, h3, h4⟩ := w_E
  constructor
  · have := center_eq witnessN 250 12
    rw [h1, h3] at this
    rw [show (262 : ℕ) = 250 + 12 from rfl, this]; norm_num
  · have := center_eq witnessN 262 12
    rw [h2, h4] at this
    rw [show (274 : ℕ) = 262 + 12 from rfl, this]; norm_num
theorem w_reach : collatzT^[1558] witnessN = 1 := by
  unfold witnessN; decide +kernel

theorem T_one_two (j : ℕ) : collatzT^[j] 1 = 1 ∨ collatzT^[j] 1 = 2 := by
  induction j with
  | zero => simp
  | succ j ih =>
    rw [Function.iterate_succ_apply']
    rcases ih with h | h <;> rw [h] <;> simp [collatzT]

theorem depth_le_of_not_dvd (n k B : ℕ) (h : ¬ 2 ^ (B + 1) ∣ collatzT^[k] n + 1) :
    depth n k ≤ B := by
  unfold depth
  by_contra hc
  exact h ((padicValNat_dvd_iff_le (by omega)).mpr (by omega))

/-- Linear-time check that the depth stays under the envelope along an orbit
segment starting at offset `s`. -/
def depthCheck (x s : ℕ) : ℕ → Bool
  | 0 => true
  | f + 1 => decide (¬ 2 ^ ((2 * s + 1) / 3 + 1) ∣ x + 1) && depthCheck (collatzT x) (s + 1) f

theorem depthCheck_spec (f : ℕ) : ∀ x s : ℕ, depthCheck x s f = true →
    ∀ j < f, ¬ 2 ^ ((2 * (s + j) + 1) / 3 + 1) ∣ collatzT^[j] x + 1 := by
  induction f with
  | zero => intro x s _ j hj; omega
  | succ f ih =>
    intro x s h j hj
    simp only [depthCheck, Bool.and_eq_true, decide_eq_true_eq] at h
    cases j with
    | zero => simpa using h.1
    | succ j =>
      have := ih (collatzT x) (s + 1) h.2 j (by omega)
      rw [Function.iterate_succ_apply]
      rw [show s + (j + 1) = s + 1 + j by ring]
      exact this

theorem w_finite (t : ℕ) (ht : t = 251 ∨ t = 263 ∨ t = 275) :
    ∀ s < 1558 - t, ¬ 2 ^ ((2 * s + 1) / 3 + 1) ∣ collatzT^[t + s] witnessN + 1 := by
  have hc : depthCheck (collatzT^[t] witnessN) 0 (1558 - t) = true := by
    rcases ht with rfl | rfl | rfl <;> unfold witnessN <;> decide +kernel
  intro s hs
  have := depthCheck_spec _ _ _ hc s hs
  have e : collatzT^[t + s] witnessN = collatzT^[s] (collatzT^[t] witnessN) := by
    rw [← Function.iterate_add_apply, add_comm]
  rw [e]
  rwa [zero_add] at this

theorem w_depth (t : ℕ) (ht : t = 251 ∨ t = 263 ∨ t = 275) :
    IsGreatest (Set.range (score witnessN t)) 1 := by
  constructor
  · refine ⟨1, ?_⟩
    have h1 : depth witnessN (t + 1) ≤ 1 := by
      apply depth_le_of_not_dvd
      have := w_finite t ht 1 (by omega)
      simpa using this
    have h2 : 1 ≤ depth witnessN (t + 1) := by
      unfold depth
      apply (one_le_padicValNat_of_dvd (by omega))
      rcases ht with rfl | rfl | rfl <;> unfold witnessN <;> decide +kernel
    unfold score
    have : depth witnessN (t + 1) = 1 := by omega
    rw [this]; norm_num
  · rintro _ ⟨s, rfl⟩
    unfold score
    by_cases hs : s < 1558 - t
    · have := depth_le_of_not_dvd witnessN (t + s) ((2 * s + 1) / 3) (w_finite t ht s hs)
      omega
    · have hk : collatzT^[t + s] witnessN = collatzT^[t + s - 1558] 1 := by
        rw [show t + s = (t + s - 1558) + 1558 by omega, Function.iterate_add_apply, w_reach]
        simp
      have hd : depth witnessN (t + s) ≤ 1 := by
        unfold depth
        rw [hk]
        rcases T_one_two (t + s - 1558) with h | h <;> rw [h]
        · decide +kernel
        · decide +kernel
      omega
theorem w_joined : (((81 : ℚ) / 4096 * (-2016 / 4015) + (-4362 / 4015)) /
      (1 + 81 / 4096) - (-2016 / 4015) = -9609216 / 16770655) ∧
    padicValRat 3 (-9609216 / 16770655 : ℚ) = 1 := by
  refine ⟨by norm_num, ?_⟩
  have e : (-9609216 / 16770655 : ℚ) = Rat.divInt (-9609216) 16770655 := by
    rw [Rat.divInt_eq_div]; norm_num
  rw [e]
  unfold padicValRat
  have h1 : (Rat.divInt (-9609216) 16770655).num = -9609216 := by decide +kernel
  have h2 : (Rat.divInt (-9609216) 16770655).den = 16770655 := by decide +kernel
  rw [h1, h2]
  have a : padicValNat 3 9609216 = 1 := by
    have : (9609216 : ℕ) = 3 ^ 1 * 3203072 := by norm_num
    rw [this, padicValNat.mul (by norm_num) (by norm_num), padicValNat.prime_pow,
      padicValNat.eq_zero_of_not_dvd (by norm_num)]
  have b : padicValNat 3 16770655 = 0 := padicValNat.eq_zero_of_not_dvd (by norm_num)
  rw [b]
  simp [padicValInt, a]

theorem witness_holds : witness := by
  obtain ⟨c1, c2, c3⟩ := w_carry
  obtain ⟨hc1, hc2⟩ := w_centers
  obtain ⟨hj, hv⟩ := w_joined
  refine ⟨w_odd, w_lag, ⟨c1, c2, c3⟩, w_words, ⟨hc1, hc2⟩, ?_, ?_, w_floor⟩
  · rw [hc1, hc2]; exact ⟨hj, by rw [hj]; exact hv⟩
  · exact ⟨w_depth 251 (by simp), w_depth 263 (by simp), w_depth 275 (by simp)⟩

theorem claim : statement :=
  ⟨affineReturn_holds, commonCenter_holds, clockBound_holds, witness_holds⟩

end Collatz.L4882
