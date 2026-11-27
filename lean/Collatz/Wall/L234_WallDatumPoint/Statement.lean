/-
Collatz/Wall/L234_WallDatumPoint/Statement.lean -- the statement of
claim L234 (the wall datum is a point).

Wiki claim: wiki/theory/wall/chains/L234_wall_datum_point.
Statement field:
CONVENTIONS (fixed for the whole statement). Work in the family
M_{q,c}, q odd >= 3, sign c in {+1, -1}: on odd x the block step
is x -> (q x + c)/2^{e_{q,c}(x)} with e_{q,c}(x) = v_2(q x + c)
>= 1 (full extraction; (3, +1) is the Syracuse block map, and
interleaving the halvings gives the charter form C -- the shared
tools package fixes both). Letters are the exponents e_j along
an orbit; along a forward segment y_0 -> ... -> y_r with word
w = (e_0, ..., e_{r-1}) write E = e_0 + ... + e_{r-1} and S_i =
e_0 + ... + e_{r-2-i} (S_{r-1} = 0, an empty sum). The additive
sign datum of M_{q,c} is the coupled value -c/q (L146). THEN:
(D) THE POINT. p_{q,c} := -c/q is a point of Z_2 (q is a 2-adic
unit). The same rational is a 3-adic pole at q = 3; that 3-adic
face is charted elsewhere and is NOT claimed here. Instances:
p_{3,+1} = -1/3, p_{3,-1} = +1/3, p_{5,+-1} = -+1/5, pairwise
distinct in Z_2. (COORD) COORDINATE IDENTITY. For every x in
Z_2 and every (q, c): v_2(x - p_{q,c}) = v_2(q x + c); on odd x
the right side is the next letter -- DISTANCE TO THE POLE IS
THE NEXT LETTER. Shell: S_q := {odd x : v_2(q x + 1) = 1} is
the 1/2-sphere of p_{q,+1}; at q = 3, S_3 = the odd points of
3 + 4 Z_2. Pole separation: |p_{q,+1} - p_{q,-1}|_2 = |2/q|_2 =
1/2, so the 1/2-shell of either pole lies inside the 1/4-ball
of the other; on S_q this forces the letter flip e_{q,+1} = 1
vs e_{q,-1} >= 2 with no dynamics. The climb anchors x =
2^t (2w + 1) - 1, t >= 2, all lie on S_3. (F1-F4) FOUR FACES,
stated at (3, +1) (p = -1/3), each transporting to the twin by
(TWIN): F1 (displacement) -- the odd backward step u =
(z - c)/q satisfies u - z/q = -c/q: each odd preimage is
displaced from the scaled parent by exactly the point. F2 (ray
accumulation) -- pointwise, v_2(3u + 1) >= j iff u == -1/3
(mod 2^j); hence, by L29(iv), the odd terms of a positive orbit
accumulate 2-adically at the point iff their letters are
unbounded (iff 0 lies in the omega-limit set). F3 (closed-chain cocycle evaluation; scoped to closed
chains) -- on a closed chain (y_r = y_0) the cocycle numerator
is the word polynomial evaluated at the point: (2^E - q^r) y_0
= c R(w). F4 (sigma-ray attractor) -- sigma(x) = 4x + 1
satisfies sigma^N(x) + 1/3 = 4^N (x + 1/3), i.e.
v_2(sigma^N(x) + 1/3) = 2N + v_2(x + 1/3): every sigma-ray
converges 2-adically to -1/3 at exact rate 4^{-N}. (CHAN)
POINT = CHANNEL. Along any forward segment of M_{q,c}:
q^r y_0 = 2^E y_r - c R(w) with R(w) = sum_{i=0}^{r-1} q^i
2^{S_i}, and R(w) factors through evaluation at the point's
magnitude: R(w) = q^{r-1} P_w(1/q) where P_w(X) = sum_i 2^{S_i}
X^{r-1-i}; alternating-sign conventions of the same identity
correspond to X -> -X. At q = 3, R(w) = rho, the sign-free
margin integer of the INTO-1 theory. (CONS) CONSUMPTION. A
statement schema consumes the datum iff its truth value flips
under the swap M_{q,c} <-> M_{q,-c} with the point held fixed.
An ARGUMENT consumes the datum iff some conclusion it draws
about integral orbits changes under the anchor swap p_{q,c} ->
p_{q,-c} while every sign-blind input it reads (word/letter
grammar, class labels, magnitudes) is held fixed rather than
regenerated. The swap's domain is the ANCHORING POLE-CHOICE at
a fixed acting map: swapping the acting map's own c is
incoherent for letter-reading arguments, because the letter
field derives from the datum -- swapping the pole regenerates
the letters, and the regenerated system transports covariantly.
(ADJ) SELECTOR ADJUDICATION. On S_q the two-sided order flip
[every +1 step ascends] and [every -1 step descends] holds iff
q < 4; it factors exactly as [c-free letter geometry from pole
separation] AND [the order arithmetic q < 4, with e = 2 ascent
witnesses at every q >= 5] AND [definitional pole ownership:
which sign owns e = 1 says only which pole centers the shell].
Both legs are derivable at port depth zero (shell congruences
plus the single comparison q vs 4; no dynamics), and the
first-exit comparison is reproducible blind from the letter
field plus the sign-blind per-letter order law (letter-1 steps
ascend under both signs for x >= 3; letter->=2 steps descend
under both at q = 3 for x > 1). The flip survives at exactly
the two point-fixed anchorings, as mirror images swapped by the
twin involution, and dies at both non-point anchorings. Hence:
the selector is BLIND -- sigma-variant CONFIRMED (a point-fixed
cross-map truth-flip exists), sign-consuming NOT ESTABLISHED
(the exhibit is a faithful reader of the point's location,
priced by [q < 4] smallness plus definitional pole ownership).
(PROD) ANCHOR-PRODUCT LAW (second exhibit, same verdict). On
INTO-a chains (a = +-1, chains ending at the fixed value a)
every inventory/attainment datum reads only the product s =
c a: q^r v_0 = a 2^E - c rho; the class is attained iff
-s (q - 2)^{-1} lies in the subgroup <2> mod q^r; and (c, a) ~
(-c, -a) is chain-bijective. Sigma-variant confirmed; not
sign-consuming alone. (TWIN) TWIN TRANSPORT. iota(x) = -x
conjugates the odd steps, -T_{q,c}(-x) = T_{q,-c}(x), and
carries p_{q,c} to p_{q,-c} = -p_{q,c}; all four faces
transport, so the content is LOCALIZATION -- sign lives at a
named point, and every identity knows which point. FENCES: the
3-adic pole face is not claimed here; F3 enters only in its
closed-chain form; no Archimedean/canonical-coordinate claim is
made; nothing here establishes sign consumption -- the
pole-choice-at-fixed-integers face is open (doors) [map:
charter family M_{q,c}, full extraction, both signs]

