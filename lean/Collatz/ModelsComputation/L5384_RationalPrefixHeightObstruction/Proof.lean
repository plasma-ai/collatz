/-
Collatz/ModelsComputation/L5384_RationalPrefixHeightObstruction/Proof.lean -- proof of claim L5384.

Wiki claim: wiki/theory/models_computation/non_well_founded_loop_exclusion/L5384_rational_prefix_height_obstruction
(see Statement.lean for the statement transcription; the card's
_proof.md page carries the prose proof this module renders).

Proof route:

* Section 1: the binary height `H` (`H_two_mul`, `H_two_mul_add_one`);
  strong induction over the six carries and the three leading-unit
  rules gives normalization (1) (`norm_le`), hence the odd comparison
  (2) with margin `t(u) - c(u)` (`odd_cmp`, `odd_le`). The dyadic tail
  `W(n) = Σ_j f(2^j n)` is summable with `|W(n)| ≤ 2C/n`
  (`summable_tail`, `W_bound`) and `H(2^k n) → H(n) + W(n)`.
* Section 4: the binary prefixes `n_k(s) = ⌊2^(k + {s})⌋` (`nk`) give
  the uniform limit `g` (`gl`, `gl_approx`), periodic (`gl_add_int`),
  with equation (3) `g(log_2 n) = H(n) + W(n)` (`gl_log`) and right
  continuity at every point (`gl_rc`). Odd integers whose two phases
  approach `s` and `s + beta` from the right give (4) at every point
  (`gl_mono`). `log_2 3` is irrational (`irrational_logb_two_three`),
  so forward rotation orbits are dense (`fwd_dense`, from Dirichlet's
  approximation); with right continuity this makes `g` constant
  (`gl_le`). This replaces the prose's measure and Fourier step: the
  prose integrates (4) to get invariance and then uses ergodicity,
  while here monotonicity along a dense forward orbit already forces
  constancy. `core` is equation (5).
* Rational asymptotics: `tendsto_div_pow`, `tendsto_affine`,
  `bound_nat` (`|g(n) - c_0| ≤ B/n`), `tz_deg`, `bound_of_tz`, and
  `eventually_decr` (a nonzero rational function tending to zero and
  nonnegative far out is eventually strictly decreasing along ratios at
  least `3/2`); `ratfunc_eq_zero`.
* Section 6: `tail_zero` (on the class of `-1` the tail vanishes:
  otherwise `W(3u+2) < W(2u+1)` termwise on the doubling orbit,
  contradicting (2) and (5)), with `uniform_bound` and
  `dich_of_class`; `partII_holds`. The termwise comparison through
  `eventually_decr` stands in for the prose's expansion (6) of `W`.
* Sections 2, 3, 5: `lim_ineqs` (the comparisons at infinity after
  division by `n^D`), `lead_zero` (no growing part), `H_lower`,
  `H_three_pow` and `const_zero` (no constant part); then the `m = 1`
  case of the tail argument and the vanishing chain give
  `partI_holds`. `claim` composes the two parts.
-/
import Collatz.ModelsComputation.L5384_RationalPrefixHeightObstruction.Statement

namespace Collatz.L5384

open Filter Topology

/-! ### Section 1: exact integer heights and normalization -/

/-- The canonical binary height: `H(1) = 0`, `H(2n) = H(n) + f(n)`,
`H(2n+1) = H(n) + t(n)` for `n ≥ 1` (the value at `0` is unused). -/
noncomputable def H (f t : ℕ → ℝ) : ℕ → ℝ
  | 0 => 0
  | 1 => 0
  | n + 2 => H f t ((n + 2) / 2) + if (n + 2) % 2 = 0 then f ((n + 2) / 2) else t ((n + 2) / 2)
decreasing_by omega

section height

variable {f t : ℕ → ℝ}

theorem H_one : H f t 1 = 0 := by
  simp [H]

theorem H_two_mul (n : ℕ) (hn : 1 ≤ n) : H f t (2 * n) = H f t n + f n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = k + 1 := ⟨n - 1, by omega⟩
  have e : 2 * (k + 1) = 2 * k + 2 := by ring
  rw [e, H]
  have h1 : (2 * k + 2) / 2 = k + 1 := by omega
  have h2 : (2 * k + 2) % 2 = 0 := by omega
  simp [h1, h2]

theorem H_two_mul_add_one (n : ℕ) (hn : 1 ≤ n) : H f t (2 * n + 1) = H f t n + t n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = k + 1 := ⟨n - 1, by omega⟩
  have e : 2 * (k + 1) + 1 = (2 * k + 1) + 2 := by ring
  rw [e, H]
  have h1 : (2 * k + 1 + 2) / 2 = k + 1 := by omega
  have h2 : (2 * k + 1 + 2) % 2 = 1 := by omega
  simp [h1, h2]

end height

section normalization

variable {f t a b c : ℕ → ℝ}

/-- Normalization (1): `H(3n) ≤ H(n) + a(n)`, `H(3n+1) ≤ H(n) + b(n)`,
`H(3n+2) ≤ H(n) + c(n)` for every positive integer `n`. -/
theorem norm_le (hyp : Hyp f t a b c) : ∀ n : ℕ, 1 ≤ n →
    H f t (3 * n) ≤ H f t n + a n ∧ H f t (3 * n + 1) ≤ H f t n + b n ∧
      H f t (3 * n + 2) ≤ H f t n + c n := by
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
  intro hn
  obtain ⟨hC, hl1, hl2, hl3⟩ := hyp
  rcases Nat.even_or_odd' n with ⟨k, rfl | rfl⟩
  · have hk : 1 ≤ k := by omega
    obtain ⟨A, B, C⟩ := ih k (by omega) hk
    obtain ⟨c1, c2, c3, -, -, -, -, -⟩ := hC k hk
    have e1 : 3 * (2 * k) = 2 * (3 * k) := by ring
    have e2 : 3 * (2 * k) + 1 = 2 * (3 * k) + 1 := by ring
    have e3 : 3 * (2 * k) + 2 = 2 * (3 * k + 1) := by ring
    rw [e2, e3, e1, H_two_mul (3 * k) (by omega), H_two_mul_add_one (3 * k) (by omega),
      H_two_mul (3 * k + 1) (by omega), H_two_mul k hk]
    refine ⟨by linarith, by linarith, by linarith⟩
  · rcases Nat.eq_zero_or_pos k with rfl | hk
    · have h3 : H f t 3 = t 1 := by
        rw [show (3 : ℕ) = 2 * 1 + 1 by rfl, H_two_mul_add_one _ le_rfl, H_one]; ring
      have h2 : H f t 2 = f 1 := by
        rw [show (2 : ℕ) = 2 * 1 by rfl, H_two_mul _ le_rfl, H_one]; ring
      have h4 : H f t 4 = f 1 + f 2 := by
        rw [show (4 : ℕ) = 2 * 2 by rfl, H_two_mul _ (by norm_num), h2]
      have h5 : H f t 5 = f 1 + t 2 := by
        rw [show (5 : ℕ) = 2 * 2 + 1 by rfl, H_two_mul_add_one _ (by norm_num), h2]
      norm_num [h3, h4, h5, H_one]
      exact ⟨hl1, hl2, hl3⟩
    · obtain ⟨A, B, C⟩ := ih k (by omega) hk
      obtain ⟨-, -, -, c4, c5, c6, -, -⟩ := hC k hk
      have e1 : 3 * (2 * k + 1) = 2 * (3 * k + 1) + 1 := by ring
      have e2 : 3 * (2 * k + 1) + 1 = 2 * (3 * k + 2) := by ring
      have e3 : 3 * (2 * k + 1) + 2 = 2 * (3 * k + 2) + 1 := by ring
      rw [e2, e3, e1, H_two_mul_add_one (3 * k + 1) (by omega), H_two_mul (3 * k + 2) (by omega),
        H_two_mul_add_one (3 * k + 2) (by omega), H_two_mul_add_one k hk]
      refine ⟨by linarith, by linarith, by linarith⟩

/-- The actual integer comparisons (2): the odd comparison
`H(2u+1) ≥ H(3u+2)`, with difference at least `t(u) - c(u)`. -/
theorem odd_cmp (hyp : Hyp f t a b c) (u : ℕ) (hu : 1 ≤ u) :
    t u - c u ≤ H f t (2 * u + 1) - H f t (3 * u + 2) := by
  have := (norm_le hyp u hu).2.2
  rw [H_two_mul_add_one _ hu]
  linarith

theorem odd_le (hyp : Hyp f t a b c) (u : ℕ) (hu : 1 ≤ u) :
    H f t (3 * u + 2) ≤ H f t (2 * u + 1) := by
  have := odd_cmp hyp u hu
  have := ((hyp.1 u hu).2.2.2.2.2.2.2)
  linarith

end normalization

/-! ### The dyadic tail `W(n) = Σ_j f(2^j n)` -/

/-- The dyadic tail `W(n) = Σ_{j ≥ 0} f(2^j n)`. -/
noncomputable def W (f : ℕ → ℝ) (n : ℕ) : ℝ :=
  ∑' j : ℕ, f (2 ^ j * n)

section tail

variable {f t : ℕ → ℝ} {C : ℝ}

theorem C_nonneg (hfC : ∀ n : ℕ, 1 ≤ n → |f n| ≤ C / n) : 0 ≤ C := by
  have := hfC 1 le_rfl
  simp at this
  exact le_trans (abs_nonneg _) this

theorem term_bound (hfC : ∀ n : ℕ, 1 ≤ n → |f n| ≤ C / n) (n : ℕ) (hn : 1 ≤ n) (j : ℕ) :
    ‖f (2 ^ j * n)‖ ≤ C / n * (1 / 2) ^ j := by
  have h1 : 1 ≤ 2 ^ j * n := Nat.one_le_iff_ne_zero.mpr (by positivity)
  have := hfC _ h1
  rw [Real.norm_eq_abs]
  refine this.trans (le_of_eq ?_)
  push_cast
  rw [one_div_pow]
  field_simp

theorem summable_tail (hfC : ∀ n : ℕ, 1 ≤ n → |f n| ≤ C / n) (n : ℕ) (hn : 1 ≤ n) :
    Summable (fun j : ℕ => f (2 ^ j * n)) :=
  Summable.of_norm_bounded (summable_geometric_two.mul_left (C / n)) (term_bound hfC n hn)

theorem W_bound (hfC : ∀ n : ℕ, 1 ≤ n → |f n| ≤ C / n) (n : ℕ) (hn : 1 ≤ n) :
    |W f n| ≤ 2 * C / n := by
  have h := tsum_of_norm_bounded (hasSum_geometric_two.mul_left (C / n)) (term_bound hfC n hn)
  rw [Real.norm_eq_abs] at h
  refine h.trans (le_of_eq ?_)
  ring

theorem H_pow_mul (n : ℕ) (hn : 1 ≤ n) (k : ℕ) :
    H f t (2 ^ k * n) = H f t n + ∑ j ∈ Finset.range k, f (2 ^ j * n) := by
  induction k with
  | zero => simp
  | succ k ih =>
    have h1 : 1 ≤ 2 ^ k * n := Nat.one_le_iff_ne_zero.mpr (by positivity)
    rw [Finset.sum_range_succ, pow_succ, mul_comm (2 ^ k) 2, mul_assoc, H_two_mul _ h1, ih]
    ring

theorem tendsto_H_pow_mul (hfC : ∀ n : ℕ, 1 ≤ n → |f n| ≤ C / n) (n : ℕ) (hn : 1 ≤ n) :
    Tendsto (fun k : ℕ => H f t (2 ^ k * n)) atTop (𝓝 (H f t n + W f n)) := by
  simp_rw [H_pow_mul n hn]
  exact ((summable_tail hfC n hn).hasSum.tendsto_sum_nat).const_add _

end tail

/-! ### Section 4: a constant binary-prefix limit -/

/-- The binary prefix of the logarithmic phase `s` with `k + 1` digits:
`n_k(s) = ⌊2^(k + {s})⌋`. -/
noncomputable def nk (s : ℝ) (k : ℕ) : ℕ :=
  ⌊(2 : ℝ) ^ ((k : ℝ) + Int.fract s)⌋₊

/-- The binary-prefix limit `g(s) = lim_k H(n_k(s))` on the circle. -/
noncomputable def gl (f t : ℕ → ℝ) (s : ℝ) : ℝ :=
  limUnder atTop (fun k : ℕ => H f t (nk s k))

/-- The rotation number `beta = log_2 (3/2)`. -/
noncomputable def beta : ℝ :=
  Real.logb 2 3 - 1

