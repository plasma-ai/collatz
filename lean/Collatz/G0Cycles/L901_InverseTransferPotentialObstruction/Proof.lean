/-
Collatz/G0Cycles/L901_InverseTransferPotentialObstruction/Proof.lean -- proof
of claim L901.

Wiki claim: wiki/theory/g0_cycles/L901_inverse_transfer_potential_obstruction
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Bookkeeping: `potential_pos` (every factor of `V` is positive, the
  pole factor at least one), `exists_cMin` and `exists_cMax` (the
  residue coefficients are bounded on both sides), `term_le` (a single
  admissible term of `P_p V(n)` is at most `λ V(n)`) and
  `transfer_summable` (a finite bound makes the real term sequence
  summable).
* Valuations: `val_add_of_dvd` is the unequal-valuation rule
  `v_3(N + q) = v_3(q)` once `3^m | N` with `v_3(q) < m`, and
  `val_near_minus_one` its form at arguments close to `-1`;
  `le_val_of_dvd` gives `v_3(N) >= m`, and `le_val_approx` gives
  `v_3(n + 2^(-k)) >= l` when `3^l | 2^k n + 1`.
* Large exponents force `s < sigma` (`s_lt_sigma`): at `n = 1` every
  even `a >= 2` is admissible, and if `b 2^s >= 1` the terms
  `3p b^(a-1) V(R_a(1))` stay above a positive constant, contradicting
  summability.
