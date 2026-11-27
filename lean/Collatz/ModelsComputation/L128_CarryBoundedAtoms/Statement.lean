/-
Collatz/ModelsComputation/L128_CarryBoundedAtoms/Statement.lean -- the
statement of claim L128 (carry-bounded atoms), whole statement.

Wiki claim: wiki/theory/models_computation/L128_carry_bounded_atoms.
Statement field: Fix a rig (m, b): m odd >= 3, b = +-1, under the shortcut map
T(n) = n/2 for even n, (m n + b)/2 for odd n. Over LSB-first
parity words p in {0,1}^* define integer carries rho_0 = 0 and,
reading letter i (0-indexed): rho_{i+1} = rho_i on letter 0,
m rho_i + b 2^i on letter 1; the normalized carry r_i =
rho_i / 2^i evolves by f_0(r) = r/2, f_1(r) = (m r + b)/2 from
r_0 = 0. For integer C >= 1, W^(C) = { p : |rho_i(p)| <= C 2^i
for all i <= |p| } (prefix-closed). LEMMA BUNDLE: (A1,
one-directional) live Nerode classes of W^(C) are unions of the
atoms cut out of the reachable r-set by binding constraint
endpoints, and if only finitely many binding endpoints have
reachable values strictly on both sides then W^(C) is regular;
the converse A1' (classes are EXACTLY the atoms) is a
machine-corroborated conjecture, not proved. (A2) constraint
endpoints are m-adic rationals, reachable values are dyadic with
0 the only integer, and 0 is excluded from the endpoint closure,
so no reachable value ever equals an endpoint. (B) W^(C) under
(m, -b) is literally the same language as under (m, +b). (C,
two-sided-margin form) if | |image_t(r)| - C | > (m/2)^t delta
for all t <= k on every word prefix — live images below the
bound and dead images above it by more than (m/2)^t delta — then
no word of length <= k separates states at distance delta; the
original one-sided form is FALSE. (D) machine-certified lower
bounds: for each rig in {(3,+1), (3,-1), (5,+1)} and C in
{1, 2, 4}, the live Nerode congruence of W^(C) has at least 15
(C = 1) resp. 41 (C in {2, 4}) classes, by certified chains with
complete pairwise separation matrices consuming only the proved
direction of A1. (E) periodic-word carry law: for a nonempty
period v of length k with h ones, the period map on carries is
affine with ratio lambda = m^h / 2^k != 1 and fixed point
r* = rho(v) / (2^k - m^h); if v is the coding word of a T-cycle
through n0 then r* = n0 EXACTLY; positive cycles are
carry-permanent at b = +1 (sup |r_i| = the maximum cycle
element) and carry-transient at b = -1 (explicit exit level for
every C). W^(C) regularity itself lies outside this bundle and is
consumed nowhere in it: L114 decides W^(C) NOT regular for
every rig with m in {3, 5} and every fixed C >= 1.
[map: shortcut T]

Rendering notes:

* Words are `List Bool` (`true` is the letter 1, LSB first); `rho m b p`
  is the integer carry after the whole word (`rho_i(p)` is
  `rho m b (p.take i)`), `rNorm` the normalized carry `rho / 2^|p|`, `stepF`
  the maps `f_0`, `f_1`, `walk` the walk of `r` along a word. A rig is
  `IsRig m b` (`m` odd, `3 ≤ m`, `b = ±1`); `C : ℕ` with `1 ≤ C`.
  `W m b C` is the language `W^(C)`; the shortcut map is `shortcut m b` on
  `ℤ` (exact integer division, exact for odd `n` since `m n + b` is even).
* The whole statement is `∀` rig, then the rig-wide parts (the carry
  recursion, the period map law, the cycle identity, sign consumption) and,
  for every `C ≥ 1`, the parts A1, A2, B, C; the refuted one-sided form and
  the lower bounds D (which name their own rigs) and the closing
  non-regularity sentence stand beside it.
* `carryRecursion`: `r_0 = 0` and `r_{i+1} = f(r_i)`, stated on `rNorm`
  of `p ++ [a]`.
