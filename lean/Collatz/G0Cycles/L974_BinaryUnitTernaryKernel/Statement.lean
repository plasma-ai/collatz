/-
Collatz/G0Cycles/L974_BinaryUnitTernaryKernel/Statement.lean -- the
statement of claim L974 (the binary kernel as the unit ternary
restrictions).

Wiki claim: wiki/theory/g0_cycles/L974_binary_unit_ternary_kernel.
Statement field: Let f be a function from the nonnegative integers to
any set, with f(2n)=f(n) and f(2n+1)=f(3n+2) for every n>=0. Let K_2(f)
be the set of functions n -> f(2^a n+s), a>=0, 0<=s<2^a, and let U_3(f)
be the set of functions n -> f(3^k n+r), k>=1, 0<r<3^k, 3 not dividing
r. Then K_2(f)={f} union U_3(f). For each such k,r there exist a binary
word w of length A with exactly k ones and an integer 0<s<2^A, with
k<=A<=4k, such that every s+2^A n, n>=0, has actual shortcut word w and
T^A(s+2^A n)=r+3^k n. The family U_3(f) is closed under g(n) ->
g(bn+d) for b=2,3 and 0<=d<b. Consequently, if K_2(f) is finite, every
member of U_3(f) has finite binary and ternary kernels, each contained
in U_3(f). More precisely, if e>=1, 0<c<3^e and 3 does not divide c,
the binary kernel of n -> f(3^e n+c) consists exactly of all unit
ternary restrictions at levels k>=e. Its finiteness is equivalent to
finiteness of K_2(f). No finiteness is asserted.

Rendering notes:

* "A function from the nonnegative integers to any set" is
  `f : ℕ → α` for `α : Type`, with the two shortcut-invariance
  hypotheses `f (2 * n) = f n` and `f (2 * n + 1) = f (3 * n + 2)` for
  all `n : ℕ`; the value `f 0` is unrestricted by them.
* Kernels and restrictions are sets of functions `ℕ → α`
  (`Set (ℕ → α)`), so the set equalities are equalities of functions on
  all of `ℕ`, not counts of affine expressions. `K_2(g)` is
  `binKernel g`, and `terKernel g` is the analogous ternary kernel
  (`3 ^ a * n + s`, `s < 3 ^ a`).
* `U_3(f)` is `unitTernary f`, the case `e = 1` of
  `unitTernaryFrom f e`, the unit restrictions at levels `k ≥ e`
  (`0 < r < 3 ^ k`, `¬ 3 ∣ r`).
* `T` is Core's shortcut map `collatzT` and `T^A` its `A`-fold
  iterate `collatzT^[A]`. "Binary word" is `List Bool`, a letter being
  `true` exactly when the corresponding shortcut iterate is odd, and
  "exactly k ones" is `w.count true = k`. "Has actual shortcut word w"
  is `followsWord w x`: for every index `i < w.length`, `T^i(x)` is odd
  iff `w[i] = true`.
* The word-and-clock part quantifies over every `k ≥ 1` and every
  `r` with `0 < r < 3 ^ k` and `¬ 3 ∣ r`, and states, for the one word
  `w` of length `A` and the one `s`, the clauses `w.length = A`,
  `w.count true = k`, `k ≤ A ≤ 4 * k`, `0 < s < 2 ^ A`, and, for every
  `n : ℕ`, `followsWord w (s + 2 ^ A * n)` and
  `collatzT^[A] (s + 2 ^ A * n) = r + 3 ^ k * n`.
* Closure of `U_3(f)` is stated for `b = 2` and `b = 3` and `d < b`.
  "Finite binary and ternary kernels, each contained in `U_3(f)`" is
  `Set.Finite` of `binKernel g` and `terKernel g` together with their
  inclusions in `unitTernary f`, under the hypothesis
  `(binKernel f).Finite`.
* The last part is stated for `1 ≤ e`, `0 < c < 3 ^ e` and `¬ 3 ∣ c`:
  `binKernel` of `n ↦ f (3 ^ e * n + c)` equals `unitTernaryFrom f e`,
  and it is finite iff `binKernel f` is. "No finiteness is asserted"
  has no formal content: nothing is stated about finiteness except
  these implications and equivalences.
