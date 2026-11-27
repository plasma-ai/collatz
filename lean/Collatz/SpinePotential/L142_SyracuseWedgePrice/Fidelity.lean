/-
Collatz/SpinePotential/L142_SyracuseWedgePrice/Fidelity.lean --
statement-fidelity suite for claim L142 (Syracuse wedge price + 5x+1
reversal).

Wiki statement (wiki/theory/spine_potential/L142_syracuse_wedge_price),
clauses (i)-(iv). The definition pins fix the span and episode-ledger
vocabulary against an independent transcription of the prose and
bridge `IsSpan 3 1` windows to the frozen core's `syracuse` orbits
(map-column fidelity); the ℤ narrowing bridge identifies the ℕ span
identity as an instance of the ℤ-typed part, pins the ℤ v-pinning
(oddness forces nonzeroness, hence exact 2-adic valuations) and the
page's positivity fence (a negative span violating the (ii) display,
so ℕ-positivity is load-bearing for (ii)/(iii)); the restatement pins
transcribe each prose clause and land it on its NAMED statement part;
consequence probes run the theorems on genuine orbit windows,
including a genuinely L112-booked episode on the 27-window;
non-vacuity witnesses inhabit every hypothesis bundle, including the
page's Remark 1 (why off-base is necessary).
-/
import Collatz.SpinePotential.L142_SyracuseWedgePrice.Proof
import Collatz.SpinePotential.L25_ReachingOneEquivalence.Proof
import Mathlib.Algebra.Ring.Int.Parity

namespace Collatz.L142

/-! ### Definition pins: the span vocabulary is the prose's -/

/-- `IsSpan` unfolds to exactly the prose block data: all values odd
plus the block equations. -/
private theorem pin_1 (a b : ℕ) {p : ℕ} (x : Fin (p + 1) → ℕ) (v : Fin p → ℕ) :
    IsSpan a b x v ↔
      ((∀ i, Odd (x i)) ∧
        ∀ j : Fin p, 2 ^ v j * x j.succ = a * x j.castSucc + b) :=
  Iff.rfl

/-- `spanHalvings` is the prose total `e = v_0 + … + v_{p-1}`. -/
private theorem pin_2 {p : ℕ} (v : Fin p → ℕ) : spanHalvings v = ∑ j : Fin p, v j :=
  rfl

/-- `OffBase` is the prose "x_j ≥ 3 for all j < p" (last exempt). -/
private theorem pin_3 {p : ℕ} (x : Fin (p + 1) → ℕ) :
    OffBase x ↔ ∀ j : Fin (p + 1), (j : ℕ) < p → 3 ≤ x j :=
  Iff.rfl

/-- `NonDescending` is the prose "x_p ≥ x_0". -/
private theorem pin_4 {p : ℕ} (x : Fin (p + 1) → ℕ) :
    NonDescending x ↔ x 0 ≤ x (Fin.last p) :=
  Iff.rfl

/-- `IsSpanZ` unfolds to exactly the same block data as `IsSpan`,
with the pair and the values at ℤ type. -/
private theorem pin_5 (a b : ℤ) {p : ℕ} (x : Fin (p + 1) → ℤ) (v : Fin p → ℕ) :
    IsSpanZ a b x v ↔
      ((∀ i, Odd (x i)) ∧
        ∀ j : Fin p, 2 ^ v j * x j.succ = a * x j.castSucc + b) :=
  Iff.rfl

/-- `episodeConsumed` sums exactly the episode's own blocks `[lo, hi)`
("consumed_i counts only halvings of the episode's own blocks"). -/
private theorem pin_6 {p : ℕ} (v : Fin p → ℕ) (lo hi : ℕ) :
    episodeConsumed v lo hi
      = ∑ j ∈ Finset.univ.filter
          (fun j : Fin p => lo ≤ (j : ℕ) ∧ (j : ℕ) < hi), v j :=
  rfl

/-- `IsCompletedEpisode` unfolds to exactly the L112 (iv) ledger row:
episode inside the span, entry depth d ≥ 2, and the exit dichotomy --
divergence exit (r = 0, consumed ≥ d) or tie exit (1 ≤ r ≤ H_max = 5,
consumed = d − r, ℕ-safe as d = consumed + r). -/
private theorem pin_7 {p : ℕ} (v : Fin p → ℕ) (lo hi d r : ℕ) :
    IsCompletedEpisode v lo hi d r ↔
      (lo ≤ hi ∧ hi ≤ p ∧ 2 ≤ d ∧
        ((r = 0 ∧ d ≤ episodeConsumed v lo hi) ∨
          (1 ≤ r ∧ r ≤ 5 ∧ d = episodeConsumed v lo hi + r))) :=
  Iff.rfl

/-- `BlockDisjoint` is the prose block-disjointness: the ranges
`[lo i, hi i)` are pairwise disjoint. -/
private theorem pin_8 {m : ℕ} (lo hi : Fin m → ℕ) :
    BlockDisjoint lo hi ↔
      ∀ i i' : Fin m, i ≠ i' → hi i ≤ lo i' ∨ hi i' ≤ lo i :=
  Iff.rfl

/-- The frozen core's `syracuse` IS the prose map
`Syr(x) = (3x + 1)/2^{v2(3x+1)}`, definitionally. -/
private theorem pin_9 (n : ℕ) :
    syracuse n = (3 * n + 1) / 2 ^ padicValNat 2 (3 * n + 1) :=
  rfl

