/-
Collatz/G2Divergence/L9434_QuantitativePdRefinementBanks/Statement.lean -- the
statement of claim L9434 (quantitative actual-pd refinement banks).

Wiki claim: wiki/theory/g2_divergence/L9434_quantitative_pd_refinement_banks.
Statement field: Assume DIV/H2 for one positive shortcut Collatz integer orbit,
with shallow-pd depth bound V and z_0=x_0+1. Fix M>=1 and choose the
least h>=0 such that 3^h>=60(M+1)2^M. Put
J=(M+1)(80*3^h*z_0+8). Choose coprime p,q with
|log_3(2)-p/q|<1/q^2 and q>1200(J+V+1).
At every sufficiently late original pd endpoint T of depth at most V,
all four refinements h,...,h+3 exist on the relevant windows. The full
actual-pd bank with starts in (T-q,T] contains a clean subset on which
the joint aligned columns W^h,W^(h+1) have row rank M+1 over F_2;
the digit columns D^h=W^(h+1)-3W^h have rank at least M-1; and the
three digit layers D^h,D^(h+1),D^(h+2) have rank M+1. On that subset
every digit entry is at most six. No finite-deposit hypothesis is used.
The span is computable from M,z_0,V; the sufficiently late onset is
unspecified. No cheap lift or unbounded primitive surplus is asserted.

Rendering notes:

* The orbit and its normalization are L4361's (the shortcut map
  `collatzT` iterated from `x0 ≥ 1`): `x_t = L4361.orbit x0 t`,
  `z_t = L4361.z x0 t`, `O(t) = L4361.oddCount x0 t`,
  `w_t = (3^O(t) + E_t)/2^t = L4361.w x0 t`, `rho = log_3 2 =
  L4361.rho`, and `ell_t = floor(log_3 w_t) = L4361.a x0 t`, as in the
  card's proof. Then `theta_t = log_3 w_t - ell_t` (`theta`),
  `k_t = O(t) - ell_t` (`k`), `K_s = ceil(s rho)` (`L4367.Kc`),
  `R_t = z_t / w_t` (`Rt`), and `R` is its limit (`Rlim`, a
  `limUnder`; the proof shows that `R_t` converges).
* DIV is `x_t → ∞` (`Div`). H2 with depth bound `V`, original pd
  times and their depths are L4367's `H2`, `IsPd` and `dep`.
* "The least h ≥ 0 such that 3^h ≥ 60(M+1)2^M" is the hypothesis
  `IsLeast {h | 60(M+1)2^M ≤ 3^h} h`; `J` is `Jb`, with
  `z_0 = x_0 + 1 = L4361.z x0 0`. "Coprime p, q" is `IsCoprime p q`
  for an integer `p` and a natural `q`; the statement quantifies over
  every such admissible pair.
* Refinement `h'` is legal at time `t` (`Legal`) when
  `a_t = ell_t - h'` lies in `[0, O(t)]`; "all four refinements
  h, ..., h+3 exist on the relevant windows" is legality of `h + j`,
  `j ≤ 3`, at every time `t + s` with start `t ∈ (T-q, T]` and row
  `s ≤ M`.
* The quotient is `u_t^h' = floor(z_t / 3^(ell_t - h'))` (`uq`, an
  integer power of the real 3). The aligned window entry is
  `W_s^h'(t) = 3^(K_s - k_(t+s) + k_t) u_(t+s)^h'` (`Wc`), with the
  exponent read through `Int.toNat`: on a clean start it equals
  `K_s - a_s` with `a_s = ceil(s rho - theta_t)`, which is 0 or 1, so
  nothing is lost on the subset. The digit entry is
  `D_s^h'(t) = W_s^(h'+1)(t) - 3 W_s^h'(t)` (`Dc`).
* "Clean" is the proof's clean phase window: for every row `s ≤ M`
  the clock is the limiting one, `k_(t+s) - k_t = a_s` with
  `a_s = ceil(s rho - theta_t)` (`aS`), and at each of the four
  refinements `h + j`, `j ≤ 3`, the floor is the limiting one,
  `u_(t+s)^(h+j) = floor(n_s 3^j y)` with `n_s = 3^(a_s) 2^(M-s)`
  (`nS`) and `y = 3^h R 3^(theta_t) / 2^M` (`yPh`), since increasing
  the refinement by one replaces `y` by `3y`.