-/
import Collatz.Core
import Mathlib.Data.Set.Finite.Basic
import Mathlib.Data.List.Basic

namespace Collatz.L974

/-- The binary kernel `K_2(g)`: the functions
`n ↦ g(2^a n + s)`, `a ≥ 0`, `0 ≤ s < 2^a`. -/
def binKernel {α : Type} (g : ℕ → α) : Set (ℕ → α) :=
  {h | ∃ a s : ℕ, s < 2 ^ a ∧ h = fun n => g (2 ^ a * n + s)}

/-- The ternary kernel of `g`: the functions
`n ↦ g(3^a n + s)`, `a ≥ 0`, `0 ≤ s < 3^a`. -/
def terKernel {α : Type} (g : ℕ → α) : Set (ℕ → α) :=
  {h | ∃ a s : ℕ, s < 3 ^ a ∧ h = fun n => g (3 ^ a * n + s)}

/-- The unit ternary restrictions of `f` at levels `k ≥ e`: the
functions `n ↦ f(3^k n + r)`, `0 < r < 3^k`, `3 ∤ r`. -/
def unitTernaryFrom {α : Type} (f : ℕ → α) (e : ℕ) : Set (ℕ → α) :=
  {h | ∃ k r : ℕ, e ≤ k ∧ 0 < r ∧ r < 3 ^ k ∧ ¬ 3 ∣ r ∧
    h = fun n => f (3 ^ k * n + r)}

/-- `U_3(f)`: the unit ternary restrictions at all levels `k ≥ 1`. -/
def unitTernary {α : Type} (f : ℕ → α) : Set (ℕ → α) :=
  unitTernaryFrom f 1

/-- `w` is the actual shortcut word of `x`: for each `i < |w|`, the
`i`-th shortcut iterate `T^i(x)` is odd exactly when the `i`-th letter
of `w` is `true`. -/
def followsWord (w : List Bool) (x : ℕ) : Prop :=
  ∀ i (h : i < w.length), (collatzT^[i] x % 2 = 1 ↔ w[i] = true)

/-- The full claim: for `f` with `f(2n) = f(n)` and
`f(2n+1) = f(3n+2)`, the binary kernel is `{f} ∪ U_3(f)`; every unit
restriction has a binary word with the literal clock
`T^A(s + 2^A n) = r + 3^k n`; `U_3(f)` is closed under `g(bn+d)` for
`b = 2, 3`; finiteness of `K_2(f)` gives finite binary and ternary
kernels inside `U_3(f)` for every member; and the binary kernel of
`n ↦ f(3^e n + c)` is `unitTernaryFrom f e`, finite iff `K_2(f)`
is. -/
def statement : Prop :=
  ∀ (α : Type) (f : ℕ → α),
    (∀ n : ℕ, f (2 * n) = f n ∧ f (2 * n + 1) = f (3 * n + 2)) →
    binKernel f = {f} ∪ unitTernary f ∧
    (∀ k r : ℕ, 1 ≤ k → 0 < r → r < 3 ^ k → ¬ 3 ∣ r →
      ∃ (A : ℕ) (w : List Bool) (s : ℕ), w.length = A ∧ w.count true = k ∧
        k ≤ A ∧ A ≤ 4 * k ∧ 0 < s ∧ s < 2 ^ A ∧
        ∀ n : ℕ, followsWord w (s + 2 ^ A * n) ∧
          collatzT^[A] (s + 2 ^ A * n) = r + 3 ^ k * n) ∧
    (∀ g ∈ unitTernary f, ∀ b d : ℕ, (b = 2 ∨ b = 3) → d < b →
      (fun n => g (b * n + d)) ∈ unitTernary f) ∧
    ((binKernel f).Finite → ∀ g ∈ unitTernary f,
      (binKernel g).Finite ∧ binKernel g ⊆ unitTernary f ∧
      (terKernel g).Finite ∧ terKernel g ⊆ unitTernary f) ∧
    (∀ e c : ℕ, 1 ≤ e → 0 < c → c < 3 ^ e → ¬ 3 ∣ c →
      binKernel (fun n => f (3 ^ e * n + c)) = unitTernaryFrom f e ∧
      ((binKernel (fun n => f (3 ^ e * n + c))).Finite ↔ (binKernel f).Finite))

end Collatz.L974
