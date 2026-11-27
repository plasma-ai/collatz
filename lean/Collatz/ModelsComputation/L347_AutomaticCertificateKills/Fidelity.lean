/-
Collatz/ModelsComputation/L347_AutomaticCertificateKills/Fidelity.lean
-- statement-fidelity suite for claim L347 (automatic-certificate
uniform kills, kernel scope).

The kernel package renders the threshold-pumping core of the card's
statement field: walk periodicity (preperiod/period of 0-run walks),
block splitting (Lemma 1.1), the window-to-all-exponents transfer
(THEOREM P), and threshold monotonicity (Lemma 0.4). The card's
executed kills K3/K4 and LEMMA C are prose/evidence legs, NOT in the
kernel package. The pins below:

* transcribe each part def raw (restatement pins, `Iff.rfl` where the
  def is literal);
* pin every load-bearing numeral the card derives from the kernel
  parts: Lambda = lcm(1..N) values, the window bases
  m1(N) = max(25, N + 35), and the window endpoints [38, 44),
  [39, 51), [40, 100) for N = 3, 4, 5;
* exercise the pumping mechanics on a concrete machine (verdict
  invariance under one Lambda shift, and the residue subtlety: a
  HALF-window shift genuinely flips the verdict, the card's Remark
  2.1 in miniature);
* witness non-vacuity of the block-splitting identity on a real orbit
  and of the P1 conditions' vocabulary on real descent pairs;
* document junk values.

Junk values documented (none load-bearing):

* `BlockWord.wordAt b m` for `m < b.c` empties the zero run by
  natural subtraction; every statement part reads it only at
  `m >= b.c + N`.
* `lcmUpTo 0 = 1` (lcm over the empty range); `walkPeriodicity`
  guards `1 <= N`, and at `N = 0` the state space `Fin 0` is empty.
* In `walkPeriodicity` the preperiod bound `N - 1` uses natural
  subtraction; the `1 <= N` guard keeps it meaningful.
-/
import Collatz.ModelsComputation.L347_AutomaticCertificateKills.Proof

namespace Collatz.L347

/-! ## Restatement pins: the part defs say what the card says -/

/-- RESTATEMENT PIN (walk periodicity): the 0-run walk of an N-state
machine has preperiod <= N-1 and a period >= 1 dividing lcm(1..N) --
transcribed raw. -/
private theorem pin_1 : walkPeriodicity ↔
    ∀ (N : ℕ), 1 ≤ N → ∀ (step : Fin N → Fin N) (s : Fin N),
      ∃ ρ π : ℕ, ρ ≤ N - 1 ∧ 1 ≤ π ∧ π ∣ lcmUpTo N ∧
        ∀ t, ρ ≤ t → step^[t + π] s = step^[t] s :=
  Iff.rfl

/-- RESTATEMENT PIN (block splitting, Lemma 1.1):
`T^l(2^m + δ) = 3^{a_l}·2^{m-l} + T^l(δ)` for `l <= m-1`, parities
agreeing along the way -- transcribed raw over Core's `collatzT`. -/
private theorem pin_2 : blockSplitting ↔
    ∀ (δ m l : ℕ), l + 1 ≤ m →
      collatzT^[l] (2 ^ m + δ) =
        3 ^ oddStepCount δ l * 2 ^ (m - l) + collatzT^[l] δ ∧
      collatzT^[l] (2 ^ m + δ) % 2 = collatzT^[l] δ % 2 :=
  Iff.rfl

/-- RESTATEMENT PIN (THEOREM P): window UNSAT over
`[m1, m1 + lcm(1..N))` kills every exponent `m >= m1`, for any
m-independent base constraint and any block-form family with zero
runs >= N on the window -- transcribed raw. -/
private theorem pin_3 : windowTransfer ↔
    ∀ (N : ℕ), 1 ≤ N → ∀ (obs : List BlockWord) (m1 : ℕ),
      (∀ b ∈ obs, b.c + N ≤ m1) →
      ∀ (B : CompleteDFA N → Prop),
        (∀ m, m1 ≤ m → m < m1 + lcmUpTo N →
          ¬ ∃ M : CompleteDFA N, B M ∧ SatisfiesAt M obs m) →
        ∀ m, m1 ≤ m →
          ¬ ∃ M : CompleteDFA N, B M ∧ SatisfiesAt M obs m :=
  Iff.rfl

