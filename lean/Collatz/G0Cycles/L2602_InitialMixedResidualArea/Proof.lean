/-
Collatz/G0Cycles/L2602_InitialMixedResidualArea/Proof.lean -- proof of claim
L2602.

Wiki claim: wiki/theory/g0_cycles/L2602_initial_mixed_residual_area (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Integer core. Scaling the sorted values by their common denominator `q`
  gives odd integers `m_j` closed under `m -> (3m + q)/2^e` and its
  inverse (`Core`), with rank coordinates `α_j = q a_j`. 2-adic valuation
  lemmas (`two_pow_mul_eq`, `val_two`) give the exact exponents; the
  literal odd orbits 7 -> 11 -> 17 -> 13 -> 5 and 19 -> 29 -> 11 are
  `orbit7`, `orbit19`.
* The mixed-residual case analysis (`Core.main`): at the minimum the
  outgoing exponent is one, the six residue classes of `a_j` modulo six
  collapse (for a dependent pair, via `dependence`) to the gap alphabet
  `α_j ∈ {0, q, 2B, B, q + B}` (`type_of`), and the two cases
  `a_0 = beta`, `a_0 = 2 beta` are excluded by the minimum's successor,
  the neighboring ranks, the divisibility by three, the bound
  `U(N+2) < N`, `U(N+6) < N` and the forced return `U(S) = N`.
* Rational residues. `rho` is the least residue of `A/q` modulo `d`
  (`rho_lt_dvd`, `rho_eq_of`), so the two residue vectors and the
  quotient vectors `(a - rho_p(a))/p` are explicit integer data over `q`
  (`Data.nRes_spec`, `Data.quot_formula`).
* Reduction through `B = A P`: `B` is real-linear (`Bmap_lin`) and
  injective, since `P` is injective (`rankSum_eq_zero`) and `A` is
  injective because `2^E != 3^K` (`cycMap_eq_zero`); so independence of
  `F2, F3` is independence of the quotient vectors (`Data.indep`).
* Integrality: `P a = (y - h0)/2` (`rankSum_gapVec`) gives
  `2 B a = 1 - A h0` (`two_mul_Bmap_gapVec`), so `2p F_p` and `q F_p` are
  integral and `F_p` is integral (`Data.F_int`); the Gram determinant is
  then an integer, positive by the Lagrange identity and independence
  (`gram_pos`).
-/
import Collatz.G0Cycles.L2602_InitialMixedResidualArea.Statement

namespace Collatz.L2602

lemma two_pow_mul_eq {e k : ℕ} {n w : ℤ} (hn : n % 2 = 1) (hw : w % 2 = 1)
    (h : 2 ^ e * n = 2 ^ k * w) : e = k ∧ n = w := by
  rcases lt_trichotomy e k with hlt | heq | hgt
  · exfalso
    obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_lt hlt
    have h2 : n = 2 ^ (d + 1) * w := by
      have h0 : (2 : ℤ) ^ e ≠ 0 := by positivity
      apply mul_left_cancel₀ h0
      rw [h]; ring
    have h3 : n = 2 * (2 ^ d * w) := by rw [h2]; ring
    generalize 2 ^ d * w = t at h3
    omega
  · subst heq
    refine ⟨rfl, ?_⟩
    have h0 : (2 : ℤ) ^ e ≠ 0 := by positivity
    exact mul_left_cancel₀ h0 h
  · exfalso
    obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_lt hgt
    have h2 : w = 2 ^ (d + 1) * n := by
      have h0 : (2 : ℤ) ^ k ≠ 0 := by positivity
      apply mul_left_cancel₀ h0
      rw [← h]; ring
    have h3 : w = 2 * (2 ^ d * n) := by rw [h2]; ring
    generalize 2 ^ d * n = t at h3
    omega

lemma val_two {X n : ℤ} {e : ℕ} (hn : n % 2 = 1) (hpos : 0 < n) (he : 1 ≤ e)
    (h : 2 ^ e * n = X) :
    (X % 4 = 2 → e = 1 ∧ 2 * n = X) ∧ (X % 4 = 0 → 4 * n ≤ X) := by
  rcases Nat.lt_or_ge e 2 with h1 | h2
  · have : e = 1 := by omega
    subst this
    simp at h
    omega
  · obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le h2
    have hp : (1 : ℤ) ≤ 2 ^ d := one_le_pow₀ (by norm_num)
    have : X = 4 * (2 ^ d * n) := by rw [← h]; ring
    have h3 : 1 * n ≤ 2 ^ d * n := Int.mul_le_mul_of_nonneg_right hp hpos.le
    constructor
    · intro hx; omega
    · intro _; omega


lemma two_pow_mul_ge {e k : ℕ} {n : ℤ} (he : k ≤ e) (hn : 0 ≤ n) :
    2 ^ k * n ≤ 2 ^ e * n := by
  apply Int.mul_le_mul_of_nonneg_right _ hn
  exact pow_le_pow_right₀ (by norm_num) he

/-- The integer core of the proof: sorted numerators of the cycle values. -/
structure Core (K : ℕ) (q : ℤ) (m : ℕ → ℤ) : Prop where
  hK : 2 ≤ K
  hq : 0 < q
  hq2 : q % 2 = 1
  hq3 : q % 3 ≠ 0
  mono : ∀ i j, i < j → j < K → m i < m j
  odd : ∀ j, j < K → m j % 2 = 1
  gt : ∀ j, j < K → q < m j
  fwd : ∀ j, j < K → ∃ j' e, j' < K ∧ 1 ≤ e ∧ 2 ^ e * m j' = 3 * m j + q
  bwd : ∀ j, j < K → ∃ j' e, j' < K ∧ 1 ≤ e ∧ 2 ^ e * m j = 3 * m j' + q

namespace Core

variable {K : ℕ} {q : ℤ} {m : ℕ → ℤ}

lemma mono_le (C : Core K q m) {i j : ℕ} (h : i ≤ j) (hj : j < K) : m i ≤ m j := by
  rcases h.eq_or_lt with rfl | h
  · exact le_rfl
  · exact (C.mono i j h hj).le

lemma min_le (C : Core K q m) {j : ℕ} (hj : j < K) : m 0 ≤ m j :=
  C.mono_le (Nat.zero_le j) hj

lemma pos (C : Core K q m) {j : ℕ} (hj : j < K) : 0 < m j := by
  have := C.gt j hj; have := C.hq; omega

lemma not_three (C : Core K q m) {j : ℕ} (hj : j < K) : m j % 3 ≠ 0 := by
  intro h3
  obtain ⟨j', e, _, _, h⟩ := C.bwd j hj
  have h1 : 3 ∣ 2 ^ e * m j := Dvd.dvd.mul_left (by omega) _
  have := C.hq3
  omega

lemma step_le (C : Core K q m) {j : ℕ} (hj : j < K) (h : (3 * m j + q) % 4 = 0) :
    ∃ j', j' < K ∧ 4 * m j' ≤ 3 * m j + q := by
  obtain ⟨j', e, hj', he, h'⟩ := C.fwd j hj
  exact ⟨j', hj', (val_two (C.odd j' hj') (C.pos hj') he h').2 h⟩

lemma step_exact (C : Core K q m) {j : ℕ} (hj : j < K) {k : ℕ} {w : ℤ}
    (hw : w % 2 = 1) (h : 3 * m j + q = 2 ^ k * w) : ∃ j', j' < K ∧ m j' = w := by
  obtain ⟨j', e, hj', he, h'⟩ := C.fwd j hj
  exact ⟨j', hj', (two_pow_mul_eq (C.odd j' hj') hw (h'.trans h)).2⟩

lemma min_succ (C : Core K q m) : ∃ j', j' < K ∧ 2 * m j' = 3 * m 0 + q := by
  have hK := C.hK
  obtain ⟨j', e, hj', he, h⟩ := C.fwd 0 (by omega)
  refine ⟨j', hj', ?_⟩
  rcases Nat.lt_or_ge e 2 with h1 | h2
  · have : e = 1 := by omega
    subst this
    simpa using h
  · exfalso
    have h4 := two_pow_mul_ge h2 (C.pos hj').le
    have := C.min_le hj'
    have := C.gt 0 (by omega)
    norm_num at h4
    omega

lemma orbit7 (C : Core K q m) (h : m 0 = 7 * q) : False := by
  have hK := C.hK
  have hq := C.hq
  have hq2 := C.hq2
  obtain ⟨j1, hj1, e1⟩ := C.step_exact (j := 0) (by omega) (k := 1) (w := 11 * q)
    (by omega) (by rw [h]; ring)
  obtain ⟨j2, hj2, e2⟩ := C.step_exact (j := j1) hj1 (k := 1) (w := 17 * q)
    (by omega) (by rw [e1]; ring)
  obtain ⟨j3, hj3, e3⟩ := C.step_exact (j := j2) hj2 (k := 2) (w := 13 * q)
    (by omega) (by rw [e2]; ring)
  obtain ⟨j4, hj4, e4⟩ := C.step_exact (j := j3) hj3 (k := 3) (w := 5 * q)
    (by omega) (by rw [e3]; ring)
  have := C.min_le hj4
  omega

lemma orbit19 (C : Core K q m) (h : m 0 = 19 * q) : False := by
  have hK := C.hK
  have hq := C.hq
  have hq2 := C.hq2
  obtain ⟨j1, hj1, e1⟩ := C.step_exact (j := 0) (by omega) (k := 1) (w := 29 * q)
    (by omega) (by rw [h]; ring)
  obtain ⟨j2, hj2, e2⟩ := C.step_exact (j := j1) hj1 (k := 3) (w := 11 * q)
    (by omega) (by rw [e1]; ring)
  have := C.min_le hj2
  omega


lemma main (C : Core K q m) {α : ℕ → ℤ} {B : ℤ}
    (h0α : 2 * α 0 = m 0 - 3 * q)
    (hα : ∀ j, 1 ≤ j → j < K → 2 * α j = m j - m (j - 1) - 2 * q)
    (hBq : q ≤ B)
    (htype : ∀ j, j < K → α j = 0 ∨ α j = q ∨ (α j = 2 * B ∧ B % 3 = q % 3 ∧ q ≤ B) ∨
      (α j = B ∧ (B - 4 * q) % 6 = 0 ∧ 4 * q ≤ B) ∨
      (α j = q + B ∧ (B - 4 * q) % 6 = 0 ∧ 4 * q ≤ B))
    (h0type : (α 0 = 2 * B ∧ B % 3 = q % 3) ∨
      (α 0 = B ∧ (B - 4 * q) % 6 = 0 ∧ 4 * q ≤ B)) : False := by
  have hK := C.hK
  have hq := C.hq
  have hq2 := C.hq2
  have hq3 := C.hq3
  have h1 : 2 * α 1 = m 1 - m 0 - 2 * q := hα 1 le_rfl (by omega)
  obtain ⟨s, hs, hs2⟩ := C.min_succ
  have hm0 := C.gt 0 (by omega)
  have hs1 : 1 ≤ s := by
    rcases Nat.eq_zero_or_pos s with rfl | h
    · omega
    · exact h
  have hm1 : m 1 ≤ m s := C.mono_le hs1 hs
  rcases h0type with ⟨hα0, hB3⟩ | ⟨hα0, hB6, hB4⟩
  · -- the minimum is 3 + 4 b
    by_cases hBeq : B = q
    · exact C.orbit7 (by omega)
    have hB1 : q < B := lt_of_le_of_ne hBq (Ne.symm hBeq)
    rcases lt_trichotomy B (4 * q) with hlt | heq | hgt
    · -- small beta: every gap is 2 or 4 (in units of q)
      have trav : ∀ j, j < K → m j ≤ m s → ∃ t : ℤ, m j = m 0 + 2 * q * t := by
        intro j
        induction j with
        | zero => intro _ _; exact ⟨0, by simp⟩
        | succ j ih =>
          intro hj hle
          have hmj := C.mono_le (Nat.le_succ j) hj
          obtain ⟨t, ht⟩ := ih (by omega) (le_trans hmj hle)
          have h1 : 2 * α (j + 1) = m (j + 1) - m j - 2 * q := by
            simpa using hα (j + 1) (by omega) hj
          have := C.min_le (j := j) (by omega)
          rcases htype (j + 1) hj with h | h | ⟨h, _, _⟩ | ⟨h, _, hh⟩ | ⟨h, _, _⟩
          · exact ⟨t + 1, by linarith⟩
          · exact ⟨t + 2, by linarith⟩
          · exfalso; omega
          · exfalso; omega
          · exfalso; omega
      obtain ⟨t, ht⟩ := trav s hs le_rfl
      have hB : B = q * (t - 1) := by linarith
      have hA : 1 < t - 1 := by
        by_contra hc
        have hc := not_lt.mp hc
        nlinarith
      have hC : t - 1 < 4 := by
        by_contra hc
        have hc := not_lt.mp hc
        nlinarith
      have : t - 1 = 2 ∨ t - 1 = 3 := by omega
      rcases this with h | h <;> rw [h] at hB <;> omega
    · exact C.orbit19 (by omega)
    · rcases htype 1 (by omega) with h | h | ⟨h, _, _⟩ | ⟨h, _, hh⟩ | ⟨h, _, _⟩
      · exact C.not_three (j := 1) (by omega) (by omega)
      · have hs2' : 2 ≤ s := by
          rcases Nat.lt_or_ge s 2 with hc | hc
          · have : s = 1 := by omega
            subst this; omega
          · exact hc
        have hm2 : m 2 ≤ m s := C.mono_le hs2' hs
        have hm12 := C.mono 1 2 (by omega) (by omega)
        have h2 : 2 * α 2 = m 2 - m 1 - 2 * q := hα 2 (by omega) (by omega)
        rcases htype 2 (by omega) with h' | h' | ⟨h', _, _⟩ | ⟨h', _, hh⟩ | ⟨h', _, _⟩
        · obtain ⟨j'', hj'', hle⟩ := C.step_le (j := 2) (by omega) (by omega)
          have := C.min_le hj''
          omega
        · exact C.not_three (j := 2) (by omega) (by omega)
        · omega
        · omega
        · omega
      · omega
      · -- the next value is S itself
        have hm1s : m 1 = m s := by omega
        obtain ⟨j'', e, hj'', he, heq'⟩ := C.fwd 1 (by omega)
        have hX : (3 * m 1 + q) % 4 = 0 := by omega
        have hle := (val_two (C.odd j'' hj'') (C.pos hj'') he heq').2 (by omega)
        have hj0 : j'' = 0 := by
          by_contra hc
          have := C.mono_le (Nat.one_le_iff_ne_zero.mpr hc) hj''
          omega
        subst hj0
        rcases Nat.lt_or_ge e 3 with he3 | he3
        · interval_cases e
          · omega
          · omega
        · have := two_pow_mul_ge he3 (C.pos (j := 0) (by omega)).le
          norm_num at this
          omega
      · omega
  · -- the minimum is 3 + 2 b
    have hm0' : m 0 = 3 * q + 2 * B := by omega
    rcases htype 1 (by omega) with h | h | ⟨h, _, _⟩ | ⟨h, _, hh⟩ | ⟨h, _, _⟩
    · obtain ⟨j'', hj'', hle⟩ := C.step_le (j := 1) (by omega) (by omega)
      have := C.min_le hj''
      omega
    · exact C.not_three (j := 1) (by omega) (by omega)
    · omega
    · omega
    · omega


end Core

lemma type_of {q B a n : ℤ} (hq : 0 < q) (hB : q ≤ B) (hn0 : 0 ≤ n) (hn6 : n < 6)
    (ha : a = (n % 2) * q + B * (n % 3 - n % 2)) (hc : (a - n * q) % 6 = 0)
    (hf : n * q ≤ a) :
    (a = 0 ∨ a = q ∨ (a = 2 * B ∧ B % 3 = q % 3 ∧ q ≤ B) ∨
      (a = B ∧ (B - 4 * q) % 6 = 0 ∧ 4 * q ≤ B) ∨
      (a = q + B ∧ (B - 4 * q) % 6 = 0 ∧ 4 * q ≤ B)) := by
  have : n = 0 ∨ n = 1 ∨ n = 2 ∨ n = 3 ∨ n = 4 ∨ n = 5 := by omega
  rcases this with rfl | rfl | rfl | rfl | rfl | rfl <;> norm_num at ha hc hf ⊢ <;> omega


lemma dependence {K : ℕ} {q : ℤ} {m : ℕ → ℤ} (C : Core K q m) {α : ℕ → ℤ} {n : ℕ → ℕ}
    (h0α : 2 * α 0 = m 0 - 3 * q)
    (hα : ∀ j, 1 ≤ j → j < K → 2 * α j = m j - m (j - 1) - 2 * q)
    (hn6 : ∀ j, j < K → n j < 6)
    (hcong : ∀ j, j < K → (α j - n j * q) % 6 = 0)
    (hfl : ∀ j, j < K → (n j : ℤ) * q ≤ α j)
    {p1 p2 : ℝ} (hp : p1 ≠ 0 ∨ p2 ≠ 0)
    (hdep : ∀ j, j < K → p1 * ((α j - ((n j : ℤ) % 2) * q : ℤ) : ℝ) +
      p2 * ((α j - ((n j : ℤ) % 3) * q : ℤ) : ℝ) = 0) : False := by
  have hK := C.hK
  have hq := C.hq
  have hq2 := C.hq2
  have hq3 := C.hq3
  obtain ⟨s, hs, hs2⟩ := C.min_succ
  have hodd := C.odd s hs
  have hm03 := C.not_three (j := 0) (by omega)
  have hα0e : α 0 % 2 = 0 := by omega
  have hα03 : α 0 % 3 ≠ 0 := by omega
  have hc0 := hcong 0 (by omega)
  have hf0 := hfl 0 (by omega)
  have hlt0 := hn6 0 (by omega)
  have key : n 0 = 2 ∨ n 0 = 4 := by
    have : n 0 = 0 ∨ n 0 = 1 ∨ n 0 = 2 ∨ n 0 = 3 ∨ n 0 = 4 ∨ n 0 = 5 := by omega
    rcases this with h | h | h | h | h | h <;> rw [h] at hc0 hf0 <;> norm_num at hc0 hf0 <;> omega
  have gen : ∀ (B v0 : ℤ), (v0 = 1 ∨ v0 = 2) → α 0 = v0 * B → (n 0 : ℤ) % 3 = v0 →
      (n 0 : ℤ) % 2 = 0 → q ≤ B →
      ((α 0 = 2 * B ∧ B % 3 = q % 3) ∨
        (α 0 = B ∧ (B - 4 * q) % 6 = 0 ∧ 4 * q ≤ B)) → False := by
    intro B v0 hv0 hαB hv hu hBq h0type
    have h0 := hdep 0 (by omega)
    rw [hu, hv] at h0
    push_cast at h0
    have hαBr : (α 0 : ℝ) = v0 * B := by exact_mod_cast hαB
    have hv0r : (v0 : ℝ) ≠ 0 := by
      rcases hv0 with rfl | rfl <;> norm_num
    have hqr : (q : ℝ) ≠ 0 := by exact_mod_cast hq.ne'
    have hc : p1 + p2 ≠ 0 := by
      intro hc
      have h2 : p2 * (v0 * q) = 0 := by
        have : p1 = -p2 := by linarith
        subst this
        linarith
      have h3 : p2 = 0 := by
        rcases mul_eq_zero.mp h2 with h | h
        · exact h
        · exact absurd h (mul_ne_zero hv0r hqr)
      have : p1 = 0 := by linarith
      rcases hp with hp | hp <;> exact hp ‹_›
    have hpB : p2 * q = (p1 + p2) * B := by
      have : v0 * (p2 * q - (p1 + p2) * B) = 0 := by
        rw [hαBr] at h0
        linarith
      rcases mul_eq_zero.mp this with h | h
      · exact absurd h hv0r
      · linarith
    have hform : ∀ j, j < K → α j = ((n j : ℤ) % 2) * q + B * ((n j : ℤ) % 3 - (n j : ℤ) % 2) := by
      intro j hj
      have hj' := hdep j hj
      push_cast at hj'
      have : ((α j : ℤ) : ℝ) = (((n j : ℤ) % 2 : ℤ) : ℝ) * q + B * ((((n j : ℤ) % 3 : ℤ) : ℝ) - (((n j : ℤ) % 2 : ℤ) : ℝ)) := by
        apply mul_left_cancel₀ hc
        linear_combination hj' + ((((n j : ℤ) % 3 : ℤ) : ℝ) - (((n j : ℤ) % 2 : ℤ) : ℝ)) * hpB
      exact_mod_cast this
    have htype : ∀ j, j < K → α j = 0 ∨ α j = q ∨ (α j = 2 * B ∧ B % 3 = q % 3 ∧ q ≤ B) ∨
        (α j = B ∧ (B - 4 * q) % 6 = 0 ∧ 4 * q ≤ B) ∨
        (α j = q + B ∧ (B - 4 * q) % 6 = 0 ∧ 4 * q ≤ B) := by
      intro j hj
      exact type_of hq hBq (by positivity) (by exact_mod_cast hn6 j hj) (hform j hj)
        (hcong j hj) (hfl j hj)
    exact C.main h0α hα hBq htype h0type
  rcases key with h | h
  · refine gen (α 0 / 2) 2 (Or.inr rfl) (by omega) (by rw [h]; norm_num) (by rw [h]; norm_num)
      (by rw [h] at hf0; norm_num at hf0; omega) (Or.inl ⟨by omega, ?_⟩)
    rw [h] at hc0; norm_num at hc0; omega
  · refine gen (α 0) 1 (Or.inl rfl) (by omega) (by rw [h]; norm_num) (by rw [h]; norm_num)
      (by rw [h] at hf0; norm_num at hf0; omega) (Or.inr ⟨rfl, ?_, ?_⟩)
    · rw [h] at hc0; norm_num at hc0; omega
    · rw [h] at hf0; norm_num at hf0; omega


lemma den_coprime_iff {A : ℤ} {q d : ℕ} (hq : 0 < q) (hd : 0 < d) (hqd : q.Coprime d)
    (r : ℕ) :
    ((((A : ℚ) / q - (r : ℚ)) / d).den).Coprime d ↔ (d : ℤ) ∣ A - r * q := by
  have hqr : (q : ℚ) ≠ 0 := by exact_mod_cast hq.ne'
  have hdr : (d : ℚ) ≠ 0 := by exact_mod_cast hd.ne'
  constructor
  · intro h
    set t : ℚ := ((A : ℚ) / q - (r : ℚ)) / d with ht
    have h2 : t * (q * d) = A - r * q := by rw [ht]; field_simp
    have h3 : (t.den : ℚ) * (A - r * q) = t.num * q * d := by
      rw [← h2, ← Rat.mul_den_eq_num]; ring
    have h4 : (t.den : ℤ) * (A - r * q) = t.num * q * d := by exact_mod_cast h3
    have h5 : (d : ℤ) ∣ (A - r * q) * (t.den : ℤ) := by
      rw [mul_comm, h4]; exact Dvd.intro_left _ rfl
    have hcop : IsCoprime (d : ℤ) (t.den : ℤ) := Nat.isCoprime_iff_coprime.mpr h.symm
    exact hcop.dvd_of_dvd_mul_right h5
  · rintro ⟨s, hs⟩
    have ht : (((A : ℚ) / q - (r : ℚ)) / d) = (s : ℚ) / (q : ℚ) := by
      have : (A : ℚ) - r * q = d * s := by exact_mod_cast hs
      field_simp
      linarith
    rw [ht]
    have h1 : (((s : ℚ) / (q : ℚ)).den : ℤ) ∣ (q : ℤ) := by
      have := Rat.den_dvd s q
      rwa [Rat.divInt_eq_div] at this
    have h2 : ((s : ℚ) / (q : ℚ)).den ∣ q := by exact_mod_cast h1
    exact Nat.Coprime.coprime_dvd_left h2 hqd

lemma rho_lt_dvd (A : ℤ) {q d : ℕ} (hq : 0 < q) (hd : 0 < d) (hqd : q.Coprime d) :
    rho d ((A : ℚ) / q) < d ∧ (d : ℤ) ∣ A - (rho d ((A : ℚ) / q) : ℕ) * q := by
  obtain ⟨u, v, huv⟩ := (Nat.isCoprime_iff_coprime.mpr hqd : IsCoprime (q : ℤ) (d : ℤ))
  have hdz : (0 : ℤ) < d := by exact_mod_cast hd
  set r : ℕ := ((A * u) % d).toNat with hr
  have hr0 : 0 ≤ (A * u) % d := Int.emod_nonneg _ hdz.ne'
  have hrz : (r : ℤ) = (A * u) % d := by rw [hr]; exact Int.toNat_of_nonneg hr0
  have hrlt : r < d := by
    have := Int.emod_lt_of_pos (A * u) hdz
    omega
  have hdiv : (d : ℤ) ∣ A - r * q := by
    rw [hrz]
    have h1 : (A * u) % d = A * u - d * (A * u / d) := by
      have := Int.emod_add_mul_ediv (A * u) d
      linarith
    rw [h1]
    refine ⟨A * v + (A * u / d) * q, ?_⟩
    have : (u : ℤ) * q + v * d = 1 := huv
    linear_combination (-A) * this
  have hmem : r ∈ {r : ℕ | ((((A : ℚ) / q - (r : ℚ)) / d).den).Coprime d} :=
    (den_coprime_iff hq hd hqd r).mpr hdiv
  have hle : rho d ((A : ℚ) / q) ≤ r := Nat.sInf_le hmem
  have hne : {r : ℕ | ((((A : ℚ) / q - (r : ℚ)) / d).den).Coprime d}.Nonempty := ⟨r, hmem⟩
  have hmem' := Nat.sInf_mem hne
  exact ⟨lt_of_le_of_lt hle hrlt, (den_coprime_iff hq hd hqd _).mp hmem'⟩

lemma rho_eq_of {A : ℤ} {q d r : ℕ} (hq : 0 < q) (hd : 0 < d) (hqd : q.Coprime d)
    (hr : r < d) (hdiv : (d : ℤ) ∣ A - r * q) : rho d ((A : ℚ) / q) = r := by
  obtain ⟨hlt, hdv⟩ := rho_lt_dvd A hq hd hqd
  set s := rho d ((A : ℚ) / q) with hs
  have h1 : (d : ℤ) ∣ ((r : ℤ) - s) * q := by
    have := dvd_sub hdv hdiv
    have e : (A - (s : ℤ) * q) - (A - r * q) = ((r : ℤ) - s) * q := by ring
    rwa [e] at this
  have hcop : IsCoprime (d : ℤ) (q : ℤ) := Nat.isCoprime_iff_coprime.mpr hqd.symm
  have h2 : (d : ℤ) ∣ (r : ℤ) - s := hcop.dvd_of_dvd_mul_right h1
  obtain ⟨c, hc⟩ := h2
  have : (r : ℤ) - s = 0 := by
    have hrz : (r : ℤ) < d := by exact_mod_cast hr
    have hsz : (s : ℤ) < d := by exact_mod_cast hlt
    have hdz : (0 : ℤ) < d := by exact_mod_cast hd
    have hc0 : c = 0 := by
      by_contra hne
      rcases lt_or_gt_of_ne hne with h | h
      · nlinarith
      · nlinarith
    rw [hc, hc0]; simp
  omega

lemma rankSum_map {R S : Type} [CommRing R] [CommRing S] (f : R →+* S) {K : ℕ}
    (σ : Equiv.Perm (Fin K)) (v : Fin K → R) (i : Fin K) :
    f (rankSum σ v i) = rankSum σ (fun k => f (v k)) i := by
  simp [rankSum, map_sum]

lemma Bmap_map {R S : Type} [CommRing R] [CommRing S] (f : R →+* S) {K : ℕ}
    (e : Fin K → ℕ) (σ : Equiv.Perm (Fin K)) (v : Fin K → R) (i : Fin K) :
    f (Bmap e σ v i) = Bmap e σ (fun k => f (v k)) i := by
  simp [Bmap, cycMap, rankSum_map, map_ofNat]

lemma rankSum_lin {R : Type} [CommRing R] {K : ℕ} (σ : Equiv.Perm (Fin K))
    (v w : Fin K → R) (s t : R) (i : Fin K) :
    rankSum σ (fun k => s * v k + t * w k) i = s * rankSum σ v i + t * rankSum σ w i := by
  simp [rankSum, Finset.sum_add_distrib, Finset.mul_sum]

lemma Bmap_lin {R : Type} [CommRing R] {K : ℕ} (e : Fin K → ℕ) (σ : Equiv.Perm (Fin K))
    (v w : Fin K → R) (s t : R) (i : Fin K) :
    Bmap e σ (fun k => s * v k + t * w k) i = s * Bmap e σ v i + t * Bmap e σ w i := by
  simp only [Bmap, cycMap, rankSum_lin]
  ring

lemma rankSum_eq_zero {K : ℕ} (σ : Equiv.Perm (Fin K)) (w : Fin K → ℝ)
    (h : ∀ i, rankSum σ w i = 0) : ∀ j, w j = 0 := by
  intro j
  induction' hj : j.val using Nat.strong_induction_on with n ih generalizing j
  have hsum := h (σ j)
  simp only [rankSum, Equiv.symm_apply_apply] at hsum
  rw [Finset.sum_eq_single j] at hsum
  · exact hsum
  · intro k hk hkj
    have hk' : k ≤ j := (Finset.mem_filter.mp hk).2
    have : k < j := lt_of_le_of_ne hk' hkj
    exact ih k.val (by rw [← hj]; exact this) k rfl
  · intro hj'
    exact absurd (by simp) hj'

lemma cycMap_eq_zero {K : ℕ} (hK : 2 ≤ K) (e : Fin K → ℕ) (he : ∀ i, 1 ≤ e i)
    (x : Fin K → ℝ) (h : ∀ i, cycMap e x i = 0) : ∀ i, x i = 0 := by
  have h' : ∀ i, 2 ^ e i * x (finRotate K i) = 3 * x i := fun i => by
    have := h i; unfold cycMap at this; linarith
  have hz : ∃ i0, x i0 = 0 := by
    by_contra hne
    push Not at hne
    have hprod : ∏ i, (2 ^ e i * x (finRotate K i)) = ∏ i, (3 * x i) :=
      Finset.prod_congr rfl (fun i _ => h' i)
    rw [Finset.prod_mul_distrib, Finset.prod_mul_distrib,
      Equiv.prod_comp (finRotate K) x, Finset.prod_pow_eq_pow_sum] at hprod
    have hP : ∏ i, x i ≠ 0 := Finset.prod_ne_zero_iff.mpr (fun i _ => hne i)
    have h2 : (2 : ℝ) ^ (∑ i, e i) = 3 ^ K := by
      have := mul_right_cancel₀ hP hprod
      simpa using this
    have h3 : 2 ^ (∑ i, e i) = 3 ^ K := by exact_mod_cast h2
    have hE : 1 ≤ ∑ i, e i := by
      have : e ⟨0, by omega⟩ ≤ ∑ i, e i :=
        Finset.single_le_sum (f := e) (fun _ _ => Nat.zero_le _) (Finset.mem_univ _)
      have := he ⟨0, by omega⟩
      omega
    have h4 : 2 ∣ 3 ^ K := by rw [← h3]; exact dvd_pow_self 2 (by omega)
    have := Nat.Prime.dvd_of_dvd_pow Nat.prime_two h4
    omega
  obtain ⟨i0, hi0⟩ := hz
  obtain ⟨k, rfl⟩ : ∃ k, K = k + 2 := ⟨K - 2, by omega⟩
  have hcyc := isCycle_finRotate (n := k)
  have hmove : ∀ i : Fin (k + 2), finRotate (k + 2) i ≠ i := by
    intro i hi
    rw [finRotate_apply] at hi
    simp at hi
  have hstep : ∀ i, x i = 0 → x (finRotate (k + 2) i) = 0 := by
    intro i hi
    have := h' i
    rw [hi] at this
    have h2 : (2 : ℝ) ^ e i ≠ 0 := by positivity
    simpa [h2] using this
  intro i
  obtain ⟨t, ht⟩ := hcyc.exists_pow_eq (hmove i0) (hmove i)
  rw [← ht]
  clear ht
  induction t with
  | zero => simpa using hi0
  | succ t ih =>
    rw [pow_succ', Equiv.Perm.mul_apply]
    exact hstep _ ih

lemma Bmap_eq_zero {K : ℕ} (hK : 2 ≤ K) (e : Fin K → ℕ) (he : ∀ i, 1 ≤ e i)
    (σ : Equiv.Perm (Fin K)) (w : Fin K → ℝ) (h : ∀ i, Bmap e σ w i = 0) :
    ∀ j, w j = 0 :=
  rankSum_eq_zero σ w (cycMap_eq_zero hK e he _ h)

/-! ### The numerators of the sorted values -/

/-- The reduced numerator of the `j`-th smallest value (`0` out of range). -/
def mNum {K : ℕ} (y : Fin K → ℚ) (σ : Equiv.Perm (Fin K)) (j : ℕ) : ℤ :=
  if h : j < K then (y (σ ⟨j, h⟩)).num else 0

lemma mNum_symm {K : ℕ} (y : Fin K → ℚ) (σ : Equiv.Perm (Fin K)) (i : Fin K) :
    mNum y σ (σ.symm i : ℕ) = (y i).num := by
  simp [mNum]

lemma coprime_two_three {q : ℕ} (hq : Nat.Coprime q 6) : q % 2 = 1 ∧ q % 3 ≠ 0 := by
  constructor
  · have h : Nat.Coprime q 2 := Nat.Coprime.coprime_dvd_right (by norm_num) hq
    rcases Nat.mod_two_eq_zero_or_one q with h0 | h0
    · exfalso
      have : 2 ∣ Nat.gcd q 2 := Nat.dvd_gcd (Nat.dvd_of_mod_eq_zero h0) dvd_rfl
      rw [h] at this
      omega
    · exact h0
  · intro h0
    have h : Nat.Coprime q 3 := Nat.Coprime.coprime_dvd_right (by norm_num) hq
    have : 3 ∣ Nat.gcd q 3 := Nat.dvd_gcd (Nat.dvd_of_mod_eq_zero h0) dvd_rfl
    rw [h] at this
    omega

lemma y_eq_num {K q : ℕ} {y : Fin K → ℚ} (hden : ∀ i, (y i).den = q) (i : Fin K) :
    y i = ((y i).num : ℚ) / q := by
  conv_lhs => rw [← Rat.num_div_den (y i), hden i]

/-- The integer core from the cycle data. -/
lemma core_of_data {K q : ℕ} {y : Fin K → ℚ} {e : Fin K → ℕ} {σ : Equiv.Perm (Fin K)}
    (hK : 2 ≤ K) (hgt : ∀ i, 1 < y i) (he : ∀ i, 1 ≤ e i)
    (hcyc : ∀ i, 2 ^ e i * y (finRotate K i) = 3 * y i + 1)
    (hodd : ∀ i, Odd (y i).num) (hq : Nat.Coprime q 6) (hden : ∀ i, (y i).den = q)
    (hσ : StrictMono (fun j => y (σ j))) :
    Core K (q : ℤ) (mNum y σ) := by
  obtain ⟨hq2, hq3⟩ := coprime_two_three hq
  have hqpos : 0 < q := by omega
  have hqr : (0 : ℚ) < q := by exact_mod_cast hqpos
  have hcyc' : ∀ i, 2 ^ e i * (y (finRotate K i)).num = 3 * (y i).num + (q : ℤ) := by
    intro i
    have h := hcyc i
    rw [y_eq_num hden (finRotate K i), y_eq_num hden i] at h
    field_simp at h
    exact_mod_cast h
  refine ⟨hK, by exact_mod_cast hqpos, by omega, by omega, ?_, ?_, ?_, ?_, ?_⟩
  · intro i j hij hj
    have hi : i < K := by omega
    have h1 : y (σ ⟨i, hi⟩) < y (σ ⟨j, hj⟩) := hσ (Fin.mk_lt_mk.mpr hij)
    rw [y_eq_num hden (σ ⟨i, hi⟩), y_eq_num hden (σ ⟨j, hj⟩)] at h1
    simp only [mNum, hi, hj, ↓reduceDIte]
    have := (div_lt_div_iff_of_pos_right hqr).mp h1
    exact_mod_cast this
  · intro j hj
    simp only [mNum, hj, ↓reduceDIte]
    exact Int.odd_iff.mp (hodd _)
  · intro j hj
    simp only [mNum, hj, ↓reduceDIte]
    have h1 := hgt (σ ⟨j, hj⟩)
    rw [y_eq_num hden (σ ⟨j, hj⟩), lt_div_iff₀ hqr] at h1
    have : ((q : ℤ) : ℚ) < ((y (σ ⟨j, hj⟩)).num : ℚ) := by simpa using h1
    exact_mod_cast this
  · intro j hj
    set i : Fin K := σ ⟨j, hj⟩ with hi
    refine ⟨(σ.symm (finRotate K i) : ℕ), e i, (σ.symm _).isLt, he i, ?_⟩
    rw [mNum_symm, mNum]
    simp only [hj, ↓reduceDIte]
    exact hcyc' i
  · intro j hj
    set i : Fin K := (finRotate K).symm (σ ⟨j, hj⟩) with hi
    refine ⟨(σ.symm i : ℕ), e i, (σ.symm _).isLt, he i, ?_⟩
    rw [mNum_symm, mNum]
    simp only [hj, ↓reduceDIte]
    have := hcyc' i
    rw [hi, Equiv.apply_symm_apply] at this
    exact this

/-- The hypotheses of the claim, bundled. -/
structure Data {K : ℕ} (q : ℕ) (y : Fin K → ℚ) (e : Fin K → ℕ)
    (σ : Equiv.Perm (Fin K)) : Prop where
  hK : 2 ≤ K
  hgt : ∀ i, 1 < y i
  he : ∀ i, 1 ≤ e i
  hcyc : ∀ i, 2 ^ e i * y (finRotate K i) = 3 * y i + 1
  hodd : ∀ i, Odd (y i).num
  hq : Nat.Coprime q 6
  hden : ∀ i, (y i).den = q
  hσ : StrictMono (fun j => y (σ j))
  hfl : ∀ j, resVec 6 (gapVec y σ) j ≤ gapVec y σ j

/-- The integer numerator of the rank coordinate `a_j`, scaled by `q`. -/
def alphaI {K : ℕ} (y : Fin K → ℚ) (σ : Equiv.Perm (Fin K)) (q : ℕ) (j : ℕ) : ℤ :=
  if j = 0 then (mNum y σ 0 - 3 * q) / 2 else (mNum y σ j - mNum y σ (j - 1)) / 2 - q

/-- The residue of the rank coordinate `a_j` modulo six. -/
noncomputable def nRes {K : ℕ} (y : Fin K → ℚ) (σ : Equiv.Perm (Fin K)) (j : ℕ) : ℕ :=
  if h : j < K then rho 6 (gapVec y σ ⟨j, h⟩) else 0

namespace Data

variable {K q : ℕ} {y : Fin K → ℚ} {e : Fin K → ℕ} {σ : Equiv.Perm (Fin K)}

lemma core (D : Data q y e σ) : Core K (q : ℤ) (mNum y σ) :=
  core_of_data D.hK D.hgt D.he D.hcyc D.hodd D.hq D.hden D.hσ

lemma qpos (D : Data q y e σ) : 0 < q := by
  have := coprime_two_three D.hq
  omega

lemma yrank (D : Data q y e σ) {j : ℕ} (hj : j < K) :
    y (σ ⟨j, hj⟩) = (mNum y σ j : ℚ) / q := by
  rw [y_eq_num D.hden (σ ⟨j, hj⟩)]
  simp [mNum, hj]

lemma alpha0 (D : Data q y e σ) : 2 * alphaI y σ q 0 = mNum y σ 0 - 3 * q := by
  have h1 := D.core.odd 0 (by have := D.hK; omega)
  have h2 := D.core.hq2
  simp only [alphaI, ↓reduceIte]
  omega

lemma alphaj (D : Data q y e σ) {j : ℕ} (h1 : 1 ≤ j) (hj : j < K) :
    2 * alphaI y σ q j = mNum y σ j - mNum y σ (j - 1) - 2 * q := by
  have h2 := D.core.odd j hj
  have h3 := D.core.odd (j - 1) (by omega)
  have hj0 : j ≠ 0 := by omega
  simp only [alphaI, hj0, ↓reduceIte]
  omega

lemma gap_eq (D : Data q y e σ) {j : ℕ} (hj : j < K) :
    gapVec y σ ⟨j, hj⟩ = (alphaI y σ q j : ℚ) / q := by
  have hqr : (q : ℚ) ≠ 0 := by exact_mod_cast D.qpos.ne'
  by_cases h0 : j = 0
  · subst h0
    have h := D.alpha0
    have h' : (2 : ℚ) * (alphaI y σ q 0 : ℚ) = (mNum y σ 0 : ℚ) - 3 * q := by exact_mod_cast h
    simp only [gapVec, ↓reduceIte]
    rw [D.yrank hj]
    field_simp
    linarith
  · have h := D.alphaj (Nat.one_le_iff_ne_zero.mpr h0) hj
    have h' : (2 : ℚ) * (alphaI y σ q j : ℚ) = (mNum y σ j : ℚ) - (mNum y σ (j - 1) : ℚ) - 2 * q := by
      exact_mod_cast h
    have hj1 : j - 1 < K := by omega
    simp only [gapVec, h0, ↓reduceIte]
    rw [D.yrank hj, D.yrank hj1]
    field_simp
    linarith

lemma res_mod {A q : ℤ} {n d : ℕ} (hd : d ∣ 6) (h : (6 : ℤ) ∣ A - n * q) :
    (d : ℤ) ∣ A - ((n % d : ℕ) : ℤ) * q := by
  have h1 : (d : ℤ) ∣ A - n * q := dvd_trans (Int.natCast_dvd_natCast.mpr hd) h
  have h2 : (n : ℤ) = d * (n / d : ℕ) + (n % d : ℕ) := by
    have := Nat.div_add_mod n d
    exact_mod_cast this.symm
  have h3 : A - ((n % d : ℕ) : ℤ) * q = (A - n * q) + d * ((n / d : ℕ) : ℤ) * q := by
    rw [h2]; ring
  rw [h3]
  exact dvd_add h1 (Dvd.intro (((n / d : ℕ) : ℤ) * q) (by ring))

lemma nRes_spec (D : Data q y e σ) {j : ℕ} (hj : j < K) :
    nRes y σ j < 6 ∧ (6 : ℤ) ∣ alphaI y σ q j - (nRes y σ j : ℕ) * q ∧
      ((nRes y σ j : ℤ) * q ≤ alphaI y σ q j) ∧
      rho 2 (gapVec y σ ⟨j, hj⟩) = nRes y σ j % 2 ∧
      rho 3 (gapVec y σ ⟨j, hj⟩) = nRes y σ j % 3 := by
  have hq := D.qpos
  have hqd : ∀ d, d ∣ 6 → q.Coprime d := fun d hd => Nat.Coprime.coprime_dvd_right hd D.hq
  have hg := D.gap_eq hj
  have hn : nRes y σ j = rho 6 ((alphaI y σ q j : ℚ) / q) := by
    simp only [nRes, hj, ↓reduceDIte, hg]
  obtain ⟨h6, hd6⟩ := rho_lt_dvd (alphaI y σ q j) hq (by norm_num : 0 < 6) (hqd 6 dvd_rfl)
  rw [← hn] at h6 hd6
  refine ⟨h6, hd6, ?_, ?_, ?_⟩
  · have h := D.hfl ⟨j, hj⟩
    simp only [resVec, hg, ← hn] at h
    have hqr : (0 : ℚ) < q := by exact_mod_cast hq
    rw [le_div_iff₀ hqr] at h
    exact_mod_cast h
  · rw [hg]
    exact rho_eq_of hq (by norm_num) (hqd 2 (by norm_num)) (Nat.mod_lt _ (by norm_num))
      (res_mod (by norm_num) hd6)
  · rw [hg]
    exact rho_eq_of hq (by norm_num) (hqd 3 (by norm_num)) (Nat.mod_lt _ (by norm_num))
      (res_mod (by norm_num) hd6)

end Data

/-! ### The partial sums of the rank vector -/

lemma sum_filter_le {K : ℕ} (f : Fin K → ℚ) (j : Fin K) :
    ∑ k ∈ Finset.univ.filter (fun k => k ≤ j), f k =
      ∑ k ∈ Finset.range ((j : ℕ) + 1), (if h : k < K then f ⟨k, h⟩ else 0) := by
  have h1 : ∑ k ∈ Finset.univ.filter (fun k => k ≤ j), f k =
      ∑ k : Fin K, if (k : ℕ) ≤ (j : ℕ) then
        (if h : (k : ℕ) < K then f ⟨k, h⟩ else 0) else 0 := by
    rw [Finset.sum_filter]
    refine Finset.sum_congr rfl (fun k _ => ?_)
    have hkK := k.isLt
    by_cases hk : k ≤ j
    · have hk' : (k : ℕ) ≤ j := hk
      simp [hk, hk', hkK]
    · have hk' : ¬ (k : ℕ) ≤ j := hk
      simp [hk, hk']
  rw [h1, Fin.sum_univ_eq_sum_range
    (fun n => if n ≤ (j : ℕ) then (if h : n < K then f ⟨n, h⟩ else 0) else 0) K,
    ← Finset.sum_filter]
  refine Finset.sum_congr ?_ (fun _ _ => rfl)
  ext n
  have := j.isLt
  simp only [Finset.mem_filter, Finset.mem_range]
  omega

lemma partial_sum_gapVec {K : ℕ} (y : Fin K → ℚ) (σ : Equiv.Perm (Fin K)) :
    ∀ t (ht : t < K), ∑ k ∈ Finset.range (t + 1),
      (if h : k < K then gapVec y σ ⟨k, h⟩ else 0) = (y (σ ⟨t, ht⟩) - 3) / 2 - t := by
  intro t
  induction t with
  | zero =>
    intro ht
    simp [gapVec, ht]
  | succ t ih =>
    intro ht
    rw [Finset.sum_range_succ, ih (by omega)]
    simp only [ht, ↓reduceDIte, gapVec, Nat.succ_ne_zero, ↓reduceIte, Nat.add_sub_cancel]
    push_cast
    ring

lemma rankSum_gapVec {K : ℕ} (y : Fin K → ℚ) (σ : Equiv.Perm (Fin K)) (i : Fin K) :
    rankSum σ (gapVec y σ) i = (y i - (3 + 2 * ((σ.symm i : Fin K) : ℕ))) / 2 := by
  unfold rankSum
  rw [sum_filter_le, partial_sum_gapVec y σ _ (σ.symm i).isLt]
  simp
  ring

/-- `h0 = 3 + 2 j` as an integer vector indexed by cycle positions. -/
def h0Z {K : ℕ} (σ : Equiv.Perm (Fin K)) (i : Fin K) : ℤ :=
  3 + 2 * ((σ.symm i : Fin K) : ℕ)

lemma two_mul_Bmap_gapVec {K : ℕ} {y : Fin K → ℚ} {e : Fin K → ℕ} (σ : Equiv.Perm (Fin K))
    (hcyc : ∀ i, 2 ^ e i * y (finRotate K i) = 3 * y i + 1) (i : Fin K) :
    2 * Bmap e σ (gapVec y σ) i = 1 - ((cycMap e (h0Z σ) i : ℤ) : ℚ) := by
  have := hcyc i
  simp only [Bmap, cycMap, rankSum_gapVec, h0Z]
  push_cast
  linear_combination this

namespace Data

variable {K q : ℕ} {y : Fin K → ℚ} {e : Fin K → ℕ} {σ : Equiv.Perm (Fin K)}

lemma rho_mod (D : Data q y e σ) {p : ℕ} (hp : p = 2 ∨ p = 3) {j : ℕ} (hj : j < K) :
    rho p (gapVec y σ ⟨j, hj⟩) = nRes y σ j % p := by
  rcases hp with rfl | rfl
  · exact (D.nRes_spec hj).2.2.2.1
  · exact (D.nRes_spec hj).2.2.2.2

lemma quot_formula (D : Data q y e σ) {p : ℕ} (hp : p = 2 ∨ p = 3) {j : ℕ} (hj : j < K) :
    quotVec p (gapVec y σ) ⟨j, hj⟩ =
      ((alphaI y σ q j - ((nRes y σ j : ℤ) % p) * q : ℤ) : ℚ) / (p * q) := by
  have hqr : (q : ℚ) ≠ 0 := by exact_mod_cast D.qpos.ne'
  have hpr : (p : ℚ) ≠ 0 := by rcases hp with rfl | rfl <;> norm_num
  have hc : ((nRes y σ j % p : ℕ) : ℚ) = (((nRes y σ j : ℤ) % p : ℤ) : ℚ) := by
    rw [← Int.natCast_mod, Int.cast_natCast]
  unfold quotVec resVec
  rw [D.rho_mod hp hj, D.gap_eq hj, hc]
  push_cast
  field_simp

lemma indep (D : Data q y e σ) :
    LinearIndependent ℝ
      ![fun i => ((Bmap e σ (quotVec 2 (gapVec y σ)) i : ℚ) : ℝ),
        fun i => ((Bmap e σ (quotVec 3 (gapVec y σ)) i : ℚ) : ℝ)] := by
  rw [LinearIndependent.pair_iff]
  intro s t hst
  have hqr : (q : ℝ) ≠ 0 := by exact_mod_cast D.qpos.ne'
  set w : Fin K → ℝ := fun k => s * ((quotVec 2 (gapVec y σ) k : ℚ) : ℝ) +
    t * ((quotVec 3 (gapVec y σ) k : ℚ) : ℝ) with hw
  have hB : ∀ i, Bmap e σ w i = 0 := by
    intro i
    have h1 := Bmap_lin (R := ℝ) e σ (fun k => ((quotVec 2 (gapVec y σ) k : ℚ) : ℝ))
      (fun k => ((quotVec 3 (gapVec y σ) k : ℚ) : ℝ)) s t i
    have h2 := Bmap_map (Rat.castHom ℝ) e σ (quotVec 2 (gapVec y σ)) i
    have h3 := Bmap_map (Rat.castHom ℝ) e σ (quotVec 3 (gapVec y σ)) i
    have h4 := congr_fun hst i
    simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply] at h4
    simp only [Rat.coe_castHom] at h2 h3
    rw [hw]
    rw [h1, ← h2, ← h3]
    exact h4
  have hz := Bmap_eq_zero D.hK e D.he σ w hB
  by_contra hne
  have hp : s / (2 * q) ≠ 0 ∨ t / (3 * q) ≠ 0 := by
    by_cases hs : s = 0
    · right
      have ht : t ≠ 0 := fun ht => hne ⟨hs, ht⟩
      exact div_ne_zero ht (by positivity)
    · left
      exact div_ne_zero hs (by positivity)
  refine dependence D.core (α := alphaI y σ q) (n := nRes y σ) D.alpha0
    (fun j h1 hj => D.alphaj h1 hj) (fun j hj => (D.nRes_spec hj).1)
    (fun j hj => Int.emod_eq_zero_of_dvd (D.nRes_spec hj).2.1)
    (fun j hj => (D.nRes_spec hj).2.2.1) hp ?_
  intro j hj
  have h := hz ⟨j, hj⟩
  simp only [hw] at h
  rw [D.quot_formula (Or.inl rfl) hj, D.quot_formula (Or.inr rfl) hj] at h
  push_cast at h ⊢
  field_simp at h ⊢
  linarith

end Data

namespace Data

variable {K q : ℕ} {y : Fin K → ℚ} {e : Fin K → ℕ} {σ : Equiv.Perm (Fin K)}

lemma quot_int (D : Data q y e σ) {p : ℕ} (hp : p = 2 ∨ p = 3) {j : ℕ} (hj : j < K) :
    ∃ s : ℤ, quotVec p (gapVec y σ) ⟨j, hj⟩ = (s : ℚ) / q := by
  have hqr : (q : ℚ) ≠ 0 := by exact_mod_cast D.qpos.ne'
  have hpr : (p : ℚ) ≠ 0 := by rcases hp with rfl | rfl <;> norm_num
  have hd : p ∣ 6 := by rcases hp with rfl | rfl <;> norm_num
  obtain ⟨s, hs⟩ := res_mod hd (D.nRes_spec hj).2.1
  refine ⟨s, ?_⟩
  rw [D.quot_formula hp hj]
  rw [Int.natCast_mod] at hs
  rw [hs]
  push_cast
  field_simp

lemma F_int (D : Data q y e σ) {p : ℕ} (hp : p = 2 ∨ p = 3) (i : Fin K) :
    ∃ z : ℤ, Bmap e σ (quotVec p (gapVec y σ)) i = z := by
  have hq := D.qpos
  have hqr : (q : ℚ) ≠ 0 := by exact_mod_cast hq.ne'
  have hpr : (p : ℚ) ≠ 0 := by rcases hp with rfl | rfl <;> norm_num
  choose s hs using fun k : Fin K => D.quot_int hp k.isLt
  have hv : quotVec p (gapVec y σ) =
      fun k => (1 / (q : ℚ)) * ((s k : ℤ) : ℚ) + 0 * ((s k : ℤ) : ℚ) := by
    funext k
    have := hs k
    simp only [Fin.eta] at this
    rw [this]
    field_simp
    ring
  have h1 : Bmap e σ (quotVec p (gapVec y σ)) i =
      1 / (q : ℚ) * ((Bmap e σ s i : ℤ) : ℚ) := by
    rw [hv, Bmap_lin]
    have := Bmap_map (Int.castRingHom ℚ) e σ s i
    simp only [eq_intCast] at this
    rw [this]
    ring
  have hres : Bmap e σ (resVec p (gapVec y σ)) i =
      ((Bmap e σ (fun k => (rho p (gapVec y σ k) : ℤ)) i : ℤ) : ℚ) := by
    have := Bmap_map (Int.castRingHom ℚ) e σ (fun k => (rho p (gapVec y σ k) : ℤ)) i
    simp only [eq_intCast] at this
    rw [this]
    rfl
  have ha : Bmap e σ (gapVec y σ) i =
      p * Bmap e σ (quotVec p (gapVec y σ)) i + 1 * Bmap e σ (resVec p (gapVec y σ)) i := by
    rw [← Bmap_lin]
    congr 1
    funext k
    unfold quotVec
    field_simp
    ring
  have h2 := two_mul_Bmap_gapVec σ D.hcyc i
  have hcop : Nat.Coprime q (2 * p) := by
    have h2' : Nat.Coprime q 2 := Nat.Coprime.coprime_dvd_right (by norm_num) D.hq
    have h3' : Nat.Coprime q p := by
      rcases hp with rfl | rfl
      · exact h2'
      · exact Nat.Coprime.coprime_dvd_right (by norm_num) D.hq
    exact Nat.Coprime.mul_right h2' h3'
  obtain ⟨u, v, huv⟩ := (Nat.isCoprime_iff_coprime.mpr hcop : IsCoprime (q : ℤ) ((2 * p : ℕ) : ℤ))
  refine ⟨u * Bmap e σ s i + v * (1 - cycMap e (h0Z σ) i -
    2 * Bmap e σ (fun k => (rho p (gapVec y σ k) : ℤ)) i), ?_⟩
  have huv' : (u : ℚ) * q + v * (2 * p) = 1 := by exact_mod_cast huv
  push_cast
  rw [hres] at ha
  have e1 : Bmap e σ (quotVec p (gapVec y σ)) i * q = ((Bmap e σ s i : ℤ) : ℚ) := by
    rw [h1]; field_simp
  have e2 : Bmap e σ (quotVec p (gapVec y σ)) i * (2 * p) =
      1 - ((cycMap e (h0Z σ) i : ℤ) : ℚ) -
        2 * ((Bmap e σ (fun k => (rho p (gapVec y σ k) : ℤ)) i : ℤ) : ℚ) := by
    linear_combination h2 - 2 * ha
  have e3 : Bmap e σ (quotVec p (gapVec y σ)) i =
      Bmap e σ (quotVec p (gapVec y σ)) i * (u * q + v * (2 * p)) := by
    rw [huv']; ring
  rw [e3]
  linear_combination (u : ℚ) * e1 + (v : ℚ) * e2

end Data

lemma gram_pos {K : ℕ} (F G : Fin K → ℚ) (hF : ∀ i, ∃ z : ℤ, F i = z)
    (hG : ∀ i, ∃ z : ℤ, G i = z)
    (hind : LinearIndependent ℝ ![fun i => ((F i : ℚ) : ℝ), fun i => ((G i : ℚ) : ℝ)]) :
    ∃ n : ℤ, 0 < n ∧ gram F G = n := by
  choose k hk using hF
  choose l hl using hG
  have hgram : gram F G = (((∑ i, k i ^ 2) * (∑ i, l i ^ 2) - (∑ i, k i * l i) ^ 2 : ℤ) : ℚ) := by
    simp only [gram, hk, hl]
    push_cast
    rfl
  have lag : 2 * gram F G = ∑ i, ∑ j, (F i * G j - F j * G i) ^ 2 := by
    have h1 : ∑ i, ∑ j, (F i * G j - F j * G i) ^ 2 =
        ∑ i, ∑ j, (F i ^ 2 * G j ^ 2) + ∑ i, ∑ j, (F j ^ 2 * G i ^ 2) -
          2 * ∑ i, ∑ j, (F i * G i) * (F j * G j) := by
      simp only [Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
      refine Finset.sum_congr rfl (fun i _ => Finset.sum_congr rfl (fun j _ => ?_))
      ring
    rw [h1, Finset.sum_comm (f := fun i j => F j ^ 2 * G i ^ 2)]
    simp only [gram, ← Finset.sum_mul_sum, pow_two]
    ring
  have hnn : 0 ≤ gram F G := by
    have : 0 ≤ ∑ i, ∑ j, (F i * G j - F j * G i) ^ 2 :=
      Finset.sum_nonneg (fun i _ => Finset.sum_nonneg (fun j _ => sq_nonneg _))
    linarith
  have hne : gram F G ≠ 0 := by
    intro h0
    rw [h0] at lag
    have hz : ∀ i j, F i * G j - F j * G i = 0 := by
      intro i j
      have h1 := (Finset.sum_eq_zero_iff_of_nonneg
        (fun i _ => Finset.sum_nonneg (fun j _ => sq_nonneg (F i * G j - F j * G i)))).mp
        (by linarith) i (Finset.mem_univ _)
      have h2 := (Finset.sum_eq_zero_iff_of_nonneg
        (fun j _ => sq_nonneg (F i * G j - F j * G i))).mp h1 j (Finset.mem_univ _)
      exact pow_eq_zero_iff (by norm_num) |>.mp h2
    rw [LinearIndependent.pair_iff] at hind
    by_cases hF0 : ∀ i, F i = 0
    · have := hind 1 0 (by funext i; simp [hF0])
      norm_num at this
    · push Not at hF0
      obtain ⟨i0, hi0⟩ := hF0
      have := hind (-(G i0 : ℝ)) (F i0 : ℝ) (by
        funext j
        have h := hz i0 j
        have h' : (F i0 : ℝ) * G j - F j * G i0 = 0 := by exact_mod_cast h
        simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply]
        simp
        linarith)
      have h2 : (F i0 : ℝ) = 0 := this.2
      exact hi0 (by exact_mod_cast h2)
  have hpos : 0 < gram F G := lt_of_le_of_ne hnn (Ne.symm hne)
  refine ⟨(∑ i, k i ^ 2) * (∑ i, l i ^ 2) - (∑ i, k i * l i) ^ 2, ?_, hgram⟩
  rw [hgram] at hpos
  exact_mod_cast hpos

theorem claim : statement := by
  intro K q y e σ hK _hinj hgt he hcyc hodd hq hden hσ hfl
  have D : Data q y e σ := ⟨hK, hgt, he, hcyc, hodd, hq, hden, hσ, hfl⟩
  have I := D.indep
  exact ⟨I, gram_pos _ _ (D.F_int (Or.inl rfl)) (D.F_int (Or.inr rfl)) I⟩

end Collatz.L2602
