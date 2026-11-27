/-
Collatz/ModelsComputation/L5355_SignedArcticUniformDropObstruction/Statement.lean -- the
statement of claim L5355 (signed arctic uniform drop obstruction).

Wiki claim: wiki/theory/models_computation/non_well_founded_loop_exclusion/L5355_signed_arctic_uniform_drop_obstruction.
Statement field: Let g(n), n>=1, be finite and real and computed by a finite max-plus
weighted automaton on the binary digits below the leading 1, with
arbitrary real finite weights and -infinity for missing transitions.
Initial and final weights and affine coordinates are allowed. For
T(n)=n/2 at even n and T(n)=(3n+1)/2 at odd n, there is no delta>0
such that g(n)>=g(T(n))+delta*1_E(n) for every n>=2, when E is all
even n>=2, all odd n>=3, or all n>=2. Consequently the undeleted
mixed binary-ternary system admits no finite-dimensional affine
max-plus interpretation with weak contextual auxiliary comparisons
and a fixed positive scalar margin on either dynamic rule.

Rendering notes:

* The max-plus scalars `R union {-infinity}` are `WithBot ℝ`, with `⊥`
  the `-infinity` weight of a missing transition; its `+` absorbs `⊥`,
  so `Finset.sup` over `Fin d` is the max-plus sum (an empty maximum is
  `⊥`).
* "A finite max-plus weighted automaton ... Initial and final weights
  and affine coordinates are allowed" is `ArcticAutomaton d`: an
  initial vector `init`, for each binary digit `b` an affine max-plus
  map `x ↦ mat b ⊗ x ⊕ cst b` (`affineMap`), and an affine scalar
  output `x ↦ out ⊗ x ⊕ out0` (`affineOut`). The finite dimension `d`
  is the number of states; the plain (linear) automaton is the case
  `cst = ⊥`, `out0 = ⊥`. Digits act on column vectors, so the value
  of a word `w_1 ... w_k` is
  `out ⊗ M_(w_k) ⊗ ... ⊗ M_(w_1) ⊗ init`; since every matrix is
  arbitrary, this is the usual row-vector automaton with transposed
  matrices.
* "The binary digits below the leading 1" is `binTail n =
  (Nat.bits n).reverse.tail`, read most significant digit first
  (`ArcticAutomaton.run` is a left fold); `binTail 1 = []`.
* "g(n) finite and real for n >= 1" is `A.value n ≠ ⊥` for `1 ≤ n`;
  the value at `0` is never used.
* `T` is `Collatz.collatzT`. "g(n) >= g(T(n)) + delta*1_E(n) for every
  n >= 2" is `UniformDrop`, with `1_E(n)` the indicator
  `E.indicator (fun _ => δ) n` read in `ℝ` and added in `WithBot ℝ`.
  The three sets `E` are `evenSet` (even `n ≥ 2`), `oddSet` (odd
  `n ≥ 3`) and `allSet` (`n ≥ 2`).
* "The undeleted mixed binary-ternary system" is the literal system of
  Yolcu, Aaronson and Heule on strings `L u R`: binary digits `f` (0)
  and `t` (1), ternary digits `zero`, `one`, `two`, the dynamic rules
  `fR → R` and `tR → 2R`, the auxiliary rules
  `A: f0→0f, f1→0t, f2→1f, t0→1t, t1→2f, t2→2t` (`IsRuleA`) and
  `B: L0→Lt, L1→Lff, L2→Lft` (`IsRuleB`). A string `L u R` is its
  digit word `u : List Digit`; the canonical numeral `c(n)` is
  `canonical n`, the binary digits below the leading 1 of `n` as
  `f`/`t`.
* "A finite-dimensional affine max-plus interpretation" is
  `ArcticInterpretation d`: a vector `lvec` of dimension `d + 1` for
  `L` and an affine max-plus map for every digit and for `R`; the
  value of `L u R` (`ArcticInterpretation.val`) is the first
  coordinate of `R(u_k(... u_1(L)))`, the strings being read from
  left to right starting at `L`. The finiteness requirement is
  imposed only on the canonical numerals (`val (canonical n) ≠ ⊥` for
  `n ≥ 1`), which every interpretation whose `L` has a finite first
  coordinate preserved by all maps satisfies.
* "Weak contextual auxiliary comparisons" is `AuxWeak`: every A rule
  `l → r` satisfies `val (u ++ r ++ v) ≤ val (u ++ l ++ v)` in every
  context `u, v`, and every B rule (applied at `L`) satisfies
  `val (r ++ v) ≤ val (l ++ v)` for every `v`. Entrywise comparison of
  composite maps implies these comparisons.
