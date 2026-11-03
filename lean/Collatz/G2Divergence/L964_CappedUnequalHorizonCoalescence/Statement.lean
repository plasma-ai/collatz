/-
Collatz/G2Divergence/L964_CappedUnequalHorizonCoalescence/Statement.lean -- the
statement of claim L964 (capped unequal-horizon coalescence).

Wiki claim: wiki/theory/g2_divergence/L964_capped_unequal_horizon_coalescence.
Statement field: Let T(x)=(3x+1)/2 for odd positive x and T(x)=x/2 for even x.
Fix integers B>=2, r>=1 and S>=B+1. Put a=3^B-2^B,
d=3^B-2^(B+1), H=(B+1)r, K=Br, e=2*3^(K-1), and
h=a(2^e-1)/3^K. Choose an integer j>=1 with
3^(Bj)>2^(e+(B+1)j); j=6e is always sufficient. The three
congruences U=0 mod 2^S, 2^H U=a mod d and
2^e U=h mod 3^(Bj) have one class of integer solutions modulo
d*2^S*3^(Bj), with the congruence modulo one vacuous. There are
arbitrarily large positive such U with A=(2^e U-h)/3^(Bj)>=1.
For every such U define n=(2^H U-a)/d, y=(3^K U-a)/d, and
m=(2^((B+1)(r+j))*A-a)/d. These are positive integers with
1<m<n. The actual parity words from n to y and from m to y
are respectively (1^B0)^r and (1^B0)^(r+j)0^e. Every vertex
on both finite paths, including y, has v_2(x+1)<=B, and
T^H(n)=T^((B+1)(r+j)+e)(m)=y. For fixed parameters the
resulting n form an infinite tail of one arithmetic progression
with step 2^(H+S)*3^(Bj). In particular this constructs smaller
positive capped predecessors with a longer horizon for every B,
but does not assert such a predecessor for every positive start
or for an arbitrary capped divergent orbit. [map: shortcut T]

Rendering notes:

* `T` is the shortcut map `collatzT` on ℕ; `T^k` is `collatzT^[k]`.
  The integers `B`, `r`, `S`, `j` are natural numbers with
  `2 ≤ B`, `1 ≤ r`, `B + 1 ≤ S`, `1 ≤ j`.
* `a`, `d`, `h` and the solution `U` are integers (`runA`, `runD`,
  `tailH`, `U : ℤ`); `H`, `K`, `e` are the naturals `horizon`,
  `runOdd`, `tailE`, with `K - 1` an ℕ subtraction, harmless since
  `K ≥ 2`. `h`, `A`, `n`, `y`, `m` are integer quotients (`/` on ℤ);
  each is asserted exact: `integralH` states `3^K ∣ a(2^e-1)`, and
  the coalescence part states the divisibilities by `3^(Bj)` and `d`
  that make `A`, `n`, `y`, `m` integers.
* "Choose an integer `j ≥ 1` with `3^(Bj) > 2^(e+(B+1)j)`" is a
  universally quantified `j` under the hypotheses `1 ≤ j` and `Gain`;
  "`j = 6e` is always sufficient" is `sixESuffices`, both conditions
  at `j = 6e`.
* The congruences are `Int.ModEq` (`IsSolution`); "one class of
  integer solutions modulo `d*2^S*3^(Bj)`" is `oneClass`: some `U₀`
  whose class modulo that product is exactly the solution set. "The
  congruence modulo one vacuous" is the remark that at `d = 1`
  (`B = 2`) the middle congruence holds for every `U`, as `Int.ModEq`
  modulo one always does; it is no separate conjunct.
* "Arbitrarily large positive such `U` with `A ≥ 1`" is `unbounded`:
  above every integer bound there is a solution `U > 0` with
  `coefA ≥ 1`. "Every such `U`" in `coalescence` and
  `progressionTail` ranges over exactly these: solutions with `U > 0`
  and `A ≥ 1`.
* "These are positive integers with `1<m<n`" is the divisibility by
  `d` of the three numerators together with `0 < y`, `1 < m`, `m < n`
  (positivity of `n` and `m` follows from `1 < m < n`). The paths run
  on ℕ through `Int.toNat` of the positive integers `n`, `m`, `y`.
