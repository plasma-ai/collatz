/-
Collatz/G2Divergence/L963_SparseZeroSlopeRankObstruction/Statement.lean
-- the statement of claim L963 (sparse zero-slope rank obstruction).

Wiki claim: wiki/theory/g2_divergence/L963_sparse_zero_slope_rank_obstruction.
Statement field: Fix finite integers K,d>=1. Read canonical positive binary words
low bit first. The first bit b sets memory q=b and a finite real
row u_b; each later bit e multiplies the row in max-plus arithmetic
by A_(q,e) and updates q to (2q+e) mod 2^K; finish with a finite
real column h_q. For each q, A_(q,0) has finite real entries exactly
on and above the diagonal, and A_(q,1) exactly on and below it;
all other entries are minus infinity. Suppose u_b[0]>=1, h_q[0]>=0,
A_(q,e)[0,0]=1 and every diagonal entry of every A_(q,0) is at
most one. Let R(n) be the resulting scalar word value, so R(n)
is at least the binary length of n. No such R satisfies
R(T(n))<=R(n) for every n>=2 with v_2(n+1)<=2. Hence the same
coefficient class fails at every larger depth cap. Arbitrary finite
memory, dimension, signed finite weights and one-digit diagonals
are included. Zero-digit diagonals above one, other support patterns,
and restrictions on one actual whole future are not covered.
[map: shortcut T; arithmetic: max-plus]

Rendering notes:

* The map `T` is the corpus's shortcut map `collatzT`.
* The canonical positive binary word of `n ≥ 1` is `Nat.digits 2 n`,
  which lists the least-significant bit first and ends in the leading
  digit `1`; its first entry is the first bit `b`, and `rankR` reads the
  rest of the list as the later bits. Binary length is the length of
  that list, cast to ℝ. `n = 0`, whose word is empty, gets the junk
  value `rankR C 0 = 0`; the claim never evaluates it (`T n ≥ 1` for
  `n ≥ 2`).
* `K` is a natural number with `1 ≤ K`; the dimension `d ≥ 1` is the
  instance `[NeZero d]`, the states are `Fin d`, and the persistent
  state `[0]` is `0 : Fin d`. Memories are `Fin (2 ^ K)`: the first bit
  `b` sets `q = b mod 2^K`, which is `b` itself since `K ≥ 1`, and a
  later bit `e` updates `q` to `(2q + e) mod 2^K` (`memStep`), after
  its matrix `A_(q,e)` has been applied at the current memory `q`.
* A digit matrix is stored by its finite real entries only (a
  `Coeffs` record): `A₀ q i j` is the entry `A_(q,0)[i,j]`, read only
  on and above the diagonal (`i ≤ j`), and `A₁ q i j` is `A_(q,1)[i,j]`,
  read only on and below it (`j ≤ i`); the values of these functions
  off that support are never read, which renders the minus-infinity
  entries. The row step `rowStep` is the max-plus product of a row
  with that matrix: `(v A)_j = max over i ≤ j of v_i + A_(q,0)[i,j]`
  for a zero bit and `max over i ≥ j of v_i + A_(q,1)[i,j]` for a one
  bit (`Finset.sup'` over `Finset.Iic j` and `Finset.Ici j`, nonempty
  since they contain `j`). The rows `u_0`, `u_1` and columns `h_q`
  are real (finite); finishing with the column is
  `max_j (v_j + h_q[j])` (`Finset.sup'` over all states).
* The weights are arbitrary signed reals; the hypotheses are exactly
  `u_b[0] ≥ 1` for both `b`, `h_q[0] ≥ 0` and `A_(q,e)[0,0] = 1` for
  every memory and both digits, and `A_(q,0)[i,i] ≤ 1` for every
  memory and state. No bound is placed on the diagonal of `A_(q,1)`.
* "so R(n) is at least the binary length of n" is stated as the first
  conjunct, for every `n ≥ 1`.
* The bounded-depth hypothesis `v_2(n+1) <= 2` is rendered at a
  general cap `c ≥ 2` as `padicValNat 2 (n + 1) ≤ c`, so the cap
  `c = 2` of the prose and "every larger depth cap" are both covered;
  the conclusion is the negation of `R (T n) ≤ R n` for all `n ≥ 2`
  within the cap.
* The sentences "Arbitrary finite memory, dimension, signed finite
  weights and one-digit diagonals are included" and "... are not
  covered" are scope remarks: the first is the generality of the
  quantifiers above, the second states no formal content.
-/
import Collatz.Core
import Mathlib.Basic.Real.Basic
import Mathlib.Data.Nat.Digits.Defs
import Mathlib.NumberTheory.Padics.PadicVal.Basic
import Mathlib.Order.Interval.Finset.Fin