* "A fixed positive scalar margin on either dynamic rule" is
  `DynMargin I δ`: in every context `u`, either `fR → R` drops the
  value by at least `δ` and `tR → 2R` is weak, or `tR → 2R` drops it
  by at least `δ` and `fR → R` is weak. Both rules strict is included.
* The claim is `statement`: the scalar obstruction for each of the
  three sets `E`, and the interpretation obstruction.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L5355

/-- `b(n)`: the most-significant-first binary word of `n` with its
leading 1 removed. -/
def binTail (n : ℕ) : List Bool :=
  (Nat.bits n).reverse.tail

/-- The max-plus affine map `x ↦ M ⊗ x ⊕ c`: coordinate `i` is
`max (max_j (M i j + x j)) (c i)` in `WithBot ℝ`. -/
def affineMap {d : ℕ} (M : Fin d → Fin d → WithBot ℝ) (c : Fin d → WithBot ℝ)
    (x : Fin d → WithBot ℝ) : Fin d → WithBot ℝ :=
  fun i => max (Finset.univ.sup fun j => M i j + x j) (c i)

/-- The affine max-plus scalar output `x ↦ r ⊗ x ⊕ r0`. -/
def affineOut {d : ℕ} (r : Fin d → WithBot ℝ) (r0 : WithBot ℝ)
    (x : Fin d → WithBot ℝ) : WithBot ℝ :=
  max (Finset.univ.sup fun j => r j + x j) r0

/-- A finite affine max-plus automaton on binary digits: an initial
vector, an affine map for each digit, and an affine scalar output. -/
structure ArcticAutomaton (d : ℕ) where
  /-- The initial vector. -/
  init : Fin d → WithBot ℝ
  /-- The digit matrices (`false` is 0, `true` is 1). -/
  mat : Bool → Fin d → Fin d → WithBot ℝ
  /-- The affine digit constants. -/
  cst : Bool → Fin d → WithBot ℝ
  /-- The output weights. -/
  out : Fin d → WithBot ℝ
  /-- The affine output constant. -/
  out0 : WithBot ℝ

/-- The state vector after reading a binary word from left to right. -/
def ArcticAutomaton.run {d : ℕ} (A : ArcticAutomaton d) (w : List Bool) :
    Fin d → WithBot ℝ :=
  w.foldl (fun x b => affineMap (A.mat b) (A.cst b) x) A.init

/-- `g(n)`: the automaton's value on the binary digits of `n` below
the leading 1. -/
def ArcticAutomaton.value {d : ℕ} (A : ArcticAutomaton d) (n : ℕ) : WithBot ℝ :=
  affineOut A.out A.out0 (A.run (binTail n))

/-- All even `n ≥ 2`. -/
def evenSet : Set ℕ :=
  {n | 2 ≤ n ∧ Even n}

/-- All odd `n ≥ 3`. -/
def oddSet : Set ℕ :=
  {n | 3 ≤ n ∧ Odd n}

/-- All `n ≥ 2`. -/
def allSet : Set ℕ :=
  {n | 2 ≤ n}

/-- `g(n) >= g(T(n)) + delta*1_E(n)` for every `n ≥ 2`. -/
def UniformDrop (g : ℕ → WithBot ℝ) (E : Set ℕ) (δ : ℝ) : Prop :=
  ∀ n : ℕ, 2 ≤ n →
    g (collatzT n) + ((E.indicator (fun _ => δ) n : ℝ) : WithBot ℝ) ≤ g n

/-- The scalar obstruction: no automaton value finite at every positive
integer has a uniform positive drop on `E`, for each of the three sets
`E`. -/
def scalarObstruction : Prop :=
  ∀ (d : ℕ) (A : ArcticAutomaton d), (∀ n : ℕ, 1 ≤ n → A.value n ≠ ⊥) →
    ∀ E ∈ ({evenSet, oddSet, allSet} : Set (Set ℕ)),
      ¬ ∃ δ : ℝ, 0 < δ ∧ UniformDrop A.value E δ

/-- The digits of the mixed binary-ternary system: binary `f` (0) and
`t` (1), ternary `zero`, `one`, `two`. -/
inductive Digit
  | f
  | t
  | zero
  | one
  | two
  deriving DecidableEq

