/-
Collatz/G2Divergence/L798_ComplementSpliceModularSelection/Statement.lean -- the
statement of claim L798 (complement-splice modular selection).

Wiki claim: wiki/theory/g2_divergence/L798_complement_splice_modular_selection.
Statement field: Put b = 1^1 0 1^2 0 1^3 0 ... and start a binary word with
W_0 = b[0:64]. At stage m let P_m be the length already written,
L_m = ceil(P_m/2) + 1, and append C_m, the complement of the last
L_m letters already written. Append W_m, the next 2P_m unused
letters of b after those used by the earlier W blocks. In W_m one
may either make no change or flip the middle letter (the earlier
middle letter when the length is even) of the first complete 1-run
of length at least 21 wholly contained in its first P_m letters;
if no such run exists, make no change. Later C blocks copy the
actual letters, including any flip. Let AC be the set of infinite
words obtained by these choices. This construction is well-defined;
every copied tail lies wholly in the preceding W block. For
xi in AC put a_j = (-1)^(xi_j), F(X) = sum_{j>=0} a_j X^j,
r_m = floor(P_m/2), and Q_m(X) = 1 + X^(L_m). Then r_m tends to
infinity, deg Q_m <= 2r_m, ||Q_m||_infinity = 1, Q_m(1) = 2, and
[Q_m F]_j = 0 for every 2r_m+1 <= j <= 3r_m. Thus Q_m belongs to
the integer kernel Lambda_(r_m) of M_(r_m)[j,k] = a_(j-k),
j = 2r_m+1,...,3r_m and k = 0,...,2r_m, and its coordinate sum
is nonzero modulo both 5 and 23. AC is uncountable and all its
words are aperiodic. For d_(2j) = 2+xi_j, d_(2j+1) = 3-xi_j,
N_t = sum_{i<t}(d_i+1), and D_t = sum_{i<t}d_i, the collision
excess sup{N_(t+M)-D_t log_2(3): 0<=s<t, M>=1,
d[s:s+M]=d[t:t+M]} is finite. Both symbols of xi have positive
upper density, and xi has no occurrence of b[0:55] starting at
position 64 or later. Consequently its germ is outside the QP
and TW classes of the steady-drift return lead. No xi in AC is
eventually a shift of Thue-Morse, paperfolding, or their complements.

Rendering notes:

* Words are `ℕ → ℕ` with values in `{0,1}`; the complement of a letter `x` is
  `1 - x`.
* Stages are indexed from `0`: `stage c m` is the card's stage `m + 1`, so the
  card's `P_(m+1)` is `(stage c m).P`; the card's `W_0` is the initial block of
  `stage c 0`.
* `c m = true` means "flip" at the stage that follows `stage c m`; if no
  eligible run exists nothing changes whatever `c m` is.
* A "complete 1-run" is a maximal run of ones of `b` (the n-th one is `1^n`),
  starting at `runStart n`.
* The QP and TW classes are taken from the placement definitions of the
  steady-drift return lead: QP is "eventually the zero set or the one set of
  the source is a quadratic progression" (`InQP`), and TW is "occurrences of
  the prefix `d*[0:J_n]` of `d* = 2 + mu(b)` with `H_n - rho_s` unbounded
  above" (`InTW`). "Thue-Morse" and "paperfolding" are the standard (regular
  paperfolding) sequences `thueMorse` and `paperfolding`.
-/
import Mathlib

open Filter Polynomial

namespace Collatz.L798

/-! ### The base word `b = 1^1 0 1^2 0 1^3 0 ...` -/

/-- Start of the `n`-th run `1^n` of `b` (`n ≥ 1`): the total length of the earlier blocks
`1^k 0`, `k = 1, …, n-1`. -/
def runStart (n : ℕ) : ℕ := ∑ k ∈ Finset.range (n - 1), (k + 2)

open scoped Classical in
/-- The base word `b = 1^1 0 1^2 0 1^3 0 ...`: the zeros sit right after each run. -/
noncomputable def b (i : ℕ) : ℕ := if ∃ n, 1 ≤ n ∧ i = runStart n + n then 0 else 1

/-! ### The splice construction -/

/-- The state after some stages: `P` letters written, `cur` letters of `b` used by the `W`
blocks, `wLen` the length of the last `W` block, `w` the letters (meaningful below `P`). -/
structure Stage where
  P : ℕ
  cur : ℕ
  wLen : ℕ
  w : ℕ → ℕ

/-- `L = ceil(P/2) + 1`, the length of the copied tail. -/
def copyLen (P : ℕ) : ℕ := (P + 1) / 2 + 1

/-- `u` is the position in `b` of the middle letter (the earlier one if the length is even) of
the first complete 1-run of length at least 21 wholly contained in the first `P` letters
`b[cur : cur + P]` of the new `W` block. -/
def FlipPos (cur P u : ℕ) : Prop :=
  ∃ n, 21 ≤ n ∧ cur ≤ runStart n ∧ runStart n + n ≤ cur + P ∧
    (∀ n', 21 ≤ n' → cur ≤ runStart n' → runStart n' + n' ≤ cur + P → n ≤ n') ∧
    u = runStart n + (n - 1) / 2

