/-
Collatz/ModelsComputation/L5349_DyadicTernaryEnvelopeObstruction/Proof.lean
-- proof of claim L5349.

Wiki claim: wiki/theory/models_computation/weak_proper_interpretations/L5349_dyadic_ternary_envelope_obstruction
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders, its sections 2 and 5).

Proof route:

* Powers of 2 modulo powers of 3: `4^(3^b) = 1 + 3^(b+1) u` with
  `3 ∤ u` (`four_pow_three_pow`) gives the order `2 * 3^v` of 2 modulo
  `3^(v+1)` (`orderOf_two`, `two_pow_eq_one_iff`), so 2 is a primitive
  root modulo every power of 3 (`exists_two_pow_eq`,
  `exists_two_pow_mul_sub_dvd`), and `3^w ∣ 2^e ± 1` forces
  `3^w ≤ 3e` (`three_pow_le_of_dvd`, the LTE bound of the prose).
* Detector and envelope bounds: `f(m) ≤ |m| (lambda/3)^h` when
  `3^h ∣ m`, the matching lower bounds from a missing power of 3 or a
  bound on every power of 3 dividing `m` (`detector_le_of_dvd`,
  `detector_ge_of_not_dvd`, `detector_ge_tail`), and the infimum
  interface `envelope_le`, `le_envelope`, `envelope_eq_zero`.
* `delta < 1/2`: the terms `delta^j (2^j |n| + 2^s)` tend to 0
  (`envelope_small`). `delta = 1/2`: for `3 ∤ n` the primitive root
  gives `3^h ∣ 2^j n + q`, so a term is at most
  `(|n| + 2^s) (lambda/3)^h` (`envelope_half`).
