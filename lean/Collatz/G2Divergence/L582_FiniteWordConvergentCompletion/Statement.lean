/-
Collatz/G2Divergence/L582_FiniteWordConvergentCompletion/Statement.lean
-- statement surface for L582 (finite-word convergent completion).

Wiki claim:
collatz/theory/g2_divergence/div/L582_finite_word_convergent_completion.

Map and word convention: `TInt 3 1` is the positive shortcut map on
integers and agrees with `collatzT` on naturals; a `List Bool` records
parity before each step (`true` means odd).  The filed carry `c_u` is
L260's `wordC 3 u`, whose closed sum is `wordC_eq_sum`.

The four named parts below follow the card's clauses in order.  Part IV
states both D3-value and present-dominated certificate preservation, as
well as the exact `0^(E-N) (10)∞` orbit tail and the filed negative
terminal-one contribution.
-/
import Collatz.G2Divergence.L582_FiniteWordConvergentCompletion.Content

namespace Collatz.L582

/-- `2^E = c_u` in `ZMod (3^O)`, the card's congruence notation. -/
def congruentExponent (u : List Bool) (E : ℕ) : Prop :=
  (2 : ZMod (3 ^ wordK u)) ^ E =
    (wordC 3 u : ZMod (3 ^ wordK u))

/-- The exact clause-(iii) package for a fixed admissible exponent. -/
def completionPackage (u : List Bool) (E : ℕ) : Prop :=
  1 ≤ l582CompletionN u E ∧
    RealizesWord 3 1 (l582CompletionN u E) u ∧
    (TInt 3 1)^[u.length] (l582CompletionN u E) =
      (2 : ℤ) ^ (E - u.length) ∧
    ∃ k : ℕ, (TInt 3 1)^[k] (l582CompletionN u E) = 1

/-- Clause (i): the affine carry is coprime to three. -/
def partI : Prop :=
  ∀ u : List Bool, 1 ≤ wordK u → Int.gcd (wordC 3 u) 3 = 1

/-- Clause (ii): two has full Euler order modulo every positive
power of three, including the `O = 1` boundary. -/
def partII : Prop :=
  ∀ O : ℕ, 1 ≤ O →
    orderOf (2 : ZMod (3 ^ O)) = 2 * 3 ^ (O - 1) ∧
      2 * 3 ^ (O - 1) = Nat.totient (3 ^ O)

/-- Clause (iii): congruent exponents occur above every lower bound,
and every exponent meeting the two displayed fences gives the exact
positive completion, word realization, power-of-two endpoint, and
arrival at one. -/
def partIII : Prop :=
  (∀ u : List Bool, 1 ≤ wordK u → ∀ B : ℕ,
      ∃ E : ℕ, B ≤ E ∧ congruentExponent u E) ∧
    ∀ (u : List Bool) (E : ℕ), 1 ≤ wordK u →
      congruentExponent u E →
      u.length + 2 ≤ E →
      wordC 3 u < (2 : ℤ) ^ E →
      completionPackage u E

/-- All tail assertions in clause (iv) for one admissible completion.
The first two conjuncts give the literal
`0^(E-u.length) (10)∞` orbit values.  The next two preserve a displayed
D3 maximum and its pd specialization.  The last conjunct is the
page's terminal-one score inequality. -/
def tailCertificatePackage (u : List Bool) (E : ℕ) : Prop :=
  (∀ s : ℕ, u.length ≤ s → s < E →
      collatzT^[s] (l582CompletionNat u E) = 2 ^ (E - s)) ∧
    (∀ t : ℕ,
      collatzT^[E + 2 * t] (l582CompletionNat u E) = 1 ∧
        collatzT^[E + 2 * t + 1] (l582CompletionNat u E) = 2) ∧
    (∀ j < u.length, ∀ M : ℤ,
      L582DisplayedD3Certificate
          (l582CompletionNat u E) j u.length M →
        L582D3CertificateAt (l582CompletionNat u E) j M) ∧
    (∀ j < u.length,
      L582DisplayedPdInside (l582CompletionNat u E) j u.length →
        L582PdCertificateAt (l582CompletionNat u E) j) ∧
    ∀ j < u.length, ∀ t : ℕ,
      (3 : ℤ) - 2 * ((E + 2 * t - j : ℕ) : ℤ) < 0

/-- Clause (iv): every finite word containing an odd letter has a
positive convergent realizer, and every admissible completion has the
filed tail/certificate properties. -/
def partIV : Prop :=
  (∀ u : List Bool, 1 ≤ wordK u →
      ∃ n : ℤ, 1 ≤ n ∧ RealizesWord 3 1 n u ∧
        ∃ k : ℕ, (TInt 3 1)^[k] n = 1) ∧
    ∀ (u : List Bool) (E : ℕ), 1 ≤ wordK u →
      congruentExponent u E →
      u.length + 2 ≤ E →
      wordC 3 u < (2 : ℤ) ^ E →
      tailCertificatePackage u E

/-- **L582 (finite-word convergent completion)**: the four filed
clauses, as a conjunction of named parts. -/
def statement : Prop := partI ∧ partII ∧ partIII ∧ partIV

end Collatz.L582
