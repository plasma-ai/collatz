/-
Collatz/G2Divergence/L4100_GoodRootBoundaryReduction/Proof.lean -- proof of
claim L4100.

Wiki claim: wiki/theory/g2_divergence/L4100_good_root_boundary_reduction (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Inverse arithmetic: an admissible inverse `u = g_d(z)` has valuation `d`,
  satisfies `z < 2u` and `u < z`, and `f(u) = z`; forward images satisfy
  `2 f(z) = 3^d m + 1`.
* Greedy maximality: `past` is a maximum (histories are bounded), the
  depth-three edge beats the depth-two edge, and the maximizing edge is
  unique (`greedy`).
* Bands and thresholds: `thr_le_iff` and the band and threshold steps along
  an inverse edge give the local class and the count of 26.
* Descent: forward time recurrence (`fut_step`, `fut_chain`), roots of
  greedy descent (`exists_root`, `good_of_desc`), descent of full hits.
* Good-root chains: the forward chain from a good root is the greedy
  chain (`edge_chain`, `past_chain`), first crossings, and the bijection of
  boundaries with crossing good roots.
* Quantitative sandwich: the affine recurrence `A_{j+1} = A_j + R_{j+1}/2`,
  `0 <= A_j < 4`, the `log_2 P_j` bounds, the crossing criteria, and the
  bounds on `J_*`, `Theta`, and `fut` for good roots, bad roots and
  nonroots.
-/
import Collatz.G2Divergence.L4100_GoodRootBoundaryReduction.Statement

namespace Collatz.L4100

/-! ### Inverse arithmetic -/

lemma padicValNat_two_pow_mul_odd (d m : ℕ) (hm : Odd m) : padicValNat 2 (2 ^ d * m) = d := by
  have hm0 : m ≠ 0 := by rintro rfl; simp at hm
  rw [padicValNat.mul (by positivity) hm0, padicValNat.prime_pow,
    padicValNat.eq_zero_of_not_dvd (by simpa [Nat.odd_iff, Nat.two_dvd_ne_zero] using hm)]
  simp

lemma back_mul (d z : ℕ) (h : 3 ^ d ∣ 2 * z - 1) :
    3 ^ d * back d z = 2 ^ d * (2 * z - 1) := by
  unfold back
  exact Nat.mul_div_cancel' (Dvd.dvd.mul_left h _)

lemma adm_bounds {d z : ℕ} (h : Adm d z) : back d z < z ∧ z < 2 * back d z := by
  obtain ⟨hd, h3, h4⟩ := h
  have := back_mul d z h3
  rcases hd with rfl | rfl <;> norm_num at this <;> omega

lemma back_lt {d z : ℕ} (h : Adm d z) : back d z < z := (adm_bounds h).1

lemma back_eq {d z : ℕ} (h : Adm d z) : back d z = 2 ^ d * ((2 * z - 1) / 3 ^ d) := by
  unfold back
  exact Nat.mul_div_assoc _ h.2.1

lemma depth_back {d z : ℕ} (h : Adm d z) : depth (back d z) = d := by
  have hz : 1 ≤ z := by have := (adm_bounds h).1; have := h.2.2; omega
  have hodd : Odd ((2 * z - 1) / 3 ^ d) :=
    Odd.of_dvd_nat ⟨z - 1, by omega⟩ (Nat.div_dvd_of_dvd h.2.1)
  rw [back_eq h]
  exact padicValNat_two_pow_mul_odd d _ hodd

lemma inD_back {d z : ℕ} (h : Adm d z) : InD (back d z) :=
  ⟨h.2.2, by rw [depth_back h]; exact h.1⟩

lemma decomp {z : ℕ} (hz : z ≠ 0) : ∃ m, Odd m ∧ z = 2 ^ depth z * m := by
  obtain ⟨k, m, hm, rfl⟩ := Nat.exists_eq_two_pow_mul_odd hz
  refine ⟨m, hm, ?_⟩
  unfold depth
  rw [padicValNat_two_pow_mul_odd k m hm]

lemma nxt_spec {z : ℕ} (hz : z ≠ 0) :
    ∃ m, Odd m ∧ z = 2 ^ depth z * m ∧ 2 * nxt z = 3 ^ depth z * m + 1 := by
  obtain ⟨m, hm, hzm⟩ := decomp hz
  refine ⟨m, hm, hzm, ?_⟩
  obtain ⟨c, hc⟩ : Odd (3 ^ depth z * m) := (Odd.pow (by decide)).mul hm
  have h1 : 3 ^ depth z * z + 2 ^ depth z = 2 ^ (depth z + 1) * (c + 1) := by
    calc 3 ^ depth z * z + 2 ^ depth z
        = 2 ^ depth z * (3 ^ depth z * m) + 2 ^ depth z := by
          have : 3 ^ depth z * z = 3 ^ depth z * (2 ^ depth z * m) := by rw [← hzm]
          rw [this]
          ring
      _ = 2 ^ (depth z + 1) * (c + 1) := by rw [hc]; ring
  have h2 : nxt z = c + 1 := by
    unfold nxt
    rw [h1]
    exact Nat.mul_div_cancel_left _ (by positivity)
  rw [h2, hc]
  ring

lemma back_nxt {z : ℕ} (hz : InD z) :
    Adm (depth z) (nxt z) ∧ back (depth z) (nxt z) = z := by
  obtain ⟨m, hm, hzm, h2⟩ := nxt_spec (show z ≠ 0 by have := hz.1; omega)
  have h3 : 2 * nxt z - 1 = 3 ^ depth z * m := by omega
  have h4 : back (depth z) (nxt z) = z := by
    unfold back
    rw [h3, ← mul_assoc, mul_comm (2 ^ depth z), mul_assoc,
      Nat.mul_div_cancel_left _ (by positivity)]
    exact hzm.symm
  exact ⟨⟨hz.2, by rw [h3]; exact Dvd.intro _ rfl, by rw [h4]; exact hz.1⟩, h4⟩

lemma nxt_gt {z : ℕ} (hz : InD z) : z < nxt z := by
  obtain ⟨m, hm, hzm, h2⟩ := nxt_spec (show z ≠ 0 by have := hz.1; omega)
  have hm0 : 0 < m := hm.pos
  have : 2 ^ (depth z + 1) < 3 ^ depth z := by
    rcases hz.2 with h | h <;> rw [h] <;> norm_num
  have h5 : 2 * z < 3 ^ depth z * m + 1 := by
    have : 2 ^ (depth z + 1) * m < 3 ^ depth z * m := Nat.mul_lt_mul_of_pos_right this hm0
    calc 2 * z = 2 * (2 ^ depth z * m) := by rw [← hzm]
      _ = 2 ^ (depth z + 1) * m := by ring
      _ < 3 ^ depth z * m + 1 := by omega
  omega

lemma inD_nxt_dvd {z : ℕ} (hz : InD z) : ¬ 3 ∣ nxt z := by
  obtain ⟨m, hm, hzm, h2⟩ := nxt_spec (show z ≠ 0 by have := hz.1; omega)
  intro h
  have h3 : 3 ∣ 3 ^ depth z * m := Dvd.dvd.mul_right (dvd_pow_self 3 (by rcases hz.2 with h | h <;> omega)) _
  have h4 : 3 ∣ 3 ^ depth z * m + 1 := by rw [← h2]; exact Dvd.dvd.mul_left h 2
  omega

/-! ### Histories and greedy maximality -/

lemma backReach_le {z k : ℕ} (h : BackReach z k) : k ≤ 3 * z := by
  induction h with
  | nil z => omega
  | step d hd _ ih =>
    have := back_lt hd
    have := hd.1
    omega

lemma backReach_past (z : ℕ) :
    BackReach z (past z) ∧ ∀ k, BackReach z k → k ≤ past z := by
  have hbdd : BddAbove {k | BackReach z k} := ⟨3 * z, fun k hk => backReach_le hk⟩
  exact ⟨Nat.sSup_mem ⟨0, BackReach.nil z⟩ hbdd, fun k hk => le_csSup hbdd hk⟩

lemma past_ge {d z : ℕ} (h : Adm d z) : d + past (back d z) ≤ past z :=
  (backReach_past z).2 _ (BackReach.step d h (backReach_past _).1)

lemma past_cases (z : ℕ) : past z = 0 ∨ ∃ d, Adm d z ∧ past z = d + past (back d z) := by
  obtain ⟨h, hmax⟩ := backReach_past z
  generalize hk : past z = k at h
  cases h with
  | nil => left; rfl
  | step d hd hr =>
    right
    refine ⟨d, hd, ?_⟩
    have h1 := (backReach_past (back d z)).2 _ hr
    have h2 := past_ge hd
    omega

lemma past_no_adm {z : ℕ} (h : ∀ d, ¬ Adm d z) : past z = 0 := by
  rcases past_cases z with h0 | ⟨d, hd, _⟩
  · exact h0
  · exact absurd hd (h d)

lemma back_three_two {z : ℕ} (h2 : Adm 2 z) (h3 : Adm 3 z) :
    3 * back 3 z = 2 * back 2 z := by
  have a := back_mul 2 z h2.2.1
  have b := back_mul 3 z h3.2.1
  norm_num at a b
  omega

lemma no_adm_of_dvd {v : ℕ} (h : 3 ∣ v) : ∀ d, ¬ Adm d v := by
  intro d hd
  have h1 := adm_bounds hd
  have h2 := hd.2.2
  have h3 : 3 ∣ 2 * v - 1 :=
    dvd_trans (dvd_pow_self 3 (by rcases hd.1 with h | h <;> omega)) hd.2.1
  omega

lemma greedy (z : ℕ) (d u : ℕ) :
    MaxEdge z d u ↔
      (((d = 3 ∧ Adm 3 z) ∨ (d = 2 ∧ ¬ Adm 3 z ∧ Adm 2 z)) ∧ u = back d z) := by
  by_cases h3 : Adm 3 z
  · have hp : past z = 3 + past (back 3 z) := by
      have hge := past_ge h3
      rcases past_cases z with h0 | ⟨e, he, heq⟩
      · omega
      · rcases he.1 with rfl | rfl
        · have h2 : Adm 2 z := he
          have hdvd : 3 ∣ back 2 z := by
            have := back_three_two h2 h3
            omega
          have := past_no_adm (no_adm_of_dvd hdvd)
          omega
        · exact heq
    constructor
    · rintro ⟨hd, hu, hdp⟩
      rcases hd.1 with rfl | rfl
      · have h2 := hd
        have hdvd : 3 ∣ back 2 z := by
          have := back_three_two h2 h3
          omega
        have := past_no_adm (no_adm_of_dvd hdvd)
        subst hu
        omega
      · exact ⟨Or.inl ⟨rfl, hd⟩, hu⟩
    · rintro ⟨h | h, hu⟩
      · obtain ⟨rfl, hd⟩ := h
        exact ⟨hd, hu, by rw [hu]; exact hp.symm⟩
      · exact absurd h3 h.2.1
  · constructor
    · rintro ⟨hd, hu, hdp⟩
      rcases hd.1 with rfl | rfl
      · exact ⟨Or.inr ⟨rfl, h3, hd⟩, hu⟩
      · exact absurd hd h3
    · rintro ⟨h | h, hu⟩
      · exact absurd h.2 h3
      · obtain ⟨rfl, _, hd⟩ := h
        refine ⟨hd, hu, ?_⟩
        have hge := past_ge hd
        rcases past_cases z with h0 | ⟨e, he, heq⟩
        · omega
        · rcases he.1 with rfl | rfl
          · rw [hu]; exact heq.symm
          · exact absurd he h3

lemma exists_maxEdge {z : ℕ} (h : ∃ d, Adm d z) : ∃ d u, MaxEdge z d u := by
  by_cases h3 : Adm 3 z
  · exact ⟨3, back 3 z, (greedy z _ _).2 ⟨Or.inl ⟨rfl, h3⟩, rfl⟩⟩
  · obtain ⟨d, hd⟩ := h
    have : d = 2 := by rcases hd.1 with rfl | rfl; rfl; exact absurd hd h3
    subst this
    exact ⟨2, back 2 z, (greedy z _ _).2 ⟨Or.inr ⟨rfl, h3, hd⟩, rfl⟩⟩

lemma maxEdge_unique {z d u d' u' : ℕ} (h : MaxEdge z d u) (h' : MaxEdge z d' u') :
    d = d' ∧ u = u' := by
  rw [greedy] at h h'
  obtain ⟨h1 | h1, h2⟩ := h <;> obtain ⟨h3 | h3, h4⟩ := h'
  · obtain ⟨rfl, _⟩ := h1; obtain ⟨rfl, _⟩ := h3; exact ⟨rfl, by rw [h2, h4]⟩
  · exact absurd h1.2 h3.2.1
  · exact absurd h3.2 h1.2.1
  · obtain ⟨rfl, _⟩ := h1; obtain ⟨rfl, _⟩ := h3; exact ⟨rfl, by rw [h2, h4]⟩

lemma maxEdge_adm {z d u : ℕ} (h : MaxEdge z d u) : Adm d z := h.1

/-! ### Bands, thresholds and the local classes -/

lemma thr_le_iff (z k : ℕ) : thr z ≤ k ↔ 2 ^ (band z + 1) < 3 ^ k := by
  have hne : {k | 2 ^ (band z + 1) < 3 ^ k}.Nonempty :=
    ⟨band z + 1, Nat.pow_lt_pow_left (by norm_num) (by omega)⟩
  unfold thr
  constructor
  · intro h
    have hmem : 2 ^ (band z + 1) < 3 ^ sInf {k | 2 ^ (band z + 1) < 3 ^ k} := Nat.sInf_mem hne
    exact lt_of_lt_of_le hmem (Nat.pow_le_pow_right (by norm_num) h)
  · intro h
    exact Nat.sInf_le h

lemma thr_pos (z : ℕ) : 1 ≤ thr z := by
  by_contra h
  have : thr z ≤ 0 := by omega
  rw [thr_le_iff] at this
  simp at this

lemma band_step {d z : ℕ} (h : Adm d z) :
    band (back d z) ≤ band z ∧ band z ≤ band (back d z) + 1 := by
  obtain ⟨h1, h2⟩ := adm_bounds h
  have hu : back d z ≠ 0 := by have := h.2.2; omega
  refine ⟨Nat.log_mono_right h1.le, ?_⟩
  calc band z ≤ Nat.log 2 (back d z * 2) :=
        Nat.log_mono_right (by omega)
    _ = band (back d z) + 1 := Nat.log_mul_base (by norm_num) hu

lemma thr_mono {u z : ℕ} (h : band u ≤ band z) : thr u ≤ thr z := by
  rw [thr_le_iff]
  exact lt_of_le_of_lt (Nat.pow_le_pow_right (by norm_num) (by omega))
    ((thr_le_iff z _).1 le_rfl)

lemma thr_succ {u z : ℕ} (h : band z ≤ band u + 1) : thr z ≤ thr u + 1 := by
  rw [thr_le_iff]
  have h1 : 2 ^ (band u + 1) < 3 ^ thr u := (thr_le_iff u _).1 le_rfl
  calc 2 ^ (band z + 1) ≤ 2 ^ (band u + 1 + 1) := Nat.pow_le_pow_right (by norm_num) (by omega)
    _ = 2 * 2 ^ (band u + 1) := by ring
    _ < 3 * 3 ^ thr u := by omega
    _ = 3 ^ (thr u + 1) := by ring

lemma class_step {d z : ℕ} (h : Adm d z) :
    0 ≤ (thr z : ℤ) - thr (back d z) ∧
      (thr z : ℤ) - thr (back d z) ≤ (band z : ℤ) - band (back d z) ∧
      (band z : ℤ) - band (back d z) ≤ 1 := by
  obtain ⟨h1, h2⟩ := band_step h
  have hm := thr_mono h1
  by_cases he : band z = band (back d z)
  · have a := thr_mono (le_of_eq he.symm)
    have b := thr_mono (le_of_eq he)
    omega
  · have := thr_succ h2
    omega

lemma class_of_boundary {z d u : ℕ} (hz : InD z) (hth : thr z ≤ past z) (he : MaxEdge z d u)
    (hu : past u < thr u) :
    IsLocalClass ((past z : ℤ) - thr z) (depth u) ((thr z : ℤ) - thr u)
      ((band z : ℤ) - band u) (depth z) := by
  obtain ⟨hadm, rfl, hp⟩ := he
  have hd := depth_back hadm
  have hs := class_step hadm
  have hd' := hadm.1
  refine ⟨by rw [hd]; omega, by rcases hz.2 with h | h <;> omega, ?_, ?_, ?_, ?_, ?_⟩
  · omega
  · omega
  · omega
  · omega
  · rw [hd]; omega

lemma ncard_class :
    Set.ncard {t : ℤ × ℤ × ℤ × ℤ × ℤ |
      IsLocalClass t.1 t.2.1 t.2.2.1 t.2.2.2.1 t.2.2.2.2} = 26 := by
  have : {t : ℤ × ℤ × ℤ × ℤ × ℤ | IsLocalClass t.1 t.2.1 t.2.2.1 t.2.2.2.1 t.2.2.2.2} =
      ↑((Finset.Icc (0 : ℤ) 2 ×ˢ Finset.Icc (2 : ℤ) 3 ×ˢ Finset.Icc (0 : ℤ) 1 ×ˢ
        Finset.Icc (0 : ℤ) 1 ×ˢ Finset.Icc (2 : ℤ) 3).filter
        (fun t => (t.2.1 = 2 ∨ t.2.1 = 3) ∧ (t.2.2.2.2 = 2 ∨ t.2.2.2.2 = 3) ∧ 0 ≤ t.2.2.1 ∧
          t.2.2.1 ≤ t.2.2.2.1 ∧ t.2.2.2.1 ≤ 1 ∧ 0 ≤ t.1 ∧ t.1 < t.2.1 - t.2.2.1)) := by
    ext ⟨s, d, k, l, e⟩
    simp only [Set.mem_ofPred_eq, IsLocalClass, Finset.coe_filter, Finset.mem_product,
      Finset.mem_Icc]
    constructor
    · intro h; omega
    · intro h; exact h.2
  rw [this, Set.ncard_coe_finset]
  decide

/-! ### The forward time -/

lemma valid_zero {z : ℕ} : Valid z 0 ↔ InD z :=
  ⟨fun h => h 0 le_rfl, fun h j hj => by obtain rfl : j = 0 := by omega
                                         exact h⟩

lemma valid_succ {z n : ℕ} : Valid z (n + 1) ↔ InD z ∧ Valid (nxt z) n := by
  constructor
  · intro h
    refine ⟨h 0 (by omega), fun j hj => ?_⟩
    have := h (j + 1) (by omega)
    rwa [Function.iterate_succ_apply] at this
  · rintro ⟨h0, h⟩ j hj
    rcases j with _ | j
    · exact h0
    · rw [Function.iterate_succ_apply]
      exact h j (by omega)

lemma valid_snoc {z n : ℕ} : Valid z (n + 1) ↔ Valid z n ∧ InD (nxt^[n + 1] z) := by
  constructor
  · intro h
    exact ⟨fun j hj => h j (by omega), h _ le_rfl⟩
  · rintro ⟨h, h1⟩ j hj
    rcases Nat.lt_or_ge j (n + 1) with hlt | hge
    · exact h j (by omega)
    · obtain rfl : j = n + 1 := by omega
      exact h1

lemma valid_mono {z n m : ℕ} (h : Valid z n) (hm : m ≤ n) : Valid z m :=
  fun j hj => h j (by omega)

lemma timeUpTo_succ (z n : ℕ) :
    timeUpTo z (n + 1) = (depth z + 1) + timeUpTo (nxt z) n := by
  unfold timeUpTo
  rw [Finset.sum_range_succ']
  simp only [Function.iterate_succ_apply, Function.iterate_zero, id]
  omega

lemma timeUpTo_succ_right (z n : ℕ) :
    timeUpTo z (n + 1) = timeUpTo z n + (depth (nxt^[n] z) + 1) :=
  Finset.sum_range_succ _ _

lemma le_fut {z n : ℕ} (h : Valid z n) : (timeUpTo z n : ℕ∞) ≤ fut z :=
  le_iSup₂ (f := fun n (_ : Valid z n) => (timeUpTo z n : ℕ∞)) n h

lemma fut_le {z : ℕ} {c : ℕ∞} (h : ∀ n, Valid z n → (timeUpTo z n : ℕ∞) ≤ c) : fut z ≤ c :=
  iSup₂_le h

lemma fut_eq_subtype (z : ℕ) : fut z = ⨆ n : {n // Valid z n}, (timeUpTo z n.1 : ℕ∞) := by
  unfold fut
  rw [iSup_subtype']

lemma fut_not {z : ℕ} (hn : ¬ InD z) : fut z = 0 := by
  apply nonpos_iff_eq_zero.1
  apply fut_le
  intro n hn'
  exact absurd (valid_zero.1 (valid_mono hn' (Nat.zero_le _))) hn

lemma fut_exit {z : ℕ} (hn : ¬ InD (nxt z)) : fut z = 0 := by
  apply nonpos_iff_eq_zero.1
  apply fut_le
  intro n hn'
  rcases n with _ | n
  · simp [timeUpTo]
  · exact absurd (valid_zero.1 (valid_mono (valid_succ.1 hn').2 (Nat.zero_le _))) hn

lemma fut_succ {z : ℕ} (hz : InD z) (hn : InD (nxt z)) :
    fut z = ((depth z + 1 : ℕ) : ℕ∞) + fut (nxt z) := by
  apply le_antisymm
  · apply fut_le
    intro n hn'
    rcases n with _ | n
    · simp [timeUpTo]
    · rw [timeUpTo_succ]
      push_cast
      exact add_le_add le_rfl (le_fut (valid_succ.1 hn').2)
  · have : Nonempty {n // Valid (nxt z) n} := ⟨⟨0, valid_zero.2 hn⟩⟩
    rw [fut_eq_subtype (nxt z), ENat.add_iSup]
    refine iSup_le fun ⟨m, hm⟩ => ?_
    have := le_fut (valid_succ.2 ⟨hz, hm⟩)
    rw [timeUpTo_succ] at this
    push_cast at this
    exact this

lemma fut_step_le {z : ℕ} (hz : InD z) : fut (nxt z) ≤ fut z := by
  by_cases hn : InD (nxt z)
  · rw [fut_succ hz hn]
    exact le_add_self
  · rw [fut_not hn]
    exact zero_le

lemma fut_chain {z n : ℕ} (h : Valid z n) :
    fut z = (timeUpTo z n : ℕ∞) + fut (nxt^[n] z) := by
  induction n generalizing z with
  | zero => simp [timeUpTo]
  | succ n ih =>
    obtain ⟨h0, h1⟩ := valid_succ.1 h
    have hn : InD (nxt z) := valid_zero.1 (valid_mono h1 (Nat.zero_le _))
    rw [fut_succ h0 hn, ih h1, timeUpTo_succ, Function.iterate_succ_apply]
    push_cast
    ring

/-! ### Descent, roots and good roots -/

lemma nxt_back {d z : ℕ} (h : Adm d z) : nxt (back d z) = z := by
  have hz : 1 ≤ z := by have := back_lt h; have := h.2.2; omega
  have h1 := back_mul d z h.2.1
  unfold nxt
  rw [depth_back h, h1]
  have : 2 ^ d * (2 * z - 1) + 2 ^ d = 2 ^ (d + 1) * z := by
    have : 2 * z - 1 + 1 = 2 * z := by omega
    calc 2 ^ d * (2 * z - 1) + 2 ^ d = 2 ^ d * (2 * z - 1 + 1) := by ring
      _ = 2 ^ (d + 1) * z := by rw [this]; ring
  rw [this]
  exact Nat.mul_div_cancel_left _ (by positivity)

lemma maxDesc_le {z r : ℕ} (h : MaxDesc z r) : r ≤ z := by
  induction h with
  | refl => exact le_rfl
  | step he _ ih =>
    have := back_lt he.1
    rw [← he.2.1] at this
    omega

lemma desc_cases {z r : ℕ} (h : MaxDesc z r) : z = r ∨ ∃ y d, MaxEdge y d r := by
  induction h with
  | refl => exact Or.inl rfl
  | step he _ ih =>
    rcases ih with rfl | ⟨y, d, he'⟩
    · exact Or.inr ⟨_, _, he⟩
    · exact Or.inr ⟨y, d, he'⟩

lemma exists_root (z : ℕ) : ∃ r, MaxDesc z r ∧ ∀ d, ¬ Adm d r := by
  induction z using Nat.strong_induction_on with
  | _ z ih =>
    by_cases hadm : ∃ d, Adm d z
    · obtain ⟨d, u, he⟩ := exists_maxEdge hadm
      have hlt : u < z := by rw [he.2.1]; exact back_lt he.1
      obtain ⟨r, hr, hr'⟩ := ih u hlt
      exact ⟨r, MaxDesc.step he hr, hr'⟩
    · push Not at hadm
      exact ⟨z, MaxDesc.refl z, hadm⟩

lemma maxDesc_root_unique {z r₁ r₂ : ℕ} (h₁ : MaxDesc z r₁) (h₂ : MaxDesc z r₂)
    (n₁ : ∀ d, ¬ Adm d r₁) (n₂ : ∀ d, ¬ Adm d r₂) : r₁ = r₂ := by
  induction h₁ with
  | refl =>
    rcases h₂ with _ | ⟨he, _⟩
    · rfl
    · exact absurd he.1 (n₁ _)
  | step he hu ih =>
    rcases h₂ with _ | ⟨he', h₂'⟩
    · exact absurd he.1 (n₂ _)
    · obtain ⟨rfl, rfl⟩ := maxEdge_unique he he'
      exact ih h₂' n₁

lemma adm3_nxt {z : ℕ} (hz : InD z) (h2 : depth z = 2) (h3 : 3 ∣ z) : Adm 3 (nxt z) := by
  obtain ⟨m, hm, hzm, hn⟩ := nxt_spec (show z ≠ 0 by have := hz.1; omega)
  rw [h2] at hzm hn
  norm_num at hzm hn
  have hm0 : 0 < m := hm.pos
  have h4 : 2 * nxt z - 1 = 9 * m := by omega
  obtain ⟨m', hm'⟩ : 3 ∣ m := by omega
  have hd : 3 ^ 3 ∣ 2 * nxt z - 1 := by rw [h4]; exact ⟨m', by omega⟩
  refine ⟨Or.inr rfl, hd, ?_⟩
  unfold back
  rw [h4]
  norm_num
  omega

lemma not_adm3_nxt {z : ℕ} (hz : InD z) (h2 : depth z = 2) (h3 : ¬ 3 ∣ z) :
    ¬ Adm 3 (nxt z) := by
  obtain ⟨m, hm, hzm, hn⟩ := nxt_spec (show z ≠ 0 by have := hz.1; omega)
  rw [h2] at hzm hn
  norm_num at hzm hn
  intro ha
  have h4 : 2 * nxt z - 1 = 9 * m := by omega
  have := ha.2.1
  rw [h4] at this
  omega

lemma edge_chain {z : ℕ} (hz : InD z) (h : depth z = 2 → ¬ 3 ∣ z) :
    MaxEdge (nxt z) (depth z) z := by
  obtain ⟨ha, hb⟩ := back_nxt hz
  rw [greedy]
  refine ⟨?_, hb.symm⟩
  rcases hz.2 with h2 | h3
  · exact Or.inr ⟨h2, not_adm3_nxt hz h2 (h h2), by rw [← h2]; exact ha⟩
  · exact Or.inl ⟨h3, by rw [← h3]; exact ha⟩

lemma good_of_desc {z r : ℕ} (h : MaxDesc z r) (hr : ∀ d, ¬ Adm d r) (hz : ∃ d, Adm d z) :
    GoodRoot r := by
  rcases desc_cases h with rfl | ⟨y, d, he⟩
  · obtain ⟨d, hd⟩ := hz
    exact absurd hd (hr d)
  · have hu := he.2.1
    have hin : InD r := by rw [hu]; exact inD_back he.1
    refine ⟨hin, hr, ?_⟩
    rintro ⟨h2, h3⟩
    have hy : nxt r = y := by rw [hu]; exact nxt_back he.1
    have ha := adm3_nxt hin h2 h3
    rw [hy] at ha
    have hd : d = 2 := by rw [← depth_back he.1, ← hu]; exact h2
    rw [greedy] at he
    rcases he.1 with ⟨_, _⟩ | ⟨_, hn, _⟩
    · omega
    · exact hn ha

lemma descent_full (z : ℕ) : InD z → thr z ≤ past z → ((band z + 1 : ℕ) : ℕ∞) ≤ fut z →
    ∃ z', MaxDesc z z' ∧ FullBoundaryHit z' := by
  induction z using Nat.strong_induction_on with
  | _ z ih =>
    intro hz hth hf
    have hp : past z ≠ 0 := by have := thr_pos z; omega
    have hadm : ∃ d, Adm d z := by
      by_contra h
      push Not at h
      exact hp (past_no_adm h)
    obtain ⟨d, u, he⟩ := exists_maxEdge hadm
    have hu := he.2.1
    have hlt : u < z := by rw [hu]; exact back_lt he.1
    by_cases hb : past u < thr u
    · exact ⟨z, MaxDesc.refl z, ⟨hz, hth, d, u, he, hb⟩, hf⟩
    · push Not at hb
      have hin : InD u := by rw [hu]; exact inD_back he.1
      have hnx : nxt u = z := by rw [hu]; exact nxt_back he.1
      have hfu : fut z ≤ fut u := by
        have := fut_step_le hin
        rwa [hnx] at this
      have hband : band u ≤ band z := by rw [hu]; exact (band_step he.1).1
      have hf' : ((band u + 1 : ℕ) : ℕ∞) ≤ fut u :=
        le_trans (by exact_mod_cast Nat.succ_le_succ hband) (le_trans hf hfu)
      obtain ⟨z', hd, hfb⟩ := ih u hlt hin hb hf'
      exact ⟨z', MaxDesc.step he hd, hfb⟩

/-! ### Chains from good roots and first crossings -/

/-- The odd count `O_j = ∑_{i<j} d_i` of the first `j` blocks. -/
def oddUpTo (ρ j : ℕ) : ℕ := ∑ i ∈ Finset.range j, depth (nxt^[i] ρ)

lemma timeUpTo_eq (ρ j : ℕ) : timeUpTo ρ j = oddUpTo ρ j + j := by
  unfold timeUpTo oddUpTo
  rw [Finset.sum_add_distrib]
  simp

lemma edge_iter {ρ n j : ℕ} (hv : Valid ρ n) (hok : depth ρ = 2 → ¬ 3 ∣ ρ) (hj : j < n) :
    MaxEdge (nxt^[j + 1] ρ) (depth (nxt^[j] ρ)) (nxt^[j] ρ) := by
  rw [Function.iterate_succ_apply']
  refine edge_chain (hv j hj.le) ?_
  rcases j with _ | j
  · exact hok
  · intro _
    rw [Function.iterate_succ_apply']
    exact inD_nxt_dvd (hv j (by omega))

lemma past_chain {ρ n : ℕ} (hv : Valid ρ n) (h0 : ∀ d, ¬ Adm d ρ)
    (hok : depth ρ = 2 → ¬ 3 ∣ ρ) : ∀ j ≤ n, past (nxt^[j] ρ) = oddUpTo ρ j := by
  intro j
  induction j with
  | zero => intro _; simp [oddUpTo, past_no_adm h0]
  | succ j ih =>
    intro hj
    have he := edge_iter hv hok (show j < n by omega)
    have := he.2.2
    unfold oddUpTo at *
    rw [Finset.sum_range_succ, ← ih (by omega)]
    omega

lemma cross_mono {ρ n j : ℕ} (hv : Valid ρ n) (hok : depth ρ = 2 → ¬ 3 ∣ ρ) (hj : j < n)
    (hc : thr (nxt^[j] ρ) ≤ past (nxt^[j] ρ)) :
    thr (nxt^[j + 1] ρ) ≤ past (nxt^[j + 1] ρ) := by
  have he := edge_iter hv hok hj
  have hs := class_step he.1
  rw [← he.2.1] at hs
  have := he.2.2
  have := he.1.1
  omega

lemma cross_up {ρ n : ℕ} (hv : Valid ρ n) (hok : depth ρ = 2 → ¬ 3 ∣ ρ) {i k : ℕ}
    (hik : i ≤ k) (hk : k ≤ n) (hc : thr (nxt^[i] ρ) ≤ past (nxt^[i] ρ)) :
    thr (nxt^[k] ρ) ≤ past (nxt^[k] ρ) := by
  induction k, hik using Nat.le_induction with
  | base => exact hc
  | succ k hik ih => exact cross_mono hv hok (by omega) (ih (by omega))

lemma maxDesc_iter {ρ n : ℕ} (hv : Valid ρ n) (hok : depth ρ = 2 → ¬ 3 ∣ ρ) :
    MaxDesc (nxt^[n] ρ) ρ := by
  induction n with
  | zero => exact MaxDesc.refl _
  | succ n ih =>
    exact MaxDesc.step (edge_iter hv hok (Nat.lt_succ_self n)) (ih (valid_mono hv (by omega)))

lemma exists_firstCross {ρ : ℕ} (h : Crosses ρ) : ∃ j, FirstCross ρ j := by
  classical
  have hex : ∃ j, Valid ρ j ∧ thr (nxt^[j] ρ) ≤ past (nxt^[j] ρ) := h
  refine ⟨Nat.find hex, (Nat.find_spec hex).1, (Nat.find_spec hex).2, fun i hi => ?_⟩
  have := Nat.find_min hex hi
  have hv := valid_mono (Nat.find_spec hex).1 hi.le
  by_contra hc
  exact this ⟨hv, not_lt.1 hc⟩

lemma firstCross_unique {ρ j j' : ℕ} (h : FirstCross ρ j) (h' : FirstCross ρ j') : j = j' := by
  rcases lt_trichotomy j j' with hl | he | hg
  · exact absurd h.2.1 (not_le.2 (h'.2.2 j hl))
  · exact he
  · exact absurd h'.2.1 (not_le.2 (h.2.2 j' hg))

lemma boundary_of_firstCross {ρ j : ℕ} (hg : GoodRoot ρ) (h : FirstCross ρ j) :
    Boundary (nxt^[j] ρ) ∧ MaxDesc (nxt^[j] ρ) ρ := by
  have hok : depth ρ = 2 → ¬ 3 ∣ ρ := fun h2 h3 => hg.2.2 ⟨h2, h3⟩
  refine ⟨?_, maxDesc_iter h.1 hok⟩
  rcases j with _ | k
  · have := h.2.1
    simp only [Function.iterate_zero, id] at this
    rw [past_no_adm hg.2.1] at this
    have := thr_pos ρ
    omega
  · have he := edge_iter h.1 hok (Nat.lt_succ_self k)
    exact ⟨h.1 _ le_rfl, h.2.1, _, _, he, h.2.2 k (Nat.lt_succ_self k)⟩

lemma desc_chain {z r : ℕ} (h : MaxDesc z r) (hz : InD z) : ∃ n, Valid r n ∧ nxt^[n] r = z := by
  induction h with
  | refl => exact ⟨0, valid_zero.2 hz, rfl⟩
  | @step z d u r he hd ih =>
    have hin : InD u := by rw [he.2.1]; exact inD_back he.1
    obtain ⟨n, hv, hn⟩ := ih hin
    have hnx : nxt u = z := by rw [he.2.1]; exact nxt_back he.1
    have h1 : nxt^[n + 1] r = z := by rw [Function.iterate_succ_apply', hn, hnx]
    exact ⟨n + 1, valid_snoc.2 ⟨hv, by rw [h1]; exact hz⟩, h1⟩

lemma firstCross_of_boundary {z r : ℕ} (hb : Boundary z) (h : MaxDesc z r)
    (hr : ∀ d, ¬ Adm d r) : GoodRoot r ∧ ∃ n, FirstCross r n ∧ nxt^[n] r = z := by
  obtain ⟨hz, hth, d, u, he, hu⟩ := hb
  have hg := good_of_desc h hr ⟨d, he.1⟩
  have hok : depth r = 2 → ¬ 3 ∣ r := fun h2 h3 => hg.2.2 ⟨h2, h3⟩
  obtain ⟨n, hv, hn⟩ := desc_chain h hz
  refine ⟨hg, n, ⟨hv, by rw [hn]; exact hth, ?_⟩, hn⟩
  rcases n with _ | k
  · simp only [Function.iterate_zero, id] at hn
    subst hn
    exact absurd he.1 (hr d)
  · have he' := edge_iter hv hok (Nat.lt_succ_self k)
    rw [hn] at he'
    obtain ⟨_, rfl⟩ := maxEdge_unique he he'
    intro i hi
    by_contra hc
    have := cross_up hv hok (show i ≤ k by omega) (by omega) (not_lt.1 hc)
    exact absurd hu (not_lt.2 this)

/-! ### The parts of the statement -/

lemma part_greedy (z : ℕ) (_hz : 4 ≤ z) :
    (∀ d, Adm d z → back d z < z) ∧
      (BackReach z (past z) ∧ ∀ k, BackReach z k → k ≤ past z) ∧
      ((∀ d, ¬ Adm d z) → past z = 0) ∧
      ((∃ d, Adm d z) → ∃! p : ℕ × ℕ, MaxEdge z p.1 p.2) ∧
      (∀ d u, MaxEdge z d u ↔
        (((d = 3 ∧ Adm 3 z) ∨ (d = 2 ∧ ¬ Adm 3 z ∧ Adm 2 z)) ∧ u = back d z)) := by
  refine ⟨fun d h => back_lt h, backReach_past z, fun h => past_no_adm h, ?_,
    fun d u => greedy z d u⟩
  intro h
  obtain ⟨d, u, he⟩ := exists_maxEdge h
  refine ⟨(d, u), he, fun p hp => ?_⟩
  have := maxEdge_unique hp he
  exact Prod.ext this.1 this.2

lemma part_bijection :
    ∃ φ : ℕ → ℕ,
      Set.BijOn φ {z | Boundary z} {ρ | GoodRoot ρ ∧ Crosses ρ} ∧
      ∀ z, Boundary z → MaxDesc z (φ z) ∧ ∃ j, FirstCross (φ z) j ∧ nxt^[j] (φ z) = z := by
  choose φ hφ hφ' using exists_root
  have key : ∀ z, Boundary z → GoodRoot (φ z) ∧ ∃ n, FirstCross (φ z) n ∧ nxt^[n] (φ z) = z :=
    fun z hb => firstCross_of_boundary hb (hφ z) (hφ' z)
  refine ⟨φ, ⟨?_, ?_, ?_⟩, fun z hb => ⟨hφ z, (key z hb).2⟩⟩
  · intro z hb
    obtain ⟨hg, n, hn, _⟩ := key z hb
    exact ⟨hg, n, hn.1, hn.2.1⟩
  · intro z₁ h₁ z₂ h₂ h
    obtain ⟨_, n₁, hn₁, e₁⟩ := key z₁ h₁
    obtain ⟨_, n₂, hn₂, e₂⟩ := key z₂ h₂
    rw [h] at hn₁ e₁
    have := firstCross_unique hn₁ hn₂
    subst this
    exact e₁.symm.trans e₂
  · intro ρ ⟨hg, hc⟩
    obtain ⟨j, hj⟩ := exists_firstCross hc
    obtain ⟨hb, hd⟩ := boundary_of_firstCross hg hj
    refine ⟨_, hb, ?_⟩
    exact maxDesc_root_unique (hφ _) hd (hφ' _) hg.2.1

lemma part_equiv :
    NoFullBoundaryHit ↔
      ∀ ρ j, GoodRoot ρ → FirstCross ρ j → fut ρ < (Theta ρ j : ℕ∞) := by
  constructor
  · intro hno ρ j hg hf
    obtain ⟨hb, _⟩ := boundary_of_firstCross hg hf
    have h1 := hno (nxt^[j] ρ)
    have h2 : fut (nxt^[j] ρ) < ((band (nxt^[j] ρ) + 1 : ℕ) : ℕ∞) :=
      not_le.1 fun h => h1 ⟨hb, h⟩
    obtain ⟨k, hk⟩ := ENat.ne_top_iff_exists.1 (ne_top_of_lt h2)
    rw [← hk] at h2
    rw [fut_chain hf.1, ← hk]
    have : k < band (nxt^[j] ρ) + 1 := by exact_mod_cast h2
    unfold Theta
    exact_mod_cast (show timeUpTo ρ j + k < timeUpTo ρ j + band (nxt^[j] ρ) + 1 by omega)
  · intro h z hfb
    obtain ⟨r, hr, hr'⟩ := exists_root z
    obtain ⟨hg, n, hn, e⟩ := firstCross_of_boundary hfb.1 hr hr'
    have h1 := h r n hg hn
    rw [fut_chain hn.1, e] at h1
    have h2 : ((Theta r n : ℕ) : ℕ∞) ≤ (timeUpTo r n : ℕ∞) + fut z := by
      unfold Theta
      rw [e]
      have : ((timeUpTo r n + band z + 1 : ℕ) : ℕ∞) =
          (timeUpTo r n : ℕ∞) + ((band z + 1 : ℕ) : ℕ∞) := by push_cast; ring
      rw [this]
      exact add_le_add le_rfl hfb.2
    exact absurd h1 (not_lt.2 h2)

/-! ### The quantitative sandwich -/

lemma logb_eight : Real.logb 2 8 = 3 := by
  have : (8 : ℝ) = 2 ^ 3 := by norm_num
  rw [this, Real.logb_pow, Real.logb_self_eq_one (by norm_num)]
  norm_num

lemma logb_three_bounds : (3 : ℝ) / 2 ≤ Real.logb 2 3 ∧ Real.logb 2 3 < 8 / 5 := by
  constructor
  · have h : Real.logb 2 8 ≤ Real.logb 2 9 :=
      Real.logb_le_logb_of_le (by norm_num) (by norm_num) (by norm_num)
    have h9 : Real.logb 2 9 = 2 * Real.logb 2 3 := by
      have : (9 : ℝ) = 3 ^ 2 := by norm_num
      rw [this, Real.logb_pow]
      norm_num
    rw [logb_eight, h9] at h
    linarith
  · have h : Real.logb 2 243 < Real.logb 2 256 :=
      Real.logb_lt_logb (by norm_num) (by norm_num) (by norm_num)
    have h9 : Real.logb 2 243 = 5 * Real.logb 2 3 := by
      have : (243 : ℝ) = 3 ^ 5 := by norm_num
      rw [this, Real.logb_pow]
      norm_num
    have h8 : Real.logb 2 256 = 8 := by
      have : (256 : ℝ) = 2 ^ 8 := by norm_num
      rw [this, Real.logb_pow, Real.logb_self_eq_one (by norm_num)]
      norm_num
    rw [h9, h8] at h
    linarith

lemma eta_facts : 0 ≤ etaMinus ∧ etaMinus ≤ etaPlus ∧ 0 ≤ etaPlus ∧ etaPlus < 1 / 5 := by
  obtain ⟨h1, h2⟩ := logb_three_bounds
  unfold etaMinus etaPlus
  refine ⟨by linarith, by linarith, by linarith, by linarith⟩

lemma nxt_mul {z : ℕ} (hz : z ≠ 0) :
    2 ^ (depth z + 1) * nxt z = 3 ^ depth z * z + 2 ^ depth z := by
  obtain ⟨m, hm, hzm, h2⟩ := nxt_spec hz
  have h3 : 3 ^ depth z * z = 3 ^ depth z * (2 ^ depth z * m) := by rw [← hzm]
  rw [h3]
  calc 2 ^ (depth z + 1) * nxt z = 2 ^ depth z * (2 * nxt z) := by ring
    _ = _ := by rw [h2]; ring

lemma oddUpTo_succ (ρ j : ℕ) : oddUpTo ρ (j + 1) = oddUpTo ρ j + depth (nxt^[j] ρ) :=
  Finset.sum_range_succ _ _

/-- `R_j = 2^{J_j} / 3^{O_j} = 1 / P_j`. -/
noncomputable def Rr (ρ j : ℕ) : ℝ := (2 : ℝ) ^ timeUpTo ρ j / (3 : ℝ) ^ oddUpTo ρ j

/-- `A_j = R_j z_j - ρ`, the surplus `σ_j`. -/
noncomputable def Ar (ρ j : ℕ) : ℝ := Rr ρ j * (nxt^[j] ρ : ℝ) - ρ

lemma Rr_zero (ρ : ℕ) : Rr ρ 0 = 1 := by simp [Rr, timeUpTo, oddUpTo]

lemma Ar_zero (ρ : ℕ) : Ar ρ 0 = 0 := by simp [Ar, Rr_zero]

lemma Rr_succ (ρ j : ℕ) :
    Rr ρ (j + 1) = Rr ρ j * ((2 : ℝ) ^ (depth (nxt^[j] ρ) + 1) / 3 ^ depth (nxt^[j] ρ)) := by
  unfold Rr
  rw [timeUpTo_succ_right, oddUpTo_succ]
  rw [pow_add, pow_add, pow_add]
  field_simp

lemma Ar_succ {ρ j : ℕ} (hj : InD (nxt^[j] ρ)) :
    Ar ρ (j + 1) = Ar ρ j + Rr ρ (j + 1) / 2 := by
  have hz0 : nxt^[j] ρ ≠ 0 := by have := hj.1; omega
  have h := nxt_mul hz0
  have hc : (2 : ℝ) ^ (depth (nxt^[j] ρ) + 1) * (nxt (nxt^[j] ρ) : ℝ) =
      3 ^ depth (nxt^[j] ρ) * (nxt^[j] ρ : ℝ) + 2 ^ depth (nxt^[j] ρ) := by
    exact_mod_cast h
  unfold Ar
  rw [Function.iterate_succ_apply', Rr_succ]
  have h3 : (3 : ℝ) ^ depth (nxt^[j] ρ) ≠ 0 := by positivity
  generalize depth (nxt^[j] ρ) = d at hc h3 ⊢
  generalize (nxt (nxt^[j] ρ) : ℝ) = z' at hc ⊢
  generalize (nxt^[j] ρ : ℝ) = z at hc ⊢
  generalize Rr ρ j = R
  rw [pow_succ] at hc ⊢
  field_simp
  linear_combination R * hc

lemma q_bounds {d : ℕ} (hd : d = 2 ∨ d = 3) :
    0 < (2 : ℝ) ^ (d + 1) / 3 ^ d ∧ (2 : ℝ) ^ (d + 1) / 3 ^ d ≤ 8 / 9 := by
  rcases hd with rfl | rfl <;> norm_num

lemma chain_bounds {ρ n : ℕ} (hv : Valid ρ n) :
    ∀ j ≤ n, 0 < Rr ρ j ∧ Rr ρ j ≤ (8 / 9 : ℝ) ^ j ∧ 0 ≤ Ar ρ j ∧
      Ar ρ j ≤ 4 - 4 * (8 / 9 : ℝ) ^ j := by
  intro j
  induction j with
  | zero => intro _; simp [Rr_zero, Ar_zero]
  | succ j ih =>
    intro hj
    obtain ⟨h1, h2, h3, h4⟩ := ih (by omega)
    have hin := hv j (by omega)
    obtain ⟨hq1, hq2⟩ := q_bounds hin.2
    have hr := Rr_succ ρ j
    have ha := Ar_succ hin
    have hR1 : 0 < Rr ρ (j + 1) := by rw [hr]; exact mul_pos h1 hq1
    have hR2 : Rr ρ (j + 1) ≤ (8 / 9 : ℝ) ^ (j + 1) := by
      rw [hr, pow_succ (8 / 9 : ℝ) j]
      exact mul_le_mul h2 hq2 hq1.le (by positivity)
    refine ⟨hR1, hR2, by rw [ha]; linarith, ?_⟩
    have hp : (8 / 9 : ℝ) ^ (j + 1) = (8 / 9 : ℝ) ^ j * (8 / 9) := pow_succ _ _
    rw [ha]
    linarith

lemma z_mul {ρ j : ℕ} :
    (nxt^[j] ρ : ℝ) * 2 ^ timeUpTo ρ j = 3 ^ oddUpTo ρ j * (ρ + Ar ρ j) := by
  unfold Ar Rr
  have h3 : (3 : ℝ) ^ oddUpTo ρ j ≠ 0 := by positivity
  field_simp
  ring

lemma logP_bounds {ρ n : ℕ} (hv : Valid ρ n) :
    ∀ j ≤ n, etaMinus * (timeUpTo ρ j : ℝ) ≤
        (oddUpTo ρ j : ℝ) * Real.logb 2 3 - (timeUpTo ρ j : ℝ) ∧
      (oddUpTo ρ j : ℝ) * Real.logb 2 3 - (timeUpTo ρ j : ℝ) ≤ etaPlus * (timeUpTo ρ j : ℝ) := by
  intro j
  induction j with
  | zero => intro _; simp [timeUpTo, oddUpTo]
  | succ j ih =>
    intro hj
    obtain ⟨h1, h2⟩ := ih (by omega)
    have hd := (hv j (by omega)).2
    obtain ⟨hL1, hL2⟩ := logb_three_bounds
    have e1 : (timeUpTo ρ (j + 1) : ℝ) =
        timeUpTo ρ j + depth (nxt^[j] ρ) + 1 := by rw [timeUpTo_succ_right]; push_cast; ring
    have e2 : (oddUpTo ρ (j + 1) : ℝ) = oddUpTo ρ j + depth (nxt^[j] ρ) := by
      rw [oddUpTo_succ]; push_cast; ring
    rw [e1, e2]
    unfold etaMinus etaPlus at *
    rcases hd with hd | hd <;> rw [hd] <;> push_cast <;> constructor <;> nlinarith

lemma logb_z {ρ n j : ℕ} (hρ : 4 ≤ ρ) (hv : Valid ρ n) (hj : j ≤ n) :
    Real.logb 2 (nxt^[j] ρ : ℝ) =
      (oddUpTo ρ j : ℝ) * Real.logb 2 3 - (timeUpTo ρ j : ℝ) + Real.logb 2 ((ρ : ℝ) + Ar ρ j) := by
  obtain ⟨_, _, hA0, _⟩ := chain_bounds hv j hj
  have hρ' : (4 : ℝ) ≤ ρ := by exact_mod_cast hρ
  have hpos : 0 < (ρ : ℝ) + Ar ρ j := by linarith
  have hz : (nxt^[j] ρ : ℝ) = 3 ^ oddUpTo ρ j * ((ρ : ℝ) + Ar ρ j) / 2 ^ timeUpTo ρ j := by
    have := z_mul (ρ := ρ) (j := j)
    field_simp
    linarith
  rw [hz, Real.logb_div (by positivity) (by positivity), Real.logb_mul (by positivity)
    (by positivity), Real.logb_pow, Real.logb_pow, Real.logb_self_eq_one (by norm_num)]
  ring

lemma Ar_lt_four {ρ n j : ℕ} (hv : Valid ρ n) (hj : j ≤ n) : Ar ρ j < 4 := by
  obtain ⟨_, _, _, h⟩ := chain_bounds hv j hj
  have : 0 < (8 / 9 : ℝ) ^ j := by positivity
  linarith

lemma cross_iff {ρ n j : ℕ} (hv : Valid ρ n) (h0 : ∀ d, ¬ Adm d ρ)
    (hok : depth ρ = 2 → ¬ 3 ∣ ρ) (hj : j ≤ n) :
    thr (nxt^[j] ρ) ≤ past (nxt^[j] ρ) ↔ 2 ^ (band (nxt^[j] ρ) + 1) < 3 ^ oddUpTo ρ j := by
  rw [past_chain hv h0 hok j hj, thr_le_iff]

lemma cross_real {ρ n j : ℕ} (hρ : 4 ≤ ρ) (hv : Valid ρ n) (h0 : ∀ d, ¬ Adm d ρ)
    (hok : depth ρ = 2 → ¬ 3 ∣ ρ) (hj : j ≤ n)
    (hc : thr (nxt^[j] ρ) ≤ past (nxt^[j] ρ)) :
    (ρ : ℝ) + Ar ρ j < 2 ^ timeUpTo ρ j := by
  obtain ⟨_, _, hA, _⟩ := chain_bounds hv j hj
  have hz4 := (hv j hj).1
  have hρ' : (4 : ℝ) ≤ ρ := by exact_mod_cast hρ
  have hzpos : (0 : ℝ) < (nxt^[j] ρ : ℝ) := by exact_mod_cast (show 0 < nxt^[j] ρ by omega)
  have hpos : 0 < (ρ : ℝ) + Ar ρ j := by linarith
  have h1 := (cross_iff hv h0 hok hj).1 hc
  have h2 : nxt^[j] ρ < 2 ^ (band (nxt^[j] ρ) + 1) := Nat.lt_pow_succ_log_self (by norm_num) _
  have h3 : (nxt^[j] ρ : ℝ) < 3 ^ oddUpTo ρ j := by exact_mod_cast lt_trans h2 h1
  have hm := z_mul (ρ := ρ) (j := j)
  by_contra hge
  rw [not_lt] at hge
  have h4 : (nxt^[j] ρ : ℝ) * 2 ^ timeUpTo ρ j ≤ (nxt^[j] ρ : ℝ) * ((ρ : ℝ) + Ar ρ j) :=
    mul_le_mul_of_nonneg_left hge hzpos.le
  have h5 : (nxt^[j] ρ : ℝ) * ((ρ : ℝ) + Ar ρ j) < 3 ^ oddUpTo ρ j * ((ρ : ℝ) + Ar ρ j) :=
    mul_lt_mul_of_pos_right h3 hpos
  linarith

lemma cross_of_big {ρ n j : ℕ} (hρ : 4 ≤ ρ) (hv : Valid ρ n) (h0 : ∀ d, ¬ Adm d ρ)
    (hok : depth ρ = 2 → ¬ 3 ∣ ρ) (hj : j ≤ n)
    (hb : 2 * ((ρ : ℝ) + 4) < 2 ^ timeUpTo ρ j) :
    thr (nxt^[j] ρ) ≤ past (nxt^[j] ρ) := by
  obtain ⟨_, _, hA, _⟩ := chain_bounds hv j hj
  have hA4 := Ar_lt_four hv hj
  have hz4 := (hv j hj).1
  have hρ' : (4 : ℝ) ≤ ρ := by exact_mod_cast hρ
  have hzpos : (0 : ℝ) < (nxt^[j] ρ : ℝ) := by exact_mod_cast (show 0 < nxt^[j] ρ by omega)
  have hpos : 0 < (ρ : ℝ) + 4 := by linarith
  have hm := z_mul (ρ := ρ) (j := j)
  have h1 : (3 : ℝ) ^ oddUpTo ρ j * ((ρ : ℝ) + Ar ρ j) < 3 ^ oddUpTo ρ j * ((ρ : ℝ) + 4) :=
    mul_lt_mul_of_pos_left (by linarith) (by positivity)
  have h2 : (nxt^[j] ρ : ℝ) * (2 * ((ρ : ℝ) + 4)) < (nxt^[j] ρ : ℝ) * 2 ^ timeUpTo ρ j :=
    mul_lt_mul_of_pos_left hb hzpos
  have h3 : (2 * (nxt^[j] ρ : ℝ)) * ((ρ : ℝ) + 4) < 3 ^ oddUpTo ρ j * ((ρ : ℝ) + 4) := by
    linarith
  have h4 : 2 * (nxt^[j] ρ : ℝ) < 3 ^ oddUpTo ρ j := lt_of_mul_lt_mul_right h3 hpos.le
  have h5 : 2 ^ band (nxt^[j] ρ) ≤ nxt^[j] ρ := Nat.pow_log_le_self 2 (by omega)
  have h6 : (2 : ℝ) ^ band (nxt^[j] ρ) ≤ (nxt^[j] ρ : ℝ) := by exact_mod_cast h5
  rw [cross_iff hv h0 hok hj]
  have : (2 : ℝ) ^ (band (nxt^[j] ρ) + 1) < 3 ^ oddUpTo ρ j := by
    rw [pow_succ]; linarith
  exact_mod_cast this

lemma logb_lt_of_lt_pow {x : ℝ} {J : ℕ} (hx : 0 < x) (h : x < 2 ^ J) : Real.logb 2 x < J := by
  rw [Real.logb_lt_iff_lt_rpow (by norm_num) hx, Real.rpow_natCast]
  exact h

lemma le_logb_of_pow_le {y : ℝ} {J : ℕ} (hy : 0 < y) (h : (2 : ℝ) ^ J ≤ y) :
    (J : ℝ) ≤ Real.logb 2 y := by
  rw [Real.le_logb_iff_rpow_le (by norm_num) hy, Real.rpow_natCast]
  exact h

lemma firstCross_lower {ρ j : ℕ} (hg : GoodRoot ρ) (hf : FirstCross ρ j) :
    Real.logb 2 ρ < (timeUpTo ρ j : ℝ) := by
  have hok : depth ρ = 2 → ¬ 3 ∣ ρ := fun h2 h3 => hg.2.2 ⟨h2, h3⟩
  have hρ : 4 ≤ ρ := hg.1.1
  have hρ' : (4 : ℝ) ≤ ρ := by exact_mod_cast hρ
  have hc := cross_real hρ hf.1 hg.2.1 hok le_rfl hf.2.1
  obtain ⟨_, _, hA, _⟩ := chain_bounds hf.1 j le_rfl
  exact logb_lt_of_lt_pow (by linarith) (by linarith)

lemma firstCross_upper {ρ j : ℕ} (hg : GoodRoot ρ) (hf : FirstCross ρ j) :
    (timeUpTo ρ j : ℝ) ≤ Real.logb 2 ((ρ : ℝ) + 4) + 5 := by
  have hok : depth ρ = 2 → ¬ 3 ∣ ρ := fun h2 h3 => hg.2.2 ⟨h2, h3⟩
  have hρ : 4 ≤ ρ := hg.1.1
  have hρ' : (4 : ℝ) ≤ ρ := by exact_mod_cast hρ
  rcases j with _ | k
  · have := hf.2.1
    simp only [Function.iterate_zero, id] at this
    rw [past_no_adm hg.2.1] at this
    have := thr_pos ρ
    omega
  · have hk := hf.2.2 k (Nat.lt_succ_self k)
    have hv : Valid ρ k := valid_mono hf.1 (Nat.le_succ k)
    have hnc : ¬ (2 * ((ρ : ℝ) + 4) < 2 ^ timeUpTo ρ k) := by
      intro hb
      exact absurd (cross_of_big hρ hf.1 hg.2.1 hok (Nat.le_succ k) hb) (not_le.2 hk)
    rw [not_lt] at hnc
    have h1 := le_logb_of_pow_le (by positivity) hnc
    rw [Real.logb_mul (by norm_num) (by positivity), Real.logb_self_eq_one (by norm_num)] at h1
    have h2 : (timeUpTo ρ (k + 1) : ℝ) = timeUpTo ρ k + depth (nxt^[k] ρ) + 1 := by
      rw [timeUpTo_succ_right]; push_cast; ring
    have h3 := (hf.1 k (Nat.le_succ k)).2
    have h4 : (depth (nxt^[k] ρ) : ℝ) ≤ 3 := by
      rcases h3 with h | h <;> rw [h] <;> norm_num
    linarith

lemma firstCross_theta {ρ j : ℕ} (hg : GoodRoot ρ) (hf : FirstCross ρ j) :
    (2 + etaMinus) * Real.logb 2 ρ < (Theta ρ j : ℝ) := by
  have hok : depth ρ = 2 → ¬ 3 ∣ ρ := fun h2 h3 => hg.2.2 ⟨h2, h3⟩
  have hρ : 4 ≤ ρ := hg.1.1
  have hρ' : (4 : ℝ) ≤ ρ := by exact_mod_cast hρ
  have hJ := firstCross_lower hg hf
  obtain ⟨hη0, _, _, _⟩ := eta_facts
  obtain ⟨hP, _⟩ := logP_bounds hf.1 j le_rfl
  obtain ⟨_, _, hA, _⟩ := chain_bounds hf.1 j le_rfl
  have hz := logb_z hρ hf.1 le_rfl
  have hz2 : nxt^[j] ρ < 2 ^ (band (nxt^[j] ρ) + 1) := Nat.lt_pow_succ_log_self (by norm_num) _
  have hzpos : (0 : ℝ) < (nxt^[j] ρ : ℝ) := by
    exact_mod_cast (show 0 < nxt^[j] ρ by have := (hf.1 j le_rfl).1; omega)
  have hb : Real.logb 2 (nxt^[j] ρ : ℝ) < (band (nxt^[j] ρ) + 1 : ℕ) :=
    logb_lt_of_lt_pow hzpos (by exact_mod_cast hz2)
  have hlogρ : Real.logb 2 ρ ≤ Real.logb 2 ((ρ : ℝ) + Ar ρ j) :=
    Real.logb_le_logb_of_le (by norm_num) (by linarith) (by linarith)
  have hθ : (Theta ρ j : ℝ) = timeUpTo ρ j + (band (nxt^[j] ρ) + 1 : ℕ) := by
    unfold Theta; push_cast; ring
  have hm : (1 + etaMinus) * Real.logb 2 ρ ≤ (1 + etaMinus) * (timeUpTo ρ j : ℝ) :=
    mul_le_mul_of_nonneg_left hJ.le (by linarith)
  rw [hθ]
  push_cast at hb ⊢
  nlinarith

lemma part_sufficient :
    (∀ ρ, GoodRoot ρ → ∃ n : ℕ, fut ρ = n ∧
      (n : ℝ) ≤ (2 + etaMinus) * Real.logb 2 (ρ : ℝ)) → NoFullBoundaryHit := by
  intro h
  refine part_equiv.2 fun ρ j hg hf => ?_
  obtain ⟨n, hn, hle⟩ := h ρ hg
  have := lt_of_le_of_lt hle (firstCross_theta hg hf)
  rw [hn]
  exact_mod_cast (show n < Theta ρ j by exact_mod_cast this)

lemma good_bound (hno : NoFullBoundaryHit) {ρ : ℕ} (hg : GoodRoot ρ) :
    ∃ m : ℕ, fut ρ = m ∧ (m : ℝ) < (2 + etaPlus) * Real.logb 2 ((ρ : ℝ) + 4) + 6 := by
  have hok : depth ρ = 2 → ¬ 3 ∣ ρ := fun h2 h3 => hg.2.2 ⟨h2, h3⟩
  have hρ : 4 ≤ ρ := hg.1.1
  have hρ' : (4 : ℝ) ≤ ρ := by exact_mod_cast hρ
  obtain ⟨hη0, hηle, hη1, hη2⟩ := eta_facts
  have hlog : 0 < Real.logb 2 ((ρ : ℝ) + 4) :=
    Real.logb_pos (by norm_num) (by linarith)
  by_cases hc : Crosses ρ
  · obtain ⟨j, hf⟩ := exists_firstCross hc
    obtain ⟨hb, _⟩ := boundary_of_firstCross hg hf
    have h1 := hno (nxt^[j] ρ)
    have h2 : fut (nxt^[j] ρ) < ((band (nxt^[j] ρ) + 1 : ℕ) : ℕ∞) :=
      not_le.1 fun h => h1 ⟨hb, h⟩
    obtain ⟨k, hk⟩ := ENat.ne_top_iff_exists.1 (ne_top_of_lt h2)
    rw [← hk] at h2
    have hkb : k < band (nxt^[j] ρ) + 1 := by exact_mod_cast h2
    refine ⟨timeUpTo ρ j + k, ?_, ?_⟩
    · rw [fut_chain hf.1, ← hk]; push_cast; rfl
    · have hz := logb_z hρ hf.1 le_rfl
      obtain ⟨_, hP⟩ := logP_bounds hf.1 j le_rfl
      obtain ⟨_, _, hA, _⟩ := chain_bounds hf.1 j le_rfl
      have hA4 := Ar_lt_four hf.1 (le_refl j)
      have hup := firstCross_upper hg hf
      have hband : (band (nxt^[j] ρ) : ℝ) ≤ Real.logb 2 (nxt^[j] ρ : ℝ) := by
        have h5 : 2 ^ band (nxt^[j] ρ) ≤ nxt^[j] ρ :=
          Nat.pow_log_le_self 2 (by have := (hf.1 j le_rfl).1; omega)
        exact le_logb_of_pow_le (by exact_mod_cast (show 0 < nxt^[j] ρ by
          have := (hf.1 j le_rfl).1; omega)) (by exact_mod_cast h5)
      have hlogρ : Real.logb 2 ((ρ : ℝ) + Ar ρ j) ≤ Real.logb 2 ((ρ : ℝ) + 4) :=
        Real.logb_le_logb_of_le (by norm_num) (by linarith) (by linarith)
      have hk' : (k : ℝ) ≤ band (nxt^[j] ρ) := by exact_mod_cast Nat.lt_succ_iff.1 hkb
      have hJ0 : (0 : ℝ) ≤ timeUpTo ρ j := by positivity
      have hm := mul_le_mul_of_nonneg_left hup (show (0 : ℝ) ≤ 1 + etaPlus by linarith)
      push_cast
      nlinarith
  · have hbd : ∀ n, Valid ρ n → timeUpTo ρ n ≤ Nat.log 2 (2 * (ρ + 4)) := by
      intro n hv
      apply Nat.le_log_of_pow_le (by norm_num)
      by_contra hlt
      rw [not_le] at hlt
      have hlt' : 2 * ((ρ : ℝ) + 4) < 2 ^ timeUpTo ρ n := by exact_mod_cast hlt
      exact hc ⟨n, hv, cross_of_big hρ hv hg.2.1 hok le_rfl hlt'⟩
    have hle : fut ρ ≤ ((Nat.log 2 (2 * (ρ + 4)) : ℕ) : ℕ∞) :=
      fut_le fun n hv => by exact_mod_cast hbd n hv
    obtain ⟨m, hm⟩ := ENat.ne_top_iff_exists.1 (ne_top_of_le_ne_top (ENat.natCast_ne_top _) hle)
    rw [← hm] at hle
    have hmN : m ≤ Nat.log 2 (2 * (ρ + 4)) := by exact_mod_cast hle
    refine ⟨m, hm.symm, ?_⟩
    have h1 : ((Nat.log 2 (2 * (ρ + 4)) : ℕ) : ℝ) ≤ Real.logb 2 (2 * ((ρ : ℝ) + 4)) := by
      apply le_logb_of_pow_le (by positivity)
      have : 2 ^ Nat.log 2 (2 * (ρ + 4)) ≤ 2 * (ρ + 4) := Nat.pow_log_le_self 2 (by omega)
      exact_mod_cast this
    rw [Real.logb_mul (by norm_num) (by positivity), Real.logb_self_eq_one (by norm_num)] at h1
    have h2 : (m : ℝ) ≤ Nat.log 2 (2 * (ρ + 4)) := by exact_mod_cast hmN
    nlinarith

lemma bound_mono {a b : ℕ} (h : a ≤ b) :
    (2 + etaPlus) * Real.logb 2 ((a : ℝ) + 4) + 6 ≤
      (2 + etaPlus) * Real.logb 2 ((b : ℝ) + 4) + 6 := by
  obtain ⟨_, _, hη1, _⟩ := eta_facts
  have : Real.logb 2 ((a : ℝ) + 4) ≤ Real.logb 2 ((b : ℝ) + 4) :=
    Real.logb_le_logb_of_le (by norm_num) (by positivity) (by exact_mod_cast (by omega))
  nlinarith

lemma part_bound (hno : NoFullBoundaryHit) {z : ℕ} (hz : InD z) :
    ∃ n : ℕ, fut z = n ∧ (n : ℝ) < (2 + etaPlus) * Real.logb 2 ((z : ℝ) + 4) + 6 := by
  obtain ⟨hη0, hηle, hη1, hη2⟩ := eta_facts
  obtain ⟨r, hr, hr'⟩ := exists_root z
  by_cases hadm : ∃ d, Adm d z
  · have hg := good_of_desc hr hr' hadm
    obtain ⟨n, hv, hn⟩ := desc_chain hr hz
    obtain ⟨m, hm, hlt⟩ := good_bound hno hg
    have hfz : fut z ≤ fut r := by
      rw [fut_chain hv, hn]
      exact le_add_self
    rw [hm] at hfz
    obtain ⟨k, hk⟩ := ENat.ne_top_iff_exists.1 (ne_top_of_le_ne_top (ENat.natCast_ne_top _) hfz)
    rw [← hk] at hfz
    have hkm : k ≤ m := by exact_mod_cast hfz
    refine ⟨k, hk.symm, ?_⟩
    have := bound_mono (maxDesc_le hr)
    have h2 : (k : ℝ) ≤ m := by exact_mod_cast hkm
    linarith
  · have hroot : ∀ d, ¬ Adm d z := by
      intro d hd; exact hadm ⟨d, hd⟩
    have hrz : r = z := by
      rcases hr with _ | ⟨he, _⟩
      · rfl
      · exact absurd he.1 (hroot _)
    subst hrz
    by_cases h3 : depth r = 2 ∧ 3 ∣ r
    · -- a bad root
      by_cases hy : InD (nxt r)
      · obtain ⟨hA2, hb2⟩ := back_nxt hz
        have hA3 : Adm 3 (nxt r) := adm3_nxt hz h3.1 h3.2
        rw [h3.1] at hA2 hb2
        obtain ⟨d, u, he⟩ := exists_maxEdge (⟨3, hA3⟩ : ∃ d, Adm d (nxt r))
        have hd3 : d = 3 := by
          have := (greedy _ _ _).1 he
          rcases this.1 with ⟨h, _⟩ | ⟨_, hn, _⟩
          · exact h
          · exact absurd hA3 hn
        subst hd3
        obtain ⟨r', hr1, hr2⟩ := exists_root u
        have hgr : GoodRoot r' := good_of_desc (MaxDesc.step he hr1) hr2 ⟨_, hA3⟩
        have hu : u = back 3 (nxt r) := he.2.1
        have hdu : depth u = 3 := by rw [hu]; exact depth_back hA3
        have hinu : InD u := by rw [hu]; exact inD_back hA3
        obtain ⟨n', hv', hn'⟩ := desc_chain hr1 hinu
        have hnx : nxt u = nxt r := by rw [hu]; exact nxt_back hA3
        have hv'' : Valid r' (n' + 1) :=
          valid_snoc.2 ⟨hv', by rw [Function.iterate_succ_apply', hn', hnx]; exact hy⟩
        have hfc := fut_chain hv''
        rw [timeUpTo_succ_right, Function.iterate_succ_apply', hn', hnx, hdu] at hfc
        obtain ⟨m, hm, hlt⟩ := good_bound hno hgr
        rw [hm] at hfc
        have hne : fut (nxt r) ≠ ⊤ := by
          intro h
          rw [h] at hfc
          simp at hfc
        obtain ⟨k, hk⟩ := ENat.ne_top_iff_exists.1 hne
        rw [← hk] at hfc
        have hmk : m = timeUpTo r' n' + (3 + 1) + k := by exact_mod_cast hfc
        refine ⟨3 + k, ?_, ?_⟩
        · rw [fut_succ hz hy, h3.1, ← hk]; push_cast; rfl
        · have h3u := back_three_two hA2 hA3
          rw [hb2, ← hu] at h3u
          have hr'le : r' ≤ r := by have := maxDesc_le hr1; omega
          have := bound_mono hr'le
          have h4 : (m : ℝ) = (timeUpTo r' n' : ℝ) + (3 + 1) + k := by exact_mod_cast hmk
          have h5 : (0 : ℝ) ≤ (timeUpTo r' n' : ℝ) := by positivity
          push_cast
          linarith
      · rw [fut_exit hy]
        refine ⟨0, rfl, ?_⟩
        have : 0 ≤ Real.logb 2 ((r : ℝ) + 4) :=
          (Real.logb_pos (by norm_num) (by have : (4 : ℝ) ≤ r := by exact_mod_cast hz.1
                                           linarith)).le
        push_cast
        nlinarith
    · exact good_bound hno ⟨hz, hroot, h3⟩

/-- Claim L4100: greedy maximality, the 26 local classes, descent of full hits,
the bijection of boundaries with crossing good roots, the root equivalence and
the conditional logarithmic bounds. -/
theorem claim : statement := by
  unfold statement
  exact ⟨fun z hz => part_greedy z hz,
    fun z d u hz hth he hu => class_of_boundary hz hth he hu,
    ncard_class,
    fun z hz hth hf => descent_full z hz hth hf,
    part_bijection, part_equiv,
    fun hno z hz => part_bound hno hz,
    part_sufficient⟩

end Collatz.L4100
