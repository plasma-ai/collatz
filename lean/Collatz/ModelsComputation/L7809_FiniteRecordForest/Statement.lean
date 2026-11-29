/-
Collatz/ModelsComputation/L7809_FiniteRecordForest/Statement.lean -- the
statement of claim L7809 (finite record forest).

Wiki claim: wiki/theory/models_computation/pair_trace/L7809_finite_record_forest.
Statement field: For each positive integer n, let S(n) be its first orbit value greater
 than n, or cemetery if its orbit repeats in [1,n]. Each noncemetery
 edge has exact affine data S(n)=(3^o_n*n+b_n)/2^m_n and clock
 kappa_n=3^o_n/2^m_n. Define P_z(s,t)=sum_y h_z(y)^2 s^y t^R_z(y)
 over original sources for which z is a running record, including y=z.
 Then P_z=s^z+t*sum_(n<z,S(n)=z) kappa_n^2 P_n, with every term
 decidable in finite integer intervals. For z=(3x+1)/2, the complete
 record-clock demand with A_y=2^y is (4/9) times the sum over monomials
 s^y*t^r with y<z of their coefficient times
 A_y/[(A_y+r-1)(A_y+r)].
 Consequently J_z=P_z(1/2,1) satisfies
 J_z=2^(-z)+sum_(n<z,S(n)=z) kappa_n^2 J_n and
 D_R(x)<=(4/9)(J_z-2^(-z)).
 If J_z<=4/3 for every z>=3, record Bellman holds at every noncyclic input,
 L529 follows using L6000, and the original trace from mu_0(y)=1/y^2
 is uniformly tight. The uniform bound is not proved.

Rendering notes:

* `T` is the corpus shortcut map `collatzT`; `h_z(y)` is `hitClock z y`,
  `R_z(y)` is `recordCount y (firstHit z y)` (the strict running-record
  count of L7808, the start not counted), and `o`, `m` are the odd count and
  the length of the path from `n` to its first exceedance of `n`.
* `S(n)` is `S n : Option ℕ`: `some (T^k n)` for the least `k` with
  `n < T^k n`, and `none` (the cemetery) when no iterate exceeds `n`. The
  prose "repeats in `[1,n]`" is the clause `S n = none ↔ OrbitRepeats n`
  (two indices `i < j ≤ n` with equal values and the whole path up to `j`
  inside `[1,n]`). "Decidable in finite integer intervals" is the clause
  `S n = (exitSearch n).map ...`: a search over the indices `k ≤ n`
  decides `S n`.
* The edge data is `exitIdx n = m_n`, `edgeOdd n = o_n`, and
  `kappa_n = edgeClock n = 3^o_n / 2^m_n`; the clause on `b_n` is
  `∃ b : ℕ, S(n) = (3^o_n n + b) / 2^m_n` in `ℝ` for noncemetery `n`.
* "`z` is a running record of the orbit of `y`" is `IsRecordSource z y`:
  `T^τ y = z` for some `τ` with `T^j y < z` for all `j < τ` (so `z` is first
  hit at `τ` and `y = z` is the case `τ = 0`). The sources are positive;
  they satisfy `y ≤ z` (clause `IsRecordSource` bound), so `P_z` is the
  finite sum over `y ≤ z`. `P_z` is the `MvPolynomial (Fin 2) ℝ`
  `∑ h_z(y)^2 s^y t^(R_z y)` with `s = X 0`, `t = X 1`; the recurrence is an
  equality of polynomials for every `z ≥ 1`, and the sum over `n < z` runs
  over `1 ≤ n < z` with `S n = some z`.
* The record-clock demand `D_R(x)` is `x^2 d_R(x)` of L7808 for the record
  clock with `A_y = 2^y`, `q_y(j) = A_y/(A_y + j)` (`harmonic`), i.e.
  `recordDemand x = x^2 * dPot harmonic Clock.R x`. The demand formula and
  the inequality `D_R(x) ≤ (4/9)(J_z - 2^(-z))` are asserted for every odd
  positive `x` and `z = (3x+1)/2`. "The sum over monomials `s^y t^r` with
  `y < z` of coefficient times `A_y/((A_y+r-1)(A_y+r))`" is the sum over
  the support of `P_z` of those monomials `m` with `m 0 < z`, of
  `(P_z).coeff m * recordWeight (m 0) (m 1)`.
