/-
Collatz/G2Divergence/L960_JointProfileRunRankObstruction/Statement.lean --
the statement of claim L960 (joint profile run rank obstruction).

Wiki claim: wiki/theory/g2_divergence/L960_joint_profile_run_rank_obstruction.
Statement field: Fix K,s>=1. For positive n, let P_K(n) record the first
bit, all transition counts and the final state when its canonical binary
word is read least significant bit first, with q initialized to the first
bit and updated to (2q+b) mod 2^K. Let Z(n),O(n) be its longest zero and
one run lengths, assigning zero to an absent digit. No real-valued function
R(n)=F(P_K(n),Z(n),O(n),n mod 2^s) tends to plus infinity with n and
satisfies R(T(n))<=R(n) for every n>=2 with v_2(n+1)<=2. Nor can a function
of those data into a well-founded strict order strictly decrease on every
such step. The proof supplies a fixed r, finitely many actual positive 110
segments n_i(t)->y_i(t), t>=0, and integer offsets b_i with positive sum,
such that all four run maxima are r, all endpoints are -5 modulo 2^s, and
adjacent profiles match after t is advanced by b_i whenever both parameters
are nonnegative. Each unit of t adds nine to every window-transition count.
The matched integers need not be equal. This is an obstruction to a rank
class, not a divergent orbit or a bounded-depth exclusion, and it applies at
every larger cap. [map: shortcut T]

Rendering notes:

* The canonical binary word of `n` is `Nat.digits 2 n` (least significant
  bit first). The state update is `stepState K q b = (2 * q + b) % 2 ^ K`;
  `transitions K q l` lists the transitions `(q, b)` met while reading the
  bits `l` from the state `q` (the state before the bit, then the bit), and
  `finalState K q l` is the state after reading `l`.
