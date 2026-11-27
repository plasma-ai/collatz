/-
Collatz/G2Divergence/L582_FiniteWordConvergentCompletion/Fidelity.lean
-- statement-correspondence pins for L582.

Each example below restates a filed phrase using the imported L260 word
vocabulary or a named L582 part.  The suite exercises the `O = 1` edge,
both exponent fences, arbitrary largeness, the exact integer realizer,
the finite-cylinder citation, and both D3/pd tail faces.
-/
import Collatz.G2Divergence.L582_FiniteWordConvergentCompletion.Proof

/-! # Fidelity: L582, finite-word convergent completion -/

namespace Collatz.L582

/-! ## Setting and conventions -/

/-- MAP PIN: `TInt 3 1` on nonnegative integers is the same positive
shortcut map as the page's `T`. -/
private theorem pin_1 (n : ℕ) : TInt 3 1 (n : ℤ) = (collatzT n : ℤ) :=
  TInt_three_one_eq_collatzT n

/-- WORD PIN: a Boolean word records parity before each step and
`true` is the odd letter. -/
private theorem pin_2 (u : List Bool) (x : ℤ) :
    RealizesWord 3 1 x u ↔
      ∀ i < u.length,
        (Odd ((TInt 3 1)^[i] x) ↔ u.getD i false = true) :=
  realizesWord_iff_forall 3 1 u x

/-- CARRY PIN: L260's `wordC` is exactly the sum over one-positions,
with the number of later ones as the exponent of three. -/
private theorem pin_3 (u : List Bool) :
    wordC 3 u = ∑ i ∈ Finset.range u.length,
      (if u.getD i false = true then
        (3 : ℤ) ^ ((u.drop (i + 1)).count true) * 2 ^ i else 0) :=
  wordC_eq_sum 3 u

/-- EXPONENT-BRIDGE PIN: at a one-position, "later ones" is the
page's `O - O(j) - 1`. -/
private theorem pin_4 {u : List Bool} {j : ℕ}
    (hj : j < u.length) (hodd : u.getD j false = true) :
    (u.drop (j + 1)).count true =
      wordK u - (u.take j).count true - 1 :=
  l582_suffix_ones_eq_total_sub_prefix hj hodd

/-- AFFINE PIN: conditional on following `u`, the cleared composite
is `2^N T_u(x) = 3^O x + c_u`.  This is exactly the first named
L260(T1) leg. -/
private theorem pin_5 (u : List Bool) (x : ℤ) (h : RealizesWord 3 1 x u) :
    (2 : ℤ) ^ u.length * (TInt 3 1)^[u.length] x =
      (3 : ℤ) ^ wordK u * x + wordC 3 u :=
  by
    simpa using
      L260.claim.1 3 1 (by exact ⟨1, by norm_num⟩)
        (by exact ⟨0, by norm_num⟩) u x h

/-! ## Clauses (i) and (ii) -/

/-- RESTATEMENT PIN for clause (i), literally in gcd form. -/
private theorem pin_6 (u : List Bool) (hu : 1 ≤ wordK u) :
    Int.gcd (wordC 3 u) 3 = 1 :=
  partI_proof u hu

/-- RESTATEMENT PIN for clause (ii), both the order and Euler-phi
equalities. -/
private theorem pin_7 (O : ℕ) (hO : 1 ≤ O) :
    orderOf (2 : ZMod (3 ^ O)) = 2 * 3 ^ (O - 1) ∧
      2 * 3 ^ (O - 1) = Nat.totient (3 ^ O) :=
  partII_proof O hO

/-- EDGE PIN: `O = 1` gives `ord_3(2) = 2 = phi(3)`. -/
private theorem pin_8 :
    orderOf (2 : ZMod (3 ^ 1)) = 2 * 3 ^ (1 - 1) ∧
      2 * 3 ^ (1 - 1) = Nat.totient (3 ^ 1) :=
  partII_proof 1 (by omega)

/-! ## Clause (iii) -/

/-- ARBITRARY-LARGENESS PIN: every natural lower bound is met. -/
private theorem pin_9 (u : List Bool) (hu : 1 ≤ wordK u) (B : ℕ) :
    ∃ E : ℕ, B ≤ E ∧ congruentExponent u E :=
  partIII_proof.1 u hu B

/-- EVERY-SUCH-EXPONENT PIN: no existentially chosen exponent is
smuggled into the universal completion assertion. -/
private theorem pin_10 (u : List Bool) (E : ℕ) (hu : 1 ≤ wordK u)
    (hcong : congruentExponent u E)
    (hEN2 : u.length + 2 ≤ E)
    (hgt : wordC 3 u < (2 : ℤ) ^ E) :
    completionPackage u E :=
  partIII_proof.2 u E hu hcong hEN2 hgt

