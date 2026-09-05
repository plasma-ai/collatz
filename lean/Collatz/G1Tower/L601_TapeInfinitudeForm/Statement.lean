/-
Collatz/G1Tower/L601_TapeInfinitudeForm/Statement.lean -- the exact
kernel statement of claim L601 (the tape-infinitude form).

Wiki claim: collatz/theory/g1_tower/L601_tape_infinitude_form.

Rendering and boundary conventions (statement-fidelity critical):

* A word is an unrestricted Boolean stream. `bit` converts it to `0` or
  `1`; there is no eventuality, realizability, or periodicity restriction.
* `carry` contains the sign-site verbatim:
  `C_(N+1) = 3^ω_N C_N + ω_N 2^N`.  `divScale = (3^O_N+C_N)/2^N`
  is exactly the card's `P_N(1+S_N)`. `sValue` is the displayed
  finite sum, while `carry_eq_three_pow_mul_sValue` and
  `divScale_eq_pValue_mul_one_add_sValue` prove the two exact algebraic
  identifications. `DivStar` uses filter convergence to `+∞`.
* `runDepth w k : WithTop ℕ` is the least next zero, and is `⊤` when
  the tail is all ones. `WordIsPd` is the subtraction-free extended-depth
  inequality `3 d_(k+j) ≤ 3 d_k + 2j`; for finite depths this is exactly
  `3 d_(k+j)-2j ≤ 3 d_k`. `WordH1` mirrors L527's repaired, eventual
  (`tends to infinity`) quantifiers rather than mere unboundedness.
* `nu` is the convergent `ℤ₂` series
  `Σ_k -ω_k 2^k 3^{-O_(k+1)}`. `nuPrefix_eq_neg_carry` and
  `tendsto_nuPrefix` certify that this is precisely the limit of the
  card's prefix residues `-C_N 3^{-O_N}`; it is not a `tsum` junk value.
* `BinaryDigitNonzero` uses successive canonical `PadicInt.appr`
  differences. Thus `HasFiniteBinarySupport` literally means that only
  finitely many binary digits are nonzero. The in-file vocabulary theorem
  `finiteBinarySupport_iff_exists_nat` proves equivalence with being a
  nonnegative rational integer.
* Two boundary conventions are intentional. An infinite ones-tail has run
  depth `⊤`. And `WordH1` uses the literal implication-form quantifiers
  (`∀ V, ∃ K, ∀ k ≥ K, WordIsPd w k → V < runDepth w k`), so it is
  vacuously true on any word whose pd positions are eventually absent —
  the vacuous reading is deliberate on every Boolean stream and differs
  from a recurrence-presupposing reading of "tends to infinity along pd
  times." This is a material, not merely formal, boundary: the self-contained
  source at `collatz/research/g1_tower/tape_infinitude_form_l601/leads/`
  `pdfree_vacuity_stratum/` constructs a continuum-sized pd-free family inside
  the `DivStar ∧ WordH1` class, kernel-pinned in
  `PdFreeStratum.lean`; the sibling `VacuityFamily.lean` pins the same
  boundary concretely via an injection `vacuityWord : Word → Word` whose
  every output has no pd position at all and nevertheless satisfies both
  `WordH1` and `DivStar`. The choice nevertheless cannot change `TIFStar`'s
  truth: a violation of its finite-support conclusion yields a natural
  realizer, and the realized-word transfer pins recover L527, where pd times
  recur — an assurance that is itself a theorem, not prose:
  `VacuityHarmless.lean` proves the implication-form and
  recurrence-presupposing readings define the same `TIFStar`
  (`tifStar_iff_recurrent`) and the vacuity boundary rigid
  (`eventually_not_wordIsPd_iff`). The final `TIFStar` quantifies over every
  word, including the all-ones and all-even words. No hidden word-class
  restriction occurs.
-/
import Collatz.SpinePotential.L527_G1TowerKill.Statement
import Mathlib.NumberTheory.Padics.RingHoms
import Mathlib.Topology.Algebra.InfiniteSum.Nonarchimedean
import Mathlib.Topology.Algebra.InfiniteSum.NatInt
import Mathlib.Analysis.SpecificLimits.Normed

