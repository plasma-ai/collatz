/-
Collatz/G2Divergence/L961_ComplementaryMatrixRankObstruction/Statement.lean
-- the statement of claim L961 (complementary matrix rank obstruction).

Wiki claim: wiki/theory/g2_divergence/L961_complementary_matrix_rank_obstruction.
Statement field: Fix s>=1 and a nonempty finite family of ordinary two-by-two values
H_j(n)=u_(j,r) A_(j,b_0)...A_(j,b_(ell-1)) v_(j,r), where the
canonical binary word is read least significant bit first,
r=n mod 2^s, and all boundary-vector entries are positive rationals.
Each digit pair has positive rational scalar factors A_0=x C_0,
A_1=y C_1. It is either C_0 with rows (a,c),(d,b), C_1=J C_0 J,
J with rows (0,1),(1,0), with a,b,c,d>0 and
kappa=(a-b)^2-(c-d)^2 nonzero, or the positive shear pair
C_0 with rows (1,h),(0,1), C_1 with rows (1,0),(k,1), h,k>0.
All displayed matrix parameters are rational.
Take R to be the finite sum or maximum of the H_j, optionally
including binary length as an additional summand or maximum entry.
No such R tends to plus infinity with n and satisfies
R(T(n))<=R(n) for every n>=2 with v_2(n+1)<=2.
The proof uses actual positive 110 segments, not arbitrary residue
paths. Their endpoints share residue -5 modulo 2^s and the output
has one more bit. A period-six carry loop or a period-eighteen
carry loop defeats the entire finite mixture. The conclusion applies
at every larger cap, but excludes this rank class, not divergence.
[map: shortcut T]

Rendering notes:

* The map `T` is the corpus's shortcut map `collatzT`.
* The canonical binary word of `n` is `Nat.digits 2 n`, which lists the
  least-significant bit first (and is empty at `n = 0`); `wordProd` is
  the ordinary product `A_(b_0) ... A_(b_(ell-1))` of the digit matrices
  along that list, with `digitMat` sending the digit `0` to `A_0` and
  any other digit (here only `1`) to `A_1`. Binary length is the length
  of that list, cast to ℚ.
* The finite family is indexed by an arbitrary nonempty finite type
  `ι` (`[Fintype ι] [Nonempty ι]`); component `j` is a `Component s`
  record: the scalars `x`, `y`, the unscaled pair `C₀`, `C₁` and the
  boundary rows `u r` and columns `v r` for the residues
  `r : Fin (2 ^ s)`. `Component.Admissible` imposes `x, y > 0`, the
  digit-pair shape `IsDigitPair`, and strict positivity of every
  boundary entry. `H` is the dot product `u_r . (wordProd *ᵥ v_r)`
  with `r = n mod 2^s` and `A_0 = x • C_0`, `A_1 = y • C_1`.
* All values and parameters are rational (`ℚ`), as the statement says.
  `IsDigitPair` is the disjunction of the two displayed shapes: the
  complementary form `C_0 = !![a, c; d, b]`, `C_1 = J * C_0 * J` with
  `a, b, c, d > 0` and `kappa ≠ 0`, or the shear pair
  `!![1, h; 0, 1]`, `!![1, 0; k, 1]` with `h, k > 0`.
* `rank F useMax withLength` is `R`: `useMax = false` is the finite sum
  and `useMax = true` the maximum (`Finset.sup'` over the nonempty
  index type) of the `H_j`; `withLength = true` adds the binary length
  as an extra summand or maximum entry. The claim quantifies over all
  four choices.
* "R tends to plus infinity with n" is
  `Filter.Tendsto R Filter.atTop Filter.atTop` on `ℕ → ℚ`.
* The bounded-depth hypothesis `v_2(n+1) <= 2` is rendered at a general
  cap `d ≥ 2` as `padicValNat 2 (n + 1) ≤ d`, so the cap `d = 2` of the
  prose and "every larger cap" are both covered; the conclusion is the
  negation of the conjunction of coercivity and weak decrease on every
  guarded step.
* The sentences about the proof (actual 110 segments, shared residue
  `-5`, one more output bit, the period-six and period-eighteen carry
  loops) describe the proof's device, not formal content; "excludes
  this rank class, not divergence" is a scope remark.
-/
import Collatz.Core
import Mathlib.Data.Matrix.Mul
import Mathlib.LinearAlgebra.Matrix.Notation
import Mathlib.Data.Nat.Digits.Defs
import Mathlib.NumberTheory.Padics.PadicVal.Basic
import Mathlib.Order.Filter.AtTopBot.Defs
import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Data.Fintype.BigOperators

namespace Collatz.L961

open Matrix

/-- The swap matrix `J` with rows `(0,1)`, `(1,0)`. -/
def swapJ : Matrix (Fin 2) (Fin 2) ℚ := !![0, 1; 1, 0]