theorem floor_two_mul (x : ℝ) (hx : 0 ≤ x) :
    ⌊2 * x⌋₊ = 2 * ⌊x⌋₊ ∨ ⌊2 * x⌋₊ = 2 * ⌊x⌋₊ + 1 := by
  have h1 := Nat.floor_le hx
  have h2 := Nat.lt_floor_add_one x
  have h5 : 2 * ⌊x⌋₊ ≤ ⌊2 * x⌋₊ := Nat.le_floor (by push_cast; linarith)
  have h6 : ⌊2 * x⌋₊ < 2 * ⌊x⌋₊ + 2 :=
    (Nat.floor_lt (by positivity)).2 (by push_cast; linarith)
  omega

theorem nk_succ (s : ℝ) (k : ℕ) :
    nk s (k + 1) = 2 * nk s k ∨ nk s (k + 1) = 2 * nk s k + 1 := by
  unfold nk
  have : (2 : ℝ) ^ (((k + 1 : ℕ) : ℝ) + Int.fract s) = 2 * (2 : ℝ) ^ ((k : ℝ) + Int.fract s) := by
    rw [Nat.cast_succ, add_right_comm, Real.rpow_add (by norm_num), Real.rpow_one]; ring
  rw [this]
  exact floor_two_mul _ (by positivity)

theorem nk_ge (s : ℝ) (k : ℕ) : 2 ^ k ≤ nk s k := by
  unfold nk
  apply Nat.le_floor
  push_cast
  calc (2 : ℝ) ^ k = (2 : ℝ) ^ (k : ℝ) := by rw [Real.rpow_natCast]
    _ ≤ (2 : ℝ) ^ ((k : ℝ) + Int.fract s) :=
      Real.rpow_le_rpow_of_exponent_le (by norm_num) (by linarith [Int.fract_nonneg s])

section ergodic

variable {f t : ℕ → ℝ} {C : ℝ}

theorem nk_step (hfC : ∀ n : ℕ, 1 ≤ n → |f n| ≤ C / n) (htC : ∀ n : ℕ, 1 ≤ n → |t n| ≤ C / n)
    (s : ℝ) (k : ℕ) :
    dist (H f t (nk s k)) (H f t (nk s (k + 1))) ≤ 2 * C / 2 / 2 ^ k := by
  have hC := C_nonneg hfC
  have hge := nk_ge s k
  have h1 : 1 ≤ nk s k := le_trans (Nat.one_le_two_pow) hge
  have hge' : (2 : ℝ) ^ k ≤ nk s k := by exact_mod_cast hge
  have hb : C / (nk s k : ℝ) ≤ C / 2 ^ k :=
    div_le_div_of_nonneg_left hC (by positivity) hge'
  have e : 2 * C / 2 / 2 ^ k = C / 2 ^ k := by ring
  rw [Real.dist_eq, e]
  rcases nk_succ s k with h | h
  · rw [h, H_two_mul _ h1]
    have := hfC _ h1
    rw [show H f t (nk s k) - (H f t (nk s k) + f (nk s k)) = -f (nk s k) by ring, abs_neg]
    linarith
  · rw [h, H_two_mul_add_one _ h1]
    have := htC _ h1
    rw [show H f t (nk s k) - (H f t (nk s k) + t (nk s k)) = -t (nk s k) by ring, abs_neg]
    linarith

theorem tendsto_gl (hfC : ∀ n : ℕ, 1 ≤ n → |f n| ≤ C / n) (htC : ∀ n : ℕ, 1 ≤ n → |t n| ≤ C / n)
    (s : ℝ) : Tendsto (fun k : ℕ => H f t (nk s k)) atTop (𝓝 (gl f t s)) :=
  (cauchySeq_of_le_geometric_two (nk_step hfC htC s)).tendsto_limUnder

theorem gl_approx (hfC : ∀ n : ℕ, 1 ≤ n → |f n| ≤ C / n) (htC : ∀ n : ℕ, 1 ≤ n → |t n| ≤ C / n)
    (s : ℝ) (k : ℕ) : |H f t (nk s k) - gl f t s| ≤ 2 * C / 2 ^ k := by
  rw [← Real.dist_eq]
  exact dist_le_of_le_geometric_two_of_tendsto (nk_step hfC htC s) (tendsto_gl hfC htC s) k

theorem gl_add_int (s : ℝ) (j : ℤ) : gl f t (s + j) = gl f t s := by
  unfold gl nk
  rw [Int.fract_add_intCast]

/-- Equation (3): `g({log_2 n}) = H(n) + W(n)` at every positive integer. -/
theorem gl_log (hfC : ∀ n : ℕ, 1 ≤ n → |f n| ≤ C / n) (htC : ∀ n : ℕ, 1 ≤ n → |t n| ≤ C / n)
    (n : ℕ) (hn : 1 ≤ n) : gl f t (Real.logb 2 n) = H f t n + W f n := by
  set L := Nat.log 2 n
  have hfl : ⌊Real.logb 2 (n : ℝ)⌋ = (L : ℤ) := by
    have := @Real.floor_logb_natCast 2 (n : ℝ) (by positivity)
    rw [Int.log_natCast] at this
    simpa using this
  have hfr : Int.fract (Real.logb 2 (n : ℝ)) = Real.logb 2 n - L := by
    rw [Int.fract, hfl]; push_cast; ring
  have hseq : ∀ j : ℕ, nk (Real.logb 2 n) (j + L) = 2 ^ j * n := by
    intro j
    unfold nk
    rw [hfr]
    have : ((j + L : ℕ) : ℝ) + (Real.logb 2 n - L) = (j : ℝ) + Real.logb 2 n := by
      push_cast; ring
    rw [this, Real.rpow_add (by norm_num), Real.rpow_natCast,
      Real.rpow_logb (by norm_num) (by norm_num) (by exact_mod_cast hn)]
    exact_mod_cast Nat.floor_natCast (2 ^ j * n)
  have h1 := (tendsto_add_atTop_iff_nat L).2 (tendsto_gl hfC htC (Real.logb 2 n))
  simp_rw [hseq] at h1
  exact tendsto_nhds_unique h1 (tendsto_H_pow_mul hfC n hn)

/-- Right continuity of the limit `g` at every point. -/
theorem gl_rc (hfC : ∀ n : ℕ, 1 ≤ n → |f n| ≤ C / n) (htC : ∀ n : ℕ, 1 ≤ n → |t n| ≤ C / n)
    (s ε : ℝ) (hε : 0 < ε) :
    ∃ h > 0, ∀ y : ℝ, s < y → y < s + h → |gl f t y - gl f t s| ≤ ε := by
  have hC := C_nonneg hfC
  obtain ⟨k, hk⟩ := pow_unbounded_of_one_lt (4 * C / ε) (by norm_num : (1 : ℝ) < 2)
  have hk' : 4 * C / 2 ^ k ≤ ε := by
    rw [div_le_iff₀ (by positivity)]
    rw [div_lt_iff₀ hε] at hk
    linarith
  set x0 := Int.fract s
  set M := nk s k
  have hx0 := Int.fract_nonneg s
  have hx1 := Int.fract_lt_one s
  have hM1 : (M : ℝ) ≤ (2 : ℝ) ^ ((k : ℝ) + x0) := Nat.floor_le (by positivity)
  have hM2 : (2 : ℝ) ^ ((k : ℝ) + x0) < M + 1 := Nat.lt_floor_add_one _
  have hlog : (k : ℝ) + x0 < Real.logb 2 (M + 1) :=
    (Real.lt_logb_iff_rpow_lt (by norm_num) (by positivity)).2 hM2
  refine ⟨min (1 - x0) (Real.logb 2 (M + 1) - k - x0), lt_min (by linarith) (by linarith), ?_⟩
  intro y hy1 hy2
  have hy3 : y < s + (1 - x0) := lt_of_lt_of_le hy2 (by simp)
  have hy4 : y < s + (Real.logb 2 (M + 1) - k - x0) := lt_of_lt_of_le hy2 (by simp)
  have hfy : Int.fract y = x0 + (y - s) := by
    have hs : (⌊s⌋ : ℝ) + x0 = s := Int.floor_add_fract s
    have : ⌊y⌋ = ⌊s⌋ := by
      rw [Int.floor_eq_iff]
      constructor <;> linarith [Int.floor_le s]
    rw [Int.fract, this]
    linarith
  have hny : nk y k = M := by
    unfold nk
    rw [Nat.floor_eq_iff (by positivity), hfy]
    constructor
    · refine le_trans hM1 (Real.rpow_le_rpow_of_exponent_le (by norm_num) (by linarith))
    · have : (k : ℝ) + (x0 + (y - s)) < Real.logb 2 (M + 1) := by linarith
      exact (Real.lt_logb_iff_rpow_lt (by norm_num) (by positivity)).1 this
  have a1 := gl_approx hfC htC y k
  have a2 := gl_approx hfC htC s k
  rw [hny] at a1
  have : |gl f t y - gl f t s| ≤ 2 * C / 2 ^ k + 2 * C / 2 ^ k := by
    calc |gl f t y - gl f t s| = |(H f t M - gl f t s) - (H f t M - gl f t y)| := by ring_nf
      _ ≤ |H f t M - gl f t s| + |H f t M - gl f t y| := abs_sub _ _
      _ ≤ 2 * C / 2 ^ k + 2 * C / 2 ^ k := add_le_add a2 a1
  have e : 2 * C / 2 ^ k + 2 * C / 2 ^ k = 4 * C / 2 ^ k := by ring
  linarith

end ergodic

