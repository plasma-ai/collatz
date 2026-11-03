import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.Sim

/-!
# The action of the compiled word

Part of the L977 fragment landing, in `namespace Collatz.CtCycleFiniteness`,
not a claim surface. With codes `2i + Mod y` (state `i`, payload `y`, positive
copy) and `2i + 1 + Mod y` (negative copy), the letters of `A` are class
transpositions with pairwise disjoint supports (`valid_letter`,
`pairwise_A`), and the compiled word acts as Lemma 2.2 of the card's proof
states: it runs `hatT` forwards on the positive copy (`eval_pos`), backwards on
the negative copy (`eval_neg_image`), sends a negative-copy point without a
preimage to the positive copy (`eval_neg_free`) and fixes the unused codes
(`eval_unused`).
-/

namespace Collatz.CtCycleFiniteness

variable {P : List ℕ} {odd : Bool} {M : Machine}

/-- A configuration reading a residue's pattern. -/
def cOf (P : List ℕ) (odd : Bool) (r : ℕ) : Fin P.length → ℕ :=
  fun j => if P[j] ∣ eN odd r then 1 else 0

lemma pattern_cOf (r : ℕ) : pattern (cOf P odd r) = patN P odd r := by
  apply List.ext_getElem
  · simp [pattern, patN]
  · intro n h₁ h₂
    simp only [pattern, patN, cOf, List.getElem_ofFn, List.getElem_map, Fin.getElem_fin]
    split_ifs with hd <;> simp [hd]

/-- Codes in a class of modulus a multiple of `Mod` have a fixed residue mod `Mod`. -/
lemma emod_of_inClass {Mod a b E : ℕ} {x : ℤ} (ha : a < Mod)
    (hx : InClass (a + Mod * b) (Mod * E) x) : x % (Mod : ℤ) = a := by
  unfold InClass at hx
  have hdvd : (Mod : ℤ) ∣ ((Mod * E : ℕ) : ℤ) := ⟨E, by push_cast; ring⟩
  rw [← Int.emod_emod_of_dvd x hdvd, hx]
  push_cast
  rw [Int.add_mul_emod_self_left]
  exact Int.emod_eq_of_lt (by omega) (by exact_mod_cast ha)

/-- The standing hypotheses on the modulus of the copy codes. -/
structure ModOK (Mod s : ℕ) : Prop where
  pos : 0 < Mod
  even : 2 ∣ Mod
  room : 2 * s ≤ Mod

lemma ModOK.two_lt {Mod s i : ℕ} (hM : ModOK Mod s) (hi : i < s) : 2 * i < Mod := by
  have := hM.room; omega

lemma ModOK.two_succ_lt {Mod s i : ℕ} (hM : ModOK Mod s) (hi : i < s) : 2 * i + 1 < Mod := by
  have := hM.room; omega

/-- A class transposition undoes itself on its support. -/
lemma apply1_apply1 {l : Letter} (hl : l.Valid) {x : ℤ} (hx : l.Supp x) :
    apply1 l (apply1 l x) = x := by
  rcases hx with hx | hx
  · rw [eq_add_mul_div hx, apply1_add_mul₁ hl, apply1_add_mul₂ hl]
  · rw [eq_add_mul_div hx, apply1_add_mul₂ hl, apply1_add_mul₁ hl]

