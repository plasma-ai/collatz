/-
Collatz/ModelsComputation/L5273_FiberParentFirstReturn/Proof.lean -- proof of
claim L5273.

Wiki claim: wiki/theory/models_computation/source_elimination/L5273_fiber_parent_first_return
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Decompositions: a rank is `2^i * w` with `w` odd and prime to 3, its
  `padicValNat 2` and `oddPart` are `i` and `w`, and `P`, `Psi`, `head` are
  evaluated on that form (claim L5272 supplies the arithmetic of `kappa`).
* Unique parent: every edge into `Q` is analysed through the odd number
  `2R - 1` or `2 (2^a 3^j w) - 1` it comes from; it lands on the rank
  `Q` of the matching `P` case with `P Q = R` (`edge_parent`), and
  conversely `P Q` is a rank with an edge into `Q` (`exists_edge`).
* Odd runs: the `T`-orbit of a head `2^c W - 1` stays odd for `c` steps and
  ends at `3^c W - 1` (`iterate_oddrun`); the section `M` is entered after
  one even step plus an odd run (`firstReturn_one`) or two even steps plus
  an odd run (`firstReturn_two`), which gives the first-return conjugacy
  and the even costs (`conj_of_edge`).
* `Psi` is a bijection onto `M` with inverse `kappa (y + 1)`; every positive
  `T`-orbit meets `M`; visits of the orbit of `Psi Q` to `M` are iterates of
  `P`, giving the equivalence with Collatz.
* The clock identity is an induction on the exponent `a` in steps of 2 (the
  sibling edge from `rho n` into `rho (4n+1)`), with base cases `a = 1, 2`.
-/
import Collatz.ModelsComputation.L5273_FiberParentFirstReturn.Statement
import Collatz.ModelsComputation.L5272_RestrictedSiblingRoots.Proof

namespace Collatz.L5273

open Collatz.L5272 (IsRank kappa kappa_pow_mul kappa_decomp kappa_two_mul isRank_two_pow_mul
  exists_two_pow_mul isRank_iff)

/-! Decompositions -/

theorem v2_two_pow_mul {k w : ℕ} (hw : Odd w) : padicValNat 2 (2 ^ k * w) = k := by
  have hw0 : w ≠ 0 := by rcases hw with ⟨j, hj⟩; omega
  have hnd : ¬ 2 ∣ w := by have := Nat.odd_iff.mp hw; omega
  rw [padicValNat.mul (pow_ne_zero _ (by norm_num)) hw0, padicValNat.prime_pow,
    padicValNat.eq_zero_of_not_dvd hnd, add_zero]

theorem head_zero {R : ℕ} : head R 0 = R - 1 := by
  rw [head, Nat.sub_zero, pow_zero, mul_one, two_pow_padicValNat_mul_oddPart]

theorem head_two_pow_mul {i j w : ℕ} (hw : Odd w) :
    head (2 ^ i * w) j = 2 ^ (i - j) * 3 ^ j * w - 1 := by
  rw [head, v2_two_pow_mul hw, oddPart_two_pow_mul hw]

theorem Psi_two_pow_mul {i w : ℕ} (hw : Odd w) : Psi (2 ^ i * w) = 3 ^ i * w - 1 := by
  rw [Psi, v2_two_pow_mul hw, oddPart_two_pow_mul hw]

theorem Psi_add_one {Q : ℕ} (hQ : 0 < Q) : Psi Q + 1 = 3 ^ padicValNat 2 Q * oddPart Q := by
  have : 0 < 3 ^ padicValNat 2 Q * oddPart Q := by
    have : 0 < oddPart Q := by
      apply Nat.pos_of_ne_zero
      intro h
      have := two_pow_padicValNat_mul_oddPart Q
      rw [h] at this
      omega
    positivity
  rw [Psi]
  omega

theorem P_case_one {i w : ℕ} (hw : Odd w) (h : 3 ^ i * w % 4 = 3) :
    P (2 ^ i * w) = (3 ^ i * w + 1) / 2 := by
  simp [P, v2_two_pow_mul hw, oddPart_two_pow_mul hw, h]

theorem P_case_two {i w : ℕ} (hw : Odd w) (hi : 2 ≤ i) (h : 3 ^ i * w % 4 = 1) :
    P (2 ^ i * w) = (3 ^ (i - 1) * w + 1) / 2 := by
  simp [P, v2_two_pow_mul hw, oddPart_two_pow_mul hw, hi, h]

theorem P_case_three {w : ℕ} (hw : Odd w) (h : 3 * w % 4 = 1) :
    P (2 * w) = kappa ((2 * w + 2) / 4) := by
  have e : (2 : ℕ) * w = 2 ^ 1 * w := by ring
  have h2 : ¬ 3 * w % 4 = 3 := by omega
  rw [e, P, v2_two_pow_mul hw, oddPart_two_pow_mul hw]
  simp [h2]

/-! The unique parent -/

theorem not_three_dvd_two_pow_mul {k w : ℕ} (hw : ¬ 3 ∣ w) : ¬ 3 ∣ 2 ^ k * w := by
  intro h
  rcases (Nat.Prime.dvd_mul Nat.prime_three).mp h with h | h
  · have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three h
    omega
  · exact hw h