open Filter Topology
open scoped BigOperators

namespace Collatz.L601
abbrev Word := ℕ → Bool

def bit (w : Word) (k : ℕ) : ℕ := if w k then 1 else 0

def ones (w : Word) (N : ℕ) : ℕ := ∑ k ∈ Finset.range N, bit w k

lemma bit_le_one (w : Word) (k : ℕ) : bit w k ≤ 1 := by
  cases h : w k <;> simp [bit, h]

lemma bit_eq_zero_or_one (w : Word) (k : ℕ) : bit w k = 0 ∨ bit w k = 1 := by simp [bit]

noncomputable def threeUnit : ℤ_[2]ˣ :=
  (PadicInt.isUnit_iff.mpr (by
    rw [PadicInt.norm_natCast_eq_one_iff]
    exact (by decide : Nat.Coprime 2 3))).unit

@[simp] lemma coe_threeUnit : ((threeUnit : ℤ_[2]ˣ) : ℤ_[2]) = 3 := by
  exact IsUnit.unit_spec (PadicInt.isUnit_iff.mpr (by
    rw [PadicInt.norm_natCast_eq_one_iff]
    exact (by decide : Nat.Coprime 2 3)))

@[simp] lemma norm_two_padic : ‖(2 : ℤ_[2])‖ = (2 : ℝ)⁻¹ := PadicInt.norm_p

@[simp] lemma norm_threeUnit_pow_inv (n : ℕ) :
    ‖(((threeUnit : ℤ_[2]ˣ)⁻¹ ^ n : ℤ_[2]ˣ) : ℤ_[2])‖ = 1 := by
  exact PadicInt.norm_units _

noncomputable def nuTerm (w : Word) (k : ℕ) : ℤ_[2] :=
  -(bit w k : ℤ_[2]) * (2 : ℤ_[2]) ^ k *
    (((threeUnit : ℤ_[2]ˣ)⁻¹ ^ ones w (k + 1) : ℤ_[2]ˣ) : ℤ_[2])

lemma norm_nuTerm_le (w : Word) (k : ℕ) :
    ‖nuTerm w k‖ ≤ ((2 : ℝ)⁻¹) ^ k := by
  rw [nuTerm, norm_mul, norm_mul, norm_neg, norm_pow, norm_two_padic,
    norm_threeUnit_pow_inv, mul_one]
  have hbit : ‖(bit w k : ℤ_[2])‖ ≤ 1 := PadicInt.norm_le_one _
  nlinarith [pow_nonneg (by positivity : (0 : ℝ) ≤ (2 : ℝ)⁻¹) k]

lemma tendsto_nuTerm_zero (w : Word) : Tendsto (nuTerm w) atTop (𝓝 0) := by
  rw [tendsto_zero_iff_norm_tendsto_zero]
  exact squeeze_zero (fun k => norm_nonneg (nuTerm w k)) (norm_nuTerm_le w)
    (tendsto_pow_atTop_nhds_zero_of_lt_one (r := (2 : ℝ)⁻¹)
      (by positivity) (by norm_num))

lemma summable_nuTerm (w : Word) : Summable (nuTerm w) := by
  rw [summable_iff_vanishing_norm]
  intro ε hε
  obtain ⟨N, hN⟩ := (Metric.tendsto_atTop.1 (tendsto_nuTerm_zero w)) ε hε
  refine ⟨Finset.range N, ?_⟩
  intro t ht
  by_cases hne : t.Nonempty
  · calc
      ‖∑ k ∈ t, nuTerm w k‖
          ≤ t.sup' hne (fun k => ‖nuTerm w k‖) :=
            IsNonarchimedean.apply_sum_le_sup
              (fun _ _ => PadicInt.nonarchimedean _ _) hne
      _ < ε := (Finset.sup'_lt_iff hne).2 (by
        intro k hk
        have hkN : N ≤ k := by
          by_contra hnot
          have hkr : k ∈ Finset.range N := Finset.mem_range.mpr (Nat.lt_of_not_ge hnot)
          exact (Finset.disjoint_left.mp ht hk hkr)
        simpa [dist_eq_norm] using hN k hkN)
  · have : t = ∅ := Finset.not_nonempty_iff_eq_empty.mp hne
    subst t
    simpa using hε

