/-
Collatz/G2Divergence/L34_GhostRayDivergence/Statement.lean -- the statement
of claim L34 (ghost-ray divergence).

Wiki claim: wiki/theory/g2_divergence/b2/L34_ghost_ray_divergence.
Statement field: Let A be the class of (2,3) parity systems S = (X, T, s, pi)
with constants (C0, C1, C2) satisfying Ax1 (counting), Ax2 (branch
geometry), and Ax3 (itinerary equidistribution with N^(1/2) slack),
as defined on L32. Let d_0 := 4 and d_{i+1} := ceil(3 d_i / 2), and
define the ghost-ray system S* = (X, T, s, pi): X := Z_{>=1}
disjoint-union G, where G = {g_0, g_1, g_2, ...} is a set of fresh
abstract points; on Z_{>=1}, T is the genuine shortcut Collatz map
T(n) = n/2 (n even), (3n+1)/2 (n odd), s = id, and pi = parity; on
G, T(g_i) := g_{i+1}, s(g_i) := d_i, and pi(g_i) := 1. Then:
(a) S* is a member of A with (C0, C1, C2) = (10, 1, 12).
(b) Every ghost orbit diverges strictly monotonically:
s(T^m g_0) = d_m with d_{m+1} > d_m and d_m >= 4 (5/4)^m ->
infinity, and the ghost itinerary is constant: V_k(g_i) = 1^k for
all i, k. (c) Consequently Ax1-Ax3 -- and every statement derivable
from them, including L32's density-1 finite stopping time and
almost-everywhere dip, both of which hold in S* -- are consistent
with a nonempty divergent set; no argument valid across all of A
proves "no divergent orbits" for the genuine map, so any
no-divergence proof must consume input that genuine T has and S*
lacks. (d) (Robustness; constants u-DEPENDENT.) For every finite
word u in {0,1}^p with a ones and 3^a > 2^p, the ghost ray with
sizes e_0 := 4, e_{t+1} := ceil(m_t e_t) (m_t = 3/2 on ones, 1/2 on
zeros, following u cyclically) is divergent, has at most O_u(log N)
points of size <= N with constant of order p / log(3^a 2^(-p)) --
unbounded as 3^a 2^(-p) -> 1+, so no constants uniform in u are
possible -- and adjoining it to the genuine map yields a member of
A with u-dependent constants; the instance u = (1, 1, 0) is a
member with explicit constants (C0, C1, C2) = (60, 1, 60). [map:
the N-part is the genuine shortcut map T(n) = n/2 (n even),
(3n+1)/2 (n odd); the ghost part is abstract, not arithmetic]

Rendering notes:

* `X` is `PointSpace = ↥pointSet ⊕ ℕ`: `Sum.inl n` is the integer `n ≥ 1`
  (`pointSet` of L33 is `Z_{>=1}`), `Sum.inr i` is the ghost `g_i`. The
  data `(T, s, pi)` of an adjoined ray are `adjT`, `adjS size`, `adjPi par`:
  on integers the shortcut map `collatzT` (on `↥pointSet`, `shortcut`),
  `s = id` and `pi n = n mod 2`; on `G`, `T g_i = g_{i+1}`,
  `s g_i = size i` and `pi g_i = par i`. "Member of A with constants
  (C0, C1, C2)" is a `ParitySystem PointSpace` (L32) whose `T`, `s`, `pi`
  are those data (`IsAdjoined`) and whose constant fields are the stated
  ones. S* is the data `adjT`, `adjS dSeq`, `adjPi (fun _ => 1)`.
