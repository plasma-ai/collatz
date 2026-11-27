/-
Collatz/G2Divergence/L4602_FiniteWindowH2Transport/Proof.lean -- proof of
claim L4602.

Wiki claim: wiki/theory/g2_divergence/pole_excursions/L4602_finite_window_h2_transport
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Block counting (`core_block`): along an output run the input zeros are
  at most `K` (`zc_le`, the slope range), the zero-gap input-one
  positions form one interval (`zero_chain`), and the remaining
  input-one positions with nonzero gap are at most `(K+1) R` (`ns_card`,
  the gap range, by fibres of the zero count); hence at most
  `B = K + (K+1) R` positions of the run lie outside one block of input
  ones, which gives the input run of length `ℓ - 2B` at offset `B`.
* Runs and depth: `d_y(w) ≥ ℓ` makes `y` odd on `[w, w+ℓ)`
  (`odd_of_depth`), and an odd run of length `m` gives `d_x(w) ≥ m`
  (`depth_ge_of_odd_run`); `run_bound` combines them with the coefficient
  path to get `ℓ ≤ d_x(w+B) + 2B` (inequality (1) of the card).
* Window bound: the pd condition gives `3 d_x(t+u) ≤ 3V + 2u`
  (`three_depth_le_of_pd`); for `s ≤ H` the window length makes the run
  end inside the window and `3 d_y(t+s) - 2s ≤ 3V + 8B`; for `s ≥ H`
  the height condition gives `3 d_y(t+s) ≤ 2s` (`three_depth_le_of_height`).
* Transfer: cofinal bounded envelopes give H2 through L4506
  (`isH2_of_frequently_envelope_le`); divergence of `x` makes `y`
  unbounded along the windows, and an unbounded orbit of positive
  integers tends to infinity (`tendsto_of_unbounded`, a repeated value
  would make the orbit periodic); the global companion gives
  `d_y(t) ≤ d_x(t+B) + 2B` and then the envelope bound.
-/
import Collatz.G2Divergence.L4602_FiniteWindowH2Transport.Statement
import Collatz.G2Divergence.L4506_DepthEnvelopeH2Transfer.Proof

namespace Collatz.L4602

open Filter Collatz.L4506

section Core

variable (K R ℓ : ℕ) (e : ℕ → ℕ) (a δ : ℕ → ℚ)

/-- number of input-zero positions before `i` -/
def zc (e : ℕ → ℕ) (i : ℕ) : ℕ := ((Finset.range i).filter (fun m => e m ≠ 1)).card

theorem zc_succ (e : ℕ → ℕ) (i : ℕ) :
    zc e (i + 1) = zc e i + if e i ≠ 1 then 1 else 0 := by
  unfold zc
  rw [Finset.range_add_one, Finset.filter_insert]
  by_cases h : e i ≠ 1
  · rw [if_pos h, if_pos h, Finset.card_insert_of_notMem (by simp)]
  · rw [if_neg h, if_neg h]; simp

theorem zc_mono (e : ℕ → ℕ) {i j : ℕ} (h : i ≤ j) : zc e i ≤ zc e j := by
  unfold zc
  apply Finset.card_le_card
  intro m hm
  simp only [Finset.mem_filter, Finset.mem_range] at hm ⊢
  exact ⟨by omega, hm.2⟩

theorem zc_lt (e : ℕ → ℕ) {i m j : ℕ} (hi : i ≤ m) (hm : m < j) (hne : e m ≠ 1) :
    zc e i < zc e j := by
  have h1 := zc_mono e hi
  have h2 := zc_succ e m
  rw [if_pos hne] at h2
  have h3 := zc_mono e (show m + 1 ≤ j by omega)
  omega

theorem a_eq
    (ha : ∀ i < ℓ, a (i + 1) = if e i = 1 then a i else 3 * a i) :
    ∀ i ≤ ℓ, a i = 3 ^ zc e i * a 0 := by
  intro i
  induction i with
  | zero => intro _; simp [zc]
  | succ i ih =>
    intro hi
    rw [ha i (by omega), ih (by omega), zc_succ]
    by_cases h : e i = 1
    · simp [h]
    · simp [h, pow_succ]; ring