noncomputable def nu (w : Word) : ℤ_[2] := ∑' k, nuTerm w k


def tail (w : Word) : Word := fun k => w (k + 1)

@[simp] lemma bit_tail (w : Word) (k : ℕ) : bit (tail w) k = bit w (k + 1) := rfl

lemma ones_succ (w : Word) (N : ℕ) : ones w (N + 1) = ones w N + bit w N := by
  simp [ones, Finset.sum_range_succ]


def carry (w : Word) : ℕ → ℕ
  | 0 => 0
  | N + 1 => 3 ^ bit w N * carry w N + bit w N * 2 ^ N


def sValue (w : Word) (N : ℕ) : ℚ :=
  ∑ k ∈ Finset.range N,
    ((bit w k * 2 ^ k : ℕ) : ℚ) / ((3 ^ ones w (k + 1) : ℕ) : ℚ)

def pValue (w : Word) (N : ℕ) : ℚ :=
  ((3 ^ ones w N : ℕ) : ℚ) / ((2 ^ N : ℕ) : ℚ)

lemma sValue_succ (w : Word) (N : ℕ) :
    sValue w (N + 1) = sValue w N +
      ((bit w N * 2 ^ N : ℕ) : ℚ) / ((3 ^ ones w (N + 1) : ℕ) : ℚ) := by
  simp [sValue, Finset.sum_range_succ]

lemma carry_eq_three_pow_mul_sValue (w : Word) : ∀ N : ℕ,
    (carry w N : ℚ) = ((3 ^ ones w N : ℕ) : ℚ) * sValue w N := by
  intro N
  induction N with
  | zero => simp [carry, ones, sValue]
  | succ N ih =>
      rw [sValue_succ, carry, ones_succ]
      cases h : w N with
      | false => simp [bit, h, ih]
      | true =>
          simp only [bit, h, ↓reduceIte, pow_one, one_mul, Nat.cast_add,
            Nat.cast_mul, Nat.cast_pow, Nat.cast_ofNat]
          rw [pow_add]
          norm_num
          rw [ih]
          field_simp
          push_cast
          ring

def divScale (w : Word) (N : ℕ) : ℚ :=
  ((3 ^ ones w N + carry w N : ℕ) : ℚ) / (2 ^ N : ℕ)

lemma divScale_eq_pValue_mul_one_add_sValue (w : Word) (N : ℕ) :
    divScale w N = pValue w N * (1 + sValue w N) := by
  rw [divScale, pValue]
  have hc := carry_eq_three_pow_mul_sValue w N
  push_cast at hc ⊢
  rw [hc]
  field_simp

/-- `DIV*`: the word cylinder scale tends to infinity. -/
def DivStar (w : Word) : Prop :=
  Filter.Tendsto (divScale w) Filter.atTop Filter.atTop

noncomputable def runDepth (w : Word) (k : ℕ) : WithTop ℕ := by
  classical
  exact if h : ∃ r : ℕ, bit w (k + r) = 0 then (Nat.find h : WithTop ℕ) else ⊤


def WordIsPd (w : Word) (k : ℕ) : Prop :=
  ∀ j : ℕ,
    (3 : WithTop ℕ) * runDepth w (k + j) ≤
      (3 : WithTop ℕ) * runDepth w k + (2 * j : ℕ)

/-- Word-side H1: depth tends to infinity along present-dominated positions. -/
def WordH1 (w : Word) : Prop :=
  ∀ V : ℕ, ∃ K : ℕ, ∀ k, K ≤ k → WordIsPd w k →
    (V : WithTop ℕ) < runDepth w k


def BinaryDigitNonzero (z : ℤ_[2]) (k : ℕ) : Prop :=
  z.appr (k + 1) ≠ z.appr k

/-- Honest finite binary support, expressed through `PadicInt.appr` differences. -/
def HasFiniteBinarySupport (z : ℤ_[2]) : Prop :=
  ∃ N : ℕ, ∀ k, N ≤ k → ¬ BinaryDigitNonzero z k

