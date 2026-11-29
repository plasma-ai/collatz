/-
Collatz/G1Tower/L3162_ConvexTailNormalization/Proof.lean -- proof of claim L3162.

Wiki claim: wiki/theory/g1_tower/L3162_convex_tail_normalization (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Tape coordinates: `T`, `S` strictly increase, `A_j` is odd,
  `u_(j+1) - u_j = A_j 2^T_j / 3^S_(j+1)`.
* Convexity combinatorics: for a strictly convex clock the Hankel-indexed
  sums `sum_i W(pi i + i)` are least exactly on the antidiagonal
  (`hankel_min`, by a supporting line) and `sum_i J(pi i + i)` is greatest
  exactly on the diagonal (`hankel_max`, from `2 J(a+b) <= J(2a) + J(2b)`).
* Ultrametric Leibniz expansion: a determinant whose entries have exact
  norms and a unique extremal permutation has that norm
  (`norm_det_eq_of_unique_min`, `norm_det_hankel_min/max`).
* The pencil: row and column differences turn `det (X + u_(t_(i+j)))` into
  `det (u_(t_(i+j))) + X det (second differences)` (`det_hankel_add`,
  `hankelPoly_eq`), so `H_n` is affine with `a_n` the Hankel determinant of
  second differences and `b_n` the Hankel determinant of the samples.
* Dyadic leg: `rho` is the limit of `-u_b` in `Q_2`, `v2(rho + u_j) = T_j`,
  `v2(u_b - u_a) = T_a`, hence the exact valuations of `H_n(rho)`, `a_n`
  and `b_n` (`dyadic_norms`), the primitive pair `(A_n, B_n)` and its exact
  precision (`primitive_two`), and the bound for an integer realizing the
  tape (`realizes_eq_rho`, `part2`).
* Existence of convex samples by minimal-increment choice
  (`exists_convex_sample`).
* Triadic leg for `g = 1`: `E_j` is a 3-adic unit for `j >= 1`, the second
  differences have 3-adic norm `3^S(t_(l+2))`, so `a_n` has norm `3^D` and
  `b_n` norm at most `3^(D-1)`; denominators are powers of three
  (`threeRing`), giving the minimal denominator and the 3-adic shape of the
  primitive pair (`part3`).
* Restart: `3^S_s rho + E_s = 2^T_s rho_local` (`rho_shift`), the pulled-back
  pair is coprime, and its valuation is `T_s + V_local` (`part4`).
-/
import Collatz.G1Tower.L3162_ConvexTailNormalization.Statement

namespace Collatz.L3162

open Polynomial

/-! ### Tape coordinates -/

theorem T_succ (d g : ℕ → ℕ) (j : ℕ) : T d g (j + 1) = T d g j + g j + d (j + 1) := rfl

theorem S_succ (d : ℕ → ℕ) (j : ℕ) : S d (j + 1) = S d j + d j := rfl

theorem E_succ (d g : ℕ → ℕ) (j : ℕ) :
    E d g (j + 1) = 3 ^ d j * E d g j + aGap g j * 2 ^ T d g j := rfl

theorem T_lt_succ (d g : ℕ → ℕ) (hg : ∀ j, 0 < g j) (j : ℕ) : T d g j < T d g (j + 1) := by
  rw [T_succ]; have := hg j; omega

theorem T_strictMono (d g : ℕ → ℕ) (hg : ∀ j, 0 < g j) : StrictMono (T d g) :=
  strictMono_nat_of_lt_succ (T_lt_succ d g hg)

theorem S_strictMono (d : ℕ → ℕ) (hd : ∀ j, 0 < d j) : StrictMono (S d) :=
  strictMono_nat_of_lt_succ fun j => by rw [S_succ]; have := hd j; omega

theorem le_T (d g : ℕ → ℕ) (hg : ∀ j, 0 < g j) (j : ℕ) : j ≤ T d g j :=
  (T_strictMono d g hg).le_apply

theorem aGap_odd (g : ℕ → ℕ) (hg : ∀ j, 0 < g j) (j : ℕ) : Odd (aGap g j) := by
  obtain ⟨k, hk⟩ : ∃ k, g j = k + 1 := ⟨g j - 1, by have := hg j; omega⟩
  refine ⟨2 ^ k - 1, ?_⟩
  unfold aGap; rw [hk, pow_succ]; ring

theorem u_zero (d g : ℕ → ℕ) : u d g 0 = 0 := by simp [u, E]

theorem u_succ_sub (d g : ℕ → ℕ) (j : ℕ) :
    u d g (j + 1) - u d g j = (aGap g j : ℚ) * 2 ^ T d g j / 3 ^ S d (j + 1) := by
  unfold u
  rw [E_succ, S_succ]
  push_cast
  field_simp
  ring

/-! ### Convexity combinatorics -/

theorem sc_diff_lt {f : ℕ → ℕ} (hf : StrictConvex f) {a b : ℕ} (h : a < b) :
    (f (a + 1) : ℤ) - f a < (f (b + 1) : ℤ) - f b := by
  have hm : StrictMono fun l => (f (l + 1) : ℤ) - f l :=
    strictMono_nat_of_lt_succ fun l => hf l
  exact hm h

theorem sc_shift_le {f : ℕ → ℕ} (hf : StrictConvex f) (k : ℕ) {x y : ℕ} (h : x ≤ y) :
    (f (x + k) : ℤ) - f x ≤ (f (y + k) : ℤ) - f y := by
  induction k with
  | zero => simp
  | succ k ih =>
    have h1 : (f (x + k + 1) : ℤ) - f (x + k) ≤ (f (y + k + 1) : ℤ) - f (y + k) := by
      rcases Nat.lt_or_ge (x + k) (y + k) with h2 | h2
      · exact (sc_diff_lt hf h2).le
      · have : x + k = y + k := by omega
        rw [this]
    have := ih
    rw [← add_assoc, ← add_assoc]
    omega

theorem sc_shift_lt {f : ℕ → ℕ} (hf : StrictConvex f) (k : ℕ) (hk : 0 < k) {x y : ℕ}
    (h : x < y) :
    (f (x + k) : ℤ) - f x < (f (y + k) : ℤ) - f y := by
  obtain ⟨k, rfl⟩ : ∃ k', k = k' + 1 := ⟨k - 1, by omega⟩
  have h1 := sc_shift_le hf k h.le
  have h2 := sc_diff_lt hf (show x + k < y + k by omega)
  rw [← add_assoc, ← add_assoc]
  omega

/-- `2 f(a+b) ≤ f(2a) + f(2b)`, strictly when `a ≠ b`. -/
theorem sc_two_mul_le {f : ℕ → ℕ} (hf : StrictConvex f) (a b : ℕ) :
    2 * (f (a + b) : ℤ) ≤ f (2 * a) + f (2 * b) ∧
      (a ≠ b → 2 * (f (a + b) : ℤ) < f (2 * a) + f (2 * b)) := by
  have key : ∀ a b : ℕ, a < b →
      2 * (f (a + b) : ℤ) < f (2 * a) + f (2 * b) := by
    intro a b hab
    have := sc_shift_lt hf (b - a) (by omega) (show 2 * a < a + b by omega)
    have e1 : 2 * a + (b - a) = a + b := by omega
    have e2 : a + b + (b - a) = 2 * b := by omega
    rw [e1, e2] at this
    omega
  rcases lt_trichotomy a b with h | h | h
  · exact ⟨(key a b h).le, fun _ => key a b h⟩
  · subst h; rw [two_mul a]; exact ⟨by omega, fun h => absurd rfl h⟩
  · have := key b a h
    rw [add_comm b a] at this
    exact ⟨by omega, fun _ => by omega⟩

theorem sc_tangent_right {f : ℕ → ℕ} (hf : StrictConvex f) (c d : ℕ) :
    (d : ℤ) * ((f (c + 1) : ℤ) - f c) ≤ (f (c + d) : ℤ) - f c := by
  induction d with
  | zero => simp
  | succ d ih =>
    have h1 : (f (c + 1) : ℤ) - f c ≤ (f (c + d + 1) : ℤ) - f (c + d) := by
      rcases Nat.eq_zero_or_pos d with h | h
      · subst h; simp
      · exact (sc_diff_lt hf (show c < c + d by omega)).le
    rw [← add_assoc]
    push_cast
    nlinarith

theorem sc_tangent_left {f : ℕ → ℕ} (hf : StrictConvex f) (x d : ℕ) (hd : 0 < d) :
    (f (x + d) : ℤ) - f x < (d : ℤ) * ((f (x + d + 1) : ℤ) - f (x + d)) := by
  induction d generalizing x with
  | zero => omega
  | succ d ih =>
    rcases Nat.eq_zero_or_pos d with h | h
    · subst h
      simpa using sc_diff_lt hf (show x < x + 1 by omega)
    · have h1 := ih (x + 1) h
      have h2 := (sc_diff_lt hf (show x < x + 1 + d by omega)).le
      have e : x + 1 + d = x + (d + 1) := by omega
      rw [e] at h1 h2
      push_cast
      have e2 : x + (d + 1) + 1 = x + (d + 1) + 1 := rfl
      have e3 : x + (d + 1) = x + 1 + d := by omega
      rw [e3] at h1 h2 ⊢
      rw [show x + 1 + d + 1 = x + 1 + d + 1 from rfl] at h1 h2 ⊢
      have e4 : x + 1 + d = x + d + 1 := by omega
      nlinarith [h1, h2]

/-- Supporting line at `c` of a strictly convex sequence, strict to the left of `c`. -/
theorem sc_tangent {f : ℕ → ℕ} (hf : StrictConvex f) (x c : ℕ) :
    (f c : ℤ) + ((x : ℤ) - c) * ((f (c + 1) : ℤ) - f c) ≤ f x ∧
      (x < c → (f c : ℤ) + ((x : ℤ) - c) * ((f (c + 1) : ℤ) - f c) < f x) := by
  rcases Nat.lt_or_ge x c with h | h
  · refine ⟨?_, fun _ => ?_⟩ <;>
    · have := sc_tangent_left hf x (c - x) (by omega)
      have e : x + (c - x) = c := by omega
      rw [e] at this
      have e2 : ((c - x : ℕ) : ℤ) = (c : ℤ) - x := by omega
      rw [e2] at this
      nlinarith
  · refine ⟨?_, fun h' => absurd h' (by omega)⟩
    obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le h
    have := sc_tangent_right hf c d
    push_cast
    nlinarith

/-- A Hankel-indexed sum of a strictly convex sequence is least on the antidiagonal. -/
theorem hankel_min {f : ℕ → ℕ} (hf : StrictConvex f) (n : ℕ) (hn : 0 < n)
    (σ : Equiv.Perm (Fin n)) :
    (n : ℤ) * f (n - 1) ≤ ∑ i : Fin n, (f ((σ i : ℕ) + i) : ℤ) ∧
      (∑ i : Fin n, (f ((σ i : ℕ) + i) : ℤ) = (n : ℤ) * f (n - 1) →
        ∀ i : Fin n, (σ i : ℕ) + i = n - 1) := by
  set c := n - 1 with hc
  have hcn : (c : ℤ) + 1 = n := by omega
  have hsumN : ∑ i : Fin n, (((σ i : ℕ) + i : ℕ) : ℤ) = (n : ℤ) * c := by
    have h1 : ∑ i : Fin n, ((σ i : Fin n) : ℕ) = ∑ i : Fin n, (i : ℕ) :=
      Equiv.sum_comp σ (fun i : Fin n => (i : ℕ))
    have h2 : (∑ i : Fin n, (i : ℕ)) * 2 = n * c := by
      rw [Fin.sum_univ_eq_sum_range (fun i => i) n]
      exact Finset.sum_range_id_mul_two n
    have h3 : ∑ i : Fin n, (((σ i : ℕ) + i : ℕ) : ℕ) = n * c := by
      rw [Finset.sum_add_distrib, h1]; omega
    exact_mod_cast h3
  have hphi : ∀ i : Fin n, 0 ≤ (f ((σ i : ℕ) + i) : ℤ) - f c -
      ((((σ i : ℕ) + i : ℕ) : ℤ) - c) * ((f (c + 1) : ℤ) - f c) := by
    intro i
    have := (sc_tangent hf ((σ i : ℕ) + i) c).1
    linarith
  have hsum : ∑ i : Fin n, ((f ((σ i : ℕ) + i) : ℤ) - f c -
      ((((σ i : ℕ) + i : ℕ) : ℤ) - c) * ((f (c + 1) : ℤ) - f c)) =
      (∑ i : Fin n, (f ((σ i : ℕ) + i) : ℤ)) - n * f c := by
    rw [Finset.sum_sub_distrib, Finset.sum_sub_distrib, ← Finset.sum_mul,
      Finset.sum_sub_distrib, hsumN]
    simp [Finset.sum_const]
  refine ⟨?_, fun heq => ?_⟩
  · have := Finset.sum_nonneg fun i (_ : i ∈ Finset.univ) => hphi i
    rw [hsum] at this
    linarith
  · have hz : ∑ i : Fin n, ((f ((σ i : ℕ) + i) : ℤ) - f c -
        ((((σ i : ℕ) + i : ℕ) : ℤ) - c) * ((f (c + 1) : ℤ) - f c)) = 0 := by
      rw [hsum, heq]; ring
    have hall := (Finset.sum_eq_zero_iff_of_nonneg fun i (_ : i ∈ Finset.univ) => hphi i).1 hz
    have hge : ∀ i : Fin n, c ≤ (σ i : ℕ) + i := by
      intro i
      by_contra hlt
      push Not at hlt
      have := (sc_tangent hf ((σ i : ℕ) + i) c).2 hlt
      have := hall i (Finset.mem_univ i)
      linarith
    have hz2 : ∑ i : Fin n, ((((σ i : ℕ) + i : ℕ) : ℤ) - c) = 0 := by
      rw [Finset.sum_sub_distrib, hsumN]; simp
    have hall2 := (Finset.sum_eq_zero_iff_of_nonneg
      fun i (_ : i ∈ Finset.univ) => sub_nonneg.2 (by exact_mod_cast hge i)).1 hz2
    intro i
    have := hall2 i (Finset.mem_univ i)
    omega

/-- A Hankel-indexed sum of a strictly convex sequence is greatest on the diagonal. -/
theorem hankel_max {f : ℕ → ℕ} (hf : StrictConvex f) (n : ℕ)
    (σ : Equiv.Perm (Fin n)) (hσ : σ ≠ 1) :
    ∑ i : Fin n, (f ((σ i : ℕ) + i) : ℤ) < ∑ i : Fin n, (f (2 * (i : ℕ)) : ℤ) := by
  have hperm : ∑ i : Fin n, (f (2 * ((σ i : Fin n) : ℕ)) : ℤ) = ∑ i : Fin n, (f (2 * (i : ℕ)) : ℤ) :=
    Equiv.sum_comp σ (fun i : Fin n => (f (2 * (i : ℕ)) : ℤ))
  obtain ⟨j, hj⟩ : ∃ j, σ j ≠ j := by
    by_contra h
    push Not at h
    exact hσ (Equiv.ext h)
  have hlt : ∑ i : Fin n, 2 * (f ((σ i : ℕ) + i) : ℤ) <
      ∑ i : Fin n, ((f (2 * ((σ i : Fin n) : ℕ)) : ℤ) + f (2 * (i : ℕ))) := by
    apply Finset.sum_lt_sum
    · intro i _
      exact (sc_two_mul_le hf _ _).1
    · exact ⟨j, Finset.mem_univ j, (sc_two_mul_le hf _ _).2 (fun h => hj (Fin.ext h))⟩
  rw [Finset.sum_add_distrib, hperm, ← Finset.mul_sum] at hlt
  linarith

/-! ### Ultrametric determinant estimates -/

theorem norm_sign_smul {p : ℕ} [Fact p.Prime] {n : ℕ} (σ : Equiv.Perm (Fin n)) (x : ℚ_[p]) :
    ‖Equiv.Perm.sign σ • x‖ = ‖x‖ := by
  rcases Int.units_eq_one_or (Equiv.Perm.sign σ) with h | h <;> simp [h]

theorem norm_det_le {p : ℕ} [Fact p.Prime] {n : ℕ} (M : Matrix (Fin n) (Fin n) ℚ_[p])
    (B : ℝ) (hB : 0 ≤ B) (h : ∀ σ : Equiv.Perm (Fin n), ∏ i, ‖M (σ i) i‖ ≤ B) :
    ‖M.det‖ ≤ B := by
  rw [Matrix.det_apply]
  apply IsUltrametricDist.norm_sum_le_of_forall_le_of_nonneg hB
  intro σ _
  rw [norm_sign_smul, norm_prod]
  exact h σ

theorem prod_zpow_sum {ι : Type} (a : ℝ) (ha : a ≠ 0) (s : Finset ι) (f : ι → ℤ) :
    ∏ i ∈ s, a ^ f i = a ^ (∑ i ∈ s, f i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | insert x s hx ih => rw [Finset.prod_insert hx, Finset.sum_insert hx, zpow_add₀ ha, ih]

theorem norm_det_eq_of_unique_min {p : ℕ} [hp : Fact p.Prime] {n : ℕ}
    (M : Matrix (Fin n) (Fin n) ℚ_[p]) (w : Fin n → Fin n → ℤ) (σ0 : Equiv.Perm (Fin n))
    (hle : ∀ a b, ‖M a b‖ ≤ (p : ℝ) ^ (-w a b))
    (heq : ∀ i, ‖M (σ0 i) i‖ = (p : ℝ) ^ (-w (σ0 i) i))
    (hmin : ∀ σ, σ ≠ σ0 → ∑ i, w (σ0 i) i < ∑ i, w (σ i) i) :
    ‖M.det‖ = (p : ℝ) ^ (-∑ i, w (σ0 i) i) := by
  have hp1 : (1 : ℝ) < p := by exact_mod_cast hp.out.one_lt
  have hp0 : (0 : ℝ) < p := by linarith
  have hprod : ∀ σ : Equiv.Perm (Fin n), ∏ i, (p : ℝ) ^ (-w (σ i) i) =
      (p : ℝ) ^ (-∑ i, w (σ i) i) := by
    intro σ
    rw [prod_zpow_sum _ hp0.ne', Finset.sum_neg_distrib]
  rw [Matrix.det_apply, ← Finset.add_sum_erase _ _ (Finset.mem_univ σ0)]
  have hrest : ‖∑ σ ∈ Finset.univ.erase σ0, Equiv.Perm.sign σ • ∏ i, M (σ i) i‖ ≤
      (p : ℝ) ^ (-∑ i, w (σ0 i) i - 1) := by
    apply IsUltrametricDist.norm_sum_le_of_forall_le_of_nonneg (by positivity)
    intro σ hσ
    rw [norm_sign_smul, norm_prod]
    have hne : σ ≠ σ0 := Finset.ne_of_mem_erase hσ
    calc ∏ i, ‖M (σ i) i‖ ≤ ∏ i, (p : ℝ) ^ (-w (σ i) i) :=
          Finset.prod_le_prod₀ (fun i _ => norm_nonneg _) (fun i _ => hle _ _)
      _ = (p : ℝ) ^ (-∑ i, w (σ i) i) := hprod σ
      _ ≤ (p : ℝ) ^ (-∑ i, w (σ0 i) i - 1) := by
          apply zpow_le_zpow_right₀ hp1.le
          have := hmin σ hne
          omega
  have hfirst : ‖Equiv.Perm.sign σ0 • ∏ i, M (σ0 i) i‖ = (p : ℝ) ^ (-∑ i, w (σ0 i) i) := by
    rw [norm_sign_smul, norm_prod, ← hprod σ0]
    exact Finset.prod_congr rfl fun i _ => heq i
  have hlt : (p : ℝ) ^ (-∑ i, w (σ0 i) i - 1) < (p : ℝ) ^ (-∑ i, w (σ0 i) i) :=
    zpow_lt_zpow_right₀ hp1 (by omega)
  rw [IsUltrametricDist.norm_add_eq_max_of_norm_ne_norm, hfirst]
  · exact max_eq_left (le_trans hrest hlt.le)
  · rw [hfirst]; exact (lt_of_le_of_lt hrest hlt).ne'

/-! ### The Hankel pencil is affine -/

section Pencil

variable {R : Type} [CommRing R]

/-- The lower bidiagonal difference matrix. -/
def diffMat (R : Type) [CommRing R] (m : ℕ) : Matrix (Fin (m + 1)) (Fin (m + 1)) R :=
  Matrix.of fun i j => if j = i then 1 else if (j : ℕ) + 1 = i then -1 else 0

/-- The Hankel matrix of a sequence. -/
def hk (c : ℕ → R) (n : ℕ) : Matrix (Fin n) (Fin n) R := Matrix.of fun i j => c (i + j)

/-- Second differences. -/
def sd (c : ℕ → R) (l : ℕ) : R := c (l + 2) - 2 * c (l + 1) + c l

/-- Row differences. -/
def rd (f : ℕ → ℕ → R) (i j : ℕ) : R := f i j - if i = 0 then 0 else f (i - 1) j

/-- Row and column differences. -/
def rcd (f : ℕ → ℕ → R) (i j : ℕ) : R := rd (fun a b => rd f b a) j i

theorem diffMat_det (m : ℕ) : (diffMat R m).det = 1 := by
  rw [Matrix.det_of_isLowerTriangular]
  · simp [diffMat]
  · intro i j hij
    have hij' : i < j := hij
    have h1 : j ≠ i := hij'.ne'
    have h2 : (j : ℕ) + 1 ≠ i := by
      have : (i : ℕ) < j := hij'
      omega
    simp [diffMat, h1, h2]

theorem diffMat_mul (m : ℕ) (f : ℕ → ℕ → R) :
    diffMat R m * (Matrix.of fun i j : Fin (m + 1) => f i j) =
      Matrix.of fun i j : Fin (m + 1) => rd f i j := by
  ext i j
  simp only [Matrix.mul_apply, diffMat, Matrix.of_apply, rd]
  have hsplit : ∀ k : Fin (m + 1), (if k = i then (1 : R) else if (k : ℕ) + 1 = i then -1 else 0) *
      f k j = (if k = i then f k j else 0) - (if (k : ℕ) + 1 = i then f k j else 0) := by
    intro k
    by_cases h1 : k = i
    · subst h1; simp
    · by_cases h2 : (k : ℕ) + 1 = i <;> simp [h1, h2]
  rw [Finset.sum_congr rfl fun k _ => hsplit k, Finset.sum_sub_distrib]
  simp only [Finset.sum_ite_eq', Finset.mem_univ, ite_true]
  congr 1
  by_cases hi : (i : ℕ) = 0
  · simp only [hi, ite_true]
    apply Finset.sum_eq_zero
    intro k _
    have : (k : ℕ) + 1 ≠ i := by omega
    simp
  · simp only [hi, ite_false]
    have hi' : (i : ℕ) - 1 < m + 1 := by omega
    rw [Finset.sum_eq_single ⟨(i : ℕ) - 1, hi'⟩]
    · have : ((⟨(i : ℕ) - 1, hi'⟩ : Fin (m + 1)) : ℕ) + 1 = i := by simp; omega
      simp [this]
    · intro k _ hk
      have : (k : ℕ) + 1 ≠ i := by
        intro h
        apply hk
        ext
        simp
        omega
      simp [this]
    · simp

theorem diffMat_mul_transpose (m : ℕ) (f : ℕ → ℕ → R) :
    (Matrix.of fun i j : Fin (m + 1) => f i j) * (diffMat R m).transpose =
      Matrix.of fun i j : Fin (m + 1) => rd (fun a b => f b a) j i := by
  have h := diffMat_mul (R := R) m (fun a b => f b a)
  have h2 := congrArg Matrix.transpose h
  rw [Matrix.transpose_mul] at h2
  have e : (Matrix.of fun i j : Fin (m + 1) => f (j : ℕ) (i : ℕ)).transpose =
      Matrix.of fun i j : Fin (m + 1) => f i j := by ext; simp
  rw [e] at h2
  rw [h2]
  ext; simp

theorem det_rcd (m : ℕ) (f : ℕ → ℕ → R) :
    (Matrix.of fun i j : Fin (m + 1) => f i j).det =
      (Matrix.of fun i j : Fin (m + 1) => rcd f i j).det := by
  have h1 := diffMat_mul (R := R) m f
  have h2 := diffMat_mul_transpose (R := R) m (fun a b => rd f a b)
  have : (Matrix.of fun i j : Fin (m + 1) => rcd f i j) =
      diffMat R m * (Matrix.of fun i j : Fin (m + 1) => f i j) * (diffMat R m).transpose := by
    rw [h1, h2]
    ext i j
    simp [rcd]
  rw [this, Matrix.det_mul, Matrix.det_mul, diffMat_det, Matrix.det_transpose, diffMat_det]
  simp

theorem det_add_single (m : ℕ) (N : Matrix (Fin (m + 1)) (Fin (m + 1)) R) (c : R) :
    (N + Matrix.single 0 0 c).det =
      N.det + c * (N.submatrix Fin.succ Fin.succ).det := by
  have hsub : ∀ j : Fin (m + 1), ((N + Matrix.single 0 0 c).submatrix Fin.succ j.succAbove) =
      N.submatrix Fin.succ j.succAbove := by
    intro j; ext a b
    simp only [Matrix.submatrix_apply, Matrix.add_apply, Matrix.single_apply]
    have hn0 : ¬ ((0 : Fin (m + 1)) = a.succ ∧ (0 : Fin (m + 1)) = j.succAbove b) :=
      fun h => Fin.succ_ne_zero a h.1.symm
    simp only [hn0, ite_false, add_zero]
  rw [Matrix.det_succ_row_zero, Matrix.det_succ_row_zero N]
  simp only [hsub, Matrix.add_apply, mul_add, add_mul, Finset.sum_add_distrib]
  congr 1
  rw [Finset.sum_eq_single 0]
  · simp [Fin.succAbove_zero]
  · intro b _ hb
    simp [hb.symm]
  · simp

/-- Affine pencil of a Hankel matrix: determinant of `r + c(i+j)`. -/
theorem det_hankel_add (m : ℕ) (c : ℕ → R) (r : R) :
    (Matrix.of fun i j : Fin (m + 1) => r + c (i + j)).det =
      (hk c (m + 1)).det + r * (hk (sd c) m).det := by
  rw [det_rcd m (fun a b => r + c (a + b))]
  have hentry : (Matrix.of fun i j : Fin (m + 1) => rcd (fun a b => r + c (a + b)) i j) =
      (Matrix.of fun i j : Fin (m + 1) => rcd (fun a b => c (a + b)) i j) +
        Matrix.single 0 0 r := by
    ext i j
    simp only [Matrix.of_apply, Matrix.add_apply, rcd, rd, Matrix.single_apply]
    by_cases hi : (i : ℕ) = 0 <;> by_cases hj : (j : ℕ) = 0
    · have hi' : i = 0 := Fin.ext hi
      have hj' : j = 0 := Fin.ext hj
      simp [hi', hj', add_comm]
    · have hi' : i = 0 := Fin.ext hi
      have hj' : j ≠ 0 := fun h => hj (by simp [h])
      simp [hj, hi', hj'.symm]
    · have hi' : i ≠ 0 := fun h => hi (by simp [h])
      have hj' : j = 0 := Fin.ext hj
      simp [hi, hj', hi'.symm]
    · have hi' : i ≠ 0 := fun h => hi (by simp [h])
      have hj' : j ≠ 0 := fun h => hj (by simp [h])
      simp [hi, hj, hi'.symm, hj'.symm]
  have hsubm : ((Matrix.of fun i j : Fin (m + 1) => rcd (fun a b => c (a + b)) i j).submatrix
      Fin.succ Fin.succ) = hk (sd c) m := by
    ext i j
    simp [rcd, rd, hk, sd]
    ring_nf
  rw [hentry, det_add_single, ← det_rcd m (fun a b => c (a + b)), hsubm]
  rfl

end Pencil

/-! ### The pencil of a tape -/

/-- The sample sequence `l ↦ u_(t_l)`. -/
noncomputable def xs (d g t : ℕ → ℕ) (l : ℕ) : ℚ := u d g (t l)

theorem hankelPoly_eq (d g t : ℕ → ℕ) (m : ℕ) :
    hankelPoly d g t (m + 1) =
      C (hk (xs d g t) (m + 1)).det + C (hk (sd (xs d g t)) m).det * X := by
  have h := det_hankel_add (R := ℚ[X]) m (fun l => C (xs d g t l)) X
  have e1 : hankelPoly d g t (m + 1) =
      (Matrix.of fun i j : Fin (m + 1) => (X + C (xs d g t ((i : ℕ) + (j : ℕ))) : ℚ[X])).det := rfl
  rw [e1, h]
  have e2 : hk (fun l => (C (xs d g t l) : ℚ[X])) (m + 1) = (C : ℚ →+* ℚ[X]).mapMatrix (hk (xs d g t) (m + 1)) := by
    ext i j; simp [hk]
  have e3 : sd (fun l => (C (xs d g t l) : ℚ[X])) = fun l => C (sd (xs d g t) l) := by
    funext l; simp only [sd, map_add, map_sub, map_mul, map_ofNat]
  rw [e2, e3]
  have e4 : hk (fun l => (C (sd (xs d g t) l) : ℚ[X])) m = (C : ℚ →+* ℚ[X]).mapMatrix (hk (sd (xs d g t)) m) := by
    ext i j; simp [hk]
  rw [e4, ← RingHom.map_det, ← RingHom.map_det]
  ring

theorem hankelPoly_natDegree_le (d g t : ℕ → ℕ) (m : ℕ) :
    (hankelPoly d g t (m + 1)).natDegree ≤ 1 := by
  rw [hankelPoly_eq]
  refine (natDegree_add_le _ _).trans (max_le ?_ ?_)
  · simp
  · exact (natDegree_C_mul_le _ _).trans (by simp)

theorem slope_eq (d g t : ℕ → ℕ) (m : ℕ) :
    slope d g t (m + 1) = (hk (sd (xs d g t)) m).det := by
  unfold slope
  rw [hankelPoly_eq]
  simp [coeff_C]

theorem icept_eq (d g t : ℕ → ℕ) (m : ℕ) :
    icept d g t (m + 1) = (hk (xs d g t) (m + 1)).det := by
  unfold icept
  rw [hankelPoly_eq]
  simp [coeff_C, coeff_X]

theorem aeval_hankelPoly {K : Type} [Field K] [Algebra ℚ K] (d g t : ℕ → ℕ) (m : ℕ) (r : K) :
    aeval r (hankelPoly d g t (m + 1)) =
      ((slope d g t (m + 1) : ℚ) : K) * r + (icept d g t (m + 1) : ℚ) := by
  rw [hankelPoly_eq, ← slope_eq, ← icept_eq]
  simp only [map_add, map_mul, aeval_C, aeval_X, eq_ratCast]
  ring

/-! ### Hankel determinants with exactly valued entries -/

theorem norm_det_hankel_min {p : ℕ} [hp : Fact p.Prime] {f : ℕ → ℕ} (hf : StrictConvex f)
    (n : ℕ) (hn : 0 < n) (c : ℕ → ℚ_[p]) (hc : ∀ l, ‖c l‖ = (p : ℝ) ^ (-(f l : ℤ))) :
    ‖(hk c n).det‖ = (p : ℝ) ^ (-((n : ℤ) * f (n - 1))) := by
  have hrev : ∀ i : Fin n, ((Fin.revPerm i : Fin n) : ℕ) + (i : ℕ) = n - 1 := by
    intro i
    have := i.2
    simp only [Fin.revPerm_apply, Fin.val_rev]
    omega
  have key := norm_det_eq_of_unique_min (hk c n) (fun a b => (f ((a : ℕ) + (b : ℕ)) : ℤ))
    Fin.revPerm (fun a b => by simp [hk, hc]) (fun i => by simp [hk, hc])
    (by
      intro σ hσ
      have h1 := hankel_min hf n hn σ
      have hs : ∑ i : Fin n, (f (((Fin.revPerm : Equiv.Perm (Fin n)) i : ℕ) + i) : ℤ) =
          (n : ℤ) * f (n - 1) := by
        simp only [hrev]; simp
      rw [hs]
      refine lt_of_le_of_ne h1.1 fun heq => hσ ?_
      ext i
      have := h1.2 heq.symm i
      have := hrev i
      omega)
  rw [key]
  have hs : ∑ i : Fin n, (f (((Fin.revPerm : Equiv.Perm (Fin n)) i : ℕ) + i) : ℤ) =
      (n : ℤ) * f (n - 1) := by
    simp only [hrev]; simp
  rw [hs]

theorem norm_det_hankel_max {p : ℕ} [hp : Fact p.Prime] {f : ℕ → ℕ} (hf : StrictConvex f)
    (n : ℕ) (c : ℕ → ℚ_[p]) (hc : ∀ l, ‖c l‖ = (p : ℝ) ^ (f l : ℤ)) :
    ‖(hk c n).det‖ = (p : ℝ) ^ (∑ i : Fin n, (f (2 * (i : ℕ)) : ℤ)) := by
  have key := norm_det_eq_of_unique_min (hk c n) (fun a b => -(f ((a : ℕ) + (b : ℕ)) : ℤ))
    1 (fun a b => by simp [hk, hc]) (fun i => by simp [hk, hc])
    (by
      intro σ hσ
      have h1 := hankel_max hf n σ hσ
      simp only [Equiv.Perm.coe_one, id_eq, Finset.sum_neg_distrib]
      have : ∑ i : Fin n, (f ((i : ℕ) + (i : ℕ)) : ℤ) = ∑ i : Fin n, (f (2 * (i : ℕ)) : ℤ) :=
        Finset.sum_congr rfl fun i _ => by rw [two_mul]
      rw [this]
      linarith)
  rw [key]
  simp only [Equiv.Perm.coe_one, id_eq, Finset.sum_neg_distrib, neg_neg]
  congr 1
  exact Finset.sum_congr rfl fun i _ => by rw [two_mul]

/-! ### Norms of small integers -/

theorem norm_int_eq_one_of_not_dvd {p : ℕ} [Fact p.Prime] (z : ℤ) (h : ¬ (p : ℤ) ∣ z) :
    ‖(z : ℚ_[p])‖ = 1 :=
  le_antisymm (Padic.norm_int_le_one z)
    (not_lt.1 fun hlt => h (Padic.norm_intCast_lt_one_iff.1 hlt))

theorem norm_three_pow_two (k : ℕ) : ‖(3 : ℚ_[2]) ^ k‖ = 1 := by
  have : ‖((3 : ℤ) : ℚ_[2])‖ = 1 := norm_int_eq_one_of_not_dvd _ (by decide)
  simpa [norm_pow] using congrArg (· ^ k) this

theorem norm_two_pow_two (k : ℕ) : ‖(2 : ℚ_[2]) ^ k‖ = (2 : ℝ) ^ (-(k : ℤ)) := by
  have h := Padic.norm_p (p := 2)
  rw [norm_pow]
  have h2 : ‖(2 : ℚ_[2])‖ = 2⁻¹ := by simpa using h
  rw [h2, zpow_neg, zpow_natCast, inv_pow]

theorem norm_aGap_two (g : ℕ → ℕ) (hg : ∀ j, 0 < g j) (j : ℕ) :
    ‖((aGap g j : ℤ) : ℚ_[2])‖ = 1 := by
  apply norm_int_eq_one_of_not_dvd
  intro h
  have := (aGap_odd g hg j)
  have h2 : (2 : ℤ) ∣ aGap g j := by exact_mod_cast h
  exact (Int.not_even_iff_odd.2 this) (even_iff_two_dvd.2 h2)

theorem two_zpow_lt {a b : ℕ} (h : a < b) : (2 : ℝ) ^ (-(b : ℤ)) < (2 : ℝ) ^ (-(a : ℤ)) :=
  zpow_lt_zpow_right₀ (by norm_num) (by omega)

/-! ### The dyadic bank -/

/-- `ℚ_[2]`-valued increment `A_j 2^T_j / 3^S_(j+1)`. -/
noncomputable def incP (d g : ℕ → ℕ) (j : ℕ) : ℚ_[2] :=
  (aGap g j : ℚ_[2]) * 2 ^ T d g j / 3 ^ S d (j + 1)

theorem norm_incP (d g : ℕ → ℕ) (hg : ∀ j, 0 < g j) (j : ℕ) :
    ‖incP d g j‖ = (2 : ℝ) ^ (-(T d g j : ℤ)) := by
  unfold incP
  rw [norm_div, norm_mul, norm_aGap_two g hg, norm_three_pow_two, norm_two_pow_two]
  simp

theorem cast_u_succ_sub (d g : ℕ → ℕ) (j : ℕ) :
    ((u d g (j + 1) : ℚ) : ℚ_[2]) - ((u d g j : ℚ) : ℚ_[2]) = incP d g j := by
  rw [← Rat.cast_sub, u_succ_sub]
  unfold incP
  push_cast
  rfl

theorem sum_incP (d g : ℕ → ℕ) (b : ℕ) :
    ∑ l ∈ Finset.range b, incP d g l = ((u d g b : ℚ) : ℚ_[2]) := by
  induction b with
  | zero => simp [u_zero]
  | succ b ih =>
    rw [Finset.sum_range_succ, ih, ← cast_u_succ_sub]; ring

theorem summable_incP (d g : ℕ → ℕ) (hg : ∀ j, 0 < g j) : Summable (incP d g) := by
  apply NonarchimedeanAddGroup.summable_of_tendsto_cofinite_zero
  rw [Nat.cofinite_eq_atTop, tendsto_zero_iff_norm_tendsto_zero]
  have hlim : Filter.Tendsto (fun j : ℕ => ((1 : ℝ) / 2) ^ j) Filter.atTop (nhds 0) :=
    tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num) (by norm_num)
  refine squeeze_zero (fun j => norm_nonneg _) (fun j => ?_) hlim
  rw [norm_incP d g hg, zpow_neg, zpow_natCast, one_div, inv_pow]
  apply inv_anti₀ (by positivity)
  exact pow_le_pow_right₀ (by norm_num) (le_T d g hg j)

theorem tendsto_u_rho (d g : ℕ → ℕ) (hg : ∀ j, 0 < g j) :
    Filter.Tendsto (fun b => ((u d g b : ℚ) : ℚ_[2])) Filter.atTop (nhds (-rho d g)) := by
  have h := (summable_incP d g hg).hasSum.tendsto_sum_nat
  have e : -rho d g = ∑' j, incP d g j := by unfold rho incP; simp
  rw [e]
  simpa [sum_incP] using h

theorem norm_u_sub (d g : ℕ → ℕ) (hg : ∀ j, 0 < g j) {a b : ℕ} (h : a < b) :
    ‖((u d g b : ℚ) : ℚ_[2]) - ((u d g a : ℚ) : ℚ_[2])‖ = (2 : ℝ) ^ (-(T d g a : ℤ)) := by
  induction b, h using Nat.le_induction with
  | base => rw [cast_u_succ_sub, norm_incP d g hg]
  | succ b hab ih =>
    have e : ((u d g (b + 1) : ℚ) : ℚ_[2]) - ((u d g a : ℚ) : ℚ_[2]) =
        incP d g b + (((u d g b : ℚ) : ℚ_[2]) - ((u d g a : ℚ) : ℚ_[2])) := by
      rw [← cast_u_succ_sub]; ring
    have hlt : T d g a < T d g b := T_strictMono d g hg (Nat.lt_of_succ_le hab)
    rw [e, IsUltrametricDist.norm_add_eq_max_of_norm_ne_norm, norm_incP d g hg, ih]
    · exact max_eq_right (two_zpow_lt hlt).le
    · rw [norm_incP d g hg, ih]; exact (two_zpow_lt hlt).ne

theorem norm_rho_add_u (d g : ℕ → ℕ) (hg : ∀ j, 0 < g j) (j : ℕ) :
    ‖rho d g + ((u d g j : ℚ) : ℚ_[2])‖ = (2 : ℝ) ^ (-(T d g j : ℤ)) := by
  have h1 : Filter.Tendsto (fun b => ‖((u d g j : ℚ) : ℚ_[2]) - ((u d g b : ℚ) : ℚ_[2])‖)
      Filter.atTop (nhds ‖((u d g j : ℚ) : ℚ_[2]) - (-rho d g)‖) :=
    ((tendsto_u_rho d g hg).const_sub _).norm
  have h2 : Filter.Tendsto (fun b => ‖((u d g j : ℚ) : ℚ_[2]) - ((u d g b : ℚ) : ℚ_[2])‖)
      Filter.atTop (nhds ((2 : ℝ) ^ (-(T d g j : ℤ)))) := by
    refine tendsto_const_nhds.congr' ?_
    filter_upwards [Filter.eventually_gt_atTop j] with b hb
    rw [norm_sub_rev, norm_u_sub d g hg hb]
  have := tendsto_nhds_unique h1 h2
  rw [← this, sub_neg_eq_add, add_comm]

/-! ### Exact dyadic content of the pencil -/

theorem aeval_hankelPoly_det {K : Type} [Field K] [Algebra ℚ K] (d g t : ℕ → ℕ) (n : ℕ) (r : K) :
    aeval r (hankelPoly d g t n) =
      (hk (fun l => r + ((u d g (t l) : ℚ) : K)) n).det := by
  unfold hankelPoly
  rw [AlgHom.map_det]
  congr 1
  ext i j
  simp [hk]

theorem cast_det_hk {K : Type} [Field K] [CharZero K] (c : ℕ → ℚ) (n : ℕ) :
    (((hk c n).det : ℚ) : K) = (hk (fun l => ((c l : ℚ) : K)) n).det := by
  have := RingHom.map_det (Rat.castHom K) (hk c n)
  simp only [eq_ratCast] at this
  rw [this]
  congr 1

theorem cast_sd {K : Type} [Field K] [CharZero K] (c : ℕ → ℚ) :
    (fun l => ((sd c l : ℚ) : K)) = sd (fun l => ((c l : ℚ) : K)) := by
  funext l; simp [sd]

theorem norm_xs_sd (d g t : ℕ → ℕ) (hg : ∀ j, 0 < g j) (ht : StrictMono t)
    (l : ℕ) :
    ‖sd (fun l => ((xs d g t l : ℚ) : ℚ_[2])) l‖ = (2 : ℝ) ^ (-(T d g (t l) : ℤ)) := by
  have h1 := norm_u_sub d g hg (ht (show l + 1 < l + 2 by omega))
  have h2 := norm_u_sub d g hg (ht (show l < l + 1 by omega))
  have hlt : T d g (t l) < T d g (t (l + 1)) :=
    T_strictMono d g hg (ht (show l < l + 1 by omega))
  have e : sd (fun l => ((xs d g t l : ℚ) : ℚ_[2])) l =
      (((u d g (t (l + 2)) : ℚ) : ℚ_[2]) - ((u d g (t (l + 1)) : ℚ) : ℚ_[2])) +
        -(((u d g (t (l + 1)) : ℚ) : ℚ_[2]) - ((u d g (t l) : ℚ) : ℚ_[2])) := by
    simp only [sd, xs]; ring
  rw [e, IsUltrametricDist.norm_add_eq_max_of_norm_ne_norm, norm_neg, h1, h2]
  · exact max_eq_right (two_zpow_lt hlt).le
  · rw [norm_neg, h1, h2]; exact (two_zpow_lt hlt).ne

theorem dyadic_norms (d g : ℕ → ℕ) (hg : ∀ j, 0 < g j) (t : ℕ → ℕ) (ht : StrictMono t)
    (hW : StrictConvex fun l => T d g (t l)) (n : ℕ) (hn : 2 ≤ n) :
    ‖aeval (rho d g) (hankelPoly d g t n)‖ = (2 : ℝ) ^ (-((n : ℤ) * T d g (t (n - 1)))) ∧
    ‖((slope d g t n : ℚ) : ℚ_[2])‖ =
      (2 : ℝ) ^ (-(((n - 1 : ℕ) : ℤ) * T d g (t (n - 2)))) ∧
    ‖((icept d g t n : ℚ) : ℚ_[2])‖ =
      (2 : ℝ) ^ (-(((n - 1 : ℕ) : ℤ) * T d g (t (n - 2)))) := by
  obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
  have hm : 0 < m := by omega
  have hH : ‖aeval (rho d g) (hankelPoly d g t (m + 1))‖ =
      (2 : ℝ) ^ (-(((m + 1 : ℕ) : ℤ) * T d g (t m))) := by
    rw [aeval_hankelPoly_det]
    have := norm_det_hankel_min (p := 2) hW (m + 1) (by omega)
      (fun l => rho d g + ((u d g (t l) : ℚ) : ℚ_[2]))
      (fun l => by simpa using norm_rho_add_u d g hg (t l))
    simpa using this
  have hA : ‖((slope d g t (m + 1) : ℚ) : ℚ_[2])‖ =
      (2 : ℝ) ^ (-((m : ℤ) * T d g (t (m - 1)))) := by
    rw [slope_eq, cast_det_hk, cast_sd]
    have := norm_det_hankel_min (p := 2) hW m hm
      (sd (fun l => ((xs d g t l : ℚ) : ℚ_[2])))
      (fun l => by simpa using norm_xs_sd d g t hg ht l)
    simpa using this
  have hrho : ‖rho d g‖ = 1 := by
    have := norm_rho_add_u d g hg 0
    simpa [u_zero, T] using this
  have hlt : ((m : ℤ) * T d g (t (m - 1))) < (((m + 1 : ℕ) : ℤ) * T d g (t m)) := by
    have h1 : T d g (t (m - 1)) < T d g (t m) :=
      T_strictMono d g hg (ht (show m - 1 < m by omega))
    have h2 : (T d g (t (m - 1)) : ℤ) < T d g (t m) := by exact_mod_cast h1
    push_cast
    nlinarith
  have hB : ((icept d g t (m + 1) : ℚ) : ℚ_[2]) =
      aeval (rho d g) (hankelPoly d g t (m + 1)) -
        ((slope d g t (m + 1) : ℚ) : ℚ_[2]) * rho d g := by
    rw [aeval_hankelPoly]; ring
  have hB2 : ‖((icept d g t (m + 1) : ℚ) : ℚ_[2])‖ =
      (2 : ℝ) ^ (-((m : ℤ) * T d g (t (m - 1)))) := by
    rw [hB, sub_eq_add_neg, IsUltrametricDist.norm_add_eq_max_of_norm_ne_norm, norm_neg,
      norm_mul, hrho, hH, hA]
    · simp only [mul_one]
      exact max_eq_right (zpow_le_zpow_right₀ (by norm_num) (by omega))
    · rw [norm_neg, norm_mul, hrho, hH, hA, mul_one]
      exact (zpow_lt_zpow_right₀ (by norm_num) (by omega)).ne
  refine ⟨hH, ?_, ?_⟩
  · simpa using hA
  · simpa using hB2

/-! ### Primitive pairs: the dyadic leg -/

theorem val_of_norm {p : ℕ} [hp : Fact p.Prime] (x : ℚ_[p]) (e : ℤ)
    (h : ‖x‖ = (p : ℝ) ^ (-e)) : x ≠ 0 ∧ x.valuation = e := by
  have hp1 : (1 : ℝ) < p := by exact_mod_cast hp.out.one_lt
  have hx : x ≠ 0 := by
    intro h0
    rw [h0, norm_zero] at h
    exact (zpow_pos (by linarith) _).ne h
  refine ⟨hx, ?_⟩
  rw [Padic.norm_eq_zpow_neg_valuation hx] at h
  have := (zpow_right_strictMono₀ hp1).injective h
  omega

theorem dvd_of_norm_eq (z : ℤ) (e : ℕ) (h : ‖(z : ℚ_[2])‖ = (2 : ℝ) ^ (-(e : ℤ))) :
    ∃ z1 : ℤ, z = 2 ^ e * z1 ∧ Odd z1 := by
  have h1 : (2 : ℤ) ^ e ∣ z := by
    have := (Padic.norm_int_le_pow_iff_dvd (p := 2) z e).1 (by simpa using h.le)
    simpa using this
  obtain ⟨z1, hz1⟩ := h1
  refine ⟨z1, hz1, ?_⟩
  by_contra hodd
  have hev : Even z1 := by simpa using hodd
  obtain ⟨k, hk⟩ := hev
  have h2 : ((2 : ℕ) : ℤ) ^ (e + 1) ∣ z := ⟨k, by rw [hz1, hk]; push_cast; ring⟩
  have h3 := (Padic.norm_int_le_pow_iff_dvd (p := 2) z (e + 1)).2 h2
  rw [h] at h3
  have := two_zpow_lt (show e < e + 1 by omega)
  push_cast at h3 this
  linarith

theorem primitive_two (a b : ℚ) (e : ℕ) (ha : ‖(a : ℚ_[2])‖ = (2 : ℝ) ^ (-(e : ℤ)))
    (hb : ‖(b : ℚ_[2])‖ = (2 : ℝ) ^ (-(e : ℤ))) (A B : ℤ) (h : IsPrimitiveOf a b A B) :
    Odd A ∧ Odd B ∧ ∃ κ : ℚ_[2], ‖κ‖ = (2 : ℝ) ^ (e : ℤ) ∧
      ∀ r : ℚ_[2], (A : ℚ_[2]) * r + B = κ * ((a : ℚ_[2]) * r + b) := by
  obtain ⟨D, hD, α, β, hα, hβ, rfl, rfl⟩ := h
  have hDn : ‖((D : ℤ) : ℚ_[2])‖ = 1 := by
    apply norm_int_eq_one_of_not_dvd
    intro h2
    have : (2 : ℤ) ∣ (D : ℤ) := by exact_mod_cast h2
    have h3 : Odd (D : ℤ) := by exact_mod_cast hD
    exact (Int.not_even_iff_odd.2 h3) (even_iff_two_dvd.2 this)
  have hαQ : ((α : ℤ) : ℚ_[2]) = ((D : ℤ) : ℚ_[2]) * (a : ℚ_[2]) := by
    have := congrArg (fun q : ℚ => (q : ℚ_[2])) hα
    simpa using this
  have hβQ : ((β : ℤ) : ℚ_[2]) = ((D : ℤ) : ℚ_[2]) * (b : ℚ_[2]) := by
    have := congrArg (fun q : ℚ => (q : ℚ_[2])) hβ
    simpa using this
  obtain ⟨α1, hα1, hα1o⟩ := dvd_of_norm_eq α e (by rw [hαQ, norm_mul, hDn, one_mul, ha])
  obtain ⟨β1, hβ1, hβ1o⟩ := dvd_of_norm_eq β e (by rw [hβQ, norm_mul, hDn, one_mul, hb])
  have hgcd : Int.gcd α β = 2 ^ e * Int.gcd α1 β1 := by
    rw [hα1, hβ1, Int.gcd_mul_left]; simp
  set g1 : ℕ := Int.gcd α1 β1 with hg1
  have hg1odd : Odd g1 := by
    by_contra hnot
    have hev : Even g1 := by simpa using hnot
    have h2 : (2 : ℤ) ∣ α1 :=
      (even_iff_two_dvd.1 (by exact_mod_cast hev : Even (g1 : ℤ))).trans (Int.gcd_dvd_left α1 β1)
    exact (Int.not_even_iff_odd.2 hα1o) (even_iff_two_dvd.2 h2)
  have hg1pos : 0 < g1 := by
    rcases Nat.eq_zero_or_pos g1 with h0 | h0
    · exfalso
      have : α1 = 0 := (Int.gcd_eq_zero_iff.1 h0).1
      rw [this] at hα1o
      exact absurd hα1o (by decide)
    · exact h0
  have hdvdA : (g1 : ℤ) ∣ α1 := Int.gcd_dvd_left α1 β1
  have hdvdB : (g1 : ℤ) ∣ β1 := Int.gcd_dvd_right α1 β1
  have hpow : (0 : ℤ) < 2 ^ e := by positivity
  have hA : α / ((Int.gcd α β : ℕ) : ℤ) = α1 / g1 := by
    rw [hgcd, hα1]; push_cast
    exact Int.mul_ediv_mul_of_pos _ _ hpow
  have hB : β / ((Int.gcd α β : ℕ) : ℤ) = β1 / g1 := by
    rw [hgcd, hβ1]; push_cast
    exact Int.mul_ediv_mul_of_pos _ _ hpow
  rw [hA, hB]
  obtain ⟨A1, hA1⟩ := hdvdA
  obtain ⟨B1, hB1⟩ := hdvdB
  have hAeq : α1 / g1 = A1 := by rw [hA1]; exact Int.mul_ediv_cancel_left _ (by exact_mod_cast hg1pos.ne')
  have hBeq : β1 / g1 = B1 := by rw [hB1]; exact Int.mul_ediv_cancel_left _ (by exact_mod_cast hg1pos.ne')
  rw [hAeq, hBeq]
  refine ⟨?_, ?_, ?_⟩
  · rw [hA1] at hα1o; exact (Int.odd_mul.1 hα1o).2
  · rw [hB1] at hβ1o; exact (Int.odd_mul.1 hβ1o).2
  · have hgne : (((2 : ℤ) ^ e * g1 : ℤ) : ℚ_[2]) ≠ 0 := by
      have : (2 : ℤ) ^ e * g1 ≠ 0 := by positivity
      exact_mod_cast this
    have hg1n : ‖((g1 : ℤ) : ℚ_[2])‖ = 1 := by
      apply norm_int_eq_one_of_not_dvd
      intro h2
      have h3 : Odd (g1 : ℤ) := by exact_mod_cast hg1odd
      exact (Int.not_even_iff_odd.2 h3) (even_iff_two_dvd.2 (by exact_mod_cast h2))
    have hgn : ‖(((2 : ℤ) ^ e * g1 : ℤ) : ℚ_[2])‖ = (2 : ℝ) ^ (-(e : ℤ)) := by
      rw [Int.cast_mul, norm_mul, hg1n, Int.cast_pow, mul_one]
      simpa using norm_two_pow_two e
    have hgA : (((2 : ℤ) ^ e * g1 : ℤ) : ℚ_[2]) * (A1 : ℚ_[2]) = α := by
      have : (2 : ℤ) ^ e * g1 * A1 = α := by rw [hα1, hA1]; ring
      exact_mod_cast this
    have hgB : (((2 : ℤ) ^ e * g1 : ℤ) : ℚ_[2]) * (B1 : ℚ_[2]) = β := by
      have : (2 : ℤ) ^ e * g1 * B1 = β := by rw [hβ1, hB1]; ring
      exact_mod_cast this
    refine ⟨((D : ℤ) : ℚ_[2]) / (((2 : ℤ) ^ e * g1 : ℤ) : ℚ_[2]), ?_, fun r => ?_⟩
    · rw [norm_div, hDn, hgn, zpow_neg]; simp
    · rw [div_mul_eq_mul_div, eq_div_iff hgne]
      linear_combination r * hgA + hgB + r * hαQ + hβQ

/-! ### Rationals with a power of three as denominator -/

/-- The subring `ℤ[1/3]` of `ℚ`. -/
def threeRing : Subring ℚ where
  carrier := {q | ∃ (z : ℤ) (K : ℕ), q = z / 3 ^ K}
  zero_mem' := ⟨0, 0, by simp⟩
  one_mem' := ⟨1, 0, by simp⟩
  add_mem' := by
    rintro _ _ ⟨z1, K1, rfl⟩ ⟨z2, K2, rfl⟩
    refine ⟨z1 * 3 ^ K2 + z2 * 3 ^ K1, K1 + K2, ?_⟩
    push_cast
    field_simp
    ring
  neg_mem' := by
    rintro _ ⟨z, K, rfl⟩
    exact ⟨-z, K, by push_cast; ring⟩
  mul_mem' := by
    rintro _ _ ⟨z1, K1, rfl⟩ ⟨z2, K2, rfl⟩
    refine ⟨z1 * z2, K1 + K2, ?_⟩
    push_cast
    field_simp
    ring

theorem u_mem_threeRing (d g : ℕ → ℕ) (j : ℕ) : u d g j ∈ threeRing :=
  ⟨E d g j, S d j, rfl⟩

theorem det_mem_subring (R : Subring ℚ) {n : ℕ} (M : Matrix (Fin n) (Fin n) ℚ)
    (h : ∀ i j, M i j ∈ R) : M.det ∈ R := by
  rw [Matrix.det_apply]
  refine R.sum_mem fun σ _ => ?_
  rcases Int.units_eq_one_or (Equiv.Perm.sign σ) with h1 | h1 <;> rw [h1]
  · simpa using R.prod_mem fun i _ => h (σ i) i
  · simpa using R.neg_mem (R.prod_mem fun i _ => h (σ i) i)

theorem hk_mem (R : Subring ℚ) (c : ℕ → ℚ) (hc : ∀ l, c l ∈ R) (n : ℕ) :
    (hk c n).det ∈ R :=
  det_mem_subring R _ fun _ _ => hc _

theorem sd_mem (R : Subring ℚ) (c : ℕ → ℚ) (hc : ∀ l, c l ∈ R) (l : ℕ) : sd c l ∈ R := by
  have h2 : (2 : ℚ) ∈ R := by
    have := R.add_mem R.one_mem R.one_mem
    rwa [one_add_one_eq_two] at this
  unfold sd
  exact R.add_mem (R.sub_mem (hc _) (R.mul_mem h2 (hc _))) (hc _)

theorem slope_mem (d g t : ℕ → ℕ) (m : ℕ) : slope d g t (m + 1) ∈ threeRing := by
  rw [slope_eq]
  exact hk_mem _ _ (sd_mem _ _ fun l => u_mem_threeRing d g _) _

theorem icept_mem (d g t : ℕ → ℕ) (m : ℕ) : icept d g t (m + 1) ∈ threeRing := by
  rw [icept_eq]
  exact hk_mem _ _ (fun l => u_mem_threeRing d g _) _

theorem exists_primitive (a b : ℚ) (ha : a ∈ threeRing) (hb : b ∈ threeRing) :
    ∃ A B : ℤ, IsPrimitiveOf a b A B := by
  obtain ⟨z1, K1, rfl⟩ := ha
  obtain ⟨z2, K2, rfl⟩ := hb
  refine ⟨(z1 * 3 ^ K2) / (Int.gcd (z1 * 3 ^ K2) (z2 * 3 ^ K1) : ℤ),
    (z2 * 3 ^ K1) / (Int.gcd (z1 * 3 ^ K2) (z2 * 3 ^ K1) : ℤ), 3 ^ (K1 + K2), ?_,
    z1 * 3 ^ K2, z2 * 3 ^ K1, ?_, ?_, rfl, rfl⟩
  · exact (Odd.pow (by decide))
  · push_cast; rw [pow_add]; field_simp
  · push_cast; rw [pow_add]; field_simp

/-! ### Integers realizing the tape -/

theorem two_zpow_T_le (d g : ℕ → ℕ) (hg : ∀ j, 0 < g j) (j : ℕ) :
    (2 : ℝ) ^ (-(T d g j : ℤ)) ≤ ((1 : ℝ) / 2) ^ j := by
  rw [zpow_neg, zpow_natCast, one_div, inv_pow]
  apply inv_anti₀ (by positivity)
  exact pow_le_pow_right₀ (by norm_num) (le_T d g hg j)

theorem realizes_eq_rho (d g : ℕ → ℕ) (hg : ∀ j, 0 < g j) (M : ℕ) (hM : Realizes d g M) :
    (M : ℚ_[2]) = rho d g := by
  have hbound : ∀ j, ‖(M : ℚ_[2]) - rho d g‖ ≤ ((1 : ℝ) / 2) ^ j := by
    intro j
    have h1 : ‖(M : ℚ_[2]) + ((u d g j : ℚ) : ℚ_[2])‖ ≤ (2 : ℝ) ^ (-(T d g j : ℤ)) := by
      have hdvd := hM.2 j
      have h2 := (Padic.norm_int_le_pow_iff_dvd (p := 2) _ (T d g j)).2 (by simpa using hdvd)
      have h3 : (3 : ℚ_[2]) ^ S d j * ((M : ℚ_[2]) + ((u d g j : ℚ) : ℚ_[2])) =
          (((3 : ℤ) ^ S d j * M + E d g j : ℤ) : ℚ_[2]) := by
        unfold u
        push_cast
        field_simp
      have h4 : ‖(3 : ℚ_[2]) ^ S d j * ((M : ℚ_[2]) + ((u d g j : ℚ) : ℚ_[2]))‖ =
          ‖(M : ℚ_[2]) + ((u d g j : ℚ) : ℚ_[2])‖ := by
        rw [norm_mul, norm_three_pow_two, one_mul]
      rw [← h4, h3]
      simpa using h2
    have h5 := norm_rho_add_u d g hg j
    have h6 : (M : ℚ_[2]) - rho d g =
        ((M : ℚ_[2]) + ((u d g j : ℚ) : ℚ_[2])) - (rho d g + ((u d g j : ℚ) : ℚ_[2])) := by ring
    rw [h6]
    rw [sub_eq_add_neg]
    refine (IsUltrametricDist.norm_add_le_max _ _).trans ?_
    rw [norm_neg, h5]
    exact (max_le h1 le_rfl).trans (two_zpow_T_le d g hg j)
  have hlim : Filter.Tendsto (fun j : ℕ => ((1 : ℝ) / 2) ^ j) Filter.atTop (nhds 0) :=
    tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num) (by norm_num)
  have h0 : ‖(M : ℚ_[2]) - rho d g‖ ≤ 0 :=
    ge_of_tendsto' hlim hbound
  exact sub_eq_zero.1 (norm_le_zero_iff.1 h0)

/-! ### The dyadic part of the claim -/

theorem vPrec_pos (d g : ℕ → ℕ) (hg : ∀ j, 0 < g j) (t : ℕ → ℕ) (ht : StrictMono t)
    (n : ℕ) (hn : 2 ≤ n) : 0 ≤ vPrec (fun l => T d g (t l)) n := by
  obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
  have h1 : T d g (t (m - 1)) < T d g (t m) :=
    T_strictMono d g hg (ht (show m - 1 < m by omega))
  have h2 : (T d g (t (m - 1)) : ℤ) < T d g (t m) := by exact_mod_cast h1
  unfold vPrec
  have e1 : m + 1 - 1 = m := by omega
  have e2 : m + 1 - 2 = m - 1 := by omega
  rw [e1, e2]
  push_cast
  nlinarith

theorem part2 (d g : ℕ → ℕ) (hg : ∀ j, 0 < g j) (t : ℕ → ℕ) (ht : StrictMono t)
    (hW : StrictConvex fun l => T d g (t l)) (n : ℕ) (hn : 2 ≤ n) :
    (hankelPoly d g t n).natDegree ≤ 1 ∧
        slope d g t n ≠ 0 ∧ icept d g t n ≠ 0 ∧
        aeval (rho d g) (hankelPoly d g t n) ≠ 0 ∧
        (aeval (rho d g) (hankelPoly d g t n)).valuation =
          (n : ℤ) * T d g (t (n - 1)) ∧
        ((slope d g t n : ℚ) : ℚ_[2]).valuation =
          ((n - 1 : ℕ) : ℤ) * T d g (t (n - 2)) ∧
        ((icept d g t n : ℚ) : ℚ_[2]).valuation =
          ((n - 1 : ℕ) : ℤ) * T d g (t (n - 2)) ∧
        (∃ A B : ℤ, IsPrimitiveOf (slope d g t n) (icept d g t n) A B) ∧
        ∀ A B : ℤ, IsPrimitiveOf (slope d g t n) (icept d g t n) A B →
          Odd A ∧ Odd B ∧ (A : ℚ_[2]) * rho d g + B ≠ 0 ∧
          ((A : ℚ_[2]) * rho d g + B).valuation =
            vPrec (fun l => T d g (t l)) n ∧
          ∀ M : ℕ, Realizes d g M →
            (M : ℚ_[2]) = rho d g ∧
            (2 : ℚ) ^ vPrec (fun l => T d g (t l)) n ≤ M * (|A| + |B|) := by
  obtain ⟨hH, hA, hB⟩ := dyadic_norms d g hg t ht hW n hn
  obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
  have hvH := val_of_norm (p := 2) (aeval (rho d g) (hankelPoly d g t (m + 1)))
    (((m + 1 : ℕ) : ℤ) * T d g (t (m + 1 - 1))) (by simpa using hH)
  have hvA := val_of_norm (p := 2) ((slope d g t (m + 1) : ℚ) : ℚ_[2])
    (((m + 1 - 1 : ℕ) : ℤ) * T d g (t (m + 1 - 2))) (by simpa using hA)
  have hvB := val_of_norm (p := 2) ((icept d g t (m + 1) : ℚ) : ℚ_[2])
    (((m + 1 - 1 : ℕ) : ℤ) * T d g (t (m + 1 - 2))) (by simpa using hB)
  refine ⟨hankelPoly_natDegree_le d g t m, ?_, ?_, hvH.1, hvH.2, hvA.2, hvB.2,
    exists_primitive _ _ (slope_mem d g t m) (icept_mem d g t m), ?_⟩
  · intro h; apply hvA.1; rw [h]; simp
  · intro h; apply hvB.1; rw [h]; simp
  intro A B hAB
  have hnorm : ‖((slope d g t (m + 1) : ℚ) : ℚ_[2])‖ =
      (2 : ℝ) ^ (-(((((m + 1 - 1) * T d g (t (m + 1 - 2)) : ℕ)) : ℤ))) := by
    simpa using hA
  have hnormB : ‖((icept d g t (m + 1) : ℚ) : ℚ_[2])‖ =
      (2 : ℝ) ^ (-(((((m + 1 - 1) * T d g (t (m + 1 - 2)) : ℕ)) : ℤ))) := by
    simpa using hB
  obtain ⟨hAo, hBo, κ, hκ, hrel⟩ := primitive_two _ _ _ hnorm hnormB A B hAB
  have hAρ : (A : ℚ_[2]) * rho d g + B =
      κ * aeval (rho d g) (hankelPoly d g t (m + 1)) := by
    rw [hrel, aeval_hankelPoly]
  have hnormV : ‖(A : ℚ_[2]) * rho d g + B‖ = (2 : ℝ) ^ (-vPrec (fun l => T d g (t l)) (m + 1)) := by
    rw [hAρ, norm_mul, hκ, hH]
    rw [← zpow_add₀ (by norm_num)]
    congr 1
    unfold vPrec
    push_cast
    ring
  have hv := val_of_norm (p := 2) _ _ (by simpa using hnormV)
  refine ⟨hAo, hBo, hv.1, hv.2, fun M hM => ?_⟩
  have hMρ := realizes_eq_rho d g hg M hM
  refine ⟨hMρ, ?_⟩
  have hVnn := vPrec_pos d g hg t ht (m + 1) hn
  obtain ⟨V, hV⟩ : ∃ V : ℕ, vPrec (fun l => T d g (t l)) (m + 1) = V :=
    ⟨(vPrec (fun l => T d g (t l)) (m + 1)).toNat, (Int.toNat_of_nonneg hVnn).symm⟩
  have hPnorm : ‖(((A * M + B : ℤ)) : ℚ_[2])‖ = (2 : ℝ) ^ (-(V : ℤ)) := by
    have : (((A * M + B : ℤ)) : ℚ_[2]) = (A : ℚ_[2]) * rho d g + B := by
      rw [← hMρ]; push_cast; ring
    rw [this, hnormV, hV]
  have hPdvd : (2 : ℤ) ^ V ∣ A * M + B := by
    have := (Padic.norm_int_le_pow_iff_dvd (p := 2) (A * M + B) V).1 (by simpa using hPnorm.le)
    simpa using this
  have hPne : A * M + B ≠ 0 := by
    intro h0
    rw [h0] at hPnorm
    simp at hPnorm
    exact (pow_pos (by norm_num : (0 : ℝ) < 2) V).ne hPnorm
  have hle : (2 : ℤ) ^ V ≤ |A * M + B| := by
    exact (Int.le_of_dvd (abs_pos.2 hPne) ((dvd_abs _ _).2 hPdvd))
  have hM1 : (1 : ℤ) ≤ M := by exact_mod_cast hM.1
  have h2 : |A * (M : ℤ) + B| ≤ M * (|A| + |B|) := by
    calc |A * (M : ℤ) + B| ≤ |A * (M : ℤ)| + |B| := abs_add_le _ _
      _ = |A| * M + |B| := by rw [abs_mul, abs_of_nonneg (by omega : (0 : ℤ) ≤ M)]
      _ ≤ M * (|A| + |B|) := by nlinarith [abs_nonneg A, abs_nonneg B]
  have h3 : (2 : ℤ) ^ V ≤ M * (|A| + |B|) := hle.trans h2
  rw [hV, zpow_natCast]
  exact_mod_cast h3

/-! ### Convex samples exist -/

theorem exists_next (d g : ℕ → ℕ) (hg : ∀ j, 0 < g j) (a b : ℕ) :
    ∃ c, b < c ∧ (T d g b : ℤ) - T d g a < (T d g c : ℤ) - T d g b := by
  refine ⟨2 * T d g b + b + 1, by omega, ?_⟩
  have h1 := le_T d g hg (2 * T d g b + b + 1)
  have h2 : (0 : ℤ) ≤ T d g a := by positivity
  have h3 : (2 * T d g b + b + 1 : ℤ) ≤ T d g (2 * T d g b + b + 1) := by exact_mod_cast h1
  have h4 : (0 : ℤ) ≤ b := by positivity
  linarith

/-- The pair step: the next index is some index beyond `b` with larger clock increment. -/
noncomputable def nextPair (d g : ℕ → ℕ) (hg : ∀ j, 0 < g j) (p : ℕ × ℕ) : ℕ × ℕ :=
  (p.2, Classical.choose (exists_next d g hg p.1 p.2))

/-- Consecutive pairs of the sample. -/
noncomputable def samplePair (d g : ℕ → ℕ) (hg : ∀ j, 0 < g j) : ℕ → ℕ × ℕ
  | 0 => (0, 1)
  | k + 1 => nextPair d g hg (samplePair d g hg k)

/-- The sample `t_0 = 0`, `t_1 = 1`, each next index with larger clock increment. -/
noncomputable def sample (d g : ℕ → ℕ) (hg : ∀ j, 0 < g j) (k : ℕ) : ℕ :=
  (samplePair d g hg k).1

theorem sample_succ (d g : ℕ → ℕ) (hg : ∀ j, 0 < g j) (k : ℕ) :
    sample d g hg (k + 1) = (samplePair d g hg k).2 := rfl

theorem sample_add_two (d g : ℕ → ℕ) (hg : ∀ j, 0 < g j) (k : ℕ) :
    sample d g hg (k + 2) = Classical.choose (exists_next d g hg (sample d g hg k)
      (sample d g hg (k + 1))) := rfl

theorem sample_strictMono (d g : ℕ → ℕ) (hg : ∀ j, 0 < g j) :
    StrictMono (sample d g hg) := by
  refine strictMono_nat_of_lt_succ fun k => ?_
  rcases k with _ | k
  · show 0 < 1; omega
  · rw [sample_add_two d g hg k]
    exact (Classical.choose_spec (exists_next d g hg (sample d g hg k)
      (sample d g hg (k + 1)))).1

theorem exists_convex_sample (d g : ℕ → ℕ) (hg : ∀ j, 0 < g j) :
    ∃ t : ℕ → ℕ, StrictMono t ∧ StrictConvex (fun l => T d g (t l)) := by
  refine ⟨sample d g hg, sample_strictMono d g hg, fun l => ?_⟩
  have := (Classical.choose_spec (exists_next d g hg (sample d g hg l)
      (sample d g hg (l + 1)))).2
  rw [← sample_add_two d g hg l] at this
  exact this

/-! ### The triadic leg -/

theorem norm_two_three : ‖(2 : ℚ_[3])‖ = 1 := by
  have : ‖((2 : ℤ) : ℚ_[3])‖ = 1 := norm_int_eq_one_of_not_dvd _ (by decide)
  simpa using this

theorem norm_three_pow_three (k : ℕ) : ‖(3 : ℚ_[3]) ^ k‖ = (3 : ℝ) ^ (-(k : ℤ)) := by
  have h := Padic.norm_p (p := 3)
  rw [norm_pow]
  have h2 : ‖(3 : ℚ_[3])‖ = 3⁻¹ := by simpa using h
  rw [h2, zpow_neg, zpow_natCast, inv_pow]

theorem three_not_dvd_E (d g : ℕ → ℕ) (hd : ∀ j, 0 < d j) (hg1 : ∀ j, g j = 1) (j : ℕ) :
    ¬ (3 : ℤ) ∣ E d g (j + 1) := by
  intro h
  rw [E_succ] at h
  have h1 : (3 : ℤ) ∣ 3 ^ d j * E d g j := by
    apply Dvd.dvd.mul_right
    have := hd j
    exact dvd_pow_self 3 (by omega)
  have h2 : (3 : ℤ) ∣ aGap g j * 2 ^ T d g j := (dvd_add_right h1).1 h
  have h3 : aGap g j = 1 := by simp [aGap, hg1 j]
  rw [h3, one_mul] at h2
  have h4 : (3 : ℤ) ∣ 2 := Int.prime_three.dvd_of_dvd_pow h2
  omega

theorem norm_u_three_le (d g : ℕ → ℕ) (j : ℕ) :
    ‖((u d g j : ℚ) : ℚ_[3])‖ ≤ (3 : ℝ) ^ (S d j : ℤ) := by
  have e : ((u d g j : ℚ) : ℚ_[3]) = ((E d g j : ℤ) : ℚ_[3]) / 3 ^ S d j := by
    unfold u; push_cast; rfl
  rw [e, norm_div, norm_three_pow_three, zpow_neg, div_inv_eq_mul]
  calc ‖((E d g j : ℤ) : ℚ_[3])‖ * (3 : ℝ) ^ (S d j : ℤ) ≤ 1 * (3 : ℝ) ^ (S d j : ℤ) :=
        mul_le_mul_of_nonneg_right (Padic.norm_int_le_one _) (by positivity)
    _ = _ := one_mul _

theorem norm_u_three (d g : ℕ → ℕ) (hd : ∀ j, 0 < d j) (hg1 : ∀ j, g j = 1) (j : ℕ) (hj : 1 ≤ j) :
    ‖((u d g j : ℚ) : ℚ_[3])‖ = (3 : ℝ) ^ (S d j : ℤ) := by
  obtain ⟨i, rfl⟩ : ∃ i, j = i + 1 := ⟨j - 1, by omega⟩
  have e : ((u d g (i + 1) : ℚ) : ℚ_[3]) = ((E d g (i + 1) : ℤ) : ℚ_[3]) / 3 ^ S d (i + 1) := by
    unfold u; push_cast; rfl
  rw [e, norm_div, norm_three_pow_three,
    norm_int_eq_one_of_not_dvd _ (three_not_dvd_E d g hd hg1 i), zpow_neg, div_inv_eq_mul, one_mul]

theorem norm_xs_sd_three (d g : ℕ → ℕ) (hd : ∀ j, 0 < d j) (hg1 : ∀ j, g j = 1)
    (t : ℕ → ℕ) (ht : StrictMono t) (ht0 : t 0 = 0) (l : ℕ) :
    ‖sd (fun l => ((xs d g t l : ℚ) : ℚ_[3])) l‖ = (3 : ℝ) ^ (S d (t (l + 2)) : ℤ) := by
  have hS := S_strictMono d hd
  have h2 : ‖((xs d g t (l + 2) : ℚ) : ℚ_[3])‖ = (3 : ℝ) ^ (S d (t (l + 2)) : ℤ) :=
    norm_u_three d g hd hg1 _ (by have := ht (show 0 < l + 2 by omega); omega)
  have h1 : ‖((xs d g t (l + 1) : ℚ) : ℚ_[3])‖ = (3 : ℝ) ^ (S d (t (l + 1)) : ℤ) :=
    norm_u_three d g hd hg1 _ (by have := ht (show 0 < l + 1 by omega); omega)
  have h0 : ‖((xs d g t l : ℚ) : ℚ_[3])‖ ≤ (3 : ℝ) ^ (S d (t l) : ℤ) := norm_u_three_le d g _
  have hlt1 : S d (t (l + 1)) < S d (t (l + 2)) := hS (ht (by omega))
  have hlt0 : S d (t l) < S d (t (l + 1)) := hS (ht (by omega))
  have hw : ‖-(2 * ((xs d g t (l + 1) : ℚ) : ℚ_[3])) + ((xs d g t l : ℚ) : ℚ_[3])‖ ≤
      (3 : ℝ) ^ (S d (t (l + 1)) : ℤ) := by
    refine (IsUltrametricDist.norm_add_le_max _ _).trans (max_le ?_ ?_)
    · rw [norm_neg, norm_mul, norm_two_three, one_mul, h1]
    · exact h0.trans (zpow_le_zpow_right₀ (by norm_num) (by exact_mod_cast hlt0.le))
  have hlt : (3 : ℝ) ^ (S d (t (l + 1)) : ℤ) < (3 : ℝ) ^ (S d (t (l + 2)) : ℤ) :=
    zpow_lt_zpow_right₀ (by norm_num) (by exact_mod_cast hlt1)
  have e : sd (fun l => ((xs d g t l : ℚ) : ℚ_[3])) l =
      ((xs d g t (l + 2) : ℚ) : ℚ_[3]) +
        (-(2 * ((xs d g t (l + 1) : ℚ) : ℚ_[3])) + ((xs d g t l : ℚ) : ℚ_[3])) := by
    simp only [sd]; ring
  rw [e, IsUltrametricDist.norm_add_eq_max_of_norm_ne_norm, h2]
  · exact max_eq_left (hw.trans hlt.le)
  · rw [h2]; exact (lt_of_le_of_lt hw hlt).ne'

theorem sum_fin_two_mul (f : ℕ → ℕ) (n : ℕ) :
    ∑ i : Fin n, (f (2 * (i : ℕ)) : ℤ) = ((∑ i ∈ Finset.range n, f (2 * i) : ℕ) : ℤ) := by
  rw [Nat.cast_sum]
  exact Fin.sum_univ_eq_sum_range (fun i => (f (2 * i) : ℤ)) n

theorem norm_slope_three (d g : ℕ → ℕ) (hd : ∀ j, 0 < d j) (hg1 : ∀ j, g j = 1)
    (t : ℕ → ℕ) (ht : StrictMono t) (ht0 : t 0 = 0)
    (hJ : StrictConvex fun l => S d (t l)) (m : ℕ) :
    ‖((slope d g t (m + 1) : ℚ) : ℚ_[3])‖ =
      (3 : ℝ) ^ ((∑ i ∈ Finset.range (m + 1), S d (t (2 * i)) : ℕ) : ℤ) := by
  rw [slope_eq, cast_det_hk, cast_sd]
  have hJ' : StrictConvex fun l => S d (t (l + 2)) := fun l => hJ (l + 2)
  have := norm_det_hankel_max (p := 3) hJ' m (sd (fun l => ((xs d g t l : ℚ) : ℚ_[3])))
    (fun l => by simpa using norm_xs_sd_three d g hd hg1 t ht ht0 l)
  rw [Nat.cast_ofNat] at this
  rw [this, sum_fin_two_mul (fun l => S d (t (l + 2))) m, Finset.sum_range_succ']
  simp only [Nat.mul_zero, ht0]
  have e : ∀ i, 2 * (i + 1) = 2 * i + 2 := fun i => by ring
  simp [S, e]

theorem norm_icept_three (d g : ℕ → ℕ) (t : ℕ → ℕ) (ht0 : t 0 = 0)
    (hJ : StrictConvex fun l => S d (t l)) (m : ℕ) :
    ‖((icept d g t (m + 1) : ℚ) : ℚ_[3])‖ ≤
      (3 : ℝ) ^ (((∑ i ∈ Finset.range (m + 1), S d (t (2 * i)) : ℕ) : ℤ) - 1) := by
  rw [icept_eq, cast_det_hk]
  have hp3 : (0 : ℝ) < 3 := by norm_num
  apply norm_det_le _ _ (by positivity)
  intro σ
  by_cases hσ : σ = 1
  · subst hσ
    apply le_of_eq_of_le _ (by positivity : (0 : ℝ) ≤ (3 : ℝ) ^ (((∑ i ∈ Finset.range (m + 1), S d (t (2 * i)) : ℕ) : ℤ) - 1))
    apply Finset.prod_eq_zero (Finset.mem_univ (0 : Fin (m + 1)))
    simp [hk, xs, ht0, u_zero]
  · have hlt := hankel_max hJ (m + 1) σ hσ
    rw [sum_fin_two_mul (fun l => S d (t l)) (m + 1)] at hlt
    calc ∏ i, ‖(hk (fun l => ((xs d g t l : ℚ) : ℚ_[3])) (m + 1)) (σ i) i‖
        ≤ ∏ i : Fin (m + 1), (3 : ℝ) ^ (S d (t ((σ i : ℕ) + (i : ℕ))) : ℤ) :=
          Finset.prod_le_prod₀ (fun i _ => norm_nonneg _)
            (fun i _ => norm_u_three_le d g _)
      _ = (3 : ℝ) ^ (∑ i : Fin (m + 1), (S d (t ((σ i : ℕ) + (i : ℕ))) : ℤ)) :=
          prod_zpow_sum _ hp3.ne' _ _
      _ ≤ _ := zpow_le_zpow_right₀ (by norm_num) (by omega)

theorem primitive_three (a b : ℚ) (D : ℕ) (ha : ‖(a : ℚ_[3])‖ = (3 : ℝ) ^ (D : ℤ))
    (hb : ‖(b : ℚ_[3])‖ ≤ (3 : ℝ) ^ ((D : ℤ) - 1)) (A B : ℤ) (h : IsPrimitiveOf a b A B) :
    ¬ (3 : ℤ) ∣ A ∧ (3 : ℤ) ∣ B := by
  obtain ⟨D', hD', α, β, hα, hβ, rfl, rfl⟩ := h
  have hαQ : ((α : ℤ) : ℚ_[3]) = ((D' : ℤ) : ℚ_[3]) * (a : ℚ_[3]) := by
    have := congrArg (fun q : ℚ => (q : ℚ_[3])) hα
    simpa using this
  have hβQ : ((β : ℤ) : ℚ_[3]) = ((D' : ℤ) : ℚ_[3]) * (b : ℚ_[3]) := by
    have := congrArg (fun q : ℚ => (q : ℚ_[3])) hβ
    simpa using this
  have hD'ne : (D' : ℤ) ≠ 0 := by
    have : D' ≠ 0 := by rintro rfl; exact absurd hD' (by decide)
    exact_mod_cast this
  have hν : 0 < ‖((D' : ℤ) : ℚ_[3])‖ := by
    rw [norm_pos_iff]; exact_mod_cast hD'ne
  have hp3 : (0 : ℝ) < (3 : ℝ) ^ (D : ℤ) := by positivity
  set ν := ‖((D' : ℤ) : ℚ_[3])‖ with hνdef
  have hnα : ‖((α : ℤ) : ℚ_[3])‖ = ν * (3 : ℝ) ^ (D : ℤ) := by
    rw [hαQ, norm_mul, ha]
  have hb' : (3 : ℝ) ^ ((D : ℤ) - 1) = (3 : ℝ) ^ (D : ℤ) / 3 := by
    rw [zpow_sub_one₀ (by norm_num)]; ring
  have hnβ : ‖((β : ℤ) : ℚ_[3])‖ ≤ ν * (3 : ℝ) ^ (D : ℤ) / 3 := by
    rw [hβQ, norm_mul]
    calc ν * ‖(b : ℚ_[3])‖ ≤ ν * (3 : ℝ) ^ ((D : ℤ) - 1) := mul_le_mul_of_nonneg_left hb hν.le
      _ = _ := by rw [hb']; ring
  have hαne : α ≠ 0 := by
    intro h0
    have h1 : ν * (3 : ℝ) ^ (D : ℤ) = 0 := by rw [← hnα, h0]; simp
    exact (mul_pos hν hp3).ne' h1
  have hgpos : 0 < Int.gcd α β := Int.gcd_pos_of_ne_zero_left _ hαne
  set g := Int.gcd α β with hg
  have hgdα : (g : ℤ) ∣ α := Int.gcd_dvd_left α β
  have hgdβ : (g : ℤ) ∣ β := Int.gcd_dvd_right α β
  have hcop : Int.gcd (α / g) (β / g) = 1 := Int.gcd_div_gcd_div_gcd hgpos
  have hαg : α = g * (α / g) := (Int.mul_ediv_cancel' hgdα).symm
  have hβg : β = g * (β / g) := (Int.mul_ediv_cancel' hgdβ).symm
  set A := α / g
  set B := β / g
  have hG : 0 < ‖((g : ℤ) : ℚ_[3])‖ := by
    rw [norm_pos_iff]; exact_mod_cast hgpos.ne'
  set G := ‖((g : ℤ) : ℚ_[3])‖
  have hnα2 : ‖((α : ℤ) : ℚ_[3])‖ = G * ‖(A : ℚ_[3])‖ := by
    conv_lhs => rw [hαg]
    rw [Int.cast_mul, norm_mul]
  have hnβ2 : ‖((β : ℤ) : ℚ_[3])‖ = G * ‖(B : ℚ_[3])‖ := by
    conv_lhs => rw [hβg]
    rw [Int.cast_mul, norm_mul]
  have hnotboth : ¬ ((3 : ℤ) ∣ A ∧ (3 : ℤ) ∣ B) := by
    rintro ⟨h1, h2⟩
    have h3 : (3 : ℤ) ∣ (Int.gcd A B : ℤ) := Int.dvd_coe_gcd h1 h2
    rw [hcop] at h3
    omega
  have hAnot : ¬ (3 : ℤ) ∣ A := by
    intro hA
    have hB : ¬ (3 : ℤ) ∣ B := fun hB => hnotboth ⟨hA, hB⟩
    have hAn : ‖(A : ℚ_[3])‖ ≤ 1 / 3 := by
      have h1 : ‖(A : ℚ_[3])‖ < 1 := Padic.norm_intCast_lt_one_iff.2 (by exact_mod_cast hA)
      have h2 := (Padic.norm_le_pow_iff_norm_lt_pow_add_one (p := 3) (A : ℚ_[3]) (-1)).2
        (by simpa using h1)
      simpa [zpow_neg] using h2
    have hBn : ‖(B : ℚ_[3])‖ = 1 := norm_int_eq_one_of_not_dvd _ (by exact_mod_cast hB)
    have h1 : G ≤ ν * (3 : ℝ) ^ (D : ℤ) / 3 := by
      have := hnβ
      rw [hnβ2, hBn, mul_one] at this
      exact this
    have h2 : ν * (3 : ℝ) ^ (D : ℤ) ≤ G / 3 := by
      rw [← hnα, hnα2]
      have := mul_le_mul_of_nonneg_left hAn hG.le
      linarith
    linarith
  refine ⟨hAnot, ?_⟩
  have hAn : ‖(A : ℚ_[3])‖ = 1 := norm_int_eq_one_of_not_dvd _ (by exact_mod_cast hAnot)
  have h1 : G * ‖(B : ℚ_[3])‖ ≤ G / 3 := by
    rw [← hnβ2]
    have : ν * (3 : ℝ) ^ (D : ℤ) = G := by rw [← hnα, hnα2, hAn, mul_one]
    calc _ ≤ ν * (3 : ℝ) ^ (D : ℤ) / 3 := hnβ
      _ = _ := by rw [this]
  have h2 : ‖(B : ℚ_[3])‖ ≤ 1 / 3 := by
    have : G * ‖(B : ℚ_[3])‖ ≤ G * (1 / 3) := by linarith
    exact le_of_mul_le_mul_left this hG
  have h3 : ‖(B : ℚ_[3])‖ < 1 := by linarith
  exact_mod_cast Padic.norm_intCast_lt_one_iff.1 h3

theorem int_of_norm_le_three (q : ℚ) (hq : q ∈ threeRing) (D : ℕ)
    (h : ‖(q : ℚ_[3])‖ ≤ (3 : ℝ) ^ (D : ℤ)) : ∃ z : ℤ, (z : ℚ) = 3 ^ D * q := by
  obtain ⟨z, K, rfl⟩ := hq
  rcases Nat.le_total K D with hKD | hKD
  · refine ⟨z * 3 ^ (D - K), ?_⟩
    have : (3 : ℚ) ^ D = 3 ^ (D - K) * 3 ^ K := by rw [← pow_add]; congr 1; omega
    rw [this]; push_cast; field_simp
  · obtain ⟨e, he⟩ : ∃ e, K = D + e := ⟨K - D, by omega⟩
    have hz : ‖((z : ℤ) : ℚ_[3])‖ ≤ (3 : ℝ) ^ (-(e : ℤ)) := by
      have h1 : ((z : ℤ) : ℚ_[3]) = ((z : ℚ) / 3 ^ K : ℚ) * 3 ^ K := by
        push_cast; field_simp
      have h2 : (((z : ℚ) / 3 ^ K : ℚ) : ℚ_[3]) * 3 ^ K = ((z : ℤ) : ℚ_[3]) := by
        push_cast; field_simp
      rw [← h2, norm_mul, norm_three_pow_three]
      calc _ ≤ (3 : ℝ) ^ (D : ℤ) * (3 : ℝ) ^ (-(K : ℤ)) :=
            mul_le_mul_of_nonneg_right h (by positivity)
        _ = _ := by rw [← zpow_add₀ (by norm_num)]; congr 1; omega
    obtain ⟨z', hz'⟩ := (Padic.norm_int_le_pow_iff_dvd (p := 3) z e).1 (by simpa using hz)
    refine ⟨z', ?_⟩
    have : (z : ℚ) = 3 ^ e * z' := by exact_mod_cast hz'
    rw [he, this]
    rw [pow_add]; field_simp

theorem part3 (d g : ℕ → ℕ) (hd : ∀ j, 0 < d j) (hg1 : ∀ j, g j = 1)
    (t : ℕ → ℕ) (ht : StrictMono t) (ht0 : t 0 = 0)
    (hJ : StrictConvex fun l => S d (t l)) (n : ℕ) (hn : 2 ≤ n) :
    IsLeast {c : ℕ | 0 < c ∧ (∃ z : ℤ, (z : ℚ) = c * slope d g t n) ∧
        ∃ z : ℤ, (z : ℚ) = c * icept d g t n}
      (3 ^ ∑ i ∈ Finset.range n, S d (t (2 * i))) ∧
    ∀ A B : ℤ, IsPrimitiveOf (slope d g t n) (icept d g t n) A B →
      ¬ (3 : ℤ) ∣ A ∧ (3 : ℤ) ∣ B := by
  obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
  have hsl := norm_slope_three d g hd hg1 t ht ht0 hJ m
  have hic := norm_icept_three d g t ht0 hJ m
  set D := ∑ i ∈ Finset.range (m + 1), S d (t (2 * i)) with hD
  have hic' : ‖((icept d g t (m + 1) : ℚ) : ℚ_[3])‖ ≤ (3 : ℝ) ^ (D : ℤ) :=
    hic.trans (zpow_le_zpow_right₀ (by norm_num) (by omega))
  refine ⟨⟨⟨by positivity, ?_, ?_⟩, ?_⟩, fun A B hAB => primitive_three _ _ D hsl hic A B hAB⟩
  · have hq := int_of_norm_le_three _ (slope_mem d g t m) D hsl.le
    simpa using hq
  · have hq := int_of_norm_le_three _ (icept_mem d g t m) D hic'
    simpa using hq
  · rintro c ⟨hc, ⟨z, hz⟩, -⟩
    have hz' : ((z : ℤ) : ℚ_[3]) = (c : ℚ_[3]) * ((slope d g t (m + 1) : ℚ) : ℚ_[3]) := by
      have := congrArg (fun q : ℚ => (q : ℚ_[3])) hz
      simpa using this
    have h1 : ‖(c : ℚ_[3])‖ * (3 : ℝ) ^ (D : ℤ) ≤ 1 := by
      rw [← hsl, ← norm_mul, ← hz']
      exact Padic.norm_int_le_one z
    have h3 : (0 : ℝ) < (3 : ℝ) ^ (D : ℤ) := by positivity
    have h2 : ‖((c : ℤ) : ℚ_[3])‖ ≤ (3 : ℝ) ^ (-(D : ℤ)) := by
      rw [zpow_neg, ← one_div, le_div_iff₀ h3]
      simpa using h1
    have h4 := (Padic.norm_int_le_pow_iff_dvd (p := 3) (c : ℤ) D).1 (by simpa using h2)
    have h5 : (3 ^ D : ℕ) ∣ c := by exact_mod_cast h4
    exact Nat.le_of_dvd hc h5

/-! ### Restart at a reset -/

theorem T_shift (d g : ℕ → ℕ) (s l : ℕ) :
    T d g (s + l) = T d g s + T (shiftSeq d s) (shiftSeq g s) l := by
  induction l with
  | zero => simp [T]
  | succ l ih =>
    rw [← add_assoc, T_succ, T_succ, ih]
    simp only [shiftSeq]
    rw [← add_assoc]
    ring_nf

theorem S_shift (d : ℕ → ℕ) (s l : ℕ) :
    S d (s + l) = S d s + S (shiftSeq d s) l := by
  induction l with
  | zero => simp [S]
  | succ l ih =>
    rw [← add_assoc, S_succ, S_succ, ih]
    simp only [shiftSeq]
    ring

theorem neg_rho_eq (d g : ℕ → ℕ) : -rho d g = ∑' j, incP d g j := by
  unfold rho incP; simp

theorem incP_shift (d g : ℕ → ℕ) (s l : ℕ) :
    incP d g (l + s) = (2 : ℚ_[2]) ^ T d g s / 3 ^ S d s *
      incP (shiftSeq d s) (shiftSeq g s) l := by
  have e1 : S d (s + l + 1) = S d s + S (shiftSeq d s) (l + 1) := S_shift d s (l + 1)
  have e2 : T d g (s + l) = T d g s + T (shiftSeq d s) (shiftSeq g s) l := T_shift d g s l
  unfold incP
  rw [add_comm l s, e1, e2]
  have e3 : aGap (shiftSeq g s) l = aGap g (s + l) := rfl
  rw [e3, pow_add, pow_add]
  field_simp

theorem rho_shift (d g : ℕ → ℕ) (hg : ∀ j, 0 < g j) (s : ℕ) :
    (3 : ℚ_[2]) ^ S d s * rho d g + (E d g s : ℚ_[2]) =
      2 ^ T d g s * rho (shiftSeq d s) (shiftSeq g s) := by
  have h1 := (summable_incP d g hg).sum_add_tsum_nat_add s
  rw [sum_incP, ← neg_rho_eq] at h1
  have h2 : ∑' l, incP d g (l + s) = (2 : ℚ_[2]) ^ T d g s / 3 ^ S d s *
      ∑' l, incP (shiftSeq d s) (shiftSeq g s) l := by
    rw [← tsum_mul_left]
    exact tsum_congr fun l => incP_shift d g s l
  rw [h2, ← neg_rho_eq] at h1
  have h3 : ((u d g s : ℚ) : ℚ_[2]) = (E d g s : ℚ_[2]) / 3 ^ S d s := by
    unfold u; push_cast; rfl
  rw [h3] at h1
  have h4 : (3 : ℚ_[2]) ^ S d s ≠ 0 := pow_ne_zero _ (by norm_num)
  field_simp at h1
  linear_combination h1

theorem primitive_gcd_one (a b : ℚ) (ha : a ≠ 0) (A B : ℤ) (h : IsPrimitiveOf a b A B) :
    Int.gcd A B = 1 := by
  obtain ⟨D, hD, α, β, hα, hβ, rfl, rfl⟩ := h
  have hD0 : (D : ℚ) ≠ 0 := by
    have : D ≠ 0 := by rintro rfl; exact absurd hD (by decide)
    exact_mod_cast this
  have hαne : α ≠ 0 := by
    intro h0
    refine mul_ne_zero hD0 ha ?_
    rw [← hα, h0]; simp
  exact Int.gcd_div_gcd_div_gcd (Int.gcd_pos_of_ne_zero_left _ hαne)

theorem part4 (d g : ℕ → ℕ) (hd : ∀ j, 0 < d j) (hg1 : ∀ j, g j = 1) (s : ℕ) (hs : 1 ≤ s)
    (t : ℕ → ℕ) (ht : StrictMono t) (ht0 : t 0 = 0)
    (hW : StrictConvex fun l => T (shiftSeq d s) (shiftSeq g s) (t l))
    (hJ : StrictConvex fun l => S (shiftSeq d s) (t l)) (n : ℕ) (hn : 2 ≤ n)
    (A B : ℤ) (hAB : IsPrimitiveOf (slope (shiftSeq d s) (shiftSeq g s) t n)
      (icept (shiftSeq d s) (shiftSeq g s) t n) A B) :
    Int.gcd (A * 3 ^ S d s) (A * E d g s + B * 2 ^ T d g s) = 1 ∧
      ((A * 3 ^ S d s : ℤ) * rho d g + ((A * E d g s + B * 2 ^ T d g s : ℤ) : ℚ_[2]) ≠ 0 ∧
        ((A * 3 ^ S d s : ℤ) * rho d g +
          ((A * E d g s + B * 2 ^ T d g s : ℤ) : ℚ_[2])).valuation =
          (T d g s : ℤ) +
            vPrec (fun l => T (shiftSeq d s) (shiftSeq g s) (t l)) n) ∧
      (3 : ℤ) ^ S d s * |A| ≤ |A * 3 ^ S d s| + |A * E d g s + B * 2 ^ T d g s| := by
  have hd' : ∀ j, 0 < shiftSeq d s j := fun j => hd (s + j)
  have hg1' : ∀ j, shiftSeq g s j = 1 := fun j => hg1 (s + j)
  have hg' : ∀ j, 0 < shiftSeq g s j := fun j => by rw [hg1' j]; exact one_pos
  have hg : ∀ j, 0 < g j := fun j => by rw [hg1 j]; exact one_pos
  obtain ⟨-, hslne, -, -, -, -, -, -, h2⟩ := part2 (shiftSeq d s) (shiftSeq g s) hg' t ht hW n hn
  obtain ⟨hAodd, hBodd, hXne, hXval, -⟩ := h2 A B hAB
  obtain ⟨hA3, hB3⟩ := (part3 (shiftSeq d s) (shiftSeq g s) hd' hg1' t ht ht0 hJ n hn).2 A B hAB
  have hcop := primitive_gcd_one _ _ hslne A B hAB
  -- the pulled-back polynomial at the bank
  have hrel : ((A * 3 ^ S d s : ℤ) : ℚ_[2]) * rho d g + ((A * E d g s + B * 2 ^ T d g s : ℤ) : ℚ_[2]) =
      2 ^ T d g s * ((A : ℚ_[2]) * rho (shiftSeq d s) (shiftSeq g s) + B) := by
    have := rho_shift d g hg s
    push_cast
    linear_combination (A : ℚ_[2]) * this
  refine ⟨?_, ⟨?_, ?_⟩, ?_⟩
  · -- primitivity
    have hs1 : s - 1 + 1 = s := by omega
    have hE3 : ¬ (3 : ℤ) ∣ E d g s := by
      have := three_not_dvd_E d g hd hg1 (s - 1)
      rwa [hs1] at this
    have hc2 : IsCoprime A (2 : ℤ) := by
      refine ((Int.prime_two.irreducible.coprime_iff_not_dvd).2 ?_).symm
      intro h2
      exact (Int.not_even_iff_odd.2 hAodd) (even_iff_two_dvd.2 h2)
    have hcAB : IsCoprime A B := Int.isCoprime_iff_gcd_eq_one.2 hcop
    have h1 : IsCoprime A (A * E d g s + B * 2 ^ T d g s) := by
      have : IsCoprime A (B * 2 ^ T d g s) := hcAB.mul_right (hc2.pow_right)
      have h' := this.add_mul_left_right (E d g s)
      convert h' using 1
      ring
    have h2 : IsCoprime ((3 : ℤ) ^ S d s) (A * E d g s + B * 2 ^ T d g s) := by
      apply IsCoprime.pow_left
      rw [Int.prime_three.irreducible.coprime_iff_not_dvd]
      intro hdiv
      have h3 : (3 : ℤ) ∣ B * 2 ^ T d g s := hB3.mul_right _
      have h4 : (3 : ℤ) ∣ A * E d g s := (dvd_add_left h3).1 hdiv
      rcases Int.prime_three.dvd_or_dvd h4 with h5 | h5
      · exact hA3 h5
      · exact hE3 h5
    exact Int.isCoprime_iff_gcd_eq_one.1 (IsCoprime.mul_left h1 h2)
  · rw [hrel]
    exact mul_ne_zero (pow_ne_zero _ (by norm_num)) hXne
  · rw [hrel]
    have hn1 : ‖(A : ℚ_[2]) * rho (shiftSeq d s) (shiftSeq g s) + B‖ =
        (2 : ℝ) ^ (-vPrec (fun l => T (shiftSeq d s) (shiftSeq g s) (t l)) n) := by
      rw [Padic.norm_eq_zpow_neg_valuation hXne, hXval]; simp
    have := val_of_norm (p := 2)
      (2 ^ T d g s * ((A : ℚ_[2]) * rho (shiftSeq d s) (shiftSeq g s) + B))
      ((T d g s : ℤ) + vPrec (fun l => T (shiftSeq d s) (shiftSeq g s) (t l)) n)
      (by
        rw [norm_mul, norm_two_pow_two, hn1, ← zpow_add₀ (by norm_num)]
        simp only [Nat.cast_ofNat]
        congr 1; ring)
    exact this.2
  · rw [abs_mul, abs_pow]
    simp only [abs_of_pos (by norm_num : (0 : ℤ) < 3)]
    nlinarith [abs_nonneg (A * E d g s + B * 2 ^ T d g s)]

/-- The claim. -/
theorem claim : statement := by
  unfold statement
  intro d g hd hg
  refine ⟨exists_convex_sample d g hg, fun t ht hW n hn => part2 d g hg t ht hW n hn, ?_, ?_⟩
  · intro hg1 t ht ht0 hW hJ n hn
    exact part3 d g hd hg1 t ht ht0 hJ n hn
  · intro hg1 s hs t ht ht0 hW hJ n hn A B hAB
    exact part4 d g hd hg1 s hs t ht ht0 hW hJ n hn A B hAB

end Collatz.L3162