/-- `log_2 3` is irrational: `2^p = 3^q` has no solution in positive
integers, by parity. -/
theorem irrational_logb_two_three : Irrational (Real.logb 2 3) := by
  rintro ⟨q, hq⟩
  have hpos : 0 < Real.logb 2 3 := Real.logb_pos (by norm_num) (by norm_num)
  have hq0 : 0 < q := by rw [← hq] at hpos; exact_mod_cast hpos
  have hnum : 0 < q.num := Rat.num_pos.2 hq0
  have key : (2 : ℝ) ^ ((q : ℝ) * q.den) = 3 ^ q.den := by
    rw [Real.rpow_mul (by norm_num), hq, Real.rpow_logb (by norm_num) (by norm_num) (by norm_num),
      Real.rpow_natCast]
  have h2 : ((q.num.toNat : ℕ) : ℤ) = q.num := Int.toNat_of_nonneg hnum.le
  have hqd : (q : ℝ) * q.den = (q.num.toNat : ℝ) := by
    have h3 : ((q.num.toNat : ℕ) : ℝ) = ((q.num : ℤ) : ℝ) := by exact_mod_cast h2
    rw [h3]
    exact_mod_cast Rat.mul_den_eq_num q
  rw [hqd, Real.rpow_natCast] at key
  have key' : 2 ^ q.num.toNat = 3 ^ q.den := by exact_mod_cast key
  have he : Even (2 ^ q.num.toNat) := (Nat.even_pow).2 ⟨even_two, by omega⟩
  have ho : Odd (3 ^ q.den) := Odd.pow (by decide)
  rw [key'] at he
  exact (Nat.not_even_iff_odd.2 ho) he

theorem irrational_beta : Irrational beta := by
  have := irrational_logb_two_three.sub_intCast 1
  simpa [beta] using this

/-- Forward orbits of an irrational rotation are dense: every open
interval `(s, s + δ)` contains a point `a + kβ - j` with `k ≥ 0`. -/
theorem fwd_dense {β : ℝ} (hβ : Irrational β) (a s δ : ℝ) (hδ : 0 < δ) :
    ∃ k : ℕ, ∃ j : ℤ, s < a + k * β - j ∧ a + k * β - j < s + δ := by
  obtain ⟨n, hn⟩ := exists_nat_gt (2 / δ)
  have hn0 : 0 < n := by
    have : (0 : ℝ) < n := lt_trans (by positivity) hn
    exact_mod_cast this
  obtain ⟨j0, k0, hk0, -, hη⟩ := Real.exists_int_int_abs_mul_sub_le β hn0
  set η := (k0 : ℝ) * β - j0 with hηdef
  have hηsmall : |η| < δ / 2 := by
    refine lt_of_le_of_lt hη ?_
    rw [div_lt_div_iff₀ (by positivity) (by norm_num)]
    have := (div_lt_iff₀ hδ).1 hn
    nlinarith
  have hηne : η ≠ 0 := by
    intro h0
    apply hβ
    refine ⟨(j0 : ℚ) / k0, ?_⟩
    have : (k0 : ℝ) ≠ 0 := by exact_mod_cast hk0.ne'
    push_cast
    field_simp
    linarith [h0]
  set c := s + δ / 2 - a with hc
  obtain ⟨k0n, hk0n⟩ : ∃ m : ℕ, (m : ℤ) = k0 := ⟨k0.toNat, Int.toNat_of_nonneg hk0.le⟩
  rcases lt_or_gt_of_ne hηne with hneg | hpos
  · set μ := -η with hμdef
    have hμ : 0 < μ := by linarith
    have hμs : μ < δ / 2 := by
      have := abs_lt.1 hηsmall; linarith
    set c' := Int.fract (-c) with hc'
    set i := ⌊c' / μ⌋₊ with hi
    have hc'0 : 0 ≤ c' := Int.fract_nonneg _
    have hi1 : (i : ℝ) * μ ≤ c' := (le_div_iff₀ hμ).1 (Nat.floor_le (by positivity))
    have hi2 : c' < ((i : ℝ) + 1) * μ := (div_lt_iff₀ hμ).1 (Nat.lt_floor_add_one _)
    have hfl : (⌊-c⌋ : ℝ) + c' = -c := Int.floor_add_fract (-c)
    have hcast : ((i * k0n : ℕ) : ℝ) = (i : ℝ) * (k0 : ℝ) := by
      rw [← hk0n]; push_cast; ring
    refine ⟨i * k0n, i * j0 + ⌊-c⌋, ?_, ?_⟩
    · rw [hcast]; push_cast
      have : a + (i : ℝ) * k0 * β - ((i : ℝ) * j0 + ⌊-c⌋) = s + δ / 2 + (c' - i * μ) := by
        rw [hμdef, hηdef]; linarith
      rw [this]; linarith
    · rw [hcast]; push_cast
      have : a + (i : ℝ) * k0 * β - ((i : ℝ) * j0 + ⌊-c⌋) = s + δ / 2 + (c' - i * μ) := by
        rw [hμdef, hηdef]; linarith
      rw [this]; nlinarith
  · set c' := Int.fract c with hc'
    set i := ⌊c' / η⌋₊ with hi
    have hc'0 : 0 ≤ c' := Int.fract_nonneg _
    have hηs : η < δ / 2 := (abs_lt.1 hηsmall).2
    have hi1 : (i : ℝ) * η ≤ c' := (le_div_iff₀ hpos).1 (Nat.floor_le (by positivity))
    have hi2 : c' < ((i : ℝ) + 1) * η := (div_lt_iff₀ hpos).1 (Nat.lt_floor_add_one _)
    have hfl : (⌊c⌋ : ℝ) + c' = c := Int.floor_add_fract c
    have hcast : ((i * k0n : ℕ) : ℝ) = (i : ℝ) * (k0 : ℝ) := by
      rw [← hk0n]; push_cast; ring
    refine ⟨i * k0n, i * j0 - ⌊c⌋, ?_, ?_⟩
    · rw [hcast]; push_cast
      have : a + (i : ℝ) * k0 * β - ((i : ℝ) * j0 - ⌊c⌋) = s + δ / 2 + (i * η - c') := by
        rw [hηdef]; linarith
      rw [this]; nlinarith
    · rw [hcast]; push_cast
      have : a + (i : ℝ) * k0 * β - ((i : ℝ) * j0 - ⌊c⌋) = s + δ / 2 + (i * η - c') := by
        rw [hηdef]; linarith
      rw [this]; linarith

section ergodic2

variable {f t : ℕ → ℝ} {C : ℝ}

/-- Inequality (4) at every point: `g(s + beta) ≤ g(s)`, from the odd
comparison at odd integers whose two logarithmic phases approach `s`
and `s + beta` from the right. -/
theorem gl_mono (hfC : ∀ n : ℕ, 1 ≤ n → |f n| ≤ C / n) (htC : ∀ n : ℕ, 1 ≤ n → |t n| ≤ C / n)
    (hodd : ∀ u : ℕ, 1 ≤ u → H f t (3 * u + 2) ≤ H f t (2 * u + 1)) (s : ℝ) :
    gl f t (s + beta) ≤ gl f t s := by
  have hC := C_nonneg hfC
  refine le_of_forall_pos_le_add fun ε hε => ?_
  obtain ⟨h1, h1pos, hh1⟩ := gl_rc hfC htC s (ε / 3) (by positivity)
  obtain ⟨h2, h2pos, hh2⟩ := gl_rc hfC htC (s + beta) (ε / 3) (by positivity)
  set x := (2 : ℝ) ^ Int.fract s with hxdef
  have hx1 : 1 ≤ x := Real.one_le_rpow (by norm_num) (Int.fract_nonneg s)
  have hxpos : 0 < x := by linarith
  have hlogx : Real.logb 2 x = Int.fract s := Real.logb_rpow (by norm_num) (by norm_num)
  have hsx : (⌊s⌋ : ℝ) + Int.fract s = s := Int.floor_add_fract s
  set u : ℕ → ℕ := fun K => ⌊(2 : ℝ) ^ K * x⌋₊ + 1 with hudef
  have hu1 : ∀ K, (2 : ℝ) ^ K * x < u K := fun K => by
    simp only [hudef]; push_cast; exact Nat.lt_floor_add_one _
  have hu2 : ∀ K, (u K : ℝ) ≤ (2 : ℝ) ^ K * x + 1 := fun K => by
    simp only [hudef]; push_cast
    linarith [Nat.floor_le (show 0 ≤ (2 : ℝ) ^ K * x by positivity)]
  set r1 : ℕ → ℝ := fun K => ((2 * u K + 1 : ℕ) : ℝ) / 2 ^ (K + 1) with hr1
  set r2 : ℕ → ℝ := fun K => ((3 * u K + 2 : ℕ) : ℝ) / (3 * 2 ^ K) with hr2
  have hr1lo : ∀ K, x < r1 K := fun K => by
    simp only [hr1]; rw [lt_div_iff₀ (by positivity), pow_succ]; push_cast
    nlinarith [hu1 K]
  have hr1hi : ∀ K, r1 K ≤ x + 2 / 2 ^ K := fun K => by
    simp only [hr1]; rw [div_le_iff₀ (by positivity), pow_succ]; push_cast
    have e : (x + 2 / 2 ^ K) * (2 ^ K * 2) = 2 * (2 ^ K * x) + 4 := by field_simp; ring
    rw [e]; linarith [hu2 K]
  have hr2lo : ∀ K, x < r2 K := fun K => by
    simp only [hr2]; rw [lt_div_iff₀ (by positivity)]; push_cast
    nlinarith [hu1 K]
  have hr2hi : ∀ K, r2 K ≤ x + 2 / 2 ^ K := fun K => by
    simp only [hr2]; rw [div_le_iff₀ (by positivity)]; push_cast
    have e : (x + 2 / 2 ^ K) * (3 * 2 ^ K) = 3 * (2 ^ K * x) + 6 := by field_simp; ring
    rw [e]; linarith [hu2 K]
  have hpow : Tendsto (fun K : ℕ => (2 : ℝ) / 2 ^ K) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop (tendsto_pow_atTop_atTop_of_one_lt one_lt_two)
  have hup : Tendsto (fun K : ℕ => x + 2 / 2 ^ K) atTop (𝓝 x) := by
    simpa using hpow.const_add x
  have ht1 : Tendsto r1 atTop (𝓝 x) :=
    tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds hup
      (fun K => (hr1lo K).le) hr1hi
  have ht2 : Tendsto r2 atTop (𝓝 x) :=
    tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds hup
      (fun K => (hr2lo K).le) hr2hi
  have hl1 : Tendsto (fun K => Real.logb 2 (r1 K) + ⌊s⌋) atTop (𝓝 s) := by
    have := ((ht1.log hxpos.ne').div_const (Real.log 2)).add_const (⌊s⌋ : ℝ)
    have e : Real.log x / Real.log 2 + ⌊s⌋ = s := by
      rw [← Real.logb, hlogx]; linarith
    rw [e] at this
    exact this
  have hl2 : Tendsto (fun K => Real.logb 2 (r2 K) + ⌊s⌋ + beta) atTop (𝓝 (s + beta)) := by
    have := (((ht2.log hxpos.ne').div_const (Real.log 2)).add_const (⌊s⌋ : ℝ)).add_const beta
    have e : Real.log x / Real.log 2 + ⌊s⌋ + beta = s + beta := by
      rw [← Real.logb, hlogx]; linarith
    rw [e] at this
    exact this
  have hC4 : Tendsto (fun K : ℕ => 4 * C / 2 ^ K) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop (tendsto_pow_atTop_atTop_of_one_lt one_lt_two)
  obtain ⟨K, hK1, hK2, hK3⟩ :=
    ((hl1.eventually_lt_const (show s < s + h1 by linarith)).and
      ((hl2.eventually_lt_const (show s + beta < s + beta + h2 by linarith)).and
        (hC4.eventually_lt_const (show (0 : ℝ) < ε / 3 by positivity)))).exists
  -- the odd integer `N = 2U + 1` and its image `T = 3U + 2`
  set U := u K with hU
  have hU2 : (2 : ℝ) ^ K ≤ U := by
    have := hu1 K; nlinarith
  have hU1 : 1 ≤ U := by
    have : (1 : ℝ) ≤ U := le_trans (one_le_pow₀ (by norm_num)) hU2
    exact_mod_cast this
  have hy1lo : s < Real.logb 2 (r1 K) + ⌊s⌋ := by
    have := Real.logb_lt_logb (b := 2) (by norm_num) hxpos (hr1lo K)
    linarith
  have hy2lo : s + beta < Real.logb 2 (r2 K) + ⌊s⌋ + beta := by
    have := Real.logb_lt_logb (b := 2) (by norm_num) hxpos (hr2lo K)
    linarith
  have A1 := hh1 _ hy1lo hK1
  have A2 := hh2 _ hy2lo hK2
  -- the integer phases
  have hN : 1 ≤ 2 * U + 1 := by omega
  have hT : 1 ≤ 3 * U + 2 := by omega
  have hlogN : Real.logb 2 (r1 K) + ⌊s⌋ + (((K + 1 : ℕ) : ℤ) - ⌊s⌋ : ℤ) =
      Real.logb 2 ((2 * U + 1 : ℕ) : ℝ) := by
    simp only [hr1]
    rw [Real.logb_div (by positivity) (by positivity), Real.logb_pow,
      Real.logb_self_eq_one one_lt_two]
    push_cast; ring
  have hlogT : Real.logb 2 (r2 K) + ⌊s⌋ + beta + (((K + 1 : ℕ) : ℤ) - ⌊s⌋ : ℤ) =
      Real.logb 2 ((3 * U + 2 : ℕ) : ℝ) := by
    simp only [hr2]
    rw [Real.logb_div (by positivity) (by positivity), Real.logb_mul (by norm_num) (by positivity),
      Real.logb_pow, Real.logb_self_eq_one one_lt_two, beta]
    push_cast; ring
  have gN : gl f t (Real.logb 2 (r1 K) + ⌊s⌋) = H f t (2 * U + 1) + W f (2 * U + 1) := by
    rw [← gl_add_int _ (((K + 1 : ℕ) : ℤ) - ⌊s⌋), hlogN, gl_log hfC htC _ hN]
  have gT : gl f t (Real.logb 2 (r2 K) + ⌊s⌋ + beta) = H f t (3 * U + 2) + W f (3 * U + 2) := by
    rw [← gl_add_int _ (((K + 1 : ℕ) : ℤ) - ⌊s⌋), hlogT, gl_log hfC htC _ hT]
  rw [gN] at A1
  rw [gT] at A2
  have WN := W_bound hfC _ hN
  have WT := W_bound hfC _ hT
  have hNb : 2 * C / ((2 * U + 1 : ℕ) : ℝ) ≤ 2 * C / 2 ^ K :=
    div_le_div_of_nonneg_left (by positivity) (by positivity) (by push_cast; linarith)
  have hTb : 2 * C / ((3 * U + 2 : ℕ) : ℝ) ≤ 2 * C / 2 ^ K :=
    div_le_div_of_nonneg_left (by positivity) (by positivity) (by push_cast; linarith)
  have e4 : 4 * C / 2 ^ K = 2 * C / 2 ^ K + 2 * C / 2 ^ K := by ring
  have hodd' := hodd U hU1
  rw [abs_le] at A1 A2 WN WT
  linarith

theorem gl_iter (hfC : ∀ n : ℕ, 1 ≤ n → |f n| ≤ C / n) (htC : ∀ n : ℕ, 1 ≤ n → |t n| ≤ C / n)
    (hodd : ∀ u : ℕ, 1 ≤ u → H f t (3 * u + 2) ≤ H f t (2 * u + 1)) (z : ℝ) :
    ∀ k : ℕ, gl f t (z + k * beta) ≤ gl f t z := by
  intro k
  induction k with
  | zero => simp
  | succ k ih =>
    have := gl_mono hfC htC hodd (z + k * beta)
    rw [show z + ((k + 1 : ℕ) : ℝ) * beta = z + k * beta + beta by push_cast; ring]
    linarith

/-- The limit `g` is constant: `g(s) ≤ g(s')` for all `s, s'`. -/
theorem gl_le (hfC : ∀ n : ℕ, 1 ≤ n → |f n| ≤ C / n) (htC : ∀ n : ℕ, 1 ≤ n → |t n| ≤ C / n)
    (hodd : ∀ u : ℕ, 1 ≤ u → H f t (3 * u + 2) ≤ H f t (2 * u + 1)) (s s' : ℝ) :
    gl f t s ≤ gl f t s' := by
  refine le_of_forall_pos_le_add fun ε hε => ?_
  obtain ⟨h, hpos, hh⟩ := gl_rc hfC htC s (ε / 2) (by positivity)
  obtain ⟨h', hpos', hh'⟩ := gl_rc hfC htC s' (ε / 2) (by positivity)
  set z := s' + h' / 2
  obtain ⟨k, j, hk1, hk2⟩ := fwd_dense irrational_beta z s h hpos
  have A := hh _ hk1 hk2
  have B := hh' z (by simp [z]; linarith) (by simp [z]; linarith)
  have Cq : gl f t (z + k * beta - j) = gl f t (z + k * beta) := by
    have := gl_add_int (f := f) (t := t) (z + k * beta - j) j
    rw [sub_add_cancel] at this
    exact this.symm
  have D := gl_iter hfC htC hodd z k
  rw [Cq] at A
  rw [abs_le] at A B
  linarith

/-- Equation (5): `H(n) = gamma - W(n)` at every positive integer. -/
theorem core (hfC : ∀ n : ℕ, 1 ≤ n → |f n| ≤ C / n) (htC : ∀ n : ℕ, 1 ≤ n → |t n| ≤ C / n)
    (hodd : ∀ u : ℕ, 1 ≤ u → H f t (3 * u + 2) ≤ H f t (2 * u + 1)) :
    ∃ γ : ℝ, ∀ n : ℕ, 1 ≤ n → H f t n + W f n = γ :=
  ⟨gl f t 0, fun n hn => by
    rw [← gl_log hfC htC n hn]
    exact le_antisymm (gl_le hfC htC hodd _ _) (gl_le hfC htC hodd _ _)⟩

end ergodic2

open Polynomial

/-! ### Rational asymptotics -/

theorem eval_eq (R : RatFunc ℝ) (x : ℝ) :
    RatFunc.eval (RingHom.id ℝ) x R = R.num.eval x / R.denom.eval x := rfl

/-- `p(x) / q(x) / x^D` tends to the coefficient of `x^(deg q + D)` in
`p` when `q` is monic and `deg p ≤ deg q + D`. -/
theorem tendsto_div_pow (p q : ℝ[X]) (hq : q.Monic) (D : ℕ)
    (hd : p.natDegree ≤ q.natDegree + D) :
    Tendsto (fun x : ℝ => p.eval x / q.eval x / x ^ D) atTop
      (𝓝 (p.coeff (q.natDegree + D))) := by
  set Q := q * X ^ D with hQ
  have hQm : Q.Monic := hq.mul (monic_X_pow D)
  have hQne : Q ≠ 0 := hQm.ne_zero
  have hQd : Q.natDegree = q.natDegree + D := natDegree_mul_X_pow D hq.ne_zero
  have hfun : (fun x : ℝ => p.eval x / q.eval x / x ^ D) = fun x => p.eval x / Q.eval x := by
    funext x; rw [hQ, eval_mul, eval_pow, eval_X, div_div]
  rw [hfun]
  by_cases h : p.degree = Q.degree
  · have h1 := div_tendsto_atTop_leadingCoeff_div_of_degree_eq p Q h
    have hpn : p.natDegree = Q.natDegree := natDegree_eq_of_degree_eq h
    rw [hQm.leadingCoeff, div_one, leadingCoeff, hpn, hQd] at h1
    exact h1
  · have hlt : p.degree < Q.degree :=
      lt_of_le_of_ne ((degree_le_of_natDegree_le (hd.trans hQd.ge)).trans_eq
        (degree_eq_natDegree hQne).symm) h
    have h1 := div_tendsto_atTop_zero_of_degree_lt p Q hlt
    rw [← hQd, coeff_eq_zero_of_degree_lt (by rwa [← degree_eq_natDegree hQne])]
    exact h1

/-- Along an affine progression `k n + e`, a function with limit `ℓ`
after division by `x^D` gives `ℓ k^D` after division by `n^D`. -/
theorem tendsto_affine {F : ℝ → ℝ} {ℓ : ℝ} {D : ℕ}
    (hF : Tendsto (fun x : ℝ => F x / x ^ D) atTop (𝓝 ℓ)) (k e : ℕ) (hk : 1 ≤ k) :
    Tendsto (fun n : ℕ => F ((k * n + e : ℕ) : ℝ) / (n : ℝ) ^ D) atTop
      (𝓝 (ℓ * (k : ℝ) ^ D)) := by
  have hφ : Tendsto (fun n : ℕ => ((k * n + e : ℕ) : ℝ)) atTop atTop := by
    apply tendsto_natCast_atTop_atTop.comp
    apply tendsto_atTop_mono (fun n => ?_) tendsto_id
    show n ≤ k * n + e
    nlinarith
  have h1 := hF.comp hφ
  have hr : Tendsto (fun n : ℕ => ((k * n + e : ℕ) : ℝ) / n) atTop (𝓝 (k : ℝ)) := by
    have : Tendsto (fun n : ℕ => (k : ℝ) + e / (n : ℝ)) atTop (𝓝 ((k : ℝ) + 0)) :=
      tendsto_const_nhds.add (tendsto_const_div_atTop_nhds_zero_nat (e : ℝ))
    rw [add_zero] at this
    refine this.congr' ?_
    filter_upwards [eventually_ge_atTop 1] with n hn
    have : (n : ℝ) ≠ 0 := Nat.cast_ne_zero.2 (by omega)
    push_cast
    field_simp
  have h2 := h1.mul (hr.pow D)
  refine h2.congr' ?_
  filter_upwards [eventually_ge_atTop 1] with n hn
  have hn' : (n : ℝ) ≠ 0 := Nat.cast_ne_zero.2 (by omega)
  have hφ' : ((k * n + e : ℕ) : ℝ) ≠ 0 := Nat.cast_ne_zero.2 (by positivity)
  simp only [Function.comp]
  rw [div_pow]
  field_simp

/-- For `deg p ≤ deg q`, `x (p(x)/q(x) - c_0)` is eventually bounded
off the poles, `c_0` the constant term at infinity. -/
theorem eventually_bound (p q : ℝ[X]) (hq : q.Monic) (hd : p.natDegree ≤ q.natDegree) :
    ∃ B N : ℝ, ∀ x : ℝ, N ≤ x → q.eval x ≠ 0 →
      |x * (p.eval x / q.eval x - p.coeff q.natDegree)| ≤ B := by
  set c0 := p.coeff q.natDegree with hc0
  set P := (p - C c0 * q) * X with hPdef
  have h1 : (p - C c0 * q).natDegree ≤ q.natDegree :=
    (natDegree_sub_le _ _).trans (max_le hd (natDegree_C_mul_le _ _))
  have h2 : (p - C c0 * q).coeff q.natDegree = 0 := by
    simp [coeff_sub, coeff_C_mul, hq.coeff_natDegree, c0]
  have hP : P.natDegree ≤ q.natDegree + 0 := by
    by_cases h0 : p - C c0 * q = 0
    · simp [P, h0]
    · have h3 : (p - C c0 * q).natDegree ≠ q.natDegree := fun h =>
        h0 (leadingCoeff_eq_zero.1 (by rw [leadingCoeff, h, h2]))
      have := natDegree_mul_le (p := p - C c0 * q) (q := X)
      rw [natDegree_X] at this
      show ((p - C c0 * q) * X).natDegree ≤ q.natDegree + 0
      omega
  have hT := tendsto_div_pow P q hq 0 hP
  simp only [pow_zero, div_one] at hT
  obtain ⟨N, hN⟩ := eventually_atTop.1 (hT.eventually (Metric.ball_mem_nhds _ one_pos))
  refine ⟨|P.coeff (q.natDegree + 0)| + 1, N, fun x hx hqx => ?_⟩
  have h := hN x hx
  rw [Real.dist_eq] at h
  have e : x * (p.eval x / q.eval x - c0) = P.eval x / q.eval x := by
    simp only [P, eval_mul, eval_sub, eval_C, eval_X]
    field_simp
  rw [e]
  calc |P.eval x / q.eval x| = |(P.eval x / q.eval x - P.coeff (q.natDegree + 0)) +
        P.coeff (q.natDegree + 0)| := by ring_nf
    _ ≤ |P.eval x / q.eval x - P.coeff (q.natDegree + 0)| + |P.coeff (q.natDegree + 0)| :=
        abs_add_le _ _
    _ ≤ |P.coeff (q.natDegree + 0)| + 1 := by linarith

/-- The bound `|g(n) - c_0| ≤ B / n` at every positive integer of `S`. -/
theorem bound_nat (R : RatFunc ℝ) (S : ℕ → Prop) (g : ℕ → ℝ) (hR : RestrictsOn S R g)
    (hd : R.num.natDegree ≤ R.denom.natDegree) :
    ∃ B : ℝ, 0 ≤ B ∧ ∀ n : ℕ, 1 ≤ n → S n →
      |g n - R.num.coeff R.denom.natDegree| ≤ B / n := by
  obtain ⟨B, N, hB⟩ := eventually_bound R.num R.denom (RatFunc.monic_denom R) hd
  set c0 := R.num.coeff R.denom.natDegree
  set K := ⌈N⌉₊
  have hsum : 0 ≤ ∑ i ∈ Finset.range K, |(i : ℝ) * (g i - c0)| :=
    Finset.sum_nonneg (fun i _ => abs_nonneg _)
  refine ⟨|B| + ∑ i ∈ Finset.range K, |(i : ℝ) * (g i - c0)|, by positivity, fun n hn hS => ?_⟩
  have hnpos : (0 : ℝ) < n := by exact_mod_cast hn
  rw [le_div_iff₀ hnpos]
  have key : |(n : ℝ) * (g n - c0)| ≤ |B| + ∑ i ∈ Finset.range K, |(i : ℝ) * (g i - c0)| := by
    by_cases hnK : n < K
    · have := Finset.single_le_sum (f := fun i : ℕ => |(i : ℝ) * (g i - c0)|)
        (fun i _ => abs_nonneg _) (Finset.mem_range.2 hnK)
      linarith [abs_nonneg B]
    · have hNn : N ≤ n := le_trans (Nat.le_ceil N) (by exact_mod_cast not_lt.1 hnK)
      obtain ⟨hden, hval⟩ := hR n hn hS
      have := hB n hNn hden
      rw [hval, eval_eq]
      linarith [le_abs_self B]
  rw [abs_mul, abs_of_pos hnpos] at key
  linarith

/-- A rational function tending to zero has `deg num < deg denom`. -/
theorem tz_deg (R : RatFunc ℝ) (hT : TendsToZero R) :
    R.num.natDegree ≤ R.denom.natDegree ∧ R.num.coeff R.denom.natDegree = 0 := by
  have hq := RatFunc.monic_denom R
  have hlt : R.num.degree < R.denom.degree :=
    (div_tendsto_atTop_zero_iff_degree_lt R.num R.denom hq.ne_zero).1 hT
  exact ⟨natDegree_le_natDegree hlt.le,
    coeff_eq_zero_of_degree_lt (hlt.trans_eq (degree_eq_natDegree hq.ne_zero))⟩

/-- A function agreeing with a rational function tending to zero is
`O(1/n)`. -/
theorem bound_of_tz (R : RatFunc ℝ) (hT : TendsToZero R) (S : ℕ → Prop) (g : ℕ → ℝ)
    (hR : RestrictsOn S R g) : ∃ B : ℝ, 0 ≤ B ∧ ∀ n : ℕ, 1 ≤ n → S n → |g n| ≤ B / n := by
  obtain ⟨hd, hc⟩ := tz_deg R hT
  obtain ⟨B, hB0, hB⟩ := bound_nat R S g hR hd
  exact ⟨B, hB0, fun n hn hS => by simpa [hc] using hB n hn hS⟩

/-- Section 5's rigidity input: a nonzero rational function tending to
zero and nonnegative at arbitrarily large points is eventually strictly
decreasing along every ratio at least `3/2`. -/
theorem eventually_decr (R : RatFunc ℝ) (hR0 : R ≠ 0) (hT : TendsToZero R)
    (hfreq : ∀ N : ℝ, ∃ x : ℝ, N ≤ x ∧ 0 ≤ RatFunc.eval (RingHom.id ℝ) x R) :
    ∃ X0 : ℝ, ∀ x y : ℝ, X0 ≤ x → 3 / 2 * x ≤ y →
      RatFunc.eval (RingHom.id ℝ) y R < RatFunc.eval (RingHom.id ℝ) x R := by
  set p := R.num with hpdef
  set q := R.denom with hqdef
  have hq := RatFunc.monic_denom R
  have hp0 : p ≠ 0 := fun h => hR0 (RatFunc.num_eq_zero_iff.1 h)
  have hlt : p.degree < q.degree :=
    (div_tendsto_atTop_zero_iff_degree_lt p q hq.ne_zero).1 hT
  have hnd : p.natDegree < q.natDegree := natDegree_lt_natDegree hp0 hlt
  set s := q.natDegree - p.natDegree with hs
  have hs1 : 1 ≤ s := by omega
  set P := p * X ^ s with hPdef
  have hPd : P.natDegree = q.natDegree := by rw [natDegree_mul_X_pow s hp0]; omega
  have hPdeg : P.degree = q.degree := by
    rw [degree_eq_natDegree (mul_ne_zero hp0 (pow_ne_zero _ X_ne_zero)),
      degree_eq_natDegree hq.ne_zero, hPd]
  have hlim := div_tendsto_atTop_leadingCoeff_div_of_degree_eq P q hPdeg
  rw [hq.leadingCoeff, div_one, leadingCoeff_mul_X_pow] at hlim
  set d := p.leadingCoeff with hddef
  have hd0 : d ≠ 0 := leadingCoeff_ne_zero.2 hp0
  have hev : ∀ x : ℝ, P.eval x / q.eval x = x ^ s * RatFunc.eval (RingHom.id ℝ) x R := by
    intro x
    rw [eval_eq]
    simp only [P, eval_mul, eval_pow, eval_X]
    ring
  simp_rw [hev] at hlim
  have hdpos : 0 < d := by
    by_contra hneg
    have hdn : d < 0 := lt_of_le_of_ne (not_lt.1 hneg) hd0
    obtain ⟨N, hN⟩ := eventually_atTop.1
      ((hlim.eventually_lt_const (show d < d / 2 by linarith)).and (eventually_gt_atTop 0))
    obtain ⟨x, hx, hx0⟩ := hfreq N
    obtain ⟨h1, h2⟩ := hN x hx
    have : 0 ≤ x ^ s * RatFunc.eval (RingHom.id ℝ) x R := mul_nonneg (pow_pos h2 s).le hx0
    linarith
  obtain ⟨X0, hX0⟩ := eventually_atTop.1
    ((hlim.eventually (Ioo_mem_nhds (show 5 * d / 6 < d by linarith)
      (show d < 7 * d / 6 by linarith))).and (eventually_ge_atTop (1 : ℝ)))
  refine ⟨X0, fun x y hx hy => ?_⟩
  obtain ⟨⟨hx1, hx2⟩, hx3⟩ := hX0 x hx
  have hyX : X0 ≤ y := by linarith
  obtain ⟨⟨hy1, hy2⟩, hy3⟩ := hX0 y hyX
  set Rx := RatFunc.eval (RingHom.id ℝ) x R
  set Ry := RatFunc.eval (RingHom.id ℝ) y R
  have hxs : 0 < x ^ s := pow_pos (by linarith) s
  have hys : 3 / 2 * x ^ s ≤ y ^ s := by
    calc 3 / 2 * x ^ s ≤ (3 / 2) ^ s * x ^ s :=
          mul_le_mul_of_nonneg_right (le_self_pow₀ (by norm_num) (by omega)) hxs.le
      _ = (3 / 2 * x) ^ s := by rw [mul_pow]
      _ ≤ y ^ s := pow_le_pow_left₀ (by linarith) hy s
  have hRy : 0 < Ry := by
    by_contra h
    push Not at h
    have : y ^ s * Ry ≤ 0 := mul_nonpos_of_nonneg_of_nonpos (pow_pos (by linarith) s).le h
    linarith
  have h1 : 3 / 2 * x ^ s * Ry ≤ y ^ s * Ry := mul_le_mul_of_nonneg_right hys hRy.le
  by_contra hge
  push Not at hge
  have h2 : x ^ s * Rx ≤ x ^ s * Ry := mul_le_mul_of_nonneg_left hge hxs.le
  nlinarith

/-- A rational function vanishing at every positive integer is zero. -/
theorem ratfunc_eq_zero (R : RatFunc ℝ) (g : ℕ → ℝ) (hR : RestrictsOn (fun _ => True) R g)
    (h0 : ∀ n : ℕ, 1 ≤ n → g n = 0) : R = 0 := by
  rw [← RatFunc.num_eq_zero_iff]
  apply Polynomial.eq_zero_of_infinite_isRoot
  apply Set.infinite_of_injective_forall_mem (f := fun n : ℕ => ((n + 1 : ℕ) : ℝ))
  · intro a b h
    simpa using h
  · intro n
    obtain ⟨hd, hv⟩ := hR (n + 1) (by omega) trivial
    rw [h0 _ (by omega), eval_eq] at hv
    simp only [Set.mem_ofPred_eq, IsRoot]
    exact (div_eq_zero_iff.1 hv.symm).resolve_right hd

/-! ### Section 6: proper rational costs with a finite residue phase -/

theorem modeq_of_dvd {m a b : ℕ} (ha : m ∣ a + 1) (hb : m ∣ b + 1) : a ≡ b [MOD m] :=
  Nat.ModEq.add_right_cancel' 1
    ((Nat.modEq_zero_iff_dvd.2 ha).trans (Nat.modEq_zero_iff_dvd.2 hb).symm)

theorem zmod_neg_one_iff (m n : ℕ) : (n : ℤ) ≡ -1 [ZMOD m] ↔ m ∣ n + 1 := by
  rw [Int.modEq_iff_dvd, show (-1 : ℤ) - n = -((n + 1 : ℕ) : ℤ) by push_cast; ring, dvd_neg,
    Int.natCast_dvd_natCast]

theorem one_le_two_pow_mul (j n : ℕ) (hn : 1 ≤ n) : 1 ≤ 2 ^ j * n :=
  Nat.one_le_iff_ne_zero.mpr (by positivity)

section tailsec

variable {f t : ℕ → ℝ} {C : ℝ}

/-- The dyadic tail vanishes on the class of `-1`: otherwise some
residue on the doubling orbit of `-1` carries an eventually strictly
decreasing cost, which makes `W(3u+2) < W(2u+1)` and contradicts the
odd comparison through equation (5). -/
theorem tail_zero (m : ℕ) (hm : 1 ≤ m)
    (hfC : ∀ n : ℕ, 1 ≤ n → |f n| ≤ C / n) (htC : ∀ n : ℕ, 1 ≤ n → |t n| ≤ C / n)
    (hodd : ∀ u : ℕ, 1 ≤ u → H f t (3 * u + 2) ≤ H f t (2 * u + 1))
    (hf0 : ∀ n : ℕ, 1 ≤ n → 0 ≤ f n) (X0 : ℕ)
    (hdich : ∀ r : ℕ, r < m → (∀ n : ℕ, 1 ≤ n → n % m = r → f n = 0) ∨
      (∀ x y : ℕ, 1 ≤ x → X0 ≤ x → x % m = r → y % m = r → 3 * x ≤ 2 * y → f y < f x)) :
    ∀ n : ℕ, 1 ≤ n → m ∣ n + 1 → W f n = 0 := by
  obtain ⟨γ, hγ⟩ := core hfC htC hodd
  intro n0 hn0 hdiv
  by_contra hne
  obtain ⟨j0, hj0⟩ : ∃ j, f (2 ^ j * n0) ≠ 0 := by
    by_contra hall
    push Not at hall
    apply hne
    simp [W, hall]
  set r0 := (2 ^ j0 * n0) % m with hr0
  have hr0m : r0 < m := Nat.mod_lt _ (by omega)
  rcases hdich r0 hr0m with hz | hdec0
  · exact hj0 (hz _ (one_le_two_pow_mul j0 n0 hn0) rfl)
  set u := m * (X0 + 2) - 1 with hu
  have hmu : m * (X0 + 2) ≥ X0 + 2 := by nlinarith
  have hu1 : 1 ≤ u := by omega
  have hX : X0 ≤ u := by omega
  have hu' : u + 1 = m * (X0 + 2) := by omega
  have hd1 : m ∣ (2 * u + 1) + 1 :=
    ⟨2 * (X0 + 2), by rw [show 2 * u + 1 + 1 = 2 * (u + 1) by ring, hu']; ring⟩
  have hd2 : m ∣ (3 * u + 2) + 1 :=
    ⟨3 * (X0 + 2), by rw [show 3 * u + 2 + 1 = 3 * (u + 1) by ring, hu']; ring⟩
  have hmod1 : ∀ j, (2 ^ j * (3 * u + 2)) % m = (2 ^ j * (2 * u + 1)) % m := fun j =>
    Nat.ModEq.mul_left _ (modeq_of_dvd hd2 hd1)
  have hmod0 : (2 ^ j0 * (2 * u + 1)) % m = r0 := Nat.ModEq.mul_left _ (modeq_of_dvd hd1 hdiv)
  have h3 : ∀ j, 3 * (2 ^ j * (2 * u + 1)) ≤ 2 * (2 ^ j * (3 * u + 2)) := by
    intro j
    rw [show 3 * (2 ^ j * (2 * u + 1)) = 2 ^ j * (6 * u + 3) by ring,
      show 2 * (2 ^ j * (3 * u + 2)) = 2 ^ j * (6 * u + 4) by ring]
    exact Nat.mul_le_mul_left _ (by omega)
  have hXj : ∀ j, X0 ≤ 2 ^ j * (2 * u + 1) := fun j =>
    le_trans (by omega : X0 ≤ 2 * u + 1) (Nat.le_mul_of_pos_left _ (by positivity))
  have hle : ∀ j, f (2 ^ j * (3 * u + 2)) ≤ f (2 ^ j * (2 * u + 1)) := by
    intro j
    have hrm : (2 ^ j * (2 * u + 1)) % m < m := Nat.mod_lt _ (by omega)
    rcases hdich _ hrm with hz | hdec
    · rw [hz _ (one_le_two_pow_mul j _ (by omega)) (hmod1 j),
        hz _ (one_le_two_pow_mul j _ (by omega)) rfl]
    · exact (hdec _ _ (one_le_two_pow_mul j _ (by omega)) (hXj j) rfl (hmod1 j) (h3 j)).le
  have hlt : f (2 ^ j0 * (3 * u + 2)) < f (2 ^ j0 * (2 * u + 1)) :=
    hdec0 _ _ (one_le_two_pow_mul j0 _ (by omega)) (hXj j0) hmod0 ((hmod1 j0).trans hmod0) (h3 j0)
  have hW : W f (3 * u + 2) < W f (2 * u + 1) :=
    Summable.tsum_lt_tsum_of_nonneg (fun j => hf0 _ (one_le_two_pow_mul j _ (by omega))) hle hlt
      (summable_tail hfC _ (by omega))
  have e1 := hγ (2 * u + 1) (by omega)
  have e2 := hγ (3 * u + 2) (by omega)
  have := hodd u hu1
  linarith

end tailsec

/-- A uniform `C / n` bound from residue-class rational functions
tending to zero. -/
theorem uniform_bound (m : ℕ) (hm : 1 ≤ m) (g : ℕ → ℝ)
    (hcls : ∀ r : ℕ, r < m → ClassRational m r g) :
    ∃ C : ℝ, ∀ n : ℕ, 1 ≤ n → |g n| ≤ C / n := by
  have : ∀ r : ℕ, ∃ B : ℝ, 0 ≤ B ∧ (r < m → ∀ n : ℕ, 1 ≤ n → n % m = r → |g n| ≤ B / n) := by
    intro r
    by_cases hr : r < m
    · obtain ⟨R, hT, hR⟩ := hcls r hr
      obtain ⟨B, hB0, hB⟩ := bound_of_tz R hT _ g hR
      exact ⟨B, hB0, fun _ => hB⟩
    · exact ⟨0, le_rfl, fun h => absurd h hr⟩
  choose B hB0 hB using this
  refine ⟨∑ r ∈ Finset.range m, B r, fun n hn => ?_⟩
  have hr : n % m < m := Nat.mod_lt _ (by omega)
  refine (hB _ hr n hn rfl).trans ?_
  apply div_le_div_of_nonneg_right _ (by positivity)
  exact Finset.single_le_sum (fun r _ => hB0 r) (Finset.mem_range.2 hr)

/-- On each residue class, a nonnegative function agreeing with a
rational function tending to zero either vanishes on the class or is
eventually strictly decreasing along ratios at least `3/2`. -/
theorem dich_of_class (m : ℕ) (hm : 1 ≤ m) (g : ℕ → ℝ) (hg0 : ∀ n : ℕ, 1 ≤ n → 0 ≤ g n)
    (hcls : ∀ r : ℕ, r < m → ClassRational m r g) :
    ∃ X0 : ℕ, ∀ r : ℕ, r < m → (∀ n : ℕ, 1 ≤ n → n % m = r → g n = 0) ∨
      (∀ x y : ℕ, 1 ≤ x → X0 ≤ x → x % m = r → y % m = r → 3 * x ≤ 2 * y → g y < g x) := by
  have : ∀ r : ℕ, ∃ X0 : ℕ, r < m → (∀ n : ℕ, 1 ≤ n → n % m = r → g n = 0) ∨
      (∀ x y : ℕ, 1 ≤ x → X0 ≤ x → x % m = r → y % m = r → 3 * x ≤ 2 * y → g y < g x) := by
    intro r
    by_cases hr : r < m
    · obtain ⟨R, hT, hR⟩ := hcls r hr
      by_cases hR0 : R = 0
      · refine ⟨0, fun _ => Or.inl fun n hn hnr => ?_⟩
        rw [(hR n hn hnr).2, hR0, RatFunc.eval_zero]
      · have hfreq : ∀ N : ℝ, ∃ x : ℝ, N ≤ x ∧ 0 ≤ RatFunc.eval (RingHom.id ℝ) x R := by
          intro N
          have hk : ⌈N⌉₊ + 1 ≤ m * (⌈N⌉₊ + 1) := by nlinarith
          have hn1 : 1 ≤ m * (⌈N⌉₊ + 1) + r := by omega
          have hnr : (m * (⌈N⌉₊ + 1) + r) % m = r := by simp [Nat.mod_eq_of_lt hr]
          refine ⟨((m * (⌈N⌉₊ + 1) + r : ℕ) : ℝ), ?_, ?_⟩
          · have : (⌈N⌉₊ : ℝ) ≤ ((m * (⌈N⌉₊ + 1) + r : ℕ) : ℝ) := by
              exact_mod_cast (show ⌈N⌉₊ ≤ m * (⌈N⌉₊ + 1) + r by omega)
            exact (Nat.le_ceil N).trans this
          · rw [← (hR _ hn1 hnr).2]
            exact hg0 _ hn1
        obtain ⟨X, hX⟩ := eventually_decr R hR0 hT hfreq
        refine ⟨⌈X⌉₊, fun _ => Or.inr fun x y hx hxX hxr hyr hxy => ?_⟩
        have hy1 : 1 ≤ y := by omega
        rw [(hR x hx hxr).2, (hR y hy1 hyr).2]
        apply hX
        · exact (Nat.le_ceil X).trans (by exact_mod_cast hxX)
        · have : ((3 * x : ℕ) : ℝ) ≤ ((2 * y : ℕ) : ℝ) := by exact_mod_cast hxy
          push_cast at this
          linarith
    · exact ⟨0, fun h => absurd h hr⟩
  choose X0 hX0 using this
  refine ⟨∑ r ∈ Finset.range m, X0 r, fun r hr => ?_⟩
  rcases hX0 r hr with h | h
  · exact Or.inl h
  · exact Or.inr fun x y hx hxX => h x y hx (le_trans (Finset.single_le_sum
      (fun _ _ => Nat.zero_le _) (Finset.mem_range.2 hr)) hxX)

/-- Part (ii). -/
theorem partII_holds {f t a b c : ℕ → ℝ} (hyp : Hyp f t a b c) : partII f t a b c := by
  intro m hm hcls
  have hf0 : ∀ n : ℕ, 1 ≤ n → 0 ≤ f n := fun n hn => (hyp.1 n hn).2.2.2.2.2.2.1
  obtain ⟨Cf, hCf⟩ := uniform_bound m hm f (fun r hr => (hcls r hr).1)
  obtain ⟨Ct, hCt⟩ := uniform_bound m hm t (fun r hr => (hcls r hr).2.1)
  have hfC : ∀ n : ℕ, 1 ≤ n → |f n| ≤ max Cf Ct / n := fun n hn =>
    (hCf n hn).trans (div_le_div_of_nonneg_right (le_max_left _ _) (by positivity))
  have htC : ∀ n : ℕ, 1 ≤ n → |t n| ≤ max Cf Ct / n := fun n hn =>
    (hCt n hn).trans (div_le_div_of_nonneg_right (le_max_right _ _) (by positivity))
  have hodd : ∀ u : ℕ, 1 ≤ u → H f t (3 * u + 2) ≤ H f t (2 * u + 1) := fun u hu =>
    odd_le hyp u hu
  obtain ⟨X0, hdich⟩ := dich_of_class m hm f hf0 (fun r hr => (hcls r hr).1)
  have hW := tail_zero m hm hfC htC hodd hf0 X0 hdich
  obtain ⟨γ, hγ⟩ := core hfC htC hodd
  have main : ∀ n : ℕ, 1 ≤ n → (n : ℤ) ≡ -1 [ZMOD m] → f n = 0 ∧ t n = c n := by
    intro n hn hmod
    rw [zmod_neg_one_iff] at hmod
    have hWn := hW n hn hmod
    refine ⟨?_, ?_⟩
    · have hle : f (2 ^ 0 * n) ≤ W f n :=
        (summable_tail hfC n hn).le_tsum 0 (fun j _ => hf0 _ (one_le_two_pow_mul j n hn))
      rw [pow_zero, one_mul] at hle
      linarith [hf0 n hn]
    · have h1 := hW (2 * n + 1) (by omega)
        (by rw [show 2 * n + 1 + 1 = 2 * (n + 1) by ring]; exact hmod.mul_left 2)
      have h2 := hW (3 * n + 2) (by omega)
        (by rw [show 3 * n + 2 + 1 = 3 * (n + 1) by ring]; exact hmod.mul_left 3)
      have e1 := hγ (2 * n + 1) (by omega)
      have e2 := hγ (3 * n + 2) (by omega)
      have := odd_cmp hyp n hn
      have := (hyp.1 n hn).2.2.2.2.2.2.2
      linarith
  have hn : 1 ≤ 2 * m - 1 := by omega
  have hmod : ((2 * m - 1 : ℕ) : ℤ) ≡ -1 [ZMOD m] :=
    (zmod_neg_one_iff _ _).2 ⟨2, by omega⟩
  refine ⟨main, fun hall => ?_, fun hall => ?_⟩
  · have := hall _ hn hmod
    rw [(main _ hn hmod).1] at this
    exact lt_irrefl _ this
  · have := hall _ hn hmod
    rw [(main _ hn hmod).2] at this
    exact lt_irrefl _ this

/-! ### Sections 2-3: growing and constant parts in part (i) -/

theorem lim_nonneg {s : ℕ → ℝ} {L : ℝ} (hs : Tendsto s atTop (𝓝 L))
    (h : ∀ n : ℕ, 1 ≤ n → 0 ≤ s n) : 0 ≤ L :=
  ge_of_tendsto hs (eventually_atTop.2 ⟨1, h⟩)

/-- An agreeing function along `k n + e`, divided by `n^D`, tends to the
coefficient of `x^(deg denom + D)` times `k^D`. -/
theorem lim_affine (R : RatFunc ℝ) (g : ℕ → ℝ) (hR : RestrictsOn (fun _ => True) R g) (D : ℕ)
    (hd : R.num.natDegree ≤ R.denom.natDegree + D) (k e : ℕ) (hk : 1 ≤ k) :
    Tendsto (fun n : ℕ => g (k * n + e) / (n : ℝ) ^ D) atTop
      (𝓝 (R.num.coeff (R.denom.natDegree + D) * (k : ℝ) ^ D)) := by
  have h := tendsto_affine (F := fun x => R.num.eval x / R.denom.eval x)
    (tendsto_div_pow R.num R.denom (RatFunc.monic_denom R) D hd) k e hk
  refine h.congr' ?_
  filter_upwards [eventually_ge_atTop 1] with n hn
  have hkn := Nat.mul_le_mul hk hn
  rw [(hR (k * n + e) (by omega) trivial).2, eval_eq]

/-- The six carry comparisons and the two dynamic comparisons, divided
by `n^D` and passed to the limit (coefficients `u = 2^D`, `v = 3^D`). -/
theorem lim_ineqs {f t a b c : ℕ → ℝ} (hyp : Hyp f t a b c) (D : ℕ) {lf lt la lb lc : ℝ}
    (hf : ∀ k e : ℕ, 1 ≤ k →
      Tendsto (fun n : ℕ => f (k * n + e) / (n : ℝ) ^ D) atTop (𝓝 (lf * (k : ℝ) ^ D)))
    (ht : ∀ k e : ℕ, 1 ≤ k →
      Tendsto (fun n : ℕ => t (k * n + e) / (n : ℝ) ^ D) atTop (𝓝 (lt * (k : ℝ) ^ D)))
    (ha : ∀ k e : ℕ, 1 ≤ k →
      Tendsto (fun n : ℕ => a (k * n + e) / (n : ℝ) ^ D) atTop (𝓝 (la * (k : ℝ) ^ D)))
    (hb : ∀ k e : ℕ, 1 ≤ k →
      Tendsto (fun n : ℕ => b (k * n + e) / (n : ℝ) ^ D) atTop (𝓝 (lb * (k : ℝ) ^ D)))
    (hc : ∀ k e : ℕ, 1 ≤ k →
      Tendsto (fun n : ℕ => c (k * n + e) / (n : ℝ) ^ D) atTop (𝓝 (lc * (k : ℝ) ^ D))) :
    lf + 2 ^ D * la ≥ la + 3 ^ D * lf ∧
    lf + 2 ^ D * lb ≥ la + 3 ^ D * lt ∧
    lf + 2 ^ D * lc ≥ lb + 3 ^ D * lf ∧
    lt + 2 ^ D * la ≥ lb + 3 ^ D * lt ∧
    lt + 2 ^ D * lb ≥ lc + 3 ^ D * lf ∧
    lt + 2 ^ D * lc ≥ lc + 3 ^ D * lt ∧
    lf ≥ 0 ∧ lt ≥ lc := by
  have f1 : Tendsto (fun n : ℕ => f n / (n : ℝ) ^ D) atTop (𝓝 lf) := by
    simpa using hf 1 0 le_rfl
  have t1 : Tendsto (fun n : ℕ => t n / (n : ℝ) ^ D) atTop (𝓝 lt) := by
    simpa using ht 1 0 le_rfl
  have a1 : Tendsto (fun n : ℕ => a n / (n : ℝ) ^ D) atTop (𝓝 la) := by
    simpa using ha 1 0 le_rfl
  have b1 : Tendsto (fun n : ℕ => b n / (n : ℝ) ^ D) atTop (𝓝 lb) := by
    simpa using hb 1 0 le_rfl
  have c1 : Tendsto (fun n : ℕ => c n / (n : ℝ) ^ D) atTop (𝓝 lc) := by
    simpa using hc 1 0 le_rfl
  have a20 : Tendsto (fun n : ℕ => a (2 * n) / (n : ℝ) ^ D) atTop (𝓝 (la * 2 ^ D)) := by
    simpa using ha 2 0 (by norm_num)
  have b20 : Tendsto (fun n : ℕ => b (2 * n) / (n : ℝ) ^ D) atTop (𝓝 (lb * 2 ^ D)) := by
    simpa using hb 2 0 (by norm_num)
  have c20 : Tendsto (fun n : ℕ => c (2 * n) / (n : ℝ) ^ D) atTop (𝓝 (lc * 2 ^ D)) := by
    simpa using hc 2 0 (by norm_num)
  have a21 : Tendsto (fun n : ℕ => a (2 * n + 1) / (n : ℝ) ^ D) atTop (𝓝 (la * 2 ^ D)) := by
    simpa using ha 2 1 (by norm_num)
  have b21 : Tendsto (fun n : ℕ => b (2 * n + 1) / (n : ℝ) ^ D) atTop (𝓝 (lb * 2 ^ D)) := by
    simpa using hb 2 1 (by norm_num)
  have c21 : Tendsto (fun n : ℕ => c (2 * n + 1) / (n : ℝ) ^ D) atTop (𝓝 (lc * 2 ^ D)) := by
    simpa using hc 2 1 (by norm_num)
  have f30 : Tendsto (fun n : ℕ => f (3 * n) / (n : ℝ) ^ D) atTop (𝓝 (lf * 3 ^ D)) := by
    simpa using hf 3 0 (by norm_num)
  have t30 : Tendsto (fun n : ℕ => t (3 * n) / (n : ℝ) ^ D) atTop (𝓝 (lt * 3 ^ D)) := by
    simpa using ht 3 0 (by norm_num)
  have f31 : Tendsto (fun n : ℕ => f (3 * n + 1) / (n : ℝ) ^ D) atTop (𝓝 (lf * 3 ^ D)) := by
    simpa using hf 3 1 (by norm_num)
  have t31 : Tendsto (fun n : ℕ => t (3 * n + 1) / (n : ℝ) ^ D) atTop (𝓝 (lt * 3 ^ D)) := by
    simpa using ht 3 1 (by norm_num)
  have f32 : Tendsto (fun n : ℕ => f (3 * n + 2) / (n : ℝ) ^ D) atTop (𝓝 (lf * 3 ^ D)) := by
    simpa using hf 3 2 (by norm_num)
  have t32 : Tendsto (fun n : ℕ => t (3 * n + 2) / (n : ℝ) ^ D) atTop (𝓝 (lt * 3 ^ D)) := by
    simpa using ht 3 2 (by norm_num)
  have i1 := lim_nonneg ((f1.add a20).sub (a1.add f30)) (fun n hn => by
    have h := (hyp.1 n hn).1
    simp only [← add_div, ← sub_div]
    exact div_nonneg (by linarith) (by positivity))
  have i2 := lim_nonneg ((f1.add b20).sub (a1.add t30)) (fun n hn => by
    have h := (hyp.1 n hn).2.1
    simp only [← add_div, ← sub_div]
    exact div_nonneg (by linarith) (by positivity))
  have i3 := lim_nonneg ((f1.add c20).sub (b1.add f31)) (fun n hn => by
    have h := (hyp.1 n hn).2.2.1
    simp only [← add_div, ← sub_div]
    exact div_nonneg (by linarith) (by positivity))
  have i4 := lim_nonneg ((t1.add a21).sub (b1.add t31)) (fun n hn => by
    have h := (hyp.1 n hn).2.2.2.1
    simp only [← add_div, ← sub_div]
    exact div_nonneg (by linarith) (by positivity))
  have i5 := lim_nonneg ((t1.add b21).sub (c1.add f32)) (fun n hn => by
    have h := (hyp.1 n hn).2.2.2.2.1
    simp only [← add_div, ← sub_div]
    exact div_nonneg (by linarith) (by positivity))
  have i6 := lim_nonneg ((t1.add c21).sub (c1.add t32)) (fun n hn => by
    have h := (hyp.1 n hn).2.2.2.2.2.1
    simp only [← add_div, ← sub_div]
    exact div_nonneg (by linarith) (by positivity))
  have i7 := lim_nonneg f1 (fun n hn => by
    have h := (hyp.1 n hn).2.2.2.2.2.2.1
    exact div_nonneg h (by positivity))
  have i8 := lim_nonneg (t1.sub c1) (fun n hn => by
    have h := (hyp.1 n hn).2.2.2.2.2.2.2
    simp only [← sub_div]
    exact div_nonneg (by linarith) (by positivity))
  refine ⟨by linarith, by linarith, by linarith, by linarith, by linarith, by linarith,
    by linarith, by linarith⟩

/-- Section 2: at a growing degree `D ≥ 1` all five leading
coefficients vanish. -/
theorem lead_zero (D : ℕ) (hD : 1 ≤ D) {lf lt la lb lc : ℝ}
    (h : lf + 2 ^ D * la ≥ la + 3 ^ D * lf ∧
      lf + 2 ^ D * lb ≥ la + 3 ^ D * lt ∧
      lf + 2 ^ D * lc ≥ lb + 3 ^ D * lf ∧
      lt + 2 ^ D * la ≥ lb + 3 ^ D * lt ∧
      lt + 2 ^ D * lb ≥ lc + 3 ^ D * lf ∧
      lt + 2 ^ D * lc ≥ lc + 3 ^ D * lt ∧
      lf ≥ 0 ∧ lt ≥ lc) :
    lf = 0 ∧ lt = 0 ∧ la = 0 ∧ lb = 0 ∧ lc = 0 := by
  obtain ⟨c1, c2, c3, -, c5, c6, hf, htc⟩ := h
  set u : ℝ := 2 ^ D with hu
  set v : ℝ := 3 ^ D with hv
  have hu2 : 2 ≤ u := by
    calc (2 : ℝ) = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ D := pow_le_pow_right₀ (by norm_num) hD
  have huv : u + 1 ≤ v := by
    have h23 : 2 ^ D < 3 ^ D := Nat.pow_lt_pow_left (by norm_num) (by omega)
    have : ((2 ^ D + 1 : ℕ) : ℝ) ≤ ((3 ^ D : ℕ) : ℝ) := by exact_mod_cast h23
    push_cast at this
    linarith
  have ht0 : lt ≤ 0 := by
    by_contra hpos
    push Not at hpos
    have h1 := mul_le_mul_of_nonneg_left htc (by linarith : (0 : ℝ) ≤ u - 1)
    have h2 := mul_pos (by linarith : (0 : ℝ) < v - u) hpos
    nlinarith
  have hc0 : lc ≤ 0 := by linarith
  have k1 := mul_le_mul_of_nonneg_left (show lb ≤ lf + u * lc - v * lf by linarith)
    (by linarith : (0 : ℝ) ≤ u)
  have P1 : (u * u - 1) * lc ≤ 0 := mul_nonpos_of_nonneg_of_nonpos (by nlinarith) hc0
  have P2 : 0 ≤ (u * v - u + v) * lf := mul_nonneg (by nlinarith) hf
  have key : 0 ≤ lt + (u * u - 1) * lc - (u * v - u + v) * lf := by nlinarith
  have hlt : lt = 0 := by linarith
  have hlc : lc = 0 := by
    have : (u * u - 1) * lc = 0 := by linarith
    rcases mul_eq_zero.1 this with h | h
    · nlinarith
    · exact h
  have hlf : lf = 0 := by
    have : (u * v - u + v) * lf = 0 := by linarith
    rcases mul_eq_zero.1 this with h | h
    · nlinarith
    · exact h
  subst hlt hlc hlf
  have hlb : lb = 0 := by
    have h1 : lb ≤ 0 := by linarith
    have h2 : 0 ≤ u * lb := by linarith
    have h3 : 0 ≤ lb := (mul_nonneg_iff_of_pos_left (by linarith)).1 h2
    linarith
  subst hlb
  have hla : la = 0 := by
    have h1 : la ≤ 0 := by linarith
    have h2 : 0 ≤ (u - 1) * la := by linarith
    have h3 : 0 ≤ la := (mul_nonneg_iff_of_pos_left (by linarith)).1 h2
    linarith
  exact ⟨rfl, rfl, hla, rfl, rfl⟩

section logs

variable {f t a b c : ℕ → ℝ}

/-- `H(n) ≥ U ⌊log_2 n⌋ - 2B` when both binary costs are at least
`U - B/n`. -/
theorem H_lower {U B : ℝ} (hB : 0 ≤ B) (hf : ∀ n : ℕ, 1 ≤ n → U - B / n ≤ f n)
    (ht : ∀ n : ℕ, 1 ≤ n → U - B / n ≤ t n) :
    ∀ n : ℕ, 1 ≤ n → U * Nat.log 2 n - 2 * B + 2 * B / 2 ^ Nat.log 2 n ≤ H f t n := by
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
  intro hn
  rcases Nat.lt_or_ge n 2 with h2 | h2
  · have : n = 1 := by omega
    subst this
    simp [H_one]
  · obtain ⟨m, rfl | rfl⟩ := Nat.even_or_odd' n
    · have hm : 1 ≤ m := by omega
      have hlog : Nat.log 2 (2 * m) = Nat.log 2 m + 1 := by
        rw [Nat.log_of_one_lt_of_le one_lt_two (by omega), Nat.mul_div_cancel_left m two_pos]
      have ihm := ih m (by omega) hm
      have hpm : (2 : ℝ) ^ Nat.log 2 m ≤ m := by exact_mod_cast Nat.pow_log_le_self 2 (by omega)
      have hbm : B / m ≤ B / 2 ^ Nat.log 2 m := div_le_div_of_nonneg_left hB (by positivity) hpm
      have hfm := hf m hm
      rw [H_two_mul m hm, hlog]
      have e : 2 * B / (2 : ℝ) ^ (Nat.log 2 m + 1) = B / 2 ^ Nat.log 2 m := by
        rw [pow_succ]; field_simp
      rw [e]
      have e2 : 2 * B / (2 : ℝ) ^ Nat.log 2 m = 2 * (B / 2 ^ Nat.log 2 m) := by ring
      rw [e2] at ihm
      push_cast
      nlinarith
    · have hm : 1 ≤ m := by omega
      have hlog : Nat.log 2 (2 * m + 1) = Nat.log 2 m + 1 := by
        rw [Nat.log_of_one_lt_of_le one_lt_two (by omega), show (2 * m + 1) / 2 = m by omega]
      have ihm := ih m (by omega) hm
      have hpm : (2 : ℝ) ^ Nat.log 2 m ≤ m := by exact_mod_cast Nat.pow_log_le_self 2 (by omega)
      have hbm : B / m ≤ B / 2 ^ Nat.log 2 m := div_le_div_of_nonneg_left hB (by positivity) hpm
      have htm := ht m hm
      rw [H_two_mul_add_one m hm, hlog]
      have e : 2 * B / (2 : ℝ) ^ (Nat.log 2 m + 1) = B / 2 ^ Nat.log 2 m := by
        rw [pow_succ]; field_simp
      rw [e]
      have e2 : 2 * B / (2 : ℝ) ^ Nat.log 2 m = 2 * (B / 2 ^ Nat.log 2 m) := by ring
      rw [e2] at ihm
      push_cast
      nlinarith

/-- The all-zero ternary encoding of `3^k`: `H(3^k) ≤ Σ_{j<k} a(3^j)`. -/
theorem H_three_pow (hyp : Hyp f t a b c) :
    ∀ k : ℕ, H f t (3 ^ k) ≤ ∑ j ∈ Finset.range k, a (3 ^ j) := by
  intro k
  induction k with
  | zero => simp [H_one]
  | succ k ih =>
    rw [Finset.sum_range_succ, pow_succ, mul_comm]
    have := (norm_le hyp (3 ^ k) (Nat.one_le_pow _ _ (by norm_num))).1
    linarith

/-- Section 3: the constant terms `U` (binary) and `V` (ternary) vanish,
comparing `H(n) = U log_2 n + O(1)` with the encoding of `3^k`. -/
theorem const_zero (hyp : Hyp f t a b c) {U V B : ℝ} (hB : 0 ≤ B) (hVU : V ≤ U) (hU0 : 0 ≤ U)
    (hf : ∀ n : ℕ, 1 ≤ n → |f n - U| ≤ B / n) (ht : ∀ n : ℕ, 1 ≤ n → |t n - U| ≤ B / n)
    (ha : ∀ n : ℕ, 1 ≤ n → |a n - V| ≤ B / n) : U = 0 ∧ V = 0 := by
  have hlow := H_lower hB
    (fun n hn => by
      have := (abs_le.1 (hf n hn)).1
      generalize B / (n : ℝ) = q at this ⊢
      linarith)
    (fun n hn => by
      have := (abs_le.1 (ht n hn)).1
      generalize B / (n : ℝ) = q at this ⊢
      linarith)
  have main : ∀ i : ℕ, (3 * i : ℝ) * U - 2 * B ≤ 2 * i * V + 2 * B := by
    intro i
    have h9 : 1 ≤ 3 ^ (2 * i) := Nat.one_le_pow _ _ (by norm_num)
    have hl := hlow _ h9
    have hlog : 3 * i ≤ Nat.log 2 (3 ^ (2 * i)) := by
      apply Nat.le_log_of_pow_le one_lt_two
      rw [pow_mul, pow_mul]
      exact Nat.pow_le_pow_left (by norm_num) i
    have hlog' : (3 * i : ℝ) ≤ Nat.log 2 (3 ^ (2 * i)) := by exact_mod_cast hlog
    have hpos : 0 ≤ 2 * B / (2 : ℝ) ^ Nat.log 2 (3 ^ (2 * i)) := by positivity
    have hUl := mul_le_mul_of_nonneg_left hlog' hU0
    have hup := H_three_pow hyp (2 * i)
    have hsum : ∑ j ∈ Finset.range (2 * i), a (3 ^ j) ≤
        ∑ j ∈ Finset.range (2 * i), (V + B * (1 / 2) ^ j) := by
      apply Finset.sum_le_sum
      intro j _
      have h1 := abs_le.1 (ha (3 ^ j) (Nat.one_le_pow _ _ (by norm_num)))
      have h2 : B / ((3 ^ j : ℕ) : ℝ) ≤ B * (1 / 2) ^ j := by
        rw [one_div_pow, ← div_eq_mul_one_div]
        apply div_le_div_of_nonneg_left hB (by positivity)
        push_cast
        exact pow_le_pow_left₀ (by norm_num) (by norm_num) j
      generalize B / ((3 ^ j : ℕ) : ℝ) = q at h1 h2
      linarith
    have hgeo : ∑ j ∈ Finset.range (2 * i), (V + B * (1 / 2) ^ j) ≤ 2 * i * V + 2 * B := by
      rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_range, ← Finset.mul_sum]
      have := sum_geometric_two_le (2 * i)
      simp only [nsmul_eq_mul]
      push_cast
      have := mul_le_mul_of_nonneg_left this hB
      linarith
    generalize 2 * B / (2 : ℝ) ^ Nat.log 2 (3 ^ (2 * i)) = q at hl hpos
    linarith
  have hU : U = 0 := by
    by_contra hne
    have hpos : 0 < U := lt_of_le_of_ne hU0 (Ne.symm hne)
    obtain ⟨i, hi⟩ := exists_nat_gt (4 * B / U)
    have := main i
    have hiv : 2 * (i : ℝ) * V ≤ 2 * i * U :=
      mul_le_mul_of_nonneg_left hVU (by positivity)
    have : (i : ℝ) * U ≤ 4 * B := by linarith
    rw [div_lt_iff₀ hpos] at hi
    linarith
  subst hU
  have hV : V = 0 := by
    by_contra hne
    have hneg : V < 0 := lt_of_le_of_ne hVU hne
    obtain ⟨i, hi⟩ := exists_nat_gt (2 * B / (-V))
    have := main i
    rw [div_lt_iff₀ (by linarith)] at hi
    linarith
  exact ⟨rfl, hV⟩

end logs

/-! ### Section 5: rational rigidity and part (i) -/

/-- Part (i). -/
theorem partI_holds {f t a b c : ℕ → ℝ} (hyp : Hyp f t a b c) : partI f t a b c := by
  intro Rf Rt Ra Rb Rc hRf hRt hRa hRb hRc
  -- Section 2: no growing polynomial part
  set D := max (max (max (max (Rf.num.natDegree - Rf.denom.natDegree)
    (Rt.num.natDegree - Rt.denom.natDegree)) (Ra.num.natDegree - Ra.denom.natDegree))
    (Rb.num.natDegree - Rb.denom.natDegree)) (Rc.num.natDegree - Rc.denom.natDegree) with hDdef
  have hdf : Rf.num.natDegree ≤ Rf.denom.natDegree + D := by omega
  have hdt : Rt.num.natDegree ≤ Rt.denom.natDegree + D := by omega
  have hda : Ra.num.natDegree ≤ Ra.denom.natDegree + D := by omega
  have hdb : Rb.num.natDegree ≤ Rb.denom.natDegree + D := by omega
  have hdc : Rc.num.natDegree ≤ Rc.denom.natDegree + D := by omega
  have key : ∀ R : RatFunc ℝ, R.num.natDegree - R.denom.natDegree = D → 1 ≤ D →
      R.num.coeff (R.denom.natDegree + D) ≠ 0 := by
    intro R hR hD
    have hn : R.num.natDegree = R.denom.natDegree + D := by omega
    have hp : R.num ≠ 0 := by
      intro h
      rw [h, natDegree_zero] at hn
      omega
    rw [← hn]
    exact leadingCoeff_ne_zero.2 hp
  have hD0 : D = 0 := by
    by_contra hD0
    have hD1 : 1 ≤ D := Nat.one_le_iff_ne_zero.2 hD0
    obtain ⟨z1, z2, z3, z4, z5⟩ := lead_zero D hD1 (lim_ineqs hyp D
      (lim_affine Rf f hRf D hdf) (lim_affine Rt t hRt D hdt) (lim_affine Ra a hRa D hda)
      (lim_affine Rb b hRb D hdb) (lim_affine Rc c hRc D hdc))
    have : Rf.num.natDegree - Rf.denom.natDegree = D ∨ Rt.num.natDegree - Rt.denom.natDegree = D ∨
        Ra.num.natDegree - Ra.denom.natDegree = D ∨ Rb.num.natDegree - Rb.denom.natDegree = D ∨
        Rc.num.natDegree - Rc.denom.natDegree = D := by omega
    rcases this with h | h | h | h | h
    · exact key Rf h hD1 z1
    · exact key Rt h hD1 z2
    · exact key Ra h hD1 z3
    · exact key Rb h hD1 z4
    · exact key Rc h hD1 z5
  rw [hD0] at hdf hdt hda hdb hdc
  -- Section 3: the constant terms vanish
  obtain ⟨-, i2, i3, i4, i5, -, i7, i8⟩ := lim_ineqs hyp 0
    (lim_affine Rf f hRf 0 hdf) (lim_affine Rt t hRt 0 hdt) (lim_affine Ra a hRa 0 hda)
    (lim_affine Rb b hRb 0 hdb) (lim_affine Rc c hRc 0 hdc)
  simp only [add_zero, pow_zero, one_mul] at i2 i3 i4 i5 i7 i8 hdf hdt hda hdb hdc
  obtain ⟨Bf, hBf0, hBf⟩ := bound_nat Rf _ f hRf hdf
  obtain ⟨Bt, hBt0, hBt⟩ := bound_nat Rt _ t hRt hdt
  obtain ⟨Ba, hBa0, hBa⟩ := bound_nat Ra _ a hRa hda
  have hsum : ∀ n : ℕ, 1 ≤ n → ∀ B : ℝ, B = Bf ∨ B = Bt ∨ B = Ba →
      B / n ≤ (Bf + Bt + Ba) / n := by
    intro n hn B hB
    apply div_le_div_of_nonneg_right _ (by positivity)
    rcases hB with rfl | rfl | rfl <;> linarith
  have hlt : Rt.num.coeff Rt.denom.natDegree = Rf.num.coeff Rf.denom.natDegree := by linarith
  have hla : Ra.num.coeff Ra.denom.natDegree = Rb.num.coeff Rb.denom.natDegree := by linarith
  have hlc : Rc.num.coeff Rc.denom.natDegree = Rb.num.coeff Rb.denom.natDegree := by linarith
  obtain ⟨hU, hV⟩ := const_zero hyp (U := Rf.num.coeff Rf.denom.natDegree)
    (V := Rb.num.coeff Rb.denom.natDegree) (by positivity) (by linarith) i7
    (fun n hn => (hBf n hn trivial).trans (hsum n hn Bf (Or.inl rfl)))
    (fun n hn => by
      rw [← hlt]
      exact (hBt n hn trivial).trans (hsum n hn Bt (Or.inr (Or.inl rfl))))
    (fun n hn => by
      rw [← hla]
      exact (hBa n hn trivial).trans (hsum n hn Ba (Or.inr (Or.inr rfl))))
  -- Sections 4 and 5 with the single residue class `m = 1`
  have hf0 : ∀ n : ℕ, 1 ≤ n → 0 ≤ f n := fun n hn => (hyp.1 n hn).2.2.2.2.2.2.1
  have hfC : ∀ n : ℕ, 1 ≤ n → |f n| ≤ (Bf + Bt) / n := fun n hn => by
    have := hBf n hn trivial
    rw [hU, sub_zero] at this
    exact this.trans (div_le_div_of_nonneg_right (by linarith) (by positivity))
  have htC : ∀ n : ℕ, 1 ≤ n → |t n| ≤ (Bf + Bt) / n := fun n hn => by
    have := hBt n hn trivial
    rw [hlt, hU, sub_zero] at this
    exact this.trans (div_le_div_of_nonneg_right (by linarith) (by positivity))
  have hodd : ∀ u : ℕ, 1 ≤ u → H f t (3 * u + 2) ≤ H f t (2 * u + 1) := fun u hu =>
    odd_le hyp u hu
  have tzf : TendsToZero Rf := by
    have := tendsto_div_pow Rf.num Rf.denom (RatFunc.monic_denom Rf) 0 (by simpa using hdf)
    simp only [pow_zero, div_one, add_zero, hU] at this
    exact this
  obtain ⟨X0, hdich⟩ := dich_of_class 1 le_rfl f hf0
    (fun r _ => ⟨Rf, tzf, fun n hn _ => hRf n hn trivial⟩)
  have hW := tail_zero 1 le_rfl hfC htC hodd hf0 X0 hdich
  obtain ⟨γ, hγ⟩ := core hfC htC hodd
  have hfz : ∀ n : ℕ, 1 ≤ n → f n = 0 := by
    intro n hn
    have hle : f (2 ^ 0 * n) ≤ W f n :=
      (summable_tail hfC n hn).le_tsum 0 (fun j _ => hf0 _ (one_le_two_pow_mul j n hn))
    rw [pow_zero, one_mul, hW n hn (one_dvd _)] at hle
    linarith [hf0 n hn]
  have hH : ∀ n : ℕ, 1 ≤ n → H f t n = 0 := by
    intro n hn
    have h1 := hγ 1 le_rfl
    have h2 := hγ n hn
    rw [H_one, hW 1 le_rfl (one_dvd _)] at h1
    rw [hW n hn (one_dvd _)] at h2
    linarith
  have htz : ∀ n : ℕ, 1 ≤ n → t n = 0 := by
    intro n hn
    have := H_two_mul_add_one (f := f) (t := t) n hn
    rw [hH _ (by omega), hH n hn] at this
    linarith
  have habc : ∀ n : ℕ, 1 ≤ n → 0 ≤ a n ∧ 0 ≤ b n ∧ 0 ≤ c n := by
    intro n hn
    obtain ⟨h1, h2, h3⟩ := norm_le hyp n hn
    rw [hH _ (by omega), hH n hn] at h1
    rw [hH _ (by omega), hH n hn] at h2
    rw [hH _ (by omega), hH n hn] at h3
    exact ⟨by linarith, by linarith, by linarith⟩
  have hcz : ∀ n : ℕ, 1 ≤ n → c n = 0 := by
    intro n hn
    have := (hyp.1 n hn).2.2.2.2.2.2.2
    rw [htz n hn] at this
    linarith [(habc n hn).2.2]
  have hbz : ∀ n : ℕ, 1 ≤ n → b n = 0 := by
    intro n hn
    have := (hyp.1 n hn).2.2.1
    rw [hfz n hn, hcz _ (by omega), hfz _ (by omega)] at this
    linarith [(habc n hn).2.1]
  have haz : ∀ n : ℕ, 1 ≤ n → a n = 0 := by
    intro n hn
    have := (hyp.1 n hn).2.1
    rw [hfz n hn, hbz _ (by omega), htz _ (by omega)] at this
    linarith [(habc n hn).1]
  exact ⟨ratfunc_eq_zero Rf f hRf hfz, ratfunc_eq_zero Rt t hRt htz,
    ratfunc_eq_zero Ra a hRa haz, ratfunc_eq_zero Rb b hRb hbz, ratfunc_eq_zero Rc c hRc hcz⟩

theorem claim : statement := fun _ _ _ _ _ hyp => ⟨partI_holds hyp, partII_holds hyp⟩

end Collatz.L5384