namespace Collatz.L963

/-- The finite real data of a sparse max-plus rank in memory `K` and
dimension `d`: the initial rows `u_0`, `u_1`, the finite entries of the
digit matrices `A_(q,0)` (read on and above the diagonal) and
`A_(q,1)` (read on and below it), and the terminal columns `h_q`. -/
structure Coeffs (K d : ℕ) where
  /-- The initial row `u_0` of the first bit `0`. -/
  u₀ : Fin d → ℝ
  /-- The initial row `u_1` of the first bit `1`. -/
  u₁ : Fin d → ℝ
  /-- The finite entries `A_(q,0)[i,j]`, `i ≤ j`. -/
  A₀ : Fin (2 ^ K) → Fin d → Fin d → ℝ
  /-- The finite entries `A_(q,1)[i,j]`, `j ≤ i`. -/
  A₁ : Fin (2 ^ K) → Fin d → Fin d → ℝ
  /-- The terminal columns `h_q`. -/
  h : Fin (2 ^ K) → Fin d → ℝ

variable {K d : ℕ}

/-- The memory update `q ↦ (2q + e) mod 2^K` after a bit `e`. -/
def memStep (K : ℕ) (q : Fin (2 ^ K)) (e : ℕ) : Fin (2 ^ K) :=
  ⟨(2 * q + e) % 2 ^ K, Nat.mod_lt _ (Nat.two_pow_pos K)⟩

/-- The max-plus product of the row `v` with the digit matrix
`A_(q,e)`: `max_{i ≤ j} v_i + A_(q,0)[i,j]` for `e = 0` and
`max_{i ≥ j} v_i + A_(q,1)[i,j]` otherwise. -/
def rowStep (C : Coeffs K d) (q : Fin (2 ^ K)) (e : ℕ) (v : Fin d → ℝ) : Fin d → ℝ :=
  fun j =>
    if e = 0 then (Finset.Iic j).sup' Finset.nonempty_Iic (fun i => v i + C.A₀ q i j)
    else (Finset.Ici j).sup' Finset.nonempty_Ici (fun i => v i + C.A₁ q i j)

/-- The value of the remaining bits from memory `q` and row `v`: each
bit multiplies the row by its digit matrix at the current memory and
updates the memory; the empty remainder finishes with the column,
`max_j (v_j + h_q[j])`. -/
def evalFrom (C : Coeffs K d) [NeZero d] : Fin (2 ^ K) → (Fin d → ℝ) → List ℕ → ℝ
  | q, v, [] => Finset.univ.sup' Finset.univ_nonempty (fun j => v j + C.h q j)
  | q, v, e :: t => evalFrom C (memStep K q e) (rowStep C q e v) t

/-- The scalar word value `R(n)`: the first bit `b` of the low-first
binary word sets the memory `b mod 2^K` and the row `u_b`, and the
later bits are read by `evalFrom`. Junk value `0` at `n = 0`. -/
def rankR (C : Coeffs K d) [NeZero d] (n : ℕ) : ℝ :=
  match Nat.digits 2 n with
  | [] => 0
  | b :: t => evalFrom C ⟨b % 2 ^ K, Nat.mod_lt _ (Nat.two_pow_pos K)⟩
      (if b = 0 then C.u₀ else C.u₁) t

/-- The full claim: for every memory `K ≥ 1`, dimension `d ≥ 1` and
coefficient record with `u_b[0] ≥ 1`, `h_q[0] ≥ 0`, `A_(q,e)[0,0] = 1`
and zero-digit diagonals at most one, the word value is at least the
binary length, and at every depth cap `c ≥ 2` the inequality
`R (T n) ≤ R n` fails for some `n ≥ 2` with `v_2 (n + 1) ≤ c`. -/
def statement : Prop :=
  ∀ (K d : ℕ) [NeZero d], 1 ≤ K → ∀ C : Coeffs K d,
    1 ≤ C.u₀ 0 → 1 ≤ C.u₁ 0 → (∀ q, 0 ≤ C.h q 0) →
    (∀ q, C.A₀ q 0 0 = 1) → (∀ q, C.A₁ q 0 0 = 1) → (∀ q i, C.A₀ q i i ≤ 1) →
    (∀ n : ℕ, 1 ≤ n → ((Nat.digits 2 n).length : ℝ) ≤ rankR C n) ∧
    ∀ c : ℕ, 2 ≤ c →
      ¬ (∀ n : ℕ, 2 ≤ n → padicValNat 2 (n + 1) ≤ c →
          rankR C (Collatz.collatzT n) ≤ rankR C n)

end Collatz.L963
