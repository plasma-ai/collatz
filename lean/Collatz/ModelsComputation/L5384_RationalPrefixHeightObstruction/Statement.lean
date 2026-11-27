/-
Collatz/ModelsComputation/L5384_RationalPrefixHeightObstruction/Statement.lean
-- the statement of claim L5384 (rational prefix height obstruction).

Wiki claim: wiki/theory/models_computation/non_well_founded_loop_exclusion/L5384_rational_prefix_height_obstruction.
Statement field: Let f,t,a,b,c be real-valued functions on the positive
integers. For every positive integer n suppose
f(n)+a(2n)>=a(n)+f(3n),
f(n)+b(2n)>=a(n)+t(3n),
f(n)+c(2n)>=b(n)+f(3n+1),
t(n)+a(2n+1)>=b(n)+t(3n+1),
t(n)+b(2n+1)>=c(n)+f(3n+2),
t(n)+c(2n+1)>=c(n)+t(3n+2),
f(n)>=0, and t(n)>=c(n). Also suppose
a(1)>=t(1), b(1)>=f(1)+f(2), and c(1)>=f(1)+t(2).
(i) If all five functions are restrictions of real rational functions
having no pole at a positive integer, all five rational functions are
identically zero.
(ii) Fix a positive integer m. If, on each residue class modulo m,
each function agrees with a real rational function tending to zero at
infinity and having no pole at a positive integer in that class, then
f(n)=0 and t(n)=c(n) for every positive integer n congruent to -1 modulo m.
Thus neither dynamic comparison can be strictly positive at every
positive integer prefix in this second class either.

Rendering notes:

* The five functions are `ℕ → ℝ`; every hypothesis and conclusion is
  quantified over `1 ≤ n` only, so the value at `0` is unconstrained
  and unused, and these are exactly the real-valued functions on the
  positive integers.
* The six carry comparisons, `f(n) >= 0`, `t(n) >= c(n)` and the three
  comparisons at one are `Hyp`, written in the prose's `>=` form.
* A real rational function is a `RatFunc ℝ`; its value at a real `x`
  is `RatFunc.eval (RingHom.id ℝ) x R`, the quotient of its reduced
  numerator and its monic denominator at `x`. "Having no pole at" a
  positive integer `n` is `R.denom.eval n ≠ 0` (numerator and
  denominator are coprime, so the poles are exactly the roots of the
  denominator). "`g` is the restriction of `R`" on a set `S` of
  positive integers is `RestrictsOn S R g`: no pole and `g n` equal to
  the value of `R` at every positive integer `n` in `S`.
* (i) is `partI`: for any five rational functions restricting to
  `f, t, a, b, c` on all positive integers, each of them is `0` in
  `RatFunc ℝ`.
* "Tending to zero at infinity" is the limit `x → +∞` over the reals
  (`TendsToZero`). The residue classes modulo `m` are the sets
  `{n ≥ 1 | n % m = r}` for `r < m`; `ClassRational m r g` says that
  `g` agrees on the class of `r` with a rational function tending to
  zero with no pole in that class. "Congruent to -1 modulo m" is
  `(n : ℤ) ≡ -1 [ZMOD m]`.
* (ii) is `partII`; its last two conjuncts render the "Thus" sentence:
  the dynamic comparisons are `f(n) >= 0` and `t(n) >= c(n)`, and
  neither `0 < f n` nor `c n < t n` holds at every positive integer of
  the class of -1.
-/
import Mathlib

namespace Collatz.L5384

open Filter Topology

/-- The hypotheses of the claim: the six carry comparisons, the two
dynamic comparisons `f(n) >= 0` and `t(n) >= c(n)` at every positive
integer `n`, and the three leading-unit comparisons at one. -/
def Hyp (f t a b c : ℕ → ℝ) : Prop :=
  (∀ n : ℕ, 1 ≤ n →
    f n + a (2 * n) ≥ a n + f (3 * n) ∧
    f n + b (2 * n) ≥ a n + t (3 * n) ∧
    f n + c (2 * n) ≥ b n + f (3 * n + 1) ∧
    t n + a (2 * n + 1) ≥ b n + t (3 * n + 1) ∧
    t n + b (2 * n + 1) ≥ c n + f (3 * n + 2) ∧
    t n + c (2 * n + 1) ≥ c n + t (3 * n + 2) ∧
    f n ≥ 0 ∧ t n ≥ c n) ∧
  a 1 ≥ t 1 ∧ b 1 ≥ f 1 + f 2 ∧ c 1 ≥ f 1 + t 2

/-- `g` is the restriction of the real rational function `R` to the
positive integers `n` with `S n`, and `R` has no pole at any of them. -/
def RestrictsOn (S : ℕ → Prop) (R : RatFunc ℝ) (g : ℕ → ℝ) : Prop :=
  ∀ n : ℕ, 1 ≤ n → S n →
    R.denom.eval (n : ℝ) ≠ 0 ∧ g n = RatFunc.eval (RingHom.id ℝ) (n : ℝ) R

/-- The real rational function `R` tends to zero at infinity. -/
def TendsToZero (R : RatFunc ℝ) : Prop :=
  Tendsto (fun x : ℝ => RatFunc.eval (RingHom.id ℝ) x R) atTop (𝓝 0)

/-- (i) "If all five functions are restrictions of real rational
functions having no pole at a positive integer, all five rational
functions are identically zero." -/
def partI (f t a b c : ℕ → ℝ) : Prop :=
  ∀ Rf Rt Ra Rb Rc : RatFunc ℝ,
    RestrictsOn (fun _ => True) Rf f → RestrictsOn (fun _ => True) Rt t →
    RestrictsOn (fun _ => True) Ra a → RestrictsOn (fun _ => True) Rb b →
    RestrictsOn (fun _ => True) Rc c →
    Rf = 0 ∧ Rt = 0 ∧ Ra = 0 ∧ Rb = 0 ∧ Rc = 0

/-- On the residue class of `r` modulo `m`, `g` agrees with a real
rational function tending to zero at infinity and having no pole at a
positive integer in that class. -/
def ClassRational (m r : ℕ) (g : ℕ → ℝ) : Prop :=
  ∃ R : RatFunc ℝ, TendsToZero R ∧ RestrictsOn (fun n => n % m = r) R g

/-- (ii) For a positive integer `m`, if on each residue class modulo
`m` each function agrees with a real rational function tending to zero
with no pole in the class, then `f(n) = 0` and `t(n) = c(n)` for every
positive integer `n ≡ -1 (mod m)`; hence neither dynamic comparison is
strictly positive at every positive integer of that class. -/
def partII (f t a b c : ℕ → ℝ) : Prop :=
  ∀ m : ℕ, 1 ≤ m →
    (∀ r : ℕ, r < m →
      ClassRational m r f ∧ ClassRational m r t ∧ ClassRational m r a ∧
        ClassRational m r b ∧ ClassRational m r c) →
    (∀ n : ℕ, 1 ≤ n → (n : ℤ) ≡ -1 [ZMOD m] → f n = 0 ∧ t n = c n) ∧
    ¬ (∀ n : ℕ, 1 ≤ n → (n : ℤ) ≡ -1 [ZMOD m] → 0 < f n) ∧
    ¬ (∀ n : ℕ, 1 ≤ n → (n : ℤ) ≡ -1 [ZMOD m] → c n < t n)

/-- The full claim: under the carry, dynamic and leading-unit
comparisons, both (i) and (ii) hold. -/
def statement : Prop :=
  ∀ f t a b c : ℕ → ℝ, Hyp f t a b c → partI f t a b c ∧ partII f t a b c

end Collatz.L5384
