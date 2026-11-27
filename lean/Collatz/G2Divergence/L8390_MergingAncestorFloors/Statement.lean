/-
Collatz/G2Divergence/L8390_MergingAncestorFloors/Statement.lean -- the
statement of claim L8390 (ordinary merging-ancestor floors and inherited
shortening).

Wiki claim: wiki/theory/g2_divergence/pole_excursions/L8390_merging_ancestor_floors.
Statement field: A least-completion divergent H2 source n satisfies P_n(t)>=P_V for every positive ordinary ancestor of T^t(n) with literal word V. If T^r(p)=-1 with z even steps and 2^r divides x-p, then u=(x-p)/2^z-1>0 has an all-odd (r-z)-step merge with T^r(x) and completion kappa(u)=kappa(x)/2^z whenever x diverges. The maximum inverse multiplier G2(x) over positive ordinary ancestors with at most two even predecessor steps and arbitrarily many odd predecessor steps is the maximum of the four explicitly described strip candidates.

Rendering notes:

* `T` is the corpus shortcut map `collatzT` on `ℕ`; for the integer
  seed `p` of the second part it is `collatzTZ`, the same formula on `ℤ`
  (`n/2` for even `n`, `(3n+1)/2` for odd `n`, floor division). "Ordinary"
  means an orbit of a natural number under `collatzT`. `P_n(t) = 3^{O_n(t)}/2^t`
  is `orbitMultiplier n t`, `O_n(t)` being `Collatz.L3924.oddInputs t` of the
  orbit of `n`; `P_V = 3^{#1s of V}/2^{|V|}` is `wordMultiplier V`.
* "Divergent" is `Diverges n`: the orbit tends to infinity. "H2" is the
  corpus predicate `Collatz.L4506.IsH2` (cofinal pd times of bounded depth).
  A "divergent H2 source" is a positive `n` with both (`IsH2Source`).
* The completion `kappa(n)` is the limit of `Collatz.L3924.completionTerm n`;
  `IsCompletion n Φ` says that limit is `Φ`. "Least-completion" is: every
  completion value `Φ` of `n` is at most every completion value `Ψ` of every
  divergent H2 source `m`. Such completions exist by L3924, so this is the
  honest condition and is not satisfied vacuously.
* "A literal word `V`" is a list of Booleans (`true` = odd letter, `false` =
  even letter); `a` has literal word `V` (`Realizes a V`) when the parity of
  `T^i(a)` is the `i`-th letter for every `i < |V|`. "A positive ordinary
  ancestor of `T^t(n)` with literal word `V`" is a positive `a` with
  `Realizes a V` and `T^{|V|}(a) = T^t(n)`. The conclusion `P_n(t) ≥ P_V` is
  `wordMultiplier V ≤ orbitMultiplier n t`.
* Second part: `p : ℤ` is any integer, `r z : ℕ`, "`T^r(p) = -1` with `z`
  even steps" is `collatzTZ^[r] p = -1` and `z = evenSteps r p`, the number
  of `i < r` with `T^i(p)` even. `x : ℕ`; `2^r ∣ x - p` is read in `ℤ`. The
  quotient `(x-p)/2^z` is exact (`z ≤ r`). The positivity "`u > 0`" is a
  hypothesis on the natural number `u` with `(u : ℤ) = (x-p)/2^z - 1`.
  "An all-odd `(r-z)`-step merge with `T^r(x)`" is: `T^i(u)` is odd for every
  `i < r-z` and `T^{r-z}(u) = T^r(x)`. "Completion `kappa(u) = kappa(x)/2^z`
  whenever `x` diverges" is: if `x` diverges, there is `Φ` with
  `IsCompletion x Φ` and `IsCompletion u (Φ / 2^z)` (both limits exist).
* Third part: `x` is a positive natural number. An odd predecessor of `y`
  is `oddPred y = (2y-1)/3` (an integer exactly when `y ≡ 2 mod 3`); an even
  predecessor is `2y`. "Positive ordinary ancestors with at most two even
  predecessor steps and arbitrarily many odd predecessor steps" are the
  positive `a` with a literal word `V`, `T^{|V|}(a) = x` and `V` having at
  most two `false` letters; the "inverse multiplier" of the ancestor is
  `wordMultiplier V = 3^a/2^{a+e}` for `a` odd and `e` even letters.
  `G2(x)` is the greatest element of `ancestorMultipliers x`.
* The strip: `stripLen y = k = v3(y+1)` is the number of available odd
  predecessors, and `stripEnd y` is the result of applying all of them,
  `oddPred^[k] y`, which equals the card's `2^k (y+1)/3^k - 1`. The four
  candidates are, with `k = stripLen x`, `s = stripEnd x`:
  (1) `k` odds, no even: `multiplier k 0`;
  (2) if `s ≡ 1 mod 3`: `2s`, then strip (`l = stripLen (2s)`):
  `multiplier (k+l) 1`;
  (3) if also the second strip end `s₂ = stripEnd (2s)` is `≡ 1 mod 3`:
  `2 s₂`, then strip (`l' = stripLen (2 s₂)`): `multiplier (k+l+l') 2`;
  (4) if `k ≥ 1`: `k-1` odd predecessors reach `w`, then two consecutive
  evens `4w`, then strip (`j = stripLen (4w)`): `multiplier (k-1+j) 2`.
  The claim is that the greatest ancestor multiplier exists, and is the
  greatest element of the set of applicable candidates.
-/
import Mathlib
import Collatz.Core
import Collatz.G1Tower.L3924_UniformCompletionComparison.Statement
import Collatz.G2Divergence.L4506_DepthEnvelopeH2Transfer.Statement

namespace Collatz.L8390

open Filter