* `dSeq` is `d_i`; the ceiling `ceil(3 d_i / 2)` is `⌈3 d_i / 2⌉₊` in `ℚ`.
  Part (b) states, for the ghost orbit of every `g_i` (`Sum.inr i`),
  strict monotone divergence of `m ↦ s (T^[m] g_i)`; for `g_0` the
  identity `s (T^[m] g_0) = d_m`; for the sequence `d` the inequalities
  `d_{m+1} > d_m`, `d_m ≥ 4 (5/4)^m` (real power, `d_m ≥ 4` as well) and
  `d_m → ∞`; and `V_k (g_i) = 1^k` as `itinerary ... = fun _ => 1`.
* Part (c) is read through the three sentences it unpacks. The member S*
  of part (a) (constants (10, 1, 12)) satisfies L32's statistics `Stats`
  (Terras bound, density 1 of finite stopping time, density 0 of the
  Korec set: L33's `Stats`) and has a divergent point (`Divergent`:
  `s (T^[m] x) → ∞`). "Every statement derivable from Ax1-Ax3" is a
  statement `Q` holding at every member of A (`Q : ∀ X : Type,
  ParitySystem X → Prop` with `∀ X S, Q X S`); it holds at the member S*,
  which has a divergent point. "No argument valid across all of A proves
  'no divergent orbits'" is the negation of "every member has no
  divergent point"; the closing clause ("must consume input that genuine
  T has and S* lacks") is the content of these three conjuncts and is not
  a separate formal assertion.
* Part (d). A finite word `u ∈ {0,1}^p` is `u : Fin p → Fin 2`, its number
  of ones is `ones u`, and "3^a > 2^p" is `Expanding u`. Its letters are
  read cyclically by `letter u t` (`u (t mod p)`, with value `0` when
  `p = 0`, a case excluded by `Expanding`). The multiplier is `mult`
  (3/2 on `1`, 1/2 on `0`), `rayE u` is `e_t` (`e_0 = 4`,
  `e_{t+1} = ⌈m_t e_t⌉₊` in `ℚ`) and the ghost parities follow `u`
  cyclically: `par t = letter u t` (the letter that drives the step out of
  `g_t`; the card leaves the ghost parity implicit). `ratio u` is
  `3^a 2^(-p)` and `ghostCount e N` is `#{t : e_t ≤ N}`.
* "Divergent" is `e_t → ∞`. "At most O_u(log N) points of size ≤ N with
  constant of order p / log(3^a 2^(-p))" is rendered twice: as the
  explicit bound `ghostCount ≤ p log(2^(p-a) N) / log(ratio) + p` for
  every `N ≥ 1` (the displayed bound of the proof, whose leading constant
  is `p / log(ratio)`), and as the existence of `K` with
  `ghostCount ≤ K log N` for all `N ≥ 2`.
* "Unbounded as 3^a 2^(-p) -> 1+" is two clauses: for every `M` there is
  `ε > 0` such that every expanding word with `ratio < 1 + ε` has
  `p / log(ratio) > M`, and expanding words with `ratio < 1 + ε` exist
  for every `ε > 0`. "No constants uniform in u are possible" is: for
  every triple of real constants, some expanding word `u` admits no member
  of A with the ray of `u` adjoined and constants `C0, C1, C2` bounded by
  that triple (the constant fields of a member are read as upper bounds).
* "Adjoining it to the genuine map yields a member of A with u-dependent
  constants" is the existence, for every expanding `u`, of a member with
  the data `adjT`, `adjS (rayE u)`, `adjPi (letter u)` and `C1 = 1`
  (`C0` and `C2` are existential). The instance `u = (1, 1, 0)` is
  `![1, 1, 0] : Fin 3 → Fin 2` and is stated as a member with constants
  `(60, 1, 60)`.
-/
import Mathlib
import Collatz.Core
import Collatz.G2Divergence.L32_ClassAStatistics.Statement
import Collatz.G2Divergence.L33_TminusCycleExclusionKill.Statement

namespace Collatz.L34

open Collatz.L32 Collatz.L33 Filter

