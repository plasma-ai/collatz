/-
Collatz/SpinePotential/L609_LifetimeOccupancyDensity/Statement.lean -- the
statement of claim L609 (lifetime occupancy density).

Wiki claim: wiki/theory/spine_potential/L609_lifetime_occupancy_density.
Statement field: for a DIVERGENT positive shortcut orbit, with `ell`,
`n_k`, `s_k`, `V_k` as in L608, `r = 3/2`, `lambda = 199/200`,
`q = r lambda = 597/400`, `gamma = log r / log q`, as recorded on the
working lead (sections N24, N24.1, N24.2): (N24) `V_k < s_k lambda^k`
for every `k ≥ 4078`, by a four-piece induction closing over the
50-period `[4078, 4127]` and then forever; (N24.1)
`#{t : x_t < n_{k+1}} ≤ n_4078 + (796/197) q^k`, with
`(200/199)^80 < 3/2 < (200/199)^81`, so the lifetime occupation below
`V` is `O(V^(1-eta))`, `eta > 1/81`, never without the additive
`n_4078`; 81 is the least admissible exponent; the pushed factors
`497/500` and `993/1000` clear the same closure at least thresholds
`4088` (`eta > 1/68`) and `5209` (`eta > 1/58`); (N24.2) whenever
`T + 1 > n_4078`, `X_T ≥ (2/3)((197/796)(T + 1 - n_4078))^gamma`, so
`liminf log X_T / log T ≥ gamma > 81/80`, and the lifetime image below
`V` has relative density `O(V^(-1/81))`. The terminal cycle refutes
every unconditional form. H1 is consumed nowhere. [map: T]

Rendering notes:

* The vocabulary is L607's (`Machine.lean`); divergence is
  `L529.DivergentOrbit`. Counts are `Set.encard` values, required
  finite (`≠ ⊤`) before their real bounds.
* "The same closure" is `closureStep lam K2 k`, the four-piece
  inequality of the derivation's induction step at `k` with base `K2`,
  transcribed from the evidence legs `occupancy_bootstrap_check.py` and
  `lambda_push_check.py`: with `s = ⌈k/2⌉`,
  `k' = ⌈49(k-1)/50⌉ + 4`, budget `r^(k-1)/2 · lambda^k`, and pieces
  the no-dip residue term `2 r^(k-1) (197/200)^s`, the no-dip word term
  `(197/100)^s`, the static dip tiers `k (A + B)` (`A = n_{min(4000,
  k'+1)} - 1`, `B = (n_{min(k', K2-1)+1} - n_4000)/4000^2` when
  `min(k', K2-1) ≥ 4000`, else 0) and the induction tier
  `k (4/3)(rl/(rl-1)) rl^(k')` (`rl = r lambda`, when `k' ≥ K2`, else
  0); each piece times 4 is below the budget. A threshold is "least"
  among bases `K2 > 4000` closing one full 50-period.
* `eta = log_r(1/lambda)`; "O(V^(1-eta)) with eta > 1/81" is an
  explicit constant `C` with the additive `n_4078` kept; `81` least is
  `eta < 1/80`. The running maximum is `X_T = max_{t ≤ T} x_t`; the
  liminf is rendered as an eventual bound for every `ε > 0`.
-/
import Collatz.SpinePotential.L608_OccupancyResiduePincer.Statement

namespace Collatz.L609

open Filter

/-- `k' = ⌈49(k-1)/50⌉ + 4`: every value below `L_k` lies in a class
`j ≤ k'`. -/
def classCover (k : ℕ) : ℕ :=
  (49 * (k - 1) + 49) / 50 + 4

