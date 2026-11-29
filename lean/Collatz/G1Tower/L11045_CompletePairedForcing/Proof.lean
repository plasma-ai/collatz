/-
Collatz/G1Tower/L11045_CompletePairedForcing/Proof.lean -- proof of claim L11045.

Wiki claim: wiki/theory/g1_tower/L11045_complete_paired_forcing (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Paired identity: `E_{2k} = k + epsilon_k`, `E_{2k+1} = k + 1` and the
  binomial identities give `f_(2k) + f_(2k+1) = qbar^binom(k,2) g_k` exactly,
  because `r^epsilon = alpha + beta t`.
* Head recurrence: the pair identity telescopes the sums `sum_(j<2k) f_j`.
* No recurrence: `a1` is the largest node, so `g_k / (c1 a1^k) = alpha + beta t_k + o(1)`;
  a recurrence forces the finitely valued window sums of `t` to be exactly constant
  eventually, hence `t` eventually periodic (pigeonhole), which the doubling laws
  `t_(2n) = t_n`, `t_(2n+1) = -t_(2n)` forbid.
* Formal determinant: for `k >= 3`, `Uf k = Q^(k-1) (g_(k-1) + Q R_k)`, so the
  determinant is `Q^(N(a+N-2))` times a determinant whose constant term is
  `det g`.
-/
import Collatz.G1Tower.L11045_CompletePairedForcing.Statement

namespace Collatz.L11045

open Polynomial

/-! ### Thue-Morse and the paired identity -/

lemma epsilon_two_mul (n : ℕ) : epsilon (2 * n) = epsilon n := by
  rcases Nat.eq_zero_or_pos n with rfl | hn
  · simp [epsilon]
  · unfold epsilon
    rw [Nat.digits_def' (by norm_num) (by omega)]
    simp [Nat.mul_mod_right]

lemma epsilon_two_mul_add_one (n : ℕ) : epsilon (2 * n + 1) = (epsilon n + 1) % 2 := by
  unfold epsilon
  rw [Nat.digits_def' (by norm_num) (by omega)]
  have h1 : (2 * n + 1) % 2 = 1 := by omega
  have h2 : (2 * n + 1) / 2 = n := by omega
  rw [h1, h2, List.sum_cons]
  omega

lemma epsilon_le_one (n : ℕ) : epsilon n ≤ 1 := by
  unfold epsilon; omega

lemma E_succ (i : ℕ) : E (i + 1) = E i + epsilon (i + 1) := by
  unfold E; rw [Finset.sum_range_succ]

lemma E_odd (k : ℕ) : E (2 * k + 1) = k + 1 := by
  induction k with
  | zero => simp [E, Finset.sum_range_succ, epsilon]
  | succ k ih =>
    rw [show 2 * (k + 1) + 1 = (2 * k + 1) + 1 + 1 by ring, E_succ, E_succ, ih,
      show 2 * k + 1 + 1 = 2 * (k + 1) by ring,
      epsilon_two_mul, epsilon_two_mul_add_one]
    have := epsilon_le_one (k + 1)
    omega

lemma E_even (k : ℕ) : E (2 * k) = k + epsilon k := by
  rcases Nat.eq_zero_or_pos k with rfl | hk
  · simp [E, epsilon]
  · obtain ⟨j, rfl⟩ : ∃ j, k = j + 1 := ⟨k - 1, by omega⟩
    rw [show 2 * (j + 1) = (2 * j + 1) + 1 by ring, E_succ, E_odd,
      show 2 * j + 1 + 1 = 2 * (j + 1) by ring, epsilon_two_mul]

lemma two_mul_choose_two (n : ℕ) : 2 * n.choose 2 + n = n * n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Nat.choose_succ_succ, Nat.choose_one_right]
    nlinarith

lemma choose_two_even (k : ℕ) : (2 * k).choose 2 = 4 * k.choose 2 + k := by
  have h1 := two_mul_choose_two (2 * k)
  have h2 := two_mul_choose_two k
  nlinarith

lemma choose_two_odd (k : ℕ) : (2 * k + 1).choose 2 = 4 * k.choose 2 + 3 * k := by
  have h1 := two_mul_choose_two (2 * k + 1)
  have h2 := two_mul_choose_two k
  nlinarith

lemma r_pow_epsilon (k : ℕ) : r ^ epsilon k = alpha + beta * t k := by
  have h := epsilon_le_one k
  unfold t alpha beta r
  interval_cases hk : epsilon k <;> norm_num

lemma pair_identity (k : ℕ) : f (2 * k) + f (2 * k + 1) = qbar ^ k.choose 2 * g k := by
  have hr := r_pow_epsilon k
  unfold f g B A
  rw [E_even, E_odd, choose_two_even, choose_two_odd]
  unfold qbar a0 a1 a2 a3
  linear_combination ((q ^ 4) ^ k.choose 2 *
    (c0 * (r * q * z0 ^ 2) ^ k + c1 * (r * q * z1 ^ 2) ^ k)) * hr

/-! ### The heads -/

lemma q_pos : 0 < q := by unfold q; norm_num

lemma qbar_pos : 0 < qbar := by unfold qbar; have := q_pos; positivity

lemma Q_mul_qbar : Q * qbar = 1 := by
  have := qbar_pos.ne'
  unfold Q; field_simp

lemma c_pos : 0 < c := by unfold c r; norm_num

lemma U_succ (k : ℕ) : U (k + 1) = C (Q ^ k) * (U k + C (g k)) := by
  have hc := c_pos.ne'
  have hpair := pair_identity k
  have hQ : Q ^ k.choose 2 * qbar ^ k.choose 2 = 1 := by
    rw [← mul_pow, Q_mul_qbar, one_pow]
  have hch : (k + 1).choose 2 = k.choose 2 + k := by
    rw [Nat.choose_succ_succ, Nat.choose_one_right]; ring
  have hsum : ∑ j ∈ Finset.range (2 * (k + 1)), f j =
      ∑ j ∈ Finset.range (2 * k), f j + qbar ^ k.choose 2 * g k := by
    rw [show 2 * (k + 1) = 2 * k + 1 + 1 by ring, Finset.sum_range_succ, Finset.sum_range_succ,
      add_assoc, hpair]
  set S := ∑ j ∈ Finset.range (2 * k), f j with hS
  have h1 : Q ^ (k + 1).choose 2 / c = Q ^ k * (Q ^ k.choose 2 / c) := by
    rw [hch, pow_add]; ring
  have h2 : Q ^ (k + 1).choose 2 / c * (c * (S + qbar ^ k.choose 2 * g k)) =
      Q ^ k * (Q ^ k.choose 2 / c * (c * S) + g k) := by
    rw [hch, pow_add]
    field_simp
    linear_combination (Q ^ k * g k) * hQ
  have h1' := congrArg (C : ℝ →+* ℝ[X]) h1
  have h2' := congrArg (C : ℝ →+* ℝ[X]) h2
  simp only [map_mul, map_add] at h1' h2'
  unfold U
  rw [hsum]
  simp only [map_mul, map_add]
  linear_combination (27 * X + 35) * h1' + h2'

lemma Uf_eval (k : ℕ) : (Uf k).eval (C Q) = U k := by
  induction k with
  | zero =>
    have hc := c_pos.ne'
    simp [Uf, U]
  | succ k ih =>
    rw [Uf, eval_mul, eval_add, ih, eval_pow, eval_X, eval_C, U_succ, map_pow]

/-! ### The formal determinant -/

lemma Uf_form_aux (m : ℕ) : ∃ R : ℝ[X][X],
    Uf (m + 3) = X ^ (m + 2) * (C (C (g (m + 2))) + X * R) := by
  induction m with
  | zero =>
    refine ⟨Uf 1 + C (C (g 1)), ?_⟩
    have h2 : Uf 2 = X ^ 1 * (Uf 1 + C (C (g 1))) := rfl
    have h3 : Uf 3 = X ^ 2 * (Uf 2 + C (C (g 2))) := rfl
    rw [h3, h2]
    ring
  | succ m ih =>
    obtain ⟨R, hR⟩ := ih
    refine ⟨X ^ (m + 1) * (C (C (g (m + 2))) + X * R), ?_⟩
    have h : Uf (m + 1 + 3) = X ^ (m + 3) * (Uf (m + 3) + C (C (g (m + 3)))) := rfl
    rw [h, hR]
    ring

lemma Uf_form (k : ℕ) (hk : 3 ≤ k) : ∃ R : ℝ[X][X],
    Uf k = X ^ (k - 1) * (C (C (g (k - 1))) + X * R) := by
  obtain ⟨m, rfl⟩ : ∃ m, k = m + 3 := ⟨k - 3, by omega⟩
  obtain ⟨R, hR⟩ := Uf_form_aux m
  exact ⟨R, by rw [hR]; rfl⟩

lemma det_coeff (N a : ℕ) (hN : 1 ≤ N) (ha : 3 ≤ a) :
    (Matrix.det (Matrix.of fun i j : Fin N => Uf (a + i + j))).coeff (N * (a + N - 2)) =
      C (Matrix.det (Matrix.of fun i j : Fin N => g (a + i + j - 1))) := by
  have hR : ∀ i j : Fin N, ∃ R : ℝ[X][X], Uf (a + i + j) =
      X ^ (a - 1 + i) * (X ^ (j : ℕ) * (C (C (g (a + i + j - 1))) + X * R)) := by
    intro i j
    obtain ⟨R, hR⟩ := Uf_form (a + i + j) (by omega)
    refine ⟨R, ?_⟩
    rw [hR, ← mul_assoc, ← pow_add]
    congr 2
    omega
  choose R hR using hR
  set M : Matrix (Fin N) (Fin N) ℝ[X][X] :=
    Matrix.of fun i j => C (C (g (a + i + j - 1))) + X * R i j with hM
  have hdet : Matrix.det (Matrix.of fun i j : Fin N => Uf (a + i + j)) =
      X ^ (N * (a + N - 2)) * M.det := by
    have h1 : (Matrix.of fun i j : Fin N => Uf (a + i + j)) =
        Matrix.of fun (i j : Fin N) => X ^ (a - 1 + (i : ℕ)) * (Matrix.of fun (i j : Fin N) =>
          X ^ (j : ℕ) * M i j) i j := by
      ext i j
      simp only [Matrix.of_apply, hR, hM]
    rw [h1, Matrix.det_mul_column (fun i : Fin N => (X : ℝ[X][X]) ^ (a - 1 + (i : ℕ)))
      (Matrix.of fun (i j : Fin N) => X ^ (j : ℕ) * M i j),
      Matrix.det_mul_row (fun j : Fin N => (X : ℝ[X][X]) ^ (j : ℕ)) M,
      Finset.prod_pow_eq_pow_sum, Finset.prod_pow_eq_pow_sum, ← mul_assoc, ← pow_add]
    congr 2
    rw [Fin.sum_univ_eq_sum_range (fun i => a - 1 + i) N,
      Fin.sum_univ_eq_sum_range (fun i => i) N, Finset.sum_add_distrib, Finset.sum_const,
      Finset.card_range, smul_eq_mul]
    have h := Finset.sum_range_id_mul_two N
    obtain ⟨n, rfl⟩ : ∃ n, N = n + 1 := ⟨N - 1, by omega⟩
    obtain ⟨b, rfl⟩ : ∃ b, a = b + 3 := ⟨a - 3, by omega⟩
    simp only [Nat.add_sub_cancel] at h
    rw [show b + 3 - 1 = b + 2 by omega, show b + 3 + (n + 1) - 2 = b + n + 2 by omega]
    nlinarith
  rw [hdet, mul_comm, coeff_mul_X_pow']
  simp only [le_refl, ↓reduceIte, Nat.sub_self]
  rw [coeff_zero_eq_eval_zero]
  have e1 : eval 0 M.det = Matrix.det ((evalRingHom (0 : ℝ[X])).mapMatrix M) := by
    exact RingHom.map_det (evalRingHom (0 : ℝ[X])) M
  have e2 : (evalRingHom (0 : ℝ[X])).mapMatrix M =
      (C : ℝ →+* ℝ[X]).mapMatrix (Matrix.of fun i j : Fin N => g (a + i + j - 1)) := by
    ext i j
    simp [hM]
  rw [e1, e2, ← RingHom.map_det]

/-! ### Non-periodicity of the Thue-Morse signs -/

lemma t_eq (k : ℕ) : t k = 1 ∨ t k = -1 := by
  have h := epsilon_le_one k
  unfold t
  interval_cases hk : epsilon k <;> simp

lemma t_two_mul (n : ℕ) : t (2 * n) = t n := by
  unfold t; rw [epsilon_two_mul]

lemma t_two_mul_add_one (n : ℕ) : t (2 * n + 1) = -t n := by
  unfold t
  rw [epsilon_two_mul_add_one]
  have h := epsilon_le_one n
  interval_cases hk : epsilon n <;> simp

lemma t_not_periodic : ∀ π : ℕ, 0 < π → ∀ N : ℕ, ¬ ∀ n ≥ N, t (n + π) = t n := by
  intro π
  induction π using Nat.strong_induction_on with
  | _ π ih =>
    intro hπ N H
    rcases Nat.even_or_odd' π with ⟨m, rfl | rfl⟩
    · refine ih m (by omega) (by omega) N fun n hn => ?_
      have := H (2 * n) (by omega)
      rw [show 2 * n + 2 * m = 2 * (n + m) by ring, t_two_mul, t_two_mul] at this
      exact this
    · have h1 : ∀ n ≥ N, t (n + m) = - t n := by
        intro n hn
        have := H (2 * n) (by omega)
        rw [show 2 * n + (2 * m + 1) = 2 * (n + m) + 1 by ring, t_two_mul_add_one] at this
        simp only [t_two_mul] at this
        linarith
      have h2 : ∀ n ≥ N, t (n + m + 1) = - t n := by
        intro n hn
        have := H (2 * n + 1) (by omega)
        rw [show 2 * n + 1 + (2 * m + 1) = 2 * (n + m + 1) by ring, t_two_mul,
          t_two_mul_add_one] at this
        linarith
      have h5 := h1 (2 * N + m) (by omega)
      have h6 := h2 (2 * N + m) (by omega)
      rw [show 2 * N + m + m = 2 * (N + m) by ring, t_two_mul] at h5
      rw [show 2 * N + m + m + 1 = 2 * (N + m) + 1 by ring, t_two_mul_add_one] at h6
      rcases t_eq (N + m) with h | h <;> linarith

/-! ### Asymptotics of `g` -/

/-- `u_k = alpha + beta t_k`, the normalized leading behaviour of `g`. -/
noncomputable def u (k : ℕ) : ℝ := alpha + beta * t k

/-- The node ratio `a0 / a1`. -/
noncomputable def rho0 : ℝ := (27 / 32) ^ 2

/-- The node ratio `a2 / a1`. -/
noncomputable def rho2 : ℝ := q ^ 2 * (27 / 32) ^ 2

/-- The node ratio `a3 / a1`. -/
noncomputable def rho3 : ℝ := q ^ 2

/-- The relative error `g_k / (c1 a1^k) - u_k`. -/
noncomputable def delta (k : ℕ) : ℝ :=
  u k * (c0 / c1) * rho0 ^ k + (r * c0 * z0 / c1) * rho2 ^ k + r * z1 * rho3 ^ k

lemma a1_pos : 0 < a1 := by unfold a1 r q z1 z0; positivity

lemma c1_pos : 0 < c1 := by unfold c1; positivity

lemma beta_ne : beta ≠ 0 := by unfold beta r; norm_num

lemma a0_eq : a0 = rho0 * a1 := by unfold a0 a1 rho0 z1; ring

lemma a2_eq : a2 = rho2 * a1 := by unfold a2 a1 rho2 z1; ring

lemma a3_eq : a3 = rho3 * a1 := by unfold a3 a1 rho3 z1; ring

lemma rho0_lt : rho0 < 1 := by unfold rho0; norm_num

lemma rho2_lt : rho2 < 1 := by unfold rho2 q; norm_num

lemma rho3_lt : rho3 < 1 := by unfold rho3 q; norm_num

lemma rho0_pos : 0 < rho0 := by unfold rho0; norm_num

lemma rho2_pos : 0 < rho2 := by unfold rho2 q; norm_num

lemma rho3_pos : 0 < rho3 := by unfold rho3 q; norm_num

lemma u_abs_le (k : ℕ) : |u k| ≤ 1 := by
  unfold u alpha beta r
  rcases t_eq k with h | h <;> rw [h] <;> norm_num [abs_le]

lemma g_split (k : ℕ) : g k = c1 * a1 ^ k * (u k + delta k) := by
  have hc := c1_pos.ne'
  have h0 : a0 ^ k = rho0 ^ k * a1 ^ k := by rw [a0_eq, mul_pow]
  have h2 : a2 ^ k = rho2 ^ k * a1 ^ k := by rw [a2_eq, mul_pow]
  have h3 : a3 ^ k = rho3 ^ k * a1 ^ k := by rw [a3_eq, mul_pow]
  unfold g B A delta u
  rw [h0, h2, h3]
  field_simp
  ring

lemma delta_tendsto : Filter.Tendsto delta Filter.atTop (nhds 0) := by
  have t0 := tendsto_pow_atTop_nhds_zero_of_lt_one rho0_pos.le rho0_lt
  have t2 := tendsto_pow_atTop_nhds_zero_of_lt_one rho2_pos.le rho2_lt
  have t3 := tendsto_pow_atTop_nhds_zero_of_lt_one rho3_pos.le rho3_lt
  have h1 : Filter.Tendsto (fun k => u k * (c0 / c1) * rho0 ^ k) Filter.atTop (nhds 0) := by
    refine squeeze_zero_norm (fun k => ?_) (by simpa using t0.const_mul |c0 / c1|)
    rw [Real.norm_eq_abs, abs_mul, abs_mul, abs_of_pos (pow_pos rho0_pos k)]
    have := u_abs_le k
    nlinarith [mul_nonneg (sub_nonneg.2 this)
      (mul_nonneg (abs_nonneg (c0 / c1)) (pow_pos rho0_pos k).le)]
  have h2 := t2.const_mul (r * c0 * z0 / c1)
  have h3 := t3.const_mul (r * z1)
  have := (h1.add h2).add h3
  simp only [mul_zero, add_zero] at this
  exact this

/-! ### A recurrence forces constant window sums of `t` -/

lemma t_ite (n : ℕ) : t n = if decide (t n = -1) = true then -1 else 1 := by
  rcases t_eq n with h | h
  · rw [h]; norm_num
  · rw [h]; norm_num

lemma window_const (s : ℕ) (p : ℕ → ℝ) (K : ℕ)
    (hK : ∀ k ≥ K, ∑ j ∈ Finset.range (s + 1), p j * g (k + j) = 0) :
    ∃ K' : ℕ, ∃ L : ℝ, ∀ k ≥ K', ∑ j ∈ Finset.range (s + 1), (p j * a1 ^ j) * t (k + j) = L := by
  set P : ℕ → ℝ := fun j => p j * a1 ^ j with hP
  have hne : c1 * a1 ^ 0 ≠ 0 := by simpa using c1_pos.ne'
  have hsplit : ∀ k ≥ K, ∑ j ∈ Finset.range (s + 1), P j * u (k + j) +
      ∑ j ∈ Finset.range (s + 1), P j * delta (k + j) = 0 := by
    intro k hk
    have h := hK k hk
    have h2 : ∑ j ∈ Finset.range (s + 1), p j * g (k + j) =
        c1 * a1 ^ k * (∑ j ∈ Finset.range (s + 1), P j * u (k + j) +
          ∑ j ∈ Finset.range (s + 1), P j * delta (k + j)) := by
      rw [← Finset.sum_add_distrib, Finset.mul_sum]
      refine Finset.sum_congr rfl fun j _ => ?_
      rw [g_split, hP]
      simp only [pow_add]
      ring
    rw [h2] at h
    have hk0 : c1 * a1 ^ k ≠ 0 := (mul_pos c1_pos (pow_pos a1_pos k)).ne'
    exact (mul_eq_zero.1 h).resolve_left hk0
  have he : Filter.Tendsto (fun k => ∑ j ∈ Finset.range (s + 1), P j * delta (k + j))
      Filter.atTop (nhds 0) := by
    have := tendsto_finsetSum (Finset.range (s + 1)) (fun j _ =>
      (delta_tendsto.comp (Filter.tendsto_add_atTop_nat j)).const_mul (P j))
    simpa using this
  have hw : Filter.Tendsto (fun k => ∑ j ∈ Finset.range (s + 1), P j * u (k + j))
      Filter.atTop (nhds 0) := by
    have := he.neg
    rw [neg_zero] at this
    refine this.congr' ?_
    filter_upwards [Filter.eventually_ge_atTop K] with k hk
    have := hsplit k hk
    linarith
  set φ : (Fin (s + 1) → Bool) → ℝ := fun x =>
    ∑ j : Fin (s + 1), P j * (alpha + beta * (if x j then -1 else 1)) with hφ
  have hmem : ∀ k, ∑ j ∈ Finset.range (s + 1), P j * u (k + j) ∈ Set.range φ := by
    intro k
    refine ⟨fun j => decide (t (k + j) = -1), ?_⟩
    rw [hφ]
    simp only
    rw [Fin.sum_univ_eq_sum_range (fun j => P j * (alpha + beta * (if decide (t (k + j) = -1) = true
      then -1 else 1))) (s + 1)]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [← t_ite]
    rfl
  have hfin : (Set.range φ \ {0}).Finite := (Set.finite_range φ).sdiff
  have hnhds : (Set.range φ \ {0})ᶜ ∈ nhds (0 : ℝ) :=
    hfin.isClosed.isOpen_compl.mem_nhds (by simp)
  obtain ⟨K1, hK1⟩ := Filter.eventually_atTop.1 (hw hnhds)
  have hzero : ∀ k ≥ K1, ∑ j ∈ Finset.range (s + 1), P j * u (k + j) = 0 := by
    intro k hk
    by_contra hne0
    exact hK1 k hk ⟨hmem k, hne0⟩
  refine ⟨K1, -(alpha / beta) * ∑ j ∈ Finset.range (s + 1), P j, fun k hk => ?_⟩
  have h := hzero k hk
  have hb := beta_ne
  unfold u at h
  simp only [mul_add, Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.sum_mul,
    mul_left_comm _ beta] at h
  show ∑ j ∈ Finset.range (s + 1), P j * t (k + j) = -(alpha / beta) * ∑ j ∈ Finset.range (s + 1), P j
  field_simp
  linarith

/-! ### Constant window sums force eventual periodicity -/

lemma t_eq_of_decide {a b : ℕ} (h : decide (t a = 1) = decide (t b = 1)) : t a = t b := by
  have hi := decide_eq_decide.1 h
  rcases t_eq a with ha | ha <;> rcases t_eq b with hb | hb
  · rw [ha, hb]
  · have := hi.1 ha
    rw [hb] at this
    norm_num at this
  · have := hi.2 hb
    rw [ha] at this
    norm_num at this
  · rw [ha, hb]

lemma t_periodic (s : ℕ) (P : ℕ → ℝ) (hs : P s ≠ 0) (K' : ℕ) (L : ℝ)
    (h : ∀ k ≥ K', ∑ j ∈ Finset.range (s + 1), P j * t (k + j) = L) :
    ∃ π : ℕ, 0 < π ∧ ∃ N : ℕ, ∀ n ≥ N, t (n + π) = t n := by
  have key : ∀ x y : ℕ, x < y →
      (fun i : Fin s => decide (t (K' + x + i) = 1)) =
        (fun i : Fin s => decide (t (K' + y + i) = 1)) →
      ∃ π : ℕ, 0 < π ∧ ∃ N : ℕ, ∀ n ≥ N, t (n + π) = t n := by
    intro x y hxy hW
    have hwin : ∀ i < s, t (K' + x + i) = t (K' + y + i) := fun i hi =>
      t_eq_of_decide (congrFun hW ⟨i, hi⟩)
    have hall : ∀ n, t (K' + x + n) = t (K' + y + n) := by
      intro n
      induction n using Nat.strong_induction_on with
      | _ n ih =>
        by_cases hn : n < s
        · exact hwin n hn
        · obtain ⟨m, rfl⟩ : ∃ m, n = m + s := ⟨n - s, by omega⟩
          have h1 := h (K' + x + m) (by omega)
          have h2 := h (K' + y + m) (by omega)
          rw [Finset.sum_range_succ] at h1 h2
          have hsum : ∑ j ∈ Finset.range s, P j * t (K' + x + m + j) =
              ∑ j ∈ Finset.range s, P j * t (K' + y + m + j) := by
            refine Finset.sum_congr rfl fun j hj => ?_
            have hj' := Finset.mem_range.1 hj
            have := ih (m + j) (by omega)
            rw [← add_assoc, ← add_assoc] at this
            rw [this]
          have h3 : P s * t (K' + x + m + s) = P s * t (K' + y + m + s) := by linarith
          have h4 := mul_left_cancel₀ hs h3
          rw [← add_assoc, ← add_assoc]
          exact h4
    refine ⟨y - x, by omega, K' + x, fun n hn => ?_⟩
    obtain ⟨d, rfl⟩ : ∃ d, n = K' + x + d := ⟨n - (K' + x), by omega⟩
    rw [show K' + x + d + (y - x) = K' + y + d by omega]
    exact (hall d).symm
  obtain ⟨x, y, hne, hW⟩ := Finite.exists_ne_map_eq_of_infinite
    (fun n : ℕ => fun i : Fin s => decide (t (K' + n + i) = 1))
  rcases lt_or_gt_of_ne hne with hlt | hgt
  · exact key x y hlt hW
  · exact key y x hgt hW.symm

/-! ### No eventual recurrence -/

lemma no_recurrence_top (s : ℕ) (p : ℕ → ℝ) (hs : p s ≠ 0) :
    ¬ ∃ K : ℕ, ∀ k ≥ K, ∑ j ∈ Finset.range (s + 1), p j * g (k + j) = 0 := by
  rintro ⟨K, hK⟩
  obtain ⟨K', L, hL⟩ := window_const s p K hK
  have hP : p s * a1 ^ s ≠ 0 := mul_ne_zero hs (pow_pos a1_pos s).ne'
  obtain ⟨π, hπ, N, hN⟩ := t_periodic s (fun j => p j * a1 ^ j) hP K' L hL
  exact t_not_periodic π hπ N hN

lemma no_recurrence (s : ℕ) : ∀ p : ℕ → ℝ, (∃ j ≤ s, p j ≠ 0) →
    ¬ ∃ K : ℕ, ∀ k ≥ K, ∑ j ∈ Finset.range (s + 1), p j * g (k + j) = 0 := by
  induction s with
  | zero =>
    intro p ⟨j, hj, hpj⟩
    obtain rfl : j = 0 := by omega
    exact no_recurrence_top 0 p hpj
  | succ s ih =>
    intro p ⟨j, hj, hpj⟩
    by_cases hp : p (s + 1) = 0
    · rintro ⟨K, hK⟩
      refine ih p ⟨j, ?_, hpj⟩ ⟨K, fun k hk => ?_⟩
      · rcases Nat.lt_or_ge j (s + 1) with h | h
        · omega
        · exfalso
          obtain rfl : j = s + 1 := by omega
          exact hpj hp
      · have := hK k hk
        rwa [Finset.sum_range_succ, hp, zero_mul, add_zero] at this
    · exact no_recurrence_top (s + 1) p hp

/-! ### The claim -/

theorem claim : statement :=
  ⟨pair_identity, no_recurrence, U_succ, Uf_eval, det_coeff⟩

end Collatz.L11045