/-- The genuine shortcut map `T` on `Z_{>=1}`. -/
def shortcut (x : ↥pointSet) : ↥pointSet :=
  ⟨collatzT x, by
    have h : 1 ≤ (x : ℕ) := x.2
    show 1 ≤ collatzT x
    unfold collatzT
    split_ifs <;> omega⟩

/-- The point set `X = Z_{>=1} ⊔ G`: `inl n` is the integer `n`, `inr i`
is the ghost `g_i`. -/
abbrev PointSpace : Type := ↥pointSet ⊕ ℕ

/-- The map `T`: the shortcut map on `Z_{>=1}`, `g_i ↦ g_{i+1}` on `G`. -/
def adjT : PointSpace → PointSpace
  | Sum.inl n => Sum.inl (shortcut n)
  | Sum.inr i => Sum.inr (i + 1)

/-- The size `s`: the identity on `Z_{>=1}`, `g_i ↦ size i` on `G`. -/
def adjS (size : ℕ → ℕ) : PointSpace → ℕ
  | Sum.inl n => n
  | Sum.inr i => size i

/-- The parity `pi`: `n mod 2` on `Z_{>=1}`, `g_i ↦ par i` on `G`. -/
def adjPi (par : ℕ → Fin 2) : PointSpace → Fin 2
  | Sum.inl n => ⟨(n : ℕ) % 2, Nat.mod_lt _ (by norm_num)⟩
  | Sum.inr i => par i

/-- `#{t : size t ≤ N}`, the number of ghost points of size at most `N`. -/
noncomputable def ghostCount (size : ℕ → ℕ) (N : ℕ) : ℕ :=
  {t : ℕ | size t ≤ N}.ncard

/-- `S` is the parity system with the ray `(size, par)` adjoined to the
genuine map. -/
def IsAdjoined (S : ParitySystem PointSpace) (size : ℕ → ℕ)
    (par : ℕ → Fin 2) : Prop :=
  S.T = adjT ∧ S.s = adjS size ∧ S.pi = adjPi par

/-- The ghost sizes `d_0 = 4`, `d_{i+1} = ⌈3 d_i / 2⌉`. -/
noncomputable def dSeq : ℕ → ℕ
  | 0 => 4
  | i + 1 => ⌈(3 * (dSeq i : ℚ)) / 2⌉₊

/-- The point `x` is divergent: `s (T^m x) → ∞`. -/
def Divergent {X : Type} (S : ParitySystem X) (x : X) : Prop :=
  Tendsto (fun m : ℕ => S.s (S.T^[m] x)) atTop atTop

/-- The letter of the word `u` read cyclically at time `t`. -/
def letter {p : ℕ} (u : Fin p → Fin 2) (t : ℕ) : Fin 2 :=
  if h : 0 < p then u ⟨t % p, Nat.mod_lt t h⟩ else 0

/-- The multiplier `m`: `3/2` on a one, `1/2` on a zero. -/
def mult (b : Fin 2) : ℚ := if b = 1 then 3 / 2 else 1 / 2

/-- The `u`-driven ghost sizes `e_0 = 4`, `e_{t+1} = ⌈m_t e_t⌉`. -/
noncomputable def rayE {p : ℕ} (u : Fin p → Fin 2) : ℕ → ℕ
  | 0 => 4
  | t + 1 => ⌈mult (letter u t) * (rayE u t : ℚ)⌉₊

/-- The number `a` of ones of `u`. -/
def ones {p : ℕ} (u : Fin p → Fin 2) : ℕ :=
  (Finset.univ.filter (fun i => u i = 1)).card

/-- The word `u` is expanding: `3^a > 2^p`. -/
def Expanding {p : ℕ} (u : Fin p → Fin 2) : Prop :=
  2 ^ p < 3 ^ ones u

/-- The expansion ratio `3^a 2^(-p)`. -/
noncomputable def ratio {p : ℕ} (u : Fin p → Fin 2) : ℝ :=
  (3 : ℝ) ^ ones u * (2⁻¹ : ℝ) ^ p