* The columns of a start `t` are the vectors of parities of its rows
  `s = 0, ..., M` in `F_2^(M+1)` (`colW`, `colD`). The row rank over
  `F_2` of a matrix whose columns form a set `X` is the dimension of
  the span of `X` (`rk`). The joint columns are those of `W^h` and
  `W^(h+1)` over the subset; the three digit layers are the columns of
  `D^h, D^(h+1), D^(h+2)` over the subset. "Every digit entry is at
  most six" is `D_s^(h+j)(t) ≤ 6` for the three digit layers.
* "The sufficiently late onset is unspecified" is `∃ T0`, with no
  bound on `T0`. "The span is computable from M, z_0, V"
  (`admissibleSpans`): the bound `1200(J+V+1)` is the explicit
  function `Jb` of `M`, `z_0` and `V`; the approximation condition is
  equivalent to the integer power test `3^(pq-1) < 2^(q^2) < 3^(pq+1)`;
  and admissible pairs exist above every bound, so a search over
  `(p, q)` terminates.
* "No finite-deposit hypothesis is used" is the absence of any
  hypothesis on `c_t`. "No cheap lift or unbounded primitive surplus is
  asserted" adds nothing to `statement`.
-/
import Mathlib
import Collatz.G2Divergence.L4367_CleanPdBankExtraction.Statement

namespace Collatz.L9434

open Filter Topology

/-- DIV: the orbit `x_t` tends to infinity. -/
def Div (x0 : ℕ) : Prop := Tendsto (L4361.orbit x0) atTop atTop

/-- The phase `theta_t = log_3 w_t - ell_t`. -/
noncomputable def theta (x0 t : ℕ) : ℝ := Real.logb 3 (L4361.w x0 t) - L4361.a x0 t

/-- The clock `k_t = O(t) - ell_t`. -/
noncomputable def k (x0 t : ℕ) : ℤ := L4361.oddCount x0 t - L4361.a x0 t

/-- `R_t = z_t / w_t`. -/
noncomputable def Rt (x0 t : ℕ) : ℝ := (L4361.z x0 t : ℝ) / L4361.w x0 t

/-- The limit `R` of `R_t`. -/
noncomputable def Rlim (x0 : ℕ) : ℝ := limUnder atTop (Rt x0)

/-- `J = (M+1)(80 * 3^h * z_0 + 8)`. -/
def Jb (x0 M h : ℕ) : ℕ := (M + 1) * (80 * 3 ^ h * L4361.z x0 0 + 8)

