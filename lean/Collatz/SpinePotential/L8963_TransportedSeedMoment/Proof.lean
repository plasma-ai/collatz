/-
Collatz/SpinePotential/L8963_TransportedSeedMoment/Proof.lean -- proof of
claim L8963.

Wiki claim: wiki/theory/spine_potential/L8963_transported_seed_moment (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Integer dynamics of the shortcut map: the shift identity
  `T^i(x + c 2^i) = T^i(x) + c 3^(o_i(x))`, hence the first `K` parities of
  `x` depend only on `x mod 2^K`, and the band bounds
  `3^o <= T^K(m) < 2 * 3^o` on `[2^K, 2^(K+1))`.
* The exact first-`K` parity bijection (`sum_parity_prod`) summing any
  product of per-parity weights over a residue system modulo `2^K`.
* The product estimate (CRT): the lower bound from `a >= 1` and the
  bijection; the upper bound from the expansion of `a(n)` in the divisors
  `3^j | n + 1`, each of which meets a block in a set injecting into the
  residues modulo `2^t` with `t = K - floor(log_2 3^j)`.
* The rational exponent certificates and `r_gamma < 1` at
  `gamma = 109/200`.
* The band moment sums of the transported source: the finite `59/200`
  moment from (CRT), (Z) and the geometric ratio `B < 1`, and the
  divergent power moments from the exact lower band sums.
-/
import Collatz.SpinePotential.L8963_TransportedSeedMoment.Statement

open scoped ENNReal

namespace Collatz.L8963

theorem T_eq (x : ℕ) : collatzT x = 3 ^ (x % 2) * (x / 2) + 2 * (x % 2) := by
  unfold collatzT
  rcases Nat.mod_two_eq_zero_or_one x with h | h
  · simp [h]
  · simp only [h]; simp; omega

theorem oddCount_eq_sum (t m : ℕ) :
    oddCount t m = ∑ i ∈ Finset.range t, collatzT^[i] m % 2 := by
  unfold oddCount
  rw [Finset.card_filter]
  refine Finset.sum_congr rfl fun i _ => ?_
  rcases Nat.mod_two_eq_zero_or_one (collatzT^[i] m) with h | h <;> simp [h]

theorem oddCount_succ_front (t x : ℕ) :
    oddCount (t + 1) x = x % 2 + oddCount t (collatzT x) := by
  rw [oddCount_eq_sum, oddCount_eq_sum, Finset.sum_range_succ' _ t, add_comm]
  simp [Function.iterate_succ_apply]

theorem oddCount_succ (t x : ℕ) :
    oddCount (t + 1) x = oddCount t x + collatzT^[t] x % 2 := by
  rw [oddCount_eq_sum, oddCount_eq_sum, Finset.sum_range_succ]

theorem iterate_shift (i : ℕ) : ∀ x c : ℕ,
    collatzT^[i] (x + c * 2 ^ i) = collatzT^[i] x + c * 3 ^ oddCount i x := by
  induction i with
  | zero => intro x c; simp [oddCount]
  | succ i ih =>
    intro x c
    have h1 : collatzT (x + c * 2 ^ (i + 1)) = collatzT x + (3 ^ (x % 2) * c) * 2 ^ i := by
      rw [T_eq, T_eq]
      have h0 : c * 2 ^ (i + 1) = 2 * (c * 2 ^ i) := by ring
      have h2 : (x + c * 2 ^ (i + 1)) % 2 = x % 2 := by
        rw [h0]; omega
      have h3 : (x + c * 2 ^ (i + 1)) / 2 = x / 2 + c * 2 ^ i := by
        rw [h0]; omega
      rw [h2, h3]; ring
    rw [Function.iterate_succ_apply, h1, ih, oddCount_succ_front, Function.iterate_succ_apply]
    rw [pow_add]; ring

theorem iterate_mod_two {i K : ℕ} (hi : i < K) (x : ℕ) :
    collatzT^[i] x % 2 = collatzT^[i] (x % 2 ^ K) % 2 := by
  have h1 : x = x % 2 ^ K + (x / 2 ^ K * 2 ^ (K - i)) * 2 ^ i := by
    have : (x / 2 ^ K * 2 ^ (K - i)) * 2 ^ i = 2 ^ K * (x / 2 ^ K) := by
      rw [mul_assoc, ← pow_add, Nat.sub_add_cancel hi.le]; ring
    rw [this]; exact (Nat.mod_add_div x (2 ^ K)).symm
  conv_lhs => rw [h1]
  rw [iterate_shift]
  have : 2 ∣ 2 ^ (K - i) := dvd_pow_self 2 (by omega)
  obtain ⟨k, hk⟩ := this
  rw [hk]
  have : x / 2 ^ K * (2 * k) * 3 ^ oddCount i (x % 2 ^ K) = 2 * (x / 2 ^ K * k * 3 ^ oddCount i (x % 2 ^ K)) := by ring
  rw [this]; omega

theorem oddCount_mod (K x : ℕ) : oddCount K x = oddCount K (x % 2 ^ K) := by
  rw [oddCount_eq_sum, oddCount_eq_sum]
  exact Finset.sum_congr rfl fun i hi => iterate_mod_two (Finset.mem_range.mp hi) x

theorem iterate_lt_pow_oddCount (K : ℕ) : ∀ r : ℕ, r < 2 ^ K →
    collatzT^[K] r < 3 ^ oddCount K r := by
  induction K with
  | zero => intro r hr; have : r = 0 := by simpa using hr
            subst this; simp [oddCount]
  | succ K ih =>
    intro r hr
    have hq : r / 2 < 2 ^ K := by rw [pow_succ] at hr; omega
    rw [Function.iterate_succ_apply, oddCount_succ_front]
    set w := collatzT r with hw
    have hwdef : w = 3 ^ (r % 2) * (r / 2) + 2 * (r % 2) := T_eq r
    have hwc : w / 2 ^ K < 3 ^ (r % 2) := by
      rcases Nat.mod_two_eq_zero_or_one r with h | h
      · rw [h] at hwdef ⊢; simp at hwdef ⊢
        rw [hwdef]; exact Nat.div_lt_of_lt_mul (by omega)
      · rw [h] at hwdef ⊢; simp at hwdef ⊢
        have : w < 3 * 2 ^ K := by omega
        have := Nat.div_lt_of_lt_mul (m := w) (n := 2 ^ K) (k := 3) (by linarith)
        omega
    have e1 : w = w % 2 ^ K + (w / 2 ^ K) * 2 ^ K := by
      have := Nat.mod_add_div w (2 ^ K); linarith
    have ho : oddCount K (w % 2 ^ K) = oddCount K w := (oddCount_mod K w).symm
    have hu := ih (w % 2 ^ K) (Nat.mod_lt _ (by positivity))
    rw [ho] at hu
    have hsh := iterate_shift K (w % 2 ^ K) (w / 2 ^ K)
    rw [← e1, ho] at hsh
    rw [hsh, pow_add]
    calc collatzT^[K] (w % 2 ^ K) + w / 2 ^ K * 3 ^ oddCount K w
        < 3 ^ oddCount K w + w / 2 ^ K * 3 ^ oddCount K w := by omega
      _ = (1 + w / 2 ^ K) * 3 ^ oddCount K w := by ring
      _ ≤ 3 ^ (r % 2) * 3 ^ oddCount K w := by
          apply Nat.mul_le_mul_right; omega

theorem band_iterate {K m : ℕ} (h1 : 2 ^ K ≤ m) (h2 : m < 2 ^ (K + 1)) :
    3 ^ oddCount K m ≤ collatzT^[K] m ∧ collatzT^[K] m < 2 * 3 ^ oddCount K m := by
  have hr : m - 2 ^ K < 2 ^ K := by rw [pow_succ] at h2; omega
  have hm : m = (m - 2 ^ K) + 1 * 2 ^ K := by omega
  have hmod : m % 2 ^ K = m - 2 ^ K := by
    conv_lhs => rw [hm]
    rw [one_mul, Nat.add_mod_right, Nat.mod_eq_of_lt hr]
  have ho : oddCount K m = oddCount K (m - 2 ^ K) := by
    rw [oddCount_mod K m, hmod]
  have hsh := iterate_shift K (m - 2 ^ K) 1
  rw [← hm, ← ho] at hsh
  have hlt := iterate_lt_pow_oddCount K (m - 2 ^ K) hr
  rw [← ho] at hlt
  omega

theorem sum_range_two_mul (M : ℕ) (g : ℕ → ℝ) :
    ∑ r ∈ Finset.range (M * 2), g r = ∑ q ∈ Finset.range M, (g (2 * q) + g (2 * q + 1)) := by
  induction M with
  | zero => simp
  | succ M ih =>
    rw [show (M + 1) * 2 = M * 2 + 1 + 1 by ring, Finset.sum_range_succ, Finset.sum_range_succ,
      ih, Finset.sum_range_succ]
    rw [show M * 2 = 2 * M by ring]; ring

theorem sum_affine_perm (M c e : ℕ) (hc : Nat.Coprime M c) (H : ℕ → ℝ)
    (hH : ∀ x, H x = H (x % M)) (hM : 0 < M) :
    ∑ q ∈ Finset.range M, H (c * q + e) = ∑ q ∈ Finset.range M, H q := by
  set f : ℕ → ℕ := fun q => (c * q + e) % M with hf
  have inj : Set.InjOn f (Finset.range M : Set ℕ) := by
    intro q hq q' hq' h
    simp only [Finset.coe_range, Set.mem_Iio] at hq hq'
    have h1 : c * q ≡ c * q' [MOD M] := Nat.ModEq.add_right_cancel' e h
    have h2 : q ≡ q' [MOD M] := Nat.ModEq.cancel_left_of_coprime (Nat.Coprime.gcd_eq_one hc) h1
    unfold Nat.ModEq at h2
    rwa [Nat.mod_eq_of_lt hq, Nat.mod_eq_of_lt hq'] at h2
  have himg : (Finset.range M).image f = Finset.range M := by
    apply Finset.eq_of_subset_of_card_le
    · intro x hx
      obtain ⟨q, _, rfl⟩ := Finset.mem_image.mp hx
      exact Finset.mem_range.mpr (Nat.mod_lt _ hM)
    · rw [Finset.card_image_of_injOn inj]
  calc ∑ q ∈ Finset.range M, H (c * q + e)
      = ∑ q ∈ Finset.range M, H (f q) := Finset.sum_congr rfl fun q _ => hH _
    _ = ∑ x ∈ (Finset.range M).image f, H x := (Finset.sum_image inj).symm
    _ = ∑ q ∈ Finset.range M, H q := by rw [himg]

theorem sum_parity_prod (K : ℕ) : ∀ f : ℕ → ℕ → ℝ,
    ∑ r ∈ Finset.range (2 ^ K), ∏ i ∈ Finset.range K, f i (collatzT^[i] r % 2) =
      ∏ i ∈ Finset.range K, (f i 0 + f i 1) := by
  induction K with
  | zero => intro f; simp
  | succ K ih =>
    intro f
    set H : ℕ → ℝ := fun x => ∏ i ∈ Finset.range K, f (i + 1) (collatzT^[i] x % 2) with hHdef
    have hH : ∀ x, H x = H (x % 2 ^ K) := by
      intro x
      exact Finset.prod_congr rfl fun i hi => by
        rw [iterate_mod_two (Finset.mem_range.mp hi) x]
    have hterm : ∀ r, ∏ i ∈ Finset.range (K + 1), f i (collatzT^[i] r % 2) =
        H (collatzT r) * f 0 (r % 2) := by
      intro r
      rw [Finset.prod_range_succ']
      simp [hHdef, Function.iterate_succ_apply]
    rw [pow_succ, Finset.sum_congr rfl fun r _ => hterm r, sum_range_two_mul,
      Finset.prod_range_succ']
    have h2 : ∀ q, H (collatzT (2 * q)) * f 0 (2 * q % 2) +
        H (collatzT (2 * q + 1)) * f 0 ((2 * q + 1) % 2) = H q * f 0 0 + H (3 * q + 2) * f 0 1 := by
      intro q
      rw [T_eq, T_eq]
      have a1 : 2 * q % 2 = 0 := by omega
      have a2 : (2 * q + 1) % 2 = 1 := by omega
      have a3 : 2 * q / 2 = q := by omega
      have a4 : (2 * q + 1) / 2 = q := by omega
      rw [a1, a2, a3, a4]; simp
    rw [Finset.sum_congr rfl fun q _ => h2 q, Finset.sum_add_distrib, ← Finset.sum_mul,
      ← Finset.sum_mul,
      sum_affine_perm (2 ^ K) 3 2 (Nat.Coprime.pow_left _ (by norm_num)) H hH (by positivity),
      ih (fun i => f (i + 1))]
    ring


theorem block_sum_periodic (K : ℕ) (G : ℕ → ℝ) (hG : ∀ n, G n = G (n % 2 ^ K)) :
    ∑ n ∈ Finset.Ico (2 ^ K) (2 ^ (K + 1)), G n = ∑ r ∈ Finset.range (2 ^ K), G r := by
  rw [Finset.sum_Ico_eq_sum_range, show 2 ^ (K + 1) - 2 ^ K = 2 ^ K by rw [pow_succ]; omega]
  refine Finset.sum_congr rfl fun k hk => ?_
  rw [hG (2 ^ K + k), hG k, Nat.add_mod_left]

/-- The weight `c` of a parity bit: `1/2` for even, `3/2` for odd. -/
noncomputable def bitW (p : ℝ) (b : ℕ) : ℝ := (if b = 0 then (1 / 2 : ℝ) else 3 / 2) ^ p

theorem branchProd_eq (K : ℕ) (p : ℕ → ℝ) (n : ℕ) :
    branchProd K p n = ∏ i ∈ Finset.range K, bitW (p i) (collatzT^[i] n % 2) := rfl

theorem bitW_add (p : ℝ) : bitW p 0 + bitW p 1 = 2 * phi p := by
  unfold bitW phi
  simp only [ite_true, one_ne_zero, ite_false]
  rw [one_div, Real.inv_rpow (by norm_num), ← Real.rpow_neg (by norm_num)]
  ring

theorem sum_branchProd (K : ℕ) (p : ℕ → ℝ) :
    ∑ n ∈ Finset.Ico (2 ^ K) (2 ^ (K + 1)), branchProd K p n = 2 ^ K * phiProd K p := by
  have hper : ∀ n, branchProd K p n = branchProd K p (n % 2 ^ K) := fun n =>
    Finset.prod_congr rfl fun i hi => by
      unfold slope
      rw [iterate_mod_two (Finset.mem_range.mp hi) n]
  rw [block_sum_periodic K _ hper]
  simp only [branchProd_eq]
  rw [sum_parity_prod K (fun i b => bitW (p i) b)]
  unfold phiProd
  rw [Finset.prod_congr rfl fun i _ => bitW_add (p i), Finset.prod_mul_distrib]
  simp

theorem rpow_three_halves_le {γ p : ℝ} (hpγ : p ≤ γ) :
    (3 / 2 : ℝ) ^ p ≤ rGam γ * phi p := by
  have hx : (3 : ℝ) ^ p ≤ (3 : ℝ) ^ γ := Real.rpow_le_rpow_of_exponent_le (by norm_num) hpγ
  have hx0 : 0 < (3 : ℝ) ^ p := Real.rpow_pos_of_pos (by norm_num) p
  have hy : 0 < (2 : ℝ) ^ (-p) := Real.rpow_pos_of_pos (by norm_num) _
  have h1 : (3 / 2 : ℝ) ^ p = (3 : ℝ) ^ p * (2 : ℝ) ^ (-p) := by
    rw [Real.div_rpow (by norm_num) (by norm_num), Real.rpow_neg (by norm_num), div_eq_mul_inv]
  unfold phi rGam
  rw [h1]
  set x := (3 : ℝ) ^ p
  set X := (3 : ℝ) ^ γ
  set y := (2 : ℝ) ^ (-p)
  have hX : 0 < X := lt_of_lt_of_le hx0 hx
  rw [← sub_nonneg]
  have : 2 * X / (1 + X) * ((y + x * y) / 2) - x * y
      = y * (X - x) / (1 + X) := by field_simp; ring
  rw [this]
  exact div_nonneg (mul_nonneg hy.le (by linarith)) (by linarith)

theorem slope_pos (x : ℕ) : 0 < slope x := by
  unfold slope; split_ifs <;> norm_num

theorem slope_le (x : ℕ) : slope x ≤ 3 / 2 := by
  unfold slope; split_ifs <;> norm_num

theorem one_le_rGam {γ : ℝ} (hγ : 0 ≤ γ) : 1 ≤ rGam γ := by
  have hX : 1 ≤ (3 : ℝ) ^ γ := Real.one_le_rpow (by norm_num) hγ
  unfold rGam
  rw [le_div_iff₀ (by linarith)]
  linarith

theorem phi_pos (p : ℝ) : 0 < phi p := by
  unfold phi
  have h1 : 0 < (2 : ℝ) ^ (-p) := Real.rpow_pos_of_pos (by norm_num) _
  have h2 : 0 < (3 / 2 : ℝ) ^ p := Real.rpow_pos_of_pos (by norm_num) _
  positivity

theorem inj_mod {K t e j n n' : ℕ} (h : t + e = K) (hlt : 2 ^ e < 3 ^ j)
    (hn : n ∈ Finset.Ico (2 ^ K) (2 ^ (K + 1))) (hn' : n' ∈ Finset.Ico (2 ^ K) (2 ^ (K + 1)))
    (d : 3 ^ j ∣ n + 1) (d' : 3 ^ j ∣ n' + 1) (hmod : n % 2 ^ t = n' % 2 ^ t) : n = n' := by
  have h1 : ((2 ^ t : ℕ) : ℤ) ∣ (n' : ℤ) - n := (Nat.modEq_iff_dvd).1 hmod
  have h2 : ((3 ^ j : ℕ) : ℤ) ∣ (n' : ℤ) - n := by
    have := dvd_sub (Int.natCast_dvd_natCast.2 d') (Int.natCast_dvd_natCast.2 d)
    simpa using this
  have hcop : IsCoprime ((2 ^ t : ℕ) : ℤ) ((3 ^ j : ℕ) : ℤ) :=
    Nat.isCoprime_iff_coprime.2 (Nat.Coprime.pow _ _ (by norm_num))
  have h3 := hcop.mul_dvd h1 h2
  rw [← Nat.cast_mul] at h3
  have hK : 2 ^ K = 2 ^ t * 2 ^ e := by rw [← pow_add, h]
  have hlt2 : 2 ^ K < 2 ^ t * 3 ^ j := by
    rw [hK]; exact Nat.mul_lt_mul_of_pos_left hlt (by positivity)
  rw [Finset.mem_Ico, pow_succ] at hn hn'
  have hN : (2 ^ K : ℤ) < ((2 ^ t * 3 ^ j : ℕ) : ℤ) := by exact_mod_cast hlt2
  have a1 : (2 ^ K : ℤ) ≤ n := by exact_mod_cast hn.1
  have a2 : (n : ℤ) < 2 ^ K * 2 := by exact_mod_cast hn.2
  have b1 : (2 ^ K : ℤ) ≤ n' := by exact_mod_cast hn'.1
  have b2 : (n' : ℤ) < 2 ^ K * 2 := by exact_mod_cast hn'.2
  have : (n' : ℤ) - n = 0 := by
    apply Int.eq_zero_of_abs_lt_dvd h3
    rw [abs_lt]
    constructor <;> omega
  omega

theorem bitW_nonneg (p : ℝ) (b : ℕ) : 0 ≤ bitW p b := by
  unfold bitW; exact Real.rpow_nonneg (by split_ifs <;> norm_num) _

theorem bitW_le {γ p : ℝ} (hp : 0 ≤ p) (hpγ : p ≤ γ) (b : ℕ) : bitW p b ≤ rGam γ * phi p := by
  refine le_trans ?_ (rpow_three_halves_le hpγ)
  unfold bitW; split_ifs
  · exact Real.rpow_le_rpow (by norm_num) (by norm_num) hp
  · exact le_rfl

theorem two_pow_log_lt {j : ℕ} (hj : 1 ≤ j) : 2 ^ Nat.log 2 (3 ^ j) < 3 ^ j := by
  have h3j : 3 ^ j ≠ 0 := by positivity
  have hle : 2 ^ Nat.log 2 (3 ^ j) ≤ 3 ^ j := Nat.pow_log_le_self 2 h3j
  refine lt_of_le_of_ne hle fun h => ?_
  have h3 : 3 ^ j % 2 = 1 := by rw [Nat.pow_mod]; norm_num
  rcases Nat.eq_zero_or_pos (Nat.log 2 (3 ^ j)) with he0 | hepos
  · rw [he0] at h
    have : 3 ≤ 3 ^ j := by
      calc 3 = 3 ^ 1 := by norm_num
        _ ≤ 3 ^ j := Nat.pow_le_pow_right (by norm_num) hj
    omega
  · have : 2 ∣ 2 ^ Nat.log 2 (3 ^ j) := dvd_pow_self 2 hepos.ne'
    omega

theorem filter_sum_le {γ : ℝ} (hγ : 0 ≤ γ) {K : ℕ} {p : ℕ → ℝ}
    (hp : ∀ i < K, 0 ≤ p i ∧ p i ≤ γ) {j : ℕ} (hj : 1 ≤ j) :
    ∑ n ∈ (Finset.Ico (2 ^ K) (2 ^ (K + 1))).filter (fun n => 3 ^ j ∣ n + 1), branchProd K p n ≤
      2 ^ K * (2 / 3 ^ j * rGam γ ^ ((j : ℝ) * Real.logb 2 3)) * phiProd K p := by
  set e := Nat.log 2 (3 ^ j) with he
  have hgt : 3 ^ j < 2 ^ (e + 1) := Nat.lt_pow_succ_log_self (by norm_num) _
  have hlt : 2 ^ e < 3 ^ j := two_pow_log_lt hj
  set R := rGam γ with hRdef
  have hR1 : 1 ≤ R := one_le_rGam hγ
  have hΦ : 0 ≤ phiProd K p := Finset.prod_nonneg fun i _ => (phi_pos _).le
  have hRpow : 0 ≤ R ^ ((j : ℝ) * Real.logb 2 3) := Real.rpow_nonneg (by linarith) _
  have hrhs : 0 ≤ 2 ^ K * (2 / 3 ^ j * R ^ ((j : ℝ) * Real.logb 2 3)) * phiProd K p :=
    mul_nonneg (mul_nonneg (by positivity) (mul_nonneg (by positivity) hRpow)) hΦ
  by_cases heK : e ≤ K
  · obtain ⟨t, ht⟩ : ∃ t, t + e = K := ⟨K - e, by omega⟩
    set S := (Finset.Ico (2 ^ K) (2 ^ (K + 1))).filter (fun n => 3 ^ j ∣ n + 1) with hS
    set G : ℕ → ℝ := fun n => ∏ i ∈ Finset.range t, bitW (p i) (collatzT^[i] n % 2) with hG
    set Pt : ℝ := ∏ i ∈ Finset.Ico t K, phi (p i) with hPt
    set Pf : ℝ := ∏ i ∈ Finset.range t, phi (p i) with hPf
    have hPtn : 0 ≤ Pt := Finset.prod_nonneg fun i _ => (phi_pos _).le
    have hPfn : 0 ≤ Pf := Finset.prod_nonneg fun i _ => (phi_pos _).le
    have hsplit : ∀ n, branchProd K p n ≤ G n * (R ^ e * Pt) := by
      intro n
      rw [branchProd_eq, ← Finset.prod_range_mul_prod_Ico _ (show t ≤ K by omega)]
      refine mul_le_mul_of_nonneg_left ?_ (Finset.prod_nonneg fun i _ => bitW_nonneg _ _)
      calc ∏ i ∈ Finset.Ico t K, bitW (p i) (collatzT^[i] n % 2)
          ≤ ∏ i ∈ Finset.Ico t K, (R * phi (p i)) := by
            refine Finset.prod_le_prod₀ (fun i _ => bitW_nonneg _ _) (fun i hi => ?_)
            have hiK : i < K := (Finset.mem_Ico.mp hi).2
            exact bitW_le (hp i hiK).1 (hp i hiK).2 _
        _ = R ^ e * Pt := by
            rw [Finset.prod_mul_distrib, Finset.prod_const, Nat.card_Ico]
            congr 2; omega
    have hsumG : ∑ n ∈ S, G n ≤ 2 ^ t * Pf := by
      have hper : ∀ n, G n = G (n % 2 ^ t) := fun n => Finset.prod_congr rfl fun i hi => by
        rw [iterate_mod_two (Finset.mem_range.mp hi) n]
      have hinj : Set.InjOn (fun n => n % 2 ^ t) (S : Set ℕ) := by
        intro n hn n' hn' h
        have hn1 := Finset.mem_filter.mp (Finset.mem_coe.mp hn)
        have hn2 := Finset.mem_filter.mp (Finset.mem_coe.mp hn')
        exact inj_mod ht hlt hn1.1 hn2.1 hn1.2 hn2.2 h
      calc ∑ n ∈ S, G n = ∑ n ∈ S, G (n % 2 ^ t) := Finset.sum_congr rfl fun n _ => hper n
        _ = ∑ x ∈ S.image (fun n => n % 2 ^ t), G x := (Finset.sum_image hinj).symm
        _ ≤ ∑ x ∈ Finset.range (2 ^ t), G x := by
            apply Finset.sum_le_sum_of_subset_of_nonneg
            · intro x hx
              obtain ⟨n, _, rfl⟩ := Finset.mem_image.mp hx
              exact Finset.mem_range.2 (Nat.mod_lt _ (by positivity))
            · intro x _ _; exact Finset.prod_nonneg fun i _ => bitW_nonneg _ _
        _ = 2 ^ t * Pf := by
            rw [hG, sum_parity_prod t (fun i b => bitW (p i) b)]
            rw [Finset.prod_congr rfl fun i _ => bitW_add (p i), Finset.prod_mul_distrib]
            simp [hPf]
    have hexp : (e : ℝ) ≤ (j : ℝ) * Real.logb 2 3 := by
      rw [← Real.logb_pow, Real.le_logb_iff_rpow_le (by norm_num) (by positivity),
        Real.rpow_natCast]
      exact_mod_cast hlt.le
    have hRe : R ^ e ≤ R ^ ((j : ℝ) * Real.logb 2 3) := by
      rw [← Real.rpow_natCast]
      exact Real.rpow_le_rpow_of_exponent_le hR1 hexp
    have hratio : 1 ≤ (2 : ℝ) ^ e * 2 / 3 ^ j := by
      rw [le_div_iff₀ (by positivity), one_mul, ← pow_succ]
      exact_mod_cast hgt.le
    have hPhi : phiProd K p = Pf * Pt := by
      unfold phiProd
      exact (Finset.prod_range_mul_prod_Ico _ (show t ≤ K by omega)).symm
    have hKt : (2 : ℝ) ^ K = 2 ^ t * 2 ^ e := by rw [← ht, pow_add]
    calc ∑ n ∈ S, branchProd K p n ≤ ∑ n ∈ S, G n * (R ^ e * Pt) :=
          Finset.sum_le_sum fun n _ => hsplit n
      _ = (∑ n ∈ S, G n) * (R ^ e * Pt) := (Finset.sum_mul ..).symm
      _ ≤ (2 ^ t * Pf) * (R ^ e * Pt) :=
          mul_le_mul_of_nonneg_right hsumG (mul_nonneg (by positivity) hPtn)
      _ = 2 ^ t * R ^ e * phiProd K p := by rw [hPhi]; ring
      _ ≤ 2 ^ t * ((2 : ℝ) ^ e * 2 / 3 ^ j * R ^ ((j : ℝ) * Real.logb 2 3)) * phiProd K p := by
          refine mul_le_mul_of_nonneg_right ?_ hΦ
          refine mul_le_mul_of_nonneg_left ?_ (by positivity)
          calc R ^ e ≤ R ^ ((j : ℝ) * Real.logb 2 3) := hRe
            _ = 1 * R ^ ((j : ℝ) * Real.logb 2 3) := (one_mul _).symm
            _ ≤ _ := mul_le_mul_of_nonneg_right hratio hRpow
      _ = 2 ^ K * (2 / 3 ^ j * R ^ ((j : ℝ) * Real.logb 2 3)) * phiProd K p := by
          rw [hKt]; ring
  · have hemp : (Finset.Ico (2 ^ K) (2 ^ (K + 1))).filter (fun n => 3 ^ j ∣ n + 1) = ∅ := by
      refine Finset.filter_eq_empty_iff.2 fun n hn hd => ?_
      have hn' := Finset.mem_Ico.mp hn
      have h1 : 3 ^ j ≤ n + 1 := Nat.le_of_dvd (by omega) hd
      have h2 : 2 ^ (K + 1) ≤ 2 ^ e := Nat.pow_le_pow_right (by norm_num) (by omega)
      omega
    rw [hemp, Finset.sum_empty]
    exact hrhs

theorem geom_two_add_one (v : ℕ) : (2 : ℝ) ^ v = 1 + ∑ j ∈ Finset.range v, (2 : ℝ) ^ j := by
  induction v with
  | zero => simp
  | succ v ih => rw [Finset.sum_range_succ, pow_succ]; linarith

theorem aVal_expand {K n : ℕ} (hn : n ∈ Finset.Ico (2 ^ K) (2 ^ (K + 1))) :
    aVal n = 1 + ∑ j ∈ Finset.range (K + 1), if 3 ^ (j + 1) ∣ n + 1 then (2 : ℝ) ^ j else 0 := by
  have hn' := Finset.mem_Ico.mp hn
  have hn0 : n + 1 ≠ 0 := by omega
  set v := padicValNat 3 (n + 1) with hv
  have hvK : v ≤ K + 1 := by
    by_contra hcon
    have h1 : 3 ^ v ∣ n + 1 := pow_padicValNat_dvd
    have h2 : 3 ^ v ≤ n + 1 := Nat.le_of_dvd (by omega) h1
    have h3 : 2 ^ (K + 2) ≤ 2 ^ v := Nat.pow_le_pow_right (by norm_num) (by omega)
    have h4 : 2 ^ v ≤ 3 ^ v := Nat.pow_le_pow_left (by norm_num) v
    have h5 : 2 ^ (K + 2) = 2 * 2 ^ (K + 1) := by ring
    omega
  have hdvd : ∀ j, 3 ^ (j + 1) ∣ n + 1 ↔ j < v := fun j => by
    rw [padicValNat_dvd_iff_le hn0]; omega
  simp only [hdvd]
  rw [← Finset.sum_filter]
  have : (Finset.range (K + 1)).filter (fun j => j < v) = Finset.range v := by
    ext j; simp only [Finset.mem_filter, Finset.mem_range]; omega
  rw [this, aVal, ← hv, geom_two_add_one]

theorem sum_geom_succ_le {r : ℝ} (h0 : 0 ≤ r) (h1 : r < 1) (n : ℕ) :
    ∑ j ∈ Finset.range n, r ^ (j + 1) ≤ r / (1 - r) := by
  have hpos : 0 < 1 - r := by linarith
  have e : ∑ j ∈ Finset.range n, r ^ (j + 1) = r * ∑ j ∈ Finset.range n, r ^ j := by
    rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun j _ => by ring
  have h2 := mul_neg_geom_sum r n
  have h3 : ∑ j ∈ Finset.range n, r ^ j ≤ 1 / (1 - r) := by
    rw [le_div_iff₀ hpos, mul_comm, h2]
    have : 0 ≤ r ^ n := pow_nonneg h0 n
    linarith
  rw [e, div_eq_mul_one_div]
  exact mul_le_mul_of_nonneg_left h3 h0

theorem crt_upper {γ : ℝ} (hγ : 0 ≤ γ) (hr : kGam γ < 1) {K : ℕ} {p : ℕ → ℝ}
    (hp : ∀ i < K, 0 ≤ p i ∧ p i ≤ γ) :
    1 / 2 ^ K * ∑ m ∈ Finset.Ico (2 ^ K) (2 ^ (K + 1)), aVal m * branchProd K p m ≤
      (1 + rGam γ * kGam γ / (1 - kGam γ)) * phiProd K p := by
  set R := rGam γ with hR
  set r := kGam γ with hrdef
  have hR1 : 1 ≤ R := one_le_rGam hγ
  have hr0 : 0 ≤ r := by
    rw [hrdef]; unfold kGam; exact mul_nonneg (by norm_num) (Real.rpow_nonneg (by linarith) _)
  have hΦ : 0 ≤ phiProd K p := Finset.prod_nonneg fun i _ => (phi_pos _).le
  have hF : ∀ n, 0 ≤ branchProd K p n := fun n =>
    Finset.prod_nonneg fun i _ => Real.rpow_nonneg (slope_pos _).le _
  have hexp : ∀ n ∈ Finset.Ico (2 ^ K) (2 ^ (K + 1)), aVal n * branchProd K p n =
      branchProd K p n + ∑ j ∈ Finset.range (K + 1),
        if 3 ^ (j + 1) ∣ n + 1 then (2 : ℝ) ^ j * branchProd K p n else 0 := by
    intro n hn
    rw [aVal_expand hn, add_mul, one_mul, Finset.sum_mul]
    congr 1
    exact Finset.sum_congr rfl fun j _ => by split_ifs <;> simp
  have hterm : ∀ j ∈ Finset.range (K + 1),
      ∑ n ∈ Finset.Ico (2 ^ K) (2 ^ (K + 1)),
        (if 3 ^ (j + 1) ∣ n + 1 then (2 : ℝ) ^ j * branchProd K p n else 0)
        ≤ 2 ^ K * phiProd K p * r ^ (j + 1) := by
    intro j _
    rw [← Finset.sum_filter, ← Finset.mul_sum]
    have h := filter_sum_le hγ hp (j := j + 1) (by omega)
    rw [← hR] at h
    have e : (2 : ℝ) ^ j * (2 ^ K * (2 / 3 ^ (j + 1) * R ^ (((j + 1 : ℕ) : ℝ) * Real.logb 2 3)) *
        phiProd K p) = 2 ^ K * phiProd K p * r ^ (j + 1) := by
      have h2 : R ^ (((j + 1 : ℕ) : ℝ) * Real.logb 2 3) = (R ^ Real.logb 2 3) ^ (j + 1) := by
        rw [mul_comm, Real.rpow_mul_natCast (by linarith)]
      rw [h2, hrdef]
      unfold kGam
      rw [← hR, mul_pow, div_pow]
      field_simp
      ring
    calc (2 : ℝ) ^ j * ∑ n ∈ _, branchProd K p n
        ≤ (2 : ℝ) ^ j * (2 ^ K * (2 / 3 ^ (j + 1) * R ^ (((j + 1 : ℕ) : ℝ) * Real.logb 2 3)) *
            phiProd K p) := mul_le_mul_of_nonneg_left h (by positivity)
      _ = _ := e
  have hsum : ∑ m ∈ Finset.Ico (2 ^ K) (2 ^ (K + 1)), aVal m * branchProd K p m
      ≤ 2 ^ K * phiProd K p * (1 + r / (1 - r)) := by
    rw [Finset.sum_congr rfl hexp, Finset.sum_add_distrib, sum_branchProd, Finset.sum_comm]
    calc (2 : ℝ) ^ K * phiProd K p + ∑ j ∈ Finset.range (K + 1), ∑ n ∈ _,
          (if 3 ^ (j + 1) ∣ n + 1 then (2 : ℝ) ^ j * branchProd K p n else 0)
        ≤ 2 ^ K * phiProd K p + ∑ j ∈ Finset.range (K + 1), 2 ^ K * phiProd K p * r ^ (j + 1) := by
          gcongr with j hj; exact hterm j hj
      _ = 2 ^ K * phiProd K p * (1 + ∑ j ∈ Finset.range (K + 1), r ^ (j + 1)) := by
          rw [← Finset.mul_sum]; ring
      _ ≤ _ := by
          gcongr
          exact sum_geom_succ_le hr0 hr (K + 1)
  have hK : (0 : ℝ) < 2 ^ K := by positivity
  have hq : 0 ≤ r / (1 - r) := div_nonneg hr0 (by linarith)
  calc 1 / 2 ^ K * ∑ m ∈ _, aVal m * branchProd K p m
      ≤ 1 / 2 ^ K * (2 ^ K * phiProd K p * (1 + r / (1 - r))) :=
        mul_le_mul_of_nonneg_left hsum (by positivity)
    _ = (1 + r / (1 - r)) * phiProd K p := by field_simp
    _ ≤ (1 + R * r / (1 - r)) * phiProd K p := by
        refine mul_le_mul_of_nonneg_right ?_ hΦ
        rw [mul_div_assoc]
        have := mul_le_mul_of_nonneg_right hR1 hq
        linarith

theorem crt_lower {K : ℕ} {p : ℕ → ℝ} :
    phiProd K p ≤
      1 / 2 ^ K * ∑ m ∈ Finset.Ico (2 ^ K) (2 ^ (K + 1)), aVal m * branchProd K p m := by
  have hF : ∀ n, 0 ≤ branchProd K p n := fun n =>
    Finset.prod_nonneg fun i _ => Real.rpow_nonneg (slope_pos _).le _
  have ha : ∀ n, 1 ≤ aVal n := fun n => one_le_pow₀ (by norm_num)
  have h1 : ∑ m ∈ Finset.Ico (2 ^ K) (2 ^ (K + 1)), branchProd K p m ≤
      ∑ m ∈ Finset.Ico (2 ^ K) (2 ^ (K + 1)), aVal m * branchProd K p m :=
    Finset.sum_le_sum fun m _ => by nlinarith [ha m, hF m]
  rw [sum_branchProd] at h1
  have hK : (0 : ℝ) < 2 ^ K := by positivity
  rw [one_div, ← div_eq_inv_mul, le_div_iff₀ hK]
  linarith

theorem three_rpow_lt : (3 : ℝ) ^ (109 / 200 : ℝ) < 91 / 50 := by
  have h : ((3 : ℝ) ^ (109 / 200 : ℝ)) ^ (200 : ℕ) = 3 ^ (109 : ℕ) := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
    norm_num
  by_contra hge
  rw [not_lt] at hge
  have h2 := pow_le_pow_left₀ (by norm_num) hge 200
  rw [h] at h2
  norm_num at h2

theorem rGam_lt : rGam (109 / 200) < 1291 / 1000 := by
  have hX := three_rpow_lt
  have hX0 : 0 < (3 : ℝ) ^ (109 / 200 : ℝ) := Real.rpow_pos_of_pos (by norm_num) _
  unfold rGam
  rw [div_lt_iff₀ (by linarith)]
  linarith

theorem logb_two_three_lt : Real.logb 2 3 < 65 / 41 := by
  rw [Real.logb_lt_iff_lt_rpow (by norm_num) (by norm_num)]
  have h : ((2 : ℝ) ^ (65 / 41 : ℝ)) ^ (41 : ℕ) = 2 ^ (65 : ℕ) := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
    norm_num
  by_contra hge
  rw [not_lt] at hge
  have h2 := pow_le_pow_left₀ (by positivity) hge 41
  rw [h] at h2
  norm_num at h2

theorem kGam_lt_one : kGam (109 / 200) < 1 := by
  have hR := rGam_lt
  have hR1 := one_le_rGam (γ := 109 / 200) (by norm_num)
  have hlg := logb_two_three_lt
  have h1 : rGam (109 / 200) ^ Real.logb 2 3 ≤ rGam (109 / 200) ^ (65 / 41 : ℝ) :=
    Real.rpow_le_rpow_of_exponent_le hR1 hlg.le
  have h2 : rGam (109 / 200) ^ (65 / 41 : ℝ) ≤ (1291 / 1000 : ℝ) ^ (65 / 41 : ℝ) :=
    Real.rpow_le_rpow (by linarith) hR.le (by norm_num)
  have h3 : (1291 / 1000 : ℝ) ^ (65 / 41 : ℝ) < 3 / 2 := by
    have h : ((1291 / 1000 : ℝ) ^ (65 / 41 : ℝ)) ^ (41 : ℕ) = (1291 / 1000) ^ (65 : ℕ) := by
      rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
      norm_num
    by_contra hge
    rw [not_lt] at hge
    have h2 := pow_le_pow_left₀ (by norm_num) hge 41
    rw [h] at h2
    norm_num at h2
  unfold kGam
  linarith

theorem prod_slope (K m : ℕ) :
    ∏ i ∈ Finset.range K, slope (collatzT^[i] m) = (3 : ℝ) ^ oddCount K m / 2 ^ K := by
  induction K with
  | zero => simp [oddCount]
  | succ K ih =>
    rw [Finset.prod_range_succ, ih, oddCount_succ]
    unfold slope
    rcases Nat.mod_two_eq_zero_or_one (collatzT^[K] m) with h | h
    · rw [h]; simp; field_simp; ring
    · rw [h]; simp; field_simp; ring

theorem band_log {K m : ℕ} (h : m ∈ Finset.Ico (2 ^ K) (2 ^ (K + 1))) : Nat.log 2 m = K := by
  have h' := Finset.mem_Ico.mp h
  exact Nat.log_eq_of_pow_le_of_lt_pow h'.1 h'.2

theorem vSrc_nonneg (m : ℕ) : 0 ≤ vSrc m := by
  unfold vSrc aVal
  split_ifs
  · positivity
  · exact le_rfl

theorem lam_pos (t m : ℕ) : 0 < lam t m := by
  unfold lam; positivity

theorem zEnd_pos {m : ℕ} (hm : 1 ≤ m) : 1 ≤ zEnd m := by
  have h := band_iterate (K := Nat.log 2 m) (m := m) (Nat.pow_log_le_self 2 (by omega))
    (Nat.lt_pow_succ_log_self (by norm_num) m)
  have : 1 ≤ 3 ^ oddCount (Nat.log 2 m) m := Nat.one_le_pow _ _ (by norm_num)
  unfold zEnd
  omega

/-- The upper estimate of a band term of the moment sum. -/
theorem band_term_upper {K m : ℕ} {β : ℝ} (hβ : 0 ≤ β)
    (hm : m ∈ Finset.Ico (2 ^ K) (2 ^ (K + 1))) :
    vSrc m * lam K m ^ sExp * (zEnd m : ℝ) ^ β ≤
      2 ^ β * aVal m * ((2 : ℝ) ^ K) ^ (β - alphaExp) * branchProd K (fun _ => sExp + β) m := by
  have hm' := Finset.mem_Ico.mp hm
  have hm1 : 1 ≤ m := le_trans (Nat.one_le_two_pow) hm'.1
  have hlog := band_log hm
  have hb := band_iterate hm'.1 hm'.2
  set N : ℝ := (2 : ℝ) ^ K with hN
  set A : ℝ := (3 : ℝ) ^ oddCount K m with hA
  have hN0 : 0 < N := by positivity
  have hA0 : 0 < A := by positivity
  have hz : (zEnd m : ℝ) ≤ 2 * A := by
    have : zEnd m < 2 * 3 ^ oddCount K m := by unfold zEnd; rw [hlog]; exact hb.2
    have h2 : (zEnd m : ℝ) ≤ 2 * 3 ^ oddCount K m := by exact_mod_cast this.le
    simpa using h2
  have hz0 : (0 : ℝ) < zEnd m := by exact_mod_cast zEnd_pos hm1
  have hm1' : N ≤ (m : ℝ) + 1 := by
    have : (2 : ℝ) ^ K ≤ m := by exact_mod_cast hm'.1
    linarith
  have ha0 : 0 < aVal m := by unfold aVal; positivity
  have hF : branchProd K (fun _ => sExp + β) m = (A / N) ^ (sExp + β) := by
    unfold branchProd
    rw [Real.finsetProd_rpow _ _ (fun i _ => (slope_pos _).le), prod_slope]
  have hvs : vSrc m = aVal m / ((m : ℝ) + 1) ^ alphaExp := by unfold vSrc; simp [hm1]
  have hlam : lam K m = A / N := rfl
  have h1 : ((m : ℝ) + 1) ^ alphaExp ≥ N ^ alphaExp :=
    Real.rpow_le_rpow hN0.le hm1' (by unfold alphaExp; norm_num)
  have hNa : 0 < N ^ alphaExp := Real.rpow_pos_of_pos hN0 _
  have h2 : (zEnd m : ℝ) ^ β ≤ (2 * A) ^ β := Real.rpow_le_rpow hz0.le hz hβ
  rw [hvs, hlam, hF]
  calc aVal m / ((m : ℝ) + 1) ^ alphaExp * (A / N) ^ sExp * (zEnd m : ℝ) ^ β
      ≤ aVal m / N ^ alphaExp * (A / N) ^ sExp * (2 * A) ^ β := by
        gcongr
    _ = 2 ^ β * aVal m * N ^ (β - alphaExp) * (A / N) ^ (sExp + β) := by
        rw [Real.mul_rpow (by norm_num) hA0.le, Real.rpow_add (by positivity),
          Real.rpow_sub hN0, Real.div_rpow hA0.le hN0.le β]
        have : 0 < N ^ β := Real.rpow_pos_of_pos hN0 _
        field_simp

/-- The lower estimate of a band term of the moment sum. -/
theorem band_term_lower {K m : ℕ} {θ : ℝ} (hθ : 0 ≤ θ)
    (hm : m ∈ Finset.Ico (2 ^ K) (2 ^ (K + 1))) :
    (2 : ℝ) ^ (-alphaExp) * (((2 : ℝ) ^ K) ^ (alphaExp + sExp))⁻¹ *
        ((3 : ℝ) ^ oddCount K m) ^ (sExp + θ) ≤
      vSrc m * lam K m ^ sExp * (zEnd m : ℝ) ^ θ := by
  have hm' := Finset.mem_Ico.mp hm
  have hm1 : 1 ≤ m := le_trans (Nat.one_le_two_pow) hm'.1
  have hlog := band_log hm
  have hb := band_iterate hm'.1 hm'.2
  set N : ℝ := (2 : ℝ) ^ K with hN
  set A : ℝ := (3 : ℝ) ^ oddCount K m with hA
  have hN0 : 0 < N := by positivity
  have hA0 : 0 < A := by positivity
  have hz : A ≤ (zEnd m : ℝ) := by
    have : 3 ^ oddCount K m ≤ zEnd m := by unfold zEnd; rw [hlog]; exact hb.1
    rw [hA]; exact_mod_cast this
  have hm2 : (m : ℝ) + 1 ≤ 2 * N := by
    have : m + 1 ≤ 2 ^ (K + 1) := hm'.2
    have h2 : (m : ℝ) + 1 ≤ 2 ^ (K + 1) := by exact_mod_cast this
    rw [pow_succ] at h2; linarith
  have ha1 : 1 ≤ aVal m := by unfold aVal; exact one_le_pow₀ (by norm_num)
  have hvs : vSrc m = aVal m / ((m : ℝ) + 1) ^ alphaExp := by unfold vSrc; simp [hm1]
  have hlam : lam K m = A / N := rfl
  have hpos : (0 : ℝ) < (m : ℝ) + 1 := by positivity
  have h1 : ((m : ℝ) + 1) ^ alphaExp ≤ (2 * N) ^ alphaExp :=
    Real.rpow_le_rpow hpos.le hm2 (by unfold alphaExp; norm_num)
  have h1' : 1 / (2 * N) ^ alphaExp ≤ vSrc m := by
    rw [hvs]
    calc 1 / (2 * N) ^ alphaExp ≤ 1 / ((m : ℝ) + 1) ^ alphaExp :=
          one_div_le_one_div_of_le (Real.rpow_pos_of_pos hpos _) h1
      _ ≤ aVal m / ((m : ℝ) + 1) ^ alphaExp :=
          div_le_div_of_nonneg_right ha1 (Real.rpow_pos_of_pos hpos _).le
  have h2 : A ^ θ ≤ (zEnd m : ℝ) ^ θ := Real.rpow_le_rpow hA0.le hz hθ
  rw [hlam]
  calc (2 : ℝ) ^ (-alphaExp) * (N ^ (alphaExp + sExp))⁻¹ * A ^ (sExp + θ)
      = 1 / (2 * N) ^ alphaExp * (A / N) ^ sExp * A ^ θ := by
        rw [Real.mul_rpow (by norm_num) hN0.le, Real.rpow_neg (by norm_num),
          Real.rpow_add hN0, Real.rpow_add hA0, Real.div_rpow hA0.le hN0.le]
        have : 0 < N ^ alphaExp := Real.rpow_pos_of_pos hN0 _
        have : 0 < N ^ sExp := Real.rpow_pos_of_pos hN0 _
        have : 0 < (2 : ℝ) ^ alphaExp := Real.rpow_pos_of_pos (by norm_num) _
        field_simp
    _ ≤ vSrc m * (A / N) ^ sExp * (zEnd m : ℝ) ^ θ := by
        have hs : 0 ≤ (A / N) ^ sExp := Real.rpow_nonneg (by positivity) _
        exact mul_le_mul (mul_le_mul_of_nonneg_right h1' hs) h2 (Real.rpow_nonneg hA0.le _)
          (mul_nonneg (vSrc_nonneg m) hs)

theorem band_sum_oddCount (K : ℕ) (X : ℝ) :
    ∑ n ∈ Finset.Ico (2 ^ K) (2 ^ (K + 1)), X ^ oddCount K n = (1 + X) ^ K := by
  rw [block_sum_periodic K _ fun n => by rw [← oddCount_mod]]
  have : ∀ r, X ^ oddCount K r = ∏ i ∈ Finset.range K, (fun (_ : ℕ) (b : ℕ) => X ^ b) i
      (collatzT^[i] r % 2) := fun r => by
    rw [oddCount_eq_sum, Finset.prod_pow_eq_pow_sum]
  rw [Finset.sum_congr rfl fun r _ => this r, sum_parity_prod K (fun _ b => X ^ b)]
  simp

/-- The `m`-th term of the moment sum `sum_m v(m) lambda_h(m)(m)^s z(m)^theta`. -/
noncomputable def gTerm (θ : ℝ) (m : ℕ) : ℝ≥0∞ :=
  if 1 ≤ m then
    ENNReal.ofReal (vSrc m * lam (Nat.log 2 m) m ^ sExp * (zEnd m : ℝ) ^ θ) else 0

theorem nu_tsum (θ : ℝ) :
    ∑' y : ℕ, nu y * ENNReal.ofReal ((y : ℝ) ^ θ) = ∑' m : ℕ, gTerm θ m := by
  unfold nu
  simp_rw [← ENNReal.tsum_mul_right]
  rw [ENNReal.tsum_comm]
  refine tsum_congr fun m => ?_
  by_cases hm : 1 ≤ m
  · rw [tsum_eq_single (zEnd m)]
    · simp only [hm, true_and, ite_true, gTerm]
      rw [← ENNReal.ofReal_mul (mul_nonneg (vSrc_nonneg m) (Real.rpow_nonneg (lam_pos _ _).le _))]
    · intro y hy
      simp [Ne.symm hy]
  · simp [hm, gTerm]

theorem tsum_bands (g : ℕ → ℝ≥0∞) (h0 : g 0 = 0) :
    ∑' m : ℕ, g m = ∑' K : ℕ, ∑ m ∈ Finset.Ico (2 ^ K) (2 ^ (K + 1)), g m := by
  have hpart : ∀ K : ℕ, ∑ k ∈ Finset.range K, ∑ m ∈ Finset.Ico (2 ^ k) (2 ^ (k + 1)), g m =
      ∑ m ∈ Finset.range (2 ^ K), g m := by
    intro K
    induction K with
    | zero => simp [h0]
    | succ K ih =>
      rw [Finset.sum_range_succ, ih, Finset.range_eq_Ico, Finset.range_eq_Ico,
        Finset.sum_Ico_consecutive _ (Nat.zero_le _) (Nat.pow_le_pow_right (by norm_num) (by omega))]
  rw [ENNReal.tsum_eq_iSup_nat' (N := fun K => 2 ^ K)
      (Filter.tendsto_atTop_mono (fun K => (Nat.lt_two_pow_self (n := K)).le)
        Filter.tendsto_id), ENNReal.tsum_eq_iSup_nat]
  exact iSup_congr fun K => (hpart K).symm

theorem sqrt_two_gt : (141 / 100 : ℝ) < (2 : ℝ) ^ (1 / 2 : ℝ) := by
  have h : ((2 : ℝ) ^ (1 / 2 : ℝ)) ^ (2 : ℕ) = 2 := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
    norm_num
  by_contra hge
  rw [not_lt] at hge
  have h2 := pow_le_pow_left₀ (by positivity) hge 2
  rw [h] at h2
  norm_num at h2

theorem two_pow_three_halves : (2 : ℝ) ^ (3 / 2 : ℝ) = 2 * (2 : ℝ) ^ (1 / 2 : ℝ) := by
  rw [show (3 / 2 : ℝ) = 1 + 1 / 2 by norm_num, Real.rpow_add (by norm_num), Real.rpow_one]

theorem Bc_lt_one : (2 : ℝ) ^ (9 / 200 : ℝ) * phi (109 / 200) < 1 := by
  have hX := three_rpow_lt
  have hX0 : 0 < (3 : ℝ) ^ (109 / 200 : ℝ) := Real.rpow_pos_of_pos (by norm_num) _
  have hu := sqrt_two_gt
  set u : ℝ := (2 : ℝ) ^ (1 / 2 : ℝ) with hudef
  have hu0 : 0 < u := by positivity
  have h1 : (2 : ℝ) ^ (9 / 200 : ℝ) * (2 : ℝ) ^ (-(109 / 200 : ℝ)) = u⁻¹ := by
    rw [← Real.rpow_add (by norm_num), hudef, ← Real.rpow_neg (by norm_num)]
    norm_num
  have h2 : phi (109 / 200) = (2 : ℝ) ^ (-(109 / 200 : ℝ)) * (1 + (3 : ℝ) ^ (109 / 200 : ℝ)) / 2 := by
    unfold phi
    rw [Real.div_rpow (by norm_num) (by norm_num), Real.rpow_neg (by norm_num)]
    field_simp
  have h3 : (2 : ℝ) ^ (9 / 200 : ℝ) * phi (109 / 200) =
      u⁻¹ * (1 + (3 : ℝ) ^ (109 / 200 : ℝ)) / 2 := by
    rw [h2, ← h1]; ring
  rw [h3, div_lt_one (by norm_num), inv_mul_lt_iff₀ hu0]
  linarith

theorem band_sum_upper (K : ℕ) :
    ∑ m ∈ Finset.Ico (2 ^ K) (2 ^ (K + 1)),
        vSrc m * lam K m ^ sExp * (zEnd m : ℝ) ^ (59 / 200 : ℝ) ≤
      (2 : ℝ) ^ (59 / 200 : ℝ) *
        (1 + rGam (109 / 200) * kGam (109 / 200) / (1 - kGam (109 / 200))) *
        ((2 : ℝ) ^ (9 / 200 : ℝ) * phi (109 / 200)) ^ K := by
  have hγ : sExp + 59 / 200 = 109 / 200 := by unfold sExp; norm_num
  have hcrt := crt_upper (γ := 109 / 200) (by norm_num) kGam_lt_one (K := K)
    (p := fun _ => 109 / 200) (fun i _ => ⟨by norm_num, le_rfl⟩)
  set N : ℝ := (2 : ℝ) ^ K with hN
  have hN0 : 0 < N := by positivity
  set C : ℝ := 1 + rGam (109 / 200) * kGam (109 / 200) / (1 - kGam (109 / 200)) with hC
  have hPhi : phiProd K (fun _ => (109 / 200 : ℝ)) = phi (109 / 200) ^ K := by
    unfold phiProd; rw [Finset.prod_const, Finset.card_range]
  rw [hPhi] at hcrt
  have hsum : ∑ m ∈ Finset.Ico (2 ^ K) (2 ^ (K + 1)), aVal m *
      branchProd K (fun _ => (109 / 200 : ℝ)) m ≤ N * (C * phi (109 / 200) ^ K) := by
    have := mul_le_mul_of_nonneg_left hcrt hN0.le
    rw [← mul_assoc, one_div, mul_inv_cancel₀ hN0.ne', one_mul] at this
    exact this
  have hterm : ∑ m ∈ Finset.Ico (2 ^ K) (2 ^ (K + 1)),
        vSrc m * lam K m ^ sExp * (zEnd m : ℝ) ^ (59 / 200 : ℝ) ≤
      ∑ m ∈ Finset.Ico (2 ^ K) (2 ^ (K + 1)), (2 : ℝ) ^ (59 / 200 : ℝ) * N ^ ((59 / 200 : ℝ) - alphaExp) *
        (aVal m * branchProd K (fun _ => (109 / 200 : ℝ)) m) := by
    refine Finset.sum_le_sum fun m hm => ?_
    have := band_term_upper (β := 59 / 200) (by norm_num) hm
    rw [hγ] at this
    calc _ ≤ _ := this
      _ = _ := by ring
  rw [← Finset.mul_sum] at hterm
  have hNe : N ^ ((59 / 200 : ℝ) - alphaExp) * N = ((2 : ℝ) ^ (9 / 200 : ℝ)) ^ K := by
    have : (59 / 200 : ℝ) - alphaExp + 1 = 9 / 200 := by unfold alphaExp; norm_num
    calc N ^ ((59 / 200 : ℝ) - alphaExp) * N
        = N ^ ((59 / 200 : ℝ) - alphaExp) * N ^ (1 : ℝ) := by rw [Real.rpow_one]
      _ = N ^ ((59 / 200 : ℝ) - alphaExp + 1) := (Real.rpow_add hN0 _ _).symm
      _ = ((2 : ℝ) ^ (9 / 200 : ℝ)) ^ K := by
          rw [this, hN, Real.rpow_pow_comm (by norm_num)]
  have hpow0 : 0 ≤ (2 : ℝ) ^ (59 / 200 : ℝ) * N ^ ((59 / 200 : ℝ) - alphaExp) := by positivity
  calc _ ≤ _ := hterm
    _ ≤ (2 : ℝ) ^ (59 / 200 : ℝ) * N ^ ((59 / 200 : ℝ) - alphaExp) *
          (N * (C * phi (109 / 200) ^ K)) := mul_le_mul_of_nonneg_left hsum hpow0
    _ = (2 : ℝ) ^ (59 / 200 : ℝ) * C * ((2 : ℝ) ^ (9 / 200 : ℝ) * phi (109 / 200)) ^ K := by
        rw [mul_pow, ← hNe]; ring

theorem band_sum_lower (K : ℕ) {θ : ℝ} (hθ : 0 ≤ θ)
    (hY : (2 : ℝ) ^ (3 / 2 : ℝ) ≤ 1 + (3 : ℝ) ^ (sExp + θ)) :
    (2 : ℝ) ^ (-alphaExp) ≤ ∑ m ∈ Finset.Ico (2 ^ K) (2 ^ (K + 1)),
      vSrc m * lam K m ^ sExp * (zEnd m : ℝ) ^ θ := by
  set N : ℝ := (2 : ℝ) ^ K with hN
  have hN0 : 0 < N := by positivity
  set X : ℝ := (3 : ℝ) ^ (sExp + θ) with hX
  have hαs : alphaExp + sExp = 3 / 2 := by unfold alphaExp sExp; norm_num
  have hNe : N ^ (alphaExp + sExp) = ((2 : ℝ) ^ (3 / 2 : ℝ)) ^ K := by
    rw [hαs, hN, Real.rpow_pow_comm (by norm_num)]
  have hlow : ∀ m ∈ Finset.Ico (2 ^ K) (2 ^ (K + 1)),
      (2 : ℝ) ^ (-alphaExp) * (N ^ (alphaExp + sExp))⁻¹ * X ^ oddCount K m ≤
        vSrc m * lam K m ^ sExp * (zEnd m : ℝ) ^ θ := by
    intro m hm
    have := band_term_lower (θ := θ) hθ hm
    have e : ((3 : ℝ) ^ oddCount K m) ^ (sExp + θ) = X ^ oddCount K m := by
      rw [hX, Real.rpow_pow_comm (by norm_num)]
    rw [e] at this
    exact this
  calc (2 : ℝ) ^ (-alphaExp)
      ≤ (2 : ℝ) ^ (-alphaExp) * (N ^ (alphaExp + sExp))⁻¹ * (1 + X) ^ K := by
        rw [hNe]
        have h1 : ((2 : ℝ) ^ (3 / 2 : ℝ)) ^ K ≤ (1 + X) ^ K :=
          pow_le_pow_left₀ (by positivity) hY K
        have h2 : 0 < ((2 : ℝ) ^ (3 / 2 : ℝ)) ^ K := by positivity
        have h3 : 1 ≤ (1 + X) ^ K / ((2 : ℝ) ^ (3 / 2 : ℝ)) ^ K := by
          rw [le_div_iff₀ h2, one_mul]; exact h1
        have h4 : 0 < (2 : ℝ) ^ (-alphaExp) := by positivity
        calc (2 : ℝ) ^ (-alphaExp) = (2 : ℝ) ^ (-alphaExp) * 1 := (mul_one _).symm
          _ ≤ (2 : ℝ) ^ (-alphaExp) * ((1 + X) ^ K / ((2 : ℝ) ^ (3 / 2 : ℝ)) ^ K) :=
              mul_le_mul_of_nonneg_left h3 h4.le
          _ = _ := by field_simp
    _ = ∑ m ∈ Finset.Ico (2 ^ K) (2 ^ (K + 1)),
          (2 : ℝ) ^ (-alphaExp) * (N ^ (alphaExp + sExp))⁻¹ * X ^ oddCount K m := by
        rw [← Finset.mul_sum, band_sum_oddCount]
    _ ≤ _ := Finset.sum_le_sum hlow

theorem tsum_finite : ∑' y : ℕ, nu y * ENNReal.ofReal ((y : ℝ) ^ (59 / 200 : ℝ)) < ⊤ := by
  rw [nu_tsum, tsum_bands _ (by simp [gTerm])]
  set c : ℝ := (2 : ℝ) ^ (59 / 200 : ℝ) *
    (1 + rGam (109 / 200) * kGam (109 / 200) / (1 - kGam (109 / 200))) with hc
  set B : ℝ := (2 : ℝ) ^ (9 / 200 : ℝ) * phi (109 / 200) with hB
  have hB0 : 0 ≤ B := mul_nonneg (by positivity) (phi_pos _).le
  have hB1 : B < 1 := Bc_lt_one
  have hc0 : 0 ≤ c := by
    have hR : 0 ≤ rGam (109 / 200) := by linarith [one_le_rGam (γ := 109 / 200) (by norm_num)]
    have hk : 0 ≤ kGam (109 / 200) := by
      unfold kGam; exact mul_nonneg (by norm_num) (Real.rpow_nonneg hR _)
    have hd : 0 ≤ rGam (109 / 200) * kGam (109 / 200) / (1 - kGam (109 / 200)) :=
      div_nonneg (mul_nonneg hR hk) (by linarith [kGam_lt_one])
    rw [hc]; positivity
  have hband : ∀ K : ℕ, ∑ m ∈ Finset.Ico (2 ^ K) (2 ^ (K + 1)), gTerm (59 / 200 : ℝ) m ≤
      ENNReal.ofReal (c * B ^ K) := by
    intro K
    have hge : ∀ m ∈ Finset.Ico (2 ^ K) (2 ^ (K + 1)), gTerm (59 / 200 : ℝ) m =
        ENNReal.ofReal (vSrc m * lam K m ^ sExp * (zEnd m : ℝ) ^ (59 / 200 : ℝ)) := by
      intro m hm
      have hm1 : 1 ≤ m := le_trans (Nat.one_le_two_pow) (Finset.mem_Ico.mp hm).1
      unfold gTerm
      simp only [hm1, ↓reduceIte, band_log hm]
    rw [Finset.sum_congr rfl hge, ← ENNReal.ofReal_sum_of_nonneg]
    · exact ENNReal.ofReal_le_ofReal (band_sum_upper K)
    · intro m hm
      exact mul_nonneg (mul_nonneg (vSrc_nonneg m) (Real.rpow_nonneg (lam_pos _ _).le _))
        (Real.rpow_nonneg (Nat.cast_nonneg _) _)
  calc ∑' K : ℕ, ∑ m ∈ Finset.Ico (2 ^ K) (2 ^ (K + 1)), gTerm (59 / 200 : ℝ) m
      ≤ ∑' K : ℕ, ENNReal.ofReal (c * B ^ K) := ENNReal.tsum_le_tsum hband
    _ = ENNReal.ofReal (∑' K : ℕ, c * B ^ K) :=
        (ENNReal.ofReal_tsum_of_nonneg (fun K => mul_nonneg hc0 (pow_nonneg hB0 K))
          ((summable_geometric_of_lt_one hB0 hB1).mul_left c)).symm
    _ < ⊤ := ENNReal.ofReal_lt_top

theorem three_quarter_lt : (3 : ℝ) ^ (1 / 4 : ℝ) < 91 / 50 := by
  have h : ((3 : ℝ) ^ (1 / 4 : ℝ)) ^ (4 : ℕ) = 3 := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
    norm_num
  by_contra hge
  rw [not_lt] at hge
  have h2 := pow_le_pow_left₀ (by norm_num) hge 4
  rw [h] at h2
  norm_num at h2

theorem tsum_infinite {θ : ℝ} (hθ : Real.logb 3 ((2 : ℝ) ^ (3 / 2 : ℝ) - 1) - 1 / 4 ≤ θ) :
    ∑' y : ℕ, nu y * ENNReal.ofReal ((y : ℝ) ^ θ) = ⊤ := by
  have hu := sqrt_two_gt
  have hw : (2 : ℝ) ^ (3 / 2 : ℝ) = 2 * (2 : ℝ) ^ (1 / 2 : ℝ) := two_pow_three_halves
  have hY0 : 0 < (2 : ℝ) ^ (3 / 2 : ℝ) - 1 := by rw [hw]; linarith
  have hs : sExp = 1 / 4 := rfl
  have hY : (2 : ℝ) ^ (3 / 2 : ℝ) - 1 ≤ (3 : ℝ) ^ (sExp + θ) := by
    calc (2 : ℝ) ^ (3 / 2 : ℝ) - 1
        = (3 : ℝ) ^ (Real.logb 3 ((2 : ℝ) ^ (3 / 2 : ℝ) - 1)) := (Real.rpow_logb (by norm_num)
          (by norm_num) hY0).symm
      _ ≤ (3 : ℝ) ^ (sExp + θ) :=
          Real.rpow_le_rpow_of_exponent_le (by norm_num) (by rw [hs]; linarith)
  have hθ0 : 0 ≤ θ := by
    by_contra hneg
    rw [not_le] at hneg
    have h1 : (3 : ℝ) ^ (sExp + θ) < (3 : ℝ) ^ (1 / 4 : ℝ) :=
      Real.rpow_lt_rpow_of_exponent_lt (by norm_num) (by rw [hs]; linarith)
    have := three_quarter_lt
    rw [hw] at hY
    linarith
  rw [nu_tsum, tsum_bands _ (by simp [gTerm]), eq_top_iff]
  have hc : ENNReal.ofReal ((2 : ℝ) ^ (-alphaExp)) ≠ 0 :=
    (ENNReal.ofReal_pos.2 (by positivity)).ne'
  calc ⊤ = ∑' _K : ℕ, ENNReal.ofReal ((2 : ℝ) ^ (-alphaExp)) :=
        (ENNReal.tsum_const_eq_top_of_ne_zero hc).symm
    _ ≤ _ := by
        refine ENNReal.tsum_le_tsum fun K => ?_
        have hge : ∀ m ∈ Finset.Ico (2 ^ K) (2 ^ (K + 1)), gTerm θ m =
            ENNReal.ofReal (vSrc m * lam K m ^ sExp * (zEnd m : ℝ) ^ θ) := by
          intro m hm
          have hm1 : 1 ≤ m := le_trans (Nat.one_le_two_pow) (Finset.mem_Ico.mp hm).1
          unfold gTerm
          simp only [hm1, ↓reduceIte, band_log hm]
        rw [Finset.sum_congr rfl hge, ← ENNReal.ofReal_sum_of_nonneg]
        · exact ENNReal.ofReal_le_ofReal
            (band_sum_lower K hθ0 (by linarith))
        · intro m hm
          exact mul_nonneg (mul_nonneg (vSrc_nonneg m) (Real.rpow_nonneg (lam_pos _ _).le _))
            (Real.rpow_nonneg (Nat.cast_nonneg _) _)

/-- Claim L8963. -/
theorem claim : statement :=
  ⟨fun _γ hγ hr _K _p hp => ⟨crt_lower, crt_upper hγ hr hp⟩, tsum_finite,
    fun _θ hθ => tsum_infinite hθ⟩

end Collatz.L8963
