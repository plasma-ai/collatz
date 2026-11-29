/-
Collatz/G1Tower/L3679_MixedGridLocalMultiplicity/Statement.lean -- the
statement of claim L3679 (mixed grid local multiplicity).

Wiki claim: wiki/theory/g1_tower/L3679_mixed_grid_local_multiplicity.
Statement field: Let R be the valuation ring of a finite unramified extension of Q_p for
an odd prime p, with v(p)=1. Let q,z_0,z_1 be units, q not a root of unity, h>=1
and m>=0 integers. Put H(v)=product_{s=0,1;k=m+1,...,m+h}(v-q^k/z_s), T_q(v^i)=q^(i(i+1)/2)x^i,
P=T_q H, and J=(P(q^j):j>=0). If L is the residue order of q, t0=v(q^L-1), epsilon=(-1)^(L+1),
and s_s=v(z_s^L-epsilon), then v(J)=0 when L>2h, and otherwise v(J)<=2ceil(h/L)(min(t0/2,s_0)+min(t0/2,s_1))+v((2h)!).
Infinite s_s is permitted. The proof preserves both the weighted Gauss norm and
its last attaining Taylor degree.

Rendering notes:

* "A finite unramified extension of Q_p" is a type `K` with a norm
  (`NormedField K`, `NormedAlgebra ℚ_[p] K`, `IsUltrametricDist K`) that is
  finite-dimensional over `ℚ_[p]` and unramified: every nonzero element has
  norm in `p ^ ℤ` (ramification index one). The norm is the extension of
  the `p`-adic absolute value, so `v(p) = 1` where `v(x) = -log_p ‖x‖`
  (`val`, with `v(0) = ⊤`). "Units of R" are the elements of norm one.
* `v(J)` is the infimum, in `EReal`, of the valuations of the generators
  `P(q^j)`, `j ≥ 0`: the valuation of the ideal they generate in `R`
  (`valJ`). `P` has coefficients in `R`, so `J ⊆ R`.
* `T_q` is the `K`-linear operator on `K[X]` sending `X^i` to
  `q^(i(i+1)/2) X^i` (`Tq`); `H` is `Hpoly` with `z : Fin 2 → K`,
  `z 0 = z_0`, `z 1 = z_1`, and `k` ranging over `m+1, …, m+h`.
* "`q` not a root of unity" is `q ^ n ≠ 1` for all `n ≥ 1`. "`L` is the
  residue order of `q`" is `IsLeast {n | 0 < n ∧ ‖q ^ n - 1‖ < 1} L`: the
  least `n ≥ 1` with `q ^ n ≡ 1` modulo the maximal ideal.
* `t0 = v(q^L - 1)` is `-Real.logb p ‖q ^ L - 1‖` (finite since `q` is not a
  root of unity), `epsilon = (-1)^(L+1)`. `min(t0/2, s_s)` with `s_s =
  v(z_s^L - epsilon)` possibly infinite is `truncVal p (t0/2) (z_s^L -
  epsilon)`: it equals `t0/2` when `z_s^L = epsilon` and
  `min(t0/2, s_s)` otherwise.
* `v((2h)!)` is `padicValNat p (2h)!`; `ceil(h/L)` is `⌈(h:ℝ)/L⌉₊`.
* "otherwise" is `L ≤ 2h`; `v(J) = 0` and `v(J) ≤ bound` are statements
  in `EReal`.
-/
import Mathlib

namespace Collatz.L3679

open Polynomial

open Classical in
/-- The valuation `v(x) = -log_p ‖x‖` of the normalization `v(p) = 1`,
with `v(0) = ⊤`. -/
noncomputable def val (p : ℕ) {K : Type} [NormedField K] (x : K) : EReal :=
  if x = 0 then ⊤ else ((-Real.logb p ‖x‖ : ℝ) : EReal)

open Classical in
/-- `min(a, v(x))`, equal to `a` when `v(x) = ∞`. -/
noncomputable def truncVal (p : ℕ) {K : Type} [NormedField K] (a : ℝ) (x : K) : ℝ :=
  if x = 0 then a else min a (-Real.logb p ‖x‖)

/-- The coefficient transform `T_q(v^i) = q^(i(i+1)/2) x^i`. -/
noncomputable def Tq {K : Type} [Field K] (q : K) (f : K[X]) : K[X] :=
  ∑ i ∈ f.support, monomial i (f.coeff i * q ^ (i * (i + 1) / 2))

/-- `H(v) = ∏_{s=0,1; k=m+1..m+h} (v - q^k / z_s)`. -/
noncomputable def Hpoly {K : Type} [Field K] (q : K) (z : Fin 2 → K) (h m : ℕ) : K[X] :=
  ∏ s : Fin 2, ∏ k ∈ Finset.Ioc m (m + h), (X - C (q ^ k / z s))

/-- `v(J)` for `J = (P(q^j) : j ≥ 0)`, `P = T_q H`: the least valuation of
a generator. -/
noncomputable def valJ (p : ℕ) {K : Type} [NormedField K] (q : K) (z : Fin 2 → K)
    (h m : ℕ) : EReal :=
  ⨅ j : ℕ, val p ((Tq q (Hpoly q z h m)).eval (q ^ j))

/-- The full claim: `v(J) = 0` when `L > 2h`, and otherwise the bound with
the two geometric-source terms and `v((2h)!)`. -/
def statement : Prop :=
  ∀ (p : ℕ) [Fact p.Prime], p ≠ 2 →
  ∀ (K : Type) [NormedField K] [NormedAlgebra ℚ_[p] K] [FiniteDimensional ℚ_[p] K]
    [IsUltrametricDist K],
  (∀ x : K, x ≠ 0 → ∃ n : ℤ, ‖x‖ = (p : ℝ) ^ n) →
  ∀ (q : K) (z : Fin 2 → K) (h m : ℕ),
  ‖q‖ = 1 → ‖z 0‖ = 1 → ‖z 1‖ = 1 → (∀ n : ℕ, 0 < n → q ^ n ≠ 1) → 1 ≤ h →
  ∀ L : ℕ, IsLeast {n : ℕ | 0 < n ∧ ‖q ^ n - 1‖ < 1} L →
    (2 * h < L → valJ p q z h m = 0) ∧
    (L ≤ 2 * h →
      valJ p q z h m ≤
        (((2 * (⌈(h : ℝ) / L⌉₊ : ℝ) *
            (truncVal p (-Real.logb p ‖q ^ L - 1‖ / 2) (z 0 ^ L - (-1) ^ (L + 1)) +
              truncVal p (-Real.logb p ‖q ^ L - 1‖ / 2) (z 1 ^ L - (-1) ^ (L + 1))) +
          (padicValNat p (2 * h).factorial : ℝ)) : ℝ) : EReal))

end Collatz.L3679
