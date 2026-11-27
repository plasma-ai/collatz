/-
Collatz/G1Tower/L604_TollTransferSeedLift/Statement.lean -- the statement
of claim L604 (the toll-transfer seed-lift law).

Wiki claim: wiki/theory/g1_tower/L604_toll_transfer_seed_lift.
Statement field: THE TOLL-TRANSFER SEED-LIFT LAW (candidate proof). Map:
shortcut `T(x) = (3x+1)/2` at odd `x`, `x/2` at even; `w_N = T^N(M) mod 2`
the parity word. Let `M >= 1` and suppose its parity prefix
contains `1^d 0^g 1^{d'}` beginning at time `t`, with
`d, g, d' >= 1`. Write `T^t(M) + 1 = 2^d H` (`H` odd — the zero
after the `d` ones pins the depth exactly), let `(O_t, C_t)` be the
finite cylinder data defined by `2^t T^t(M) = 3^{O_t} M + C_t`
(`O_t` the number of ones before time `t`; `C_0 = 0`,
`C_{N+1} = 3^{w_N} C_N + w_N 2^N`), put `A = g + d'`, and let `r`
be the least positive residue of `3^{-d}(1 − 2^g)` modulo `2^A`
(odd, so `r >= 1`). Then there is an integer `k >= 0` such that

    H = r + k·2^A          and, exactly,
    3^{O_t} M = 2^{t+d} (r + k·2^A) − C_t − 2^t,

and hence

    M >= (2^{t+d} r − C_t − 2^t) / 3^{O_t}.

THE ORBIT-STATE / WORD-TOLL LIFT IS EXACT:

    H < 2^g   iff   r < 2^g and k = 0;

if `k > 0` then `H > 2^{g+d'}`. Thus the only failure of the
`g`-bit toll floor is the inactive least-lift face.

ADJACENT-GAP DENSITY. For fixed `d >= 1` and `d' >= 3`, the gaps
`g` with `r < 2^g` contain no adjacent pair, so the toll-active
gaps (`r >= 2^g`) have lower density at least one half across
alternative gap lengths: at least `floor(m/2)` of every `m`
consecutive candidate gaps are toll-active.