theorem edge_B {R Q : ℕ} (hR : IsRank R) (h3 : R % 3 = 2) (hQ : Q = kappa (2 * R - 1)) :
    IsRank Q ∧ P Q = R := by
  obtain ⟨hpos, hev, -⟩ := hR
  have hR2 : R % 2 = 0 := Nat.even_iff.mp hev
  obtain ⟨v, m, hm, hmo, hav, hk⟩ := kappa_decomp (Collatz.L5272.two_mul_sub_one_odd hpos)
  have hv : 1 ≤ v := by
    by_contra hv0
    have : v = 0 := by omega
    subst this
    simp at hav
    omega
  have hQ' : Q = 2 ^ v * m := by rw [hQ, hk]
  refine ⟨hQ' ▸ isRank_two_pow_mul hv hmo hm, ?_⟩
  have hc : 3 ^ v * m % 4 = 3 := by rw [← hav]; omega
  rw [hQ', P_case_one hmo hc, ← hav]
  omega

theorem edge_sibling {a j wR Q : ℕ} (hw : Odd wR) (hw3 : ¬ 3 ∣ wR)
    (hQ : Q = kappa (4 * (2 ^ (a + 1) * 3 ^ j * wR - 1) + 2)) :
    IsRank Q ∧ P Q = 2 ^ (j + a + 1) * wR := by
  have hw0 : 0 < wR := by rcases hw with ⟨k, hk⟩; omega
  obtain ⟨A, hA⟩ : ∃ A, A = 2 ^ a * 3 ^ j * wR := ⟨_, rfl⟩
  have hA0 : 0 < A := by rw [hA]; positivity
  have hX : 2 ^ (a + 1) * 3 ^ j * wR = 2 * A := by rw [hA]; ring
  have hR : 2 ^ (j + a + 1) * wR = 2 ^ (a + 1) * 2 ^ j * wR := by ring
  have hN : 4 * (2 * A - 1) + 2 = 2 * (4 * A - 1) := by omega
  rw [hX, hN, kappa_two_mul] at hQ
  rcases Nat.eq_zero_or_pos j with rfl | hj
  · -- the head is `R - 1`
    have hAeq : A = 2 ^ a * wR := by rw [hA]; ring
    have hRA : 2 ^ (0 + a + 1) * wR = 2 * A := by rw [hAeq]; ring
    obtain ⟨v, m, hm, hmo, hav, hk⟩ := kappa_decomp (show Odd (4 * A - 1) from ⟨2 * A - 1, by omega⟩)
    have hQ' : Q = 2 ^ (v + 1) * m := by rw [hQ, hk]; ring
    refine ⟨hQ' ▸ isRank_two_pow_mul (by omega) hmo hm, ?_⟩
    rw [hRA]
    rcases Nat.eq_zero_or_pos v with rfl | hv
    · simp at hav
      have h3 : 3 * m % 4 = 1 := by omega
      rw [hQ', zero_add, pow_one, P_case_three hmo h3]
      have e : (2 * m + 2) / 4 = 2 * A := by omega
      have h3R : ¬ 3 ∣ 2 ^ (0 + a + 1) * wR := not_three_dvd_two_pow_mul hw3
      rw [e, ← hRA]
      have := kappa_pow_mul (v := 0) h3R
      simpa using this
    · have h4 : 3 ^ (v + 1) * m % 4 = 1 := by
        rw [pow_succ, mul_comm (3 ^ v) 3, mul_assoc, ← hav]
        omega
      rw [hQ', P_case_two hmo (by omega) h4]
      have : 3 ^ (v + 1 - 1) * m = 4 * A - 1 := by simpa using hav.symm
      rw [this]
      omega
  · -- `j ≥ 1`: the sibling already is a rank
    have h3A : 3 ∣ A := by
      rw [hA]
      exact Dvd.dvd.mul_right (Dvd.dvd.mul_left (dvd_pow_self 3 hj.ne') _) _
    have h3N : ¬ 3 ∣ 4 * A - 1 := by omega
    have hk : kappa (4 * A - 1) = 4 * A - 1 := by
      have := kappa_pow_mul (v := 0) h3N
      simpa using this
    rw [hk] at hQ
    have hNo : Odd (4 * A - 1) := ⟨2 * A - 1, by omega⟩
    have hQ' : Q = 2 ^ 1 * (4 * A - 1) := by rw [hQ]; ring
    refine ⟨hQ' ▸ isRank_two_pow_mul (le_refl 1) hNo h3N, ?_⟩
    have h3 : 3 * (4 * A - 1) % 4 = 1 := by omega
    rw [hQ, P_case_three hNo h3]
    have e : (2 * (4 * A - 1) + 2) / 4 = 2 * A := by omega
    have h3R : ¬ 3 ∣ 2 ^ (a + 1) * wR := not_three_dvd_two_pow_mul hw3
    have hk2 := kappa_pow_mul (v := j) h3R
    rw [e, ← hX, show 2 ^ (a + 1) * 3 ^ j * wR = 3 ^ j * (2 ^ (a + 1) * wR) by ring, hk2, hR]
    ring

theorem edge_parent {R Q : ℕ} (h : Edge R Q) : IsRank Q ∧ P Q = R := by
  obtain ⟨hR, hB | ⟨j, hj, hQ⟩⟩ := h
  · exact edge_B hR hB.1 hB.2
  · obtain ⟨iR, wR, hi, hw, hw3, rfl⟩ := exists_two_pow_mul hR
    rw [v2_two_pow_mul hw] at hj
    rw [head_two_pow_mul hw] at hQ
    obtain ⟨a, rfl⟩ := Nat.exists_eq_add_of_lt hj
    have e : j + a + 1 - j = a + 1 := by omega
    rw [e] at hQ
    exact edge_sibling hw hw3 hQ

theorem kappa_of_not_dvd {a : ℕ} (h : ¬ 3 ∣ a) : kappa a = a := by
  have := kappa_pow_mul (v := 0) h
  simpa using this

theorem exists_edge {Q : ℕ} (hQ : IsRank Q) : IsRank (P Q) ∧ Edge (P Q) Q := by
  obtain ⟨i, w, hi, hw, hw3, rfl⟩ := exists_two_pow_mul hQ
  have hN : Odd (3 ^ i * w) := Odd.mul (Odd.pow (by decide)) hw
  have h3 : 3 ∣ 3 ^ i * w := Dvd.dvd.mul_right (dvd_pow_self 3 (by omega)) _
  have hN4 : 3 ^ i * w % 4 = 1 ∨ 3 ^ i * w % 4 = 3 := by
    have := Nat.odd_iff.mp hN
    omega
  rcases hN4 with h1 | h3'
  · rcases Nat.lt_or_ge i 2 with hi2 | hi2
    · -- `i = 1` and `w = 3 mod 4`: the sibling edge from `kappa((Q+2)/4)`
      obtain rfl : i = 1 := by omega
      have hw4 : 3 * w % 4 = 1 := by simpa using h1
      have hw0 : 0 < w := by rcases hw with ⟨k, hk⟩; omega
      have e : (2 : ℕ) ^ 1 * w = 2 * w := by ring
      rw [e, P_case_three hw hw4]
      have hm0 : (2 * w + 2) / 4 ≠ 0 := by omega
      obtain ⟨j, u, hu, hmj⟩ := Nat.exists_eq_pow_mul_and_not_dvd hm0 3 (by norm_num)
      have hu0 : u ≠ 0 := by
        rintro rfl
        omega
      obtain ⟨e', w', hw', hue⟩ := Nat.exists_eq_two_pow_mul_odd hu0
      have he : 1 ≤ e' := by
        by_contra he0
        have : e' = 0 := by omega
        subst this
        have h3j : Odd (3 ^ j) := Odd.pow (by decide)
        have : Odd ((2 * w + 2) / 4) := by
          rw [hmj, hue]
          simpa using Odd.mul h3j hw'
        have := Nat.odd_iff.mp this
        omega
      have hw'3 : ¬ 3 ∣ w' := fun h => hu (hue ▸ Dvd.dvd.mul_left h _)
      have hR : kappa ((2 * w + 2) / 4) = 2 ^ (j + e') * w' := by
        rw [hmj, kappa_pow_mul hu, hue]
        ring
      have hrk : IsRank (2 ^ (j + e') * w') := isRank_two_pow_mul (by omega) hw' hw'3
      rw [hR]
      refine ⟨hrk, hrk, Or.inr ⟨j, ?_, ?_⟩⟩
      · rw [v2_two_pow_mul hw']
        omega
      · rw [head_two_pow_mul hw', show j + e' - j = e' by omega]
        have hm : 2 ^ e' * 3 ^ j * w' = (2 * w + 2) / 4 := by
          rw [hmj, hue]
          ring
        rw [hm, show 4 * ((2 * w + 2) / 4 - 1) + 2 = 2 * w by omega, kappa_two_mul,
          kappa_of_not_dvd hw3]
    · -- `i ≥ 2`: the sibling edge from the rank `(3^(i-1) w + 1)/2`, `j = 0`
      have hM : 3 ^ i * w = 3 * (3 ^ (i - 1) * w) := by
        rw [← mul_assoc, ← pow_succ']
        congr 2
        omega
      have hM3 : 3 ∣ 3 ^ (i - 1) * w :=
        Dvd.dvd.mul_right (dvd_pow_self 3 (by omega)) _
      have hMo : Odd (3 ^ (i - 1) * w) := Odd.mul (Odd.pow (by decide)) hw
      have hM4 := Nat.odd_iff.mp hMo
      rw [P_case_two hw hi2 h1]
      have hrk : IsRank ((3 ^ (i - 1) * w + 1) / 2) := by
        rw [isRank_iff]
        omega
      refine ⟨hrk, hrk, Or.inr ⟨0, ?_, ?_⟩⟩
      · obtain ⟨hpos, hev, -⟩ := hrk
        exact Nat.lt_of_lt_of_le (by norm_num)
          (one_le_padicValNat_of_dvd hpos.ne' (even_iff_two_dvd.mp hev))
      · rw [head_zero, show 4 * ((3 ^ (i - 1) * w + 1) / 2 - 1) + 2 = 2 * (3 ^ (i - 1) * w) by omega,
          kappa_two_mul, kappa_pow_mul hw3, ← mul_assoc, ← pow_succ']
        congr 2
        omega
  · -- the B edge from `(3^i w + 1)/2`
    rw [P_case_one hw h3']
    have hrk : IsRank ((3 ^ i * w + 1) / 2) := by
      rw [isRank_iff]
      have := Nat.odd_iff.mp hN
      omega
    refine ⟨hrk, hrk, Or.inl ⟨?_, ?_⟩⟩
    · omega
    · rw [show 2 * ((3 ^ i * w + 1) / 2) - 1 = 3 ^ i * w by omega, kappa_pow_mul hw3]

/-! The bijection `Psi` -/

theorem Psi_kappa {N : ℕ} (hN : Odd N) : Psi (kappa N) = N - 1 := by
  obtain ⟨v, m, hm, hmo, hav, hk⟩ := kappa_decomp hN
  rw [hk, Psi_two_pow_mul hmo, ← hav]

theorem Psi_two_mul_kappa {N : ℕ} (hN : Odd N) : Psi (2 * kappa N) = 3 * N - 1 := by
  obtain ⟨v, m, hm, hmo, hav, hk⟩ := kappa_decomp hN
  rw [hk, show 2 * (2 ^ v * m) = 2 ^ (v + 1) * m by ring, Psi_two_pow_mul hmo, hav]
  congr 1
  ring

theorem Psi_mem {Q : ℕ} (hQ : IsRank Q) : Psi Q ∈ sectionM := by
  obtain ⟨i, w, hi, hw, hw3, rfl⟩ := exists_two_pow_mul hQ
  rw [Psi_two_pow_mul hw]
  have hN : Odd (3 ^ i * w) := Odd.mul (Odd.pow (by decide)) hw
  have h3 : 3 ∣ 3 ^ i * w := Dvd.dvd.mul_right (dvd_pow_self 3 (by omega)) _
  have := Nat.odd_iff.mp hN
  refine ⟨?_, ?_⟩ <;> omega

theorem Psi_injOn : Set.InjOn Psi {Q | IsRank Q} := by
  intro Q₁ h₁ Q₂ h₂ h
  obtain ⟨i₁, w₁, hi₁, hw₁, hw₁3, rfl⟩ := exists_two_pow_mul h₁
  obtain ⟨i₂, w₂, hi₂, hw₂, hw₂3, rfl⟩ := exists_two_pow_mul h₂
  rw [Psi_two_pow_mul hw₁, Psi_two_pow_mul hw₂] at h
  have hp₁ : 0 < 3 ^ i₁ * w₁ := by
    have : 0 < w₁ := by rcases hw₁ with ⟨k, hk⟩; omega
    positivity
  have hp₂ : 0 < 3 ^ i₂ * w₂ := by
    have : 0 < w₂ := by rcases hw₂ with ⟨k, hk⟩; omega
    positivity
  have h' : 3 ^ i₁ * w₁ = 3 ^ i₂ * w₂ := by omega
  rw [← kappa_pow_mul hw₁3, h', kappa_pow_mul hw₂3]

theorem Psi_surjOn : Set.SurjOn Psi {Q | IsRank Q} sectionM := by
  intro y hy
  obtain ⟨hpos, hy6⟩ := hy
  obtain ⟨v, m, hm, hmo, hav, hk⟩ := kappa_decomp (show Odd (y + 1) from ⟨y / 2, by omega⟩)
  have hv : 1 ≤ v := by
    by_contra hv0
    have : v = 0 := by omega
    subst this
    simp at hav
    omega
  refine ⟨2 ^ v * m, isRank_two_pow_mul hv hmo hm, ?_⟩
  rw [Psi_two_pow_mul hmo, ← hav]
  omega

theorem Psi_bijOn : Set.BijOn Psi {Q | IsRank Q} sectionM :=
  ⟨fun _ hQ => Psi_mem hQ, Psi_injOn, Psi_surjOn⟩

/-! Odd runs and first returns -/

theorem T_even (B : ℕ) : collatzT (2 * B) = B := by
  rw [collatzT_of_even (by omega)]
  omega

theorem T_odd {A : ℕ} (hA : 0 < A) : collatzT (2 * A - 1) = 3 * A - 1 := by
  rw [collatzT_of_odd (by omega)]
  omega

theorem not_mem_of_odd {x : ℕ} (h : x % 2 = 1) : x ∉ sectionM := by
  rintro ⟨-, h6⟩
  omega

theorem iterate_oddrun {c W : ℕ} (hW : 0 < W) :
    ∀ k, k ≤ c → collatzT^[k] (2 ^ c * W - 1) = 2 ^ (c - k) * 3 ^ k * W - 1 := by
  intro k
  induction k with
  | zero => intro _; simp
  | succ k ih =>
    intro hk
    obtain ⟨d, hd⟩ : ∃ d, c - k = d + 1 := ⟨c - k - 1, by omega⟩
    rw [Function.iterate_succ_apply', ih (by omega), hd]
    have hA : 0 < 2 ^ d * 3 ^ k * W := by positivity
    have h1 : 2 ^ (d + 1) * 3 ^ k * W = 2 * (2 ^ d * 3 ^ k * W) := by ring
    have h2 : 2 ^ (c - (k + 1)) * 3 ^ (k + 1) * W = 3 * (2 ^ d * 3 ^ k * W) := by
      rw [show c - (k + 1) = d by omega]
      ring
    rw [h1, T_odd hA, h2]

theorem oddrun_odd {c W k : ℕ} (hW : 0 < W) (hk : k < c) :
    collatzT^[k] (2 ^ c * W - 1) % 2 = 1 := by
  rw [iterate_oddrun hW k hk.le]
  obtain ⟨d, hd⟩ : ∃ d, c - k = d + 1 := ⟨c - k - 1, by omega⟩
  have hA : 0 < 2 ^ d * 3 ^ k * W := by positivity
  rw [hd, show 2 ^ (d + 1) * 3 ^ k * W = 2 * (2 ^ d * 3 ^ k * W) by ring]
  omega

theorem oddrun_end {c W : ℕ} (hc : 1 ≤ c) (hW : Odd W) :
    collatzT^[c] (2 ^ c * W - 1) ∈ sectionM := by
  have hW0 : 0 < W := by rcases hW with ⟨k, hk⟩; omega
  rw [iterate_oddrun hW0 c le_rfl, Nat.sub_self, pow_zero, one_mul]
  have hN : Odd (3 ^ c * W) := Odd.mul (Odd.pow (by decide)) hW
  have h3 : 3 ∣ 3 ^ c * W := Dvd.dvd.mul_right (dvd_pow_self 3 (by omega)) _
  have := Nat.odd_iff.mp hN
  refine ⟨?_, ?_⟩ <;> omega

theorem firstReturn_one {c W : ℕ} (hc : 1 ≤ c) (hW : Odd W) :
    IsFirstReturn (2 * (2 ^ c * W - 1)) (c + 1) (3 ^ c * W - 1) ∧
      evenSteps (2 * (2 ^ c * W - 1)) (c + 1) = 1 := by
  have hW0 : 0 < W := by rcases hW with ⟨k, hk⟩; omega
  have hT : ∀ s, collatzT^[s + 1] (2 * (2 ^ c * W - 1)) = collatzT^[s] (2 ^ c * W - 1) := by
    intro s
    rw [Function.iterate_succ_apply, T_even]
  refine ⟨⟨by omega, ?_, ?_, ?_⟩, ?_⟩
  · rw [hT, iterate_oddrun hW0 c le_rfl, Nat.sub_self, pow_zero, one_mul]
  · have := oddrun_end hc hW
    rwa [iterate_oddrun hW0 c le_rfl, Nat.sub_self, pow_zero, one_mul] at this
  · intro s hs1 hs2
    obtain ⟨s', rfl⟩ : ∃ s', s = s' + 1 := ⟨s - 1, by omega⟩
    rw [hT]
    exact not_mem_of_odd (oddrun_odd hW0 (by omega))
  · unfold evenSteps
    rw [Finset.card_eq_one]
    refine ⟨0, ?_⟩
    ext s
    simp only [Finset.mem_filter, Finset.mem_range, Finset.mem_singleton]
    constructor
    · rintro ⟨hs, hev⟩
      by_contra hs0
      obtain ⟨s', rfl⟩ : ∃ s', s = s' + 1 := ⟨s - 1, by omega⟩
      rw [hT] at hev
      have := oddrun_odd hW0 (show s' < c by omega)
      have := Nat.even_iff.mp hev
      omega
    · rintro rfl
      exact ⟨by omega, by simp⟩

theorem firstReturn_two {c W : ℕ} (hW : Odd W) :
    IsFirstReturn (4 * (3 * (2 ^ c * W) - 1)) (c + 2) (3 ^ (c + 1) * W - 1) ∧
      evenSteps (4 * (3 * (2 ^ c * W) - 1)) (c + 2) = 2 := by
  have hW0 : 0 < W := by rcases hW with ⟨k, hk⟩; omega
  obtain ⟨A, hA⟩ : ∃ A, A = 2 ^ c * W := ⟨_, rfl⟩
  have hA0 : 0 < A := by rw [hA]; positivity
  have hh : 2 ^ (c + 1) * W - 1 = 2 * A - 1 := by rw [hA]; ring_nf
  rw [← hA]
  obtain ⟨y, hy⟩ : ∃ y, y = 4 * (3 * A - 1) := ⟨_, rfl⟩
  rw [← hy]
  have hy1 : collatzT y = 2 * (3 * A - 1) := by
    rw [hy, show 4 * (3 * A - 1) = 2 * (2 * (3 * A - 1)) by ring, T_even]
  have hT : ∀ s, collatzT^[s + 2] y = collatzT^[s + 1] (2 ^ (c + 1) * W - 1) := by
    intro s
    have h2 : collatzT^[2] y = collatzT (2 ^ (c + 1) * W - 1) := by
      show collatzT (collatzT y) = _
      rw [hy1, T_even, hh, T_odd hA0]
    rw [Function.iterate_add_apply, h2, ← Function.iterate_succ_apply]
  have hend : 3 ^ (c + 1) * W - 1 = collatzT^[c + 1] (2 ^ (c + 1) * W - 1) := by
    rw [iterate_oddrun hW0 (c := c + 1) (k := c + 1) le_rfl, Nat.sub_self, pow_zero, one_mul]
  refine ⟨⟨by omega, ?_, ?_, ?_⟩, ?_⟩
  · rw [hend, hT c]
  · rw [hend]
    exact oddrun_end (by omega) hW
  · intro s hs1 hs2
    rcases Nat.lt_or_ge s 2 with h | h
    · obtain rfl : s = 1 := by omega
      rw [Function.iterate_one, hy1]
      rintro ⟨-, h6⟩
      omega
    · obtain ⟨s', rfl⟩ : ∃ s', s = s' + 2 := ⟨s - 2, by omega⟩
      rw [hT]
      exact not_mem_of_odd (oddrun_odd hW0 (by omega))
  · unfold evenSteps
    rw [show (Finset.range (c + 2)).filter (fun s => Even (collatzT^[s] y)) = {0, 1} from ?_]
    · rfl
    ext s
    simp only [Finset.mem_filter, Finset.mem_range, Finset.mem_insert, Finset.mem_singleton]
    constructor
    · rintro ⟨hs, hev⟩
      by_contra hs0
      obtain ⟨s', rfl⟩ : ∃ s', s = s' + 2 := ⟨s - 2, by omega⟩
      rw [hT] at hev
      have := oddrun_odd hW0 (show s' + 1 < c + 1 by omega)
      have := Nat.even_iff.mp hev
      omega
    · rintro (rfl | rfl)
      · exact ⟨by omega, by rw [Function.iterate_zero_apply, hy]; exact ⟨2 * (3 * A - 1), by ring⟩⟩
      · exact ⟨by omega, by rw [Function.iterate_one, hy1]; exact ⟨3 * A - 1, by ring⟩⟩

theorem cost_eq {Q : ℕ} (hQ : 0 < Q) :
    cost Q = if (Psi Q + 1) % 4 = 3 then 1 else 2 := by
  rw [Psi_add_one hQ, cost]

theorem conj_of_edge {R Q : ℕ} (h : Edge R Q) :
    ∃ t, IsFirstReturn (Psi Q) t (Psi R) ∧ evenSteps (Psi Q) t = cost Q := by
  have hQrank := (edge_parent h).1
  obtain ⟨hR, hB | ⟨j, hj, hQ⟩⟩ := h
  · obtain ⟨iR, wR, hi, hw, hw3, rfl⟩ := exists_two_pow_mul hR
    obtain ⟨h3, hQ⟩ := hB
    have hpos : 0 < 2 ^ iR * wR := hR.1
    have hev : (2 ^ iR * wR) % 2 = 0 := Nat.even_iff.mp hR.2.1
    have hPsi : Psi Q = 2 * (2 ^ iR * wR - 1) := by
      rw [hQ, Psi_kappa (Collatz.L5272.two_mul_sub_one_odd hpos)]
      omega
    obtain ⟨hfr, hev1⟩ := firstReturn_one (c := iR) (W := wR) hi hw
    refine ⟨iR + 1, ?_, ?_⟩
    · rw [hPsi, Psi_two_pow_mul hw]
      exact hfr
    · rw [hPsi, hev1, cost_eq hQrank.1, hPsi]
      have hc : (2 * (2 ^ iR * wR - 1) + 1) % 4 = 3 := by omega
      simp [hc]
  · obtain ⟨iR, wR, hi, hw, hw3, rfl⟩ := exists_two_pow_mul hR
    rw [v2_two_pow_mul hw] at hj
    rw [head_two_pow_mul hw] at hQ
    obtain ⟨a, rfl⟩ := Nat.exists_eq_add_of_lt hj
    rw [show j + a + 1 - j = a + 1 by omega] at hQ
    have hw0 : 0 < wR := by rcases hw with ⟨k, hk⟩; omega
    obtain ⟨A, hA⟩ : ∃ A, A = 2 ^ a * (3 ^ j * wR) := ⟨_, rfl⟩
    have hA0 : 0 < A := by rw [hA]; positivity
    have hX : 2 ^ (a + 1) * 3 ^ j * wR = 2 * A := by rw [hA]; ring
    have hN : 4 * (2 * A - 1) + 2 = 2 * (4 * A - 1) := by omega
    rw [hX, hN, kappa_two_mul] at hQ
    have hPsi : Psi Q = 4 * (3 * A - 1) := by
      rw [hQ, Psi_two_mul_kappa (show Odd (4 * A - 1) from ⟨2 * A - 1, by omega⟩)]
      omega
    obtain ⟨hfr, hev1⟩ := firstReturn_two (c := a) (W := 3 ^ j * wR)
      (Odd.mul (Odd.pow (by decide)) hw)
    rw [← hA] at hfr hev1
    refine ⟨a + 2, ?_, ?_⟩
    · rw [hPsi, Psi_two_pow_mul hw]
      rw [show 3 ^ (j + a + 1) * wR = 3 ^ (a + 1) * (3 ^ j * wR) by ring]
      exact hfr
    · rw [hPsi, hev1, cost_eq hQrank.1, hPsi]
      simp

/-! The equivalence with Collatz -/

theorem isRank_P {Q : ℕ} (hQ : IsRank Q) : IsRank (P Q) :=
  (exists_edge hQ).1

theorem isRank_iterate_P {Q : ℕ} (hQ : IsRank Q) : ∀ k, IsRank (P^[k] Q) := by
  intro k
  induction k with
  | zero => exact hQ
  | succ k ih =>
    rw [Function.iterate_succ_apply']
    exact isRank_P ih

theorem iterate_half (b o : ℕ) : collatzT^[b] (2 ^ b * o) = o := by
  induction b with
  | zero => simp
  | succ b ih =>
    rw [Function.iterate_succ_apply, show 2 ^ (b + 1) * o = 2 * (2 ^ b * o) by ring, T_even, ih]

theorem reach_section {n : ℕ} (hn : 0 < n) : ∃ s, collatzT^[s] n ∈ sectionM := by
  obtain ⟨b, o, ho, rfl⟩ := Nat.exists_eq_two_pow_mul_odd hn.ne'
  obtain ⟨a, m, hm, hom⟩ := Nat.exists_eq_two_pow_mul_odd (show o + 1 ≠ 0 by omega)
  have ha : 1 ≤ a := by
    by_contra ha0
    have : a = 0 := by omega
    subst this
    have := Nat.odd_iff.mp hm
    have := Nat.odd_iff.mp ho
    simp at hom
    omega
  refine ⟨a + b, ?_⟩
  rw [Function.iterate_add_apply, iterate_half]
  have := oddrun_end ha hm
  rwa [show o = 2 ^ a * m - 1 by omega]

theorem iterate_conj {k : ℕ} : ∀ {Q : ℕ}, IsRank Q → ∃ t, collatzT^[t] (Psi Q) = Psi (P^[k] Q) := by
  induction k with
  | zero => intro Q _; exact ⟨0, rfl⟩
  | succ k ih =>
    intro Q hQ
    obtain ⟨t, ht, -⟩ := conj_of_edge (exists_edge hQ).2
    obtain ⟨t', ht'⟩ := ih (isRank_P hQ)
    refine ⟨t' + t, ?_⟩
    rw [Function.iterate_add_apply, ht.2.1, ht', Function.iterate_succ_apply]

theorem Psi_two : Psi 2 = 2 := by
  have := Psi_two_pow_mul (i := 1) (w := 1) odd_one
  simpa using this

theorem isRank_two : IsRank 2 :=
  ⟨by norm_num, even_two, by norm_num⟩

theorem visits_are_iterates : ∀ m {Q : ℕ}, IsRank Q → collatzT^[m] (Psi Q) ∈ sectionM →
    ∃ k, collatzT^[m] (Psi Q) = Psi (P^[k] Q) := by
  intro m
  induction m using Nat.strong_induction_on with
  | _ m ih =>
    intro Q hQ hm
    rcases Nat.eq_zero_or_pos m with rfl | hm0
    · exact ⟨0, rfl⟩
    obtain ⟨t, ht, -⟩ := conj_of_edge (exists_edge hQ).2
    obtain ⟨ht1, htz, -, hfirst⟩ := ht
    have htm : t ≤ m := by
      by_contra hlt
      exact hfirst m hm0 (by omega) hm
    have hmt : collatzT^[m] (Psi Q) = collatzT^[m - t] (Psi (P Q)) := by
      rw [← htz, ← Function.iterate_add_apply, Nat.sub_add_cancel htm]
    rw [hmt] at hm ⊢
    obtain ⟨k, hk⟩ := ih (m - t) (by omega) (isRank_P hQ) hm
    exact ⟨k + 1, by rw [hk, Function.iterate_succ_apply]⟩

theorem reaches_two_iff :
    (∀ Q, IsRank Q → ∃ k, P^[k] Q = 2) ↔ CollatzConjectureT := by
  constructor
  · intro H n hn
    obtain ⟨s, hs⟩ := reach_section (show 0 < n by omega)
    obtain ⟨Q, hQ, hQy⟩ := Psi_surjOn hs
    obtain ⟨k, hk⟩ := H Q hQ
    obtain ⟨t, ht⟩ := iterate_conj (k := k) hQ
    refine ⟨1 + (t + s), ?_⟩
    rw [Function.iterate_add_apply, Function.iterate_add_apply, ← hQy, ht, hk, Psi_two]
    simp [collatzT]
  · intro C Q hQ
    have hy := Psi_mem hQ
    obtain ⟨k, hk⟩ := C (Psi Q) (by have := hy.1; omega)
    have h2 : collatzT^[k + 1] (Psi Q) ∈ sectionM := by
      rw [Function.iterate_succ_apply', hk]
      refine ⟨by simp [collatzT], ?_⟩
      simp [collatzT]
    obtain ⟨k', hk'⟩ := visits_are_iterates (k + 1) hQ h2
    refine ⟨k', Psi_injOn (isRank_iterate_P hQ k') isRank_two ?_⟩
    rw [Psi_two, ← hk', Function.iterate_succ_apply', hk]
    simp [collatzT]

/-! The clock identity -/

theorem kappa_two_pow_mul (k a : ℕ) : kappa (2 ^ k * a) = 2 ^ k * kappa a := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [show 2 ^ (k + 1) * a = 2 * (2 ^ k * a) by ring, kappa_two_mul, ih]
    ring

theorem kappa_three_mul {x : ℕ} (hx : 0 < x) : kappa (3 * x) = 2 * kappa x := by
  obtain ⟨v, m, hm, hxm⟩ := Nat.exists_eq_pow_mul_and_not_dvd hx.ne' 3 (by norm_num)
  rw [hxm, ← mul_assoc, ← pow_succ', kappa_pow_mul hm, kappa_pow_mul hm]
  ring

theorem rho_sibling {n : ℕ} (hn : Odd n) : P (rho (4 * n + 1)) = rho n := by
  obtain ⟨k, o, ho, hko⟩ := Nat.exists_eq_two_pow_mul_odd (show n + 1 ≠ 0 by omega)
  have hk : 1 ≤ k := by
    by_contra hk0
    have : k = 0 := by omega
    subst this
    have := Nat.odd_iff.mp hn
    have := Nat.odd_iff.mp ho
    simp at hko
    omega
  have ho0 : o ≠ 0 := by rcases ho with ⟨j, hj⟩; omega
  obtain ⟨s, v, hv, hov⟩ := Nat.exists_eq_pow_mul_and_not_dvd ho0 3 (by norm_num)
  have hvo : Odd v := by
    rw [hov] at ho
    exact (Nat.odd_mul.mp ho).2
  have hrho : rho n = 2 ^ (k + s) * v := by
    rw [rho, hko, hov, kappa_two_pow_mul, kappa_pow_mul hv]
    ring
  have hrk : IsRank (2 ^ (k + s) * v) := isRank_two_pow_mul (by omega) hvo hv
  refine (edge_parent (R := rho n) ⟨?_, Or.inr ⟨s, ?_, ?_⟩⟩).2
  · rwa [hrho]
  · rw [hrho, v2_two_pow_mul hvo]
    omega
  · rw [hrho, head_two_pow_mul hvo, show k + s - s = k by omega,
      show 2 ^ k * 3 ^ s * v - 1 = n by rw [mul_assoc, ← hov]; omega, rho]

theorem clock : ∀ a n, Odd n → padicValNat 2 (3 * n + 1) = a →
    P^[a / 2] (rho n) = rho ((3 * n + 1) / 2 ^ a) := by
  intro a
  induction a using Nat.strong_induction_on with
  | _ a ih =>
    intro n hn ha
    have hn1 := Nat.odd_iff.mp hn
    have hdiv : 2 ^ a ∣ 3 * n + 1 := by rw [← ha]; exact pow_padicValNat_dvd
    obtain ⟨U, hU⟩ := hdiv
    have hU' : (3 * n + 1) / 2 ^ a = U := by
      rw [hU]; exact Nat.mul_div_cancel_left _ (by positivity)
    rw [hU']
    have hUo : Odd U := by
      by_contra hUe
      have h2 : 2 ∣ U := by
        have := Nat.not_odd_iff_even.mp hUe
        exact even_iff_two_dvd.mp this
      obtain ⟨U', rfl⟩ := h2
      have : 2 ^ (a + 1) ∣ 3 * n + 1 := ⟨U', by rw [hU]; ring⟩
      exact pow_succ_padicValNat_not_dvd (by omega) (ha ▸ this)
    have hU1 := Nat.odd_iff.mp hUo
    have ha1 : 1 ≤ a := by
      rw [← ha]
      exact one_le_padicValNat_of_dvd (by omega) (by omega)
    rcases Nat.lt_or_ge a 3 with h3 | h3
    · interval_cases a
      · -- a = 1
        simp at hU
        simp only [Nat.reduceDiv, Function.iterate_zero, id_eq, rho]
        obtain ⟨x, hx⟩ : ∃ x, n + 1 = 2 * x := ⟨(n + 1) / 2, by omega⟩
        rw [hx, show U + 1 = 3 * x by omega, kappa_two_mul, kappa_three_mul (by omega)]
      · -- a = 2
        simp only [Nat.reduceDiv, Function.iterate_one]
        have hU3 : U % 3 = 1 := by omega
        have hx : n + 1 = 2 * ((2 * U + 1) / 3) := by omega
        have hrank : IsRank (U + 1) := by rw [isRank_iff]; omega
        have hk : kappa (U + 1) = U + 1 := kappa_of_not_dvd (by omega)
        have hB : rho n = kappa (2 * (U + 1) - 1) := by
          rw [rho, hx, kappa_two_mul, show 2 * (U + 1) - 1 = 3 * ((2 * U + 1) / 3) by omega,
            kappa_three_mul (by omega)]
        have := (edge_parent (R := U + 1) (Q := rho n) ⟨hrank, Or.inl ⟨by omega, hB⟩⟩).2
        rw [this, rho, hk]
    · -- a ≥ 3: peel off two exponents by `n = 4 n' + 1`
      obtain ⟨b, rfl⟩ : ∃ b, a = b + 2 := ⟨a - 2, by omega⟩
      have h4 : 3 * n + 1 = 4 * (2 ^ b * U) := by rw [hU]; ring
      have h2b : 2 ∣ 2 ^ b * U := Dvd.dvd.mul_right (dvd_pow_self 2 (by omega)) U
      have hn' : 3 * ((n - 1) / 4) + 1 = 2 ^ b * U := by omega
      have hn'o : Odd ((n - 1) / 4) := by
        rw [Nat.odd_iff]
        omega
      have hv : padicValNat 2 (3 * ((n - 1) / 4) + 1) = b := by
        rw [hn', v2_two_pow_mul hUo]
      have hnn : n = 4 * ((n - 1) / 4) + 1 := by omega
      have key := ih b (by omega) ((n - 1) / 4) hn'o hv
      rw [hn', Nat.mul_div_cancel_left _ (by positivity)] at key
      rw [show (b + 2) / 2 = b / 2 + 1 by omega, Function.iterate_succ_apply]
      conv_lhs => rw [hnn]
      rw [rho_sibling hn'o]
      exact key

/-! The claim -/

theorem claim : statement := by
  refine ⟨?_, Psi_bijOn, ?_, reaches_two_iff, ?_⟩
  · intro Q hQ
    exact ⟨isRank_P hQ, (exists_edge hQ).2, fun R hR => ((edge_parent hR).2).symm⟩
  · intro Q hQ
    exact conj_of_edge (exists_edge hQ).2
  · intro n hn
    exact clock _ n hn rfl

end Collatz.L5273