/-- The shortcut map `T` on `ℤ`: `n/2` for even `n`, `(3n+1)/2` for odd `n`. -/
def collatzTZ (n : ℤ) : ℤ :=
  if n % 2 = 0 then n / 2 else (3 * n + 1) / 2

/-- "Divergent": the shortcut orbit of `n` tends to infinity. -/
def Diverges (n : ℕ) : Prop :=
  Tendsto (fun t => collatzT^[t] n) atTop atTop

/-- "`n` is a divergent H2 source": positive, divergent and H2. -/
def IsH2Source (n : ℕ) : Prop :=
  0 < n ∧ Diverges n ∧ L4506.IsH2 n

/-- "`Φ` is the completion `kappa(n)`": the limit of the completion terms. -/
def IsCompletion (n : ℕ) (Φ : ℝ) : Prop :=
  Tendsto (L3924.completionTerm n) atTop (nhds Φ)

/-- `P_n(t) = 3^{O_n(t)}/2^t`, `O_n(t)` the number of odd inputs among the
first `t` orbit points of `n`. -/
noncomputable def orbitMultiplier (n t : ℕ) : ℝ :=
  (3 : ℝ) ^ L3924.oddInputs t (fun i => collatzT^[i] n) / 2 ^ t

/-- `a` has literal word `V`: the parity of `T^i(a)` is the `i`-th letter
(`true` = odd). -/
def Realizes (a : ℕ) (V : List Bool) : Prop :=
  ∀ i, (hi : i < V.length) → (collatzT^[i] a % 2 = 1 ↔ V[i] = true)

/-- `P_V = 3^{#odd letters}/2^{|V|}`. -/
noncomputable def wordMultiplier (V : List Bool) : ℝ :=
  (3 : ℝ) ^ V.count true / 2 ^ V.length

/-- "`z` even steps": the number of `i < r` with `T^i(p)` even. -/
def evenSteps (r : ℕ) (p : ℤ) : ℕ :=
  ((Finset.range r).filter (fun i => collatzTZ^[i] p % 2 = 0)).card

/-- The odd predecessor `(2y-1)/3`. -/
def oddPred (y : ℕ) : ℕ :=
  (2 * y - 1) / 3

/-- The length `k = v3(y+1)` of the odd strip at `y`. -/
def stripLen (y : ℕ) : ℕ :=
  padicValNat 3 (y + 1)

/-- The end of the odd strip at `y`: all `k` available odd predecessors. -/
def stripEnd (y : ℕ) : ℕ :=
  oddPred^[stripLen y] y

/-- The multiplier of a candidate with `a` odd and `e` even predecessor steps. -/
noncomputable def multiplier (a e : ℕ) : ℝ :=
  (3 : ℝ) ^ a / 2 ^ (a + e)

/-- The applicable strip candidates of `x`. -/
def candidates (x : ℕ) : Set ℝ :=
  {c | c = multiplier (stripLen x) 0 ∨
    (stripEnd x % 3 = 1 ∧
      c = multiplier (stripLen x + stripLen (2 * stripEnd x)) 1) ∨
    (stripEnd x % 3 = 1 ∧ stripEnd (2 * stripEnd x) % 3 = 1 ∧
      c = multiplier (stripLen x + stripLen (2 * stripEnd x) +
        stripLen (2 * stripEnd (2 * stripEnd x))) 2) ∨
    (1 ≤ stripLen x ∧
      c = multiplier (stripLen x - 1 +
        stripLen (4 * oddPred^[stripLen x - 1] x)) 2)}

/-- The inverse multipliers of the positive ordinary ancestors of `x` with
at most two even predecessor steps. -/
def ancestorMultipliers (x : ℕ) : Set ℝ :=
  {c | ∃ (V : List Bool) (a : ℕ), 0 < a ∧ Realizes a V ∧
    collatzT^[V.length] a = x ∧ V.count false ≤ 2 ∧ c = wordMultiplier V}

/-- Part 1: a least-completion divergent H2 source dominates every
ancestor's word multiplier. -/
def ancestorFloor : Prop :=
  ∀ n : ℕ, IsH2Source n →
    (∀ Φ : ℝ, IsCompletion n Φ →
      ∀ m : ℕ, IsH2Source m → ∀ Ψ : ℝ, IsCompletion m Ψ → Φ ≤ Ψ) →
    ∀ (t a : ℕ) (V : List Bool), 0 < a → Realizes a V →
      collatzT^[V.length] a = collatzT^[t] n →
      wordMultiplier V ≤ orbitMultiplier n t

/-- Part 2: the inherited shortening merge and the completion relation. -/
def inheritedShortening : Prop :=
  ∀ (p : ℤ) (r z : ℕ), collatzTZ^[r] p = -1 → z = evenSteps r p →
    ∀ x : ℕ, (2 : ℤ) ^ r ∣ (x : ℤ) - p →
      ∀ u : ℕ, (u : ℤ) = ((x : ℤ) - p) / 2 ^ z - 1 → 0 < u →
        (∀ i < r - z, collatzT^[i] u % 2 = 1) ∧
        collatzT^[r - z] u = collatzT^[r] x ∧
        (Diverges x → ∃ Φ : ℝ, IsCompletion x Φ ∧ IsCompletion u (Φ / 2 ^ z))

/-- Part 3: the maximum inverse multiplier `G2(x)` exists and is the
maximum of the strip candidates. -/
def strip : Prop :=
  ∀ x : ℕ, 0 < x →
    ∃ g : ℝ, IsGreatest (ancestorMultipliers x) g ∧ IsGreatest (candidates x) g

/-- The full claim. -/
def statement : Prop :=
  ancestorFloor ∧ inheritedShortening ∧ strip

end Collatz.L8390
