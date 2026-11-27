/-
Collatz/G1Tower/L10772_BoundedDropDepthObstruction/Statement.lean -- the
statement of claim L10772 (bounded drop depth obstruction).

Wiki claim: wiki/theory/g1_tower/L10772_bounded_drop_depth_obstruction.
Statement field: Let Q=3^d>A=2^h, d,h>=1, and let 2^K_i m_(i+1)=Q m_i+s be a positive odd integer cycle of period t with K_i>=h. Assume s=1, or s=-1 and Q-A>=2. Let R count the letters K_i>h, alpha=133/10, theta=log2(3), rho=d theta/h, C=360R/ln(2), and M(t)=log2(1+C(dt)^alpha). Then R>=1, Q-A<C(dt)^alpha for s=1, Q-A-1<C(dt)^alpha for s=-1, and t<M(t)(sum_(j=0)^(R-1) rho^j)/h for either sign. Consequently every fixed h and fixed upper bound on R bound d. For s=1, h=1 and R<=2, no such cycle exists for any d>=213. The certificate page gives further sufficient native thresholds.

Rendering notes:

* A cycle of period `t` is a pair of `t`-periodic sequences `m K : ℕ → ℕ`
  (`m (i + t) = m i`, `K (i + t) = K i`, `1 ≤ t`) of positive odd
  integers `m i` and exponents `K i ≥ h` with the integer relation
  `2 ^ K i * m (i + 1) = 3 ^ d * m i + s` for every `i` (`IsCycle`);
  `t` is any period, not necessarily the least one. The positive odd
  `m i` are natural numbers.
* The standing hypotheses are `Admissible`: `d, h ≥ 1`, `Q = 3 ^ d`,
  `A = 2 ^ h` with `A < Q` in `ℤ`, and `s = 1`, or `s = -1` with
  `Q - A ≥ 2`.
* `R` is `dropCount h t K`, the number of `i < t` with `K i > h`;
  `α = 133/10` is `alpha`, `θ = log2 3` is `theta`, `ρ = dθ/h` is
  `rho d h`, `C = 360 R / ln 2` is `Cc R` and
  `M(t) = log2 (1 + C (d t)^α)` is `Mt R d t`; the power `(d t)^α` is
  `Real.rpow`.
* The first part of the conclusion is `Bounds`, one conjunction stated for
  every admissible cycle: `R ≥ 1`, the two size inequalities (the one for
  `s = 1`, the one for `s = -1` with `Q - A - 1`), and the period
  bound `t < M(t) (∑_{j<R} ρ^j) / h`, all read in `ℝ`.
* "Every fixed `h` and fixed upper bound on `R` bound `d`" is read as:
  for every `h ≥ 1` and every `R₀` there is `D` such that every
  admissible cycle (either sign) with at most `R₀` letters above `h`
  has `d ≤ D`.
* "For `s = 1`, `h = 1` and `R ≤ 2`, no such cycle exists for any
  `d ≥ 213`" is read as: for every `d ≥ 213` no `1`-sign cycle of any
  period with floor `h = 1` has `R ≤ 2` (`R = 0` is excluded by the
  first part, so this covers one or two drops).
* "The certificate page gives further sufficient native thresholds" is
  read as the certificate table `certTable` of that page: each entry
  `(h, R, d₀)` (floor `h ∈ {1, 2, 4, 8}`, bound `R ∈ {1, 2, 3, 5, 10,
  32}`, cutoff `d₀` as printed) asserts that no `s = 1` cycle with
  floor `h` and at most `R` letters above `h` exists for any depth
  `d ≥ d₀`.
-/
import Mathlib

namespace Collatz.L10772

/-- A positive odd integer cycle `2 ^ K_i m_(i+1) = 3 ^ d m_i + s` of
period `t` with all `K_i ≥ h`. -/
def IsCycle (d h t : ℕ) (s : ℤ) (m K : ℕ → ℕ) : Prop :=
  1 ≤ t ∧ (∀ i, m (i + t) = m i) ∧ (∀ i, K (i + t) = K i) ∧
    (∀ i, 0 < m i ∧ Odd (m i)) ∧ (∀ i, h ≤ K i) ∧
    ∀ i, (2 : ℤ) ^ K i * (m (i + 1) : ℤ) = 3 ^ d * (m i : ℤ) + s

