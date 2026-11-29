/-
Collatz/G0Cycles/L2603_MixedResidualDependence/Statement.lean -- the
statement of claim L2603 (mixed residual dependence of surviving
rank-lift cycles).

Wiki claim: wiki/theory/g0_cycles/L2603_mixed_residual_dependence.
Statement field: Let K distinct positive rational values y_i, with odd
reduced numerators and denominators, satisfy 2^e_i*y_(i+1)=m*y_i+c in
one connected cycle, where m>=3 is odd, c is an odd integer and e_i>=1.
Let q be their common reduced denominator, let L>=1 be odd, and let
sigma order the actual values increasingly. Define
h0_sigma(j)=L+2j, a0=(y_sigma(0)-L)/2,
aj=(y_sigma(j)-y_sigma(j-1))/2-1 for j>=1,
(Pv)_sigma(j)=sum_(k<=j)v_k, (Av)_i=2^e_i*v_(i+1)-m*v_i and B=AP.
For integer d>=1 with gcd(q,6d)=1, write rho_s for coordinatewise least
nonnegative rational residue modulo s. Suppose a>=rho_(6d)(a).
Put b=(a-rho_d(a))/d, b2=(b-rho_2(b))/2, b3=(b-rho_3(b))/3,
and h_(2s)=h0+2P*rho_s(a). If B*b2 and B*b3 are dependent,
either a quotient vector is zero, in which case q=1, or b2=lambda*b3
for lambda>0. In the nonzero case lambda=3/2 if and only if
h_(4d)=h_(6d)=h_(12d). If lambda!=3/2, setting
beta=2lambda/(2lambda-3), t=rho_3(b)-rho_2(b), and S=sum_j|t_j|,
the nonzero vector t has one sign, q divides every coordinate of B*t,
and q<=max_i|(B*t)_i|<=max(m,2^max(e_i))*S<=2K*max(m,2^max(e_i)).

Rendering notes:

* The cycle is indexed by `Fin K` with successor `finRotate K`
  (`i -> i+1`, the last index to `0`); "one connected cycle" is this
  single K-cycle, and `[NeZero K]` records K >= 1. The values are
  `y : Fin K → ℚ`, positive, injective ("distinct"), with `(y i).num`
  and `(y i).den` (the reduced numerator and denominator) odd.
  `m : ℕ`, `c : ℤ`, `e : Fin K → ℕ`, `L : ℕ`.
* "Their common reduced denominator" `q` is `commonDen y`, the least
  common multiple of the reduced denominators `(y i).den`, i.e. the
  least positive integer clearing every denominator. (If all the
  reduced denominators are equal it is that common value.)
* `σ : Equiv.Perm (Fin K)` sends a rank `j` to the index of the value of
  rank `j`; "orders the actual values increasingly" is
  `StrictMono (fun j => y (σ j))`. Rank-indexed vectors (`a`, `b`, `b2`,
  `b3`, `t`) are `Fin K → ℚ` indexed by `j`; index-indexed vectors
  (`Pv`, `A`-images, `h0`, `h_(2s)`) are indexed by the cycle index `i`,
  so `(Pv)_i` sums `v_k` over the ranks `k <= σ⁻¹ i` and
  `B = A ∘ P` maps rank vectors to index vectors. `h0_sigma` at the index
  `σ j` is `L + 2 j`; `a` is `rankGaps`, `a_0` at `j = 0` and the
  gap formula at `j >= 1` (`j - 1` is the natural-number predecessor).
* `rho s x` is the least nonnegative rational residue of `x` modulo
  `s` for `x` whose reduced denominator is coprime to `s`: the
  representative in `[0, s)` of `num * den⁻¹` in `ZMod s`. It is applied
  coordinatewise; every use in the statement has denominators dividing
  `q`, coprime to the modulus because `gcd(q, 6d) = 1`.
* `h_(2s)` is `profile L σ a s = h0 + 2 P rho_s(a)`; the three profiles
  of the statement are `profile ... (2 * d)`, `(3 * d)`, `(6 * d)`.
* "`a >= rho_(6d)(a)`" is coordinatewise. "`B b2` and `B b3` are
  dependent" is a nontrivial rational linear relation
  `α • B b2 + β • B b3 = 0`. "Either a quotient vector is zero
  (then q = 1) or `b2 = λ b3` for `λ > 0`" is read as the dichotomy on
  whether `b2 = 0 ∨ b3 = 0`; in the nonzero case `λ` is unique, and the
  statement asserts its existence with the stated properties.
* "The nonzero vector `t` has one sign" is `t ≠ 0` and all coordinates
  `≥ 0` or all `≤ 0`. "`q` divides every coordinate of `B t`" asserts the
  coordinate is an integer `z` with `(q : ℤ) ∣ z`. The maxima are taken
  over `Fin K` with `Finset.sup'`, and `2^max(e_i)` is
  `2 ^ (Finset.univ.sup' _ e)`; the three inequalities are asserted in
  the displayed chain. `β` is introduced as in the prose.
-/
import Mathlib

namespace Collatz.L2603

/-- `rho s x`: the least nonnegative rational residue of `x` modulo `s`,
the representative in `[0, s)` of `num * den⁻¹` in `ZMod s` (for `x`
with reduced denominator coprime to `s`). -/
def rho (s : ℕ) (x : ℚ) : ℚ :=
  (((x.num : ZMod s) * (x.den : ZMod s)⁻¹).val : ℚ)

