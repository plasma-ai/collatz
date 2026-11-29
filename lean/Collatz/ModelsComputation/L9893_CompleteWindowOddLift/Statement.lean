/-
Collatz/ModelsComputation/L9893_CompleteWindowOddLift/Statement.lean -- the
statement of claim L9893 (complete-window odd lift).

Wiki claim: wiki/theory/models_computation/L9893_complete_window_odd_lift.
Statement field: For every complete binary-window width w, the histograms N_(h,s) of ternary truncations satisfy the literal deletion/insertion identity N(n)-N(Tn)=A(n)-1_[n odd]B(Tn) on every halted shortcut source n>1. The pair moments and nonnegative-filter peaks defined in the proof are natural and nonincreasing on even edges when unguarded. Define E(n),k(n) by the actual odd-run exit, with E(1)=1,k(1)=0. For every total nonnegative rational S on the even positive integers and 1, with S(1)=0 and a fixed integral denominator, R(n)=S(E(n))+k(n) has a global lower bound, clears to a natural function, pays one at every odd edge, and pays an even edge precisely when S(n)-S(E(n/2))>k(n/2).

Rendering notes:

* `T` is `collatzT`; a "halted shortcut source" is a source `n > 1`
  (the orbit has not yet reached 1), and the identity is stated for
  every such `n`, every width `w ≥ 1`, every window word `s` and every
  position `h ≥ 1`.
* A binary word of width `w` is its value `s : Fin (2 ^ w)` read most
  significant bit first (leading zeros allowed). The binary length of
  `m` is `Nat.size m` (so `0` has length 0). Positions count from the
  most significant end starting at 1; the complete window of `m` at
  position `h` exists exactly when `h + w - 1 ≤ size m` and then is
  `(m / 2 ^ (size m - (h + w - 1))) % 2 ^ w`. Nothing is padded.
* `histCount w s h n` (`N_(h,s)(n)`) counts the exponents `b` with
  `m = n / 3 ^ b` having complete window `s` at position `h`; `b`
  ranges over `0 ≤ b ≤ n`, which contains every `b` with a positive
  truncation (the others contribute nothing). Truncations with distinct
  positive values correspond to distinct `b`.
* `finalWindowIndicator` (`A_(h,s)(n)`) is 1 exactly when some
  truncation has binary length exactly `h + w - 1` and window `s` there
  (its final complete window), else 0; `windowIndicator`
  (`B_(h,s)(m)`) is 1 exactly when `m` has complete window `s` at `h`.
  The identity is read in ℤ, with `1_[n odd]` as `n % 2 = 1`.
* Pair counts: `c_(s,t) = N_s N_t` for `s ≠ t` and
  `c_(s,s) = N_s (N_s - 1) / 2`, computed in ℚ so that integrality is a
  proved fact. `pairMoment` is `M_(w,s,t,p)(n) = Σ_(h ≥ 2) h^p c_(s,t)(N_h)`,
  the sum written over `2 ≤ h ≤ n` (every `h > n` has `N_h = 0`). It is
  stated for `p ∈ {0, 1}` and `s ≤ t` (the unordered pairs). "Natural"
  is `∃ k : ℕ, M = k`; "nonincreasing on even edges" is
  `M (Tn) ≤ M n` for every even `n > 0`, and the monotonicity is stated
  for every nonnegative rational combination of the `M_(w,s,t,p)`.
* Peaks: `Z_(v,p)(n) = max_(h ≥ 2) h^p (v · N_h)^2` with `v` a
  nonnegative rational vector indexed by the window words, valued in
  `ℚ≥0` with the empty maximum `0` (`Finset.sup`). "Natural" is stated
  for natural-valued `v`; monotonicity for every nonnegative `v`.
* `oddRunLength n = k(n)` is the number of shortcut steps from `n` to
  the first even orbit point and `oddRunExit n = E(n)` that point
  (`T^[k(n)] n`), with `E(1) = 1`, `k(1) = 0` as stated (for even `n`
  this gives `E(n) = n`, `k(n) = 0`).