* "The actual parity word from `x` of length `t`" is `word x t`, the
  list of the first `t` parities `parityVec x i`; the word from `n` to
  `y` has length `H` and the word from `m` to `y` has length
  `(B+1)(r+j)+e` (`longHorizon`). `(1^B0)^r` is the flattened
  `r`-fold repetition of `block B = 1^B 0`, and `0^e` is
  `List.replicate e 0`.
* "Every vertex on both finite paths, including `y`" is every
  `T^[i]` of the start for `i` from `0` through the full length
  (the last vertex is `y`); `v_2(x+1)` is `padicValNat 2 (x + 1)`.
* "The resulting `n` form an infinite tail of one arithmetic
  progression with step `2^(H+S)*3^(Bj)`" is `progressionTail`: the set
  of values `n` over all such `U` equals `{c + k * step | k : ℕ}` for
  some integer `c`.
* The closing "In particular ..." sentence summarizes the parts above,
  and its "does not assert ..." clause disclaims; neither adds a
  conjunct.
-/
import Collatz.Core
import Mathlib.Data.Int.ModEq

namespace Collatz.L964

/-- `a = 3^B - 2^B`. -/
def runA (B : ℕ) : ℤ := 3 ^ B - 2 ^ B

/-- `d = 3^B - 2^(B+1)`. -/
def runD (B : ℕ) : ℤ := 3 ^ B - 2 ^ (B + 1)

/-- `H = (B+1) r`. -/
def horizon (B r : ℕ) : ℕ := (B + 1) * r

/-- `K = B r`. -/
def runOdd (B r : ℕ) : ℕ := B * r

/-- `e = 2 * 3^(K-1)`. -/
def tailE (B r : ℕ) : ℕ := 2 * 3 ^ (runOdd B r - 1)

/-- `h = a (2^e - 1) / 3^K`, an integer quotient (exact by `integralH`). -/
def tailH (B r : ℕ) : ℤ := runA B * (2 ^ tailE B r - 1) / 3 ^ runOdd B r

/-- The gain condition `3^(Bj) > 2^(e+(B+1)j)` on `j`. -/
def Gain (B r j : ℕ) : Prop := 2 ^ (tailE B r + (B + 1) * j) < 3 ^ (B * j)

/-- The three congruences `U = 0 mod 2^S`, `2^H U = a mod d` and
`2^e U = h mod 3^(Bj)`. -/
def IsSolution (B r S j : ℕ) (U : ℤ) : Prop :=
  U ≡ 0 [ZMOD 2 ^ S] ∧ 2 ^ horizon B r * U ≡ runA B [ZMOD runD B] ∧
    2 ^ tailE B r * U ≡ tailH B r [ZMOD 3 ^ (B * j)]

/-- `A = (2^e U - h) / 3^(Bj)`. -/
def coefA (B r j : ℕ) (U : ℤ) : ℤ := (2 ^ tailE B r * U - tailH B r) / 3 ^ (B * j)

/-- `n = (2^H U - a) / d`. -/
def startN (B r : ℕ) (U : ℤ) : ℤ := (2 ^ horizon B r * U - runA B) / runD B

/-- `y = (3^K U - a) / d`. -/
def endY (B r : ℕ) (U : ℤ) : ℤ := (3 ^ runOdd B r * U - runA B) / runD B

/-- `m = (2^((B+1)(r+j)) A - a) / d`. -/
def startM (B r j : ℕ) (U : ℤ) : ℤ :=
  (2 ^ ((B + 1) * (r + j)) * coefA B r j U - runA B) / runD B

/-- The longer horizon `(B+1)(r+j) + e`. -/
def longHorizon (B r j : ℕ) : ℕ := (B + 1) * (r + j) + tailE B r

/-- The actual parity word of length `t` of `x` under the shortcut map. -/
def word (x t : ℕ) : List ℕ := (List.range t).map (parityVec x)

/-- The maximal-run block `1^B 0`. -/
def block (B : ℕ) : List ℕ := List.replicate B 1 ++ [0]