* `J_z = P_z(1/2, 1)` is `J z`, the evaluation of `P z` at `s = 1/2`,
  `t = 1`; the recurrence for `J` and the inequality are asserted for every
  `z ≥ 1`, resp. every odd `x`. `2^(-z)` is `((2:ℝ)^z)⁻¹`.
* "Record Bellman holds at every noncyclic input" is
  `g x ^ 8 * f_R(x) ≤ f_R(T x)` for the record clock `R` and schedule
  `harmonic` of L7808, for every noncyclic positive `x`.
* "L529 follows" is the statement of L529: no positive orbit tends to
  infinity (`Tendsto (T^[·] n) atTop atTop` is false for `n ≥ 1`). L6000 is
  used in the proof, not as a hypothesis.
* The original trace is `traceMeasure M x = D_M(x)/x^2` with
  `D_M(x) = ∑_{T^M y = x} (3^(O_M y) / 2^M)^2` over positive `y` (a `tsum`
  over the subtype of such `y`), indexed by `x : ℕ` (the value `x = 0` has
  no sources and mass `0`). "Uniformly tight" is: for every `ε > 0` there
  is a finite set `F` of points such that for every `M` the mass of
  the complement of `F` is summable and at most `ε`.
* The closing sentence "The uniform bound is not proved" is commentary: the
  bound `J_z ≤ 4/3` enters only as the hypothesis of the implication.
-/
import Collatz.Core
import Collatz.ModelsComputation.L7800_FirstHitPotential.Statement
import Collatz.ModelsComputation.L7808_OddRecordClockTransfer.Statement
import Mathlib.Algebra.MvPolynomial.Basic
import Mathlib.Topology.Algebra.InfiniteSum.Basic

namespace Collatz.L7809

open Filter Collatz.L7800 Collatz.L7808

/-- `exitIdx n = m_n`: the least `k` with `n < T^k n` (junk `0` for cemetery). -/
noncomputable def exitIdx (n : ℕ) : ℕ :=
  sInf {k | n < collatzT^[k] n}

open scoped Classical in
/-- `S(n)`: the first orbit value greater than `n`; `none` is the cemetery. -/
noncomputable def S (n : ℕ) : Option ℕ :=
  if ∃ k, n < collatzT^[k] n then some (collatzT^[exitIdx n] n) else none

/-- `o_n`: the number of odd inputs on the edge from `n` to `S(n)`. -/
noncomputable def edgeOdd (n : ℕ) : ℕ :=
  oddCount n (exitIdx n)

/-- `kappa_n = 3^o_n / 2^m_n`. -/
noncomputable def edgeClock (n : ℕ) : ℝ :=
  (3 : ℝ) ^ edgeOdd n / 2 ^ exitIdx n

/-- The orbit of `n` repeats inside `[1, n]`: two indices `i < j ≤ n` with equal
values and the path up to `j` inside `[1, n]`. -/
def OrbitRepeats (n : ℕ) : Prop :=
  ∃ i j : ℕ, i < j ∧ j ≤ n ∧ collatzT^[i] n = collatzT^[j] n ∧
    ∀ k ≤ j, collatzT^[k] n ≤ n

/-- The bounded search over the indices `k ≤ n` for the first exceedance. -/
def exitSearch (n : ℕ) : Option ℕ :=
  (List.range (n + 1)).find? (fun k => decide (n < collatzT^[k] n))

/-- `z` is a running record of the orbit of `y` (`y = z` for `τ = 0`). -/
def IsRecordSource (z y : ℕ) : Prop :=
  ∃ τ : ℕ, collatzT^[τ] y = z ∧ ∀ j < τ, collatzT^[j] y < z

open scoped Classical in
/-- `P_z(s,t) = ∑_y h_z(y)^2 s^y t^(R_z y)` over the positive sources `y ≤ z`
for which `z` is a running record (`s = X 0`, `t = X 1`). -/
noncomputable def P (z : ℕ) : MvPolynomial (Fin 2) ℝ :=
  ∑ y ∈ (Finset.range (z + 1)).filter (fun y => 0 < y ∧ IsRecordSource z y),
    MvPolynomial.C (hitClock z y ^ 2) * MvPolynomial.X 0 ^ y *
      MvPolynomial.X 1 ^ recordCount y (firstHit z y)

