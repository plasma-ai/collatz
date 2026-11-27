/-
Collatz/ModelsComputation/L69_TerrasCodingNonregular/Statement.lean --
the statement of claim L69 (Terras coding not synchronized-regular).

Wiki claim: wiki/theory/models_computation/L69_terras_coding_nonregular.
Statement field: Fix the shortcut map T on Z_{>=1}: T(n) = n/2 for even n,
(3n + 1)/2 for odd n. Letters are pairs (t, w) in {0,1}^2; a word
of length k encodes on its first components a residue
s = sum_i t_i 2^{i-1} in [0, 2^k) (LSB-first) and on its second a
parity word w_1 ... w_k. The level-k Terras coding relation is
R_k = {(s, v(s, k)) : s in [0, 2^k)}, where v(s, k)_i is the
parity of T^{i-1}(n) for any n == s mod 2^k (well-defined: the
i-th parity depends only on s mod 2^i), and R = union_k R_k, one
language over the four-letter alphabet with both tapes read in
lockstep (pairs have equal lengths; no padding convention is
involved). THEOREM: R is not synchronized-regular, i.e. not
regular as a language over {0,1}^2. THEOREM 2 (exact depth-j
resolution): two live prefixes admit a distinguishing extension of
length <= j if and only if their extension states
(3^{a_l(s)}, T^l(s)) differ mod 2^j componentwise; hence the
depth-j Nerode classes of live prefixes biject with the reachable
states mod 2^j, whose number saturates at exactly
ord_{2^j}(3) * 2^j — equal to 2^{2j-2} for j >= 3, and to 2, 8
for j = 1, 2. Scope: the step data (3, +1) only; all lengths
taken together (per-length saturation is observed, not asserted).
[map: shortcut T]

Rendering notes:

* T is Core's `collatzT` on ℕ; every orbit statement about T on
  Z_{>=1} carries `1 ≤ n`. Letters are `Fin 2 × Fin 2` (`Letter`),
  the first component the s-bit t, the second the parity letter w.
  Positions are 0-indexed: the prose's letter i (1-indexed) is list
  index `i - 1`, so `v(s, k)_i` = parity of `T^{i-1}(n)` is
  `vBit s k (i - 1)`, and "depends only on s mod 2^i" is the index-`i`
  parity of `T^i` depending only on the residue mod `2 ^ (i + 1)`.
* `v(s, k)` is computed at the representative `n = s + 2 ^ k` (positive,
  `≡ s mod 2^k`); the parenthetical well-definedness is stated as two
  parts: `parityDependsOnPrefix` (the i-th parity depends only on the
  residue mod 2^i) and `vBitAnyRepresentative` (every positive
  `n ≡ s mod 2^k` gives the same parities).
* The pair `(s, v(s, k))` read in lockstep is the word `levelWord s k`
  of length k whose i-th letter is (bit i of s, `v(s, k)` at i), the
  bits LSB-first; `R_k` is `codingLevel k` (s ranging over `[0, 2^k)`)
  and `R` is `codingR`, a `Language Letter`. "Not
  synchronized-regular, i.e. not regular over {0,1}^2" is
  `¬ codingR.IsRegular` (Mathlib's `Language.IsRegular`: no finite
  DFA accepts it).
* The residue read off a word is `sTape`, the Horner form
  `t_1 + 2 (t_2 + 2 (...))` of `sum_i t_i 2^{i-1}`. A live prefix is
  `IsLivePrefix x`: `x` extends to a word of `R`. Its extension state
  `(3^{a_l(s)}, T^l(s))` is `extState x` with `l = x.length`,
  `s = sTape x` (the representative in `[0, 2^l)`) and `a_l(s)` Core's
  `oddSteps s l`.
