/-
Collatz/SpinePotential/L607_TransducerCarrySustainability/Window.lean --
claim L607, D4 and D5: the sound top-window transition law and the exact
k = 4 theorem.

D4: dropping low letters of a canonical tape leaves the canonical word of
the remainder, so top windows are canonical; the halving letter rule
inverts the doubling rule, so the raw halving run over `⟨2m⟩` emits
`⟨m⟩ 0^delta` and ends in carry `0`, and splitting the source at its top
window exhibits the freed edge (5); odd steps prepend a low letter. D5:
the edge table is a finite `decide`, the language follows by induction
on the word, and the realized `11` ban combines the path with a finite
check of the orbits below output length four.
-/
import Collatz.SpinePotential.L607_TransducerCarrySustainability.Basic

namespace Collatz.L607

open Filter

/-! ### Canonical words: letters, remainders, the top letter -/

/-- Every AFS letter is at most `2`. -/
private theorem afsDigits_le_two (u : ℕ) : ∀ a ∈ afsDigits u, a ≤ 2 := by
  induction u using Nat.strong_induction_on with
  | _ u ih =>
    rcases Nat.eq_zero_or_pos u with rfl | hu
    · simp [afsDigits_zero]
    · rw [afsDigits_of_pos hu]
      intro a ha
      rcases List.mem_cons.1 ha with rfl | ha
      · omega
      · exact ih _ (by omega) a ha

/-- Dropping `j` low letters leaves the canonical word of the `j`-th remainder. -/
private theorem afsDigits_drop (j u : ℕ) :
    (afsDigits u).drop j = afsDigits ((fun m => 2 * m / 3)^[j] u) := by
  induction j generalizing u with
  | zero => rfl
  | succ j ih =>
    rcases Nat.eq_zero_or_pos u with rfl | hu
    · rw [Function.iterate_fixed (by simp) _]
      simp [afsDigits_zero]
    · rw [afsDigits_of_pos hu, List.drop_succ_cons, ih, Function.iterate_succ_apply]

/-- A positive canonical word ends in the top letter `2`. -/
private theorem afsDigits_eq_append_two {v : ℕ} (hv : 1 ≤ v) : ∃ U, afsDigits v = U ++ [2] := by
  induction v using Nat.strong_induction_on with
  | _ v ih =>
    rw [afsDigits_of_pos hv]
    by_cases h : 2 * v / 3 = 0
    · obtain rfl : v = 1 := by omega
      exact ⟨[], rfl⟩
    · obtain ⟨U, hU⟩ := ih (2 * v / 3) (by omega) (by omega)
      exact ⟨_ :: U, by rw [hU]; rfl⟩

/-- The top window is the canonical word of the remainder below it. -/
private theorem topWindow_afsDigits (k u : ℕ) :
    topWindow k (afsDigits u) = afsDigits ((fun m => 2 * m / 3)^[afsLen u - k] u) :=
  afsDigits_drop _ _

private theorem length_topWindow {k : ℕ} {w : List ℕ} (hk : k ≤ w.length) :
    (topWindow k w).length = k := by
  simp only [topWindow, List.length_drop]; omega

/-- The top `k` letters of a tape of length at least `k` form a canonical word. -/
theorem topWindow_mem_canonWindows {k u : ℕ} (hk : k ≤ afsLen u) :
    topWindow k (afsDigits u) ∈ canonWindows k :=
  ⟨_, (topWindow_afsDigits k u).symm, length_topWindow hk⟩

/-- The odd step prepends a low letter, so it fixes every top window it covers. -/
theorem topWindow_collatzT_of_odd {k x : ℕ} (hx : x % 2 = 1) (hk : k ≤ afsLen x) :
    topWindow k (afsDigits (collatzT x)) = topWindow k (afsDigits x) := by
  rw [afsDigits_collatzT_of_odd hx]
  unfold topWindow afsLen at *
  rw [List.length_cons, show (afsDigits x).length + 1 - k = ((afsDigits x).length - k) + 1 by omega,
    List.drop_succ_cons]

