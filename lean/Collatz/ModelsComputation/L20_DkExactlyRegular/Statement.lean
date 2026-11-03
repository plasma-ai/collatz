/-
Collatz/ModelsComputation/L20_DkExactlyRegular/Statement.lean -- the
statement of claim L20 (D_k exactly regular).

Wiki claim: wiki/theory/models_computation/L20_dk_exactly_regular.
Statement field: Fix the shortcut map T on Z_{>=1}: T(n) = n/2 for even n,
(3n + 1)/2 for odd n, and let sigma(n) be its stopping time, the
least j >= 1 with T^j(n) < n (sigma(1) is undefined: the orbit of
1 is 1, 2, 1, ... and never drops below 1, so 1 belongs to no
D_k). Fix k >= 1 and let D_k = {n >= 1 : sigma(n) <= k}. Encode
each n >= 1 as its LSB-first canonical base-2 word: the word
b_0 b_1 ... b_{L-1} over {0, 1} with n = sum_i b_i 2^i and last
letter b_{L-1} = 1. THEOREM: the set of LSB-first canonical
encodings of the members of D_k is a regular language, EXACTLY —
the representation is an equality of sets, with no finite
exceptional set added or discarded — and a complete DFA for it is
effectively constructible from k. Moreover, writing each residue
class c mod 2^k as {n : n = c + m 2^k, m >= 0}, membership
collapses per class to n in D_k iff n's class has a dip level (a
level j <= k whose length-j parity prefix p, with a_p ones, has
d_p = 2^j - 3^{a_p} > 0; _proof.md Step 1) and n >= N_c (the least
descent threshold N_p over the class's dip levels; Step 3), with
effective high-part threshold M_c = max(0, ceil((N_c - c)/2^k));
for every even k <= 18 and every class c with a dip level, M_c is
0 or 1. For even k = 2..18 the minimal complete-DFA state counts
(dead state included) are exactly 5, 7, 10, 25, 38, 75, 118, 352,
645. Scope: the step data (3, +1) only; no assertion for cousin
step data, and no assertion about minimal sizes at odd k. [map:
shortcut T]

Rendering notes:

* T is Core's `collatzT` on ℕ; sigma is Core's `stoppingTime`, whose
  junk value `sInf ∅ = 0` is excluded by carrying the definedness
  `(stoppingTimeSet n).Nonempty` ("sigma(n) is defined") into `D_k`:
  `descentSet k = {n | 1 ≤ n ∧ sigma(n) defined ∧ sigma(n) ≤ k}`.
  The parenthetical on sigma(1) is the part `sigmaOneUndefined`: the
  orbit of 1 alternates 1, 2 (`T^[2i] 1 = 1`, `T^[2i+1] 1 = 2`), no
  positive step count drops below 1, and 1 lies in no `D_k`.
* Letters are `Fin 2`; a word is `List (Fin 2)` read left to right,
  its head the LSB `b_0`. `wordVal` is the Horner form
  `b_0 + 2 (b_1 + 2 (...))` of `sum_i b_i 2^i`. "w is the canonical
  encoding of n" is `IsEncodingOf w n`: `wordVal w = n` and the last
  letter is 1 (`w.getLast? = some 1`, which also excludes the empty
  word). That each `n ≥ 1` has exactly one such word -- the
  presupposition of "its ... word" -- is the part `encodingUnique`.
* The language is `encLang k = {w | ∃ n ∈ D_k, IsEncodingOf w n}`;
  "regular" is Mathlib's `Language.IsRegular` (a DFA with a finite
  state type whose accepted language EQUALS `encLang k`, so no finite
  exceptional set enters). Both regularity parts quantify over every
  `k ≥ 1`.
* A complete DFA is `CompleteDFA N`: states `Fin N`, a total
  transition `step : Fin N → Fin 2 → Fin N`, a Boolean acceptance and
  a start state; its language `lang` accepts `w` iff the run (a left
  fold over `w`) ends accepting. "Effectively constructible from k" is
  `dfaConstructible`: one function `k ↦ (N, M)` producing, for every
  `k ≥ 1`, a complete DFA for `encLang k`. A Lean proposition cannot
  certify effectiveness; the proof's witness is an explicit
  construction from computable definitions (no choice).
* The class data are read at the class representative `c < 2^k`: the
  length-j parity prefix p of the class is `v_i = parityVec c i`
  (`i < j`), `a_p` is Core's `oddSteps c j`, and `rho_p` is
  `prefixRho c j`, the recursion rho = 0, rho' = 3^v rho + v 2^i of
  _proof.md Step 0. That the prefix is a class invariant (Step 0's
  Terras bijection: every `n ≡ c mod 2^k` has the same first `k`
  parities) is the part `classPrefixInvariant`.
