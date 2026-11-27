/-
Collatz/G2Divergence/L49_TwoTrackWitness/Statement.lean -- the statement of
claim L49 (two-track witness).

Wiki claim: wiki/theory/g2_divergence/b2/L49_two_track_witness.
Statement field: Let A be the class of (2,3) parity systems S = (X, T, s, pi)
with constants (C0, C1, C2) satisfying Ax1 (counting), Ax2 (branch
geometry), and Ax3 (itinerary equidistribution with N^(1/2) slack),
as defined on L32, and let T0 be the genuine shortcut map on Z_{>=1}
(T0(n) = n/2 for n even, (3n+1)/2 for n odd). For a member S with
s = id write B(S) := {x in X : the T-orbit of x never contains 1}
(the model-internal bad set). Then there is an explicit member
S_W = (Z_{>=1}, T, id, pi) of A with (C0, C1, C2) = (1, 4, 2) such
that, unconditionally: (a) (positive density)
#(B(S_W) cap [1, N]) >= floor(N/5) for every N >= 1, so B(S_W) has
lower natural density >= 1/5 and lower logarithmic density >= 1/5.
(b) (all derived statistics hold) S_W is a member of A, so every
consequence of Ax1-Ax3 holds in it -- in particular L32's Terras-type
density-1 finite stopping time with the exp(-k/200) tail and
Korec-type a.e. dip below s^0.97; the set {sigma = infinity} has
natural density 0 in S_W. (c) (O(1) discrepancy) S_W satisfies Ax3
in the strong uniform form |count(w, N) - N 2^(-k)| <= 2 for ALL
N >= 1, ALL k >= 1, and ALL w in {0,1}^k -- no N^(1/2) slack and no
depth restriction. (d) (parity-preserving variant) There is a second
member S_W' with properties (a)-(c) at constants (1, 6, 8) that
additionally satisfies Ax-P: pi(x) = s(x) mod 2 for all x. So adding
Ax-P does not restore density control on B. (e) (density arbitrarily
close to 1) For every integer m >= 3 there is a member S_W(m)
satisfying Ax-P and uniform O(1) discrepancy (C2 = 2, independent of
m; constants (1, 11m, 2)) with lower natural density of B(S_W(m))
>= 1 - 1/(2m), in particular >= 1 - 1/m. Meta-corollary: for a
member S of A define B_S := {x : the T-orbit of x is disjoint from
s^{-1}(1)}. No statement derivable from Ax1-Ax3 alone, nor from
Ax1-Ax3 + Ax-P, proves that B_S is null in natural or logarithmic
density for every member, nor even that its lower density is
uniformly bounded below 1: for every epsilon > 0 the member S_W(m)
with 2m > 1/epsilon has lower density of B >= 1 - epsilon.
(Quantifier order: for each epsilon some member beats 1 - epsilon;
no single member with density-1 bad set is claimed. Scope: says
nothing about inputs outside Ax1-Ax3/Ax-P and nothing about the
genuine bad set.) [map: T0 is the genuine shortcut map
T0(n) = n/2 (n even), (3n+1)/2 (n odd); S_W, S_W', S_W(m) are
model members of class A assembled from two conjugated copies of
T0; every bad set named here is model-internal (kind 3) -- the only
statements about the genuine map are meta-statements about proofs]

Rendering notes:

* Class A is `L32.ParitySystem` (claim L32's structure, imported
  from `Collatz.G2Divergence.L32_ClassAStatistics.Statement`), whose fields
  carry Ax1-Ax3 with the constants `C0 C1 C2`. The ground sets are
  `X = ℕ+` (`Z_{>=1}`, `s = id` is `fun x => (x : ℕ)`), a monomorphic
  `Type`. `count`, `countWord`, `sigma`, `upperDensity` and
  `HasNaturalDensity` are L32's.
* The bad set `B(S)` is `badSet S = {x | ∀ k, s (T^[k] x) ≠ 1}`: the
  `T`-orbit of `x` (index `k = 0` included) avoids `s^{-1}(1)`. For
  `s = id` this is the card's `B(S)`, and for general members it is the
  meta-corollary's `B_S`.
