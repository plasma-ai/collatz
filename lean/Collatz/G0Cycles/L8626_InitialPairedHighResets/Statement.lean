/-
Collatz/G0Cycles/L8626_InitialPairedHighResets/Statement.lean -- the
statement of claim L8626 (initial paired high resets).

Wiki claim: wiki/theory/g0_cycles/L8626_initial_paired_high_resets.
Statement field: Let (d,L,p,q) be a native paired crossing seed, and let its first row produce
(e,-M,pprime,qprime), with d>=9. Set h=(73,101,143,103) in phases (B,O1,O2,T)
and Uprime=17M+h_pprime*2^e-h_qprime. If v2(Uprime)>=e, then
M=(C*2^e+h_qprime)/17, with (qprime,C,pprime,e mod8) in exactly the following
necessary list: (O1,1,{O1,O2},0), (O1,4,{O1,O2},6),
(O1,2,{B,T},7), (O2,7,{O1,O2},4), (B,7,{O1,O2},7),
(T,1,{O1,O2},4), (T,4,{O1,O2},2), (T,2,{B,T},3).
No claim is made that the list classifies later internal resets.

Rendering notes:

* Phases are the inductive type `Phase` (B, O1, O2, T); `phaseHeight`
  is h = (73, 101, 143, 103) in that order. The paired fragment's
  grammar edges B -1-> O1 -1-> O2, B, O1, O2 -2-> T, T -2-> B (card
  prose) are `Step p a p'`: phase p goes to p' on a native division
  a = v2(3x+1).
* A native paired crossing seed (d, L, p, q) is `CrossingSeed`: d >= 3,
  L a positive odd integer, 3L + 1 < 2^d (the card's definition of a
  crossing seed). The existence of an actual odd pair (X, Y) with
  Y = 2^d X + L realizing the phases is not required: the statement
  quantifies over every seed, a strengthening of the card's reading
  (the proof never uses X).
* The first row has divisions a (left, p -> p') and b (right, q -> q')
  with Step p a p' and Step q b q'. It produces e = d + a - b (a
  natural number since b <= 2 < d) and the negative carry
  L' = (3L + 1 - 2^d)/2^b = -M, rendered by the exact relation
  `2^b * M = 2^d - 3L - 1` (division exact by construction, M an
  integer).
* v2(U') >= e is `e <= padicValInt 2 U'`; U' is positive, so this is
  2^e | U'.
* "M = (C*2^e + h_q')/17" is `17 * M = C * 2^e + h_q'` with C an
  integer. The necessary list is `ResetClass q' C p' (e mod 8)`:
  the disjunction of the eight listed rows, "{O1,O2}" and "{B,T}"
  being the corresponding disjunctions on p'.
-/
import Mathlib.NumberTheory.Padics.PadicVal.Basic

namespace Collatz.L8626

/-- The four phases of the paired fragment. -/
inductive Phase : Type
  | B
  | O1
  | O2
  | T

/-- The defect heights `h = (73, 101, 143, 103)` in phases
`(B, O1, O2, T)`. -/
def phaseHeight : Phase → ℤ
  | .B => 73
  | .O1 => 101
  | .O2 => 143
  | .T => 103

/-- The native grammar edges `B -1-> O1 -1-> O2`, `B, O1, O2 -2-> T`,
`T -2-> B`: phase `p` goes to `p'` on the division `a`. -/
inductive Step : Phase → ℕ → Phase → Prop
  | bo1 : Step .B 1 .O1
  | o1o2 : Step .O1 1 .O2
  | bt : Step .B 2 .T
  | o1t : Step .O1 2 .T
  | o2t : Step .O2 2 .T
  | tb : Step .T 2 .B

/-- A native paired crossing seed `(d, L, p, q)`: debt `d >= 3`,
positive odd `L` with `3L + 1 < 2^d`, and phases `p`, `q`. -/
structure CrossingSeed : Type where
  d : ℕ
  L : ℤ
  p : Phase
  q : Phase
  three_le_d : 3 ≤ d
  L_pos : 0 < L
  L_odd : Odd L
  crossing : 3 * L + 1 < 2 ^ d

/-- The eight necessary classes `(q', C, p', e mod 8)`. -/
def ResetClass (q' : Phase) (C : ℤ) (p' : Phase) (r : ℕ) : Prop :=
  (q' = .O1 ∧ C = 1 ∧ (p' = .O1 ∨ p' = .O2) ∧ r = 0) ∨
  (q' = .O1 ∧ C = 4 ∧ (p' = .O1 ∨ p' = .O2) ∧ r = 6) ∨
  (q' = .O1 ∧ C = 2 ∧ (p' = .B ∨ p' = .T) ∧ r = 7) ∨
  (q' = .O2 ∧ C = 7 ∧ (p' = .O1 ∨ p' = .O2) ∧ r = 4) ∨
  (q' = .B ∧ C = 7 ∧ (p' = .O1 ∨ p' = .O2) ∧ r = 7) ∨
  (q' = .T ∧ C = 1 ∧ (p' = .O1 ∨ p' = .O2) ∧ r = 4) ∨
  (q' = .T ∧ C = 4 ∧ (p' = .O1 ∨ p' = .O2) ∧ r = 2) ∨
  (q' = .T ∧ C = 2 ∧ (p' = .B ∨ p' = .T) ∧ r = 3)

/-- Claim L8626: for a native paired crossing seed with `d >= 9`, first
row divisions `a`, `b`, new phases `p'`, `q'` and carry `-M`, put
`e = d + a - b` and `U' = 17 M + h_{p'} 2^e - h_{q'}`; if
`v2(U') >= e` then `17 M = C 2^e + h_{q'}` with `(q', C, p', e mod 8)` in
the eight-class list. -/
def statement : Prop :=
  ∀ (s : CrossingSeed) (a b : ℕ) (p' q' : Phase) (M : ℤ),
    9 ≤ s.d → Step s.p a p' → Step s.q b q' →
    2 ^ b * M = 2 ^ s.d - 3 * s.L - 1 →
    s.d + a - b ≤
        padicValInt 2 (17 * M + phaseHeight p' * 2 ^ (s.d + a - b) - phaseHeight q') →
      ∃ C : ℤ, 17 * M = C * 2 ^ (s.d + a - b) + phaseHeight q' ∧
        ResetClass q' C p' ((s.d + a - b) % 8)

end Collatz.L8626
