/-
Collatz/ModelsComputation/L5261_ClockChargeCutObstructions/Statement.lean --
the statement of claim L5261 (clock and odd-count charges, resolved merger
classes, and the excluded minus-one and negative fractional cuts).

Wiki claim: wiki/theory/models_computation/source_elimination/L5261_clock_charge_cut_obstructions.
Statement field: Let T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n, q_t(x) count odd letters
in the first t steps, and for each positive x reaching 1 let
H(x)=tau(x)-2*kappa(x), with first hitting time tau and its odd count kappa.
For resolved x,y and prescribed integers Delta,a, there are t,r>=0 with
T^t(x)=T^r(y), t-r=Delta and q_t(x)-q_r(y)=a if and only if
H(x)-H(y)=Delta-2a. For n=2^B C-5, B=3l+1, l>=1, C positive odd and 3|n, an
actual incoming word of length r and k odd letters meeting at original time t
has terminal affine shadow beta=p-2^e*3^a*C, where e=B+r-t and a=q_t(n)-k; its
reduced denominator is exactly 2^max(0,-e)*3^max(0,-a). Final integrality of a
fixed inverse word from a positive integer meeting forces all intermediate
positive-integer parity guards. For t=B+h with h>=1, the exact dyadic h-cut
means reversing h letters; write s for the exponent of three in its remaining
source coefficient. An integer shadow -1 reached after that cut and j>=1
further inverse letters has odd head 2^j*3^(s-j)*C-1, 1<=j<=s, in the
canonical fiber p_s=2^s*C-1 of rank 2^s*C. For resolved n and p_s its
occurrence at some clock is equivalent to H(n)-H(p_s)=B-s. The strictly paying
odd range is 1<=s<=3l. For (l,C)=(1,5) and (3,1175), none of these paying odd
minus-one classes occurs at any clock, and no negative ternary-fractional
exact h-cut (e=0,a<0,beta<0) occurs at any clock. Even h-cuts, other shadows
and longer incoming words with e>0 are not excluded.

Rendering notes:

* The map is the corpus shortcut map `collatzT`; `q t x` counts the odd
  letters among its first `t` steps (`i < t` with `T^i x` odd). "Resolved"
  is `0 < x` and `ReachesOne collatzT x`; `tau` is the least hitting time
  (`sInf`, only used on resolved points) and `H x = tau x - 2 * kappa x`
  in `ℤ`.
* Part `clockCharge` is the displayed equivalence, over `Δ a : ℤ`, with
  the meeting `T^t x = T^r y` for naturals `t r`.
* The family `n = 2^B C - 5`, `B = 3 l + 1`, `l ≥ 1`, `C` positive odd,
  `3 ∣ n` is `Family l C n` (with `n + 5 = 2^B C` to avoid truncated
  subtraction). `3 ∣ n` forces `3 ∤ C`, so `gcd(C, 6) = 1`.
* "An actual incoming word of length `r` with `k` odd letters meeting at
  original time `t`" is a positive integer `p` with `T^t n = T^r p`: the
  word is the actual parity word of the first `r` steps of `p` and
  `k = q r p`. Its terminal affine shadow is `shadow`, the rational
  `p - 2^e 3^a C` with `e = B + r - t` and `a = q t n - k` (integer
  exponents, `zpow` in `ℚ`); the displayed formula is the definition of
  the shadow. `shadowDenominator` states the exact reduced denominator
  `2^max(0,-e) 3^max(0,-a)` as `Rat.den`.
* "Final integrality ... forces all intermediate positive-integer parity
  guards" is `guards`: an inverse word is a `List Bool` (`false` = E,
  `x ↦ 2x`; `true` = O, `x ↦ (2x - 1)/3`) run over `ℚ` from a positive
  natural `m`. If the final value is an integer then the final value is a
  positive natural, and for every letter the value before and after are
  positive naturals, with the O guard "input ≡ 2 mod 3 and output odd"
  and the E guard "output even".
