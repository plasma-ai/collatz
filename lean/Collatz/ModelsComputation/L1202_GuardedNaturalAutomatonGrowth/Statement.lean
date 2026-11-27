/-
Collatz/ModelsComputation/L1202_GuardedNaturalAutomatonGrowth/Statement.lean -- the
statement of claim L1202 (guarded natural automaton growth).

Wiki claim: wiki/theory/models_computation/guarded_mod8/L1202_guarded_natural_automaton_growth.
Statement field: Let u,c be nonnegative integer vectors and N0,N1 finite square matrices over
the nonnegative integers. For n>=1 let w be its binary digits below the
leading 1, and put V(n)=u^T N_w c. Suppose V(n)=0 for all multiples of 3
and there is H such that V(T(n))<=V(n) whenever n>=H, 3 does not divide n,
and n is not congruent to 7 modulo 8. Restrict to indices reachable from u
and able to reach c. For each strongly connected component S, every entry
of N_w restricted to S is 0 or 1, for every finite word w. Consequently
V(n)<=C(floor(log_2 n)+1)^d for some constants C,d and every n>=1.
[map: shortcut T; arithmetic: ordinary sum-product over nonnegative integers]

Rendering notes:

* The finite square matrices are indexed by `Fin k` for an arbitrary
  dimension `k` (any finite index set, up to renaming); entries, `u` and
  `c` are natural numbers.
* A word is a `List Bool`, most significant digit first (`true` is the
  digit 1). `N_w` is `wordMat N0 N1 w`, the ordered product
  `N_{w_1} N_{w_2} ⋯ N_{w_m}` with the most significant digit leftmost;
  the empty word gives the identity.
* "The binary digits below the leading 1" of `n ≥ 1` are
  `digitsBelowLead n`: the standard numeral `(Nat.bits n).reverse`
  without its leading 1. `V(n)` is `value N0 N1 u c n = u ⬝ᵥ (N_w *ᵥ c)`.
  The hypotheses and the bound quantify over `n ≥ 1` only.
* `T` is the corpus shortcut map `collatzT`. "V(n)=0 for all multiples
  of 3" is read for positive multiples (`1 ≤ n`, `3 ∣ n`).
* An index `i` is reachable from `u` when some word `w` has
  `(u^T N_w)_i > 0` (`ReachedFrom`), and able to reach `c` when some word
  has `(N_w c)_i > 0` (`ReachesTo`); the empty word is a word. The
  relevant indices are those with both properties (`Relevant`).
* "Restrict to" these indices is `relMat`: each letter matrix with every
  entry outside relevant×relevant replaced by 0. The strongly connected
  components are those of the restricted automaton: relevant `i, j` lie
  in one component when each reaches the other by a word of the
  restricted matrices (`SameComp`, an equivalence on relevant indices).
* "Every entry of N_w restricted to S is 0 or 1" is read as the entry
  `(i, j)`, for `i, j` in one component, of the restricted automaton's
  product `wordMat (relMat N0) (relMat N1) w`. It agrees with the
  product of the letter matrices restricted to `S` and with the entry of
  the unrestricted product (every intermediate index of a path between
  two indices of `S` lies in `S`), but those identities are not part of
  `statement`.
* "For some constants C,d" is read with natural `C` and `d`
  (equivalent to real constants), the exponent named `e` to keep it
  apart from the dimension; `floor(log_2 n)` is `Nat.log 2 n`.
-/
import Collatz.Core
import Mathlib.Data.Matrix.Mul
import Mathlib.Data.Nat.Bits
import Mathlib.Data.Nat.Log

namespace Collatz.L1202

open Matrix

/-- The letter matrix of a binary digit: `N1` for the digit 1
(`true`), `N0` for the digit 0. -/
def letterMat {k : ℕ} (N0 N1 : Matrix (Fin k) (Fin k) ℕ) (b : Bool) :
    Matrix (Fin k) (Fin k) ℕ :=
  if b then N1 else N0

/-- `N_w`: the product of the letter matrices along `w`, most
significant digit leftmost; the empty word gives the identity. -/
def wordMat {k : ℕ} (N0 N1 : Matrix (Fin k) (Fin k) ℕ) (w : List Bool) :
    Matrix (Fin k) (Fin k) ℕ :=
  (w.map (letterMat N0 N1)).prod

/-- The binary digits of `n` below the leading 1, most significant
first: the standard numeral `(Nat.bits n).reverse` without its leading
digit. -/
def digitsBelowLead (n : ℕ) : List Bool :=
  (Nat.bits n).reverse.tail

/-- `V(n) = u^T N_w c`, with `w` the binary digits of `n` below the
leading 1. -/
def value {k : ℕ} (N0 N1 : Matrix (Fin k) (Fin k) ℕ) (u c : Fin k → ℕ) (n : ℕ) : ℕ :=
  u ⬝ᵥ (wordMat N0 N1 (digitsBelowLead n) *ᵥ c)