Rendering notes:

* The family: `IsFamily q c` is `q` odd, `q >= 3`, `c = 1 ∨ c = -1`; the
  hypothesis is carried by every part that is false or meaningless
  outside the family (for the polynomial identities only `Odd q`,
  `3 ≤ q`, since the identity fails at `q = 0`).
* `Z_2` is `ℤ_[2]`; "odd" in `Z_2` is `IsUnit`; `|.|_2` is the norm `‖·‖`
  (so `1/2`, `1/4` are real numbers); `v_2` on `Z_2` is
  `PadicInt.valuation`, whose junk value at `0` is `0`, so every
  valuation clause is paired with the norm identity (which is exact at
  `0`) or restricted to nonzero integer arguments (letters `e = v_2(q x
  + c)` are `padicValInt 2` of a nonzero integer). Statements whose
  prose reads `v_2(.) >= j` at points of `Z_2` are rendered by
  divisibility `2^j ∣ .` (exact at `0`).
* Block step: `blockStep q c x = (q x + c) / 2 ^ letter q c x` is integer
  division, exact by `pow_letter_mul_blockStep`; `(3, +1)` is
  `Collatz.syracuse` (`blockStepConventions`). A forward segment is
  `IsSegment`: `y_0` odd and `y_{j+1} = blockStep (y_j)`; the word is
  `segWord`, `E = wE (segWord ..) r`, `S_i = wE (segWord ..) (r - 1 - i)`
  (the sum of the first `r - 1 - i` letters, `S_{r-1} = 0`).
* (D): "a point of `Z_2`" is `pt q c : ℤ_[2]` with `q * pt q c = -c`
  (so `pt q c = -c/q`); the instance values are stated in `ℚ_[2]`
  (`-1/3` etc.); the 3-adic face is not stated.
* (COORD): stated for every `x : ℤ_[2]` by norm and by valuation; "on odd x
  the right side is the next letter" is for odd integers `x`, as
  `PadicInt.valuation (x - p) = letter q c x`.