/-- Refinement `h'` is legal at `t`: `a_t = ell_t - h'` lies in `[0, O(t)]`. -/
def Legal (x0 h' t : ℕ) : Prop :=
  (h' : ℤ) ≤ L4361.a x0 t ∧ L4361.a x0 t - h' ≤ L4361.oddCount x0 t

/-- The quotient `u_t^h' = floor(z_t / 3^(ell_t - h'))`. -/
noncomputable def uq (x0 h' t : ℕ) : ℤ :=
  ⌊(L4361.z x0 t : ℝ) / (3 : ℝ) ^ (L4361.a x0 t - h')⌋

/-- The aligned window entry `W_s^h'(t) = 3^(K_s - k_(t+s) + k_t) u_(t+s)^h'`. -/
noncomputable def Wc (x0 h' t s : ℕ) : ℤ :=
  3 ^ (L4367.Kc s - k x0 (t + s) + k x0 t).toNat * uq x0 h' (t + s)

/-- The digit entry `D_s^h'(t) = W_s^(h'+1)(t) - 3 W_s^h'(t)`. -/
noncomputable def Dc (x0 h' t s : ℕ) : ℤ := Wc x0 (h' + 1) t s - 3 * Wc x0 h' t s

/-- The limiting clock `a_s = ceil(s rho - theta)`. -/
noncomputable def aS (θ : ℝ) (s : ℕ) : ℤ := ⌈(s : ℝ) * L4361.rho - θ⌉

/-- `n_s = 3^(a_s) 2^(M-s)`. -/
noncomputable def nS (M : ℕ) (θ : ℝ) (s : ℕ) : ℝ := (3 : ℝ) ^ aS θ s * 2 ^ (M - s)

/-- `y = 3^h R 3^theta / 2^M`. -/
noncomputable def yPh (x0 h M : ℕ) (θ : ℝ) : ℝ := 3 ^ h * Rlim x0 * (3 : ℝ) ^ θ / 2 ^ M

/-- A clean phase window at start `t`: clocks and the floors of the four
refinements `h, ..., h+3` equal their limiting formulas at `theta_t`. -/
def Clean (x0 h M t : ℕ) : Prop :=
  ∀ s : ℕ, s ≤ M → k x0 (t + s) - k x0 t = aS (theta x0 t) s ∧
    ∀ j : ℕ, j ≤ 3 →
      uq x0 (h + j) (t + s) = ⌊nS M (theta x0 t) s * (3 ^ j * yPh x0 h M (theta x0 t))⌋

/-- The parity column of `W^h'` at start `t`, rows `s = 0, ..., M`. -/
noncomputable def colW (x0 h' M t : ℕ) : Fin (M + 1) → ZMod 2 :=
  fun s => (Wc x0 h' t s : ZMod 2)

/-- The parity column of `D^h'` at start `t`, rows `s = 0, ..., M`. -/
noncomputable def colD (x0 h' M t : ℕ) : Fin (M + 1) → ZMod 2 :=
  fun s => (Dc x0 h' t s : ZMod 2)

/-- The row rank over `F_2` of a matrix with column set `X`. -/
noncomputable def rk (M : ℕ) (X : Set (Fin (M + 1) → ZMod 2)) : ℕ :=
  Module.finrank (ZMod 2) (Submodule.span (ZMod 2) X)

/-- "The span is computable": the approximation condition is the integer
power test `3^(pq-1) < 2^(q^2) < 3^(pq+1)`, and admissible pairs exist above
every bound. -/
def admissibleSpans : Prop :=
  (∀ (p : ℤ) (q : ℕ), 0 < q →
    (|L4361.rho - (p : ℝ) / q| < 1 / (q : ℝ) ^ 2 ↔
      (3 : ℝ) ^ (p * q - 1) < 2 ^ (q ^ 2) ∧ (2 : ℝ) ^ (q ^ 2) < 3 ^ (p * q + 1))) ∧
  ∀ N : ℕ, ∃ (p : ℤ) (q : ℕ), IsCoprime p q ∧
    |L4361.rho - (p : ℝ) / q| < 1 / (q : ℝ) ^ 2 ∧ N < q

/-- The banks: under DIV and H2, at every sufficiently late shallow pd
endpoint the four refinements exist on the windows, and the pd starts in
`(T-q, T]` contain a clean subset with the three ranks and digit entries at
most six. -/
def banks : Prop :=
  ∀ x0 : ℕ, 1 ≤ x0 → Div x0 → ∀ V : ℕ, L4367.H2 x0 V →
  ∀ M : ℕ, 1 ≤ M → ∀ h : ℕ, IsLeast {h : ℕ | 60 * (M + 1) * 2 ^ M ≤ 3 ^ h} h →
  ∀ (p : ℤ) (q : ℕ), IsCoprime p q → |L4361.rho - (p : ℝ) / q| < 1 / (q : ℝ) ^ 2 →
    1200 * (Jb x0 M h + V + 1) < q →
  ∃ T0 : ℕ, ∀ T : ℕ, T0 ≤ T → L4367.IsPd x0 T → L4367.dep x0 T ≤ V →
    (∀ t : ℕ, T < t + q → t ≤ T → ∀ s : ℕ, s ≤ M → ∀ j : ℕ, j ≤ 3 →
      Legal x0 (h + j) (t + s)) ∧
    ∃ S : Finset ℕ, (∀ t ∈ S, T < t + q ∧ t ≤ T ∧ L4367.IsPd x0 t ∧ Clean x0 h M t) ∧
      rk M ({v | ∃ t ∈ S, v = colW x0 h M t} ∪ {v | ∃ t ∈ S, v = colW x0 (h + 1) M t}) =
        M + 1 ∧
      M - 1 ≤ rk M {v | ∃ t ∈ S, v = colD x0 h M t} ∧
      rk M {v | ∃ t ∈ S, ∃ j : ℕ, j ≤ 2 ∧ v = colD x0 (h + j) M t} = M + 1 ∧
      ∀ t ∈ S, ∀ j : ℕ, j ≤ 2 → ∀ s : ℕ, s ≤ M → Dc x0 (h + j) t s ≤ 6

/-- The full claim: computable admissible spans and the quantitative banks. -/
def statement : Prop := admissibleSpans ∧ banks

end Collatz.L9434