theorem zc_le (hpos : ∀ i ≤ ℓ, 0 < a i)
    (hA : ∀ i ≤ ℓ, ∀ j ≤ ℓ, a j < 3 ^ (K + 1) * a i)
    (ha : ∀ i < ℓ, a (i + 1) = if e i = 1 then a i else 3 * a i) :
    zc e ℓ ≤ K := by
  have h1 := a_eq ℓ e a ha ℓ le_rfl
  have h2 := hA 0 (Nat.zero_le _) ℓ le_rfl
  have h0 := hpos 0 (Nat.zero_le _)
  rw [h1] at h2
  have h3 : (3 : ℚ) ^ zc e ℓ < 3 ^ (K + 1) := by
    by_contra hc
    rw [not_lt] at hc
    nlinarith
  have h4 : zc e ℓ < K + 1 := by
    exact (pow_lt_pow_iff_right₀ (by norm_num : (1 : ℚ) < 3)).1 h3
  omega

/-- ones keep the gap scaled by 3/2 -/
theorem delta_run (hδ : ∀ i < ℓ, δ (i + 1) = if e i = 1 then 3 / 2 * δ i else 3 / 2 * (δ i - a i))
    (i d : ℕ) (hid : i + d ≤ ℓ) (h1 : ∀ m < d, e (i + m) = 1) :
    δ (i + d) = (3 / 2) ^ d * δ i := by
  induction d with
  | zero => simp
  | succ d ih =>
    rw [← Nat.add_assoc, hδ (i + d) (by omega), if_pos (h1 d (by omega)),
      ih (by omega) (fun m hm => h1 m (by omega)), pow_succ]
    ring

theorem delta_neg_succ (hpos : ∀ i ≤ ℓ, 0 < a i)
    (hδ : ∀ i < ℓ, δ (i + 1) = if e i = 1 then 3 / 2 * δ i else 3 / 2 * (δ i - a i))
    {i : ℕ} (hi : i < ℓ) (h : δ i < 0) : δ (i + 1) < 0 := by
  have := hpos i hi.le
  rw [hδ i hi]
  split_ifs <;> linarith

theorem delta_nonpos_succ (hpos : ∀ i ≤ ℓ, 0 < a i)
    (hδ : ∀ i < ℓ, δ (i + 1) = if e i = 1 then 3 / 2 * δ i else 3 / 2 * (δ i - a i))
    {i : ℕ} (hi : i < ℓ) (h : δ i ≤ 0) : δ (i + 1) ≤ 0 := by
  have := hpos i hi.le
  rw [hδ i hi]
  split_ifs <;> linarith

theorem delta_zero_succ (hpos : ∀ i ≤ ℓ, 0 < a i)
    (hδ : ∀ i < ℓ, δ (i + 1) = if e i = 1 then 3 / 2 * δ i else 3 / 2 * (δ i - a i))
    {i : ℕ} (hi : i < ℓ) (h : δ i = 0) (hne : e i ≠ 1) : δ (i + 1) < 0 := by
  have := hpos i hi.le
  rw [hδ i hi, if_neg hne, h]
  linarith

theorem delta_nonpos_run (hpos : ∀ i ≤ ℓ, 0 < a i)
    (hδ : ∀ i < ℓ, δ (i + 1) = if e i = 1 then 3 / 2 * δ i else 3 / 2 * (δ i - a i))
    (i d : ℕ) (hid : i + d ≤ ℓ) (h : δ i ≤ 0) : δ (i + d) ≤ 0 := by
  induction d with
  | zero => simpa using h
  | succ d ih =>
    rw [← Nat.add_assoc]
    exact delta_nonpos_succ ℓ e a δ hpos hδ (by omega) (ih (by omega))

/-- between two zero-gap states every step is an input one -/
theorem zero_chain (hpos : ∀ i ≤ ℓ, 0 < a i)
    (hδ : ∀ i < ℓ, δ (i + 1) = if e i = 1 then 3 / 2 * δ i else 3 / 2 * (δ i - a i))
    (i : ℕ) (h0 : δ i = 0) :
    ∀ d, i + d ≤ ℓ → δ (i + d) = 0 → ∀ m < d, e (i + m) = 1 := by
  intro d
  induction d with
  | zero => intro _ _ m hm; omega
  | succ d ih =>
    intro hid hd m hm
    have hnp := delta_nonpos_run ℓ e a δ hpos hδ i d (by omega) h0.le
    have hz : δ (i + d) = 0 := by
      by_contra hne
      have hlt : δ (i + d) < 0 := lt_of_le_of_ne hnp hne
      have := delta_neg_succ ℓ e a δ hpos hδ (show i + d < ℓ by omega) hlt
      rw [← Nat.add_assoc] at hd
      linarith
    have he : e (i + d) = 1 := by
      by_contra hne
      have := delta_zero_succ ℓ e a δ hpos hδ (show i + d < ℓ by omega) hz hne
      rw [← Nat.add_assoc] at hd
      linarith
    rcases Nat.lt_succ_iff_lt_or_eq.1 hm with hm | hm
    · exact ih (by omega) hz m hm
    · subst hm; exact he