lemma finiteBinarySupport_iff_eventually_constant (z : ℤ_[2]) :
    HasFiniteBinarySupport z ↔
      ∃ N : ℕ, ∀ M, N ≤ M → z.appr M = z.appr N := by
  classical
  constructor
  · rintro ⟨N, hN⟩
    refine ⟨N, ?_⟩
    intro M hNM
    obtain ⟨r, rfl⟩ := Nat.exists_eq_add_of_le hNM
    induction r with
    | zero => rfl
    | succ r ih =>
        have hstep := hN (N + r) (Nat.le_add_right N r)
        simp only [BinaryDigitNonzero, not_ne_iff] at hstep
        rw [Nat.add_succ, hstep, ih (Nat.le_add_right N r)]
  · rintro ⟨N, hN⟩
    refine ⟨N, ?_⟩
    intro k hk
    simp only [BinaryDigitNonzero, not_ne_iff]
    rw [hN k hk, hN (k + 1) (Nat.le_trans hk (Nat.le_succ k))]

lemma padicInt_eq_nat_of_eventually_appr_constant {z : ℤ_[2]} {N : ℕ}
    (hN : ∀ M, N ≤ M → z.appr M = z.appr N) :
    z = (z.appr N : ℤ_[2]) := by
  let n := z.appr N
  have hdiv : ∀ m : ℕ, (2 : ℤ_[2]) ^ m ∣ z - (n : ℤ_[2]) := by
    intro m
    let M := max N m
    have hNM : N ≤ M := Nat.le_max_left _ _
    have hmM : m ≤ M := Nat.le_max_right _ _
    have hM : (2 : ℤ_[2]) ^ M ∣ z - (n : ℤ_[2]) := by
      have hs := Ideal.mem_span_singleton.mp (PadicInt.appr_spec M z)
      simpa [n, hN M hNM] using hs
    exact (pow_dvd_pow (2 : ℤ_[2]) hmM).trans hM
  apply eq_of_sub_eq_zero
  apply norm_eq_zero.mp
  apply le_antisymm ?_ (norm_nonneg _)
  by_contra hpos
  have hpositive : 0 < ‖z - (n : ℤ_[2])‖ := lt_of_not_ge hpos
  obtain ⟨m, hm⟩ := PadicInt.exists_pow_neg_lt 2 hpositive
  have hle : ‖z - (n : ℤ_[2])‖ ≤ (2 : ℝ) ^ (-(m : ℤ)) :=
    (PadicInt.norm_le_pow_iff_mem_span_pow _ _).2
      (Ideal.mem_span_singleton.mpr (hdiv m))
  exact (not_lt_of_ge hle) hm

lemma appr_natCast_eq_of_large (n M : ℕ) (hlarge : n < 2 ^ M) :
    PadicInt.appr (n : ℤ_[2]) M = n := by
  have hs := PadicInt.appr_spec M (n : ℤ_[2])
  have hker : (n : ℤ_[2]) -
      (PadicInt.appr (n : ℤ_[2]) M : ℤ_[2]) ∈
      RingHom.ker (PadicInt.toZModPow M) := by
    rw [PadicInt.ker_toZModPow M]
    exact hs
  have hmap : PadicInt.toZModPow M
      ((n : ℤ_[2]) - (PadicInt.appr (n : ℤ_[2]) M : ℤ_[2])) = 0 := hker
  have heq : (n : ZMod (2 ^ M)) =
      (PadicInt.appr (n : ℤ_[2]) M : ZMod (2 ^ M)) := by
    simpa only [map_sub, map_natCast, sub_eq_zero] using hmap
  have hv := congrArg ZMod.val heq
  rw [ZMod.val_natCast, ZMod.val_natCast,
    Nat.mod_eq_of_lt hlarge,
    Nat.mod_eq_of_lt (PadicInt.appr_lt (n : ℤ_[2]) M)] at hv
  exact hv.symm