* `J m b C w` is the intersection over `t ≤ |w|` of the constraint intervals
  `[lowerEnd, upperEnd]` of the length-`t` prefix. A binding endpoint is a
  boundary point of `J_w`: `e ∈ frontier (J m b C w)` (topology of `ℚ`; the
  frontier is empty when `J_w` is empty). The reachable r-set is the set of
  values `rNorm p` of live words `p ∈ W m b C`; an effective endpoint is a
  binding endpoint of some word with live reachable values strictly on both
  sides (`IsEffectiveEndpoint`).
* A1 (`atomLemma`) is stated for pairs of live words `p, q` (their states
  `rNorm p`, `rNorm q`): Nerode-equivalence iff every `J_w` contains both or
  neither state; a separating `w` has a boundary point of its own `J_w`
  strictly between the states; hence a pair with no binding endpoint of any
  word strictly between their states is Nerode-equivalent (the live classes
  are unions of atoms); and finitely many effective endpoints imply
  `(W m b C).IsRegular` (Mathlib's DFA definition). The converse A1' is
  stated on the card as a conjecture and is not part of the claim.
* `NerodeEquiv` is `∀ s, p ++ s ∈ W ↔ q ++ s ∈ W`.
* A2 (`endpointArithmetic`): constraint endpoints are `z / m^n`, every
  reachable value is `z / 2^n`, the only integer value of `rNorm` is `0`,
  no constraint endpoint is `0`, and no `rNorm p` equals a constraint
  endpoint. The card's endpoint closure of `±C` under `g_0, g_1` is the set
  of constraint endpoints of the closed form; `rNorm p` ranges over ALL
  words (a superset of the live reachable values).
* B (`negationInvariance`): `W m (-b) C = W m b C`, equality of languages.
* C (`marginLemma`): states `r ≠ r'` with `|r|, |r'| ≤ C` and `k ≥ 1`; the
  hypothesis is the two-sided margin for every word `w` with `1 ≤ |w| ≤ k`
  (the `t = 0` image is `r` itself, which is live by assumption, so the
  hypothesis is taken for `t ≥ 1`, a weaker hypothesis than for `t ≥ 0`);
  the conclusion is that no word of length `≤ k` is live from exactly one of
  the two states (`LiveFrom`, every prefix of the walk within `[-C, C]`).
  `image_t(r)` is `walk m b r w` for the prefix word `w`, with `δ = |r - r'|`.
* The one-sided form (`oneSidedMarginForm`) demands the margin
  `(m/2)^t δ < C - |image|` only at those words `w` whose `r`-side image is
  live (`|image| ≤ C`), for every rig and `C ≥ 1`; the claim contains its
  negation.
* D (`nerodeLowerBounds`): `HasLiveClasses m b C K` is `K` pairwise
  Nerode-inequivalent live words (at least `K` live classes); `K = 15` at
  `C = 1`, `K = 41` at `C ∈ {2, 4}`, for `(3, +1)`, `(3, -1)`, `(5, +1)`.
  The certificate method (chains with pairwise separation matrices) is not
  part of the statement.
* E: `periodMapLaw` states, for every nonempty `v`, that the period map is
  `r ↦ lam * r + rho(v)/2^k`, `lam = m^h/2^k ≠ 1`, and that its fixed points
  are exactly `r* = rho(v)/(2^k - m^h)`. `cycleElementIdentity`: for a
  `T`-cycle of length `k ≥ 1` through `n0` (`shortcut^[k] n0 = n0`) and its
  coding word `v` (`codingWord`, the parities of `T^i(n0)`), `r* = n0`.
  `signConsumption`: for a positive cycle (all `T^i(n0) > 0`, `i < k`),
  at `b = +1` the periodic word `v^∞` (`perWord v i` is its length-`i` prefix)
  has `sup_i |r_i|` equal to the maximum cycle element `S` (`IsLUB`, `S`
  attained among the cycle elements) and `v^∞` lies in `W^(C)` (all prefixes)
  exactly when `S ≤ C`; at `b = -1` it exits `W^(C)` for every `C`
  (existence of an exit index; the explicit exit levels of the card's
  instances are not part of the statement field).
* The card's closing sentence -- `L114` decides `W^(C)` not regular for every
  rig with `m ∈ {3, 5}` and every fixed `C ≥ 1` -- is `nonRegularity`:
  `¬ (W m b C).IsRegular` for `m ∈ {3, 5}`, `b = ±1`, `C ≥ 1`.
-/
import Mathlib

namespace Collatz.L128

/-- A rig `(m, b)`: `m` odd with `m ≥ 3`, and `b = ±1`. -/
def IsRig (m : ℕ) (b : ℤ) : Prop :=
  Odd m ∧ 3 ≤ m ∧ (b = 1 ∨ b = -1)

/-- The integer carry of a word read from index `i` with current carry
`c`: letter 0 keeps the carry, letter 1 sends `c` to `m c + b 2^i`
(`true` is the letter 1). -/
def rhoFrom (m : ℕ) (b : ℤ) : ℕ → ℤ → List Bool → ℤ
  | _, c, [] => c
  | i, c, a :: w => rhoFrom m b (i + 1) (if a then (m : ℤ) * c + b * 2 ^ i else c) w

/-- `rho(p)`: the integer carry after the whole word `p`, from
`rho_0 = 0`. Hence `rho_i(p) = rho (p.take i)`. -/
def rho (m : ℕ) (b : ℤ) (p : List Bool) : ℤ :=
  rhoFrom m b 0 0 p

/-- The normalized carry `r = rho / 2^|p|` of a word. -/
def rNorm (m : ℕ) (b : ℤ) (p : List Bool) : ℚ :=
  (rho m b p : ℚ) / 2 ^ p.length

/-- The normalized-carry maps `f_0(r) = r/2` and `f_1(r) = (m r + b)/2`. -/
def stepF (m : ℕ) (b : ℤ) (a : Bool) (r : ℚ) : ℚ :=
  if a then ((m : ℚ) * r + b) / 2 else r / 2

/-- The walk of the normalized carry from the state `r` along a word. -/
def walk (m : ℕ) (b : ℤ) (r : ℚ) (w : List Bool) : ℚ :=
  w.foldl (fun x a => stepF m b a x) r

/-- The fixed-`C` carry language `W^(C) = { p : |rho_i(p)| ≤ C 2^i for all
i ≤ |p| }`. -/
def W (m : ℕ) (b : ℤ) (C : ℕ) : Language Bool :=
  {p | ∀ i ≤ p.length, |rho m b (p.take i)| ≤ (C : ℤ) * 2 ^ i}

/-- `h_t`: the number of ones of a word. -/
def ones (w : List Bool) : ℕ :=
  w.count true

/-- The lower endpoint `(-C 2^t - rho_t)/m^{h_t}` of the depth-`t`
constraint, for the word `w` of length `t`. -/
def lowerEnd (m : ℕ) (b : ℤ) (C : ℕ) (w : List Bool) : ℚ :=
  (-(C : ℚ) * 2 ^ w.length - rho m b w) / (m : ℚ) ^ ones w

/-- The upper endpoint `(C 2^t - rho_t)/m^{h_t}` of the depth-`t`
constraint, for the word `w` of length `t`. -/
def upperEnd (m : ℕ) (b : ℤ) (C : ℕ) (w : List Bool) : ℚ :=
  ((C : ℚ) * 2 ^ w.length - rho m b w) / (m : ℚ) ^ ones w

/-- A constraint endpoint: an endpoint of the depth-`t` constraint
interval of some word of length `t`. -/
def IsConstraintEndpoint (m : ℕ) (b : ℤ) (C : ℕ) (e : ℚ) : Prop :=
  ∃ w : List Bool, e = lowerEnd m b C w ∨ e = upperEnd m b C w

/-- `J_w`: the intersection over `t ≤ |w|` of the constraint intervals
`[(-C 2^t - rho_t)/m^{h_t}, (C 2^t - rho_t)/m^{h_t}]` of the length-`t`
prefix of `w` -- the set of states from which `w` is live. -/
def J (m : ℕ) (b : ℤ) (C : ℕ) (w : List Bool) : Set ℚ :=
  {r | ∀ t ≤ w.length, lowerEnd m b C (w.take t) ≤ r ∧ r ≤ upperEnd m b C (w.take t)}

/-- `w` is live from the state `r`: the walk from `r` reading `w` stays in
`[-C, C]` at every prefix. -/
def LiveFrom (m : ℕ) (b : ℤ) (C : ℕ) (r : ℚ) (w : List Bool) : Prop :=
  ∀ t ≤ w.length, |walk m b r (w.take t)| ≤ C

/-- Nerode equivalence of two words for `W^(C)`: no suffix separates them. -/
def NerodeEquiv (m : ℕ) (b : ℤ) (C : ℕ) (p q : List Bool) : Prop :=
  ∀ s : List Bool, p ++ s ∈ W m b C ↔ q ++ s ∈ W m b C

/-- An effective endpoint: a binding endpoint (a boundary point of some
`J_w`) with reachable live values strictly on both sides. -/
def IsEffectiveEndpoint (m : ℕ) (b : ℤ) (C : ℕ) (e : ℚ) : Prop :=
  (∃ w : List Bool, e ∈ frontier (J m b C w)) ∧
    (∃ p ∈ W m b C, rNorm m b p < e) ∧ (∃ p ∈ W m b C, e < rNorm m b p)

/-- The shortcut map `T` of the rig, on integers: `T(n) = n/2` for even
`n`, `(m n + b)/2` for odd `n`. -/
def shortcut (m : ℕ) (b : ℤ) (n : ℤ) : ℤ :=
  if Even n then n / 2 else ((m : ℤ) * n + b) / 2

/-- The LSB-first parity word of length `k` of the `T`-orbit of `n0`
(`true` = odd step). -/
def codingWord (m : ℕ) (b : ℤ) (n0 : ℤ) (k : ℕ) : List Bool :=
  (List.range k).map fun i => decide (Odd ((shortcut m b)^[i] n0))

/-- The first `i` letters of the periodic word `v^∞`. -/
def perWord (v : List Bool) (i : ℕ) : List Bool :=
  (List.range i).map fun j => v.getD (j % v.length) false

/-- The ratio `lambda = m^h / 2^k` of the period map of `v`. -/
def lam (m : ℕ) (v : List Bool) : ℚ :=
  (m : ℚ) ^ ones v / 2 ^ v.length

/-- The fixed point `r* = rho(v) / (2^k - m^h)` of the period map of `v`. -/
def fixedPoint (m : ℕ) (b : ℤ) (v : List Bool) : ℚ :=
  (rho m b v : ℚ) / (2 ^ v.length - (m : ℚ) ^ ones v)

/-- The setup identity: the normalized carry `r_i = rho_i / 2^i` starts at
`r_0 = 0` and evolves by `f_0`, `f_1` letter by letter. -/
def carryRecursion (m : ℕ) (b : ℤ) : Prop :=
  rNorm m b [] = 0 ∧ ∀ (p : List Bool) (a : Bool), rNorm m b (p ++ [a]) = stepF m b a (rNorm m b p)

/-- (A1, one-directional) For live words `p, q`: they are Nerode-equivalent
iff every `J_w` contains both or neither of their states; when some `J_w`
separates them, a boundary point of that `J_w` (a binding endpoint) lies
strictly between their states; so words whose states have no binding
endpoint between them are Nerode-equivalent (the live classes are unions of
atoms); and finitely many effective endpoints make `W^(C)` regular. -/
def atomLemma (m : ℕ) (b : ℤ) (C : ℕ) : Prop :=
  (∀ p ∈ W m b C, ∀ q ∈ W m b C,
    NerodeEquiv m b C p q ↔
      ∀ w : List Bool, rNorm m b p ∈ J m b C w ↔ rNorm m b q ∈ J m b C w) ∧
  (∀ p ∈ W m b C, ∀ q ∈ W m b C, ∀ w : List Bool,
    ¬ (rNorm m b p ∈ J m b C w ↔ rNorm m b q ∈ J m b C w) →
      ∃ e ∈ frontier (J m b C w),
        min (rNorm m b p) (rNorm m b q) < e ∧ e < max (rNorm m b p) (rNorm m b q)) ∧
  (∀ p ∈ W m b C, ∀ q ∈ W m b C,
    (∀ (w : List Bool), ∀ e ∈ frontier (J m b C w),
      ¬ (min (rNorm m b p) (rNorm m b q) < e ∧ e < max (rNorm m b p) (rNorm m b q))) →
        NerodeEquiv m b C p q) ∧
  ({e : ℚ | IsEffectiveEndpoint m b C e}.Finite → (W m b C).IsRegular)

/-- (A2) Constraint endpoints are `m`-adic rationals and never `0`;
reachable values are dyadic with `0` the only integer; no reachable value
equals an endpoint. -/
def endpointArithmetic (m : ℕ) (b : ℤ) (C : ℕ) : Prop :=
  (∀ e : ℚ, IsConstraintEndpoint m b C e → ∃ (z : ℤ) (n : ℕ), e = z / (m : ℚ) ^ n) ∧
  (∀ p : List Bool, ∃ (z : ℤ) (n : ℕ), rNorm m b p = z / 2 ^ n) ∧
  (∀ p : List Bool, ∀ z : ℤ, rNorm m b p = z → rNorm m b p = 0) ∧
  (∀ e : ℚ, IsConstraintEndpoint m b C e → e ≠ 0) ∧
  (∀ (p : List Bool) (e : ℚ), IsConstraintEndpoint m b C e → rNorm m b p ≠ e)

/-- (B) `W^(C)` under `(m, -b)` is literally the same language as under
`(m, +b)`. -/
def negationInvariance (m : ℕ) (b : ℤ) (C : ℕ) : Prop :=
  W m (-b) C = W m b C

/-- (C, two-sided-margin form) For live states `r ≠ r'` and `k ≥ 1`: if every
word `w` of length `1 ≤ t ≤ k` keeps the image `walk r w` at distance more
than `(m/2)^t |r - r'|` from the bound `C` in absolute value, then no word of
length `≤ k` is live from exactly one of `r, r'`. -/
def marginLemma (m : ℕ) (b : ℤ) (C : ℕ) : Prop :=
  ∀ (r r' : ℚ) (k : ℕ), |r| ≤ C → |r'| ≤ C → r ≠ r' → 1 ≤ k →
    (∀ w : List Bool, 1 ≤ w.length → w.length ≤ k →
      ((m : ℚ) / 2) ^ w.length * |r - r'| < |(|walk m b r w| - C)|) →
    ∀ w : List Bool, w.length ≤ k → (LiveFrom m b C r w ↔ LiveFrom m b C r' w)

/-- The original one-sided form of Lemma C: the margin is required only at
the live images of the `r`-side. The card says it is false. -/
def oneSidedMarginForm : Prop :=
  ∀ (m : ℕ) (b : ℤ) (C : ℕ), IsRig m b → 1 ≤ C →
    ∀ (r r' : ℚ) (k : ℕ), |r| ≤ C → |r'| ≤ C → r ≠ r' → 1 ≤ k →
      (∀ w : List Bool, 1 ≤ w.length → w.length ≤ k → |walk m b r w| ≤ C →
        ((m : ℚ) / 2) ^ w.length * |r - r'| < C - |walk m b r w|) →
      ∀ w : List Bool, w.length ≤ k → (LiveFrom m b C r w ↔ LiveFrom m b C r' w)

/-- `K` pairwise Nerode-inequivalent live words: the live Nerode congruence of
`W^(C)` has at least `K` classes. -/
def HasLiveClasses (m : ℕ) (b : ℤ) (C : ℕ) (K : ℕ) : Prop :=
  ∃ f : Fin K → List Bool, (∀ i, f i ∈ W m b C) ∧
    ∀ i j, i ≠ j → ¬ NerodeEquiv m b C (f i) (f j)

/-- (D) Lower bounds on the live Nerode index: for the rigs `(3, +1)`,
`(3, -1)`, `(5, +1)` and `C ∈ {1, 2, 4}`, at least `15` classes at `C = 1`
and at least `41` classes at `C ∈ {2, 4}`. -/
def nerodeLowerBounds : Prop :=
  ∀ (m : ℕ) (b : ℤ) (C : ℕ), ((m = 3 ∧ b = 1) ∨ (m = 3 ∧ b = -1) ∨ (m = 5 ∧ b = 1)) →
    (C = 1 → HasLiveClasses m b C 15) ∧ ((C = 2 ∨ C = 4) → HasLiveClasses m b C 41)

/-- (E, period map) For a nonempty period `v` of length `k` with `h` ones: the
period map on carries is affine with ratio `lambda = m^h/2^k ≠ 1` and
intercept `rho(v)/2^k`, with the unique fixed point
`r* = rho(v)/(2^k - m^h)`. -/
def periodMapLaw (m : ℕ) (b : ℤ) : Prop :=
  ∀ v : List Bool, v ≠ [] →
    (∀ r : ℚ, walk m b r v = lam m v * r + (rho m b v : ℚ) / 2 ^ v.length) ∧
    lam m v ≠ 1 ∧ ∀ r : ℚ, walk m b r v = r ↔ r = fixedPoint m b v

/-- (E1) If `v` is the coding word of a `T`-cycle through `n0`, then
`r* = n0` exactly. -/
def cycleElementIdentity (m : ℕ) (b : ℤ) : Prop :=
  ∀ (n0 : ℤ) (k : ℕ), 1 ≤ k → (shortcut m b)^[k] n0 = n0 →
    fixedPoint m b (codingWord m b n0 k) = n0

/-- (E3) Sign consumption for a positive `T`-cycle through `n0` of length
`k` with coding word `v`: at `b = +1` the periodic word is carry-permanent --
`sup |r_i|` is the maximum cycle element `S` and `v^∞` lies in `W^(C)`
exactly when `C ≥ S` -- and at `b = -1` it is carry-transient: for every `C`
it exits `W^(C)`. -/
def signConsumption (m : ℕ) (b : ℤ) : Prop :=
  ∀ (n0 : ℤ) (k : ℕ), 1 ≤ k → (shortcut m b)^[k] n0 = n0 →
    (∀ i < k, 0 < (shortcut m b)^[i] n0) →
      (b = 1 →
        ∃ S : ℚ, IsGreatest {x : ℚ | ∃ i < k, x = ((shortcut m b)^[i] n0 : ℤ)} S ∧
          IsLUB (Set.range fun i : ℕ => |rNorm m b (perWord (codingWord m b n0 k) i)|) S ∧
          ∀ C : ℕ, 1 ≤ C →
            ((∀ i : ℕ, perWord (codingWord m b n0 k) i ∈ W m b C) ↔ S ≤ C)) ∧
      (b = -1 →
        ∀ C : ℕ, 1 ≤ C → ∃ i : ℕ, perWord (codingWord m b n0 k) i ∉ W m b C)

/-- The closing sentence of the card: the regularity of `W^(C)` is decided
negatively -- for every rig with `m ∈ {3, 5}` and every fixed `C ≥ 1`, `W^(C)`
is not regular. -/
def nonRegularity : Prop :=
  ∀ (m : ℕ) (b : ℤ) (C : ℕ), (m = 3 ∨ m = 5) → (b = 1 ∨ b = -1) → 1 ≤ C →
    ¬ (W m b C).IsRegular

/-- The full claim: the lemma bundle for every rig and every `C ≥ 1`, the
refutation of the one-sided form of Lemma C, the certified lower bounds
on the Nerode index, and the non-regularity of `W^(C)`. -/
def statement : Prop :=
  (∀ (m : ℕ) (b : ℤ), IsRig m b →
    carryRecursion m b ∧ periodMapLaw m b ∧ cycleElementIdentity m b ∧ signConsumption m b ∧
    ∀ C : ℕ, 1 ≤ C →
      atomLemma m b C ∧ endpointArithmetic m b C ∧ negationInvariance m b C ∧
        marginLemma m b C) ∧
  ¬ oneSidedMarginForm ∧ nerodeLowerBounds ∧ nonRegularity

end Collatz.L128
