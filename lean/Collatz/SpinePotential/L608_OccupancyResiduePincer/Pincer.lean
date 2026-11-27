/-
Collatz/SpinePotential/L608_OccupancyResiduePincer/Pincer.lean --
claim L608, N23 and N23*: the pincer's two counts, the empty drift arm,
and the all-visit count.
-/
import Collatz.SpinePotential.L608_OccupancyResiduePincer.WordCount
import Collatz.SpinePotential.L608_OccupancyResiduePincer.Certificate
import Collatz.SpinePotential.L607_TransducerCarrySustainability.Proof

namespace Collatz.L608

open Filter

/-! ### The no-dip parity force -/

/-- `n_k^49 ≤ L_k^50`. -/
theorem pincer_capacityCut_spec (k : ℕ) : afsClassStart k ^ 49 ≤ capacityCut k ^ 50 := by
  have hne : ({L : ℕ | afsClassStart k ^ 49 ≤ L ^ 50} : Set ℕ).Nonempty := by
    refine ⟨afsClassStart k, ?_⟩
    show afsClassStart k ^ 49 ≤ afsClassStart k ^ 50
    rcases Nat.eq_zero_or_pos (afsClassStart k) with h | h
    · rw [h]; simp
    · exact Nat.pow_le_pow_right h (by norm_num)
  exact Nat.sInf_mem hne

/-- The odd-step count of the first `s` steps from `y`. -/
private def pincerOdd (s y : ℕ) : ℕ :=
  ((Finset.range s).filter fun j => collatzT^[j] y % 2 = 1).card

private theorem pincerOdd_succ (s y : ℕ) :
    pincerOdd (s + 1) y = pincerOdd s y + if collatzT^[s] y % 2 = 1 then 1 else 0 := by
  unfold pincerOdd
  rw [Finset.range_add_one, Finset.filter_insert]
  split_ifs with h
  · rw [Finset.card_insert_of_notMem (by simp)]
  · rfl

private theorem pincerOdd_le (s y : ℕ) : pincerOdd s y ≤ s :=
  (Finset.card_filter_le _ _).trans (Finset.card_range s).le

