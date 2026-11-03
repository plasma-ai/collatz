/-
Collatz/G2Divergence/L958_FiniteBinaryProfileRankObstruction/Statement.lean --
the statement of claim L958 (finite binary profile rank obstruction).

Wiki claim: wiki/theory/g2_divergence/L958_finite_binary_profile_rank_obstruction.
Statement field: Fix K,s>=1. For a positive integer n, read its canonical
binary word least significant bit first, initializing q to its first bit
and updating q to (2q+b) mod 2^K after each later bit b. Let P_K(n) record
that first bit, every transition count (q,b), and the final state. There is
no real-valued function R(n)=F(P_K(n),n mod 2^s) with R(n) tending to plus
infinity as n tends to infinity and R(T(n))<=R(n) for every n>=2 with
v_2(n+1)<=2. There is also no function of the same profile and residue into
a well-founded strict order that strictly decreases on every such step.
This holds with no regularity, sign, dimension, or coefficient restriction
on F. It follows by constructing a finite cycle of positive 110 segments,
each an actual three-step orbit segment, whose endpoint profiles match the
next input profiles after adding copies of the all-one window loop, with
positive net loop gain. The matched integers need not be equal.
Consequently the result is a rank-class obstruction, not a divergent
positive orbit or a bounded-depth exclusion. It applies to every larger
depth cap as well. [map: shortcut T]

Rendering notes:

* The canonical binary word of `n` is `Nat.digits 2 n` (least significant
  bit first). The state update is `stepState K q b = (2 * q + b) % 2 ^ K`;
  `transitions K q l` lists the transitions `(q, b)` met while reading the
  bits `l` from the state `q` (the state before the bit, then the bit), and
  `finalState K q l` is the state after reading `l`.
* `profile K n` is the triple (first bit, transition-count function
  `(q, b) ↦ number of occurrences`, final state), the first bit initialising
  the state and the transitions being those of the later bits. At `n = 0`
  (empty word, outside the claim's scope) it is the junk triple of zeros.
* "Real-valued function `R(n) = F(P_K(n), n mod 2^s)` tending to plus
  infinity" is `F : Profile × ℕ → ℝ` with
  `Tendsto (fun n => F (profile K n, n % 2 ^ s)) atTop atTop`, and the step
  condition is `F (data (T n)) ≤ F (data n)`, with `data n = (profile K n,
  n % 2 ^ s)`, `T = collatzT`. "Every n >= 2 with v_2(n+1) <= 2" is
  `2 ≤ n` and `padicValNat 2 (n + 1) ≤ 2`.
* "A function of the same profile and residue into a well-founded strict
  order that strictly decreases" is a relation `rel` on the data space with
  `WellFounded rel` and `rel (data (T n)) (data n)` on every guarded `n`
  (the pull-back of any well-founded strict order is such a relation; no
  transitivity is assumed, which only strengthens the nonexistence).
* "Every larger depth cap as well" is rendered by quantifying over the
  depth cap `d ≥ 2` in place of the cap `2`, the guard being
  `padicValNat 2 (n + 1) ≤ d` (the card's guard is `d = 2`).
* "Fix K, s >= 1" is the quantifier `∀ K s, 1 ≤ K → 1 ≤ s → ...`. The
  closing prose (the finite cycle construction, the scope remarks) is the
  card's explanation of how the result is obtained and is not a conjunct.
-/
import Mathlib
import Collatz.Core

open Filter

namespace Collatz.L958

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

/-- The data `(P_K(n), n mod 2^s)` that the rank may depend on. -/
def data (K s n : ℕ) : (ℕ × (ℕ × ℕ → ℕ) × ℕ) × ℕ :=
  (profile K n, n % 2 ^ s)

/-- Claim L958. -/
def statement : Prop :=
  ∀ K s : ℕ, 1 ≤ K → 1 ≤ s → ∀ d : ℕ, 2 ≤ d →
    (¬ ∃ F : (ℕ × (ℕ × ℕ → ℕ) × ℕ) × ℕ → ℝ,
        Tendsto (fun n : ℕ => F (data K s n)) atTop atTop ∧
        ∀ n : ℕ, 2 ≤ n → padicValNat 2 (n + 1) ≤ d →
          F (data K s (collatzT n)) ≤ F (data K s n)) ∧
    (¬ ∃ rel : ((ℕ × (ℕ × ℕ → ℕ) × ℕ) × ℕ) → ((ℕ × (ℕ × ℕ → ℕ) × ℕ) × ℕ) → Prop,
        WellFounded rel ∧
        ∀ n : ℕ, 2 ≤ n → padicValNat 2 (n + 1) ≤ d →
          rel (data K s (collatzT n)) (data K s n))

end Collatz.L958
