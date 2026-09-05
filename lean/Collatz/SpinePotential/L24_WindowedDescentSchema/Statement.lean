/-
Collatz/SpinePotential/L24_WindowedDescentSchema/Statement.lean --
the statement of claim L24 (windowed descent schema).

Wiki claim: collatz/theory/spine_potential/L24_windowed_descent_schema.
Statement field: let S be a set, F : S -> S a map, t in S a target,
(W, <) a well-founded strict partial order, Phi : S \ {t} -> W, and
m : S \ {t} -> Z_{>=1}. Suppose for every n in S \ {t} at least one
of: (a) t is among F(n), F^2(n), ..., F^{m(n)}(n); or (b)
F^{m(n)}(n) != t and Phi(F^{m(n)}(n)) < Phi(n). Then for every n in
S there is a k >= 0 with F^k(n) = t. [map: abstract]

Rendering notes (the fidelity file pins these):

* The order data is an arbitrary relation `r` together with
  `WellFounded r`. Well-foundedness of (W, <) is all the prose proof
  uses (minimal elements of nonempty subsets); no strict-partial-order
  axioms are consumed, so demanding only well-foundedness renders the
  hypothesis faithfully (and no more).
* `Φ` and `m` are total on `S` -- a benign widening of the prose's
  `S \ {t}` domain, since neither the hypothesis nor the conclusion
  reads either function at `t`.
* `S` and `W` quantify over `Type`: the prose's "set". Orbit
  iteration is mathlib's `Function.iterate` (`F^[k] n`).
-/
import Collatz.Core

namespace Collatz.L24

/-- Part (a) of the per-point alternative: the target `t` appears in
the length-`m n` forward window `F(n), …, F^[m n](n)`. -/
def WindowHits {S : Type} (F : S → S) (t : S) (m : S → ℕ) (n : S) : Prop :=
  ∃ i, 1 ≤ i ∧ i ≤ m n ∧ F^[i] n = t

/-- Part (b) of the per-point alternative: the window endpoint misses
the target and strictly descends in the well-founded value order --
`F^[m n](n) ≠ t` and `Φ(F^[m n](n)) r-below Φ(n)`. -/
def WindowDescends {S W : Type} (F : S → S) (t : S) (r : W → W → Prop)
    (Φ : S → W) (m : S → ℕ) (n : S) : Prop :=
  F^[m n] n ≠ t ∧ r (Φ (F^[m n] n)) (Φ n)

/-- The schema hypothesis on the data `(F, t, r, Φ, m)`: windows have
positive length on `S \ {t}`, and every non-target point either hits
the target inside its window (a) or descends across it (b). -/
def Hypothesis {S W : Type} (F : S → S) (t : S) (r : W → W → Prop)
    (Φ : S → W) (m : S → ℕ) : Prop :=
  (∀ n, n ≠ t → 1 ≤ m n) ∧
    ∀ n, n ≠ t → WindowHits F t m n ∨ WindowDescends F t r Φ m n

/-- The schema conclusion: every `F`-orbit reaches the target `t`. -/
def Converges {S : Type} (F : S → S) (t : S) : Prop :=
  ∀ n, ∃ k, F^[k] n = t

/-- **L24 (windowed descent schema).** For every self-map `F` of a
set `S` with target `t`, every well-founded value order `(W, r)`,
and every potential/window data `(Φ, m)`: if each non-target point
hits the target inside its window or strictly descends across it,
then every orbit reaches the target. -/
def statement : Prop :=
  ∀ (S W : Type) (F : S → S) (t : S) (r : W → W → Prop),
    WellFounded r → ∀ (Φ : S → W) (m : S → ℕ),
      Hypothesis F t r Φ m → Converges F t

end Collatz.L24
