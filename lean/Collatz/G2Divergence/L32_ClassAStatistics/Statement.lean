/-
Collatz/G2Divergence/L32_ClassAStatistics/Statement.lean -- the statement
of claim L32 (class-A statistics).

Wiki claim: wiki/theory/g2_divergence/b2/L32_class_a_statistics.
Statement field: A (2,3) parity system is a tuple S = (X, T, s, pi) -- X a
countably infinite set, T : X -> X, s : X -> Z_{>=1}, pi : X -> {0,1} --
together with constants C0, C1, C2 >= 1 such that, writing
count(N) := #{x in X : s(x) <= N}, V_k(x) := (pi(x), pi(Tx), ...,
pi(T^{k-1}x)) in {0,1}^k, and count(w, N) := #{x : s(x) <= N,
V_k(x) = w}: (Ax1) |count(N) - N| <= C0 N^(1/2) for all N >= 1;
(Ax2) |s(Tx) - s(x)/2| <= C1 when pi(x) = 0, and
|s(Tx) - 3 s(x)/2| <= C1 when pi(x) = 1; (Ax3) for all N >= 4, all
1 <= k <= (1/2) log2(N), and every w in {0,1}^k,
|count(w, N) - N 2^(-k)| <= C2 N^(1/2). Class A is the class of
(2,3) parity systems. Let S be any member. Define
sigma(x) := min{k >= 1 : s(T^k x) < s(x)} (min of the empty set =
infinity), and upper density dbar along the size filtration
{s <= N}. Then, from Ax1-Ax3 alone: (i) (Terras-type) for every
fixed k >= 1, dbar({x : sigma(x) > k}) <= exp(-k/200);
consequently {x : sigma(x) < infinity} has natural density 1.
(ii) (Korec-type) with theta = 0.97, the set E := {x : s(T^k x) >=
s(x)^theta for all k >= 1} has natural density 0. [map: abstract
class-A systems in shortcut normalization, modeled on
T(n) = n/2 (n even), (3n+1)/2 (n odd); nothing here asserts
anything about the charter map C]

Rendering notes:

* `ParitySystem X` is class A: the tuple (T, s, pi) on `X : Type` with
  real constants `C0 C1 C2 ≥ 1` and the axioms as fields. "Countably
  infinite" is the two fields `[Countable X]` and `[Infinite X]` (as
  Prop fields); `s : X → ℕ` with `1 ≤ s x` renders `Z_{>=1}`;
  `pi : X → Fin 2` renders `{0,1}`.
* `count N` and `countWord` are `Set.ncard`; Ax1 forces every
  `{s ≤ N}` to be finite, so no value is a junk value of `ncard`. All
  inequalities of the axioms are read in ℝ; `N^(1/2)` is `Real.sqrt N`,
  `2^(-k)` is `(2⁻¹)^k`, and `(1/2) log2 N` is `1/2 * Real.logb 2 N`.
* `V_k(x)` is `itinerary`, the function `Fin k → Fin 2`,
  `i ↦ pi (T^[i] x)`; `{0,1}^k` is `Fin k → Fin 2`.
* `sigma x : ℕ∞` is the infimum of the set of `k ≥ 1` with
  `s (T^[k] x) < s x`; the infimum of the empty set is `⊤`, which is
  the prose's min of the empty set = infinity.
* Upper density along the size filtration is `upperDensity`: the
  `limsup` in `ℝ≥0∞` over `N` of `#(A ∩ {s ≤ N}) / N` (denominator `N`,
  which by Ax1 is interchangeable with `count N`). "Natural density
  `d`" is `HasNaturalDensity`: the real ratios `#(A ∩ {s ≤ N}) / N`
  tend to `d`.
* Part (i)'s bound is `upperDensity ... ≤ ENNReal.ofReal (exp (-k/200))`
  for every `k ≥ 1`, and its consequence is natural density `1` of
  `{sigma < ⊤}`. Part (ii) takes `theta = 0.97` as the real exponent
  `97/100` (real power) and states natural density `0` of `E`.
* Everything is stated for every member `S` of class A over every
  `X : Type`.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L32

open Filter