* "Total nonnegative rational `S` on the even positive integers and 1"
  is `S : ℕ → ℚ` whose values at `1` and at positive even numbers are
  nonnegative, with `S 1 = 0`; "fixed integral denominator" is a
  positive `D : ℕ` such that `D * S n` is an integer at those points.
  `R n = S (E n) + k n` is read for `n ≥ 1`. "Global lower bound" is
  `∃ B, ∀ n ≥ 1, B ≤ R n`; "clears to a natural function" is that
  `D * R n` is a natural number for every `n ≥ 1`; "pays one at every
  odd edge" is `R n - R (T n) = 1` for odd `n > 1`; "pays an even edge"
  is the strict decrease `0 < R n - R (T n)` for even `n > 0`.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L9893

/-- `N_(h,s)(n)`: the number of ternary truncations `n / 3 ^ b` whose
complete binary window of width `w` at position `h` (from the most
significant end, counted from 1) is the word `s`. -/
def histCount (w : ℕ) (s : Fin (2 ^ w)) (h n : ℕ) : ℕ :=
  ((Finset.range (n + 1)).filter fun b =>
    h + w - 1 ≤ Nat.size (n / 3 ^ b) ∧
      (n / 3 ^ b / 2 ^ (Nat.size (n / 3 ^ b) - (h + w - 1))) % 2 ^ w = (s : ℕ)).card

open Classical in
/-- `A_(h,s)(n)`: 1 when some truncation of `n` has binary length exactly
`h + w - 1` and window `s` (its final complete window), else 0. -/
noncomputable def finalWindowIndicator (w : ℕ) (s : Fin (2 ^ w)) (h n : ℕ) : ℕ :=
  if ∃ b ∈ Finset.range (n + 1),
      Nat.size (n / 3 ^ b) = h + w - 1 ∧ (n / 3 ^ b) % 2 ^ w = (s : ℕ) then 1 else 0

/-- `B_(h,s)(m)`: 1 when `m` has complete window `s` at position `h`. -/
def windowIndicator (w : ℕ) (s : Fin (2 ^ w)) (h m : ℕ) : ℕ :=
  if h + w - 1 ≤ Nat.size m ∧
      (m / 2 ^ (Nat.size m - (h + w - 1))) % 2 ^ w = (s : ℕ) then 1 else 0

/-- The literal deletion/insertion identity
`N(n) - N(Tn) = A(n) - 1_[n odd] B(Tn)` at every width `w ≥ 1`, window
`s`, position `h ≥ 1` and source `n > 1`. -/
def transportIdentity : Prop :=
  ∀ w : ℕ, 1 ≤ w → ∀ s : Fin (2 ^ w), ∀ h : ℕ, 1 ≤ h → ∀ n : ℕ, 1 < n →
    (histCount w s h n : ℤ) - histCount w s h (collatzT n) =
      finalWindowIndicator w s h n -
        (if n % 2 = 1 then (windowIndicator w s h (collatzT n) : ℤ) else 0)

/-- The pair count `c_(s,t)` of the histogram at height `h`:
`N_s N_t` for `s ≠ t` and `N_s (N_s - 1) / 2` for `s = t`. -/
def pairCount (w : ℕ) (s t : Fin (2 ^ w)) (h n : ℕ) : ℚ :=
  if s = t then (histCount w s h n : ℚ) * ((histCount w s h n : ℚ) - 1) / 2
  else (histCount w s h n : ℚ) * (histCount w t h n : ℚ)

/-- The pair moment `M_(w,s,t,p)(n) = Σ_(h ≥ 2) h^p c_(s,t)(N_h)`. -/
def pairMoment (w : ℕ) (s t : Fin (2 ^ w)) (p n : ℕ) : ℚ :=
  ∑ h ∈ Finset.Icc 2 n, (h : ℚ) ^ p * pairCount w s t h n

/-- The nonnegative combination of pair moments with coefficients `α`
(over the unordered pairs `s ≤ t` and `p ∈ {0, 1}`). -/
def momentCombination (w : ℕ) (α : Fin (2 ^ w) → Fin (2 ^ w) → ℕ → ℚ) (n : ℕ) : ℚ :=
  ∑ s : Fin (2 ^ w), ∑ t : Fin (2 ^ w), ∑ p ∈ Finset.range 2,
    if s ≤ t then α s t p * pairMoment w s t p n else 0