/-- The A rules `xy → y'x'`:
`f0→0f, f1→0t, f2→1f, t0→1t, t1→2f, t2→2t`. -/
inductive IsRuleA : List Digit → List Digit → Prop
  | f0 : IsRuleA [Digit.f, Digit.zero] [Digit.zero, Digit.f]
  | f1 : IsRuleA [Digit.f, Digit.one] [Digit.zero, Digit.t]
  | f2 : IsRuleA [Digit.f, Digit.two] [Digit.one, Digit.f]
  | t0 : IsRuleA [Digit.t, Digit.zero] [Digit.one, Digit.t]
  | t1 : IsRuleA [Digit.t, Digit.one] [Digit.two, Digit.f]
  | t2 : IsRuleA [Digit.t, Digit.two] [Digit.two, Digit.t]

/-- The B rules at `L`: `L0→Lt, L1→Lff, L2→Lft` (the digit words
after `L`). -/
inductive IsRuleB : List Digit → List Digit → Prop
  | zero : IsRuleB [Digit.zero] [Digit.t]
  | one : IsRuleB [Digit.one] [Digit.f, Digit.f]
  | two : IsRuleB [Digit.two] [Digit.f, Digit.t]

/-- The canonical numeral `c(n) = L b(n) R`, as its digit word: the
binary digits below the leading 1 of `n` as `f`/`t`. -/
def canonical (n : ℕ) : List Digit :=
  (binTail n).map fun b => if b then Digit.t else Digit.f

/-- A finite-dimensional affine max-plus interpretation of the mixed
system: a vector for `L` and an affine max-plus map for every digit and
for `R`, in dimension `d + 1`. -/
structure ArcticInterpretation (d : ℕ) where
  /-- The vector of `L`. -/
  lvec : Fin (d + 1) → WithBot ℝ
  /-- The digit matrices. -/
  mat : Digit → Fin (d + 1) → Fin (d + 1) → WithBot ℝ
  /-- The affine digit constants. -/
  cst : Digit → Fin (d + 1) → WithBot ℝ
  /-- The matrix of `R`. -/
  matR : Fin (d + 1) → Fin (d + 1) → WithBot ℝ
  /-- The affine constant of `R`. -/
  cstR : Fin (d + 1) → WithBot ℝ

/-- The scalar value of the string `L u R`: the first coordinate of
`R(u_k(... u_1(L)))`. -/
def ArcticInterpretation.val {d : ℕ} (I : ArcticInterpretation d) (u : List Digit) :
    WithBot ℝ :=
  affineMap I.matR I.cstR
    (u.foldl (fun x a => affineMap (I.mat a) (I.cst a) x) I.lvec) 0

/-- Weak contextual auxiliary comparisons: every A rule is weakly
decreasing in every context, and every B rule at `L` is weakly
decreasing before every suffix. -/
def AuxWeak {d : ℕ} (I : ArcticInterpretation d) : Prop :=
  (∀ l r : List Digit, IsRuleA l r → ∀ u v : List Digit,
      I.val (u ++ r ++ v) ≤ I.val (u ++ l ++ v)) ∧
  (∀ l r : List Digit, IsRuleB l r → ∀ v : List Digit,
      I.val (r ++ v) ≤ I.val (l ++ v))

/-- A fixed positive scalar margin `δ` on either dynamic rule, the other
being weak, in every context. -/
def DynMargin {d : ℕ} (I : ArcticInterpretation d) (δ : ℝ) : Prop :=
  ((∀ u : List Digit, I.val u + (δ : WithBot ℝ) ≤ I.val (u ++ [Digit.f])) ∧
    (∀ u : List Digit, I.val (u ++ [Digit.two]) ≤ I.val (u ++ [Digit.t]))) ∨
  ((∀ u : List Digit, I.val u ≤ I.val (u ++ [Digit.f])) ∧
    (∀ u : List Digit, I.val (u ++ [Digit.two]) + (δ : WithBot ℝ) ≤ I.val (u ++ [Digit.t])))

/-- The interpretation obstruction: no interpretation finite on the
canonical numerals has weak contextual auxiliary comparisons and a
fixed positive margin on either dynamic rule. -/
def interpretationObstruction : Prop :=
  ∀ (d : ℕ) (I : ArcticInterpretation d), (∀ n : ℕ, 1 ≤ n → I.val (canonical n) ≠ ⊥) →
    AuxWeak I → ¬ ∃ δ : ℝ, 0 < δ ∧ DynMargin I δ

/-- The full claim: the scalar obstruction and its consequence for the
mixed binary-ternary system. -/
def statement : Prop :=
  scalarObstruction ∧ interpretationObstruction

end Collatz.L5355
