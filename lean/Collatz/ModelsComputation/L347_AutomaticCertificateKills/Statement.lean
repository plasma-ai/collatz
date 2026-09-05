/-
Collatz/ModelsComputation/L347_AutomaticCertificateKills/Statement.lean --
the statement of claim L347 (automatic-certificate uniform kills),
kernel scope.

Wiki claim: collatz/theory/models_computation/L347_automatic_certificate_kills.
The card's statement field packages the P1 certificate class, THEOREM P
(threshold pumping), the executed window kills K3/K4, and LEMMA C (the
side-condition collapse). The kernel package renders the threshold-
pumping core -- the finite mathematics that converts one finite window
of exponents into an all-threshold kill:

* `walkPeriodicity` -- the pumping engine: the 0-run walk of an
  N-state machine has preperiod <= N-1 and period dividing
  Lambda = lcm(1..N) (finite-state pigeonhole).
* `blockSplitting` -- the block-form engine (_proof.md Lemma 1.1, where
  the +1 carry lives): T^l(2^m + delta) = 3^{a_l} 2^{m-l} + T^l(delta)
  for l <= m-1, with parity agreement, a_l the odd-step count of
  delta's first l steps.
* `windowTransfer` -- THEOREM P proper, abstract over block-form
  obligation families: if every obligation word at exponent m has the
  m-independent block form u ++ 0^{m-c} ++ v with zero-run length
  >= N on m >= m1, then unsatisfiability of the constraint system
  (any m-independent base constraint plus the obligation verdicts)
  over the window [m1, m1 + Lambda) forces unsatisfiability at EVERY
  m >= m1.
* `thresholdMonotonicity` -- _proof.md Lemma 0.4: the P1 conditions
  (descent-seed containment, inductivity, irreflexivity) at threshold
  N0 hold at every threshold N0' >= N0.

NOT in the kernel package (prose/evidence legs of the card): the K3
window enumeration (4.25M machines), the K4 SAT-derived verdicts,
Lemma C, encoding necessity (Lemma 0.5), obligation forcing
(Corollary 0.3), and the concrete family F (|F| = 2587). The family
constants (Lambda values, window endpoints) are pinned in
Fidelity.lean.

Rendering notes (Fidelity.lean pins these):

* `walkPeriodicity` renders "an N-state machine" as an arbitrary step
  function on `Fin N` (the complete-DFA state space; the 0-run walk of
  a machine is the walk of its letter-0 transition). Preperiod and
  period are existentially packaged exactly as the card states them:
  preperiod <= N-1, period >= 1 dividing lcm(1..N).
* `blockSplitting` uses `collatzT` (Core) -- the card's shortcut map T
  -- and counts odd steps with `zeroRunOddSteps`-free direct filter
  (`oddStepCount`).
* `windowTransfer` quantifies over ANY m-independent machine predicate
  `B` ("the base constraints do not mention m" is all Theorem P's
  proof uses of padding-stability + diagonal-death); obligations are a
  finite list of `BlockWord`s. Words live over the four-letter
  alphabet `Fin 4`, letter 0 = (0,0) the zero-pad letter.
* `thresholdMonotonicity` is set-level on the accepted pair set
  `U : Set (ℕ × ℕ)`: Lemma 0.4's proof never touches the automaton
  structure, so the set-level conditions render the hypothesis
  faithfully (and no more).
-/
import Collatz.Core
import Mathlib.Algebra.GCDMonoid.Finset
import Mathlib.Algebra.GCDMonoid.Nat

namespace Collatz.L347

/-! ## Shared vocabulary of the claim -/

/-- `lcm(1..N)` -- the card's `Lambda`. -/
def lcmUpTo (N : ℕ) : ℕ :=
  Finset.lcm (Finset.Icc 1 N) id

/-- The number of odd steps among the first `l` steps of `n`'s
`collatzT`-orbit -- the card's exponent `a_l` for the start offset. -/
def oddStepCount (n l : ℕ) : ℕ :=
  ((Finset.range l).filter fun i => collatzT^[i] n % 2 = 1).card

/-- A complete DFA over the four-letter pair alphabet `{0,1,2,3}`
(letter = xbit + 2·ybit) with state space `Fin N` -- the card's
complete-DFA convention: every state carries all four transitions, the
dead state (if any) is one of the `N`. -/
structure CompleteDFA (N : ℕ) where
  step : Fin N → Fin 4 → Fin N
  accept : Fin N → Bool
  start : Fin N

/-- End state of the run from state `q` on word `w`. -/
def CompleteDFA.runFrom {N : ℕ} (M : CompleteDFA N) (q : Fin N)
    (w : List (Fin 4)) : Fin N :=
  w.foldl M.step q

/-- Machine verdict on a word: acceptance at the end of the run from
the start state. -/
def CompleteDFA.verdictOn {N : ℕ} (M : CompleteDFA N)
    (w : List (Fin 4)) : Bool :=
  M.accept (M.runFrom M.start w)

/-- A block-form obligation: at exponent `m` (threshold `2^m`) the
word is `u ++ 0^(m-c) ++ v` with `(u, v, c)` and the required verdict
m-independent -- the exact shape Lemma 1.3 of the card's proof gives
the 5174 family words (`u` the low orbit-pair block, `v` the `3^a` top
block, `m - c` the zero run the threshold length feeds). -/
structure BlockWord where
  u : List (Fin 4)
  v : List (Fin 4)
  c : ℕ
  verdict : Bool

/-- The obligation word at exponent `m`. Junk regime: for `m < c` the
natural subtraction empties the zero run; every statement below reads
it only at `m >= c + N`. -/
def BlockWord.wordAt (b : BlockWord) (m : ℕ) : List (Fin 4) :=
  b.u ++ List.replicate (m - b.c) (0 : Fin 4) ++ b.v