* "Admit a distinguishing extension of length <= j" is
  `Distinguishes j x x'`: some `y` with `y.length ≤ j` such that exactly
  one of `x ++ y`, `x' ++ y` lies in `R`. "Differ mod 2^j
  componentwise" is the negation of componentwise congruence mod
  `2 ^ j` (the pairs differ in `(Z/2^j)^2`). The characterization is
  stated for every `j : ℕ`.
* The depth-j Nerode classes of live prefixes are `nerodeClasses j`,
  the sets `{x' live | ¬ Distinguishes j x x'}` over live `x`; the
  reachable states mod 2^j are `reachMod j ⊆ ZMod (2^j) × ZMod (2^j)`,
  the reductions of the extension states of all live prefixes (all
  lengths together). "Biject" is `Nonempty (nerodeClasses j ≃
  reachMod j)`; the number is `Nat.card (reachMod j)` and
  `ord_{2^j}(3)` is `orderOf (3 : ZMod (2 ^ j))`. The count formula is
  stated for every `j` (at `j = 0` both sides are 1), the values
  `2^{2j-2}` for `j ≥ 3` and 2, 8 for `j = 1, 2` both for the order
  formula and for the count itself.
-/
import Collatz.Core
import Mathlib.Computability.DFA
import Mathlib.Data.ZMod.Basic
import Mathlib.GroupTheory.OrderOfElement

namespace Collatz.L69

/-- A letter `(t, w) ∈ {0,1}^2`: the s-bit `t` and the parity letter
`w`. -/
abbrev Letter : Type := Fin 2 × Fin 2

/-- Bit `i` (0-indexed, LSB-first) of `s`. -/
def bitOf (s i : ℕ) : Fin 2 :=
  ⟨s / 2 ^ i % 2, Nat.mod_lt _ (by norm_num)⟩

/-- `v(s, k)` at 0-indexed position `i`: the parity of `T^i(n)` at the
representative `n = s + 2 ^ k` of the class of `s` mod `2^k`. -/
def vBit (s k i : ℕ) : Fin 2 :=
  ⟨collatzT^[i] (s + 2 ^ k) % 2, Nat.mod_lt _ (by norm_num)⟩

/-- The pair `(s, v(s, k))` read in lockstep: the length-`k` word whose
`i`-th letter is (bit `i` of `s`, `v(s, k)` at `i`). -/
def levelWord (s k : ℕ) : List Letter :=
  (List.range k).map fun i => (bitOf s i, vBit s k i)

/-- The level-`k` Terras coding relation
`R_k = {(s, v(s, k)) : s ∈ [0, 2^k)}`. -/
def codingLevel (k : ℕ) : Language Letter :=
  {x | ∃ s < 2 ^ k, x = levelWord s k}

/-- `R = ⋃_k R_k`, one language over the four-letter alphabet. -/
def codingR : Language Letter :=
  {x | ∃ k, x ∈ codingLevel k}

/-- The residue `s = sum_i t_i 2^{i-1}` encoded LSB-first on the first
components of a word. -/
def sTape : List Letter → ℕ
  | [] => 0
  | a :: y => a.1.val + 2 * sTape y

/-- A live prefix: a word extending to a word of `R`. -/
def IsLivePrefix (x : List Letter) : Prop :=
  ∃ y : List Letter, x ++ y ∈ codingR

/-- The extension state `(3^{a_l(s)}, T^l(s))` of a prefix of length
`l` encoding the class `s ∈ [0, 2^l)`. -/
def extState (x : List Letter) : ℕ × ℕ :=
  (3 ^ oddSteps (sTape x) x.length, collatzT^[x.length] (sTape x))

