/-
Collatz/G2Divergence/L1012_ShallowPdGapDepthEquivalence/Statement.lean --
the statement of claim L1012 (bounded shallow-pd gaps and bounded depth).

Wiki claim: wiki/theory/g2_divergence/L1012_shallow_pd_gap_depth_equivalence.
Statement field: Let (d_t)_(t>=0) be nonnegative finite integers, and call t pd
when 3d_(t+s)-2s<=3d_t for all s>=0. Suppose a cofinal increasing sequence
of pd times has depths at most V and successive gaps at most L,
eventually. Then d_t<=V+2(L-1)/3 eventually. Conversely, if d_t<=B
for all sufficiently large t, pd times are cofinal, eventually have
depth at most B, and their successive gaps are at most floor(3B/2)+1.
Thus existence of an eventual bounded-gap shallow-pd induction is
equivalent to eventual global bounded depth, allowing its depth
ceiling to change. For an actual shortcut-Collatz depth sequence,
if successive anchors a<b of depths at most V enclose a position u
of depth D>V, then b-a>=5(D-V)/2.

Rendering notes:

* The depth sequence is `d : ℕ → ℕ` (nonnegative finite integers), and
  "t is pd" (`IsPd`) is `3 d_(t+s) - 2s ≤ 3 d_t` for every `s : ℕ`,
  read in ℤ. The ceilings `V`, `L` and `B` are natural numbers.
* "A cofinal increasing sequence of pd times has depths at most V and
  successive gaps at most L, eventually" (`IsShallowPdInduction`) is a
  strictly increasing `a : ℕ → ℕ` (strict monotonicity makes it
  cofinal) with every `a k` pd, and some `K` with `d (a k) ≤ V` and
  `a (k+1) - a k ≤ L` for all `k ≥ K`; "eventually" governs the depth
  and gap bounds. This is also the "eventual bounded-gap shallow-pd
  induction" of the equivalence, with `V` and `L` existentially chosen.
* "d_t ≤ V + 2(L-1)/3 eventually" is read in ℚ: some `T` with the bound
  for every `t ≥ T`.
* In the converse, "eventually" governs both the depth and the gap
  clause: some onset `T` after which every pd time has depth at most
  `B`, and some onset `T` such that consecutive pd times `t < t'` (both
  pd, no pd time strictly between) with `t ≥ T` satisfy
  `t' - t ≤ floor(3B/2) + 1`, the floor being ℕ division. "Pd times are
  cofinal" is: every `N` has a pd time `t ≥ N`.
* "Eventual global bounded depth, allowing its depth ceiling to change"
  is: some `B` with `d_t ≤ B` for all sufficiently large `t`; the
  equivalence quantifies over every depth sequence `d`.
* "An actual shortcut-Collatz depth sequence" is
  `d_t = v_2(T^t(n) + 1)` (`depthSeq n`) for the shortcut map
  `collatzT` started at any natural `n` (the `n = 0` orbit is included;
  it changes nothing). "Anchors a < b of depths at most V" are pd times
  `a`, `b` with `d_a, d_b ≤ V`; "enclose a position u" is `a < u < b`,
  and "of depth D > V" is `d_u = D` with `V < D`. The word
  "successive" is not imposed: the bound holds for any two such
  anchors, which includes successive ones. The conclusion
  `b - a ≥ 5(D-V)/2` is read in ℚ.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L1012

/-- "t is pd" for the depth sequence `d`: `3 d_(t+s) - 2s ≤ 3 d_t` for
every `s ≥ 0`, read in ℤ. -/
def IsPd (d : ℕ → ℕ) (t : ℕ) : Prop :=
  ∀ s : ℕ, 3 * (d (t + s) : ℤ) - 2 * s ≤ 3 * d t

/-- An eventual bounded-gap shallow-pd induction: a cofinal (strictly
increasing) sequence `a` of pd times whose depths are at most `V` and
whose successive gaps are at most `L`, eventually. -/
def IsShallowPdInduction (d : ℕ → ℕ) (V L : ℕ) (a : ℕ → ℕ) : Prop :=
  StrictMono a ∧ (∀ k, IsPd d (a k)) ∧
    ∃ K : ℕ, ∀ k, K ≤ k → d (a k) ≤ V ∧ a (k + 1) - a k ≤ L

/-- "d_t ≤ B for all sufficiently large t". -/
def EventuallyAtMost (d : ℕ → ℕ) (B : ℕ) : Prop :=
  ∃ T : ℕ, ∀ t, T ≤ t → d t ≤ B

/-- The actual shortcut-Collatz depth sequence `d_t = v_2(T^t(n) + 1)`. -/
def depthSeq (n : ℕ) (t : ℕ) : ℕ :=
  padicValNat 2 (collatzT^[t] n + 1)

/-- "Suppose a cofinal increasing sequence of pd times has depths at
most V and successive gaps at most L, eventually. Then
d_t ≤ V + 2(L-1)/3 eventually." -/
def gapDepthBound : Prop :=
  ∀ (d : ℕ → ℕ) (V L : ℕ) (a : ℕ → ℕ), IsShallowPdInduction d V L a →
    ∃ T : ℕ, ∀ t, T ≤ t → (d t : ℚ) ≤ V + 2 * ((L : ℚ) - 1) / 3

/-- "Conversely, if d_t ≤ B for all sufficiently large t, pd times are
cofinal, eventually have depth at most B, and their successive gaps are
at most floor(3B/2)+1." -/
def boundedDepthPd : Prop :=
  ∀ (d : ℕ → ℕ) (B : ℕ), EventuallyAtMost d B →
    (∀ N : ℕ, ∃ t, N ≤ t ∧ IsPd d t) ∧
    (∃ T : ℕ, ∀ t, T ≤ t → IsPd d t → d t ≤ B) ∧
    (∃ T : ℕ, ∀ t t', T ≤ t → t < t' → IsPd d t → IsPd d t' →
      (∀ c, t < c → c < t' → ¬ IsPd d c) → t' - t ≤ 3 * B / 2 + 1)

/-- "Thus existence of an eventual bounded-gap shallow-pd induction is
equivalent to eventual global bounded depth, allowing its depth ceiling
to change." -/
def inductionIffBounded : Prop :=
  ∀ d : ℕ → ℕ,
    (∃ (V L : ℕ) (a : ℕ → ℕ), IsShallowPdInduction d V L a) ↔
      ∃ B : ℕ, EventuallyAtMost d B

/-- "For an actual shortcut-Collatz depth sequence, if successive
anchors a < b of depths at most V enclose a position u of depth D > V,
then b - a ≥ 5(D-V)/2." -/
def deepExcursionReturn : Prop :=
  ∀ n V a b u D : ℕ, a < u → u < b →
    IsPd (depthSeq n) a → depthSeq n a ≤ V →
    IsPd (depthSeq n) b → depthSeq n b ≤ V →
    depthSeq n u = D → V < D →
    (5 : ℚ) * ((D : ℚ) - V) / 2 ≤ (b : ℚ) - a

/-- The full claim: the gap-to-depth bound, its converse, the resulting
equivalence, and the deep-excursion return bound. -/
def statement : Prop :=
  gapDepthBound ∧ boundedDepthPd ∧ inductionIffBounded ∧ deepExcursionReturn

end Collatz.L1012