/-- The index `i` is reachable from `u`: some word `w` has
`(u^T N_w)_i > 0`. -/
def ReachedFrom {k : ℕ} (N0 N1 : Matrix (Fin k) (Fin k) ℕ) (u : Fin k → ℕ) (i : Fin k) :
    Prop :=
  ∃ w : List Bool, 0 < (u ᵥ* wordMat N0 N1 w) i

/-- The index `i` is able to reach `c`: some word `w` has
`(N_w c)_i > 0`. -/
def ReachesTo {k : ℕ} (N0 N1 : Matrix (Fin k) (Fin k) ℕ) (c : Fin k → ℕ) (i : Fin k) :
    Prop :=
  ∃ w : List Bool, 0 < (wordMat N0 N1 w *ᵥ c) i

/-- The relevant indices: reachable from `u` and able to reach `c`. -/
def Relevant {k : ℕ} (N0 N1 : Matrix (Fin k) (Fin k) ℕ) (u c : Fin k → ℕ) (i : Fin k) :
    Prop :=
  ReachedFrom N0 N1 u i ∧ ReachesTo N0 N1 c i

/-- The restriction of a letter matrix to the relevant indices: every
entry outside relevant × relevant is replaced by 0. -/
noncomputable def relMat {k : ℕ} (N0 N1 : Matrix (Fin k) (Fin k) ℕ) (u c : Fin k → ℕ)
    (N : Matrix (Fin k) (Fin k) ℕ) : Matrix (Fin k) (Fin k) ℕ :=
  fun i j => by
    classical
    exact if Relevant N0 N1 u c i ∧ Relevant N0 N1 u c j then N i j else 0

/-- `N_w` of the automaton restricted to the relevant indices. -/
noncomputable def relWordMat {k : ℕ} (N0 N1 : Matrix (Fin k) (Fin k) ℕ) (u c : Fin k → ℕ)
    (w : List Bool) : Matrix (Fin k) (Fin k) ℕ :=
  wordMat (relMat N0 N1 u c N0) (relMat N0 N1 u c N1) w

/-- Relevant `i` and `j` lie in one strongly connected component of
the restricted automaton: each reaches the other by some word. -/
def SameComp {k : ℕ} (N0 N1 : Matrix (Fin k) (Fin k) ℕ) (u c : Fin k → ℕ) (i j : Fin k) :
    Prop :=
  Relevant N0 N1 u c i ∧ Relevant N0 N1 u c j ∧
    (∃ w : List Bool, 0 < relWordMat N0 N1 u c w i j) ∧
    ∃ w : List Bool, 0 < relWordMat N0 N1 u c w j i

/-- The hypotheses: `V` vanishes on positive multiples of 3, and for
some cutoff `H`, `V(T(n)) ≤ V(n)` whenever `n ≥ H`, `3 ∤ n` and
`n ≢ 7 (mod 8)`. -/
def Hypotheses {k : ℕ} (N0 N1 : Matrix (Fin k) (Fin k) ℕ) (u c : Fin k → ℕ) : Prop :=
  (∀ n : ℕ, 1 ≤ n → 3 ∣ n → value N0 N1 u c n = 0) ∧
    ∃ H : ℕ, ∀ n : ℕ, H ≤ n → ¬ 3 ∣ n → n % 8 ≠ 7 →
      value N0 N1 u c (collatzT n) ≤ value N0 N1 u c n

/-- "For each strongly connected component S, every entry of N_w
restricted to S is 0 or 1, for every finite word w." -/
def zeroOneEntries {k : ℕ} (N0 N1 : Matrix (Fin k) (Fin k) ℕ) (u c : Fin k → ℕ) : Prop :=
  ∀ i j : Fin k, SameComp N0 N1 u c i j → ∀ w : List Bool,
    relWordMat N0 N1 u c w i j = 0 ∨ relWordMat N0 N1 u c w i j = 1

/-- "Consequently V(n) <= C(floor(log_2 n)+1)^d for some constants C,d
and every n >= 1." -/
def polynomialGrowth {k : ℕ} (N0 N1 : Matrix (Fin k) (Fin k) ℕ) (u c : Fin k → ℕ) : Prop :=
  ∃ C e : ℕ, ∀ n : ℕ, 1 ≤ n → value N0 N1 u c n ≤ C * (Nat.log 2 n + 1) ^ e

/-- The full claim: for every finite natural automaton satisfying the
hypotheses, the restricted components have 0/1 products and the value
grows polynomially in the bit length. -/
def statement : Prop :=
  ∀ (k : ℕ) (N0 N1 : Matrix (Fin k) (Fin k) ℕ) (u c : Fin k → ℕ),
    Hypotheses N0 N1 u c → zeroOneEntries N0 N1 u c ∧ polynomialGrowth N0 N1 u c

end Collatz.L1202