* Shell: `shell q a` over `ℤ_[2]` (`a = 1` the card's `S_q`, `a = -1` the
  mirror shell); membership of an integer is `shell_int` (odd and
  letter `1`). "`S_3` = the odd points of `3 + 4 Z_2`" is a set equality in
  `ℤ_[2]`. "The `1/2`-shell of either pole lies inside the `1/4`-ball of
  the other" is stated for the whole sphere `‖x - p_{q,c}‖ = 1/2` (odd or
  not) and both signs. The letter flip on `S_q` is for integer `x` in
  `S_q` (`letter q 1 x = 1`, `2 ≤ letter q (-1) x`).
* (F1): `z` and `u` are integers with `q u + c = z` (the backward step);
  oddness of `u` is not assumed (stronger). The identity is in `ℚ_[2]`.
* (F1)-(F4) are stated for every member `(q, c)` of the family where the
  card states them at `(3, +1)` and transports them by (TWIN), except (F4)
  and the dynamical half of (F2), which are about the map `4x + c` at `q = 3`
  and the charter map `C` respectively; (F4) is stated for both signs
  `c` with `p_{3,c}`. (F4) holds in `ℤ_[2]` (closed form, exact norm
  rate, `Tendsto`) and on integers (the valuation form).
* (F2) dynamical half: "positive orbit" is the `collatzC`-orbit of
  `n₀ > 0`; "the odd terms accumulate 2-adically at the point" is
  `AccPt (pt 3 1)` of the set of their images in `ℤ_[2]`; "letters
  unbounded" is `∀ B, ∃ u ∈ oddTerms n₀, B ≤ padicValNat 2 (3 u + 1)`;
  "`0` lies in the omega-limit set" is membership in `omegaSet n₀`
  (the intersection over `m` of the `ℤ_[2]`-closures of `{n_k : k ≥ m}`,
  the card's L29 definition). The L29(iv) equivalence is proved here,
  not cited.
* (F3): closed chain is `IsSegment` with `y r = y 0`, any `r`.
* (CHAN): `R(w)` is `chanR`; `P_w` is `wordPoly` over `ℤ`, evaluated at
  `1/q` in `ℚ` for `1 ≤ r` (`r - 1` needs `r ≥ 1`). The card's
  "alternating-sign conventions ... correspond to `X -> -X`" is read as two
  identities (both evaluate `P_w` at `-1/q`):
  `∑ (-1)^{r-1-i} q^i 2^{S_i} = q^{r-1} P_w(-1/q)` and
  `∑ (-q)^i 2^{S_i} = (-q)^{r-1} P_w(-1/q)`. At `q = 3`, `R(w) = rho` is
  `chanR 3 r e = Collatz.rho r e` (`Collatz.Wall.Common`).
* (ADJ): "ascends / descends" are strict comparisons of `blockStep` with
  `x`, over positive integers `x` (`x ≥ 1` of the shell; at `q = 3` the
  shell's positive members are `x ≥ 3`). The flip "holds iff `q < 4`"
  is `selectorOrderLaws` part three, for `(q, c)` in the family. The
  "letter-1 steps ascend under both signs for `x ≥ 3`" is for odd `x` and
  all family `(q, c)`; "letter `≥ 2` steps descend under both at `q = 3`
  for `x > 1`" is for odd `x`. "`e = 2` ascent witnesses at every
  `q ≥ 5`" is an integer `x` on `S_q` with `letter q (-1) x = 2` and
  `x < blockStep q (-1) x`. The mirror flip is for `x > 1` at `q = 3`
  (`x = 1` is the stated boundary fixed point). The two point-fixed
  anchorings are `shell 3 1` and `shell 3 (-1)` with acting sign `a`
  vs `-a` (`anchoringCensus`), "mirror images swapped by the twin
  involution" is `shell_neg` / `anchoringCensus` second part, and the
  conjugated anchoring being covariant is `blockStep q (-c) (-x) =
  -blockStep q c x` together with `x ∈ shell q a ↔ -x ∈ shell q (-a)`.
* (PROD): an INTO-`a` chain is `IntoChain`; the card does not define "the
  class": it is read as in the L250 source of this exhibit, the chains
  whose channel integer equals the bar (`chanR = barQ q r`,
  `barQ q r = ∑ q^{r-1-i} 2^i = (q^r - 2^r)/(q-2)`), "attained" is the
  existence of such a chain, and "`<2>` mod `q^r`" is the submonoid of
  powers of `2` in `ZMod (q ^ r)` (equal to the subgroup, `2` having
  finite order), with `(q - 2)⁻¹` the `ZMod` inverse of the unit `q - 2`.
  `r ≥ 1`. "Chain-bijective" is the equivalence `IntoChain q c a r v ↔
  IntoChain q (-c) (-a) r (-v)` (an involution, hence a bijection)
  together with the equality of letters.
* (TWIN): conjugation of the odd steps (for all integers `x`, in
  particular odd), `p_{q,-c} = -p_{q,c}` and the conjugation of the ray
  map `sigma`; "all four faces transport" is carried by stating the faces
  for both signs.
* Not rendered (terminology, verdicts and negative fences with no
  mathematical content beyond the rendered parts): the definition (CONS)
  of "consumes" (it quantifies over informal "statement schemas" and
  "arguments"); the verdict words "BLIND", "sigma-variant CONFIRMED",
  "sign-consuming NOT ESTABLISHED" (the exhibits they refer to -- the
  point-fixed truth flip and the anchor product law -- are the rendered
  parts `selectorOrderLaws`, `mirrorAnchoring`, `anchoringCensus`,
  `anchorProduct`); "definitional pole ownership" (a naming convention);
  the family-fixed anchoring (a renaming-of-signs bookkeeping with no stated
  schema); the FENCES (non-claims: no 3-adic, no Archimedean claim, F3
  only for closed chains, no sign-consumption).
-/
import Collatz.Core
import Collatz.Wall.Common
import Mathlib.NumberTheory.Padics.PadicIntegers
import Mathlib.NumberTheory.Padics.PadicVal.Basic
import Mathlib.Algebra.Polynomial.AlgebraMap
import Mathlib.Data.ZMod.Basic
import Mathlib.Topology.Algebra.Order.LiminfLimsup

namespace Collatz.L234

/-- `(q, c)` is a member of the family `M_{q,c}`: `q` odd, `q >= 3`, sign
`c` in `{+1, -1}`. -/
def IsFamily (q : ℕ) (c : ℤ) : Prop := Odd q ∧ 3 ≤ q ∧ (c = 1 ∨ c = -1)

/-- The letter `e_{q,c}(x) = v_2(q x + c)` (full extraction), as the 2-adic
valuation of the integer `q x + c`. -/
def letter (q : ℕ) (c x : ℤ) : ℕ := padicValInt 2 ((q : ℤ) * x + c)

/-- The block step `x -> (q x + c)/2^{e_{q,c}(x)}` on integers (exact
division; the exactness is `pow_letter_mul_blockStep`, convention part
`blockStepConventions`). -/
def blockStep (q : ℕ) (c x : ℤ) : ℤ := ((q : ℤ) * x + c) / 2 ^ letter q c x

/-- The point `p_{q,c} = -c/q` of `Z_2`: `-c` times the inverse of the unit
`q` in `Z_2` (`PadicInt.inv` is the unit inverse; the identity
`q * p = -c` is the first conjunct of `thePoint`). -/
noncomputable def pt (q : ℕ) (c : ℤ) : ℤ_[2] := -(c : ℤ_[2]) * PadicInt.inv (q : ℤ_[2])

/-- A forward segment `y_0 -> ... -> y_r` of `M_{q,c}`: `y_0` odd and
`y_{j+1}` the block step of `y_j` for `j < r`. -/
def IsSegment (q : ℕ) (c : ℤ) (r : ℕ) (y : ℕ → ℤ) : Prop :=
  Odd (y 0) ∧ ∀ j < r, y (j + 1) = blockStep q c (y j)

/-- The word `(e_0, ..., e_{r-1})` of letters along the orbit `y`. -/
def segWord (q : ℕ) (c : ℤ) (y : ℕ → ℤ) : ℕ → ℕ := fun j => letter q c (y j)

/-- The channel integer `R(w) = sum_{i<r} q^i 2^{S_i}`, with
`S_i = e_0 + ... + e_{r-2-i}` rendered as `wE e (r - 1 - i)` (`wE` is
the partial letter sum of `Collatz.Wall.Common`). -/
def chanR (q r : ℕ) (e : ℕ → ℕ) : ℤ :=
  ∑ i ∈ Finset.range r, (q : ℤ) ^ i * 2 ^ wE e (r - 1 - i)

/-- The alternating-sign form
`sum_{i<r} (-1)^{r-1-i} q^i 2^{S_i}` of the channel integer. -/
def chanRAlt (q r : ℕ) (e : ℕ → ℕ) : ℤ :=
  ∑ i ∈ Finset.range r, (-1 : ℤ) ^ (r - 1 - i) * (q : ℤ) ^ i * 2 ^ wE e (r - 1 - i)

/-- The channel integer with `q` replaced by `-q`:
`sum_{i<r} (-q)^i 2^{S_i}`. -/
def chanRNeg (q r : ℕ) (e : ℕ → ℕ) : ℤ :=
  ∑ i ∈ Finset.range r, (-(q : ℤ)) ^ i * 2 ^ wE e (r - 1 - i)

/-- The word polynomial `P_w(X) = sum_i 2^{S_i} X^{r-1-i}` over `Z`. -/
noncomputable def wordPoly (r : ℕ) (e : ℕ → ℕ) : Polynomial ℤ :=
  ∑ i ∈ Finset.range r, Polynomial.C ((2 : ℤ) ^ wE e (r - 1 - i)) * Polynomial.X ^ (r - 1 - i)

/-- The ray map `sigma(x) = 4x + c` (the card's `sigma(x) = 4x + 1` at
`c = 1`; `c = -1` is its twin `4x - 1`). -/
def sigma {R : Type} [Ring R] (c : ℤ) (x : R) : R := 4 * x + (c : R)

/-- The shell `{odd x : v_2(q x + a) = 1}` in `Z_2` (`a = 1` is the card's
`S_q`; `a = -1` is the mirror shell); `IsUnit` is "odd". -/
def shell (q : ℕ) (a : ℤ) : Set ℤ_[2] :=
  {x | IsUnit x ∧ PadicInt.valuation ((q : ℤ_[2]) * x + (a : ℤ_[2])) = 1}

/-- The odd terms of the charter-map orbit of `n₀`. -/
def oddTerms (n₀ : ℕ) : Set ℕ := {u | u % 2 = 1 ∧ ∃ k, collatzC^[k] n₀ = u}

/-- The omega-limit set `Lambda = intersection over m of
cl_{Z_2}{n_k : k >= m}` of the charter-map orbit `n_k = C^k(n₀)` in `Z_2`. -/
def omegaSet (n₀ : ℕ) : Set ℤ_[2] :=
  ⋂ m : ℕ, closure ((fun k : ℕ => ((collatzC^[k] n₀ : ℕ) : ℤ_[2])) '' Set.Ici m)

/-- An INTO-`a` chain of `M_{q,c}` of length `r`: all values `v_0, ..., v_r`
odd, `v_r = a`, each the block step of the previous. -/
def IntoChain (q : ℕ) (c a : ℤ) (r : ℕ) (v : ℕ → ℤ) : Prop :=
  (∀ j ≤ r, Odd (v j)) ∧ v r = a ∧ ∀ j < r, v (j + 1) = blockStep q c (v j)

/-- The bar `bar_q(r) = sum_{i<r} q^{r-1-i} 2^i = (q^r - 2^r)/(q - 2)`. -/
def barQ (q r : ℕ) : ℤ := ∑ i ∈ Finset.range r, (q : ℤ) ^ (r - 1 - i) * 2 ^ i

/-- CONVENTIONS: the block step divides exactly, every letter on odd `x`
is `>= 1` and the step stays odd, and `(3, +1)` is the Syracuse map of
`Collatz.Core`. -/
def blockStepConventions : Prop :=
  (∀ q c, IsFamily q c → ∀ x : ℤ, 2 ^ letter q c x * blockStep q c x = (q : ℤ) * x + c) ∧
  (∀ q c, IsFamily q c → ∀ x : ℤ, Odd x → 1 ≤ letter q c x ∧ Odd (blockStep q c x)) ∧
  ∀ n : ℕ, Odd n → blockStep 3 1 (n : ℤ) = (syracuse n : ℤ)

/-- (D) THE POINT: `q * p_{q,c} = -c` in `Z_2`, and the four instances
`p_{3,+1} = -1/3`, `p_{3,-1} = 1/3`, `p_{5,+-1} = -+1/5` are pairwise
distinct. -/
def thePoint : Prop :=
  (∀ q c, IsFamily q c → (q : ℤ_[2]) * pt q c = -(c : ℤ_[2])) ∧
  ((pt 3 1 : ℤ_[2]) : ℚ_[2]) = -1 / 3 ∧ ((pt 3 (-1) : ℤ_[2]) : ℚ_[2]) = 1 / 3 ∧
  ((pt 5 1 : ℤ_[2]) : ℚ_[2]) = -1 / 5 ∧ ((pt 5 (-1) : ℤ_[2]) : ℚ_[2]) = 1 / 5 ∧
  pt 3 1 ≠ pt 3 (-1) ∧ pt 3 1 ≠ pt 5 1 ∧ pt 3 1 ≠ pt 5 (-1) ∧
  pt 3 (-1) ≠ pt 5 1 ∧ pt 3 (-1) ≠ pt 5 (-1) ∧ pt 5 1 ≠ pt 5 (-1)

/-- (COORD) `|x - p|_2 = |q x + c|_2` and `v_2(x - p) = v_2(q x + c)` on
`Z_2`; on odd integers `x` the valuation is the next letter. -/
def coordinateIdentity : Prop :=
  ∀ q c, IsFamily q c →
    (∀ x : ℤ_[2], ‖x - pt q c‖ = ‖(q : ℤ_[2]) * x + c‖ ∧
      PadicInt.valuation (x - pt q c) = PadicInt.valuation ((q : ℤ_[2]) * x + (c : ℤ_[2]))) ∧
    ∀ x : ℤ, Odd x → PadicInt.valuation ((x : ℤ_[2]) - pt q c) = letter q c x

/-- The shell `S_q` is the odd part of the `1/2`-sphere of `p_{q,+1}`;
`S_3` is the odd points of `3 + 4 Z_2`. -/
def shellDescription : Prop :=
  (∀ q, IsFamily q 1 → shell q 1 = {x | IsUnit x ∧ ‖x - pt q 1‖ = 1 / 2}) ∧
  shell 3 1 = {x : ℤ_[2] | IsUnit x ∧ ∃ z : ℤ_[2], x = 3 + 4 * z}

/-- Pole separation `|p_{q,+1} - p_{q,-1}|_2 = |2/q|_2 = 1/2`; the
`1/2`-sphere of either pole lies in the `1/4`-ball of the other; on `S_q`
the letter flip `e_{q,+1} = 1`, `e_{q,-1} >= 2`. -/
def poleSeparation : Prop :=
  (∀ q, IsFamily q 1 →
    ‖((pt q 1 : ℤ_[2]) : ℚ_[2]) - (pt q (-1) : ℤ_[2])‖ = ‖(2 : ℚ_[2]) / q‖ ∧
      ‖(2 : ℚ_[2]) / q‖ = 1 / 2) ∧
  (∀ q c, IsFamily q c → ∀ x : ℤ_[2], ‖x - pt q c‖ = 1 / 2 → ‖x - pt q (-c)‖ ≤ 1 / 4) ∧
  ∀ q, IsFamily q 1 → ∀ x : ℤ, (x : ℤ_[2]) ∈ shell q 1 →
    letter q 1 x = 1 ∧ 2 ≤ letter q (-1) x

/-- The climb anchors `2^t (2w + 1) - 1`, `t >= 2`, lie on `S_3`. -/
def anchorsOnShell : Prop :=
  ∀ t w : ℕ, 2 ≤ t → (((2 : ℤ) ^ t * (2 * w + 1) - 1 : ℤ) : ℤ_[2]) ∈ shell 3 1

/-- (F1) `u - z/q = -c/q` for the backward step `q u + c = z`. -/
def faceDisplacement : Prop :=
  ∀ q c, IsFamily q c → ∀ u z : ℤ, (q : ℤ) * u + c = z →
    (u : ℚ_[2]) - (z : ℚ_[2]) / q = ((pt q c : ℤ_[2]) : ℚ_[2])

/-- (F2) pointwise `v_2(q u + c) >= j` iff `u == p (mod 2^j)`; along a
positive charter-map orbit the odd terms accumulate 2-adically at `-1/3`
iff their letters are unbounded iff `0` lies in the omega-limit set. -/
def faceRayAccumulation : Prop :=
  (∀ q c, IsFamily q c → ∀ (j : ℕ) (u : ℤ_[2]),
    (2 : ℤ_[2]) ^ j ∣ (q : ℤ_[2]) * u + (c : ℤ_[2]) ↔ (2 : ℤ_[2]) ^ j ∣ u - pt q c) ∧
  (∀ q c, IsFamily q c → ∀ (j : ℕ) (u : ℤ),
    j ≤ letter q c u ↔ (2 : ℤ_[2]) ^ j ∣ (u : ℤ_[2]) - pt q c) ∧
  ∀ n₀ : ℕ, 0 < n₀ →
    (AccPt (pt 3 1) (Filter.principal ((fun u : ℕ => (u : ℤ_[2])) '' oddTerms n₀)) ↔
      ∀ B : ℕ, ∃ u ∈ oddTerms n₀, B ≤ padicValNat 2 (3 * u + 1)) ∧
    ((∀ B : ℕ, ∃ u ∈ oddTerms n₀, B ≤ padicValNat 2 (3 * u + 1)) ↔ (0 : ℤ_[2]) ∈ omegaSet n₀)

/-- (F3) on a closed chain `(2^E - q^r) y_0 = c R(w)`. -/
def faceClosedChain : Prop :=
  ∀ q c, IsFamily q c → ∀ (r : ℕ) (y : ℕ → ℤ), IsSegment q c r y → y r = y 0 →
    ((2 : ℤ) ^ wE (segWord q c y) r - (q : ℤ) ^ r) * y 0 = c * chanR q r (segWord q c y)

/-- (F4) `sigma^N(x) - p = 4^N (x - p)` with `p = -c/3`, the exact rate
`4^{-N}`, convergence to `p`, and `v_2(3 sigma^N(x) + c) = 2N + v_2(3x + c)`
on integers. -/
def faceSigmaRay : Prop :=
  ∀ c : ℤ, (c = 1 ∨ c = -1) →
    (∀ (N : ℕ) (x : ℤ_[2]), (sigma c)^[N] x - pt 3 c = 4 ^ N * (x - pt 3 c)) ∧
    (∀ (N : ℕ) (x : ℤ_[2]), ‖(sigma c)^[N] x - pt 3 c‖ = (1 / 4) ^ N * ‖x - pt 3 c‖) ∧
    (∀ x : ℤ_[2], Filter.Tendsto (fun N : ℕ => (sigma c)^[N] x) Filter.atTop (nhds (pt 3 c))) ∧
    ∀ (N : ℕ) (x : ℤ), padicValInt 2 (3 * (sigma c)^[N] x + c) = 2 * N + padicValInt 2 (3 * x + c)

/-- (CHAN) the tower identity along forward segments, `R(w) = q^{r-1}
P_w(1/q)`, the `X -> -X` forms, and `R = rho` at `q = 3`. -/
def pointChannel : Prop :=
  (∀ q c, IsFamily q c → ∀ (r : ℕ) (y : ℕ → ℤ), IsSegment q c r y →
    (q : ℤ) ^ r * y 0 = 2 ^ wE (segWord q c y) r * y r - c * chanR q r (segWord q c y)) ∧
  (∀ q : ℕ, Odd q → 3 ≤ q → ∀ (r : ℕ) (e : ℕ → ℕ), 1 ≤ r →
    ((chanR q r e : ℤ) : ℚ) = (q : ℚ) ^ (r - 1) * Polynomial.aeval (1 / (q : ℚ)) (wordPoly r e) ∧
    ((chanRAlt q r e : ℤ) : ℚ) = (q : ℚ) ^ (r - 1) * Polynomial.aeval (-1 / (q : ℚ)) (wordPoly r e) ∧
    ((chanRNeg q r e : ℤ) : ℚ) = (-(q : ℚ)) ^ (r - 1) * Polynomial.aeval (-1 / (q : ℚ)) (wordPoly r e)) ∧
  ∀ (r : ℕ) (e : ℕ → ℕ), chanR 3 r e = (rho r e : ℤ)

/-- (ADJ) the sign-blind per-letter order laws, the two-sided order flip
on `S_q` iff `q < 4`, and the `e = 2` ascent witnesses at every `q >= 5`. -/
def selectorOrderLaws : Prop :=
  (∀ q c, IsFamily q c → ∀ x : ℤ, 3 ≤ x → Odd x → letter q c x = 1 → x < blockStep q c x) ∧
  (∀ c, (c = 1 ∨ c = -1) → ∀ x : ℤ, 1 < x → Odd x → 2 ≤ letter 3 c x → blockStep 3 c x < x) ∧
  (∀ q, IsFamily q 1 →
    ((∀ x : ℤ, 0 < x → (x : ℤ_[2]) ∈ shell q 1 → x < blockStep q 1 x ∧ blockStep q (-1) x < x) ↔ q < 4)) ∧
  ∀ q, IsFamily q 1 → 5 ≤ q →
    ∃ x : ℤ, 0 < x ∧ (x : ℤ_[2]) ∈ shell q 1 ∧ letter q (-1) x = 2 ∧ x < blockStep q (-1) x

/-- (ADJ) the mirror anchoring: the mirror flip on the mirror shell at
`q = 3` for `x > 1`, the `x = 1` fixed-point fence, and the twin involution
swapping the two shells. -/
def mirrorAnchoring : Prop :=
  (∀ x : ℤ, 1 < x → (x : ℤ_[2]) ∈ shell 3 (-1) →
    letter 3 (-1) x = 1 ∧ x < blockStep 3 (-1) x ∧ 2 ≤ letter 3 1 x ∧ blockStep 3 1 x < x) ∧
  ((1 : ℤ_[2]) ∈ shell 3 (-1) ∧ blockStep 3 1 1 = 1 ∧ blockStep 3 (-1) 1 = 1) ∧
  ∀ q, IsFamily q 1 → ∀ x : ℤ_[2], x ∈ shell q 1 ↔ -x ∈ shell q (-1)

/-- (ADJ) the point-fixed anchorings carry the flip at both pole choices
(on a nonempty shell the `a`-step ascends and the `-a`-step descends), and
the conjugated anchoring (map and pole swapped together) is covariant. -/
def anchoringCensus : Prop :=
  (∀ a : ℤ, (a = 1 ∨ a = -1) →
    (∀ x : ℤ, 1 < x → (x : ℤ_[2]) ∈ shell 3 a →
      x < blockStep 3 a x ∧ blockStep 3 (-a) x < x) ∧
    ∃ x : ℤ, 1 < x ∧ (x : ℤ_[2]) ∈ shell 3 a) ∧
  ∀ q a, IsFamily q a → ∀ c : ℤ, (c = 1 ∨ c = -1) → ∀ x : ℤ,
    ((x : ℤ_[2]) ∈ shell q a ↔ ((-x : ℤ) : ℤ_[2]) ∈ shell q (-a)) ∧
      blockStep q (-c) (-x) = -blockStep q c x

/-- (PROD) on INTO-`a` chains: the anchored identity, the bar attained iff
`-s (q - 2)^{-1}` lies in `<2>` mod `q^r` (`s = c a`), and the negation
bijection `(c, a) ~ (-c, -a)` preserving letters. -/
def anchorProduct : Prop :=
  (∀ q c a, IsFamily q c → (a = 1 ∨ a = -1) → ∀ (r : ℕ) (v : ℕ → ℤ), IntoChain q c a r v →
    (q : ℤ) ^ r * v 0 = a * 2 ^ wE (segWord q c v) r - c * chanR q r (segWord q c v)) ∧
  (∀ q c a, IsFamily q c → (a = 1 ∨ a = -1) → ∀ (r : ℕ), 1 ≤ r →
    ((∃ v : ℕ → ℤ, IntoChain q c a r v ∧ chanR q r (segWord q c v) = barQ q r) ↔
      -((c * a : ℤ) : ZMod (q ^ r)) * ((q : ZMod (q ^ r)) - 2)⁻¹ ∈ Submonoid.powers (2 : ZMod (q ^ r)))) ∧
  ∀ q c a, IsFamily q c → (a = 1 ∨ a = -1) → ∀ (r : ℕ) (v : ℕ → ℤ),
    (IntoChain q c a r v ↔ IntoChain q (-c) (-a) r (fun j => -v j)) ∧
      ∀ j, letter q (-c) (-v j) = letter q c (v j)

/-- (TWIN) `-T_{q,c}(-x) = T_{q,-c}(x)`, `p_{q,-c} = -p_{q,c}`, and the
same conjugation of the sigma ray. -/
def twinTransport : Prop :=
  (∀ q c, IsFamily q c → ∀ x : ℤ, Odd x → -blockStep q c (-x) = blockStep q (-c) x) ∧
  (∀ q c, IsFamily q c → pt q (-c) = -pt q c) ∧
  (∀ (c : ℤ) (x : ℤ_[2]), -sigma c (-x) = sigma (-c) x)

/-- The full claim L234: all parts of the statement field except the
terminological definitions, verdicts and fences recorded in the rendering
notes. -/
def statement : Prop :=
  blockStepConventions ∧ thePoint ∧ coordinateIdentity ∧ shellDescription ∧ poleSeparation ∧ anchorsOnShell ∧
  faceDisplacement ∧ faceRayAccumulation ∧ faceClosedChain ∧ faceSigmaRay ∧ pointChannel ∧
  selectorOrderLaws ∧ mirrorAnchoring ∧ anchoringCensus ∧ anchorProduct ∧ twinTransport

end Collatz.L234
