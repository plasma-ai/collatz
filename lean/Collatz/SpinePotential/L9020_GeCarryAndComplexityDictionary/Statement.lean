/-
Collatz/SpinePotential/L9020_GeCarryAndComplexityDictionary/Statement.lean
-- the statement of claim L9020 (exact GE carry normalization and the
complexity dictionary).

Wiki claim: wiki/theory/spine_potential/paid_excursion/L9020_ge_carry_and_complexity_dictionary.
Statement field: For the native-three block language M0=1101110, M1=1110110,
an infinite positive integer itinerary, after its first block, has
x_(7(n+1))=36v_n-5 with positive integers v_n and
128v_(n+1)=243v_n-r_n, r_n in {8,9}.
The residues of v_n are respectively 88 and 19 modulo 128.
Writing rho=243/128, v_n=theta*rho^n+S_n, where theta>0 and
S_n=(1/243)sum_(j>=0) r_(n+j)rho^(-j) lies in [8/115,9/115].
If p(k) is the factor complexity of the carry word, then
liminf p(k)/k>=log(128)/log(rho). Eventually periodic carry words
and the Thue-Morse carry word cannot be infinite integer itineraries.
The shift w_n=v_n-1 is a positive orbit of ceil(243w/128) whose
carries 128w_(n+1)-243w_n lie in {106,107}, and conversely every
such confined positive ceiling orbit gives a positive GE itinerary.
No exclusion of arbitrary positive GE itineraries is asserted.

Rendering notes:

* The dynamics is the shortcut map `collatzT` (Core): block bit 1 is an
  odd step, bit 0 an even step, so `M0 = 1101110` and `M1 = 1110110`
  are seven steps with five odd ones (`243/128`). A block word
  `b : ℕ → Bool` selects `M0` (`false`) or `M1` (`true`) for block `n`;
  `bit b i` is the `i`-th bit of the concatenation. An *infinite
  positive integer itinerary* is `IsItinerary b x`: `0 < x` and the
  parity vector of `x` is the concatenated bit stream.
* The carry word is `carryWord b n = b (n + 1)` (the blocks after the
  first), with `r_n = carry (carryWord b n)`, `carry false = 8`,
  `carry true = 9` (`M0`, `M1` respectively). `v_n` is determined by
  `x_(7(n+1)) = 36 v_n - 5`; the statement asserts it exists with the
  stated properties. The residues `88`, `19` are those of
  `r = 8`, `r = 9`.
* `rho = 243/128` in ℝ and `carryTail b n` is the card's `S_n`, a real
  `tsum`; its value is pinned by the stated bounds and the identity
  `v_n = theta rho^n + S_n`.
* The factor complexity `p(k)` of a word `c : ℕ → Bool` is the number
  of distinct length-`k` factors (`factorComplexity`, `Set.ncard` of a
  subset of the finite type `Fin k → Bool`). The liminf is taken in
  `ℝ≥0∞` (a complete lattice, so no junk values); the bound is stated
  for the carry word and, as a weaker companion, for the full block
  word including its first block.
* Eventually periodic: `∃ N P, 0 < P ∧ ∀ n ≥ N, c (n + P) = c n`, stated
  for the carry word and the full block word (equivalent; both
  stated). Thue-Morse: `thueMorse n` is the parity of the binary digit
  sum of `n`; the carry word is asserted to differ, for every shift
  `s`, from `n ↦ thueMorse (n + s)` and from its complement. `s = 0`
  is the carry word being Thue-Morse, `s = 1` the full block word being
  Thue-Morse; both bit-to-block assignments are covered.
* `w_n = v_n - 1` and the ceiling `⌈243 w / 128⌉` is the integer
  ceiling of the rational `243 w / 128`; the carries are
  `128 w_(n+1) - 243 w_n`.