* `delta > 1/2` (`envelope_large`, the prose's section 5): for
  `q = σ 2^s ∈ Q`, `h = s + 3` and `D = 2^h - 3q = 2^s (8 - 3σ)`,
  choose `E` with `3^(w+1) ∣ 2^E - D` in a window of one period above
  a fixed floor; `x = (2^(k+1) - 1)/3` with `k = E - h - 1` is an odd
  edge `x -> 2^k` whose source term `2^h x + q = (2^E - D)/3` is cheap
  (`edge_of_dvd`). Target terms with `j ≥ J` obey the uniform tail
  bound (`tail_val`, `exists_pow_div_ge`); for each of the finitely
  many head pairs `(j, q')` the valuation is that of the fixed nonzero
  numerator `2^j D + 2^(h+1) q'` (`odd_root_ne`), whose odd part is 5
  or 11. Taking `w` large separates source and target infima.
* `claim`: the three regimes, and the exclusion — `M_Q(2^L) = 0` for
  `delta ≤ 1/2` defeats uniform properness (`binTail_length_two_pow`),
  and the edge `x -> 2^k` with `x ≥ 3` defeats weakness for
  `delta > 1/2`.
-/
import Collatz.ModelsComputation.L5349_DyadicTernaryEnvelopeObstruction.Statement

namespace Collatz.L5349

/-! Powers of 2 modulo powers of 3 -/

/-- `4^(3^b) = 1 + 3^(b+1) u` with `3 ∤ u`. -/
theorem four_pow_three_pow (b : ℕ) :
    ∃ u : ℕ, 4 ^ 3 ^ b = 1 + 3 ^ (b + 1) * u ∧ ¬ 3 ∣ u := by
  induction b with
  | zero => exact ⟨1, by norm_num, by norm_num⟩
  | succ b ih =>
    obtain ⟨u, hu, h3⟩ := ih
    refine ⟨u + 3 * (3 ^ b * u ^ 2) + 3 * (3 ^ (2 * b) * u ^ 3), ?_, ?_⟩
    · rw [pow_succ 3 b, pow_mul, hu]; ring
    · generalize 3 ^ b * u ^ 2 = X
      generalize 3 ^ (2 * b) * u ^ 3 = Y
      omega

/-- The multiplicative order of 2 modulo `3^(v+1)` is `2 * 3^v`. -/
theorem orderOf_two (v : ℕ) : orderOf (2 : ZMod (3 ^ (v + 1))) = 2 * 3 ^ v := by
  have hcast : ∀ m : ℕ,
      (2 : ZMod (3 ^ (v + 1))) ^ m = ((2 ^ m : ℕ) : ZMod (3 ^ (v + 1))) := by
    intro m; push_cast; rfl
  have hfull : (2 : ZMod (3 ^ (v + 1))) ^ (2 * 3 ^ v) = 1 := by
    obtain ⟨u, hu, -⟩ := four_pow_three_pow v
    rw [hcast, pow_mul, show (2 : ℕ) ^ 2 = 4 by norm_num, hu]
    push_cast
    rw [show ((3 : ZMod (3 ^ (v + 1))) ^ (v + 1)) = ((3 ^ (v + 1) : ℕ) : ZMod (3 ^ (v + 1))) by
      push_cast; rfl, ZMod.natCast_self]
    ring
  have hlow : ∀ i : ℕ, i < v → (2 : ZMod (3 ^ (v + 1))) ^ (2 * 3 ^ i) ≠ 1 := by
    intro i hi h
    obtain ⟨u, hu, h3⟩ := four_pow_three_pow i
    rw [hcast, pow_mul, show (2 : ℕ) ^ 2 = 4 by norm_num, hu,
      show (1 : ZMod (3 ^ (v + 1))) = ((1 : ℕ) : ZMod (3 ^ (v + 1))) by push_cast; rfl,
      ZMod.natCast_eq_natCast_iff] at h
    have h := (Nat.modEq_iff_dvd' (by omega)).mp h.symm
    rw [Nat.add_sub_cancel_left] at h
    have h2 : 3 ^ (i + 1) * 3 ∣ 3 ^ (i + 1) * u := by
      rw [← pow_succ]; exact (Nat.pow_dvd_pow 3 (by omega : i + 1 + 1 ≤ v + 1)).trans h
    exact h3 (Nat.dvd_of_mul_dvd_mul_left (by positivity) h2)
  set o := orderOf (2 : ZMod (3 ^ (v + 1))) with ho
  have hdvd : o ∣ 2 * 3 ^ v := orderOf_dvd_of_pow_eq_one hfull
  have heven : 2 ∣ o := by
    have h1 : (2 : ZMod (3 ^ (v + 1))) ^ o = 1 := pow_orderOf_eq_one _
    have h2 := congrArg (ZMod.castHom (dvd_pow_self 3 (by omega : v + 1 ≠ 0)) (ZMod 3)) h1
    rw [map_pow, map_one, map_ofNat] at h2
    by_contra hodd
    obtain ⟨m, hm⟩ : ∃ m, o = 2 * m + 1 := ⟨o / 2, by omega⟩
    rw [hm, pow_succ, pow_mul, show ((2 : ZMod 3) ^ 2) = 1 by decide, one_pow, one_mul] at h2
    exact absurd h2 (by decide)
  obtain ⟨m, hm⟩ := heven
  have hm3 : m ∣ 3 ^ v := by
    rw [hm] at hdvd; exact Nat.dvd_of_mul_dvd_mul_left (by norm_num) hdvd
  obtain ⟨i, hi, rfl⟩ := (Nat.dvd_prime_pow Nat.prime_three).mp hm3
  have : i = v := by
    by_contra hne
    exact hlow i (by omega) (hm ▸ pow_orderOf_eq_one (2 : ZMod (3 ^ (v + 1))))
  rw [hm, this]

/-- `2^n = 1` modulo `3^(v+1)` exactly when `2 * 3^v ∣ n`. -/
theorem two_pow_eq_one_iff (v n : ℕ) :
    (2 : ZMod (3 ^ (v + 1))) ^ n = 1 ↔ 2 * 3 ^ v ∣ n := by
  rw [← orderOf_two v]; exact orderOf_dvd_iff_pow_eq_one.symm

/-- 2 is a primitive root modulo every power of 3. -/
theorem exists_two_pow_eq (v : ℕ) (u : ZMod (3 ^ v)) (hu : IsUnit u) :
    ∃ n : ℕ, (2 : ZMod (3 ^ v)) ^ n = u := by
  cases v with
  | zero => exact ⟨0, Subsingleton.elim (α := ZMod 1) _ _⟩
  | succ w =>
    have : NeZero (3 ^ (w + 1)) := ⟨by positivity⟩
    have hcop : Nat.Coprime 2 (3 ^ (w + 1)) := Nat.Coprime.pow_right _ (by norm_num)
    set g : (ZMod (3 ^ (w + 1)))ˣ := ZMod.unitOfCoprime 2 hcop with hg
    have hgv : (g : ZMod (3 ^ (w + 1))) = 2 := by rw [hg, ZMod.coe_unitOfCoprime]; push_cast; rfl
    have hord : orderOf g = 2 * 3 ^ w := by rw [← orderOf_units, hgv, orderOf_two]
    have hcard : Fintype.card (ZMod (3 ^ (w + 1)))ˣ = 2 * 3 ^ w := by
      rw [ZMod.card_units_eq_totient, Nat.totient_prime_pow_succ Nat.prime_three]; ring
    classical
    have himg : (Finset.range (2 * 3 ^ w)).image (fun n => g ^ n) = Finset.univ := by
      apply Finset.eq_univ_of_card
      rw [Finset.card_image_of_injOn, Finset.card_range, hcard]
      intro a ha b hb hab
      exact pow_injOn_Iio_orderOf (x := g) (by simpa [hord] using ha) (by simpa [hord] using hb) hab
    have hmem : hu.unit ∈ (Finset.range (2 * 3 ^ w)).image (fun n => g ^ n) := by
      rw [himg]; exact Finset.mem_univ _
    obtain ⟨n, -, hn⟩ := Finset.mem_image.mp hmem
    refine ⟨n, ?_⟩
    have := congrArg Units.val hn
    rw [Units.val_pow_eq_pow_val, hgv, IsUnit.unit_spec] at this
    exact this

/-- Divisibility by `3^v` as vanishing in `ZMod (3^v)`. -/
theorem three_pow_dvd_iff (v : ℕ) (z : ℤ) : (3 : ℤ) ^ v ∣ z ↔ (z : ZMod (3 ^ v)) = 0 := by
  rw [ZMod.intCast_zmod_eq_zero_iff_dvd]; push_cast; rfl

/-- An integer prime to 3 is a unit modulo `3^v`. -/
theorem isUnit_of_not_dvd (v : ℕ) (a : ℤ) (ha : ¬ (3 : ℤ) ∣ a) :
    IsUnit (a : ZMod (3 ^ v)) := by
  have hc : IsCoprime ((3 : ℤ) ^ v) a :=
    ((Prime.coprime_iff_not_dvd Int.prime_three).mpr ha).pow_left
  obtain ⟨x, y, hxy⟩ := hc
  have h0 := (three_pow_dvd_iff v ((3 : ℤ) ^ v)).mp dvd_rfl
  have := congrArg (fun z : ℤ => (z : ZMod (3 ^ v))) hxy
  simp only [Int.cast_add, Int.cast_mul, Int.cast_one] at this
  rw [h0, mul_zero, zero_add, mul_comm] at this
  exact IsUnit.of_mul_eq_one _ this

/-- For `a, b` prime to 3 some `2^n a ≡ b` modulo `3^v`. -/
theorem exists_two_pow_mul_sub_dvd (v : ℕ) (a b : ℤ) (ha : ¬ (3 : ℤ) ∣ a)
    (hb : ¬ (3 : ℤ) ∣ b) :
    ∃ n : ℕ, (3 : ℤ) ^ v ∣ 2 ^ n * a - b := by
  have hua := isUnit_of_not_dvd v a ha
  have hub := isUnit_of_not_dvd v b hb
  obtain ⟨n, hn⟩ := exists_two_pow_eq v ((b : ZMod (3 ^ v)) * ↑(hua.unit⁻¹))
    (hub.mul (Units.isUnit _))
  refine ⟨n, ?_⟩
  rw [three_pow_dvd_iff]
  push_cast
  rw [hn, mul_assoc]
  rw [hua.val_inv_mul, mul_one, sub_self]

/-- The 3-adic size of `2^e ± 1`: if `3^w ∣ 2^e + σ` with `σ = ±1` and
`e ≥ 1`, then `3^w ≤ 3e`. -/
theorem three_pow_le_of_dvd (e w : ℕ) (he : 1 ≤ e) (σ : ℤ) (hσ : σ = 1 ∨ σ = -1)
    (h : (3 : ℤ) ^ w ∣ 2 ^ e + σ) : 3 ^ w ≤ 3 * e := by
  cases w with
  | zero => simp; omega
  | succ v =>
    rw [three_pow_dvd_iff] at h
    push_cast at h
    have h2 : (2 : ZMod (3 ^ (v + 1))) ^ (2 * e) = 1 := by
      have he' : (2 : ZMod (3 ^ (v + 1))) ^ e = -σ := by linear_combination h
      rw [mul_comm, pow_mul, he']
      rcases hσ with rfl | rfl <;> simp
    rw [two_pow_eq_one_iff] at h2
    have h3 : 3 ^ v ∣ e := Nat.dvd_of_mul_dvd_mul_left (by norm_num) h2
    have := Nat.le_of_dvd (by omega) h3
    rw [pow_succ]; omega

/-! Signed powers of two -/

/-- A signed power of two is `σ 2^s` with `σ = ±1`. -/
theorem signed_rep {q : ℤ} (hq : IsSignedPowTwo q) :
    ∃ s : ℕ, ∃ σ : ℤ, (σ = 1 ∨ σ = -1) ∧ q = σ * 2 ^ s := by
  obtain ⟨s, h | h⟩ := hq
  · exact ⟨s, 1, Or.inl rfl, by rw [h]; ring⟩
  · exact ⟨s, -1, Or.inr rfl, by rw [h]; ring⟩

theorem not_three_dvd_two_pow (s : ℕ) : ¬ (3 : ℤ) ∣ 2 ^ s := by
  intro h
  have := Int.prime_three.dvd_of_dvd_pow h
  norm_num at this

theorem not_three_dvd_signed (s : ℕ) (σ : ℤ) (hσ : σ = 1 ∨ σ = -1) :
    ¬ (3 : ℤ) ∣ σ * 2 ^ s := by
  rcases hσ with rfl | rfl
  · simpa using not_three_dvd_two_pow s
  · simpa using not_three_dvd_two_pow s

/-- `|2^j n + σ 2^s| ≤ 2^j |n| + 2^s`. -/
theorem abs_arg_le (j s : ℕ) (n σ : ℤ) (hσ : σ = 1 ∨ σ = -1) :
    |(((2 : ℤ) ^ j * n + σ * 2 ^ s : ℤ) : ℝ)| ≤ 2 ^ j * |(n : ℝ)| + 2 ^ s := by
  push_cast
  refine (abs_add_le _ _).trans ?_
  rw [abs_mul, abs_mul, abs_pow, abs_pow, abs_two]
  rcases hσ with rfl | rfl <;> simp

/-! Detector bounds -/

theorem detector_nonneg {lam : ℝ} (hl : 0 ≤ lam) (m : ℤ) : 0 ≤ detector lam m := by
  unfold detector
  split_ifs
  · exact le_rfl
  · exact mul_nonneg (abs_nonneg _) (pow_nonneg (by positivity) _)

/-- `f(m) ≤ |m| (lambda/3)^h` when `3^h ∣ m`. -/
theorem detector_le_of_dvd {lam : ℝ} (hl : 0 ≤ lam) (hl3 : lam ≤ 3) (m : ℤ) (h : ℕ)
    (hd : (3 : ℤ) ^ h ∣ m) : detector lam m ≤ |(m : ℝ)| * (lam / 3) ^ h := by
  unfold detector
  split_ifs with hm
  · subst hm; simp
  · have hv : h ≤ padicValNat 3 m.natAbs := by
      rw [← padicValNat_dvd_iff_le (Int.natAbs_ne_zero.mpr hm)]
      have : ((3 ^ h : ℕ) : ℤ) ∣ m := by push_cast; exact hd
      exact Int.ofNat_dvd_left.mp this
    exact mul_le_mul_of_nonneg_left
      (pow_le_pow_of_le_one (by positivity) (by linarith) hv) (abs_nonneg _)

theorem detector_le_abs {lam : ℝ} (hl : 0 ≤ lam) (hl3 : lam ≤ 3) (m : ℤ) :
    detector lam m ≤ |(m : ℝ)| := by
  simpa using detector_le_of_dvd hl hl3 m 0 (by simp)

/-- `f(m) ≥ |m| (lambda/3)^c` when `3^(c+1) ∤ m`. -/
theorem detector_ge_of_not_dvd {lam : ℝ} (hl : 0 < lam) (hl3 : lam ≤ 3) (m : ℤ) (hm : m ≠ 0)
    (c : ℕ) (hc : ¬ (3 : ℤ) ^ (c + 1) ∣ m) :
    |(m : ℝ)| * (lam / 3) ^ c ≤ detector lam m := by
  unfold detector
  simp only [hm, ↓reduceIte]
  have hv : padicValNat 3 m.natAbs ≤ c := by
    by_contra hlt
    apply hc
    have : 3 ^ (c + 1) ∣ m.natAbs :=
      (padicValNat_dvd_iff_le (Int.natAbs_ne_zero.mpr hm)).mpr (by omega)
    have := Int.ofNat_dvd_left.mpr this
    push_cast at this
    exact this
  exact mul_le_mul_of_nonneg_left
    (pow_le_pow_of_le_one (by positivity) (by linarith) hv) (abs_nonneg _)

/-- `f(m) ≥ |m| (lambda/3)^n / B` when every power `3^w` dividing `m`
is at most `3^n B` (here `lambda ≥ 1`). -/
theorem detector_ge_tail {lam : ℝ} (hl : 1 ≤ lam) (hl3 : lam ≤ 3) (m : ℤ) (hm : m ≠ 0)
    (n B : ℕ) (hB1 : 1 ≤ B) (hB : ∀ w : ℕ, (3 : ℤ) ^ w ∣ m → 3 ^ w ≤ 3 ^ n * B) :
    |(m : ℝ)| * (lam / 3) ^ n / B ≤ detector lam m := by
  unfold detector
  simp only [hm, ↓reduceIte]
  set v := padicValNat 3 m.natAbs with hv
  have hvd : (3 : ℤ) ^ v ∣ m := by
    have := Int.ofNat_dvd_left.mpr (@pow_padicValNat_dvd 3 m.natAbs)
    push_cast at this
    exact this
  have hle := hB v hvd
  have hB0 : (0 : ℝ) < B := by exact_mod_cast hB1
  have hκ0 : 0 ≤ lam / 3 := by positivity
  have hκ1 : lam / 3 ≤ 1 := by linarith
  suffices hs : (lam / 3) ^ n / B ≤ (lam / 3) ^ v by
    rw [mul_div_assoc]
    exact mul_le_mul_of_nonneg_left hs (abs_nonneg _)
  rcases le_or_gt v n with hvn | hvn
  · calc (lam / 3) ^ n / B ≤ (lam / 3) ^ n :=
          div_le_self (pow_nonneg hκ0 _) (by exact_mod_cast hB1)
      _ ≤ (lam / 3) ^ v := pow_le_pow_of_le_one hκ0 hκ1 hvn
  · obtain ⟨d, hd⟩ : ∃ d, v = n + d := ⟨v - n, by omega⟩
    rw [hd, pow_add] at hle ⊢
    have h3d : 3 ^ d ≤ B := Nat.le_of_mul_le_mul_left hle (by positivity)
    have h3d' : (3 : ℝ) ^ d ≤ B := by exact_mod_cast h3d
    have hκd : (1 / 3 : ℝ) ^ d ≤ (lam / 3) ^ d :=
      pow_le_pow_left₀ (by norm_num) (by linarith) d
    have hinv : (1 : ℝ) / B ≤ (1 / 3) ^ d := by
      rw [one_div_pow]
      exact one_div_le_one_div_of_le (by positivity) h3d'
    calc (lam / 3) ^ n / B = (lam / 3) ^ n * (1 / B) := by ring
      _ ≤ (lam / 3) ^ n * (lam / 3) ^ d :=
          mul_le_mul_of_nonneg_left (hinv.trans hκd) (pow_nonneg hκ0 _)

/-! Envelope bounds -/

theorem envelope_bddBelow {lam δ : ℝ} (hl : 0 ≤ lam) (hδ : 0 ≤ δ) (Q : Finset ℤ)
    (n : ℤ) :
    BddBelow {t : ℝ | ∃ j : ℕ, ∃ q ∈ Q, t = δ ^ j * detector lam (2 ^ j * n + q)} :=
  ⟨0, by
    rintro t ⟨j, q, -, rfl⟩
    exact mul_nonneg (pow_nonneg hδ j) (detector_nonneg hl _)⟩

theorem envelope_le {lam δ : ℝ} (hl : 0 ≤ lam) (hδ : 0 ≤ δ) (Q : Finset ℤ) (n : ℤ)
    (j : ℕ)
    (q : ℤ) (hq : q ∈ Q) : envelope lam δ Q n ≤ δ ^ j * detector lam (2 ^ j * n + q) :=
  csInf_le (envelope_bddBelow hl hδ Q n) ⟨j, q, hq, rfl⟩

theorem le_envelope {lam δ : ℝ} {Q : Finset ℤ} (hQ : Q.Nonempty) (n : ℤ) (L : ℝ)
    (h : ∀ j : ℕ, ∀ q ∈ Q, L ≤ δ ^ j * detector lam (2 ^ j * n + q)) :
    L ≤ envelope lam δ Q n := by
  obtain ⟨q, hq⟩ := hQ
  exact le_csInf ⟨_, 0, q, hq, rfl⟩ (by rintro t ⟨j, q, hq, rfl⟩; exact h j q hq)

/-- The envelope vanishes when its terms come arbitrarily close to 0. -/
theorem envelope_eq_zero {lam δ : ℝ} (hl : 0 ≤ lam) (hδ : 0 ≤ δ) {Q : Finset ℤ}
    (hQ : Q.Nonempty) (n : ℤ)
    (h : ∀ ε : ℝ, 0 < ε →
      ∃ j : ℕ, ∃ q ∈ Q, δ ^ j * detector lam (2 ^ j * n + q) < ε) :
    envelope lam δ Q n = 0 := by
  have h0 : 0 ≤ envelope lam δ Q n :=
    le_envelope hQ n 0 (fun j _ _ => mul_nonneg (pow_nonneg hδ j) (detector_nonneg hl _))
  refine le_antisymm ?_ h0
  by_contra hpos
  rw [not_le] at hpos
  obtain ⟨j, q, hq, hlt⟩ := h _ hpos
  exact absurd (envelope_le hl hδ Q n j q hq) (not_le.mpr hlt)

/-! Small discounts -/

/-- `delta < 1/2`: the envelope vanishes everywhere. -/
theorem envelope_small {lam δ : ℝ} {Q : Finset ℤ} (hl1 : 1 < lam) (hl2 : lam ≤ 2)
    (hδ0 : 0 < δ)
    (hδ : δ < 1 / 2) (hQ : Q.Nonempty) (hQs : ∀ q ∈ Q, IsSignedPowTwo q) (n : ℤ) :
    envelope lam δ Q n = 0 := by
  apply envelope_eq_zero (by linarith) hδ0.le hQ n
  intro ε hε
  obtain ⟨q, hq⟩ := hQ
  obtain ⟨s, σ, hσ, rfl⟩ := signed_rep (hQs q hq)
  have hC : 0 < |(n : ℝ)| + 2 ^ s := by positivity
  obtain ⟨j, hj⟩ := exists_pow_lt_of_lt_one (div_pos hε hC) (show 2 * δ < 1 by linarith)
  refine ⟨j, σ * 2 ^ s, hq, ?_⟩
  have h1 : (1 : ℝ) ≤ 2 ^ j := one_le_pow₀ (by norm_num)
  have hδj : 0 < δ ^ j := pow_pos hδ0 j
  calc δ ^ j * detector lam (2 ^ j * n + σ * 2 ^ s)
      ≤ δ ^ j * (2 ^ j * |(n : ℝ)| + 2 ^ s) := by
        refine mul_le_mul_of_nonneg_left ?_ hδj.le
        exact (detector_le_abs (by linarith) (by linarith) _).trans (abs_arg_le j s n σ hσ)
    _ ≤ (2 * δ) ^ j * (|(n : ℝ)| + 2 ^ s) := by
        rw [mul_pow]
        have : δ ^ j * 2 ^ s ≤ 2 ^ j * δ ^ j * 2 ^ s := by
          calc δ ^ j * 2 ^ s = 1 * (δ ^ j * 2 ^ s) := by ring
            _ ≤ 2 ^ j * (δ ^ j * 2 ^ s) := mul_le_mul_of_nonneg_right h1 (by positivity)
            _ = 2 ^ j * δ ^ j * 2 ^ s := by ring
        nlinarith
    _ < ε := by rwa [lt_div_iff₀ hC] at hj

/-! The critical discount -/

/-- `delta = 1/2`: the envelope vanishes off the multiples of 3. -/
theorem envelope_half {lam : ℝ} {Q : Finset ℤ} (hl1 : 1 < lam) (hl2 : lam ≤ 2)
    (hQ : Q.Nonempty) (hQs : ∀ q ∈ Q, IsSignedPowTwo q) (n : ℤ) (hn : ¬ (3 : ℤ) ∣ n) :
    envelope lam (1 / 2) Q n = 0 := by
  apply envelope_eq_zero (by linarith) (by norm_num) hQ n
  intro ε hε
  obtain ⟨q, hq⟩ := hQ
  obtain ⟨s, σ, hσ, rfl⟩ := signed_rep (hQs q hq)
  have hC : 0 < |(n : ℝ)| + 2 ^ s := by positivity
  obtain ⟨h, hh⟩ := exists_pow_lt_of_lt_one (div_pos hε hC) (show lam / 3 < 1 by linarith)
  obtain ⟨j, hj⟩ := exists_two_pow_mul_sub_dvd h n (-(σ * 2 ^ s)) hn
    (by rw [dvd_neg]; exact not_three_dvd_signed s σ hσ)
  rw [sub_neg_eq_add] at hj
  refine ⟨j, σ * 2 ^ s, hq, ?_⟩
  have hκ : 0 ≤ (lam / 3) ^ h := pow_nonneg (by positivity) _
  have hhalf : (1 / 2 : ℝ) ^ j * 2 ^ j = 1 := by rw [← mul_pow]; norm_num
  have hhalf1 : (1 / 2 : ℝ) ^ j ≤ 1 := pow_le_one₀ (by norm_num) (by norm_num)
  calc (1 / 2 : ℝ) ^ j * detector lam (2 ^ j * n + σ * 2 ^ s)
      ≤ (1 / 2) ^ j * ((2 ^ j * |(n : ℝ)| + 2 ^ s) * (lam / 3) ^ h) := by
        refine mul_le_mul_of_nonneg_left ?_ (by positivity)
        refine (detector_le_of_dvd (by linarith) (by linarith) _ h hj).trans ?_
        exact mul_le_mul_of_nonneg_right (abs_arg_le j s n σ hσ) hκ
    _ = ((1 / 2) ^ j * 2 ^ j) * |(n : ℝ)| * (lam / 3) ^ h
          + (1 / 2) ^ j * 2 ^ s * (lam / 3) ^ h := by ring
    _ ≤ (|(n : ℝ)| + 2 ^ s) * (lam / 3) ^ h := by
        rw [hhalf]
        have : (1 / 2 : ℝ) ^ j * 2 ^ s * (lam / 3) ^ h ≤ 2 ^ s * (lam / 3) ^ h :=
          mul_le_mul_of_nonneg_right (mul_le_of_le_one_left (by positivity) hhalf1) hκ
        linarith
    _ < ε := by rw [mul_comm]; rwa [lt_div_iff₀ hC] at hh

/-! Larger discounts -/

/-- `R^j / (1 + j)` eventually exceeds every bound when `R > 1`. -/
theorem exists_pow_div_ge {R : ℝ} (hR : 1 < R) (C : ℝ) :
    ∃ J : ℕ, ∀ j : ℕ, J ≤ j → C ≤ R ^ j / (1 + j) := by
  set C' := max C 1 with hC'
  have hC'0 : 0 < C' := lt_of_lt_of_le one_pos (le_max_right _ _)
  have ht := tendsto_pow_const_div_const_pow_of_one_lt 1 hR
  have hev := ht.eventually (gt_mem_nhds (show (0 : ℝ) < 1 / (2 * C') by positivity))
  obtain ⟨J0, hJ0⟩ := Filter.eventually_atTop.mp hev
  refine ⟨max J0 1, fun j hj => ?_⟩
  have h1 := hJ0 j (le_of_max_le_left hj)
  have hj1 : (1 : ℝ) ≤ j := by exact_mod_cast le_of_max_le_right hj
  have hRj : 0 < R ^ j := pow_pos (by linarith) j
  rw [pow_one, div_lt_div_iff₀ hRj (by positivity)] at h1
  rw [le_div_iff₀ (by positivity)]
  calc C * (1 + j) ≤ C' * (1 + j) :=
        mul_le_mul_of_nonneg_right (le_max_left _ _) (by positivity)
    _ ≤ C' * (2 * j) := by gcongr; linarith
    _ = j * (2 * C') := by ring
    _ ≤ R ^ j := by linarith

/-- From `3^(w+1) ∣ 2^E - D`, `D = 2^h - 3 q0`: the odd edge
`x -> 2^(E-h-1)` with `3x + 1 = 2^(E-h)`, and its cheap source term
`2^h x + q0 = (2^E - D)/3`, divisible by `3^w`. -/
theorem edge_of_dvd (h E w : ℕ) (q0 : ℤ) (hE : h + 3 ≤ E)
    (hdiv : (3 : ℤ) ^ (w + 1) ∣ 2 ^ E - (2 ^ h - 3 * q0)) :
    ∃ x : ℕ, 1 < x ∧ Odd x ∧ collatzT x = 2 ^ (E - h - 1) ∧
      3 * ((2 : ℤ) ^ h * x + q0) = 2 ^ E - (2 ^ h - 3 * q0) ∧
      (3 : ℤ) ^ w ∣ 2 ^ h * x + q0 := by
  have hEsplit : (2 : ℤ) ^ E = 2 ^ h * 2 ^ (E - h) := by rw [← pow_add]; congr 1; omega
  have h3 : (3 : ℤ) ∣ 2 ^ h * (2 ^ (E - h) - 1) := by
    have h3' : (3 : ℤ) ∣ 2 ^ E - (2 ^ h - 3 * q0) := (dvd_pow_self 3 (by omega)).trans hdiv
    have : (2 : ℤ) ^ h * (2 ^ (E - h) - 1) = (2 ^ E - (2 ^ h - 3 * q0)) - 3 * q0 := by
      rw [hEsplit]; ring
    rw [this]; exact dvd_sub h3' (dvd_mul_right 3 q0)
  have hcop : IsCoprime (3 : ℤ) (2 ^ h) :=
    (Int.isCoprime_iff_gcd_eq_one.mpr (by norm_num)).pow_right
  obtain ⟨z, hz⟩ := hcop.dvd_of_dvd_mul_left h3
  have hpow8 : (8 : ℤ) ≤ 2 ^ (E - h) := by
    calc (8 : ℤ) = 2 ^ 3 := by norm_num
      _ ≤ 2 ^ (E - h) := pow_le_pow_right₀ (by norm_num) (by omega)
  have hz0 : 0 ≤ z := by linarith
  lift z to ℕ using hz0 with x
  have hx : 3 * x + 1 = 2 ^ (E - h) := by
    have : (3 * (x : ℤ) + 1) = 2 ^ (E - h) := by linarith
    exact_mod_cast this
  have hsplit : 2 ^ (E - h) = 2 * 2 ^ (E - h - 1) := by rw [← pow_succ']; congr 1; omega
  have hx8 : 8 ≤ 2 ^ (E - h) := by
    calc 8 = 2 ^ 3 := by norm_num
      _ ≤ 2 ^ (E - h) := Nat.pow_le_pow_right (by norm_num) (by omega)
  have hxodd : x % 2 = 1 := by omega
  have hm3 : 3 * ((2 : ℤ) ^ h * x + q0) = 2 ^ E - (2 ^ h - 3 * q0) := by
    rw [hEsplit]; linear_combination (-(2 : ℤ) ^ h) * hz
  refine ⟨x, by omega, Nat.odd_iff.mpr hxodd, ?_, hm3, ?_⟩
  · rw [collatzT_of_odd hxodd]; omega
  · rw [← hm3, pow_succ'] at hdiv
    exact (mul_dvd_mul_iff_left (by norm_num)).mp hdiv

/-- `|2^(k+j) + σ 2^s| ≥ 2^(k+j)/2` once `2^(s+1) ≤ 2^k`. -/
theorem arg_abs_ge (k j s : ℕ) (σ : ℤ) (hσ : σ = 1 ∨ σ = -1) (hk : 2 * 2 ^ s ≤ 2 ^ k) :
    (2 : ℝ) ^ k * 2 ^ j / 2 ≤ |(((2 : ℤ) ^ j * 2 ^ k + σ * 2 ^ s : ℤ) : ℝ)| := by
  have hk' : (2 : ℝ) * 2 ^ s ≤ 2 ^ k := by exact_mod_cast hk
  have hkj : (2 : ℝ) ^ k ≤ 2 ^ k * 2 ^ j :=
    le_mul_of_one_le_right (by positivity) (one_le_pow₀ (by norm_num))
  have hs : (0 : ℝ) < 2 ^ s := by positivity
  refine le_trans ?_ (le_abs_self _)
  rcases hσ with rfl | rfl <;> push_cast <;> linarith

/-- The 3-adic size of a target argument: `3^w ∣ 2^(k+j) + σ 2^s`
forces `3^w ≤ 3(k+j)`. -/
theorem tail_val (k j s : ℕ) (σ : ℤ) (hσ : σ = 1 ∨ σ = -1) (hk : 2 * 2 ^ s ≤ 2 ^ k)
    (w : ℕ)
    (h : (3 : ℤ) ^ w ∣ 2 ^ j * 2 ^ k + σ * 2 ^ s) : 3 ^ w ≤ 3 * (k + j) := by
  have hsk : s < k := by
    by_contra hle
    have : 2 ^ k ≤ 2 ^ s := Nat.pow_le_pow_right (by norm_num) (by omega)
    have : 0 < 2 ^ s := by positivity
    omega
  have hsplit : (2 : ℤ) ^ j * 2 ^ k + σ * 2 ^ s = 2 ^ s * (2 ^ (k + j - s) + σ) := by
    have : (2 : ℤ) ^ j * 2 ^ k = 2 ^ s * 2 ^ (k + j - s) := by
      rw [← pow_add, ← pow_add]; congr 1; omega
    rw [this]; ring
  rw [hsplit] at h
  have hcop : IsCoprime ((3 : ℤ) ^ w) (2 ^ s) :=
    ((Int.isCoprime_iff_gcd_eq_one.mpr (by norm_num)).pow_left).pow_right
  have := three_pow_le_of_dvd (k + j - s) w (by omega) σ hσ (hcop.dvd_of_dvd_mul_left h)
  omega

/-- The head numerators `2^j D + 2^(h+1) q'` are nonzero: `D` has odd
part 5 or 11 and `q'` is a signed power of two. -/
theorem odd_root_ne (j s s' : ℕ) (σ σ' : ℤ) (hσ : σ = 1 ∨ σ = -1)
    (hσ' : σ' = 1 ∨ σ' = -1) :
    (2 : ℤ) ^ j * (2 ^ s * (8 - 3 * σ)) + 2 ^ (s + 3 + 1) * (σ' * 2 ^ s') ≠ 0 := by
  intro h
  have hdvd : (8 - 3 * σ) ∣ (2 : ℤ) ^ (s + 4 + s') := by
    rcases hσ' with rfl | rfl
    · exact Dvd.intro (-(2 ^ j * 2 ^ s)) (by linear_combination (-1 : ℤ) * h)
    · exact Dvd.intro (2 ^ j * 2 ^ s) (by linear_combination h)
  have hp : ∀ p : ℕ, p.Prime → p ≠ 2 → ¬ (p : ℤ) ∣ 2 ^ (s + 4 + s') := by
    intro p hp hp2 hd
    have : p ∣ 2 ^ (s + 4 + s') := by exact_mod_cast hd
    have := (Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp (hp.dvd_of_dvd_pow this)
    exact hp2 this
  rcases hσ with rfl | rfl
  · exact hp 5 (by norm_num) (by norm_num) (by norm_num at hdvd ⊢; exact hdvd)
  · exact hp 11 (by norm_num) (by norm_num) (by norm_num at hdvd ⊢; exact hdvd)

/-- `delta > 1/2`: an actual odd edge `x -> 2^k`, `x > 1`, with
`M_Q(x) < M_Q(2^k)`. -/
theorem envelope_large {lam δ : ℝ} {Q : Finset ℤ} (hl1 : 1 < lam) (hl2 : lam ≤ 2)
    (hδ1 : 1 / 2 < δ) (hQ : Q.Nonempty) (hQs : ∀ q ∈ Q, IsSignedPowTwo q) :
    ∃ x k : ℕ, 1 < x ∧ Odd x ∧ collatzT x = 2 ^ k ∧
      envelope lam δ Q x < envelope lam δ Q (2 ^ k) := by
  have hl0 : 0 < lam := by linarith
  have hl3 : lam ≤ 3 := by linarith
  have hκ0 : 0 < lam / 3 := by positivity
  have hκ1 : lam / 3 < 1 := by linarith
  have hδ0 : 0 < δ := by linarith
  have hR : 1 < 2 * δ := by linarith
  obtain ⟨q0, hq0⟩ := hQ
  obtain ⟨s, σ, hσ, hq0e⟩ := signed_rep (hQs q0 hq0)
  -- the source root `D = 2^h - 3 q0 = 2^s (8 - 3σ)`, `h = s + 3`
  obtain ⟨h, hh⟩ : ∃ h : ℕ, h = s + 3 := ⟨_, rfl⟩
  obtain ⟨D, hD⟩ : ∃ D : ℤ, D = 2 ^ h - 3 * q0 := ⟨_, rfl⟩
  have hDe : D = 2 ^ s * (8 - 3 * σ) := by rw [hD, hh, hq0e, pow_add]; ring
  have hDpos : 0 < D := by
    rw [hDe]; rcases hσ with rfl | rfl <;> norm_num
  have hDlt : D < 2 ^ (h + 1) := by
    rw [hDe, hh, show s + 3 + 1 = s + 4 by ring, pow_add]
    rcases hσ with rfl | rfl <;> norm_num
  have hD3 : ¬ (3 : ℤ) ∣ D := by
    intro hd; apply not_three_dvd_two_pow h
    have := dvd_add hd (dvd_mul_right 3 q0)
    rw [hD] at this; simpa using this
  -- the sizes fixed by `Q`
  obtain ⟨Bq, hBq⟩ : ∃ B : ℕ, B = Q.sup Int.natAbs := ⟨_, rfl⟩
  obtain ⟨L0, hL0⟩ : ∃ L : ℕ, L = h + Bq + 3 := ⟨_, rfl⟩
  obtain ⟨A, hA⟩ : ∃ A : ℝ, A = δ ^ h * 2 ^ (h + 1) / 3 := ⟨_, rfl⟩
  have hA0 : 0 < A := by rw [hA]; positivity
  obtain ⟨J, hJ⟩ := exists_pow_div_ge hR (2 * ((6 * (L0 + 1) : ℕ) : ℝ) * A)
  obtain ⟨Cmax, hCmax⟩ : ∃ C : ℕ, C = ((Finset.range J) ×ˢ Q).sup
      (fun p : ℕ × ℤ => padicValNat 3 ((2 : ℤ) ^ p.1 * D + 2 ^ (h + 1) * p.2).natAbs) :=
    ⟨_, rfl⟩
  obtain ⟨n0, hn0⟩ := exists_pow_lt_of_lt_one
    (show 0 < (lam / 3) ^ Cmax / (2 * A) by positivity) hκ1
  obtain ⟨w, hw⟩ : ∃ w : ℕ, w = max n0 Cmax := ⟨_, rfl⟩
  have hAw : A * (lam / 3) ^ w ≤ (lam / 3) ^ Cmax / 2 := by
    have h1 : (lam / 3) ^ w ≤ (lam / 3) ^ n0 :=
      pow_le_pow_of_le_one hκ0.le hκ1.le (hw ▸ le_max_left _ _)
    rw [lt_div_iff₀ (by positivity)] at hn0
    nlinarith
  -- the exponent `E` with `2^E ≡ D` modulo `3^(w+1)`
  obtain ⟨E0, hE0⟩ := exists_two_pow_mul_sub_dvd (w + 1) 1 D (by norm_num) hD3
  obtain ⟨P, hP⟩ : ∃ P : ℕ, P = 2 * 3 ^ w := ⟨_, rfl⟩
  have hP1 : 0 < P := by rw [hP]; positivity
  obtain ⟨E, hE⟩ : ∃ E : ℕ, E = E0 % P + P * L0 := ⟨_, rfl⟩
  have hEdvd : (3 : ℤ) ^ (w + 1) ∣ 2 ^ E - D := by
    rw [mul_one] at hE0
    rw [three_pow_dvd_iff] at hE0 ⊢
    push_cast at hE0 ⊢
    have hPone : (2 : ZMod (3 ^ (w + 1))) ^ P = 1 := (two_pow_eq_one_iff w P).mpr (hP ▸ dvd_rfl)
    have : (2 : ZMod (3 ^ (w + 1))) ^ E = 2 ^ E0 := by
      have h1 := Nat.mod_add_div E0 P
      rw [hE, pow_add (2 : ZMod (3 ^ (w + 1))), pow_mul (2 : ZMod (3 ^ (w + 1))), hPone,
        one_pow, mul_one]
      conv_rhs => rw [← h1, pow_add (2 : ZMod (3 ^ (w + 1))), pow_mul (2 : ZMod (3 ^ (w + 1))),
        hPone, one_pow, mul_one]
    rw [this]; exact hE0
  have hEge : L0 ≤ E := by
    have : L0 ≤ P * L0 := Nat.le_mul_of_pos_left L0 hP1
    omega
  have hElt : E < P * (L0 + 1) := by
    have := Nat.mod_lt E0 hP1
    rw [mul_add, mul_one]; omega
  obtain ⟨x, hx1, hxodd, hxT, hx3, hxdvd⟩ :=
    edge_of_dvd h E w q0 (by omega) (by rw [← hD]; exact hEdvd)
  obtain ⟨k, hk⟩ : ∃ k : ℕ, k = E - h - 1 := ⟨_, rfl⟩
  rw [← hk] at hxT
  rw [← hD] at hx3
  refine ⟨x, k, hx1, hxodd, hxT, ?_⟩
  have hEk : E = h + 1 + k := by omega
  -- the cheap source term
  have hsrc : envelope lam δ Q x < A * 2 ^ k * (lam / 3) ^ w := by
    have hm : 0 < (2 : ℤ) ^ h * x + q0 := by
      have : (2 : ℤ) ^ (h + 1) ≤ 2 ^ E := pow_le_pow_right₀ (by norm_num) (by omega)
      linarith
    have hmR : (((2 : ℤ) ^ h * x + q0 : ℤ) : ℝ) = (2 ^ E - D) / 3 := by
      rw [eq_div_iff (by norm_num)]
      have := congrArg (fun z : ℤ => (z : ℝ)) hx3
      have hDc : ((D : ℤ) : ℝ) = 2 ^ h - 3 * q0 := by rw [hD]; push_cast; ring
      push_cast at this ⊢
      linarith
    have hDR : (0 : ℝ) < D := by exact_mod_cast hDpos
    calc envelope lam δ Q x ≤ δ ^ h * detector lam (2 ^ h * x + q0) :=
          envelope_le hl0.le hδ0.le Q x h q0 hq0
      _ ≤ δ ^ h * (|(((2 : ℤ) ^ h * x + q0 : ℤ) : ℝ)| * (lam / 3) ^ w) :=
          mul_le_mul_of_nonneg_left (detector_le_of_dvd hl0.le hl3 _ w hxdvd) (by positivity)
      _ < δ ^ h * ((2 ^ E / 3) * (lam / 3) ^ w) := by
          rw [abs_of_pos (Int.cast_pos.mpr hm), hmR]
          gcongr
          linarith
      _ = A * 2 ^ k * (lam / 3) ^ w := by rw [hA, hEk]; ring
  -- every target term is at least `A 2^k (lam/3)^w`
  have htgt : A * 2 ^ k * (lam / 3) ^ w ≤ envelope lam δ Q (2 ^ k) := by
    apply le_envelope ⟨q0, hq0⟩
    intro j q hq
    obtain ⟨s', σ', hσ', rfl⟩ := signed_rep (hQs q hq)
    have hk2 : 2 * 2 ^ s' ≤ 2 ^ k := by
      have h1 : (σ' * 2 ^ s').natAbs ≤ Bq := hBq ▸ Finset.le_sup (f := Int.natAbs) hq
      have h2 : (σ' * 2 ^ s' : ℤ).natAbs = 2 ^ s' := by
        rcases hσ' with rfl | rfl <;> simp
      have h3 : Bq < 2 ^ Bq := Nat.lt_two_pow_self
      have h4 : 2 ^ (Bq + 1) ≤ 2 ^ k := Nat.pow_le_pow_right (by norm_num) (by omega)
      rw [pow_succ] at h4; omega
    have hmabs := arg_abs_ge k j s' σ' hσ' hk2
    have hm0 : (2 : ℤ) ^ j * 2 ^ k + σ' * 2 ^ s' ≠ 0 := by
      intro h0
      rw [h0] at hmabs
      have : (0 : ℝ) < 2 ^ k * 2 ^ j / 2 := by positivity
      simp at hmabs; linarith
    have hRj : 1 ≤ (2 * δ) ^ j := one_le_pow₀ hR.le
    rcases lt_or_ge j J with hjJ | hjJ
    · -- a head term: its valuation is that of the fixed nonzero numerator
      obtain ⟨c, hc⟩ : ∃ c : ℕ,
          c = padicValNat 3 ((2 : ℤ) ^ j * D + 2 ^ (h + 1) * (σ' * 2 ^ s')).natAbs :=
        ⟨_, rfl⟩
      have hcC : c ≤ Cmax := by
        rw [hc, hCmax]
        exact Finset.le_sup
          (f := fun p : ℕ × ℤ =>
            padicValNat 3 ((2 : ℤ) ^ p.1 * D + 2 ^ (h + 1) * p.2).natAbs)
          (Finset.mem_product.mpr ⟨Finset.mem_range.mpr hjJ, hq⟩ :
            (j, σ' * 2 ^ s') ∈ Finset.range J ×ˢ Q)
      have hcw : c ≤ w := hcC.trans (hw ▸ le_max_right _ _)
      have hNne : (2 : ℤ) ^ j * D + 2 ^ (h + 1) * (σ' * 2 ^ s') ≠ 0 := by
        rw [hDe, hh]; exact odd_root_ne j s s' σ σ' hσ hσ'
      have hnd : ¬ (3 : ℤ) ^ (c + 1) ∣ 2 ^ j * 2 ^ k + σ' * 2 ^ s' := by
        intro hdv
        have key : (2 : ℤ) ^ j * D + 2 ^ (h + 1) * (σ' * 2 ^ s')
            = 2 ^ (h + 1) * (2 ^ j * 2 ^ k + σ' * 2 ^ s') - 2 ^ j * (2 ^ E - D) := by
          rw [hEk]; ring
        have h1 : (3 : ℤ) ^ (c + 1) ∣
            2 ^ (h + 1) * (2 ^ j * 2 ^ k + σ' * 2 ^ s') - 2 ^ j * (2 ^ E - D) :=
          dvd_sub (dvd_mul_of_dvd_right hdv _)
            (dvd_mul_of_dvd_right ((pow_dvd_pow 3 (by omega : c + 1 ≤ w + 1)).trans hEdvd) _)
        rw [← key] at h1
        have h1' : ((3 ^ (c + 1) : ℕ) : ℤ) ∣ 2 ^ j * D + 2 ^ (h + 1) * (σ' * 2 ^ s') := by
          push_cast; exact h1
        rw [hc] at h1'
        exact pow_succ_padicValNat_not_dvd (p := 3) (Int.natAbs_ne_zero.mpr hNne)
          (Int.ofNat_dvd_left.mp h1')
      have hdet := detector_ge_of_not_dvd hl0 hl3 _ hm0 c hnd
      have hκc : (lam / 3) ^ Cmax ≤ (2 * δ) ^ j * (lam / 3) ^ c :=
        (pow_le_pow_of_le_one hκ0.le hκ1.le hcC).trans
          (le_mul_of_one_le_left (by positivity) hRj)
      calc A * 2 ^ k * (lam / 3) ^ w = 2 ^ k * (A * (lam / 3) ^ w) := by ring
        _ ≤ 2 ^ k * ((lam / 3) ^ Cmax / 2) := by gcongr
        _ ≤ 2 ^ k * ((2 * δ) ^ j * (lam / 3) ^ c / 2) := by gcongr
        _ = δ ^ j * ((2 ^ k * 2 ^ j / 2) * (lam / 3) ^ c) := by rw [mul_pow]; ring
        _ ≤ δ ^ j * (|(((2 : ℤ) ^ j * 2 ^ k + σ' * 2 ^ s' : ℤ) : ℝ)|
              * (lam / 3) ^ c) := by
          gcongr
        _ ≤ δ ^ j * detector lam (2 ^ j * 2 ^ k + σ' * 2 ^ s') :=
          mul_le_mul_of_nonneg_left hdet (by positivity)
    · -- a tail term: the uniform valuation bound
      have hB : ∀ w' : ℕ, (3 : ℤ) ^ w' ∣ 2 ^ j * 2 ^ k + σ' * 2 ^ s' →
          3 ^ w' ≤ 3 ^ w * (6 * (L0 + 1) * (1 + j)) := by
        intro w' hw'
        have h1 := tail_val k j s' σ' hσ' hk2 w' hw'
        have hkP : k < 2 * 3 ^ w * (L0 + 1) := by
          rw [← hP]; exact lt_of_le_of_lt (by omega) hElt
        have ht : 1 ≤ 3 ^ w := Nat.one_le_pow _ _ (by norm_num)
        generalize 3 ^ w = t at ht hkP ⊢
        have : (L0 + 1) * j ≤ t * ((L0 + 1) * j) := Nat.le_mul_of_pos_left _ ht
        nlinarith
      have hdet := detector_ge_tail hl1.le hl3 _ hm0 w (6 * (L0 + 1) * (1 + j))
        (Nat.succ_le_of_lt (by positivity)) hB
      have hJj := hJ j hjJ
      have hG : (((6 * (L0 + 1) * (1 + j) : ℕ) : ℝ))
          = ((6 * (L0 + 1) : ℕ) : ℝ) * (1 + j) := by push_cast; ring
      have hA' : A ≤ (2 * δ) ^ j / (2 * (((6 * (L0 + 1) * (1 + j) : ℕ) : ℝ))) := by
        rw [hG, le_div_iff₀ (by positivity)]
        rw [le_div_iff₀ (by positivity)] at hJj
        have : A * (2 * (((6 * (L0 + 1) : ℕ) : ℝ) * (1 + j)))
            = 2 * ((6 * (L0 + 1) : ℕ) : ℝ) * A * (1 + j) := by ring
        linarith
      calc A * 2 ^ k * (lam / 3) ^ w = (2 ^ k * (lam / 3) ^ w) * A := by ring
        _ ≤ (2 ^ k * (lam / 3) ^ w) *
            ((2 * δ) ^ j / (2 * (((6 * (L0 + 1) * (1 + j) : ℕ) : ℝ)))) := by gcongr
        _ = δ ^ j * ((2 ^ k * 2 ^ j / 2) * (lam / 3) ^ w
              / (((6 * (L0 + 1) * (1 + j) : ℕ) : ℝ))) := by rw [mul_pow]; ring
        _ ≤ δ ^ j * (|(((2 : ℤ) ^ j * 2 ^ k + σ' * 2 ^ s' : ℤ) : ℝ)| * (lam / 3) ^ w
              / (((6 * (L0 + 1) * (1 + j) : ℕ) : ℝ))) := by gcongr
        _ ≤ δ ^ j * detector lam (2 ^ j * 2 ^ k + σ' * 2 ^ s') :=
          mul_le_mul_of_nonneg_left hdet (by positivity)
  linarith

/-! The exclusion -/

/-- The canonical binary length of `2^L` is `L`. -/
theorem binTail_length_two_pow (L : ℕ) : (binTail (2 ^ L)).length = L := by
  simp [binTail, Nat.size_eq_bits_len, Nat.size_pow]

theorem claim : statement := by
  intro lam δ Q hl1 hl2 hδ0 _hδ1 hQ hQs
  have hsmall : δ < 1 / 2 → ∀ n : ℤ, envelope lam δ Q n = 0 :=
    fun hlt n => envelope_small hl1 hl2 hδ0 hlt hQ hQs n
  have hhalf : δ = 1 / 2 → ∀ n : ℤ, ¬ (3 : ℤ) ∣ n → envelope lam δ Q n = 0 := by
    rintro rfl n hn; exact envelope_half hl1 hl2 hQ hQs n hn
  have hlarge : 1 / 2 < δ → ∃ x k : ℕ, 1 < x ∧ Odd x ∧ collatzT x = 2 ^ k ∧
      envelope lam δ Q x < envelope lam δ Q (2 ^ k) :=
    fun hgt => envelope_large hl1 hl2 hgt hQ hQs
  refine ⟨hsmall, hhalf, hlarge, ?_⟩
  rintro ⟨hprop, hweak⟩
  obtain ⟨L, hL⟩ := hprop 1
  have hL2 := hL (2 ^ L) Nat.one_le_two_pow (by rw [binTail_length_two_pow])
  simp only [Nat.cast_pow, Nat.cast_ofNat] at hL2
  rcases lt_trichotomy δ (1 / 2) with hlt | heq | hgt
  · rw [hsmall hlt] at hL2; norm_num at hL2
  · rw [hhalf heq _ (not_three_dvd_two_pow L)] at hL2; norm_num at hL2
  · obtain ⟨x, k, hx1, hxodd, hxT, hlt⟩ := hlarge hgt
    have hxo : x % 2 = 1 := Nat.odd_iff.mp hxodd
    have hx3 : 3 ≤ x := by omega
    have hT3 : 3 ≤ collatzT x := by rw [collatzT_of_odd hxo]; omega
    have hw := hweak x hx3 hT3
    simp only [hxT, Nat.cast_pow, Nat.cast_ofNat] at hw
    linarith

end Collatz.L5349
