/-
Collatz/G2Divergence/L34_GhostRayDivergence/Proof.lean -- proof of claim L34.

Wiki claim: wiki/theory/g2_divergence/b2/L34_ghost_ray_divergence (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Ray recurrences: the ceilings `⌈3e/2⌉`, `⌈e/2⌉` are the integer steps
  `stepE` (`rayE_succ`, `dSeq_succ`), with the real bounds `stepE_ge` and
  `stepE_le` and `1 ≤ e_t` (`rayE_pos`); the ray `d` of S* is the ray of
  the one-letter word `1` (`dSeq_eq_rayE`).
* Expanding words: a window of `i` steps multiplies the size by at least the
  product of the multipliers (`window_ge`); over a block of `p` steps this
  is `3^a 2^(-p)` (`block_ge`, `start_ge`), and inside a block the size
  never falls below `2^(-(p-a))` of the block start (`inblock_ge`).
* Counting: a ray point of size `≤ N` lies in a block of index at most
  `log(2^(p-a) N) / log(ratio)` (`ray_subset`, `ghostCount_le`), whence the
  explicit bound, finiteness and divergence (`ray_finite`, `tendsto_rayE`).
* Membership: `exists_member` adjoins any ray with the Ax1/Ax3 ghost budget
  to the genuine map as a class-A member, the integer part being Lemma M of
  L33 (`integer_part`, `count_adj`); the constants `(10, 1, 12)` and
  `(60, 1, 60)` come from `ghostCount_dSeq`, `ghostCount_u110` and the
  certificates `(3/2)^5 ≥ e^2`, `(9/8)^17 ≥ e^2` (`two_le_mul_log`,
  `exp_two_lt`); the u-dependent budget is `ghostCount_sqrt`.
* Parts (a)-(c): `part_a`, `part_b` (the growth `d_m ≥ 4 (5/4)^m`, the
  constant itinerary) and `part_c` (L32's statistics at S*, by
  `Collatz.L32.claim`).
* Part (d), non-uniformity: `exists_above`/`exists_near_one` (irrationality
  of `log 3 / log 2` and a Dirichlet approximation from above) give
  zeros-first expanding words `0^q 1^a` with ratio arbitrarily near 1; their
  block minima obey `m_{t+1} ≤ r (m_t + 1) + 1` (`zf_step`, `geom_aux`), so
  `breach` finds an `N` with ghost count above `C sqrt N`, contradicting
  Ax1 for any `C0` (`nonuniform`); `unbounded` is the blow-up of
  `p / log(ratio)`.
-/
import Collatz.G2Divergence.L34_GhostRayDivergence.Statement
import Collatz.G2Divergence.L33_TminusCycleExclusionKill.Proof

namespace Collatz.L34

open Collatz.L32 Collatz.L33 Filter

section Steps

/-- The integer form of one ghost step: `⌈3e/2⌉` on a one, `⌈e/2⌉` on a zero. -/
def stepE (b : Fin 2) (e : ℕ) : ℕ :=
  if b = 1 then (3 * e + 1) / 2 else (e + 1) / 2

lemma ceil_div_two (n : ℕ) : ⌈(n : ℚ) / 2⌉₊ = (n + 1) / 2 := by
  apply le_antisymm
  · apply Nat.ceil_le.2
    have : n ≤ 2 * ((n + 1) / 2) := by omega
    have h : (n : ℚ) ≤ 2 * (((n + 1) / 2 : ℕ) : ℚ) := by exact_mod_cast this
    linarith
  · have h := Nat.le_ceil ((n : ℚ) / 2)
    have h2 : n ≤ 2 * ⌈(n : ℚ) / 2⌉₊ := by
      have : (n : ℚ) ≤ 2 * (⌈(n : ℚ) / 2⌉₊ : ℚ) := by linarith
      exact_mod_cast this
    omega

lemma dSeq_succ (i : ℕ) : dSeq (i + 1) = stepE 1 (dSeq i) := by
  show ⌈(3 * (dSeq i : ℚ)) / 2⌉₊ = _
  have : (3 * (dSeq i : ℚ)) = ((3 * dSeq i : ℕ) : ℚ) := by push_cast; ring
  rw [this, ceil_div_two]
  simp [stepE]

lemma rayE_succ {p : ℕ} (u : Fin p → Fin 2) (t : ℕ) :
    rayE u (t + 1) = stepE (letter u t) (rayE u t) := by
  show ⌈mult (letter u t) * (rayE u t : ℚ)⌉₊ = _
  by_cases h : letter u t = 1
  · have : mult (letter u t) * (rayE u t : ℚ) = ((3 * rayE u t : ℕ) : ℚ) / 2 := by
      simp only [mult, h, ↓reduceIte]; push_cast; ring
    rw [this, ceil_div_two]
    simp [stepE, h]
  · have : mult (letter u t) * (rayE u t : ℚ) = ((rayE u t : ℕ) : ℚ) / 2 := by
      simp only [mult, h, ↓reduceIte]; ring
    rw [this, ceil_div_two]
    simp [stepE, h]

/-- The real multiplier. -/
noncomputable def mr (b : Fin 2) : ℝ := if b = 1 then 3 / 2 else 1 / 2

lemma stepE_ge (b : Fin 2) (e : ℕ) : mr b * e ≤ (stepE b e : ℕ) := by
  unfold mr stepE
  split_ifs
  · have : 3 * e ≤ 2 * ((3 * e + 1) / 2) := by omega
    have : ((3 * e : ℕ) : ℝ) ≤ 2 * (((3 * e + 1) / 2 : ℕ) : ℝ) := by exact_mod_cast this
    push_cast at this; linarith
  · have : e ≤ 2 * ((e + 1) / 2) := by omega
    have : ((e : ℕ) : ℝ) ≤ 2 * (((e + 1) / 2 : ℕ) : ℝ) := by exact_mod_cast this
    linarith

lemma stepE_le (b : Fin 2) (e : ℕ) : (stepE b e : ℕ) ≤ mr b * e + 1 / 2 := by
  unfold mr stepE
  split_ifs
  · have : 2 * ((3 * e + 1) / 2) ≤ 3 * e + 1 := by omega
    have : (2 * (((3 * e + 1) / 2 : ℕ) : ℝ)) ≤ ((3 * e + 1 : ℕ) : ℝ) := by exact_mod_cast this
    push_cast at this; linarith
  · have : 2 * ((e + 1) / 2) ≤ e + 1 := by omega
    have : (2 * (((e + 1) / 2 : ℕ) : ℝ)) ≤ ((e + 1 : ℕ) : ℝ) := by exact_mod_cast this
    push_cast at this; linarith

lemma one_le_stepE (b : Fin 2) (e : ℕ) (h : 1 ≤ e) : 1 ≤ stepE b e := by
  unfold stepE; split_ifs <;> omega

lemma rayE_pos {p : ℕ} (u : Fin p → Fin 2) (t : ℕ) : 1 ≤ rayE u t := by
  induction t with
  | zero => show 1 ≤ 4; norm_num
  | succ t ih => rw [rayE_succ]; exact one_le_stepE _ _ ih

lemma dSeq_eq_rayE (u : Fin 1 → Fin 2) (hu : u 0 = 1) (t : ℕ) : dSeq t = rayE u t := by
  have hl : ∀ t, letter u t = 1 := by
    intro t
    have : (⟨t % 1, Nat.mod_lt t (by norm_num)⟩ : Fin 1) = 0 := Subsingleton.elim _ _
    simp [letter, this, hu]
  induction t with
  | zero => rfl
  | succ t ih => rw [dSeq_succ, rayE_succ, hl, ih]

end Steps

section Window

variable {p : ℕ} (u : Fin p → Fin 2)

/-- The number of ones among the letters `n, …, n + i - 1`. -/
def onesFrom (n i : ℕ) : ℕ :=
  ∑ j ∈ Finset.range i, if letter u (n + j) = 1 then 1 else 0

/-- The number of zeros among the letters `n, …, n + i - 1`. -/
def zerosFrom (n i : ℕ) : ℕ :=
  ∑ j ∈ Finset.range i, if letter u (n + j) = 1 then 0 else 1

lemma window_ge (n i : ℕ) :
    (rayE u n : ℝ) * (3 / 2) ^ onesFrom u n i * (1 / 2) ^ zerosFrom u n i ≤
      rayE u (n + i) := by
  induction i with
  | zero => simp [onesFrom, zerosFrom]
  | succ i ih =>
    have h1 := stepE_ge (letter u (n + i)) (rayE u (n + i))
    have h2 : (rayE u (n + (i + 1)) : ℝ) = (stepE (letter u (n + i)) (rayE u (n + i)) : ℕ) := by
      rw [← add_assoc, rayE_succ]
    rw [h2]
    by_cases h : letter u (n + i) = 1
    · have e1 : onesFrom u n (i + 1) = onesFrom u n i + 1 := by
        unfold onesFrom; rw [Finset.sum_range_succ]; simp only [h, ↓reduceIte]
      have e2 : zerosFrom u n (i + 1) = zerosFrom u n i := by
        unfold zerosFrom; rw [Finset.sum_range_succ]; simp only [h, ↓reduceIte]; rfl
      rw [e1, e2]
      have hm : mr (letter u (n + i)) = 3 / 2 := by simp [mr, h]
      rw [hm] at h1
      calc (rayE u n : ℝ) * (3 / 2) ^ (onesFrom u n i + 1) * (1 / 2) ^ zerosFrom u n i
          = 3 / 2 * ((rayE u n : ℝ) * (3 / 2) ^ onesFrom u n i * (1 / 2) ^ zerosFrom u n i) := by
            ring
        _ ≤ 3 / 2 * (rayE u (n + i) : ℝ) := by gcongr
        _ ≤ _ := h1
    · have e1 : onesFrom u n (i + 1) = onesFrom u n i := by
        unfold onesFrom; rw [Finset.sum_range_succ]; simp only [h, ↓reduceIte]; rfl
      have e2 : zerosFrom u n (i + 1) = zerosFrom u n i + 1 := by
        unfold zerosFrom; rw [Finset.sum_range_succ]; simp only [h, ↓reduceIte]
      rw [e1, e2]
      have hm : mr (letter u (n + i)) = 1 / 2 := by simp [mr, h]
      rw [hm] at h1
      calc (rayE u n : ℝ) * (3 / 2) ^ onesFrom u n i * (1 / 2) ^ (zerosFrom u n i + 1)
          = 1 / 2 * ((rayE u n : ℝ) * (3 / 2) ^ onesFrom u n i * (1 / 2) ^ zerosFrom u n i) := by
            ring
        _ ≤ 1 / 2 * (rayE u (n + i) : ℝ) := by gcongr
        _ ≤ _ := h1

lemma letter_mul_add (hp : 0 < p) (t j : ℕ) : letter u (t * p + j) = letter u j := by
  simp only [letter, hp, ↓reduceDIte]
  congr 2
  rw [Nat.mul_add_mod_self_right]

lemma ones_le : ones u ≤ p := by
  unfold ones
  calc _ ≤ (Finset.univ : Finset (Fin p)).card := Finset.card_filter_le _ _
    _ = p := by simp

lemma ones_eq_sum (hp : 0 < p) :
    ones u = ∑ j ∈ Finset.range p, if letter u j = 1 then 1 else 0 := by
  unfold ones
  rw [Finset.card_filter, ← Fin.sum_univ_eq_sum_range
    (fun j => if letter u j = 1 then 1 else 0) p]
  apply Finset.sum_congr rfl
  intro i _
  have : letter u (i : ℕ) = u i := by
    simp only [letter, hp, ↓reduceDIte]
    congr 1
    exact Fin.ext (Nat.mod_eq_of_lt i.2)
  rw [this]

lemma onesFrom_block (hp : 0 < p) (t : ℕ) : onesFrom u (t * p) p = ones u := by
  rw [ones_eq_sum u hp]
  unfold onesFrom
  apply Finset.sum_congr rfl
  intro j _
  rw [letter_mul_add u hp]

lemma zerosFrom_block (hp : 0 < p) (t : ℕ) : zerosFrom u (t * p) p = p - ones u := by
  have h1 : onesFrom u (t * p) p + zerosFrom u (t * p) p = p := by
    unfold onesFrom zerosFrom
    rw [← Finset.sum_add_distrib]
    have : ∀ j ∈ Finset.range p,
        ((if letter u (t * p + j) = 1 then 1 else 0) +
          (if letter u (t * p + j) = 1 then 0 else 1) : ℕ) = 1 := by
      intro j _; split_ifs <;> rfl
    rw [Finset.sum_congr rfl this]
    simp
  rw [onesFrom_block u hp] at h1
  omega

lemma ratio_eq : ratio u = (3 / 2) ^ ones u * (1 / 2) ^ (p - ones u) := by
  unfold ratio
  have h := ones_le u
  have : (2⁻¹ : ℝ) ^ p = (2⁻¹) ^ ones u * (2⁻¹) ^ (p - ones u) := by
    rw [← pow_add]; congr 1; omega
  rw [this, div_pow, one_div, inv_pow, inv_pow]
  ring

lemma ratio_pos : 0 < ratio u := by unfold ratio; positivity

lemma pos_of_expanding (h : Expanding u) : 0 < p := by
  by_contra h0
  have : p = 0 := by omega
  subst this
  have := ones_le u
  have h2 : ones u = 0 := by omega
  unfold Expanding at h
  rw [h2] at h
  simp at h

lemma one_lt_ratio (h : Expanding u) : 1 < ratio u := by
  unfold ratio
  have h1 : (2 : ℝ) ^ p < 3 ^ ones u := by exact_mod_cast h
  rw [inv_pow]
  have : (0 : ℝ) < 2 ^ p := by positivity
  rw [← div_eq_mul_inv, lt_div_iff₀ this]
  linarith

lemma block_ge (hp : 0 < p) (t : ℕ) :
    ratio u * rayE u (t * p) ≤ rayE u ((t + 1) * p) := by
  have h := window_ge u (t * p) p
  rw [onesFrom_block u hp, zerosFrom_block u hp] at h
  have e : (t + 1) * p = t * p + p := by ring
  rw [e, ratio_eq u]
  calc _ = (rayE u (t * p) : ℝ) * (3 / 2) ^ ones u * (1 / 2) ^ (p - ones u) := by ring
    _ ≤ _ := h

lemma start_ge (hE : Expanding u) (t : ℕ) : 4 * ratio u ^ t ≤ rayE u (t * p) := by
  have hp := pos_of_expanding u hE
  induction t with
  | zero => simp [rayE]
  | succ t ih =>
    have h := block_ge u hp t
    have hr := ratio_pos u
    calc 4 * ratio u ^ (t + 1) = ratio u * (4 * ratio u ^ t) := by ring
      _ ≤ ratio u * rayE u (t * p) := by gcongr
      _ ≤ _ := h

lemma inblock_ge (hp : 0 < p) (t i : ℕ) (hi : i ≤ p) :
    (rayE u (t * p) : ℝ) * (1 / 2) ^ (p - ones u) ≤ rayE u (t * p + i) := by
  refine le_trans ?_ (window_ge u (t * p) i)
  have hz : zerosFrom u (t * p) i ≤ p - ones u := by
    rw [← zerosFrom_block u hp t]
    unfold zerosFrom
    exact Finset.sum_le_sum_of_subset (Finset.range_mono hi)
  have h1 : (1 : ℝ) ≤ (3 / 2) ^ onesFrom u (t * p) i := one_le_pow₀ (by norm_num)
  have h2 : (1 / 2 : ℝ) ^ (p - ones u) ≤ (1 / 2) ^ zerosFrom u (t * p) i :=
    pow_le_pow_of_le_one (by norm_num) (by norm_num) hz
  have h3 : (0 : ℝ) ≤ rayE u (t * p) := by positivity
  calc (rayE u (t * p) : ℝ) * (1 / 2) ^ (p - ones u)
      ≤ (rayE u (t * p) : ℝ) * (1 / 2) ^ zerosFrom u (t * p) i := by gcongr
    _ = (rayE u (t * p) : ℝ) * 1 * (1 / 2) ^ zerosFrom u (t * p) i := by ring
    _ ≤ _ := by gcongr

end Window

section Counting

variable {p : ℕ} (u : Fin p → Fin 2)

lemma ray_subset (hE : Expanding u) (N : ℕ) :
    {n | rayE u n ≤ N} ⊆ ↑(Finset.range (p * (⌊Real.log (2 ^ (p - ones u) * N) /
      Real.log (ratio u)⌋₊ + 1))) := by
  intro n hn
  have hp := pos_of_expanding u hE
  have hr := one_lt_ratio u hE
  have hlr : 0 < Real.log (ratio u) := Real.log_pos hr
  have hn : rayE u n ≤ N := hn
  rw [Finset.mem_coe, Finset.mem_range]
  set M := ⌊Real.log (2 ^ (p - ones u) * N) / Real.log (ratio u)⌋₊ with hM
  have hn' : n = n / p * p + n % p := (Nat.div_add_mod' n p).symm
  have hi : n % p ≤ p := (Nat.mod_lt n hp).le
  set t := n / p with ht
  have h1 := inblock_ge u hp t (n % p) hi
  rw [← hn'] at h1
  have h2 := start_ge u hE t
  have hnN : (rayE u n : ℝ) ≤ N := by exact_mod_cast hn
  have h3 : (rayE u (t * p) : ℝ) ≤ 2 ^ (p - ones u) * N := by
    have h4 : (0 : ℝ) < 2 ^ (p - ones u) := by positivity
    have h5 : (rayE u (t * p) : ℝ) * (1 / 2) ^ (p - ones u) ≤ N := h1.trans hnN
    rw [one_div, inv_pow] at h5
    rw [← div_eq_mul_inv, div_le_iff₀ h4] at h5
    linarith
  have h6 : ratio u ^ t ≤ 2 ^ (p - ones u) * N := by
    have : 0 ≤ ratio u ^ t := by positivity
    linarith
  have h7 : (t : ℝ) * Real.log (ratio u) ≤ Real.log (2 ^ (p - ones u) * N) := by
    rw [← Real.log_pow]
    exact Real.log_le_log (by positivity) h6
  have h8 : (t : ℝ) ≤ Real.log (2 ^ (p - ones u) * N) / Real.log (ratio u) := by
    rw [le_div_iff₀ hlr]; exact h7
  have h9 : t ≤ M := Nat.le_floor h8
  have : n / p < M + 1 := by omega
  have := (Nat.div_lt_iff_lt_mul hp).1 this
  rw [mul_comm]; exact this

lemma ray_finite (hE : Expanding u) (N : ℕ) : {n | rayE u n ≤ N}.Finite := by
  exact Set.Finite.subset (Finset.finite_toSet _) (ray_subset u hE N)

lemma ghostCount_le (hE : Expanding u) (N : ℕ) (hN : 1 ≤ N) :
    (ghostCount (rayE u) N : ℝ) ≤
      p * Real.log (2 ^ (p - ones u) * N) / Real.log (ratio u) + p := by
  have hr := one_lt_ratio u hE
  have hlr : 0 < Real.log (ratio u) := Real.log_pos hr
  set L := Real.log (2 ^ (p - ones u) * N) / Real.log (ratio u) with hL
  have hL0 : 0 ≤ L := by
    apply div_nonneg _ hlr.le
    apply Real.log_nonneg
    have h1 : (1 : ℝ) ≤ 2 ^ (p - ones u) := one_le_pow₀ (by norm_num)
    have h2 : (1 : ℝ) ≤ N := by exact_mod_cast hN
    nlinarith
  have h1 : ghostCount (rayE u) N ≤ p * (⌊L⌋₊ + 1) := by
    unfold ghostCount
    calc _ ≤ (↑(Finset.range (p * (⌊L⌋₊ + 1))) : Set ℕ).ncard :=
          Set.ncard_le_ncard (ray_subset u hE N) (Finset.finite_toSet _)
      _ = _ := by rw [Set.ncard_coe_finset, Finset.card_range]
  have h2 : (ghostCount (rayE u) N : ℝ) ≤ p * (⌊L⌋₊ + 1 : ℕ) := by exact_mod_cast h1
  have h3 : (⌊L⌋₊ : ℝ) ≤ L := Nat.floor_le hL0
  have hp : (0 : ℝ) ≤ p := Nat.cast_nonneg _
  calc (ghostCount (rayE u) N : ℝ) ≤ p * (⌊L⌋₊ + 1 : ℕ) := h2
    _ ≤ p * (L + 1) := by push_cast; gcongr
    _ = _ := by rw [hL]; ring

lemma tendsto_rayE (hE : Expanding u) : Tendsto (rayE u) atTop atTop := by
  rw [Filter.tendsto_atTop_atTop]
  intro b
  obtain ⟨m, hm⟩ := (ray_finite u hE b).bddAbove
  refine ⟨m + 1, fun n hn => ?_⟩
  by_contra h
  have : n ∈ {n | rayE u n ≤ b} := by
    have : rayE u n ≤ b := by omega
    exact this
  have := hm this
  omega

end Counting

section Member

/-- The parity structure map on `Z_{>=1}`. -/
def piZ (n : ↥pointSet) : Fin 2 := ⟨(n : ℕ) % 2, Nat.mod_lt _ (by norm_num)⟩

lemma adjT_iter_inr (i m : ℕ) : adjT^[m] (Sum.inr i) = Sum.inr (i + m) := by
  induction m with
  | zero => rfl
  | succ m ih => rw [Function.iterate_succ_apply', ih]; rfl

lemma adjT_iter_inl (n : ↥pointSet) (m : ℕ) :
    adjT^[m] (Sum.inl n) = Sum.inl (shortcut^[m] n) := by
  induction m with
  | zero => rfl
  | succ m ih =>
    rw [Function.iterate_succ_apply', ih, Function.iterate_succ_apply']; rfl

lemma itinerary_inl (par : ℕ → Fin 2) (k : ℕ) (n : ↥pointSet) :
    itinerary adjT (adjPi par) k (Sum.inl n) = itinerary shortcut piZ k n := by
  funext i
  simp only [itinerary, adjT_iter_inl]
  rfl

lemma ncard_sum (P : PointSpace → Prop) (hA : {n : ↥pointSet | P (Sum.inl n)}.Finite)
    (hB : {t : ℕ | P (Sum.inr t)}.Finite) :
    {x : PointSpace | P x}.ncard =
      {n : ↥pointSet | P (Sum.inl n)}.ncard + {t : ℕ | P (Sum.inr t)}.ncard := by
  have h : {x : PointSpace | P x} =
      Sum.inl '' {n : ↥pointSet | P (Sum.inl n)} ∪ Sum.inr '' {t : ℕ | P (Sum.inr t)} := by
    ext x
    cases x <;> simp
  rw [h, Set.ncard_union_eq _ (hA.image _) (hB.image _),
    Set.ncard_image_of_injective _ Sum.inl_injective,
    Set.ncard_image_of_injective _ Sum.inr_injective]
  exact Set.disjoint_left.2 (by rintro _ ⟨a, _, rfl⟩ ⟨b, _, h⟩; cases h)

lemma finite_le (N : ℕ) : {n : ↥pointSet | (n : ℕ) ≤ N}.Finite :=
  (Set.finite_Iic N).preimage Subtype.val_injective.injOn

lemma count_adj (size : ℕ → ℕ) (hfin : ∀ N, {t | size t ≤ N}.Finite) (N : ℕ) :
    count (adjS size) N = N + ghostCount size N := by
  unfold count ghostCount
  rw [ncard_sum (fun x => adjS size x ≤ N) (finite_le N) (hfin N)]
  congr 1
  exact count_pointSet N

lemma levelM_one : LevelM 1 (fun _ => 1) := by
  refine ⟨le_refl _, fun _ _ => ⟨0, by norm_num⟩, ?_, fun h => absurd h (by norm_num)⟩
  intro n hn
  unfold stepZ
  beta_reduce
  split_ifs <;> omega

lemma Tb_one (n : ℕ) : Tb 1 (fun _ => 1) n = collatzT n := by
  unfold Tb stepZ collatzT
  beta_reduce
  split_ifs <;> omega

/-- The integer part of the adjoined system, from Lemma M. -/
lemma integer_part :
    ∃ S0 : ParitySystem ↥pointSet, S0.T = shortcut ∧ S0.s = (fun n : ↥pointSet => (n : ℕ)) ∧ S0.pi = piZ ∧
      ∀ (N k : ℕ) (w : Fin k → Fin 2),
        |(countWord S0.T S0.s S0.pi k w N : ℝ) - N * (2⁻¹ : ℝ) ^ k| ≤ 3 := by
  obtain ⟨S0, ⟨hT, hs, hpi⟩, _, _, _, hb⟩ := (L33.part_a 1 (fun _ => 1) levelM_one)
  refine ⟨S0, ?_, ?_, ?_, ?_⟩
  · funext x
    apply Subtype.ext
    rw [hT, Tb_one]; rfl
  · funext x; exact hs x
  · funext x
    apply Fin.ext
    rw [hpi]; rfl
  · intro N k w
    exact (hb N k w).trans (by norm_num)

lemma stepE_err (b : Fin 2) (e : ℕ) : |(stepE b e : ℝ) - mr b * e| ≤ 1 / 2 := by
  have h1 := stepE_ge b e
  have h2 := stepE_le b e
  rw [abs_le]; constructor <;> linarith

lemma mr_zero {b : Fin 2} (h : b = 0) : mr b = 1 / 2 := by
  subst h; simp [mr]

lemma mr_one {b : Fin 2} (h : b = 1) : mr b = 3 / 2 := by
  subst h; simp [mr]

lemma exists_member (size : ℕ → ℕ) (par : ℕ → Fin 2) (B C0 C1 C2 : ℝ)
    (hpos : ∀ t, 1 ≤ size t) (hstep : ∀ t, size (t + 1) = stepE (par t) (size t))
    (hfin : ∀ N, {t | size t ≤ N}.Finite) (hB0 : 0 ≤ B)
    (hB : ∀ N : ℕ, 1 ≤ N → (ghostCount size N : ℝ) ≤ B * Real.sqrt N)
    (hC0 : 1 ≤ C0) (hC0B : B ≤ C0) (hC1 : 1 ≤ C1) (hC2 : B + 3 ≤ C2) :
    ∃ S : ParitySystem PointSpace, IsAdjoined S size par ∧
      S.C0 = C0 ∧ S.C1 = C1 ∧ S.C2 = C2 := by
  obtain ⟨S0, hT0, hs0, hpi0, hb0⟩ := integer_part
  refine ⟨ParitySystem.mk adjT (adjS size) (adjPi par) C0 C1 C2 inferInstance inferInstance
    ?_ hC0 hC1 (by linarith) ?_ ?_ ?_ ?_, ⟨rfl, rfl, rfl⟩, rfl, rfl, rfl⟩
  · intro x
    cases x with
    | inl n => exact n.2
    | inr t => exact hpos t
  · intro N hN
    rw [count_adj size hfin N]
    push_cast
    rw [add_sub_cancel_left, abs_of_nonneg (Nat.cast_nonneg _)]
    calc _ ≤ B * Real.sqrt N := hB N hN
      _ ≤ _ := by gcongr
  · intro x hx
    cases x with
    | inl n =>
      have h0 : (n : ℕ) % 2 = 0 := by simpa [adjPi] using congrArg Fin.val hx
      have h1 : collatzT n = n / 2 := by unfold collatzT; simp [h0]
      have h2 : (n : ℕ) = 2 * (n / 2) := by omega
      have h3 : (n : ℝ) = 2 * ((n / 2 : ℕ) : ℝ) := by exact_mod_cast h2
      show |((collatzT n : ℕ) : ℝ) - (n : ℕ) / 2| ≤ C1
      rw [h1, h3]
      simp only [mul_div_cancel_left₀, ne_eq, OfNat.ofNat_ne_zero,
        not_false_eq_true, sub_self, abs_zero]
      linarith
    | inr t =>
      have h0 : par t = 0 := hx
      have := stepE_err (par t) (size t)
      rw [mr_zero h0] at this
      show |(size (t + 1) : ℝ) - size t / 2| ≤ C1
      rw [hstep t]
      have h5 : (1 / 2 : ℝ) * size t = size t / 2 := by ring
      rw [h5] at this
      linarith [abs_nonneg ((stepE (par t) (size t) : ℝ) - size t / 2)]
  · intro x hx
    cases x with
    | inl n =>
      have h0 : (n : ℕ) % 2 = 1 := by simpa [adjPi] using congrArg Fin.val hx
      have h1 : collatzT n = (3 * n + 1) / 2 := by unfold collatzT; simp [h0]
      have h2 : 3 * (n : ℕ) + 1 = 2 * ((3 * n + 1) / 2) := by omega
      have h3 : 3 * (n : ℝ) + 1 = 2 * (((3 * n + 1) / 2 : ℕ) : ℝ) := by exact_mod_cast h2
      show |((collatzT n : ℕ) : ℝ) - 3 * (n : ℕ) / 2| ≤ C1
      rw [h1]
      have : (((3 * n + 1) / 2 : ℕ) : ℝ) - 3 * (n : ℝ) / 2 = 1 / 2 := by linarith
      rw [this, abs_of_pos (by norm_num)]
      linarith
    | inr t =>
      have h0 : par t = 1 := hx
      have := stepE_err (par t) (size t)
      rw [mr_one h0] at this
      show |(size (t + 1) : ℝ) - 3 * size t / 2| ≤ C1
      rw [hstep t]
      have h5 : (3 / 2 : ℝ) * size t = 3 * size t / 2 := by ring
      rw [h5] at this
      linarith [abs_nonneg ((stepE (par t) (size t) : ℝ) - 3 * size t / 2)]
  · intro N hN k _ _ w
    have hA : {n : ↥pointSet | adjS size (Sum.inl n) ≤ N ∧
        itinerary adjT (adjPi par) k (Sum.inl n) = w}.Finite :=
      (finite_le N).subset (fun n hn => hn.1)
    have hB' : {t : ℕ | adjS size (Sum.inr t) ≤ N ∧
        itinerary adjT (adjPi par) k (Sum.inr t) = w}.Finite :=
      (hfin N).subset (fun t ht => ht.1)
    have hcw : countWord adjT (adjS size) (adjPi par) k w N =
        {n : ↥pointSet | adjS size (Sum.inl n) ≤ N ∧
          itinerary adjT (adjPi par) k (Sum.inl n) = w}.ncard +
        {t : ℕ | adjS size (Sum.inr t) ≤ N ∧
          itinerary adjT (adjPi par) k (Sum.inr t) = w}.ncard :=
      ncard_sum (fun x => adjS size x ≤ N ∧ itinerary adjT (adjPi par) k x = w) hA hB'
    have hI : {n : ↥pointSet | adjS size (Sum.inl n) ≤ N ∧
          itinerary adjT (adjPi par) k (Sum.inl n) = w} =
        {x : ↥pointSet | S0.s x ≤ N ∧ itinerary S0.T S0.pi k x = w} := by
      ext n
      simp only [hs0, hT0, hpi0, itinerary_inl]
      rfl
    have hJ : {t : ℕ | adjS size (Sum.inr t) ≤ N ∧
          itinerary adjT (adjPi par) k (Sum.inr t) = w}.ncard ≤ ghostCount size N :=
      Set.ncard_le_ncard (fun t ht => ht.1) (hfin N)
    have hI3 := hb0 N k w
    unfold countWord at hI3
    rw [hcw, hI]
    set I := {x : ↥pointSet | S0.s x ≤ N ∧ itinerary S0.T S0.pi k x = w}.ncard
    set J := {t : ℕ | adjS size (Sum.inr t) ≤ N ∧
          itinerary adjT (adjPi par) k (Sum.inr t) = w}.ncard
    have hN1 : 1 ≤ N := by omega
    have hG := hB N hN1
    have hJ' : (J : ℝ) ≤ B * Real.sqrt N := le_trans (by exact_mod_cast hJ) hG
    have hsq : (1 : ℝ) ≤ Real.sqrt N := by
      rw [Real.one_le_sqrt]; exact_mod_cast hN1
    rw [abs_le] at hI3 ⊢
    push_cast
    have : (B + 3) * 1 ≤ C2 * Real.sqrt N := by
      calc (B + 3) * 1 ≤ C2 * 1 := by linarith
        _ ≤ _ := by gcongr; linarith
    have hJ0 : (0 : ℝ) ≤ J := Nat.cast_nonneg _
    constructor <;> nlinarith [hI3.1, hI3.2]

end Member

section Bounds

lemma exp_two_lt : Real.exp 2 < 7.39 := by
  have h := Real.exp_one_lt_d9
  have h2 : Real.exp 2 = Real.exp 1 * Real.exp 1 := by
    rw [← Real.exp_add]; norm_num
  have h3 := Real.exp_pos 1
  rw [h2]
  nlinarith

lemma two_le_mul_log {x : ℝ} {n : ℕ} (hx : 0 < x) (h : (7.39 : ℝ) ≤ x ^ n) :
    2 ≤ n * Real.log x := by
  have h1 : Real.exp 2 ≤ x ^ n := by linarith [exp_two_lt]
  have h2 : 2 ≤ Real.log (x ^ n) := by
    rw [Real.le_log_iff_exp_le (by positivity)]; exact h1
  rwa [Real.log_pow] at h2

lemma log_le_sqrt (N : ℕ) (hN : 1 ≤ N) : Real.log N ≤ 2 * Real.sqrt N - 2 := by
  have h0 : (0 : ℝ) < Real.sqrt N := Real.sqrt_pos.2 (by exact_mod_cast hN)
  have h1 := Real.log_le_sub_one_of_pos h0
  rw [Real.log_sqrt (Nat.cast_nonneg _)] at h1
  linarith

lemma sqrt_ge_one (N : ℕ) (hN : 1 ≤ N) : 1 ≤ Real.sqrt N := by
  rw [Real.one_le_sqrt]; exact_mod_cast hN

/-- The one-letter word `1`. -/
def u1 : Fin 1 → Fin 2 := fun _ => 1

/-- The word `(1, 1, 0)`. -/
def u110 : Fin 3 → Fin 2 := ![1, 1, 0]

lemma ones_u1 : ones u1 = 1 := by decide

lemma ones_u110 : ones u110 = 2 := by decide

lemma ratio_u1 : ratio u1 = 3 / 2 := by
  unfold ratio; rw [ones_u1]; norm_num

lemma ratio_u110 : ratio u110 = 9 / 8 := by
  unfold ratio; rw [ones_u110]; norm_num

lemma expanding_u1 : Expanding u1 := by
  unfold Expanding; rw [ones_u1]; norm_num

lemma expanding_u110 : Expanding u110 := by
  unfold Expanding; rw [ones_u110]; norm_num

lemma dSeq_eq (t : ℕ) : dSeq t = rayE u1 t := dSeq_eq_rayE u1 rfl t

lemma ghostCount_dSeq (N : ℕ) (hN : 1 ≤ N) : (ghostCount dSeq N : ℝ) ≤ 9 * Real.sqrt N := by
  have h : dSeq = rayE u1 := funext dSeq_eq
  rw [h]
  have h1 := ghostCount_le u1 expanding_u1 N hN
  rw [ratio_u1, ones_u1] at h1
  have h2 : 2 ≤ (5 : ℕ) * Real.log (3 / 2) := two_le_mul_log (by norm_num) (by norm_num)
  have h3 := log_le_sqrt N hN
  have h4 := sqrt_ge_one N hN
  have hl : 0 < Real.log (3 / 2) := by push_cast at h2; linarith
  have h5 : Real.log N ≤ Real.log (2 ^ (1 - 1) * N) := by simp
  have h6 : (0 : ℝ) ≤ Real.log N := Real.log_nonneg (by exact_mod_cast hN)
  simp only [Nat.sub_self, pow_zero, one_mul, Nat.cast_one] at h1
  have h7 : Real.log N / Real.log (3 / 2) ≤ 5 / 2 * Real.log N := by
    rw [div_le_iff₀ hl]
    push_cast at h2
    nlinarith
  linarith

lemma ghostCount_u110 (N : ℕ) (hN : 1 ≤ N) :
    (ghostCount (rayE u110) N : ℝ) ≤ 51 * Real.sqrt N := by
  have h1 := ghostCount_le u110 expanding_u110 N hN
  rw [ratio_u110, ones_u110] at h1
  have h2 : 2 ≤ (17 : ℕ) * Real.log (9 / 8) := two_le_mul_log (by norm_num) (by norm_num)
  have h3 := log_le_sqrt N hN
  have h4 := sqrt_ge_one N hN
  have hl : 0 < Real.log (9 / 8) := by push_cast at h2; linarith
  have h6 : (0 : ℝ) ≤ Real.log N := Real.log_nonneg (by exact_mod_cast hN)
  have h8 : Real.log 2 < 0.7 := by linarith [Real.log_two_lt_d9]
  have h9 : Real.log (2 ^ (3 - 2) * (N : ℝ)) = Real.log 2 + Real.log N := by
    rw [Real.log_mul (by positivity) (by positivity)]; norm_num
  rw [h9] at h1
  have h7 : 3 * (Real.log 2 + Real.log N) / Real.log (9 / 8) ≤
      3 * (17 / 2) * (Real.log 2 + Real.log N) := by
    rw [div_le_iff₀ hl]
    push_cast at h2
    nlinarith [Real.log_nonneg (by norm_num : (1 : ℝ) ≤ 2)]
  push_cast at h1
  nlinarith

end Bounds

section PartsABC

lemma dSeq_pos (t : ℕ) : 1 ≤ dSeq t := by rw [dSeq_eq]; exact rayE_pos u1 t

lemma dSeq_four_le (t : ℕ) : 4 ≤ dSeq t := by
  induction t with
  | zero => show 4 ≤ 4; norm_num
  | succ t ih => rw [dSeq_succ]; unfold stepE; simp only [↓reduceIte]; omega

lemma dSeq_lt_succ (t : ℕ) : dSeq t < dSeq (t + 1) := by
  have := dSeq_four_le t
  rw [dSeq_succ]; unfold stepE; simp only [↓reduceIte]; omega

lemma dSeq_geom (m : ℕ) : 4 * (5 / 4 : ℝ) ^ m ≤ dSeq m := by
  induction m with
  | zero => simp [dSeq]
  | succ m ih =>
    have h := stepE_ge 1 (dSeq m)
    rw [mr_one rfl] at h
    rw [← dSeq_succ] at h
    have h0 : (0 : ℝ) ≤ dSeq m := Nat.cast_nonneg _
    calc 4 * (5 / 4 : ℝ) ^ (m + 1) = 5 / 4 * (4 * (5 / 4 : ℝ) ^ m) := by ring
      _ ≤ 5 / 4 * (dSeq m : ℝ) := by gcongr
      _ ≤ 3 / 2 * (dSeq m : ℝ) := by linarith
      _ ≤ _ := h

lemma tendsto_dSeq : Tendsto dSeq atTop atTop := by
  have h : dSeq = rayE u1 := funext dSeq_eq
  rw [h]; exact tendsto_rayE u1 expanding_u1

lemma dSeq_member :
    ∃ S : ParitySystem PointSpace, IsAdjoined S dSeq (fun _ => 1) ∧
      S.C0 = 10 ∧ S.C1 = 1 ∧ S.C2 = 12 := by
  refine exists_member dSeq (fun _ => 1) 9 10 1 12 dSeq_pos (fun t => dSeq_succ t) ?_
    (by norm_num) ghostCount_dSeq (by norm_num) (by norm_num) (le_refl _) (by norm_num)
  intro N
  have h : dSeq = rayE u1 := funext dSeq_eq
  rw [h]; exact ray_finite u1 expanding_u1 N

lemma part_a : ∃ S : ParitySystem PointSpace, IsAdjoined S dSeq (fun _ => 1) ∧
    S.C0 = 10 ∧ S.C1 = 1 ∧ S.C2 = 12 := dSeq_member

lemma orbit_dSeq (i m : ℕ) : adjS dSeq (adjT^[m] (Sum.inr i)) = dSeq (i + m) := by
  rw [adjT_iter_inr]; rfl

lemma part_b : (∀ m : ℕ, dSeq m < dSeq (m + 1) ∧ 4 ≤ dSeq m ∧
      4 * (5 / 4 : ℝ) ^ m ≤ dSeq m) ∧
    Tendsto dSeq atTop atTop ∧
    (∀ m : ℕ, adjS dSeq (adjT^[m] (Sum.inr 0)) = dSeq m) ∧
    (∀ i : ℕ,
      StrictMono (fun m : ℕ => adjS dSeq (adjT^[m] (Sum.inr i))) ∧
      Tendsto (fun m : ℕ => adjS dSeq (adjT^[m] (Sum.inr i))) atTop atTop) ∧
    (∀ i k : ℕ, itinerary adjT (adjPi (fun _ => 1)) k (Sum.inr i) = fun _ => 1) := by
  refine ⟨fun m => ⟨dSeq_lt_succ m, dSeq_four_le m, dSeq_geom m⟩, tendsto_dSeq,
    fun m => by rw [orbit_dSeq]; simp, fun i => ⟨?_, ?_⟩, ?_⟩
  · simp only [orbit_dSeq]
    exact strictMono_nat_of_lt_succ (fun m => by
      exact dSeq_lt_succ (i + m))
  · simp only [orbit_dSeq]
    exact tendsto_dSeq.comp (by
      simpa [add_comm] using tendsto_add_atTop_nat i)
  · intro i k
    funext j
    simp [itinerary, adjT_iter_inr, adjPi]

lemma divergent_of_inr_zero (S : ParitySystem PointSpace) (h : IsAdjoined S dSeq (fun _ => 1)) :
    Divergent S (Sum.inr 0) := by
  obtain ⟨hT, hs, _⟩ := h
  unfold Divergent
  rw [hT, hs]
  have : (fun m : ℕ => adjS dSeq (adjT^[m] (Sum.inr 0))) = dSeq := by
    funext m; rw [orbit_dSeq]; simp
  rw [this]; exact tendsto_dSeq

lemma part_c : ((∃ S : ParitySystem PointSpace, IsAdjoined S dSeq (fun _ => 1) ∧
      S.C0 = 10 ∧ S.C1 = 1 ∧ S.C2 = 12 ∧ Stats S ∧ ∃ x, Divergent S x) ∧
    (∀ Q : (∀ X : Type, ParitySystem X → Prop), (∀ X S, Q X S) →
      ∃ S : ParitySystem PointSpace, IsAdjoined S dSeq (fun _ => 1) ∧
        S.C0 = 10 ∧ S.C1 = 1 ∧ S.C2 = 12 ∧ Q PointSpace S ∧
        ∃ x, Divergent S x) ∧
    ¬ ∀ (X : Type) (S : ParitySystem X), ∀ x, ¬ Divergent S x) := by
  obtain ⟨S, hS, h0, h1, h2⟩ := dSeq_member
  have hd := divergent_of_inr_zero S hS
  refine ⟨⟨S, hS, h0, h1, h2, Collatz.L32.claim PointSpace S, _, hd⟩,
    fun Q hQ => ⟨S, hS, h0, h1, h2, hQ _ S, _, hd⟩, fun h => h PointSpace S _ hd⟩

end PartsABC

section NearOne

/-- `α = log 3 / log 2`. -/
noncomputable def alpha : ℝ := Real.log 3 / Real.log 2

lemma alpha_pos : 0 < alpha := by
  unfold alpha
  have h1 : 0 < Real.log 3 := Real.log_pos (by norm_num)
  have h2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  positivity

lemma alpha_irr {k : ℕ} (hk : 0 < k) {m : ℤ} (h : (k : ℝ) * alpha = m) : False := by
  have h2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hm0 : (0 : ℝ) ≤ m := by rw [← h]; have := alpha_pos; positivity
  have hm : 0 ≤ m := by exact_mod_cast hm0
  obtain ⟨n, rfl⟩ := Int.eq_ofNat_of_zero_le hm
  have h3 : (k : ℝ) * Real.log 3 = n * Real.log 2 := by
    unfold alpha at h
    field_simp at h
    push_cast at h
    rw [h]; ring
  have h4 : Real.log ((3 : ℝ) ^ k) = Real.log ((2 : ℝ) ^ n) := by
    rw [Real.log_pow, Real.log_pow]; exact h3
  have h5 : (3 : ℝ) ^ k = 2 ^ n :=
    Real.log_injOn_pos (Set.mem_Ioi.2 (by positivity)) (Set.mem_Ioi.2 (by positivity)) h4
  have h6 : (3 : ℕ) ^ k = 2 ^ n := by exact_mod_cast h5
  have h7 : Odd ((3 : ℕ) ^ k) := Odd.pow (by decide)
  rcases Nat.eq_zero_or_pos n with hn | hn
  · subst hn
    have : (3 : ℕ) ^ k = 1 := by simpa using h6
    have := Nat.one_lt_pow hk.ne' (by norm_num : 1 < 3)
    omega
  · have h8 : Even ((2 : ℕ) ^ n) := (Nat.even_pow.2 ⟨even_two, hn.ne'⟩)
    rw [← h6] at h8
    exact (Nat.not_even_iff_odd.2 h7) h8

/-- Multiples of `α` just above a natural number. -/
lemma exists_above (δ : ℝ) (hδ : 0 < δ) :
    ∃ a q : ℕ, 0 < a ∧ 0 < (a : ℝ) * alpha - q ∧ (a : ℝ) * alpha - q < δ := by
  obtain ⟨n, hn⟩ := exists_nat_gt (1 / δ)
  have hnpos : 0 < n + 1 := by omega
  have hB : 1 / (((n + 1 : ℕ) : ℝ) + 1) < δ := by
    have : 1 / δ < (((n + 1 : ℕ) : ℝ) + 1) := by push_cast; linarith
    rw [div_lt_iff₀ (by positivity)] at this
    rw [div_lt_iff₀ (by positivity)]
    linarith
  set B := 1 / (((n + 1 : ℕ) : ℝ) + 1) with hBdef
  have hBpos : 0 < B := by positivity
  have hBhalf : B ≤ 1 / 2 := by
    rw [hBdef, div_le_div_iff₀ (by positivity) (by norm_num)]
    push_cast
    have : (0 : ℝ) ≤ n := Nat.cast_nonneg _
    linarith
  obtain ⟨k, hk, -, hkd⟩ := Real.exists_nat_abs_mul_sub_round_le alpha hnpos
  have hkα : 0 < (k : ℝ) * alpha := by have := alpha_pos; positivity
  set m := round ((k : ℝ) * alpha) with hm
  have hd0 : (k : ℝ) * alpha - m ≠ 0 := fun h => alpha_irr hk (by linarith)
  have hkd' : |(k : ℝ) * alpha - m| ≤ B := hkd
  have hm0 : 0 ≤ m := by
    have h1 := (abs_le.1 hkd').2
    have h2 := (abs_le.1 hkd').1
    have : (-1 : ℝ) < m := by linarith
    have : -1 < m := by exact_mod_cast this
    omega
  have hmcast : ((m.toNat : ℕ) : ℝ) = m := by exact_mod_cast Int.toNat_of_nonneg hm0
  rcases lt_or_gt_of_ne hd0 with hneg | hpos
  · -- below: take a multiple
    set δ' := m - (k : ℝ) * alpha with hδ'
    have hδ'pos : 0 < δ' := by linarith
    have hδ'le : δ' ≤ B := by
      have := (abs_le.1 hkd').1
      linarith
    set j := ⌊1 / δ'⌋₊ with hj
    have hj1 : 1 / δ' < j + 1 := Nat.lt_floor_add_one _
    have hj2 : (j : ℝ) ≤ 1 / δ' := Nat.floor_le (by positivity)
    have hjδ : (j : ℝ) * δ' ≤ 1 := by
      have := mul_le_mul_of_nonneg_right hj2 hδ'pos.le
      rwa [one_div, inv_mul_cancel₀ hδ'pos.ne'] at this
    have hjδ2 : 1 < ((j : ℝ) + 1) * δ' := by
      have := mul_lt_mul_of_pos_right hj1 hδ'pos
      rwa [one_div, inv_mul_cancel₀ hδ'pos.ne'] at this
    have hjpos : 1 ≤ j := by
      refine Nat.le_floor ?_
      rw [le_div_iff₀ hδ'pos]
      push_cast
      linarith
    have hm1 : 1 ≤ m := by
      have : (0 : ℝ) < m := by linarith
      have : 0 < m := by exact_mod_cast this
      omega
    have hjm : 1 ≤ j * m.toNat := by
      have : 1 ≤ m.toNat := by omega
      exact Nat.one_le_iff_ne_zero.2 (Nat.mul_ne_zero (by omega) (by omega))
    have hcast : ((j * m.toNat - 1 : ℕ) : ℝ) = (j : ℝ) * m - 1 := by
      rw [Nat.cast_sub hjm]; push_cast; rw [hmcast]
    have heq : ((j * k : ℕ) : ℝ) * alpha - ((j * m.toNat - 1 : ℕ) : ℝ) = 1 - j * δ' := by
      rw [hcast, hδ']; push_cast; ring
    have hjkpos : 0 < j * k := Nat.mul_pos (by omega) hk
    refine ⟨j * k, j * m.toNat - 1, hjkpos, ?_, ?_⟩
    · rw [heq]
      rcases lt_or_eq_of_le hjδ with h | h
      · linarith
      · exfalso
        apply alpha_irr hjkpos (m := ((j * m.toNat - 1 : ℕ) : ℤ))
        rw [Int.cast_natCast]
        linarith
    · rw [heq]; linarith
  · refine ⟨k, m.toNat, hk, ?_, ?_⟩
    · rw [hmcast]; linarith
    · rw [hmcast]
      have := (abs_le.1 hkd').2
      linarith

lemma exists_near_one (ε : ℝ) (hε : 0 < ε) (hε1 : ε ≤ 1) :
    ∃ q a : ℕ, 0 < a ∧ (2 : ℝ) ^ (q + a) < 3 ^ a ∧ (3 : ℝ) ^ a < (1 + ε) * 2 ^ (q + a) := by
  have hl2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hl1 : 0 < Real.log (1 + ε) := Real.log_pos (by linarith)
  obtain ⟨a, pp, ha, h1, h2⟩ := exists_above (Real.log (1 + ε) / Real.log 2) (by positivity)
  have hα : (a : ℝ) * alpha - pp = ((a : ℝ) * Real.log 3 - pp * Real.log 2) / Real.log 2 := by
    unfold alpha; field_simp
  rw [hα] at h1 h2
  rw [div_lt_div_iff_of_pos_right hl2] at h2
  have h1' : 0 < (a : ℝ) * Real.log 3 - pp * Real.log 2 := by
    by_contra h; have h := not_lt.1 h
    have := div_nonpos_of_nonpos_of_nonneg h hl2.le
    linarith
  have e1 : (2 : ℝ) ^ pp < 3 ^ a := by
    rw [← Real.log_lt_log_iff (by positivity) (by positivity), Real.log_pow, Real.log_pow]
    linarith
  have e2 : (3 : ℝ) ^ a < (1 + ε) * 2 ^ pp := by
    rw [← Real.log_lt_log_iff (by positivity) (by positivity), Real.log_pow,
      Real.log_mul (by positivity) (by positivity), Real.log_pow]
    linarith
  have hpa : a ≤ pp := by
    by_contra h; have h := not_le.1 h
    have h3 : (3 : ℝ) ^ (pp + 1) ≤ 3 ^ a := pow_le_pow_right₀ (by norm_num) (by omega)
    have h4 : (2 : ℝ) ^ pp ≤ 3 ^ pp := pow_le_pow_left₀ (by positivity) (by norm_num) _
    have h5 : (0 : ℝ) < 2 ^ pp := by positivity
    rw [pow_succ] at h3
    nlinarith
  refine ⟨pp - a, a, ha, ?_, ?_⟩ <;> rw [show pp - a + a = pp by omega]
  · exact e1
  · exact e2

/-- The zeros-first word `0^q 1^a`. -/
def zf (q a : ℕ) : Fin (q + a) → Fin 2 := fun i => if (i : ℕ) < q then 0 else 1

lemma sum_zf (q a : ℕ) : ∑ j ∈ Finset.range (q + a), (if ¬ j < q then 1 else 0 : ℕ) = a := by
  induction a with
  | zero => simp
  | succ a ih =>
    rw [← add_assoc, Finset.sum_range_succ, ih]
    simp

lemma ones_zf (q a : ℕ) : ones (zf q a) = a := by
  unfold ones
  rw [Finset.card_filter]
  have h : ∀ i : Fin (q + a), (if zf q a i = 1 then 1 else 0 : ℕ) =
      (fun j : ℕ => if ¬ j < q then 1 else 0) (i : ℕ) := by
    intro i
    simp only [zf]
    split_ifs <;> simp_all
  rw [Finset.sum_congr rfl (fun i _ => h i),
    Fin.sum_univ_eq_sum_range (fun j : ℕ => if ¬ j < q then 1 else 0) (q + a)]
  exact sum_zf q a

end NearOne

section Breach

lemma letter_lt {p : ℕ} (u : Fin p → Fin 2) {j : ℕ} (hj : j < p) :
    letter u j = u ⟨j, hj⟩ := by
  have hp : 0 < p := by omega
  simp only [letter, hp, ↓reduceDIte]
  congr 1
  exact Fin.ext (Nat.mod_eq_of_lt hj)

lemma rayE_step_zero {p : ℕ} (u : Fin p → Fin 2) (n : ℕ) (h : letter u n = 0) :
    (rayE u (n + 1) : ℝ) ≤ rayE u n / 2 + 1 / 2 := by
  have := stepE_le (letter u n) (rayE u n)
  rw [← rayE_succ, h, mr_zero rfl] at this
  linarith

lemma rayE_step_one {p : ℕ} (u : Fin p → Fin 2) (n : ℕ) (h : letter u n = 1) :
    (rayE u (n + 1) : ℝ) ≤ 3 / 2 * rayE u n + 1 / 2 := by
  have := stepE_le (letter u n) (rayE u n)
  rw [← rayE_succ, h, mr_one rfl] at this
  linarith

variable (q a : ℕ)

lemma letter_zf_zero (t j : ℕ) (hj : j < q) :
    letter (zf q a) (t * (q + a) + j) = 0 := by
  have hp : 0 < q + a := by omega
  rw [letter_mul_add _ hp, letter_lt _ (by omega : j < q + a)]
  simp [zf, hj]

lemma letter_zf_one (t j : ℕ) (hq : q ≤ j) (hj : j < q + a) :
    letter (zf q a) (t * (q + a) + j) = 1 := by
  have hp : 0 < q + a := by omega
  rw [letter_mul_add _ hp, letter_lt _ hj]
  simp [zf, not_lt.2 hq]

lemma zf_down (t j : ℕ) (hj : j ≤ q) :
    (rayE (zf q a) (t * (q + a) + j) : ℝ) - 1 ≤
      ((rayE (zf q a) (t * (q + a)) : ℝ) - 1) / 2 ^ j := by
  induction j with
  | zero => simp
  | succ j ih =>
    have hj' : j < q := by omega
    have ih := ih (by omega)
    have h1 := rayE_step_zero (zf q a) (t * (q + a) + j) (letter_zf_zero q a t j hj')
    have e : t * (q + a) + (j + 1) = t * (q + a) + j + 1 := by ring
    rw [e]
    have e2 : ((rayE (zf q a) (t * (q + a)) : ℝ) - 1) / 2 ^ (j + 1) =
        (((rayE (zf q a) (t * (q + a)) : ℝ) - 1) / 2 ^ j) / 2 := by
      rw [pow_succ]; ring
    rw [e2]
    linarith

lemma zf_up (t j : ℕ) (hj : j ≤ a) :
    (rayE (zf q a) (t * (q + a) + q + j) : ℝ) + 1 ≤
      (3 / 2) ^ j * ((rayE (zf q a) (t * (q + a) + q) : ℝ) + 1) := by
  induction j with
  | zero => simp
  | succ j ih =>
    have ih := ih (by omega)
    have h1 := rayE_step_one (zf q a) (t * (q + a) + q + j) (by
      have := letter_zf_one q a t (q + j) (by omega) (by omega)
      rwa [← add_assoc] at this)
    have e : t * (q + a) + q + (j + 1) = t * (q + a) + q + j + 1 := by ring
    rw [e]
    calc (rayE (zf q a) (t * (q + a) + q + j + 1) : ℝ) + 1
        ≤ 3 / 2 * ((rayE (zf q a) (t * (q + a) + q + j) : ℝ) + 1) := by linarith
      _ ≤ 3 / 2 * ((3 / 2) ^ j * ((rayE (zf q a) (t * (q + a) + q) : ℝ) + 1)) := by gcongr
      _ = _ := by ring

lemma zf_step (t : ℕ) :
    (rayE (zf q a) ((t + 1) * (q + a) + q) : ℝ) ≤
      ratio (zf q a) * ((rayE (zf q a) (t * (q + a) + q) : ℝ) + 1) + 1 := by
  have h1 := zf_up q a t a le_rfl
  have h2 := zf_down q a (t + 1) q le_rfl
  have e : t * (q + a) + q + a = (t + 1) * (q + a) := by ring
  rw [e] at h1
  have hr : ratio (zf q a) = (3 / 2) ^ a * (1 / 2) ^ q := by
    rw [ratio_eq, ones_zf]; congr 2; omega
  have hP : (0 : ℝ) < 2 ^ q := by positivity
  have h3 : (((rayE (zf q a) ((t + 1) * (q + a)) : ℝ) - 1) / 2 ^ q) ≤
      (3 / 2) ^ a * ((rayE (zf q a) (t * (q + a) + q) : ℝ) + 1) / 2 ^ q := by
    apply div_le_div_of_nonneg_right _ hP.le
    linarith
  have h4 : (3 / 2 : ℝ) ^ a * ((rayE (zf q a) (t * (q + a) + q) : ℝ) + 1) / 2 ^ q =
      ratio (zf q a) * ((rayE (zf q a) (t * (q + a) + q) : ℝ) + 1) := by
    rw [hr, one_div, inv_pow]; ring
  linarith

lemma zf_zero_le : (rayE (zf q a) (0 * (q + a) + q) : ℝ) ≤ 4 := by
  have h := zf_down q a 0 q le_rfl
  have h0 : (rayE (zf q a) (0 * (q + a)) : ℝ) = 4 := by simp [rayE]
  rw [h0] at h
  have h1 : (1 : ℝ) ≤ 2 ^ q := one_le_pow₀ (by norm_num)
  have h2 : ((4 : ℝ) - 1) / 2 ^ q ≤ 3 := by
    rw [div_le_iff₀ (by positivity)]; nlinarith
  linarith

lemma geom_aux (r K x0 : ℝ) (m : ℕ → ℝ) (hr : 1 < r) (hK : K * (r - 1) = r + 1)
    (h0 : m 0 ≤ x0) (hs : ∀ t, m (t + 1) ≤ r * (m t + 1) + 1) :
    ∀ t, m t + K ≤ r ^ t * (x0 + K) := by
  intro t
  induction t with
  | zero => simpa using h0
  | succ t ih =>
    have h1 := hs t
    have h2 : r * K = K + r + 1 := by linarith
    calc m (t + 1) + K ≤ r * (m t + K) := by nlinarith
      _ ≤ r * (r ^ t * (x0 + K)) := by gcongr
      _ = _ := by ring

lemma zf_count (hE : Expanding (zf q a)) (T N : ℕ)
    (h : ∀ t ≤ T, rayE (zf q a) (t * (q + a) + q) ≤ N) :
    T + 1 ≤ ghostCount (rayE (zf q a)) N := by
  have hp : 0 < q + a := pos_of_expanding _ hE
  have hinj : Function.Injective (fun t : ℕ => t * (q + a) + q) := by
    intro t t' htt
    have : t * (q + a) = t' * (q + a) := by simpa using htt
    exact Nat.eq_of_mul_eq_mul_right hp this
  have hsub : (fun t : ℕ => t * (q + a) + q) '' (↑(Finset.range (T + 1)) : Set ℕ) ⊆
      {n | rayE (zf q a) n ≤ N} := by
    rintro _ ⟨t, ht, rfl⟩
    exact h t (by simpa [Nat.lt_succ_iff] using ht)
  have := Set.ncard_le_ncard hsub (ray_finite _ hE N)
  rw [Set.ncard_image_of_injective _ hinj, Set.ncard_coe_finset, Finset.card_range] at this
  exact this

lemma zf_ratio_lt (ε : ℝ) (h1 : (2 : ℝ) ^ (q + a) < 3 ^ a)
    (h2 : (3 : ℝ) ^ a < (1 + ε) * 2 ^ (q + a)) :
    Expanding (zf q a) ∧ 1 < ratio (zf q a) ∧ ratio (zf q a) < 1 + ε := by
  have hE : Expanding (zf q a) := by
    unfold Expanding; rw [ones_zf]; exact_mod_cast h1
  have hr : ratio (zf q a) = 3 ^ a / 2 ^ (q + a) := by
    unfold ratio; rw [ones_zf, inv_pow, ← div_eq_mul_inv]
  have hP : (0 : ℝ) < 2 ^ (q + a) := by positivity
  refine ⟨hE, one_lt_ratio _ hE, ?_⟩
  rw [hr, div_lt_iff₀ hP]; exact h2

lemma breach (C : ℝ) (hC : 1 ≤ C) :
    ∃ q a : ℕ, Expanding (zf q a) ∧ ∃ N : ℕ, 1 ≤ N ∧
      C * Real.sqrt N < ghostCount (rayE (zf q a)) N := by
  set ε : ℝ := min 1 (1 / (22 * C ^ 2)) with hε
  have hC2 : 1 ≤ C ^ 2 := by nlinarith
  have hε0 : 0 < ε := lt_min one_pos (by positivity)
  have hε1 : ε ≤ 1 := min_le_left _ _
  have hε2 : ε ≤ 1 / (22 * C ^ 2) := min_le_right _ _
  obtain ⟨q, a, ha, h1, h2⟩ := exists_near_one ε hε0 hε1
  obtain ⟨hE, hr1, hr2⟩ := zf_ratio_lt q a ε h1 h2
  refine ⟨q, a, hE, ?_⟩
  set r := ratio (zf q a) with hr
  set ε' := r - 1 with hε'
  have hε'0 : 0 < ε' := by linarith
  have hε'1 : ε' < ε := by linarith
  set K := 2 / ε' + 1 with hK
  have hK0 : 0 < K := by positivity
  have hKr : K * (r - 1) = r + 1 := by
    rw [hK]; rw [← hε']; field_simp; linarith
  have hgeom := geom_aux r K 4 (fun t => (rayE (zf q a) (t * (q + a) + q) : ℝ)) hr1 hKr
    (by simpa using zf_zero_le q a) (fun t => zf_step q a t)
  set T := ⌊1 / ε'⌋₊ with hT
  set N := ⌈20 / ε'⌉₊ with hN
  have hx : 1 ≤ 1 / ε' := by rw [le_div_iff₀ hε'0]; linarith
  have hN0 : 20 / ε' ≤ N := Nat.le_ceil _
  have hN1 : (N : ℝ) < 20 / ε' + 1 := Nat.ceil_lt_add_one (by positivity)
  have hexp : Real.exp 1 < 2.72 := by linarith [Real.exp_one_lt_d9]
  have hcount : T + 1 ≤ ghostCount (rayE (zf q a)) N := by
    apply zf_count q a hE T N
    intro t ht
    have ht' : (t : ℝ) ≤ 1 / ε' := le_trans (by exact_mod_cast ht) (Nat.floor_le (by positivity))
    have hrt : r ^ t ≤ Real.exp 1 := by
      have h3 : r ≤ Real.exp ε' := by have := Real.add_one_le_exp ε'; rw [hε']; linarith
      calc r ^ t ≤ Real.exp ε' ^ t := pow_le_pow_left₀ (by linarith) h3 t
        _ = Real.exp (t * ε') := by rw [← Real.exp_nat_mul]
        _ ≤ Real.exp 1 := by
          apply Real.exp_le_exp.2
          rw [le_div_iff₀ hε'0] at ht'; linarith
    have h4 : 4 + K ≤ 7 / ε' := by
      rw [hK]
      have : 5 ≤ 5 / ε' := by rw [le_div_iff₀ hε'0]; linarith
      have e : 7 / ε' = 5 / ε' + 2 / ε' := by ring
      rw [e]; linarith
    have h5 := hgeom t
    have h6 : r ^ t * (4 + K) ≤ 2.72 * (7 / ε') := by
      have h7 : 0 ≤ 4 + K := by linarith
      calc r ^ t * (4 + K) ≤ Real.exp 1 * (7 / ε') := by
            apply mul_le_mul hrt h4 h7 (Real.exp_pos 1).le
        _ ≤ 2.72 * (7 / ε') := by gcongr
    have h8 : (rayE (zf q a) (t * (q + a) + q) : ℝ) ≤ N := by
      have : 2.72 * (7 / ε') ≤ 20 / ε' := by
        rw [← mul_div_assoc, div_le_div_iff_of_pos_right hε'0]; norm_num
      linarith
    exact_mod_cast h8
  have hxlt : 1 / ε' < T + 1 := Nat.lt_floor_add_one _
  have hxbig : 22 * C ^ 2 < 1 / ε' := by
    have : 1 / ε ≤ 1 / ε' := one_div_le_one_div_of_le hε'0 hε'1.le
    have h9 : 22 * C ^ 2 ≤ 1 / ε := by
      rw [le_div_iff₀ hε0]
      have := mul_le_mul_of_nonneg_left hε2 (by positivity : (0 : ℝ) ≤ 22 * C ^ 2)
      rw [mul_one_div_cancel (by positivity)] at this
      linarith
    have : 1 / ε < 1 / ε' := one_div_lt_one_div_of_lt hε'0 hε'1
    linarith
  have hN2 : (N : ℝ) ≤ 21 / ε' := by
    have : (1 : ℝ) ≤ 1 / ε' := hx
    have e : 21 / ε' = 20 / ε' + 1 / ε' := by ring
    linarith
  have hNge : (1 : ℝ) ≤ N := by
    have : 20 ≤ 20 / ε' := by rw [le_div_iff₀ hε'0]; linarith
    linarith
  refine ⟨N, by exact_mod_cast hNge, ?_⟩
  have hlt : C * Real.sqrt N < 1 / ε' := by
    by_contra hcon
    have hcon := not_lt.1 hcon
    have h10 : (1 / ε') ^ 2 ≤ (C * Real.sqrt N) ^ 2 := by
      have := (1 / ε')
      exact pow_le_pow_left₀ (by positivity) hcon 2
    rw [mul_pow, Real.sq_sqrt (Nat.cast_nonneg _)] at h10
    have h11 : C ^ 2 * (N : ℝ) ≤ C ^ 2 * (21 / ε') := by gcongr
    have h12 : (1 / ε') ^ 2 ≤ C ^ 2 * (21 / ε') := h10.trans h11
    have e : (1 / ε') ^ 2 = (1 / ε') * (1 / ε') := by ring
    have e2 : C ^ 2 * (21 / ε') = (21 * C ^ 2) * (1 / ε') := by ring
    rw [e, e2] at h12
    have hxpos : 0 < 1 / ε' := by positivity
    have := le_of_mul_le_mul_right h12 hxpos
    linarith
  have : (C * Real.sqrt N : ℝ) < (ghostCount (rayE (zf q a)) N : ℝ) := by
    have h13 : ((T + 1 : ℕ) : ℝ) ≤ (ghostCount (rayE (zf q a)) N : ℝ) := by exact_mod_cast hcount
    push_cast at h13
    linarith
  exact this

end Breach

section PartD

lemma ghostCount_sqrt {p : ℕ} (u : Fin p → Fin 2) (hE : Expanding u) (N : ℕ) (hN : 1 ≤ N) :
    (ghostCount (rayE u) N : ℝ) ≤
      ((p / Real.log (ratio u)) * (p + 2) + p) * Real.sqrt N := by
  have h1 := ghostCount_le u hE N hN
  have hlr : 0 < Real.log (ratio u) := Real.log_pos (one_lt_ratio u hE)
  have h3 := log_le_sqrt N hN
  have h4 := sqrt_ge_one N hN
  have h5 : Real.log (2 ^ (p - ones u) * (N : ℝ)) =
      ((p - ones u : ℕ) : ℝ) * Real.log 2 + Real.log N := by
    rw [Real.log_mul (by positivity) (by positivity), Real.log_pow]
  have h6 : ((p - ones u : ℕ) : ℝ) * Real.log 2 ≤ p := by
    have h7 : ((p - ones u : ℕ) : ℝ) ≤ p := by exact_mod_cast Nat.sub_le _ _
    have h8 : Real.log 2 < 1 := by linarith [Real.log_two_lt_d9]
    have h9 : 0 < Real.log 2 := Real.log_pos (by norm_num)
    have h10 : (0 : ℝ) ≤ ((p - ones u : ℕ) : ℝ) := Nat.cast_nonneg _
    nlinarith
  have hp : (0 : ℝ) ≤ p := Nat.cast_nonneg _
  set c := (p : ℝ) / Real.log (ratio u) with hc
  have hc0 : 0 ≤ c := by positivity
  have h9 : (p : ℝ) * Real.log (2 ^ (p - ones u) * (N : ℝ)) / Real.log (ratio u) =
      c * Real.log (2 ^ (p - ones u) * (N : ℝ)) := by
    rw [hc]; exact mul_div_right_comm _ _ _
  rw [h9] at h1
  have h10 : Real.log (2 ^ (p - ones u) * (N : ℝ)) ≤ (p + 2) * Real.sqrt N := by
    rw [h5]; nlinarith
  have h11 : c * Real.log (2 ^ (p - ones u) * (N : ℝ)) ≤ c * ((p + 2) * Real.sqrt N) := by
    gcongr
  have h12 : (p : ℝ) ≤ p * Real.sqrt N := by nlinarith
  nlinarith

lemma member_expanding {p : ℕ} (u : Fin p → Fin 2) (hE : Expanding u) :
    ∃ S : ParitySystem PointSpace, IsAdjoined S (rayE u) (letter u) ∧ S.C1 = 1 := by
  have hlr : 0 < Real.log (ratio u) := Real.log_pos (one_lt_ratio u hE)
  have hB0 : 0 ≤ (p / Real.log (ratio u)) * (p + 2) + p := by positivity
  obtain ⟨S, hS, -, h1, -⟩ := exists_member (rayE u) (letter u)
    ((p / Real.log (ratio u)) * (p + 2) + p) (((p / Real.log (ratio u)) * (p + 2) + p) + 1) 1
    (((p / Real.log (ratio u)) * (p + 2) + p) + 3) (rayE_pos u) (rayE_succ u)
    (ray_finite u hE) hB0 (ghostCount_sqrt u hE) (by linarith) (by linarith) le_rfl le_rfl
  exact ⟨S, hS, h1⟩

lemma ghostCount_log {p : ℕ} (u : Fin p → Fin 2) (hE : Expanding u) :
    ∃ K : ℝ, ∀ N : ℕ, 2 ≤ N → (ghostCount (rayE u) N : ℝ) ≤ K * Real.log N := by
  have hlr : 0 < Real.log (ratio u) := Real.log_pos (one_lt_ratio u hE)
  have h2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  set c := (p : ℝ) / Real.log (ratio u) with hc
  have hc0 : 0 ≤ c := by positivity
  refine ⟨c * (((p - ones u : ℕ) : ℝ) + 1) + p / Real.log 2, fun N hN => ?_⟩
  have h1 := ghostCount_le u hE N (by omega)
  have h5 : Real.log (2 ^ (p - ones u) * (N : ℝ)) =
      ((p - ones u : ℕ) : ℝ) * Real.log 2 + Real.log N := by
    rw [Real.log_mul (by positivity) (by positivity), Real.log_pow]
  have h9 : (p : ℝ) * Real.log (2 ^ (p - ones u) * (N : ℝ)) / Real.log (ratio u) =
      c * Real.log (2 ^ (p - ones u) * (N : ℝ)) := by
    rw [hc]; exact mul_div_right_comm _ _ _
  rw [h9, h5] at h1
  have hl : Real.log 2 ≤ Real.log N := Real.log_le_log (by norm_num) (by exact_mod_cast hN)
  have hz : (0 : ℝ) ≤ ((p - ones u : ℕ) : ℝ) := Nat.cast_nonneg _
  have h3 : ((p - ones u : ℕ) : ℝ) * Real.log 2 + Real.log N ≤
      (((p - ones u : ℕ) : ℝ) + 1) * Real.log N := by nlinarith
  have h4 : c * (((p - ones u : ℕ) : ℝ) * Real.log 2 + Real.log N) ≤
      c * ((((p - ones u : ℕ) : ℝ) + 1) * Real.log N) := by gcongr
  have h6 : (p : ℝ) ≤ p / Real.log 2 * Real.log N := by
    rw [div_mul_eq_mul_div, le_div_iff₀ h2]
    have : (0 : ℝ) ≤ p := Nat.cast_nonneg _
    nlinarith
  nlinarith

lemma unbounded (M : ℝ) : ∃ ε : ℝ, 0 < ε ∧ ∀ (p : ℕ) (u : Fin p → Fin 2), Expanding u →
    ratio u < 1 + ε → M < p / Real.log (ratio u) := by
  refine ⟨1 / (|M| + 1), by positivity, ?_⟩
  intro p u hE hr
  have hp : (1 : ℝ) ≤ p := by exact_mod_cast pos_of_expanding u hE
  have hlr : 0 < Real.log (ratio u) := Real.log_pos (one_lt_ratio u hE)
  have hle : Real.log (ratio u) ≤ ratio u - 1 := Real.log_le_sub_one_of_pos (ratio_pos u)
  have hlt : Real.log (ratio u) < 1 / (|M| + 1) := by linarith
  rw [lt_div_iff₀ hlr]
  have h1 : M * Real.log (ratio u) ≤ |M| * Real.log (ratio u) :=
    mul_le_mul_of_nonneg_right (le_abs_self M) hlr.le
  have h2 : |M| * Real.log (ratio u) ≤ |M| * (1 / (|M| + 1)) :=
    mul_le_mul_of_nonneg_left hlt.le (abs_nonneg M)
  have h3 : |M| * (1 / (|M| + 1)) < 1 := by
    rw [mul_one_div, div_lt_one (by positivity)]; linarith
  linarith

lemma near_one_exists (ε : ℝ) (hε : 0 < ε) :
    ∃ (p : ℕ) (u : Fin p → Fin 2), Expanding u ∧ ratio u < 1 + ε := by
  obtain ⟨q, a, -, h1, h2⟩ := exists_near_one (min ε 1) (lt_min hε one_pos) (min_le_right _ _)
  obtain ⟨hE, -, hr⟩ := zf_ratio_lt q a (min ε 1) h1 h2
  exact ⟨q + a, zf q a, hE, by have := min_le_left ε 1; linarith⟩

lemma nonuniform (C0 C1 C2 : ℝ) :
    ∃ (p : ℕ) (u : Fin p → Fin 2), Expanding u ∧
      ¬ ∃ S : ParitySystem PointSpace, IsAdjoined S (rayE u) (letter u) ∧
        S.C0 ≤ C0 ∧ S.C1 ≤ C1 ∧ S.C2 ≤ C2 := by
  obtain ⟨q, a, hE, N, hN, hlt⟩ := breach (max C0 1) (le_max_right _ _)
  refine ⟨q + a, zf q a, hE, ?_⟩
  rintro ⟨S, ⟨hT, hs, hpi⟩, h0, -, -⟩
  have h1 := S.ax1 N hN
  rw [hs, count_adj _ (ray_finite _ hE) N] at h1
  push_cast at h1
  rw [add_sub_cancel_left, abs_of_nonneg (Nat.cast_nonneg _)] at h1
  have h2 : S.C0 * Real.sqrt N ≤ max C0 1 * Real.sqrt N :=
    mul_le_mul_of_nonneg_right (h0.trans (le_max_left _ _)) (Real.sqrt_nonneg _)
  linarith

lemma instance_110 : ∃ S : ParitySystem PointSpace,
    IsAdjoined S (rayE u110) (letter u110) ∧ S.C0 = 60 ∧ S.C1 = 1 ∧ S.C2 = 60 :=
  exists_member (rayE u110) (letter u110) 51 60 1 60 (rayE_pos u110) (rayE_succ u110)
    (ray_finite u110 expanding_u110) (by norm_num) ghostCount_u110 (by norm_num) (by norm_num)
    le_rfl (by norm_num)

end PartD

/-- The statement of claim L34. -/
theorem claim : statement := by
  unfold statement
  refine ⟨part_a, part_b, part_c, ?_, unbounded, near_one_exists, nonuniform, instance_110⟩
  intro p u hE
  exact ⟨tendsto_rayE u hE, fun N hN => ghostCount_le u hE N hN, ghostCount_log u hE,
    member_expanding u hE⟩

end Collatz.L34