/-- The machine meets every obligation verdict of the family at
exponent `m`. -/
def SatisfiesAt {N : ℕ} (M : CompleteDFA N) (obs : List BlockWord)
    (m : ℕ) : Prop :=
  ∀ b ∈ obs, M.verdictOn (b.wordAt m) = b.verdict

/-- The descent-seed relation at threshold `N0`:
`D_{>=N0} = {(T(n), n) : n >= N0}` (T = `collatzT`, the card's
shortcut map). -/
def descentSeed (N0 : ℕ) : Set (ℕ × ℕ) :=
  {p | ∃ n, N0 ≤ n ∧ p = (collatzT n, n)}

/-- P1 condition (a) at threshold `N0`: the descent seed is contained
in the accepted pair set. -/
def SeedContained (U : Set (ℕ × ℕ)) (N0 : ℕ) : Prop :=
  descentSeed N0 ⊆ U

/-- P1 condition (b) at threshold `N0`: inductivity
`U ∘ D_{>=N0} ⊆ U` -- composing an accepted pair with a seed pair
lands in `U` ((x, z) ∈ R ∘ S iff ∃ y, (x, y) ∈ R and (y, z) ∈ S). -/
def CompositionClosed (U : Set (ℕ × ℕ)) (N0 : ℕ) : Prop :=
  ∀ x y z : ℕ, (x, y) ∈ U → (y, z) ∈ descentSeed N0 → (x, z) ∈ U

/-- P1 condition (c): irreflexivity `U ∩ EQ = ∅` -- no diagonal pair
is accepted. -/
def DiagonalFree (U : Set (ℕ × ℕ)) : Prop :=
  ∀ v : ℕ, (v, v) ∉ U

/-- The three P1 certificate conditions at threshold `N0`, at the
level of the accepted value-pair set. -/
def P1Conditions (U : Set (ℕ × ℕ)) (N0 : ℕ) : Prop :=
  SeedContained U N0 ∧ CompositionClosed U N0 ∧ DiagonalFree U

/-! ## The statement parts -/

/-- **Part 1 (pumping engine).** The 0-run walk of an N-state machine
-- the iteration of any transition function on `Fin N` from any state
-- has preperiod at most `N - 1` and a period at least 1 dividing
`lcm(1..N)`. -/
def walkPeriodicity : Prop :=
  ∀ (N : ℕ), 1 ≤ N → ∀ (step : Fin N → Fin N) (s : Fin N),
    ∃ ρ π : ℕ, ρ ≤ N - 1 ∧ 1 ≤ π ∧ π ∣ lcmUpTo N ∧
      ∀ t, ρ ≤ t → step^[t + π] s = step^[t] s

/-- **Part 2 (block-form engine).** Top-bottom splitting of the
shortcut orbit at threshold starts: for `l <= m - 1`,
`T^l(2^m + δ) = 3^{a_l}·2^{m-l} + T^l(δ)` with `a_l` the odd-step
count of `δ`'s first `l` steps, and the parities of `T^l(2^m + δ)`
and `T^l(δ)` agree. -/
def blockSplitting : Prop :=
  ∀ (δ m l : ℕ), l + 1 ≤ m →
    collatzT^[l] (2 ^ m + δ) =
      3 ^ oddStepCount δ l * 2 ^ (m - l) + collatzT^[l] δ ∧
    collatzT^[l] (2 ^ m + δ) % 2 = collatzT^[l] δ % 2

/-- **Part 3 (THEOREM P, threshold pumping).** For any machine size
`N >= 1`, any finite block-form obligation family whose zero runs
have length at least `N` on `m >= m1` (i.e. `c + N <= m1` per
obligation), and any m-independent base constraint `B` on machines:
if the system (base constraint + obligation verdicts) is
unsatisfiable at every exponent in the window
`[m1, m1 + lcm(1..N))`, it is unsatisfiable at every `m >= m1`. -/
def windowTransfer : Prop :=
  ∀ (N : ℕ), 1 ≤ N → ∀ (obs : List BlockWord) (m1 : ℕ),
    (∀ b ∈ obs, b.c + N ≤ m1) →
    ∀ (B : CompleteDFA N → Prop),
      (∀ m, m1 ≤ m → m < m1 + lcmUpTo N →
        ¬ ∃ M : CompleteDFA N, B M ∧ SatisfiesAt M obs m) →
      ∀ m, m1 ≤ m →
        ¬ ∃ M : CompleteDFA N, B M ∧ SatisfiesAt M obs m

/-- **Part 4 (threshold monotonicity, Lemma 0.4).** The P1 certificate
conditions at threshold `N0 >= 1` hold at every threshold
`N0' >= N0`. -/
def thresholdMonotonicity : Prop :=
  ∀ (U : Set (ℕ × ℕ)) (N0 N0' : ℕ), 1 ≤ N0 → N0 ≤ N0' →
    P1Conditions U N0 → P1Conditions U N0'

/-- **L347 (automatic-certificate uniform kills, kernel scope).** The
threshold-pumping core of the card: the 0-run walk periodicity of
N-state machines (preperiod <= N-1, period | lcm(1..N)), the
top-bottom block splitting of shortcut orbits at threshold starts,
the window-to-all-thresholds transfer for block-form obligation
families (THEOREM P), and threshold monotonicity of the P1
conditions. -/
def statement : Prop :=
  walkPeriodicity ∧ blockSplitting ∧ windowTransfer ∧
    thresholdMonotonicity

end Collatz.L347