* Converse: "gives a positive GE itinerary" is read as the tail
  statement the proof supports (`v_n = w_n + 1`, `r_n = 115 - c_n`,
  "either displayed recurrence with positive integers gives the
  corresponding literal block"): there is a block word `c` such that
  the positive integer `x = 36 (w_0 + 1) - 5` has itinerary `c`, its
  value at block boundary `n` is `36 (w_n + 1) - 5`, and the carry of
  block `n` is `115 - (128 w_(n+1) - 243 w_n)`. It is a tail of a
  full itinerary: a first block preceding it exists only for
  `v_0 ≡ 5, 18 (mod 27)`, so no first block is asserted.
* The closing sentence of the statement ("No exclusion of arbitrary
  positive GE itineraries is asserted") is a disclaimer and has no
  formal content.
-/
import Collatz.Core
import Mathlib

namespace Collatz.L9020

/-- The block `M1 = 1110110` (`true`) or `M0 = 1101110` (`false`) as its
seven parity bits. -/
def block (β : Bool) : List ℕ :=
  if β then [1, 1, 1, 0, 1, 1, 0] else [1, 1, 0, 1, 1, 1, 0]

/-- The `i`-th parity bit of the concatenation of the blocks selected by
the block word `b`. -/
def bit (b : ℕ → Bool) (i : ℕ) : ℕ :=
  (block (b (i / 7))).getD (i % 7) 0

/-- `x` is a positive integer whose shortcut-map itinerary is the block
word `b`: its parity vector is the concatenated block bits. -/
def IsItinerary (b : ℕ → Bool) (x : ℕ) : Prop :=
  0 < x ∧ ∀ i, parityVec x i = bit b i

/-- The carry `r` of a block: `8` for `M0` (`false`), `9` for `M1`
(`true`). -/
def carry (β : Bool) : ℤ :=
  if β then 9 else 8

/-- The carry word of an itinerary: the blocks after the first. -/
def carryWord (b : ℕ → Bool) : ℕ → Bool :=
  fun n => b (n + 1)

/-- `rho = 243/128`. -/
noncomputable def rho : ℝ :=
  243 / 128

/-- `S_n = (1/243) sum_{j >= 0} r_(n+j) rho^(-j)`. -/
noncomputable def carryTail (b : ℕ → Bool) (n : ℕ) : ℝ :=
  (1 / 243) * ∑' j : ℕ, (carry (carryWord b (n + j)) : ℝ) * (rho ^ j)⁻¹

/-- The factor complexity `p(k)` of a word: the number of distinct
length-`k` factors. -/
noncomputable def factorComplexity (c : ℕ → Bool) (k : ℕ) : ℕ :=
  Set.ncard {w : Fin k → Bool | ∃ i : ℕ, ∀ j : Fin k, c (i + j) = w j}

/-- `liminf p(k)/k >= log 128 / log rho`, the liminf in `ℝ≥0∞`. -/
def ComplexityBound (c : ℕ → Bool) : Prop :=
  ENNReal.ofReal (Real.log 128 / Real.log rho) ≤
    Filter.liminf (fun k : ℕ => (factorComplexity c k : ENNReal) / (k : ENNReal))
      Filter.atTop

/-- An eventually periodic word. -/
def EventuallyPeriodic (c : ℕ → Bool) : Prop :=
  ∃ N P : ℕ, 0 < P ∧ ∀ n, N ≤ n → c (n + P) = c n

/-- The Thue-Morse word: the parity of the binary digit sum. -/
def thueMorse (n : ℕ) : Bool :=
  decide ((Nat.digits 2 n).sum % 2 = 1)

/-- The statement of claim L9020. -/
def statement : Prop :=
  (∀ (b : ℕ → Bool) (x : ℕ), IsItinerary b x →
    (∃ v : ℕ → ℤ,
      (∀ n, 0 < v n ∧ ((collatzT^[7 * (n + 1)] x : ℕ) : ℤ) = 36 * v n - 5 ∧
        128 * v (n + 1) = 243 * v n - carry (carryWord b n) ∧
        v n % 128 = (if carryWord b n then 19 else 88)) ∧
      (∃ θ : ℝ, 0 < θ ∧ ∀ n, (v n : ℝ) = θ * rho ^ n + carryTail b n ∧
        carryTail b n ∈ Set.Icc (8 / 115 : ℝ) (9 / 115)) ∧
      (∀ n, 0 < v n - 1 ∧
        v (n + 1) - 1 = ⌈((243 * (v n - 1) : ℤ) : ℚ) / 128⌉ ∧
        128 * (v (n + 1) - 1) - 243 * (v n - 1) ∈ ({106, 107} : Set ℤ))) ∧
    ComplexityBound (carryWord b) ∧ ComplexityBound b ∧
    ¬ EventuallyPeriodic (carryWord b) ∧ ¬ EventuallyPeriodic b ∧
    (∀ s : ℕ, carryWord b ≠ (fun n => thueMorse (n + s)) ∧
      carryWord b ≠ (fun n => !thueMorse (n + s)))) ∧
  (∀ w : ℕ → ℤ,
    (∀ n, 0 < w n ∧ w (n + 1) = ⌈((243 * w n : ℤ) : ℚ) / 128⌉ ∧
      128 * w (n + 1) - 243 * w n ∈ ({106, 107} : Set ℤ)) →
    ∃ c : ℕ → Bool, IsItinerary c (36 * (w 0 + 1) - 5).toNat ∧
      ∀ n, ((collatzT^[7 * n] (36 * (w 0 + 1) - 5).toNat : ℕ) : ℤ) =
          36 * (w n + 1) - 5 ∧
        carry (c n) = 115 - (128 * w (n + 1) - 243 * w n))

end Collatz.L9020