/-- `J_z = P_z(1/2, 1)`. -/
noncomputable def J (z : ℕ) : ℝ :=
  MvPolynomial.eval (fun i : Fin 2 => if i = 0 then (1 / 2 : ℝ) else 1) (P z)

/-- The weight `A_y / ((A_y + r - 1)(A_y + r))` with `A_y = 2^y`. -/
noncomputable def recordWeight (y r : ℕ) : ℝ :=
  (2 : ℝ) ^ y / (((2 : ℝ) ^ y + r - 1) * ((2 : ℝ) ^ y + r))

/-- `D_R(x) = x^2 d_R(x)`: the record-clock demand with `A_y = 2^y`. -/
noncomputable def recordDemand (x : ℕ) : ℝ :=
  (x : ℝ) ^ 2 * dPot harmonic Clock.R x

/-- `D_M(x) = ∑_{T^M y = x} (3^(O_M y) / 2^M)^2` over positive `y`. -/
noncomputable def traceDemand (M x : ℕ) : ℝ :=
  ∑' y : {y : ℕ+ // collatzT^[M] (y : ℕ) = x},
    ((3 : ℝ) ^ oddCount (y : ℕ) M / 2 ^ M) ^ 2

/-- `mu_M(x) = D_M(x) / x^2`. -/
noncomputable def traceMeasure (M x : ℕ) : ℝ :=
  traceDemand M x / (x : ℝ) ^ 2

/-- The full claim: the edge data of `S`, the record recurrence for `P_z`, the
exact record-clock demand formula, the recurrence for `J_z` with the bound on
`D_R`, and the conditional consequences of `J_z ≤ 4/3`. -/
def statement : Prop :=
  (∀ n : ℕ, 0 < n →
    (S n = none ↔ OrbitRepeats n) ∧
    S n = (exitSearch n).map (fun k => collatzT^[k] n) ∧
    ∀ z : ℕ, S n = some z →
      ∃ b : ℕ, (z : ℝ) = ((3 : ℝ) ^ edgeOdd n * n + b) / 2 ^ exitIdx n) ∧
  (∀ z y : ℕ, 0 < y → IsRecordSource z y → y ≤ z) ∧
  (∀ z : ℕ, 0 < z →
    P z = MvPolynomial.X 0 ^ z +
      MvPolynomial.X 1 * ∑ n ∈ (Finset.Ico 1 z).filter (fun n => S n = some z),
        MvPolynomial.C (edgeClock n ^ 2) * P n) ∧
  (∀ x : ℕ, 0 < x → x % 2 = 1 →
    recordDemand x = 4 / 9 *
      ∑ m ∈ (P ((3 * x + 1) / 2)).support.filter (fun m => m 0 < (3 * x + 1) / 2),
        (P ((3 * x + 1) / 2)).coeff m * recordWeight (m 0) (m 1)) ∧
  (∀ z : ℕ, 0 < z →
    J z = ((2 : ℝ) ^ z)⁻¹ +
      ∑ n ∈ (Finset.Ico 1 z).filter (fun n => S n = some z), edgeClock n ^ 2 * J n) ∧
  (∀ x : ℕ, 0 < x → x % 2 = 1 →
    recordDemand x ≤ 4 / 9 * (J ((3 * x + 1) / 2) - ((2 : ℝ) ^ ((3 * x + 1) / 2))⁻¹)) ∧
  ((∀ z : ℕ, 3 ≤ z → J z ≤ 4 / 3) →
    (∀ x : ℕ, 0 < x → Noncyclic x →
      g x ^ 8 * fPot harmonic Clock.R x ≤ fPot harmonic Clock.R (collatzT x)) ∧
    (∀ n : ℕ, 1 ≤ n → ¬ Tendsto (fun k => collatzT^[k] n) atTop atTop) ∧
    (∀ ε : ℝ, 0 < ε → ∃ F : Finset ℕ, ∀ M : ℕ,
      Summable (fun x : ℕ => if x ∈ F then 0 else traceMeasure M x) ∧
      ∑' x : ℕ, (if x ∈ F then 0 else traceMeasure M x) ≤ ε))

end Collatz.L7809