/-- An odd run fixes every top window covered at its start. -/
theorem topWindow_iterate_odd {k y h : ℕ} (hodd : ∀ j < h, collatzT^[j] y % 2 = 1)
    (hk : k ≤ afsLen y) : topWindow k (afsDigits (collatzT^[h] y)) = topWindow k (afsDigits y) := by
  induction h generalizing y with
  | zero => rfl
  | succ h ih =>
    have hy : y % 2 = 1 := hodd 0 (by omega)
    rw [Function.iterate_succ_apply, ih (fun j hj => by
        have := hodd (j + 1) (by omega); rwa [Function.iterate_succ_apply] at this)
      (by rw [afsLen_collatzT_of_odd hy]; omega), topWindow_collatzT_of_odd hy hk]

/-! ### The halving run inverts the doubling run -/

/-- The halving run over a concatenation continues from the carry left by the first part. -/
private theorem afsHalfRun_append (c : ℕ) (u v : List ℕ) :
    afsHalfRun c (u ++ v) = ((afsHalfRun c u).1 ++ (afsHalfRun (afsHalfRun c u).2 v).1,
      (afsHalfRun (afsHalfRun c u).2 v).2) := by
  induction u generalizing c with
  | nil => rfl
  | cons b u ih => simp only [List.cons_append, afsHalfRun, ih]

private theorem afsHalfRun_length (c : ℕ) (w : List ℕ) : (afsHalfRun c w).1.length = w.length := by
  induction w generalizing c with
  | nil => rfl
  | cons b w ih => simp [afsHalfRun, ih]

private theorem afsHalfRun_carry_le {c : ℕ} (w : List ℕ) (hc : c ≤ 2) : (afsHalfRun c w).2 ≤ 2 := by
  induction w generalizing c with
  | nil => exact hc
  | cons b w ih => exact ih (by simp only [afsHalfStep]; omega)

/-- The halving letter rule inverts the doubling letter rule (a finite check). -/
private theorem afsHalfStep_double {c a : ℕ} (hc : c ≤ 2) (ha : a ≤ 2) :
    afsHalfStep c ((2 * a + 2 * c) % 3) = (a, (2 * a + 2 * c) / 3) := by
  interval_cases c <;> interval_cases a <;> rfl

/-- The halving run undoes the doubling run from the same carry. -/
private theorem afsHalfRun_afsDoubleRun {c : ℕ} (w : List ℕ) (hc : c ≤ 2) (hw : ∀ a ∈ w, a ≤ 2) :
    afsHalfRun c (afsDoubleRun c w).1 = (w, (afsDoubleRun c w).2) := by
  induction w generalizing c with
  | nil => rfl
  | cons a w ih =>
    have ha := hw a (by simp)
    simp only [afsDoubleRun, afsHalfRun, afsHalfStep_double hc ha]
    rw [ih (by omega) (fun b hb => hw b (by simp [hb]))]

/-- The raw halving run over `⟨2m⟩` emits `⟨m⟩ 0^delta` and ends in carry `0`. -/
private theorem afsHalfRun_two_mul {m : ℕ} (hm : 1 ≤ m) :
    afsHalfRun 0 (afsDigits (2 * m)) =
      (afsDigits m ++ List.replicate (afsLen (afsTermCarry m)) 0, 0) := by
  rw [afsDigits_two_mul, afsHalfRun_append,
    afsHalfRun_afsDoubleRun (c := 0) _ (Nat.zero_le _) (afsDigits_le_two m)]
  change (afsDigits m ++ (afsHalfRun (afsTermCarry m) (afsDigits (afsTermCarry m))).1,
    (afsHalfRun (afsTermCarry m) (afsDigits (afsTermCarry m))).2) = _
  rcases afsTermCarry_mem hm with h | h <;> rw [h] <;> rfl