/-- The four-piece closure of the occupancy bootstrap's induction step
at `k`, base `K2`, sparsity factor `lam` (see the header). -/
def closureStep (lam : ℚ) (K2 k : ℕ) : Prop :=
  let s := (k + 1) / 2
  let kp := classCover k
  let A : ℚ := (afsClassStart (min 4000 (kp + 1)) : ℚ) - 1
  let B : ℚ := if 4000 ≤ min kp (K2 - 1) then
      ((afsClassStart (min kp (K2 - 1) + 1) : ℚ) - afsClassStart 4000) / 4000 ^ 2
    else 0
  let rl : ℚ := 3 / 2 * lam
  let C : ℚ := if K2 ≤ kp then 4 / 3 * (rl / (rl - 1)) * rl ^ kp else 0
  let budget : ℚ := (3 / 2 : ℚ) ^ (k - 1) / 2 * lam ^ k
  4 * (2 * (3 / 2 : ℚ) ^ (k - 1) * (197 / 200 : ℚ) ^ s) < budget ∧
    4 * (197 / 100 : ℚ) ^ s < budget ∧
    4 * ((k : ℚ) * (A + B)) < budget ∧
    4 * ((k : ℚ) * C) < budget

/-- The closure holds at every step of the 50-period `[K2, K2 + 50)`. -/
def periodCloses (lam : ℚ) (K2 : ℕ) : Prop :=
  ∀ k : ℕ, K2 ≤ k → k < K2 + 50 → closureStep lam K2 k

/-- The class-occupancy bound `V_k < s_k lam^k` (finite count). -/
def VisitBound (n : ℕ) (lam : ℝ) (k : ℕ) : Prop :=
  afsClassVisits n k ≠ ⊤ ∧ ((afsClassVisits n k).toNat : ℝ) < afsClassSize k * lam ^ k

/-- **N24 (the occupancy bootstrap).** The closure holds over the full
50-period `[4078, 4127]` and at every `k ≥ 4078`; hence every
divergent positive orbit has `V_k < s_k (199/200)^k` for every
`k ≥ 4078`. -/
def bootstrap : Prop :=
  periodCloses (199 / 200) 4078 ∧
  (∀ k : ℕ, 4078 ≤ k → closureStep (199 / 200) 4078 k) ∧
  ∀ n : ℕ, 1 ≤ n → L529.DivergentOrbit n → ∀ k : ℕ, 4078 ≤ k → VisitBound n (199 / 200) k

/-- The sparsity exponent `eta = log_r(1/lambda)`. -/
noncomputable def sparsityExponent (lam : ℝ) : ℝ :=
  Real.logb (3 / 2) (1 / lam)

/-- **N24.1 (lifetime occupation).** Every divergent positive orbit has
`#{t : x_t < n_{k+1}} ≤ n_4078 + (796/197)(597/400)^k`; exactly
`(200/199)^80 < 3/2 < (200/199)^81`, so `lambda^k ≤ r^(-k/81)` and
`1/81 < eta < 1/80` (81 the least admissible exponent); the lifetime
occupation below `V` is at most `n_4078 + C V^(1-eta)`; and the pushed
factors `497/500`, `993/1000` close the same induction at the least
bases `4088`, `5209` (with the same consequence) at exponents sharp
between `1/68`, `1/67` and `1/58`, `1/57`. -/
def lifetimeOccupation : Prop :=
  (∀ n : ℕ, 1 ≤ n → L529.DivergentOrbit n → ∀ k : ℕ,
    {t : ℕ | collatzT^[t] n < afsClassStart (k + 1)}.encard ≠ ⊤ ∧
    ({t : ℕ | collatzT^[t] n < afsClassStart (k + 1)}.encard.toNat : ℝ) ≤
      afsClassStart 4078 + 796 / 197 * (597 / 400 : ℝ) ^ k) ∧
  (200 : ℕ) ^ 80 * 2 < 3 * 199 ^ 80 ∧ 3 * (199 : ℕ) ^ 81 < 2 * 200 ^ 81 ∧
  (∀ k : ℕ, (199 / 200 : ℝ) ^ k ≤ Real.rpow (3 / 2) (-(k : ℝ) / 81)) ∧
  1 / 81 < sparsityExponent (199 / 200) ∧ sparsityExponent (199 / 200) < 1 / 80 ∧
  (∀ n : ℕ, 1 ≤ n → L529.DivergentOrbit n → ∃ C : ℝ, ∀ V : ℕ, 1 ≤ V →
    {t : ℕ | collatzT^[t] n < V}.encard ≠ ⊤ ∧
    ({t : ℕ | collatzT^[t] n < V}.encard.toNat : ℝ) ≤
      afsClassStart 4078 + C * Real.rpow V (1 - sparsityExponent (199 / 200))) ∧
  (periodCloses (497 / 500) 4088 ∧
    (∀ K : ℕ, 4000 < K → K < 4088 → ¬ periodCloses (497 / 500) K) ∧
    (∀ k : ℕ, 4088 ≤ k → closureStep (497 / 500) 4088 k) ∧
    (∀ n : ℕ, 1 ≤ n → L529.DivergentOrbit n → ∀ k : ℕ, 4088 ≤ k →
      VisitBound n (497 / 500) k) ∧
    2 * (500 : ℕ) ^ 68 > 3 * 497 ^ 68 ∧ 2 * (500 : ℕ) ^ 67 < 3 * 497 ^ 67) ∧
  (periodCloses (993 / 1000) 5209 ∧
    (∀ K : ℕ, 4000 < K → K < 5209 → ¬ periodCloses (993 / 1000) K) ∧
    (∀ k : ℕ, 5209 ≤ k → closureStep (993 / 1000) 5209 k) ∧
    (∀ n : ℕ, 1 ≤ n → L529.DivergentOrbit n → ∀ k : ℕ, 5209 ≤ k →
      VisitBound n (993 / 1000) k) ∧
    2 * (1000 : ℕ) ^ 58 > 3 * 993 ^ 58 ∧ 2 * (1000 : ℕ) ^ 57 < 3 * 993 ^ 57)

