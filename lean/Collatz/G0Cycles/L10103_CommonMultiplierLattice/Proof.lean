/-
Collatz/G0Cycles/L10103_CommonMultiplierLattice/Proof.lean -- proof of
claim L10103.

Wiki claim: wiki/theory/g0_cycles/shifted_gcd/L10103_common_multiplier_lattice
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Periodic extrema: a periodic integer sequence attains its minimum and
  maximum, and a value taken somewhere is taken at every later start
  (`exists_max_periodic`, `exists_min_periodic`, `exists_shift_eq`).
* Lattice: with `Z i = D u_i - N_0` and `D = Q - P` the rows become
  `Q Z_(i+1) = P Z_i + D S c_(j_i)`; composing all `h` rows gives
  `S ∣ (Q^h - P^h) Z_i` (`row_iterate`), and `Q^h - P^h` is coprime to
  `S = 2^a 3^b` (`isCoprime_diff`), so `S ∣ Z_i` (`lattice_core`).
* Plateau: with `z_i = Z_i / S` the rows give `z_i = c_(j_i) + Q m_i`
  and `z_(i+1) = c_(j_i) + P m_i`; an entering and an exiting row at
  the maximum of `z` force `C ≥ P + Q`, so `z` is constant (`plateau`),
  hence `m = 0`, and the intercepts and the coordinates are constant
  (`claim`).
-/
import Collatz.G0Cycles.L10103_CommonMultiplierLattice.Statement

namespace Collatz.L10103

theorem periodic_eq_mod {α : Type} {f : ℕ → α} {h : ℕ} (hf : Function.Periodic f h)
    (i : ℕ) : f i = f (i % h) := by
  rw [← hf.map_mod_nat i]

theorem exists_max_periodic {f : ℕ → ℤ} {h : ℕ} (hh : 0 < h)
    (hf : Function.Periodic f h) : ∃ a, ∀ i, f i ≤ f a := by
  obtain ⟨a, -, ha⟩ := Finset.exists_max_image (Finset.range h) f
    ⟨0, Finset.mem_range.2 hh⟩
  refine ⟨a, fun i => ?_⟩
  rw [periodic_eq_mod hf i]
  exact ha _ (Finset.mem_range.2 (Nat.mod_lt _ hh))

theorem exists_min_periodic {f : ℕ → ℤ} {h : ℕ} (hh : 0 < h)
    (hf : Function.Periodic f h) : ∃ a, ∀ i, f a ≤ f i := by
  obtain ⟨a, -, ha⟩ := Finset.exists_min_image (Finset.range h) f
    ⟨0, Finset.mem_range.2 hh⟩
  refine ⟨a, fun i => ?_⟩
  rw [periodic_eq_mod hf i]
  exact ha _ (Finset.mem_range.2 (Nat.mod_lt _ hh))

theorem exists_shift_eq {α : Type} {f : ℕ → α} {h : ℕ} (hh : 0 < h)
    (hf : Function.Periodic f h) (a j : ℕ) : ∃ n, f (a + n) = f j := by
  refine ⟨j + h * a - a, ?_⟩
  have : a ≤ h * a := Nat.le_mul_of_pos_left a hh
  have e : a + (j + h * a - a) = j + h * a := by omega
  rw [e]
  have := (hf.nat_mul a) j
  rwa [mul_comm] at this

/-! ### The abstract core -/

theorem row_iterate {P Q D S : ℤ} {Z c : ℕ → ℤ}
    (row : ∀ i, Q * Z (i + 1) = P * Z i + D * S * c i) (i n : ℕ) :
    ∃ w : ℤ, Q ^ n * Z (i + n) = P ^ n * Z i + S * w := by
  induction n with
  | zero => exact ⟨0, by simp⟩
  | succ n ih =>
    obtain ⟨w, hw⟩ := ih
    refine ⟨P * w + Q ^ n * D * c (i + n), ?_⟩
    have := row (i + n)
    calc Q ^ (n + 1) * Z (i + (n + 1))
        = Q ^ n * (Q * Z (i + n + 1)) := by ring_nf
      _ = Q ^ n * (P * Z (i + n) + D * S * c (i + n)) := by rw [this]
      _ = P * (Q ^ n * Z (i + n)) + S * (Q ^ n * D * c (i + n)) := by ring
      _ = P ^ (n + 1) * Z i + S * (P * w + Q ^ n * D * c (i + n)) := by rw [hw]; ring