* `profile K n` is the triple (first bit, transition-count function
  `(q, b) ↦ number of occurrences`, final state), the first bit initialising
  the state and the transitions being those of the later bits. At `n = 0`
  (outside the claim's scope) it is the junk triple of zeros.
* `Z(n)` and `O(n)` are `zRun n` and `oRun n` of claim L959: the greatest
  `k` such that `k` consecutive copies of the digit form an infix of the
  digit word, `0` when the digit is absent. The joint data are
  `data K s n = (profile K n, zRun n, oRun n, n % 2 ^ s)`.
* "Real-valued function `R(n) = F(...)` tending to plus infinity" is
  `F : Data → ℝ` with `Tendsto (fun n => F (data K s n)) atTop atTop`; the
  step condition is `F (data K s (T n)) ≤ F (data K s n)`, `T = collatzT`.
  "A function of those data into a well-founded strict order that strictly
  decreases" is a relation `rel` on the data with `WellFounded rel` and
  `rel (data K s (T n)) (data K s n)` on every guarded `n` (the pull-back
  of a well-founded strict order is such a relation; no transitivity is
  assumed, which only strengthens the nonexistence).
* "Every larger cap" is rendered by quantifying over the depth cap `d ≥ 2`
  in place of the cap `2`, the guard being `padicValNat 2 (n + 1) ≤ d`
  (the card's guard is `d = 2`); "`n ≥ 2`" is `2 ≤ n`.
* The supplied construction is the third conjunct. The finitely many
  segments are indexed by `Fin (m + 1)` with the cyclic successor `i + 1`
  ("adjacent"), the parameter `t` ranges over `ℕ`, and `nn i t`, `yy i t`
  are the segment endpoints `n_i(t)`, `y_i(t)`. "Actual positive 110
  segment" is `0 < nn i t`, `nn i t`, `T (nn i t)` odd, `T (T (nn i t))`
  even and `yy i t = T^[3] (nn i t)`. "All four run maxima are `r`" is
  `zRun`, `oRun` of both endpoints equal to `r`; "endpoints are `-5`
  modulo `2^s`" is `≡ -5 [ZMOD 2 ^ s]` at both endpoints. "Adjacent
  profiles match after `t` is advanced by `b_i` whenever both parameters
  are nonnegative" is `profile K (yy i t) = profile K (nn (i + 1) t')`
  for all `t t' : ℕ` with `(t' : ℤ) = t + b i`. "Each unit of `t` adds
  nine to every window-transition count" is, for both endpoint families,
  the count of every transition `(q, c)` with `q < 2 ^ K`, `c < 2` at
  `t + 1` equal to its count at `t` plus `9`.
* The sentences "The matched integers need not be equal" and "This is an
  obstruction to a rank class, not a divergent orbit or a bounded-depth
  exclusion" are scope remarks and are not conjuncts.
-/
import Mathlib
import Collatz.Core
import Collatz.G2Divergence.L959_LongestBinaryRunRankObstruction.Statement

open Filter

namespace Collatz.L960

/-- The state update `q ↦ (2q + b) mod 2^K`. -/
def stepState (K q b : ℕ) : ℕ := (2 * q + b) % 2 ^ K

/-- The transitions `(q, b)` met while reading the bits `l` from the state
`q`: the state before the bit, and the bit. -/
def transitions (K : ℕ) : ℕ → List ℕ → List (ℕ × ℕ)
  | _, [] => []
  | q, b :: l => (q, b) :: transitions K (stepState K q b) l

/-- The state reached after reading the bits `l` from the state `q`. -/
def finalState (K : ℕ) : ℕ → List ℕ → ℕ
  | q, [] => q
  | q, b :: l => finalState K (stepState K q b) l

/-- The profile `P_K(n)`: the first bit of the canonical binary word
(least significant bit first), the count of each transition `(q, b)` of the
later bits (the state being initialised to the first bit), and the final
state. -/
def profile (K n : ℕ) : ℕ × (ℕ × ℕ → ℕ) × ℕ :=
  match Nat.digits 2 n with
  | [] => (0, fun _ => 0, 0)
  | b :: l => (b, fun p => (transitions K b l).count p, finalState K b l)

/-- The joint data `(P_K(n), Z(n), O(n), n mod 2^s)` that the rank may
depend on. -/
noncomputable def data (K s n : ℕ) : (ℕ × (ℕ × ℕ → ℕ) × ℕ) × ℕ × ℕ × ℕ :=
  (profile K n, L959.zRun n, L959.oRun n, n % 2 ^ s)

/-- Claim L960. -/
def statement : Prop :=
  ∀ K s : ℕ, 1 ≤ K → 1 ≤ s →
    (∀ d : ℕ, 2 ≤ d →
      (¬ ∃ F : (ℕ × (ℕ × ℕ → ℕ) × ℕ) × ℕ × ℕ × ℕ → ℝ,
          Tendsto (fun n : ℕ => F (data K s n)) atTop atTop ∧
          ∀ n : ℕ, 2 ≤ n → padicValNat 2 (n + 1) ≤ d →
            F (data K s (collatzT n)) ≤ F (data K s n)) ∧
      (¬ ∃ rel : ((ℕ × (ℕ × ℕ → ℕ) × ℕ) × ℕ × ℕ × ℕ) →
            ((ℕ × (ℕ × ℕ → ℕ) × ℕ) × ℕ × ℕ × ℕ) → Prop,
          WellFounded rel ∧
          ∀ n : ℕ, 2 ≤ n → padicValNat 2 (n + 1) ≤ d →
            rel (data K s (collatzT n)) (data K s n))) ∧
    (∃ r m : ℕ, ∃ nn yy : Fin (m + 1) → ℕ → ℕ, ∃ b : Fin (m + 1) → ℤ,
      0 < ∑ i, b i ∧
      (∀ i (t : ℕ),
        0 < nn i t ∧ nn i t % 2 = 1 ∧ collatzT (nn i t) % 2 = 1 ∧
        collatzT (collatzT (nn i t)) % 2 = 0 ∧ yy i t = collatzT^[3] (nn i t) ∧
        L959.zRun (nn i t) = r ∧ L959.oRun (nn i t) = r ∧
        L959.zRun (yy i t) = r ∧ L959.oRun (yy i t) = r ∧
        (nn i t : ℤ) ≡ -5 [ZMOD 2 ^ s] ∧ (yy i t : ℤ) ≡ -5 [ZMOD 2 ^ s]) ∧
      (∀ i (t t' : ℕ), (t' : ℤ) = t + b i → profile K (yy i t) = profile K (nn (i + 1) t')) ∧
      (∀ i (t q c : ℕ), q < 2 ^ K → c < 2 →
        (profile K (nn i (t + 1))).2.1 (q, c) = (profile K (nn i t)).2.1 (q, c) + 9 ∧
        (profile K (yy i (t + 1))).2.1 (q, c) = (profile K (yy i t)).2.1 (q, c) + 9))

end Collatz.L960
