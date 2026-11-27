/-
Collatz/G2Divergence/L4500_RestrictedReturnPhaseDescent/Statement.lean --
the statement of claim L4500 (phase descent on two return alphabets).

Wiki claim: wiki/theory/g2_divergence/L4500_restricted_return_phase_descent.
Statement field: Let T be the positive shortcut Collatz map. Let x_j=T^{k_j}(n),
with
k_0=0 and k_{j+1}=k_j+d_j+1, where the literal parity word from x_j
is 1^{d_j}0. If all d_j are in {2,3}, the ordinary integer sources
A_j=x_j+T(x_j)-T^4(x_j) and
B_j=x_j+T(x_j)+T^2(x_j)-T^4(x_j)-T^5(x_j)
satisfy 0<B_j<A_j<x_j and T^{d_j+1}(A_j)=A_{j+1},
T^{d_j+1}(B_j)=B_{j+1}. Both output orbits diverge and have bounded
depth v2(T^k(y)+1), hence H2. For a sequence of paired depth blocks
32/23, at the start of each block B=(17A-33-12epsilon)/26,
with epsilon=0 for 32 and 1 for 23, and A mod 26 respectively
5 or 21. If instead all d_j are
in {2,4}, C_j=x_j+T^2(x_j)-T^5(x_j) satisfies 0<C_j<x_j and
T^{d_j+1}(C_j)=C_{j+1}; its orbit also diverges and has bounded depth.
All conclusions are conditional on one ordinary positive integer n
having the specified infinite literal return sequence.

Rendering notes:

* `T` is `collatzT` on ℕ. The point is the positive integer `n` (`0 < n`)
  and the return lengths are a sequence `d : ℕ → ℕ`; "n has the specified
  infinite literal return sequence" is the hypothesis `IsReturnSeq n d`:
  for every `j`, the literal parity word of length `d_j + 1` read from
  `x_j` (`parityWord`, the parities `T^i(x_j) mod 2` for `i ≤ d_j`, `true`
  for odd) is `1^{d_j} 0`. The times `k_j` are `retTime d j` and
  `x_j = T^{k_j}(n)` is `retPoint n d j`.
* The sources `A_j`, `B_j`, `C_j` are ordinary integers (`srcA`, `srcB`,
  `srcC`, valued in ℤ, the iterates `T^i(x_j)` cast from ℕ). Where the
  claim applies `T` to a source, the source is first shown positive
  (`0 < A_j`, `0 < B_j`, `0 < C_j`), so `T^{d_j+1}(A_j) = A_(j+1)` reads
  `T^{d_j+1}` of `(A_j).toNat` cast to ℤ equals `A_(j+1)`, and likewise
  for `B` and `C`.
* "Both output orbits" are the `T`-orbits of the positive integers `A_0`
  and `B_0` (their `toNat`s); "C's orbit" is that of `C_0`. Since
  `T^{d_j+1}(A_j) = A_(j+1)`, the sources are the orbit values at the
  times `k_j`.
* "Diverge" (`Diverges y`) is `T^k(y) → ∞`: every `M` is exceeded by
  `T^k(y)` for all large `k`. "Bounded depth v2(T^k(y)+1)" is
  `∃ V, ∀ k, depthSeq y k ≤ V` with `depthSeq` the depth sequence of L1012
  (`d_k = v_2(T^k(y)+1)`). "H2" is the corpus's H2 (L528's cofinal
  bounded-depth pd times, as in L1012): some `V` such that for every `N`
  there is a pd time `t ≥ N` (`IsPd` of L1012) with depth at most `V`.
  `OutputOrbit y` bundles the three.
* "Paired depth blocks 32/23" is the hypothesis that for every `i` the
  pair `(d_(2i), d_(2i+1))` is `(3,2)` or `(2,3)`; "the start of each
  block" is `j = 2i`. `epsilon` is `0` when `d_(2i) = 3` (block 32) and `1`
  when `d_(2i) = 2` (block 23). The division `B = (17A-33-12 epsilon)/26`
  is stated as the exact identity `26 B = 17 A - 33 - 12 epsilon` in ℤ,
  and "A mod 26 respectively 5 or 21" as `A % 26 = 5` for block 32 and
  `A % 26 = 21` for block 23 (the ℤ remainder).
* The two cases of the claim are separate conjuncts, each under its own
  alphabet hypothesis (all `d_j ∈ {2,3}`, resp. all `d_j ∈ {2,4}`), and
  the pairing clause is under the `{2,3}` alphabet together with the
  pairing hypothesis. Every conjunct is under `0 < n` and `IsReturnSeq n d`.
-/
import Mathlib
import Collatz.Core
import Collatz.G2Divergence.L1012_ShallowPdGapDepthEquivalence.Statement

namespace Collatz.L4500

open Collatz Collatz.L1012

