/-
Collatz/ModelsComputation/L1204_LiveLabelMaskAndBlockPairs/Proof.lean
-- proof of claim L1204.

Wiki claim: wiki/theory/models_computation/guarded_mod8/L1204_live_label_mask_and_block_pairs
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* The finite classification: the 64 copies, their windows and the
  hitting offsets are computed by kernel evaluation
  (`classification_proof`, `forcedHit_hit`); the first `i + 3` parities of
  `T`-iterates depend only on the residue modulo `2^(i+3)` (`iter_congr`),
  which transfers the hitting offset from the residue to every source
  (`forcedHitInE4_proof`).
* The mask: `E4` is forward closed on guarded values (`e4_forward`), so
  outside-to-outside steps keep the hypothesis, outside-to-inside steps end
  at zero, inside-to-inside steps are zero, and no guarded step leaves
  `E4` (`mask_proof`).
* The simulation: the numeral of a guarded `n` outside E4 is `L w R` with
  the dynamic copy determined by `n`; that copy is live because every
  forced-hit source is in E4 (`live_of_notE4`). One dynamic step of the live
  copy (`step_dyn`, lifting from the semantic residue `endState_bits`)
  followed by the A, B normalization of claim L1200 (`exists_normal`,
  lifted by `step_lift_AB`) reaches the numeral of `T n` (`sim_dstep`,
  `simulation_proof`).
* The block pairs: the affine parity maps are computed by the integer
  translation `gz` (`affine_eq`, `gz_append`); the swap numerator has the
  closed form `2^8 3^(5+a_H) (gamma_H - 5 3^a_H + 7 2^m_H)` with odd
  second factor (`swap_formula`, `swap_odd`, `padicValRat_swap`);
  expansion holds for large `L` since `2187/2048 > 1` (`expanding`);
  every X/Y concatenation is a concatenation of the atoms `0`, `10`, `110`
  because every block is, for each live window, and so avoids `111`
  (`Good`, `good_concat`); the window is an infix of both blocks
  (`blockPairs_proof`).
-/
import Collatz.ModelsComputation.L1204_LiveLabelMaskAndBlockPairs.Statement
import Collatz.ModelsComputation.L1200_GuardedMod8RewritingEquivalence.Proof

namespace Collatz.L1204

open Collatz.L1200 (Sym LSym Step labelWord labelRules ruleA ruleB ruleD t7 endState
  labelWord_append endState_append endState_rule mem_labelRules Digits Sh num bits bits_of_le
  bits_of_ge bits_double bits_double_succ digits_bits num_bits exists_normal binOnly_eq_bits
  one_le_num digits_append num_append)

/-! The finite classification -/

theorem classification_proof : classification := by
  unfold classification
  refine ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩

theorem source_lt : ∀ c : Copy, c.source < 2 ^ c.width := by
  unfold Copy.source Copy.width
  decide +kernel

theorem forcedHit_hit : ∀ c : Copy, forcedHit c →
    ∃ i < 5, i + 3 ≤ c.width ∧ collatzT^[i] c.source % 8 = 7 := by
  unfold forcedHit Copy.window Copy.source Copy.width
  decide +kernel