* An exact h-cut at `t = B + h`, `h ≥ 1`, is a meeting with `r = h` (so
  `e = 0`). `oddHead` reads "an integer shadow -1 reached after the h-cut
  and `j ≥ 1` further inverse letters" as a meeting at `t = B + h` with
  head `p` of incoming length `r = h + j` whose full shadow is `-1`. The
  exponent `s` of three in the remaining source coefficient of the h-cut
  is `q t n` minus the odd letters among the `h` reversed letters, the
  last `h` of the `r` letters of `p`, i.e. `q r p - q j p`. The conclusion
  gives `1 ≤ j ≤ s`, `p` odd, the odd head `p + 1 = 2^j 3^(s-j) C`, and
  membership in the canonical fiber of `p_s = 2^s C - 1` as equal
  `burstAddr` (corpus claim L5150's address `pi`) and canonical rank
  `rank p = 2^k v` for `pi(p) = (k, v)`, equal to `2^s C`, together with
  `p = T^(s-j) p_s` (`p_s` reaches `p` after `s - j` initial odd letters).
* The occurrence of the minus-one class at `s` (`MinusOne`) is a merger of
  `n` at a clock `t > B` (an h-cut with `h ≥ 1`) with the canonical
  companion `p_s = 2^s C - 1`, with full shadow `-1`; `minusOneIff` states
  the equivalence with `H n - H p_s = B - s` for `s ≥ 1` and resolved `n`,
  `p_s`.
* "Strictly paying" is canonical rank `2^s C` below the source rank
  `n + 1`; `payingRange` states that for `s ≥ 1` this is `s ≤ 3 l`, that
  in that range `2^s C < 8 (n + 1) / 9`, and that for `s ≥ B` the rank
  exceeds `n + 1`.
* `finiteExclusions` covers `(l, C) = (1, 5)` and `(3, 1175)` (for which
  `n = 75` and `n = 1203195`): no `s` with `1 ≤ s ≤ 3 l` has `MinusOne`
  at any clock, and no exact h-cut (`t = B + h`, `h ≥ 1`, `r = h`, so
  `e = 0`) with `a = q t n - q r p < 0` and shadow `< 0` exists for any
  `h` and positive integer `p`.
* The closing sentence "Even h-cuts, other shadows and longer incoming
  words with e > 0 are not excluded" is a scope disclaimer, not an
  assertion about the mathematics, and has no clause here.
-/
import Collatz.Core
import Mathlib
import Collatz.ModelsComputation.L5150_PositiveCoreReduction.Statement

namespace Collatz.L5261

/-- `q_t(x)`: the number of odd letters in the first `t` steps of `x`
under the shortcut map. -/
def q (t x : ℕ) : ℕ :=
  ((Finset.range t).filter fun i => collatzT^[i] x % 2 = 1).card

/-- A resolved point: a positive integer whose orbit reaches 1. -/
def Resolved (x : ℕ) : Prop :=
  0 < x ∧ ReachesOne collatzT x

/-- The first hitting time `tau(x)` of 1. -/
noncomputable def tau (x : ℕ) : ℕ :=
  sInf {t | collatzT^[t] x = 1}

/-- The odd count `kappa(x) = q_tau(x)(x)` of the first hitting time. -/
noncomputable def kappa (x : ℕ) : ℕ :=
  q (tau x) x

/-- `H(x) = tau(x) - 2 kappa(x)`. -/
noncomputable def H (x : ℕ) : ℤ :=
  (tau x : ℤ) - 2 * kappa x

/-- Clock and odd-count balance: a meeting with clock difference `Δ` and
odd-count difference `a` exists iff `H(x) - H(y) = Δ - 2a`. -/
def clockCharge : Prop :=
  ∀ x y : ℕ, Resolved x → Resolved y → ∀ Δ a : ℤ,
    (∃ t r : ℕ, collatzT^[t] x = collatzT^[r] y ∧ (t : ℤ) - r = Δ ∧
        (q t x : ℤ) - q r y = a) ↔
      H x - H y = Δ - 2 * a

/-- The family `n = 2^B C - 5`, `B = 3 l + 1`, `l ≥ 1`, `C` positive odd,
`3 ∣ n`. -/
def Family (l C n : ℕ) : Prop :=
  1 ≤ l ∧ 0 < C ∧ Odd C ∧ n + 5 = 2 ^ (3 * l + 1) * C ∧ 3 ∣ n

/-- The terminal affine shadow `beta = p - 2^e 3^a C` of an incoming word
(the first `r` steps of the head `p`) meeting `T^t(n)`, with
`e = B + r - t` and `a = q_t(n) - q_r(p)`. -/
def shadow (B C n p t r : ℕ) : ℚ :=
  (p : ℚ) - 2 ^ ((B : ℤ) + r - t) * 3 ^ ((q t n : ℤ) - q r p) * C

/-- The exact reduced denominator of the shadow is
`2^max(0,-e) 3^max(0,-a)`. -/
def shadowDenominator : Prop :=
  ∀ l C n : ℕ, Family l C n → ∀ p t r : ℕ, 0 < p →
    collatzT^[t] n = collatzT^[r] p →
      ∀ e a : ℤ, e = ((3 * l + 1 : ℕ) : ℤ) + r - t → a = (q t n : ℤ) - q r p →
        (shadow (3 * l + 1) C n p t r).den =
          2 ^ (max 0 (-e)).toNat * 3 ^ (max 0 (-a)).toNat

/-- One inverse letter over `ℚ`: `E` (`false`) is `x ↦ 2x`, `O` (`true`)
is `x ↦ (2x - 1)/3`. -/
def invStep (b : Bool) (x : ℚ) : ℚ :=
  if b then (2 * x - 1) / 3 else 2 * x

/-- The value of an inverse word from `x`, letters applied in order. -/
def invRun (w : List Bool) (x : ℚ) : ℚ :=
  w.foldl (fun y b => invStep b y) x

/-- Final integrality of an inverse word from a positive integer forces
all intermediate positive-integer parity guards. -/
def guards : Prop :=
  ∀ (m : ℕ) (w : List Bool), 0 < m → (∃ z : ℤ, invRun w m = z) →
    (∃ z : ℕ, 0 < z ∧ invRun w m = z) ∧
      ∀ (i : ℕ) (b : Bool), w[i]? = some b →
        ∃ z z' : ℕ, 0 < z ∧ 0 < z' ∧ invRun (w.take i) m = z ∧
          invRun (w.take (i + 1)) m = z' ∧
          (b = true → z % 3 = 2 ∧ z' % 2 = 1) ∧ (b = false → z' % 2 = 0)

/-- The canonical rank `2^k v` of a burst address `pi(p) = (k, v)`. -/
def rank (p : ℕ) : ℕ :=
  2 ^ (L5150.burstAddr p).1 * (L5150.burstAddr p).2

/-- An integer shadow `-1` after the h-cut at `t = B + h` and `j ≥ 1`
further inverse letters has the odd head `2^j 3^(s-j) C - 1` with
`1 ≤ j ≤ s`, in the canonical fiber of `p_s = 2^s C - 1` of rank
`2^s C`. -/
def oddHead : Prop :=
  ∀ l C n : ℕ, Family l C n → ∀ h j p t r : ℕ, 1 ≤ h → 1 ≤ j → 0 < p →
    t = 3 * l + 1 + h → r = h + j → collatzT^[t] n = collatzT^[r] p →
      shadow (3 * l + 1) C n p t r = -1 →
        ∃ s : ℕ, (s : ℤ) = (q t n : ℤ) - ((q r p : ℤ) - q j p) ∧ j ≤ s ∧
          Odd p ∧ p + 1 = 2 ^ j * 3 ^ (s - j) * C ∧
          L5150.burstAddr p = L5150.burstAddr (2 ^ s * C - 1) ∧
          rank p = 2 ^ s * C ∧ collatzT^[s - j] (2 ^ s * C - 1) = p

/-- The minus-one class at `s` occurs at some clock `t > B`: `n` merges
with the canonical companion `p_s = 2^s C - 1` and the shadow is `-1`. -/
def MinusOne (l C n s : ℕ) : Prop :=
  ∃ t r : ℕ, 3 * l + 1 < t ∧ collatzT^[t] n = collatzT^[r] (2 ^ s * C - 1) ∧
    shadow (3 * l + 1) C n (2 ^ s * C - 1) t r = -1

/-- For resolved `n` and `p_s`, the minus-one class at `s` occurs at some
clock iff `H(n) - H(p_s) = B - s`. -/
def minusOneIff : Prop :=
  ∀ l C n : ℕ, Family l C n → ∀ s : ℕ, 1 ≤ s → Resolved n →
    Resolved (2 ^ s * C - 1) →
      (MinusOne l C n s ↔ H n - H (2 ^ s * C - 1) = ((3 * l + 1 : ℕ) : ℤ) - s)

/-- The strictly paying odd range: `2^s C < n + 1` iff `s ≤ 3 l`, with
`2^s C < 8 (n + 1)/9` there and `2^s C > n + 1` for `s ≥ B`. -/
def payingRange : Prop :=
  ∀ l C n : ℕ, Family l C n → ∀ s : ℕ, 1 ≤ s →
    (2 ^ s * C < n + 1 ↔ s ≤ 3 * l) ∧
      (s ≤ 3 * l → 9 * (2 ^ s * C) < 8 * (n + 1)) ∧
      (3 * l + 1 ≤ s → n + 1 < 2 ^ s * C)

/-- For `(l, C) = (1, 5)` and `(3, 1175)`: no paying odd minus-one class
occurs at any clock, and no negative ternary-fractional exact h-cut
(`e = 0`, `a < 0`, `beta < 0`) occurs at any clock. -/
def finiteExclusions : Prop :=
  ∀ l C n : ℕ, Family l C n → (l = 1 ∧ C = 5 ∨ l = 3 ∧ C = 1175) →
    (∀ s : ℕ, 1 ≤ s → s ≤ 3 * l → ¬ MinusOne l C n s) ∧
      ¬ ∃ h p t r : ℕ, 1 ≤ h ∧ 0 < p ∧ t = 3 * l + 1 + h ∧ r = h ∧
        collatzT^[t] n = collatzT^[r] p ∧ (q t n : ℤ) - q r p < 0 ∧
        shadow (3 * l + 1) C n p t r < 0

/-- The full claim. -/
def statement : Prop :=
  clockCharge ∧ shadowDenominator ∧ guards ∧ oddHead ∧ minusOneIff ∧
    payingRange ∧ finiteExclusions

end Collatz.L5261