/-- The prose (5, 1) block map `(5x + 1)/2^{v2(5x+1)}` is `oddPart`
of `5x + 1`, definitionally (no core decl needed). -/
private theorem pin_10 (n : ℕ) :
    oddPart (5 * n + 1) = (5 * n + 1) / 2 ^ padicValNat 2 (5 * n + 1) :=
  rfl

-- Evaluation helpers (`padicValNat` sits behind a well-founded
-- recursion, so odd-part evaluations are proved from lemmas rather
-- than by kernel reduction).
private theorem oddPart_two_pow_mul {v m : ℕ} (hm : Odd m) :
    oddPart (2 ^ v * m) = m := by
  have hm1 : m % 2 = 1 := Nat.odd_iff.mp hm
  have hm0 : m ≠ 0 := by omega
  have hval : padicValNat 2 (2 ^ v * m) = v := by
    rw [padicValNat.mul (pow_ne_zero v two_ne_zero) hm0,
      padicValNat.prime_pow, padicValNat.eq_zero_of_not_dvd (by omega),
      Nat.add_zero]
  show 2 ^ v * m / 2 ^ padicValNat 2 (2 ^ v * m) = m
  rw [hval, Nat.mul_div_cancel_left _ (by positivity)]

private theorem two_pow_padicValNat_mul_oddPart (m : ℕ) :
    2 ^ padicValNat 2 m * oddPart m = m :=
  Nat.mul_div_cancel' pow_padicValNat_dvd

