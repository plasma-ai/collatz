/-
Collatz/G1Tower/L3181_WeightedCarryCeiling/Statement.lean -- the
statement of claim L3181 (weighted carry ceiling).

Wiki claim: wiki/theory/g1_tower/L3181_weighted_carry_ceiling.
Statement field: For a positive shortcut-3x+1 orbit put y_t=x_t+1 and Y=y_0. Let
E_j count the even steps before the (j+1)st odd step, t_j=j+E_j,
E_(-1)=0, c_j=2^E_j-2^E_(j-1), and f(q)=sum c_j q^j. For
P=sum_(i=0)^n p_i q^i in Z[q], put B=[Pf]_(<=n), theta=2/3,
Lambda=3^n(YP(theta)+B(theta)), and
D=sum_(i=0)^n |p_i|2^i3^(n-i). If the states y_t for t<=t_n
are distinct, then |Lambda|<=D Y(t_n+1) and
2^(t_n+1)<=3^n Y(t_n+1). In particular a finite exact valuation
v_2(Lambda)=nu gives Y(t_n+1)>=2^nu/D. For fixed Y, cofinally
many nonzero certificates with nu-log_2 D-log_2(n+1) tending
to infinity are impossible. [map: positive shortcut 3x+1]

Rendering notes:

* The orbit is `x_t = collatzT^[t] x₀` for a positive integer `x₀`
  (`orbit`), `y_t = x_t + 1` is `y`, and `Y = y_0 = x₀ + 1`.
* "The (j+1)st odd step" is the time `oddTime x₀ j`, the `j`-th (from 0)
  element of the set of times with `x_t` odd (`Nat.nth`; that set is
  infinite for every positive `x₀`, so no junk value occurs). `E_j` is
  `evenCount x₀ j`, the number of even `x_t` with `t` before that time,
  and `t_j = j + E_j` is `stepTime x₀ j`, as the card defines it.
* `c_j = 2^E_j - 2^E_(j-1)` with `E_(-1) = 0` is `carry x₀ j` (an
  integer); `f` is the formal power series `carrySeries x₀` over `ℤ`.
* `P ∈ ℤ[q]` with `P = ∑_(i ≤ n) p_i q^i` is a polynomial `P : ℤ[X]`
  with `P.natDegree ≤ n`. `B = [Pf]_(≤n)` is `truncB`, the truncation of
  the product series to degrees `≤ n`; `theta = 2/3` is evaluated in
  `ℚ`, so `Lambda` (`lam`) is a rational number and `D` (`dnorm`) an
  integer.
* "The states `y_t` for `t ≤ t_n` are distinct" is injectivity of
  `y x₀` on `{t | t ≤ stepTime x₀ n}`.
* The first bound is read in `ℚ`, the second in `ℕ`. "A finite exact
  valuation `v_2(Lambda) = nu`" is `Lambda ≠ 0` with
  `padicValRat 2 Lambda = nu` (`nu : ℤ`), and the conclusion
  `Y(t_n+1) ≥ 2^nu / D` is read in `ℝ` with the integer power `2^nu`.
* "For fixed `Y`" is a fixed positive `x₀`. "Cofinally many nonzero
  certificates" is a strictly increasing sequence of degrees `n_k` with
  certificates `P_k` of degree `≤ n_k`, each satisfying the distinct-state
  hypothesis at `n_k` and `Lambda ≠ 0` ("nonzero" is that the valuation is
  finite). The margin `nu - log_2 D - log_2 (n+1)` is the real number
  `padicValRat 2 Lambda - logb 2 D - logb 2 (n+1)`, and "tending to
  infinity" is `Filter.Tendsto … atTop atTop` along the sequence; the
  claim is that no such sequence exists.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L3181

open Polynomial

/-- The shortcut orbit `x_t = T^t(x₀)`. -/
def orbit (x₀ t : ℕ) : ℕ := collatzT^[t] x₀

/-- `y_t = x_t + 1`. -/
def y (x₀ t : ℕ) : ℕ := orbit x₀ t + 1

