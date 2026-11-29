/-
Collatz/G0Cycles/L8631_PairedFirstOneDivisionBudget/Proof.lean -- proof of
claim L8631.

Wiki claim: wiki/theory/g0_cycles/L8631_paired_first_one_division_budget (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Native recurrence: the exact row identities `2^a X' = 3X + 1`,
  `debt`/`carry` recurrences and `z' 2^a = 3z + 1 - 2^(-d)`
  (`two_pow_rowExp_mul`, `debt_succ`, `carry_succ`, `zAt_succ`).
* Count bounds: a potential `phi` on the four phases gives that every
  paired fragment of length `r` has division sum at least `3r/2 - 1`;
  with `b <= 2` this yields the two debt bounds (1)
  (`two_debt_ge_one`, `two_debt_ge_two`).
* Carry bounds: before the first one `z' < max(1, z)` and
  `max(z-1, 0)` shrinks by `3/4` (`zero_phase`); after it, a crude bound
  `z + 1 < (3/2)^r (z_j + 1)` serves `Q <= 2` and a state-weighted
  potential with ratio `27/25 <= 2^(1/8)` serves the larger allowance
  (`zhat_bound`), replacing the exact suffix maximum by a closed
  affine bound of the same `2^(4 + r/8)` shape.
* Assembly: induction over the cuts (`post_one`, `confined_of_budget`),
  then the six parts of the statement.
-/
import Mathlib
import Collatz.G0Cycles.L8631_PairedFirstOneDivisionBudget.Statement

namespace Collatz.L8631

/-! ## The automaton: bounds and potentials -/

theorem Step.bounds {p q : Phase} {a : ℕ} (h : Step p a q) : 1 ≤ a ∧ a ≤ 2 := by
  cases h <;> omega

/-- Potential for the division-sum lower bound. -/
def phi : Phase → ℤ
  | .B => 0
  | .O1 => -1
  | .O2 => -2
  | .T => -1

theorem Step.phi_le {p q : Phase} {a : ℕ} (h : Step p a q) :
    phi q - phi p ≤ 2 * (a : ℤ) - 3 := by
  cases h <;> simp [phi]

theorem phi_range (p : Phase) : -2 ≤ phi p ∧ phi p ≤ 0 := by
  cases p <;> simp [phi]

/-- Weights for the carry potential. -/
noncomputable def wt : Phase → ℝ
  | .B => 1
  | .O1 => 18 / 25
  | .O2 => 1 / 2
  | .T => 18 / 25

theorem wt_pos (p : Phase) : 1 / 2 ≤ wt p ∧ wt p ≤ 1 := by
  cases p <;> simp [wt] <;> norm_num

/-- One step of the weighted potential: `ẑ' ≤ (27/25) ẑ + 1/2`. -/
theorem Step.zhat_step {p q : Phase} {a : ℕ} (h : Step p a q) {z z' : ℝ} (hz : 0 ≤ z)
    (hs : z' * 2 ^ a < 3 * z + 1) : z' * wt q ≤ 27 / 25 * (z * wt p) + 1 / 2 := by
  cases h <;> simp [wt] at hs ⊢ <;> norm_num at hs ⊢ <;> linarith

/-! ## Count bounds on the debt -/

/-- Division-sum lower bound along a legal left path: with `S_i = e + A_i`,
`2 S_{j+r} ≥ 2 S_j + 3r + φ(p_{j+r}) - φ(p_j)`. -/
theorem S_post {t j : ℕ} {a : ℕ → ℕ} {pL : ℕ → Phase} {S : ℕ → ℤ}
    (hS : ∀ i, S (i + 1) = S i + a i) (hL : ∀ i < t, Step (pL i) (a i) (pL (i + 1))) :
    ∀ r, j + r ≤ t →
      2 * S j + 3 * r + phi (pL (j + r)) - phi (pL j) ≤ 2 * S (j + r) := by
  intro r
  induction r with
  | zero => intro _; simp
  | succ r ih =>
    intro h
    have h1 := ih (by omega)
    have h2 := (hL (j + r) (by omega)).phi_le
    have h3 := hS (j + r)
    rw [← add_assoc]
    push_cast
    omega

theorem S_twos {j : ℕ} {a : ℕ → ℕ} {S : ℕ → ℤ} {e : ℤ} (hS0 : S 0 = e)
    (hS : ∀ i, S (i + 1) = S i + a i) (h2 : ∀ i < j, a i = 2) : S j = e + 2 * j := by
  induction j with
  | zero => simpa using hS0
  | succ j ih =>
    rw [hS j, ih (fun i hi => h2 i (by omega)), h2 j (by omega)]
    push_cast
    ring

theorem Bs_le {t : ℕ} {b : ℕ → ℕ} {Bs : ℕ → ℤ} (hBs0 : Bs 0 = 0)
    (hBs : ∀ i, Bs (i + 1) = Bs i + b i) (hb : ∀ i < t, b i ≤ 2) :
    ∀ s ≤ t, Bs s ≤ 2 * s := by
  intro s
  induction s with
  | zero => intro _; simp [hBs0]
  | succ s ih =>
    intro h
    have := ih (by omega)
    have := hb s (by omega)
    rw [hBs s]
    push_cast
    omega

theorem Bs_mono {b : ℕ → ℕ} {Bs : ℕ → ℤ} (hBs : ∀ i, Bs (i + 1) = Bs i + b i) {s s' : ℕ}
    (h : s ≤ s') : Bs s ≤ Bs s' := by
  induction h with
  | refl => exact le_rfl
  | @step m _ ih =>
    rw [hBs]
    have : (0 : ℤ) ≤ b m := Int.natCast_nonneg _
    omega

theorem D_twos {t j : ℕ} {a b : ℕ → ℕ} {D : ℕ → ℤ} (hD : ∀ i, D (i + 1) = D i + a i - b i)
    (hb : ∀ i < t, b i ≤ 2) (h2 : ∀ i < j, a i = 2) (hjt : j ≤ t) :
    ∀ s ≤ j, D 0 ≤ D s := by
  intro s
  induction s with
  | zero => intro _; exact le_rfl
  | succ s ih =>
    intro h
    have h1 := ih (by omega)
    have h3 := hb s (by omega)
    have h4 := h2 s (by omega)
    rw [hD s, h4]
    push_cast
    omega

/-- The two count bounds (1): `2 d ≥ 2e - r - 2` and
`2 d ≥ 3r - 2Q - 2` with `Q = B - e - 2j`. -/
theorem debt_bounds {t j r : ℕ} {e : ℤ} {a b : ℕ → ℕ} {pL : ℕ → Phase} {D Bs : ℕ → ℤ}
    (hD0 : D 0 = e) (hD : ∀ i, D (i + 1) = D i + a i - b i) (hBs0 : Bs 0 = 0)
    (hBs : ∀ i, Bs (i + 1) = Bs i + b i) (hL : ∀ i < t, Step (pL i) (a i) (pL (i + 1)))
    (hb : ∀ i < t, b i ≤ 2) (h2 : ∀ i < j, a i = 2) (hr : j + r ≤ t) :
    2 * e - r - 2 ≤ 2 * D (j + r) ∧
      3 * r - 2 * (Bs (j + r) - e - 2 * j) - 2 ≤ 2 * D (j + r) := by
  have hS : ∀ i, (D + Bs) (i + 1) = (D + Bs) i + a i := by
    intro i
    simp only [Pi.add_apply]
    rw [hD i, hBs i]
    ring
  have hS0 : (D + Bs) 0 = e := by simp [hD0, hBs0]
  have h1 := S_post hS hL r hr
  have h2' := S_twos hS0 hS h2
  have h3 := Bs_le hBs0 hBs hb (j + r) hr
  have h4 := phi_range (pL (j + r))
  have h5 := phi_range (pL j)
  simp only [Pi.add_apply] at h1 h2'
  push_cast at h3
  constructor <;> omega

/-! ## Numerical inequalities -/

theorem lam_le (r : ℕ) : (27 / 25 : ℝ) ^ r ≤ (2 : ℝ) ^ ((r : ℝ) / 8) := by
  have h8 : ((27 / 25 : ℝ) ^ r) ^ 8 ≤ ((2 : ℝ) ^ ((r : ℝ) / 8)) ^ 8 := by
    have h1 : ((27 / 25 : ℝ) ^ r) ^ 8 = ((27 / 25 : ℝ) ^ 8) ^ r := by
      rw [← pow_mul, ← pow_mul, mul_comm]
    have h2 : ((2 : ℝ) ^ ((r : ℝ) / 8)) ^ 8 = 2 ^ r := by
      rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
      norm_num
    rw [h1, h2]
    exact pow_le_pow_left₀ (by positivity) (by norm_num) r
  exact le_of_pow_le_pow_left₀ (by norm_num) (by positivity) h8

theorem nat_pow_ineq {r : ℕ} (h : 5 ≤ r) : 256 * 9 ^ r ≤ 32 ^ r := by
  induction r, h using Nat.le_induction with
  | base => norm_num
  | succ r hr ih =>
    rw [pow_succ, pow_succ]
    omega

theorem pow_ineq {r n : ℕ} (h5 : 5 ≤ r) (hn : 3 * r ≤ 2 * n + 6) :
    2 * 3 ^ r ≤ 2 ^ (n + r) := by
  have h1 : 64 * (4 * 9 ^ r) ≤ 64 * 2 ^ (2 * (n + r)) := by
    calc 64 * (4 * 9 ^ r) = 256 * 9 ^ r := by ring
      _ ≤ 32 ^ r := nat_pow_ineq h5
      _ = 2 ^ (5 * r) := by rw [pow_mul]; norm_num
      _ ≤ 2 ^ (6 + 2 * (n + r)) := Nat.pow_le_pow_right (by norm_num) (by omega)
      _ = 64 * 2 ^ (2 * (n + r)) := by rw [pow_add]; norm_num
  have h2 : 4 * 9 ^ r ≤ 2 ^ (2 * (n + r)) := Nat.le_of_mul_le_mul_left h1 (by norm_num)
  have h3 : (2 * 3 ^ r) ^ 2 ≤ (2 ^ (n + r)) ^ 2 := by
    rw [← pow_mul, mul_comm (n + r) 2, mul_pow, ← pow_mul, mul_comm r 2, pow_mul]
    norm_num
    omega
  exact le_of_pow_le_pow_left₀ (by norm_num) (by positivity) h3

/-! ## Abstract rows -/

/-- Before the first one, `max(z - 1, 0)` shrinks by `3/4` (for any
sequences obeying the carry recurrence). -/
theorem decay_gen {j : ℕ} {a : ℕ → ℕ} {D : ℕ → ℤ} {z : ℕ → ℝ}
    (hz : ∀ i, z (i + 1) * 2 ^ a i = 3 * z i + 1 - (2 : ℝ) ^ (-D i))
    (h2 : ∀ i < j, a i = 2) :
    ∀ s ≤ j, max (z s - 1) 0 ≤ (3 / 4 : ℝ) ^ s * max (z 0 - 1) 0 := by
  intro s
  induction s with
  | zero => intro _; simp
  | succ s ih =>
    intro h
    have h1 := ih (by omega)
    have h3 : z (s + 1) * 2 ^ a s < 3 * z s + 1 := by
      have := hz s
      have h : (0 : ℝ) < (2 : ℝ) ^ (-D s) := zpow_pos (by norm_num) _
      linarith
    rw [h2 s (by omega)] at h3
    norm_num at h3
    rw [pow_succ]
    refine max_le ?_ ?_
    · have := le_max_left (z s - 1) 0
      nlinarith [pow_nonneg (by norm_num : (0 : ℝ) ≤ 3 / 4) s,
        le_max_left (z 0 - 1) 0]
    · positivity


/-- The abstract data of a paired cut `t` with `j` initial left twos:
exponents `a`, `b`, left phases `pL`, debts `D`, right sums `Bs` and
normalized carries `z`, satisfying the native recurrences. -/
structure Rows (t j : ℕ) (e : ℤ) where
  a : ℕ → ℕ
  b : ℕ → ℕ
  pL : ℕ → Phase
  D : ℕ → ℤ
  Bs : ℕ → ℤ
  z : ℕ → ℝ
  hD0 : D 0 = e
  hD : ∀ i, D (i + 1) = D i + a i - b i
  hBs0 : Bs 0 = 0
  hBs : ∀ i, Bs (i + 1) = Bs i + b i
  hz : ∀ i, z (i + 1) * 2 ^ a i = 3 * z i + 1 - (2 : ℝ) ^ (-D i)
  hL : ∀ i < t, Step (pL i) (a i) (pL (i + 1))
  hb : ∀ i < t, b i ≤ 2
  h2 : ∀ i < j, a i = 2

namespace Rows

variable {t j : ℕ} {e : ℤ} (R : Rows t j e)

theorem zs (i : ℕ) : R.z (i + 1) * 2 ^ R.a i < 3 * R.z i + 1 := by
  have := R.hz i
  have h : (0 : ℝ) < (2 : ℝ) ^ (-R.D i) := zpow_pos (by norm_num) _
  linarith

/-- Before the first one, `max(z - 1, 0)` shrinks by `3/4`. -/
theorem decay :
    ∀ s ≤ j, max (R.z s - 1) 0 ≤ (3 / 4 : ℝ) ^ s * max (R.z 0 - 1) 0 :=
  decay_gen R.hz R.h2

/-- Before the first one with `z_0 < 1`, `z < 1` persists. -/
theorem lt_one (h0 : R.z 0 < 1) : ∀ s ≤ j, R.z s < 1 := by
  intro s
  induction s with
  | zero => intro _; exact h0
  | succ s ih =>
    intro h
    have h1 := ih (by omega)
    have h2 := R.zs s
    rw [R.h2 s (by omega)] at h2
    norm_num at h2
    linarith

theorem pos_succ (i : ℕ) (hz : 0 < R.z i) (hd : 0 < R.D i) : 0 < R.z (i + 1) := by
  have h := R.hz i
  have h1 : (2 : ℝ) ^ (-R.D i) < 1 := zpow_lt_one_of_neg₀ (by norm_num) (by omega)
  have h2 : (0 : ℝ) < 2 ^ R.a i := by positivity
  by_contra hneg
  have hneg := not_lt.mp hneg
  nlinarith

/-- The weighted potential `ẑ = z · w(phase)` obeys
`ẑ_{j+r} ≤ C (29/4 (27/25)^r - 25/4)`. -/
theorem zhat {C : ℝ} (hC : 1 ≤ C) (hzj : R.z j ≤ C) (hpos : ∀ i ≤ t, 0 ≤ R.z i) :
    ∀ r, j + r ≤ t →
      R.z (j + r) * wt (R.pL (j + r)) ≤ C * (29 / 4 * (27 / 25 : ℝ) ^ r - 25 / 4) := by
  intro r
  induction r with
  | zero =>
    intro h
    have h1 := (wt_pos (R.pL j)).2
    have h0 := hpos j (by omega)
    simp only [add_zero, pow_zero]
    nlinarith
  | succ r ih =>
    intro h
    have h1 := ih (by omega)
    have h2 := (R.hL (j + r) (by omega)).zhat_step (hpos (j + r) (by omega)) (R.zs (j + r))
    have h3 := mul_le_mul_of_nonneg_left h1 (by norm_num : (0 : ℝ) ≤ 27 / 25)
    rw [← add_assoc, pow_succ]
    nlinarith

/-- The crude bound `z_{j+r} + 1 ≤ (3/2)^r (z_j + 1)`. -/
theorem crude (hpos : ∀ i ≤ t, 0 ≤ R.z i) :
    ∀ r, j + r ≤ t → R.z (j + r) + 1 ≤ (3 / 2 : ℝ) ^ r * (R.z j + 1) := by
  intro r
  induction r with
  | zero => intro _; simp
  | succ r ih =>
    intro h
    have h1 := ih (by omega)
    have h2 := R.zs (j + r)
    have h3 : (2 : ℝ) ≤ 2 ^ R.a (j + r) := by
      have := ((R.hL (j + r) (by omega)).bounds).1
      calc (2 : ℝ) = 2 ^ 1 := by norm_num
        _ ≤ 2 ^ R.a (j + r) := pow_le_pow_right₀ (by norm_num) this
    have h4 := hpos (j + r + 1) (by omega)
    rw [← add_assoc, pow_succ]
    nlinarith

/-- The budget `Q ≤ 2` at a post-one cut. -/
theorem post_A {r : ℕ} (hr : j + r ≤ t) (hpos : ∀ i ≤ t, 0 ≤ R.z i)
    (he : 7 ≤ e) (hzj : R.z j ≤ 1) (hQ : R.Bs (j + r) - e - 2 * j ≤ 2) :
    0 < R.D (j + r) ∧ R.z (j + r) < (2 : ℝ) ^ R.D (j + r) := by
  obtain ⟨h1, h2⟩ := debt_bounds R.hD0 R.hD R.hBs0 R.hBs R.hL R.hb R.h2 hr
  have hc := R.crude hpos r hr
  have hz2 : R.z (j + r) < 2 * (3 / 2 : ℝ) ^ r := by
    have : (0 : ℝ) < (3 / 2 : ℝ) ^ r := by positivity
    nlinarith
  by_cases h4 : r ≤ 4
  · have hD4 : (4 : ℤ) ≤ R.D (j + r) := by omega
    refine ⟨by omega, ?_⟩
    have h5 : (3 / 2 : ℝ) ^ r ≤ (3 / 2 : ℝ) ^ 4 := pow_le_pow_right₀ (by norm_num) h4
    have h6 : (2 : ℝ) ^ (4 : ℤ) ≤ (2 : ℝ) ^ R.D (j + r) :=
      zpow_le_zpow_right₀ (by norm_num) hD4
    norm_num at h5 h6
    linarith
  · have hD5 : (5 : ℤ) ≤ R.D (j + r) := by omega
    refine ⟨by omega, ?_⟩
    obtain ⟨n, hn⟩ := Int.eq_ofNat_of_zero_le (by omega : 0 ≤ R.D (j + r))
    have hn3 : 3 * r ≤ 2 * n + 6 := by omega
    have := pow_ineq (by omega : 5 ≤ r) hn3
    have h7 : (2 : ℝ) * 3 ^ r ≤ 2 ^ (n + r) := by exact_mod_cast this
    have h8 : (2 : ℝ) * (3 / 2 : ℝ) ^ r ≤ 2 ^ n := by
      rw [div_pow, pow_add] at *
      have : (0 : ℝ) < 2 ^ r := by positivity
      rw [mul_div_assoc', div_le_iff₀ this]
      linarith
    rw [hn, zpow_natCast]
    linarith

/-- The larger budget `80 + 16 log₂ C < 11e - 5Q` at a post-one cut. -/
theorem post_B {r : ℕ} {C : ℝ} (hr : j + r ≤ t) (hC : 1 ≤ C) (hzj : R.z j ≤ C)
    (hpos : ∀ i ≤ t, 0 ≤ R.z i)
    (hK : 80 + 16 * Real.logb 2 C <
      11 * (e : ℝ) - 5 * ((R.Bs (j + r) - e - 2 * j : ℤ) : ℝ)) :
    0 < R.D (j + r) ∧ R.z (j + r) < (2 : ℝ) ^ R.D (j + r) := by
  obtain ⟨h1, h2⟩ := debt_bounds R.hD0 R.hD R.hBs0 R.hBs R.hL R.hb R.h2 hr
  have hint : 11 * e - 5 * (R.Bs (j + r) - e - 2 * j) + 2 * r - 16 ≤ 16 * R.D (j + r) := by
    omega
  have hreal : 11 * (e : ℝ) - 5 * ((R.Bs (j + r) - e - 2 * j : ℤ) : ℝ) + 2 * r - 16 ≤
      16 * (R.D (j + r) : ℝ) := by exact_mod_cast hint
  set K : ℝ := 11 * (e : ℝ) - 5 * ((R.Bs (j + r) - e - 2 * j : ℤ) : ℝ) with hKdef
  have hlog : 0 ≤ Real.logb 2 C := Real.logb_nonneg (by norm_num) hC
  have hCpos : 0 < C := by linarith
  have hDpos : 0 < R.D (j + r) := by
    have : (0 : ℝ) < R.D (j + r) := by
      have : (0 : ℝ) ≤ r := Nat.cast_nonneg r
      linarith
    exact_mod_cast this
  refine ⟨hDpos, ?_⟩
  have hzh := R.zhat hC hzj hpos r hr
  have hw := wt_pos (R.pL (j + r))
  have hzn := hpos (j + r) (by omega)
  have hlam := lam_le r
  have hlampos : (0 : ℝ) < (27 / 25 : ℝ) ^ r := by positivity
  have hρ : (0 : ℝ) < (2 : ℝ) ^ ((r : ℝ) / 8) := by positivity
  have hCA : C < (2 : ℝ) ^ ((K - 80) / 16) := by
    rw [← Real.logb_lt_iff_lt_rpow (by norm_num) hCpos]
    linarith
  have hz1 : R.z (j + r) < 16 * C * (2 : ℝ) ^ ((r : ℝ) / 8) := by
    have h3 : R.z (j + r) ≤ 2 * (C * (29 / 4 * (27 / 25 : ℝ) ^ r - 25 / 4)) := by
      nlinarith
    have h4 : C * (27 / 25 : ℝ) ^ r ≤ C * (2 : ℝ) ^ ((r : ℝ) / 8) :=
      mul_le_mul_of_nonneg_left hlam hCpos.le
    have h5 : 0 < C * (2 : ℝ) ^ ((r : ℝ) / 8) := by positivity
    nlinarith
  have hz2 : 16 * C * (2 : ℝ) ^ ((r : ℝ) / 8) <
      16 * (2 : ℝ) ^ ((K - 80) / 16) * (2 : ℝ) ^ ((r : ℝ) / 8) := by
    have := mul_lt_mul_of_pos_right hCA hρ
    linarith
  have hz3 : 16 * (2 : ℝ) ^ ((K - 80) / 16) * (2 : ℝ) ^ ((r : ℝ) / 8) =
      (2 : ℝ) ^ (4 + (K - 80) / 16 + (r : ℝ) / 8) := by
    rw [Real.rpow_add (by norm_num), Real.rpow_add (by norm_num)]
    have : (2 : ℝ) ^ (4 : ℝ) = 16 := by
      rw [show (4 : ℝ) = ((4 : ℕ) : ℝ) by norm_num, Real.rpow_natCast]
      norm_num
    rw [this]
  have hz4 : (2 : ℝ) ^ (4 + (K - 80) / 16 + (r : ℝ) / 8) ≤ (2 : ℝ) ^ ((R.D (j + r) : ℤ) : ℝ) :=
    Real.rpow_le_rpow_of_exponent_le (by norm_num) (by linarith)
  rw [Real.rpow_intCast] at hz4
  linarith

/-- Truncation of the cut. -/
def trunc {t' : ℕ} (h : t' ≤ t) : Rows t' j e where
  a := R.a
  b := R.b
  pL := R.pL
  D := R.D
  Bs := R.Bs
  z := R.z
  hD0 := R.hD0
  hD := R.hD
  hBs0 := R.hBs0
  hBs := R.hBs
  hz := R.hz
  hL := fun i hi => R.hL i (by omega)
  hb := fun i hi => R.hb i (by omega)
  h2 := R.h2

/-- Through the initial left twos: positive debt and `0 < z < 2^d`. -/
theorem prefix_good (hjt : j ≤ t) (he : 1 ≤ e) (h0 : 0 < R.z 0) (h0lt : R.z 0 < (2 : ℝ) ^ e) :
    ∀ s ≤ j, 0 < R.D s ∧ 0 < R.z s ∧ R.z s < (2 : ℝ) ^ R.D s := by
  have hDs := D_twos R.hD R.hb R.h2 hjt
  have hdec := R.decay
  have hD0 := R.hD0
  intro s
  induction s with
  | zero =>
    intro _
    refine ⟨by omega, h0, ?_⟩
    rw [R.hD0]
    exact h0lt
  | succ s ih =>
    intro h
    obtain ⟨hd, hz, _⟩ := ih (by omega)
    have hd1 : e ≤ R.D (s + 1) := by
      have := hDs (s + 1) h
      omega
    refine ⟨by omega, R.pos_succ s hz hd, ?_⟩
    have h1 := hdec (s + 1) h
    have h2 : (3 / 4 : ℝ) ^ (s + 1) ≤ 1 := pow_le_one₀ (by norm_num) (by norm_num)
    have h3 : max (R.z 0 - 1) 0 < (2 : ℝ) ^ e - 1 + 0 + 1 - 1 + 0 := by
      have : (1 : ℝ) < 2 ^ e := by
        have : (2 : ℝ) ^ (1 : ℤ) ≤ 2 ^ e := zpow_le_zpow_right₀ (by norm_num) he
        norm_num at this
        linarith
      exact max_lt (by linarith) (by linarith)
    have h4 : (2 : ℝ) ^ e ≤ 2 ^ R.D (s + 1) := zpow_le_zpow_right₀ (by norm_num) hd1
    have h5 := le_max_left (R.z (s + 1) - 1) 0
    have h6 := le_max_right (R.z 0 - 1) 0
    have h7 : (3 / 4 : ℝ) ^ (s + 1) * max (R.z 0 - 1) 0 ≤ max (R.z 0 - 1) 0 :=
      mul_le_of_le_one_left (le_max_right _ _) h2
    linarith

/-- The assembled bound through every cut `s ≤ t`, from the budget at each
post-one cut. -/
theorem confined (hjt : j ≤ t) (he : 1 ≤ e) (h0 : 0 < R.z 0) (h0lt : R.z 0 < (2 : ℝ) ^ e)
    (hbud : ∀ r, 1 ≤ r → j + r ≤ t →
      (7 ≤ e ∧ R.z j ≤ 1 ∧ R.Bs (j + r) - e - 2 * j ≤ 2) ∨
      (∃ C : ℝ, 1 ≤ C ∧ R.z j ≤ C ∧ 80 + 16 * Real.logb 2 C <
        11 * (e : ℝ) - 5 * ((R.Bs (j + r) - e - 2 * j : ℤ) : ℝ))) :
    ∀ s ≤ t, 0 < R.D s ∧ 0 < R.z s ∧ R.z s < (2 : ℝ) ^ R.D s := by
  have hpre := R.prefix_good hjt he h0 h0lt
  have key : ∀ r, j + r ≤ t → ∀ s ≤ j + r,
      0 < R.D s ∧ 0 < R.z s ∧ R.z s < (2 : ℝ) ^ R.D s := by
    intro r
    induction r with
    | zero => intro h s hs; exact hpre s (by omega)
    | succ r ih =>
      intro h s hs
      by_cases hs' : s ≤ j + r
      · exact ih (by omega) s hs'
      · have hs2 : s = j + (r + 1) := by omega
        subst hs2
        have hIH := ih (by omega)
        obtain ⟨hd, hz, _⟩ := hIH (j + r) le_rfl
        have hz1 := R.pos_succ (j + r) hz hd
        have hpos : ∀ i ≤ j + (r + 1), 0 ≤ R.z i := by
          intro i hi
          by_cases hi' : i ≤ j + r
          · exact (hIH i hi').2.1.le
          · have : i = j + r + 1 := by omega
            subst this
            exact hz1.le
        have hzj : 0 < R.z j := (hIH j (by omega)).2.1
        rcases hbud (r + 1) (by omega) h with ⟨he7, hz1', hQ⟩ | ⟨C, hC, hzC, hK⟩
        · have := (R.trunc (t' := j + (r + 1)) h).post_A (r := r + 1) le_rfl hpos he7 hz1' hQ
          exact ⟨this.1, by rw [← add_assoc]; exact hz1, this.2⟩
        · have := (R.trunc (t' := j + (r + 1)) h).post_B (r := r + 1) le_rfl hC hzC hpos hK
          exact ⟨this.1, by rw [← add_assoc]; exact hz1, this.2⟩
  intro s hs
  by_cases hsj : s ≤ j
  · exact hpre s hsj
  · exact key (s - j) (by omega) s (by omega)

end Rows

/-! ## The native recurrences -/

theorem two_pow_rowExp_mul (n i : ℕ) :
    2 ^ rowExp n i * syracuse^[i + 1] n = 3 * syracuse^[i] n + 1 := by
  rw [Function.iterate_succ_apply']
  exact two_pow_padicValNat_mul_oddPart (3 * syracuse^[i] n + 1)

theorem debt_zero (e X Y : ℕ) : debt e X Y 0 = e := by simp [debt]

theorem debt_succ (e X Y i : ℕ) :
    debt e X Y (i + 1) = debt e X Y i + rowExp X i - rowExp Y i := by
  simp only [debt, Finset.sum_range_succ]
  ring

theorem divSum_succ (Y i : ℕ) : divSum Y (i + 1) = divSum Y i + rowExp Y i := by
  simp [divSum, Finset.sum_range_succ]

theorem carry_zero (e X Y : ℕ) : carry e X Y 0 = (2 : ℝ) ^ e * X - Y := by
  simp [carry, debt_zero]

theorem carry_succ (e X Y i : ℕ) :
    carry e X Y (i + 1) * 2 ^ rowExp Y i =
      3 * carry e X Y i + (2 : ℝ) ^ debt e X Y i - 1 := by
  have hX : (2 : ℝ) ^ rowExp X i * (syracuse^[i + 1] X : ℝ) = 3 * (syracuse^[i] X : ℝ) + 1 := by
    exact_mod_cast two_pow_rowExp_mul X i
  have hY : (2 : ℝ) ^ rowExp Y i * (syracuse^[i + 1] Y : ℝ) = 3 * (syracuse^[i] Y : ℝ) + 1 := by
    exact_mod_cast two_pow_rowExp_mul Y i
  have hd : (2 : ℝ) ^ debt e X Y (i + 1) =
      (2 : ℝ) ^ debt e X Y i * 2 ^ rowExp X i / 2 ^ rowExp Y i := by
    rw [debt_succ, zpow_sub₀ (by norm_num), zpow_add₀ (by norm_num), zpow_natCast, zpow_natCast]
  unfold carry
  rw [hd]
  have h2 : (0 : ℝ) < 2 ^ rowExp Y i := by positivity
  field_simp
  linear_combination (2 : ℝ) ^ debt e X Y i * hX - hY

theorem zAt_succ (e X Y i : ℕ) :
    zAt e X Y (i + 1) * 2 ^ rowExp X i =
      3 * zAt e X Y i + 1 - (2 : ℝ) ^ (-debt e X Y i) := by
  have hc := carry_succ e X Y i
  have hd : (2 : ℝ) ^ debt e X Y (i + 1) =
      (2 : ℝ) ^ debt e X Y i * 2 ^ rowExp X i / 2 ^ rowExp Y i := by
    rw [debt_succ, zpow_sub₀ (by norm_num), zpow_add₀ (by norm_num), zpow_natCast, zpow_natCast]
  have h2 : (0 : ℝ) < 2 ^ rowExp Y i := by positivity
  have h3 : (0 : ℝ) < 2 ^ debt e X Y i := zpow_pos (by norm_num) _
  unfold zAt
  rw [hd, zpow_neg]
  field_simp
  linear_combination hc

/-! ## Concrete rows and the six parts -/

/-- The abstract rows of a concrete accepted cut. -/
noncomputable def concreteRows {X Y t j : ℕ} (e : ℕ) {pL pR : ℕ → Phase}
    (hacc : Accepted X Y t pL pR) (h2 : ∀ i < j, rowExp X i = 2) : Rows t j e where
  a := rowExp X
  b := rowExp Y
  pL := pL
  D := debt e X Y
  Bs := divSum Y
  z := zAt e X Y
  hD0 := debt_zero e X Y
  hD := debt_succ e X Y
  hBs0 := by simp [divSum]
  hBs := divSum_succ Y
  hz := zAt_succ e X Y
  hL := fun i hi => (hacc i hi).1
  hb := fun i hi => (hacc i hi).2.bounds.2
  h2 := h2

theorem zAt_zero (e X Y : ℕ) : zAt e X Y 0 = carry e X Y 0 / (2 : ℝ) ^ e := by
  simp [zAt, debt_zero]

theorem carry_eq (e X Y s : ℕ) : carry e X Y s = zAt e X Y s * (2 : ℝ) ^ debt e X Y s := by
  have : (0 : ℝ) < (2 : ℝ) ^ debt e X Y s := zpow_pos (by norm_num) _
  unfold zAt
  field_simp

theorem confined_four {e X Y t : ℕ}
    (h : ∀ s ≤ t, 0 < debt e X Y s ∧ 0 < zAt e X Y s ∧ zAt e X Y s < (2 : ℝ) ^ debt e X Y s) :
    Confined e X Y t 4 := by
  intro s hs
  obtain ⟨hd, hz, hlt⟩ := h s hs
  have hp : (0 : ℝ) < (2 : ℝ) ^ debt e X Y s := zpow_pos (by norm_num) _
  refine ⟨hd, ?_, ?_⟩
  · rw [carry_eq]; positivity
  · rw [carry_eq, show (4 : ℝ) = 2 * 2 by norm_num, mul_zpow]
    nlinarith

theorem confined_two {e X Y t : ℕ}
    (h : ∀ s ≤ t, 0 < debt e X Y s ∧ 0 < zAt e X Y s ∧ zAt e X Y s < 1) :
    Confined e X Y t 2 := by
  intro s hs
  obtain ⟨hd, hz, hlt⟩ := h s hs
  have hp : (0 : ℝ) < (2 : ℝ) ^ debt e X Y s := zpow_pos (by norm_num) _
  refine ⟨hd, ?_, ?_⟩
  · rw [carry_eq]; positivity
  · rw [carry_eq]
    nlinarith

theorem price_mono {e Y j t t' : ℕ} (h : t ≤ t') : price e Y j t ≤ price e Y j t' := by
  have := Bs_mono (b := rowExp Y) (Bs := divSum Y) (divSum_succ Y) h
  unfold price
  omega

theorem z0_pos {e X Y : ℕ} (h0 : 0 < carry e X Y 0) : 0 < zAt e X Y 0 := by
  rw [zAt_zero]; positivity

/-- The assembled bound for a concrete accepted cut. -/
theorem good_of_budget {X Y e j r : ℕ} {pL pR : ℕ → Phase} (he : 1 ≤ e)
    (h0 : 0 < carry e X Y 0) (h0lt : zAt e X Y 0 < (2 : ℝ) ^ e) (hfo : FirstOne X j)
    (hacc : Accepted X Y (j + r) pL pR)
    (hbud : ∀ r', 1 ≤ r' → j + r' ≤ j + r →
      ((7 : ℤ) ≤ e ∧ zAt e X Y j ≤ 1 ∧ price e Y j (j + r') ≤ 2) ∨
      (∃ C : ℝ, 1 ≤ C ∧ zAt e X Y j ≤ C ∧
        80 + 16 * Real.logb 2 C < 11 * (e : ℝ) - 5 * (price e Y j (j + r') : ℝ))) :
    ∀ s ≤ j + r, 0 < debt e X Y s ∧ 0 < zAt e X Y s ∧
      zAt e X Y s < (2 : ℝ) ^ debt e X Y s := by
  have h0lt' : (concreteRows e hacc hfo.1).z 0 < (2 : ℝ) ^ (e : ℤ) := by
    rw [zpow_natCast]; exact h0lt
  exact (concreteRows e hacc hfo.1).confined (by omega) (by exact_mod_cast he) (z0_pos h0)
    h0lt' hbud

theorem partBudget_proof : partBudget := by
  intro X Y e j r pL pR hX hY he h0 h0lt hfo hr1 hacc hcond
  have hp : (0 : ℝ) < (2 : ℝ) ^ e := by positivity
  have hz0 : zAt e X Y 0 < 1 := by
    rw [zAt_zero, div_lt_one hp]; exact h0lt
  have hzj : zAt e X Y j < 1 :=
    (concreteRows e hacc hfo.1).lt_one hz0 j le_rfl
  have hgood := good_of_budget (e := e) (r := r) (by omega) h0
    (by rw [zAt_zero]; have : (1 : ℝ) ≤ 2 ^ e := one_le_pow₀ (by norm_num)
        rw [div_lt_iff₀ hp]; nlinarith) hfo hacc ?_
  · exact confined_four hgood
  · intro r' _ hr'
    have hm := price_mono (e := e) (Y := Y) (j := j) (t := j + r') (t' := j + r) (by omega)
    rcases hcond with hc | hc
    · exact Or.inl ⟨by omega, hzj.le, by omega⟩
    · refine Or.inr ⟨1, le_rfl, hzj.le, ?_⟩
      have : (80 : ℤ) < 11 * (e : ℤ) - 5 * price e Y j (j + r') := by omega
      have : (80 : ℝ) < 11 * (e : ℝ) - 5 * (price e Y j (j + r') : ℝ) := by exact_mod_cast this
      simpa using this

theorem partNoOne_proof : partNoOne := by
  intro X Y e t pL pR hX hY he h0 h0lt h2 hacc
  have hp : (0 : ℝ) < (2 : ℝ) ^ e := by positivity
  have hz0 : zAt e X Y 0 < 1 := by
    rw [zAt_zero, div_lt_one hp]; exact h0lt
  have hz0' : zAt e X Y 0 < (2 : ℝ) ^ e := by
    linarith [one_le_pow₀ (by norm_num : (1 : ℝ) ≤ 2) (n := e)]
  have hpre := (concreteRows e hacc h2).prefix_good le_rfl (by exact_mod_cast (by omega : 1 ≤ e))
    (z0_pos h0) (by rw [zpow_natCast]; exact hz0')
  have hlt := (concreteRows e hacc h2).lt_one hz0
  exact confined_two fun s hs => ⟨(hpre s hs).1, (hpre s hs).2.1, hlt s hs⟩

theorem partEntrance_proof : partEntrance := by
  intro X Y e j r pL pR hX hY he h0 h0lt hfo hr1 hacc hcond
  have hp : (0 : ℝ) < (2 : ℝ) ^ e := by positivity
  have hz0 : zAt e X Y 0 < (2 : ℝ) ^ e := by
    rw [zAt_zero, div_lt_iff₀ hp]
    calc carry e X Y 0 < (4 : ℝ) ^ e := h0lt
      _ = 2 ^ e * 2 ^ e := by rw [← mul_pow]; norm_num
  have hgood := good_of_budget (e := e) (r := r) he h0 hz0 hfo hacc ?_
  · exact confined_four hgood
  · intro r' _ hr'
    have hm := price_mono (e := e) (Y := Y) (j := j) (t := j + r') (t' := j + r) (by omega)
    have hm' : (price e Y j (j + r') : ℝ) ≤ (price e Y j (j + r) : ℝ) := by exact_mod_cast hm
    refine Or.inr ⟨max 1 (zAt e X Y j), le_max_left _ _, le_max_right _ _, ?_⟩
    linarith

theorem partPower_proof : partPower := by
  intro X Y e j r k pL pR hX hY he h0 h0lt hfo hr1 hacc hC hcond
  have hp : (0 : ℝ) < (2 : ℝ) ^ e := by positivity
  have hz0 : zAt e X Y 0 < (2 : ℝ) ^ e := by
    rw [zAt_zero, div_lt_iff₀ hp]
    calc carry e X Y 0 < (4 : ℝ) ^ e := h0lt
      _ = 2 ^ e * 2 ^ e := by rw [← mul_pow]; norm_num
  have hgood := good_of_budget (e := e) (r := r) he h0 hz0 hfo hacc ?_
  · exact confined_four hgood
  · intro r' _ hr'
    have hm := price_mono (e := e) (Y := Y) (j := j) (t := j + r') (t' := j + r) (by omega)
    have hm' : (price e Y j (j + r') : ℝ) ≤ (price e Y j (j + r) : ℝ) := by exact_mod_cast hm
    refine Or.inr ⟨(2 : ℝ) ^ k, one_le_pow₀ (by norm_num), (le_max_right _ _).trans hC, ?_⟩
    have : Real.logb 2 ((2 : ℝ) ^ k) = k := by
      rw [Real.logb_pow, Real.logb_self_eq_one (by norm_num)]
      ring
    rw [this]
    linarith

theorem partHeight_proof : partHeight := by
  intro X Y e j hX hY h2
  have hz : ∀ i, zAt e X Y (i + 1) * 2 ^ rowExp X i =
      3 * zAt e X Y i + 1 - (2 : ℝ) ^ (-debt e X Y i) := zAt_succ e X Y
  have h := decay_gen hz h2 j le_rfl
  rw [zAt_zero] at h
  have : max 1 (zAt e X Y j) = 1 + max (zAt e X Y j - 1) 0 := by
    rcases le_total (zAt e X Y j - 1) 0 with h1 | h1
    · rw [max_eq_right h1, max_eq_left (by linarith)]; ring
    · rw [max_eq_left h1, max_eq_right (by linarith)]; ring
  rw [this]
  linarith

theorem partSeed_proof : partSeed := by
  intro X Y d hX hY hL hcross
  have hX0 := two_pow_rowExp_mul X 0
  have hY0 := two_pow_rowExp_mul Y 0
  simp only [zero_add, Function.iterate_one, Function.iterate_zero, id] at hX0 hY0
  have hXr : (2 : ℝ) ^ rowExp X 0 * (syracuse X : ℝ) = 3 * X + 1 := by exact_mod_cast hX0
  have hYr : (2 : ℝ) ^ rowExp Y 0 * (syracuse Y : ℝ) = 3 * Y + 1 := by exact_mod_cast hY0
  have hLr : (0 : ℝ) < (Y : ℝ) - 2 ^ d * X := by exact_mod_cast hL
  have hcr : 3 * ((Y : ℝ) - 2 ^ d * X) + 1 < 2 ^ d := by exact_mod_cast hcross
  have ha : 1 ≤ rowExp X 0 := by
    obtain ⟨m, hm⟩ := hX
    unfold rowExp
    simp only [Function.iterate_zero, id]
    exact one_le_padicValNat_of_dvd (by omega) (by omega)
  have hpa : (0 : ℝ) < 2 ^ rowExp X 0 := by positivity
  have hpb : (0 : ℝ) < 2 ^ rowExp Y 0 := by positivity
  have hpd : (0 : ℝ) < 2 ^ d := by positivity
  refine ⟨?_, ?_⟩
  · have he : (2 : ℝ) ^ ((d : ℤ) + rowExp X 0 - rowExp Y 0) =
        2 ^ d * 2 ^ rowExp X 0 / 2 ^ rowExp Y 0 := by
      rw [zpow_sub₀ (by norm_num), zpow_add₀ (by norm_num), zpow_natCast, zpow_natCast,
        zpow_natCast]
    rw [he, div_lt_iff₀ (by positivity), one_div, inv_pow]
    have hN : ((2 : ℝ) ^ d * 2 ^ rowExp X 0 / 2 ^ rowExp Y 0 * (syracuse X : ℝ) -
        (syracuse Y : ℝ)) * 2 ^ rowExp Y 0 = 2 ^ d - 3 * ((Y : ℝ) - 2 ^ d * X) - 1 := by
      field_simp
      linear_combination (2 : ℝ) ^ d * hXr - hYr
    have hr : ((2 : ℝ) ^ rowExp X 0)⁻¹ * (2 ^ d * 2 ^ rowExp X 0 / 2 ^ rowExp Y 0) =
        2 ^ d / 2 ^ rowExp Y 0 := by
      field_simp
    rw [hr, lt_div_iff₀ hpb]
    linarith
  · rw [one_div]
    calc ((2 : ℝ)⁻¹) ^ rowExp X 0 ≤ (2 : ℝ)⁻¹ ^ 1 :=
          pow_le_pow_of_le_one (by norm_num) (by norm_num) ha
      _ = 2⁻¹ := by norm_num

/-- Claim L8631: the paired first-one division budget. -/
theorem claim : statement :=
  ⟨partBudget_proof, partNoOne_proof, partEntrance_proof, partHeight_proof, partPower_proof,
    partSeed_proof⟩

end Collatz.L8631