open scoped Classical in
/-- One stage: append `C` (the complement of the last `L` letters), then `W` (the next `2P`
unused letters of `b`, with the middle letter of the first eligible run flipped iff `flip`). -/
noncomputable def step (flip : Bool) (s : Stage) : Stage where
  P := 3 * s.P + copyLen s.P
  cur := s.cur + 2 * s.P
  wLen := 2 * s.P
  w := fun i =>
    if i < s.P then s.w i
    else if i < s.P + copyLen s.P then 1 - s.w (i - copyLen s.P)
    else
      if flip = true ∧ FlipPos s.cur s.P (s.cur + (i - (s.P + copyLen s.P)))
      then 1 - b (s.cur + (i - (s.P + copyLen s.P)))
      else b (s.cur + (i - (s.P + copyLen s.P)))

/-- The initial state: `W_0 = b[0:64]` written. -/
noncomputable def initStage : Stage := ⟨64, 64, 64, b⟩

/-- The states along the choice sequence `c`. -/
noncomputable def stage (c : ℕ → Bool) : ℕ → Stage
  | 0 => initStage
  | m + 1 => step (c m) (stage c m)

/-- `ξ` is the infinite word produced by the choice sequence `c`. -/
def IsWord (c : ℕ → Bool) (ξ : ℕ → ℕ) : Prop :=
  ∀ m i, i < (stage c m).P → ξ i = (stage c m).w i

/-- The class AC. -/
def AC : Set (ℕ → ℕ) := {ξ | ∃ c, IsWord c ξ}

/-! ### The modular witnesses -/

/-- `Q_L(X) = 1 + X^L`. -/
noncomputable def Qpoly (L : ℕ) : ℤ[X] := 1 + X ^ L

/-- `M_r[j,k] = a_(j-k)`, rows `j = 2r+1, …, 3r`, columns `k = 0, …, 2r`. -/
def kernelMatrix (a : ℕ → ℤ) (r : ℕ) : Matrix (Fin r) (Fin (2 * r + 1)) ℤ :=
  Matrix.of fun j k => a (2 * r + 1 + (j : ℕ) - (k : ℕ))

/-- The integer kernel `Λ_r` of `M_r`. -/
def kernelLattice (a : ℕ → ℤ) (r : ℕ) : Submodule ℤ (Fin (2 * r + 1) → ℤ) :=
  LinearMap.ker (Matrix.mulVecLin (kernelMatrix a r))

/-- The modular witness `Q = 1 + X^(L)` at a stage with `P` letters written, for the word `ξ`. -/
def ModularWitness (ξ : ℕ → ℕ) (P : ℕ) : Prop :=
  (Qpoly (copyLen P)).natDegree ≤ 2 * (P / 2) ∧
  (Qpoly (copyLen P)).support.sup (fun j => ((Qpoly (copyLen P)).coeff j).natAbs) = 1 ∧
  (Qpoly (copyLen P)).eval 1 = 2 ∧
  (∀ j, 2 * (P / 2) + 1 ≤ j → j ≤ 3 * (P / 2) →
    PowerSeries.coeff j ((Qpoly (copyLen P) : PowerSeries ℤ) *
      PowerSeries.mk (fun j => (-1 : ℤ) ^ ξ j)) = 0) ∧
  ((fun k : Fin (2 * (P / 2) + 1) => (Qpoly (copyLen P)).coeff k) ∈
    kernelLattice (fun j => (-1 : ℤ) ^ ξ j) (P / 2)) ∧
  ¬ ((5 : ℤ) ∣ ∑ k : Fin (2 * (P / 2) + 1), (Qpoly (copyLen P)).coeff k) ∧
  ¬ ((23 : ℤ) ∣ ∑ k : Fin (2 * (P / 2) + 1), (Qpoly (copyLen P)).coeff k)

/-! ### Depth germs, collisions, and the classes QP and TW -/

/-- `d_(2j) = 2 + ξ_j`, `d_(2j+1) = 3 - ξ_j`. -/
def depthGerm (ξ : ℕ → ℕ) : ℕ → ℕ := fun i => if i % 2 = 0 then 2 + ξ (i / 2) else 3 - ξ (i / 2)

/-- `N_t = ∑_{i<t} (d_i + 1)`. -/
def Nsum (d : ℕ → ℕ) (t : ℕ) : ℕ := ∑ i ∈ Finset.range t, (d i + 1)

/-- `D_t = ∑_{i<t} d_i`. -/
def Dsum (d : ℕ → ℕ) (t : ℕ) : ℕ := ∑ i ∈ Finset.range t, d i

/-- The collision excess of `d` is finite. -/
def FiniteCollisionExcess (d : ℕ → ℕ) : Prop :=
  BddAbove {y : ℝ | ∃ s t M : ℕ, s < t ∧ 1 ≤ M ∧ (∀ i < M, d (s + i) = d (t + i)) ∧
    y = (Nsum d (t + M) : ℝ) - (Dsum d t : ℝ) * Real.logb 2 3}