/-- The nonnegative-filter peak
`Z_(v,p)(n) = max_(h ≥ 2) h^p (v · N_h)^2`, the empty maximum being `0`. -/
def peak (w : ℕ) (v : Fin (2 ^ w) → ℚ≥0) (p n : ℕ) : ℚ≥0 :=
  (Finset.Icc 2 n).sup fun h =>
    (h : ℚ≥0) ^ p * (∑ s : Fin (2 ^ w), v s * (histCount w s h n : ℚ≥0)) ^ 2

/-- Pair moments are natural and every nonnegative combination of them is
nonincreasing on even edges. -/
def pairMomentsNaturalMonotone : Prop :=
  ∀ w : ℕ, 1 ≤ w →
    (∀ s t : Fin (2 ^ w), s ≤ t → ∀ p : ℕ, p ≤ 1 → ∀ n : ℕ,
      ∃ k : ℕ, pairMoment w s t p n = k) ∧
    (∀ α : Fin (2 ^ w) → Fin (2 ^ w) → ℕ → ℚ, (∀ s t p, 0 ≤ α s t p) →
      ∀ n : ℕ, 0 < n → n % 2 = 0 →
        momentCombination w α (collatzT n) ≤ momentCombination w α n)

/-- Nonnegative-filter peaks are natural (for natural-valued filters) and
nonincreasing on even edges (for every nonnegative filter). -/
def peaksNaturalMonotone : Prop :=
  ∀ w : ℕ, 1 ≤ w →
    (∀ u : Fin (2 ^ w) → ℕ, ∀ p : ℕ, p ≤ 1 → ∀ n : ℕ,
      ∃ k : ℕ, peak w (fun s => (u s : ℚ≥0)) p n = k) ∧
    (∀ v : Fin (2 ^ w) → ℚ≥0, ∀ p : ℕ, p ≤ 1 → ∀ n : ℕ, 0 < n → n % 2 = 0 →
      peak w v p (collatzT n) ≤ peak w v p n)

/-- The remaining odd-run length `k(n)`: the number of shortcut steps from
`n` to its first even orbit point, with `k(1) = 0`. -/
noncomputable def oddRunLength (n : ℕ) : ℕ :=
  if n = 1 then 0 else sInf {j : ℕ | Even (collatzT^[j] n)}

/-- The odd-run exit `E(n)`: the first even orbit point of `n`, with
`E(1) = 1`. -/
noncomputable def oddRunExit (n : ℕ) : ℕ :=
  if n = 1 then 1 else collatzT^[oddRunLength n] n

/-- The reserve `R(n) = S(E(n)) + k(n)`. -/
noncomputable def reserve (S : ℕ → ℚ) (n : ℕ) : ℚ :=
  S (oddRunExit n) + oddRunLength n

/-- The odd lift: for every nonnegative rational `S` on `1` and the
positive even integers with `S(1) = 0` and a fixed integral denominator
`D`, the reserve `R` has a global lower bound, clears to a natural
function, pays one at every odd edge, and pays an even edge exactly when
`S(n) - S(E(n/2)) > k(n/2)`. -/
def oddLift : Prop :=
  ∀ (S : ℕ → ℚ) (D : ℕ), 0 < D → S 1 = 0 →
    (∀ n : ℕ, n = 1 ∨ (0 < n ∧ n % 2 = 0) → 0 ≤ S n ∧ ∃ z : ℤ, (D : ℚ) * S n = z) →
    (∃ B : ℚ, ∀ n : ℕ, 0 < n → B ≤ reserve S n) ∧
    (∀ n : ℕ, 0 < n → ∃ m : ℕ, (D : ℚ) * reserve S n = m) ∧
    (∀ n : ℕ, 1 < n → n % 2 = 1 → reserve S n - reserve S (collatzT n) = 1) ∧
    (∀ n : ℕ, 0 < n → n % 2 = 0 →
      (0 < reserve S n - reserve S (collatzT n) ↔
        (oddRunLength (n / 2) : ℚ) < S n - S (oddRunExit (n / 2))))

/-- The full claim: the complete-window transport identity, the natural
nonincreasing pair moments and peaks, and the odd-run reserve lift. -/
def statement : Prop :=
  transportIdentity ∧ pairMomentsNaturalMonotone ∧ peaksNaturalMonotone ∧ oddLift

end Collatz.L9893