/-- The statement of claim L34: (a) membership of S*, (b) divergence of
the ghost ray with constant itinerary, (c) the no-go, (d) the
u-dependent robustness. -/
def statement : Prop :=
  (∃ S : ParitySystem PointSpace, IsAdjoined S dSeq (fun _ => 1) ∧
    S.C0 = 10 ∧ S.C1 = 1 ∧ S.C2 = 12) ∧
  ((∀ m : ℕ, dSeq m < dSeq (m + 1) ∧ 4 ≤ dSeq m ∧
      4 * (5 / 4 : ℝ) ^ m ≤ dSeq m) ∧
    Tendsto dSeq atTop atTop ∧
    (∀ m : ℕ, adjS dSeq (adjT^[m] (Sum.inr 0)) = dSeq m) ∧
    (∀ i : ℕ,
      StrictMono (fun m : ℕ => adjS dSeq (adjT^[m] (Sum.inr i))) ∧
      Tendsto (fun m : ℕ => adjS dSeq (adjT^[m] (Sum.inr i))) atTop atTop) ∧
    (∀ i k : ℕ, itinerary adjT (adjPi (fun _ => 1)) k (Sum.inr i) =
      fun _ => 1)) ∧
  ((∃ S : ParitySystem PointSpace, IsAdjoined S dSeq (fun _ => 1) ∧
      S.C0 = 10 ∧ S.C1 = 1 ∧ S.C2 = 12 ∧ Stats S ∧ ∃ x, Divergent S x) ∧
    (∀ Q : (∀ X : Type, ParitySystem X → Prop), (∀ X S, Q X S) →
      ∃ S : ParitySystem PointSpace, IsAdjoined S dSeq (fun _ => 1) ∧
        S.C0 = 10 ∧ S.C1 = 1 ∧ S.C2 = 12 ∧ Q PointSpace S ∧
        ∃ x, Divergent S x) ∧
    ¬ ∀ (X : Type) (S : ParitySystem X), ∀ x, ¬ Divergent S x) ∧
  ((∀ (p : ℕ) (u : Fin p → Fin 2), Expanding u →
      Tendsto (rayE u) atTop atTop ∧
      (∀ N : ℕ, 1 ≤ N →
        (ghostCount (rayE u) N : ℝ) ≤
          p * Real.log (2 ^ (p - ones u) * N) / Real.log (ratio u) + p) ∧
      (∃ K : ℝ, ∀ N : ℕ, 2 ≤ N →
        (ghostCount (rayE u) N : ℝ) ≤ K * Real.log N) ∧
      ∃ S : ParitySystem PointSpace,
        IsAdjoined S (rayE u) (letter u) ∧ S.C1 = 1) ∧
    (∀ M : ℝ, ∃ ε : ℝ, 0 < ε ∧ ∀ (p : ℕ) (u : Fin p → Fin 2), Expanding u →
      ratio u < 1 + ε → M < p / Real.log (ratio u)) ∧
    (∀ ε : ℝ, 0 < ε → ∃ (p : ℕ) (u : Fin p → Fin 2),
      Expanding u ∧ ratio u < 1 + ε) ∧
    (∀ C0 C1 C2 : ℝ, ∃ (p : ℕ) (u : Fin p → Fin 2), Expanding u ∧
      ¬ ∃ S : ParitySystem PointSpace, IsAdjoined S (rayE u) (letter u) ∧
        S.C0 ≤ C0 ∧ S.C1 ≤ C1 ∧ S.C2 ≤ C2) ∧
    ∃ S : ParitySystem PointSpace,
      IsAdjoined S (rayE (![1, 1, 0] : Fin 3 → Fin 2))
        (letter (![1, 1, 0] : Fin 3 → Fin 2)) ∧
      S.C0 = 60 ∧ S.C1 = 1 ∧ S.C2 = 60)

end Collatz.L34
