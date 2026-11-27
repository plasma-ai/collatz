/-
Collatz/G2Divergence/L153_OffsetSumTelescope/Fidelity.lean --
statement-fidelity suite for claim L153 (offset sum telescope).

Wiki statement (wiki/theory/g2_divergence/c1/L153_offset_sum_telescope),
conjuncts (a)-(d) plus the both-sign tails sentence. The definition
pins fix the chain vocabulary against an independent transcription of
the card's conventions; the restatement pins transcribe each card
conjunct and land it on its NAMED statement part (delivered by
`claim`); consequence probes run the theorems on the card's own
displayed instances -- including the tail counterexample that rescoped
the pre-audit "on-lattice iff closed" headline into the card's
dichotomy-with-tails form; non-vacuity witnesses inhabit every
hypothesis bundle on both signs, with fresh chains not used by the
proof. Documented widenings carried, not re-litigated: `eps` free in
(a); `L = 0` admitted in (a)/(b) (the pins carry the card's `L ≥ 1`
explicitly).
-/
import Collatz.G2Divergence.L153_OffsetSumTelescope.Proof

namespace Collatz.L153

/-! ### Part delivery: the claim proves each named part -/

private theorem pin_1 : telescoping := claim.1
private theorem pin_2 : latticeDichotomy := claim.2.1
private theorem pin_3 : sterileEndpoint := claim.2.2.1
private theorem pin_4 : explicitRelations := claim.2.2.2.1
private theorem pin_5 : negRootRelation := claim.2.2.2.1.1
private theorem pin_6 : posRootRelation := claim.2.2.2.1.2.1
private theorem pin_7 : fiveSevenRelation := claim.2.2.2.1.2.2.1
private theorem pin_8 : seventeenCycleRelation := claim.2.2.2.1.2.2.2.1
private theorem pin_9 : tailProductCollision := claim.2.2.2.1.2.2.2.2
private theorem pin_10 : syracuseEquivalence := claim.2.2.2.2.1
private theorem pin_11 : threePowerTailsBothSigns := claim.2.2.2.2.2

/-! ### Definition pins

The card's conventions: a backward chain of the sign-`eps` system is
a sequence `u_1, …, u_{L+1}` of odd positive integers with
`u_{i+1} = (2^{m_i}·u_i − eps)/3`, `m_i ≥ 1`, integrality required;
offset sum `Σ log₂(1 − eps·2^{−m_i}/u_i)`; height `A = Σ m_i`;
2-3 lattice = `ℤ + ℤ·log₂3`. -/

/-- `IsBackwardChain` unfolds to exactly the card's chain data. -/
private theorem pin_12 (eps : ℤ) {L : ℕ} (u : Fin (L + 1) → ℕ) (m : Fin L → ℕ) :
    IsBackwardChain eps u m ↔
      ((∀ i, Odd (u i)) ∧ (∀ i, 1 ≤ m i) ∧
        ∀ i : Fin L, 3 * (u i.succ : ℤ) =
          2 ^ m i * (u i.castSucc : ℤ) - eps) :=
  Iff.rfl

