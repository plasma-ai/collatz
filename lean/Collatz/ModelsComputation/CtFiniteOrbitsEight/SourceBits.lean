import Collatz.ModelsComputation.CtFiniteOrbitsEight.SourceDefs

/-!
# Source parameters: the mask and its bits

Part of the eight-generator fragment, in `namespace Collatz.CtFiniteOrbits`,
no claim surface. The elementary consequences of `Good P σ` for the page's
Section 1 (`wiki/research/models_computation/ct_finite_orbits/eight_generators`):
the genuine numerators exceed `d`, the offsets are distinct, increasing and
positive, the set bits of the mask are exactly the offsets (`good_testBit`),
its highest set bit is `H` (`good_testBit_high`, `good_mask_lt`), the mask
program is the list of genuine fractions (`good_maskProg`), and the mask is
even, at least two, with `d ≥ 2` (`good_mask`). Two generic facts about the
mask map close the module: the least applicable set bit (`src_maskPick_eq_some`,
`src_maskPick_eq_none`), and the bits of a sum of distinct powers of two.
-/

namespace Collatz.CtFiniteOrbits

/-! ### Generic facts -/

/-- The set bits of a sum of distinct powers of two are the exponents. -/
lemma src_testBit_sum {L : List ℕ} (hL : L.Pairwise (· < ·)) (r : ℕ) :
    ((L.map (2 ^ ·)).sum).testBit r = true ↔ r ∈ L := by
  rw [← Nat.mem_bitIndices, Nat.bitIndices_sum_map_two_pow (List.sortedLT_iff_pairwise.2 hL)]

/-- The set bits of a number, listed in increasing order. -/
lemma src_filter_range_testBit {L : List ℕ} (hL : L.Pairwise (· < ·)) :
    (List.range (Nat.size (L.map (2 ^ ·)).sum)).filter
      (fun r => ((L.map (2 ^ ·)).sum).testBit r) = L := by
  refine List.Pairwise.eq_of_mem_iff (List.pairwise_lt_range.filter _) hL fun r => ?_
  rw [List.mem_filter, List.mem_range, src_testBit_sum hL]
  refine ⟨fun h => h.2, fun h => ⟨?_, h⟩⟩
  exact Nat.lt_size.2 (Nat.ge_two_pow_of_testBit ((src_testBit_sum hL r).2 h))