/-- The time of the `(j+1)`st odd step, the `j`-th (from 0) time with
`x_t` odd. -/
noncomputable def oddTime (x₀ j : ℕ) : ℕ :=
  Nat.nth (fun t => Odd (orbit x₀ t)) j

/-- `E_j`: the number of even steps before the `(j+1)`st odd step. -/
noncomputable def evenCount (x₀ j : ℕ) : ℕ :=
  ((Finset.range (oddTime x₀ j)).filter (fun t => Even (orbit x₀ t))).card

/-- `t_j = j + E_j`. -/
noncomputable def stepTime (x₀ j : ℕ) : ℕ := j + evenCount x₀ j

/-- `c_j = 2^E_j - 2^E_(j-1)` with `E_(-1) = 0`. -/
noncomputable def carry (x₀ j : ℕ) : ℤ :=
  2 ^ evenCount x₀ j - (if j = 0 then 1 else 2 ^ evenCount x₀ (j - 1))

/-- `f(q) = ∑ c_j q^j`. -/
noncomputable def carrySeries (x₀ : ℕ) : PowerSeries ℤ := PowerSeries.mk (carry x₀)

/-- `B = [Pf]_(≤n)`. -/
noncomputable def truncB (x₀ n : ℕ) (P : ℤ[X]) : ℤ[X] :=
  PowerSeries.trunc (n + 1) ((P : PowerSeries ℤ) * carrySeries x₀)

/-- `Lambda = 3^n (Y P(theta) + B(theta))` with `theta = 2/3`, `Y = x₀ + 1`. -/
noncomputable def lam (x₀ n : ℕ) (P : ℤ[X]) : ℚ :=
  3 ^ n * (((x₀ + 1 : ℕ) : ℚ) * (P.map (Int.castRingHom ℚ)).eval (2 / 3) +
    ((truncB x₀ n P).map (Int.castRingHom ℚ)).eval (2 / 3))

/-- `D = ∑_(i ≤ n) |p_i| 2^i 3^(n-i)`. -/
def dnorm (n : ℕ) (P : ℤ[X]) : ℤ :=
  ∑ i ∈ Finset.range (n + 1), |P.coeff i| * 2 ^ i * 3 ^ (n - i)

/-- The full claim: the two bounds and the valuation consequence under
the distinct-state hypothesis, and the impossibility of a cofinal
sequence of certificates with unbounded margin. -/
def statement : Prop :=
  (∀ x₀ : ℕ, 0 < x₀ → ∀ (n : ℕ) (P : ℤ[X]), P.natDegree ≤ n →
    Set.InjOn (y x₀) (Set.Iic (stepTime x₀ n)) →
      |lam x₀ n P| ≤ (dnorm n P : ℚ) * ((x₀ : ℚ) + 1) * ((stepTime x₀ n : ℚ) + 1) ∧
      2 ^ (stepTime x₀ n + 1) ≤ 3 ^ n * (x₀ + 1) * (stepTime x₀ n + 1) ∧
      ∀ ν : ℤ, lam x₀ n P ≠ 0 → padicValRat 2 (lam x₀ n P) = ν →
        (2 : ℝ) ^ ν / (dnorm n P : ℝ) ≤ ((x₀ : ℝ) + 1) * ((stepTime x₀ n : ℝ) + 1)) ∧
  (∀ x₀ : ℕ, 0 < x₀ →
    ¬ ∃ n : ℕ → ℕ, StrictMono n ∧ ∃ P : ℕ → ℤ[X],
      (∀ k, (P k).natDegree ≤ n k) ∧
      (∀ k, Set.InjOn (y x₀) (Set.Iic (stepTime x₀ (n k))) ∧
        lam x₀ (n k) (P k) ≠ 0) ∧
      Filter.Tendsto
        (fun k => (padicValRat 2 (lam x₀ (n k) (P k)) : ℝ) -
          Real.logb 2 (dnorm (n k) (P k) : ℝ) - Real.logb 2 ((n k : ℝ) + 1))
        Filter.atTop Filter.atTop)

end Collatz.L3181