/-- Codes below `Mod` and payloads are read off an integer uniquely. -/
lemma code_inj {Mod a a' : ℕ} {y y' : ℤ} (ha : a < Mod) (ha' : a' < Mod)
    (h : (a : ℤ) + Mod * y = a' + Mod * y') : a = a' ∧ y = y' := by
  have hM : (0 : ℤ) < Mod := by omega
  have e₁ : ((a : ℤ) + Mod * y) % Mod = a := by
    rw [Int.add_mul_emod_self_left]; exact Int.emod_eq_of_lt (by omega) (by exact_mod_cast ha)
  have e₂ : ((a' : ℤ) + Mod * y') % Mod = a' := by
    rw [Int.add_mul_emod_self_left]; exact Int.emod_eq_of_lt (by omega) (by exact_mod_cast ha')
  rw [h] at e₁
  have haa : a = a' := by exact_mod_cast e₁.symm.trans e₂
  subst haa
  refine ⟨rfl, ?_⟩
  have := add_left_cancel h
  exact mul_left_cancel₀ hM.ne' this

/-- The copy swap of state `i`. -/
def bLetter (Mod i : ℕ) : Letter := (2 * i, Mod, 2 * i + 1, Mod)

lemma valid_bLetter {Mod s i : ℕ} (hM : ModOK Mod s) (hi : i < s) : (bLetter Mod i).Valid := by
  refine ⟨hM.pos, hM.two_lt hi, hM.pos, hM.two_succ_lt hi, ?_⟩
  rintro x ⟨h₁, h₂⟩
  unfold InClass at h₁ h₂
  simp only [bLetter] at h₁ h₂
  rw [h₁] at h₂
  push_cast at h₂
  omega

namespace Setup

variable (h : Setup P odd M)
include h

lemma pick_res {i : ℕ} (hi : i < M.1) (r : ℕ) :
    pick M.2 i (patN P odd r) ∈ M.2 ∧ (pick M.2 i (patN P odd r)).src = i ∧
      (pick M.2 i (patN P odd r)).pat = patN P odd r := by
  have := pick_spec h.cd hi (cOf P odd r)
  rwa [pattern_cOf] at this

lemma tgt_lt {i : ℕ} (hi : i < M.1) (r : ℕ) : (pick M.2 i (patN P odd r)).tgt < M.1 :=
  (h.wf _ (h.pick_res hi r).1).2.1

/-- A decrement's prime divides the payload value of the residues it is taken at. -/
lemma divP_dvd_eN {i : ℕ} (hi : i < M.1) (r : ℕ) :
    (pick M.2 i (patN P odd r)).divP P ∣ eN odd r := by
  obtain ⟨hmem, -, hpat⟩ := h.pick_res hi r
  obtain ⟨-, -, hctr, -, -, hdec⟩ := h.wf _ hmem
  set ι := pick M.2 i (patN P odd r)
  unfold Instr.divP
  split_ifs with h0
  · have hg := hdec h0
    rw [hpat] at hg
    have hl : ι.ctr < (patN P odd r).length := by simpa [patN] using hctr
    rw [List.getD_eq_getElem _ _ hl] at hg
    simp only [patN, List.getElem_map, decide_eq_true_eq] at hg
    rwa [List.getD_eq_getElem _ _ hctr]
  · exact one_dvd _

/-- The branch of a residue's instruction, on an integer of that residue. -/
lemma hatT_res {i : ℕ} (hi : i < M.1) (y : ℤ) :
    hatT P odd M (i, y) =
      ((pick M.2 i (patN P odd (y % (P.prod : ℤ)).toNat)).tgt,
        branchN P odd (pick M.2 i (patN P odd (y % (P.prod : ℤ)).toNat))
            (y % (P.prod : ℤ)).toNat +
          modD P (pick M.2 i (patN P odd (y % (P.prod : ℤ)).toNat)) * (y / P.prod)) := by
  have hD : (0 : ℤ) < P.prod := by exact_mod_cast prod_pos h.prime
  have hr0 : 0 ≤ y % (P.prod : ℤ) := Int.emod_nonneg _ hD.ne'
  set r := (y % (P.prod : ℤ)).toNat with hr
  have hrc : (r : ℤ) = y % P.prod := Int.toNat_of_nonneg hr0
  have hpat : patZ P odd y = patN P odd r := by rw [patZ_emod, ← hrc, patZ_natCast]
  have hy : y = (r : ℤ) + P.prod * (y / P.prod) := by
    rw [hrc]; have := Int.emod_add_ediv_mul y (P.prod : ℤ); linarith
  simp only [hatT, hpat]
  refine Prod.ext rfl ?_
  show branchZ P odd _ y = _
  conv_lhs => rw [hy]
  rw [branchZ_add_mul h.prime _ (by rw [eZ_natCast]; exact_mod_cast h.divP_dvd_eN hi r),
    branchZ_natCast]

lemma hatT_fst_lt {i : ℕ} (hi : i < M.1) (y : ℤ) : (hatT P odd M (i, y)).1 < M.1 := by
  rw [h.hatT_res hi]; exact h.tgt_lt hi _

/-- A zero payload value stays zero (in odd mode there is none). -/
lemma hatT_eZ_zero {i : ℕ} {y : ℤ} (hy : eZ odd y = 0) : eZ odd (hatT P odd M (i, y)).2 = 0 := by
  cases odd with
  | true =>
    exfalso
    simp only [eZ, mult, off, ↓reduceIte] at hy
    omega
  | false =>
    simp only [hatT, branchZ, hy, mul_zero, Int.zero_ediv]
    simp [eZ, mult, off]

lemma residue_lt (y : ℤ) : (y % (P.prod : ℤ)).toNat < P.prod := by
  have hD : (0 : ℤ) < P.prod := by exact_mod_cast prod_pos h.prime
  have := Int.emod_lt_of_pos y hD
  have := Int.emod_nonneg y hD.ne'
  omega

variable {Mod : ℕ} (hM : ModOK Mod M.1)
include hM

/-- The letters of `A` are class transpositions. -/
lemma valid_letter {i r : ℕ} (hi : i < M.1) (hr : r < P.prod) :
    (letter P odd Mod M.2 i r).Valid := by
  have hD := prod_pos h.prime
  set ι := pick M.2 i (patN P odd r)
  have ht := h.tgt_lt hi r
  have hb := branchN_lt h.prime ι hr (h.divP_dvd_eN hi r)
  have hmD := modD_pos h.prime ι
  have hpos := hM.pos
  refine ⟨Nat.mul_pos hpos hD, ?_, Nat.mul_pos hpos hmD, ?_, ?_⟩
  · show 2 * i + Mod * r < Mod * P.prod
    have := hM.two_lt hi
    nlinarith
  · show 2 * ι.tgt + 1 + Mod * branchN P odd ι r < Mod * modD P ι
    have := hM.two_succ_lt ht
    nlinarith
  · rintro x ⟨h₁, h₂⟩
    have e₁ := emod_of_inClass (hM.two_lt hi) h₁
    have e₂ := emod_of_inClass (hM.two_succ_lt ht) h₂
    rw [e₁] at e₂
    obtain ⟨m, hm⟩ := hM.even
    omega

/-- The letter of `(i, r)` sends the positive-copy code of a payload of
residue `r` to the negative-copy code of its `hatT` image. -/
lemma apply_letter_pos {i : ℕ} (hi : i < M.1) (y : ℤ) :
    apply1 (letter P odd Mod M.2 i (y % (P.prod : ℤ)).toNat) (2 * i + Mod * y) =
      2 * (hatT P odd M (i, y)).1 + 1 + Mod * (hatT P odd M (i, y)).2 := by
  have hD : (0 : ℤ) < P.prod := by exact_mod_cast prod_pos h.prime
  set r := (y % (P.prod : ℤ)).toNat with hr
  have hrc : (r : ℤ) = y % P.prod := Int.toNat_of_nonneg (Int.emod_nonneg _ hD.ne')
  have hrlt : r < P.prod := by
    have := Int.emod_lt_of_pos y hD
    omega
  have hv := h.valid_letter hM hi hrlt
  have hy : (2 * i : ℤ) + Mod * y =
      ((2 * i + Mod * r : ℕ) : ℤ) + ((Mod * P.prod : ℕ) : ℤ) * (y / P.prod) := by
    have := Int.emod_add_ediv_mul y (P.prod : ℤ)
    rw [← hrc] at this
    simp only [Nat.cast_add, Nat.cast_mul, Nat.cast_ofNat]
    linear_combination (-(Mod : ℤ)) * this
  rw [hy]
  have := apply1_add_mul₁ hv (y / P.prod)
  simp only [letter] at this ⊢
  rw [this, h.hatT_res hi y, ← hr]
  simp only [Nat.cast_add, Nat.cast_mul, Nat.cast_ofNat, Nat.cast_one]
  ring

/-- A code in the target class of the letter of `(i, r)` is the image of a
payload of residue `r`. -/
lemma second_class {i r : ℕ} (hi : i < M.1) (hr : r < P.prod) {x : ℤ}
    (hx : InClass (letter P odd Mod M.2 i r).2.2.1 (letter P odd Mod M.2 i r).2.2.2 x) :
    ∃ y : ℤ, y % (P.prod : ℤ) = r ∧
      x = 2 * (hatT P odd M (i, y)).1 + 1 + Mod * (hatT P odd M (i, y)).2 ∧
      apply1 (letter P odd Mod M.2 i r) x = 2 * i + Mod * y := by
  have hD : (0 : ℤ) < P.prod := by exact_mod_cast prod_pos h.prime
  have hv := h.valid_letter hM hi hr
  have hx' := eq_add_mul_div hx
  set n := (x - (letter P odd Mod M.2 i r).2.2.1) / (letter P odd Mod M.2 i r).2.2.2
  refine ⟨r + P.prod * n, ?_, ?_, ?_⟩
  · rw [Int.add_mul_emod_self_left]
    exact Int.emod_eq_of_lt (by omega) (by exact_mod_cast hr)
  · have hres : ((r + P.prod * n) % (P.prod : ℤ)).toNat = r := by
      rw [Int.add_mul_emod_self_left, Int.emod_eq_of_lt (by omega) (by exact_mod_cast hr)]
      simp
    rw [h.hatT_res hi, hres, show (r + P.prod * n) / (P.prod : ℤ) = n by
      rw [Int.add_mul_ediv_left _ _ hD.ne', Int.ediv_eq_zero_of_lt (by omega) (by exact_mod_cast hr)]
      ring]
    conv_lhs => rw [hx']
    simp only [letter, Nat.cast_add, Nat.cast_mul, Nat.cast_ofNat, Nat.cast_one]
    ring
  · conv_lhs => rw [hx']
    rw [apply1_add_mul₂ hv]
    simp only [letter, Nat.cast_add, Nat.cast_mul, Nat.cast_ofNat]
    ring

lemma first_class {i : ℕ} (hi : i < M.1) (y : ℤ) :
    InClass (letter P odd Mod M.2 i (y % (P.prod : ℤ)).toNat).1
      (letter P odd Mod M.2 i (y % (P.prod : ℤ)).toNat).2.1 (2 * i + Mod * y) := by
  have hD : (0 : ℤ) < P.prod := by exact_mod_cast prod_pos h.prime
  have hrc : ((y % (P.prod : ℤ)).toNat : ℤ) = y % P.prod :=
    Int.toNat_of_nonneg (Int.emod_nonneg _ hD.ne')
  have hv := h.valid_letter hM hi (h.residue_lt y)
  have hy : (2 * i : ℤ) + Mod * y = ((letter P odd Mod M.2 i (y % (P.prod : ℤ)).toNat).1 : ℤ) +
      ((letter P odd Mod M.2 i (y % (P.prod : ℤ)).toNat).2.1 : ℤ) * (y / P.prod) := by
    simp only [letter, Nat.cast_add, Nat.cast_mul, Nat.cast_ofNat, hrc]
    have := Int.emod_add_ediv_mul y (P.prod : ℤ)
    linear_combination (-(Mod : ℤ)) * this
  rw [hy]
  exact inClass_add_mul hv.2.1 _

/-- Letters of `A` for different (state, residue) pairs have disjoint supports. -/
lemma letter_disjoint {i₁ r₁ i₂ r₂ : ℕ} (hi₁ : i₁ < M.1) (hi₂ : i₂ < M.1) (hr₁ : r₁ < P.prod)
    (hr₂ : r₂ < P.prod) (hne : (i₁, r₁) ≠ (i₂, r₂)) :
    SuppDisjoint (letter P odd Mod M.2 i₁ r₁) (letter P odd Mod M.2 i₂ r₂) := by
  have hv₁ := h.valid_letter hM hi₁ hr₁
  have hv₂ := h.valid_letter hM hi₂ hr₂
  have ht₁ := h.tgt_lt hi₁ r₁
  have ht₂ := h.tgt_lt hi₂ r₂
  obtain ⟨m, hm⟩ := hM.even
  -- two target classes never meet: their meeting point would have two preimages
  have key : ∀ x : ℤ, InClass (letter P odd Mod M.2 i₁ r₁).2.2.1 (letter P odd Mod M.2 i₁ r₁).2.2.2 x →
      InClass (letter P odd Mod M.2 i₂ r₂).2.2.1 (letter P odd Mod M.2 i₂ r₂).2.2.2 x →
      eZ odd (x / Mod) ≠ 0 → False := by
    intro x hx₁ hx₂ hz
    obtain ⟨y₁, hy₁r, hx₁e, -⟩ := h.second_class hM hi₁ hr₁ hx₁
    obtain ⟨y₂, hy₂r, hx₂e, -⟩ := h.second_class hM hi₂ hr₂ hx₂
    have hlt₁ := hM.two_succ_lt (h.hatT_fst_lt hi₁ y₁)
    have hlt₂ := hM.two_succ_lt (h.hatT_fst_lt hi₂ y₂)
    have hc : (((2 * (hatT P odd M (i₁, y₁)).1 + 1 : ℕ) : ℤ) + Mod * (hatT P odd M (i₁, y₁)).2) =
        ((2 * (hatT P odd M (i₂, y₂)).1 + 1 : ℕ) : ℤ) + Mod * (hatT P odd M (i₂, y₂)).2 := by
      push_cast; rw [← hx₁e, ← hx₂e]
    obtain ⟨hs, hp⟩ := code_inj hlt₁ hlt₂ hc
    have hxy : x / Mod = (hatT P odd M (i₁, y₁)).2 := by
      rw [hx₁e]
      have hM0 : (Mod : ℤ) ≠ 0 := by have := hM.pos; omega
      rw [show (2 * ((hatT P odd M (i₁, y₁)).1 : ℤ) + 1 + Mod * (hatT P odd M (i₁, y₁)).2) =
        ((2 * (hatT P odd M (i₁, y₁)).1 + 1 : ℕ) : ℤ) + Mod * (hatT P odd M (i₁, y₁)).2 by push_cast; ring,
        Int.add_mul_ediv_left _ _ hM0, Int.ediv_eq_zero_of_lt (by omega) (by exact_mod_cast hlt₁)]
      ring
    rw [hxy] at hz
    have hz₁ : eZ odd y₁ ≠ 0 := fun h0 => hz (h.hatT_eZ_zero h0)
    have hz₂ : eZ odd y₂ ≠ 0 := by
      rw [hp] at hz
      exact fun h0 => hz (h.hatT_eZ_zero h0)
    have hT : hatT P odd M (i₁, y₁) = hatT P odd M (i₂, y₂) := by
      refine Prod.ext (by omega) hp
    obtain ⟨rfl, rfl⟩ := h.hatT_inj hi₁ hi₂ hz₁ hz₂ hT
    apply hne
    rw [hy₂r] at hy₁r
    exact Prod.ext rfl (by exact_mod_cast hy₁r.symm)
  rintro x ⟨hx₁ | hx₁, hx₂ | hx₂⟩
  · -- two source classes: same code and residue
    have e₁ := eq_add_mul_div hx₁
    have e₂ := eq_add_mul_div hx₂
    simp only [letter] at e₁ e₂
    have hc : (((2 * i₁ : ℕ) : ℤ) + Mod * ((r₁ : ℤ) + P.prod * ((x - ↑(2 * i₁ + Mod * r₁)) /
        ↑(Mod * P.prod)))) = ((2 * i₂ : ℕ) : ℤ) + Mod * ((r₂ : ℤ) + P.prod *
        ((x - ↑(2 * i₂ + Mod * r₂)) / ↑(Mod * P.prod))) := by
      simp only [Nat.cast_add, Nat.cast_mul, Nat.cast_ofNat] at e₁ e₂ ⊢
      linear_combination e₂ - e₁
    obtain ⟨hi, hr⟩ := code_inj (hM.two_lt hi₁) (hM.two_lt hi₂) hc
    have hD : (0 : ℤ) < P.prod := by exact_mod_cast prod_pos h.prime
    have hr' := congrArg (· % (P.prod : ℤ)) hr
    simp only [Int.add_mul_emod_self_left] at hr'
    rw [Int.emod_eq_of_lt (by omega) (by exact_mod_cast hr₁),
      Int.emod_eq_of_lt (by omega) (by exact_mod_cast hr₂)] at hr'
    exact hne (Prod.ext (by omega) (by exact_mod_cast hr'))
  · -- a source class and a target class: different copies
    have e₁ := emod_of_inClass (hM.two_lt hi₁) hx₁
    have e₂ := emod_of_inClass (hM.two_succ_lt ht₂) hx₂
    omega
  · have e₁ := emod_of_inClass (hM.two_succ_lt ht₁) hx₁
    have e₂ := emod_of_inClass (hM.two_lt hi₂) hx₂
    omega
  · -- two target classes: shift to a point of nonzero payload value, then `key`
    by_cases hz : eZ odd (x / Mod) = 0
    · set E₁ := (letter P odd Mod M.2 i₁ r₁).2.2.2
      set E₂ := (letter P odd Mod M.2 i₂ r₂).2.2.2
      have hE₁ : E₁ = Mod * modD P (pick M.2 i₁ (patN P odd r₁)) := rfl
      have hE₂ : E₂ = Mod * modD P (pick M.2 i₂ (patN P odd r₂)) := rfl
      set d₁ := modD P (pick M.2 i₁ (patN P odd r₁))
      set d₂ := modD P (pick M.2 i₂ (patN P odd r₂))
      have hd₁ := modD_pos h.prime (pick M.2 i₁ (patN P odd r₁))
      have hd₂ := modD_pos h.prime (pick M.2 i₂ (patN P odd r₂))
      have hx₁' : InClass (letter P odd Mod M.2 i₁ r₁).2.2.1 E₁ (x + Mod * (d₁ * d₂)) := by
        unfold InClass at hx₁ ⊢
        rw [hE₁, show x + (Mod : ℤ) * (d₁ * d₂) = x + ((Mod * d₁ : ℕ) : ℤ) * d₂ by push_cast; ring,
          Int.add_mul_emod_self_left]
        exact hx₁
      have hx₂' : InClass (letter P odd Mod M.2 i₂ r₂).2.2.1 E₂ (x + Mod * (d₁ * d₂)) := by
        unfold InClass at hx₂ ⊢
        rw [hE₂, show x + (Mod : ℤ) * (d₁ * d₂) = x + ((Mod * d₂ : ℕ) : ℤ) * d₁ by push_cast; ring,
          Int.add_mul_emod_self_left]
        exact hx₂
      refine key _ hx₁' hx₂' ?_
      have hM0 : (Mod : ℤ) ≠ 0 := by have := hM.pos; omega
      rw [Int.add_mul_ediv_left _ _ hM0]
      simp only [eZ] at hz ⊢
      have := mult_pos (odd := odd)
      have : (0 : ℤ) < (d₁ : ℤ) * d₂ := by positivity
      nlinarith
    · exact key x hx₁ hx₂ hz

lemma valid_A : ValidWord (lettersA P odd Mod M) := by
  intro l hl
  simp only [lettersA, List.mem_flatMap, List.mem_map, List.mem_range] at hl
  obtain ⟨i, hi, r, hr, rfl⟩ := hl
  exact h.valid_letter hM hi hr

lemma pairwise_A : (lettersA P odd Mod M).Pairwise SuppDisjoint := by
  unfold lettersA
  rw [List.pairwise_flatMap]
  refine ⟨fun i hi => ?_, ?_⟩
  · rw [List.pairwise_map]
    refine (List.pairwise_lt_range (n := P.prod)).imp_of_mem ?_
    intro r₁ r₂ hr₁ hr₂ hlt
    rw [List.mem_range] at hi hr₁ hr₂
    exact h.letter_disjoint hM hi hi hr₁ hr₂ (by simp; omega)
  · refine (List.pairwise_lt_range (n := M.1)).imp_of_mem ?_
    intro i₁ i₂ hi₁ hi₂ hlt l₁ hl₁ l₂ hl₂
    rw [List.mem_range] at hi₁ hi₂
    simp only [List.mem_map, List.mem_range] at hl₁ hl₂
    obtain ⟨r₁, hr₁, rfl⟩ := hl₁
    obtain ⟨r₂, hr₂, rfl⟩ := hl₂
    exact h.letter_disjoint hM hi₁ hi₂ hr₁ hr₂ (by simp; omega)

omit h in
lemma valid_B : ValidWord (lettersB Mod M.1) := by
  intro l hl
  simp only [lettersB, List.mem_map, List.mem_range] at hl
  obtain ⟨i, hi, rfl⟩ := hl
  exact valid_bLetter hM hi

omit h hM in
lemma pairwise_B : (lettersB Mod M.1).Pairwise SuppDisjoint := by
  unfold lettersB
  rw [List.pairwise_map]
  refine (List.pairwise_lt_range (n := M.1)).imp_of_mem ?_
  intro i₁ i₂ hi₁ hi₂ hlt x hx
  obtain ⟨h₁, h₂⟩ := hx
  unfold Letter.Supp InClass at h₁ h₂
  push_cast at h₁ h₂
  omega

omit h hM in
lemma mem_B {j : ℕ} (hj : j < M.1) : bLetter Mod j ∈ lettersB Mod M.1 := by
  simp only [lettersB, List.mem_map, List.mem_range]
  exact ⟨j, hj, rfl⟩

omit hM in
lemma mem_A {i : ℕ} (hi : i < M.1) (y : ℤ) :
    letter P odd Mod M.2 i (y % (P.prod : ℤ)).toNat ∈ lettersA P odd Mod M := by
  simp only [lettersA, List.mem_flatMap, List.mem_map, List.mem_range]
  exact ⟨i, hi, _, h.residue_lt y, rfl⟩

omit h in
/-- `B` sends a negative-copy code to the positive copy. -/
lemma eval_B_neg {j : ℕ} (hj : j < M.1) (y : ℤ) :
    eval (lettersB Mod M.1) (2 * j + 1 + Mod * y) = 2 * j + Mod * y := by
  have hv := valid_bLetter hM hj
  have hx : (2 * (j : ℤ) + 1 + Mod * y) = ((bLetter Mod j).2.2.1 : ℤ) + (bLetter Mod j).2.2.2 * y := by
    simp [bLetter]
  have hs : (bLetter Mod j).Supp (2 * j + 1 + Mod * y) := by
    rw [hx]; exact Or.inr (inClass_add_mul hv.2.2.2.1 y)
  rw [eval_of_mem_supp (valid_B hM) (pairwise_B) (mem_B hj) hs, hx,
    apply1_add_mul₂ hv]
  simp [bLetter]

omit h in
/-- `B` sends a positive-copy code to the negative copy. -/
lemma eval_B_pos {i : ℕ} (hi : i < M.1) (y : ℤ) :
    eval (lettersB Mod M.1) (2 * i + Mod * y) = 2 * i + 1 + Mod * y := by
  have hv := valid_bLetter hM hi
  have hx : (2 * (i : ℤ) + Mod * y) = ((bLetter Mod i).1 : ℤ) + (bLetter Mod i).2.1 * y := by
    simp [bLetter]
  have hs : (bLetter Mod i).Supp (2 * i + Mod * y) := by
    rw [hx]; exact Or.inl (inClass_add_mul hv.2.1 y)
  rw [eval_of_mem_supp (valid_B hM) (pairwise_B) (mem_B hi) hs, hx,
    apply1_add_mul₁ hv]
  simp [bLetter]

/-- The word runs `hatT` forwards on the positive copy. -/
lemma eval_pos {i : ℕ} (hi : i < M.1) (y : ℤ) :
    eval (compileWith P odd Mod M) (2 * i + Mod * y) =
      2 * (hatT P odd M (i, y)).1 + Mod * (hatT P odd M (i, y)).2 := by
  unfold compileWith
  rw [eval_append]
  have hA : eval (lettersA P odd Mod M) (2 * i + Mod * y) =
      2 * (hatT P odd M (i, y)).1 + 1 + Mod * (hatT P odd M (i, y)).2 := by
    rw [eval_of_mem_supp (h.valid_A hM) (h.pairwise_A hM) (h.mem_A hi y)
      (Or.inl (h.first_class hM hi y))]
    exact h.apply_letter_pos hM hi y
  rw [hA]
  exact eval_B_neg hM (h.hatT_fst_lt hi y) _

/-- The word runs `hatT` backwards on the images in the negative copy. -/
lemma eval_neg_image {i : ℕ} (hi : i < M.1) (y : ℤ) :
    eval (compileWith P odd Mod M)
        (2 * (hatT P odd M (i, y)).1 + 1 + Mod * (hatT P odd M (i, y)).2) =
      2 * i + 1 + Mod * y := by
  unfold compileWith
  rw [eval_append]
  have hv := h.valid_letter hM hi (h.residue_lt y)
  have hs₁ : (letter P odd Mod M.2 i (y % (P.prod : ℤ)).toNat).Supp (2 * i + Mod * y) :=
    Or.inl (h.first_class hM hi y)
  have hpos := h.apply_letter_pos hM hi y
  have hs₂ : (letter P odd Mod M.2 i (y % (P.prod : ℤ)).toNat).Supp
      (2 * (hatT P odd M (i, y)).1 + 1 + Mod * (hatT P odd M (i, y)).2) := by
    rw [← hpos]; exact supp_apply1 hv hs₁
  rw [eval_of_mem_supp (h.valid_A hM) (h.pairwise_A hM) (h.mem_A hi y) hs₂, ← hpos,
    apply1_apply1 hv hs₁]
  exact eval_B_pos hM hi y

/-- A negative-copy code that is no image of `hatT` moves to the positive copy. -/
lemma eval_neg_free {j : ℕ} (hj : j < M.1) (y' : ℤ)
    (hfree : ∀ i < M.1, ∀ y : ℤ, hatT P odd M (i, y) ≠ (j, y')) :
    eval (compileWith P odd Mod M) (2 * j + 1 + Mod * y') = 2 * j + Mod * y' := by
  unfold compileWith
  rw [eval_append]
  have hA : eval (lettersA P odd Mod M) (2 * j + 1 + Mod * y') = 2 * j + 1 + Mod * y' := by
    refine eval_of_not_supp fun l hl hs => ?_
    simp only [lettersA, List.mem_flatMap, List.mem_map, List.mem_range] at hl
    obtain ⟨i, hi, r, hr, rfl⟩ := hl
    have hx : (2 * (j : ℤ) + 1 + Mod * y') = ((2 * j + 1 : ℕ) : ℤ) + Mod * y' := by push_cast; ring
    rcases hs with hs | hs
    · have e := emod_of_inClass (hM.two_lt hi) hs
      rw [hx, Int.add_mul_emod_self_left,
        Int.emod_eq_of_lt (by omega) (by exact_mod_cast hM.two_succ_lt hj)] at e
      obtain ⟨m, hm⟩ := hM.even
      omega
    · obtain ⟨y, -, hxy, -⟩ := h.second_class hM hi hr hs
      have hlt := hM.two_succ_lt (h.hatT_fst_lt hi y)
      rw [hx] at hxy
      have hc : ((2 * j + 1 : ℕ) : ℤ) + Mod * y' =
          ((2 * (hatT P odd M (i, y)).1 + 1 : ℕ) : ℤ) + Mod * (hatT P odd M (i, y)).2 := by
        rw [hxy]; push_cast; ring
      obtain ⟨hs', hp'⟩ := code_inj (hM.two_succ_lt hj) hlt hc
      exact hfree i hi y (Prod.ext (by omega) hp'.symm)
  rw [hA]
  exact eval_B_neg hM hj y'

/-- The word fixes every integer with an unused code. -/
lemma eval_unused {c : ℕ} (hc₁ : 2 * M.1 ≤ c) (hc₂ : c < Mod) (y : ℤ) :
    eval (compileWith P odd Mod M) (c + Mod * y) = c + Mod * y := by
  have hres : ((c : ℤ) + Mod * y) % Mod = c := by
    rw [Int.add_mul_emod_self_left]; exact Int.emod_eq_of_lt (by omega) (by exact_mod_cast hc₂)
  unfold compileWith
  rw [eval_append]
  have hA : eval (lettersA P odd Mod M) (c + Mod * y) = c + Mod * y := by
    refine eval_of_not_supp fun l hl hs => ?_
    simp only [lettersA, List.mem_flatMap, List.mem_map, List.mem_range] at hl
    obtain ⟨i, hi, r, hr, rfl⟩ := hl
    rcases hs with hs | hs
    · have e := emod_of_inClass (hM.two_lt hi) hs
      omega
    · have e := emod_of_inClass (hM.two_succ_lt (h.tgt_lt hi r)) hs
      have := h.tgt_lt hi r
      omega
  rw [hA]
  refine eval_of_not_supp fun l hl hs => ?_
  simp only [lettersB, List.mem_map, List.mem_range] at hl
  obtain ⟨i, hi, rfl⟩ := hl
  unfold Letter.Supp InClass at hs
  push_cast at hs
  omega

end Setup

end Collatz.CtCycleFiniteness