theorem isCoprime_diff {T B h : ℕ} (hT : 0 < T) (hB : 0 < B) (hh : 0 < h) (a b : ℕ) :
    IsCoprime (((2 : ℤ) ^ B) ^ h - ((3 : ℤ) ^ T) ^ h) (2 ^ a * 3 ^ b) := by
  have h2 : IsCoprime (((2 : ℤ) ^ B) ^ h - ((3 : ℤ) ^ T) ^ h) 2 := by
    have hodd : Odd (((2 : ℤ) ^ B) ^ h - ((3 : ℤ) ^ T) ^ h) := by
      apply Even.sub_odd
      · exact ((even_two.pow_of_ne_zero hB.ne').pow_of_ne_zero hh.ne')
      · exact ((by decide : Odd (3 : ℤ)).pow.pow)
    obtain ⟨k, hk⟩ := hodd
    exact ⟨1, -k, by rw [hk]; ring⟩
  have h3 : IsCoprime (((2 : ℤ) ^ B) ^ h - ((3 : ℤ) ^ T) ^ h) 3 := by
    have hp : Prime (3 : ℤ) := Int.prime_three
    rw [isCoprime_comm, Prime.coprime_iff_not_dvd hp]
    intro hd
    have h3Q : (3 : ℤ) ∣ ((3 : ℤ) ^ T) ^ h := by
      exact dvd_pow (dvd_pow_self 3 hT.ne') hh.ne'
    have : (3 : ℤ) ∣ ((2 : ℤ) ^ B) ^ h := by
      have := dvd_add hd h3Q
      simpa using this
    have h32 : (3 : ℤ) ∣ 2 := hp.dvd_of_dvd_pow (hp.dvd_of_dvd_pow this)
    omega
  exact (h2.pow_right).mul_right (h3.pow_right)

theorem plateau {P Q D C : ℤ} {h : ℕ} {z c : ℕ → ℤ} (hh : 0 < h)
    (hD : D = Q - P) (hP : 0 < P) (hPQ : P < Q) (hz : Function.Periodic z h)
    (hc0 : ∀ i, 0 ≤ c i) (hcC : ∀ i, c i ≤ C) (hCPQ : C < P + Q)
    (hm : ∀ i, ∃ m : ℤ, z i = c i + Q * m ∧ z (i + 1) = c i + P * m) :
    ∃ z0, (∀ i, z i = z0) ∧ ∀ i, c i = z0 := by
  have hDpos : 0 < D := by omega
  by_cases hconst : ∀ i, z i = z 0
  · refine ⟨z 0, hconst, fun i => ?_⟩
    obtain ⟨m, h1, h2⟩ := hm i
    have e : z (i + 1) = z i := by rw [hconst, hconst i]
    have : D * m = 0 := by rw [hD]; linarith
    have hm0 : m = 0 := by
      rcases mul_eq_zero.1 this with h | h
      · omega
      · exact h
    rw [← hconst i, h1, hm0]; ring
  · exfalso
    obtain ⟨a, ha⟩ := exists_max_periodic hh hz
    have hlt : ∃ b, z b < z a := by
      by_contra hno
      apply hconst
      intro i
      have h1 : ∀ k, z k = z a := fun k =>
        le_antisymm (ha k) (not_lt.1 (fun hk => hno ⟨k, hk⟩))
      rw [h1 i, h1 0]
    obtain ⟨b, hb⟩ := hlt
    -- an exiting row: the sequence is at its maximum and then drops
    have hexit : ∃ i, z i = z a ∧ z (i + 1) < z a := by
      have hex : ∃ n, z (a + n) < z a := by
        obtain ⟨n, hn⟩ := exists_shift_eq hh hz a b
        exact ⟨n, by rw [hn]; exact hb⟩
      obtain ⟨n, hn⟩ : ∃ n, z (a + n + 1) < z a ∧ z (a + n) = z a := by
        have hspec := Nat.find_spec hex
        have hne : Nat.find hex ≠ 0 := by
          intro h0
          rw [h0] at hspec
          simp at hspec
        obtain ⟨n, hn⟩ := Nat.exists_eq_succ_of_ne_zero hne
        have hmin := Nat.find_min hex (show n < Nat.find hex by omega)
        refine ⟨n, ?_, le_antisymm (ha _) (not_lt.1 hmin)⟩
        rw [hn] at hspec
        exact hspec
      exact ⟨a + n, hn.2, hn.1⟩
    -- an entering row: the sequence climbs to its maximum
    have hent : ∃ i, z i < z a ∧ z (i + 1) = z a := by
      have hex : ∃ n, z (b + n) = z a := exists_shift_eq hh hz b a
      obtain ⟨n, hn⟩ : ∃ n, z (b + n) < z a ∧ z (b + n + 1) = z a := by
        have hspec := Nat.find_spec hex
        have hne : Nat.find hex ≠ 0 := by
          intro h0
          rw [h0] at hspec
          simp at hspec
          omega
        obtain ⟨n, hn⟩ := Nat.exists_eq_succ_of_ne_zero hne
        have hmin := Nat.find_min hex (show n < Nat.find hex by omega)
        refine ⟨n, lt_of_le_of_ne (ha _) hmin, ?_⟩
        rw [hn] at hspec
        exact hspec
      exact ⟨b + n, hn.1, hn.2⟩
    obtain ⟨i1, hi1, hi1'⟩ := hexit
    obtain ⟨i2, hi2, hi2'⟩ := hent
    obtain ⟨m1, e1, f1⟩ := hm i1
    obtain ⟨m2, e2, f2⟩ := hm i2
    -- exiting row: `m1 ≥ 1`, so the intercept is at most `z a - Q`
    have hm1 : 1 ≤ m1 := by
      by_contra hneg
      have : m1 ≤ 0 := by omega
      nlinarith
    have hm2 : m2 ≤ -1 := by
      by_contra hneg
      have : 0 ≤ m2 := by omega
      nlinarith
    have hQ1 : Q ≤ z a := by nlinarith [hc0 i1]
    have hP2 : z a + P ≤ c i2 := by nlinarith
    have := hcC i2
    omega

theorem lattice_core {P Q D S C : ℤ} {h : ℕ} {Z c : ℕ → ℤ} (hh : 0 < h)
    (hD : D = Q - P) (hP : 0 < P) (hPQ : P < Q) (hS : 0 < S)
    (hZ : Function.Periodic Z h)
    (hc0 : ∀ i, 0 ≤ c i) (hcC : ∀ i, c i ≤ C) (hCPQ : C < P + Q)
    (hcop : IsCoprime (Q ^ h - P ^ h) S) (hPQc : IsCoprime P Q)
    (row : ∀ i, Q * Z (i + 1) = P * Z i + D * S * c i) :
    ∃ z0, (∀ i, Z i = S * z0) ∧ ∀ i, c i = z0 := by
  -- the lattice: `S` divides every coordinate
  have hdiv : ∀ i, S ∣ Z i := by
    intro i
    obtain ⟨w, hw⟩ := row_iterate (P := P) (Q := Q) (D := D) (S := S) (c := c) row i h
    rw [hZ i] at hw
    have : S ∣ (Q ^ h - P ^ h) * Z i := ⟨w, by linarith⟩
    exact hcop.symm.dvd_of_dvd_mul_left this
  have hzS : ∀ i, Z i = S * (Z i / S) := fun i => (Int.mul_ediv_cancel' (hdiv i)).symm
  set z : ℕ → ℤ := fun i => Z i / S with hzdef
  have hzp : Function.Periodic z h := fun i => by simp only [hzdef]; rw [hZ i]
  have hzrow : ∀ i, Q * z (i + 1) = P * z i + D * c i := by
    intro i
    have h1 := row i
    rw [hzS (i + 1), hzS i] at h1
    have h2 : S * (Q * z (i + 1) - (P * z i + D * c i)) = 0 := by
      simp only [hzdef] at *
      linarith
    rcases mul_eq_zero.1 h2 with h3 | h3
    · omega
    · linarith
  have hm : ∀ i, ∃ m : ℤ, z i = c i + Q * m ∧ z (i + 1) = c i + P * m := by
    intro i
    have h1 := hzrow i
    have h2 : Q ∣ P * (z i - c i) := ⟨z (i + 1) - c i, by rw [hD] at h1; linarith⟩
    obtain ⟨m, hm⟩ := hPQc.symm.dvd_of_dvd_mul_left h2
    refine ⟨m, by linarith, ?_⟩
    have : z (i + 1) - c i = P * m := by
      have hQ : Q ≠ 0 := by omega
      refine mul_left_cancel₀ hQ ?_
      rw [hD] at h1
      linear_combination h1 + P * hm
    linarith
  have hC : ∀ i, c i ≤ C := hcC
  obtain ⟨z0, hz0e, hce⟩ := plateau hh hD hP hPQ hzp hc0 hC hCPQ hm
  refine ⟨z0, fun i => ?_, hce⟩
  have := hz0e i
  simp only [hzdef] at this
  rw [hzS i, this]

theorem claim : statement := by
  intro T B hT hB hlt P Q hP hQ r N hdist N0 g S C hmin hg hS hC hCPQ h hh u j hu hj hrow
  have hP0 : 0 < P := by rw [hP]; positivity
  have hPQ : P < Q := by rw [hP, hQ]; exact_mod_cast hlt
  have hS0 : 0 < S := by rw [hS]; positivity
  -- `S` divides every normalized intercept difference
  have hSg : S ∣ g := by
    have h2 : (2 : ℤ) ^ padicValInt 2 g ∣ g := by
      simpa using padicValInt_dvd (p := 2) g
    have h3 : (3 : ℤ) ^ padicValInt 3 g ∣ g := by
      simpa using padicValInt_dvd (p := 3) g
    have hc : IsCoprime ((2 : ℤ) ^ padicValInt 2 g) (3 ^ padicValInt 3 g) :=
      (show IsCoprime (2 : ℤ) 3 from ⟨-1, 1, by norm_num⟩).pow
    rw [hS]
    exact hc.mul_dvd h2 h3
  have hSN : ∀ i, N (j i) - N0 = S * ((N (j i) - N0) / S) := fun i =>
    (Int.mul_ediv_cancel' (hSg.trans (hg ▸ Finset.gcd_dvd (Finset.mem_univ (j i))))).symm
  have hN0 : ∀ i, 0 ≤ N (j i) - N0 := fun i => by
    have := hmin.2 ⟨j i, rfl⟩
    omega
  set c : ℕ → ℤ := fun i => (N (j i) - N0) / S with hcdef
  have hc0 : ∀ i, 0 ≤ c i := fun i => by
    have := hN0 i
    rw [hSN i] at this
    exact nonneg_of_mul_nonneg_right this hS0
  have hcC : ∀ i, c i ≤ C := fun i => hC.2 ⟨j i, rfl⟩
  have hcp : Function.Periodic c h := fun i => by simp only [hcdef]; rw [hj i]
  obtain ⟨D, hD⟩ : ∃ D, D = Q - P := ⟨_, rfl⟩
  have hDpos : 0 < D := by omega
  set Z : ℕ → ℤ := fun i => D * u i - N0 with hZdef
  have hZp : Function.Periodic Z h := fun i => by simp only [hZdef]; rw [hu i]
  have hZrow : ∀ i, Q * Z (i + 1) = P * Z i + D * S * c i := by
    intro i
    have h1 := hrow i
    have h2 := hSN i
    simp only [hZdef, hcdef] at *
    linear_combination D * h1 + D * h2 + N0 * hD
  have hcop : IsCoprime (Q ^ h - P ^ h) S := by
    rw [hP, hQ, hS]
    exact isCoprime_diff hT hB hh _ _
  have hPQc : IsCoprime P Q := by
    rw [hP, hQ]
    exact (show IsCoprime (3 : ℤ) 2 from ⟨1, -1, by norm_num⟩).pow
  obtain ⟨z0, hZe, hce⟩ := lattice_core hh hD hP0 hPQ hS0 hZp hc0 hcC hCPQ hcop hPQc hZrow
  have hNc : ∀ i, N (j i) = N0 + S * z0 := fun i => by
    have := hSN i
    have e : (N (j i) - N0) / S = z0 := hce i
    rw [e] at this
    linarith
  have huc : ∀ i, u i = u 0 := fun i => by
    have h1 := hZe i
    have h2 := hZe 0
    simp only [hZdef] at h1 h2
    exact mul_left_cancel₀ hDpos.ne' (by linarith)
  refine ⟨huc, fun i => by rw [hNc i, hNc 0], ?_⟩
  rintro ⟨i, i', hne⟩
  exact hne (by rw [hNc i, hNc i'])

end Collatz.L10103
