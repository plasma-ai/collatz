/-
Collatz/Wall/L209_WordOnlyKill/Statement.lean -- the statement of
claim L209 (word-only wholesale kill + separation).

Wiki claim: wiki/theory/wall/wallb/d4_d5/L209_word_only_kill.
Statement field: Charter family at odd prime power q, sign c in {+1, -1}, under
the conventions of L206 (the shared `tools` package fixes the
definitions); the dsc1 kill families CLIMB, DESC, JUMP_X1, JUMP_X
and the recession template (C1)-(C4) are L167's (bare cite,
consumed as the committed kill). THEOREM A (word-only subclass
kill). Call an s2 pi-machine observable WORD-ONLY if its output
is a function of the window's letter/parity word alone. All four
kill families have (t, w)-CONSTANT window words: CLIMB 1^K, DESC
0^K, JUMP_X1 0^K, JUMP_X 0^{K-1}1 in parity letters (K = 5;
machine-verified across the grids, t <= 601, both jump
directions -- the t-jumps move the value potentials nu_2(x+1),
nu_2(x) while fixing the window word). Hence every word-only
output is constant along the anchor family and both jump
directions: its response is affine with ZERO direction
coefficients, the recession inequalities (C1)-(C4) hold with the
observable contributing nothing, and the dsc1 LP combination
closes verbatim (0 <= -L_3 < 0). The word-only subclass FAILS
the bar at the pre-test, wholesale. General-q leg: the q-adapted
climb anchors (the -(q-2)^{-1} mod 2^t progressions) have
constant letter word 1^8 at q in {3, 5, 9}, with the per-step
gain restated as L_q - 1 per the standing rule. THEOREM B
(separation). The 1-state read-once FIRST-LETTER machine
M(V) = e_0 does NOT factor through (r, E). Realized witness
pairs, machine-replayed: forward at q = 3: x = 9 (word (2, 1))
vs x = 11 (word (1, 2)), both (r, E) = (2, 3); q = 5: 7 vs 9;
q = 9: 11 vs 13 (same words); INTO-1 at q = 3, c = +1 (pair
convention, interior values > 1): 227 -> 341 -> 1 (ORBIT word
(1, 10)) vs 213 -> 5 -> 1 (ORBIT word (7, 4)), both
(r, E) = (2, 11), e_0 = 1 vs 7. M is minimal in the state-count
sense: 0-state (constant-output) machines factor trivially.
TERRAIN CONCLUSION. s2's index set strictly exceeds (r, E)
(Theorem B) yet its word-only core is bar-dead (Theorem A):
(r, E)-factoring was never the operative death test --
VALUE-BLINDNESS is. The live residue is machines coupling word
STATE to value/realization data, which is exactly the s1
completion-reader frame; the scoped classification duty applies
to any such build [map: charter family, INTO-1 odd domain, ORBIT
words, per L206]

Rendering notes:

* Theorem A's window words are parity words of the honest 2-branch
  map `collatzT` (the kill's committed domain, q = 3):
  `windowWord K x` lists `parityVec x i = T^i(x) mod 2` for `i < K`
  (1 marks an odd step). The families are those of the card's proof
  and of L167: CLIMB `2^t(2w+1) - 1`, DESC `2^t(2w+1)`, JUMP_X1
  `2^K(2^t(2w+1) - 1)`, JUMP_X `2^(K-1) z` with `z` odd,
  `3z + 1 = 2^(t+1) w~`, `w~` odd (`JumpXInterior`). The words are
  stated for every window length `K` (CLIMB at `t ≥ K + 1`, DESC at
  `t ≥ K`, the jump families at every member), which contains the
  committed `K = 5`; the grid verification `t ≤ 601` is an instance.
  That the JUMP_X interior point exists at every `t` is
  `jumpXInteriorExists`.
* "The t-jumps move the value potentials" is `jumpsMoveValues`: the
  window of a JUMP_X1 member ends at the CLIMB point `2^t(2w+1) - 1`
  with `ν₂(x+1) = t`, that of a JUMP_X member at `2^t w~` with
  `ν₂(x) = t`.
* A word-only observable is any `Φ : List ℕ → ℝ` read on the
  parity word of length `N` of the point where the potential is
  evaluated; `N` is free (the card's window is `N = K`), and a finite
  linear combination of word-only outputs is again such a `Φ`. Its
  response on a window is `Φ(word(T^K x)) - Φ(word(x))`, the
  increment it adds to a potential's window increment. "Constant
  along the anchor family and both jump directions ... ZERO direction
  coefficients" is `wordOnlyResponse`: the response vanishes on
  CLIMB and DESC (so it adds nothing to the base inequalities C1, C2)
  and takes one value on all members of each jump family (zero
  coefficient in `t` and in `w`), past a threshold depending on
  `K, N`.
* "The bar" is L167's decrease test for the honest map, read with
  L167's own definitions (`Collatz.L167.Marf`, `LegalForms`): the
  word-only subclass fails it when no MARF potential augmented by a
  word-only term, `R(x) + Φ(word_N(x))`, is δ-valid above any `n0`
  at any template `(K ≥ 1, m, U)` (`wordOnlyKill`). The LP
  combination `0 ≤ -L_3 < 0` and "at the pre-test, wholesale" name
  the proof route (the committed kill), not further parts. Reading
  the word-only output as a window-increment term
  `ΔR(x) + Φ(word(x))` instead would make the claim false (at
  `K = 1` the term `-[x odd]` pays the climb gain of `log₂ x`), and
  the card's proof only supports the potential reading, in which the
  observable's increment vanishes on CLIMB and DESC.
* The general-q leg reads letters of the odd charter map
  `v ↦ (qv + c)/2^e`, `e = ν₂(qv + c)` (`letter`, `oddStep`,
  `letterAt`, `letterWord`; values over ℤ). The anchors are the
  integers `x` with `2^t ∣ (q-2)x + 1`, i.e. `x ≡ -(q-2)^(-1)`
  (mod 2^t), at `c = +1`; `generalQClimb` gives letter word `1^m`
  for every `m ≤ t - 1` and every odd `q`, which contains the
  committed `1^8` (at `t ≥ 9`) at `q ∈ {3, 5, 9}`. "The per-step
  gain restated as L_q - 1 per the standing rule" is a convention
  remark, not a part.
* A machine is identified with its output function `M : List ℕ → α`
  on ORBIT words. It factors through `(r, E)` on the forward windows
  of the charter map at `(q, +1)` when some `g` gives
  `M(word) = g(r, E)` on every window of length `r ≥ 1` from a
  positive odd start (`FactorsForward`), and on INTO-1 chains at
  `(3, +1)` when the same holds on every realized chain
  (`Collatz.Realized`, the shared chains layer: every value odd,
  `v_r = 1`, full extraction) of length `r ≥ 1` with interior values
  `> 1` (`FactorsInto1`). The first-letter machine is
  `firstLetter = List.headD · 0` (`e_0` on nonempty words).
* Theorem B is `separation`: the four witness pairs' words (whose
  equal sums give the equal `(r, E)`), the two INTO-1 chains as
  realized chains, and non-factoring of `firstLetter` on each of the
  four domains. "0-state (constant-output) machines factor trivially"
  is `constantFactors`, at every `q` and output type.
* The terrain conclusion and the classification duty are commentary
  on Theorems A and B, not parts.
-/
import Mathlib
import Collatz.Core
import Collatz.Wall.Common
import Collatz.G0Cycles.L167_MarfNoDecreaseCertificate.Statement

namespace Collatz.L209

/-! ### Theorem A: window words of the kill families -/

/-- The `K`-window parity word of `x` under `T`: `T^i(x) mod 2` for
`i < K`, in orbit order (1 marks an odd step). -/
def windowWord (K x : ℕ) : List ℕ :=
  (List.range K).map (parityVec x)

/-- CLIMB start `2^t(2w+1) - 1`. -/
def climb (t w : ℕ) : ℕ :=
  2 ^ t * (2 * w + 1) - 1

/-- DESC start `2^t(2w+1)`. -/
def desc (t w : ℕ) : ℕ :=
  2 ^ t * (2 * w + 1)

/-- JUMP_X1 start `2^K(2^t(2w+1) - 1)`. -/
def jumpX1 (K t w : ℕ) : ℕ :=
  2 ^ K * climb t w

/-- The JUMP_X interior point at jump depth `t`: `z` odd with
`3z + 1 = 2^(t+1) w~`, `w~` odd; the JUMP_X start is `2^(K-1) z`. -/
def JumpXInterior (t z w' : ℕ) : Prop :=
  Odd z ∧ Odd w' ∧ 3 * z + 1 = 2 ^ (t + 1) * w'

/-- "All four kill families have (t, w)-CONSTANT window words: CLIMB
1^K, DESC 0^K, JUMP_X1 0^K, JUMP_X 0^{K-1}1 in parity letters". -/
def familyWords : Prop :=
  (∀ K t w : ℕ, K + 1 ≤ t → windowWord K (climb t w) = List.replicate K 1) ∧
  (∀ K t w : ℕ, K ≤ t → windowWord K (desc t w) = List.replicate K 0) ∧
  (∀ K t w : ℕ, windowWord K (jumpX1 K t w) = List.replicate K 0) ∧
  (∀ K t z w' : ℕ, 1 ≤ K → JumpXInterior t z w' →
    windowWord K (2 ^ (K - 1) * z) = List.replicate (K - 1) 0 ++ [1])

/-- The JUMP_X interior point exists at every jump depth `t`. -/
def jumpXInteriorExists : Prop :=
  ∀ t : ℕ, ∃ z w' : ℕ, JumpXInterior t z w'

/-- "The t-jumps move the value potentials nu_2(x+1), nu_2(x)": the
`K`-window of a JUMP_X1 member ends `t` deep in `ν₂(x+1)`, that of a
JUMP_X member `t` deep in `ν₂(x)`. -/
def jumpsMoveValues : Prop :=
  (∀ K t w : ℕ, collatzT^[K] (jumpX1 K t w) = climb t w ∧
    padicValNat 2 (climb t w + 1) = t) ∧
  (∀ K t z w' : ℕ, 1 ≤ K → JumpXInterior t z w' →
    collatzT^[K] (2 ^ (K - 1) * z) = 2 ^ t * w' ∧ padicValNat 2 (2 ^ t * w') = t)

/-- The response of the word-only observable `Φ` (read on parity
words of length `N`) on the `K`-window from `x`: its increment
`Φ(word(T^K x)) - Φ(word(x))`. -/
def response (K N : ℕ) (Φ : List ℕ → ℝ) (x : ℕ) : ℝ :=
  Φ (windowWord N (collatzT^[K] x)) - Φ (windowWord N x)

/-- "Every word-only output is constant along the anchor family and
both jump directions: its response is affine with ZERO direction
coefficients": zero on CLIMB and DESC, one value along each jump
family, past a threshold. -/
def wordOnlyResponse : Prop :=
  ∀ K N : ℕ, ∀ Φ : List ℕ → ℝ, ∃ T0 : ℕ,
    (∀ t w : ℕ, T0 ≤ t → response K N Φ (climb t w) = 0) ∧
    (∀ t w : ℕ, T0 ≤ t → response K N Φ (desc t w) = 0) ∧
    (∀ t t' w w' : ℕ, T0 ≤ t → T0 ≤ t' →
      response K N Φ (jumpX1 K t w) = response K N Φ (jumpX1 K t' w')) ∧
    (∀ t t' z z' v v' : ℕ, 1 ≤ K → T0 ≤ t → T0 ≤ t' →
      JumpXInterior t z v → JumpXInterior t' z' v' →
      response K N Φ (2 ^ (K - 1) * z) = response K N Φ (2 ^ (K - 1) * z'))

/-- "The word-only subclass FAILS the bar ... wholesale": at every
template `(K ≥ 1, m, U)` and every word-only observable `Φ` on words
of every length `N`, no MARF potential `R` augmented by `Φ`,
`R(x) + Φ(word_N(x))`, is δ-valid above any `n0` for `T`. -/
def wordOnlyKill : Prop :=
  ∀ K m N : ℕ, ∀ U : Finset (ℤ × ℤ), ∀ Φ : List ℕ → ℝ,
    1 ≤ K → L167.LegalForms U →
    ¬ ∃ (R : L167.Marf m) (δ : ℝ) (n0 : ℕ), 0 < δ ∧
      ∀ x : ℕ, n0 ≤ x →
        (R.eval U (collatzT^[K] x) + Φ (windowWord N (collatzT^[K] x))) -
          (R.eval U x + Φ (windowWord N x)) ≤ -δ

/-! ### The odd charter map and its letter words -/

/-- The letter `e = ν₂(qv + c)` of the odd charter map at `v`. -/
def letter (q c v : ℤ) : ℕ :=
  padicValInt 2 (q * v + c)

/-- The odd charter map `v ↦ (qv + c)/2^e` with full extraction. -/
def oddStep (q c v : ℤ) : ℤ :=
  (q * v + c) / 2 ^ letter q c v

/-- The `i`-th letter `e_i` of the forward orbit of `v`. -/
def letterAt (q c v : ℤ) (i : ℕ) : ℕ :=
  letter q c ((oddStep q c)^[i] v)

/-- The ORBIT word `(e_0, ..., e_{r-1})` of the first `r` steps. -/
def letterWord (q c v : ℤ) (r : ℕ) : List ℕ :=
  (List.range r).map (letterAt q c v)

/-- "General-q leg: the q-adapted climb anchors (the -(q-2)^{-1} mod
2^t progressions) have constant letter word 1^8": at every odd `q`,
every anchor `x` with `2^t ∣ (q-2)x + 1` has letter word `1^m` for
every window `m ≤ t - 1`. -/
def generalQClimb : Prop :=
  ∀ q : ℤ, Odd q → ∀ t : ℕ, ∀ x : ℤ, 2 ^ t ∣ (q - 2) * x + 1 →
    ∀ m : ℕ, m + 1 ≤ t → letterWord q 1 x m = List.replicate m 1

/-! ### Theorem B: separation -/

/-- `M` factors through `(r, E)` on the forward windows of the charter
map at `(q, +1)` from positive odd starts. -/
def FactorsForward {α : Type} (q : ℤ) (M : List ℕ → α) : Prop :=
  ∃ g : ℕ → ℕ → α, ∀ x : ℤ, 0 < x → Odd x → ∀ r : ℕ, 1 ≤ r →
    M (letterWord q 1 x r) = g r (letterWord q 1 x r).sum

/-- `M` factors through `(r, E)` on the realized INTO-1 chains at
`(3, +1)` of length `r ≥ 1` with interior values `> 1`. -/
def FactorsInto1 {α : Type} (M : List ℕ → α) : Prop :=
  ∃ g : ℕ → ℕ → α, ∀ r : ℕ, ∀ v e : ℕ → ℕ, 1 ≤ r → Realized 1 r v e →
    (∀ i < r, 1 < v i) → M ((List.range r).map e) = g r (wE e r)

/-- The first-letter machine `M(V) = e_0`. -/
def firstLetter (w : List ℕ) : ℕ :=
  w.headD 0

/-- THEOREM B: the realized witness pairs and the non-factoring of the
first-letter machine through `(r, E)` on each domain. -/
def separation : Prop :=
  letterWord 3 1 9 2 = [2, 1] ∧ letterWord 3 1 11 2 = [1, 2] ∧
  letterWord 5 1 7 2 = [2, 1] ∧ letterWord 5 1 9 2 = [1, 2] ∧
  letterWord 9 1 11 2 = [2, 1] ∧ letterWord 9 1 13 2 = [1, 2] ∧
  Realized 1 2 (fun i => [227, 341, 1].getD i 1) (fun i => [1, 10].getD i 0) ∧
  Realized 1 2 (fun i => [213, 5, 1].getD i 1) (fun i => [7, 4].getD i 0) ∧
  ¬ FactorsForward 3 firstLetter ∧ ¬ FactorsForward 5 firstLetter ∧
  ¬ FactorsForward 9 firstLetter ∧ ¬ FactorsInto1 firstLetter

/-- "0-state (constant-output) machines factor trivially". -/
def constantFactors : Prop :=
  ∀ (α : Type) (k : α), (∀ q : ℤ, FactorsForward q (fun _ => k)) ∧
    FactorsInto1 (fun _ => k)

/-- The full claim: Theorem A (the family words, the JUMP_X interior
points, the value jumps, the zero-coefficient responses, the
wholesale kill, the general-q climb words) and Theorem B (separation
with its minimality). -/
def statement : Prop :=
  familyWords ∧ jumpXInteriorExists ∧ jumpsMoveValues ∧ wordOnlyResponse ∧
    wordOnlyKill ∧ generalQClimb ∧ separation ∧ constantFactors

end Collatz.L209
