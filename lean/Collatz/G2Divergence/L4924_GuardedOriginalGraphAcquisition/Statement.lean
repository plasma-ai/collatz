/-
Collatz/G2Divergence/L4924_GuardedOriginalGraphAcquisition/Statement.lean
-- the statement of claim L4924 (an originally paid graph after a
depth-three entrance).

Wiki claim: wiki/theory/g2_divergence/L4924_guarded_original_graph_acquisition.
Statement field: Let T be the positive ternary shortcut map, z=x+1, I=110,
R_d=1^d0, U=I^4 0 I^2, J9(x)=(x+1)^9/2^(8v2(x+1)),
G(z)=17z/36-19/9, and M(z)=(334611z+285772)/2097152.
If the literal parity word of n>0 starts U R_3 11, then
m=M(n+1)-1 is a positive integer with J9(m)<2^(-16)J9(n).
At input clock 23 and source clock 4,
T^4(m)+1=G(T^23(n)+1). If the whole input tail at that cut is
a concatenation of R_2 and R_3, the same original m diverges
and has bounded complete future depth D<=18 at every source cut.
No arbitrary-H2 acquisition is asserted.

Rendering notes:

* `T` is `collatzT` on ℕ; `z = x + 1` is only the coordinate of the
  prose (the statement is phrased on `x` and the rational `x + 1`).
  Words are `List ℕ` with letters 0 and 1 (1 = odd step), written in
  time order; `I`, `R d`, `U` are `wordI`, `wordR d`, `wordU`, with
  `I^4`, `I^2` the flattened `List.replicate`. `U R_3 11` is
  `wordU ++ wordR 3 ++ [1, 1]`, of length 25.
* "The literal parity word of n starts with w" is `StartsWith n w`:
  `parityVec n i = w[i]` for every `i < |w|` (`parityVec` is Core's
  `T^i(n) mod 2`).
* `J9` is `J9 x = (x+1)^9 / 2^(8 v2(x+1))` in ℚ for `x : ℕ`, `v2` being
  `padicValNat 2`; `G`, `M` are rational functions on ℚ.
* "m = M(n+1)-1 is a positive integer" is the existence of `m : ℕ` with
  `0 < m` and `(m : ℚ) = M (n+1) - 1`; the later assertions are about
  this same `m`. `2^(-16)` is `(2 : ℚ)^(-16 : ℤ)`.
* "At input clock 23 and source clock 4" is the equation
  `T^4(m) + 1 = G(T^23(n) + 1)` in ℚ with `T^k = collatzT^[k]`; it is
  asserted for every such `n`, whatever the tail.
* "The whole input tail at that cut is a concatenation of R_2 and R_3"
  is `RTail n 23`: there is a choice `b j` of block (`true` = R_3,
  `false` = R_2) for each `j : ℕ` such that, for every `N`, the parity
  word of `n` from clock 23 on starts with `blockWord b N`, the
  concatenation of the first `N` blocks.
* "Diverges" is `Tendsto (fun k => T^k(m)) atTop atTop`.
* The complete future depth is `D(x) = sup_{s>=0}(3 d(T^s x) - 2s)` with
  `d(x) = v2(x+1)` (`depth`). "`D(T^t m) <= 18` at every source cut `t`"
  is `FutureDepthLE (T^t m) 18` for every `t`, where `FutureDepthLE x B`
  says every term `3 d(T^s x) - 2s` of the supremum is at most `B`
  (in ℤ), which is `D(x) <= B`.
* "No arbitrary-H2 acquisition is asserted" is a disclaimer: nothing is
  asserted for inputs that do not carry the guard word.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L4924

/-- `I = 110`. -/
def wordI : List ℕ := [1, 1, 0]

/-- `R_d = 1^d 0`. -/
def wordR (d : ℕ) : List ℕ := List.replicate d 1 ++ [0]

/-- `U = I^4 0 I^2`. -/
def wordU : List ℕ :=
  (List.replicate 4 wordI).flatten ++ [0] ++ (List.replicate 2 wordI).flatten

/-- The literal parity word of `n` starts with `w`: its first `|w|`
entries `T^i(n) mod 2` are the letters of `w`. -/
def StartsWith (n : ℕ) (w : List ℕ) : Prop :=
  ∀ i (h : i < w.length), parityVec n i = w[i]

/-- `d(x) = v2(x+1)`, the depth of `x`. -/
def depth (x : ℕ) : ℕ := padicValNat 2 (x + 1)

/-- `J9(x) = (x+1)^9 / 2^(8 v2(x+1))`. -/
def J9 (x : ℕ) : ℚ := ((x : ℚ) + 1) ^ 9 / 2 ^ (8 * depth x)

/-- `G(z) = 17z/36 - 19/9`. -/
def G (z : ℚ) : ℚ := 17 * z / 36 - 19 / 9

/-- `M(z) = (334611 z + 285772)/2097152`. -/
def M (z : ℚ) : ℚ := (334611 * z + 285772) / 2097152

/-- `D(x) <= B`, where `D(x) = sup_{s>=0}(3 d(T^s x) - 2s)`: every term
of the supremum is at most `B`. -/
def FutureDepthLE (x : ℕ) (B : ℤ) : Prop :=
  ∀ s : ℕ, (3 * (depth (collatzT^[s] x) : ℤ) - 2 * s) ≤ B

/-- The concatenation `R_{c_0} R_{c_1} ... R_{c_{N-1}}` of the first
`N` blocks, block `j` being `R_3` if `b j` and `R_2` otherwise. -/
def blockWord (b : ℕ → Bool) (N : ℕ) : List ℕ :=
  ((List.range N).map fun j => if b j then wordR 3 else wordR 2).flatten

/-- The whole input tail of `n` from clock `c` on is a concatenation of
`R_2` and `R_3`: a block choice `b` such that every finite
concatenation of the first `N` blocks is a prefix of the parity word
of `n` read from clock `c`. -/
def RTail (n c : ℕ) : Prop :=
  ∃ b : ℕ → Bool, ∀ N : ℕ, ∀ i (h : i < (blockWord b N).length),
    parityVec n (c + i) = (blockWord b N)[i]

/-- The full claim: for every `n > 0` whose parity word starts
`U R_3 11`, the positive integer `m = M(n+1) - 1` pays
`J9(m) < 2^(-16) J9(n)`, satisfies `T^4(m)+1 = G(T^23(n)+1)`, and, when
the input tail from clock 23 is a concatenation of `R_2` and `R_3`,
diverges with future depth at most 18 at every cut. -/
def statement : Prop :=
  ∀ n : ℕ, 0 < n → StartsWith n (wordU ++ wordR 3 ++ [1, 1]) →
    ∃ m : ℕ, 0 < m ∧ (m : ℚ) = M ((n : ℚ) + 1) - 1 ∧
      J9 m < (2 : ℚ) ^ (-16 : ℤ) * J9 n ∧
      ((collatzT^[4] m : ℕ) : ℚ) + 1 = G (((collatzT^[23] n : ℕ) : ℚ) + 1) ∧
      (RTail n 23 →
        Filter.Tendsto (fun k => collatzT^[k] m) Filter.atTop Filter.atTop ∧
        ∀ t : ℕ, FutureDepthLE (collatzT^[t] m) 18)

end Collatz.L4924
