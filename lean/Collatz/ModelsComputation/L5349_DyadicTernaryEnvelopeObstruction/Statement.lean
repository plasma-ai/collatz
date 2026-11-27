/-
Collatz/ModelsComputation/L5349_DyadicTernaryEnvelopeObstruction/Statement.lean
-- the statement of claim L5349 (dyadic ternary envelope obstruction).

Wiki claim: wiki/theory/models_computation/weak_proper_interpretations/L5349_dyadic_ternary_envelope_obstruction.
Statement field: For 1<lambda<=2, 0<delta<=1 and a finite nonempty set Q of
signed powers of two with nonnegative exponents, put f(0)=0,
f(m)=abs(m)*(lambda/3)^v_3(abs(m)) for nonzero integers m, and
M_Q(n)=inf{delta^j*f(2^j*n+q):j>=0,q in Q}. If delta<1/2,
M_Q vanishes everywhere. If delta=1/2, it vanishes whenever
3 does not divide n. If delta>1/2, there is an actual odd
shortcut Collatz edge x->2^k, with x>1, on which M_Q(x)<M_Q(2^k).
Hence no such M_Q is simultaneously uniformly proper in canonical
binary length and weak on all positive shortcut edges above the 1,2 tail.

Rendering notes:

* `lambda` and `delta` are real numbers (`lam`, `δ`). `Q` is a
  `Finset ℤ`, nonempty, every member a signed power of two
  (`IsSignedPowTwo`: `q = 2^s` or `q = -2^s` for some `s : ℕ`).
* `v_3(abs(m))` is `padicValNat 3 m.natAbs`; `f` is `detector lam`, with
  the explicit `f(0) = 0` branch.
* `M_Q(n)` is `envelope lam δ Q n`, the real `sInf` of the set of terms
  `δ^j * f(2^j n + q)` over `j : ℕ` and `q ∈ Q`. The terms are
  nonnegative and the set is nonempty, so this is the true infimum.
  The argument `n` ranges over all integers, so "vanishes everywhere"
  is `∀ n : ℤ, M_Q(n) = 0` and the `delta = 1/2` clause is stated for
  every integer `n` with `¬ 3 ∣ n`.
* "An actual odd shortcut Collatz edge x->2^k, with x>1" is a natural
  `x` with `1 < x`, `Odd x` and `collatzT x = 2^k` (the shortcut map of
  `Collatz.Core`), and the comparison is `M_Q(x) < M_Q(2^k)`.
* "Canonical binary length" is `|b(n)|`, the length of the
  most-significant-first binary word of `n` with its leading 1 removed
  (`binTail`, as in L5342). "Uniformly proper" is `UniformlyProper`:
  every real bound `B` has a length `L` with `B ≤ W(n)` for every
  `n ≥ 1` with `|b(n)| ≥ L`.
* "Weak on all positive shortcut edges above the 1,2 tail" is
  `WeakAboveTail`: `W(T(n)) ≤ W(n)` for every edge `n -> T(n)` with
  both endpoints at least 3, i.e. lying entirely above the 1,2 tail.
  This is the weakest reading (it asks nothing on the edges `1 -> 2`,
  `2 -> 1`, `4 -> 2`), so its exclusion is the strongest one.
* Both notions are applied to `M_Q` restricted to the naturals, and the
  "Hence" sentence is the negation of their conjunction, for every
  admissible `lambda`, `delta`, `Q`.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L5349

/-- A signed power of two with nonnegative exponent: `q = ±2^s`. -/
def IsSignedPowTwo (q : ℤ) : Prop :=
  ∃ s : ℕ, q = 2 ^ s ∨ q = -2 ^ s

/-- The ternary-valuation detector `f(0) = 0`,
`f(m) = |m| * (lambda/3)^v_3(|m|)` for nonzero integers `m`. -/
noncomputable def detector (lam : ℝ) (m : ℤ) : ℝ :=
  if m = 0 then 0 else |(m : ℝ)| * (lam / 3) ^ padicValNat 3 m.natAbs

/-- `M_Q(n) = inf {delta^j * f(2^j n + q) : j ≥ 0, q ∈ Q}`. -/
noncomputable def envelope (lam δ : ℝ) (Q : Finset ℤ) (n : ℤ) : ℝ :=
  sInf {t : ℝ | ∃ j : ℕ, ∃ q ∈ Q, t = δ ^ j * detector lam (2 ^ j * n + q)}

/-- `b(n)`: the most-significant-first binary word of `n` with its
leading 1 removed; its length is the canonical binary length. -/
def binTail (n : ℕ) : List Bool :=
  (Nat.bits n).reverse.tail

/-- "Uniformly proper in canonical binary length": `W(n)` exceeds every
real bound once `|b(n)|` is large enough, uniformly in `n ≥ 1`. -/
def UniformlyProper (W : ℕ → ℝ) : Prop :=
  ∀ B : ℝ, ∃ L : ℕ, ∀ n : ℕ, 1 ≤ n → L ≤ (binTail n).length → B ≤ W n

/-- "Weak on all positive shortcut edges above the 1,2 tail":
`W(T(n)) ≤ W(n)` on every shortcut edge `n -> T(n)` whose endpoints are
both at least 3. -/
def WeakAboveTail (W : ℕ → ℝ) : Prop :=
  ∀ n : ℕ, 3 ≤ n → 3 ≤ collatzT n → W (collatzT n) ≤ W n

/-- The full claim: for every admissible `lambda`, `delta` and `Q`, the
three discount regimes and the resulting exclusion of a uniformly proper
weak envelope. -/
def statement : Prop :=
  ∀ (lam δ : ℝ) (Q : Finset ℤ), 1 < lam → lam ≤ 2 → 0 < δ → δ ≤ 1 →
    Q.Nonempty → (∀ q ∈ Q, IsSignedPowTwo q) →
    (δ < 1 / 2 → ∀ n : ℤ, envelope lam δ Q n = 0) ∧
    (δ = 1 / 2 → ∀ n : ℤ, ¬ (3 : ℤ) ∣ n → envelope lam δ Q n = 0) ∧
    (1 / 2 < δ → ∃ x k : ℕ, 1 < x ∧ Odd x ∧ collatzT x = 2 ^ k ∧
      envelope lam δ Q x < envelope lam δ Q (2 ^ k)) ∧
    ¬ (UniformlyProper (fun n : ℕ => envelope lam δ Q n) ∧
      WeakAboveTail (fun n : ℕ => envelope lam δ Q n))

end Collatz.L5349
