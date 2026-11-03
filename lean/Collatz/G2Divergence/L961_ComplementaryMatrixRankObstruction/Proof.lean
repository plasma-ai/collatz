/-
Collatz/G2Divergence/L961_ComplementaryMatrixRankObstruction/Proof.lean
-- proof of claim L961.

Wiki claim: wiki/theory/g2_divergence/L961_complementary_matrix_rank_obstruction
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Common quadratic norm: a pair `m0 = !![a, c; d, b]`, `m1 = J m0 J` with
  positive off-diagonal entries, positive trace and positive kappa
  (`StdPair`) is self-adjoint for `qf z`, `z = (c - d) / (a - b)`; the
  identities `gap_eq` and `defect_eq` give `qf (m v) ≤ lam^2 qf v` with
  equality only on the leading line, and `no_common` shows the two
  leading lines differ. Hence a mixed pair of letters loses strictly
  (`pair_strict`), and every eigenvalue of a word containing both letters
  has square below `(lam^2)^|w|` (`eig_strict`), for the explicit
  leading eigenvalue `lam` with positive eigenvector (`m0_eig`).
* Second sign and shears: for negative kappa, `C₀ = B₀ J` with `B₀` a
  positive-kappa pair, and for shears the diagonal similarity
  `diag(sqrt(k/h), 1)` (`Dg`) carries the pair to `B₀ J`, `J B₀` with
  `B₀ = !![sqrt(hk), 1; 1, 0]`; on even words the alternating-bit change
  `alt` turns the product into a `B`-word (`wR_am`, `intertwine`), so
  non-alternating even words lose strictly (`strict_alt`) and the
  alternating products attain `lam^2` on positive eigenvectors
  (`pref_alt`). `profile_of_digitPair` records, for every admissible
  pair, the preferred rate `Λ`, the strict bound on the four input
  cores and the positivity data (`Profile`).
* Carry loops: the cores are the carry-four multiplication-by-nine loops
  of periods six (input `28`, output `000000`) and eighteen (input
  `126217`, output `10` nine times) with their complements, which chain
  directly at carry four; each input core is balanced in zeros and ones
  and is neither constant nor alternating (`inWords_split`,
  `inWords_alt`). The segment `nIn = 8 y - 5 ↦ nOut = 9 y - 5`
  (`nIn_eq`, `nOut_eq`, `ofDigits_hi`, `carry_rep`) has canonical words
  `lowIn ++ hiIn`, `lowOut ++ hiOut` (`digits_nIn`, `digits_nOut`),
  fixed residues `-5` modulo `2^s` (`mod_nIn`, `mod_nOut`), one more
  output bit (`len_out`), and three guarded shortcut steps
  (`step3`, `segment_le`).
* Growth bounds: Perron eigenvectors of the strictly positive input
  cores bound every component above by `K θ^t` with
  `θ < (x y Λ)^L` (`perron`, `upper_bound`, `in_upper`); the preferred
  eigenvectors of a component of largest rate `x y Λ` bound its output
  below by `c ((x y Λ)^L)^t` (`lower_bound`, `out_lower`).
* `claim` composes: `eventually_lt` gives a `t` with the summed inputs
  below the chosen output, which beats the sum or maximum, with or
  without the binary length (one more output bit). This contradicts weak
  decrease along the segment at every cap `d ≥ 2`; the coercivity
  hypothesis is not needed.
-/
import Collatz.G2Divergence.L961_ComplementaryMatrixRankObstruction.Statement
import Mathlib

namespace Collatz.L961

open Matrix

/-! Real two-by-two matrices and the common quadratic form -/

/-- Real two-by-two matrices. -/
abbrev M2 := Matrix (Fin 2) (Fin 2) ℝ

theorem mv0 (M : M2) (v : Fin 2 → ℝ) : (M *ᵥ v) 0 = M 0 0 * v 0 + M 0 1 * v 1 := by
  simp [mulVec, dotProduct, Fin.sum_univ_two]

theorem mv1 (M : M2) (v : Fin 2 → ℝ) : (M *ᵥ v) 1 = M 1 0 * v 0 + M 1 1 * v 1 := by
  simp [mulVec, dotProduct, Fin.sum_univ_two]

theorem vec_ext {v w : Fin 2 → ℝ} (h0 : v 0 = w 0) (h1 : v 1 = w 1) : v = w := by
  funext i; fin_cases i <;> assumption

/-- The quadratic form `v₀² + 2 z v₀ v₁ + v₁²`. -/
def qf (z : ℝ) (v : Fin 2 → ℝ) : ℝ := v 0 ^ 2 + 2 * z * v 0 * v 1 + v 1 ^ 2

/-- Its bilinear form. -/
def bf (z : ℝ) (v w : Fin 2 → ℝ) : ℝ := v 0 * w 0 + z * (v 0 * w 1 + v 1 * w 0) + v 1 * w 1

theorem qf_nonneg {z : ℝ} (hz : z ^ 2 < 1) (v : Fin 2 → ℝ) : 0 ≤ qf z v := by
  unfold qf
  nlinarith [sq_nonneg (v 0 + z * v 1), sq_nonneg (v 1),
    mul_nonneg (sub_nonneg.mpr hz.le) (sq_nonneg (v 1))]

theorem qf_eq_zero {z : ℝ} (hz : z ^ 2 < 1) {v : Fin 2 → ℝ} (h : qf z v = 0) : v = 0 := by
  unfold qf at h
  have h1 : v 1 = 0 := by
    by_contra hne
    have : 0 < (1 - z ^ 2) * v 1 ^ 2 := mul_pos (by linarith) (by positivity)
    nlinarith [sq_nonneg (v 0 + z * v 1)]
  have h0 : v 0 = 0 := by
    rw [h1] at h; nlinarith [sq_nonneg (v 0)]
  exact vec_ext (by simp [h0]) (by simp [h1])

theorem qf_pos {z : ℝ} (hz : z ^ 2 < 1) {v : Fin 2 → ℝ} (hv : v ≠ 0) : 0 < qf z v :=
  lt_of_le_of_ne (qf_nonneg hz v) (fun h => hv (qf_eq_zero hz h.symm))

theorem qf_smul (z r : ℝ) (v : Fin 2 → ℝ) : qf z (r • v) = r ^ 2 * qf z v := by
  simp [qf]; ring

/-- The coordinate swap `J v`. -/
def sw (v : Fin 2 → ℝ) : Fin 2 → ℝ := ![v 1, v 0]

theorem qf_sw (z : ℝ) (v : Fin 2 → ℝ) : qf z (sw v) = qf z v := by
  simp [qf, sw]; ring

theorem sw_sw (v : Fin 2 → ℝ) : sw (sw v) = v := vec_ext (by simp [sw]) (by simp [sw])

theorem sw_smul (r : ℝ) (v : Fin 2 → ℝ) : sw (r • v) = r • sw v :=
  vec_ext (by simp [sw]) (by simp [sw])

/-! Complementary pairs with positive kappa: the common norm and strict loss -/

/-- A complementary pair `!![a, c; d, b]`, `J (·) J` with positive
off-diagonal entries, positive trace and positive `kappa`. -/
structure StdPair where
  a : ℝ
  b : ℝ
  c : ℝ
  d : ℝ
  hc : 0 < c
  hd : 0 < d
  htr : 0 < a + b
  hκ : (c - d) ^ 2 < (a - b) ^ 2

namespace StdPair

variable (P : StdPair)

/-- The first matrix of the pair. -/
def m0 : M2 := !![P.a, P.c; P.d, P.b]

/-- The second matrix, `J m0 J`. -/
def m1 : M2 := !![P.b, P.d; P.c, P.a]

/-- The square root of the discriminant. -/
noncomputable def sd : ℝ := Real.sqrt ((P.a - P.b) ^ 2 + 4 * P.c * P.d)

/-- The leading eigenvalue. -/
noncomputable def lam : ℝ := (P.a + P.b + P.sd) / 2

/-- The off-diagonal entry of the common invariant form. -/
noncomputable def z : ℝ := (P.c - P.d) / (P.a - P.b)

theorem disc_pos : 0 < (P.a - P.b) ^ 2 + 4 * P.c * P.d := by
  have := P.hc; have := P.hd; nlinarith [sq_nonneg (P.a - P.b), mul_pos P.hc P.hd]

theorem sd_sq : P.sd ^ 2 = (P.a - P.b) ^ 2 + 4 * P.c * P.d :=
  Real.sq_sqrt P.disc_pos.le

theorem sd_pos : 0 < P.sd := Real.sqrt_pos.mpr P.disc_pos