/-- The step equation IS the card's
"`u_{i+1} = (2^{m_i}·u_i − eps)/3`, integrality required": over ℤ,
`3·u' = 2^m·u − eps` iff 3 divides `2^m·u − eps` exactly and `u'` is
the quotient. -/
private theorem pin_13 (eps uu u' : ℤ) (mm : ℕ) :
    3 * u' = 2 ^ mm * uu - eps ↔
      (3 ∣ (2 ^ mm * uu - eps) ∧ u' = (2 ^ mm * uu - eps) / 3) := by
  constructor
  · intro h
    refine ⟨⟨u', h.symm⟩, ?_⟩
    rw [← h, Int.mul_ediv_cancel_left u' (by norm_num)]
  · rintro ⟨⟨w, hw⟩, hq⟩
    rw [hq, hw, Int.mul_ediv_cancel_left w (by norm_num)]

/-- `chainHeight` is the card's height `A = Σ m_i`. -/
private theorem pin_14 {L : ℕ} (m : Fin L → ℕ) : chainHeight m = ∑ i : Fin L, m i :=
  rfl

/-- `chainOffsetSum` is the card's offset sum `Σ θ_eps(u_i, m_i)`
with `θ_eps(u, m) = log₂(1 − eps/(2^m·u))`. -/
private theorem pin_15 (eps : ℤ) {L : ℕ} (u : Fin (L + 1) → ℕ) (m : Fin L → ℕ) :
    chainOffsetSum eps u m =
      ∑ i : Fin L,
        Real.logb 2 (1 - (eps : ℝ) / (2 ^ m i * (u i.castSucc : ℝ))) :=
  rfl

/-- The card's `1 − eps·2^{−m}/u` and the rendered `1 − eps/(2^m·u)`
are the same real number (denominators combined). -/
private theorem pin_16 (eps : ℤ) (mm : ℕ) (uu : ℕ) (hu : 0 < uu) :
    1 - (eps : ℝ) * (2 : ℝ) ^ (-(mm : ℤ)) / (uu : ℝ)
      = 1 - (eps : ℝ) / (2 ^ mm * (uu : ℝ)) := by
  have huR : ((uu : ℝ)) ≠ 0 := by positivity
  have h2 : ((2 : ℝ) ^ mm) ≠ 0 := by positivity
  rw [zpow_neg, zpow_natCast]
  field_simp

/-- `OnLattice` is the literal "membership in ℤ + ℤ·log₂3". -/
private theorem pin_17 (x : ℝ) :
    OnLattice x ↔ ∃ s t : ℤ, x = (s : ℝ) + (t : ℝ) * Real.logb 2 3 :=
  Iff.rfl

/-- Concrete lattice member: `log₂3 − 1` (the −1 root offset) is on
the 2-3 lattice with `(s, t) = (−1, 1)`. -/
private theorem pin_18 : OnLattice (Real.logb 2 3 - 1) :=
  ⟨-1, 1, by push_cast; ring⟩

/-- Concrete height pin: the 17-cycle heights `(4,1,1,2,1,1,1)` sum
to the card's `A = 11`. -/
private theorem pin_19 : chainHeight (![4, 1, 1, 2, 1, 1, 1] : Fin 7 → ℕ) = 11 := by
  decide

/-- The proof page's `(1 + 1/20)(1 + 1/14) = 9/8` display for
`5 → 7 → 5`, tied to the rendered `chainProd` value. -/
private theorem pin_20 :
    chainProd (-1) ![5, 7, 5] ![2, 1] = ((1 + 1/20) * (1 + 1/14) : ℝ) := by
  rw [fiveSeven_prod]; norm_num

/-- The card's "9/8 is also the product of the non-closed −1 tail
1 → 3": the tail and the closed relation `5 → 7 → 5` have EQUAL
products -- lattice values do not separate closed relations from
tails. -/
private theorem pin_21 :
    chainProd (-1) ![1, 3] ![3] = chainProd (-1) ![5, 7, 5] ![2, 1] := by
  rw [tailWitnessNeg_prod, fiveSeven_prod]

/-- Forward-map pin, +1 side: reading the +1 tail chain `1 → 5 → 3`
backwards gives core `syracuse` steps -- `Syr 3 = 5`. -/
private theorem pin_22 : syracuse 3 = 5 := by
  have h := tailWitnessPos_isChain.syracuse_succ 1
  exact h

/-- Forward-map pin, +1 side, root: `Syr 1 = 1` (the value-pin at 1,
via the +1 mirror root relation). -/
private theorem pin_23 : syracuse 1 = 1 := by
  have h := posRoot_isChain.syracuse_succ 0
  exact h

/-- Forward-map pin, −1 side: the card's `f_{−1}(w) = (3w−1)/2^{v2}`
has no core decl (documented); its concrete step `f_{−1}(7) = 5`
(`3·7 − 1 = 20 = 2^2·5`) is kernel-checked here directly. -/
private theorem pin_24 : oddPart (3 * 7 - 1) = 5 := by
  rw [show (3 * 7 - 1 : ℕ) = 2 ^ 2 * 5 by norm_num,
    oddPart_two_pow_mul (by decide)]

/-! ### Restatement pins

The card's conjuncts transcribed independently, proved from the
rendered decls. The card's chains have `L ≥ 1`; parts (a)/(b) allow
`L = 0` (a documented widening), so the transcriptions carry `1 ≤ L`
explicitly. -/

/-- RESTATEMENT PIN, (a) product form: along any backward chain,
`Π (1 − eps·2^{−m_i}/u_i) = 3^L·u_{L+1}/(2^A·u_1)` -- with the height
written out raw. -/
private theorem pin_25 (eps : ℤ) (L : ℕ) (_hL : 1 ≤ L) (u : Fin (L + 1) → ℕ)
    (m : Fin L → ℕ) (hc : IsBackwardChain eps u m) :
    ∏ i : Fin L, (1 - (eps : ℝ) / (2 ^ m i * (u i.castSucc : ℝ)))
      = 3 ^ L * (u (Fin.last L) : ℝ) /
        (2 ^ (∑ i : Fin L, m i) * (u 0 : ℝ)) := by
  have h := hc.chainProd_eq
  exact h

/-- RESTATEMENT PIN, (a) offset-sum form ("equivalently"):
`Σ θ = L·log₂3 − A + log₂(u_{L+1}/u_1)`. -/
private theorem pin_26 (eps : ℤ) (L : ℕ) (_hL : 1 ≤ L) (u : Fin (L + 1) → ℕ)
    (m : Fin L → ℕ) (hc : IsBackwardChain eps u m) :
    ∑ i : Fin L,
        Real.logb 2 (1 - (eps : ℝ) / (2 ^ m i * (u i.castSucc : ℝ)))
      = (L : ℝ) * Real.logb 2 3 - ((∑ i : Fin L, m i : ℕ) : ℝ) +
        Real.logb 2 ((u (Fin.last L) : ℝ) / (u 0 : ℝ)) := by
  have h := hc.chainOffsetSum_eq
  exact h

/-- RESTATEMENT PIN, card headline: "the branch offsets telescope --
the offset sum along a backward chain is the base-2 log of exactly
`3^L·u_end/(2^A·u_start)`". -/
private theorem pin_27 (eps : ℤ) (L : ℕ) (_hL : 1 ≤ L) (u : Fin (L + 1) → ℕ)
    (m : Fin L → ℕ) (hc : IsBackwardChain eps u m) :
    chainOffsetSum eps u m =
      Real.logb 2 (3 ^ L * (u (Fin.last L) : ℝ) /
        (2 ^ chainHeight m * (u 0 : ℝ))) := by
  rw [hc.chainOffsetSum_eq_logb_chainProd, hc.chainProd_eq]

/-- RESTATEMENT PIN, (b) main dichotomy: for `eps ∈ {+1, −1}`, the
offset sum is on the 2-3 lattice iff `u_{L+1} = 3^a·u_1` for some
`a ≥ 0` -- the chain is CLOSED or ends in a 3-power tail. -/
private theorem pin_28 (eps : ℤ) (heps : eps = 1 ∨ eps = -1) (L : ℕ) (_hL : 1 ≤ L)
    (u : Fin (L + 1) → ℕ) (m : Fin L → ℕ)
    (hc : IsBackwardChain eps u m) :
    (∃ s t : ℤ, chainOffsetSum eps u m = (s : ℝ) + (t : ℝ) * Real.logb 2 3)
      ↔ ∃ a : ℕ, u (Fin.last L) = 3 ^ a * u 0 :=
  hc.onLattice_iff_three_pow heps

/-- RESTATEMENT PIN, (b) "necessarily a = v3(u_{L+1})": for every
`L ≥ 1` chain the tail exponent is forced (the card's "u_1 has a
child, so 3 does not divide u_1" is `three_not_dvd_head`). -/
private theorem pin_29 (eps : ℤ) (heps : eps = 1 ∨ eps = -1) (L : ℕ) (hL : 1 ≤ L)
    (u : Fin (L + 1) → ℕ) (m : Fin L → ℕ) (hc : IsBackwardChain eps u m)
    (a : ℕ) (ha : u (Fin.last L) = 3 ^ a * u 0) :
    a = padicValNat 3 (u (Fin.last L)) :=
  hc.tail_exponent_eq_padicValNat
    (hc.three_not_dvd_head heps (by omega)) ha

/-- RESTATEMENT PIN, (b) fertile case: if `3 ∤ u_{L+1}` (equivalently
the chain is extendable), on-lattice iff CLOSED (`u_{L+1} = u_1`). -/
private theorem pin_30 (eps : ℤ) (heps : eps = 1 ∨ eps = -1) (L : ℕ) (_hL : 1 ≤ L)
    (u : Fin (L + 1) → ℕ) (m : Fin L → ℕ) (hc : IsBackwardChain eps u m)
    (hf : ¬ 3 ∣ u (Fin.last L)) :
    OnLattice (chainOffsetSum eps u m) ↔ u (Fin.last L) = u 0 :=
  hc.onLattice_iff_closed heps hf

/-- RESTATEMENT PIN, (b) tail case: on-lattice non-closed chains are
EXACTLY the chains ending at `u_{L+1} = 3^a·u_1`, `a ≥ 1`. -/
private theorem pin_31 (eps : ℤ) (heps : eps = 1 ∨ eps = -1) (L : ℕ) (_hL : 1 ≤ L)
    (u : Fin (L + 1) → ℕ) (m : Fin L → ℕ)
    (hc : IsBackwardChain eps u m) :
    (OnLattice (chainOffsetSum eps u m) ∧ u (Fin.last L) ≠ u 0) ↔
      ∃ a : ℕ, 1 ≤ a ∧ u (Fin.last L) = 3 ^ a * u 0 :=
  hc.onLattice_ne_iff_tail heps

/-- RESTATEMENT PIN, (b) sterile endpoint: a member divisible by 3
has no odd child of the displayed form (`2^m·u − eps ≡ −eps (mod 3)
≠ 0`), so it terminates the chain -- no backward step leaves a
multiple of 3. -/
private theorem pin_32 (eps : ℤ) (heps : eps = 1 ∨ eps = -1) (v : ℕ) (h3 : 3 ∣ v) :
    ¬ ∃ (w kk : ℕ), Odd w ∧ 1 ≤ kk ∧
      3 * (w : ℤ) = 2 ^ kk * (v : ℤ) - eps :=
  sterile_no_step heps h3

/-- RESTATEMENT PIN, (d): a non-root CLOSED on-lattice relation in
the +1 cut family is EQUIVALENT to a nontrivial cycle of the 3n+1
odd map (the frozen core's `syracuse`; nontrivial = through some odd
`x > 1`) -- extracted from the NAMED part, through `claim`. -/
private theorem pin_33 :
    (∃ (L : ℕ) (u : Fin (L + 1) → ℕ) (m : Fin L → ℕ),
        1 ≤ L ∧ IsBackwardChain 1 u m ∧ u (Fin.last L) = u 0 ∧
          u 0 ≠ 1 ∧ OnLattice (chainOffsetSum 1 u m)) ↔
      ∃ x : ℕ, Odd x ∧ 1 < x ∧ ∃ p : ℕ, 1 ≤ p ∧ syracuse^[p] x = x :=
  (claim.2.2.2.2.1 : syracuseEquivalence)

/-! ### Consequence probes

The rendered theorems produce the card's own displayed instances. -/

/-- CONSEQUENCE PROBE, (b) easy half on the 17-cycle: the dichotomy
itself puts the closed 17-cycle's offset sum on the lattice
(`a = 0`). -/
private theorem pin_34 :
    OnLattice (chainOffsetSum (-1) ![17, 91, 61, 41, 55, 37, 25, 17]
      ![4, 1, 1, 2, 1, 1, 1]) :=
  (seventeenCycle_isChain.onLattice_iff_three_pow (Or.inr rfl)).mpr
    ⟨0, by decide⟩

/-- CONSEQUENCE PROBE, (b) fertile case on `5 → 7 → 5` (endpoint 5,
`3 ∤ 5`): closedness alone puts it on the lattice, through the
fertile-case iff. -/
private theorem pin_35 : OnLattice (chainOffsetSum (-1) ![5, 7, 5] ![2, 1]) :=
  (fiveSeven_isChain.onLattice_iff_closed (Or.inr rfl) (by decide)).mpr
    fiveSeven_closed

/-- CONSEQUENCE PROBE, the rescope made lemma-grade: the +1 tail
`1 → 5 → 3` is on-lattice yet NOT closed -- the pre-audit
"on-lattice iff closed" headline is refuted by the rendered decls
themselves, exactly as the card's dichotomy-with-tails form
records. -/
private theorem pin_36 :
    OnLattice (chainOffsetSum 1 ![1, 5, 3] ![4, 1]) ∧
      (![1, 5, 3] : Fin 3 → ℕ) (Fin.last 2) ≠ (![1, 5, 3] : Fin 3 → ℕ) 0 :=
  ⟨(tailWitnessPos_isChain.onLattice_iff_three_pow (Or.inl rfl)).mpr
      ⟨1, tailWitnessPos_tail.1⟩,
    tailWitnessPos_tail.2⟩

/-- CONSEQUENCE PROBE, sterile endpoint at the tail: the `1 → 5 → 3`
tail's endpoint is divisible by 3 and the sterile fact denies it any
odd child -- tails really terminate. -/
private theorem pin_37 :
    ¬ ∃ (w kk : ℕ), Odd w ∧ 1 ≤ kk ∧
      3 * (w : ℤ) = 2 ^ kk * (3 : ℤ) - 1 := by
  have h := sterile_no_step (eps := 1) (Or.inl rfl) (v := 3) ⟨1, rfl⟩
  exact_mod_cast h

/-- A fresh one-step +1 chain `5 → 3` (`3·3 = 9 = 2·5 − 1`), not used
by the proof: chain data recomputed from the card's recursion. -/
theorem chain53 : IsBackwardChain 1 ![5, 3] ![1] :=
  ⟨by decide, by decide, by decide⟩

/-- CONSEQUENCE PROBE, (b) negative face: the fresh chain `5 → 3`
has endpoint ratio `3/5`, not a 3-power multiple, so the dichotomy
forces its offset sum OFF the lattice -- the iff has a falsifiable
side and it fires. -/
private theorem pin_38 : ¬ OnLattice (chainOffsetSum 1 ![5, 3] ![1]) := by
  intro hlat
  obtain ⟨a, ha⟩ :=
    (chain53.onLattice_iff_three_pow (Or.inl rfl)).mp hlat
  rw [show (![5, 3] : Fin 2 → ℕ) (Fin.last 1) = 3 from rfl,
    show (![5, 3] : Fin 2 → ℕ) 0 = 5 from rfl] at ha
  have ht : 1 ≤ 3 ^ a := Nat.one_le_pow a 3 (by norm_num)
  omega

/-- CONSEQUENCE PROBE, chains read backwards are Syracuse orbits:
the iterate bridge lands `syracuse^[1] 1 = 1` from the +1 root
relation. -/
private theorem pin_39 : syracuse^[1] 1 = 1 := by
  have h := posRoot_isChain.syracuse_iterate 1 0 (by omega)
  exact h

/-! ### Non-vacuity witnesses

Every hypothesis package is jointly satisfiable, on both signs, and
(d)'s nontriviality fences exclude exactly the root. -/

/-- NON-VACUITY, (a)/(b) hypotheses on the −1 sign: the `5 → 7 → 5`
relation satisfies chain + sign + `L ≥ 1` at once. -/
private theorem pin_40 :
    IsBackwardChain (-1) ![5, 7, 5] ![2, 1] ∧ (1 : ℕ) ≤ 2 ∧
      ((-1 : ℤ) = 1 ∨ (-1 : ℤ) = -1) :=
  ⟨fiveSeven_isChain, by norm_num, Or.inr rfl⟩

/-- NON-VACUITY, fresh −1 chain not used by the proof: `7 → 5`
(`3·5 = 15 = 2·7 + 1`), recomputed from the card's recursion. -/
theorem chain75 : IsBackwardChain (-1) ![7, 5] ![1] :=
  ⟨by decide, by decide, by decide⟩

/-- NON-VACUITY, (b) tail case on BOTH signs (the card's "3-power
tails exist on both signs"): the rendered witnesses satisfy the tail
predicate `∃ a ≥ 1, u_end = 3^a·u_start` on + and − alike. -/
private theorem pin_41 :
    (∃ a : ℕ, 1 ≤ a ∧
      (![1, 5, 3] : Fin 3 → ℕ) (Fin.last 2) =
        3 ^ a * (![1, 5, 3] : Fin 3 → ℕ) 0) ∧
    (∃ a : ℕ, 1 ≤ a ∧
      (![1, 3] : Fin 2 → ℕ) (Fin.last 1) =
        3 ^ a * (![1, 3] : Fin 2 → ℕ) 0) :=
  ⟨⟨1, le_rfl, tailWitnessPos_tail.1⟩, ⟨1, le_rfl, tailWitnessNeg_tail.1⟩⟩

/-- NON-VACUITY, (d) guard: dropping "non-root", the +1 side IS
inhabited -- the root relation `1 → 1` is a closed on-lattice +1
chain; (d)'s fences (`u 0 ≠ 1` left, `1 < x` right) exclude exactly
this, matching the card's "non-root". -/
private theorem pin_42 :
    IsBackwardChain 1 ![1, 1] ![2] ∧
      (![1, 1] : Fin 2 → ℕ) (Fin.last 1) = (![1, 1] : Fin 2 → ℕ) 0 ∧
      OnLattice (chainOffsetSum 1 ![1, 1] ![2]) :=
  ⟨posRoot_isChain, posRoot_closed,
    posRoot_isChain.onLattice_of_three_pow (a := 0) (by decide)⟩

/-- NON-VACUITY, sterile-endpoint hypothesis: members divisible by 3
occur in genuine chains (the tail endpoints above), and `3 ∣ 3`. -/
private theorem pin_43 : 3 ∣ (![1, 5, 3] : Fin 3 → ℕ) (Fin.last 2) := by decide

end Collatz.L153
