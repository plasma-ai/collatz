/-
Collatz/G2Divergence/L4367_CleanPdBankExtraction/Statement.lean -- the
statement of claim L4367 (clean banks and long descents at original pd times).

Wiki claim: wiki/theory/g2_divergence/L4367_clean_pd_bank_extraction.
Statement field: For a positive shortcut Collatz orbit put d_t=v_2(x_t+1) and B_t=3d_t-2t,
and call t pd if B_t is a suffix maximum. Consecutive pd times t<u satisfy
0<=B_t-B_u<=5, strictly below 5 when u>t+1. Consequently consecutive
pd times p_0<...<p_k satisfy 2(p_k-p_0)<=5k+3(d_(p_k)-d_(p_0)).
Assume H2: pd depths at most a fixed V recur cofinally. If also the
ordinary total deposit c_infinity is finite, for every m>=1 there are
arbitrarily late 2m+2 original pd starts in a span at most 5m+4, clean
through shift m for the L4361 ideal shadow. Put R=(z_0+c_infinity)/(1+c_infinity)
and B_R=1+#{k in Z:R<k<3R}. For L=ceil((5(B_R+2)(m+1)+3V)/2), every
sufficiently late pd time T of depth at most V has such a clean bank in
(T-L,T], with all starting depths at most V+L. No uniform onset is claimed.
If H2 holds and the pd depths are unbounded, then arbitrarily long
consecutive blocks of original pd times occur cofinally, without the
finite-deposit hypothesis. Under finite deposits these blocks can be
chosen clean; for each fixed order they realize every aligned phase column.
If the pd depths are bounded, all original depths are bounded.

Rendering notes:

* The orbit and the deposit data are L4361's: `x_t = L4361.orbit x0 t`
  (the shortcut map `collatzT` iterated from `x0 ≥ 1`), `z_t = x_t + 1`,
  `c_t = L4361.c x0 t`, and "the ordinary total deposit c_infinity is
  finite" is `Tendsto (L4361.c x0) atTop (𝓝 cInf)` for a real `cInf`.
  The depth `d_t = v_2(x_t + 1)` is `padicValNat 2 (z_t)` (`dep`), and
  the score `B_t = 3 d_t - 2 t` is an integer (`score`).
* "t is pd" (`IsPd`) is `B_t ≥ B_u` for every `u ≥ t`. "Consecutive pd
  times t < u" (`ConsecPd`) are pd times with no pd time strictly
  between them; a chain `p_0 < ... < p_k` of consecutive pd times is a
  map `p : ℕ → ℕ` with `ConsecPd (p i) (p (i+1))` for `i < k`, and the
  telescoped inequality is read in ℤ.
* H2 with the constant `V` (`H2 x0 V`) is: for every `N` there is a pd
  time `t ≥ N` with `d_t ≤ V`; the H2 clauses quantify over every
  natural `V` for which H2 holds.
* "Clean through shift m for the L4361 ideal shadow" (`CleanThrough`)
  is that none of `t, t+1, ..., t+m` lies in L4361's event set, the
  times where `(O'_t, u_t) ≠ (Obar_t, ubar_t)` (`IsEvent`).
* A bank of "2m+2 original pd starts" is a `Finset ℕ` of pd times of
  cardinality `2m+2`; "arbitrarily late" is: every start is `≥ N`, for
  every `N`; "in a span at most 5m+4" is `t' ≤ t + (5m+4)` for any two
  starts.