/-- The paid shortcut product: while every source stays at least `L ≥ 1`,
`2^s T^s(y) ≤ y 3^O (1 + 1/(3L))^O`. -/
private theorem pincer_iterate_le {y L : ℕ} (hL : 1 ≤ L) :
    ∀ s : ℕ, (∀ j < s, L ≤ collatzT^[j] y) →
      (2 : ℝ) ^ s * (collatzT^[s] y : ℝ) ≤
        (y : ℝ) * 3 ^ pincerOdd s y * (1 + 1 / (3 * (L : ℝ))) ^ pincerOdd s y
  | 0, _ => by simp [pincerOdd]
  | s + 1, h => by
    have ih := pincer_iterate_le hL s (fun j hj => h j (by omega))
    have hx := h s (by omega)
    rw [pincerOdd_succ, Function.iterate_succ_apply']
    generalize collatzT^[s] y = x at ih hx ⊢
    have hLr : (1 : ℝ) ≤ L := by exact_mod_cast hL
    have hxL : (L : ℝ) ≤ x := by exact_mod_cast hx
    have hu : (0 : ℝ) ≤ 1 / (3 * (L : ℝ)) := by positivity
    split_ifs with hodd
    · have e : 2 * collatzT x = 3 * x + 1 := by rw [collatzT_of_odd hodd]; omega
      have e' : (2 : ℝ) * (collatzT x : ℝ) = 3 * x + 1 := by exact_mod_cast e
      have hstep : (3 : ℝ) * x + 1 ≤ 3 * x * (1 + 1 / (3 * (L : ℝ))) := by
        have : (1 : ℝ) ≤ 3 * x * (1 / (3 * (L : ℝ))) := by
          rw [mul_one_div, le_div_iff₀ (by positivity)]; linarith
        nlinarith
      rw [pow_succ, pow_succ, pow_succ]
      calc (2 : ℝ) ^ s * 2 * (collatzT x : ℝ) = 2 ^ s * (3 * x + 1) := by rw [← e']; ring
        _ ≤ 2 ^ s * (3 * x * (1 + 1 / (3 * (L : ℝ)))) :=
          mul_le_mul_of_nonneg_left hstep (by positivity)
        _ = 3 * (1 + 1 / (3 * (L : ℝ))) * (2 ^ s * x) := by ring
        _ ≤ 3 * (1 + 1 / (3 * (L : ℝ))) *
            ((y : ℝ) * 3 ^ pincerOdd s y * (1 + 1 / (3 * (L : ℝ))) ^ pincerOdd s y) :=
          mul_le_mul_of_nonneg_left ih (by positivity)
        _ = _ := by ring
    · have hev : x % 2 = 0 := by omega
      have e : 2 * collatzT x = x := by rw [collatzT_of_even hev]; omega
      have e' : (2 : ℝ) * (collatzT x : ℝ) = x := by exact_mod_cast e
      rw [add_zero, pow_succ]
      calc (2 : ℝ) ^ s * 2 * (collatzT x : ℝ) = 2 ^ s * x := by rw [← e']; ring
        _ ≤ _ := ih

/-- The ones of the parity prefix are the odd sources. -/
private theorem pincer_ones_card (s y : ℕ) :
    (Finset.univ.filter (fun j => parityPrefix s y j = true)).card = pincerOdd s y := by
  unfold pincerOdd
  rw [Finset.card_filter, Finset.card_filter]
  simp only [parityPrefix, decide_eq_true_eq]
  exact Fin.sum_univ_eq_sum_range (fun j => if collatzT^[j] y % 2 = 1 then 1 else 0) s

/-- **The no-dip parity force.** For `k ≥ 4000` and `s = ⌈k/2⌉`, a class-`k` value whose
next `s` iterates stay at least `L_k` has at least `3s/5` odd sources among its first `s`
steps. -/
theorem pincer_high_of_noDip {k y : ℕ} (hk : 4000 ≤ k) (hy1 : afsClassStart k ≤ y)
    (hy2 : y < afsClassStart (k + 1))
    (hnd : ∀ j, 1 ≤ j → j ≤ (k + 1) / 2 → capacityCut k ≤ collatzT^[j] y) :
    3 * ((k + 1) / 2) ≤
      5 * (Finset.univ.filter (fun j => parityPrefix ((k + 1) / 2) y j = true)).card := by
  rw [pincer_ones_card]
  set s := (k + 1) / 2 with hs
  set L := capacityCut k with hLdef
  set N := afsClassStart k with hN
  obtain ⟨hc1, hc2⟩ := certificate_holds
  obtain ⟨-, hnk, -, -, -, hLn⟩ := hc1 k (by omega)
  obtain ⟨-, hC2, -, -, -, hC6⟩ := hc2 k hk
  have hN1 : 1 ≤ N := L607.one_le_afsClassStart (by omega)
  have hspec := pincer_capacityCut_spec k
  have hL1 : 1 ≤ L := by
    rcases Nat.eq_zero_or_pos L with h | h
    · rw [← hLdef, h] at hspec
      have : 1 ≤ N ^ 49 := Nat.one_le_pow _ _ hN1
      simp at hspec; omega
    · exact h
  have hsrc : ∀ j < s, L ≤ collatzT^[j] y := by
    intro j hj
    rcases Nat.eq_zero_or_pos j with rfl | hj0
    · exact hLn.trans hy1
    · exact hnd j hj0 hj.le
  have key := pincer_iterate_le hL1 s hsrc
  have hTs : (L : ℝ) ≤ (collatzT^[s] y : ℝ) := by exact_mod_cast hnd s (by omega) le_rfl
  have hO := pincerOdd_le s y
  have hpay : (1 + 1 / (3 * (L : ℝ))) ^ pincerOdd s y ≤ 2 :=
    (pow_le_pow_right₀ (by have : (0 : ℝ) ≤ 1 / (3 * (L : ℝ)) := by positivity
                           linarith) hO).trans hC6
  have hy2N : y < 2 * N := by
    have := L607.afsClassStart_succ (k := k) (by omega)
    omega
  have hreal : (2 : ℝ) ^ s * L < 4 * N * 3 ^ pincerOdd s y := by
    have hy2r : (y : ℝ) < 2 * N := by exact_mod_cast hy2N
    have h3 : (0 : ℝ) < 3 ^ pincerOdd s y := by positivity
    calc (2 : ℝ) ^ s * L ≤ 2 ^ s * (collatzT^[s] y : ℝ) :=
          mul_le_mul_of_nonneg_left hTs (by positivity)
      _ ≤ _ := key
      _ ≤ (y : ℝ) * 3 ^ pincerOdd s y * 2 :=
          mul_le_mul_of_nonneg_left hpay (by positivity)
      _ < 2 * N * 3 ^ pincerOdd s y * 2 := by nlinarith
      _ = 4 * N * 3 ^ pincerOdd s y := by ring
  have hnat : 2 ^ s * L < 4 * N * 3 ^ pincerOdd s y := by exact_mod_cast hreal
  have h50 := Nat.pow_lt_pow_left hnat (show (50 : ℕ) ≠ 0 by norm_num)
  rw [mul_pow, mul_pow, mul_pow] at h50
  have hlt : 2 ^ (50 * s) < 4 ^ 50 * N * 3 ^ (50 * pincerOdd s y) := by
    have e1 : (2 ^ s) ^ 50 = 2 ^ (50 * s) := by rw [← pow_mul, mul_comm]
    have e2 : (3 ^ pincerOdd s y) ^ 50 = 3 ^ (50 * pincerOdd s y) := by
      rw [← pow_mul, mul_comm]
    rw [e1, e2] at h50
    refine Nat.lt_of_mul_lt_mul_right (a := N ^ 49) ?_
    calc 2 ^ (50 * s) * N ^ 49 ≤ 2 ^ (50 * s) * L ^ 50 := Nat.mul_le_mul_left _ hspec
      _ < 4 ^ 50 * N ^ 50 * 3 ^ (50 * pincerOdd s y) := h50
      _ = 4 ^ 50 * N * 3 ^ (50 * pincerOdd s y) * N ^ 49 := by ring
  by_contra hcon
  have hle : 3 ^ (50 * pincerOdd s y) ≤ 3 ^ (30 * s) :=
    Nat.pow_le_pow_right (by norm_num) (by omega)
  have hlt' : (2 : ℝ) ^ (50 * s) < 4 ^ 50 * N * 3 ^ (30 * s) := by
    have := lt_of_lt_of_le hlt (Nat.mul_le_mul_left _ hle)
    exact_mod_cast this
  have hNr : (N : ℝ) ≤ 2 * ((3 : ℝ) / 2) ^ (k - 1) := by linarith
  have : (4 : ℝ) ^ 50 * N * 3 ^ (30 * s) ≤
      4 ^ 50 * 2 * ((3 : ℝ) / 2) ^ (k - 1) * 3 ^ (30 * s) := by
    have h3 : (0 : ℝ) < 3 ^ (30 * s) := by positivity
    nlinarith
  linarith

/-! ### The pincer's two counts -/

/-- **N23's two counts, with the low-region capacity left open.** For a
divergent positive orbit and `k ≥ 4000`, with `s = ⌈k/2⌉`: the class-`k`
visits are finitely many, and split into no-dip values (at most
`s_k (197/200)^s + (197/100)^s` of them, by the entropy count and the
cylinder residue) and dip starts (at most `s` per orbit time below
`L_k`). N23\* feeds the crude capacity `#{t : x_t < L_k} < L_k`; L609's
bootstrap feeds the occupancy bound back in. -/
theorem classVisits_le_pincer {n : ℕ} (_hn : 1 ≤ n) (hdiv : L529.DivergentOrbit n) {k : ℕ}
    (hk : 4000 ≤ k) :
    afsClassVisits n k ≠ ⊤ ∧
    {t : ℕ | collatzT^[t] n < capacityCut k}.encard ≠ ⊤ ∧
    ((afsClassVisits n k).toNat : ℝ) ≤
      afsClassSize k * (197 / 200 : ℝ) ^ ((k + 1) / 2) + (197 / 100 : ℝ) ^ ((k + 1) / 2) +
        (((k + 1) / 2 : ℕ) : ℝ) *
          ({t : ℕ | collatzT^[t] n < capacityCut k}.encard.toNat : ℝ) := by
  classical
  set s := (k + 1) / 2 with hs
  set L := capacityCut k with hLdef
  have hinj := L607.iterate_injective_of_divergent hdiv
  have hSfin : {t : ℕ | afsLen (collatzT^[t] n) = k}.Finite := by
    refine Set.Finite.of_finite_image ?_ hinj.injOn
    refine (Set.finite_Ico (afsClassStart k) (afsClassStart (k + 1))).subset ?_
    rintro _ ⟨t, ht, rfl⟩
    exact (L607.afsLen_eq_iff _ _).1 ht
  have hLfin : {t : ℕ | collatzT^[t] n < L}.Finite := by
    refine Set.Finite.of_finite_image ?_ hinj.injOn
    refine (Set.finite_Iio L).subset ?_
    rintro _ ⟨t, ht, rfl⟩
    exact ht
  refine ⟨hSfin.encard_lt_top.ne, hLfin.encard_lt_top.ne, ?_⟩
  set FS := hSfin.toFinset with hFS
  set FL := hLfin.toFinset with hFL
  have hV : (afsClassVisits n k).toNat = FS.card := by
    unfold afsClassVisits
    rw [hSfin.encard_eq_coe_toFinset_card]
    rfl
  have hLc : ({t : ℕ | collatzT^[t] n < L}.encard).toNat = FL.card := by
    rw [hLfin.encard_eq_coe_toFinset_card]
    rfl
  rw [hV, hLc]
  -- the no-dip / dip split of the class-`k` visit times
  let nd : ℕ → Prop := fun t =>
    ∀ j, 1 ≤ j → j ≤ s → L ≤ collatzT^[j] (collatzT^[t] n)
  have hsplit := Finset.card_filter_add_card_filter_not (s := FS) nd
  -- no-dip: the entropy count and the cylinder residue
  set Hi := (Finset.univ : Finset (Fin s → Bool)).filter
    (fun w => 3 * s ≤ 5 * (Finset.univ.filter (fun j => w j = true)).card) with hHi
  set I := Finset.Ico (afsClassStart k) (afsClassStart k + afsClassSize k) with hI
  have hnext : afsClassStart (k + 1) = afsClassStart k + afsClassSize k := by
    have := L607.afsClassStart_strictMono (show k < k + 1 by omega)
    unfold afsClassSize
    omega
  have hsub : (FS.filter nd).image (fun t => collatzT^[t] n) ⊆
      Hi.biUnion (fun w => I.filter (fun y => parityPrefix s y = w)) := by
    intro y hy
    obtain ⟨t, ht, rfl⟩ := Finset.mem_image.1 hy
    obtain ⟨ht1, ht2⟩ := Finset.mem_filter.1 ht
    have hcl := (L607.afsLen_eq_iff _ _).1 (hSfin.mem_toFinset.1 ht1)
    refine Finset.mem_biUnion.2 ⟨parityPrefix s (collatzT^[t] n), ?_, ?_⟩
    · exact Finset.mem_filter.2 ⟨Finset.mem_univ _, pincer_high_of_noDip hk hcl.1 hcl.2 ht2⟩
    · exact Finset.mem_filter.2 ⟨Finset.mem_Ico.2 ⟨hcl.1, hnext ▸ hcl.2⟩, rfl⟩
  have hND : ((FS.filter nd).card : ℝ) ≤
      afsClassSize k * (197 / 200 : ℝ) ^ s + (197 / 100 : ℝ) ^ s := by
    obtain ⟨hw1, -, hw3⟩ := wordCount_holds
    have hcard := (Finset.card_image_of_injective (FS.filter nd) hinj).symm ▸
      (Finset.card_le_card hsub).trans Finset.card_biUnion_le
    have hfib : ∀ w ∈ Hi, (((I.filter (fun y => parityPrefix s y = w)).card : ℕ) : ℝ) ≤
        (afsClassSize k : ℝ) / 2 ^ s + 1 := fun w _ => (hw3 s _ _ w).2
    have hHi : (Hi.card : ℝ) ≤ (197 / 100 : ℝ) ^ s := hw1 s (by omega)
    calc ((FS.filter nd).card : ℝ)
        ≤ ((∑ w ∈ Hi, (I.filter (fun y => parityPrefix s y = w)).card : ℕ) : ℝ) := by
          exact_mod_cast hcard
      _ = ∑ w ∈ Hi, (((I.filter (fun y => parityPrefix s y = w)).card : ℕ) : ℝ) := by
          push_cast; rfl
      _ ≤ ∑ _w ∈ Hi, ((afsClassSize k : ℝ) / 2 ^ s + 1) := Finset.sum_le_sum hfib
      _ = (Hi.card : ℝ) * ((afsClassSize k : ℝ) / 2 ^ s + 1) := by
          rw [Finset.sum_const, nsmul_eq_mul]
      _ ≤ (197 / 100 : ℝ) ^ s * ((afsClassSize k : ℝ) / 2 ^ s + 1) :=
          mul_le_mul_of_nonneg_right hHi (by positivity)
      _ = afsClassSize k * (197 / 200 : ℝ) ^ s + (197 / 100 : ℝ) ^ s := by
          have e : (197 / 200 : ℝ) ^ s = (197 / 100 : ℝ) ^ s / 2 ^ s := by
            rw [← div_pow]; norm_num
          rw [e]
          field_simp
  -- dip: at most `s` start times per orbit time below `L_k`
  have hdsub : FS.filter (fun t => ¬ nd t) ⊆
      FL.biUnion (fun τ => (Finset.Icc 1 s).image (fun j => τ - j)) := by
    intro t ht
    have ht2 := (Finset.mem_filter.1 ht).2
    simp only [nd, not_forall, not_le] at ht2
    obtain ⟨j, hj1, hj2, hlow⟩ := ht2
    refine Finset.mem_biUnion.2 ⟨t + j, ?_, ?_⟩
    · refine hLfin.mem_toFinset.2 ?_
      show collatzT^[t + j] n < L
      rwa [add_comm, Function.iterate_add_apply]
    · exact Finset.mem_image.2 ⟨j, Finset.mem_Icc.2 ⟨hj1, hj2⟩, by omega⟩
  have hD : (FS.filter (fun t => ¬ nd t)).card ≤ s * FL.card := by
    calc (FS.filter (fun t => ¬ nd t)).card
        ≤ ∑ τ ∈ FL, ((Finset.Icc 1 s).image (fun j => τ - j)).card :=
          (Finset.card_le_card hdsub).trans Finset.card_biUnion_le
      _ ≤ ∑ _τ ∈ FL, s := Finset.sum_le_sum fun τ _ =>
          Finset.card_image_le.trans (by simp)
      _ = s * FL.card := by rw [Finset.sum_const, smul_eq_mul, mul_comm]
  have hDr : ((FS.filter (fun t => ¬ nd t)).card : ℝ) ≤ (s : ℝ) * FL.card := by
    exact_mod_cast hD
  rw [← hsplit]
  push_cast
  linarith

/-! ### N23*: closing the count with the crude capacity -/

/-- A divergent orbit spends at most `L_k` times below `L_k`. -/
theorem pincer_lowTimes_le {n : ℕ} (hdiv : L529.DivergentOrbit n) (L : ℕ) :
    {t : ℕ | collatzT^[t] n < L}.encard ≤ L := by
  have hinj := L607.iterate_injective_of_divergent hdiv
  rw [← hinj.injOn.encard_image]
  calc ((fun t => collatzT^[t] n) '' {t : ℕ | collatzT^[t] n < L}).encard
      ≤ ((Finset.range L : Finset ℕ) : Set ℕ).encard := by
        refine Set.encard_le_encard ?_
        rintro _ ⟨t, ht, rfl⟩
        simpa using ht
    _ = L := by rw [Set.encard_coe_eq_coe_finsetCard, Finset.card_range]

/-- **The pincer's arithmetic close** (N23, N23\*): the two counts of
`classVisits_le_pincer`, with at most `L_k` low times, total less than `s_k/k^2`
by (C3), (C4), (C5). -/
theorem pincer_count_mul_sq_lt {k V l : ℕ} (hk : 4000 ≤ k) (hl : l ≤ capacityCut k)
    (hV : (V : ℝ) ≤
      afsClassSize k * (197 / 200 : ℝ) ^ ((k + 1) / 2) + (197 / 100 : ℝ) ^ ((k + 1) / 2) +
        (((k + 1) / 2 : ℕ) : ℝ) * (l : ℝ)) :
    V * k ^ 2 < afsClassSize k := by
  set s := (k + 1) / 2 with hs
  obtain ⟨hc1, hc2⟩ := certificate_holds
  obtain ⟨-, hnk, hsk, -, hL2, -⟩ := hc1 k (by omega)
  obtain ⟨-, -, hC3, hC4, hC5, -⟩ := hc2 k hk
  set r : ℝ := 3 / 2 with hr
  set S : ℝ := (afsClassSize k : ℝ) with hS
  set N : ℝ := (afsClassStart k : ℝ) with hN
  have hk1 : ((k - 1 : ℕ) : ℝ) = (k : ℝ) - 1 := by push_cast [show 1 ≤ k by omega]; ring
  have hkr : (4000 : ℝ) ≤ k := by exact_mod_cast hk
  have hsr : (s : ℝ) ≤ k := by exact_mod_cast (show s ≤ k by omega)
  have hrpos : (0 : ℝ) < r := by norm_num
  have hPpos : (0 : ℝ) < r ^ (k - 1) := by positivity
  have hSpos : 0 < S := by linarith
  -- (C3): the residue term
  have h1 : (k : ℝ) ^ 2 * (S * (197 / 200 : ℝ) ^ s) < S / 4 := by nlinarith
  -- (C4): the entropy term
  have h2 : (k : ℝ) ^ 2 * (197 / 100 : ℝ) ^ s < S / 4 := by nlinarith
  -- (C5): the dip term, through `L_k ≤ 2 n_k^(49/50) ≤ 4 r^(49(k-1)/50)`
  set R : ℝ := r ^ (49 * ((k : ℝ) - 1) / 50) with hR
  set Q : ℝ := r ^ (((k : ℝ) - 1) / 50) with hQ
  have hRQ : R * Q = r ^ (k - 1) := by
    rw [hR, hQ, ← Real.rpow_add hrpos, ← Real.rpow_natCast, hk1]
    ring_nf
  have hRpos : 0 < R := by positivity
  have hNle : N ≤ 2 * r ^ (k - 1) := by linarith
  have hNR : Real.rpow N (49 / 50) ≤ 2 * R := by
    rw [Real.rpow_eq_pow]
    calc N ^ ((49 : ℝ) / 50) ≤ (2 * r ^ (k - 1)) ^ ((49 : ℝ) / 50) :=
          Real.rpow_le_rpow (by positivity) hNle (by norm_num)
      _ = 2 ^ ((49 : ℝ) / 50) * R := by
          rw [Real.mul_rpow (by norm_num) hPpos.le, ← Real.rpow_natCast, ← Real.rpow_mul
            hrpos.le, hk1, hR]
          ring_nf
      _ ≤ 2 ^ (1 : ℝ) * R := by
          gcongr
          · norm_num
          · norm_num
      _ = 2 * R := by rw [Real.rpow_one]
  have hlr : (l : ℝ) ≤ 4 * R := by
    have : (l : ℝ) ≤ capacityCut k := by exact_mod_cast hl
    linarith
  have hC5' : 16 * (k : ℝ) ^ 3 * R < Q * R := by
    rw [hQ]
    exact mul_lt_mul_of_pos_right hC5 hRpos
  have h3 : (k : ℝ) ^ 2 * ((s : ℝ) * l) ≤ S / 2 := by
    have hl0 : (0 : ℝ) ≤ l := by positivity
    have hs0 : (0 : ℝ) ≤ s := by positivity
    calc (k : ℝ) ^ 2 * ((s : ℝ) * l) ≤ (k : ℝ) ^ 2 * ((k : ℝ) * (4 * R)) := by
          gcongr
      _ = 4 * (k : ℝ) ^ 3 * R := by ring
      _ ≤ r ^ (k - 1) / 4 := by rw [← hRQ]; linarith
      _ ≤ S / 2 := by linarith
  have hfin : (V : ℝ) * (k : ℝ) ^ 2 < S := by
    have hk2 : (0 : ℝ) ≤ (k : ℝ) ^ 2 := by positivity
    have := mul_le_mul_of_nonneg_left hV hk2
    nlinarith
  rw [hS] at hfin
  exact_mod_cast hfin

/-- **N23\* (the all-visit count)**: `V_k < s_k/k^2` for `k ≥ 4000`. -/
theorem visitCount_holds : visitCount := by
  intro n hn hdiv k hk
  obtain ⟨hV, -, hle⟩ := classVisits_le_pincer hn hdiv hk
  have hl := ENat.toNat_le_of_le_natCast (pincer_lowTimes_le hdiv (capacityCut k))
  have h := pincer_count_mul_sq_lt hk hl hle
  rw [← ENat.natCast_toNat hV]
  exact_mod_cast h

/-! ### N23: the drift arm is empty -/

/-- `W_k ≤ V_k`: each drift-carrying pass with `y_i` in class `k` is a class-`k`
visit at time `t_i + 1`. -/
theorem passOccupancy_le_classVisits {n : ℕ} (hn : 1 ≤ n) (k : ℕ) :
    afsPassOccupancy n k ≤ afsClassVisits n k := by
  refine Set.encard_le_encard_of_injOn (f := fun i => afsPassTime n i + 1) ?_ ?_
  · intro i hi
    show afsLen (collatzT^[afsPassTime n i + 1] n) = k
    rw [← L607.afsPassHalf_eq hn]
    exact hi.2
  · intro i _ j _ h
    exact (L607.afsPassTime_strictMono hn).injective (by simpa using h)

/-- `W_k < s_k/k^2` for `k ≥ 4000` on a divergent orbit. -/
theorem passOccupancy_mul_sq_lt {n : ℕ} (hn : 1 ≤ n) (hdiv : L529.DivergentOrbit n) {k : ℕ}
    (hk : 4000 ≤ k) : afsPassOccupancy n k * ((k : ℕ∞) ^ 2) < afsClassSize k :=
  lt_of_le_of_lt (by gcongr; exact passOccupancy_le_classVisits hn k)
    (visitCount_holds n hn hdiv k hk)

/-- On a divergent orbit the drift is summable (N21 against N23's count). -/
theorem drift_summable {n : ℕ} (hn : 1 ≤ n) (hdiv : L529.DivergentOrbit n) :
    Summable (afsDrift n) := by
  by_contra hns
  obtain ⟨-, hcs⟩ := L607.criticalSlowness_holds
  obtain ⟨-, hfreq, -⟩ := hcs n hn hdiv hns
  obtain ⟨k, ⟨hk1, -⟩, hk⟩ := (hfreq.and_eventually (eventually_ge_atTop 4000)).exists
  have hlt := passOccupancy_mul_sq_lt hn hdiv hk
  have hW : afsPassOccupancy n k ≠ ⊤ :=
    ne_top_of_le_ne_top (ENat.natCast_ne_top _)
      (((L607.driftOccupancy_holds.2 n hn).2.2 hdiv).2.1 k)
  rw [← ENat.natCast_toNat hW] at hlt
  have hnat : (afsPassOccupancy n k).toNat * k ^ 2 < afsClassSize k := by exact_mod_cast hlt
  have hreal : ((afsPassOccupancy n k).toNat : ℝ) * (k : ℝ) ^ 2 < afsClassSize k := by
    exact_mod_cast hnat
  have hkpos : (0 : ℝ) < (k : ℝ) ^ 2 := by
    have : (4000 : ℝ) ≤ k := by exact_mod_cast hk
    positivity
  rw [div_le_iff₀ hkpos] at hk1
  linarith

/-- The orbit of `1` stays in `{1, 2}`. -/
private theorem iterate_one_mem (t : ℕ) : collatzT^[t] 1 = 1 ∨ collatzT^[t] 1 = 2 := by
  induction t with
  | zero => left; rfl
  | succ t ih =>
    rw [Function.iterate_succ_apply']
    rcases ih with h | h <;> rw [h]
    · right; rw [collatzT_of_odd (by norm_num)]
    · left; rw [collatzT_of_even (by norm_num)]

private theorem afsCut_pos : 0 < afsCut := by
  unfold afsCut afsBeta
  have h1 := Real.logb_lt_logb (b := 3 / 2) (by norm_num) (by norm_num : (0 : ℝ) < 3 / 2)
    (by norm_num : (3 / 2 : ℝ) < 2)
  rw [Real.logb_self_eq_one (by norm_num)] at h1
  linarith

/-- **N23 (the drift arm is empty)**, with the terminal cycle's necessity witness. -/
theorem driftArmEmpty_holds : driftArmEmpty := by
  obtain ⟨-, hdo⟩ := L607.driftOccupancy_holds
  obtain ⟨-, hterm⟩ := L607.conservation_holds
  refine ⟨fun n hn hdiv => ?_, ?_, ?_⟩
  · have hs := drift_summable hn hdiv
    obtain ⟨-, hdr, hdv⟩ := hdo n hn
    exact ⟨fun k hk => passOccupancy_mul_sq_lt hn hdiv hk, hs,
      ((hdv hdiv).2.2.1).1 (hdr.1 hs)⟩
  · refine Set.Infinite.encard_eq ?_
    convert Set.infinite_univ (α := ℕ)
    refine Set.eq_univ_of_forall fun i => ⟨?_, ?_⟩
    · have h := ((hdo 1 le_rfl).1 i).1
      have hd := (hterm i).2
      have : afsPassRun 1 i ≠ 0 := fun h0 => by
        have := h.2 h0
        rw [hd] at this
        exact afsCut_pos.ne' this
      omega
    · have hsrc : afsPassSource 1 i = 2 := by
        have he := L607.afsPassSource_even le_rfl i
        rcases iterate_one_mem (afsPassTime 1 i) with h | h <;>
          simp only [afsPassSource, h] at he ⊢
        omega
      unfold afsPassHalf
      rw [hsrc]
      decide
  · have : afsDrift 1 = fun _ => afsCut := funext fun i => (hterm i).2
    rw [this, summable_const_iff]
    exact afsCut_pos.ne'

end Collatz.L608