/-- `count(N) = #{x : s x ≤ N}`. -/
noncomputable def count {X : Type} (s : X → ℕ) (N : ℕ) : ℕ :=
  {x : X | s x ≤ N}.ncard

/-- The itinerary `V_k(x) = (pi x, pi (T x), …, pi (T^{k-1} x))`. -/
def itinerary {X : Type} (T : X → X) (pi : X → Fin 2) (k : ℕ) (x : X) :
    Fin k → Fin 2 :=
  fun i => pi (T^[i] x)

/-- `count(w, N) = #{x : s x ≤ N, V_k(x) = w}`. -/
noncomputable def countWord {X : Type} (T : X → X) (s : X → ℕ)
    (pi : X → Fin 2) (k : ℕ) (w : Fin k → Fin 2) (N : ℕ) : ℕ :=
  {x : X | s x ≤ N ∧ itinerary T pi k x = w}.ncard

/-- A (2,3) parity system: the members of class A. -/
structure ParitySystem (X : Type) where
  T : X → X
  s : X → ℕ
  pi : X → Fin 2
  C0 : ℝ
  C1 : ℝ
  C2 : ℝ
  countable : Countable X
  infinite : Infinite X
  s_pos : ∀ x, 1 ≤ s x
  C0_ge : 1 ≤ C0
  C1_ge : 1 ≤ C1
  C2_ge : 1 ≤ C2
  ax1 : ∀ N : ℕ, 1 ≤ N →
    |(count s N : ℝ) - N| ≤ C0 * Real.sqrt N
  ax2_even : ∀ x, pi x = 0 →
    |(s (T x) : ℝ) - s x / 2| ≤ C1
  ax2_odd : ∀ x, pi x = 1 →
    |(s (T x) : ℝ) - 3 * s x / 2| ≤ C1
  ax3 : ∀ N : ℕ, 4 ≤ N → ∀ k : ℕ, 1 ≤ k →
    (k : ℝ) ≤ 1 / 2 * Real.logb 2 N → ∀ w : Fin k → Fin 2,
      |(countWord T s pi k w N : ℝ) - N * (2⁻¹ : ℝ) ^ k| ≤ C2 * Real.sqrt N

/-- `sigma x = min {k ≥ 1 : s (T^k x) < s x}`, `⊤` when the set is empty. -/
noncomputable def sigma {X : Type} (S : ParitySystem X) (x : X) : ℕ∞ :=
  sInf {m : ℕ∞ | ∃ k : ℕ, 1 ≤ k ∧ S.s (S.T^[k] x) < S.s x ∧ m = k}

/-- Upper density of `A` along the size filtration `{s ≤ N}`. -/
noncomputable def upperDensity {X : Type} (s : X → ℕ) (A : Set X) : ENNReal :=
  limsup (fun N : ℕ => ((A ∩ {x | s x ≤ N}).ncard : ENNReal) / (N : ENNReal))
    atTop

/-- `A` has natural density `d` along the size filtration `{s ≤ N}`. -/
def HasNaturalDensity {X : Type} (s : X → ℕ) (A : Set X) (d : ℝ) : Prop :=
  Tendsto (fun N : ℕ => ((A ∩ {x | s x ≤ N}).ncard : ℝ) / N) atTop (nhds d)

/-- The statement of claim L32: for every member `S` of class A, (i)
the Terras-type bound `upperDensity {sigma > k} ≤ exp (-k/200)` for each
`k ≥ 1` and natural density `1` of `{sigma < ⊤}`, and (ii) the
Korec-type set `E` (with `theta = 97/100`) has natural density `0`. -/
def statement : Prop :=
  ∀ (X : Type) (S : ParitySystem X),
    (∀ k : ℕ, 1 ≤ k →
      upperDensity S.s {x | (k : ℕ∞) < sigma S x} ≤
        ENNReal.ofReal (Real.exp (-(k : ℝ) / 200))) ∧
    HasNaturalDensity S.s {x | sigma S x < ⊤} 1 ∧
    HasNaturalDensity S.s
      {x | ∀ k : ℕ, 1 ≤ k →
        (S.s x : ℝ) ^ ((97 : ℝ) / 100) ≤ (S.s (S.T^[k] x) : ℝ)} 0

end Collatz.L32