* A pole at `-1` is impossible (`no_minus_one`): `exists_fresh` picks
  `k >= 1` with `rho = -2^(-k)` not in the list, `exists_odd_approx`
  (Euler's theorem) gives positive odd `n` with `3^l | 2^k n + 1`; then
  every input valuation `v_3(n - rho_j)` is the constant
  `v_3(rho - rho_j)` (`val_add_of_dvd`), while the child
  `R_(k+1)(n)` has `v_3(R + 1) >= l - 1`, so the single term with
  `a = k + 1` forces `3^(tau (l-1))` to stay bounded.
* Without `-1`, positive approximants impose the threshold
  (`threshold_le`): at `n = 6 M 3^m - 1`, `R_1(n) = 4 M 3^m - 1` has the
  same residue and the same pole factor, so the `a = 1` term gives
  `3p (2/3)^s <= λ`, and `s < sigma` makes it strict.
* `threshold_identity` and `exponent_gap` (through `beta_sub_alpha`
  and `pStar_mem`) are the logarithm identities of the comparison
  section; `obstruction_holds` combines the three obstruction lemmas,
  and `claim` assembles the three parts.
-/
import Collatz.G0Cycles.L901_InverseTransferPotentialObstruction.Statement

namespace Collatz.L901

open scoped ENNReal

/-! ### Bookkeeping for the potential and the operator -/

/-- Every value of `V` is positive: `(n+1)^s > 0`, `c_(n mod M) > 0`, and
the pole factor is at least one. -/
theorem potential_pos {M : ℕ} (hM : 1 ≤ M) {c : ℕ → ℝ} (hc : ∀ r < M, 0 < c r)
    (s : ℝ) {J : ℕ} (ρ : Fin J → ℚ) {d : Fin J → ℝ} (hd : ∀ j, 0 < d j)
    (τ : Fin J → ℝ) (n : ℕ) : 0 < potential M c s ρ d τ n := by
  unfold potential
  have h1 : 0 < ((n : ℝ) + 1) ^ s := Real.rpow_pos_of_pos (by positivity) s
  have h2 : 0 < c (n % M) := hc _ (Nat.mod_lt n (by omega))
  have h3 : 0 ≤ ∑ j, d j * (3 : ℝ) ^ (τ j * (padicValRat 3 ((n : ℚ) - ρ j) : ℝ)) :=
    Finset.sum_nonneg fun j _ => mul_nonneg (hd j).le (Real.rpow_nonneg (by norm_num) _)
  positivity

/-- A positive lower bound `c_min` for the residue coefficients. -/
theorem exists_cMin {M : ℕ} (hM : 1 ≤ M) {c : ℕ → ℝ} (hc : ∀ r < M, 0 < c r) :
    ∃ cm : ℝ, 0 < cm ∧ ∀ n : ℕ, cm ≤ c (n % M) := by
  have hne : (Finset.range M).Nonempty := ⟨0, Finset.mem_range.2 (by omega)⟩
  refine ⟨(Finset.range M).inf' hne c, ?_, fun n => ?_⟩
  · rw [Finset.lt_inf'_iff]
    exact fun r hr => hc r (Finset.mem_range.1 hr)
  · exact Finset.inf'_le c (Finset.mem_range.2 (Nat.mod_lt n (by omega)))

/-- An upper bound `c_max` for the residue coefficients. -/
theorem exists_cMax {M : ℕ} (hM : 1 ≤ M) {c : ℕ → ℝ} (hc : ∀ r < M, 0 < c r) :
    ∃ cM : ℝ, ∀ n : ℕ, c (n % M) ≤ cM :=
  ⟨∑ r ∈ Finset.range M, c r, fun n =>
    Finset.single_le_sum (fun r hr => (hc r (Finset.mem_range.1 hr)).le)
      (Finset.mem_range.2 (Nat.mod_lt n (by omega)))⟩

/-- The real terms of `P_p V(n)`. -/
noncomputable def term (p : ℝ) (V : ℕ → ℝ) (n a : ℕ) : ℝ :=
  if 1 ≤ a ∧ 3 ∣ 2 ^ a * n - 1 then 3 * p * (1 - p) ^ (a - 1) * V ((2 ^ a * n - 1) / 3)
  else 0

/-- The real terms are nonnegative. -/
theorem term_nonneg {p : ℝ} (hp0 : 0 < p) (hp1 : p < 1) {V : ℕ → ℝ} (hV : ∀ n, 0 < V n)
    (n a : ℕ) : 0 ≤ term p V n a := by
  unfold term
  have hb : 0 < 1 - p := by linarith
  split_ifs
  · have := hV ((2 ^ a * n - 1) / 3)
    positivity
  · exact le_rfl

/-- `P_p V(n)` is the `[0, ∞]` sum of its real terms. -/
theorem transfer_eq (p : ℝ) (V : ℕ → ℝ) (n : ℕ) :
    transfer p V n = ∑' a : ℕ, ENNReal.ofReal (term p V n a) := by
  unfold transfer term
  congr 1
  funext a
  split_ifs <;> simp

/-- A single admissible term of `P_p V(n)` is at most `λ V(n)`. -/
theorem term_le {p : ℝ} {V : ℕ → ℝ} (hV : ∀ n, 0 < V n)
    {lam : ℝ} (hlam : 0 < lam) {n : ℕ}
    (h : transfer p V n ≤ ENNReal.ofReal (lam * V n)) {a : ℕ} (ha : 1 ≤ a)
    (h3 : 3 ∣ 2 ^ a * n - 1) :
    3 * p * (1 - p) ^ (a - 1) * V ((2 ^ a * n - 1) / 3) ≤ lam * V n := by
  have hle : ENNReal.ofReal (term p V n a) ≤ ENNReal.ofReal (lam * V n) := by
    rw [transfer_eq] at h
    exact (ENNReal.le_tsum a).trans h
  have hlv : 0 ≤ lam * V n := (mul_pos hlam (hV n)).le
  have := (ENNReal.ofReal_le_ofReal_iff hlv).1 hle
  simpa only [term, ha, h3, and_self, ↓reduceIte] using this

/-- A finite bound on `P_p V(n)` makes its real terms summable. -/
theorem transfer_summable {p : ℝ} (hp0 : 0 < p) (hp1 : p < 1) {V : ℕ → ℝ}
    (hV : ∀ n, 0 < V n) {lam : ℝ} {n : ℕ}
    (h : transfer p V n ≤ ENNReal.ofReal (lam * V n)) : Summable (term p V n) := by
  rw [transfer_eq] at h
  have hne : ∑' a : ℕ, ENNReal.ofReal (term p V n a) ≠ ∞ :=
    ne_top_of_le_ne_top ENNReal.ofReal_ne_top h
  have := ENNReal.summable_toReal hne
  simpa [ENNReal.toReal_ofReal (term_nonneg hp0 hp1 hV n _)] using this

/-! ### Valuations -/

/-- The unequal-valuation rule: if `3^m | N` and `v_3(q) < m`, then
`v_3(N + q) = v_3(q)`. -/
theorem val_add_of_dvd {q : ℚ} (hq : q ≠ 0) {N m : ℕ} (hN : N ≠ 0) (hdvd : 3 ^ m ∣ N)
    (hlt : padicValRat 3 q < m) (hne : (N : ℚ) + q ≠ 0) :
    padicValRat 3 ((N : ℚ) + q) = padicValRat 3 q := by
  rw [add_comm] at hne ⊢
  refine padicValRat.add_eq_of_lt hne hq (by exact_mod_cast hN) ?_
  rw [padicValRat.of_nat]
  have := (padicValNat_dvd_iff_le hN).1 hdvd
  omega

/-- `v_3(N) >= m` when `3^m | N` and `N ≠ 0`. -/
theorem le_val_of_dvd {N m : ℕ} (hN : N ≠ 0) (hdvd : 3 ^ m ∣ N) :
    (m : ℤ) ≤ padicValRat 3 (N : ℚ) := by
  rw [padicValRat.of_nat]
  exact_mod_cast (padicValNat_dvd_iff_le hN).1 hdvd

/-! ### Large exponents force `s < sigma` -/

/-- Every even `a ≥ 2` is admissible at `n = 1`: `3 | 4^(k+1) - 1`. -/
theorem three_dvd_even (k : ℕ) : 3 ∣ 2 ^ (2 * k + 2) * 1 - 1 := by
  have h := Nat.sub_dvd_pow_sub_pow 4 1 (k + 1)
  rw [one_pow] at h
  have h4 : (2 : ℕ) ^ (2 * k + 2) = 4 ^ (k + 1) := by
    rw [show 2 * k + 2 = 2 * (k + 1) by ring, pow_mul]
    norm_num
  rw [mul_one, h4]
  exact h

/-- "Large exponents force s below sigma": at `n = 1` the terms with even
`a` stay above a positive constant unless `b 2^s < 1`. -/
theorem s_lt_sigma {p : ℝ} (hp0 : 0 < p) (hp1 : p < 1) {M : ℕ} (hM : 1 ≤ M)
    {c : ℕ → ℝ} (hc : ∀ r < M, 0 < c r) (s : ℝ) {J : ℕ} (ρ : Fin J → ℚ)
    {d : Fin J → ℝ} (hd : ∀ j, 0 < d j) (τ : Fin J → ℝ) {lam : ℝ}
    (h1 : transfer p (potential M c s ρ d τ) 1 ≤
      ENNReal.ofReal (lam * potential M c s ρ d τ 1)) :
    s < sigma p := by
  by_contra hs
  push Not at hs
  set b := 1 - p with hb_def
  have hb0 : 0 < b := by linarith
  have hb1 : b < 1 := by linarith
  have hσ : 0 < sigma p := by
    unfold sigma
    have := Real.logb_neg (b := 2) (by norm_num) hb0 hb1
    linarith
  have hs0 : 0 ≤ s := by linarith
  have h2σ : (2 : ℝ) ^ sigma p = b⁻¹ := by
    unfold sigma
    rw [Real.rpow_neg (by norm_num), Real.rpow_logb (by norm_num) (by norm_num) hb0]
  have hb2 : 1 ≤ b * 2 ^ s := by
    have := Real.rpow_le_rpow_of_exponent_le (x := 2) (by norm_num) hs
    rw [h2σ] at this
    calc (1 : ℝ) = b * b⁻¹ := (mul_inv_cancel₀ hb0.ne').symm
      _ ≤ b * 2 ^ s := mul_le_mul_of_nonneg_left this hb0.le
  obtain ⟨cm, hcm, hcmle⟩ := exists_cMin hM hc
  have hV := potential_pos hM hc s ρ hd τ
  have hsum := transfer_summable hp0 hp1 hV h1
  set ε := 3 * p * cm * ((2 : ℝ) ^ s / 3 ^ s) with hε_def
  have hε : 0 < ε := by
    have : 0 < (2 : ℝ) ^ s := Real.rpow_pos_of_pos (by norm_num) s
    have : 0 < (3 : ℝ) ^ s := Real.rpow_pos_of_pos (by norm_num) s
    positivity
  obtain ⟨N, hN⟩ := Filter.eventually_atTop.1
    (hsum.tendsto_atTop_zero.eventually (gt_mem_nhds hε))
  have hlt := hN (2 * N + 2) (by omega)
  apply absurd hlt
  push Not
  -- the term with `a = 2N + 2`
  set a := 2 * N + 2 with ha_def
  set R := (2 ^ a * 1 - 1) / 3 with hR_def
  have h3 : 3 ∣ 2 ^ a * 1 - 1 := three_dvd_even N
  have hterm : term p (potential M c s ρ d τ) 1 a =
      3 * p * b ^ (a - 1) * potential M c s ρ d τ R := by
    simp only [term, show 1 ≤ a by omega, h3, and_self, ↓reduceIte]
    rfl
  rw [hterm]
  -- `3 R + 1 = 2^a`
  have hR3 : 3 * R + 1 = 2 ^ a := by
    have hpos : 1 ≤ 2 ^ a * 1 := by
      rw [mul_one]
      exact Nat.one_le_two_pow
    have := Nat.div_mul_cancel h3
    rw [← hR_def] at this
    omega
  have hRr : (2 : ℝ) ^ a / 3 ≤ (R : ℝ) + 1 := by
    have : (3 : ℝ) * R + 1 = 2 ^ a := by exact_mod_cast hR3
    rw [div_le_iff₀ (by norm_num)]
    linarith
  -- `V(R) ≥ c_min (R+1)^s`
  have hVR : cm * ((R : ℝ) + 1) ^ s ≤ potential M c s ρ d τ R := by
    unfold potential
    have hpole : 0 ≤ ∑ j, d j * (3 : ℝ) ^ (τ j * (padicValRat 3 ((R : ℚ) - ρ j) : ℝ)) :=
      Finset.sum_nonneg fun j _ => mul_nonneg (hd j).le (Real.rpow_nonneg (by norm_num) _)
    have hRs : 0 < ((R : ℝ) + 1) ^ s := Real.rpow_pos_of_pos (by positivity) s
    have hcR := hcmle R
    have hc1 : cm ≤ c (R % M) * (1 + ∑ j, d j * (3 : ℝ) ^ (τ j *
        (padicValRat 3 ((R : ℚ) - ρ j) : ℝ))) := by
      nlinarith [mul_nonneg (hcm.le.trans hcR) hpole]
    nlinarith [mul_le_mul_of_nonneg_left hc1 hRs.le]
  -- `(R+1)^s ≥ (2^s)^a / 3^s`
  have hpow : ((2 : ℝ) ^ s) ^ a / 3 ^ s ≤ ((R : ℝ) + 1) ^ s := by
    have := Real.rpow_le_rpow (by positivity) hRr hs0
    rw [Real.div_rpow (by positivity) (by norm_num)] at this
    rwa [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num), mul_comm,
      Real.rpow_mul (by norm_num), Real.rpow_natCast] at this
  have hba : b ^ (a - 1) * ((2 : ℝ) ^ s) ^ a = (b * 2 ^ s) ^ (a - 1) * 2 ^ s := by
    rw [mul_pow, show a = (a - 1) + 1 by omega, pow_succ]
    simp only [Nat.add_sub_cancel]
    ring
  have hge1 : 1 ≤ (b * 2 ^ s) ^ (a - 1) := one_le_pow₀ hb2
  have h2s : 0 < (2 : ℝ) ^ s := Real.rpow_pos_of_pos (by norm_num) s
  have h3s : 0 < (3 : ℝ) ^ s := Real.rpow_pos_of_pos (by norm_num) s
  have hbpos : 0 < b ^ (a - 1) := pow_pos hb0 _
  calc ε = 3 * p * cm * (1 * 2 ^ s / 3 ^ s) := by rw [hε_def, one_mul]
    _ ≤ 3 * p * cm * ((b * 2 ^ s) ^ (a - 1) * 2 ^ s / 3 ^ s) := by
        gcongr
    _ = 3 * p * b ^ (a - 1) * (cm * (((2 : ℝ) ^ s) ^ a / 3 ^ s)) := by
        rw [← hba]
        ring
    _ ≤ 3 * p * b ^ (a - 1) * (cm * ((R : ℝ) + 1) ^ s) := by
        gcongr
    _ ≤ 3 * p * b ^ (a - 1) * potential M c s ρ d τ R := by
        gcongr

/-! ### Without `-1`, positive approximants impose the threshold -/

/-- Near `-1`: if `3^m | x + 1` and `v_3(-1 - q) < m`, then
`v_3(x - q) = v_3(-1 - q)`. -/
theorem val_near_minus_one {q : ℚ} (hq : q ≠ -1) {x m : ℕ} (hx : (x : ℚ) ≠ q)
    (hdvd : 3 ^ m ∣ x + 1) (hlt : padicValRat 3 (-1 - q) < m) :
    padicValRat 3 ((x : ℚ) - q) = padicValRat 3 (-1 - q) := by
  have e : (x : ℚ) - q = ((x + 1 : ℕ) : ℚ) + (-1 - q) := by
    push_cast
    ring
  have hq' : -1 - q ≠ 0 := fun h => hq (by linarith)
  rw [e]
  exact val_add_of_dvd hq' (by omega) hdvd hlt (by rw [← e]; exact sub_ne_zero.2 hx)

/-- "If -1 is absent, positive approximants impose the threshold": the
`a = 1` term at `n = 6 M 3^m - 1` gives `3p (2/3)^s ≤ λ`. -/
theorem threshold_le {p : ℝ} {M : ℕ} (hM : 1 ≤ M)
    {c : ℕ → ℝ} (hc : ∀ r < M, 0 < c r) (s : ℝ) {J : ℕ} (ρ : Fin J → ℚ)
    (hodd : ∀ j, ∀ m : ℕ, Odd m → ρ j ≠ m) (hno : ∀ j, ρ j ≠ -1)
    {d : Fin J → ℝ} (hd : ∀ j, 0 < d j) (τ : Fin J → ℝ) {lam : ℝ} (hlam : 0 < lam)
    (hP : ∀ n : ℕ, Odd n →
      transfer p (potential M c s ρ d τ) n ≤
        ENNReal.ofReal (lam * potential M c s ρ d τ n)) :
    3 * p * (2 / 3 : ℝ) ^ s ≤ lam := by
  have hV := potential_pos hM hc s ρ hd τ
  set m := Finset.univ.sup (fun j => (padicValRat 3 (-1 - ρ j)).toNat) + 1 with hm_def
  have hval : ∀ j, padicValRat 3 (-1 - ρ j) < m := by
    intro j
    have h1 := Finset.le_sup (f := fun j => (padicValRat 3 (-1 - ρ j)).toNat)
      (Finset.mem_univ j)
    have h2 := Int.self_le_toNat (padicValRat 3 (-1 - ρ j))
    omega
  set X := M * 3 ^ m with hX_def
  have hX : 1 ≤ X := Nat.mul_pos (by omega) (by positivity)
  set n := 6 * X - 1 with hn_def
  set R := 4 * X - 1 with hR_def
  have hn_odd : Odd n := ⟨3 * X - 1, by omega⟩
  have hR_odd : Odd R := ⟨2 * X - 1, by omega⟩
  have h3 : 3 ∣ 2 ^ 1 * n - 1 := ⟨4 * X - 1, by rw [pow_one]; omega⟩
  have hR : (2 ^ 1 * n - 1) / 3 = R := by
    rw [pow_one]
    omega
  have key := term_le hV hlam (hP n hn_odd) (le_refl 1) h3
  rw [hR, Nat.sub_self, pow_zero, mul_one] at key
  -- the residues and the pole factors agree at `n` and `R`
  have hR1 : R + 1 = 4 * X := by omega
  have hn1 : n + 1 = 6 * X := by omega
  have hmod : R % M = n % M := by
    have h1 : R + 1 ≡ 0 [MOD M] :=
      Nat.modEq_zero_iff_dvd.2 ⟨4 * 3 ^ m, by rw [hR1, hX_def]; ring⟩
    have h2 : n + 1 ≡ 0 [MOD M] :=
      Nat.modEq_zero_iff_dvd.2 ⟨6 * 3 ^ m, by rw [hn1, hX_def]; ring⟩
    exact Nat.ModEq.add_right_cancel' 1 (h1.trans h2.symm)
  have hpole : ∀ j, padicValRat 3 ((R : ℚ) - ρ j) = padicValRat 3 ((n : ℚ) - ρ j) := by
    intro j
    rw [val_near_minus_one (hno j) (fun h => hodd j R hR_odd h.symm)
        ⟨4 * M, by rw [hR1, hX_def]; ring⟩ (hval j),
      val_near_minus_one (hno j) (fun h => hodd j n hn_odd h.symm)
        ⟨6 * M, by rw [hn1, hX_def]; ring⟩ (hval j)]
  have hcast : (R : ℝ) + 1 = 2 / 3 * ((n : ℝ) + 1) := by
    have e1 : (R : ℝ) + 1 = 4 * X := by exact_mod_cast hR1
    have e2 : (n : ℝ) + 1 = 6 * X := by exact_mod_cast hn1
    rw [e1, e2]
    ring
  have hratio : potential M c s ρ d τ R = (2 / 3 : ℝ) ^ s * potential M c s ρ d τ n := by
    unfold potential
    rw [hmod, hcast, Real.mul_rpow (by norm_num) (by positivity)]
    simp_rw [hpole]
    ring
  rw [hratio] at key
  have hVn := hV n
  have : 3 * p * (2 / 3 : ℝ) ^ s * potential M c s ρ d τ n ≤
      lam * potential M c s ρ d τ n := by
    linarith
  exact le_of_mul_le_mul_right this hVn

/-! ### A pole at `-1` cannot be repaired by finitely many poles -/

/-- Some `k ≥ 1` has `-1/2^k` outside the finite list: its denominator
`2^k` exceeds every listed denominator. -/
theorem exists_fresh {J : ℕ} (ρ : Fin J → ℚ) :
    ∃ k : ℕ, 1 ≤ k ∧ ∀ j, ρ j ≠ -((2 ^ k : ℕ) : ℚ)⁻¹ := by
  refine ⟨(∑ j, (ρ j).den) + 1, by omega, fun j hj => ?_⟩
  have hden : (ρ j).den = 2 ^ ((∑ j, (ρ j).den) + 1) := by
    rw [hj, Rat.neg_den, Rat.inv_natCast_den]
    simp
  have hle : (ρ j).den ≤ ∑ j, (ρ j).den :=
    Finset.single_le_sum (f := fun j => (ρ j).den) (fun _ _ => Nat.zero_le _)
      (Finset.mem_univ j)
  have hlt := Nat.lt_two_pow_self (n := (∑ j, (ρ j).den) + 1)
  omega

/-- Positive odd `n` with `3^l | 2^k n + 1`: with `N = 3^l` and
`2^(k phi(N)) ≡ 1 (mod N)` (Euler), `n = 2^(k(phi(N)-1)) (2N-1) + N`. -/
theorem exists_odd_approx {k l : ℕ} (hk : 1 ≤ k) (hl : 1 ≤ l) :
    ∃ n : ℕ, Odd n ∧ 3 ^ l ∣ 2 ^ k * n + 1 := by
  set N := 3 ^ l with hN_def
  have hN1 : 1 ≤ N := Nat.one_le_pow _ _ (by norm_num)
  have hφ : 2 ≤ Nat.totient N := by
    rw [hN_def, Nat.totient_prime_pow Nat.prime_three hl]
    have := Nat.one_le_pow (l - 1) 3 (by norm_num)
    omega
  obtain ⟨f, hf⟩ : ∃ f, Nat.totient N = f + 1 := ⟨Nat.totient N - 1, by omega⟩
  set E := 2 ^ (k * f) with hE_def
  refine ⟨E * (2 * N - 1) + N, ?_, ?_⟩
  · have hE : Even E := (Nat.even_pow.2 ⟨even_two, by
      have : 1 ≤ k * f := Nat.mul_pos (by omega) (by omega)
      omega⟩)
    have hNo : Odd N := Odd.pow (by decide)
    exact Even.add_odd (hE.mul_right _) hNo
  · have hcop : Nat.Coprime 2 N := Nat.Coprime.pow_right l (by norm_num)
    have hA : 2 ^ (k * Nat.totient N) ≡ 1 [MOD N] := by
      rw [mul_comm, pow_mul]
      simpa using (Nat.ModEq.pow_totient hcop).pow k
    obtain ⟨t, ht⟩ := (Nat.modEq_iff_dvd' Nat.one_le_two_pow).1 hA.symm
    have h2E : 2 ^ k * E = 2 ^ (k * Nat.totient N) := by
      rw [hE_def, ← pow_add, hf]
      ring_nf
    have hApos : 1 ≤ 2 ^ (k * Nat.totient N) := Nat.one_le_two_pow
    refine ⟨t * (2 * N - 1) + 2 + 2 ^ k, ?_⟩
    zify [hApos, (by omega : 1 ≤ 2 * N)] at ht h2E ⊢
    linear_combination (2 * (N : ℤ) - 1) * h2E + (2 * (N : ℤ) - 1) * ht

/-- `v_3(n - (-1/2^k)) ≥ l` when `3^l | 2^k n + 1`. -/
theorem le_val_approx {k n l : ℕ} (hdvd : 3 ^ l ∣ 2 ^ k * n + 1) :
    (l : ℤ) ≤ padicValRat 3 ((n : ℚ) - -((2 ^ k : ℕ) : ℚ)⁻¹) := by
  have h2k : ((2 ^ k : ℕ) : ℚ) ≠ 0 := by positivity
  have e : (n : ℚ) - -((2 ^ k : ℕ) : ℚ)⁻¹ = ((2 ^ k * n + 1 : ℕ) : ℚ) / ((2 ^ k : ℕ) : ℚ) := by
    field_simp
    push_cast
    ring
  have hv2 : padicValNat 3 (2 ^ k) = 0 := padicValNat.eq_zero_of_not_dvd fun h => by
    have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three h
    omega
  rw [e, padicValRat.div (by positivity) h2k, padicValRat.of_nat (n := 2 ^ k * n + 1),
    padicValRat.of_nat (n := 2 ^ k), hv2, Nat.cast_zero, sub_zero]
  exact_mod_cast (padicValNat_dvd_iff_le (by omega : 2 ^ k * n + 1 ≠ 0)).1 hdvd

/-- "A pole at -1 cannot be repaired by finitely many poles": with
`rho = -2^(-k)` outside the list, the single term with `a = k + 1` at the
approximants of `rho` forces `3^(tau m)` to stay bounded. -/
theorem no_minus_one {p : ℝ} (hp0 : 0 < p) (hp1 : p < 1) {M : ℕ} (hM : 1 ≤ M)
    {c : ℕ → ℝ} (hc : ∀ r < M, 0 < c r) (s : ℝ) {J : ℕ} (ρ : Fin J → ℚ)
    (hodd : ∀ j, ∀ m : ℕ, Odd m → ρ j ≠ m)
    {d τ : Fin J → ℝ} (hd : ∀ j, 0 < d j) (hτ : ∀ j, 0 < τ j) {lam : ℝ} (hlam : 0 < lam)
    (hP : ∀ n : ℕ, Odd n →
      transfer p (potential M c s ρ d τ) n ≤
        ENNReal.ofReal (lam * potential M c s ρ d τ n)) :
    ∀ j, ρ j ≠ -1 := by
  intro j0 hj0
  have hV := potential_pos hM hc s ρ hd τ
  obtain ⟨k, hk, hfresh⟩ := exists_fresh ρ
  set ρ' : ℚ := -((2 ^ k : ℕ) : ℚ)⁻¹ with hρ'_def
  set b := 1 - p with hb_def
  have hb0 : 0 < b := by linarith
  set T := Finset.univ.sup (fun j => (padicValRat 3 (ρ' - ρ j)).toNat) with hT_def
  have hTval : ∀ j, padicValRat 3 (ρ' - ρ j) ≤ T := by
    intro j
    have h1 := Finset.le_sup (f := fun j => (padicValRat 3 (ρ' - ρ j)).toNat)
      (Finset.mem_univ j)
    have h2 := Int.self_le_toNat (padicValRat 3 (ρ' - ρ j))
    omega
  obtain ⟨cm, hcm, hcmle⟩ := exists_cMin hM hc
  obtain ⟨cM, hcMle⟩ := exists_cMax hM hc
  set F0 := 1 + ∑ j, d j * (3 : ℝ) ^ (τ j * (padicValRat 3 (ρ' - ρ j) : ℝ)) with hF0_def
  have hF0 : 0 ≤ F0 := by
    have : 0 ≤ ∑ j, d j * (3 : ℝ) ^ (τ j * (padicValRat 3 (ρ' - ρ j) : ℝ)) :=
      Finset.sum_nonneg fun j _ => mul_nonneg (hd j).le (Real.rpow_nonneg (by norm_num) _)
    linarith
  set K := min 1 (((2 : ℝ) ^ (k + 1)) ^ s) with hK_def
  have hK : 0 < K := lt_min one_pos (Real.rpow_pos_of_pos (by positivity) s)
  have hρ'pos : ∀ n : ℕ, 0 < (n : ℚ) - ρ' := by
    intro n
    rw [hρ'_def, sub_neg_eq_add]
    positivity
  -- the bound at every scale `m ≥ T`
  have hbound : ∀ m : ℕ, T ≤ m →
      3 * p * b ^ k * K * cm * d j0 * (3 : ℝ) ^ (τ j0 * m) ≤ lam * cM * F0 := by
    intro m hm
    obtain ⟨n, hn, hdvd⟩ := exists_odd_approx (l := m + 1) hk (by omega)
    have hvn : ((m + 1 : ℕ) : ℤ) ≤ padicValRat 3 ((n : ℚ) - ρ') := le_val_approx hdvd
    obtain ⟨w, hw⟩ := hdvd
    set Y := 3 ^ m * w with hY_def
    have hY : 2 ^ k * n + 1 = 3 * Y := by
      rw [hw, hY_def, pow_succ]
      ring
    have h2 : 2 ^ (k + 1) * n = 2 * (2 ^ k * n) := by ring
    set R := (2 ^ (k + 1) * n - 1) / 3 with hR_def
    have hR : R + 1 = 2 * Y := by omega
    have h3 : 3 ∣ 2 ^ (k + 1) * n - 1 := ⟨2 * Y - 1, by omega⟩
    have key := term_le hV hlam (hP n hn) (by omega : 1 ≤ k + 1) h3
    rw [Nat.add_sub_cancel, ← hR_def] at key
    have hn1 : 1 ≤ n := hn.pos
    have hns : 0 < ((n : ℝ) + 1) ^ s := Real.rpow_pos_of_pos (by positivity) s
    -- the input potential is bounded by a fixed multiple of `(n+1)^s`
    have hVn : potential M c s ρ d τ n ≤ ((n : ℝ) + 1) ^ s * cM * F0 := by
      have hpole : ∀ j, padicValRat 3 ((n : ℚ) - ρ j) = padicValRat 3 (ρ' - ρ j) := by
        intro j
        have e : (n : ℚ) - ρ j = (ρ' - ρ j) + ((n : ℚ) - ρ') := by ring
        rw [e]
        apply padicValRat.add_eq_of_lt
        · rw [← e]
          exact sub_ne_zero.2 (fun h => hodd j n hn h.symm)
        · exact sub_ne_zero.2 (fun h => hfresh j h.symm)
        · exact (hρ'pos n).ne'
        · have := hTval j
          omega
      unfold potential
      simp_rw [hpole]
      rw [← hF0_def]
      exact mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left (hcMle n) hns.le) hF0
    -- the child's `-1` pole factor grows like `3^(tau m)`
    have hVR : ((R : ℝ) + 1) ^ s * cm * (d j0 * (3 : ℝ) ^ (τ j0 * m)) ≤
        potential M c s ρ d τ R := by
      have hvR : (m : ℤ) ≤ padicValRat 3 ((R : ℚ) - ρ j0) := by
        rw [hj0]
        have e : (R : ℚ) - -1 = ((R + 1 : ℕ) : ℚ) := by
          push_cast
          ring
        rw [e]
        exact le_val_of_dvd (by omega) ⟨2 * w, by rw [hR, hY_def]; ring⟩
      have hRs : 0 < ((R : ℝ) + 1) ^ s := Real.rpow_pos_of_pos (by positivity) s
      have hterm : d j0 * (3 : ℝ) ^ (τ j0 * m) ≤
          d j0 * (3 : ℝ) ^ (τ j0 * (padicValRat 3 ((R : ℚ) - ρ j0) : ℝ)) := by
        apply mul_le_mul_of_nonneg_left _ (hd j0).le
        apply Real.rpow_le_rpow_of_exponent_le (by norm_num)
        apply mul_le_mul_of_nonneg_left _ (hτ j0).le
        exact_mod_cast hvR
      have hsum : d j0 * (3 : ℝ) ^ (τ j0 * (padicValRat 3 ((R : ℚ) - ρ j0) : ℝ)) ≤
          1 + ∑ j, d j * (3 : ℝ) ^ (τ j * (padicValRat 3 ((R : ℚ) - ρ j) : ℝ)) := by
        have := Finset.single_le_sum
          (f := fun j => d j * (3 : ℝ) ^ (τ j * (padicValRat 3 ((R : ℚ) - ρ j) : ℝ)))
          (fun j _ => mul_nonneg (hd j).le (Real.rpow_nonneg (by norm_num) _))
          (Finset.mem_univ j0)
        linarith
      have hpos : 0 ≤ d j0 * (3 : ℝ) ^ (τ j0 * m) :=
        mul_nonneg (hd j0).le (Real.rpow_nonneg (by norm_num) _)
      unfold potential
      calc ((R : ℝ) + 1) ^ s * cm * (d j0 * (3 : ℝ) ^ (τ j0 * m))
          ≤ ((R : ℝ) + 1) ^ s * c (R % M) * (d j0 * (3 : ℝ) ^ (τ j0 * m)) := by
            gcongr
            exact hcmle R
        _ ≤ _ := by
            apply mul_le_mul_of_nonneg_left (hterm.trans hsum)
            exact mul_nonneg hRs.le ((hcm.le.trans (hcmle R)))
    -- the child's power factor is comparable with the input's
    have hRn : K * ((n : ℝ) + 1) ^ s ≤ ((R : ℝ) + 1) ^ s := by
      have h2k : 2 ≤ 2 ^ k := by
        calc 2 = 2 ^ 1 := by norm_num
          _ ≤ 2 ^ k := Nat.pow_le_pow_right (by norm_num) hk
      have hZ : 2 * n ≤ 2 ^ k * n := Nat.mul_le_mul_right n h2k
      have hlo : (n : ℝ) + 1 ≤ (R : ℝ) + 1 := by
        have : n ≤ R := by omega
        exact_mod_cast Nat.add_le_add_right this 1
      have h2k1 : 2 ^ (k + 1) * (n + 1) = 2 * (2 ^ k * n) + 2 ^ (k + 1) := by ring
      have h2k1' : 2 ≤ 2 ^ (k + 1) := by
        calc 2 = 2 ^ 1 := by norm_num
          _ ≤ 2 ^ (k + 1) := Nat.pow_le_pow_right (by norm_num) (by omega)
      have hhi : (R : ℝ) + 1 ≤ (2 : ℝ) ^ (k + 1) * ((n : ℝ) + 1) := by
        have : R + 1 ≤ 2 ^ (k + 1) * (n + 1) := by omega
        exact_mod_cast this
      rcases le_or_gt 0 s with hs | hs
      · calc K * ((n : ℝ) + 1) ^ s ≤ 1 * ((n : ℝ) + 1) ^ s :=
              mul_le_mul_of_nonneg_right (min_le_left _ _) hns.le
          _ = ((n : ℝ) + 1) ^ s := one_mul _
          _ ≤ ((R : ℝ) + 1) ^ s := Real.rpow_le_rpow (by positivity) hlo hs
      · calc K * ((n : ℝ) + 1) ^ s ≤ ((2 : ℝ) ^ (k + 1)) ^ s * ((n : ℝ) + 1) ^ s :=
              mul_le_mul_of_nonneg_right (min_le_right _ _) hns.le
          _ = ((2 : ℝ) ^ (k + 1) * ((n : ℝ) + 1)) ^ s :=
              (Real.mul_rpow (by positivity) (by positivity)).symm
          _ ≤ ((R : ℝ) + 1) ^ s := Real.rpow_le_rpow_of_nonpos (by positivity) hhi hs.le
    -- combine and cancel `(n+1)^s`
    have hbk : 0 < 3 * p * b ^ k := by positivity
    have hchain : ((n : ℝ) + 1) ^ s *
        (3 * p * b ^ k * K * cm * d j0 * (3 : ℝ) ^ (τ j0 * m)) ≤
        ((n : ℝ) + 1) ^ s * (lam * cM * F0) := by
      have hdm : 0 ≤ cm * (d j0 * (3 : ℝ) ^ (τ j0 * m)) :=
        mul_nonneg hcm.le (mul_nonneg (hd j0).le (Real.rpow_nonneg (by norm_num) _))
      calc ((n : ℝ) + 1) ^ s * (3 * p * b ^ k * K * cm * d j0 * (3 : ℝ) ^ (τ j0 * m))
          = 3 * p * b ^ k * ((K * ((n : ℝ) + 1) ^ s) *
              (cm * (d j0 * (3 : ℝ) ^ (τ j0 * m)))) := by ring
        _ ≤ 3 * p * b ^ k * (((R : ℝ) + 1) ^ s * (cm * (d j0 * (3 : ℝ) ^ (τ j0 * m)))) := by
            gcongr
        _ = 3 * p * b ^ k * (((R : ℝ) + 1) ^ s * cm * (d j0 * (3 : ℝ) ^ (τ j0 * m))) := by
            ring
        _ ≤ 3 * p * b ^ k * potential M c s ρ d τ R := by gcongr
        _ ≤ lam * potential M c s ρ d τ n := key
        _ ≤ lam * (((n : ℝ) + 1) ^ s * cM * F0) := by gcongr
        _ = ((n : ℝ) + 1) ^ s * (lam * cM * F0) := by ring
    exact le_of_mul_le_mul_left hchain hns
  -- `3^(tau m)` is unbounded
  set C0 := 3 * p * b ^ k * K * cm * d j0 with hC0_def
  have hC0 : 0 < C0 := by
    have := hd j0
    positivity
  set B := lam * cM * F0 with hB_def
  have hl3 : (0 : ℝ) < Real.log 3 := Real.log_pos (by norm_num)
  have ht0 := hτ j0
  set m := max T ⌈B / C0 / (τ j0 * Real.log 3)⌉₊ with hm_def
  have hm1 : B / C0 / (τ j0 * Real.log 3) ≤ m :=
    (Nat.le_ceil _).trans (by exact_mod_cast le_max_right _ _)
  have hm2 : B / C0 ≤ τ j0 * m * Real.log 3 := by
    rw [div_le_iff₀ (by positivity)] at hm1
    linarith
  have hexp : B / C0 + 1 ≤ (3 : ℝ) ^ (τ j0 * m) := by
    rw [Real.rpow_def_of_pos (by norm_num)]
    have := Real.add_one_le_exp (Real.log 3 * (τ j0 * m))
    nlinarith
  have hb := hbound m (le_max_left _ _)
  have : B < C0 * (3 : ℝ) ^ (τ j0 * m) := by
    have h1 : C0 * (B / C0 + 1) ≤ C0 * (3 : ℝ) ^ (τ j0 * m) :=
      mul_le_mul_of_nonneg_left hexp hC0.le
    rw [mul_add, mul_div_cancel₀ _ hC0.ne', mul_one] at h1
    linarith
  linarith

/-! ### The logarithm identities -/

/-- `3p(2/3)^sigma = 3^beta(p)`. -/
theorem threshold_identity : thresholdIdentity := by
  intro p hp0 hp1
  have hb : 0 < 1 - p := by linarith
  have h2 : (0 : ℝ) < Real.log 2 := Real.log_pos (by norm_num)
  have h3 : (0 : ℝ) < Real.log 3 := Real.log_pos (by norm_num)
  rw [Real.rpow_def_of_pos (by norm_num), Real.rpow_def_of_pos (by norm_num)]
  have h3p : (3 : ℝ) * p = Real.exp (Real.log 3 + Real.log p) := by
    rw [Real.exp_add, Real.exp_log (by norm_num), Real.exp_log hp0]
  rw [h3p, ← Real.exp_add]
  congr 1
  unfold sigma beta Real.logb
  rw [Real.log_div (by norm_num) (by norm_num)]
  field_simp
  ring

/-- For `p ≠ 0`, `beta(p) - alpha(p) = (log_2 3 - 1/p) log_3(1-p)`. -/
theorem beta_sub_alpha {p : ℝ} (hp : p ≠ 0) :
    beta p - alpha p = (Real.logb 2 3 - 1 / p) * Real.logb 3 (1 - p) := by
  have hl2 : (0 : ℝ) < Real.log 2 := Real.log_pos (by norm_num)
  have hl3 : (0 : ℝ) < Real.log 3 := Real.log_pos (by norm_num)
  unfold beta alpha h2 Real.logb
  field_simp
  ring

/-- `0 < pStar < 1`. -/
theorem pStar_mem : 0 < pStar ∧ pStar < 1 := by
  have h2 : (0 : ℝ) < Real.log 2 := Real.log_pos (by norm_num)
  have h23 : Real.log 2 < Real.log 3 := Real.log_lt_log (by norm_num) (by norm_num)
  have hl : 1 < Real.logb 2 3 := by
    rw [Real.logb, one_lt_div h2]
    exact h23
  have he : 0 < 1 / (600000 * Real.log 2) := by positivity
  unfold pStar
  constructor
  · positivity
  · rw [div_lt_one (by linarith)]
    linarith

/-- "beta(p)-alpha=-ln(1-p)/(600000 ln(2) ln(3))>0" at the stated `p`. -/
theorem exponent_gap : exponentGap := by
  obtain ⟨hp0, hp1⟩ := pStar_mem
  have h2 : (0 : ℝ) < Real.log 2 := Real.log_pos (by norm_num)
  have h3 : (0 : ℝ) < Real.log 3 := Real.log_pos (by norm_num)
  have hinv : 1 / pStar = Real.logb 2 3 + 1 / (600000 * Real.log 2) := by
    unfold pStar
    rw [one_div_one_div]
  constructor
  · rw [beta_sub_alpha hp0.ne', hinv]
    unfold Real.logb
    field_simp
    ring
  · have hl : Real.log (1 - pStar) < 0 := Real.log_neg (by linarith) (by linarith)
    apply div_pos (by linarith)
    positivity

/-! ### Assembly -/

/-- The obstruction: no `-1` pole, `s < sigma`, and
`λ > 3p(2/3)^sigma`. -/
theorem obstruction_holds : obstruction := by
  intro p hp0 hp1 M hM c hc s J ρ _hinj _hden hodd d τ hd hτ lam hlam hP
  have hno := no_minus_one hp0 hp1 hM hc s ρ hodd hd hτ hlam hP
  have hs := s_lt_sigma hp0 hp1 hM hc s ρ hd τ (hP 1 odd_one)
  refine ⟨hno, hs, ?_⟩
  have hle := threshold_le hM hc s ρ hodd hno hd τ hlam hP
  have hlt : (2 / 3 : ℝ) ^ sigma p < (2 / 3 : ℝ) ^ s :=
    Real.rpow_lt_rpow_of_exponent_gt (by norm_num) (by norm_num) hs
  have : 3 * p * (2 / 3 : ℝ) ^ sigma p < 3 * p * (2 / 3 : ℝ) ^ s :=
    mul_lt_mul_of_pos_left hlt (by linarith)
  linarith

/-- The full claim. -/
theorem claim : statement :=
  ⟨obstruction_holds, threshold_identity, exponent_gap⟩

end Collatz.L901