* "Such a clean bank in (T-L,T]" is `2m+2` pd starts `t` with
  `T - L < t ≤ T` (written `T < t + L`), each clean through shift `m`,
  with `d_t ≤ V + L`; the span bound `5m+4` of the unanchored bank is
  not part of "such" here, as the proof states ("the unanchored better
  span 5m+4 still applies when no anchoring is requested"). "Every
  sufficiently late pd time" is: for each `m ≥ 1` some onset `T0`
  works for every pd `T ≥ T0` with `d_T ≤ V`; the onset may depend on
  `m` (no uniform onset).
* `B_R = 1 + #{k ∈ ℤ : R < k < 3R}` uses `Set.ncard` (`BR`), with
  `R = L4361.R x0 cInf`, and `L = ceil((5(B_R+2)(m+1)+3V)/2)` is the
  natural ceiling of a real quotient (`anchorL`).
* "The pd depths are unbounded" is: for every `D` some pd time has
  depth `≥ D`; "bounded" is: some `D` bounds the depth of every pd
  time. "Arbitrarily long consecutive blocks of original pd times occur
  cofinally" is: for all `N, W` there is `a ≥ N` with `a, a+1, ...,
  a+W-1` all pd. A clean block is moreover free of events at each of
  its positions.
* "Aligned phase column" of order `m` is L4368's: `K_s = ceil(s rho)`,
  `H_s = 3^K_s / 2^s`, and for `1 ≤ x < 3`, `N_s(x) = floor(R H_s x)`
  if `H_s x < 3`, otherwise `3 floor(R H_s x / 3)` (`phaseRow`). The
  actual aligned row value of start `t` at shift `s` is
  `3^(O'_t + K_s - O'_(t+s)) u_(t+s)` (`alignedQuot`): the quotient
  `u_(t+s)` lifted from its own clock `O'_(t+s)` to the ideal clock
  `O'_t + K_s`. "For each fixed order they realize every aligned phase
  column" is: for every order `m`, every phase point `1 ≤ x < 3`, and
  all `N, W`, there is a clean consecutive pd block of length
  `W' ≥ W` starting at some `a ≥ N` containing a start `t` with
  `t + m` inside the block whose aligned row values equal `N_s(x)` for
  every `s ≤ m`.
* "No uniform onset is claimed" adds nothing to `statement`.
-/
import Mathlib
import Collatz.G2Divergence.L4361_FiniteDepositShadowAlignment.Statement

namespace Collatz.L4367

open Filter Topology

/-- The depth `d_t = v_2(x_t + 1)`. -/
def dep (x0 t : ℕ) : ℕ := padicValNat 2 (L4361.z x0 t)

/-- The score `B_t = 3 d_t - 2 t`. -/
def score (x0 t : ℕ) : ℤ := 3 * (dep x0 t : ℤ) - 2 * (t : ℤ)

/-- `t` is pd: `B_t` is a suffix maximum. -/
def IsPd (x0 t : ℕ) : Prop := ∀ u : ℕ, t ≤ u → score x0 u ≤ score x0 t

/-- `t < u` are consecutive pd times. -/
def ConsecPd (x0 t u : ℕ) : Prop :=
  t < u ∧ IsPd x0 t ∧ IsPd x0 u ∧ ∀ v : ℕ, t < v → v < u → ¬ IsPd x0 v

/-- H2: pd depths at most `V` recur cofinally. -/
def H2 (x0 V : ℕ) : Prop := ∀ N : ℕ, ∃ t : ℕ, N ≤ t ∧ IsPd x0 t ∧ dep x0 t ≤ V

/-- `t` is an event of L4361's ideal shadow: `(O'_t, u_t) ≠ (Obar_t, ubar_t)`. -/
def IsEvent (x0 : ℕ) (cInf : ℝ) (t : ℕ) : Prop :=
  L4361.O' x0 t ≠ L4361.Obar cInf t ∨ L4361.u x0 t ≠ (L4361.ubar x0 cInf t : ℝ)

/-- `t` is clean through shift `m`: none of `t, ..., t+m` is an event. -/
def CleanThrough (x0 : ℕ) (cInf : ℝ) (m t : ℕ) : Prop :=
  ∀ s : ℕ, s ≤ m → ¬ IsEvent x0 cInf (t + s)

/-- `B_R = 1 + #{k ∈ ℤ : R < k < 3R}`. -/
noncomputable def BR (x0 : ℕ) (cInf : ℝ) : ℕ :=
  1 + {k : ℤ | L4361.R x0 cInf < k ∧ (k : ℝ) < 3 * L4361.R x0 cInf}.ncard

/-- `L = ceil((5(B_R+2)(m+1)+3V)/2)`. -/
noncomputable def anchorL (x0 : ℕ) (cInf : ℝ) (V m : ℕ) : ℕ :=
  ⌈((5 * (BR x0 cInf + 2) * (m + 1) + 3 * V : ℕ) : ℝ) / 2⌉₊

/-- `K_s = ceil(s rho)`. -/
noncomputable def Kc (s : ℕ) : ℤ := ⌈(s : ℝ) * L4361.rho⌉