/-- The residue of an iterate modulo `2^j` depends only on the source
modulo `2^(i+j)`. -/
theorem collatzT_congr {j n n' : ℕ} (h : n % 2 ^ (j + 1) = n' % 2 ^ (j + 1)) :
    collatzT n % 2 ^ j = collatzT n' % 2 ^ j := by
  have h2 : n % 2 = n' % 2 := by
    have := congrArg (· % 2) h
    simpa [Nat.mod_mod_of_dvd _ (dvd_pow_self 2 (Nat.succ_ne_zero j))] using this
  have hm : 2 ^ (j + 1) = 2 ^ j * 2 := by ring
  rw [hm] at h
  unfold collatzT
  by_cases he : n % 2 = 0
  · have he' : n' % 2 = 0 := by omega
    simp only [he, he', ite_true]
    have e1 := Nat.mod_mul_left_div_self n 2 (2 ^ j)
    have e2 := Nat.mod_mul_left_div_self n' 2 (2 ^ j)
    rw [← e1, ← e2, h]
  · have he' : ¬ n' % 2 = 0 := by omega
    simp only [he, he', ite_false]
    have h3 : (3 * n + 1) % (2 ^ j * 2) = (3 * n' + 1) % (2 ^ j * 2) :=
      Nat.ModEq.add_right 1 (Nat.ModEq.mul_left 3 h)
    have e1 := Nat.mod_mul_left_div_self (3 * n + 1) 2 (2 ^ j)
    have e2 := Nat.mod_mul_left_div_self (3 * n' + 1) 2 (2 ^ j)
    rw [← e1, ← e2, h3]

theorem iter_congr : ∀ (i j n n' : ℕ), n % 2 ^ (i + j) = n' % 2 ^ (i + j) →
    collatzT^[i] n % 2 ^ j = collatzT^[i] n' % 2 ^ j
  | 0, j, n, n', h => by simpa using h
  | i + 1, j, n, n', h => by
    rw [Function.iterate_succ_apply, Function.iterate_succ_apply]
    refine iter_congr i j _ _ ?_
    refine collatzT_congr ?_
    rwa [show i + j + 1 = i + 1 + j by ring]

theorem forcedHitInE4_proof : forcedHitInE4 := by
  intro c hc n hn
  obtain ⟨i, hi, hiw, h7⟩ := forcedHit_hit c hc
  refine ⟨i, by omega, ?_⟩
  have hsrc : c.source % 2 ^ c.width = c.source := Nat.mod_eq_of_lt (source_lt c)
  have hdvd : 2 ^ (i + 3) ∣ 2 ^ c.width := pow_dvd_pow 2 hiw
  have hmod : n % 2 ^ (i + 3) = c.source % 2 ^ (i + 3) := by
    rw [← Nat.mod_mod_of_dvd n hdvd, hn, ← Nat.mod_mod_of_dvd c.source hdvd, hsrc]
  have := iter_congr i 3 n c.source hmod
  rw [show (2 : ℕ) ^ 3 = 8 by norm_num] at this
  rw [this, h7]


/-! The mask lemma -/

theorem e4_forward {n : ℕ} (hn : n % 8 ≠ 7) (h : n ∈ E4) : collatzT n ∈ E4 := by
  obtain ⟨i, hi, h7⟩ := h
  cases i with
  | zero => exact absurd h7 hn
  | succ i =>
    refine ⟨i, by omega, ?_⟩
    rwa [Function.iterate_succ_apply] at h7

theorem mask_proof : mask := by
  intro V hV hw
  refine ⟨6, fun n hn hg => ?_⟩
  by_cases h1 : n ∈ E4
  · have h2 := e4_forward hg.2 h1
    simp [Set.indicator, h1, h2]
  · by_cases h2 : collatzT n ∈ E4
    · simp [Set.indicator, h1, h2, hV n]
    · have hs : n ∉ ({1, 3, 5} : Set ℕ) := by
        simp only [Set.mem_insert_iff, Set.mem_singleton_iff]
        omega
      simpa [Set.indicator, h1, h2] using hw n hg hs h1 h2

/-! The simulation -/

theorem numeralBits_eq_bits (n : ℕ) : numeralBits n = bits n := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    by_cases h : n ≤ 1
    · rw [numeralBits, bits_of_le h]
      simp [h]
    · rw [numeralBits, bits_of_ge (by omega), ih (n / 2) (by omega)]
      simp [h]


theorem endState_bits (q : Fin 16) :
    ∀ m : ℕ, 1 ≤ m → endState q (Sym.L :: bits m) = Fin.ofNat 16 m := by
  intro m
  induction m using Nat.strong_induction_on with
  | _ m ih =>
    intro hm
    by_cases h1 : m ≤ 1
    · obtain rfl : m = 1 := by omega
      rw [bits_of_le le_rfl]
      simp [endState, Collatz.L1200.next, Fin.ext_iff]
    · obtain ⟨k, hk, rfl | rfl⟩ : ∃ k, 1 ≤ k ∧ (m = 2 * k ∨ m = 2 * k + 1) :=
        ⟨m / 2, by omega, by omega⟩
      · rw [bits_double hk, show Sym.L :: (bits k ++ [Sym.f]) = (Sym.L :: bits k) ++ [Sym.f]
          from rfl, endState_append, ih k (by omega) hk]
        simp [endState, Collatz.L1200.next, Fin.ext_iff, Fin.val_mul]
      · rw [bits_double_succ hk, show Sym.L :: (bits k ++ [Sym.t]) = (Sym.L :: bits k) ++ [Sym.t]
          from rfl, endState_append, ih k (by omega) hk]
        simp [endState, Collatz.L1200.next, Fin.ext_iff, Fin.val_mul, Fin.val_add]

theorem step_lift_AB {u v : List Sym} (q : Fin 16) (h : Step (ruleA ∪ ruleB) u v) :
    Step retained (labelWord q u) (labelWord q v) := by
  obtain ⟨l, r, p, s, hm, hu, hv⟩ := h
  have hm' : (l, r) ∈ t7 := by
    unfold t7
    exact Finset.mem_union_left _ hm
  refine ⟨labelWord (endState q p) l, labelWord (endState q p) r, labelWord q p,
    labelWord (endState (endState q p) l) s, ?_, ?_, ?_⟩
  · rcases Finset.mem_union.mp hm with h | h
    · exact Finset.mem_union_left _ (Finset.mem_union_left _
        (mem_labelRules.mpr ⟨l, r, _, h, rfl, rfl⟩))
    · exact Finset.mem_union_left _ (Finset.mem_union_right _
        (mem_labelRules.mpr ⟨l, r, _, h, rfl, rfl⟩))
  · subst hu
    simp [labelWord_append]
  · subst hv
    have := endState_rule (l, r) hm' (endState q p)
    simp only at this
    simp [labelWord_append, this]

theorem endState_copy : ∀ c : Copy, endState c.label c.rule.lhs = endState c.label c.rule.rhs := by
  unfold endState DRule.lhs DRule.rhs
  decide +kernel

theorem step_dyn (c : Copy) (hc : live c) (p s : List Sym) (q : Fin 16)
    (hq : endState q p = c.label) :
    Step retained (labelWord q (p ++ c.rule.lhs ++ s)) (labelWord q (p ++ c.rule.rhs ++ s)) := by
  refine ⟨c.labelled.1, c.labelled.2, labelWord q p, labelWord (endState c.label c.rule.lhs) s,
    ?_, ?_, ?_⟩
  · exact Finset.mem_union_right _
      (Finset.mem_image.mpr ⟨c, Finset.mem_filter.mpr ⟨Finset.mem_univ _, hc⟩, rfl⟩)
  · simp [Copy.labelled, labelWord_append, hq]
  · simp [Copy.labelled, labelWord_append, hq, endState_copy c]


theorem live_of_notE4 (c : Copy) {x : ℕ} (hx : x % 2 ^ c.width = c.source) (hn : x ∉ E4) :
    live c :=
  fun hf => hn (forcedHitInE4_proof c hf x hx)

/-- One dynamic step of a live copy followed by an A, B normalization. -/
theorem sim_dstep {x m : ℕ} (c : Copy) (hc : live c) (hm : 1 ≤ m) (hlab : c.label = Fin.ofNat 16 m)
    (l₀ r₀ : List Sym) (hl₀ : c.rule.lhs = l₀ ++ [Sym.R]) (hr₀ : c.rule.rhs = r₀ ++ [Sym.R])
    (hb : bits x = bits m ++ l₀) (hd : Digits (bits m ++ r₀))
    (hn : num (bits m ++ r₀) = collatzT x) :
    Relation.TransGen (Step retained) (labelWord 0 (Sh (bits x)))
      (labelWord 0 (Sh (bits (collatzT x)))) := by
  have hstep : Step retained (labelWord 0 (Sh (bits x))) (labelWord 0 (Sh (bits m ++ r₀))) := by
    have h := step_dyn c hc (Sym.L :: bits m) [] 0 (by rw [endState_bits 0 m hm, hlab])
    simpa [Sh, hb, hl₀, hr₀] using h
  obtain ⟨w', hbin, hr, hnum⟩ := exists_normal hd
  have hpos : 1 ≤ collatzT x := by
    have := one_le_num hd
    omega
  have hw' : w' = bits (collatzT x) := binOnly_eq_bits hbin (by rw [hnum, hn])
  subst hw'
  refine Relation.TransGen.head' hstep ?_
  exact hr.lift (labelWord 0) (fun a b h => step_lift_AB 0 h)

theorem simulation_proof : simulation := by
  intro n hg hs hn _
  obtain ⟨hpos, h7⟩ := hg
  have h135 : n ≠ 1 ∧ n ≠ 3 ∧ n ≠ 5 := by
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hs
    omega
  have hlc : ∀ k, labelledCanonical k = labelWord 0 (Sh (bits k)) := by
    intro k
    simp [labelledCanonical, Sh, numeralBits_eq_bits]
  rw [hlc, hlc]
  by_cases he : n % 2 = 0
  · -- an even value: the copy `f_q R`
    have hb : bits n = bits (n / 2) ++ [Sym.f] := by
      rw [bits_of_ge (by omega)]
      simp [he]
    have hc : collatzT n = n / 2 := Collatz.collatzT_of_even he
    refine sim_dstep (c := ⟨.fR, Fin.ofNat 16 (n / 2)⟩) ?_ (by omega) rfl [.f] [] rfl rfl hb
      (by simpa using digits_bits _) ?_
    · refine live_of_notE4 _ ?_ hn
      simp [Copy.source, Copy.width, Fin.ofNat]
      omega
    · rw [hc]
      simpa using num_bits (n := n / 2) (by omega)
  · obtain ⟨p, hp, hxe⟩ : ∃ p, 1 ≤ p ∧ (n = 8 * p + 1 ∨ n = 8 * p + 3 ∨ n = 8 * p + 5) :=
      ⟨n / 8, by omega, by omega⟩
    have hnum := num_bits hp
    have hd := digits_bits p
    rcases hxe with rfl | rfl | rfl
    · have hb : bits (8 * p + 1) = bits p ++ [Sym.f, Sym.f, Sym.t] := by
        rw [show 8 * p + 1 = 2 * (2 * (2 * p)) + 1 by ring, bits_double_succ (by omega),
          bits_double (by omega), bits_double (by omega)]
        simp
      refine sim_dstep (c := ⟨.fftR, Fin.ofNat 16 p⟩) ?_ hp rfl [.f, .f, .t] [.d0, .t, .f] rfl rfl
        hb (digits_append.mpr ⟨hd, by decide⟩) ?_
      · refine live_of_notE4 _ ?_ hn
        simp [Copy.source, Copy.width, Fin.ofNat]
        omega
      · rw [num_append, hnum, Collatz.collatzT_of_odd (by omega)]
        simp [Collatz.L1200.wt, Collatz.L1200.ev]
        omega
    · have hb : bits (8 * p + 3) = bits p ++ [Sym.f, Sym.t, Sym.t] := by
        rw [show 8 * p + 3 = 2 * (2 * (2 * p) + 1) + 1 by ring, bits_double_succ (by omega),
          bits_double_succ (by omega), bits_double (by omega)]
        simp
      refine sim_dstep (c := ⟨.fttR, Fin.ofNat 16 p⟩) ?_ hp rfl [.f, .t, .t] [.d1, .f, .t] rfl rfl
        hb (digits_append.mpr ⟨hd, by decide⟩) ?_
      · refine live_of_notE4 _ ?_ hn
        simp [Copy.source, Copy.width, Fin.ofNat]
        omega
      · rw [num_append, hnum, Collatz.collatzT_of_odd (by omega)]
        simp [Collatz.L1200.wt, Collatz.L1200.ev]
        omega
    · have hb : bits (8 * p + 5) = bits p ++ [Sym.t, Sym.f, Sym.t] := by
        rw [show 8 * p + 5 = 2 * (2 * (2 * p + 1)) + 1 by ring, bits_double_succ (by omega),
          bits_double (by omega), bits_double_succ (by omega)]
        simp
      refine sim_dstep (c := ⟨.tftR, Fin.ofNat 16 p⟩) ?_ hp rfl [.t, .f, .t] [.d2, .f, .f] rfl rfl
        hb (digits_append.mpr ⟨hd, by decide⟩) ?_
      · refine live_of_notE4 _ ?_ hn
        simp [Copy.source, Copy.width, Fin.ofNat]
        omega
      · rw [num_append, hnum, Collatz.collatzT_of_odd (by omega)]
        simp [Collatz.L1200.wt, Collatz.L1200.ev]
        omega


/-! The block pairs: the affine parity maps -/

/-- The integer translation of a parity word, by the recursion of
`affine`. -/
def gz : List Bool → ℤ
  | [] => 0
  | b :: z => 3 ^ z.count true * (if b then 1 else 0) + 2 * gz z

theorem affine_eq (z : List Bool) (x : ℚ) :
    affine z x = (3 ^ z.count true * x + gz z) / 2 ^ z.length := by
  induction z generalizing x with
  | nil => simp [affine, gz]
  | cons b z ih =>
    rw [affine, ih]
    cases b
    · simp [parityStep, gz, pow_succ]
      field_simp
    · simp [parityStep, gz, pow_succ]
      field_simp
      ring

theorem gamma_eq (z : List Bool) : gamma z = (gz z : ℚ) := by
  unfold gamma
  rw [affine_eq]
  simp
  field_simp

theorem gz_append (A B : List Bool) :
    gz (A ++ B) = 3 ^ B.count true * gz A + 2 ^ A.length * gz B := by
  induction A with
  | nil => simp [gz]
  | cons b A ih =>
    simp only [List.cons_append, gz, ih, List.count_append, List.length_cons]
    rw [pow_add, pow_succ]
    ring

theorem gz_blockU : gz blockU = 421 := by
  decide +kernel

theorem gz_blockW : gz blockW = 5069 := by
  decide +kernel

theorem count_blockU : blockU.count true = 5 := by decide +kernel
theorem count_blockW : blockW.count true = 7 := by decide +kernel
theorem length_blockU : blockU.length = 8 := by decide +kernel
theorem length_blockW : blockW.length = 11 := by decide +kernel

/-- The common tail `H = E W^L` of the blocks. -/
def blockH (w : List Bool) (L : ℕ) : List Bool :=
  blockE w ++ (List.replicate L blockW).flatten

theorem blockX_eq (w : List Bool) (L : ℕ) : blockX w L = blockU ++ blockH w L := by
  simp [blockX, blockH, List.append_assoc]

theorem blockY_eq (w : List Bool) (L : ℕ) : blockY w L = blockW ++ blockH w L := by
  simp [blockY, blockH, List.append_assoc]

theorem count_flat (L : ℕ) : ((List.replicate L blockW).flatten).count true = 7 * L := by
  induction L with
  | zero => simp
  | succ L ih => simp [List.replicate_succ, List.count_append, ih, count_blockW]; ring

theorem length_flat (L : ℕ) : ((List.replicate L blockW).flatten).length = 11 * L := by
  induction L with
  | zero => simp
  | succ L ih => simp [List.replicate_succ, ih, length_blockW]; ring

/-- The swap numerator, in closed form. -/
theorem swap_formula (w : List Bool) (L : ℕ) :
    gz (blockX w L ++ blockY w L) - gz (blockY w L ++ blockX w L) =
      2 ^ 8 * 3 ^ (5 + (blockH w L).count true) *
        (gz (blockH w L) - 5 * 3 ^ (blockH w L).count true + 7 * 2 ^ (blockH w L).length) := by
  rw [blockX_eq, blockY_eq]
  simp only [gz_append, gz_blockU, gz_blockW, List.count_append, List.length_append,
    count_blockU, count_blockW, length_blockU, length_blockW]
  ring

theorem gz_blockH_even (w : List Bool) (L : ℕ) : Even (gz (blockH w L)) := by
  simp [blockH, blockE, gz]

theorem length_blockH (w : List Bool) (L : ℕ) : 1 ≤ (blockH w L).length := by
  simp [blockH, blockE]

theorem swap_odd (w : List Bool) (L : ℕ) :
    Odd (3 ^ (5 + (blockH w L).count true) *
      (gz (blockH w L) - 5 * 3 ^ (blockH w L).count true + 7 * 2 ^ (blockH w L).length)) := by
  refine Odd.mul (Odd.pow (by decide)) ?_
  obtain ⟨g, hg⟩ := gz_blockH_even w L
  obtain ⟨k, hk⟩ : ∃ k, (blockH w L).length = k + 1 := ⟨(blockH w L).length - 1, by
    have := length_blockH w L
    omega⟩
  have h3 : Odd ((3 : ℤ) ^ (blockH w L).count true) := Odd.pow (by decide)
  obtain ⟨a, ha⟩ := h3
  refine ⟨g - 5 * a - 3 + 7 * 2 ^ k - 0, ?_⟩
  rw [hg, ha, hk]
  ring

theorem padicValRat_swap (w : List Bool) (L : ℕ) :
    padicValRat 2 (gamma (blockX w L ++ blockY w L) - gamma (blockY w L ++ blockX w L)) = 8 := by
  rw [gamma_eq, gamma_eq]
  have h := congrArg (fun z : ℤ => (z : ℚ)) (swap_formula w L)
  simp only [Int.cast_sub] at h
  rw [h]
  obtain ⟨c, hc⟩ : ∃ c : ℤ, c = 3 ^ (5 + (blockH w L).count true) *
      (gz (blockH w L) - 5 * 3 ^ (blockH w L).count true + 7 * 2 ^ (blockH w L).length) :=
    ⟨_, rfl⟩
  have hodd : Odd c := hc ▸ swap_odd w L
  have hc0 : (c : ℚ) ≠ 0 := by
    have : c ≠ 0 := by rintro rfl; exact absurd hodd (by decide)
    exact_mod_cast this
  have hq : ((2 ^ 8 * 3 ^ (5 + (blockH w L).count true) *
      (gz (blockH w L) - 5 * 3 ^ (blockH w L).count true + 7 * 2 ^ (blockH w L).length) : ℤ) : ℚ)
      = 2 ^ 8 * (c : ℚ) := by
    rw [hc]
    push_cast
    ring
  have h2 : padicValRat 2 (2 : ℚ) = 1 := by
    exact_mod_cast padicValRat.self (p := 2) (by norm_num)
  rw [hq, padicValRat.mul (by norm_num) hc0, padicValRat.pow (q := (2 : ℚ)), h2,
    padicValRat.of_int]
  have : ¬ (2 : ℤ) ∣ c := by
    rcases hodd with ⟨k, hk⟩
    omega
  simp [padicValInt.eq_zero_of_not_dvd this]


/-! The block pairs: expansion -/

theorem eventually_lt_pow (K : ℕ) : ∃ L₀ : ℕ, ∀ L ≥ L₀, K * 2048 ^ L < 2187 ^ L := by
  have hr : (1 : ℝ) < 2187 / 2048 := by norm_num
  obtain ⟨L₀, hL₀⟩ := Filter.eventually_atTop.mp
    ((tendsto_pow_atTop_atTop_of_one_lt hr).eventually_gt_atTop (K : ℝ))
  refine ⟨L₀, fun L hL => ?_⟩
  have h := hL₀ L hL
  have h2 : (K : ℝ) * 2048 ^ L < 2187 ^ L := by
    rw [div_pow, lt_div_iff₀ (by positivity)] at h
    exact h
  exact_mod_cast h2

theorem multiplier_gt (K1 K2 L : ℕ) (hK : 2 ^ K1 * 2048 ^ L < 2187 ^ L) :
    1 < (3 : ℚ) ^ (K2 + 7 * L) / 2 ^ (K1 + 11 * L) := by
  rw [one_lt_div (by positivity)]
  have h1 : (2 : ℕ) ^ (K1 + 11 * L) < 3 ^ (K2 + 7 * L) := by
    calc (2 : ℕ) ^ (K1 + 11 * L) = 2 ^ K1 * 2048 ^ L := by
          rw [pow_add, pow_mul]; norm_num
      _ < 2187 ^ L := hK
      _ = 3 ^ (7 * L) := by rw [pow_mul]; norm_num
      _ ≤ 3 ^ (K2 + 7 * L) := Nat.pow_le_pow_right (by norm_num) (by omega)
  exact_mod_cast h1

theorem count_blockX (w : List Bool) (L : ℕ) :
    (blockX w L).count true = 5 + w.count true + 7 * L := by
  simp [blockX, blockE, count_blockU, count_flat, List.count_append]
  omega

theorem length_blockX (w : List Bool) (L : ℕ) :
    (blockX w L).length = 8 + (w.length + 4) + 11 * L := by
  simp only [blockX, blockE, List.length_append, length_blockU, length_flat, List.length_cons,
    List.length_nil]
  omega

theorem count_blockY (w : List Bool) (L : ℕ) :
    (blockY w L).count true = 7 + w.count true + 7 * L := by
  simp [blockY, blockE, count_blockW, count_flat, List.count_append]
  omega

theorem length_blockY (w : List Bool) (L : ℕ) :
    (blockY w L).length = 11 + (w.length + 4) + 11 * L := by
  simp only [blockY, blockE, List.length_append, length_blockW, length_flat, List.length_cons,
    List.length_nil]
  omega

theorem expanding (w : List Bool) : ∃ L₀ : ℕ, 1 ≤ L₀ ∧ ∀ L ≥ L₀,
    1 < multiplier (blockX w L) ∧ 1 < multiplier (blockY w L) := by
  obtain ⟨L₀, hL₀⟩ := eventually_lt_pow (2 ^ (11 + (w.length + 4)))
  refine ⟨max L₀ 1, le_max_right _ _, fun L hL => ?_⟩
  have hK := hL₀ L (le_trans (le_max_left _ _) hL)
  constructor
  · unfold multiplier
    rw [count_blockX, length_blockX]
    refine multiplier_gt _ _ L (lt_of_le_of_lt ?_ hK)
    exact Nat.mul_le_mul_right _ (Nat.pow_le_pow_right (by norm_num) (by omega))
  · unfold multiplier
    rw [count_blockY, length_blockY]
    exact multiplier_gt _ _ L hK


/-! The block pairs: words without `111` -/

/-- Words that are concatenations of the atoms `0`, `10`, `110`. -/
inductive Good : List Bool → Prop
  | nil : Good []
  | f {z : List Bool} : Good z → Good (false :: z)
  | tf {z : List Bool} : Good z → Good (true :: false :: z)
  | ttf {z : List Bool} : Good z → Good (true :: true :: false :: z)

/-- A checker for `Good`. -/
def good : List Bool → Bool
  | [] => true
  | false :: z => good z
  | true :: false :: z => good z
  | true :: true :: false :: z => good z
  | _ => false

theorem good_sound : ∀ z : List Bool, good z = true → Good z
  | [], _ => Good.nil
  | false :: z, h => Good.f (good_sound z (by simpa [good] using h))
  | true :: false :: z, h => Good.tf (good_sound z (by simpa [good] using h))
  | true :: true :: false :: z, h => Good.ttf (good_sound z (by simpa [good] using h))
  | true :: [], h => by simp [good] at h
  | true :: true :: [], h => by simp [good] at h
  | true :: true :: true :: z, h => by simp [good] at h

theorem Good.append {a b : List Bool} (ha : Good a) (hb : Good b) : Good (a ++ b) := by
  induction ha with
  | nil => simpa using hb
  | f _ ih => exact Good.f ih
  | tf _ ih => exact Good.tf ih
  | ttf _ ih => exact Good.ttf ih

theorem not_infix_cons {a : Bool} {z : List Bool} (hp : ¬ [true, true, true] <+: a :: z)
    (hz : ¬ [true, true, true] <:+: z) : ¬ [true, true, true] <:+: a :: z := by
  rw [List.infix_cons_iff]
  tauto

theorem Good.not_infix {z : List Bool} (h : Good z) : ¬ [true, true, true] <:+: z := by
  induction h with
  | nil => simp
  | f _ ih => exact not_infix_cons (by simp [List.cons_prefix_cons]) ih
  | tf _ ih =>
    exact not_infix_cons (by simp [List.cons_prefix_cons])
      (not_infix_cons (by simp [List.cons_prefix_cons]) ih)
  | ttf _ ih =>
    exact not_infix_cons (by simp [List.cons_prefix_cons])
      (not_infix_cons (by simp [List.cons_prefix_cons])
        (not_infix_cons (by simp [List.cons_prefix_cons]) ih))


theorem good_blockU : Good blockU := good_sound _ (by decide +kernel)

theorem good_blockW : Good blockW := good_sound _ (by decide +kernel)

theorem good_flat (L : ℕ) : Good (List.replicate L blockW).flatten := by
  induction L with
  | zero => exact Good.nil
  | succ L ih => simpa [List.replicate_succ] using good_blockW.append ih

theorem good_blockE : ∀ c : Copy, live c → good (blockE c.window) = true := by
  unfold blockE Copy.window Copy.source Copy.width
  decide +kernel

theorem good_blockX {c : Copy} (hc : live c) (L : ℕ) : Good (blockX c.window L) :=
  (good_blockU.append (good_sound _ (good_blockE c hc))).append (good_flat L)

theorem good_blockY {c : Copy} (hc : live c) (L : ℕ) : Good (blockY c.window L) :=
  (good_blockW.append (good_sound _ (good_blockE c hc))).append (good_flat L)

theorem good_concat {c : Copy} (hc : live c) (L : ℕ) (bs : List Bool) :
    Good (bs.map fun b => if b then blockX c.window L else blockY c.window L).flatten := by
  induction bs with
  | nil => exact Good.nil
  | cons b bs ih =>
    simp only [List.map_cons, List.flatten_cons]
    cases b
    · exact (good_blockY hc L).append ih
    · exact (good_blockX hc L).append ih

theorem infix_blockX (w : List Bool) (L : ℕ) : w <:+: blockX w L :=
  ⟨blockU ++ [false, false], [false, false] ++ (List.replicate L blockW).flatten, by
    simp [blockX, blockE]⟩

theorem infix_blockY (w : List Bool) (L : ℕ) : w <:+: blockY w L :=
  ⟨blockW ++ [false, false], [false, false] ++ (List.replicate L blockW).flatten, by
    simp [blockY, blockE]⟩

theorem blockPairs_proof : blockPairs := by
  intro c hc
  obtain ⟨L₀, hL₀, h⟩ := expanding c.window
  refine ⟨L₀, hL₀, fun L hL => ?_⟩
  obtain ⟨h1, h2⟩ := h L hL
  exact ⟨h1, h2, fun bs => (good_concat hc L bs).not_infix, infix_blockX _ _, infix_blockY _ _,
    padicValRat_swap _ _⟩

/-- The statement of claim L1204. -/
theorem claim : statement :=
  ⟨classification_proof, forcedHitInE4_proof, simulation_proof, mask_proof, blockPairs_proof⟩

end Collatz.L1204