/-- The return time `k_j`: `k_0 = 0` and `k_(j+1) = k_j + d_j + 1`. -/
def retTime (d : ℕ → ℕ) : ℕ → ℕ
  | 0 => 0
  | j + 1 => retTime d j + d j + 1

/-- The return point `x_j = T^(k_j)(n)`. -/
def retPoint (n : ℕ) (d : ℕ → ℕ) (j : ℕ) : ℕ :=
  collatzT^[retTime d j] n

/-- The literal parity word of length `len` read from `x`: the parities
`T^i(x) mod 2`, `i < len`, with `true` for odd. -/
def parityWord (x len : ℕ) : List Bool :=
  (List.range len).map fun i => decide (collatzT^[i] x % 2 = 1)

/-- `n` has the infinite literal return sequence `(d_j)`: the literal parity
word from each `x_j` is `1^{d_j} 0`. -/
def IsReturnSeq (n : ℕ) (d : ℕ → ℕ) : Prop :=
  ∀ j, parityWord (retPoint n d j) (d j + 1) = List.replicate (d j) true ++ [false]

/-- The ordinary integer source `A(x) = x + T(x) - T^4(x)`. -/
def srcA (x : ℕ) : ℤ :=
  (x : ℤ) + (collatzT x : ℤ) - (collatzT^[4] x : ℤ)

/-- The ordinary integer source
`B(x) = x + T(x) + T^2(x) - T^4(x) - T^5(x)`. -/
def srcB (x : ℕ) : ℤ :=
  (x : ℤ) + (collatzT x : ℤ) + (collatzT^[2] x : ℤ) - (collatzT^[4] x : ℤ) -
    (collatzT^[5] x : ℤ)

/-- The ordinary integer source `C(x) = x + T^2(x) - T^5(x)`. -/
def srcC (x : ℕ) : ℤ :=
  (x : ℤ) + (collatzT^[2] x : ℤ) - (collatzT^[5] x : ℤ)

/-- `T^k(y) → ∞`. -/
def Diverges (y : ℕ) : Prop :=
  ∀ M : ℕ, ∃ N : ℕ, ∀ k, N ≤ k → M < collatzT^[k] y

/-- The depths `v_2(T^k(y)+1)` are bounded. -/
def BoundedDepth (y : ℕ) : Prop :=
  ∃ V : ℕ, ∀ k, depthSeq y k ≤ V

/-- H2: a fixed bound on the depth holds at cofinally many pd times. -/
def H2 (y : ℕ) : Prop :=
  ∃ V : ℕ, ∀ N : ℕ, ∃ t, N ≤ t ∧ IsPd (depthSeq y) t ∧ depthSeq y t ≤ V

/-- The orbit of `y` diverges, has bounded depth, and satisfies H2. -/
def OutputOrbit (y : ℕ) : Prop :=
  Diverges y ∧ BoundedDepth y ∧ H2 y

/-- The full claim: the `{2,3}` alphabet (ordering, locks, output orbits and
the paired-block identity) and the `{2,4}` alphabet. -/
def statement : Prop :=
  ∀ (n : ℕ) (d : ℕ → ℕ), 0 < n → IsReturnSeq n d →
    ((∀ j, d j = 2 ∨ d j = 3) →
      (∀ j, 0 < srcB (retPoint n d j) ∧ srcB (retPoint n d j) < srcA (retPoint n d j) ∧
        srcA (retPoint n d j) < (retPoint n d j : ℤ)) ∧
      (∀ j, ((collatzT^[d j + 1] (srcA (retPoint n d j)).toNat : ℕ) : ℤ) =
        srcA (retPoint n d (j + 1))) ∧
      (∀ j, ((collatzT^[d j + 1] (srcB (retPoint n d j)).toNat : ℕ) : ℤ) =
        srcB (retPoint n d (j + 1))) ∧
      OutputOrbit (srcA (retPoint n d 0)).toNat ∧
      OutputOrbit (srcB (retPoint n d 0)).toNat ∧
      ((∀ i, (d (2 * i) = 3 ∧ d (2 * i + 1) = 2) ∨ (d (2 * i) = 2 ∧ d (2 * i + 1) = 3)) →
        ∀ i, 26 * srcB (retPoint n d (2 * i)) =
            17 * srcA (retPoint n d (2 * i)) - 33 -
              12 * (if d (2 * i) = 3 then 0 else 1) ∧
          srcA (retPoint n d (2 * i)) % 26 = if d (2 * i) = 3 then 5 else 21)) ∧
    ((∀ j, d j = 2 ∨ d j = 4) →
      (∀ j, 0 < srcC (retPoint n d j) ∧ srcC (retPoint n d j) < (retPoint n d j : ℤ)) ∧
      (∀ j, ((collatzT^[d j + 1] (srcC (retPoint n d j)).toNat : ℕ) : ℤ) =
        srcC (retPoint n d (j + 1))) ∧
      Diverges (srcC (retPoint n d 0)).toNat ∧ BoundedDepth (srcC (retPoint n d 0)).toNat)

end Collatz.L4500