/-- `H_s = 3^K_s / 2^s`. -/
noncomputable def Hs (s : ℕ) : ℝ := (3 : ℝ) ^ Kc s / 2 ^ s

/-- L4368's aligned row `N_s(x)` at the phase point `x`. -/
noncomputable def phaseRow (R : ℝ) (s : ℕ) (x : ℝ) : ℤ :=
  if Hs s * x < 3 then ⌊R * Hs s * x⌋ else 3 * ⌊R * Hs s * x / 3⌋

/-- The actual aligned row value `3^(O'_t + K_s - O'_(t+s)) u_(t+s)` of start `t`. -/
noncomputable def alignedQuot (x0 t s : ℕ) : ℝ :=
  (3 : ℝ) ^ (L4361.O' x0 t + Kc s - L4361.O' x0 (t + s)) * L4361.u x0 (t + s)

/-- The full claim: the score drop of consecutive pd times and its
telescoped form; under H2 and finite deposits, the unanchored and the
anchored clean banks; under H2 with unbounded pd depths, long
consecutive pd blocks, clean ones and phase-column realization under
finite deposits; and bounded pd depths bound all depths. -/
def statement : Prop :=
  ∀ x0 : ℕ, 1 ≤ x0 →
    (∀ t u : ℕ, ConsecPd x0 t u →
      0 ≤ score x0 t - score x0 u ∧ score x0 t - score x0 u ≤ 5 ∧
      (t + 1 < u → score x0 t - score x0 u < 5)) ∧
    (∀ (k : ℕ) (p : ℕ → ℕ), (∀ i < k, ConsecPd x0 (p i) (p (i + 1))) →
      2 * ((p k : ℤ) - p 0) ≤ 5 * k + 3 * ((dep x0 (p k) : ℤ) - dep x0 (p 0))) ∧
    (∀ V : ℕ, H2 x0 V → ∀ cInf : ℝ, Tendsto (L4361.c x0) atTop (𝓝 cInf) →
      (∀ m : ℕ, 1 ≤ m → ∀ N : ℕ, ∃ S : Finset ℕ, S.card = 2 * m + 2 ∧
        (∀ t ∈ S, N ≤ t ∧ IsPd x0 t ∧ CleanThrough x0 cInf m t) ∧
        ∀ t ∈ S, ∀ t' ∈ S, t' ≤ t + (5 * m + 4)) ∧
      (∀ m : ℕ, 1 ≤ m → ∃ T0 : ℕ, ∀ T : ℕ, T0 ≤ T → IsPd x0 T → dep x0 T ≤ V →
        ∃ S : Finset ℕ, S.card = 2 * m + 2 ∧
          ∀ t ∈ S, T < t + anchorL x0 cInf V m ∧ t ≤ T ∧ IsPd x0 t ∧
            CleanThrough x0 cInf m t ∧ dep x0 t ≤ V + anchorL x0 cInf V m)) ∧
    (∀ V : ℕ, H2 x0 V → (∀ D : ℕ, ∃ t : ℕ, IsPd x0 t ∧ D ≤ dep x0 t) →
      (∀ N W : ℕ, ∃ a : ℕ, N ≤ a ∧ ∀ i < W, IsPd x0 (a + i)) ∧
      ∀ cInf : ℝ, Tendsto (L4361.c x0) atTop (𝓝 cInf) →
        (∀ N W : ℕ, ∃ a : ℕ, N ≤ a ∧ ∀ i < W, IsPd x0 (a + i) ∧ ¬ IsEvent x0 cInf (a + i)) ∧
        ∀ (m : ℕ) (x : ℝ), 1 ≤ x → x < 3 → ∀ N W : ℕ, ∃ a W' : ℕ, N ≤ a ∧ W ≤ W' ∧
          (∀ i < W', IsPd x0 (a + i) ∧ ¬ IsEvent x0 cInf (a + i)) ∧
          ∃ t : ℕ, a ≤ t ∧ t + m < a + W' ∧
            ∀ s : ℕ, s ≤ m → alignedQuot x0 t s = (phaseRow (L4361.R x0 cInf) s x : ℝ)) ∧
    ((∃ D : ℕ, ∀ t : ℕ, IsPd x0 t → dep x0 t ≤ D) → ∃ D : ℕ, ∀ t : ℕ, dep x0 t ≤ D)

end Collatz.L4367