/-- RESTATEMENT PIN (threshold monotonicity, Lemma 0.4): the P1
conditions at threshold `N0 >= 1` hold at every `N0' >= N0`. -/
private theorem pin_4 : thresholdMonotonicity ↔
    ∀ (U : Set (ℕ × ℕ)) (N0 N0' : ℕ), 1 ≤ N0 → N0 ≤ N0' →
      P1Conditions U N0 → P1Conditions U N0' :=
  Iff.rfl

/-- NAMED-PART PINS: the P1 condition defs are the card's (a), (b),
(c) -- seed containment, inductivity under composition with the
descent seed, irreflexivity. -/
private theorem pin_5 (U : Set (ℕ × ℕ)) (N0 : ℕ) :
    P1Conditions U N0 ↔
      (descentSeed N0 ⊆ U) ∧
        (∀ x y z : ℕ, (x, y) ∈ U → (y, z) ∈ descentSeed N0 →
          (x, z) ∈ U) ∧
        (∀ v : ℕ, (v, v) ∉ U) :=
  Iff.rfl

/-- NAMED-PART PIN: the descent seed is
`{(T(n), n) : n >= N0}` over Core's `collatzT`. -/
private theorem pin_6 (N0 : ℕ) (p : ℕ × ℕ) :
    p ∈ descentSeed N0 ↔ ∃ n, N0 ≤ n ∧ p = (collatzT n, n) :=
  Iff.rfl

/-- NAMED-PART PIN: the obligation word at exponent `m` is exactly
`u ++ 0^(m-c) ++ v`. -/
private theorem pin_7 (b : BlockWord) (m : ℕ) :
    b.wordAt m = b.u ++ List.replicate (m - b.c) (0 : Fin 4) ++ b.v :=
  rfl

/-! ## Value pins: the card's numerals against the formal Lambda -/

/-- `Lambda = lcm(1..N)` at the card's machine sizes: 6 at N = 3,
12 at N = 4, 60 at N = 5 (the open frontier's "sixty residues"). -/
private theorem pin_8 : lcmUpTo 3 = 6 := by decide
private theorem pin_9 : lcmUpTo 4 = 12 := by decide
private theorem pin_10 : lcmUpTo 5 = 60 := by decide
/-- Junk-value pin: lcm over the empty range is 1. -/
private theorem pin_11 : lcmUpTo 0 = 1 := by decide

/-- The window bases `m1(N) = max(m_stab, N + cmax) = max(25, N + 35)`
and the card's windows: `[38, 44)` at N = 3 (six exponents),
`[39, 51)` at N = 4 (twelve), `[40, 100)` at N = 5 (sixty). -/
private theorem pin_12 : max 25 (3 + 35) = 38 ∧ 38 + lcmUpTo 3 = 44 := by decide
private theorem pin_13 : max 25 (4 + 35) = 39 ∧ 39 + lcmUpTo 4 = 51 := by decide
private theorem pin_14 : max 25 (5 + 35) = 40 ∧ 40 + lcmUpTo 5 = 100 := by decide

/-! ## Pumping mechanics on a concrete machine

The two-state parity machine flips state on the zero letter and
accepts in the flipped state: its verdict on `0^m` is the parity of
`m`. One full `Lambda = lcm(1..2) = 2` shift preserves the verdict
(the transfer theorem's engine, concretely); a half-window shift
flips it -- the card's residue subtlety (Remark 2.1) in miniature:
partial windows prove nothing. -/

/-- The 2-state parity machine: letter 0 flips the state, other
letters hold it; accepts in state 1. -/
def parityMachine : CompleteDFA 2 where
  step q a := if a = 0 then q + 1 else q
  accept q := q = 1
  start := 0

/-- All-zero block word (empty `u`, `v`; `c = 0`): the word at
exponent `m` is `0^m`. -/
def zeroBlock : BlockWord := ⟨[], [], 0, true⟩

/-- Verdict invariance under one full-Lambda shift (5 ↦ 7). -/
private theorem pin_15 : parityMachine.verdictOn (zeroBlock.wordAt 7) =
    parityMachine.verdictOn (zeroBlock.wordAt 5) := by decide
/-- The residue subtlety: a HALF-window shift (5 ↦ 6) flips the
verdict. -/
private theorem pin_16 : parityMachine.verdictOn (zeroBlock.wordAt 6) ≠
    parityMachine.verdictOn (zeroBlock.wordAt 5) := by decide

/-- The pumping engine applied to the parity machine's 0-walk: an
explicit period-2 repetition past preperiod N-1 = 1. -/
private theorem pin_17 : ∀ t, 1 ≤ t →
    (fun q => parityMachine.step q 0)^[t + 2] parityMachine.start =
      (fun q => parityMachine.step q 0)^[t] parityMachine.start := by
  intro t ht
  have h := iterate_add_lcmUpTo (N := 2) (by norm_num)
    (fun q => parityMachine.step q 0) parityMachine.start
    (t := t) (by omega)
  rwa [show lcmUpTo 2 = 2 from by decide] at h

/-! ## Non-vacuity witnesses -/

/-- Block splitting on a real orbit (δ = 7, m = 10, l = 3): the first
three steps of 7's orbit are all odd (7 → 11 → 17 → 26), so
`T^3(2^10 + 7) = 3^3·2^7 + 26 = 3482`. -/
private theorem pin_18 : oddStepCount 7 3 = 3 := by decide
private theorem pin_19 : collatzT^[3] (2 ^ 10 + 7) = 3 ^ 3 * 2 ^ 7 + collatzT^[3] 7 := by
  decide
/-- ... and the identity is exactly what `blockSplitting` yields
there. -/
private theorem pin_20 : collatzT^[3] (2 ^ 10 + 7) =
    3 ^ oddStepCount 7 3 * 2 ^ (10 - 3) + collatzT^[3] 7 :=
  (blockSplitting_proof 7 10 3 (by norm_num)).1

/-- The descent seed is inhabited at every threshold that has a
successor: `(T(n), n)` for `n = N0` itself -- concretely,
`(1, 2) ∈ D_{>=1}` (T(2) = 1). -/
private theorem pin_21 : ((1 : ℕ), (2 : ℕ)) ∈ descentSeed 1 :=
  ⟨2, by norm_num, by decide⟩

/-- The P1 conditions are non-degenerate: the FULL pair set (which
contains the seed and is composition-closed) fails exactly on
irreflexivity -- diagonal-death is a real constraint. -/
private theorem pin_22 : SeedContained Set.univ 1 ∧ CompositionClosed Set.univ 1 ∧
    ¬ DiagonalFree Set.univ :=
  ⟨fun _ _ => trivial, fun _ _ _ _ _ => trivial,
    fun h => h 0 trivial⟩

/-- Monotonicity is non-vacuous: the (unique) certificate-condition
triple it moves is satisfiable -- the empty pair set satisfies
inductivity and irreflexivity, and seed containment fails, so the
conditions neither collapse to True nor to False across thresholds.
(A set satisfying ALL THREE at some threshold would decide the
nontrivial-cycle question; none is exhibited here.) -/
private theorem pin_23 : CompositionClosed (∅ : Set (ℕ × ℕ)) 1 ∧
    DiagonalFree (∅ : Set (ℕ × ℕ)) ∧
    ¬ SeedContained (∅ : Set (ℕ × ℕ)) 1 := by
  refine ⟨fun x y z hxy _ => hxy.elim, fun v h => h.elim, fun h => ?_⟩
  exact (h (show ((1 : ℕ), (2 : ℕ)) ∈ descentSeed 1 from
    ⟨2, by norm_num, by decide⟩)).elim

end Collatz.L347
