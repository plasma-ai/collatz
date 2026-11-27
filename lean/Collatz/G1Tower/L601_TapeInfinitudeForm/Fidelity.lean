/-
Collatz/G1Tower/L601_TapeInfinitudeForm/Fidelity.lean -- independent
statement-fidelity pins for claim L601.

The pins expose the unrestricted word quantifier, the exact carry sign-site,
the archimedean filter, the `WithTop` all-ones boundary, the repaired H1
quantifier order, and the `PadicInt.appr` digit ledger. Concrete boundary
probes cover the all-even word, the all-ones word, and an even positive seed.
-/
import Collatz.G1Tower.L601_TapeInfinitudeForm.VacuityFamily

open Filter Topology

namespace Collatz.L601

/-! ## Packaged statement and no-class-restriction pins -/

/-- The kernel theorem delivers exactly the named statement. -/
private theorem pin_1 : statement := claim

/-- `statement` is literally L527 iff TIF*, not a one-way reduction. -/
private theorem pin_2 : statement ↔ (Collatz.L527.statement ↔ TIFStar) := Iff.rfl

/-- TIF* ranges over every Boolean stream; no realizability or eventuality
predicate occurs in its binder. -/
private theorem pin_3 : TIFStar ↔
    ∀ w : ℕ → Bool,
      DivStar w → WordH1 w → ¬ HasFiniteBinarySupport (nu w) := Iff.rfl

/-! ## Definition pins -/

/-- The sign-site is the literal `ω_N 2^N` carry injection. -/
private theorem pin_4 (w : Word) (N : ℕ) :
    carry w (N + 1) =
      3 ^ bit w N * carry w N + bit w N * 2 ^ N := rfl

/-- DIV* is filter divergence of the exact rational cylinder scale. -/
private theorem pin_5 (w : Word) : DivStar w ↔
    Tendsto
      (fun N => ((3 ^ ones w N + carry w N : ℕ) : ℚ) / (2 ^ N : ℕ))
      atTop atTop := Iff.rfl

/-- The auxiliary `S_N` and `P_N` are the card's displayed formulas. -/
private theorem pin_6 (w : Word) (N : ℕ) :
    sValue w N = ∑ k ∈ Finset.range N,
      ((bit w k * 2 ^ k : ℕ) : ℚ) / ((3 ^ ones w (k + 1) : ℕ) : ℚ) := rfl

private theorem pin_7 (w : Word) (N : ℕ) :
    pValue w N = ((3 ^ ones w N : ℕ) : ℚ) / ((2 ^ N : ℕ) : ℚ) := rfl

/-- Kernel-checked exact algebra: `C_N = 3^O_N S_N` and
`divScale = P_N(1+S_N)`. -/
private theorem pin_8 (w : Word) (N : ℕ) :
    (carry w N : ℚ) = ((3 ^ ones w N : ℕ) : ℚ) * sValue w N :=
  carry_eq_three_pow_mul_sValue w N

private theorem pin_9 (w : Word) (N : ℕ) :
    divScale w N = pValue w N * (1 + sValue w N) :=
  divScale_eq_pValue_mul_one_add_sValue w N

/-- The repaired H1 quantifiers are eventual along every pd time, not merely
an unbounded subsequence. -/
private theorem pin_10 (w : Word) : WordH1 w ↔
    ∀ V : ℕ, ∃ K : ℕ, ∀ k, K ≤ k → WordIsPd w k →
      (V : WithTop ℕ) < runDepth w k := Iff.rfl

/-- The binary digit predicate is the nonzero successive-approximant
difference, and finite support means eventual vanishing of those differences. -/
private theorem pin_11 (z : ℤ_[2]) : HasFiniteBinarySupport z ↔
    ∃ N : ℕ, ∀ k, N ≤ k → z.appr (k + 1) = z.appr k := by
  simp only [HasFiniteBinarySupport, BinaryDigitNonzero, not_ne_iff]

/-- The in-file honesty theorem pins the digit phrase to nonnegative integers. -/
private theorem pin_12 (z : ℤ_[2]) : HasFiniteBinarySupport z ↔
    ∃ n : ℕ, z = (n : ℤ_[2]) := finiteBinarySupport_iff_exists_nat z

/-- The constructed seed is the limit of the exact cylinder residues. -/
private theorem pin_13 (w : Word) :
    Tendsto
      (fun N => -(carry w N : ℤ_[2]) *
        ((((threeUnit : ℤ_[2]ˣ)⁻¹ ^ ones w N : ℤ_[2]ˣ) : ℤ_[2])))
      atTop (𝓝 (nu w)) := by
  simpa only [← nuPrefix_eq_neg_carry] using tendsto_nuPrefix w

/-! ## Boundary probes -/

/-- The all-even word has zero depth immediately. -/
private theorem pin_14 (k : ℕ) : runDepth (fun _ => false) k = 0 := by
  classical
  simp [runDepth, bit]

/-- Its seed is zero and its cylinder scale is exactly `2^{-N}`. -/
private theorem pin_15 : nu (fun _ => false) = 0 := by
  rw [nu]
  simp [nuTerm, bit]

private theorem pin_16 (N : ℕ) :
    divScale (fun _ => false) N = (1 : ℚ) / (2 ^ N : ℕ) := by
  simp [divScale]

/-- Consequently the all-even boundary does not satisfy DIV*. -/
private theorem pin_17 : ¬ DivStar (fun _ => false) := not_divStar_zeroWord

/-- An infinite ones-tail receives depth `⊤`, rather than a finite junk value. -/
private theorem pin_18 (k : ℕ) : runDepth (fun _ => true) k = ⊤ := by
  classical
  simp [runDepth, bit]

