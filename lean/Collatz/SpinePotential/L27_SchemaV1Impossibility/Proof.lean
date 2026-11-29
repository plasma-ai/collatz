/-
Collatz/SpinePotential/L27_SchemaV1Impossibility/Proof.lean -- proof of
claim L27 (schema v1 impossibility).

Wiki claim: wiki/theory/spine_potential/L27_schema_v1_impossibility (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Trailing ones as divisibility: `t(n) >= m` iff `2^m ∣ n + 1`
  (`dvd_succ_of_trailingOnes`, `trailingOnes_ge_of_dvd`), and
  `2^k ∣ x + 1` pins `x mod 2^k` to `2^k - 1` (`mod_of_dvd_succ`).
* The mechanism (D1)-(D3): on `4 ∣ x + 1` the Syracuse step has
  valuation 1 and `2 Syr(x) = 3x + 1` (`step_four`); iterating, the
  chain `2^j (Syr^j(n) + 1) = 3^j (n + 1)` with the divisibility
  dropping by one per block (`chain`).
* Part (i): the chain gives `Syr^L(n) > n`, and both endpoints are
  `-1 mod 2^tau`, so the gauge factors agree (`pointwiseIncrease_proof`);
  the witnesses `2^m (N + 2) - 1` inhabit every class `-1 mod 2^d`
  (`trailingOnesInhabit_proof`).
* Part (ii): above the maximal class depth, `2^(D+1) - 1` lies in a class
  whose determined window is all ones (L26's window bridge), so
  `s = L`, both gauge residues are `-1 mod 2^tau`, and (C4)'s
  coefficient is `gamma * (q 2^L - 3^L) < 0` (`noCertificate_proof`).
-/
import Collatz.SpinePotential.L27_SchemaV1Impossibility.Statement
import Collatz.SpinePotential.L26_SchemaV1Reduction.Proof

namespace Collatz.L27

/-! ### Trailing ones as divisibility -/

theorem dvd_succ_of_trailingOnes :
    ∀ m n : ℕ, m ≤ trailingOnes n → 2 ^ m ∣ n + 1 := by
  intro m
  induction m with
  | zero => intro n _; simp
  | succ m ih =>
    intro n h
    rw [trailingOnes] at h
    split_ifs at h with h1
    · obtain ⟨c, hc⟩ := ih (n / 2) (by omega)
      refine ⟨c, ?_⟩
      have h2 : n + 1 = 2 * (n / 2 + 1) := by omega
      rw [h2, hc, pow_succ]
      ring
    · omega

theorem trailingOnes_ge_of_dvd :
    ∀ m n : ℕ, 2 ^ m ∣ n + 1 → m ≤ trailingOnes n := by
  intro m
  induction m with
  | zero => intro n _; omega
  | succ m ih =>
    intro n h
    have h2 : 2 ∣ n + 1 := dvd_trans (dvd_pow_self 2 (by omega)) h
    have h1 : n % 2 = 1 := by omega
    obtain ⟨c, hc⟩ := h
    have hd : 2 ^ m ∣ n / 2 + 1 := by
      refine ⟨c, ?_⟩
      have h3 : 2 * (n / 2 + 1) = 2 * (2 ^ m * c) := by
        have : n + 1 = 2 * (n / 2 + 1) := by omega
        rw [← this, hc, pow_succ]
        ring
      exact Nat.eq_of_mul_eq_mul_left (by norm_num) h3
    have := ih (n / 2) hd
    rw [trailingOnes]
    split_ifs
    omega

theorem mod_of_dvd_succ {k x : ℕ} (h : 2 ^ k ∣ x + 1) :
    x % 2 ^ k = 2 ^ k - 1 := by
  obtain ⟨c, hc⟩ := h
  have h2k : 1 ≤ 2 ^ k := Nat.one_le_two_pow
  cases c with
  | zero => simp at hc
  | succ c' =>
    have hx : x = (2 ^ k - 1) + 2 ^ k * c' := by
      rw [Nat.mul_succ] at hc
      omega
    rw [hx, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt (by omega)]

/-! ### The mechanism (D1)-(D3) -/

/-- (D2) on a window step: `4 ∣ x + 1` makes the block valuation `1`
and `Syr(x) = (3x + 1)/2`. -/
theorem step_four {x : ℕ} (h : 4 ∣ x + 1) :
    2 * syracuse x = 3 * x + 1 ∧ padicValNat 2 (3 * x + 1) = 1 := by
  obtain ⟨k, hk⟩ := h
  have hk1 : 1 ≤ k := by
    rcases Nat.eq_zero_or_pos k with h0 | h0
    · omega
    · exact h0
  have h3 : 3 * x + 1 = 2 ^ 1 * (6 * k - 1) := by omega
  have hw : Odd (6 * k - 1) := ⟨3 * k - 1, by omega⟩
  refine ⟨?_, ?_⟩
  · show 2 * oddPart (3 * x + 1) = 3 * x + 1
    rw [h3, oddPart_two_pow_mul hw]
    ring
  · rw [h3, L26.padicValNat_two_pow_mul_odd hw]

/-- (D3): along `Syr^j(n)` with `2^m ∣ n + 1` and `j + 1 ≤ m`, the
divisibility drops by one per block and the affine relation
`2^j (Syr^j(n) + 1) = 3^j (n + 1)` holds. -/
theorem chain {n m : ℕ} (h : 2 ^ m ∣ n + 1) :
    ∀ j, j + 1 ≤ m →
      2 ^ (m - j) ∣ syracuse^[j] n + 1 ∧
        2 ^ j * (syracuse^[j] n + 1) = 3 ^ j * (n + 1) := by
  intro j
  induction j with
  | zero => intro _; simpa using h
  | succ j ih =>
    intro hj
    obtain ⟨h1, h2⟩ := ih (by omega)
    have h4 : 4 ∣ syracuse^[j] n + 1 :=
      dvd_trans (by
        have : (4 : ℕ) = 2 ^ 2 := by norm_num
        rw [this]
        exact pow_dvd_pow 2 (by omega)) h1
    obtain ⟨hs, -⟩ := step_four h4
    rw [Function.iterate_succ_apply']
    have hs2 : 2 * (syracuse (syracuse^[j] n) + 1) =
        3 * (syracuse^[j] n + 1) := by omega
    refine ⟨?_, ?_⟩
    · obtain ⟨c, hc⟩ := h1
      have he : m - j = (m - (j + 1)) + 1 := by omega
      rw [he] at hc
      refine ⟨3 * c, ?_⟩
      apply Nat.eq_of_mul_eq_mul_left (by norm_num : 0 < 2)
      rw [hs2, hc, pow_succ]
      ring
    · calc 2 ^ (j + 1) * (syracuse (syracuse^[j] n) + 1)
          = 2 ^ j * (2 * (syracuse (syracuse^[j] n) + 1)) := by ring
        _ = 2 ^ j * (3 * (syracuse^[j] n + 1)) := by rw [hs2]
        _ = 3 * (2 ^ j * (syracuse^[j] n + 1)) := by ring
        _ = 3 ^ (j + 1) * (n + 1) := by rw [h2]; ring

/-! ### Part (i) -/

theorem pointwiseIncrease_proof : pointwiseIncrease := by
  intro alpha tau gamma ha hg L n hL hn ht
  have hdvd : 2 ^ (L + max tau 1) ∣ n + 1 :=
    dvd_succ_of_trailingOnes _ _ ht
  obtain ⟨hd1, hd2⟩ := chain hdvd L (by omega)
  have hlt : n < syracuse^[L] n := by
    by_contra hcon
    have hle : syracuse^[L] n + 1 ≤ n + 1 := by omega
    have h32 : 2 ^ L < 3 ^ L := Nat.pow_lt_pow_left (by norm_num) (by omega)
    have h1 : 2 ^ L * (syracuse^[L] n + 1) ≤ 2 ^ L * (n + 1) :=
      Nat.mul_le_mul_left _ hle
    have h2 : 2 ^ L * (n + 1) < 3 ^ L * (n + 1) :=
      Nat.mul_lt_mul_of_pos_right h32 (by omega)
    omega
  have hmodn : n % 2 ^ tau = 2 ^ tau - 1 :=
    mod_of_dvd_succ (dvd_trans (pow_dvd_pow 2 (by omega)) hdvd)
  have hmody : syracuse^[L] n % 2 ^ tau = 2 ^ tau - 1 :=
    mod_of_dvd_succ (dvd_trans (pow_dvd_pow 2 (by omega)) hd1)
  have hpos : (0 : ℝ) < (gamma (n % 2 ^ tau) : ℝ) := by
    exact_mod_cast hg.1 _ (L26.mem_tableDomain_mod hn)
  unfold potential
  rw [hmody, ← hmodn]
  exact mul_lt_mul_of_pos_right
    (Real.rpow_lt_rpow (Nat.cast_nonneg n) (by exact_mod_cast hlt) ha) hpos

theorem trailingOnesInhabit_proof : trailingOnesInhabit := by
  intro tau d L N hL
  set m := max d (L + max tau 1) with hm
  have h2m : 1 ≤ 2 ^ m := Nat.one_le_two_pow
  have hge : N + 2 ≤ 2 ^ m * (N + 2) := Nat.le_mul_of_pos_left _ h2m
  have hn1 : (2 ^ m * (N + 2) - 1) + 1 = 2 ^ m * (N + 2) := by omega
  have hdvd : ∀ k, k ≤ m → 2 ^ k ∣ (2 ^ m * (N + 2) - 1) + 1 := by
    intro k hk
    rw [hn1]
    exact dvd_mul_of_dvd_left (pow_dvd_pow 2 hk) _
  refine ⟨2 ^ m * (N + 2) - 1, by omega, ?_, ?_, ?_⟩
  · have h2 : 2 ∣ (2 ^ m * (N + 2) - 1) + 1 := by
      have := hdvd 1 (by omega)
      simpa using this
    omega
  · exact mod_of_dvd_succ (hdvd d (le_max_left _ _))
  · exact trailingOnes_ge_of_dvd _ _ (hdvd _ (le_max_right _ _))

/-! ### Part (ii) -/

theorem exists_depth_bound (classes : List (ℕ × ℕ × ℕ)) :
    ∃ D : ℕ, ∀ c ∈ classes, c.2.1 < D := by
  induction classes with
  | nil => exact ⟨0, by simp⟩
  | cons c cs ih =>
    obtain ⟨D, hD⟩ := ih
    refine ⟨max (c.2.1 + 1) D, ?_⟩
    intro c' hc'
    rcases List.mem_cons.mp hc' with h | h
    · subst h; exact lt_of_lt_of_le (Nat.lt_succ_self _) (le_max_left _ _)
    · exact lt_of_lt_of_le (hD c' h) (le_max_right _ _)

theorem noCertificate_proof : noCertificate := by
  rintro ⟨tau, gamma, q, classes, hg, hq, hcl, hC1, hC2, hC3, hC4⟩
  obtain ⟨D, hD⟩ := exists_depth_bound classes
  set D1 := D + 1 with hD1
  have h2D : 1 ≤ 2 ^ D1 := Nat.one_le_two_pow
  have hn0 : (2 ^ D1 - 1) + 1 = 2 ^ D1 := by omega
  set n0 := 2 ^ D1 - 1 with hn0def
  have hdvd0 : ∀ k, k ≤ D1 → 2 ^ k ∣ n0 + 1 := by
    intro k hk
    rw [hn0]
    exact pow_dvd_pow 2 hk
  have hodd : n0 % 2 = 1 := by
    have h2 : 2 ∣ n0 + 1 := by simpa using hdvd0 1 (by omega)
    omega
  have hoddN : Odd n0 := Nat.odd_iff.mpr hodd
  obtain ⟨⟨r, d, L⟩, ⟨hcmem, hcmod⟩, -⟩ := hC1 n0 hodd
  dsimp only at hcmod
  have hdD : d < D1 := lt_of_lt_of_le (hD _ hcmem) (Nat.le_succ _)
  obtain ⟨hdet, hs⟩ := hC2 r d L hcmem
  obtain ⟨ht1, ht2⟩ := hC3 r d L hcmem
  have hK := hC4 r d L hcmem
  obtain ⟨-, -, hL1⟩ := hcl r d L hcmem
  have hval := L26.window_valuation hcmod hoddN hdet
  -- every block valuation is at least 1, so L ≤ s ≤ d - 1
  have hge1 : ∀ i, i < L → 1 ≤ L26.winV r d i := by
    intro i hi
    rw [← hval i hi]
    have hy : (syracuse^[i] n0) % 2 = 1 :=
      Nat.odd_iff.mp (L26.syracuse_iterate_odd hoddN i)
    exact one_le_padicValNat_of_dvd (by omega) (by omega)
  have hLs : L ≤ L26.winS r d L := by
    calc L = ∑ _i ∈ Finset.range L, 1 := by simp
      _ ≤ ∑ i ∈ Finset.range L, L26.winV r d i :=
          Finset.sum_le_sum fun i hi => hge1 i (Finset.mem_range.mp hi)
  have hLd : L + 1 ≤ d := by omega
  obtain ⟨hc1, hc2⟩ := chain (hdvd0 D1 le_rfl) L (by omega)
  -- the window is all ones
  have hv1 : ∀ i, i < L → L26.winV r d i = 1 := by
    intro i hi
    rw [← hval i hi]
    obtain ⟨-, hv⟩ := step_four (x := syracuse^[i] n0)
      (dvd_trans (by
        have : (4 : ℕ) = 2 ^ 2 := by norm_num
        rw [this]
        exact pow_dvd_pow 2 (by omega))
        (chain (hdvd0 D1 le_rfl) i (by omega)).1)
    exact hv
  have hsL : L26.winS r d L = L := by
    unfold L26.winS
    rw [Finset.sum_congr rfl fun i hi => hv1 i (Finset.mem_range.mp hi)]
    simp
  -- the gauge residues are both -1 mod 2^tau
  have hstart : r % 2 ^ tau = 2 ^ tau - 1 := by
    rw [← hcmod, Nat.mod_mod_of_dvd _ (pow_dvd_pow 2 ht1)]
    exact mod_of_dvd_succ (hdvd0 tau (by omega))
  have hbridge := L26.window_bridge hcmod hoddN hdet L le_rfl
  have hDL : L26.winD r d L = d - L := by rw [L26.winD_eq, hsL]
  have hend : L26.winR r d L % 2 ^ tau = 2 ^ tau - 1 := by
    rw [← hbridge, hDL, Nat.mod_mod_of_dvd _ (pow_dvd_pow 2 (by omega))]
    exact mod_of_dvd_succ
      (dvd_trans (pow_dvd_pow 2 (by omega)) hc1)
  have hgpos : (0 : ℚ) < gamma (2 ^ tau - 1) := by
    have := hg.1 (n0 % 2 ^ tau) (L26.mem_tableDomain_mod hodd)
    rwa [mod_of_dvd_succ (hdvd0 tau (by omega))] at this
  unfold L26.Kcoef L26.gStart L26.gEnd at hK
  rw [hstart, hend, hsL] at hK
  have h23 : (2 : ℚ) ^ L ≤ 3 ^ L :=
    pow_le_pow_left₀ (by norm_num) (by norm_num) L
  have h2pos : (0 : ℚ) < 2 ^ L := by positivity
  have hq1 := hq.2
  nlinarith [mul_pos hgpos h2pos, mul_pos hgpos (sub_pos.mpr hq1),
    mul_le_mul_of_nonneg_left h23 hgpos.le, mul_pos (mul_pos hgpos h2pos) (sub_pos.mpr hq1)]

/-! ### The claim -/

theorem claim : statement :=
  ⟨pointwiseIncrease_proof, trailingOnesInhabit_proof, noCertificate_proof⟩

end Collatz.L27