/-- The running maximum `X_T = max_{t ≤ T} x_t`. -/
def runningMax (n T : ℕ) : ℕ :=
  (Finset.range (T + 1)).sup fun t => collatzT^[t] n

/-- `gamma = log r / log q`, `q = r lambda = 597/400`. -/
noncomputable def growthExponent : ℝ :=
  Real.log (3 / 2) / Real.log (597 / 400)

/-- **N24.2 (superlinear running maximum).** Every divergent positive
orbit has `X_T ≥ (2/3)((197/796)(T + 1 - n_4078))^gamma` whenever
`T + 1 > n_4078`, hence `liminf log X_T / log T ≥ gamma > 81/80`, and
its lifetime image below `V` is at most `C V^(1 - 1/81)` (relative
density `O(V^(-1/81))`). The terminal cycle, not divergent, has running
maximum 2 and infinitely many times below `n_2`, refuting the
unconditional forms. -/
def runningMaxBound : Prop :=
  (∀ n : ℕ, 1 ≤ n → L529.DivergentOrbit n →
    (∀ T : ℕ, (afsClassStart 4078 : ℝ) < T + 1 →
      2 / 3 * Real.rpow (197 / 796 * ((T : ℝ) + 1 - afsClassStart 4078)) growthExponent ≤
        runningMax n T) ∧
    (∀ ε : ℝ, 0 < ε → ∀ᶠ T : ℕ in atTop,
      growthExponent - ε ≤ Real.log (runningMax n T) / Real.log T) ∧
    ∃ C : ℝ, ∀ V : ℕ, 1 ≤ V →
      {v : ℕ | v < V ∧ ∃ t, collatzT^[t] n = v}.encard ≠ ⊤ ∧
      ({v : ℕ | v < V ∧ ∃ t, collatzT^[t] n = v}.encard.toNat : ℝ) ≤
        C * Real.rpow V (1 - 1 / 81)) ∧
  81 / 80 < growthExponent ∧
  (∀ T : ℕ, runningMax 1 T ≤ 2) ∧
  {t : ℕ | collatzT^[t] 1 < afsClassStart 2}.Infinite

/-- **L609 (lifetime occupancy density).** -/
def statement : Prop :=
  bootstrap ∧ lifetimeOccupation ∧ runningMaxBound

end Collatz.L609
