/-
Collatz/G2Divergence/L4873_HalfSourceValuationLocking/Statement.lean -- the
statement of claim L4873 (bounded lag and shifted-carry valuation transfer
the complete envelope).

Wiki claim: wiki/theory/g2_divergence/L4873_half_source_valuation_locking.
Statement field: For shortcut 3x+1 and an odd ordinary n>=3, put h=(n-1)/2,
X_t=T^(t+1)(n), Y_t=T^t(h), a_t=s_n(t+1)-s_h(t),
p_t=3^max(a_t,0), q_t=3^max(-a_t,0),
c_t=q_t(X_t+1)-p_t(Y_t+1), and
D_z(t)=sup_(u>=0)[3 v2(T^(t+u)(z)+1)-2u].
Suppose |a_t|<=K for all t>=t0, where K is a nonnegative integer.
If v2(c_t)<=H whenever t>=t0 and c_t!=0, for a nonnegative integer H,
then D_h(t)<=D_n(t+1)+5[(2K+1)H+2K] for every t>=t0.
Under the bounded-lag hypothesis alone, divergence of n implies
divergence of h. Consequently the two bounds transfer divergent H2
from n to the same smaller positive ordinary source h.

Rendering notes:

* The map is the corpus shortcut map `collatzT`; "odd ordinary n >= 3" is
  `Odd n` with `3 ≤ n` for `n : ℕ`, and `h = (n - 1) / 2` is ℕ division
  (exact, since `n` is odd). `s_z(t)` is `oddSteps z t`, the number of odd
  points among `z, T z, ..., T^(t-1) z` (the odd steps of the first `t`
  steps). `X_t`, `Y_t` are written out as `collatzT^[t + 1] n` and
  `collatzT^[t] ((n - 1) / 2)`.
* `a_t` is `lag n t` in ℤ. `p_t = 3^max(a_t, 0)` is `pw n t` and
  `q_t = 3^max(-a_t, 0)` is `qw n t` (`ℤ.toNat` is `max(·, 0)`), and
  `c_t` is `carry n t` in ℤ.
* `D_z(t)` is `Collatz.L4506.envelope z t`, the supremum in ℤ of the scores
  `3 v2(T^(t+u)(z)+1) - 2u` over `u ≥ 0` (`v2` is `padicValNat 2` of the
  positive number `T^(t+u)(z)+1`). Claim L4506 proves that this supremum is
  finite and attained (`Collatz.L4506.maxExists`), so `D_z(t)` is a genuine
  maximum and not a junk `sSup`.
* `K`, `H`, `t0` are natural numbers, universally quantified. `v2(c_t)` is
  `padicValInt 2 (carry n t)`; "whenever t >= t0 and c_t != 0" is the
  hypothesis `∀ t, t0 ≤ t → carry n t ≠ 0 → padicValInt 2 (carry n t) ≤ H`.
* "Divergence" of an orbit is `Filter.Tendsto` of `fun t => collatzT^[t] z`
  to `atTop`. "H2" is `Collatz.L4506.IsH2`, the corpus's H2 (cofinal pd
  times of bounded depth).
* The statement is the conjunction of its three assertions, each under the
  bounded-lag hypothesis `∀ t, t0 ≤ t → |lag n t| ≤ K`: (1) the envelope
  bound for every `t ≥ t0`, under the valuation hypothesis; (2) divergence of
  `n` implies divergence of `h`, with no valuation hypothesis; (3) under
  both hypotheses, a divergent H2 source `n` has the divergent H2 source `h`.
  "Divergent H2" is the conjunction of divergence and `IsH2`.
-/
import Mathlib
import Collatz.Core
import Collatz.G2Divergence.L4506_DepthEnvelopeH2Transfer.Statement

namespace Collatz.L4873

open Filter

/-- `s_z(t)`: the number of odd steps among the first `t` steps of the
shortcut orbit of `z`, i.e. the odd points among `T^0 z, ..., T^(t-1) z`. -/
def oddSteps (z t : ℕ) : ℕ :=
  ((Finset.range t).filter fun i => collatzT^[i] z % 2 = 1).card

/-- The lag `a_t = s_n(t+1) - s_h(t)` in ℤ, with `h = (n-1)/2`. -/
def lag (n t : ℕ) : ℤ :=
  (oddSteps n (t + 1) : ℤ) - (oddSteps ((n - 1) / 2) t : ℤ)

/-- `p_t = 3^max(a_t, 0)`. -/
def pw (n t : ℕ) : ℕ :=
  3 ^ (lag n t).toNat

/-- `q_t = 3^max(-a_t, 0)`. -/
def qw (n t : ℕ) : ℕ :=
  3 ^ (-lag n t).toNat

/-- The shifted carry `c_t = q_t (X_t + 1) - p_t (Y_t + 1)` in ℤ, with
`X_t = T^(t+1)(n)` and `Y_t = T^t(h)`. -/
def carry (n t : ℕ) : ℤ :=
  (qw n t : ℤ) * ((collatzT^[t + 1] n : ℤ) + 1)
    - (pw n t : ℤ) * ((collatzT^[t] ((n - 1) / 2) : ℤ) + 1)

/-- The full claim: for every odd `n ≥ 3`, bounded lag `K` from `t0` on gives
(1) the envelope bound with loss `5 [(2 K + 1) H + 2 K]` under the carry
valuation bound `H`, (2) divergence of `n` implies divergence of `h`, and
(3) the transfer of divergent H2 from `n` to `h`. -/
def statement : Prop :=
  ∀ n : ℕ, Odd n → 3 ≤ n → ∀ K H t0 : ℕ,
    (∀ t : ℕ, t0 ≤ t → |lag n t| ≤ K) →
      ((∀ t : ℕ, t0 ≤ t → carry n t ≠ 0 → padicValInt 2 (carry n t) ≤ H) →
        ∀ t : ℕ, t0 ≤ t →
          Collatz.L4506.envelope ((n - 1) / 2) t
            ≤ Collatz.L4506.envelope n (t + 1) + 5 * (((2 * K + 1) * H + 2 * K : ℕ) : ℤ))
      ∧ (Tendsto (fun t => collatzT^[t] n) atTop atTop →
          Tendsto (fun t => collatzT^[t] ((n - 1) / 2)) atTop atTop)
      ∧ ((∀ t : ℕ, t0 ≤ t → carry n t ≠ 0 → padicValInt 2 (carry n t) ≤ H) →
        (Tendsto (fun t => collatzT^[t] n) atTop atTop ∧ Collatz.L4506.IsH2 n →
          Tendsto (fun t => collatzT^[t] ((n - 1) / 2)) atTop atTop
            ∧ Collatz.L4506.IsH2 ((n - 1) / 2)))

end Collatz.L4873