/-- The admissible unscaled digit pairs: either the complementary form
`C₀ = !![a, c; d, b]`, `C₁ = J C₀ J` with `a, b, c, d > 0` and
`kappa = (a-b)^2 - (c-d)^2 ≠ 0`, or the positive shear pair
`C₀ = !![1, h; 0, 1]`, `C₁ = !![1, 0; k, 1]` with `h, k > 0`. -/
def IsDigitPair (C₀ C₁ : Matrix (Fin 2) (Fin 2) ℚ) : Prop :=
  (∃ a b c d : ℚ, 0 < a ∧ 0 < b ∧ 0 < c ∧ 0 < d ∧ (a - b) ^ 2 - (c - d) ^ 2 ≠ 0 ∧
      C₀ = !![a, c; d, b] ∧ C₁ = swapJ * C₀ * swapJ) ∨
  (∃ h k : ℚ, 0 < h ∧ 0 < k ∧ C₀ = !![1, h; 0, 1] ∧ C₁ = !![1, 0; k, 1])

/-- One component `H_j` of the finite family: the digit scalars `x`, `y`,
the unscaled pair `C₀`, `C₁`, and the boundary rows `u r` and columns
`v r` indexed by the residues `r` modulo `2^s`. -/
structure Component (s : ℕ) where
  /-- The scalar factor of the digit `0`. -/
  x : ℚ
  /-- The scalar factor of the digit `1`. -/
  y : ℚ
  /-- The unscaled matrix of the digit `0`. -/
  C₀ : Matrix (Fin 2) (Fin 2) ℚ
  /-- The unscaled matrix of the digit `1`. -/
  C₁ : Matrix (Fin 2) (Fin 2) ℚ
  /-- The boundary rows `u_r`. -/
  u : Fin (2 ^ s) → Fin 2 → ℚ
  /-- The boundary columns `v_r`. -/
  v : Fin (2 ^ s) → Fin 2 → ℚ

/-- A component is admissible: positive scalars, an admissible digit
pair, and strictly positive boundary entries. -/
def Component.Admissible {s : ℕ} (F : Component s) : Prop :=
  0 < F.x ∧ 0 < F.y ∧ IsDigitPair F.C₀ F.C₁ ∧ (∀ r i, 0 < F.u r i) ∧ (∀ r i, 0 < F.v r i)

/-- The matrix attached to a binary digit: `A₀` for `0`, `A₁` otherwise. -/
def digitMat (A₀ A₁ : Matrix (Fin 2) (Fin 2) ℚ) (b : ℕ) : Matrix (Fin 2) (Fin 2) ℚ :=
  if b = 0 then A₀ else A₁

/-- The ordinary product `A_(b_0) ⋯ A_(b_(ell-1))` along the
least-significant-bit-first binary word of `n`. -/
def wordProd (A₀ A₁ : Matrix (Fin 2) (Fin 2) ℚ) (n : ℕ) : Matrix (Fin 2) (Fin 2) ℚ :=
  ((Nat.digits 2 n).map (digitMat A₀ A₁)).prod

/-- `H_j(n) = u_r A_(b_0) ⋯ A_(b_(ell-1)) v_r` with `r = n mod 2^s`,
`A_0 = x C_0` and `A_1 = y C_1`. -/
def Component.H {s : ℕ} (F : Component s) (n : ℕ) : ℚ :=
  dotProduct (F.u ⟨n % 2 ^ s, Nat.mod_lt _ (pow_pos (by norm_num) s)⟩)
    (wordProd (F.x • F.C₀) (F.y • F.C₁) n *ᵥ
      F.v ⟨n % 2 ^ s, Nat.mod_lt _ (pow_pos (by norm_num) s)⟩)

/-- The rank `R`: the finite sum (`useMax = false`) or maximum
(`useMax = true`) of the components, with the binary length as an extra
summand or maximum entry when `withLength = true`. -/
def rank {s : ℕ} {ι : Type} [Fintype ι] [Nonempty ι] (F : ι → Component s)
    (useMax withLength : Bool) (n : ℕ) : ℚ :=
  if useMax then
    if withLength then
      max (Finset.univ.sup' Finset.univ_nonempty fun j => (F j).H n)
        ((Nat.digits 2 n).length : ℚ)
    else Finset.univ.sup' Finset.univ_nonempty fun j => (F j).H n
  else
    if withLength then (∑ j, (F j).H n) + ((Nat.digits 2 n).length : ℚ)
    else ∑ j, (F j).H n

/-- The full claim: for every `s ≥ 1`, every nonempty finite family of
admissible components, each of the four rank shapes, and every depth cap
`d ≥ 2`, the rank does not both tend to infinity and weakly decrease
along every guarded step of the shortcut map. -/
def statement : Prop :=
  ∀ s : ℕ, 1 ≤ s →
  ∀ (ι : Type) [Fintype ι] [Nonempty ι] (F : ι → Component s), (∀ j, (F j).Admissible) →
  ∀ useMax withLength : Bool, ∀ d : ℕ, 2 ≤ d →
    ¬ (Filter.Tendsto (rank F useMax withLength) Filter.atTop Filter.atTop ∧
      ∀ n : ℕ, 2 ≤ n → padicValNat 2 (n + 1) ≤ d →
        rank F useMax withLength (Collatz.collatzT n) ≤ rank F useMax withLength n)

end Collatz.L961
