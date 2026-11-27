/-
Collatz/G2Divergence/L4394_FixedRefinementPdCompletion/Statement.lean -- the
statement of claim L4394 (fixed-refinement completion on original pd returns).

Wiki claim: wiki/theory/g2_divergence/L4394_fixed_refinement_pd_completion.
Statement field: Suppose one positive shortcut Collatz orbit diverges and has cofinal
original pd times of bounded depth (H2). Write z_t=x_t+1 and
2^t z_t=3^O(t) z_0+E_t. Set ell_t=floor(log_3 w_t),
w_t=(3^O(t)+E_t)/2^t, k_t=O(t)-ell_t and K_s=ceil(s log_3 2).
There is a fixed integer h>=0 such that, for every m>=0 and every
onset, a finite bank of later original pd times t_i<=T admits integer
coefficients gamma_i of sum zero and l1 norm at most
36(m+1)2^m+2. All levels ell_(t_i+s)-h are nonnegative for
0<=s<=m+1. With u_t=floor(z_t/3^(ell_t-h)) and
N_s=sum_i gamma_i 3^(K_s-k_(t_i+s)+k_(t_i))u_(t_i+s), one has
N_s=3^(K_s+1)2^(m-s) for 0<=s<=m and N_(m+1)=0.
Thus the first m innovations vanish, the next is odd and N_0=3*2^m.
The complete original prefix pair satisfies A z_0+B=3*2^(T+m),
A odd and gcd(A,B)=3. Its primitive pair has evaluation 2^(T+m)
and height at most (4*3^h/3)2^T[36(m+1)2^m+2]. The support has
at most 4(m+1)+2 starts and can be embedded in the full intervening
original-pd mask by zero coefficients. No finite-deposit assumption,
occurrence rate, unbounded primitive surplus or conclusion L528 follows.

Rendering notes:

* The orbit is the shortcut map `collatzT` iterated from a positive
  integer `x0 ≥ 1`: `x_t = orbit x0 t`, `z_t = z x0 t`, the parity bit
  `epsilon_t = x_t mod 2` (`eps`) and `O(t) = sum_(j<t) epsilon_j`
  (`oddCount`). `E_t` is `deposit x0 t`, defined in ℤ by the displayed
  identity `E_t = 2^t z_t - 3^O(t) z_0`; `w_t`, `ell_t`, `k_t` and
  `K_s` are the real and integer quantities of the statement (`logb 3`
  is `log_3`, `⌊·⌋` and `⌈·⌉` are `Int.floor` and `Int.ceil`).
* "Diverges" (`Diverges`) is `x_t → ∞` in the filter sense, the
  corpus's divergence notion (claim L529's `DivergentOrbit`).
* Original pd times and depths are those of the target L528 (in the
  score form of L4367): the depth is `d_t = v_2(x_t + 1)` (`dep`), the
  score is `B_t = 3 d_t - 2 t` (`score`), and `t` is pd (`IsPd`) when
  `B_t ≥ B_u` for every `u ≥ t`, which is L527's condition that the
  maximum defining `D3(x_t)` is attained at its first term. H2 with a
  bound `V` (`H2 x0 V`) is: for every `N` some pd time `t ≥ N` has
  `d_t ≤ V`; the hypothesis is that such a `V` exists.
* `u_t = floor(z_t/3^(ell_t-h))` (`uq`), the aligned values `N_s`
  (`Nrow`) and the pair entries are real expressions with integer
  powers of the real 3 (`zpow`), so no exponent sign is presupposed.
  The innovation of row `s` (`innov`) is the residual of the aligned
  transport under the common clock `K`:
  `delta_s = 2 N_(s+1) - 3^(K_(s+1)-K_s) N_s`. "The next is odd" is
  that `delta_m` is an odd integer.
* "Every onset" is a natural `N`, and "later" is `N ≤ t_i`. The bank is
  a finite set `S` of original pd times, its last time `T` belongs to
  it, and the coefficients are a function `gamma : ℕ → ℤ` that vanishes
  off `S`; the l1 norm is `sum_(t in S) |gamma_t|`. The support bound is
  `S.card ≤ 4(m+1)+2`, which bounds the support of `gamma` too.
* The complete original prefix pair is the proof's
  `A = sum_t gamma_t 2^(T-t) 3^(h+k_t)` (`Apair`) and
  `B = sum_t gamma_t 2^(T-t) (E_t - 2^t r_t)/3^(ell_t-h)` (`Bpair`),
  with the literal residue `r_t = z_t mod 3^(ell_t-h)` (`resid`; the
  natural exponent is `(ell_t - h).toNat`, which is `ell_t - h` at every
  bank time, where the levels are asserted nonnegative). That the pair is
  integral is asserted: integers `A`, `B` equal these real sums. The
  primitive pair is `(a, b) = (A/3, B/3)`, written `A = 3a`, `B = 3b`,
  with `gcd(a, b) = 1`; its evaluation is `a z_0 + b` and its height is
  `|a| + |b|`.
