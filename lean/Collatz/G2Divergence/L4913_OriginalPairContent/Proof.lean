/-
Collatz/G2Divergence/L4913_OriginalPairContent/Proof.lean -- proof of
claim L4913.

Wiki claim: wiki/theory/g2_divergence/L4913_original_pair_content (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Orbit bookkeeping: the affine identity
  `2^k T^k(x) = 3^(odd count) x + windowDeposit x k`, additivity of the
  odd count along the orbit, and the halving identity
  `T^k(2^q y) = 2^(q-k) y` (`affine_iter`, `oddCount_add`,
  `iter_two_pow_mul`).
* The pair identities: `C_j = 3^O C_i + 2^N_i C` and
  `E = 2^(N_i+d_+) X_i - 2^(N_j+d_-) X_j` (`deposit_pair`, `coefE_eq`).
* Primewise content: `Delta` is a unit at 3 (`delta_not_dvd`), the gcd
  splits over the coprime factors `3^s_i` and `Delta`
  (`gcd_split`), the 3-part is the truncated valuation of `B`
  (`gcd_three_pow`), and the truncated valuations of `B` and `E`
  agree (`trunc_eq`).
* Quality: the odd part of the gcd is `3^rho` times the odd part of
  `gcd(Delta, C)` (`oddPart_gcd_two_pow_mul`), and the quality identity
  follows from `v2(E) = v2(E/g) + v2(g)` (`quality_identity`).
* Nonvanishing: a vanishing `E` makes a state of the orbit repeat at
  distinct times, or makes all intervening steps even
  (`coefE_ne_zero_of_tendsto`), against divergence and `O > 0`.
-/
import Collatz.G2Divergence.L4913_OriginalPairContent.Statement

namespace Collatz.L4913

/-! Orbit bookkeeping -/

theorem collatzT_two_mul (y : ℕ) : collatzT (2 * y) = y := by
  unfold collatzT
  have : (2 * y) % 2 = 0 := by omega
  simp [this]

theorem iter_two_pow_mul (q y : ℕ) : ∀ k ≤ q, collatzT^[k] (2 ^ q * y) = 2 ^ (q - k) * y := by
  intro k
  induction k with
  | zero => intro _; simp
  | succ k ih =>
    intro hk
    rw [Function.iterate_succ_apply', ih (by omega)]
    have : 2 ^ (q - k) * y = 2 * (2 ^ (q - (k + 1)) * y) := by
      have : q - k = (q - (k + 1)) + 1 := by omega
      rw [this, pow_succ]; ring
    rw [this, collatzT_two_mul]

theorem oddCount_succ (x L : ℕ) :
    oddCount x (L + 1) = oddCount x L + if collatzT^[L] x % 2 = 1 then 1 else 0 := by
  unfold oddCount
  rw [Finset.range_add_one, Finset.filter_insert]
  by_cases h : collatzT^[L] x % 2 = 1
  · simp only [h, ↓reduceIte]
    rw [Finset.card_insert_of_notMem (by simp)]
  · simp only [h, ↓reduceIte]; rfl

theorem oddCount_add (n N L : ℕ) :
    oddCount n (N + L) = oddCount n N + oddCount (collatzT^[N] n) L := by
  induction L with
  | zero => simp [oddCount]
  | succ L ih =>
    rw [← add_assoc, oddCount_succ, oddCount_succ, ih, add_assoc]
    congr 2
    rw [← Function.iterate_add_apply, add_comm L N]

theorem affine_iter (x : ℕ) : ∀ k : ℕ,
    2 ^ k * (collatzT^[k] x : ℤ) = 3 ^ oddCount x k * x + windowDeposit x k := by
  intro k
  induction k with
  | zero => simp [oddCount, windowDeposit]
  | succ k ih =>
    rw [oddCount_succ, windowDeposit, Function.iterate_succ_apply']
    set y := collatzT^[k] x with hy
    rcases Nat.even_or_odd' y with ⟨m, hm | hm⟩
    · have h1 : ¬ y % 2 = 1 := by omega
      have hT : collatzT y = m := by rw [hm]; exact collatzT_two_mul m
      simp only [h1, ↓reduceIte]
      rw [hT, add_zero]
      have : (y : ℤ) = 2 * m := by exact_mod_cast hm
      rw [pow_succ]
      linear_combination ih - 2 ^ k * this
    · have h1 : y % 2 = 1 := by omega
      have hT : collatzT y = 3 * m + 2 := by
        unfold collatzT; simp only [show ¬ y % 2 = 0 by omega, ↓reduceIte]; omega
      simp only [h1, ↓reduceIte]
      rw [hT, pow_succ, pow_succ]
      have : (y : ℤ) = 2 * m + 1 := by exact_mod_cast hm
      push_cast
      linear_combination 3 * ih - 3 * 2 ^ k * this

/-! The pair identities -/

theorem oddCount_diff (n Ni L : ℕ) :
    oddCount n (Ni + L) - oddCount n Ni = oddCount (collatzT^[Ni] n) L := by
  rw [oddCount_add]; omega

theorem midDeposit_eq (n Ni L : ℕ) :
    midDeposit n Ni (Ni + L)
      = 2 ^ L * (collatzT^[Ni + L] n : ℤ)
        - 3 ^ (oddCount n (Ni + L) - oddCount n Ni) * (collatzT^[Ni] n : ℤ) := by
  have h := affine_iter (collatzT^[Ni] n) L
  rw [oddCount_diff]
  have hit : collatzT^[L] (collatzT^[Ni] n) = collatzT^[Ni + L] n := by
    rw [← Function.iterate_add_apply, add_comm L Ni]
  rw [hit] at h
  unfold midDeposit
  rw [Nat.add_sub_cancel_left]
  linear_combination -h

theorem deposit_pair (n Ni L : ℕ) :
    deposit n (Ni + L)
      = 3 ^ (oddCount n (Ni + L) - oddCount n Ni) * deposit n Ni
        + 2 ^ Ni * midDeposit n Ni (Ni + L) := by
  rw [midDeposit_eq]
  unfold deposit
  have : oddCount n (Ni + L) = oddCount n Ni + (oddCount n (Ni + L) - oddCount n Ni) := by
    rw [oddCount_add]; omega
  rw [pow_add 2 Ni L]
  conv_lhs => rw [this, pow_add]
  ring

theorem coefE_eq (n Ni L : ℕ) (d : ℤ) :
    coefE n Ni (Ni + L) d
      = 2 ^ (Ni + d.toNat) * (collatzT^[Ni] n : ℤ)
        - 2 ^ (Ni + L + (-d).toNat) * (collatzT^[Ni + L] n : ℤ) := by
  unfold coefE coefA coefB coefDelta deposit
  rw [midDeposit_eq]
  ring

/-! Primewise content -/

theorem delta_not_dvd (O : ℕ) (hO : 0 < O) (d : ℤ) :
    ¬ (3 : ℤ) ∣ 2 ^ d.toNat - 2 ^ (-d).toNat * 3 ^ O := by
  intro h
  have h3 : (3 : ℤ) ∣ 2 ^ (-d).toNat * 3 ^ O :=
    Dvd.dvd.mul_left (dvd_pow_self 3 (by omega)) _
  have h2 : (3 : ℤ) ∣ 2 ^ d.toNat := by
    have := dvd_add h h3
    simpa using this
  have := Int.Prime.dvd_pow' (p := 3) (by norm_num) h2
  omega

/-- The 3-adic truncation `min (s, v3 x)` as a natural number. -/
noncomputable def tr (s : ℕ) (x : ℤ) : ℕ :=
  if x = 0 then s else min s (padicValInt 3 x)

theorem min_v3_eq (s : ℕ) (x : ℤ) : min (s : ℕ∞) (v3 x) = (tr s x : ℕ∞) := by
  unfold v3 tr
  by_cases h : x = 0
  · simp [h]
  · simp only [h, ↓reduceIte]
    rcases le_total s (padicValInt 3 x) with hh | hh
    · rw [min_eq_left hh, min_eq_left (by exact_mod_cast hh)]
    · rw [min_eq_right hh, min_eq_right (by exact_mod_cast hh)]

theorem rho_eq (n Ni Nj : ℕ) (d : ℤ) :
    rho n Ni Nj d = tr (oddCount n Ni) (coefB n Ni Nj d) := by
  unfold rho
  rw [min_v3_eq]; simp

theorem tr_le (s : ℕ) (x : ℤ) : tr s x ≤ s := by
  unfold tr; split_ifs <;> omega

theorem le_tr_iff (s : ℕ) (x : ℤ) (m : ℕ) (hm : m ≤ s) : m ≤ tr s x ↔ (3 : ℤ) ^ m ∣ x := by
  have : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
  have := padicValInt_dvd_iff (p := 3) m x
  push_cast at this
  unfold tr
  by_cases h : x = 0
  · simp [h]; omega
  · simp only [h, ↓reduceIte, false_or] at this ⊢
    rw [this]; omega

theorem tr_eq_of_dvd_sub (s : ℕ) (x y : ℤ) (h : (3 : ℤ) ^ s ∣ x - y) : tr s x = tr s y := by
  have key : ∀ x y : ℤ, (3 : ℤ) ^ s ∣ x - y → tr s x ≤ tr s y := by
    intro x y h
    have h1 : (3 : ℤ) ^ tr s x ∣ x := (le_tr_iff s x _ (tr_le s x)).1 le_rfl
    have h2 : (3 : ℤ) ^ tr s x ∣ x - y := (pow_dvd_pow 3 (tr_le s x)).trans h
    exact (le_tr_iff s y _ (tr_le s x)).2 (by simpa using dvd_sub h1 h2)
  exact le_antisymm (key x y h) (key y x (by simpa using dvd_neg.2 h))

theorem gcd_three_pow (s : ℕ) (x : ℤ) : Nat.gcd (3 ^ s) x.natAbs = 3 ^ tr s x := by
  apply Nat.dvd_antisymm
  · obtain ⟨j, hj, hj3⟩ := (Nat.dvd_prime_pow Nat.prime_three).1
      ((Nat.gcd_dvd_left (3 ^ s) x.natAbs))
    have hx : (3 : ℤ) ^ j ∣ x := by
      have : ((3 ^ j : ℕ) : ℤ) ∣ x :=
        Int.natCast_dvd.2 (hj3 ▸ Nat.gcd_dvd_right _ _)
      exact_mod_cast this
    rw [hj3]
    exact pow_dvd_pow 3 ((le_tr_iff s x j hj).2 hx)
  · refine Nat.dvd_gcd (pow_dvd_pow 3 (tr_le s x)) ?_
    have : ((3 ^ tr s x : ℕ) : ℤ) ∣ x := by
      exact_mod_cast (le_tr_iff s x _ (tr_le s x)).1 le_rfl
    exact Int.natCast_dvd.1 this

theorem gcd_split (s : ℕ) (D x : ℤ) (hD : ¬ (3 : ℤ) ∣ D) :
    Int.gcd (3 ^ s * D) x = 3 ^ tr s x * Int.gcd D x := by
  have hcop : Nat.Coprime (3 ^ s) D.natAbs := by
    apply Nat.Coprime.pow_left
    rw [Nat.Prime.coprime_iff_not_dvd Nat.prime_three]
    intro h
    exact hD (Int.natCast_dvd.2 h)
  have habs : (3 ^ s * D : ℤ).natAbs = 3 ^ s * D.natAbs := by
    simp [Int.natAbs_mul, Int.natAbs_pow]
  unfold Int.gcd
  rw [habs, Nat.gcd_comm,
    Nat.Coprime.gcd_mul _ hcop, Nat.gcd_comm x.natAbs, gcd_three_pow, Nat.gcd_comm x.natAbs]

/-! The odd part of the gcd and the quality -/

theorem oddPart_two_pow_mul' (t x : ℕ) (hx : x ≠ 0) : oddPart (2 ^ t * x) = oddPart x := by
  unfold oddPart
  rw [padicValNat.mul (pow_ne_zero _ (by norm_num)) hx, padicValNat.prime_pow, pow_add,
    Nat.mul_div_mul_left _ _ (pow_pos (by norm_num) t)]

theorem oddPart_three_pow_mul (r x : ℕ) (hx : x ≠ 0) : oddPart (3 ^ r * x) = 3 ^ r * oddPart x := by
  have h2 : padicValNat 2 (3 ^ r) = 0 :=
    padicValNat.eq_zero_of_not_dvd (by
      intro h
      have := Nat.Prime.dvd_of_dvd_pow Nat.prime_two h
      omega)
  unfold oddPart
  rw [padicValNat.mul (pow_ne_zero _ (by norm_num)) hx, h2, zero_add]
  exact Nat.mul_div_assoc _ pow_padicValNat_dvd

theorem oddPart_gcd_two_pow_mul (a c k : ℕ) (ha : a ≠ 0) :
    oddPart (Nat.gcd a (2 ^ k * c)) = oddPart (Nat.gcd a c) := by
  have hG : Nat.gcd a c ≠ 0 := Nat.gcd_ne_zero_left ha
  have hGH : Nat.gcd a c ∣ Nat.gcd a (2 ^ k * c) :=
    Nat.gcd_dvd_gcd_of_dvd_right a (Dvd.intro_left _ rfl)
  have hHG : Nat.gcd a (2 ^ k * c) ∣ 2 ^ k * Nat.gcd a c := by
    rw [← Nat.gcd_mul_left]
    exact Nat.dvd_gcd ((Nat.gcd_dvd_left _ _).trans (Dvd.intro_left _ rfl)) (Nat.gcd_dvd_right _ _)
  obtain ⟨m, hm⟩ := hGH
  have hmk : m ∣ 2 ^ k := by
    rw [hm, mul_comm (2 ^ k)] at hHG
    exact Nat.dvd_of_mul_dvd_mul_left (Nat.pos_of_ne_zero hG) hHG
  obtain ⟨t, -, ht⟩ := (Nat.dvd_prime_pow Nat.prime_two).1 hmk
  rw [hm, ht, mul_comm, oddPart_two_pow_mul' _ _ hG]

theorem quality_identity (A B E : ℤ) (Γ r : ℕ) (hA : A ≠ 0) (hE : E ≠ 0)
    (hdvd : (Int.gcd A B : ℤ) ∣ E) (hodd : oddPart (Int.gcd A B) = 3 ^ r * Γ) :
    (2 : ℚ) ^ padicValInt 2 (E / (Int.gcd A B : ℤ))
        / (((|A| + |B| : ℤ) : ℚ) / (Int.gcd A B : ℚ))
      = (2 : ℚ) ^ padicValInt 2 E * 3 ^ r * Γ / ((|A| + |B| : ℤ) : ℚ) := by
  have hg : 0 < Int.gcd A B := Int.gcd_pos_of_ne_zero_left B hA
  obtain ⟨q, hq⟩ := hdvd
  have hq0 : q ≠ 0 := by rintro rfl; simp at hq; exact hE hq
  have hqE : E / (Int.gcd A B : ℤ) = q := by
    rw [hq]; exact Int.mul_ediv_cancel_left _ (by exact_mod_cast hg.ne')
  have hv : padicValInt 2 E = padicValNat 2 (Int.gcd A B) + padicValInt 2 q := by
    have : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩
    rw [hq, padicValInt.mul (by exact_mod_cast hg.ne') hq0]
    simp [padicValInt]
  have hgod : (Int.gcd A B : ℚ) = 2 ^ padicValNat 2 (Int.gcd A B) * (3 ^ r * Γ) := by
    have := two_pow_padicValNat_mul_oddPart (Int.gcd A B)
    rw [hodd] at this
    exact_mod_cast this.symm
  have hS : (0 : ℚ) < ((|A| + |B| : ℤ) : ℚ) := by
    have : 0 < |A| + |B| := by have := abs_pos.2 hA; positivity
    exact_mod_cast this
  rw [hqE, hv, pow_add]
  have hgq : (Int.gcd A B : ℚ) ≠ 0 := by exact_mod_cast hg.ne'
  rw [hgod] at hgq ⊢
  field_simp

/-! Nonvanishing on a divergent orbit -/

theorem no_periodic (n : ℕ) (hT : Filter.Tendsto (fun k => collatzT^[k] n) Filter.atTop Filter.atTop)
    (m p : ℕ) (hp : 0 < p) : collatzT^[p] (collatzT^[m] n) ≠ collatzT^[m] n := by
  intro h
  have hj : ∀ j : ℕ, collatzT^[m + p * j] n = collatzT^[m] n := by
    intro j
    induction j with
    | zero => simp
    | succ j ih =>
      have : m + p * (j + 1) = p + (m + p * j) := by ring
      rw [this, Function.iterate_add_apply, ih, h]
  obtain ⟨N0, hN0⟩ := Filter.eventually_atTop.1 (hT.eventually_gt_atTop (collatzT^[m] n))
  have := hN0 (m + p * N0) (by nlinarith)
  rw [hj] at this
  exact lt_irrefl _ this

theorem no_coincidence (n Ni L a b : ℕ)
    (hT : Filter.Tendsto (fun k => collatzT^[k] n) Filter.atTop Filter.atTop)
    (hL : 0 < L) (hO : oddCount n Ni < oddCount n (Ni + L))
    (h : 2 ^ a * collatzT^[Ni] n = 2 ^ b * collatzT^[Ni + L] n) : False := by
  have hy : collatzT^[L] (collatzT^[Ni] n) = collatzT^[Ni + L] n := by
    rw [← Function.iterate_add_apply, add_comm L Ni]
  have hp := no_periodic n hT
  rcases le_total b a with hba | hab
  · -- the later state is a dyadic multiple of the earlier one
    obtain ⟨m, rfl⟩ := Nat.exists_eq_add_of_le hba
    have h1 : 2 ^ m * collatzT^[Ni] n = collatzT^[Ni + L] n := by
      rw [pow_add, mul_assoc] at h
      exact Nat.eq_of_mul_eq_mul_left (pow_pos (by norm_num) _) h
    have h2 : collatzT^[m] (collatzT^[Ni + L] n) = collatzT^[Ni] n := by
      rw [← h1, iter_two_pow_mul m _ m le_rfl]; simp
    have : collatzT^[m + L] (collatzT^[Ni] n) = collatzT^[Ni] n := by
      rw [Function.iterate_add_apply, hy, h2]
    exact hp Ni (m + L) (by omega) this
  · -- the earlier state is a dyadic multiple of the later one
    obtain ⟨q, rfl⟩ := Nat.exists_eq_add_of_le hab
    have h1 : collatzT^[Ni] n = 2 ^ q * collatzT^[Ni + L] n := by
      rw [pow_add, mul_assoc] at h
      exact Nat.eq_of_mul_eq_mul_left (pow_pos (by norm_num) _) h
    have h2 : collatzT^[q] (collatzT^[Ni] n) = collatzT^[Ni + L] n := by
      rw [h1, iter_two_pow_mul q _ q le_rfl]; simp
    rcases lt_trichotomy L q with hlq | hlq | hql
    · have : collatzT^[q - L] (collatzT^[Ni + L] n) = collatzT^[Ni + L] n :=
        calc collatzT^[q - L] (collatzT^[Ni + L] n)
            = collatzT^[q - L] (collatzT^[L] (collatzT^[Ni] n)) := by rw [hy]
          _ = collatzT^[q - L + L] (collatzT^[Ni] n) := (Function.iterate_add_apply _ _ _ _).symm
          _ = collatzT^[q] (collatzT^[Ni] n) := by rw [Nat.sub_add_cancel hlq.le]
          _ = collatzT^[Ni + L] n := h2
      exact hp (Ni + L) (q - L) (by omega) this
    · subst hlq
      have hz : oddCount (collatzT^[Ni] n) L = 0 := by
        unfold oddCount
        rw [Finset.card_eq_zero, Finset.filter_eq_empty_iff]
        intro k hk
        have hk' := Finset.mem_range.1 hk
        rw [h1, iter_two_pow_mul L _ k hk'.le]
        have : L - k = (L - k - 1) + 1 := by omega
        have h2y : 2 ^ (L - k - 1 + 1) * collatzT^[Ni + L] n
            = 2 * (2 ^ (L - k - 1) * collatzT^[Ni + L] n) := by ring
        rw [this, h2y]
        omega
      rw [oddCount_add, hz] at hO
      omega
    · have : collatzT^[L - q] (collatzT^[Ni + L] n) = collatzT^[Ni + L] n :=
        calc collatzT^[L - q] (collatzT^[Ni + L] n)
            = collatzT^[L - q] (collatzT^[q] (collatzT^[Ni] n)) := by rw [h2]
          _ = collatzT^[L - q + q] (collatzT^[Ni] n) := (Function.iterate_add_apply _ _ _ _).symm
          _ = collatzT^[L] (collatzT^[Ni] n) := by rw [Nat.sub_add_cancel hql.le]
          _ = collatzT^[Ni + L] n := hy
      exact hp (Ni + L) (L - q) (by omega) this

theorem coefE_ne_zero_of_tendsto (n Ni L : ℕ) (d : ℤ)
    (hT : Filter.Tendsto (fun k => collatzT^[k] n) Filter.atTop Filter.atTop)
    (hL : 0 < L) (hO : oddCount n Ni < oddCount n (Ni + L)) :
    coefE n Ni (Ni + L) d ≠ 0 := by
  intro hE
  rw [coefE_eq, sub_eq_zero] at hE
  have hE' : 2 ^ (Ni + d.toNat) * collatzT^[Ni] n
      = 2 ^ (Ni + L + (-d).toNat) * collatzT^[Ni + L] n := by
    exact_mod_cast hE
  exact no_coincidence n Ni L _ _ hT hL hO hE'

/-! The claim -/

theorem claim : statement := by
  intro n _ Ni Nj hNi hij hO d
  obtain ⟨L, rfl⟩ := Nat.exists_eq_add_of_le hij.le
  have hL : 0 < L := by omega
  have hΔ : ¬ (3 : ℤ) ∣ coefDelta n Ni (Ni + L) d :=
    delta_not_dvd (oddCount n (Ni + L) - oddCount n Ni) (by omega) d
  have hA : coefA n Ni (Ni + L) d ≠ 0 := by
    intro h
    unfold coefA at h
    rcases mul_eq_zero.1 h with h | h
    · exact absurd h (pow_ne_zero _ (by norm_num))
    · exact hΔ (h ▸ dvd_zero _)
  have hgcd : Int.gcd (coefA n Ni (Ni + L) d) (coefB n Ni (Ni + L) d)
      = 3 ^ rho n Ni (Ni + L) d
        * Int.gcd (coefDelta n Ni (Ni + L) d) (2 ^ (Ni + (-d).toNat) * midDeposit n Ni (Ni + L)) := by
    rw [rho_eq]
    unfold coefA
    rw [gcd_split _ _ _ hΔ]
    unfold coefB
    rw [Int.gcd_mul_left_sub_right]
  refine ⟨deposit_pair n Ni L, ?_, ?_, ?_, ?_, hgcd, ?_, ?_⟩
  · intro h; exact hΔ (h ▸ dvd_zero _)
  · exact Int.isCoprime_iff_gcd_eq_one.1 (Int.prime_three.irreducible.coprime_iff_not_dvd.2 hΔ).symm
  · rw [min_v3_eq, min_v3_eq, tr_eq_of_dvd_sub]
    unfold coefE coefA
    exact ⟨-(coefDelta n Ni (Ni + L) d * n), by ring⟩
  · rw [rho_eq, min_v3_eq]
  · intro hE
    have hdvd : (Int.gcd (coefA n Ni (Ni + L) d) (coefB n Ni (Ni + L) d) : ℤ)
        ∣ coefE n Ni (Ni + L) d :=
      dvd_add (Dvd.dvd.mul_right (Int.gcd_dvd_left _ _) _) (Int.gcd_dvd_right _ _)
    refine quality_identity _ _ _ _ _ hA hE hdvd ?_
    have hΔ0 : (coefDelta n Ni (Ni + L) d).natAbs ≠ 0 := by
      intro h; exact hΔ (by rw [Int.natAbs_eq_zero.1 h]; exact dvd_zero _)
    have h2 : Int.gcd (coefDelta n Ni (Ni + L) d) (2 ^ (Ni + (-d).toNat) * midDeposit n Ni (Ni + L))
        = Nat.gcd (coefDelta n Ni (Ni + L) d).natAbs
            (2 ^ (Ni + (-d).toNat) * (midDeposit n Ni (Ni + L)).natAbs) := by
      simp [Int.gcd, Int.natAbs_mul, Int.natAbs_pow]
    have hne : Nat.gcd (coefDelta n Ni (Ni + L) d).natAbs
        (2 ^ (Ni + (-d).toNat) * (midDeposit n Ni (Ni + L)).natAbs) ≠ 0 :=
      Nat.gcd_ne_zero_left hΔ0
    rw [hgcd, oddPart_three_pow_mul _ _ (by rw [h2]; exact hne), h2,
      oddPart_gcd_two_pow_mul _ _ _ hΔ0]
    rfl
  · intro hT
    exact coefE_ne_zero_of_tendsto n Ni L d hT hL hO

end Collatz.L4913
