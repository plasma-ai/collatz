/-
Collatz/G0Cycles/L337_NecklaceGcdPackage/Proof.lean -- proof of claim L337.

Wiki claim: wiki/theory/g0_cycles/L337_necklace_gcd_package (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* The continued fraction of log2 3 is pinned down to level 11 by interval
  arithmetic: `Real.logb 2 3` is irrational (`logb_irrational`), the
  Gauss-map orbit stays above 1 (`cfStream_gt_one`, `cfA_pos`), and an
  explicit enclosure of `x_0` is propagated through eleven floor steps
  (`enclosure`, `step`, `floor_final`), giving the partial quotients
  `cfA_vals`; the two enclosure inequalities are `decide +kernel` on
  `2 ^ p < 3 ^ q` and `3 ^ q < 2 ^ p`.
* Ladder sizes: `stdWord j` is a step word, `|s_j| = q_j` and
  `E(s_j) = p_j` by induction on the two-level recursion (`sizes`).
* Bilinear laws and the continuant recursion: the powered concatenation
  `bilin_pow` for any `G` obeying the bilinear law (`wordRho_append`,
  `wordDenom_append` from L375), specialised to `rho` and `D` along
  `s_{j+2} = s_{j+1}^{a_{j+2}} s_j` (`rec_aux`, `continuant`).
* Wronskian: `X_{j+1} = -d_{j+2} X_j` by the recursion and the
  exponent identity `p_{j+2} - p_j = a_{j+2} p_{j+1}` (`wronsk_aux`,
  `wronsk`).
* Residue closed form: a common divisor of consecutive `D_j` divides a
  power of 2 and `D_j` is odd, so the gcd is 1; the congruence follows
  from the Wronskian modulo `D_j` (`residue`).
* Self-similar renormalization: `s_i` is a prefix of `s_j` for
  `1 ≤ i < j` (`prefix_succ`, `prefix_lt`), the tail recursions are
  list computations (`tail_succ`, `tail_step`), and the congruence is
  the bilinear law with `2 ^ {p_i} ≡ 3 ^ {q_i}` modulo `D_i`
  (`renorm`).
* Cross-level divisor law: from `2 ^ p_i ≡ 3 ^ q_i` and
  `2 ^ p_j ≡ 3 ^ q_j` modulo a common divisor, the two powers `2 ^ d`
  and `3 ^ d` agree modulo it, and `D` is coprime to 6
  (`key`, `crossLevel_div`); consecutive coprimality is `residue`.
* The instance `gcd(D_4, D_11) = 23` evaluates the partial quotients
  to `p_4 = 19`, `q_4 = 12`, `p_11 = 125743`, `q_11 = 79335` and
  closes by `decide +kernel` (`gcd_instance`).
-/
import Mathlib
import Collatz.G0Cycles.L337_NecklaceGcdPackage.Statement
import Collatz.G0Cycles.L375_C1Kernel.Proof

namespace Collatz.L337

open Collatz

theorem logb_irrational : Irrational (Real.logb 2 3) := by
  rintro ⟨r, hr⟩
  have hpos : 0 < Real.logb 2 3 := Real.logb_pos (by norm_num) (by norm_num)
  have hr0 : (0 : ℝ) < r := by rw [hr]; exact hpos
  have hrq : (0 : ℚ) < r := by exact_mod_cast hr0
  have h23 : (2 : ℝ) ^ (r : ℝ) = 3 := by
    rw [hr]; exact Real.rpow_logb (by norm_num) (by norm_num) (by norm_num)
  have hnum : 0 < r.num := Rat.num_pos.mpr hrq
  have hden : (r.den : ℝ) * r = r.num := by
    have := Rat.mul_den_eq_num r
    have h' : ((r * r.den : ℚ) : ℝ) = (r.num : ℝ) := by rw [this]; simp
    push_cast at h'
    linarith
  obtain ⟨n, hn⟩ : ∃ n : ℕ, r.num = n := ⟨r.num.toNat, by omega⟩
  have key : (2 : ℝ) ^ n = 3 ^ r.den := by
    have h1 : ((2 : ℝ) ^ (r : ℝ)) ^ r.den = 3 ^ r.den := by rw [h23]
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)] at h1
    rw [← h1, ← Real.rpow_natCast]
    congr 1
    rw [mul_comm, hden, hn]
    simp
  have key' : 2 ^ n = 3 ^ r.den := by exact_mod_cast key
  have hn0 : n ≠ 0 := by omega
  have he : Even (2 ^ n) := (Nat.even_pow.mpr ⟨even_two, hn0⟩)
  have ho : Odd (3 ^ r.den) := Odd.pow (by decide)
  rw [key'] at he
  exact (Nat.not_even_iff_odd.mpr ho) he

theorem cfStream_irrational : ∀ n, Irrational (cfStream n)
  | 0 => logb_irrational
  | n + 1 => by
    rw [cfStream, irrational_inv_iff, Int.fract]
    exact (cfStream_irrational n).sub_intCast _

theorem cfStream_gt_one (n : ℕ) : 1 < cfStream (n + 1) := by
  have hne : Int.fract (cfStream n) ≠ 0 := by
    rw [Int.fract]
    exact ((cfStream_irrational n).sub_intCast _).ne_zero
  have hpos : 0 < Int.fract (cfStream n) := lt_of_le_of_ne (Int.fract_nonneg _) (Ne.symm hne)
  rw [cfStream]
  exact (one_lt_inv₀ hpos).mpr (Int.fract_lt_one _)

theorem cfA_pos (j : ℕ) : 1 ≤ cfA (j + 2) := by
  unfold cfA
  rw [Nat.one_le_floor_iff]
  exact (cfStream_gt_one (j + 1)).le

theorem lt_logb_of_pow_lt (p q : ℕ) (hq : 0 < q) (h : 2 ^ p < 3 ^ q) :
    (p : ℝ) / q < Real.logb 2 3 := by
  rw [Real.lt_logb_iff_rpow_lt (by norm_num) (by norm_num)]
  by_contra hcon
  push Not at hcon
  have hq' : (0 : ℝ) < q := by exact_mod_cast hq
  have h1 : (3 : ℝ) ^ q ≤ ((2 : ℝ) ^ ((p : ℝ) / q)) ^ q := pow_le_pow_left₀ (by norm_num) hcon q
  rw [← Real.rpow_natCast (2 ^ ((p : ℝ) / q)) q, ← Real.rpow_mul (by norm_num),
    div_mul_cancel₀ _ hq'.ne', Real.rpow_natCast] at h1
  have h2 : (2 : ℝ) ^ p < 3 ^ q := by exact_mod_cast h
  linarith

theorem logb_lt_of_lt_pow (p q : ℕ) (hq : 0 < q) (h : 3 ^ q < 2 ^ p) :
    Real.logb 2 3 < (p : ℝ) / q := by
  rw [Real.logb_lt_iff_lt_rpow (by norm_num) (by norm_num)]
  by_contra hcon
  push Not at hcon
  have hq' : (0 : ℝ) < q := by exact_mod_cast hq
  have h1 : ((2 : ℝ) ^ ((p : ℝ) / q)) ^ q ≤ (3 : ℝ) ^ q := pow_le_pow_left₀ (by positivity) hcon q
  rw [← Real.rpow_natCast (2 ^ ((p : ℝ) / q)) q, ← Real.rpow_mul (by norm_num),
    div_mul_cancel₀ _ hq'.ne', Real.rpow_natCast] at h1
  have h2 : (3 : ℝ) ^ q < 2 ^ p := by exact_mod_cast h
  linarith

theorem step (n a : ℕ) (l u l' u' : ℝ) (hl : l < cfStream n) (hu : cfStream n < u)
    (h1 : (a : ℝ) < l) (h2 : u ≤ a + 1) (hl' : l' ≤ 1 / (u - a)) (hu' : 1 / (l - a) ≤ u') :
    cfA n = a ∧ l' < cfStream (n + 1) ∧ cfStream (n + 1) < u' := by
  have hx0 : (0 : ℝ) ≤ cfStream n := by
    have : (0 : ℝ) ≤ a := Nat.cast_nonneg a
    linarith
  have hfl : ⌊cfStream n⌋ = (a : ℤ) := by
    rw [Int.floor_eq_iff]
    push_cast
    constructor <;> linarith
  have hfl' : cfA n = a := by
    unfold cfA
    rw [Nat.floor_eq_iff hx0]
    constructor <;> linarith
  refine ⟨hfl', ?_, ?_⟩
  · have e : cfStream (n + 1) = (cfStream n - a)⁻¹ := by
      rw [cfStream, Int.fract, hfl]; simp
    rw [e]
    refine lt_of_le_of_lt hl' ?_
    rw [one_div]
    exact inv_strictAnti₀ (by linarith) (by linarith)
  · have e : cfStream (n + 1) = (cfStream n - a)⁻¹ := by
      rw [cfStream, Int.fract, hfl]; simp
    rw [e]
    refine lt_of_lt_of_le ?_ hu'
    rw [one_div]
    exact inv_strictAnti₀ (by linarith) (by linarith)

theorem floor_final (n a : ℕ) (l u : ℝ) (hl : l < cfStream n) (hu : cfStream n < u)
    (h1 : (a : ℝ) ≤ l) (h2 : u ≤ a + 1) : cfA n = a := by
  have hx0 : (0 : ℝ) ≤ cfStream n := by
    have : (0 : ℝ) ≤ a := Nat.cast_nonneg a
    linarith
  unfold cfA
  rw [Nat.floor_eq_iff hx0]
  constructor <;> linarith

theorem enclosure : (176251/111202 : ℝ) < cfStream 0 ∧ cfStream 0 < (301994/190537 : ℝ) := by
  constructor
  · have := lt_logb_of_pow_lt 176251 111202 (by norm_num) (by decide +kernel)
    simpa [cfStream] using this
  · have := logb_lt_of_lt_pow 301994 190537 (by norm_num) (by decide +kernel)
    simpa [cfStream] using this

theorem cfA_vals : cfA 0 = 1 ∧ cfA 1 = 1 ∧ cfA 2 = 1 ∧ cfA 3 = 2 ∧ cfA 4 = 2 ∧ cfA 5 = 3 ∧
    cfA 6 = 1 ∧ cfA 7 = 5 ∧ cfA 8 = 2 ∧ cfA 9 = 23 ∧ cfA 10 = 2 ∧ cfA 11 = 2 := by
  have b0 := enclosure
  obtain ⟨a0, bl1, bu1⟩ := step 0 1 (176251/111202 : ℝ) (301994/190537 : ℝ) (190537/111457 : ℝ) (111202/65049 : ℝ) b0.1 b0.2 (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have b1 := And.intro bl1 bu1
  obtain ⟨a1, bl2, bu2⟩ := step 1 1 (190537/111457 : ℝ) (111202/65049 : ℝ) (65049/46153 : ℝ) (111457/79080 : ℝ) b1.1 b1.2 (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have b2 := And.intro bl2 bu2
  obtain ⟨a2, bl3, bu3⟩ := step 2 1 (65049/46153 : ℝ) (111457/79080 : ℝ) (79080/32377 : ℝ) (46153/18896 : ℝ) b2.1 b2.2 (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have b3 := And.intro bl3 bu3
  obtain ⟨a3, bl4, bu4⟩ := step 3 2 (79080/32377 : ℝ) (46153/18896 : ℝ) (18896/8361 : ℝ) (32377/14326 : ℝ) b3.1 b3.2 (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have b4 := And.intro bl4 bu4
  obtain ⟨a4, bl5, bu5⟩ := step 4 2 (18896/8361 : ℝ) (32377/14326 : ℝ) (14326/3725 : ℝ) (8361/2174 : ℝ) b4.1 b4.2 (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have b5 := And.intro bl5 bu5
  obtain ⟨a5, bl6, bu6⟩ := step 5 3 (14326/3725 : ℝ) (8361/2174 : ℝ) (2174/1839 : ℝ) (3725/3151 : ℝ) b5.1 b5.2 (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have b6 := And.intro bl6 bu6
  obtain ⟨a6, bl7, bu7⟩ := step 6 1 (2174/1839 : ℝ) (3725/3151 : ℝ) (3151/574 : ℝ) (1839/335 : ℝ) b6.1 b6.2 (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have b7 := And.intro bl7 bu7
  obtain ⟨a7, bl8, bu8⟩ := step 7 5 (3151/574 : ℝ) (1839/335 : ℝ) (335/164 : ℝ) (574/281 : ℝ) b7.1 b7.2 (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have b8 := And.intro bl8 bu8
  obtain ⟨a8, bl9, bu9⟩ := step 8 2 (335/164 : ℝ) (574/281 : ℝ) (281/12 : ℝ) (164/7 : ℝ) b8.1 b8.2 (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have b9 := And.intro bl9 bu9
  obtain ⟨a9, bl10, bu10⟩ := step 9 23 (281/12 : ℝ) (164/7 : ℝ) (7/3 : ℝ) (12/5 : ℝ) b9.1 b9.2 (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have b10 := And.intro bl10 bu10
  obtain ⟨a10, bl11, bu11⟩ := step 10 2 (7/3 : ℝ) (12/5 : ℝ) (5/2 : ℝ) (3 : ℝ) b10.1 b10.2 (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have b11 := And.intro bl11 bu11
  have a11 := floor_final 11 2 (5/2 : ℝ) (3 : ℝ) b11.1 b11.2 (by norm_num) (by norm_num)
  exact ⟨a0, a1, a2, a3, a4, a5, a6, a7, a8, a9, a10, a11⟩


theorem cfA_zero : cfA 0 = 1 := cfA_vals.1

theorem cfA_one : cfA 1 = 1 := cfA_vals.2.1

theorem stdWord_isStep : ∀ j, IsStepWord (stdWord j)
  | 0 => ⟨by simp [stdWord], by simp [stdWord]⟩
  | 1 => ⟨by simp [stdWord], by simp [stdWord]⟩
  | j + 2 => by
    have ih := stdWord_isStep j
    have ih1 := stdWord_isStep (j + 1)
    rw [stdWord]
    refine ⟨fun h => ih.1 (List.append_eq_nil_iff.mp h).2, fun e he => ?_⟩
    rcases List.mem_append.mp he with h | h
    · obtain ⟨l, hl, hel⟩ := List.mem_flatten.mp h
      obtain rfl := List.eq_of_mem_replicate hl
      exact ih1.2 e hel
    · exact ih.2 e h

theorem sizes_aux : ∀ j, ((stdWord j).length = convDen j ∧ (stdWord j).sum = convNum j) ∧
    ((stdWord (j + 1)).length = convDen (j + 1) ∧ (stdWord (j + 1)).sum = convNum (j + 1))
  | 0 => by
    refine ⟨⟨?_, ?_⟩, ?_, ?_⟩ <;>
      simp [stdWord, convDen, convNum, cfA_zero, cfA_one]
  | j + 1 => by
    obtain ⟨_, h1⟩ := sizes_aux j
    obtain ⟨h2, h3⟩ := (sizes_aux j).1
    refine ⟨h1, ?_, ?_⟩
    · rw [stdWord, List.length_append, length_flatten_replicate, h1.1, h2, convDen]
    · rw [stdWord, List.sum_append, sum_flatten_replicate, h1.2, h3, convNum]

theorem sizes : ladderSizes := fun j => (sizes_aux j).1

theorem convNum_pos (j : ℕ) : 1 ≤ convNum j := by
  rw [← (sizes j).2]
  exact (stdWord_isStep j).one_le_sum

theorem bilin_pow (G : List ℕ → ℤ)
    (hG : ∀ u v, G (u ++ v) = 3 ^ v.length * G u + 2 ^ u.sum * G v) (u v : List ℕ) :
    ∀ a : ℕ, G ((List.replicate a u).flatten ++ v) =
      (∑ t ∈ Finset.range a, (3 : ℤ) ^ ((a - 1 - t) * u.length + v.length) * 2 ^ (t * u.sum)) *
        G u + 2 ^ (a * u.sum) * G v
  | 0 => by simp
  | a + 1 => by
    have hs : ∑ t ∈ Finset.range a,
        (3 : ℤ) ^ ((a + 1 - 1 - (t + 1)) * u.length + v.length) * 2 ^ ((t + 1) * u.sum) =
        2 ^ u.sum * ∑ t ∈ Finset.range a,
          (3 : ℤ) ^ ((a - 1 - t) * u.length + v.length) * 2 ^ (t * u.sum) := by
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro t _
      have : a + 1 - 1 - (t + 1) = a - 1 - t := by omega
      rw [this, add_mul, one_mul, pow_add]
      ring
    rw [List.replicate_succ, List.flatten_cons, List.append_assoc, hG,
      bilin_pow G hG u v a, List.length_append, length_flatten_replicate,
      Finset.sum_range_succ', hs]
    simp only [Nat.add_sub_cancel, Nat.sub_zero, zero_mul, pow_zero, mul_one, add_mul, pow_add]
    ring

theorem rec_aux (G : List ℕ → ℤ)
    (hG : ∀ u v, G (u ++ v) = 3 ^ v.length * G u + 2 ^ u.sum * G v) (k : ℕ) :
    G (stdWord (k + 2)) = contC (k + 2) * G (stdWord (k + 1)) +
      contD (k + 2) * G (stdWord k) := by
  rw [stdWord, bilin_pow G hG, (sizes (k + 1)).1, (sizes (k + 1)).2, (sizes k).1]
  rfl

theorem continuant : continuantRecursion := by
  intro j hj
  obtain ⟨k, rfl⟩ : ∃ k, j = k + 2 := ⟨j - 2, by omega⟩
  exact ⟨rec_aux wordRho wordRho_append k, rec_aux wordDenom wordDenom_append k⟩

theorem wronsk_aux : ∀ j : ℕ, rhoL (j + 1) * denomL j - rhoL j * denomL (j + 1) =
    (-1) ^ (j + 1) * 2 ^ (convNum (j + 1) + convNum j - 2)
  | 0 => by
    have h1 : convNum 1 = 2 := by simp [convNum, cfA_zero, cfA_one]
    have h0 : convNum 0 = 1 := by simp [convNum, cfA_zero]
    rw [h1, h0]
    simp [rhoL, denomL, wordRho, wordDenom, stdWord]
  | j + 1 => by
    have ih := wronsk_aux j
    have h1 := rec_aux wordRho wordRho_append j
    have h2 := rec_aux wordDenom wordDenom_append j
    have e : rhoL (j + 2) * denomL (j + 1) - rhoL (j + 1) * denomL (j + 2) =
        - contD (j + 2) * (rhoL (j + 1) * denomL j - rhoL j * denomL (j + 1)) := by
      simp only [rhoL, denomL]
      rw [h1, h2]
      ring
    have hp : convNum (j + 2) = cfA (j + 2) * convNum (j + 1) + convNum j := rfl
    have hge := convNum_pos (j + 1)
    have hge' := convNum_pos j
    rw [e, ih, show contD (j + 2) = 2 ^ (cfA (j + 2) * convNum (j + 1)) from rfl]
    show _ = (-1) ^ (j + 2) * 2 ^ (convNum (j + 2) + convNum (j + 1) - 2)
    have : convNum (j + 2) + convNum (j + 1) - 2 =
        (convNum (j + 1) + convNum j - 2) + cfA (j + 2) * convNum (j + 1) := by omega
    rw [this, pow_add, pow_succ, pow_succ]
    ring

theorem wronsk : ladderWronskian := by
  intro j hj
  obtain ⟨k, rfl⟩ : ∃ k, j = k + 1 := ⟨j - 1, by omega⟩
  exact wronsk_aux k


theorem denomL_eq (j : ℕ) : denomL j = 2 ^ convNum j - 3 ^ convDen j := by
  simp only [denomL, wordDenom, (sizes j).1, (sizes j).2]

theorem denomL_odd (j : ℕ) : Odd (denomL j) := wordDenom_odd (stdWord_isStep j)

theorem denomL_not_three_dvd (j : ℕ) : ¬ (3 : ℤ) ∣ denomL j :=
  wordDenom_not_three_dvd (stdWord_isStep j)

theorem residue : residueClosedForm := by
  intro j hj
  obtain ⟨k, rfl⟩ : ∃ k, j = k + 1 := ⟨j - 1, by omega⟩
  have hw := wronsk_aux k
  have hodd := denomL_odd (k + 1)
  have hk : k + 1 - 1 = k := rfl
  rw [hk]
  refine ⟨?_, fun y hy => ?_⟩
  · have h1 : (Int.gcd (denomL (k + 1)) (denomL k) : ℤ) ∣ denomL (k + 1) := Int.gcd_dvd_left _ _
    have h2 : (Int.gcd (denomL (k + 1)) (denomL k) : ℤ) ∣ denomL k := Int.gcd_dvd_right _ _
    have h3 : (Int.gcd (denomL (k + 1)) (denomL k) : ℤ) ∣
        (-1) ^ (k + 1) * 2 ^ (convNum (k + 1) + convNum k - 2) := by
      rw [← hw]
      exact dvd_sub (dvd_mul_of_dvd_right h2 _) (dvd_mul_of_dvd_right h1 _)
    have h4 : Int.gcd (denomL (k + 1)) (denomL k) ∣ 2 ^ (convNum (k + 1) + convNum k - 2) := by
      have := Int.natCast_dvd.mp h3
      simpa [Int.natAbs_mul, Int.natAbs_pow] using this
    have h5 : ¬ 2 ∣ Int.gcd (denomL (k + 1)) (denomL k) := by
      intro h
      have : (2 : ℤ) ∣ denomL (k + 1) :=
        dvd_trans (Int.natCast_dvd_natCast.mpr h) h1
      exact (Int.not_even_iff_odd.mpr hodd) (even_iff_two_dvd.mpr this)
    have h6 : Nat.Coprime (Int.gcd (denomL (k + 1)) (denomL k)) 2 :=
      ((Nat.Prime.coprime_iff_not_dvd Nat.prime_two).mpr h5).symm
    exact Nat.Coprime.eq_one_of_dvd (h6.pow_right _) h4
  · have h1 : denomL (k + 1) ∣
        (-1) ^ (k + 1) * 2 ^ (convNum (k + 1) + convNum k - 2) - rhoL (k + 1) * denomL k := by
      rw [← hw]
      exact ⟨-rhoL k, by ring⟩
    have h2 : rhoL (k + 1) * denomL k ≡
        (-1) ^ (k + 1) * 2 ^ (convNum (k + 1) + convNum k - 2) [ZMOD denomL (k + 1)] :=
      (Int.modEq_iff_dvd).mpr h1
    calc rhoL (k + 1) = rhoL (k + 1) * 1 := (mul_one _).symm
      _ ≡ rhoL (k + 1) * (denomL k * y) [ZMOD denomL (k + 1)] := (hy.symm).mul_left _
      _ = (rhoL (k + 1) * denomL k) * y := by ring
      _ ≡ _ [ZMOD denomL (k + 1)] := h2.mul_right _

theorem prefix_succ (j : ℕ) (hj : 1 ≤ j) : stdWord j <+: stdWord (j + 1) := by
  obtain ⟨k, rfl⟩ : ∃ k, j = k + 1 := ⟨j - 1, by omega⟩
  obtain ⟨a, ha⟩ : ∃ a, cfA (k + 2) = a + 1 := ⟨cfA (k + 2) - 1, by have := cfA_pos k; omega⟩
  refine ⟨(List.replicate a (stdWord (k + 1))).flatten ++ stdWord k, ?_⟩
  simp [stdWord, ha, List.replicate_succ]

theorem prefix_lt (i : ℕ) (hi : 1 ≤ i) : ∀ j, i < j → stdWord i <+: stdWord j := by
  intro j hj
  induction j, hj using Nat.le_induction with
  | base => exact prefix_succ i hi
  | succ j hij ih => exact ih.trans (prefix_succ j (by omega))

theorem tail_eq (i j : ℕ) (hi : 1 ≤ i) (hij : i < j) :
    stdWord j = stdWord i ++ tailWord i j := by
  have := (List.prefix_iff_eq_append.mp (prefix_lt i hi j hij))
  exact this.symm

theorem tail_succ (i : ℕ) (hi : 1 ≤ i) :
    tailWord i (i + 1) = (List.replicate (cfA (i + 1) - 1) (stdWord i)).flatten ++
      stdWord (i - 1) := by
  obtain ⟨k, rfl⟩ : ∃ k, i = k + 1 := ⟨i - 1, by omega⟩
  obtain ⟨a, ha⟩ : ∃ a, cfA (k + 2) = a + 1 := ⟨cfA (k + 2) - 1, by have := cfA_pos k; omega⟩
  show List.drop _ (stdWord (k + 2)) = _
  rw [stdWord, ha, List.replicate_succ, List.flatten_cons, List.append_assoc,
    List.drop_left' rfl]
  simp

theorem tail_step (i j : ℕ) (hi : 1 ≤ i) (hij : i + 1 < j) :
    tailWord i j = tailWord i (j - 1) ++
      (List.replicate (cfA j - 1) (stdWord (j - 1))).flatten ++ stdWord (j - 2) := by
  obtain ⟨k, rfl⟩ : ∃ k, j = k + 2 := ⟨j - 2, by omega⟩
  obtain ⟨a, ha⟩ : ∃ a, cfA (k + 2) = a + 1 := ⟨cfA (k + 2) - 1, by have := cfA_pos k; omega⟩
  have e : stdWord (k + 2) = stdWord i ++ (tailWord i (k + 1) ++
      ((List.replicate a (stdWord (k + 1))).flatten ++ stdWord k)) := by
    have h1 := tail_eq i (k + 1) hi (by omega)
    have e0 : stdWord (k + 2) = stdWord (k + 1) ++
        ((List.replicate a (stdWord (k + 1))).flatten ++ stdWord k) := by
      rw [stdWord, ha, List.replicate_succ, List.flatten_cons, List.append_assoc]
    calc stdWord (k + 2) = stdWord (k + 1) ++
          ((List.replicate a (stdWord (k + 1))).flatten ++ stdWord k) := e0
      _ = (stdWord i ++ tailWord i (k + 1)) ++
          ((List.replicate a (stdWord (k + 1))).flatten ++ stdWord k) := by rw [← h1]
      _ = _ := by simp
  show List.drop _ (stdWord (k + 2)) = _
  rw [e, List.drop_left' rfl, ha]
  simp

theorem renorm : selfSimilarRenormalization := by
  intro i j hi hij
  refine ⟨prefix_lt i hi j hij, fun h => ?_, fun h => ?_, ?_⟩
  · subst h
    exact tail_succ i hi
  · exact tail_step i j hi h
  · have e := tail_eq i j hi hij
    have hl : (tailWord i j).length = convDen j - convDen i := by
      simp only [tailWord, List.length_drop, (sizes i).1, (sizes j).1]
    have h1 : rhoL j = 3 ^ (convDen j - convDen i) * rhoL i +
        2 ^ convNum i * wordRho (tailWord i j) := by
      show wordRho (stdWord j) = _
      rw [e, wordRho_append, hl, (sizes i).2]
      rfl
    rw [h1]
    refine (Int.modEq_iff_dvd).mpr ⟨-wordRho (tailWord i j), ?_⟩
    rw [denomL_eq]
    ring


theorem dvd_pow_sub_one (M c : ℤ) (hc : IsCoprime M c) (u v : ℕ)
    (huv : c ^ u ≡ c ^ v [ZMOD M]) (h : v ≤ u) : M ∣ c ^ (u - v) - 1 := by
  have h1 : M ∣ c ^ v * (c ^ (u - v) - 1) := by
    have := (Int.modEq_iff_dvd).mp huv.symm
    have e : c ^ v * (c ^ (u - v) - 1) = c ^ u - c ^ v := by
      rw [mul_sub, ← pow_add, Nat.add_sub_cancel' h, mul_one]
    rw [e]
    exact this
  exact (hc.pow_right (n := v)).dvd_of_dvd_mul_left h1

theorem key (i j : ℕ) (h : convNum j * convDen i ≤ convNum i * convDen j) :
    Int.gcd (denomL i) (denomL j) ∣
      Int.gcd (2 ^ (convNum i * convDen j - convNum j * convDen i) - 1)
        (3 ^ (convNum i * convDen j - convNum j * convDen i) - 1) := by
  set m := Int.gcd (denomL i) (denomL j) with hm
  have hmi : (m : ℤ) ∣ denomL i := Int.gcd_dvd_left _ _
  have hmj : (m : ℤ) ∣ denomL j := Int.gcd_dvd_right _ _
  have hi2 : (2 : ℤ) ^ convNum i ≡ 3 ^ convDen i [ZMOD m] := by
    refine (Int.modEq_iff_dvd).mpr ?_
    have := hmi
    rw [denomL_eq] at this
    exact dvd_sub_comm.mp this
  have hj2 : (2 : ℤ) ^ convNum j ≡ 3 ^ convDen j [ZMOD m] := by
    refine (Int.modEq_iff_dvd).mpr ?_
    have := hmj
    rw [denomL_eq] at this
    exact dvd_sub_comm.mp this
  have hodd : Nat.Coprime m 2 := by
    refine ((Nat.Prime.coprime_iff_not_dvd Nat.prime_two).mpr ?_).symm
    intro h2
    have : (2 : ℤ) ∣ denomL i := dvd_trans (Int.natCast_dvd_natCast.mpr h2) hmi
    exact (Int.not_even_iff_odd.mpr (denomL_odd i)) (even_iff_two_dvd.mpr this)
  have hthree : Nat.Coprime m 3 := by
    refine ((Nat.Prime.coprime_iff_not_dvd Nat.prime_three).mpr ?_).symm
    intro h3
    have : (3 : ℤ) ∣ denomL i := dvd_trans (Int.natCast_dvd_natCast.mpr h3) hmi
    exact denomL_not_three_dvd i this
  have c2 : IsCoprime (m : ℤ) 2 := by
    have := Nat.isCoprime_iff_coprime.mpr hodd
    simpa using this
  have c3 : IsCoprime (m : ℤ) 3 := by
    have := Nat.isCoprime_iff_coprime.mpr hthree
    simpa using this
  have e2 : (2 : ℤ) ^ (convNum i * convDen j) ≡ 2 ^ (convNum j * convDen i) [ZMOD m] := by
    rw [pow_mul, pow_mul]
    calc ((2 : ℤ) ^ convNum i) ^ convDen j ≡ ((3 : ℤ) ^ convDen i) ^ convDen j [ZMOD m] :=
          hi2.pow _
      _ = ((3 : ℤ) ^ convDen j) ^ convDen i := by rw [← pow_mul, ← pow_mul, mul_comm]
      _ ≡ ((2 : ℤ) ^ convNum j) ^ convDen i [ZMOD m] := (hj2.pow _).symm
  have e3 : (3 : ℤ) ^ (convNum i * convDen j) ≡ 3 ^ (convNum j * convDen i) [ZMOD m] := by
    rw [pow_mul', pow_mul']
    calc ((3 : ℤ) ^ convDen j) ^ convNum i ≡ ((2 : ℤ) ^ convNum j) ^ convNum i [ZMOD m] :=
          (hj2.pow _).symm
      _ = ((2 : ℤ) ^ convNum i) ^ convNum j := by rw [← pow_mul, ← pow_mul, mul_comm]
      _ ≡ ((3 : ℤ) ^ convDen i) ^ convNum j [ZMOD m] := (hi2.pow _)
  have d2 := dvd_pow_sub_one m 2 c2 _ _ e2 h
  have d3 := dvd_pow_sub_one m 3 c3 _ _ e3 h
  exact Int.dvd_gcd d2 d3

theorem crossLevel_div : ∀ i j : ℕ,
    Int.gcd (denomL i) (denomL j) ∣
      Int.gcd (2 ^ (Int.natAbs ((convNum i : ℤ) * convDen j - convNum j * convDen i)) - 1)
        (3 ^ (Int.natAbs ((convNum i : ℤ) * convDen j - convNum j * convDen i)) - 1) := by
  intro i j
  rcases le_total (convNum j * convDen i) (convNum i * convDen j) with h | h
  · have e : (convNum i : ℤ) * convDen j - convNum j * convDen i =
        ((convNum i * convDen j - convNum j * convDen i : ℕ) : ℤ) := by
      push_cast [Nat.cast_sub h]
      ring
    rw [e, Int.natAbs_natCast]
    exact key i j h
  · have e : (convNum i : ℤ) * convDen j - convNum j * convDen i =
        -((convNum j * convDen i - convNum i * convDen j : ℕ) : ℤ) := by
      push_cast [Nat.cast_sub h]
      ring
    rw [e, Int.natAbs_neg, Int.natAbs_natCast, Int.gcd_comm (denomL i)]
    exact key j i h


theorem denomL_eq_pos (p q : ℕ) (h : 3 ^ q < 2 ^ p) :
    (2 : ℤ) ^ p - 3 ^ q = ((2 ^ p - 3 ^ q : ℕ) : ℤ) := by
  rw [Nat.cast_sub h.le]
  push_cast
  ring

theorem gcd_instance : Int.gcd (denomL 4) (denomL 11) = 23 := by
  obtain ⟨a0, a1, a2, a3, a4, a5, a6, a7, a8, a9, a10, a11⟩ := cfA_vals
  have p4 : convNum 4 = 19 := by simp [convNum, a0, a1, a2, a3, a4]
  have q4 : convDen 4 = 12 := by simp [convDen, a1, a2, a3, a4]
  have p11 : convNum 11 = 125743 := by
    simp [convNum, a0, a1, a2, a3, a4, a5, a6, a7, a8, a9, a10, a11]
  have q11 : convDen 11 = 79335 := by
    simp [convDen, a1, a2, a3, a4, a5, a6, a7, a8, a9, a10, a11]
  rw [denomL_eq, denomL_eq, p4, q4, p11, q11,
    denomL_eq_pos 125743 79335 (by decide +kernel)]
  have : (2 : ℤ) ^ 19 - 3 ^ 12 = -((7153 : ℕ) : ℤ) := by norm_num
  rw [this, Int.gcd_comm, Int.gcd_neg, Int.gcd_natCast_natCast]
  decide +kernel

theorem claim : statement :=
  ⟨sizes, fun u v => ⟨wordDenom_append u v, wordRho_append u v⟩, continuant, wronsk, residue,
    renorm, crossLevel_div,
    fun j => by rw [Int.gcd_comm]; exact (residue (j + 1) (by omega)).1, gcd_instance⟩

end Collatz.L337