* "Embedded in the full intervening original-pd mask by zero
  coefficients": for every lower end `a` at most every bank time (in
  particular the first one), the mask `pdMask x0 a T` of all pd times in
  `[a, T]` contains the bank, and the aligned values and the pair
  computed over the mask with the same `gamma` (zero off the bank) agree
  with those computed over the bank.
* "No finite-deposit assumption, occurrence rate, unbounded primitive
  surplus or conclusion L528 follows" adds nothing to `statement`.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L4394

open Filter Topology

/-- The shortcut orbit `x_t = T^t(x_0)`. -/
def orbit (x0 t : ℕ) : ℕ := collatzT^[t] x0

/-- `z_t = x_t + 1`. -/
def z (x0 t : ℕ) : ℕ := orbit x0 t + 1

/-- The parity bit `epsilon_t = x_t mod 2`. -/
def eps (x0 t : ℕ) : ℕ := orbit x0 t % 2

/-- `O(t) = sum_(j<t) epsilon_j`. -/
def oddCount (x0 t : ℕ) : ℕ := ∑ j ∈ Finset.range t, eps x0 j

/-- The deposit `E_t`, from `2^t z_t = 3^O(t) z_0 + E_t`. -/
def deposit (x0 t : ℕ) : ℤ := 2 ^ t * (z x0 t : ℤ) - 3 ^ oddCount x0 t * (z x0 0 : ℤ)

/-- The weight `w_t = (3^O(t) + E_t) / 2^t`. -/
noncomputable def w (x0 t : ℕ) : ℝ := ((3 : ℝ) ^ oddCount x0 t + deposit x0 t) / 2 ^ t

/-- The level `ell_t = floor(log_3 w_t)`. -/
noncomputable def ell (x0 t : ℕ) : ℤ := ⌊Real.logb 3 (w x0 t)⌋

/-- The modified count `k_t = O(t) - ell_t`. -/
noncomputable def k (x0 t : ℕ) : ℤ := oddCount x0 t - ell x0 t

/-- `rho = log_3 2`. -/
noncomputable def rho : ℝ := Real.logb 3 2

/-- The clock `K_s = ceil(s log_3 2)`. -/
noncomputable def Kc (s : ℕ) : ℤ := ⌈(s : ℝ) * rho⌉

/-- The depth `d_t = v_2(x_t + 1)`. -/
def dep (x0 t : ℕ) : ℕ := padicValNat 2 (z x0 t)

/-- The score `B_t = 3 d_t - 2 t`. -/
def score (x0 t : ℕ) : ℤ := 3 * (dep x0 t : ℤ) - 2 * (t : ℤ)

/-- `t` is an original pd time: `B_t` is a suffix maximum. -/
def IsPd (x0 t : ℕ) : Prop := ∀ u : ℕ, t ≤ u → score x0 u ≤ score x0 t

/-- H2 with the bound `V`: pd times of depth at most `V` are cofinal. -/
def H2 (x0 V : ℕ) : Prop := ∀ N : ℕ, ∃ t : ℕ, N ≤ t ∧ IsPd x0 t ∧ dep x0 t ≤ V

/-- The orbit diverges: `x_t → ∞`. -/
def Diverges (x0 : ℕ) : Prop := Tendsto (fun t => orbit x0 t) atTop atTop

/-- The quotient `u_t = floor(z_t / 3^(ell_t - h))` at refinement `h`. -/
noncomputable def uq (x0 h t : ℕ) : ℤ := ⌊(z x0 t : ℝ) / (3 : ℝ) ^ (ell x0 t - h)⌋

/-- The aligned value `N_s = sum_i gamma_i 3^(K_s - k_(t_i+s) + k_(t_i)) u_(t_i+s)`. -/
noncomputable def Nrow (x0 h : ℕ) (S : Finset ℕ) (γ : ℕ → ℤ) (s : ℕ) : ℝ :=
  ∑ t ∈ S, (γ t : ℝ) * (3 : ℝ) ^ (Kc s - k x0 (t + s) + k x0 t) * uq x0 h (t + s)

/-- The innovation `delta_s = 2 N_(s+1) - 3^(K_(s+1) - K_s) N_s`. -/
noncomputable def innov (x0 h : ℕ) (S : Finset ℕ) (γ : ℕ → ℤ) (s : ℕ) : ℝ :=
  2 * Nrow x0 h S γ (s + 1) - (3 : ℝ) ^ (Kc (s + 1) - Kc s) * Nrow x0 h S γ s