theorem sd_gt (t : ℝ) (ht : t ^ 2 ≤ (P.a - P.b) ^ 2) : t < P.sd := by
  have h1 : t ^ 2 < P.sd ^ 2 := by rw [sd_sq]; nlinarith [mul_pos P.hc P.hd]
  nlinarith [P.sd_pos, abs_lt_of_sq_lt_sq' h1 P.sd_pos.le]

theorem lam_root : P.lam ^ 2 - (P.a + P.b) * P.lam + (P.a * P.b - P.c * P.d) = 0 := by
  unfold lam; nlinarith [P.sd_sq]

theorem lam_pos : 0 < P.lam := by
  unfold lam; nlinarith [P.sd_pos, P.htr]

theorem ab_ne : P.a - P.b ≠ 0 := by
  intro h; have := P.hκ; rw [h] at this; nlinarith [sq_nonneg (P.c - P.d)]

theorem z_rel : P.z * (P.a - P.b) = P.c - P.d := by
  unfold z; field_simp [P.ab_ne]

theorem z_sq : P.z ^ 2 < 1 := by
  unfold z
  rw [div_pow, div_lt_one (by positivity [P.ab_ne])]
  exact P.hκ

theorem m0_mv0 (v : Fin 2 → ℝ) : (P.m0 *ᵥ v) 0 = P.a * v 0 + P.c * v 1 := by
  simp [m0, mv0]

theorem m0_mv1 (v : Fin 2 → ℝ) : (P.m0 *ᵥ v) 1 = P.d * v 0 + P.b * v 1 := by
  simp [m0, mv1]

theorem m1_eq (v : Fin 2 → ℝ) : P.m1 *ᵥ v = sw (P.m0 *ᵥ sw v) := by
  apply vec_ext
  · simp [m1, m0, mv0, mv1, sw]; ring
  · simp [m1, m0, mv0, mv1, sw]; ring

/-- The defect `lam Q(v) - B(v, m0 v)`. -/
noncomputable def defect (v : Fin 2 → ℝ) : ℝ := P.lam * qf P.z v - bf P.z v (P.m0 *ᵥ v)

theorem gap_eq (v : Fin 2 → ℝ) :
    P.lam ^ 2 * qf P.z v - qf P.z (P.m0 *ᵥ v) = (P.a + P.b) * P.defect v := by
  have h1 := P.lam_root
  have h2 := P.z_rel
  simp only [defect, qf, bf, m0_mv0, m0_mv1]
  linear_combination (v 0 ^ 2 + 2 * P.z * v 0 * v 1 + v 1 ^ 2) * h1 +
    (v 0 * (P.d * v 0 + P.b * v 1) - v 1 * (P.a * v 0 + P.c * v 1) +
      (2 * v 0 * v 1 * (P.a - P.b) - 2 * P.d * v 0 ^ 2 + 2 * P.c * v 1 ^ 2)) * h2

theorem defect_eq (v : Fin 2 → ℝ) :
    qf P.z (P.m0 *ᵥ v - P.lam • v) = (2 * P.lam - P.a - P.b) * P.defect v := by
  have h1 := P.lam_root
  have h2 := P.z_rel
  simp only [defect, qf, bf, m0_mv0, m0_mv1, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
  linear_combination (-(v 0 ^ 2 + 2 * P.z * v 0 * v 1 + v 1 ^ 2)) * h1 +
    (v 0 * (P.d * v 0 + P.b * v 1) - v 1 * (P.a * v 0 + P.c * v 1)) * h2

theorem two_lam_sub : 2 * P.lam - P.a - P.b = P.sd := by unfold lam; ring

theorem defect_nonneg (v : Fin 2 → ℝ) : 0 ≤ P.defect v := by
  have h := P.defect_eq v
  rw [two_lam_sub] at h
  have := qf_nonneg P.z_sq (P.m0 *ᵥ v - P.lam • v)
  by_contra hn
  push Not at hn
  nlinarith [P.sd_pos]

theorem le0 (v : Fin 2 → ℝ) : qf P.z (P.m0 *ᵥ v) ≤ P.lam ^ 2 * qf P.z v := by
  have := P.gap_eq v
  nlinarith [P.defect_nonneg v, P.htr]

theorem eq0 (v : Fin 2 → ℝ) (h : qf P.z (P.m0 *ᵥ v) = P.lam ^ 2 * qf P.z v) :
    P.m0 *ᵥ v = P.lam • v := by
  have hg := P.gap_eq v
  have hd : P.defect v = 0 := by
    have : (P.a + P.b) * P.defect v = 0 := by linarith
    rcases mul_eq_zero.mp this with h' | h'
    · exact absurd h' P.htr.ne'
    · exact h'
  have := P.defect_eq v
  rw [hd, mul_zero] at this
  exact sub_eq_zero.mp (qf_eq_zero P.z_sq this)

theorem le1 (v : Fin 2 → ℝ) : qf P.z (P.m1 *ᵥ v) ≤ P.lam ^ 2 * qf P.z v := by
  rw [m1_eq, qf_sw, ← qf_sw P.z v]
  exact P.le0 (sw v)

theorem eq1 (v : Fin 2 → ℝ) (h : qf P.z (P.m1 *ᵥ v) = P.lam ^ 2 * qf P.z v) :
    P.m0 *ᵥ sw v = P.lam • sw v := by
  rw [m1_eq, qf_sw, ← qf_sw P.z v] at h
  exact P.eq0 (sw v) h

theorem no_common (r : ℝ) (v : Fin 2 → ℝ) (h0 : P.m0 *ᵥ v = r • v)
    (h1 : P.m0 *ᵥ sw v = r • sw v) : v = 0 := by
  have e1 := congrFun h0 0
  have e2 := congrFun h0 1
  have e3 := congrFun h1 0
  have e4 := congrFun h1 1
  simp only [m0_mv0, m0_mv1, Pi.smul_apply, smul_eq_mul, sw, Matrix.cons_val_zero,
    Matrix.cons_val_one] at e1 e2 e3 e4
  have hκ := P.hκ
  have hm : v 0 - v 1 = 0 := by
    by_contra hne
    have ha : P.a - P.c - r = 0 := by
      have : (P.a - P.c - r) * (v 0 - v 1) = 0 := by linear_combination e1 - e3
      exact (mul_eq_zero.mp this).resolve_right hne
    have hb : P.d - P.b + r = 0 := by
      have : (P.d - P.b + r) * (v 0 - v 1) = 0 := by linear_combination e2 - e4
      exact (mul_eq_zero.mp this).resolve_right hne
    have : P.a - P.b = P.c - P.d := by linarith
    rw [this] at hκ; exact lt_irrefl _ hκ
  have hp : v 0 + v 1 = 0 := by
    by_contra hne
    have ha : P.a + P.c - r = 0 := by
      have : (P.a + P.c - r) * (v 0 + v 1) = 0 := by linear_combination e1 + e3
      exact (mul_eq_zero.mp this).resolve_right hne
    have hb : P.d + P.b - r = 0 := by
      have : (P.d + P.b - r) * (v 0 + v 1) = 0 := by linear_combination e2 + e4
      exact (mul_eq_zero.mp this).resolve_right hne
    have : P.a - P.b = -(P.c - P.d) := by linarith
    rw [this, neg_sq] at hκ; exact lt_irrefl _ hκ
  exact vec_ext (by simp; linarith) (by simp; linarith)

/-- The digit matrices of the pair: `m0` for `0`, `m1` otherwise. -/
def dm (b : ℕ) : M2 := if b = 0 then P.m0 else P.m1

/-- The ordinary product of the pair's digit matrices along a word. -/
def wp (w : List ℕ) : M2 := (w.map P.dm).prod

theorem wp_nil : P.wp [] = 1 := by simp [wp]

theorem wp_cons (b : ℕ) (w : List ℕ) : P.wp (b :: w) = P.dm b * P.wp w := by simp [wp]

theorem wp_append (w₁ w₂ : List ℕ) : P.wp (w₁ ++ w₂) = P.wp w₁ * P.wp w₂ := by
  simp [wp, List.prod_append]

theorem le_dm (b : ℕ) (v : Fin 2 → ℝ) : qf P.z (P.dm b *ᵥ v) ≤ P.lam ^ 2 * qf P.z v := by
  unfold dm; split_ifs
  · exact P.le0 v
  · exact P.le1 v

theorem le_wp (w : List ℕ) (v : Fin 2 → ℝ) :
    qf P.z (P.wp w *ᵥ v) ≤ (P.lam ^ 2) ^ w.length * qf P.z v := by
  induction w with
  | nil => simp [wp_nil]
  | cons b w ih =>
    rw [wp_cons, ← mulVec_mulVec, List.length_cons, pow_succ]
    have h := P.le_dm b (P.wp w *ᵥ v)
    have hl : 0 ≤ P.lam ^ 2 := sq_nonneg _
    nlinarith [mul_le_mul_of_nonneg_left ih hl]

theorem lam_ne : P.lam ≠ 0 := P.lam_pos.ne'

theorem smul_cancel {v w : Fin 2 → ℝ} (h : P.lam • v = P.lam • w) : v = w :=
  smul_right_injective _ P.lam_ne h

theorem pair_strict (a b : ℕ) (hab : a + b = 1) (v : Fin 2 → ℝ) (hv : v ≠ 0) :
    qf P.z (P.dm a *ᵥ (P.dm b *ᵥ v)) < (P.lam ^ 2) ^ 2 * qf P.z v := by
  have h1 := P.le_dm a (P.dm b *ᵥ v)
  have h2 := P.le_dm b v
  have hl : 0 < P.lam ^ 2 := pow_pos P.lam_pos 2
  by_contra hn
  push Not at hn
  have e2 : qf P.z (P.dm b *ᵥ v) = P.lam ^ 2 * qf P.z v := by
    nlinarith [mul_le_mul_of_nonneg_left h2 hl.le]
  have e1 : qf P.z (P.dm a *ᵥ (P.dm b *ᵥ v)) = P.lam ^ 2 * qf P.z (P.dm b *ᵥ v) := by
    nlinarith [mul_le_mul_of_nonneg_left h2 hl.le]
  rcases (by omega : (a = 0 ∧ b = 1) ∨ (a = 1 ∧ b = 0)) with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
  · simp only [dm, ite_true, one_ne_zero, ite_false] at e1 e2
    have k1 := P.eq1 v e2
    have hy : P.m1 *ᵥ v = P.lam • v := by
      rw [m1_eq, k1, sw_smul, sw_sw]
    rw [hy] at e1
    have k0 := P.eq0 _ e1
    rw [mulVec_smul] at k0
    exact hv (P.no_common P.lam v (P.smul_cancel k0) k1)
  · simp only [dm, ite_true, one_ne_zero, ite_false] at e1 e2
    have k0 := P.eq0 v e2
    rw [k0] at e1
    have k1 := P.eq1 _ e1
    rw [sw_smul, mulVec_smul] at k1
    exact hv (P.no_common P.lam v k0 (P.smul_cancel k1))

theorem eig_strict (w₁ w₂ : List ℕ) (a b : ℕ) (hab : a + b = 1) (ρ : ℝ)
    (f : Fin 2 → ℝ) (hf : f ≠ 0) (he : P.wp (w₁ ++ a :: b :: w₂) *ᵥ f = ρ • f) :
    ρ ^ 2 < (P.lam ^ 2) ^ (w₁ ++ a :: b :: w₂).length := by
  have hl : 0 < P.lam ^ 2 := pow_pos P.lam_pos 2
  have hq := qf_pos P.z_sq hf
  have hsplit : P.wp (w₁ ++ a :: b :: w₂) *ᵥ f =
      P.wp w₁ *ᵥ (P.dm a *ᵥ (P.dm b *ᵥ (P.wp w₂ *ᵥ f))) := by
    rw [wp_append, wp_cons, wp_cons]; simp only [mulVec_mulVec]
  set g := P.wp w₂ *ᵥ f with hg
  have hlen : (w₁ ++ a :: b :: w₂).length = w₁.length + 2 + w₂.length := by simp; ring
  by_cases hg0 : g = 0
  · have : ρ • f = 0 := by rw [← he, hsplit, hg0]; simp
    have hρ0 : ρ = 0 := by
      rcases smul_eq_zero.mp this with h | h
      · exact h
      · exact absurd h hf
    rw [hρ0, zero_pow two_ne_zero]; exact pow_pos hl _
  · have k1 := P.le_wp w₁ (P.dm a *ᵥ (P.dm b *ᵥ g))
    have k2 := P.pair_strict a b hab g hg0
    have k3 := P.le_wp w₂ f
    rw [← hsplit, he, qf_smul] at k1
    rw [← hg] at k3
    have hp1 : 0 < (P.lam ^ 2) ^ w₁.length := pow_pos hl _
    have hp2 : 0 < (P.lam ^ 2) ^ 2 := pow_pos hl _
    have k4 : ρ ^ 2 * qf P.z f < (P.lam ^ 2) ^ (w₁ ++ a :: b :: w₂).length * qf P.z f := by
      rw [hlen, pow_add, pow_add]
      calc ρ ^ 2 * qf P.z f ≤ (P.lam ^ 2) ^ w₁.length * qf P.z (P.dm a *ᵥ (P.dm b *ᵥ g)) := k1
        _ < (P.lam ^ 2) ^ w₁.length * ((P.lam ^ 2) ^ 2 * qf P.z g) :=
          mul_lt_mul_of_pos_left k2 hp1
        _ ≤ (P.lam ^ 2) ^ w₁.length * ((P.lam ^ 2) ^ 2 *
            ((P.lam ^ 2) ^ w₂.length * qf P.z f)) := by gcongr
        _ = _ := by ring
    exact lt_of_mul_lt_mul_right k4 hq.le

theorem eigvec_pos : 0 < P.lam - P.a := by
  have := P.sd_gt (P.a - P.b) le_rfl
  unfold lam; linarith

theorem m0_eig : P.m0 *ᵥ ![P.c, P.lam - P.a] = P.lam • ![P.c, P.lam - P.a] := by
  have h := P.lam_root
  apply vec_ext
  · simp [m0_mv0]; ring
  · simp [m0_mv1]; linear_combination -h

end StdPair

/-! Positive eigenvectors and the two growth bounds -/

/-- A two-by-two matrix with nonnegative diagonal and positive
off-diagonal entries has a nonnegative eigenvalue with a positive
eigenvector. -/
theorem perron (M : M2) (h00 : 0 ≤ M 0 0) (h01 : 0 < M 0 1) (h10 : 0 < M 1 0) :
    ∃ ρ : ℝ, 0 ≤ ρ ∧ ∃ f : Fin 2 → ℝ, (∀ i, 0 < f i) ∧ M *ᵥ f = ρ • f := by
  set D := (M 0 0 - M 1 1) ^ 2 + 4 * M 0 1 * M 1 0 with hD
  have hDp : 0 < D := by nlinarith [sq_nonneg (M 0 0 - M 1 1), mul_pos h01 h10]
  set q := Real.sqrt D with hq
  have hq2 : q ^ 2 = D := Real.sq_sqrt hDp.le
  have hq0 : 0 < q := Real.sqrt_pos.mpr hDp
  have hgt : M 0 0 - M 1 1 < q := by
    have : (M 0 0 - M 1 1) ^ 2 < q ^ 2 := by rw [hq2]; nlinarith [mul_pos h01 h10]
    nlinarith [abs_lt_of_sq_lt_sq' this hq0.le]
  set ρ := (M 0 0 + M 1 1 + q) / 2 with hρ
  have hρp : 0 < ρ - M 0 0 := by rw [hρ]; linarith
  refine ⟨ρ, by linarith, ![M 0 1, ρ - M 0 0], ?_, ?_⟩
  · intro i; fin_cases i
    · simpa using h01
    · simpa using hρp
  · apply vec_ext
    · simp [mv0]; ring
    · simp [mv1]; rw [hρ]; linear_combination (-1/4 : ℝ) * hq2

/-- Entrywise nonnegativity. -/
def NN (M : M2) : Prop := ∀ i j, 0 ≤ M i j

/-- Nonnegative with a positive diagonal. -/
def PD (M : M2) : Prop := NN M ∧ ∀ i, 0 < M i i

theorem NN_mul {X Y : M2} (hX : NN X) (hY : NN Y) : NN (X * Y) := by
  intro i j; simp only [mul_apply, Fin.sum_univ_two]
  have := hX i 0; have := hX i 1; have := hY 0 j; have := hY 1 j; positivity

theorem NN_one : NN (1 : M2) := by
  intro i j; by_cases h : i = j
  · subst h; simp
  · simp [one_apply_ne h]

theorem NN_pow {A : M2} (hA : NN A) (n : ℕ) : NN (A ^ n) := by
  induction n with
  | zero => simpa using NN_one
  | succ n ih => rw [pow_succ]; exact NN_mul ih hA

theorem PD_mul {X Y : M2} (hX : PD X) (hY : PD Y) : PD (X * Y) := by
  refine ⟨NN_mul hX.1 hY.1, fun i => ?_⟩
  simp only [mul_apply, Fin.sum_univ_two]
  fin_cases i
  · have := hX.2 0; have := hY.2 0; have := hX.1 0 1; have := hY.1 1 0
    simp; nlinarith [mul_nonneg (hX.1 0 1) (hY.1 1 0)]
  · have := hX.2 1; have := hY.2 1; have := hX.1 1 0; have := hY.1 0 1
    simp; nlinarith [mul_nonneg (hX.1 1 0) (hY.1 0 1)]

theorem PD_one : PD (1 : M2) := ⟨NN_one, fun i => by simp⟩

/-- Nonnegative vectors. -/
def NV (v : Fin 2 → ℝ) : Prop := ∀ i, 0 ≤ v i

/-- Positive vectors. -/
def PV (v : Fin 2 → ℝ) : Prop := ∀ i, 0 < v i

theorem NV_mulVec {M : M2} (hM : NN M) {v : Fin 2 → ℝ} (hv : NV v) : NV (M *ᵥ v) := by
  intro i; fin_cases i
  · simp only [Fin.zero_eta, mv0]; have := hM 0 0; have := hM 0 1; have := hv 0; have := hv 1
    positivity
  · simp only [Fin.mk_one, mv1]; have := hM 1 0; have := hM 1 1; have := hv 0; have := hv 1
    positivity

theorem PV_mulVec {M : M2} (hM : PD M) {v : Fin 2 → ℝ} (hv : PV v) : PV (M *ᵥ v) := by
  intro i; fin_cases i
  · simp only [Fin.zero_eta, mv0]; have := hM.2 0; have := hM.1 0 1; have := hv 0; have := hv 1
    positivity
  · simp only [Fin.mk_one, mv1]; have := hM.1 1 0; have := hM.2 1; have := hv 0; have := hv 1
    positivity

theorem mono {M : M2} (hM : NN M) {v w : Fin 2 → ℝ} (h : ∀ i, v i ≤ w i) :
    ∀ i, (M *ᵥ v) i ≤ (M *ᵥ w) i := by
  intro i; fin_cases i
  · simp only [Fin.zero_eta, mv0]
    nlinarith [mul_le_mul_of_nonneg_left (h 0) (hM 0 0), mul_le_mul_of_nonneg_left (h 1) (hM 0 1)]
  · simp only [Fin.mk_one, mv1]
    nlinarith [mul_le_mul_of_nonneg_left (h 0) (hM 1 0), mul_le_mul_of_nonneg_left (h 1) (hM 1 1)]

theorem dot_mono {u : Fin 2 → ℝ} (hu : NV u) {v w : Fin 2 → ℝ} (h : ∀ i, v i ≤ w i) :
    dotProduct u v ≤ dotProduct u w := by
  simp only [dotProduct, Fin.sum_univ_two]
  nlinarith [mul_le_mul_of_nonneg_left (h 0) (hu 0), mul_le_mul_of_nonneg_left (h 1) (hu 1)]

theorem dot_nonneg {u v : Fin 2 → ℝ} (hu : NV u) (hv : NV v) : 0 ≤ dotProduct u v := by
  simp only [dotProduct, Fin.sum_univ_two]
  have := hu 0; have := hu 1; have := hv 0; have := hv 1; positivity

theorem dot_pos {u v : Fin 2 → ℝ} (hu : PV u) (hv : PV v) : 0 < dotProduct u v := by
  simp only [dotProduct, Fin.sum_univ_two]
  have := hu 0; have := hu 1; have := hv 0; have := hv 1; positivity

theorem pow_eig {M : M2} {ρ : ℝ} {f : Fin 2 → ℝ} (h : M *ᵥ f = ρ • f) (t : ℕ) :
    M ^ t *ᵥ f = ρ ^ t • f := by
  induction t with
  | zero => simp
  | succ t ih => rw [pow_succ, ← mulVec_mulVec, h, mulVec_smul, ih, smul_smul, pow_succ']

/-- A nonnegative vector lies below a multiple of a positive one. -/
theorem le_mul_of_pos {v f : Fin 2 → ℝ} (hv : NV v) (hf : PV f) :
    ∃ c : ℝ, 0 ≤ c ∧ ∀ i, v i ≤ c * f i := by
  refine ⟨v 0 / f 0 + v 1 / f 1,
    by have := hv 0; have := hv 1; have := hf 0; have := hf 1; positivity, ?_⟩
  intro i
  have h0 : 0 ≤ v 0 / f 0 := div_nonneg (hv 0) (hf 0).le
  have h1 : 0 ≤ v 1 / f 1 := div_nonneg (hv 1) (hf 1).le
  fin_cases i
  · simp only [Fin.zero_eta]
    have e : v 0 / f 0 * f 0 = v 0 := div_mul_cancel₀ _ (hf 0).ne'
    nlinarith [mul_nonneg h1 (hf 0).le]
  · simp only [Fin.mk_one]
    have e : v 1 / f 1 * f 1 = v 1 := div_mul_cancel₀ _ (hf 1).ne'
    nlinarith [mul_nonneg h0 (hf 1).le]

/-- A positive vector lies above a positive multiple of a nonnegative one. -/
theorem ge_mul_of_pos {v e : Fin 2 → ℝ} (hv : PV v) (he : NV e) :
    ∃ c : ℝ, 0 < c ∧ ∀ i, c * e i ≤ v i := by
  have hm : 0 < min (v 0) (v 1) := lt_min (hv 0) (hv 1)
  have hs : 0 < e 0 + e 1 + 1 := by have := he 0; have := he 1; linarith
  refine ⟨min (v 0) (v 1) / (e 0 + e 1 + 1), div_pos hm hs, ?_⟩
  intro i
  have hle : e i ≤ e 0 + e 1 + 1 := by
    fin_cases i
    · simp; have := he 1; linarith
    · simp; have := he 0; linarith
  have hmi : min (v 0) (v 1) ≤ v i := by
    fin_cases i
    · exact min_le_left _ _
    · exact min_le_right _ _
  calc min (v 0) (v 1) / (e 0 + e 1 + 1) * e i
      ≤ min (v 0) (v 1) / (e 0 + e 1 + 1) * (e 0 + e 1 + 1) :=
        mul_le_mul_of_nonneg_left hle (div_pos hm hs).le
    _ = min (v 0) (v 1) := div_mul_cancel₀ _ hs.ne'
    _ ≤ v i := hmi

theorem smul_le {c : ℝ} (hc : 0 ≤ c) {v w : Fin 2 → ℝ} (h : ∀ i, v i ≤ w i) :
    ∀ i, (c • v) i ≤ (c • w) i := by
  intro i; simp only [Pi.smul_apply, smul_eq_mul]; exact mul_le_mul_of_nonneg_left (h i) hc

/-- The upper growth bound along two repeated cores with positive
eigenvectors. -/
theorem upper_bound {u : Fin 2 → ℝ} (hu : NV u) {X P P' Z : M2} (hX : NN X) (hP : NN P)
    (hP' : NN P') (hZ : NN Z) {v : Fin 2 → ℝ} (hv : NV v) {ρ ρ' : ℝ} (hρ' : 0 ≤ ρ')
    {f f' : Fin 2 → ℝ} (hf : PV f) (hf' : PV f') (he : P *ᵥ f = ρ • f) (he' : P' *ᵥ f' = ρ' • f') :
    ∃ K : ℝ, ∀ t : ℕ, dotProduct u ((X * P ^ t * P' ^ t * Z) *ᵥ v) ≤ K * (ρ * ρ') ^ t := by
  obtain ⟨c₁, hc₁, h₁⟩ := le_mul_of_pos (NV_mulVec hZ hv) hf'
  obtain ⟨c₂, hc₂, h₂⟩ := le_mul_of_pos (fun i => (hf' i).le) hf
  refine ⟨c₁ * c₂ * dotProduct u (X *ᵥ f), fun t => ?_⟩
  have hv1 : ∀ i, (Z *ᵥ v) i ≤ (c₁ • f') i := by simpa using h₁
  have k1 := mono (NN_pow hP' t) hv1
  rw [mulVec_smul, pow_eig he' t, smul_smul] at k1
  have hf2 : ∀ i, ((c₁ * ρ' ^ t) • f') i ≤ ((c₁ * ρ' ^ t * c₂) • f) i := by
    intro i; simp only [Pi.smul_apply, smul_eq_mul]
    have := mul_le_mul_of_nonneg_left (h₂ i) (by positivity : 0 ≤ c₁ * ρ' ^ t)
    linarith
  have k2 := mono (NN_pow hP t) (fun i => le_trans (k1 i) (hf2 i))
  rw [mulVec_smul, pow_eig he t, smul_smul] at k2
  have k3 := mono hX k2
  rw [mulVec_smul] at k3
  have k4 := dot_mono hu k3
  rw [dotProduct_smul, smul_eq_mul] at k4
  calc dotProduct u ((X * P ^ t * P' ^ t * Z) *ᵥ v)
      = dotProduct u (X *ᵥ (P ^ t *ᵥ (P' ^ t *ᵥ (Z *ᵥ v)))) := by
        simp only [mulVec_mulVec, mul_assoc]
    _ ≤ c₁ * ρ' ^ t * c₂ * ρ ^ t * dotProduct u (X *ᵥ f) := k4
    _ = c₁ * c₂ * dotProduct u (X *ᵥ f) * (ρ * ρ') ^ t := by ring

/-- The lower growth bound along two repeated cores with positive
eigenvectors. -/
theorem lower_bound {u : Fin 2 → ℝ} (hu : PV u) {X N N' Z : M2} (hX : PD X) (hN : NN N)
    (hN' : NN N') (hZ : PD Z) {v : Fin 2 → ℝ} (hv : PV v) {σ σ' : ℝ} (hσ' : 0 ≤ σ')
    {e e' : Fin 2 → ℝ} (he : PV e) (he' : PV e') (hee : N *ᵥ e = σ • e)
    (hee' : N' *ᵥ e' = σ' • e') :
    ∃ c : ℝ, 0 < c ∧ ∀ t : ℕ, c * (σ * σ') ^ t ≤ dotProduct u ((X * N ^ t * N' ^ t * Z) *ᵥ v) := by
  obtain ⟨c₁, hc₁, h₁⟩ := ge_mul_of_pos (PV_mulVec hZ hv) (fun i => (he' i).le)
  obtain ⟨c₂, hc₂, h₂⟩ := ge_mul_of_pos he' (fun i => (he i).le)
  have hXe := dot_pos hu (PV_mulVec hX he)
  refine ⟨c₁ * c₂ * dotProduct u (X *ᵥ e), by positivity, fun t => ?_⟩
  have hv1 : ∀ i, (c₁ • e') i ≤ (Z *ᵥ v) i := by simpa using h₁
  have k1 := mono (NN_pow hN' t) hv1
  rw [mulVec_smul, pow_eig hee' t, smul_smul] at k1
  have hf2 : ∀ i, ((c₁ * σ' ^ t * c₂) • e) i ≤ ((c₁ * σ' ^ t) • e') i := by
    intro i; simp only [Pi.smul_apply, smul_eq_mul]
    have := mul_le_mul_of_nonneg_left (h₂ i) (by positivity : 0 ≤ c₁ * σ' ^ t)
    linarith
  have k2 := mono (NN_pow hN t) (fun i => le_trans (hf2 i) (k1 i))
  rw [mulVec_smul, pow_eig hee t, smul_smul] at k2
  have k3 := mono hX.1 k2
  rw [mulVec_smul] at k3
  have k4 := dot_mono (fun i => (hu i).le) k3
  rw [dotProduct_smul, smul_eq_mul] at k4
  calc c₁ * c₂ * dotProduct u (X *ᵥ e) * (σ * σ') ^ t
      = c₁ * σ' ^ t * c₂ * σ ^ t * dotProduct u (X *ᵥ e) := by ring
    _ ≤ dotProduct u (X *ᵥ (N ^ t *ᵥ (N' ^ t *ᵥ (Z *ᵥ v)))) := k4
    _ = dotProduct u ((X * N ^ t * N' ^ t * Z) *ᵥ v) := by simp only [mulVec_mulVec, mul_assoc]

/-! Real digit pairs, word products and the alternating-bit change -/

/-- The swap matrix `J` over ℝ. -/
def Jr : M2 := !![0, 1; 1, 0]

theorem Jr_mulVec (v : Fin 2 → ℝ) : Jr *ᵥ v = sw v :=
  vec_ext (by simp [Jr, mv0, sw]) (by simp [Jr, mv1, sw])

theorem Jr_mul_Jr : Jr * Jr = 1 := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [Jr, mul_apply, Fin.sum_univ_two]

/-- The real digit matrix: `A₀` for `0`, `A₁` otherwise. -/
def dmR (A₀ A₁ : M2) (b : ℕ) : M2 := if b = 0 then A₀ else A₁

/-- The real ordinary product along a word. -/
def wR (A₀ A₁ : M2) (w : List ℕ) : M2 := (w.map (dmR A₀ A₁)).prod

theorem wR_nil (A₀ A₁ : M2) : wR A₀ A₁ [] = 1 := by simp [wR]

theorem wR_cons (A₀ A₁ : M2) (b : ℕ) (w : List ℕ) :
    wR A₀ A₁ (b :: w) = dmR A₀ A₁ b * wR A₀ A₁ w := by simp [wR]

theorem wR_append (A₀ A₁ : M2) (w₁ w₂ : List ℕ) :
    wR A₀ A₁ (w₁ ++ w₂) = wR A₀ A₁ w₁ * wR A₀ A₁ w₂ := by
  simp [wR, List.prod_append]

theorem wR_flatten_replicate (A₀ A₁ : M2) (w : List ℕ) (t : ℕ) :
    wR A₀ A₁ (List.replicate t w).flatten = wR A₀ A₁ w ^ t := by
  induction t with
  | zero => simp [wR]
  | succ t ih => rw [List.replicate_succ, List.flatten_cons, wR_append, ih, pow_succ']

theorem wR_smul (x y : ℝ) (A₀ A₁ : M2) (w : List ℕ) :
    wR (x • A₀) (y • A₁) w = (x ^ w.count 0 * y ^ (w.length - w.count 0)) • wR A₀ A₁ w := by
  induction w with
  | nil => simp [wR]
  | cons b w ih =>
    rw [wR_cons, wR_cons, ih]
    have hc := List.count_le_length (a := 0) (l := w)
    by_cases hb : b = 0
    · subst hb
      simp only [dmR, ite_true, List.count_cons_self, List.length_cons]
      rw [show w.length + 1 - (w.count 0 + 1) = w.length - w.count 0 by omega]
      rw [smul_mul_smul_comm, pow_succ]; congr 1; ring
    · simp only [dmR, hb, ite_false, List.length_cons]
      rw [List.count_cons_of_ne hb]
      rw [show w.length + 1 - w.count 0 = (w.length - w.count 0) + 1 by omega]
      rw [smul_mul_smul_comm, pow_succ]; congr 1; ring

theorem PD_wR {A₀ A₁ : M2} (h₀ : PD A₀) (h₁ : PD A₁) (w : List ℕ) : PD (wR A₀ A₁ w) := by
  induction w with
  | nil => rw [wR_nil]; exact PD_one
  | cons b w ih =>
    rw [wR_cons]; refine PD_mul ?_ ih
    unfold dmR; split_ifs
    · exact h₀
    · exact h₁

/-- Entrywise positivity. -/
def Pos (M : M2) : Prop := ∀ i j, 0 < M i j

theorem Pos_mul_PD {X Y : M2} (hX : Pos X) (hY : PD Y) : Pos (X * Y) := by
  intro i j; simp only [mul_apply, Fin.sum_univ_two]
  fin_cases j
  · have := hX i 0; have := hY.2 0; have := hX i 1; have := hY.1 1 0
    simp; nlinarith [mul_nonneg (hX i 1).le (hY.1 1 0)]
  · have := hX i 1; have := hY.2 1; have := hX i 0; have := hY.1 0 1
    simp; nlinarith [mul_nonneg (hX i 0).le (hY.1 0 1)]

theorem PD_mul_Pos {X Y : M2} (hX : PD X) (hY : Pos Y) : Pos (X * Y) := by
  intro i j; simp only [mul_apply, Fin.sum_univ_two]
  fin_cases i
  · have := hX.2 0; have := hY 0 j; have := hX.1 0 1; have := hY 1 j
    simp; nlinarith [mul_nonneg (hX.1 0 1) (hY 1 j).le]
  · have := hX.2 1; have := hY 1 j; have := hX.1 1 0; have := hY 0 j
    simp; nlinarith [mul_nonneg (hX.1 1 0) (hY 0 j).le]

/-- The positivity data shared by every admissible pair: both digits
are nonnegative with positive diagonal and both mixed products are
strictly positive. -/
def PosPair (A₀ A₁ : M2) : Prop := PD A₀ ∧ PD A₁ ∧ Pos (A₀ * A₁) ∧ Pos (A₁ * A₀)

theorem Pos_wR {A₀ A₁ : M2} (h : PosPair A₀ A₁) (w₁ w₂ : List ℕ) (a b : ℕ) (hab : a + b = 1) :
    Pos (wR A₀ A₁ (w₁ ++ a :: b :: w₂)) := by
  have hsplit : wR A₀ A₁ (w₁ ++ a :: b :: w₂) =
      wR A₀ A₁ w₁ * (dmR A₀ A₁ a * dmR A₀ A₁ b) * wR A₀ A₁ w₂ := by
    rw [wR_append, wR_cons, wR_cons]; simp only [mul_assoc]
  rw [hsplit]
  have hmid : Pos (dmR A₀ A₁ a * dmR A₀ A₁ b) := by
    rcases (by omega : (a = 0 ∧ b = 1) ∨ (a = 1 ∧ b = 0)) with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
    · simpa [dmR] using h.2.2.1
    · simpa [dmR] using h.2.2.2
  exact Pos_mul_PD (PD_mul_Pos (PD_wR h.1 h.2.1 w₁) hmid) (PD_wR h.1 h.2.1 w₂)

/-- The xor change on alternate letters: `w₀, 1 - w₁, w₂, 1 - w₃, …`. -/
def alt : List ℕ → List ℕ
  | a :: b :: w => a :: (1 - b) :: alt w
  | w => w

/-- The strict rate bound on a word: the square of every eigenvalue
with a nonzero eigenvector lies below `Λ ^ |w|`. -/
def StrictOn (A₀ A₁ : M2) (Λ : ℝ) (w : List ℕ) : Prop :=
  ∀ ρ : ℝ, ∀ f : Fin 2 → ℝ, f ≠ 0 → wR A₀ A₁ w *ᵥ f = ρ • f → ρ ^ 2 < Λ ^ w.length

/-- The constant words are preferred: both digits have the eigenvalue
`l` with `l ^ 2 = Λ` on positive eigenvectors. -/
def PrefConst (A₀ A₁ : M2) (Λ : ℝ) : Prop :=
  ∃ l : ℝ, 0 < l ∧ l ^ 2 = Λ ∧ ∃ e e' : Fin 2 → ℝ, PV e ∧ PV e' ∧
    A₀ *ᵥ e = l • e ∧ A₁ *ᵥ e' = l • e'

/-- The alternating words are preferred: both mixed products have the
eigenvalue `Λ` on positive eigenvectors. -/
def PrefAlt (A₀ A₁ : M2) (Λ : ℝ) : Prop :=
  ∃ e e' : Fin 2 → ℝ, PV e ∧ PV e' ∧ (A₁ * A₀) *ᵥ e = Λ • e ∧ (A₀ * A₁) *ᵥ e' = Λ • e'

namespace StdPair

variable (P : StdPair)

theorem wR_eq (w : List ℕ) : wR P.m0 P.m1 w = P.wp w := rfl

theorem strict_const (w₁ w₂ : List ℕ) (a b : ℕ) (hab : a + b = 1) :
    StrictOn P.m0 P.m1 (P.lam ^ 2) (w₁ ++ a :: b :: w₂) := by
  intro ρ f hf he
  exact P.eig_strict w₁ w₂ a b hab ρ f hf he

theorem pref_const : PrefConst P.m0 P.m1 (P.lam ^ 2) := by
  refine ⟨P.lam, P.lam_pos, rfl, ![P.c, P.lam - P.a], sw ![P.c, P.lam - P.a], ?_, ?_, P.m0_eig, ?_⟩
  · intro i; fin_cases i
    · simpa using P.hc
    · simpa using P.eigvec_pos
  · intro i; fin_cases i
    · simpa [sw] using P.eigvec_pos
    · simpa [sw] using P.hc
  · rw [m1_eq, sw_sw, m0_eig, sw_smul]

theorem m1_eq_J : P.m1 = Jr * P.m0 * Jr := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [m1, m0, Jr, mul_apply, Fin.sum_univ_two]

/-- The pair's letters after the alternating-bit change. -/
def am (b : ℕ) : M2 := if b = 0 then P.m0 * Jr else Jr * P.m0

theorem am_pair (a b : ℕ) : P.am a * P.am b = P.dm a * P.dm (1 - b) := by
  by_cases ha : a = 0 <;> by_cases hb : b = 0
  · subst ha hb; simp only [am, dm, ite_true, m1_eq_J]
    rw [show 1 - 0 = 1 by rfl]; simp only [one_ne_zero, ite_false]; noncomm_ring
  · simp only [am, dm, ha, hb, ite_true, ite_false, show 1 - b = 0 by omega]
    rw [mul_assoc, ← mul_assoc Jr, Jr_mul_Jr, one_mul]
  · subst hb
    simp only [am, dm, ha, ite_true, ite_false, Nat.sub_zero, one_ne_zero, m1_eq_J]
    rw [show Jr * P.m0 * Jr * (Jr * P.m0 * Jr) = Jr * P.m0 * (Jr * Jr) * P.m0 * Jr by noncomm_ring,
      Jr_mul_Jr]
    noncomm_ring
  · simp only [am, dm, ha, hb, ite_false, show 1 - b = 0 by omega, ite_true, m1_eq_J]
    noncomm_ring

theorem wR_am (w : List ℕ) (hw : Even w.length) :
    wR (P.m0 * Jr) (Jr * P.m0) w = P.wp (alt w) := by
  match w, hw with
  | [], _ => simp [wR, wp, alt]
  | [a], hw => simp at hw
  | a :: b :: w, hw =>
    have hw' : Even w.length := by
      simp only [List.length_cons] at hw
      rcases hw with ⟨k, hk⟩; exact ⟨k - 1, by omega⟩
    rw [wR_cons, wR_cons, ← mul_assoc, alt, wp_cons, wp_cons, ← mul_assoc, wR_am w hw']
    congr 1
    exact P.am_pair a b

end StdPair

/-! The diagonal similarity and the alternating profile -/

/-- The diagonal similarity `diag(p, 1)`. -/
def Dg (p : ℝ) : M2 := !![p, 0; 0, 1]

theorem Dg_mulVec (p : ℝ) (v : Fin 2 → ℝ) : Dg p *ᵥ v = ![p * v 0, v 1] :=
  vec_ext (by simp [Dg, mv0]) (by simp [Dg, mv1])

theorem Dg_inj {p : ℝ} (hp : p ≠ 0) {v w : Fin 2 → ℝ} (h : Dg p *ᵥ v = Dg p *ᵥ w) : v = w := by
  rw [Dg_mulVec, Dg_mulVec] at h
  have h0 := congrFun h 0
  have h1 := congrFun h 1
  simp at h0 h1
  exact vec_ext (by rcases h0 with h0 | h0; exact h0; exact absurd h0 hp) h1

theorem Dg_ne {p : ℝ} (hp : p ≠ 0) {v : Fin 2 → ℝ} (hv : v ≠ 0) : Dg p *ᵥ v ≠ 0 := by
  intro h
  apply hv
  apply Dg_inj hp
  rw [h, mulVec_zero]

theorem intertwine {A₀ A₁ B₀ B₁ D : M2} (h₀ : D * A₀ = B₀ * D) (h₁ : D * A₁ = B₁ * D)
    (w : List ℕ) : D * wR A₀ A₁ w = wR B₀ B₁ w * D := by
  induction w with
  | nil => simp [wR_nil]
  | cons b w ih =>
    rw [wR_cons, wR_cons, ← mul_assoc]
    have hb : D * dmR A₀ A₁ b = dmR B₀ B₁ b * D := by
      unfold dmR; split_ifs
      · exact h₀
      · exact h₁
    rw [hb, mul_assoc, ih, mul_assoc]

theorem conj_mulVec {D A M : M2} (h : D * A = M * D) (v : Fin 2 → ℝ) :
    D *ᵥ (A *ᵥ v) = M *ᵥ (D *ᵥ v) := by
  rw [mulVec_mulVec, h, ← mulVec_mulVec]

namespace StdPair

variable (P : StdPair)

theorem strict_alt {A₀ A₁ : M2} {p : ℝ} (hp : 0 < p) (h₀ : Dg p * A₀ = (P.m0 * Jr) * Dg p)
    (h₁ : Dg p * A₁ = (Jr * P.m0) * Dg p) (w : List ℕ) (hw : Even w.length)
    (hlen : (alt w).length = w.length) (w₁ w₂ : List ℕ) (a b : ℕ) (hab : a + b = 1)
    (halt : alt w = w₁ ++ a :: b :: w₂) : StrictOn A₀ A₁ (P.lam ^ 2) w := by
  intro ρ f hf he
  have key : P.wp (alt w) *ᵥ (Dg p *ᵥ f) = ρ • (Dg p *ᵥ f) := by
    rw [← P.wR_am w hw, mulVec_mulVec, ← intertwine h₀ h₁ w, ← mulVec_mulVec, he, mulVec_smul]
  rw [halt] at key
  have := P.eig_strict w₁ w₂ a b hab ρ _ (Dg_ne hp.ne' hf) key
  rwa [← halt, hlen] at this

theorem pref_alt {A₀ A₁ : M2} {p : ℝ} (hp : 0 < p) (h₀ : Dg p * A₀ = (P.m0 * Jr) * Dg p)
    (h₁ : Dg p * A₁ = (Jr * P.m0) * Dg p) : PrefAlt A₀ A₁ (P.lam ^ 2) := by
  set eB : Fin 2 → ℝ := ![P.c, P.lam - P.a] with heB
  have hpos := P.eigvec_pos
  have hc := P.hc
  have hme : P.m0 *ᵥ eB = P.lam • eB := P.m0_eig
  refine ⟨![(P.lam - P.a) / p, P.c], ![P.c / p, P.lam - P.a], ?_, ?_, ?_, ?_⟩
  · intro i; fin_cases i
    · simp; positivity
    · simpa using hc
  · intro i; fin_cases i
    · simp; positivity
    · simpa using hpos
  · have hD : Dg p *ᵥ ![(P.lam - P.a) / p, P.c] = sw eB := by
      rw [Dg_mulVec]; apply vec_ext
      · simp [sw, heB]; field_simp
      · simp [sw, heB]
    apply Dg_inj hp.ne'
    rw [← mulVec_mulVec, conj_mulVec h₁, conj_mulVec h₀, hD, mulVec_smul, hD,
      ← mulVec_mulVec, ← mulVec_mulVec]
    simp only [hme, mulVec_smul, Jr_mulVec, sw_sw, smul_smul, sq]
  · have hD : Dg p *ᵥ ![P.c / p, P.lam - P.a] = eB := by
      rw [Dg_mulVec]; apply vec_ext
      · simp [heB]; field_simp
      · simp [heB]
    apply Dg_inj hp.ne'
    rw [← mulVec_mulVec, conj_mulVec h₀, conj_mulVec h₁, hD, mulVec_smul, hD,
      ← mulVec_mulVec, ← mulVec_mulVec]
    simp only [hme, mulVec_smul, Jr_mulVec, sw_sw, smul_smul, sq]

end StdPair

/-! The four input cores and the profile of every admissible pair -/

/-- The input word of the period-six loop: `28` on six bits. -/
def l6 : List ℕ := [0, 0, 1, 1, 1, 0]

/-- Its complement. -/
def c6 : List ℕ := [1, 1, 0, 0, 0, 1]

/-- The input word of the period-eighteen loop: `126217` on eighteen bits. -/
def l18 : List ℕ := [1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 1, 1, 0, 1, 1, 1, 1, 0]

/-- Its complement. -/
def c18 : List ℕ := [0, 1, 1, 0, 1, 1, 1, 1, 0, 1, 0, 0, 1, 0, 0, 0, 0, 1]

/-- The four input cores. -/
def inWords : List (List ℕ) := [l6, c6, l18, c18]

theorem inWords_split : ∀ w ∈ inWords, ∃ w₁ w₂ : List ℕ, ∃ a b : ℕ, a + b = 1 ∧
    w = w₁ ++ a :: b :: w₂ := by
  intro w hw
  simp only [inWords, List.mem_cons, List.not_mem_nil, or_false] at hw
  rcases hw with rfl | rfl | rfl | rfl
  · exact ⟨[0], [1, 1, 0], 0, 1, rfl, rfl⟩
  · exact ⟨[1], [0, 0, 1], 1, 0, rfl, rfl⟩
  · exact ⟨[], [0, 1, 0, 0, 0, 0, 1, 0, 1, 1, 0, 1, 1, 1, 1, 0], 1, 0, rfl, rfl⟩
  · exact ⟨[], [1, 0, 1, 1, 1, 1, 0, 1, 0, 0, 1, 0, 0, 0, 0, 1], 0, 1, rfl, rfl⟩

theorem inWords_alt : ∀ w ∈ inWords, Even w.length ∧ (alt w).length = w.length ∧
    ∃ w₁ w₂ : List ℕ, ∃ a b : ℕ, a + b = 1 ∧ alt w = w₁ ++ a :: b :: w₂ := by
  intro w hw
  simp only [inWords, List.mem_cons, List.not_mem_nil, or_false] at hw
  rcases hw with rfl | rfl | rfl | rfl
  · exact ⟨by decide, by decide, [], [1, 0, 1, 1], 0, 1, rfl, by decide⟩
  · exact ⟨by decide, by decide, [], [0, 1, 0, 0], 1, 0, rfl, by decide⟩
  · exact ⟨by decide, by decide, [1], [0, 0, 1, 0, 1, 1, 1, 1, 0, 0, 0, 1, 0, 1, 1], 1, 0, rfl,
      by decide⟩
  · exact ⟨by decide, by decide, [0], [1, 1, 0, 1, 0, 0, 0, 0, 1, 1, 1, 0, 1, 0, 0], 0, 1, rfl,
      by decide⟩

/-- The profile of a real pair: the positivity data, a preferred
two-letter rate `Λ` bounding every input core strictly, and a positive
preferred word (constant or alternating) attaining it. -/
def Profile (A₀ A₁ : M2) : Prop :=
  PosPair A₀ A₁ ∧ ∃ Λ : ℝ, 0 < Λ ∧ (∀ w ∈ inWords, StrictOn A₀ A₁ Λ w) ∧
    (PrefConst A₀ A₁ Λ ∨ PrefAlt A₀ A₁ Λ)

/-- The real cast of a rational matrix. -/
def castM (A : Matrix (Fin 2) (Fin 2) ℚ) : M2 := A.map fun q => (q : ℝ)

theorem castM_fin2 (a b c d : ℚ) : castM !![a, c; d, b] = !![(a : ℝ), c; d, b] := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [castM]

theorem swapJ_conj (a b c d : ℚ) : swapJ * !![a, c; d, b] * swapJ = !![b, d; c, a] := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [swapJ, mul_apply, Fin.sum_univ_two]

theorem Pos_PD {A : M2} (h : Pos A) : PD A := ⟨fun i j => (h i j).le, fun i => h i i⟩

theorem Pos_mul {A B : M2} (hA : Pos A) (hB : Pos B) : Pos (A * B) :=
  Pos_mul_PD hA (Pos_PD hB)

theorem PosPair_of_Pos {A₀ A₁ : M2} (h₀ : Pos A₀) (h₁ : Pos A₁) : PosPair A₀ A₁ :=
  ⟨Pos_PD h₀, Pos_PD h₁, Pos_mul h₀ h₁, Pos_mul h₁ h₀⟩

theorem Pos_fin2 {a b c d : ℝ} (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) (hd : 0 < d) :
    Pos !![a, c; d, b] := by
  intro i j; fin_cases i <;> fin_cases j <;> simpa

theorem profile_comp {a b c d : ℚ} (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) (hd : 0 < d)
    (hκ : (a - b) ^ 2 - (c - d) ^ 2 ≠ 0) :
    Profile !![(a : ℝ), c; d, b] !![(b : ℝ), d; c, a] := by
  have ha' : (0 : ℝ) < a := by exact_mod_cast ha
  have hb' : (0 : ℝ) < b := by exact_mod_cast hb
  have hc' : (0 : ℝ) < c := by exact_mod_cast hc
  have hd' : (0 : ℝ) < d := by exact_mod_cast hd
  refine ⟨PosPair_of_Pos (Pos_fin2 ha' hb' hc' hd') (Pos_fin2 hb' ha' hd' hc'), ?_⟩
  rcases lt_or_gt_of_ne hκ with hlt | hgt
  · have hlt' : ((a : ℝ) - b) ^ 2 < ((c : ℝ) - d) ^ 2 := by
      have : (a - b) ^ 2 < (c - d) ^ 2 := by linarith
      exact_mod_cast this
    let P : StdPair := ⟨c, d, a, b, ha', hb', by positivity, hlt'⟩
    have h₀ : Dg 1 * !![(a : ℝ), c; d, b] = (P.m0 * Jr) * Dg 1 := by
      ext i j; fin_cases i <;> fin_cases j <;>
        simp [Dg, Jr, P, StdPair.m0, mul_apply, Fin.sum_univ_two]
    have h₁ : Dg 1 * !![(b : ℝ), d; c, a] = (Jr * P.m0) * Dg 1 := by
      ext i j; fin_cases i <;> fin_cases j <;>
        simp [Dg, Jr, P, StdPair.m0, mul_apply, Fin.sum_univ_two]
    refine ⟨P.lam ^ 2, pow_pos P.lam_pos 2, ?_, Or.inr (P.pref_alt one_pos h₀ h₁)⟩
    intro w hw
    obtain ⟨he, hl, w₁, w₂, a', b', hab, hs⟩ := inWords_alt w hw
    exact P.strict_alt one_pos h₀ h₁ w he hl w₁ w₂ a' b' hab hs
  · have hgt' : ((c : ℝ) - d) ^ 2 < ((a : ℝ) - b) ^ 2 := by
      have : (c - d) ^ 2 < (a - b) ^ 2 := by linarith
      exact_mod_cast this
    let P : StdPair := ⟨a, b, c, d, hc', hd', by positivity, hgt'⟩
    refine ⟨P.lam ^ 2, pow_pos P.lam_pos 2, ?_, Or.inl P.pref_const⟩
    intro w hw
    obtain ⟨w₁, w₂, a', b', hab, rfl⟩ := inWords_split w hw
    exact P.strict_const w₁ w₂ a' b' hab

theorem profile_shear {h k : ℚ} (hh : 0 < h) (hk : 0 < k) :
    Profile !![1, (h : ℝ); 0, 1] !![1, 0; (k : ℝ), 1] := by
  have hh' : (0 : ℝ) < h := by exact_mod_cast hh
  have hk' : (0 : ℝ) < k := by exact_mod_cast hk
  refine ⟨⟨⟨?_, ?_⟩, ⟨?_, ?_⟩, ?_, ?_⟩, ?_⟩
  · intro i j; fin_cases i <;> fin_cases j <;> simp [hh'.le]
  · intro i; fin_cases i <;> simp
  · intro i j; fin_cases i <;> fin_cases j <;> simp [hk'.le]
  · intro i; fin_cases i <;> simp
  · intro i j; fin_cases i <;> fin_cases j <;> simp [mul_apply, Fin.sum_univ_two] <;> positivity
  · intro i j; fin_cases i <;> fin_cases j <;> simp [mul_apply, Fin.sum_univ_two] <;> positivity
  set p := Real.sqrt ((k : ℝ) / h) with hp
  have hp0 : 0 < p := Real.sqrt_pos.mpr (div_pos hk' hh')
  have hpp : p * p = k / h := Real.mul_self_sqrt (div_pos hk' hh').le
  have hg : 0 < p * h := mul_pos hp0 hh'
  let P : StdPair := ⟨p * h, 0, 1, 1, one_pos, one_pos, by simpa using hg, by simp; positivity⟩
  have h₀ : Dg p * !![1, (h : ℝ); 0, 1] = (P.m0 * Jr) * Dg p := by
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [Dg, Jr, P, StdPair.m0, mul_apply, Fin.sum_univ_two]
  have h₁ : Dg p * !![1, 0; (k : ℝ), 1] = (Jr * P.m0) * Dg p := by
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [Dg, Jr, P, StdPair.m0, mul_apply, Fin.sum_univ_two]
    field_simp at hpp ⊢; linarith
  refine ⟨P.lam ^ 2, pow_pos P.lam_pos 2, ?_, Or.inr (P.pref_alt hp0 h₀ h₁)⟩
  intro w hw
  obtain ⟨he, hl, w₁, w₂, a', b', hab, hs⟩ := inWords_alt w hw
  exact P.strict_alt hp0 h₀ h₁ w he hl w₁ w₂ a' b' hab hs

theorem profile_of_digitPair {C₀ C₁ : Matrix (Fin 2) (Fin 2) ℚ} (h : IsDigitPair C₀ C₁) :
    Profile (castM C₀) (castM C₁) := by
  rcases h with ⟨a, b, c, d, ha, hb, hc, hd, hκ, rfl, rfl⟩ | ⟨h, k, hh, hk, rfl, rfl⟩
  · rw [swapJ_conj, castM_fin2, castM_fin2]
    exact profile_comp ha hb hc hd hκ
  · have e₀ : castM !![1, h; 0, 1] = !![1, (h : ℝ); 0, 1] := by
      ext i j; fin_cases i <;> fin_cases j <;> simp [castM]
    have e₁ : castM !![1, 0; k, 1] = !![1, 0; (k : ℝ), 1] := by
      ext i j; fin_cases i <;> fin_cases j <;> simp [castM]
    rw [e₀, e₁]
    exact profile_shear hh hk

/-! Binary words of the segments -/

/-- The loop input core: `l18` for the alternating loop, `l6` otherwise. -/
def li (al : Bool) : List ℕ := if al then l18 else l6

/-- The complement input core. -/
def ci (al : Bool) : List ℕ := if al then c18 else c6

/-- The loop output core: `10` nine times, or six zeros. -/
def lo (al : Bool) : List ℕ := if al then (List.replicate 9 [1, 0]).flatten else List.replicate 6 0

/-- The complement output core: `01` nine times, or six ones. -/
def co (al : Bool) : List ℕ := if al then (List.replicate 9 [0, 1]).flatten else List.replicate 6 1

/-- The low input word, the binary word of `2 ^ (k + 6) - 5`. -/
def lowIn (k : ℕ) : List ℕ := [1, 1, 0] ++ List.replicate (k + 3) 1

/-- The low output word, the binary word of `2 ^ (k + 3) - 5`. -/
def lowOut (k : ℕ) : List ℕ := [1, 1, 0] ++ List.replicate k 1

/-- The high input word: a connector zero, `t` loop cores, `t`
complement cores and the tail `1111`. -/
def hiIn (al : Bool) (t : ℕ) : List ℕ :=
  0 :: ((List.replicate t (li al)).flatten ++ ((List.replicate t (ci al)).flatten ++ [1, 1, 1, 1]))

/-- The high output word, with the tail `11010001`. -/
def hiOut (al : Bool) (t : ℕ) : List ℕ :=
  0 :: ((List.replicate t (lo al)).flatten ++
    ((List.replicate t (co al)).flatten ++ [1, 1, 0, 1, 0, 0, 0, 1]))

/-- The input of the segment. -/
def nIn (k : ℕ) (al : Bool) (t : ℕ) : ℕ := Nat.ofDigits 2 (lowIn k ++ hiIn al t)

/-- The output of the segment. -/
def nOut (k : ℕ) (al : Bool) (t : ℕ) : ℕ := Nat.ofDigits 2 (lowOut k ++ hiOut al t)

theorem len_li (al : Bool) : (lo al).length = (li al).length := by cases al <;> rfl

theorem len_ci (al : Bool) : (co al).length = (ci al).length := by cases al <;> rfl

theorem carry_li (al : Bool) :
    9 * Nat.ofDigits 2 (li al) + 4 = Nat.ofDigits 2 (lo al) + 2 ^ (li al).length * 4 := by
  cases al <;> decide

theorem carry_ci (al : Bool) :
    9 * Nat.ofDigits 2 (ci al) + 4 = Nat.ofDigits 2 (co al) + 2 ^ (ci al).length * 4 := by
  cases al <;> decide

theorem ofDigits_flatten_succ (w : List ℕ) (t : ℕ) :
    Nat.ofDigits 2 (List.replicate (t + 1) w).flatten =
      Nat.ofDigits 2 w + 2 ^ w.length * Nat.ofDigits 2 (List.replicate t w).flatten := by
  rw [List.replicate_succ, List.flatten_cons, Nat.ofDigits_append]

theorem len_flatten (w : List ℕ) (t : ℕ) :
    ((List.replicate t w).flatten).length = w.length * t := by
  induction t with
  | zero => simp
  | succ t ih => rw [List.replicate_succ, List.flatten_cons, List.length_append, ih]; ring

theorem carry_rep (w o : List ℕ) (hl : o.length = w.length)
    (h : 9 * Nat.ofDigits 2 w + 4 = Nat.ofDigits 2 o + 2 ^ w.length * 4) (t : ℕ) :
    9 * Nat.ofDigits 2 (List.replicate t w).flatten + 4 =
      Nat.ofDigits 2 (List.replicate t o).flatten + 2 ^ (w.length * t) * 4 := by
  induction t with
  | zero => simp
  | succ t ih =>
    rw [ofDigits_flatten_succ, ofDigits_flatten_succ, hl,
      show w.length * (t + 1) = w.length + w.length * t by ring, pow_add]
    zify at h ih ⊢
    linear_combination h + 2 ^ w.length * ih

theorem ofDigits_hi (al : Bool) (t : ℕ) :
    Nat.ofDigits 2 (hiOut al t) = 9 * Nat.ofDigits 2 (hiIn al t) + 8 := by
  have hl := carry_rep _ _ (len_li al) (carry_li al) t
  have hc := carry_rep _ _ (len_ci al) (carry_ci al) t
  simp only [hiOut, hiIn, Nat.ofDigits_cons, Nat.ofDigits_append, len_flatten, len_li, len_ci]
  simp only [Nat.ofDigits_nil]
  zify at hl hc ⊢
  linear_combination (-2 : ℤ) * hl - 2 * 2 ^ ((li al).length * t) * hc

theorem ofDigits_ones (n : ℕ) : Nat.ofDigits 2 (List.replicate n 1) + 1 = 2 ^ n := by
  induction n with
  | zero => simp
  | succ n ih => rw [List.replicate_succ, Nat.ofDigits_cons, pow_succ]; omega

theorem ofDigits_low (n : ℕ) :
    Nat.ofDigits 2 ([1, 1, 0] ++ List.replicate n 1) + 5 = 2 ^ (n + 3) := by
  rw [Nat.ofDigits_append, pow_add]
  have := ofDigits_ones n
  simp [Nat.ofDigits]
  omega

theorem len_lowIn (k : ℕ) : (lowIn k).length = k + 6 := by simp [lowIn]

theorem len_lowOut (k : ℕ) : (lowOut k).length = k + 3 := by simp [lowOut]

/-- The common middle value `y = 2 ^ (k + 3) (A + 1)` of the segment. -/
def yv (k : ℕ) (al : Bool) (t : ℕ) : ℕ := 2 ^ (k + 3) * (Nat.ofDigits 2 (hiIn al t) + 1)

theorem nIn_eq (k : ℕ) (al : Bool) (t : ℕ) : nIn k al t + 5 = 8 * yv k al t := by
  unfold nIn yv
  rw [Nat.ofDigits_append, len_lowIn]
  have := ofDigits_low (k + 3)
  rw [show k + 3 + 3 = k + 6 by ring] at this
  rw [show 2 ^ (k + 6) = 8 * 2 ^ (k + 3) by
    rw [show k + 6 = 3 + (k + 3) by ring, pow_add]; norm_num]
    at this ⊢
  unfold lowIn
  nlinarith

theorem nOut_eq (k : ℕ) (al : Bool) (t : ℕ) : nOut k al t + 5 = 9 * yv k al t := by
  unfold nOut yv
  rw [Nat.ofDigits_append, len_lowOut, ofDigits_hi]
  have := ofDigits_low k
  unfold lowOut
  nlinarith

theorem yv_pos (k : ℕ) (al : Bool) (t : ℕ) : 1 ≤ yv k al t := by
  unfold yv; exact Nat.one_le_iff_ne_zero.mpr (by positivity)

/-! Canonical words, residues and the guarded 110 segment -/

theorem bits_core (al : Bool) :
    (∀ x ∈ li al, x < 2) ∧ (∀ x ∈ ci al, x < 2) ∧ (∀ x ∈ lo al, x < 2) ∧ (∀ x ∈ co al, x < 2) := by
  cases al <;> decide

theorem bits_flatten {w : List ℕ} (h : ∀ x ∈ w, x < 2) (t : ℕ) :
    ∀ x ∈ (List.replicate t w).flatten, x < 2 := by
  intro x hx
  simp only [List.mem_flatten, List.mem_replicate] at hx
  obtain ⟨l, ⟨_, rfl⟩, hl⟩ := hx
  exact h x hl

theorem bits_low (n : ℕ) : ∀ x ∈ [1, 1, 0] ++ List.replicate n 1, x < 2 := by
  intro x hx
  simp only [List.mem_append, List.mem_cons, List.mem_replicate, List.not_mem_nil, or_false] at hx
  omega

theorem digits_nIn (k : ℕ) (al : Bool) (t : ℕ) :
    Nat.digits 2 (nIn k al t) = lowIn k ++ hiIn al t := by
  unfold nIn
  apply Nat.digits_ofDigits _ (by norm_num)
  · intro x hx
    rcases List.mem_append.mp hx with h | h
    · exact bits_low _ x h
    · simp only [hiIn, List.mem_cons, List.mem_append] at h
      rcases h with rfl | h | h | h
      · norm_num
      · exact bits_flatten (bits_core al).1 t x h
      · exact bits_flatten (bits_core al).2.1 t x h
      · simp at h; omega
  · intro h
    simp [hiIn]

theorem digits_nOut (k : ℕ) (al : Bool) (t : ℕ) :
    Nat.digits 2 (nOut k al t) = lowOut k ++ hiOut al t := by
  unfold nOut
  apply Nat.digits_ofDigits _ (by norm_num)
  · intro x hx
    rcases List.mem_append.mp hx with h | h
    · exact bits_low _ x h
    · simp only [hiOut, List.mem_cons, List.mem_append] at h
      rcases h with rfl | h | h | h
      · norm_num
      · exact bits_flatten (bits_core al).2.2.1 t x h
      · exact bits_flatten (bits_core al).2.2.2 t x h
      · simp at h; omega
  · intro h
    simp [hiOut]

theorem len_out (k : ℕ) (al : Bool) (t : ℕ) :
    (Nat.digits 2 (nOut k al t)).length = (Nat.digits 2 (nIn k al t)).length + 1 := by
  rw [digits_nIn, digits_nOut]
  simp only [List.length_append, len_lowIn, len_lowOut, hiIn, hiOut, List.length_cons,
    len_flatten, len_li, len_ci, List.length_nil]
  ring

theorem mod_low (a m s e : ℕ) (h : s ≤ e) : (a + 2 ^ e * m) % 2 ^ s = a % 2 ^ s := by
  obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le h
  rw [pow_add, mul_assoc, Nat.add_mul_mod_self_left]

theorem mod_nIn (s k : ℕ) (hk : s ≤ k + 3) (al : Bool) (t : ℕ) :
    nIn k al t % 2 ^ s = Nat.ofDigits 2 (lowIn k) % 2 ^ s := by
  unfold nIn; rw [Nat.ofDigits_append, len_lowIn]; exact mod_low _ _ _ _ (by omega)

theorem mod_nOut (s k : ℕ) (hk : s ≤ k + 3) (al : Bool) (t : ℕ) :
    nOut k al t % 2 ^ s = Nat.ofDigits 2 (lowOut k) % 2 ^ s := by
  unfold nOut; rw [Nat.ofDigits_append, len_lowOut]; exact mod_low _ _ _ _ hk

theorem v2_le (n : ℕ) (h : (n + 1) % 8 ≠ 0) : padicValNat 2 (n + 1) ≤ 2 := by
  by_contra hc
  have : 2 ^ 3 ∣ n + 1 := (padicValNat_dvd_iff_le (by omega)).mpr (by omega)
  omega

/-- Three guarded shortcut steps carry `8 y - 5` to `9 y - 5`. -/
theorem step3 (f : ℕ → ℚ) (d : ℕ) (hd : 2 ≤ d)
    (hT : ∀ n : ℕ, 2 ≤ n → padicValNat 2 (n + 1) ≤ d → f (collatzT n) ≤ f n)
    (y : ℕ) (hy : 1 ≤ y) : f (9 * y - 5) ≤ f (8 * y - 5) := by
  have e1 : collatzT (8 * y - 5) = 12 * y - 7 := by
    rw [collatzT_of_odd (by omega)]; omega
  have e2 : collatzT (12 * y - 7) = 18 * y - 10 := by
    rw [collatzT_of_odd (by omega)]; omega
  have e3 : collatzT (18 * y - 10) = 9 * y - 5 := by
    rw [collatzT_of_even (by omega)]; omega
  have h1 := hT (8 * y - 5) (by omega) (le_trans (v2_le _ (by omega)) hd)
  have h2 := hT (12 * y - 7) (by omega) (le_trans (v2_le _ (by omega)) hd)
  have h3 := hT (18 * y - 10) (by omega) (le_trans (v2_le _ (by omega)) hd)
  rw [e1] at h1; rw [e2] at h2; rw [e3] at h3
  linarith

theorem segment_le (f : ℕ → ℚ) (d : ℕ) (hd : 2 ≤ d)
    (hT : ∀ n : ℕ, 2 ≤ n → padicValNat 2 (n + 1) ≤ d → f (collatzT n) ≤ f n)
    (k : ℕ) (al : Bool) (t : ℕ) : f (nOut k al t) ≤ f (nIn k al t) := by
  have h := step3 f d hd hT (yv k al t) (yv_pos k al t)
  have e1 : nOut k al t = 9 * yv k al t - 5 := by have := nOut_eq k al t; omega
  have e2 : nIn k al t = 8 * yv k al t - 5 := by have := nIn_eq k al t; omega
  rw [e1, e2]; exact h

/-! The rational components as real bilinear forms -/

theorem castM_mul (A B : Matrix (Fin 2) (Fin 2) ℚ) : castM (A * B) = castM A * castM B := by
  ext i j; simp [castM, mul_apply, Fin.sum_univ_two]

theorem castM_one : castM (1 : Matrix (Fin 2) (Fin 2) ℚ) = 1 := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [castM]

theorem castM_smul (x : ℚ) (A : Matrix (Fin 2) (Fin 2) ℚ) : castM (x • A) = (x : ℝ) • castM A := by
  ext i j; simp [castM]

theorem castM_wordProd (A₀ A₁ : Matrix (Fin 2) (Fin 2) ℚ) (n : ℕ) :
    castM (wordProd A₀ A₁ n) = wR (castM A₀) (castM A₁) (Nat.digits 2 n) := by
  unfold wordProd wR
  generalize Nat.digits 2 n = l
  induction l with
  | nil => simp [castM_one]
  | cons b l ih =>
    simp only [List.map_cons, List.prod_cons, castM_mul, ih]
    congr 1
    unfold digitMat dmR; split_ifs <;> rfl

/-- The real boundary rows of a component. -/
def uR {s : ℕ} (F : Component s) (r : Fin (2 ^ s)) : Fin 2 → ℝ := fun i => (F.u r i : ℝ)

/-- The real boundary columns of a component. -/
def vR {s : ℕ} (F : Component s) (r : Fin (2 ^ s)) : Fin 2 → ℝ := fun i => (F.v r i : ℝ)

/-- The real scaled digit matrix `x C₀` of a component. -/
def A0 {s : ℕ} (F : Component s) : M2 := (F.x : ℝ) • castM F.C₀

/-- The real scaled digit matrix `y C₁` of a component. -/
def A1 {s : ℕ} (F : Component s) : M2 := (F.y : ℝ) • castM F.C₁

theorem H_cast {s : ℕ} (F : Component s) (n : ℕ) (r : Fin (2 ^ s)) (hr : n % 2 ^ s = r.val) :
    (F.H n : ℝ) = dotProduct (uR F r) (wR (A0 F) (A1 F) (Nat.digits 2 n) *ᵥ vR F r) := by
  have e : (⟨n % 2 ^ s, Nat.mod_lt _ (pow_pos (by norm_num) s)⟩ : Fin (2 ^ s)) = r := Fin.ext hr
  unfold Component.H
  rw [e, A0, A1, ← castM_smul, ← castM_smul, ← castM_wordProd]
  simp [dotProduct, mulVec, castM, uR, vR, Fin.sum_univ_two]

theorem PD_smul {x : ℝ} (hx : 0 < x) {M : M2} (h : PD M) : PD (x • M) :=
  ⟨fun i j => by simpa using mul_nonneg hx.le (h.1 i j), fun i => by simpa using mul_pos hx (h.2 i)⟩

theorem PD_A {s : ℕ} {F : Component s} (hF : F.Admissible)
    (hpp : PosPair (castM F.C₀) (castM F.C₁)) :
    PD (A0 F) ∧ PD (A1 F) :=
  ⟨PD_smul (by exact_mod_cast hF.1) hpp.1, PD_smul (by exact_mod_cast hF.2.1) hpp.2.1⟩

theorem uR_pos {s : ℕ} {F : Component s} (hF : F.Admissible) (r : Fin (2 ^ s)) : PV (uR F r) :=
  fun i => by unfold uR; exact_mod_cast hF.2.2.2.1 r i

theorem vR_pos {s : ℕ} {F : Component s} (hF : F.Admissible) (r : Fin (2 ^ s)) : PV (vR F r) :=
  fun i => by unfold vR; exact_mod_cast hF.2.2.2.2 r i

theorem H_nonneg {s : ℕ} {F : Component s} (hF : F.Admissible)
    (hpp : PosPair (castM F.C₀) (castM F.C₁)) (n : ℕ) : 0 ≤ F.H n := by
  have h := H_cast F n ⟨n % 2 ^ s, Nat.mod_lt _ (pow_pos (by norm_num) s)⟩ rfl
  have hA := PD_A hF hpp
  have : (0 : ℝ) ≤ F.H n := by
    rw [h]
    exact dot_nonneg (fun i => (uR_pos hF _ i).le)
      (NV_mulVec (PD_wR hA.1 hA.2 _).1 (fun i => (vR_pos hF _ i).le))
  exact_mod_cast this

theorem dmR_zero (A₀ A₁ : M2) : dmR A₀ A₁ 0 = A₀ := rfl

theorem wR_in (A₀ A₁ : M2) (k : ℕ) (al : Bool) (t : ℕ) :
    wR A₀ A₁ (lowIn k ++ hiIn al t) =
      wR A₀ A₁ (lowIn k) * A₀ * wR A₀ A₁ (li al) ^ t * wR A₀ A₁ (ci al) ^ t *
        wR A₀ A₁ [1, 1, 1, 1] := by
  rw [hiIn, wR_append, wR_cons, wR_append, wR_append, wR_flatten_replicate, wR_flatten_replicate,
    dmR_zero]
  simp only [mul_assoc]

theorem wR_out (A₀ A₁ : M2) (k : ℕ) (al : Bool) (t : ℕ) :
    wR A₀ A₁ (lowOut k ++ hiOut al t) =
      wR A₀ A₁ (lowOut k) * A₀ * wR A₀ A₁ (lo al) ^ t * wR A₀ A₁ (co al) ^ t *
        wR A₀ A₁ [1, 1, 0, 1, 0, 0, 0, 1] := by
  rw [hiOut, wR_append, wR_cons, wR_append, wR_append, wR_flatten_replicate, wR_flatten_replicate,
    dmR_zero]
  simp only [mul_assoc]

/-- Half the length of the input cores. -/
def hl (al : Bool) : ℕ := if al then 9 else 3

theorem len_li_hl (al : Bool) : (li al).length = 2 * hl al := by cases al <;> rfl

theorem len_ci_hl (al : Bool) : (ci al).length = 2 * hl al := by cases al <;> rfl

theorem wR_li_smul (x y : ℝ) (A₀ A₁ : M2) (al : Bool) :
    wR (x • A₀) (y • A₁) (li al) = (x * y) ^ hl al • wR A₀ A₁ (li al) := by
  rw [wR_smul, mul_pow]
  cases al <;> rfl

theorem wR_ci_smul (x y : ℝ) (A₀ A₁ : M2) (al : Bool) :
    wR (x • A₀) (y • A₁) (ci al) = (x * y) ^ hl al • wR A₀ A₁ (ci al) := by
  rw [wR_smul, mul_pow]
  cases al <;> rfl

theorem li_mem (al : Bool) : li al ∈ inWords := by cases al <;> simp [li, inWords]

theorem ci_mem (al : Bool) : ci al ∈ inWords := by cases al <;> simp [ci, inWords]

/-- The upper growth bound of every component on the segment inputs. -/
theorem in_upper {s : ℕ} {F : Component s} (hF : F.Admissible)
    (hpp : PosPair (castM F.C₀) (castM F.C₁)) {Λ : ℝ} (hΛ : 0 < Λ)
    (hst : ∀ w ∈ inWords, StrictOn (castM F.C₀) (castM F.C₁) Λ w) (k : ℕ) (hk : s ≤ k + 3)
    (al : Bool) : ∃ K θ : ℝ, 0 ≤ θ ∧ θ < ((F.x : ℝ) * F.y * Λ) ^ (li al).length ∧
      ∀ t, (F.H (nIn k al t) : ℝ) ≤ K * θ ^ t := by
  have hx : (0 : ℝ) < F.x := by exact_mod_cast hF.1
  have hy : (0 : ℝ) < F.y := by exact_mod_cast hF.2.1
  have hA := PD_A hF hpp
  obtain ⟨w₁, w₂, a, b, hab, hw⟩ := inWords_split _ (li_mem al)
  obtain ⟨w₁', w₂', a', b', hab', hw'⟩ := inWords_split _ (ci_mem al)
  have hP : Pos (wR (castM F.C₀) (castM F.C₁) (li al)) := by rw [hw]; exact Pos_wR hpp _ _ _ _ hab
  have hP' : Pos (wR (castM F.C₀) (castM F.C₁) (ci al)) := by
    rw [hw']; exact Pos_wR hpp _ _ _ _ hab'
  obtain ⟨ρ, hρ, f, hf, he⟩ := perron _ (hP 0 0).le (hP 0 1) (hP 1 0)
  obtain ⟨ρ', hρ', f', hf', he'⟩ := perron _ (hP' 0 0).le (hP' 0 1) (hP' 1 0)
  have hfne : f ≠ 0 := fun h => by have := hf 0; rw [h] at this; simp at this
  have hfne' : f' ≠ 0 := fun h => by have := hf' 0; rw [h] at this; simp at this
  have s1 := hst _ (li_mem al) ρ f hfne he
  have s2 := hst _ (ci_mem al) ρ' f' hfne' he'
  rw [len_li_hl, pow_mul'] at s1
  rw [len_ci_hl, pow_mul'] at s2
  have hΛh : 0 < Λ ^ hl al := pow_pos hΛ _
  have r1 : ρ < Λ ^ hl al := (pow_lt_pow_iff_left₀ hρ hΛh.le two_ne_zero).mp s1
  have r2 : ρ' < Λ ^ hl al := (pow_lt_pow_iff_left₀ hρ' hΛh.le two_ne_zero).mp s2
  set σ := ((F.x : ℝ) * F.y) ^ hl al with hσ
  have hσp : 0 < σ := by positivity
  have eP : wR (A0 F) (A1 F) (li al) *ᵥ f = (σ * ρ) • f := by
    rw [A0, A1, wR_li_smul, smul_mulVec, he, smul_smul]
  have eP' : wR (A0 F) (A1 F) (ci al) *ᵥ f' = (σ * ρ') • f' := by
    rw [A0, A1, wR_ci_smul, smul_mulVec, he', smul_smul]
  have hX : NN (wR (A0 F) (A1 F) (lowIn k) * A0 F) := NN_mul (PD_wR hA.1 hA.2 _).1 hA.1.1
  set r : Fin (2 ^ s) := ⟨Nat.ofDigits 2 (lowIn k) % 2 ^ s, Nat.mod_lt _ (pow_pos (by norm_num) s)⟩
    with hr
  obtain ⟨K, hK⟩ := upper_bound (fun i => (uR_pos hF r i).le) hX (PD_wR hA.1 hA.2 (li al)).1
    (PD_wR hA.1 hA.2 (ci al)).1 (PD_wR hA.1 hA.2 [1, 1, 1, 1]).1 (fun i => (vR_pos hF r i).le)
    (by positivity) hf hf' eP eP'
  refine ⟨K, σ * ρ * (σ * ρ'), by positivity, ?_, fun t => ?_⟩
  · rw [len_li_hl, pow_mul', mul_pow, ← hσ]
    have h1 : ρ * ρ' < Λ ^ hl al * Λ ^ hl al := mul_lt_mul'' r1 r2 hρ hρ'
    have h2 : 0 < σ * σ := mul_pos hσp hσp
    nlinarith
  · rw [H_cast F _ r (mod_nIn s k hk al t), digits_nIn, wR_in]
    exact hK t

/-! The chosen output component and the finite mixture -/

theorem wR_replicate (A₀ A₁ : M2) (n b : ℕ) : wR A₀ A₁ (List.replicate n b) = dmR A₀ A₁ b ^ n := by
  simp [wR, List.map_replicate, List.prod_replicate]

theorem dmR_one (A₀ A₁ : M2) : dmR A₀ A₁ 1 = A₁ := rfl

theorem wR_pair (A₀ A₁ : M2) (a b : ℕ) : wR A₀ A₁ [a, b] = dmR A₀ A₁ a * dmR A₀ A₁ b := by
  simp [wR]

/-- The lower growth bound of the chosen component on the segment
outputs, along its preferred loop. -/
theorem out_lower {s : ℕ} {F : Component s} (hF : F.Admissible)
    (hpp : PosPair (castM F.C₀) (castM F.C₁)) {Λ : ℝ} (hΛ : 0 < Λ) (al : Bool)
    (hpref : if al then PrefAlt (castM F.C₀) (castM F.C₁) Λ
      else PrefConst (castM F.C₀) (castM F.C₁) Λ) (k : ℕ) (hk : s ≤ k + 3) :
    ∃ c : ℝ, 0 < c ∧ ∀ t, c * (((F.x : ℝ) * F.y * Λ) ^ (li al).length) ^ t ≤
      (F.H (nOut k al t) : ℝ) := by
  have hx : (0 : ℝ) < F.x := by exact_mod_cast hF.1
  have hy : (0 : ℝ) < F.y := by exact_mod_cast hF.2.1
  have hA := PD_A hF hpp
  obtain ⟨σ, σ', e, e', hσ', he, he', hee, hee', hprod⟩ : ∃ σ σ' : ℝ, ∃ e e' : Fin 2 → ℝ,
      0 ≤ σ' ∧ PV e ∧ PV e' ∧ wR (A0 F) (A1 F) (lo al) *ᵥ e = σ • e ∧
      wR (A0 F) (A1 F) (co al) *ᵥ e' = σ' • e' ∧
      σ * σ' = ((F.x : ℝ) * F.y * Λ) ^ (li al).length := by
    cases al
    · simp only [Bool.false_eq_true, ite_false] at hpref
      obtain ⟨l, hl, hlΛ, e, e', he, he', h0, h1⟩ := hpref
      refine ⟨(F.x * l) ^ 6, (F.y * l) ^ 6, e, e', by positivity, he, he', ?_, ?_, ?_⟩
      · rw [show lo false = List.replicate 6 0 from rfl, wR_replicate, dmR_zero]
        apply pow_eig
        rw [A0, smul_mulVec, h0, smul_smul]
      · rw [show co false = List.replicate 6 1 from rfl, wR_replicate, dmR_one]
        apply pow_eig
        rw [A1, smul_mulVec, h1, smul_smul]
      · rw [← hlΛ, show (li false).length = 6 from rfl]; ring
    · simp only [ite_true] at hpref
      obtain ⟨e, e', he, he', h0, h1⟩ := hpref
      refine ⟨((F.x : ℝ) * F.y * Λ) ^ 9, ((F.x : ℝ) * F.y * Λ) ^ 9, e, e', by positivity, he, he',
        ?_, ?_, ?_⟩
      · rw [show lo true = (List.replicate 9 [1, 0]).flatten from rfl, wR_flatten_replicate,
          wR_pair, dmR_zero, dmR_one]
        apply pow_eig
        rw [A0, A1, smul_mul_smul_comm, smul_mulVec, h0, smul_smul]; congr 1; ring
      · rw [show co true = (List.replicate 9 [0, 1]).flatten from rfl, wR_flatten_replicate,
          wR_pair, dmR_zero, dmR_one]
        apply pow_eig
        rw [A0, A1, smul_mul_smul_comm, smul_mulVec, h1, smul_smul]
      · rw [show (li true).length = 18 from rfl]; ring
  set r : Fin (2 ^ s) := ⟨Nat.ofDigits 2 (lowOut k) % 2 ^ s, Nat.mod_lt _ (pow_pos (by norm_num) s)⟩
    with hr
  obtain ⟨c, hc, hlow⟩ := lower_bound (uR_pos hF r) (PD_mul (PD_wR hA.1 hA.2 (lowOut k)) hA.1)
    (PD_wR hA.1 hA.2 (lo al)).1 (PD_wR hA.1 hA.2 (co al)).1
    (PD_wR hA.1 hA.2 [1, 1, 0, 1, 0, 0, 0, 1]) (vR_pos hF r) hσ' he he' hee hee'
  refine ⟨c, hc, fun t => ?_⟩
  rw [H_cast F _ r (mod_nOut s k hk al t), digits_nOut, wR_out, ← hprod]
  exact hlow t

/-- Finitely many strictly smaller exponential rates are eventually
beaten by one positive multiple of the larger rate. -/
theorem eventually_lt {ι : Type} [Fintype ι] (K θ : ι → ℝ) (hθ : ∀ j, 0 ≤ θ j) {Θ c : ℝ}
    (hΘ : 0 < Θ) (hlt : ∀ j, θ j < Θ) (hc : 0 < c) :
    ∃ t : ℕ, ∑ j, K j * θ j ^ t < c * Θ ^ t := by
  have hlim : Filter.Tendsto (fun t : ℕ => ∑ j, K j * (θ j / Θ) ^ t) Filter.atTop
      (nhds (∑ j : ι, K j * 0)) := by
    apply tendsto_finsetSum
    intro j _
    apply Filter.Tendsto.const_mul
    exact tendsto_pow_atTop_nhds_zero_of_lt_one (div_nonneg (hθ j) hΘ.le)
      ((div_lt_one hΘ).mpr (hlt j))
  simp only [mul_zero, Finset.sum_const_zero] at hlim
  obtain ⟨t, ht⟩ := (hlim.eventually (gt_mem_nhds hc)).exists
  refine ⟨t, ?_⟩
  have hΘt : 0 < Θ ^ t := pow_pos hΘ t
  have e : ∑ j, K j * θ j ^ t = Θ ^ t * ∑ j, K j * (θ j / Θ) ^ t := by
    rw [Finset.mul_sum]; congr 1; ext j; rw [div_pow]; field_simp
  rw [e, mul_comm c]
  exact mul_lt_mul_of_pos_left ht hΘt

theorem claim : statement := by
  intro s _hs ι _ _ F hF useMax withLength d hd ⟨_hcoer, hT⟩
  have hprof : ∀ j, Profile (castM (F j).C₀) (castM (F j).C₁) :=
    fun j => profile_of_digitPair (hF j).2.2.1
  choose Λ hΛ using fun j => (hprof j).2
  set rate : ι → ℝ := fun j => ((F j).x : ℝ) * (F j).y * Λ j with hrate
  have hrate_pos : ∀ j, 0 < rate j := by
    intro j
    have hx : (0 : ℝ) < (F j).x := by exact_mod_cast (hF j).1
    have hy : (0 : ℝ) < (F j).y := by exact_mod_cast (hF j).2.1
    have := (hΛ j).1
    simp only [hrate]; positivity
  obtain ⟨jm, -, hjm⟩ := Finset.exists_max_image Finset.univ rate Finset.univ_nonempty
  obtain ⟨al, hal⟩ : ∃ al : Bool, if al then PrefAlt (castM (F jm).C₀) (castM (F jm).C₁) (Λ jm)
      else PrefConst (castM (F jm).C₀) (castM (F jm).C₁) (Λ jm) := by
    rcases (hΛ jm).2.2 with h | h
    · exact ⟨false, by simpa using h⟩
    · exact ⟨true, by simpa using h⟩
  obtain ⟨c, hc, hlow⟩ := out_lower (hF jm) (hprof jm).1 (hΛ jm).1 al hal (s + 1) (by omega)
  choose K θ hθ0 hθlt hup using
    fun j => in_upper (hF j) (hprof j).1 (hΛ j).1 (hΛ j).2.1 (s + 1) (by omega) al
  have hΘ : 0 < rate jm ^ (li al).length := pow_pos (hrate_pos jm) _
  have hθΘ : ∀ j, θ j < rate jm ^ (li al).length := fun j =>
    lt_of_lt_of_le (hθlt j) (pow_le_pow_left₀ (hrate_pos j).le (hjm j (Finset.mem_univ _)) _)
  obtain ⟨t, ht⟩ := eventually_lt K θ hθ0 hΘ hθΘ hc
  have key : ∑ j, ((F j).H (nIn (s + 1) al t) : ℝ) < ((F jm).H (nOut (s + 1) al t) : ℝ) :=
    calc ∑ j, ((F j).H (nIn (s + 1) al t) : ℝ) ≤ ∑ j, K j * θ j ^ t :=
          Finset.sum_le_sum fun j _ => hup j t
      _ < c * (rate jm ^ (li al).length) ^ t := ht
      _ ≤ _ := hlow t
  have keyQ : ∑ j, (F j).H (nIn (s + 1) al t) < (F jm).H (nOut (s + 1) al t) := by
    exact_mod_cast key
  have hnn : ∀ j n, 0 ≤ (F j).H n := fun j n => H_nonneg (hF j) (hprof j).1 n
  have hle := segment_le (rank F useMax withLength) d hd hT (s + 1) al t
  have hlen : ((Nat.digits 2 (nOut (s + 1) al t)).length : ℚ) =
      (Nat.digits 2 (nIn (s + 1) al t)).length + 1 := by
    rw [len_out]; push_cast; ring
  have hsum_out : (F jm).H (nOut (s + 1) al t) ≤ ∑ j, (F j).H (nOut (s + 1) al t) :=
    Finset.single_le_sum (fun j _ => hnn j _) (Finset.mem_univ jm)
  have hsup_in : Finset.univ.sup' Finset.univ_nonempty (fun j => (F j).H (nIn (s + 1) al t)) ≤
      ∑ j, (F j).H (nIn (s + 1) al t) :=
    Finset.sup'_le _ _ fun j _ => Finset.single_le_sum (fun j _ => hnn j _) (Finset.mem_univ j)
  have hsup_out : (F jm).H (nOut (s + 1) al t) ≤
      Finset.univ.sup' Finset.univ_nonempty (fun j => (F j).H (nOut (s + 1) al t)) :=
    Finset.le_sup' (fun j => (F j).H (nOut (s + 1) al t)) (Finset.mem_univ jm)
  revert hle
  rw [imp_false, not_le]
  cases useMax <;> cases withLength <;> simp only [rank, Bool.false_eq_true, ite_false, ite_true]
  · linarith
  · rw [hlen]; linarith
  · linarith
  · rw [hlen]
    apply max_lt
    · exact lt_of_lt_of_le (lt_of_le_of_lt hsup_in keyQ) (le_trans hsup_out (le_max_left _ _))
    · exact lt_of_lt_of_le (lt_add_one _) (le_max_right _ _)

end Collatz.L961