theorem ns_pair (hδ : ∀ i < ℓ, δ (i + 1) = if e i = 1 then 3 / 2 * δ i else 3 / 2 * (δ i - a i))
    (hG : ∀ i ≤ ℓ, ∀ j ≤ ℓ, δ i ≠ 0 → δ j ≠ 0 → |δ j| < (3 / 2) ^ R * |δ i|)
    {i j : ℕ} (hij : i ≤ j) (hj : j < ℓ) (hzc : zc e i = zc e j) (hi1 : δ i ≠ 0) (hj1 : δ j ≠ 0) :
    j < i + R := by
  have h1 : ∀ m < j - i, e (i + m) = 1 := by
    intro m hm
    by_contra hne
    have := zc_lt e (i := i) (m := i + m) (j := j) (by omega) (by omega) hne
    omega
  have h2 := delta_run ℓ e a δ hδ i (j - i) (by omega) h1
  rw [show i + (j - i) = j by omega] at h2
  have h3 := hG i (by omega) j (by omega) hi1 hj1
  rw [h2, abs_mul, abs_pow, abs_of_pos (by norm_num : (0:ℚ) < 3 / 2)] at h3
  have h4 : (3 / 2 : ℚ) ^ (j - i) < (3 / 2) ^ R := by
    have : 0 < |δ i| := abs_pos.2 hi1
    exact lt_of_mul_lt_mul_right h3 this.le
  have h5 := (pow_lt_pow_iff_right₀ (by norm_num : (1 : ℚ) < 3 / 2)).1 h4
  omega

