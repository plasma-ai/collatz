/-
Collatz/G1Tower/L379_BreakRewriteDissolved/Statement.lean -- the statement of
claim L379 (THEOREM U dissolves the break rewrite).

Wiki claim: wiki/theory/g1_tower/L379_break_rewrite_dissolved.
Statement field: Anchor convention on the shortcut map T (T(x) = (3x+1)/2 for odd
x, x/2 for even), hop-boundary convention explicit: an anchor is
an odd orbit value arrived at from an even value (or the segment's
initial odd point) — the first odd value once the halvings end;
write x = 2^d m - 1 with depth d = v_2(x+1) >= 1 and odd mantissa
m (plus lane; twin lane 3x-1 has anchors x = 2^d m + 1). A hop
runs anchor to next anchor: d odd steps to the even value
3^d m - 1, then v = v_2(3^d m - 1) >= 1 even steps to
x' = 2^{d'} m' - 1; the hop is tight iff v = 1, a break iff
v >= 2. Over a W-hop chain: D = sum d_i, X = sum (v_i - 1) the
deficit, A = sum (d_{i+1} + v_i) = D - d_0 + d_W + W + X,
n_1 = #(depth-1 hops), L3 = log2(3). THEOREM U (unified hop
identity): every hop, tight or break alike, satisfies
m'*2^{d'+v} = 3^d*m + (2^v - 1), with carry 2^v - 1 always
positive on the plus lane (negated on the twin lane) and telescope
factor f = 1 + (2^v - 1)/(3^d m) in [1 + 1/(2x'+1), 1 + 1/x'),
left equality iff tight — the break rewrite (the predecessor
obstruction: "the geometric +1 carry sum is lost at breaks; a
two-lane alternating telescope is needed") is dissolved: the carry
compounds into 2^v - 1, one lane, one sign. Dagger promotions of
the all-tight kit, on the plus lane: LEMMA A-dagger (general
telescope over any W-hop chain of a positive T-orbit:
m_W 2^A = 3^D m_0 + C with C > 0, the index identity above, and
per-hop carry ratio (2^{v_i} - 1)/(3^{d_i} m_i) < 1/x_{i+1});
THEOREM S-dagger (every positive T-cycle satisfies exactly
(W + X) - D(L3 - 1) = log2 P with P in (1, prod(1 + 1/x_i)),
hence W + X > D(L3 - 1) and n_1 + 2X > (2 L3 - 3) D > (4/25) D;
all-deep cycles (n_1 = 0) need X > (L3 - 3/2) D > (2/25) D; if
x_min >= W/ln2 the integer X is forced: X = ceil(D(L3-1)) - W);
THEOREM K-dagger (every plus mantissa return m_W = m_0 with all
hop depths >= 2 satisfies (d_W - d_0) + X > D(L3 - 3/2) —
nonvacuous: break-funded all-deep returns exist, the sub-2*10^6
first-return witnesses being x_0 = 3, 23, 39, 5631, every one
paying with a negative spike covered by X); LEMMA L-dagger
(backward-CRT realization: every (depth, deficit) word with
d_i, v_i >= 1 is realized with exact valuations by exactly one odd
congruence class of m_W mod 2*3^D — the general strata are
inhabited and deficit supply is combinatorially free); LEMMA
R-dagger (the signed steering read survives breaks on full
T-orbits: log2(m_i/m_0) = D_i L3 - A_i + log2 P_i with strictly
one-sided error, per-hop budget 3^{-d_k}/m_k on tight hops and
1/x_{k+1} at breaks — sign, lattice, and side of the rotation
orbit are break-stable). Certified general deep-top cycle
thresholds (fenced, consuming the kappa = 57 fenced measure of
L376): no positive T-cycle with D <= Q has all anchor depths
>= d*_gen(Q), where d*_gen(10^12) = 80 and d*_gen(10^100) = 662
(criterion-exact minima for (2^d - 1) d ln2 >= 57 Q^2). EIM
SPLICE E1 (unfenced; consumes the L328 depth law
eim(14.3, 360, 1) — the first L328 consumption on the cycles
side): no positive T-cycle exists whose anchor depths all satisfy
d_i >= (143/10) log2 D + 9, for EVERY D, no fence; companions E2
(the fenced 80/662 rederived depth-floor-only, no height import)
and E3 (unfenced tight-stratum kill at d_min >= (143/10) log_3 D
+ 6). All statements are cycle or mantissa-return statements;
nothing here claims anything about divergent orbits. [map: T]

Rendering notes:

* `T` is the corpus shortcut map `collatzT`. For an odd `x` the depth is
  `d = padicValNat 2 (x+1)` (`depth`) and the mantissa
  `m = (x+1)/2^d` (`mantissa`, exact ℕ division); that `d ≥ 1` and `m` is odd
  is part of THEOREM U, not a convention of the types. The hop out of an
  anchor `x` is read off the raw orbit: `d` odd steps give the even value
  `T^d(x) = 3^d m - 1`, `v = padicValNat 2 (T^d x)` is `hopV`, and the next
  anchor is `hopNext x = T^(d+v) x` (`d` odd steps, then `v` even steps).
  That `hopNext x` is odd, `v ≥ 1` and `T^d x + 1 = 3^d m` are stated in
  `thmU`; "tight" is `hopV x = 1`, "break" is `2 ≤ hopV x`.
* A `W`-hop chain (`IsChain a W`) is a sequence of anchors `a 0, ..., a W`
  with `a 0` odd and `a (i+1) = hopNext (a i)` for `i < W`. A positive
  `T`-cycle in anchor form (`IsCycle`) is, as the card defines it, a chain
  with `W ≥ 1` and `x_W = x_0` (so `m_W = m_0` and `d_W = d_0`). A mantissa
  return (`IsMantissaReturn`) is a chain with `W ≥ 1` and `m_W = m_0`; the
  card's remark that "C > 0 over any W-hop chain" needs `W ≥ 1` is read
  into every chain statement as `1 ≤ W`.
* Chain quantities: `chainD` is `D = sum_{i<W} d_i`, `chainX` is
  `X = sum_{i<W} (v_i - 1)` (ℕ subtraction is exact, `v_i ≥ 1` by
  `thmU`), `chainA` is `A = sum_{i<W} (d_{i+1} + v_i)`, `chainN1` counts the
  hops with `d_i = 1`, `chainP` is `P = prod_{i<W} f_i` over reals with
  `f_i = hopFactor (a i) = 1 + (2^{v_i} - 1)/(3^{d_i} m_i)` (the card's
  telescope factor), and `chainC` is the carry pile
  `C = sum_{i<W} 3^(D - D_{i+1}) 2^(A_i) (2^{v_i} - 1)` with `D_i`, `A_i`
  the partial sums `chainD a i`, `chainA a i` over the first `i` hops. The
  index identity `A = D - d_0 + d_W + W + X` is written without
  subtraction as `A + d_0 = D + d_W + W + X`.
* `L3` is `Real.logb 2 3`; `log2` is `Real.logb 2`, `ln` is `Real.log`;
  `x^{143/10}` is `Real.rpow`; `log_3` is `Real.logb 3`.
* THEOREM U (`thmU`): the hop identity `m' 2^(d'+v) = 3^d m + (2^v - 1)`
  (ℕ, the subtraction exact since `2^v ≥ 1`), the factor window
  `1 + 1/(2x'+1) ≤ f < 1 + 1/x'` with `f = hopFactor x`, and "left equality
  iff tight" (`f = 1 + 1/(2x'+1) ↔ v = 1`), for every odd `x`. Twin lane
  (`twinU`): the twin map `twinT` has `(3x-1)/2` on odd `x`; twin depth is
  `v_2(x-1)`, mantissa `(x-1)/2^d`, the hop is read off the raw orbit as on
  the plus lane, and the identity with the carry negated is written
  additively, `m' 2^(d'+v) + (2^v - 1) = 3^d m`, for every odd `x > 1` (off
  the pole `x = 1`). The statement field names the twin lane only through
  its identity ("negated on the twin lane"); the twin factor window of the
  proof page is not part of the statement field and is not stated.
* The dagger promotions are the plus-lane statements, as the field says.
  LEMMA A-dagger (`aDagger`): (i) `m_W 2^A = 3^D m_0 + C` with `C > 0`,
  (ii) the index identity, (iii) `m_W = m_0 3^D 2^{-A} P` over reals with
  `P > 1`, (iv) the per-hop carry ratio `< 1/x_{i+1}`.
* THEOREM S-dagger (`sDagger`), for every positive `T`-cycle: the exact
  identity `(W + X) - D(L3 - 1) = log2 P`, `P ∈ (1, prod(1 + 1/x_i))`,
  `W + X > D(L3 - 1)`, `n_1 + 2X > (2 L3 - 3) D > (4/25) D`; the all-deep
  clause (`n_1 = 0` and `X > (L3 - 3/2) D > (2/25) D` whenever every
  `d_i ≥ 2`); and deficit pinning, read as `W + X = ⌈D(L3 - 1)⌉` whenever
  `W/ln 2 ≤ x_i` for every `i` (`x_min ≥ W/ln2`; ceil is `Int.ceil` and the
  equation is in ℤ). Consequences (a), (d), (e) of the proof page are not in
  the statement field and are not stated.
* THEOREM K-dagger (`kDagger`): for every mantissa return the
  unconditional ledger `(d_W - d_0) + W + X > D(L3 - 1)`, and with all hop
  depths `d_i ≥ 2` (`i < W`; `d_W` free) `(d_W - d_0) + X > D(L3 - 3/2) >
  (2/25) D`. Nonvacuity is the census (`census`): `anchors x0 i` is the
  `i`-fold hop iterate; `FirstDeepReturn x0 W` says `W ≥ 1` is the first
  `j ≥ 1` with `m_j = m_0` and every hop depth `d_i ≥ 2` for `i < W`
  ("all-deep first return"). For every odd `x_0 < 2*10^6`, such a return
  exists iff `x_0 ∈ {3, 23, 39, 5631}`, and each pays with a negative spike
  `d_W < d_0`, a positive deficit `X` (break-funded), and the K-dagger demand
  `D (L3 - 3/2) < (d_W - d_0) + X` ("covered by X").
* Thresholds (`thresholds`): the criterion is
  `57 Q^2 ≤ (2^d - 1) d ln 2` (`thresholdCrit`); for every real
  `Q ≤ 10^100` and natural `d` meeting it, no positive `T`-cycle has
  `D ≤ Q` and all anchor depths `≥ d` (`noDeepCycle`); `d*_gen(10^12) = 80`
  and `d*_gen(10^100) = 662` are the least `d` meeting the criterion
  (`IsLeast`), and the cycle kills at those two values are stated outright.
  THEOREM E2 is the same statement as this fenced depth-floor kill (the
  card's "rederived depth-floor-only") and is covered by it.
* THEOREM E1 (`eimE1`): no positive `T`-cycle has all anchor depths
  `≥ (143/10) log2 D + 9`, for every `D`, no fence. THEOREM E3
  (`eimE3`): no tight mantissa return (all `v_i = 1`, `W ≥ 1`, `m_W = m_0`)
  has all hop depths `≥ (143/10) log_3 D + 6`, for every `D` (the minimum
  hop depth `d_min` is read as the lower bound on every `d_i`, `i < W`).
* LEMMA L-dagger (`lDagger`): a word is `(d_i)_{i ≤ W}`, `(v_i)_{i < W}`
  with all `d_i, v_i ≥ 1`; `Realizes W d v m` says some `W`-hop chain has
  exact depths `d_i` and exact valuations `v_i` and final mantissa `m`;
  the claim is that exactly one residue `r < 2*3^D`, odd, is such that
  `m % (2*3^D) = r` iff `Realizes W d v m`, for every `m`.
* LEMMA R-dagger (`rDagger`): along any chain, at every cut `1 ≤ i ≤ W`,
  `log2(m_i/m_0) = D_i L3 - A_i + log2 P_i`, `0 < log2 P_i`, and
  `log2 P_i < (1/ln 2)` times the sum of `3^{-d_k}/m_k` over tight `k < i`
  plus `1/x_{k+1}` over break `k < i`; the rotation-reading sentences
  restate this identity (`A_i` the integer lattice part) and are not
  separate parts.
* The inputs cited from L376 (the fenced measure with kappa = 57) and L328
  (the unfenced measure EIM(14.3, 360, 1)) are not hypotheses of
  `statement`: the proof draws them from the Lean claims of those cards.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L379

/-- `L3 = log2(3)`. -/
noncomputable def L3 : ℝ := Real.logb 2 3

/-! Plus lane: anchors, hops. -/

/-- The depth `d = v_2(x+1)` of a point. -/
def depth (x : ℕ) : ℕ := padicValNat 2 (x + 1)

/-- The mantissa `m = (x+1)/2^d`. -/
def mantissa (x : ℕ) : ℕ := (x + 1) / 2 ^ depth x

/-- The even-step count `v` of the hop out of `x`: `v_2` of the even value
`T^d(x) = 3^d m - 1` reached after the `d` odd steps. -/
def hopV (x : ℕ) : ℕ := padicValNat 2 (collatzT^[depth x] x)

/-- The next anchor: `d` odd steps then `v` even steps of `T` from `x`. -/
def hopNext (x : ℕ) : ℕ := collatzT^[depth x + hopV x] x

/-- The telescope factor `f = 1 + (2^v - 1)/(3^d m)` of the hop out of `x`. -/
noncomputable def hopFactor (x : ℕ) : ℝ :=
  1 + ((2 : ℝ) ^ hopV x - 1) / ((3 : ℝ) ^ depth x * (mantissa x : ℝ))

/-- THEOREM U, plus lane: for every anchor `x` (odd), the hop identity
`m' 2^(d'+v) = 3^d m + (2^v - 1)`, the factor window
`1 + 1/(2x'+1) <= f < 1 + 1/x'`, and left equality iff `v = 1`. -/
def thmU : Prop :=
  ∀ x : ℕ, x % 2 = 1 →
    1 ≤ depth x ∧ mantissa x % 2 = 1 ∧ x + 1 = 2 ^ depth x * mantissa x ∧
      1 ≤ hopV x ∧ collatzT^[depth x] x + 1 = 3 ^ depth x * mantissa x ∧
      hopNext x % 2 = 1 ∧
      mantissa (hopNext x) * 2 ^ (depth (hopNext x) + hopV x) =
        3 ^ depth x * mantissa x + (2 ^ hopV x - 1) ∧
      1 + 1 / (2 * (hopNext x : ℝ) + 1) ≤ hopFactor x ∧
      hopFactor x < 1 + 1 / (hopNext x : ℝ) ∧
      (hopFactor x = 1 + 1 / (2 * (hopNext x : ℝ) + 1) ↔ hopV x = 1)

/-! Twin lane (the `3x - 1` mirror). -/

/-- The twin shortcut map `T'(n) = n/2` for even `n`, `(3n-1)/2` for odd `n`. -/
def twinT (n : ℕ) : ℕ := if n % 2 = 0 then n / 2 else (3 * n - 1) / 2

/-- Twin depth `d = v_2(x-1)`. -/
def twinDepth (x : ℕ) : ℕ := padicValNat 2 (x - 1)

/-- Twin mantissa `m = (x-1)/2^d`. -/
def twinMantissa (x : ℕ) : ℕ := (x - 1) / 2 ^ twinDepth x

/-- Twin even-step count `v` of the hop out of `x`. -/
def twinHopV (x : ℕ) : ℕ := padicValNat 2 (twinT^[twinDepth x] x)

/-- The next twin anchor. -/
def twinHopNext (x : ℕ) : ℕ := twinT^[twinDepth x + twinHopV x] x

/-- THEOREM U, twin lane: `m' 2^(d'+v) = 3^d m - (2^v - 1)` (carry negated),
written without subtraction, for every twin anchor `x > 1` (off the pole). -/
def twinU : Prop :=
  ∀ x : ℕ, x % 2 = 1 → 1 < x →
    twinMantissa (twinHopNext x) * 2 ^ (twinDepth (twinHopNext x) + twinHopV x) +
        (2 ^ twinHopV x - 1) = 3 ^ twinDepth x * twinMantissa x

/-! Chains, cycles, mantissa returns. -/

/-- A `W`-hop chain: anchors `a 0, ..., a W`, `a 0` odd, each the next anchor
after the previous one. -/
def IsChain (a : ℕ → ℕ) (W : ℕ) : Prop :=
  a 0 % 2 = 1 ∧ ∀ i < W, a (i + 1) = hopNext (a i)

/-- A positive `T`-cycle in anchor form: a chain of `W ≥ 1` hops with
`x_W = x_0`. -/
def IsCycle (a : ℕ → ℕ) (W : ℕ) : Prop :=
  IsChain a W ∧ 1 ≤ W ∧ a W = a 0

/-- A mantissa return: a chain of `W ≥ 1` hops with `m_W = m_0`. -/
def IsMantissaReturn (a : ℕ → ℕ) (W : ℕ) : Prop :=
  IsChain a W ∧ 1 ≤ W ∧ mantissa (a W) = mantissa (a 0)

/-- `D = sum_{i<W} d_i`. -/
def chainD (a : ℕ → ℕ) (W : ℕ) : ℕ := ∑ i ∈ Finset.range W, depth (a i)

/-- `X = sum_{i<W} (v_i - 1)`, the deficit. -/
def chainX (a : ℕ → ℕ) (W : ℕ) : ℕ := ∑ i ∈ Finset.range W, (hopV (a i) - 1)

/-- `A = sum_{i<W} (d_{i+1} + v_i)`. -/
def chainA (a : ℕ → ℕ) (W : ℕ) : ℕ :=
  ∑ i ∈ Finset.range W, (depth (a (i + 1)) + hopV (a i))

/-- `n_1 = #(depth-1 hops)`. -/
def chainN1 (a : ℕ → ℕ) (W : ℕ) : ℕ :=
  ((Finset.range W).filter (fun i => depth (a i) = 1)).card

/-- `P = prod_{i<W} f_i`. -/
noncomputable def chainP (a : ℕ → ℕ) (W : ℕ) : ℝ :=
  ∏ i ∈ Finset.range W, hopFactor (a i)

/-- The carry pile `C = sum_{i<W} 3^(D - D_{i+1}) 2^(A_i) (2^(v_i) - 1)`,
with `D_i`, `A_i` the partial sums over the first `i` hops. -/
def chainC (a : ℕ → ℕ) (W : ℕ) : ℕ :=
  ∑ i ∈ Finset.range W,
    3 ^ (chainD a W - chainD a (i + 1)) * 2 ^ chainA a i * (2 ^ hopV (a i) - 1)

/-- LEMMA A-dagger (general telescope), over any `W`-hop chain, `W ≥ 1`. -/
def aDagger : Prop :=
  ∀ (a : ℕ → ℕ) (W : ℕ), IsChain a W → 1 ≤ W →
    (mantissa (a W) * 2 ^ chainA a W = 3 ^ chainD a W * mantissa (a 0) + chainC a W ∧
        0 < chainC a W) ∧
      chainA a W + depth (a 0) = chainD a W + depth (a W) + W + chainX a W ∧
      ((mantissa (a W) : ℝ) =
          (mantissa (a 0) : ℝ) * 3 ^ chainD a W / 2 ^ chainA a W * chainP a W ∧
        1 < chainP a W) ∧
      ∀ i < W, ((2 : ℝ) ^ hopV (a i) - 1) / ((3 : ℝ) ^ depth (a i) * (mantissa (a i) : ℝ)) <
        1 / (a (i + 1) : ℝ)

/-- THEOREM S-dagger (deficit separatrix and cycle ledger), every positive
`T`-cycle. -/
def sDagger : Prop :=
  ∀ (a : ℕ → ℕ) (W : ℕ), IsCycle a W →
    ((W : ℝ) + chainX a W - chainD a W * (L3 - 1) = Real.logb 2 (chainP a W) ∧
        1 < chainP a W ∧ chainP a W < ∏ i ∈ Finset.range W, (1 + 1 / (a i : ℝ))) ∧
      (chainD a W : ℝ) * (L3 - 1) < (W : ℝ) + chainX a W ∧
      (2 * L3 - 3) * (chainD a W : ℝ) < (chainN1 a W : ℝ) + 2 * chainX a W ∧
      4 / 25 * (chainD a W : ℝ) < (2 * L3 - 3) * chainD a W ∧
      ((∀ i < W, 2 ≤ depth (a i)) →
        chainN1 a W = 0 ∧ (L3 - 3 / 2) * (chainD a W : ℝ) < chainX a W ∧
          2 / 25 * (chainD a W : ℝ) < (L3 - 3 / 2) * chainD a W) ∧
      ((∀ i < W, (W : ℝ) / Real.log 2 ≤ (a i : ℝ)) →
        ((W + chainX a W : ℕ) : ℤ) = ⌈(chainD a W : ℝ) * (L3 - 1)⌉)

/-- THEOREM K-dagger (spike-or-break law), every plus mantissa return. -/
def kDagger : Prop :=
  ∀ (a : ℕ → ℕ) (W : ℕ), IsMantissaReturn a W →
    (chainD a W : ℝ) * (L3 - 1) <
        (depth (a W) : ℝ) - depth (a 0) + W + chainX a W ∧
      ((∀ i < W, 2 ≤ depth (a i)) →
        (chainD a W : ℝ) * (L3 - 3 / 2) < (depth (a W) : ℝ) - depth (a 0) + chainX a W ∧
          2 / 25 * (chainD a W : ℝ) < (chainD a W : ℝ) * (L3 - 3 / 2))

/-- The anchor sequence `x_i` of the orbit of `x_0`: `i`-fold iterate of the
hop map. -/
def anchors (x0 : ℕ) (i : ℕ) : ℕ := hopNext^[i] x0

/-- `W` is the first mantissa return of `x_0` with all hop depths
`d_0, ..., d_{W-1} ≥ 2`. -/
def FirstDeepReturn (x0 W : ℕ) : Prop :=
  1 ≤ W ∧ (∀ i < W, 2 ≤ depth (anchors x0 i)) ∧
    mantissa (anchors x0 W) = mantissa x0 ∧
    ∀ j, 1 ≤ j → j < W → mantissa (anchors x0 j) ≠ mantissa x0

/-- The K-dagger census: below `2 * 10^6` the all-deep first mantissa returns
are exactly those of `x_0 = 3, 23, 39, 5631`; each pays with a negative spike
`d_W - d_0 < 0`, funded by a positive deficit `X`, covering the demand. -/
def census : Prop :=
  ∀ x0 : ℕ, x0 < 2 * 10 ^ 6 → x0 % 2 = 1 →
    ((∃ W, FirstDeepReturn x0 W) ↔ x0 = 3 ∨ x0 = 23 ∨ x0 = 39 ∨ x0 = 5631) ∧
      ∀ W, FirstDeepReturn x0 W →
        depth (anchors x0 W) < depth x0 ∧ 0 < chainX (anchors x0) W ∧
          (chainD (anchors x0) W : ℝ) * (L3 - 3 / 2) <
            (depth (anchors x0 W) : ℝ) - depth x0 + chainX (anchors x0) W

/-- The threshold criterion `(2^d - 1) d ln 2 >= 57 Q^2`. -/
noncomputable def thresholdCrit (Q : ℝ) (d : ℕ) : Prop :=
  57 * Q ^ 2 ≤ ((2 : ℝ) ^ d - 1) * d * Real.log 2

/-- No positive `T`-cycle with `D <= Q` has all anchor depths `>= d`. -/
def noDeepCycle (Q : ℝ) (d : ℕ) : Prop :=
  ¬ ∃ (a : ℕ → ℕ) (W : ℕ), IsCycle a W ∧ (chainD a W : ℝ) ≤ Q ∧ ∀ i < W, d ≤ depth (a i)

/-- The fenced deep-top thresholds (COROLLARY C1-dagger, with E2): for
`Q <= 10^100`, the criterion kills; `d*_gen(10^12) = 80` and
`d*_gen(10^100) = 662` are the criterion-exact minima. -/
def thresholds : Prop :=
  (∀ Q : ℝ, Q ≤ 10 ^ 100 → ∀ d : ℕ, thresholdCrit Q d → noDeepCycle Q d) ∧
    IsLeast {d : ℕ | thresholdCrit (10 ^ 12) d} 80 ∧
    IsLeast {d : ℕ | thresholdCrit (10 ^ 100) d} 662 ∧
    noDeepCycle (10 ^ 12) 80 ∧ noDeepCycle (10 ^ 100) 662

/-- THEOREM E1 (unfenced logarithmic-depth kill): no positive `T`-cycle has
all anchor depths `>= (143/10) log2 D + 9`, for every `D`. -/
def eimE1 : Prop :=
  ¬ ∃ (a : ℕ → ℕ) (W : ℕ), IsCycle a W ∧
    ∀ i < W, 143 / 10 * Real.logb 2 (chainD a W : ℝ) + 9 ≤ (depth (a i) : ℝ)

/-- THEOREM E3 (unfenced tight-stratum kill): no tight mantissa return (all
`v_i = 1`) has all hop depths `>= (143/10) log_3 D + 6`, for every `D`. -/
def eimE3 : Prop :=
  ¬ ∃ (a : ℕ → ℕ) (W : ℕ), IsMantissaReturn a W ∧ (∀ i < W, hopV (a i) = 1) ∧
    ∀ i < W, 143 / 10 * Real.logb 3 (chainD a W : ℝ) + 6 ≤ (depth (a i) : ℝ)

/-- A word `((d_0, v_0), ..., (d_{W-1}, v_{W-1}); d_W)` is realized, with exact
depths and valuations, by a `W`-hop chain whose final mantissa is `m`. -/
def Realizes (W : ℕ) (d v : ℕ → ℕ) (m : ℕ) : Prop :=
  ∃ a : ℕ → ℕ, IsChain a W ∧ mantissa (a W) = m ∧ (∀ i ≤ W, depth (a i) = d i) ∧
    ∀ i < W, hopV (a i) = v i

/-- LEMMA L-dagger (backward-CRT realization): every word with all
`d_i, v_i ≥ 1` is realized by exactly one odd congruence class of `m_W`
modulo `2 * 3^D`. -/
def lDagger : Prop :=
  ∀ (W : ℕ) (d v : ℕ → ℕ), (∀ i ≤ W, 1 ≤ d i) → (∀ i < W, 1 ≤ v i) →
    ∃! r : ℕ, r < 2 * 3 ^ (∑ i ∈ Finset.range W, d i) ∧ r % 2 = 1 ∧
      ∀ m : ℕ, m % (2 * 3 ^ (∑ i ∈ Finset.range W, d i)) = r ↔ Realizes W d v m

/-- LEMMA R-dagger (the steering read across breaks), along any plus chain at
every cut `1 ≤ i ≤ W`: the log identity, strictly one-sided error, and the
budget (`3^(-d_k)/m_k` on tight hops, `1/x_{k+1}` at breaks). -/
def rDagger : Prop :=
  ∀ (a : ℕ → ℕ) (W : ℕ), IsChain a W → ∀ i : ℕ, 1 ≤ i → i ≤ W →
    Real.logb 2 ((mantissa (a i) : ℝ) / mantissa (a 0)) =
        chainD a i * L3 - chainA a i + Real.logb 2 (chainP a i) ∧
      0 < Real.logb 2 (chainP a i) ∧
      Real.logb 2 (chainP a i) <
        1 / Real.log 2 *
          (∑ k ∈ (Finset.range i).filter (fun k => hopV (a k) = 1),
              1 / ((3 : ℝ) ^ depth (a k) * (mantissa (a k) : ℝ)) +
            ∑ k ∈ (Finset.range i).filter (fun k => 2 ≤ hopV (a k)), 1 / (a (k + 1) : ℝ))

/-- The full claim. -/
def statement : Prop :=
  thmU ∧ twinU ∧ aDagger ∧ sDagger ∧ kDagger ∧ census ∧ thresholds ∧ eimE1 ∧ eimE3 ∧
    lDagger ∧ rDagger

end Collatz.L379