/-- The common reduced denominator of the values: the least common
multiple of their reduced denominators. -/
def commonDen {K : ℕ} (y : Fin K → ℚ) : ℕ :=
  Finset.univ.lcm fun i => (y i).den

/-- `(Pv)_σ(j) = sum_{k <= j} v_k`, as an index-indexed vector: the
rank vector `v` is summed over the ranks `k <= σ⁻¹ i`. -/
def prefixSum {K : ℕ} (σ : Equiv.Perm (Fin K)) (v : Fin K → ℚ)
    (i : Fin K) : ℚ :=
  ∑ k ∈ Finset.univ.filter fun k => k ≤ σ.symm i, v k

/-- `(Av)_i = 2^e_i * v_(i+1) - m * v_i` on the cycle. -/
def stepMap {K : ℕ} (e : Fin K → ℕ) (m : ℕ) (v : Fin K → ℚ)
    (i : Fin K) : ℚ :=
  2 ^ e i * v (finRotate K i) - m * v i

/-- `B = A P`. -/
def matB {K : ℕ} (e : Fin K → ℕ) (m : ℕ) (σ : Equiv.Perm (Fin K))
    (v : Fin K → ℚ) : Fin K → ℚ :=
  stepMap e m (prefixSum σ v)

/-- `h0_σ`: the minimal profile `L + 2j` at the index of rank `j`. -/
def baseProfile {K : ℕ} (L : ℕ) (σ : Equiv.Perm (Fin K)) (i : Fin K) : ℚ :=
  L + 2 * ((σ.symm i : Fin K) : ℕ)

/-- The rank gaps `a`: `a_0 = (y_σ(0) - L)/2` and
`a_j = (y_σ(j) - y_σ(j-1))/2 - 1` for `j >= 1`. -/
def rankGaps {K : ℕ} (y : Fin K → ℚ) (L : ℕ) (σ : Equiv.Perm (Fin K))
    (j : Fin K) : ℚ :=
  if h : (j : ℕ) = 0 then (y (σ j) - L) / 2
  else (y (σ j) - y (σ ⟨(j : ℕ) - 1, by omega⟩)) / 2 - 1

/-- `h_(2s) = h0 + 2 P rho_s(a)`. -/
def profile {K : ℕ} (L : ℕ) (σ : Equiv.Perm (Fin K)) (a : Fin K → ℚ)
    (s : ℕ) (i : Fin K) : ℚ :=
  baseProfile L σ i + 2 * prefixSum σ (fun j => rho s (a j)) i

/-- The statement of claim L2603. -/
def statement : Prop :=
  ∀ (K : ℕ) [NeZero K] (y : Fin K → ℚ) (e : Fin K → ℕ) (m : ℕ) (c : ℤ)
    (L : ℕ) (σ : Equiv.Perm (Fin K)) (d : ℕ),
    (∀ i, 0 < y i) → (∀ i, Odd (y i).num ∧ Odd (y i).den) →
    Function.Injective y → (∀ i, 1 ≤ e i) → 3 ≤ m → Odd m → Odd c →
    (∀ i, 2 ^ e i * y (finRotate K i) = m * y i + c) →
    1 ≤ L → Odd L → StrictMono (fun j => y (σ j)) →
    1 ≤ d → Nat.Coprime (commonDen y) (6 * d) →
    ∀ (a b b2 b3 : Fin K → ℚ),
    a = rankGaps y L σ → (∀ j, rho (6 * d) (a j) ≤ a j) →
    b = (fun j => (a j - rho d (a j)) / d) →
    b2 = (fun j => (b j - rho 2 (b j)) / 2) →
    b3 = (fun j => (b j - rho 3 (b j)) / 3) →
    (∃ α β : ℚ, (α ≠ 0 ∨ β ≠ 0) ∧
      α • matB e m σ b2 + β • matB e m σ b3 = 0) →
    ((b2 = 0 ∨ b3 = 0) → commonDen y = 1) ∧
    (b2 ≠ 0 → b3 ≠ 0 →
      ∃ lam : ℚ, 0 < lam ∧ b2 = lam • b3 ∧
        (lam = 3 / 2 ↔ (profile L σ a (2 * d) = profile L σ a (3 * d) ∧
          profile L σ a (3 * d) = profile L σ a (6 * d))) ∧
        (lam ≠ 3 / 2 → ∀ (β : ℚ) (t : Fin K → ℚ) (S : ℚ),
          β = 2 * lam / (2 * lam - 3) →
          t = (fun j => rho 3 (b j) - rho 2 (b j)) →
          S = ∑ j, |t j| →
          (t ≠ 0 ∧ ((∀ j, 0 ≤ t j) ∨ (∀ j, t j ≤ 0))) ∧
          (∀ i, ∃ z : ℤ, matB e m σ t i = z ∧ (commonDen y : ℤ) ∣ z) ∧
          ((commonDen y : ℚ) ≤
              Finset.univ.sup' Finset.univ_nonempty
                (fun i => |matB e m σ t i|) ∧
            Finset.univ.sup' Finset.univ_nonempty
                (fun i => |matB e m σ t i|) ≤
              max (m : ℚ) (2 ^ (Finset.univ.sup' Finset.univ_nonempty e)) * S ∧
            max (m : ℚ) (2 ^ (Finset.univ.sup' Finset.univ_nonempty e)) * S ≤
              2 * K *
                max (m : ℚ) (2 ^ (Finset.univ.sup' Finset.univ_nonempty e)))))

end Collatz.L2603