theorem ns_card (hpos : ∀ i ≤ ℓ, 0 < a i)
    (hA : ∀ i ≤ ℓ, ∀ j ≤ ℓ, a j < 3 ^ (K + 1) * a i)
    (ha : ∀ i < ℓ, a (i + 1) = if e i = 1 then a i else 3 * a i)
    (hδ : ∀ i < ℓ, δ (i + 1) = if e i = 1 then 3 / 2 * δ i else 3 / 2 * (δ i - a i))
    (hG : ∀ i ≤ ℓ, ∀ j ≤ ℓ, δ i ≠ 0 → δ j ≠ 0 → |δ j| < (3 / 2) ^ R * |δ i|) :
    ((Finset.range ℓ).filter (fun i => e i = 1 ∧ δ i ≠ 0)).card ≤ R * (K + 1) := by
  set Ns := (Finset.range ℓ).filter (fun i => e i = 1 ∧ δ i ≠ 0) with hNs
  have hz := zc_le K ℓ e a hpos hA ha
  have himg : (Ns.image (zc e)).card ≤ K + 1 := by
    have : Ns.image (zc e) ⊆ Finset.range (K + 1) := by
      intro v hv
      obtain ⟨i, hi, rfl⟩ := Finset.mem_image.1 hv
      have hi' := (Finset.mem_filter.1 hi).1
      rw [Finset.mem_range] at hi' ⊢
      have := zc_mono e (show i ≤ ℓ by omega)
      omega
    simpa using Finset.card_le_card this
  have hfib : ∀ v ∈ Ns.image (zc e), (Ns.filter fun x => zc e x = v).card ≤ R := by
    intro v _
    set S := Ns.filter fun x => zc e x = v with hS
    by_cases hne : S.Nonempty
    · set m := S.min' hne with hm
      have hsub : S ⊆ Finset.Ico m (m + R) := by
        intro j hj
        have hjS := hj
        rw [hS, Finset.mem_filter] at hjS
        have hmS : m ∈ S := S.min'_mem hne
        have hmS' := hmS
        rw [hS, Finset.mem_filter] at hmS'
        have hmj : m ≤ j := S.min'_le j hj
        rw [Finset.mem_Ico]
        refine ⟨hmj, ?_⟩
        have hmN := (Finset.mem_filter.1 hmS'.1).2
        have hjN := (Finset.mem_filter.1 hjS.1)
        exact ns_pair R ℓ e a δ hδ hG hmj (Finset.mem_range.1 hjN.1) (by rw [hmS'.2, hjS.2])
          hmN.2 hjN.2.2
      have := Finset.card_le_card hsub
      simpa using this
    · rw [Finset.not_nonempty_iff_eq_empty] at hne
      rw [hne]; simp
  have := Finset.card_le_mul_card_image Ns R hfib
  calc Ns.card ≤ R * (Ns.image (zc e)).card := this
    _ ≤ R * (K + 1) := Nat.mul_le_mul_left _ himg

/-- the core block lemma: on an output run of length `ℓ`, the input is one on
`[B, ℓ - B)` -/
theorem core_block (hpos : ∀ i ≤ ℓ, 0 < a i)
    (hA : ∀ i ≤ ℓ, ∀ j ≤ ℓ, a j < 3 ^ (K + 1) * a i)
    (ha : ∀ i < ℓ, a (i + 1) = if e i = 1 then a i else 3 * a i)
    (hδ : ∀ i < ℓ, δ (i + 1) = if e i = 1 then 3 / 2 * δ i else 3 / 2 * (δ i - a i))
    (hG : ∀ i ≤ ℓ, ∀ j ≤ ℓ, δ i ≠ 0 → δ j ≠ 0 → |δ j| < (3 / 2) ^ R * |δ i|) :
    ∀ i, K + (K + 1) * R ≤ i → i + (K + (K + 1) * R) < ℓ → e i = 1 := by
  intro i hiB hiℓ
  set B := K + (K + 1) * R with hB
  set C := (Finset.range ℓ).filter (fun i => ¬ (δ i = 0 ∧ e i = 1)) with hC
  have hCcard : C.card ≤ B := by
    have hsub : C ⊆ (Finset.range ℓ).filter (fun m => e m ≠ 1) ∪
        (Finset.range ℓ).filter (fun i => e i = 1 ∧ δ i ≠ 0) := by
      intro m hm
      rw [hC, Finset.mem_filter] at hm
      rw [Finset.mem_union, Finset.mem_filter, Finset.mem_filter]
      by_cases he : e m = 1
      · right
        refine ⟨hm.1, he, fun h0 => hm.2 ⟨h0, he⟩⟩
      · left; exact ⟨hm.1, he⟩
    have h1 := Finset.card_le_card hsub
    have h2 := Finset.card_union_le ((Finset.range ℓ).filter (fun m => e m ≠ 1))
      ((Finset.range ℓ).filter (fun i => e i = 1 ∧ δ i ≠ 0))
    have h3 := zc_le K ℓ e a hpos hA ha
    have h4 := ns_card K R ℓ e a δ hpos hA ha hδ hG
    have h5 : zc e ℓ = ((Finset.range ℓ).filter (fun m => e m ≠ 1)).card := rfl
    have h6 : (K + 1) * R = R * (K + 1) := Nat.mul_comm _ _
    omega
  by_contra hne
  have hiC : ∀ m, m < ℓ → e m ≠ 1 → m ∈ C := by
    intro m hm he
    rw [hC, Finset.mem_filter]
    exact ⟨Finset.mem_range.2 hm, fun h => he h.2⟩
  by_cases hA' : ∃ g, g < i ∧ δ g = 0 ∧ e g = 1
  · obtain ⟨g, hg, hg0, hg1⟩ := hA'
    by_cases hB' : ∃ g', i < g' ∧ g' < ℓ ∧ δ g' = 0 ∧ e g' = 1
    · obtain ⟨g', hg', hg'ℓ, hg'0, _⟩ := hB'
      have := zero_chain ℓ e a δ hpos hδ g hg0 (g' - g) (by omega)
        (by rw [show g + (g' - g) = g' by omega]; exact hg'0) (i - g) (by omega)
      rw [show g + (i - g) = i by omega] at this
      exact hne this
    · push Not at hB'
      have hsub : Finset.Ico i ℓ ⊆ C := by
        intro m hm
        rw [Finset.mem_Ico] at hm
        by_cases hmi : m = i
        · subst hmi; exact hiC m (by omega) hne
        · rw [hC, Finset.mem_filter]
          refine ⟨Finset.mem_range.2 hm.2, fun h => ?_⟩
          exact absurd h.2 (hB' m (by omega) hm.2 h.1)
      have := Finset.card_le_card hsub
      simp at this
      omega
  · push Not at hA'
    have hsub : Finset.range (i + 1) ⊆ C := by
      intro m hm
      rw [Finset.mem_range] at hm
      by_cases hmi : m = i
      · subst hmi; exact hiC m (by omega) hne
      · rw [hC, Finset.mem_filter]
        refine ⟨Finset.mem_range.2 (by omega), fun h => ?_⟩
        exact absurd h.2 (hA' m (by omega) h.1)
    have := Finset.card_le_card hsub
    simp at this
    omega

end Core


/-! Runs and depth -/

theorem depth_sub (y₀ w i : ℕ) (h : i ≤ depth y₀ w) : depth y₀ (w + i) + i = depth y₀ w := by
  induction i with
  | zero => simp
  | succ i ih =>
    have h1 := ih (by omega)
    have h2 := depth_succ (x₀ := y₀) (k := w + i) (by omega)
    show depth y₀ (w + i + 1) + (i + 1) = depth y₀ w
    omega

theorem odd_of_depth {y₀ w ℓ i : ℕ} (hℓ : ℓ ≤ depth y₀ w) (hi : i < ℓ) :
    collatzT^[w + i] y₀ % 2 = 1 := by
  have h1 := depth_sub y₀ w i (by omega)
  have h2 : 2 ∣ collatzT^[w + i] y₀ + 1 := dvd_of_one_le_padicValNat (by
    show 1 ≤ depth y₀ (w + i)
    omega)
  omega

theorem depth_ge_of_odd_run (x₀ : ℕ) :
    ∀ (m w : ℕ), (∀ j < m, collatzT^[w + j] x₀ % 2 = 1) → m ≤ depth x₀ w := by
  intro m
  induction m with
  | zero => intro w _; exact Nat.zero_le _
  | succ m ih =>
    intro w h
    have h0 := h 0 (by omega)
    rw [Nat.add_zero] at h0
    have h1 : 1 ≤ depth x₀ w := by
      apply one_le_padicValNat_of_dvd (by omega : collatzT^[w] x₀ + 1 ≠ 0)
      omega
    have h2 := depth_succ (x₀ := x₀) (k := w) h1
    have h3 := ih (w + 1) (by
      intro j hj
      have := h (j + 1) (by omega)
      rwa [show w + (j + 1) = w + 1 + j by omega] at this)
    omega

/-! The coefficient step on an output-odd step -/

theorem stepCoeff_f1 (p : ℚ × ℚ) (e : ℕ) (he : e = 0 ∨ e = 1) :
    (stepCoeff p e 1).1 = (if e = 1 then p.1 else 3 * p.1) ∧
    gap (stepCoeff p e 1) = if e = 1 then 3 / 2 * gap p else 3 / 2 * (gap p - p.1) := by
  rcases he with rfl | rfl
  · refine ⟨by simp only [stepCoeff]; norm_num, ?_⟩
    simp only [stepCoeff, gap]
    norm_num
    ring
  · refine ⟨by simp only [stepCoeff]; norm_num, ?_⟩
    simp only [stepCoeff, gap]
    norm_num
    ring

/-! The run bound: `ℓ ≤ d_x(w+B) + 2B` -/

theorem run_bound {F : Finset (ℚ × ℚ)} {K R : ℕ} (hpos : PosSlopes F) (hK : SlopeRange F K)
    (hR : GapRange F R) {x₀ y₀ : ℕ} {c : ℕ → ℚ × ℚ} {t₀ N : ℕ}
    (hw : IsAffineWindow F x₀ y₀ c t₀ N) {w ℓ : ℕ} (hw0 : t₀ ≤ w) (hwN : w + ℓ ≤ t₀ + N)
    (hℓ : ℓ ≤ depth y₀ w) :
    ℓ ≤ depth x₀ (w + blockBound K R) + 2 * blockBound K R := by
  obtain ⟨hF, hy, hstep⟩ := hw
  have hB : blockBound K R = K + (K + 1) * R := rfl
  by_cases hsmall : ℓ ≤ 2 * blockBound K R
  · omega
  have hcore := core_block K R ℓ (fun i => collatzT^[w + i] x₀ % 2)
    (fun i => (c (w + i)).1) (fun i => gap (c (w + i)))
    (fun i hi => hpos _ (hF (w + i) (by omega) (by omega)))
    (fun i hi j hj => hK _ (hF (w + i) (by omega) (by omega)) _ (hF (w + j) (by omega) (by omega)))
    (fun i hi => by
      have h1 := hstep (w + i) (by omega) (by omega)
      have h2 := (stepCoeff_f1 (c (w + i)) (collatzT^[w + i] x₀ % 2) (by omega)).1
      have h3 : collatzT^[w + i] y₀ % 2 = 1 := odd_of_depth hℓ hi
      rw [h3] at h1
      show (c (w + i + 1)).1 = _
      rw [h1]
      exact h2)
    (fun i hi => by
      have h1 := hstep (w + i) (by omega) (by omega)
      have h2 := (stepCoeff_f1 (c (w + i)) (collatzT^[w + i] x₀ % 2) (by omega)).2
      have h3 : collatzT^[w + i] y₀ % 2 = 1 := odd_of_depth hℓ hi
      rw [h3] at h1
      show gap (c (w + i + 1)) = _
      rw [h1]
      exact h2)
    (fun i hi j hj hi0 hj0 => by
      have hgi := hF (w + i) (by omega) (by omega)
      have hgj := hF (w + j) (by omega) (by omega)
      exact hR.1 ⟨_, hgi, hi0⟩ _ hgi _ hgj hi0 hj0)
  have := depth_ge_of_odd_run x₀ (ℓ - 2 * blockBound K R) (w + blockBound K R) (by
    intro j hj
    have h := hcore (blockBound K R + j) (by omega) (by omega)
    simpa [Nat.add_assoc] using h)
  omega

/-! The pd and height bounds -/

theorem three_depth_le_of_pd {x₀ t V : ℕ} (hpd : IsPd x₀ t) (hV : depth x₀ t ≤ V) (u : ℕ) :
    3 * depth x₀ (t + u) ≤ 3 * V + 2 * u := by
  have h := hpd u
  simp only [score] at h
  omega

theorem three_depth_le_of_height {y₀ t H s : ℕ}
    (hH : (collatzT^[t] y₀ + 1) ^ 3 * 27 ^ H ≤ 32 ^ H) (hs : H ≤ s) :
    3 * depth y₀ (t + s) ≤ 2 * s := by
  set m := collatzT^[t] y₀ + 1 with hm
  set d := depth y₀ (t + s) with hd
  have h1 : 2 ^ (d + s) ≤ 3 ^ s * m := by
    rw [pow_add]
    calc 2 ^ d * 2 ^ s ≤ (collatzT^[t + s] y₀ + 1) * 2 ^ s :=
          Nat.mul_le_mul_right _ (two_pow_depth_le _ _)
      _ = 2 ^ s * (collatzT^[t + s] y₀ + 1) := mul_comm _ _
      _ ≤ 3 ^ s * m := orbit_growth _ _ _
  have h2 : 2 ^ (3 * d + 3 * s) ≤ 27 ^ s * m ^ 3 := by
    calc 2 ^ (3 * d + 3 * s) = (2 ^ (d + s)) ^ 3 := by rw [← pow_mul]; ring_nf
      _ ≤ (3 ^ s * m) ^ 3 := Nat.pow_le_pow_left h1 3
      _ = 27 ^ s * m ^ 3 := by
          rw [mul_pow, ← pow_mul, mul_comm s 3, pow_mul]; norm_num
  obtain ⟨k, rfl⟩ : ∃ k, s = H + k := ⟨s - H, by omega⟩
  have h3 : 27 ^ (H + k) * m ^ 3 ≤ 32 ^ (H + k) := by
    calc 27 ^ (H + k) * m ^ 3 = 27 ^ k * (m ^ 3 * 27 ^ H) := by rw [pow_add]; ring
      _ ≤ 27 ^ k * 32 ^ H := Nat.mul_le_mul_left _ hH
      _ ≤ 32 ^ k * 32 ^ H := Nat.mul_le_mul_right _ (Nat.pow_le_pow_left (by norm_num) k)
      _ = 32 ^ (H + k) := by rw [pow_add]; ring
  have h4 : 2 ^ (3 * d + 3 * (H + k)) ≤ 2 ^ (5 * (H + k)) := by
    calc 2 ^ (3 * d + 3 * (H + k)) ≤ 32 ^ (H + k) := h2.trans h3
      _ = 2 ^ (5 * (H + k)) := by rw [pow_mul]; norm_num
  have := (Nat.pow_le_pow_iff_right (by norm_num : 1 < 2)).1 h4
  omega

/-! The window bound -/

theorem score_le_of_good {F : Finset (ℚ × ℚ)} {K R V : ℕ} (hpos : PosSlopes F)
    (hK : SlopeRange F K) (hR : GapRange F R) {x₀ y₀ : ℕ} {c : ℕ → ℚ × ℚ} {t N H : ℕ}
    (hg : IsGoodWindow F K R V x₀ y₀ c t N H) (s : ℕ) :
    score y₀ t s ≤ 3 * (V : ℤ) + 8 * (blockBound K R : ℤ) := by
  obtain ⟨hw, hpd, hV, hH, hN⟩ := hg
  simp only [score]
  by_cases hs : s ≤ H
  · have hr := run_bound hpos hK hR hw (w := t + s) (ℓ := min (depth y₀ (t + s)) (N - s))
      (by omega) (by omega) (min_le_left _ _)
    have hp := three_depth_le_of_pd hpd hV (s + blockBound K R)
    rw [show t + (s + blockBound K R) = t + s + blockBound K R by omega] at hp
    omega
  · have := three_depth_le_of_height hH (show H ≤ s by omega)
    omega

theorem window_bound_main : windowBound := by
  intro F K R hpos hK hR V x₀ y₀ _ _ c t N H hg
  obtain ⟨s, hs⟩ := exists_score_eq y₀ t
  rw [← hs]
  exact score_le_of_good hpos hK hR hg s


/-! Divergence: an unbounded orbit tends to infinity -/

theorem orbit_periodic {y₀ t₁ t₂ : ℕ} (h12 : t₁ < t₂) (heq : collatzT^[t₁] y₀ = collatzT^[t₂] y₀) :
    ∀ n, collatzT^[n] y₀ ≤ ∑ m ∈ Finset.range t₂, collatzT^[m] y₀ := by
  have hper : ∀ k, collatzT^[t₂ + k] y₀ = collatzT^[t₁ + k] y₀ := by
    intro k
    rw [Nat.add_comm t₂ k, Nat.add_comm t₁ k, Function.iterate_add_apply,
      Function.iterate_add_apply, heq]
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    by_cases hn : n < t₂
    · exact Finset.single_le_sum (f := fun m => collatzT^[m] y₀) (fun _ _ => Nat.zero_le _)
        (Finset.mem_range.2 hn)
    · obtain ⟨k, rfl⟩ : ∃ k, n = t₂ + k := ⟨n - t₂, by omega⟩
      rw [hper k]
      exact ih _ (by omega)

theorem tendsto_of_unbounded {y₀ : ℕ} (h : ∀ M : ℕ, ∃ t, M ≤ collatzT^[t] y₀) :
    Tendsto (fun t => collatzT^[t] y₀) atTop atTop := by
  rw [tendsto_atTop_atTop]
  intro M
  by_contra hcon
  push Not at hcon
  have hinf : Set.Infinite {t : ℕ | collatzT^[t] y₀ < M} := by
    apply Set.infinite_of_forall_exists_gt
    intro n
    obtain ⟨t, ht, hlt⟩ := hcon (n + 1)
    exact ⟨t, hlt, by omega⟩
  obtain ⟨t₁, h1, t₂, h2, hne, heq⟩ := hinf.exists_ne_map_eq_of_mapsTo
    (f := fun t => collatzT^[t] y₀) (t := Set.Iio M) (fun t ht => ht) (Set.finite_Iio M)
  rcases lt_or_gt_of_ne hne with hlt | hlt
  · obtain ⟨t, ht⟩ := h (∑ m ∈ Finset.range t₂, collatzT^[m] y₀ + 1)
    have := orbit_periodic hlt heq t
    omega
  · obtain ⟨t, ht⟩ := h (∑ m ∈ Finset.range t₁, collatzT^[m] y₀ + 1)
    have := orbit_periodic hlt heq.symm t
    omega

theorem exists_lower (F : Finset (ℚ × ℚ)) (hpos : PosSlopes F) :
    ∃ α β : ℚ, 0 < α ∧ ∀ p ∈ F, α ≤ p.1 ∧ β ≤ p.2 := by
  rcases F.eq_empty_or_nonempty with rfl | hne
  · exact ⟨1, 0, one_pos, by simp⟩
  · obtain ⟨p₀, hp₀, h₀⟩ := F.exists_min_image Prod.fst hne
    obtain ⟨q₀, hq₀, h₁⟩ := F.exists_min_image Prod.snd hne
    exact ⟨p₀.1, q₀.2, hpos p₀ hp₀, fun p hp => ⟨h₀ p hp, h₁ p hp⟩⟩

/-! The cofinal and global transfers -/

theorem cofinal_main : cofinalTransfer := by
  intro F K R hpos hK hR V x₀ y₀ _ _ hwin
  have hfreq : ∃ B : ℤ, ∀ N : ℕ, ∃ k : ℕ, N ≤ k ∧ envelope y₀ k ≤ B := by
    refine ⟨3 * (V : ℤ) + 8 * (blockBound K R : ℤ), fun N => ?_⟩
    obtain ⟨t, ht, c, N', H, hg⟩ := hwin N
    exact ⟨t, ht, window_bound_main F K R hpos hK hR V x₀ y₀ ‹_› ‹_› c t N' H hg⟩
  refine ⟨isH2_of_frequently_envelope_le hfreq, fun hx => tendsto_of_unbounded fun M => ?_⟩
  obtain ⟨α, β, hα, hαβ⟩ := exists_lower F hpos
  obtain ⟨N₀, hN₀⟩ := Filter.eventually_atTop.1 (tendsto_atTop.1 hx ⌈((M : ℚ) - β) / α⌉₊)
  obtain ⟨t, ht, c, N', H, hg⟩ := hwin N₀
  obtain ⟨⟨hF, hy, _⟩, _⟩ := hg
  have hmem := hF t le_rfl (Nat.le_add_right _ _)
  have h1 := hy t le_rfl (Nat.le_add_right _ _)
  have h2 := hαβ _ hmem
  have h3 : ⌈((M : ℚ) - β) / α⌉₊ ≤ collatzT^[t] x₀ := hN₀ t ht
  have h4 : ((M : ℚ) - β) / α ≤ ((collatzT^[t] x₀ : ℕ) : ℚ) :=
    (Nat.le_ceil _).trans (by exact_mod_cast h3)
  rw [div_le_iff₀ hα] at h4
  refine ⟨t, ?_⟩
  have h5 : (M : ℚ) ≤ ((collatzT^[t] y₀ : ℕ) : ℚ) := by
    rw [h1]
    have hx0 : (0 : ℚ) ≤ ((collatzT^[t] x₀ : ℕ) : ℚ) := Nat.cast_nonneg _
    nlinarith [h2.1, h2.2]
  exact_mod_cast h5


theorem depth_le_global {F : Finset (ℚ × ℚ)} {K R : ℕ} (hpos : PosSlopes F)
    (hK : SlopeRange F K) (hR : GapRange F R) {x₀ y₀ : ℕ} {c : ℕ → ℚ × ℚ}
    (hc : ∀ N : ℕ, IsAffineWindow F x₀ y₀ c 0 N) (t : ℕ) :
    depth y₀ t ≤ depth x₀ (t + blockBound K R) + 2 * blockBound K R :=
  run_bound hpos hK hR (hc (t + depth y₀ t)) (w := t) (ℓ := depth y₀ t) (Nat.zero_le _)
    (by omega) le_rfl

theorem envelope_le_global {F : Finset (ℚ × ℚ)} {K R : ℕ} (hpos : PosSlopes F)
    (hK : SlopeRange F K) (hR : GapRange F R) {x₀ y₀ : ℕ} {c : ℕ → ℚ × ℚ}
    (hc : ∀ N : ℕ, IsAffineWindow F x₀ y₀ c 0 N) (t : ℕ) :
    envelope y₀ t ≤ envelope x₀ (t + blockBound K R) + 6 * (blockBound K R : ℤ) := by
  obtain ⟨s, hs⟩ := exists_score_eq y₀ t
  rw [← hs]
  have h1 := depth_le_global hpos hK hR hc (t + s)
  have h2 := score_le_envelope x₀ (t + blockBound K R) s
  simp only [score] at h2 ⊢
  rw [show t + blockBound K R + s = t + s + blockBound K R by omega] at h2
  omega

theorem global_main : globalTransfer := by
  intro F K R hpos hK hR x₀ y₀ _ _ c hc
  refine ⟨envelope_le_global hpos hK hR hc, fun hx => ?_⟩
  obtain ⟨B, hB⟩ := frequently_envelope_le_of_isH2 hx
  refine isH2_of_frequently_envelope_le ⟨B + 6 * (blockBound K R : ℤ), fun N => ?_⟩
  obtain ⟨k, hk, hkB⟩ := hB (N + blockBound K R)
  refine ⟨k - blockBound K R, by omega, ?_⟩
  have h := envelope_le_global hpos hK hR hc (k - blockBound K R)
  rw [show k - blockBound K R + blockBound K R = k by omega] at h
  omega

theorem claim : statement :=
  ⟨window_bound_main, cofinal_main, global_main⟩

end Collatz.L4602