private theorem trailingZeros_append_two (U : List ℕ) (d : ℕ) :
    trailingZeros (U ++ [2] ++ List.replicate d 0) = d := by
  simp only [trailingZeros, List.reverse_append, List.reverse_replicate]
  induction d with
  | zero => simp
  | succ d ih => simp [List.replicate_succ]


/-! ### D4: the sound top-window transition law -/

/-- D4's edge law: a realized even pass whose output has length at least `k ≥ 3` is a
freed top-window edge labeled by its offset. -/
theorem windowEdge_of_even {k x : ℕ} (hk : 3 ≤ k) (hx : x % 2 = 0)
    (hkx : k ≤ afsLen (x / 2)) :
    WindowEdge k (topWindow k (afsDigits x)) (afsOffset x) (topWindow k (afsDigits (x / 2))) := by
  obtain ⟨m, rfl⟩ : ∃ m, x = 2 * m := ⟨x / 2, by omega⟩
  have hm2 : 2 * m / 2 = m := by omega
  rw [hm2] at hkx ⊢
  have hm1 : 1 ≤ m := by
    rcases Nat.eq_zero_or_pos m with rfl | h
    · simp [afsLen_zero] at hkx; omega
    · exact h
  have hδ : afsOffset (2 * m) = afsLen (afsTermCarry m) := by simp [afsOffset, hm2]
  rw [hδ]
  have hδ12 : afsLen (afsTermCarry m) = 1 ∨ afsLen (afsTermCarry m) = 2 := by
    rcases afsTermCarry_mem hm1 with h | h <;> rw [h] <;> decide
  set δ := afsLen (afsTermCarry m) with hδdef
  set L := afsDigits m with hL
  have hrun := afsHalfRun_two_mul hm1
  rw [← hδdef, ← hL] at hrun
  -- lengths
  have hlen : (afsDigits (2 * m)).length = L.length + δ := by
    have := afsHalfRun_length 0 (afsDigits (2 * m))
    rw [hrun] at this; simp at this; omega
  have hkL : k ≤ L.length := hkx
  -- split the source tape at its top window
  set p := (afsDigits (2 * m)).length - k with hp
  set W := topWindow k (afsDigits (2 * m)) with hW
  have hsplit : afsDigits (2 * m) = (afsDigits (2 * m)).take p ++ W :=
    (List.take_append_drop _ _).symm
  set cW := (afsHalfRun 0 ((afsDigits (2 * m)).take p)).2 with hcW
  set V := (afsHalfRun cW W).1 with hV
  have hrun' := hrun
  rw [hsplit, afsHalfRun_append] at hrun'
  simp only [Prod.mk.injEq] at hrun'
  obtain ⟨hout, hcarry⟩ := hrun'
  have hPlen : (afsHalfRun 0 ((afsDigits (2 * m)).take p)).1.length = p := by
    rw [afsHalfRun_length, List.length_take]; omega
  have hVeq : V = L.drop p ++ List.replicate δ 0 := by
    have := congrArg (List.drop p) hout
    rw [List.drop_left' hPlen, List.drop_append_of_le_length (by omega)] at this
    exact this
  -- the emitted window letters below the terminal zeros
  obtain ⟨U, hU⟩ : ∃ U, L.drop p = U ++ [2] := by
    rw [hL, afsDigits_drop]
    apply afsDigits_eq_append_two
    rcases Nat.eq_zero_or_pos ((fun m => 2 * m / 3)^[p] m) with h | h
    · have := congrArg List.length (afsDigits_drop p m)
      rw [h, afsDigits_zero, List.length_drop] at this
      have hLl : (afsDigits m).length = L.length := rfl
      simp at this; omega
    · exact h
  have hdroplen : (L.drop p).length = k - δ := by rw [List.length_drop]; omega
  refine ⟨topWindow_mem_canonWindows (by show k ≤ (afsDigits (2 * m)).length; omega),
    topWindow_mem_canonWindows hkx, hδ12, cW, afsHalfRun_carry_le _ (Nat.zero_le _), hcarry, ?_, ?_⟩
  · rw [← hV, hVeq, hU, trailingZeros_append_two]
  · refine ⟨(topWindow k L).take δ, ?_, fun a ha => afsDigits_le_two m a
      (List.mem_of_mem_drop (List.mem_of_mem_take ha)), ?_⟩
    · rw [List.length_take, length_topWindow hkL]; omega
    · rw [← hV, hVeq, List.take_left' hdroplen]
      conv_lhs => rw [← List.take_append_drop δ (topWindow k L)]
      congr 1
      simp only [topWindow, List.drop_drop]
      congr 1; omega


/-- A run of passes whose outputs all have length at least `k` reads a path label. -/
theorem afsPassWord_mem_windowLang {k n i N : ℕ} (hk : 3 ≤ k) (hn : 1 ≤ n)
    (hlen : ∀ j, i ≤ j → j < i + N → k ≤ afsLen (afsPassHalf n j)) :
    afsPassWord n i N ∈ windowLang k := by
  rcases Nat.eq_zero_or_pos N with rfl | hN
  · refine ⟨afsDigits (afsClassStart k), afsDigits (afsClassStart k),
      ⟨_, rfl, afsLen_afsClassStart k⟩, fun _ => afsDigits (afsClassStart k), rfl, rfl,
      fun j hj => ?_⟩
    simp [afsPassWord] at hj
  · refine ⟨topWindow k (afsDigits (afsPassSource n i)),
      topWindow k (afsDigits (afsPassSource n (i + N))), topWindow_mem_canonWindows ?_,
      fun j => topWindow k (afsDigits (afsPassSource n (i + j))), rfl, ?_, fun j hj => ?_⟩
    · have := afsOffset_add_afsLen_half (afsPassSource_even hn i)
      have := hlen i le_rfl (by omega)
      unfold afsPassHalf at this; omega
    · simp [afsPassWord]
    · have hjN : j < N := by simpa [afsPassWord] using hj
      have hk' := hlen (i + j) (by omega) (by omega)
      have e := windowEdge_of_even hk (afsPassSource_even hn (i + j)) hk'
      have hw : (afsPassWord n i N)[j] = afsOffset (afsPassSource n (i + j)) := by
        simp [afsPassWord, afsPassOffset]
      simp only [hw]
      rw [show i + (j + 1) = (i + j) + 1 by omega, afsPassSource_succ hn,
        topWindow_iterate_odd (afsPassRun_odd hn _) hk']
      exact e

/-- **D4 (the sound top-window transition law).** -/
theorem windowSoundness_holds : windowSoundness := by
  refine ⟨fun _ _ hk => topWindow_mem_canonWindows hk, ?_,
    fun _ _ hk hx hkx => windowEdge_of_even hk hx hkx,
    fun _ _ hx hk => topWindow_collatzT_of_odd hx hk,
    fun _ _ _ _ hk hn hlen => afsPassWord_mem_windowLang hk hn hlen⟩
  rintro k _ ⟨u, rfl, hu⟩
  exact ⟨u, hu, by simp [topWindow, hu]⟩


/-! ### D5: the `k = 4` automaton -/

/-- `W_4 = {1012, 0212, 2212}`, the words of `5, 6, 7`. -/
theorem canonWindows_four : canonWindows 4 = {[1, 0, 1, 2], [0, 2, 1, 2], [2, 2, 1, 2]} := by
  ext w
  simp only [canonWindows, Set.mem_ofPred_eq, Set.mem_insert_iff, Set.mem_singleton_iff]
  constructor
  · rintro ⟨u, rfl, hu⟩
    have h := (afsLen_eq_iff u 4).1 hu
    rw [show afsClassStart 4 = 5 by decide, show afsClassStart 5 = 8 by decide] at h
    obtain ⟨h1, h2⟩ := h
    interval_cases u <;> decide
  · rintro (rfl | rfl | rfl)
    exacts [⟨5, by decide, rfl⟩, ⟨6, by decide, rfl⟩, ⟨7, by decide, rfl⟩]

/-- The refill `R` of (5) is forced: it is the bottom `delta` letters of `W'`. -/
private theorem exists_refill_iff (δ : ℕ) (W' X : List ℕ) :
    (∃ R : List ℕ, R.length = δ ∧ (∀ a ∈ R, a ≤ 2) ∧ W' = R ++ X) ↔
      δ ≤ W'.length ∧ (∀ a ∈ W'.take δ, a ≤ 2) ∧ W'.drop δ = X := by
  constructor
  · rintro ⟨R, rfl, hR, rfl⟩
    simpa using hR
  · rintro ⟨h1, h2, h3⟩
    exact ⟨W'.take δ, by simp [h1], h2, by rw [← h3, List.take_append_drop]⟩

/-- The complete `k = 4` edge table, by exhausting carries and refills. -/
theorem windowEdgeSet_four : windowEdgeSet 4 =
    {([1, 0, 1, 2], 2, [1, 0, 1, 2]), ([1, 0, 1, 2], 2, [0, 2, 1, 2]),
     ([1, 0, 1, 2], 2, [2, 2, 1, 2]), ([0, 2, 1, 2], 1, [1, 0, 1, 2]),
     ([0, 2, 1, 2], 2, [1, 0, 1, 2]), ([0, 2, 1, 2], 2, [0, 2, 1, 2]),
     ([0, 2, 1, 2], 2, [2, 2, 1, 2]), ([2, 2, 1, 2], 1, [1, 0, 1, 2])} := by
  ext ⟨W, δ, W'⟩
  simp only [windowEdgeSet, Set.mem_ofPred_eq, WindowEdge, canonWindows_four, exists_refill_iff,
    Set.mem_insert_iff, Set.mem_singleton_iff, Prod.mk.injEq]
  constructor
  · rintro ⟨hW, hW', hδ, h⟩
    rcases hW with rfl | rfl | rfl <;> rcases hW' with rfl | rfl | rfl <;>
      rcases hδ with rfl | rfl <;> revert h <;> decide
  · rintro (h | h | h | h | h | h | h | h) <;> obtain ⟨rfl, rfl, rfl⟩ := h <;> decide


private theorem windowPath_cons {k : ℕ} {q q' : List ℕ} {a : ℕ} {w : List ℕ} :
    WindowPath k q (a :: w) q' ↔ ∃ q₁, WindowEdge k q a q₁ ∧ WindowPath k q₁ w q' := by
  constructor
  · rintro ⟨σ, h0, hN, he⟩
    refine ⟨σ 1, ?_, fun i => σ (i + 1), rfl, by simpa using hN, fun i hi => ?_⟩
    · have h := he 0 (by simp)
      rw [h0] at h
      exact h
    · exact he (i + 1) (by simpa using hi)
  · rintro ⟨q₁, hq, σ, h0, hN, he⟩
    refine ⟨fun i => Nat.casesOn i q fun i => σ i, rfl, by simpa using hN, fun i hi => ?_⟩
    rcases i with _ | i
    · simpa [h0] using hq
    · simpa using he i (by simpa using hi)

private theorem exists_windowPath_nil (k : ℕ) (q : List ℕ) : ∃ q', WindowPath k q [] q' :=
  ⟨q, fun _ => q, rfl, rfl, fun _ h => absurd h (by simp)⟩

private theorem exists_windowPath_cons {k : ℕ} {q : List ℕ} {a : ℕ} {w : List ℕ} :
    (∃ q', WindowPath k q (a :: w) q') ↔
      ∃ q₁, WindowEdge k q a q₁ ∧ ∃ q', WindowPath k q₁ w q' := by
  simp only [windowPath_cons]
  exact ⟨fun ⟨q', q₁, h1, h2⟩ => ⟨q₁, h1, q', h2⟩, fun ⟨q₁, h1, q', h2⟩ => ⟨q', q₁, h1, h2⟩⟩

private theorem elevenFree_cons (a : ℕ) (w : List ℕ) :
    (IsAfsOffsetWord (a :: w) ∧ ¬ [1, 1] <:+: a :: w) ↔
      (a = 1 ∨ a = 2) ∧ (IsAfsOffsetWord w ∧ ¬ [1, 1] <:+: w) ∧ ¬ (a = 1 ∧ [1] <+: w) := by
  simp only [IsAfsOffsetWord, List.forall_mem_cons, List.infix_cons_iff, List.cons_prefix_cons]
  tauto

/-- The labels read from each `k = 4` state: from `0212` exactly the `11`-free offset
words, from `1012` those not starting with `1`, from `2212` only `11`-free ones. -/
private theorem k4_paths (w : List ℕ) :
    ((∃ q', WindowPath 4 [0, 2, 1, 2] w q') ↔ IsAfsOffsetWord w ∧ ¬ [1, 1] <:+: w) ∧
    ((∃ q', WindowPath 4 [1, 0, 1, 2] w q') ↔
      (IsAfsOffsetWord w ∧ ¬ [1, 1] <:+: w) ∧ ¬ [1] <+: w) ∧
    ((∃ q', WindowPath 4 [2, 2, 1, 2] w q') → IsAfsOffsetWord w ∧ ¬ [1, 1] <:+: w) := by
  induction w with
  | nil =>
    simp [exists_windowPath_nil, IsAfsOffsetWord]
  | cons a w ih =>
    obtain ⟨ih1, ih2, ih3⟩ := ih
    have edge : ∀ q q₁, WindowEdge 4 q a q₁ ↔ (q, a, q₁) ∈ windowEdgeSet 4 := fun _ _ => Iff.rfl
    simp only [exists_windowPath_cons, edge, windowEdgeSet_four, Set.mem_insert_iff,
      Set.mem_singleton_iff, Prod.mk.injEq, elevenFree_cons]
    simp [or_and_right, exists_or, List.cons_prefix_cons, ih1, ih2]
    rcases (by omega : a = 1 ∨ a = 2 ∨ (a ≠ 1 ∧ a ≠ 2)) with rfl | rfl | ⟨h1, h2⟩
    · simp only [true_and, true_implies, OfNat.one_ne_ofNat, false_and, or_false, not_true_eq_false,
        and_false]
      tauto
    · simp only [OfNat.ofNat_ne_one, false_and, true_and, false_or, and_true, IsEmpty.forall_iff]
      tauto
    · simp [h1, h2, Ne.symm h1]


/-- The `k = 4` language is exactly the `11`-free offset words. -/
theorem windowLang_four : windowLang 4 = {w | IsAfsOffsetWord w ∧ ¬ [1, 1] <:+: w} := by
  ext w
  simp only [windowLang, Set.mem_ofPred_eq, canonWindows_four, Set.mem_insert_iff,
    Set.mem_singleton_iff]
  obtain ⟨h1, h2, h3⟩ := k4_paths w
  constructor
  · rintro ⟨q, q', (rfl | rfl | rfl), hp⟩
    exacts [(h2.1 ⟨q', hp⟩).1, h1.1 ⟨q', hp⟩, h3 ⟨q', hp⟩]
  · intro hw
    obtain ⟨q', hp⟩ := h1.2 hw
    exact ⟨_, q', Or.inr (Or.inl rfl), hp⟩

/-- Below output length four: the orbit from `y ≤ 4` to the next even source either
keeps the next output below length four or spends offset `2`. -/
private theorem k4_low_case {y h : ℕ} (hy1 : 1 ≤ y) (hy : y < 5)
    (hodd : ∀ j < h, collatzT^[j] y % 2 = 1) (hev : collatzT^[h] y % 2 = 0)
    (hδ : afsOffset (collatzT^[h] y) = 1) : afsLen (collatzT^[h] y / 2) < 4 := by
  interval_cases y <;> rcases h with _ | _ | _ | h <;>
    first
    | decide
    | exact absurd hev (by decide)
    | exact absurd hδ (by decide)
    | exact absurd (hodd 0 (by omega)) (by decide)
    | exact absurd (hodd 1 (by omega)) (by decide)
    | exact absurd (hodd 2 (by omega)) (by decide)

/-- The realized `11` ban: offsets `1, 1` at consecutive passes force the second output
below length four. -/
theorem afsPassOffset_ban_one_one {n i : ℕ} (hn : 1 ≤ n) (h1 : afsPassOffset n i = 1)
    (h2 : afsPassOffset n (i + 1) = 1) : afsLen (afsPassHalf n (i + 1)) < 4 := by
  by_contra hlt
  rw [not_lt] at hlt
  rcases le_or_gt 4 (afsLen (afsPassHalf n i)) with hi | hi
  · have hw := afsPassWord_mem_windowLang (k := 4) (i := i) (N := 2) (by norm_num) hn
      (fun j hj1 hj2 => by
        rcases (by omega : j = i ∨ j = i + 1) with rfl | rfl
        exacts [hi, hlt])
    rw [windowLang_four] at hw
    have h11 : afsPassWord n i 2 = [1, 1] := by
      simp [afsPassWord, List.range_succ, h1, h2]
    exact hw.2 (h11 ▸ List.infix_refl _)
  · have hy : afsPassHalf n i < 5 := by
      by_contra hy
      have := afsLen_mono (show 5 ≤ afsPassHalf n i by omega)
      rw [show afsLen 5 = 4 by decide] at this
      omega
    have hsrc := afsPassSource_succ hn i
    have hev := afsPassSource_even hn (i + 1)
    rw [hsrc] at hev
    have := k4_low_case (one_le_afsPassHalf hn i) hy (afsPassRun_odd hn i) hev
      (by rw [← hsrc]; exact h2)
    rw [← hsrc] at this
    exact absurd this (not_lt.2 hlt)

/-- An `11`-free word over `{1, 2}` of length `N` sums to at least `⌊3N/2⌋`. -/
private theorem sum_ge_of_elevenFree (f : ℕ → ℕ) (N : ℕ) (h1 : ∀ j < N, 1 ≤ f j)
    (h2 : ∀ j, j + 1 < N → 3 ≤ f j + f (j + 1)) :
    3 * N / 2 ≤ ∑ j ∈ Finset.range N, f j := by
  induction N using Nat.strong_induction_on with
  | _ N ih =>
    rcases N with _ | _ | N
    · simp
    · simpa using h1 0 (by omega)
    · rw [Finset.sum_range_succ, Finset.sum_range_succ]
      have := ih N (by omega) (fun j hj => h1 j (by omega)) (fun j hj => h2 j (by omega))
      have := h2 N (by omega)
      omega

/-- **D5 (the exact `k = 4` theorem).** -/
theorem k4Theorem_holds : k4Theorem := by
  refine ⟨canonWindows_four, windowEdgeSet_four, windowLang_four,
    fun n i hn h1 h2 => afsPassOffset_ban_one_one hn h1 h2, fun n i N hn hlen => ?_⟩
  have hmem : ∀ j, afsPassOffset n j = 1 ∨ afsPassOffset n j = 2 := fun j =>
    afsOffset_mem (afsPassSource_even hn j) (two_le_afsPassSource hn j)
  refine sum_ge_of_elevenFree _ N (fun j _ => by rcases hmem (i + j) with h | h <;> omega)
    (fun j hj => ?_)
  have hban : ¬ (afsPassOffset n (i + j) = 1 ∧ afsPassOffset n (i + j + 1) = 1) := fun ⟨h1, h2⟩ =>
    absurd (hlen (i + j + 1) (by omega) (by omega)) (not_le.2 (afsPassOffset_ban_one_one hn h1 h2))
  rw [show i + (j + 1) = i + j + 1 by omega]
  rcases hmem (i + j) with h | h <;> rcases hmem (i + j + 1) with h' | h' <;> simp_all

end Collatz.L607