/-- The standing hypotheses: `d, h ≥ 1`, `3 ^ d > 2 ^ h`, and `s = 1`,
or `s = -1` with `3 ^ d - 2 ^ h ≥ 2`. -/
def Admissible (d h : ℕ) (s : ℤ) : Prop :=
  1 ≤ d ∧ 1 ≤ h ∧ (2 : ℤ) ^ h < 3 ^ d ∧
    (s = 1 ∨ (s = -1 ∧ 2 ≤ (3 : ℤ) ^ d - 2 ^ h))

/-- `R`: the number of letters `K_i > h` in one period. -/
def dropCount (h t : ℕ) (K : ℕ → ℕ) : ℕ :=
  ((Finset.range t).filter (fun i => h < K i)).card

/-- `θ = log2 3`. -/
noncomputable def theta : ℝ := Real.logb 2 3

/-- `α = 133/10`. -/
noncomputable def alpha : ℝ := 133 / 10

/-- `ρ = d θ / h`. -/
noncomputable def rho (d h : ℕ) : ℝ := d * theta / h

/-- `C = 360 R / ln 2`. -/
noncomputable def Cc (R : ℕ) : ℝ := 360 * R / Real.log 2

/-- `M(t) = log2 (1 + C (d t)^α)`. -/
noncomputable def Mt (R d t : ℕ) : ℝ :=
  Real.logb 2 (1 + Cc R * ((d : ℝ) * t) ^ alpha)

/-- The size and period inequalities for one admissible cycle. -/
def Bounds (d h t : ℕ) (s : ℤ) (K : ℕ → ℕ) : Prop :=
  1 ≤ dropCount h t K ∧
    (s = 1 → (((3 : ℤ) ^ d - 2 ^ h : ℤ) : ℝ) <
      Cc (dropCount h t K) * ((d : ℝ) * t) ^ alpha) ∧
    (s = -1 → (((3 : ℤ) ^ d - 2 ^ h : ℤ) : ℝ) - 1 <
      Cc (dropCount h t K) * ((d : ℝ) * t) ^ alpha) ∧
    (t : ℝ) < Mt (dropCount h t K) d t *
      (∑ j ∈ Finset.range (dropCount h t K), rho d h ^ j) / h

/-- The certificate table of the certificate page: entries
`(h, R, d₀)`. -/
def certTable : List (ℕ × ℕ × ℕ) :=
  [(1, 1, 130), (1, 2, 213), (1, 3, 300), (1, 5, 485), (1, 10, 981),
    (1, 32, 3441), (2, 1, 119), (2, 2, 192), (2, 3, 270), (2, 5, 435),
    (2, 10, 883), (2, 32, 3135), (4, 1, 109), (4, 2, 171), (4, 3, 239),
    (4, 5, 384), (4, 10, 784), (4, 32, 2825), (8, 1, 98), (8, 2, 150),
    (8, 3, 207), (8, 5, 331), (8, 10, 681), (8, 32, 2509)]

/-- The full claim: the bounds for every admissible cycle; for fixed
floor `h` and bound `R₀` on the drop count, `d` is bounded; no
`h = 1`, `s = 1`, `R ≤ 2` cycle for `d ≥ 213`; and every certificate
cell excludes all `d ≥ d₀`. -/
def statement : Prop :=
  (∀ (d h t : ℕ) (s : ℤ) (m K : ℕ → ℕ), Admissible d h s →
      IsCycle d h t s m K → Bounds d h t s K) ∧
    (∀ h : ℕ, 1 ≤ h → ∀ R₀ : ℕ, ∃ D : ℕ, ∀ (d t : ℕ) (s : ℤ) (m K : ℕ → ℕ),
      Admissible d h s → IsCycle d h t s m K → dropCount h t K ≤ R₀ → d ≤ D) ∧
    (∀ d : ℕ, 213 ≤ d → ¬ ∃ (t : ℕ) (m K : ℕ → ℕ),
      IsCycle d 1 t 1 m K ∧ dropCount 1 t K ≤ 2) ∧
    (∀ x ∈ certTable, ∀ d : ℕ, x.2.2 ≤ d → ¬ ∃ (t : ℕ) (m K : ℕ → ℕ),
      IsCycle d x.1 t 1 m K ∧ dropCount x.1 t K ≤ x.2.1)

end Collatz.L10772