private lemma ones_oneWord (N : ℕ) : ones (fun _ => true) N = N := by
  simp [ones, bit]

private lemma sValue_nonneg (w : Word) (N : ℕ) : 0 ≤ sValue w N := by
  apply Finset.sum_nonneg
  intro k _
  positivity

private lemma pValue_oneWord (N : ℕ) :
    pValue (fun _ => true) N = ((3 : ℚ) / 2) ^ N := by
  rw [pValue, ones_oneWord]
  push_cast
  rw [div_pow]

/-- The infinite ones-tail is not merely a junk-value probe: it really
satisfies DIV*, since its `P_N=(3/2)^N` already tends to infinity. -/
private theorem pin_19 : DivStar (fun _ => true) := by
  have hp : Tendsto (fun N : ℕ => ((3 : ℚ) / 2) ^ N) atTop atTop :=
    tendsto_pow_atTop_atTop_of_one_lt (by norm_num)
  apply Filter.tendsto_atTop_mono _ hp
  intro N
  rw [← pValue_oneWord, divScale_eq_pValue_mul_one_add_sValue]
  have hpnonneg : 0 ≤ pValue (fun _ => true) N := by
    rw [pValue_oneWord]
    positivity
  nlinarith [sValue_nonneg (fun _ => true) N]

/-- The extended-depth convention makes every position of the all-ones word
present-dominated and makes its depths tend to infinity in the repaired sense. -/
private theorem pin_20 (k : ℕ) : WordIsPd (fun _ => true) k := by
  intro j
  classical
  simp [runDepth, bit]

private theorem pin_21 : WordH1 (fun _ => true) := by
  intro V
  refine ⟨0, ?_⟩
  intro k _ _
  classical
  simp [runDepth, bit]

/-- The pd-free vacuity boundary: `WordH1` is the literal implication-form
predicate, so it is vacuously true on any word whose pd positions are
eventually absent — the deliberate reading on every Boolean stream, distinct
from a recurrence-presupposing reading (the durable source at
`wiki/research/g1_tower/tape_infinitude_form_l601/leads/pdfree_vacuity_stratum/`,
kernel-pinned in
`PdFreeStratum.lean`, exhibits a continuum-sized pd-free stratum inside the
DIV*–H1 hypothesis class; `VacuityFamily.lean` pins it concretely via the
injective `vacuityWord` family, every member of which has no pd position and
satisfies both `WordH1` and `DivStar`). `VacuityHarmless.lean` proves this
boundary rigid — the `∃ K₀` below buys nothing (`eventually_not_wordIsPd_iff`)
— and harmless: no eventually-pd-free word is realized, so `TIFStar`'s
conclusion already holds on the whole boundary
(`not_hasFiniteBinarySupport_of_eventually_not_pd`). -/
private theorem pin_22 (w : Word) (K₀ : ℕ) (h : ∀ k, K₀ ≤ k → ¬ WordIsPd w k) : WordH1 w :=
  fun _ => ⟨K₀, fun k hk hpd => absurd hpd (h k hk)⟩

/-! ## Durable materiality pins -/

/-- Distinct Boolean parameter streams give distinct members of the family. -/
private theorem pin_23 : Function.Injective vacuityWord := vacuityWord_injective

/-- Every member is pd-free, at every position (not merely eventually). -/
private theorem pin_24 (b : Word) (k : ℕ) : ¬ WordIsPd (vacuityWord b) k :=
  vacuityWord_not_wordIsPd b k

/-- Literal implication-form H1 therefore holds vacuously for every member. -/
private theorem pin_25 (b : Word) : WordH1 (vacuityWord b) := vacuityWord_wordH1 b

/-- The same members all satisfy the actual DIV* divergence hypothesis. -/
private theorem pin_26 (b : Word) : DivStar (vacuityWord b) := vacuityWord_divStar b

/-- Single named carrier for the complete continuum-materiality package. -/
private theorem pin_27 :
    Function.Injective vacuityWord ∧
      (∀ b k, ¬ WordIsPd (vacuityWord b) k) ∧
      (∀ b, WordH1 (vacuityWord b) ∧ DivStar (vacuityWord b)) :=
  vacuityWord_materiality

/-- The same unrestricted witness has seed `-1`, hence genuinely infinite
binary support; this exercises DIV*, H1, and the conclusion off the natural
realizer class. -/
private lemma nu_oneWord : nu (fun _ => true) = (-1 : ℤ_[2]) := by
  have h := nu_of_true (w := fun _ => true) rfl
  change (3 : ℤ_[2]) * nu (fun _ => true) =
    (2 : ℤ_[2]) * nu (fun _ => true) - 1 at h
  linear_combination h

private theorem pin_28 : ¬ HasFiniteBinarySupport (nu (fun _ => true)) := by
  rw [nu_oneWord, finiteBinarySupport_iff_exists_nat]
  rintro ⟨n, h⟩
  have h' : ((-1 : ℤ) : ℤ_[2]) = ((n : ℤ) : ℤ_[2]) := by
    simpa using h
  norm_cast at h'

/-- The first nontrivial carry is exactly the `+1` injected at an odd step. -/
private theorem pin_29 (w : Word) (h : w 0 = true) : carry w 1 = 1 := by
  simp [carry, bit, h]

/-- The canonical word of the even positive seed 6 starts even, realizes all
of its parities, and reconstructs the natural 2-adic seed without a `w₀=1`
restriction. -/
private theorem pin_30 : wordOf 6 0 = false := by decide
private theorem pin_31 : Realizes 6 (wordOf 6) := realizes_wordOf 6
private theorem pin_32 : nu (wordOf 6) = (6 : ℤ_[2]) :=
  nu_eq_nat_of_realizes (realizes_wordOf 6)

end Collatz.L601