/-- `x` and `x'` admit a distinguishing extension of length `≤ j`. -/
def Distinguishes (j : ℕ) (x x' : List Letter) : Prop :=
  ∃ y : List Letter, y.length ≤ j ∧ ¬ (x ++ y ∈ codingR ↔ x' ++ y ∈ codingR)

/-- The depth-`j` Nerode classes of live prefixes. -/
def nerodeClasses (j : ℕ) : Set (Set (List Letter)) :=
  {c | ∃ x, IsLivePrefix x ∧ c = {x' | IsLivePrefix x' ∧ ¬ Distinguishes j x x'}}

/-- The reachable states mod `2^j`: the reductions of the extension
states of all live prefixes, all lengths together. -/
def reachMod (j : ℕ) : Set (ZMod (2 ^ j) × ZMod (2 ^ j)) :=
  {p | ∃ x, IsLivePrefix x ∧
    p = (((extState x).1 : ZMod (2 ^ j)), ((extState x).2 : ZMod (2 ^ j)))}

/-- "(well-defined: the i-th parity depends only on s mod 2^i)": the
parity of `T^i(n)` (prose index `i + 1`) depends only on `n` mod
`2 ^ (i + 1)`. -/
def parityDependsOnPrefix : Prop :=
  ∀ n n' i : ℕ, 1 ≤ n → 1 ≤ n' → n % 2 ^ (i + 1) = n' % 2 ^ (i + 1) →
    collatzT^[i] n % 2 = collatzT^[i] n' % 2

/-- "v(s, k)_i is the parity of T^{i-1}(n) for any n == s mod 2^k". -/
def vBitAnyRepresentative : Prop :=
  ∀ s k n : ℕ, 1 ≤ n → n % 2 ^ k = s % 2 ^ k → ∀ i < k,
    collatzT^[i] n % 2 = (vBit s k i).val

/-- THEOREM: "R is not synchronized-regular, i.e. not regular as a
language over {0,1}^2". -/
def notRegular : Prop :=
  ¬ codingR.IsRegular

/-- THEOREM 2, characterization: two live prefixes admit a
distinguishing extension of length `≤ j` iff their extension states
differ mod `2^j` componentwise. -/
def depthResolution : Prop :=
  ∀ (j : ℕ) (x x' : List Letter), IsLivePrefix x → IsLivePrefix x' →
    (Distinguishes j x x' ↔
      ¬ ((extState x).1 ≡ (extState x').1 [MOD 2 ^ j] ∧
        (extState x).2 ≡ (extState x').2 [MOD 2 ^ j]))

/-- THEOREM 2, "hence the depth-j Nerode classes of live prefixes
biject with the reachable states mod 2^j". -/
def classesBiject : Prop :=
  ∀ j : ℕ, Nonempty (nerodeClasses j ≃ reachMod j)

/-- THEOREM 2, "whose number saturates at exactly ord_{2^j}(3) * 2^j". -/
def saturation : Prop :=
  ∀ j : ℕ, Nat.card (reachMod j) = orderOf (3 : ZMod (2 ^ j)) * 2 ^ j

/-- THEOREM 2, "— equal to 2^{2j-2} for j >= 3, and to 2, 8 for
j = 1, 2": the values of `ord_{2^j}(3) * 2^j` and of the count. -/
def saturationValues : Prop :=
  (∀ j : ℕ, 3 ≤ j → orderOf (3 : ZMod (2 ^ j)) * 2 ^ j = 2 ^ (2 * j - 2)) ∧
    orderOf (3 : ZMod (2 ^ 1)) * 2 ^ 1 = 2 ∧ orderOf (3 : ZMod (2 ^ 2)) * 2 ^ 2 = 8 ∧
    (∀ j : ℕ, 3 ≤ j → Nat.card (reachMod j) = 2 ^ (2 * j - 2)) ∧
    Nat.card (reachMod 1) = 2 ∧ Nat.card (reachMod 2) = 8

/-- The full claim: the well-definedness of the coding relation, its
non-regularity, and the exact depth-j resolution with its bijection,
saturation count and values. -/
def statement : Prop :=
  parityDependsOnPrefix ∧ vBitAnyRepresentative ∧ notRegular ∧ depthResolution ∧
    classesBiject ∧ saturation ∧ saturationValues

end Collatz.L69