GENERALIZED BOUNDARY-WORD FORM. With the block `1^d v 1^{d'}` at
time `t` — `v` a boundary word of length `h` beginning with `0` and
containing `b` ones — the law holds verbatim with `2^g − 1`
replaced by the odd zero carry `K_0(v) = C(v) + 2^h − 3^b` (`C(v)`
the word's own finite carry), `A` by `h + d'`, and `r` by the least
positive residue of `−3^{−(d+b)} K_0(v)` modulo `2^A`. [map: T]

Rendering notes:

* The map is the Core shortcut map `collatzT` on ℕ, `T^N(M)` is
  `collatzT^[N] M`, and the parity word is the Core `parityVec M N`
  (letters `0`/`1` in ℕ); `O_t` is the Core `oddSteps M t`.
* `C_N` is `carry (parityVec M) N`, the prose recursion
  `C_0 = 0`, `C_{N+1} = 3^{w_N} C_N + w_N 2^N` verbatim (`cylC`). The
  defining identity `2^t T^t(M) = 3^{O_t} M + C_t` is stated as its own
  part `cylinderIdentity` (for every `M` and `t`).
* "The parity prefix contains `1^d 0^g 1^{d'}` beginning at time `t`" is
  `GapBlock`: `w_{t+i} = 1` for `i < d`, `w_{t+d+j} = 0` for `j < g`,
  `w_{t+d+g+i} = 1` for `i < d'`, with `M, d, g, d' >= 1`.
* `H` is `seedH M t d = (T^t(M) + 1) / 2^d`; "Write `T^t(M) + 1 = 2^d H`
  (`H` odd)" is asserted as the conclusions `2^d * H = T^t(M) + 1` and
  `Odd H`.
* `3^{-d}` is the inverse of `3` in `ZMod (2^A)` raised to `d`, and "the
  least positive residue modulo `2^A`" is `ZMod.val`, the representative
  in `[0, 2^A)`; the prose's parenthesis "(odd, so `r >= 1`)" is
  asserted (`Odd r`, `1 ≤ r`), so this representative is the least
  positive one. Likewise for the boundary-word residue `wordResidue`.
* `k >= 0` is `k : ℕ`. The exact transfer is an identity in ℤ and the
  seed floor is read in ℚ (the prose division is exact rational
  division).
* The dichotomy part `liftDichotomy` is stated for every `k : ℕ` with
  `H = r + k·2^A`; `seedLift` supplies such a `k`, and it is unique.
  "Thus the only failure ... is the inactive least-lift face" is the
  prose reading of this dichotomy and adds no further clause.
* ADJACENT-GAP DENSITY: `r` depends only on `(d, g, d')`
  (`tollResidue d g d'`). "No adjacent pair" is: for every `g >= 1`, not
  both `g` and `g + 1` have `r < 2^g`. "At least `floor(m/2)` of every
  `m` consecutive candidate gaps are toll-active" is stated for every
  window `[g₀, g₀ + m)` with `g₀ >= 1` (ℕ division is the floor); this
  count is the prose's own definition of the lower-density-one-half
  conclusion ("across alternative gap lengths: ...").
* GENERALIZED BOUNDARY-WORD FORM: `v : List Bool` (`true` is the letter
  `1`), `h = v.length`, `b = v.count true`, "beginning with 0" is
  `v.head? = some false`; the block is `WordBlock`. `C(v)` is the same
  carry recursion run on the letters of `v` (`wordCarry`), and
  `K_0(v) = C(v) + 2^h − 3^b` is `zeroCarry v` in ℤ. "The law holds
  verbatim" restates every conclusion of the one-hop law (`2^d H`
  factorization with `H` odd, `r` odd and `>= 1`, the representation
  `H = r + k·2^A`, the exact transfer, the seed floor, and the
  dichotomy), with the gap length `g` -- the length of the boundary word
  `0^g` -- read as `h` in the dichotomy threshold `2^g`, and with
  `A = h + d'`; "the odd zero carry" is asserted as `Odd (zeroCarry v)`.
-/
import Collatz.Core
import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Field.Basic

namespace Collatz.L604

/-- The finite carry of a `0`/`1` word `w`: `C_0 = 0`,
`C_{N+1} = 3^{w_N} C_N + w_N 2^N`. -/
def carry (w : ℕ → ℕ) : ℕ → ℕ
  | 0 => 0
  | N + 1 => 3 ^ w N * carry w N + w N * 2 ^ N

/-- The cylinder carry `C_t` of the parity word of `M`. -/
def cylC (M t : ℕ) : ℕ :=
  carry (parityVec M) t

/-- `H = (T^t(M) + 1) / 2^d`, the odd cofactor of `T^t(M) + 1` after the
run of `d` ones. -/
def seedH (M t d : ℕ) : ℕ :=
  (collatzT^[t] M + 1) / 2 ^ d

/-- The parity word of `M` has `n` ones beginning at time `s`. -/
def OnesAt (M s n : ℕ) : Prop :=
  ∀ i < n, parityVec M (s + i) = 1

/-- The parity word of `M` has `n` zeros beginning at time `s`. -/
def ZerosAt (M s n : ℕ) : Prop :=
  ∀ i < n, parityVec M (s + i) = 0

/-- `M >= 1` and the parity prefix of `M` contains `1^d 0^g 1^{d'}`
beginning at time `t`, with `d, g, d' >= 1`. -/
def GapBlock (M t d g d' : ℕ) : Prop :=
  1 ≤ M ∧ 1 ≤ d ∧ 1 ≤ g ∧ 1 ≤ d' ∧
    OnesAt M t d ∧ ZerosAt M (t + d) g ∧ OnesAt M (t + d + g) d'

/-- The toll residue `r`: the residue of `3^{-d}(1 − 2^g)` modulo
`2^{g+d'}`, as its representative in `[0, 2^{g+d'})`. -/
def tollResidue (d g d' : ℕ) : ℕ :=
  (((3 : ZMod (2 ^ (g + d')))⁻¹) ^ d * (1 - 2 ^ g)).val

/-- The letters of a boundary word as a `0`/`1` sequence (`true` is `1`;
padded by `0` past the end). -/
def letters (v : List Bool) : ℕ → ℕ :=
  fun j => (v.getD j false).toNat

/-- `C(v)`: the boundary word's own finite carry, the carry recursion
run across the `h = v.length` letters of `v`. -/
def wordCarry (v : List Bool) : ℕ :=
  carry (letters v) v.length

/-- The zero carry `K_0(v) = C(v) + 2^h − 3^b`, with `h` the length of `v`
and `b` its number of ones. -/
def zeroCarry (v : List Bool) : ℤ :=
  (wordCarry v : ℤ) + 2 ^ v.length - 3 ^ v.count true

/-- The boundary-word residue: the residue of `−3^{−(d+b)} K_0(v)` modulo
`2^{h+d'}`, as its representative in `[0, 2^{h+d'})`. -/
def wordResidue (d d' : ℕ) (v : List Bool) : ℕ :=
  (-(((3 : ZMod (2 ^ (v.length + d')))⁻¹) ^ (d + v.count true) *
    ((zeroCarry v : ℤ) : ZMod (2 ^ (v.length + d'))))).val

/-- `M >= 1` and the parity prefix of `M` contains the block
`1^d v 1^{d'}` beginning at time `t`, with `d, d' >= 1` and `v` a
boundary word beginning with `0`. -/
def WordBlock (M t d d' : ℕ) (v : List Bool) : Prop :=
  1 ≤ M ∧ 1 ≤ d ∧ 1 ≤ d' ∧ v.head? = some false ∧
    OnesAt M t d ∧ (∀ j < v.length, parityVec M (t + d + j) = letters v j) ∧
    OnesAt M (t + d + v.length) d'

/-- The finite cylinder identity `2^t T^t(M) = 3^{O_t} M + C_t`. -/
def cylinderIdentity : Prop :=
  ∀ M t : ℕ, 2 ^ t * collatzT^[t] M = 3 ^ oddSteps M t * M + cylC M t

/-- THE TOLL-TRANSFER SEED-LIFT LAW: `T^t(M) + 1 = 2^d H` with `H` odd,
`r` odd with `r >= 1`, and an integer `k >= 0` with `H = r + k·2^A`,
the exact transfer, and the seed floor. -/
def seedLift : Prop :=
  ∀ M t d g d' : ℕ, GapBlock M t d g d' →
    2 ^ d * seedH M t d = collatzT^[t] M + 1 ∧ Odd (seedH M t d) ∧
    Odd (tollResidue d g d') ∧ 1 ≤ tollResidue d g d' ∧
    ∃ k : ℕ, seedH M t d = tollResidue d g d' + k * 2 ^ (g + d') ∧
      (3 : ℤ) ^ oddSteps M t * M =
        2 ^ (t + d) * ((tollResidue d g d' : ℤ) + k * 2 ^ (g + d')) - cylC M t - 2 ^ t ∧
      ((2 : ℚ) ^ (t + d) * tollResidue d g d' - cylC M t - 2 ^ t) / 3 ^ oddSteps M t ≤ M

/-- THE ORBIT-STATE / WORD-TOLL LIFT IS EXACT: for the `k` of the
representation `H = r + k·2^A`, `H < 2^g` iff `r < 2^g` and `k = 0`, and
`k > 0` forces `H > 2^{g+d'}`. -/
def liftDichotomy : Prop :=
  ∀ M t d g d' : ℕ, GapBlock M t d g d' →
    ∀ k : ℕ, seedH M t d = tollResidue d g d' + k * 2 ^ (g + d') →
      (seedH M t d < 2 ^ g ↔ tollResidue d g d' < 2 ^ g ∧ k = 0) ∧
      (0 < k → 2 ^ (g + d') < seedH M t d)

/-- ADJACENT-GAP DENSITY: for `d >= 1` and `d' >= 3`, no two adjacent
gaps `g, g + 1 >= 1` are both inactive (`r < 2^g`), and at least
`floor(m/2)` of every `m` consecutive candidate gaps are toll-active
(`r >= 2^g`). -/
def adjacentGap : Prop :=
  ∀ d d' : ℕ, 1 ≤ d → 3 ≤ d' →
    (∀ g : ℕ, 1 ≤ g →
      ¬ (tollResidue d g d' < 2 ^ g ∧ tollResidue d (g + 1) d' < 2 ^ (g + 1))) ∧
    (∀ g₀ m : ℕ, 1 ≤ g₀ →
      m / 2 ≤ ((Finset.Ico g₀ (g₀ + m)).filter (fun g => 2 ^ g ≤ tollResidue d g d')).card)

/-- GENERALIZED BOUNDARY-WORD FORM: the seed-lift law and its dichotomy
for the block `1^d v 1^{d'}`, with `K_0(v)` odd, `A = h + d'` and `r` the
boundary-word residue. -/
def boundaryWordLift : Prop :=
  ∀ M t d d' : ℕ, ∀ v : List Bool, WordBlock M t d d' v →
    2 ^ d * seedH M t d = collatzT^[t] M + 1 ∧ Odd (seedH M t d) ∧
    Odd (zeroCarry v) ∧
    Odd (wordResidue d d' v) ∧ 1 ≤ wordResidue d d' v ∧
    ∃ k : ℕ, seedH M t d = wordResidue d d' v + k * 2 ^ (v.length + d') ∧
      (3 : ℤ) ^ oddSteps M t * M =
        2 ^ (t + d) * ((wordResidue d d' v : ℤ) + k * 2 ^ (v.length + d')) -
          cylC M t - 2 ^ t ∧
      ((2 : ℚ) ^ (t + d) * wordResidue d d' v - cylC M t - 2 ^ t) / 3 ^ oddSteps M t ≤ M ∧
      (seedH M t d < 2 ^ v.length ↔ wordResidue d d' v < 2 ^ v.length ∧ k = 0) ∧
      (0 < k → 2 ^ (v.length + d') < seedH M t d)

/-- The full claim: the cylinder identity, the one-hop seed-lift law, the
exact lift dichotomy, the adjacent-gap density, and the generalized
boundary-word form. -/
def statement : Prop :=
  cylinderIdentity ∧ seedLift ∧ liftDichotomy ∧ adjacentGap ∧ boundaryWordLift

end Collatz.L604