* "Explicit member" is rendered by building the three systems from
  the explicit relabelings `fMap5` (`n ↦ 5 n`), `gMap` (the card's
  `g(n) = (5 n - r)/4`, written `n + (n - 1)/4`), `hMap` (the card's
  parity-preserving block matching, as a lookup table on blocks of 16),
  `phiGMap m` and `phiFMap m` (the card's `phi_G`, `phi_F`); each is
  extended by `0 ↦ 0`, which no point of `ℕ+` uses. `twoTrackT φF φG`
  is the card's pair of conjugated copies of the genuine shortcut map
  `T0 = collatzT`: a point `φF n` goes to `φF (T0 n)`, a point `φG n`
  to `φG (T0 n)` (`Function.invFun` recovers the index), and
  `twoTrackPi` gives it the parity `n mod 2` of its index.
  `IsTrackSystem φF φG S` says `S` is on `ℕ+` with `s = id` and this
  `T` and `pi`.
* `UniformDiscrepancy S c` is the strong uniform form of Ax3: for all
  `N ≥ 1`, `k ≥ 1`, `w`, `|count(w, N) - N 2^(-k)| ≤ c` in ℝ.
  Part (c) is `UniformDiscrepancy S 2`; for `S_W'` the uniform
  constant is its `C2 = 8` (part (d)), and `S_W(m)` has `2` (part (e)).
* Part (a) is `PositiveDensity S`: the count bound with `N / 5` the
  floor, then lower natural density `≥ 1/5` and lower logarithmic
  density `≥ 1/5`. `lowerDensity` is the `liminf` in `ℝ≥0∞` of
  `#(A ∩ {s ≤ N}) / N` (the mirror of L32's `upperDensity`);
  `lowerLogDensity` is the `liminf` of
  `(∑_{x ∈ A, s x ≤ N} 1 / s x) / log N`, the sum a `finsum` (a finite
  sum here, since `{s ≤ N}` is finite in every member).
* Part (b) is `DerivedStatistics S`: the three conjuncts of L32's
  statement for `S` (the exp(-k/200) tail, density 1 of `{sigma < ⊤}`,
  and Korec density 0 at `97/100`), and natural density `0` of
  `{sigma = ⊤}`.
* `S_W` is `(C0, C1, C2) = (1, 4, 2)` on `(fMap5, gMap)`; `S_W'` is
  `(1, 6, 8)` on `(fMap5, hMap)` with Ax-P (`AxP S`: `pi x = s x mod 2`
  for all `x`) and properties (a)-(c) with `c = 8`; `S_W(m)` is
  `(1, 11 m, 2)` on `(phiFMap m, phiGMap m)` (the F-track is the
  `4m - 2` residues per block of `4m`, the G-track the residues
  `1, 2`), with Ax-P, `UniformDiscrepancy S 2` and lower natural
  density `≥ 1 - 1/(2m)` and `≥ 1 - 1/m`. The constants `C0 C1 C2` are
  real-valued fields, equal to the stated numbers.
* The meta-corollary's "statement derivable from Ax1-Ax3 (resp. plus
  Ax-P)" is read semantically, as a property `P` of members that holds
  in every member (resp. every Ax-P member): `NoDensityBound Γ` says
  that for every such `P`, `P` does not entail for every member that
  `B_S` is null in natural density (`HasNaturalDensity .. 0`) or
  logarithmic density (`HasLogDensity .. 0`), and for no `ε0 > 0` does
  `P` entail for every member that the lower natural density (resp.
  lower logarithmic density) of `B_S` is `≤ 1 - ε0`. `MemberWitness`
  is the quantifier-order clause: for every `ε > 0` some `S_W(m)`,
  `m ≥ 3`, `2 m > 1/ε`, has lower natural and lower logarithmic density
  of `B ≥ 1 - ε`.
-/
import Mathlib
import Collatz.Core
import Collatz.G2Divergence.L32_ClassAStatistics.Statement

namespace Collatz.L49

open Filter

/-- Lower density of `A` along the size filtration `{s ≤ N}`. -/
noncomputable def lowerDensity {X : Type} (s : X → ℕ) (A : Set X) : ENNReal :=
  liminf (fun N : ℕ => ((A ∩ {x | s x ≤ N}).ncard : ENNReal) / (N : ENNReal))
    atTop

/-- Lower logarithmic density of `A` along the size filtration. -/
noncomputable def lowerLogDensity {X : Type} (s : X → ℕ) (A : Set X) : ENNReal :=
  liminf (fun N : ℕ =>
    ENNReal.ofReal (∑ᶠ x ∈ A ∩ {x | s x ≤ N}, 1 / (s x : ℝ)) /
      ENNReal.ofReal (Real.log N)) atTop

/-- `A` has logarithmic density `d` along the size filtration. -/
def HasLogDensity {X : Type} (s : X → ℕ) (A : Set X) (d : ℝ) : Prop :=
  Tendsto (fun N : ℕ => (∑ᶠ x ∈ A ∩ {x | s x ≤ N}, 1 / (s x : ℝ)) / Real.log N)
    atTop (nhds d)

/-- The bad set `{x : the T-orbit of x is disjoint from s^{-1}(1)}`. -/
def badSet {X : Type} (S : L32.ParitySystem X) : Set X :=
  {x | ∀ k : ℕ, S.s (S.T^[k] x) ≠ 1}

/-- Ax-P: `pi x = s x mod 2` for all `x`. -/
def AxP {X : Type} (S : L32.ParitySystem X) : Prop :=
  ∀ x, (S.pi x : ℕ) = S.s x % 2

/-- The strong uniform form of Ax3: no `N^(1/2)` slack, no depth bound. -/
def UniformDiscrepancy {X : Type} (S : L32.ParitySystem X) (c : ℝ) : Prop :=
  ∀ N : ℕ, 1 ≤ N → ∀ k : ℕ, 1 ≤ k → ∀ w : Fin k → Fin 2,
    |(L32.countWord S.T S.s S.pi k w N : ℝ) - N * (2⁻¹ : ℝ) ^ k| ≤ c

/-- Part (a): `#(B ∩ [1, N]) ≥ floor(N/5)`, lower natural density `≥ 1/5`
and lower logarithmic density `≥ 1/5`. -/
def PositiveDensity {X : Type} (S : L32.ParitySystem X) : Prop :=
  (∀ N : ℕ, 1 ≤ N → N / 5 ≤ (badSet S ∩ {x | S.s x ≤ N}).ncard) ∧
  ENNReal.ofReal (1 / 5) ≤ lowerDensity S.s (badSet S) ∧
  ENNReal.ofReal (1 / 5) ≤ lowerLogDensity S.s (badSet S)

/-- Part (b): the consequences of Ax1-Ax3 stated on L32 hold in `S`, and
`{sigma = ⊤}` has natural density `0`. -/
def DerivedStatistics {X : Type} (S : L32.ParitySystem X) : Prop :=
  (∀ k : ℕ, 1 ≤ k →
    L32.upperDensity S.s {x | (k : ℕ∞) < L32.sigma S x} ≤
      ENNReal.ofReal (Real.exp (-(k : ℝ) / 200))) ∧
  L32.HasNaturalDensity S.s {x | L32.sigma S x < ⊤} 1 ∧
  L32.HasNaturalDensity S.s
    {x | ∀ k : ℕ, 1 ≤ k →
      (S.s x : ℝ) ^ ((97 : ℝ) / 100) ≤ (S.s (S.T^[k] x) : ℝ)} 0 ∧
  L32.HasNaturalDensity S.s {x | L32.sigma S x = ⊤} 0

/-- The explicit relabeling `g(n) = (5 n - r)/4`, `n = 4 q + r`,
`r ∈ {1, 2, 3, 4}`, i.e. `g(n) = 5 q + r`: the `n`-th non-multiple of 5. -/
def gMap (n : ℕ) : ℕ := n + (n - 1) / 4

/-- The F-track relabeling `n ↦ 5 n`. -/
def fMap5 (n : ℕ) : ℕ := 5 * n

/-- The parity-preserving block matching `h` of the card, within blocks
of 16: the `t`-th element of the block goes to `20 Q + hTable[t-1]`. -/
def hTable : List ℕ := [1, 2, 3, 4, 7, 6, 9, 8, 11, 12, 13, 14, 17, 16, 19, 18]

/-- The parity-preserving matching `h : Z_{>=1} → G`. -/
def hMap (n : ℕ) : ℕ :=
  if n = 0 then 0 else 20 * ((n - 1) / 16) + hTable.getD ((n - 1) % 16) 0

/-- `phi_G : Z_{>=1} → U_G`, `phi_G(2j - 1) = 4m(j-1) + 1`,
`phi_G(2j) = 4m(j-1) + 2`. -/
def phiGMap (m n : ℕ) : ℕ :=
  if n = 0 then 0 else 4 * m * ((n - 1) / 2) + 1 + (n - 1) % 2

/-- `phi_F : Z_{>=1} → U_F`, `phi_F((4m-2) Q + i) = 4 m Q + i + 2` for
`i ∈ [1, 4m - 2]`. -/
def phiFMap (m n : ℕ) : ℕ :=
  if n = 0 then 0 else
    4 * m * ((n - 1) / (4 * m - 2)) + (n - 1) % (4 * m - 2) + 3

open scoped Classical in
/-- The two-track map: the genuine shortcut map `collatzT` conjugated by
the two relabelings `φF`, `φG` (`Function.invFun` recovers the index). -/
noncomputable def twoTrackT (φF φG : ℕ → ℕ) (x : ℕ) : ℕ :=
  if x ∈ Set.range φF then φF (collatzT (Function.invFun φF x))
  else φG (collatzT (Function.invFun φG x))

open scoped Classical in
/-- The two-track parity: the parity of the index of `x` in its track. -/
noncomputable def twoTrackPi (φF φG : ℕ → ℕ) (x : ℕ) : ℕ :=
  if x ∈ Set.range φF then Function.invFun φF x % 2
  else Function.invFun φG x % 2

/-- `S` is the two-track system on `ℕ+` with `s = id` built from `φF`,
`φG`. -/
def IsTrackSystem (φF φG : ℕ → ℕ) (S : L32.ParitySystem ℕ+) : Prop :=
  S.s = (fun x : ℕ+ => (x : ℕ)) ∧
  (∀ x : ℕ+, (S.T x : ℕ) = twoTrackT φF φG x) ∧
  (∀ x : ℕ+, (S.pi x : ℕ) = twoTrackPi φF φG x)

/-- The `S_W(m)` family: constants `(1, 11 m, 2)`, Ax-P, uniform
discrepancy `2`. -/
def FamilySpec (m : ℕ) (S : L32.ParitySystem ℕ+) : Prop :=
  IsTrackSystem (phiFMap m) (phiGMap m) S ∧
  S.C0 = 1 ∧ S.C1 = 11 * m ∧ S.C2 = 2 ∧ AxP S ∧ UniformDiscrepancy S 2

/-- Quantifier order of the meta-corollary: for each `ε > 0` some member
`S_W(m)` with `2 m > 1/ε` beats `1 - ε`, in lower natural and lower
logarithmic density of its bad set. -/
def MemberWitness : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ m : ℕ, 3 ≤ m ∧ 1 / ε < 2 * m ∧
    ∃ S : L32.ParitySystem ℕ+, FamilySpec m S ∧
      ENNReal.ofReal (1 - ε) ≤ lowerDensity S.s (badSet S) ∧
      ENNReal.ofReal (1 - ε) ≤ lowerLogDensity S.s (badSet S)

/-- No property `P` true in all `Γ`-members entails that `B_S` is null in
natural or logarithmic density for every member, nor that its lower
(natural resp. logarithmic) density is `≤ 1 - ε0` for every member. -/
def NoDensityBound (Γ : (X : Type) → L32.ParitySystem X → Prop) : Prop :=
  ∀ P : (X : Type) → L32.ParitySystem X → Prop,
    (∀ (X : Type) (S : L32.ParitySystem X), Γ X S → P X S) →
    ¬ (∀ (X : Type) (S : L32.ParitySystem X), P X S →
        (L32.HasNaturalDensity S.s (badSet S) 0 ∨ HasLogDensity S.s (badSet S) 0)) ∧
    ∀ ε0 : ℝ, 0 < ε0 →
      ¬ (∀ (X : Type) (S : L32.ParitySystem X), P X S →
          lowerDensity S.s (badSet S) ≤ ENNReal.ofReal (1 - ε0)) ∧
      ¬ (∀ (X : Type) (S : L32.ParitySystem X), P X S →
          lowerLogDensity S.s (badSet S) ≤ ENNReal.ofReal (1 - ε0))

/-- The statement of claim L49: the members `S_W` (parts (a)-(c)), `S_W'`
(part (d)), the family `S_W(m)` (part (e)), and the meta-corollary. -/
def statement : Prop :=
  (∃ S : L32.ParitySystem ℕ+, IsTrackSystem fMap5 gMap S ∧
    S.C0 = 1 ∧ S.C1 = 4 ∧ S.C2 = 2 ∧
    PositiveDensity S ∧ DerivedStatistics S ∧ UniformDiscrepancy S 2) ∧
  (∃ S : L32.ParitySystem ℕ+, IsTrackSystem fMap5 hMap S ∧
    S.C0 = 1 ∧ S.C1 = 6 ∧ S.C2 = 8 ∧
    PositiveDensity S ∧ DerivedStatistics S ∧ UniformDiscrepancy S 8 ∧
    AxP S) ∧
  (∀ m : ℕ, 3 ≤ m → ∃ S : L32.ParitySystem ℕ+, FamilySpec m S ∧
    ENNReal.ofReal (1 - 1 / (2 * (m : ℝ))) ≤ lowerDensity S.s (badSet S) ∧
    ENNReal.ofReal (1 - 1 / (m : ℝ)) ≤ lowerDensity S.s (badSet S)) ∧
  MemberWitness ∧
  NoDensityBound (fun _ _ => True) ∧
  NoDensityBound (fun _ S => AxP S)

end Collatz.L49