/-- Every element of a weakly increasing list is at most its last element. -/
lemma src_le_getLastD {L : List ℕ} {e : ℕ} (hL : (e :: L).Pairwise (· ≤ ·)) :
    ∀ x ∈ e :: L, x ≤ L.getLastD e := by
  induction L generalizing e with
  | nil => simp
  | cons b L ih =>
    rw [List.getLastD_cons]
    have hb := List.pairwise_cons.1 hL
    have ih' := ih hb.2
    intro x hx
    rcases List.mem_cons.1 hx with rfl | hx
    · exact le_trans (hb.1 b (by simp)) (ih' b (by simp))
    · exact ih' x hx

/-- The least set bit `r` of `A` at which `(d + r) / d` applies to `N`. -/
lemma src_maskPick_eq_some {d A N r : ℕ} :
    maskPick d A N = some r ↔ A.testBit r = true ∧ d ∣ (d + r) * N ∧
      ∀ r' < r, A.testBit r' = true → ¬ d ∣ (d + r') * N := by
  unfold maskPick
  rw [List.find?_range_eq_some]
  constructor
  · rintro ⟨h1, -, h3⟩
    simp only [Bool.and_eq_true, decide_eq_true_eq] at h1
    refine ⟨h1.1, h1.2, fun r' hr' hb hd => ?_⟩
    have := h3 r' hr'
    simp [hb, hd] at this
  · rintro ⟨h1, h2, h3⟩
    refine ⟨by simp [h1, h2], List.mem_range.2 (Nat.lt_size.2 (Nat.ge_two_pow_of_testBit h1)),
      fun r' hr' => ?_⟩
    cases hb : A.testBit r' with
    | false => simp
    | true => simp [h3 r' hr' hb]

/-- No set bit of `A` applies to `N`. -/
lemma src_maskPick_eq_none {d A N : ℕ} :
    maskPick d A N = none ↔ ∀ r, A.testBit r = true → ¬ d ∣ (d + r) * N := by
  unfold maskPick
  rw [List.find?_range_eq_none]
  constructor
  · intro h r hb hd
    have := h r (Nat.lt_size.2 (Nat.ge_two_pow_of_testBit hb))
    simp [hb, hd] at this
  · intro h r _
    cases hb : A.testBit r with
    | false => simp
    | true => simp [h r hb]

/-! ### The genuine numerators and offsets -/

section good

variable {P : FracProg} {σ : SrcParams}

/-- The common denominator is positive: `D₀ > 0`. -/
lemma src_D0_pos (hG : Good P σ) : 0 < D0 P := by
  obtain ⟨-, -, -, -, -, -, -, -, -, -, hHD, -⟩ := hG
  rcases Nat.eq_zero_or_pos (D0 P) with h | h
  · simp [srcD, h] at hHD
  · exact h

/-- The common denominator `d` is at least two. -/
lemma src_two_le_d (hG : Good P σ) : 2 ≤ srcD P σ := by
  have hD := src_D0_pos hG
  obtain ⟨-, hp, hq, -⟩ := hG
  have h1 : 1 ≤ D0 P * σ.p ^ (σ.n - 1) := Nat.one_le_iff_ne_zero.2
    (Nat.mul_ne_zero hD.ne' (pow_ne_zero _ hp.ne_zero))
  calc 2 ≤ 1 * σ.q := by simpa using hq.two_le
    _ ≤ srcD P σ := Nat.mul_le_mul_right _ h1

/-- Every genuine numerator exceeds `d`. -/
lemma src_lt_num (hG : Good P σ) : ∀ m ∈ srcNums P σ, srcD P σ < m := by
  obtain ⟨-, -, -, -, -, -, -, hdl, hsort, -⟩ := hG
  intro m hm
  unfold srcNums at hm hsort
  rcases List.mem_cons.1 hm with rfl | hm
  · exact hdl
  · exact hdl.trans (List.rel_of_pairwise_cons hsort hm)

/-- The genuine offsets are strictly increasing. -/
lemma src_offs_pairwise (hG : Good P σ) : (srcOffs P σ).Pairwise (· < ·) := by
  have h := src_lt_num hG
  obtain ⟨-, -, -, -, -, -, -, -, hsort, -⟩ := hG
  unfold srcOffs
  rw [List.pairwise_map]
  refine hsort.imp_of_mem fun {a b} ha hb hab => ?_
  have := h a ha
  have := h b hb
  omega

/-- The offsets begin with the copy's offset `ℓ`. -/
lemma src_offs_eq : srcOffs P σ = (D0 P * σ.p ^ σ.n - srcD P σ) ::
    σ.us.map (fun u => u * σ.q ^ σ.n - srcD P σ) := by
  simp [srcOffs, srcNums, Function.comp_def]

/-- The least offset `ℓ` is the copy's. -/
lemma src_low_eq : srcLow P σ = D0 P * σ.p ^ σ.n - srcD P σ := by
  simp [srcLow, src_offs_eq]

/-- Every offset lies in `[ℓ, H]`. -/
lemma src_offs_bounds (hG : Good P σ) :
    ∀ r ∈ srcOffs P σ, srcLow P σ ≤ r ∧ r ≤ srcHigh P σ := by
  have hs := src_offs_pairwise hG
  rw [src_offs_eq] at hs ⊢
  intro r hr
  refine ⟨?_, ?_⟩
  · rw [src_low_eq]
    rcases List.mem_cons.1 hr with rfl | hr
    · exact le_rfl
    · exact (List.rel_of_pairwise_cons hs hr).le
  · have := src_le_getLastD (hs.imp le_of_lt) r hr
    rw [srcHigh, src_offs_eq, List.getLastD_cons]
    exact this

/-- The highest offset `H` is a genuine offset. -/
lemma src_high_mem : srcHigh P σ ∈ srcOffs P σ := by
  rw [srcHigh, src_offs_eq, List.getLastD_cons]
  exact List.getLastD_mem_cons

/-- The least offset is at least two. -/
lemma src_two_le_low (hG : Good P σ) : 2 ≤ srcLow P σ := by
  have hb := src_offs_bounds hG _ src_high_mem
  obtain ⟨-, -, -, -, -, -, -, hdl, -, hHl, -⟩ := hG
  have : 1 ≤ srcLow P σ := by rw [src_low_eq]; omega
  omega

/-- Every offset is at least two. -/
lemma src_two_le_off (hG : Good P σ) : ∀ r ∈ srcOffs P σ, 2 ≤ r := fun r hr =>
  (src_two_le_low hG).trans (src_offs_bounds hG r hr).1

/-! ### The mask -/

/-- The set bits of the mask are exactly the genuine offsets. -/
theorem good_testBit (hG : Good P σ) (r : ℕ) :
    (srcMask P σ).testBit r = true ↔ r ∈ srcOffs P σ :=
  src_testBit_sum (src_offs_pairwise hG) r

/-- The highest set bit of the mask is `H`. -/
theorem good_testBit_high (hG : Good P σ) : (srcMask P σ).testBit (srcHigh P σ) = true :=
  (good_testBit hG _).2 src_high_mem

/-- The mask lies below `2 ^ (H + 1)`. -/
theorem good_mask_lt (hG : Good P σ) : srcMask P σ < 2 ^ (srcHigh P σ + 1) := by
  refine Nat.lt_pow_two_of_testBit _ fun i hi => ?_
  cases h : (srcMask P σ).testBit i with
  | false => rfl
  | true =>
    have := (src_offs_bounds hG i ((good_testBit hG i).1 h)).2
    omega

/-- The FRACTRAN program of the mask is the list of genuine fractions. -/
theorem good_maskProg (hG : Good P σ) :
    maskProg (srcMask P σ) (srcD P σ) = (srcNums P σ).map (·, srcD P σ) := by
  have h := src_lt_num hG
  unfold maskProg
  rw [show (fun r => (srcMask P σ).testBit r) = fun r =>
      (((srcOffs P σ).map (2 ^ ·)).sum).testBit r from rfl]
  unfold srcMask
  rw [src_filter_range_testBit (src_offs_pairwise hG), srcOffs, List.map_map]
  refine List.map_congr_left fun m hm => ?_
  have := h m hm
  simp only [Function.comp_apply, Prod.mk.injEq, and_true]
  omega

/-- The mask is even and at least two, and `d ≥ 2`. -/
theorem good_mask (hG : Good P σ) :
    Even (srcMask P σ) ∧ 2 ≤ srcMask P σ ∧ 2 ≤ srcD P σ := by
  refine ⟨?_, ?_, src_two_le_d hG⟩
  · have h0 : (srcMask P σ).testBit 0 = false := by
      cases h : (srcMask P σ).testBit 0 with
      | false => rfl
      | true =>
        have := src_two_le_off hG 0 ((good_testBit hG 0).1 h)
        omega
    rw [Nat.testBit_zero] at h0
    simp only [decide_eq_false_iff_not] at h0
    exact Nat.even_iff.2 (by omega)
  · have h := Nat.ge_two_pow_of_testBit (good_testBit_high hG)
    have hH := src_two_le_off hG _ src_high_mem
    calc 2 ≤ 2 ^ srcHigh P σ := by
          calc 2 = 2 ^ 1 := rfl
            _ ≤ 2 ^ srcHigh P σ := Nat.pow_le_pow_right (by norm_num) (by omega)
      _ ≤ srcMask P σ := h

end good

end Collatz.CtFiniteOrbits