/-- REALIZER-DEFINITION PIN: the completed integer is literally the
filed quotient `(2^E-c_u)/3^O`. -/
private theorem pin_11 (u : List Bool) (E : ℕ) :
    l582CompletionN u E =
      ((2 : ℤ) ^ E - wordC 3 u) / (3 : ℤ) ^ wordK u :=
  rfl

/-- L260-CYLINDER PIN: the completed numerator congruence plus
`E ≥ N` gives realization of every intermediate parity letter. -/
private theorem pin_12 {u : List Bool} {E : ℕ} (hEN : u.length ≤ E)
    (hcong : congruentExponent u E) :
    RealizesWord 3 1 (l582CompletionN u E) u :=
  l582_completion_realizes hEN hcong

/-! ## Clause (iv) -/

/-- EVERY-WORD PIN: nonzero means at least one odd letter, not merely
a nonempty all-even list. -/
private theorem pin_13 (u : List Bool) (hu : 1 ≤ wordK u) :
    ∃ n : ℤ, 1 ≤ n ∧ RealizesWord 3 1 n u ∧
      ∃ k : ℕ, (TInt 3 1)^[k] n = 1 :=
  partIV_proof.1 u hu

/-- COMPLETE-TAIL PIN: every admissible completion has all five
tail/certificate faces stated in `tailCertificatePackage`. -/
private theorem pin_14 (u : List Bool) (E : ℕ) (hu : 1 ≤ wordK u)
    (hcong : congruentExponent u E)
    (hEN2 : u.length + 2 ≤ E)
    (hgt : wordC 3 u < (2 : ℤ) ^ E) :
    tailCertificatePackage u E :=
  partIV_proof.2 u E hu hcong hEN2 hgt

/-- D3-DEFINITION PIN: the score term based at position `j` and
future offset `k` is exactly `3 v₂(T^(j+k)n+1)-2k`. -/
private theorem pin_15 (n j k : ℕ) :
    l582D3TermAt n j k =
      3 * (padicValNat 2 (collatzT^[j + k] n + 1) : ℤ) - 2 * k :=
  rfl

/-- D3-PRESERVATION PIN: an attained displayed maximum stays the
full-orbit maximum. -/
private theorem pin_16 {u : List Bool} {E : ℕ}
    (hEN2 : u.length + 2 ≤ E)
    (hcong : congruentExponent u E)
    (hgt : wordC 3 u < (2 : ℤ) ^ E)
    (j : ℕ) (hj : j < u.length) (M : ℤ)
    (hdisplay :
      L582DisplayedD3Certificate
        (l582CompletionNat u E) j u.length M) :
    L582D3CertificateAt (l582CompletionNat u E) j M :=
  l582_completion_preserves_displayed_d3
    hEN2 hcong hgt j hj M hdisplay

/-- PD-PRESERVATION PIN: present domination inside the transcript
extends to every future offset. -/
private theorem pin_17 {u : List Bool} {E : ℕ}
    (hEN2 : u.length + 2 ≤ E)
    (hcong : congruentExponent u E)
    (hgt : wordC 3 u < (2 : ℤ) ^ E)
    (j : ℕ) (hj : j < u.length)
    (hdisplay :
      L582DisplayedPdInside
        (l582CompletionNat u E) j u.length) :
    L582PdCertificateAt (l582CompletionNat u E) j :=
  l582_completion_preserves_displayed_pd
    hEN2 hcong hgt j hj hdisplay

/-- TWO-ZERO-FENCE PIN: a terminal one at time `E+2t`, viewed from
any `j<N`, has strictly negative contribution. -/
private theorem pin_18 {N E j t : ℕ} (hj : j < N) (hEN2 : N + 2 ≤ E) :
    (3 : ℤ) - 2 * ((E + 2 * t - j : ℕ) : ℤ) < 0 :=
  l582_terminal_one_contribution_neg hj hEN2

/-- NON-VACUITY PIN: `u=(1,0)`, `E=4` gives the positive completion
`n_E=5`, follows `5→8→4`, and reaches one after two more halvings. -/
private theorem pin_19 :
    l582CompletionN [true, false] 4 = 5 ∧
      RealizesWord 3 1 5 [true, false] ∧
      (TInt 3 1)^[2] 5 = 4 ∧
      (TInt 3 1)^[4] 5 = 1 := by
  decide

/-- PACKAGED-SURFACE PIN. -/
private theorem pin_20 : L582.statement := claim

end Collatz.L582