/-- "`h = a(2^e-1)/3^K`" is an integer: `3^K ∣ a(2^e-1)`. -/
def integralH (B r : ℕ) : Prop :=
  (3 : ℤ) ^ runOdd B r ∣ runA B * (2 ^ tailE B r - 1)

/-- "`j = 6e` is always sufficient". -/
def sixESuffices (B r : ℕ) : Prop :=
  1 ≤ 6 * tailE B r ∧ Gain B r (6 * tailE B r)

/-- "The three congruences ... have one class of integer solutions modulo
`d*2^S*3^(Bj)`". -/
def oneClass (B r S j : ℕ) : Prop :=
  ∃ U₀ : ℤ, ∀ U : ℤ, IsSolution B r S j U ↔ U ≡ U₀ [ZMOD runD B * 2 ^ S * 3 ^ (B * j)]

/-- "There are arbitrarily large positive such `U` with `A ≥ 1`". -/
def unbounded (B r S j : ℕ) : Prop :=
  ∀ N : ℤ, ∃ U : ℤ, N ≤ U ∧ 0 < U ∧ IsSolution B r S j U ∧ 1 ≤ coefA B r j U

/-- For every such `U`: `A`, `n`, `y`, `m` are integers, `0 < y`,
`1 < m < n`, the two actual parity words, the depth guards at every
vertex of both paths including `y`, and the common endpoint `y`. -/
def coalescence (B r S j : ℕ) : Prop :=
  ∀ U : ℤ, 0 < U → IsSolution B r S j U → 1 ≤ coefA B r j U →
    (3 : ℤ) ^ (B * j) ∣ 2 ^ tailE B r * U - tailH B r ∧
    runD B ∣ 2 ^ horizon B r * U - runA B ∧
    runD B ∣ 3 ^ runOdd B r * U - runA B ∧
    runD B ∣ 2 ^ ((B + 1) * (r + j)) * coefA B r j U - runA B ∧
    0 < endY B r U ∧ 1 < startM B r j U ∧ startM B r j U < startN B r U ∧
    word (startN B r U).toNat (horizon B r) = (List.replicate r (block B)).flatten ∧
    word (startM B r j U).toNat (longHorizon B r j) =
      (List.replicate (r + j) (block B)).flatten ++ List.replicate (tailE B r) 0 ∧
    (∀ i ≤ horizon B r, padicValNat 2 (collatzT^[i] (startN B r U).toNat + 1) ≤ B) ∧
    (∀ i ≤ longHorizon B r j,
      padicValNat 2 (collatzT^[i] (startM B r j U).toNat + 1) ≤ B) ∧
    collatzT^[horizon B r] (startN B r U).toNat = (endY B r U).toNat ∧
    collatzT^[longHorizon B r j] (startM B r j U).toNat = (endY B r U).toNat

/-- "For fixed parameters the resulting `n` form an infinite tail of one
arithmetic progression with step `2^(H+S)*3^(Bj)`". -/
def progressionTail (B r S j : ℕ) : Prop :=
  ∃ c : ℤ,
    {x : ℤ | ∃ U : ℤ, 0 < U ∧ IsSolution B r S j U ∧ 1 ≤ coefA B r j U ∧
        x = startN B r U} =
      {x : ℤ | ∃ k : ℕ, x = c + k * (2 ^ (horizon B r + S) * 3 ^ (B * j))}

/-- The full claim: for all `B ≥ 2`, `r ≥ 1`, `S ≥ B + 1`, `h` is an
integer and `j = 6e` has the gain; for every `j ≥ 1` with the gain, the
congruences form one class, have arbitrarily large admissible members,
every admissible member gives the capped unequal-horizon coalescence,
and the resulting starts form a progression tail. -/
def statement : Prop :=
  ∀ B r S : ℕ, 2 ≤ B → 1 ≤ r → B + 1 ≤ S →
    integralH B r ∧ sixESuffices B r ∧
      ∀ j : ℕ, 1 ≤ j → Gain B r j →
        oneClass B r S j ∧ unbounded B r S j ∧ coalescence B r S j ∧
          progressionTail B r S j

end Collatz.L964