/-- DEFINITION PIN (independent transcription of the span
convention): `IsSpan a b x v` holds iff all values are odd, every
`v_j` is the EXACT 2-adic valuation of `a·x_j + b`, and each value
recursion step is the prose map `x_{j+1} = (a·x_j + b)/2^{v_2}` --
so spans carry no slack halvings and ARE windows of the prose
block-map orbit. -/
theorem isSpan_iff_prose_blocks (a b : ℕ) {p : ℕ} (x : Fin (p + 1) → ℕ)
    (v : Fin p → ℕ) :
    IsSpan a b x v ↔
      ((∀ i, Odd (x i)) ∧
        (∀ j : Fin p, v j = padicValNat 2 (a * x j.castSucc + b)) ∧
        ∀ j : Fin p, x j.succ =
          (a * x j.castSucc + b) /
            2 ^ padicValNat 2 (a * x j.castSucc + b)) := by
  constructor
  · intro hs
    refine ⟨hs.odd, hs.halvings_eq_padicValNat, fun j => ?_⟩
    rw [← hs.halvings_eq_padicValNat j, ← hs.step j]
    exact (Nat.mul_div_cancel_left _ (pow_pos (by norm_num) (v j))).symm
  · rintro ⟨hodd, hv, hx⟩
    refine ⟨hodd, fun j => ?_⟩
    rw [hv j, hx j, Nat.mul_div_cancel' pow_padicValNat_dvd]

/-- Prose-side value recursion: along any `(a, b)` span the values
are the iterates of the prose block map `w ↦ oddPart (a·w + b)` from
the head -- the span data sits on the block-map orbit of `x 0`. -/
theorem span_orbit {a b p : ℕ} {x : Fin (p + 1) → ℕ} {v : Fin p → ℕ}
    (hs : IsSpan a b x v) :
    ∀ (i : ℕ) (hi : i < p + 1),
      x ⟨i, hi⟩ = (fun w => oddPart (a * w + b))^[i] (x 0) := by
  intro i
  induction i with
  | zero => intro hi; simp
  | succ n ih =>
      intro hi
      have hn : n < p := by omega
      have hstep : x (Fin.succ ⟨n, hn⟩) =
          oddPart (a * x (Fin.castSucc ⟨n, hn⟩) + b) := by
        calc x (Fin.succ ⟨n, hn⟩)
            = oddPart (2 ^ v ⟨n, hn⟩ * x (Fin.succ ⟨n, hn⟩)) :=
              (oddPart_two_pow_mul (hs.odd _)).symm
          _ = oddPart (a * x (Fin.castSucc ⟨n, hn⟩) + b) := by
              rw [hs.step ⟨n, hn⟩]
      have hsucc : x (⟨n + 1, hi⟩ : Fin (p + 1)) = x (Fin.succ ⟨n, hn⟩) := rfl
      have hcast : x (Fin.castSucc ⟨n, hn⟩) = x ⟨n, by omega⟩ := rfl
      rw [hsucc, hstep, hcast, ih (by omega), Function.iterate_succ_apply']

/-! ### The Syracuse bridge (map-column fidelity): `IsSpan 3 1`
windows ARE windows of the frozen core's `syracuse` orbits -/

/-- On `(3, 1)` spans every block step IS a step of the frozen core's
`syracuse` (odd-to-odd `3x+1` map): `x_{j+1} = Syr(x_j)`. With
`halvings_eq_padicValNat` this identifies `IsSpan 3 1` windows with
Syracuse-orbit windows -- the page's "span of a positive orbit". -/
theorem syracuse_step {p : ℕ} {x : Fin (p + 1) → ℕ} {v : Fin p → ℕ}
    (hs : IsSpan 3 1 x v) (j : Fin p) :
    x j.succ = syracuse (x j.castSucc) := by
  have h := hs.step j
  calc x j.succ
      = oddPart (2 ^ v j * x j.succ) :=
        (oddPart_two_pow_mul (hs.odd j.succ)).symm
    _ = oddPart (3 * x j.castSucc + 1) := by rw [h]
    _ = syracuse (x j.castSucc) := rfl

/-- Conversely, every window of a positive Syracuse orbit is an
`IsSpan 3 1` span (with the forced valuations): the span notion
captures exactly the page's "window of `p` consecutive Syracuse
blocks of a positive orbit". Windows not starting at the orbit head
are covered by instantiating `n` at any odd orbit value. -/
theorem syracuse_orbit_isSpan {n : ℕ} (hn : Odd n) (p : ℕ) :
    IsSpan 3 1 (fun i : Fin (p + 1) => syracuse^[(i : ℕ)] n)
      (fun j : Fin p => padicValNat 2 (3 * syracuse^[(j : ℕ)] n + 1)) := by
  constructor
  · intro i
    show Odd (syracuse^[(i : ℕ)] n)
    rcases Nat.eq_zero_or_pos (i : ℕ) with h0 | hpos
    · rw [h0]; simpa using hn
    · obtain ⟨k, hk⟩ : ∃ k, (i : ℕ) = k + 1 := ⟨(i : ℕ) - 1, by omega⟩
      rw [hk, Function.iterate_succ_apply']
      exact L25.syracuse_odd _
  · intro j
    show 2 ^ padicValNat 2 (3 * syracuse^[(j : ℕ)] n + 1)
          * syracuse^[((j.succ : Fin (p + 1)) : ℕ)] n
        = 3 * syracuse^[((j.castSucc : Fin (p + 1)) : ℕ)] n + 1
    have hcs : ((j.castSucc : Fin (p + 1)) : ℕ) = (j : ℕ) := rfl
    have hsc : ((j.succ : Fin (p + 1)) : ℕ) = (j : ℕ) + 1 := rfl
    rw [hcs, hsc, Function.iterate_succ_apply']
    exact two_pow_padicValNat_mul_oddPart _

/-- A genuine window of the true 3x+1 Syracuse orbit:
`27 → 41 → 31 → 47 → 71` with exact halvings `(1, 2, 1, 1)`
(`82 = 2·41`, `124 = 4·31`, `94 = 2·47`, `142 = 2·71`). -/
theorem span27_isSpan : IsSpan 3 1 ![27, 41, 31, 47, 71] ![1, 2, 1, 1] :=
  ⟨by decide, by decide⟩

/-- Concrete map pin: `syracuse 27 = 41` (through the span). -/
private theorem pin_11 : syracuse 27 = 41 := by
  have h := (span_orbit span27_isSpan 1 (by omega)).symm
  exact h

/-- Concrete orbit pin: `syracuse^[4] 27 = 71` -- the span values ARE
the core `syracuse` orbit of 27. -/
private theorem pin_12 : syracuse^[4] 27 = 71 := by
  have h := (span_orbit span27_isSpan 4 (by omega)).symm
  exact h

/-- Concrete halvings pin: `e = 5` on the 27-window. -/
private theorem pin_13 : spanHalvings (![1, 2, 1, 1] : Fin 4 → ℕ) = 5 := by decide

/-- Valuation pin: the span component `v_0 = 1` really is
`v2(3·27 + 1)` (via `halvings_eq_padicValNat`). -/
private theorem pin_14 : padicValNat 2 (3 * 27 + 1) = 1 := by
  have h := span27_isSpan.halvings_eq_padicValNat 0
  simpa using h.symm

/-! ### The ℤ narrowing bridge ((i) at ℤ type)

Over ℤ, span oddness no longer forces positivity -- but it DOES force
nonzeroness, which is exactly what exact v-pinning needs; and every ℕ
span is a ℤ span under coercion, making the ℕ part (i) an instance of
the ℤ part. The page's positivity fence (why (ii)/(iii) stay ℕ-typed)
is exhibited below. -/

/-- ℤ-oddness forces NONZERONESS of every span value (though not
positivity): the hypothesis the ℤ v-pinning rests on, placed by the
span data itself. -/
theorem isSpanZ_values_ne_zero {a b : ℤ} {p : ℕ} {x : Fin (p + 1) → ℤ}
    {v : Fin p → ℕ} (hs : IsSpanZ a b x v) (i : Fin (p + 1)) : x i ≠ 0 := by
  rcases hs.odd i with ⟨k, hk⟩
  omega

/-- Hence no block ever crosses zero: `a·x_j + b = 2^{v_j}·x_{j+1} ≠ 0`
along any ℤ span. -/
theorem isSpanZ_block_ne_zero {a b : ℤ} {p : ℕ} {x : Fin (p + 1) → ℤ}
    {v : Fin p → ℕ} (hs : IsSpanZ a b x v) (j : Fin p) :
    a * x j.castSucc + b ≠ 0 := by
  rw [← hs.step j]
  exact mul_ne_zero (pow_ne_zero _ (by norm_num))
    (isSpanZ_values_ne_zero hs j.succ)

/-- ℤ V-PINNING: oddness of `x_{j+1}` pins each `v j` as the EXACT
2-adic valuation of `a·x_j + b` over ℤ as well -- ℤ spans carry no
slack halvings. (`padicValInt 2` is the 2-adic valuation of a nonzero
integer; nonzeroness is supplied by `isSpanZ_block_ne_zero`.) -/
theorem isSpanZ_halvings_eq_padicValInt {a b : ℤ} {p : ℕ}
    {x : Fin (p + 1) → ℤ} {v : Fin p → ℕ} (hs : IsSpanZ a b x v)
    (j : Fin p) : v j = padicValInt 2 (a * x j.castSucc + b) := by
  rw [← hs.step j]
  show v j = padicValNat 2 (2 ^ v j * x j.succ).natAbs
  have hoddn : Odd (x j.succ).natAbs :=
    Int.natAbs_odd.mpr (hs.odd j.succ)
  have hnen : (x j.succ).natAbs ≠ 0 :=
    Int.natAbs_ne_zero.mpr (isSpanZ_values_ne_zero hs j.succ)
  have hnd : ¬ 2 ∣ (x j.succ).natAbs := by
    have := Nat.odd_iff.mp hoddn; omega
  rw [Int.natAbs_mul, Int.natAbs_pow]
  show v j = padicValNat 2 (2 ^ v j * (x j.succ).natAbs)
  rw [padicValNat.mul (pow_ne_zero _ (by norm_num)) hnen,
    padicValNat.prime_pow, padicValNat.eq_zero_of_not_dvd hnd, add_zero]

/-- NARROWING BRIDGE, span level: every ℕ span is a ℤ span under
coercion -- the positive-orbit spans of (ii)/(iii) all live inside the
ℤ vocabulary. -/
theorem isSpanZ_of_isSpan {a b p : ℕ} {x : Fin (p + 1) → ℕ}
    {v : Fin p → ℕ} (hs : IsSpan a b x v) :
    IsSpanZ (a : ℤ) (b : ℤ) (fun i => (x i : ℤ)) v := by
  refine ⟨fun i => ?_, fun j => ?_⟩
  · show Odd ((x i : ℤ))
    exact_mod_cast hs.odd i
  · show (2 : ℤ) ^ v j * (x j.succ : ℤ)
        = (a : ℤ) * (x j.castSucc : ℤ) + (b : ℤ)
    exact_mod_cast hs.step j

/-- NARROWING BRIDGE, part level: the ℕ part (i) is an instance of
the ℤ part -- `spanIdentity` follows from `spanIdentityZ` by
coercion, so the ℤ-typed rendering subsumes the positive form. -/
theorem spanIdentity_of_spanIdentityZ (h : spanIdentityZ) : spanIdentity := by
  intro a b p x v hs
  have hz := h a b p (fun i => (x i : ℤ)) v (isSpanZ_of_isSpan hs)
  exact_mod_cast hz

/-- The page's POSITIVITY FENCE, now expressible: the negative
`(3, 1)` span at head −3 (`3·(−3) + 1 = −8 = 2³·(−1)`), a genuine ℤ
span with `p = 1`, `e = 3`. -/
theorem negSpan_isSpanZ : IsSpanZ 3 1 ![(-3 : ℤ), -1] ![3] :=
  ⟨by decide, by decide⟩

/-- On the negative span the (ii) display FAILS (`4·3 + 1 > 7·1`):
the span definition's positivity is load-bearing, which is exactly
why (ii)/(iii) keep the ℕ-typed `IsSpan` while (i) generalizes. -/
private theorem pin_15 : ¬(4 * spanHalvings (![3] : Fin 1 → ℕ) + 1 ≤ 7 * 1) := by
  decide

/-- The `(3, −1)` block map is exercised by genuine ℤ-span data the ℕ
vocabulary cannot express: its nontrivial cycle `5 → 7 → 5`
(`3·5 − 1 = 14 = 2·7`, `3·7 − 1 = 20 = 4·5`). -/
theorem threeNegOneCycle_isSpanZ :
    IsSpanZ 3 (-1) ![(5 : ℤ), 7, 5] ![1, 2] :=
  ⟨by decide, by decide⟩

/-- CONSEQUENCE PROBE, ℤ identity on the `(3, −1)` cycle span:
`span_identity` itself yields the cleared identity there. -/
private theorem pin_16 :
    (2 : ℤ) ^ spanHalvings (![1, 2] : Fin 2 → ℕ)
        * (![(5 : ℤ), 7, 5]) (Fin.last 2)
        * ∏ j : Fin 2, (![(5 : ℤ), 7, 5]) j.castSucc
      = (![(5 : ℤ), 7, 5]) 0
        * ∏ j : Fin 2, (3 * (![(5 : ℤ), 7, 5]) j.castSucc + -1) :=
  threeNegOneCycle_isSpanZ.span_identity

/-- ℤ valuation pin: the `(3, −1)` cycle span's `v_0 = 1` really is
the exact 2-adic valuation `v₂(3·5 − 1) = v₂(14)` (via
`isSpanZ_halvings_eq_padicValInt`). -/
private theorem pin_17 : padicValInt 2 (3 * 5 + -1) = 1 := by
  have h := isSpanZ_halvings_eq_padicValInt threeNegOneCycle_isSpanZ 0
  simpa using h.symm

/-! ### Restatement pins

The prose clauses transcribed independently, each landing on its
named statement part (delivered by `claim`). The page bakes `p ≥ 1`
into the span convention; the parts carry it as an explicit
hypothesis ((i) is prose-faithful with it; the part also holds at
`p = 0`, a documented harmless widening). -/

-- The claim delivers each named part.
private theorem pin_18 : spanIdentity := claim.1
private theorem pin_19 : spanIdentityZ := claim.2.1
private theorem pin_20 : wedgeDeficit := claim.2.2.1
private theorem pin_21 : naturalRateDescends := claim.2.2.2.1
private theorem pin_22 : fiveGrowth := claim.2.2.2.2.1
private theorem pin_23 : fiveCeiling := claim.2.2.2.2.2.1
private theorem pin_24 : fiveOrbitWitness := claim.2.2.2.2.2.2.1
private theorem pin_25 : episodeBudgetComposition := claim.2.2.2.2.2.2.2

/-- RESTATEMENT PIN, page (i) (cleared span identity): over any span
of any `(a, b)` block map, exactly and in integers,
`2^e·x_p·Π_{j<p} x_j = x_0·Π_{j<p} (a·x_j + b)` -- with the halvings
total written out raw. -/
private theorem pin_26 (a b p : ℕ) (_hp : 1 ≤ p) (x : Fin (p + 1) → ℕ) (v : Fin p → ℕ)
    (hs : IsSpan a b x v) :
    2 ^ (∑ j : Fin p, v j) * x (Fin.last p) * ∏ j : Fin p, x j.castSucc
      = x 0 * ∏ j : Fin p, (a * x j.castSucc + b) :=
  hs.span_identity

/-- RESTATEMENT PIN, page (i) at the full "any (a, b) block map"
generality: the identity over ℤ pairs, with the halvings total
written out raw. -/
private theorem pin_27 (a b : ℤ) (p : ℕ) (_hp : 1 ≤ p) (x : Fin (p + 1) → ℤ)
    (v : Fin p → ℕ) (hs : IsSpanZ a b x v) :
    2 ^ (∑ j : Fin p, v j) * x (Fin.last p) * ∏ j : Fin p, x j.castSucc
      = x 0 * ∏ j : Fin p, (a * x j.castSucc + b) :=
  hs.span_identity

/-- RESTATEMENT PIN, the (ii) certificate as the prose spells it:
`10^4 = 10000 < 10368 = 3^4·2^7`. -/
private theorem pin_28 : (10 : ℕ) ^ 4 = 10000 ∧ (3 : ℕ) ^ 4 * 2 ^ 7 = 10368 ∧
    (10 : ℕ) ^ 4 < 3 ^ 4 * 2 ^ 7 :=
  ⟨by norm_num, by norm_num, cert_wedge⟩

/-- RESTATEMENT PIN, the (iii) certificate as the prose spells it:
`16^2 = 256 < 288 = 3^2·2^5`. -/
private theorem pin_29 : (16 : ℕ) ^ 2 = 256 ∧ (3 : ℕ) ^ 2 * 2 ^ 5 = 288 ∧
    (16 : ℕ) ^ 2 < 3 ^ 2 * 2 ^ 5 :=
  ⟨by norm_num, by norm_num, cert_five⟩

/-- RESTATEMENT PIN, row headline + page (ii), transcribed directly
on the frozen core's Syracuse orbits (no span vocabulary): on 3x+1,
every non-descending window of `p ≥ 1` odd steps avoiding the base
value 1 (all window values except the last are ≥ 3) has total
halvings `4e ≤ 7p − 1`, with `e` the sum of the exact 2-adic
valuations `v2(3·x_j + 1)`. -/
private theorem pin_30 (n : ℕ) (hn : Odd n) (p : ℕ) (hp : 1 ≤ p)
    (hoff : ∀ j : ℕ, j < p → 3 ≤ syracuse^[j] n)
    (hnd : n ≤ syracuse^[p] n) :
    4 * (∑ j : Fin p, padicValNat 2 (3 * syracuse^[(j : ℕ)] n + 1))
      ≤ 7 * p - 1 := by
  have hs := syracuse_orbit_isSpan hn p
  have hoff' : OffBase (fun i : Fin (p + 1) => syracuse^[(i : ℕ)] n) :=
    fun j hj => hoff (j : ℕ) hj
  have hnd' : NonDescending (fun i : Fin (p + 1) => syracuse^[(i : ℕ)] n) := by
    unfold NonDescending
    simpa using hnd
  have h := hs.wedge_deficit_sub hp hoff' hnd'
  simpa [spanHalvings] using h

/-- RESTATEMENT PIN, page (ii) deficit display: the halving deficit
below the 2-bit line is at least a quarter bit per odd step,
`2p − e ≥ (p + 1)/4` (ℕ-division transcription; equivalent to the
exact form `p + 1 ≤ 4·(2p − e)` of `deficit_quarter_bit`). -/
private theorem pin_31 (p : ℕ) (hp : 1 ≤ p) (x : Fin (p + 1) → ℕ) (v : Fin p → ℕ)
    (hs : IsSpan 3 1 x v) (hoff : OffBase x) (hnd : NonDescending x) :
    (p + 1) / 4 ≤ 2 * p - spanHalvings v := by
  have h := hs.deficit_quarter_bit hp hoff hnd
  omega

/-- RESTATEMENT PIN, page (ii) contrapositive, on Syracuse orbits: an
off-base window at or above the natural halving rate (`e ≥ 2p`)
descends STRICTLY. -/
private theorem pin_32 (n : ℕ) (hn : Odd n) (p : ℕ) (hp : 1 ≤ p)
    (hoff : ∀ j : ℕ, j < p → 3 ≤ syracuse^[j] n)
    (hnat : 2 * p ≤ ∑ j : Fin p, padicValNat 2 (3 * syracuse^[(j : ℕ)] n + 1)) :
    syracuse^[p] n < n := by
  have hs := syracuse_orbit_isSpan hn p
  have hoff' : OffBase (fun i : Fin (p + 1) => syracuse^[(i : ℕ)] n) :=
    fun j hj => hoff (j : ℕ) hj
  have h := hs.natural_rate_descends hp hoff'
    (by simpa [spanHalvings] using hnat)
  simpa using h

/-- RESTATEMENT PIN, page (ii) "never coexists": on off-base `(3, 1)`
spans, `e ≥ 2p` never coexists with `x_p ≥ x_0`. -/
private theorem pin_33 (p : ℕ) (hp : 1 ≤ p) (x : Fin (p + 1) → ℕ) (v : Fin p → ℕ)
    (hs : IsSpan 3 1 x v) (hoff : OffBase x) :
    ¬(2 * p ≤ spanHalvings v ∧ x 0 ≤ x (Fin.last p)) := by
  rintro ⟨hnat, hnd⟩
  exact absurd hnd (not_le.mpr (hs.natural_rate_descends hp hoff hnat))

/-- RESTATEMENT PIN, page (iii) growth: every `(5, 1)` span with
`e ≤ 2p` grows geometrically, `4^p·x_p > 5^p·x_0`, in particular
`x_p > x_0` -- descent on 5x+1 REQUIRES above-natural halving. No
off-base or non-descending hypothesis, exactly as the page states. -/
private theorem pin_34 (p : ℕ) (hp : 1 ≤ p) (x : Fin (p + 1) → ℕ) (v : Fin p → ℕ)
    (hs : IsSpan 5 1 x v) (hle : (∑ j : Fin p, v j) ≤ 2 * p) :
    4 ^ p * x (Fin.last p) > 5 ^ p * x 0 ∧ x 0 < x (Fin.last p) :=
  ⟨hs.five_growth hp hle, hs.five_growth_gt hp hle⟩

/-- RESTATEMENT PIN, page (iii) descent reading: non-ascent on a
`(5, 1)` span requires above-natural halving, `e > 2p`. -/
private theorem pin_35 (p : ℕ) (hp : 1 ≤ p) (x : Fin (p + 1) → ℕ) (v : Fin p → ℕ)
    (hs : IsSpan 5 1 x v) (hdesc : x (Fin.last p) ≤ x 0) :
    2 * p < spanHalvings v :=
  hs.five_descent_above_natural hp hdesc

/-- RESTATEMENT PIN, page (iii) ceiling display: off-base
non-descending `(5, 1)` spans allow halvings up to `2e ≤ 5p − 1` --
strictly ABOVE the 2-bit line, so no deficit is forced on 5x+1. -/
private theorem pin_36 (p : ℕ) (hp : 1 ≤ p) (x : Fin (p + 1) → ℕ) (v : Fin p → ℕ)
    (hs : IsSpan 5 1 x v) (hoff : OffBase x) (hnd : NonDescending x) :
    2 * (∑ j : Fin p, v j) ≤ 5 * p - 1 := by
  have h := hs.five_ceiling_sub hp hoff hnd
  simpa [spanHalvings] using h

/-- RESTATEMENT PIN, the (iv) charge inequality alone (the L112 (iv)
leg, "verbatim" per the proof page and WINDOW-SAFE: episode-local
bookkeeping needs no off-base, non-descent, or `(3, 1)` hypothesis):
block-disjoint completed episodes charge at most the total halvings,
`∑ (dᵢ − rᵢ) ≤ e`. -/
private theorem pin_37 (p m : ℕ) (v : Fin p → ℕ) (lo hi d r : Fin m → ℕ)
    (heps : ∀ i, IsCompletedEpisode v (lo i) (hi i) (d i) (r i))
    (hdisj : BlockDisjoint lo hi) :
    (∑ i, (d i - r i)) ≤ spanHalvings v :=
  le_trans (Finset.sum_le_sum fun i _ => (heps i).charge_le_consumed)
    (consumed_sum_le_halvings hdisj)

/-- RESTATEMENT PIN, page (iv) composed display: on episode-carrying
off-base non-descending `(3, 1)` spans the total charge is capped by
the page's `(7p − 1)/4` (ℕ-division transcription of the chain
`∑ (dᵢ − rᵢ) ≤ e ≤ (7p − 1)/4`). -/
private theorem pin_38 (p : ℕ) (hp : 1 ≤ p) (x : Fin (p + 1) → ℕ) (v : Fin p → ℕ)
    (hs : IsSpan 3 1 x v) (hoff : OffBase x) (hnd : NonDescending x)
    (m : ℕ) (lo hi d r : Fin m → ℕ)
    (heps : ∀ i, IsCompletedEpisode v (lo i) (hi i) (d i) (r i))
    (hdisj : BlockDisjoint lo hi) :
    (∑ i, (d i - r i)) ≤ (7 * p - 1) / 4 := by
  obtain ⟨h1, h2⟩ := episode_budget hs hp hoff hnd heps hdisj
  omega

/-- The ledger's charge `d − r` is honest ℕ subtraction: exit
residuals never exceed entry depths (`residual_le_depth`). -/
private theorem pin_39 {p : ℕ} (v : Fin p → ℕ) (lo hi d r : ℕ)
    (h : IsCompletedEpisode v lo hi d r) : r ≤ d :=
  h.residual_le_depth

/-! ### Consequence probes

The theorems produce their own advertised concrete instances
(applied, not re-proved by arithmetic). -/

/-- CONSEQUENCE PROBE, (ii) on the 27-orbit window (`p = 4`,
`e = 5`): `wedge_deficit` itself yields `4·5 + 1 ≤ 7·4`. -/
private theorem pin_40 : 4 * spanHalvings (![1, 2, 1, 1] : Fin 4 → ℕ) + 1 ≤ 7 * 4 :=
  span27_isSpan.wedge_deficit (by norm_num)
    (by unfold OffBase; decide) (by unfold NonDescending; decide)

/-- The natural-rate span `5 → 1` (`3·5 + 1 = 16 = 2^4`, `e = 4 ≥
2 = 2p`): a genuine off-base `(3, 1)` span at above-natural rate. -/
theorem span5_isSpan : IsSpan 3 1 ![5, 1] ![4] :=
  ⟨by decide, by decide⟩

/-- CONSEQUENCE PROBE, (ii) contrapositive on `5 → 1`:
`natural_rate_descends` itself yields the strict descent `1 < 5`. -/
private theorem pin_41 : (1 : ℕ) < 5 :=
  span5_isSpan.natural_rate_descends (by norm_num)
    (by unfold OffBase; decide) (by decide)

/-- CONSEQUENCE PROBE, (iii) growth on the orbit-of-7 path (`p = 14`,
`e = 21 ≤ 28`): `five_growth` itself yields `5^14·7 < 4^14·21873`. -/
private theorem pin_42 : 5 ^ 14 * 7 < 4 ^ 14 * 21873 :=
  fiveWitnessPath_isSpan.five_growth (by norm_num) (by decide)

/-- CONSEQUENCE PROBE, (iii) ceiling on the witness span (`r = 4`,
`e = 9`): `five_ceiling` itself yields `2·9 + 1 ≤ 5·4` -- the witness
sits one halving below the ceiling. -/
private theorem pin_43 : 2 * spanHalvings (![1, 3, 1, 4] : Fin 4 → ℕ) + 1 ≤ 5 * 4 :=
  fiveWitnessSpan_isSpan.five_ceiling (by norm_num)
    (by unfold OffBase; decide) fiveWitnessSpan_nonDescending

/-- CONSEQUENCE PROBE, 6-specificity: on the `(5, 1)` witness span
the (ii) conclusion FAILS (`4·9 + 1 = 37 > 28 = 7·4`) -- the page's
"the (ii) mechanism is therefore 6-specific: its conclusion FAILS on
(5, 1)", kernel-checked. -/
private theorem pin_44 : ¬(4 * spanHalvings (![1, 3, 1, 4] : Fin 4 → ℕ) + 1 ≤ 7 * 4) := by
  decide

/-- CONSEQUENCE PROBE, the witness path really is the 5x+1 odd-map
orbit of 7: its endpoint 21873 is the 14th iterate of
`w ↦ oddPart (5·w + 1)` from 7 (via `span_orbit`, not by direct
computation). -/
private theorem pin_45 : (fun w => oddPart (5 * w + 1))^[14] 7 = 21873 := by
  have h := (span_orbit fiveWitnessPath_isSpan 14 (by omega)).symm
  exact h

/-! ### The (iv) episode witnesses on the 27-window

The card's evidence says episode-carrying spans are plentiful; the
standing 27-window already carries one GENUINELY booked by the L112
ledger. 27 enters the shadow of the germ −1 at exact depth
`d = v₂(27 − (−1)) = v₂(28) = 2`; the channel of −1 is the word (1)
repeated; block 0 agrees (`v₀ = 1`), leaving in-lock residual
`1 = v₂(41 + 1)`; block 1 diverges (`v₁ = 2 ≠ 1`, so `A = 2 > B = 1`,
overshoot), completing the episode with
`consumed = v₀ + v₁ = 3 = d + (A − B)⁺` and divergence-exit residual
`r = 0`. -/

-- Evaluation helper for the depth pins (as above, `padicValNat` sits
-- behind a well-founded recursion, so values are proved from lemmas).
private theorem padicValNat_two_pow_mul {v m : ℕ} (hm : Odd m) :
    padicValNat 2 (2 ^ v * m) = v := by
  have hm1 : m % 2 = 1 := Nat.odd_iff.mp hm
  rw [padicValNat.mul (pow_ne_zero v two_ne_zero) (by omega),
    padicValNat.prime_pow, padicValNat.eq_zero_of_not_dvd (by omega),
    Nat.add_zero]

/-- The genuine episode, booked on blocks `[0, 2)` of the 27-window:
entry depth 2, divergence exit `r = 0`, `consumed = 3 ≥ 2 = d`. -/
theorem span27_episode :
    IsCompletedEpisode (![1, 2, 1, 1] : Fin 4 → ℕ) 0 2 2 0 := by
  unfold IsCompletedEpisode; decide

/-- Depth pins for the genuine episode: the entry depth 2 really is
`v₂(27 + 1)` (the depth to the germ −1, computed on numerators) and
the in-lock residual after the agreement block really is
`1 = v₂(41 + 1)`. -/
private theorem pin_46 : padicValNat 2 (27 + 1) = 2 ∧ padicValNat 2 (41 + 1) = 1 :=
  ⟨by rw [show (27 + 1 : ℕ) = 2 ^ 2 * 7 by norm_num]
      exact padicValNat_two_pow_mul (by decide),
    by rw [show (41 + 1 : ℕ) = 2 ^ 1 * 21 by norm_num]
       exact padicValNat_two_pow_mul (by decide)⟩

/-- The tie-exit branch of the ledger is inhabited at the interface:
blocks `[0, 1)` of the 27-window booked at entry depth 2 with tie
residual `r = 1` (`consumed = v₀ = 1 = d − r`, `1 ≤ r ≤ 5`). -/
theorem span27_tie_episode :
    IsCompletedEpisode (![1, 2, 1, 1] : Fin 4 → ℕ) 0 1 2 1 := by
  unfold IsCompletedEpisode; decide

/-- A second, block-disjoint divergence-shaped booking on `[2, 4)`
(`d = 2 ≤ 2 = v₂ + v₃` -- interface-level, inhabiting the
two-episode configuration). -/
theorem span27_episode2 :
    IsCompletedEpisode (![1, 2, 1, 1] : Fin 4 → ℕ) 2 4 2 0 := by
  unfold IsCompletedEpisode; decide

/-- CONSEQUENCE PROBE, (iv) on the two-episode booking of the
27-window: `episode_budget` itself yields the chain -- total charge
`(2 − 0) + (2 − 0) = 4 ≤ 5 = e` and the cap `4·5 + 1 ≤ 7·4`. -/
private theorem pin_47 :
    (∑ i : Fin 2, ((![2, 2] : Fin 2 → ℕ) i - (![0, 0] : Fin 2 → ℕ) i))
        ≤ spanHalvings (![1, 2, 1, 1] : Fin 4 → ℕ) ∧
      4 * spanHalvings (![1, 2, 1, 1] : Fin 4 → ℕ) + 1 ≤ 7 * 4 :=
  episode_budget (lo := ![0, 2]) (hi := ![2, 4]) (d := ![2, 2])
    (r := ![0, 0]) span27_isSpan (by norm_num)
    (by unfold OffBase; decide) (by unfold NonDescending; decide)
    (by unfold IsCompletedEpisode; decide)
    (by unfold BlockDisjoint; decide)

/-! ### Non-vacuity witnesses

Each part's hypotheses are jointly satisfiable (nothing is vacuously
true), and the page's Remark 1 (why off-base is necessary) is
inhabited. -/

/-- NON-VACUITY, (ii): the hypotheses of `wedgeDeficit` are jointly
satisfiable -- the 27-orbit window is a `(3, 1)` span with `p ≥ 1`,
off-base and non-descending. -/
private theorem pin_48 :
    IsSpan 3 1 ![27, 41, 31, 47, 71] ![1, 2, 1, 1] ∧ (1 : ℕ) ≤ 4 ∧
      OffBase (![27, 41, 31, 47, 71] : Fin 5 → ℕ) ∧
      NonDescending (![27, 41, 31, 47, 71] : Fin 5 → ℕ) :=
  ⟨span27_isSpan, by norm_num, by unfold OffBase; decide,
    by unfold NonDescending; decide⟩

/-- NON-VACUITY, (ii) contrapositive: off-base + `e ≥ 2p` is
satisfiable (`5 → 1` with `e = 4`). -/
private theorem pin_49 :
    IsSpan 3 1 ![5, 1] ![4] ∧ OffBase (![5, 1] : Fin 2 → ℕ) ∧
      2 * 1 ≤ spanHalvings (![4] : Fin 1 → ℕ) :=
  ⟨span5_isSpan, by unfold OffBase; decide, by decide⟩

/-- NON-VACUITY, (iii) ceiling: the witness span satisfies ALL of the
ceiling's hypotheses at once, and is above-natural. -/
private theorem pin_50 :
    IsSpan 5 1 ![21873, 54683, 34177, 85443, 26701] ![1, 3, 1, 4] ∧
      OffBase (![21873, 54683, 34177, 85443, 26701] : Fin 5 → ℕ) ∧
      NonDescending (![21873, 54683, 34177, 85443, 26701] : Fin 5 → ℕ) ∧
      2 * 4 + 1 ≤ spanHalvings (![1, 3, 1, 4] : Fin 4 → ℕ) :=
  ⟨fiveWitnessSpan_isSpan, by unfold OffBase; decide,
    fiveWitnessSpan_nonDescending, fiveWitnessSpan_above_natural⟩

/-- NON-VACUITY, (iv): ALL of the episode-budget composition's
hypotheses are jointly satisfiable -- the 27-window is an off-base
non-descending `(3, 1)` span with `p ≥ 1` carrying a block-disjoint
two-episode booking (the genuine germ-(−1) episode on `[0, 2)` plus
the `[2, 4)` booking); episode-carrying spans are plentiful, as the
page's evidence says. -/
private theorem pin_51 :
    IsSpan 3 1 ![27, 41, 31, 47, 71] ![1, 2, 1, 1] ∧ (1 : ℕ) ≤ 4 ∧
      OffBase (![27, 41, 31, 47, 71] : Fin 5 → ℕ) ∧
      NonDescending (![27, 41, 31, 47, 71] : Fin 5 → ℕ) ∧
      IsCompletedEpisode (![1, 2, 1, 1] : Fin 4 → ℕ) 0 2 2 0 ∧
      IsCompletedEpisode (![1, 2, 1, 1] : Fin 4 → ℕ) 2 4 2 0 ∧
      BlockDisjoint (![0, 2] : Fin 2 → ℕ) (![2, 4] : Fin 2 → ℕ) :=
  ⟨span27_isSpan, by norm_num, by unfold OffBase; decide,
    by unfold NonDescending; decide, span27_episode, span27_episode2,
    by unfold BlockDisjoint; decide⟩

/-- NON-VACUITY + Remark 1 pin: the base value 1 is a non-descending
`(3, 1)` span at EXACTLY the natural rate (`e = 2p`) on which the
(ii) conclusion fails -- off-base excludes exactly this (the
`base_span_*` decls, instantiated at `p = 3`). -/
private theorem pin_52 :
    IsSpan 3 1 (fun _ : Fin 4 => 1) (fun _ : Fin 3 => 2) ∧
      spanHalvings (fun _ : Fin 3 => 2) = 2 * 3 ∧
      (NonDescending (fun _ : Fin 4 => 1) ∧
        ¬(4 * spanHalvings (fun _ : Fin 3 => 2) + 1 ≤ 7 * 3)) :=
  ⟨base_span_isSpan 3, base_span_halvings 3, base_span_no_deficit 3⟩

end Collatz.L142