/-- Positive upper density of the symbol `e` in `ξ`. -/
def PosUpperDensity (ξ : ℕ → ℕ) (e : ℕ) : Prop :=
  ∃ δ : ℝ, 0 < δ ∧ ∀ N, ∃ n, N ≤ n ∧ δ * n ≤ (((Finset.range n).filter (fun i => ξ i = e)).card : ℝ)

/-- The QP class: `d = 2 + μ(ξ)` where, outside a finite set of indices, the zero set of `ξ` (or
its one set) equals `{m·C(k,2) + a·k + b : k ≥ k₀}`, `m ≥ 1`. -/
def InQP (d : ℕ → ℕ) : Prop :=
  ∃ ξ : ℕ → ℕ, d = depthGerm ξ ∧ ∃ e : ℕ, e ≤ 1 ∧ ∃ (m : ℕ) (a bb : ℤ) (k₀ : ℕ), 1 ≤ m ∧
    {i : ℕ | ¬ ((ξ i = e) ↔ ∃ k : ℕ, k₀ ≤ k ∧ (i : ℤ) = m * (k.choose 2 : ℤ) + a * k + bb)}.Finite

/-- `J_n = 3n² + 9n + 4`. -/
def Jn (n : ℕ) : ℕ := 3 * n ^ 2 + 9 * n + 4

/-- `H_n = V_n - D_n log₂ 243` with `V_n = 7 J_n / 2`, `D_n = n² + 2n`. -/
noncomputable def Hn (n : ℕ) : ℝ :=
  7 * (Jn n : ℝ) / 2 - ((n : ℝ) ^ 2 + 2 * n) * Real.logb 2 243

/-- The prefix drift `ρ_s = log₂(3^(D_s) / 2^(N_s)) = D_s log₂ 3 - N_s`. -/
noncomputable def drift (d : ℕ → ℕ) (s : ℕ) : ℝ :=
  (Dsum d s : ℝ) * Real.logb 2 3 - (Nsum d s : ℝ)

/-- The TW class: `d[s : s + J_n] = d*[0 : J_n]` with `d* = 2 + μ(b)`, for occurrences with
`H_n - ρ_s` unbounded above. -/
def InTW (d : ℕ → ℕ) : Prop :=
  ∀ B : ℝ, ∃ n s : ℕ, 1 ≤ n ∧ (∀ i < Jn n, d (s + i) = depthGerm b i) ∧ B ≤ Hn n - drift d s

/-- Thue-Morse: parity of the binary digit sum. -/
def thueMorse (n : ℕ) : ℕ := (Nat.digits 2 n).sum % 2

/-- The regular paperfolding sequence (`f(n+1)` with `f(2^k (4j+1)) = 1`, `f(2^k (4j+3)) = 0`). -/
def paperfolding (n : ℕ) : ℕ :=
  if (n + 1) / 2 ^ padicValNat 2 (n + 1) % 4 = 1 then 1 else 0

/-- `x` and `y` have shifts of tails that agree. -/
def EventuallyShift (x y : ℕ → ℕ) : Prop := ∃ s t N : ℕ, ∀ i, N ≤ i → x (i + s) = y (i + t)

/-! ### The claim -/

/-- **L798.** The construction is well defined, the modular witnesses exist at every stage,
AC is uncountable with aperiodic words, and every word of AC satisfies the placement
consequences. -/
def statement : Prop :=
  -- the construction is well defined: every copied tail lies wholly in the preceding `W` block
  (∀ c m, copyLen (stage c m).P ≤ (stage c m).wLen) ∧
  -- the modular witnesses
  (∀ c ξ, IsWord c ξ →
    Filter.Tendsto (fun m => (stage c m).P / 2) Filter.atTop Filter.atTop ∧
    ∀ m, ModularWitness ξ (stage c m).P) ∧
  -- AC is uncountable and its words are aperiodic
  ¬ AC.Countable ∧
  (∀ ξ ∈ AC, ¬ ∃ p N : ℕ, 0 < p ∧ ∀ i, N ≤ i → ξ (i + p) = ξ i) ∧
  -- placement
  (∀ ξ ∈ AC,
    FiniteCollisionExcess (depthGerm ξ) ∧
    PosUpperDensity ξ 0 ∧ PosUpperDensity ξ 1 ∧
    (∀ p, 64 ≤ p → ∃ i, i < 55 ∧ ξ (p + i) ≠ b i) ∧
    ¬ InQP (depthGerm ξ) ∧ ¬ InTW (depthGerm ξ) ∧
    ¬ EventuallyShift ξ thueMorse ∧ ¬ EventuallyShift ξ (fun i => 1 - thueMorse i) ∧
    ¬ EventuallyShift ξ paperfolding ∧ ¬ EventuallyShift ξ (fun i => 1 - paperfolding i))

end Collatz.L798