* `d_p` is `dipGap c j : ℤ`; "a dip level" is `IsDipLevel k c j`
  (`j ≤ k` and `0 < d_p`; level 0 has `d = 0` and is never one);
  `N_p = floor(rho_p / d_p) + 1` of _proof.md Step 1 is
  `descentThreshold c j : ℤ` (floor over ℚ). `N_c`, the least `N_p`
  over the dip levels, is `classThreshold k c : ℕ` (every `N_p ≥ 1` at
  a dip level), an `sInf` over ℕ whose junk value 0 at classes without
  a dip level is never read: every clause using `N_c` carries
  `HasDipLevel k c`. `M_c` is `highThreshold k c : ℤ`, the literal
  `max 0 ⌈(N_c - c) / 2^k⌉` over ℚ.
* `classCollapse` states, for every `k ≥ 1`, class `c < 2^k` and high
  part `m ≥ 0`, both forms of the collapse for `n = c + m 2^k`:
  `n ∈ D_k ↔ (dip level ∧ N_c ≤ n)` and, the "effective high-part
  threshold" reading, `n ∈ D_k ↔ (dip level ∧ M_c ≤ m)`. At `c = 0`
  the member `m = 0` is `n = 0`, outside `D_k`, and both right sides
  are false there.
* `thresholdCensus`: for every even `k` with `1 ≤ k ≤ 18` (that is
  k = 2, 4, ..., 18) and every class `c < 2^k` with a dip level,
  `M_c = 0 ∨ M_c = 1`.
* "Minimal complete-DFA state count (dead state included)" is
  `minStates L`, the least `N` such that some `CompleteDFA N`
  recognizes `L` (every state counted, so a dead state, if the minimal
  machine has one, is included; an `sInf` over ℕ, attained since the
  language is regular). `minimalCounts` gives the nine exact values at
  k = 2, 4, ..., 18. Nothing is stated for odd k or for cousin step
  data.
-/
import Collatz.Core
import Mathlib.Computability.DFA
import Mathlib.Algebra.Order.Floor.Ring
import Mathlib.Data.Rat.Floor

namespace Collatz.L20

/-! ## The descent set D_k -/

/-- `D_k = {n >= 1 : sigma(n) <= k}`, with sigma the stopping time of
the shortcut map, required to be defined (`stoppingTimeSet n`
nonempty). -/
def descentSet (k : ℕ) : Set ℕ :=
  {n | 1 ≤ n ∧ (stoppingTimeSet n).Nonempty ∧ stoppingTime n ≤ k}

/-! ## LSB-first canonical encodings -/

/-- The value `sum_i b_i 2^i` of an LSB-first word, in Horner form. -/
def wordVal : List (Fin 2) → ℕ
  | [] => 0
  | b :: w => b.val + 2 * wordVal w

/-- `w` is the LSB-first canonical base-2 word of `n`: its value is `n`
and its last letter is 1. -/
def IsEncodingOf (w : List (Fin 2)) (n : ℕ) : Prop :=
  wordVal w = n ∧ w.getLast? = some 1

/-- The set of LSB-first canonical encodings of the members of
`D_k`. -/
def encLang (k : ℕ) : Language (Fin 2) :=
  {w | ∃ n ∈ descentSet k, IsEncodingOf w n}

/-! ## Complete DFAs and minimal state counts -/

/-- A complete DFA over {0, 1} with state space `Fin N`: a total
transition function, Boolean acceptance and a start state. -/
structure CompleteDFA (N : ℕ) where
  step : Fin N → Fin 2 → Fin N
  accept : Fin N → Bool
  start : Fin N

/-- The language of a complete DFA: the words whose run from the start
state ends in an accepting state. -/
def CompleteDFA.lang {N : ℕ} (M : CompleteDFA N) : Language (Fin 2) :=
  {w | M.accept (w.foldl M.step M.start) = true}

/-- The minimal complete-DFA state count of `L`: the least `N` such
that some complete DFA with `N` states (dead state included)
recognizes `L`. -/
noncomputable def minStates (L : Language (Fin 2)) : ℕ :=
  sInf {N | ∃ M : CompleteDFA N, M.lang = L}

/-! ## Class data: parity prefixes, dip levels and thresholds -/

/-- `rho_p` of the length-`j` parity prefix of `c`: rho = 0 on the
empty prefix, and appending the letter `v_i` at position `i` gives
`3^{v_i} rho + v_i 2^i`. -/
def prefixRho (c : ℕ) : ℕ → ℕ
  | 0 => 0
  | i + 1 => 3 ^ parityVec c i * prefixRho c i + parityVec c i * 2 ^ i

/-- `d_p = 2^j - 3^{a_p}` of the length-`j` parity prefix of `c`. -/
def dipGap (c j : ℕ) : ℤ :=
  2 ^ j - 3 ^ oddSteps c j

