/-
Collatz/G2Divergence/L9383_SublinearOddCountLoss/Statement.lean -- the
statement of claim L9383 (cofinally sublinear odd-count loss transfers
divergence).

Wiki claim: wiki/theory/g2_divergence/L9383_sublinear_odd_count_loss.
Statement field: Let T be the positive shortcut Collatz map, x_t=T^t(n),
y_t=T^t(m), and q_x(t),q_y(t) their numbers of odd steps before t. If x_t
tends to infinity and limsup_{t->infinity}(q_y(t)-q_x(t))/t >= 0, then y_t
tends to infinity. More generally, for a fixed nonempty finite set S of
positive integers, limsup_t max_{m in S}(q_m(t)-q_x(t))/t >= 0 implies that
at least one m in S has a divergent orbit.

Rendering notes:

* `T` is `collatzT` on `ℕ`; `x_t = T^t(n)` is `collatzT^[t] n`, with
  `n, m ≥ 1` the positive starting integers.
* `q_n(t)`, the number of odd steps of the orbit of `n` before time `t`,
  is `oddCount n t`: the number of `s < t` with `collatzT^[s] n` odd.
* "tends to infinity" is `Filter.Tendsto _ atTop atTop` on `ℕ`; "has a
  divergent orbit" is the same for that orbit.
* The limsups are real: the quotient `(q_y(t) - q_x(t)) / t` is read in
  `ℝ` and `Filter.limsup` is taken over `atTop` (the quotients lie in
  `[-1, 1]`, so the real limsup is the genuine one).
* In the finite-set version the orbit `x` is the same divergent orbit as
  in the first part (`x_t` tends to infinity, `n ≥ 1`); `max_{m in S}` is
  `Finset.sup'` over the nonempty set `S` of the differences
  `q_m(t) - q_x(t)`, divided by `t`; the conclusion is the existence of
  `m ∈ S` whose orbit tends to infinity.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L9383

/-- `q_n(t)`: the number of odd steps of the shortcut orbit of `n`
before time `t`, i.e. the number of `s < t` with `T^s(n)` odd. -/
def oddCount (n t : ℕ) : ℕ :=
  ((Finset.range t).filter fun s => collatzT^[s] n % 2 = 1).card

/-- Claim L9383: a divergent positive orbit `x` and a positive orbit
`m` (or a finite set `S` of them) whose odd count loses at most
sublinearly cofinally forces `m` (or some member of `S`) to diverge. -/
def statement : Prop :=
  (∀ n m : ℕ, 1 ≤ n → 1 ≤ m →
    Filter.Tendsto (fun t => collatzT^[t] n) Filter.atTop Filter.atTop →
    0 ≤ Filter.limsup (fun t : ℕ => ((oddCount m t : ℝ) - oddCount n t) / t)
      Filter.atTop →
    Filter.Tendsto (fun t => collatzT^[t] m) Filter.atTop Filter.atTop) ∧
  (∀ n : ℕ, 1 ≤ n →
    Filter.Tendsto (fun t => collatzT^[t] n) Filter.atTop Filter.atTop →
    ∀ S : Finset ℕ, ∀ hS : S.Nonempty, (∀ m ∈ S, 1 ≤ m) →
      0 ≤ Filter.limsup
        (fun t : ℕ =>
          (S.sup' hS (fun m => (oddCount m t : ℝ) - oddCount n t)) / t)
        Filter.atTop →
      ∃ m ∈ S,
        Filter.Tendsto (fun t => collatzT^[t] m) Filter.atTop Filter.atTop)

end Collatz.L9383