/-- Vocabulary theorem: finite nonzero binary support is exactly a natural integer. -/
lemma finiteBinarySupport_iff_exists_nat (z : ℤ_[2]) :
    HasFiniteBinarySupport z ↔ ∃ n : ℕ, z = (n : ℤ_[2]) := by
  constructor
  · intro h
    obtain ⟨N, hN⟩ := (finiteBinarySupport_iff_eventually_constant z).1 h
    exact ⟨z.appr N, padicInt_eq_nat_of_eventually_appr_constant hN⟩
  · rintro ⟨n, rfl⟩
    apply (finiteBinarySupport_iff_eventually_constant (n : ℤ_[2])).2
    refine ⟨n, ?_⟩
    intro M hnM
    have hnlt : n < 2 ^ n := Nat.lt_pow_self (by norm_num)
    have hpow : 2 ^ n ≤ 2 ^ M := Nat.pow_le_pow_right (by norm_num) hnM
    have hnltM : n < 2 ^ M := lt_of_lt_of_le hnlt hpow
    rw [appr_natCast_eq_of_large n M hnltM,
      appr_natCast_eq_of_large n n hnlt]


noncomputable def nuPrefix (w : Word) (N : ℕ) : ℤ_[2] :=
  ∑ k ∈ Finset.range N, nuTerm w k

/-- The series prefix is exactly `-C_N 3^{-O_N}` in `ℤ₂`; hence the
series definition of `nu` is the card's prefix-compatible residue limit. -/
lemma nuPrefix_eq_neg_carry (w : Word) : ∀ N : ℕ,
    nuPrefix w N = -(carry w N : ℤ_[2]) *
      ((((threeUnit : ℤ_[2]ˣ)⁻¹ ^ ones w N : ℤ_[2]ˣ) : ℤ_[2])) := by
  intro N
  induction N with
  | zero => simp [nuPrefix, ones, carry]
  | succ N ih =>
      rw [nuPrefix, Finset.sum_range_succ, ← nuPrefix, ih, carry, ones_succ]
      cases h : w N with
      | false => simp [nuTerm, bit, h]
      | true =>
          let u : ℤ_[2] := (((threeUnit : ℤ_[2]ˣ)⁻¹ : ℤ_[2]ˣ) : ℤ_[2])
          have hu : (3 : ℤ_[2]) * u = 1 := by
            dsimp [u]
            rw [← coe_threeUnit]
            norm_cast
            simp
          simp only [bit, h, ↓reduceIte, pow_one, one_mul, Nat.cast_add,
            Nat.cast_mul, Nat.cast_pow, Nat.cast_ofNat, nuTerm]
          rw [ones_succ]
          simp only [bit, h, ↓reduceIte, Nat.cast_one]
          change -(carry w N : ℤ_[2]) * u ^ ones w N +
              (-(1 : ℤ_[2]) * (2 : ℤ_[2]) ^ N * u ^ (ones w N + 1)) =
            -((3 : ℤ_[2]) * (carry w N : ℤ_[2]) + (2 : ℤ_[2]) ^ N) *
              u ^ (ones w N + 1)
          rw [pow_succ]
          calc
            -(carry w N : ℤ_[2]) * u ^ ones w N +
                (-(1 : ℤ_[2]) * (2 : ℤ_[2]) ^ N *
                  (u ^ ones w N * u)) =
              ((3 : ℤ_[2]) * u) * (-(carry w N : ℤ_[2]) * u ^ ones w N) -
                (2 : ℤ_[2]) ^ N * u ^ ones w N * u := by rw [hu, one_mul]; ring
            _ = -((3 : ℤ_[2]) * (carry w N : ℤ_[2]) + (2 : ℤ_[2]) ^ N) *
                (u ^ ones w N * u) := by ring


def Realizes (n : ℕ) (w : Word) : Prop :=
  ∀ k, bit w k = Collatz.parityVec n k


def wordOf (n : ℕ) : Word := fun k => decide (Collatz.parityVec n k = 1)


def TIFStar : Prop :=
  ∀ w : Word, DivStar w → WordH1 w → ¬ HasFiniteBinarySupport (nu w)

/-- L601: L527 is equivalent to the unrestricted tape-infinitude form. -/
def statement : Prop := Collatz.L527.statement ↔ TIFStar


/-- The prefix residues converge to the seed used by `TIFStar`. -/
lemma tendsto_nuPrefix (w : Word) :
    Tendsto (nuPrefix w) atTop (𝓝 (nu w)) := by
  exact (summable_nuTerm w).hasSum.tendsto_sum_nat

end Collatz.L601