/-- `j` is a dip level of the class of `c` at level `k`: `j <= k` and
`d_p > 0`. -/
def IsDipLevel (k c j : ℕ) : Prop :=
  j ≤ k ∧ 0 < dipGap c j

/-- The class of `c` has a dip level. -/
def HasDipLevel (k c : ℕ) : Prop :=
  ∃ j, IsDipLevel k c j

/-- The descent threshold `N_p = floor(rho_p / d_p) + 1`. -/
def descentThreshold (c j : ℕ) : ℤ :=
  ⌊(prefixRho c j : ℚ) / dipGap c j⌋ + 1

/-- `N_c`: the least descent threshold `N_p` over the dip levels of the
class of `c`. -/
noncomputable def classThreshold (k c : ℕ) : ℕ :=
  sInf {N | ∃ j, IsDipLevel k c j ∧ (N : ℤ) = descentThreshold c j}

/-- The effective high-part threshold
`M_c = max(0, ceil((N_c - c) / 2^k))`. -/
noncomputable def highThreshold (k c : ℕ) : ℤ :=
  max 0 ⌈((classThreshold k c : ℚ) - c) / 2 ^ k⌉

/-! ## The statement parts -/

/-- "(sigma(1) is undefined: the orbit of 1 is 1, 2, 1, ... and never
drops below 1, so 1 belongs to no D_k)". -/
def sigmaOneUndefined : Prop :=
  (∀ i : ℕ, collatzT^[2 * i] 1 = 1 ∧ collatzT^[2 * i + 1] 1 = 2) ∧
    ¬ (stoppingTimeSet 1).Nonempty ∧ ∀ k : ℕ, 1 ∉ descentSet k

/-- "Encode each n >= 1 as its LSB-first canonical base-2 word": each
`n ≥ 1` has exactly one canonical encoding. -/
def encodingUnique : Prop :=
  ∀ n : ℕ, 1 ≤ n → ∃! w : List (Fin 2), IsEncodingOf w n

/-- THEOREM: "the set of LSB-first canonical encodings of the members
of D_k is a regular language, EXACTLY". -/
def exactlyRegular : Prop :=
  ∀ k : ℕ, 1 ≤ k → (encLang k).IsRegular

/-- "and a complete DFA for it is effectively constructible from k". -/
def dfaConstructible : Prop :=
  ∃ build : ℕ → (N : ℕ) × CompleteDFA N, ∀ k : ℕ, 1 ≤ k → (build k).2.lang = encLang k

/-- The class prefix is well defined (_proof.md Step 0): every member
of the class of `c` mod `2^k` has the same first `k` parities. -/
def classPrefixInvariant : Prop :=
  ∀ k c n : ℕ, n % 2 ^ k = c % 2 ^ k → ∀ i < k, parityVec n i = parityVec c i

/-- "Moreover, ... membership collapses per class to n in D_k iff n's
class has a dip level and n >= N_c, with effective high-part threshold
M_c". -/
def classCollapse : Prop :=
  ∀ k : ℕ, 1 ≤ k → ∀ c : ℕ, c < 2 ^ k → ∀ m : ℕ,
    (c + m * 2 ^ k ∈ descentSet k ↔
        HasDipLevel k c ∧ classThreshold k c ≤ c + m * 2 ^ k) ∧
      (c + m * 2 ^ k ∈ descentSet k ↔ HasDipLevel k c ∧ highThreshold k c ≤ m)

/-- "for every even k <= 18 and every class c with a dip level, M_c is
0 or 1". -/
def thresholdCensus : Prop :=
  ∀ k : ℕ, 1 ≤ k → Even k → k ≤ 18 → ∀ c : ℕ, c < 2 ^ k → HasDipLevel k c →
    highThreshold k c = 0 ∨ highThreshold k c = 1

/-- "For even k = 2..18 the minimal complete-DFA state counts (dead
state included) are exactly 5, 7, 10, 25, 38, 75, 118, 352, 645". -/
def minimalCounts : Prop :=
  minStates (encLang 2) = 5 ∧ minStates (encLang 4) = 7 ∧
    minStates (encLang 6) = 10 ∧ minStates (encLang 8) = 25 ∧
    minStates (encLang 10) = 38 ∧ minStates (encLang 12) = 75 ∧
    minStates (encLang 14) = 118 ∧ minStates (encLang 16) = 352 ∧
    minStates (encLang 18) = 645

/-- The full claim: sigma(1) undefined, the canonical encoding, exact
regularity of every `D_k` with a constructible complete DFA, the
class-prefix invariance, the per-class collapse with its thresholds,
the `M_c ∈ {0, 1}` census and the nine minimal state counts. -/
def statement : Prop :=
  sigmaOneUndefined ∧ encodingUnique ∧ exactlyRegular ∧ dfaConstructible ∧
    classPrefixInvariant ∧ classCollapse ∧ thresholdCensus ∧ minimalCounts

end Collatz.L20