/-- The literal residue `r_t = z_t mod 3^(ell_t - h)`. -/
noncomputable def resid (x0 h t : ℕ) : ℤ := (z x0 t : ℤ) % 3 ^ (ell x0 t - h).toNat

/-- The source entry `A = sum_t gamma_t 2^(T-t) 3^(h+k_t)` of the complete pair. -/
noncomputable def Apair (x0 h : ℕ) (S : Finset ℕ) (γ : ℕ → ℤ) (T : ℕ) : ℝ :=
  ∑ t ∈ S, (γ t : ℝ) * 2 ^ (T - t) * (3 : ℝ) ^ ((h : ℤ) + k x0 t)

/-- The constant entry `B = sum_t gamma_t 2^(T-t) (E_t - 2^t r_t)/3^(ell_t-h)`. -/
noncomputable def Bpair (x0 h : ℕ) (S : Finset ℕ) (γ : ℕ → ℤ) (T : ℕ) : ℝ :=
  ∑ t ∈ S, (γ t : ℝ) * 2 ^ (T - t) *
    (((deposit x0 t : ℝ) - 2 ^ t * resid x0 h t) / (3 : ℝ) ^ (ell x0 t - h))

open Classical in
/-- The full original-pd mask: all pd times in `[a, T]`. -/
noncomputable def pdMask (x0 a T : ℕ) : Finset ℕ := (Finset.Icc a T).filter (IsPd x0)

/-- The full claim: on a divergent positive H2 orbit one refinement `h`
serves every order `m` and onset `N` with a bank of later pd times whose
coefficients have sum zero, the stated l1 norm and nonnegative levels,
whose aligned values are `3^(K_s+1) 2^(m-s)` through `m` and vanish at
`m+1` (so the innovations vanish before `m`, the `m`-th is odd and
`N_0 = 3 * 2^m`), whose complete pair is integral with evaluation
`3 * 2^(T+m)`, odd source and content three, whose primitive pair has
evaluation `2^(T+m)` and the stated height, with at most `4(m+1)+2`
starts embedded in the full pd mask by zero coefficients. -/
def statement : Prop :=
  ∀ x0 : ℕ, 1 ≤ x0 → Diverges x0 → (∃ V : ℕ, H2 x0 V) →
    ∃ h : ℕ, ∀ m N : ℕ, ∃ (S : Finset ℕ) (T : ℕ) (γ : ℕ → ℤ),
      T ∈ S ∧ (∀ t ∈ S, N ≤ t ∧ t ≤ T ∧ IsPd x0 t) ∧ (∀ t, t ∉ S → γ t = 0) ∧
      ∑ t ∈ S, γ t = 0 ∧
      ∑ t ∈ S, |γ t| ≤ 36 * (m + 1) * 2 ^ m + 2 ∧
      (∀ t ∈ S, ∀ s ≤ m + 1, (h : ℤ) ≤ ell x0 (t + s)) ∧
      (∀ s ≤ m, Nrow x0 h S γ s = (3 : ℝ) ^ (Kc s + 1) * 2 ^ (m - s)) ∧
      Nrow x0 h S γ (m + 1) = 0 ∧
      (∀ s < m, innov x0 h S γ s = 0) ∧
      (∃ n : ℤ, Odd n ∧ innov x0 h S γ m = n) ∧
      Nrow x0 h S γ 0 = 3 * 2 ^ m ∧
      (∃ A B : ℤ, (A : ℝ) = Apair x0 h S γ T ∧ (B : ℝ) = Bpair x0 h S γ T ∧
        A * (z x0 0 : ℤ) + B = 3 * 2 ^ (T + m) ∧ Odd A ∧ Int.gcd A B = 3 ∧
        ∃ a b : ℤ, A = 3 * a ∧ B = 3 * b ∧ Int.gcd a b = 1 ∧
          a * (z x0 0 : ℤ) + b = 2 ^ (T + m) ∧
          ((|a| + |b| : ℤ) : ℝ) ≤ 4 * 3 ^ h / 3 * 2 ^ T * (36 * (m + 1) * 2 ^ m + 2)) ∧
      S.card ≤ 4 * (m + 1) + 2 ∧
      (∀ a : ℕ, (∀ t ∈ S, a ≤ t) → S ⊆ pdMask x0 a T ∧
        (∀ s : ℕ, Nrow x0 h (pdMask x0 a T) γ s = Nrow x0 h S γ s) ∧
        Apair x0 h (pdMask x0 a T) γ T = Apair x0 h S γ T ∧
        Bpair x0 h (pdMask x0 a T) γ T = Bpair x0 h S γ T)

end Collatz.L4394
