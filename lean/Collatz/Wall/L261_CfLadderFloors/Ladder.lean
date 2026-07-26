/-
Collatz/Wall/L261_CfLadderFloors/Ladder.lean -- the mathematical
theorems of claim L261: Theorem B (the profile-uniform floor at
w0^R with tightness-iff, and the B(i) core-formula displays),
Theorem A (the chained defect floor, rotation-uniform, with the
c_max display and the window-values form), Lemma QC (the
quasi-cycle value cap and the anchored-floor replay -- consuming
the OL2 product identity, proved below inside `Collatz.L261`,
single consumer),
the CF ladder of log2(3) (recurrence, alternation, D values,
enclosure), rungs 0 and 1, and the sign-asymmetry data. The
kernel-decided word certificates live in
`MechWord.lean`/`Cells.lean`.
-/
import Collatz.Wall.L260_ScheduleRigidity.Proof
import Collatz.Wall.L261_CfLadderFloors.Defs
import Collatz.Wall.L261_CfLadderFloors.Literals
import Mathlib.Analysis.SpecialFunctions.Log.Base

set_option maxRecDepth 200000
set_option exponentiation.threshold 30000
set_option maxHeartbeats 4000000

namespace Collatz

/-! ## Theorem B(ii): the profile-uniform floor at `w0^R` -/

/-- One full period prepends to the periodic prefix. -/
theorem infPrefix_add_period (w : List Bool) (n : ℕ) :
    infPrefix w (w.length + n) = w ++ infPrefix w n := by
  rcases eq_or_ne w [] with rfl | hw
  · simp
  · apply List.ext_getElem
    · simp [infPrefix_length]
    · intro i h1 h2
      have hp : 0 < w.length := List.length_pos_iff_ne_nil.mpr hw
      have hi : i < w.length + n := by simpa using h1
      have hL : (infPrefix w (w.length + n)).getD i false =
          w.getD (i % w.length) false := infPrefix_getD hi
      rw [List.getD_eq_getElem _ _ h1] at hL
      rw [hL]
      rcases Nat.lt_or_ge i w.length with hlt | hge
      · rw [List.getElem_append_left hlt,
          ← List.getD_eq_getElem w _ hlt, Nat.mod_eq_of_lt hlt]
      · have hi' : i - w.length < (infPrefix w n).length := by
          rw [infPrefix_length]; omega
        rw [List.getElem_append_right hge,
          ← List.getD_eq_getElem _ _ hi', infPrefix_getD (by omega),
          Nat.mod_eq_sub_mod hge]

/-- The length-`pR` periodic prefix is the `R`-fold repeat. -/
theorem infPrefix_mul_period (w : List Bool) (R : ℕ) :
    infPrefix w (w.length * R) = (List.replicate R w).flatten := by
  induction R with
  | zero => simp [infPrefix]
  | succ R ih =>
      rw [List.replicate_succ, List.flatten_cons, ← ih,
        Nat.mul_succ, Nat.add_comm (w.length * R) w.length]
      exact infPrefix_add_period w (w.length * R)

/-- Realizing `w0^R` literally is agreement with `w0^∞` to `pR`. -/
theorem realizes_replicate_iff (w : List Bool) (R : ℕ) (x : ℤ) :
    RealizesWord 3 1 x ((List.replicate R w).flatten) ↔
      AgreesTo 3 1 x w (w.length * R) := by
  rw [agreesTo_iff_realizes, infPrefix_mul_period]

/-- **Theorem B(ii)** (row display): every integer `x ≥ 1` whose
`T`-orbit realizes `w0^R` (ANY supercritical profile, any `R ≥ 1`;
stated for all `R`) satisfies `D x + c_w ≥ 2^(pR)` with the
SINGLE-period constants `D = 3^k - 2^p`, `c_w = wordC 3 w0`. -/
theorem uniform_floor_repeat {w0 : List Bool} (hw : w0 ≠ [])
    (hsup : (2 : ℤ) ^ w0.length < 3 ^ wordK w0) {x : ℤ} (hx : 1 ≤ x)
    (R : ℕ) (h : RealizesWord 3 1 x ((List.replicate R w0).flatten)) :
    (2 : ℤ) ^ (w0.length * R) ≤
      (3 ^ wordK w0 - 2 ^ w0.length) * x + wordC 3 w0 :=
  defect_floor ⟨1, by norm_num⟩ (by norm_num) hw hsup hx
    ((realizes_replicate_iff w0 R x).mp h)

/-- The class characterization, CONVERSE direction: an integer in the
residue class `D x + c_w ≡ 0 mod 2^l` agrees with `w0^∞` to `l`
(completing `companion_congruence` to an exact class description). -/
theorem agree_class_of_congruence {w0 : List Bool} (hw : w0 ≠ [])
    {l : ℕ} {x : ℤ}
    (h : (2 : ℤ) ^ l ∣ (3 ^ wordK w0 - 2 ^ w0.length) * x + wordC 3 w0) :
    AgreesTo 3 1 x w0 l := by
  have hq : Odd (3 : ℤ) := ⟨1, by norm_num⟩
  have hc : Odd (1 : ℤ) := ⟨0, by norm_num⟩
  obtain ⟨y, hy⟩ := exists_realizer hq hc (infPrefix w0 l)
  have hyc := companion_congruence hq hc l w0 hw y hy
  have hy' : (2 : ℤ) ^ l ∣
      (3 ^ wordK w0 - 2 ^ w0.length) * y + wordC 3 w0 := by
    have he : (3 ^ wordK w0 - 2 ^ w0.length) * y + wordC 3 w0 =
        -(wordD 3 w0 * y - 1 * wordC 3 w0) := by
      unfold wordD; ring
    rw [he]
    exact dvd_neg.mpr hyc
  have hsub : (2 : ℤ) ^ l ∣ (3 ^ wordK w0 - 2 ^ w0.length) * (x - y) := by
    have he : (3 ^ wordK w0 - 2 ^ w0.length) * (x - y) =
        ((3 ^ wordK w0 - 2 ^ w0.length) * x + wordC 3 w0) -
          ((3 ^ wordK w0 - 2 ^ w0.length) * y + wordC 3 w0) := by ring
    rw [he]
    exact dvd_sub h hy'
  have hDodd : Odd (3 ^ wordK w0 - 2 ^ w0.length : ℤ) := by
    have ho := wordD_odd (q := 3) ⟨1, by norm_num⟩ (w := w0) hw
    have hneg : (3 ^ wordK w0 - 2 ^ w0.length : ℤ) = -(wordD 3 w0) := by
      unfold wordD; ring
    rw [hneg]
    exact ho.neg
  have hxy : (2 : ℤ) ^ l ∣ x - y := odd_dvd_transfer hDodd l hsub
  obtain ⟨t, ht⟩ := hxy
  have hx : x = y + 2 ^ l * t := by omega
  rw [agreesTo_iff_realizes, hx]
  have hr := realizes_add_two_pow hq hc (infPrefix w0 l) y t hy
  rwa [infPrefix_length] at hr

/-- **Theorem B tightness**: the floor at `w0^R` is attained by a
positive-integer realizer iff `(2^(pR) - c_w)/D` is a POSITIVE
integer (positive integrality: divisibility alone is not enough). -/
theorem uniform_floor_tight_iff {w0 : List Bool} (hw : w0 ≠ [])
    (hsup : (2 : ℤ) ^ w0.length < 3 ^ wordK w0) (R : ℕ) :
    (∃ x : ℤ, 1 ≤ x ∧
        RealizesWord 3 1 x ((List.replicate R w0).flatten) ∧
        (3 ^ wordK w0 - 2 ^ w0.length) * x + wordC 3 w0 =
          2 ^ (w0.length * R)) ↔
      ((3 ^ wordK w0 - 2 ^ w0.length : ℤ) ∣
          2 ^ (w0.length * R) - wordC 3 w0 ∧
        (3 ^ wordK w0 - 2 ^ w0.length : ℤ) ≤
          2 ^ (w0.length * R) - wordC 3 w0) := by
  have hD1 : (1 : ℤ) ≤ 3 ^ wordK w0 - 2 ^ w0.length := by omega
  constructor
  · rintro ⟨x, hx1, -, heq⟩
    refine ⟨⟨x, by omega⟩, ?_⟩
    have hm : (3 ^ wordK w0 - 2 ^ w0.length : ℤ) * 1 ≤
        (3 ^ wordK w0 - 2 ^ w0.length) * x :=
      mul_le_mul_of_nonneg_left hx1 (by omega)
    omega
  · rintro ⟨⟨t, ht⟩, hle⟩
    have ht1 : 1 ≤ t := by
      by_contra hcon
      have ht0 : t ≤ 0 := by omega
      have hm : (3 ^ wordK w0 - 2 ^ w0.length : ℤ) * t ≤
          (3 ^ wordK w0 - 2 ^ w0.length) * 0 :=
        mul_le_mul_of_nonneg_left ht0 (by omega)
      omega
    refine ⟨t, ht1, ?_, by omega⟩
    rw [realizes_replicate_iff]
    exact agree_class_of_congruence hw ⟨1, by omega⟩

/-! ## Theorem B(i): the core formula display -/

/-- B(i) display: the periodic core is `-c_w / D`, `D = 3^k - 2^p`. -/
theorem xwQ_display (w : List Bool) :
    xwQ 3 1 w =
      -((wordC 3 w : ℚ) / ((3 ^ wordK w - 2 ^ w.length : ℤ) : ℚ)) := by
  unfold xwQ wordD
  push_cast
  rw [one_mul, show ((2 : ℚ) ^ w.length - 3 ^ wordK w) =
    -((3 : ℚ) ^ wordK w - 2 ^ w.length) by ring, div_neg]

/-- B(i): the core's reduced denominator divides `wordD` (hence `D`;
"negative rational with odd denominator dividing `D`"). -/
theorem xwQ_den_dvd (w : List Bool) :
    ((xwQ 3 1 w).den : ℤ) ∣ 3 ^ wordK w - 2 ^ w.length := by
  have h1 : ((xwQ 3 1 w).den : ℤ) ∣ wordD 3 w := by
    unfold xwQ
    rw [show ((1 : ℤ) : ℚ) * (wordC 3 w : ℚ) = ((wordC 3 w : ℤ) : ℚ) by
      push_cast; ring, ← Rat.divInt_eq_div]
    exact Rat.den_dvd _ _
  have he : (3 ^ wordK w - 2 ^ w.length : ℤ) = -(wordD 3 w) := by
    unfold wordD; ring
  rw [he]
  exact dvd_neg.mpr h1

/-- B(i): the core's reduced denominator is odd. -/
theorem xwQ_den_odd {w : List Bool} (hw : w ≠ []) :
    Odd ((xwQ 3 1 w).den : ℤ) := by
  have h1 := xwQ_den_dvd w
  have hDodd : Odd (3 ^ wordK w - 2 ^ w.length : ℤ) := by
    have ho := wordD_odd (q := 3) ⟨1, by norm_num⟩ (w := w) hw
    have he : (3 ^ wordK w - 2 ^ w.length : ℤ) = -(wordD 3 w) := by
      unfold wordD; ring
    rw [he]
    exact ho.neg
  rcases Int.even_or_odd ((xwQ 3 1 w).den : ℤ) with he | ho
  · exfalso
    obtain ⟨k, hk⟩ := he
    obtain ⟨r, hr⟩ := h1
    have h2 : (2 : ℤ) ∣ 3 ^ wordK w - 2 ^ w.length :=
      ⟨k * r, by rw [hr, hk]; ring⟩
    obtain ⟨t, ht⟩ := h2
    obtain ⟨m, hm⟩ := hDodd
    omega
  · exact ho

/-! ## Theorem A: the chained defect floor -/

/-- Rotation preserves the ones count. -/
theorem wordK_rotate (w : List Bool) (r : ℕ) :
    wordK (w.rotate r) = wordK w :=
  (List.rotate_perm w r).count_eq true

/-- Rotated `getD` at a reduced index. -/
theorem getD_rotate_mod {w : List Bool} (hw : w ≠ []) (r i : ℕ) :
    (w.rotate r).getD (i % w.length) false =
      w.getD ((i + r) % w.length) false := by
  have hp : 0 < w.length := List.length_pos_iff_ne_nil.mpr hw
  have h1 : i % w.length < (w.rotate r).length := by
    rw [List.length_rotate]; exact Nat.mod_lt _ hp
  have h2 : (i + r) % w.length < w.length := Nat.mod_lt _ hp
  rw [List.getD_eq_getElem _ _ h1, List.getElem_rotate,
    List.getD_eq_getElem _ _ h2]
  congr 1
  conv_lhs => rw [Nat.add_mod]
  conv_rhs => rw [Nat.add_mod]
  rw [Nat.mod_eq_of_lt (Nat.mod_lt i hp)]


/-- The defect count of a window is at most its length. -/
theorem defectCard_le (w0 : List Bool) (ph : ℕ) (x : ℤ) (L : ℕ) :
    defectCard w0 ph x L ≤ L := by
  calc ((Finset.range L).filter (DefectAt w0 ph x)).card
      ≤ (Finset.range L).card := Finset.card_filter_le _ _
    _ = L := Finset.card_range L

/-- Defects shift along the orbit. -/
theorem defectAt_shift (w0 : List Bool) (ph : ℕ) (x : ℤ) (m i : ℕ) :
    DefectAt w0 (ph + m) ((TInt 3 1)^[m] x) i ↔
      DefectAt w0 ph x (i + m) := by
  unfold DefectAt
  rw [← Function.iterate_add_apply,
    show i + (ph + m) = i + m + ph by omega]

/-- A defect-free stretch is agreement with the rotated profile. -/
theorem agreesTo_rotate_of_noDefect {w0 : List Bool} (hw : w0 ≠ [])
    {ph : ℕ} {x : ℤ} {j : ℕ} (h : ∀ i < j, ¬ DefectAt w0 ph x i) :
    AgreesTo 3 1 x (w0.rotate (ph % w0.length)) j := by
  intro i hi
  have hd := h i hi
  unfold DefectAt at hd
  rw [not_not] at hd
  have hlen : (w0.rotate (ph % w0.length)).length = w0.length :=
    List.length_rotate _ _
  rw [hlen, getD_rotate_mod hw]
  have hmod : (i + ph % w0.length) % w0.length =
      (i + ph) % w0.length := by
    conv_lhs => rw [Nat.add_mod, Nat.mod_mod_of_dvd _ dvd_rfl]
    conv_rhs => rw [Nat.add_mod]
  rw [hmod]
  exact hd

/-- One-step peel of the defect count (at position 0). -/
theorem filter_range_succ_shift (w0 : List Bool) (ph : ℕ) (x : ℤ)
    (m : ℕ) :
    ((Finset.range (m + 1)).filter (DefectAt w0 ph x)).card =
      ((Finset.range m).filter
        (DefectAt w0 (ph + 1) (TInt 3 1 x))).card +
        (if DefectAt w0 ph x 0 then 1 else 0) := by
  rw [Finset.card_filter, Finset.card_filter, Finset.sum_range_succ']
  congr 1
  apply Finset.sum_congr rfl
  intro i _
  have hsh := defectAt_shift w0 ph x 1 i
  rw [Function.iterate_one] at hsh
  by_cases h : DefectAt w0 ph x (i + 1)
  · rw [if_pos h, if_pos (hsh.mpr h)]
  · rw [if_neg h, if_neg (fun hc => h (hsh.mp hc))]

/-- Split the defect count at `m ≤ L`. -/
theorem defectCard_split (w0 : List Bool) :
    ∀ (m ph : ℕ) (x : ℤ) (L : ℕ), m ≤ L →
      defectCard w0 ph x L =
        ((Finset.range m).filter (DefectAt w0 ph x)).card +
          defectCard w0 (ph + m) ((TInt 3 1)^[m] x) (L - m)
  | 0, ph, x, L, _ => by
      simp [defectCard]
  | m + 1, ph, x, L, hm => by
      have hL : L = (L - 1) + 1 := by omega
      rw [hL]
      unfold defectCard
      rw [filter_range_succ_shift w0 ph x (L - 1),
        filter_range_succ_shift w0 ph x m]
      have IH := defectCard_split w0 m (ph + 1) (TInt 3 1 x) (L - 1)
        (by omega)
      unfold defectCard at IH
      rw [IH,
        show ph + 1 + m = ph + (m + 1) by omega,
        show (TInt 3 1)^[m] (TInt 3 1 x) = (TInt 3 1)^[m + 1] x by
          rw [← Function.iterate_succ_apply],
        show L - 1 - m = (L - 1) + 1 - (m + 1) by omega]
      omega

/-- **Theorem A** (CHAINED DEFECT FLOOR, abstract rotation-uniform
constant): compare the orbit word of `x ≥ 1` over `[0, L)` with the
periodic extension of a supercritical profile `w0` at ANY phase `ph`;
let `d` be the defect count and suppose every defect-free maximal
run's START value is `≤ X` (with `X ≥ 1`, `C` any rotation-uniform
bound on the rotated affine constants).  Then
`2^(L-d) ≤ (D X + C)^(d+1)`. -/
theorem chained_defect_floor {w0 : List Bool} (hw : w0 ≠ [])
    (hsup : (2 : ℤ) ^ w0.length < 3 ^ wordK w0) {C : ℤ}
    (hC : ∀ r : ℕ, wordC 3 (w0.rotate r) ≤ C) {X : ℤ} (hX : 1 ≤ X) :
    ∀ (L : ℕ) (ph : ℕ) (x : ℤ), 1 ≤ x →
      (∀ i < L, ¬ DefectAt w0 ph x i →
        (i = 0 ∨ DefectAt w0 ph x (i - 1)) → (TInt 3 1)^[i] x ≤ X) →
      (2 : ℤ) ^ (L - defectCard w0 ph x L) ≤
        ((3 ^ wordK w0 - 2 ^ w0.length) * X + C) ^
          (defectCard w0 ph x L + 1) := by
  have hq : Odd (3 : ℤ) := ⟨1, by norm_num⟩
  have hC0 : 0 ≤ C := by
    have h0 := hC 0
    rw [List.rotate_zero] at h0
    have := wordC_nonneg (q := 3) (by norm_num) w0
    omega
  have hD1 : (1 : ℤ) ≤ 3 ^ wordK w0 - 2 ^ w0.length := by omega
  have hB1 : (1 : ℤ) ≤ (3 ^ wordK w0 - 2 ^ w0.length) * X + C := by
    have hm : (3 ^ wordK w0 - 2 ^ w0.length : ℤ) * 1 ≤
        (3 ^ wordK w0 - 2 ^ w0.length) * X :=
      mul_le_mul_of_nonneg_left hX (by omega)
    omega
  -- the run floor: a defect-free stretch of length `j` from value `y ≤ X`
  have hrun : ∀ (j ph' : ℕ) (y : ℤ), 1 ≤ y → y ≤ X →
      (∀ i < j, ¬ DefectAt w0 ph' y i) →
      (2 : ℤ) ^ j ≤ (3 ^ wordK w0 - 2 ^ w0.length) * X + C := by
    intro j ph' y hy1 hyX hnd
    have hagree := agreesTo_rotate_of_noDefect hw hnd
    have hwrot : w0.rotate (ph' % w0.length) ≠ [] := by
      intro hcon
      apply hw
      have := congrArg List.length hcon
      rw [List.length_rotate] at this
      exact List.length_eq_zero_iff.mp this
    have hsuprot : (2 : ℤ) ^ (w0.rotate (ph' % w0.length)).length <
        3 ^ wordK (w0.rotate (ph' % w0.length)) := by
      rw [List.length_rotate, wordK_rotate]
      exact hsup
    have hfl := defect_floor hq (by norm_num) hwrot hsuprot hy1 hagree
    rw [List.length_rotate, wordK_rotate] at hfl
    calc (2 : ℤ) ^ j
        ≤ (3 ^ wordK w0 - 2 ^ w0.length) * y +
            wordC 3 (w0.rotate (ph' % w0.length)) := hfl
      _ ≤ (3 ^ wordK w0 - 2 ^ w0.length) * X + C := by
          have h1 : (3 ^ wordK w0 - 2 ^ w0.length : ℤ) * y ≤
              (3 ^ wordK w0 - 2 ^ w0.length) * X :=
            mul_le_mul_of_nonneg_left hyX (by omega)
          have h2 := hC (ph' % w0.length)
          omega
  -- strong induction on the window length
  intro L
  induction L using Nat.strong_induction_on with
  | _ L IH =>
    intro ph x hx1 hstart
    set d := defectCard w0 ph x L with hd
    rcases Nat.eq_zero_or_pos d with hd0 | hdpos
    · -- no defects: the whole window is one run
      rw [hd0]
      rcases Nat.eq_zero_or_pos L with hL0 | hLpos
      · rw [hL0]
        simpa using hB1
      · have hnd : ∀ i < L, ¬ DefectAt w0 ph x i := by
          intro i hi hdef
          have hmem : i ∈ (Finset.range L).filter (DefectAt w0 ph x) := by
            rw [Finset.mem_filter, Finset.mem_range]
            exact ⟨hi, hdef⟩
          have : 0 < d := by
            rw [hd]
            unfold defectCard
            exact Finset.card_pos.mpr ⟨i, hmem⟩
          omega
        have hxX : x ≤ X := by
          have := hstart 0 hLpos (hnd 0 hLpos) (Or.inl rfl)
          simpa using this
        have := hrun L ph x hx1 hxX hnd
        calc (2 : ℤ) ^ (L - 0) = 2 ^ L := by rw [Nat.sub_zero]
          _ ≤ (3 ^ wordK w0 - 2 ^ w0.length) * X + C := this
          _ = ((3 ^ wordK w0 - 2 ^ w0.length) * X + C) ^ (0 + 1) := by
              ring
    · -- at least one defect: peel at the first one
      have hSne : ((Finset.range L).filter (DefectAt w0 ph x)).Nonempty := by
        rw [← Finset.card_pos]
        exact hdpos
      set j := ((Finset.range L).filter (DefectAt w0 ph x)).min' hSne with hjdef
      have hjmem := Finset.min'_mem _ hSne
      rw [Finset.mem_filter, Finset.mem_range] at hjmem
      obtain ⟨hjL, hjdefect⟩ := hjmem
      have hjmin : ∀ i < j, ¬ DefectAt w0 ph x i := by
        intro i hij hdef
        have hmem : i ∈ (Finset.range L).filter (DefectAt w0 ph x) := by
          rw [Finset.mem_filter, Finset.mem_range]
          exact ⟨by omega, hdef⟩
        have := Finset.min'_le _ _ hmem
        omega
      -- the initial run costs 2^j ≤ B
      have hstep : (2 : ℤ) ^ j ≤
          (3 ^ wordK w0 - 2 ^ w0.length) * X + C := by
        rcases Nat.eq_zero_or_pos j with hj0 | hjpos
        · rw [hj0]
          simpa using hB1
        · have hxX : x ≤ X := by
            have := hstart 0 (by omega) (hjmin 0 hjpos) (Or.inl rfl)
            simpa using this
          exact hrun j ph x hx1 hxX hjmin
      -- defect count in the head [0, j+1) is exactly 1
      have hhead : ((Finset.range (j + 1)).filter (DefectAt w0 ph x)).card
          = 1 := by
        rw [show (Finset.range (j + 1)).filter (DefectAt w0 ph x) = {j}
          from ?_]
        · exact Finset.card_singleton j
        · ext i
          simp only [Finset.mem_filter, Finset.mem_range,
            Finset.mem_singleton]
          constructor
          · rintro ⟨hi, hdef⟩
            by_contra hne
            exact hjmin i (by omega) hdef
          · rintro rfl
            exact ⟨by omega, hjdefect⟩
      -- split at m = j + 1
      have hsplit := defectCard_split w0 (j + 1) ph x L (by omega)
      rw [hhead] at hsplit
      set x' := (TInt 3 1)^[j + 1] x with hx'def
      set d' := defectCard w0 (ph + (j + 1)) x' (L - (j + 1)) with hd'def
      have hdd : d = 1 + d' := by rw [hd, hsplit]
      have hd'le := defectCard_le w0 (ph + (j + 1)) x' (L - (j + 1))
      -- tail hypotheses
      have hx'1 : 1 ≤ x' :=
        TInt_iterate_pos hq (by norm_num) (Or.inl rfl) hx1 (j + 1)
      have hstart' : ∀ i < L - (j + 1),
          ¬ DefectAt w0 (ph + (j + 1)) x' i →
          (i = 0 ∨ DefectAt w0 (ph + (j + 1)) x' (i - 1)) →
          (TInt 3 1)^[i] x' ≤ X := by
        intro i hi hnd hor
        have hiter : (TInt 3 1)^[i] x' = (TInt 3 1)^[i + (j + 1)] x := by
          rw [hx'def, ← Function.iterate_add_apply]
        rw [hiter]
        have hnd0 : ¬ DefectAt w0 ph x (i + (j + 1)) := by
          rwa [defectAt_shift] at hnd
        rcases hor with rfl | hdefprev
        · apply hstart (0 + (j + 1)) (by omega) (by simpa using hnd0)
          right
          simpa using hjdefect
        · rcases Nat.eq_zero_or_pos i with rfl | hipos
          · -- `i = 0` here has `i - 1 = 0`: the "predecessor" defect
            -- contradicts `hnd` at the same position
            exact absurd hdefprev hnd
          · rw [defectAt_shift] at hdefprev
            apply hstart (i + (j + 1)) (by omega) hnd0
            right
            rw [show i + (j + 1) - 1 = i - 1 + (j + 1) by omega]
            exact hdefprev
      -- induction on the tail
      have hIH := IH (L - (j + 1)) (by omega) (ph + (j + 1)) x' hx'1
        hstart'
      rw [← hd'def] at hIH
      -- assemble
      have harith : L - d = j + (L - (j + 1) - d') := by omega
      rw [harith, pow_add]
      have hpow : ((3 ^ wordK w0 - 2 ^ w0.length) * X + C) ^ (d' + 1 + 1)
          = ((3 ^ wordK w0 - 2 ^ w0.length) * X + C) *
            ((3 ^ wordK w0 - 2 ^ w0.length) * X + C) ^ (d' + 1) := by
        ring
      rw [show d + 1 = d' + 1 + 1 by omega, hpow]
      exact mul_le_mul hstep hIH (by positivity) (by omega)


/-- List-fold helper: every member is below the `foldr max`. -/
theorem le_foldr_max {l : List ℤ} {a : ℤ} (h : a ∈ l) (b : ℤ) :
    a ≤ l.foldr max b := by
  induction l with
  | nil => cases h
  | cons c l ih =>
      rcases List.mem_cons.mp h with rfl | hmem
      · exact le_max_left _ _
      · exact le_trans (ih hmem) (le_max_right _ _)

/-- Every rotation constant is bounded by `cMax`. -/
theorem wordC_rotate_le_cMax {w0 : List Bool} (hw : w0 ≠ []) (r : ℕ) :
    wordC 3 (w0.rotate r) ≤ cMax w0 := by
  have hp : 0 < w0.length := List.length_pos_iff_ne_nil.mpr hw
  have hmod : w0.rotate r = w0.rotate (r % w0.length) := by
    rw [List.rotate_mod]
  rw [hmod]
  apply le_foldr_max
  exact List.mem_map.mpr ⟨r % w0.length,
    List.mem_range.mpr (Nat.mod_lt _ hp), rfl⟩

/-- **Theorem A, row display**: the chained defect floor with the
row's constant `c_max = max` over rotations. -/
theorem chained_defect_floor_cmax {w0 : List Bool} (hw : w0 ≠ [])
    (hsup : (2 : ℤ) ^ w0.length < 3 ^ wordK w0) {X : ℤ} (hX : 1 ≤ X)
    (L ph : ℕ) (x : ℤ) (hx : 1 ≤ x)
    (hstart : ∀ i < L, ¬ DefectAt w0 ph x i →
      (i = 0 ∨ DefectAt w0 ph x (i - 1)) → (TInt 3 1)^[i] x ≤ X) :
    (2 : ℤ) ^ (L - defectCard w0 ph x L) ≤
      ((3 ^ wordK w0 - 2 ^ w0.length) * X + cMax w0) ^
        (defectCard w0 ph x L + 1) :=
  chained_defect_floor hw hsup (wordC_rotate_le_cMax hw) hX L ph x hx
    hstart

/-- **Theorem A, window-values form** (the row's "window values ≤ X
suffices"): bounding ALL window values bounds every run start. -/
theorem chained_defect_floor_values {w0 : List Bool} (hw : w0 ≠ [])
    (hsup : (2 : ℤ) ^ w0.length < 3 ^ wordK w0) {C : ℤ}
    (hC : ∀ r : ℕ, wordC 3 (w0.rotate r) ≤ C) {X : ℤ} (hX : 1 ≤ X)
    (L ph : ℕ) (x : ℤ) (hx : 1 ≤ x)
    (hval : ∀ i < L, (TInt 3 1)^[i] x ≤ X) :
    (2 : ℤ) ^ (L - defectCard w0 ph x L) ≤
      ((3 ^ wordK w0 - 2 ^ w0.length) * X + C) ^
        (defectCard w0 ph x L + 1) :=
  chained_defect_floor hw hsup hC hX L ph x hx
    (fun i hi _ _ => hval i hi)


/-! ## The OL2 product identity (Lemma QC's engine)

The identity and its two exact-division helpers live here
inside `namespace Collatz.L261` (claim L261 is its single
committed consumer). -/

namespace L261

/-- Exact-division helpers for the two `T`-branches. -/
theorem two_mul_collatzT_of_even {y : ℕ} (h : y % 2 = 0) :
    2 * collatzT y = y := by
  rw [collatzT_of_even h]; omega

/-- Exact-division helper, odd branch: `2 T(y) = 3y + 1`. -/
theorem two_mul_collatzT_of_odd {y : ℕ} (h : y % 2 = 1) :
    2 * collatzT y = 3 * y + 1 := by
  rw [collatzT_of_odd h]; omega

/-- Positivity persists along the `T`-orbit (kept with the OL2
identity; the anchored-floor replay reads it once). -/
theorem collatzT_iterate_pos {n : ℕ} (hn : 1 ≤ n) (k : ℕ) :
    1 ≤ collatzT^[k] n := by
  induction k with
  | zero => simpa using hn
  | succ k ih =>
      rw [Function.iterate_succ_apply']
      by_cases h : collatzT^[k] n % 2 = 0
      · rw [collatzT_of_even h]; omega
      · rw [collatzT_of_odd (by omega)]; omega

/-- **Lemma OL2, product form** (the amortization
collapse's integer skeleton, log-free): over any orbit window
`[x_s, x_{s+N}]` with odd-step index set
`J = {j < N : x_{s+j} odd}` and `O = |J|`,

`x_{s+N} * 2^N * prod_{j in J} (3 x_{s+j})
  = x_s * 3^O * prod_{j in J} (3 x_{s+j} + 1)`

as an identity of natural numbers ("as an INTEGER identity ...
display decimals never in arithmetic"). -/
theorem ol2_product_identity (n s : ℕ) :
    ∀ N : ℕ,
      collatzT^[s + N] n * 2 ^ N *
        ∏ j ∈ (Finset.range N).filter
          (fun j => collatzT^[s + j] n % 2 = 1),
            (3 * collatzT^[s + j] n)
      = collatzT^[s] n *
          3 ^ ((Finset.range N).filter
            (fun j => collatzT^[s + j] n % 2 = 1)).card *
          ∏ j ∈ (Finset.range N).filter
            (fun j => collatzT^[s + j] n % 2 = 1),
              (3 * collatzT^[s + j] n + 1) := by
  intro N
  induction N with
  | zero => simp
  | succ N ih =>
      have hstep : collatzT^[s + (N + 1)] n
          = collatzT (collatzT^[s + N] n) := by
        rw [show s + (N + 1) = (s + N) + 1 by omega,
          Function.iterate_succ_apply']
      have hnotmem : N ∉ (Finset.range N).filter
          (fun j => collatzT^[s + j] n % 2 = 1) := by
        simp
      rcases Nat.even_or_odd (collatzT^[s + N] n) with hpar | hpar
      · -- even step: the filter set and O are unchanged
        have hpar' : collatzT^[s + N] n % 2 = 0 := Nat.even_iff.mp hpar
        have hfilter : (Finset.range (N + 1)).filter
            (fun j => collatzT^[s + j] n % 2 = 1)
            = (Finset.range N).filter
              (fun j => collatzT^[s + j] n % 2 = 1) := by
          rw [Finset.range_add_one, Finset.filter_insert, if_neg (by omega)]
        rw [hfilter, hstep, pow_succ]
        calc collatzT (collatzT^[s + N] n) * (2 ^ N * 2) *
              ∏ j ∈ (Finset.range N).filter
                (fun j => collatzT^[s + j] n % 2 = 1),
                  (3 * collatzT^[s + j] n)
            = (2 * collatzT (collatzT^[s + N] n)) * 2 ^ N *
              ∏ j ∈ (Finset.range N).filter
                (fun j => collatzT^[s + j] n % 2 = 1),
                  (3 * collatzT^[s + j] n) := by ring
          _ = collatzT^[s + N] n * 2 ^ N *
              ∏ j ∈ (Finset.range N).filter
                (fun j => collatzT^[s + j] n % 2 = 1),
                  (3 * collatzT^[s + j] n) := by
                rw [two_mul_collatzT_of_even hpar']
          _ = _ := ih
      · -- odd step: index N joins the filter set
        have hpar' : collatzT^[s + N] n % 2 = 1 := Nat.odd_iff.mp hpar
        have hfilter : (Finset.range (N + 1)).filter
            (fun j => collatzT^[s + j] n % 2 = 1)
            = insert N ((Finset.range N).filter
              (fun j => collatzT^[s + j] n % 2 = 1)) := by
          rw [Finset.range_add_one, Finset.filter_insert, if_pos (by omega)]
        rw [hfilter, Finset.prod_insert hnotmem,
          Finset.prod_insert hnotmem, Finset.card_insert_of_notMem hnotmem,
          hstep, pow_succ, pow_succ]
        calc collatzT (collatzT^[s + N] n) * (2 ^ N * 2) *
              (3 * collatzT^[s + N] n *
                ∏ j ∈ (Finset.range N).filter
                  (fun j => collatzT^[s + j] n % 2 = 1),
                    (3 * collatzT^[s + j] n))
            = (2 * collatzT (collatzT^[s + N] n)) *
              (3 * collatzT^[s + N] n) *
              (2 ^ N *
                ∏ j ∈ (Finset.range N).filter
                  (fun j => collatzT^[s + j] n % 2 = 1),
                    (3 * collatzT^[s + j] n)) := by ring
          _ = (3 * collatzT^[s + N] n + 1) *
              (3 * collatzT^[s + N] n) *
              (2 ^ N *
                ∏ j ∈ (Finset.range N).filter
                  (fun j => collatzT^[s + j] n % 2 = 1),
                    (3 * collatzT^[s + j] n)) := by
                rw [two_mul_collatzT_of_odd hpar']
          _ = (3 * collatzT^[s + N] n + 1) * 3 *
              (collatzT^[s + N] n * 2 ^ N *
                ∏ j ∈ (Finset.range N).filter
                  (fun j => collatzT^[s + j] n % 2 = 1),
                    (3 * collatzT^[s + j] n)) := by ring
          _ = (3 * collatzT^[s + N] n + 1) * 3 *
              (collatzT^[s] n *
                3 ^ ((Finset.range N).filter
                  (fun j => collatzT^[s + j] n % 2 = 1)).card *
                ∏ j ∈ (Finset.range N).filter
                  (fun j => collatzT^[s + j] n % 2 = 1),
                    (3 * collatzT^[s + j] n + 1)) := by rw [ih]
          _ = _ := by ring


end L261

/-! ## Lemma QC: the quasi-cycle value cap and the L-b replay -/

/-- The per-factor bound: `123 (3x+1) ≤ 124 (3x)` exactly at `x ≥ 41`. -/
theorem qc_factor {x : ℕ} (hx : 41 ≤ x) :
    123 * (3 * x + 1) ≤ 124 * (3 * x) := by omega

/-- The product half of QC: `123^O ∏(3x_j + 1) ≤ 124^O ∏(3x_j)` on
windows whose odd points are all `≥ 41`. -/
theorem qc_prod_bound {n s N : ℕ}
    (h41 : ∀ j ∈ (Finset.range N).filter
      (fun j => collatzT^[s + j] n % 2 = 1), 41 ≤ collatzT^[s + j] n) :
    123 ^ ((Finset.range N).filter
        (fun j => collatzT^[s + j] n % 2 = 1)).card *
      ∏ j ∈ (Finset.range N).filter
        (fun j => collatzT^[s + j] n % 2 = 1), (3 * collatzT^[s + j] n + 1)
    ≤ 124 ^ ((Finset.range N).filter
        (fun j => collatzT^[s + j] n % 2 = 1)).card *
      ∏ j ∈ (Finset.range N).filter
        (fun j => collatzT^[s + j] n % 2 = 1), (3 * collatzT^[s + j] n) := by
  set J := (Finset.range N).filter (fun j => collatzT^[s + j] n % 2 = 1)
    with hJ
  calc 123 ^ J.card * ∏ j ∈ J, (3 * collatzT^[s + j] n + 1)
      = ∏ j ∈ J, 123 * (3 * collatzT^[s + j] n + 1) := by
        rw [Finset.prod_mul_distrib, Finset.prod_const]
    _ ≤ ∏ j ∈ J, 124 * (3 * collatzT^[s + j] n) := by
        apply Finset.prod_le_prod'
        intro j hj
        exact qc_factor (h41 j hj)
    _ = 124 ^ J.card * ∏ j ∈ J, (3 * collatzT^[s + j] n) := by
        rw [Finset.prod_mul_distrib, Finset.prod_const]

/-- The odd-point product is positive. -/
theorem qc_prod_pos (n s N : ℕ) :
    0 < ∏ j ∈ (Finset.range N).filter
      (fun j => collatzT^[s + j] n % 2 = 1), (3 * collatzT^[s + j] n) := by
  apply Finset.prod_pos
  intro j hj
  rw [Finset.mem_filter] at hj
  omega

/-- **Lemma QC** (QUASI-CYCLE VALUE CAP, subcritical side): on any
orbit window with odd points `≥ 41` whose density is at-or-below
critical (`3^O ≤ 2^N`), `x_{s+N} · 123^O ≤ x_s · 124^O`.  Exact over
ℕ from the OL2 product identity. -/
theorem qc_value_cap (n s N : ℕ)
    (h41 : ∀ j ∈ (Finset.range N).filter
      (fun j => collatzT^[s + j] n % 2 = 1), 41 ≤ collatzT^[s + j] n)
    (hsub : 3 ^ ((Finset.range N).filter
        (fun j => collatzT^[s + j] n % 2 = 1)).card ≤ 2 ^ N) :
    collatzT^[s + N] n * 123 ^ ((Finset.range N).filter
        (fun j => collatzT^[s + j] n % 2 = 1)).card
      ≤ collatzT^[s] n * 124 ^ ((Finset.range N).filter
        (fun j => collatzT^[s + j] n % 2 = 1)).card := by
  set J := (Finset.range N).filter (fun j => collatzT^[s + j] n % 2 = 1)
    with hJ
  set P := ∏ j ∈ J, (3 * collatzT^[s + j] n) with hP
  set Q := ∏ j ∈ J, (3 * collatzT^[s + j] n + 1) with hQ
  have hol2 : collatzT^[s + N] n * 2 ^ N * P =
      collatzT^[s] n * 3 ^ J.card * Q := L261.ol2_product_identity n s N
  have hPpos : 0 < 2 ^ N * P :=
    Nat.mul_pos (Nat.pow_pos (by norm_num)) (qc_prod_pos n s N)
  apply Nat.le_of_mul_le_mul_right _ hPpos
  calc collatzT^[s + N] n * 123 ^ J.card * (2 ^ N * P)
      = 123 ^ J.card * (collatzT^[s + N] n * 2 ^ N * P) := by ring
    _ = 123 ^ J.card * (collatzT^[s] n * 3 ^ J.card * Q) := by rw [hol2]
    _ = collatzT^[s] n * 3 ^ J.card * (123 ^ J.card * Q) := by ring
    _ ≤ collatzT^[s] n * 3 ^ J.card * (124 ^ J.card * P) :=
        mul_le_mul_right (qc_prod_bound h41) _
    _ = collatzT^[s] n * (124 ^ J.card * P) * 3 ^ J.card := by ring
    _ ≤ collatzT^[s] n * (124 ^ J.card * P) * 2 ^ N :=
        mul_le_mul_right hsub _
    _ = collatzT^[s] n * 124 ^ J.card * (2 ^ N * P) := by ring

/-- **Lemma QC, second display** (the independent anchored-floor
replay): the anchored density floor `2^N · 123^O ≤ x_s · 372^O` on
every window with odd points `≥ 41` (`372 = 3 · 124`). -/
theorem qc_anchored_floor {n : ℕ} (hn : 1 ≤ n) (s N : ℕ)
    (h41 : ∀ j ∈ (Finset.range N).filter
      (fun j => collatzT^[s + j] n % 2 = 1), 41 ≤ collatzT^[s + j] n) :
    2 ^ N * 123 ^ ((Finset.range N).filter
        (fun j => collatzT^[s + j] n % 2 = 1)).card
      ≤ collatzT^[s] n * 372 ^ ((Finset.range N).filter
        (fun j => collatzT^[s + j] n % 2 = 1)).card := by
  set J := (Finset.range N).filter (fun j => collatzT^[s + j] n % 2 = 1)
    with hJ
  set P := ∏ j ∈ J, (3 * collatzT^[s + j] n) with hP
  set Q := ∏ j ∈ J, (3 * collatzT^[s + j] n + 1) with hQ
  have hol2 : collatzT^[s + N] n * 2 ^ N * P =
      collatzT^[s] n * 3 ^ J.card * Q := L261.ol2_product_identity n s N
  have hPpos : 0 < P := qc_prod_pos n s N
  have hxN : 1 ≤ collatzT^[s + N] n := L261.collatzT_iterate_pos hn (s + N)
  apply Nat.le_of_mul_le_mul_right _ hPpos
  calc 2 ^ N * 123 ^ J.card * P
      = 123 ^ J.card * (1 * (2 ^ N * P)) := by ring
    _ ≤ 123 ^ J.card * (collatzT^[s + N] n * (2 ^ N * P)) :=
        mul_le_mul_right (mul_le_mul_left hxN _) _
    _ = 123 ^ J.card * (collatzT^[s + N] n * 2 ^ N * P) := by ring
    _ = 123 ^ J.card * (collatzT^[s] n * 3 ^ J.card * Q) := by rw [hol2]
    _ = collatzT^[s] n * 3 ^ J.card * (123 ^ J.card * Q) := by ring
    _ ≤ collatzT^[s] n * 3 ^ J.card * (124 ^ J.card * P) :=
        mul_le_mul_right (qc_prod_bound h41) _
    _ = collatzT^[s] n * (3 ^ J.card * 124 ^ J.card) * P := by ring
    _ = collatzT^[s] n * 372 ^ J.card * P := by
        rw [← Nat.mul_pow]


/-! ## The CF ladder -/


/-- The committed convergents satisfy the CF recurrence
`p_i = a_i p_{i-1} + p_{i-2}` (and likewise for denominators). -/
theorem cf_recurrence : ∀ i, 2 ≤ i → i < 10 →
    cfNums.getD i 0 =
      cfQuots.getD i 0 * cfNums.getD (i - 1) 0 + cfNums.getD (i - 2) 0 ∧
    cfDens.getD i 0 =
      cfQuots.getD i 0 * cfDens.getD (i - 1) 0 + cfDens.getD (i - 2) 0 := by
  decide

/-- CF base cases: `p_0/q_0 = a_0/1` and `p_1/q_1 = (a_1 a_0 + 1)/a_1`. -/
theorem cf_base :
    cfNums.getD 0 0 = cfQuots.getD 0 0 ∧ cfDens.getD 0 0 = 1 ∧
    cfNums.getD 1 0 = cfQuots.getD 1 0 * cfQuots.getD 0 0 + 1 ∧
    cfDens.getD 1 0 = cfQuots.getD 1 0 := by
  decide

/-- ALTERNATION around `log2 3` in exact integer-power form: at even
index the convergent is a SUPERCRITICAL rung (`3^k > 2^p`, i.e.
`p/k < log2 3`), at odd index subcritical -- through
`3^15601 < 2^24727`. -/
theorem cf_alternation : ∀ i, i < 10 →
    (i % 2 = 0 → 2 ^ cfNums.getD i 0 < 3 ^ cfDens.getD i 0) ∧
    (i % 2 = 1 → 3 ^ cfDens.getD i 0 < 2 ^ cfNums.getD i 0) := by
  decide

/-- Rung-2 `D` value exactly: `D(19,12) = 7153`. -/
theorem cf_D_rung2 : (3 : ℤ) ^ 12 - 2 ^ 19 = 7153 := by norm_num

/-- Rung-3 `D` bracket: `2^75 < D(84,53) = 3^53 - 2^84 < 2^76`. -/
theorem cf_D_bracket_8453 :
    (2 : ℤ) ^ 75 < 3 ^ 53 - 2 ^ 84 ∧ (3 : ℤ) ^ 53 - 2 ^ 84 < 2 ^ 76 := by
  norm_num

/-- Rung-4 `D` bracket: `2^1039 < D(1054,665) = 3^665 - 2^1054 <
2^1040` (the row's "1040-bit integer"). -/
theorem cf_D_bracket_1054 :
    (2 : ℤ) ^ 1039 < 3 ^ 665 - 2 ^ 1054 ∧
      (3 : ℤ) ^ 665 - 2 ^ 1054 < 2 ^ 1040 := by
  norm_num

/-- The kill's own enclosure re-proved: `84/53 < log2 3 < 485/306`
(`Real.logb` display form of `2^84 < 3^53` and `3^306 < 2^485`). -/
theorem cf_enclosure_logb :
    (84 : ℝ) / 53 < Real.logb 2 3 ∧ Real.logb 2 3 < (485 : ℝ) / 306 := by
  have h2 : (1 : ℝ) < 2 := by norm_num
  constructor
  · have hpow : (2 : ℝ) ^ (84 : ℕ) < 3 ^ (53 : ℕ) := by norm_num
    have hlog := Real.logb_lt_logb h2 (by positivity) hpow
    rw [Real.logb_pow, Real.logb_pow, Real.logb_self_eq_one h2] at hlog
    rw [div_lt_iff₀ (by norm_num : (0 : ℝ) < 53)]
    push_cast at hlog
    linarith
  · have hpow : (3 : ℝ) ^ (306 : ℕ) < 2 ^ (485 : ℕ) := by norm_num
    have hlog := Real.logb_lt_logb h2 (by positivity) hpow
    rw [Real.logb_pow, Real.logb_pow, Real.logb_self_eq_one h2] at hlog
    rw [lt_div_iff₀ (by norm_num : (0 : ℝ) < 306)]
    push_cast at hlog
    linarith

/-- RUNG 0 (the all-ones word): agreement with `1^∞` to `R` is the
ADMISSION BAR anchor congruence `2^R ∣ x + 1`. -/
theorem rung0_congruence {x : ℤ} {R : ℕ} (h : AgreesTo 3 1 x [true] R) :
    (2 : ℤ) ^ R ∣ x + 1 := by
  have hd := defect_floor_dvd (q := 3) ⟨1, by norm_num⟩
    (by simp : ([true] : List Bool) ≠ []) h
  have e1 : wordK [true] = 1 := by decide
  have e2 : wordC 3 [true] = 1 := by decide
  have e3 : ([true] : List Bool).length = 1 := by decide
  rw [e1, e2, e3] at hd
  norm_num at hd
  exact hd

/-- RUNG 0 floor: `x ≥ 2^R - 1`, i.e. `x + 1 ≥ 2^R`. -/
theorem rung0_floor {x : ℤ} (hx : 1 ≤ x) {R : ℕ}
    (h : AgreesTo 3 1 x [true] R) : (2 : ℤ) ^ R ≤ x + 1 := by
  have hd := defect_floor (q := 3) ⟨1, by norm_num⟩ (by norm_num)
    (by simp : ([true] : List Bool) ≠ []) (by decide) hx h
  have e1 : wordK [true] = 1 := by decide
  have e2 : wordC 3 [true] = 1 := by decide
  have e3 : ([true] : List Bool).length = 1 := by decide
  rw [e1, e2, e3] at hd
  norm_num at hd
  omega

/-- RUNG 0 tightness: `x = 2^R - 1` attains the floor for every `R`
(the climb anchor family `x ≡ -1 mod 2^R`). -/
theorem rung0_tight (R : ℕ) :
    AgreesTo 3 1 ((2 : ℤ) ^ R - 1) [true] R ∧
      (2 : ℤ) ^ R = ((2 : ℤ) ^ R - 1) + 1 := by
  refine ⟨?_, by ring⟩
  apply agree_class_of_congruence (by simp : ([true] : List Bool) ≠ [])
  have e1 : wordK [true] = 1 := by decide
  have e2 : wordC 3 [true] = 1 := by decide
  have e3 : ([true] : List Bool).length = 1 := by decide
  rw [e1, e2, e3]
  norm_num

/-- RUNG 1 (the `(110)` word): the floor `2^(3R) ≤ x + 5` (the
card's `(p, k) = (3, 2)` worked-family display, specialized from
the uniform theorem). -/
theorem rung1_floor {x : ℤ} (hx : 1 ≤ x) (R : ℕ)
    (h : RealizesWord 3 1 x ((List.replicate R w110).flatten)) :
    (2 : ℤ) ^ (3 * R) ≤ x + 5 := by
  have hfl := uniform_floor_repeat (w0 := w110) (by decide)
    (by decide) hx R h
  have e1 : wordK w110 = 2 := by decide
  have e2 : wordC 3 w110 = 5 := by decide
  have e3 : w110.length = 3 := by decide
  rw [e1, e2, e3] at hfl
  norm_num at hfl
  omega

/-- RUNG 1 tightness at every `R ≥ 1`: `(2^(3R) - 5)/1` is a positive
integer, so the minimal witness always attains (L260 `tight_family`'s
family read through the uniform tightness criterion). -/
theorem rung1_tight (R : ℕ) (hR : 1 ≤ R) :
    ∃ x : ℤ, 1 ≤ x ∧
      RealizesWord 3 1 x ((List.replicate R w110).flatten) ∧
      (3 ^ wordK w110 - 2 ^ w110.length) * x + wordC 3 w110 =
        2 ^ (w110.length * R) := by
  rw [uniform_floor_tight_iff (by decide) (by decide) R]
  have e1 : wordK w110 = 2 := by decide
  have e2 : wordC 3 w110 = 5 := by decide
  have e3 : w110.length = 3 := by decide
  rw [e1, e2, e3]
  have h8 : (8 : ℤ) ≤ 2 ^ (3 * R) := by
    calc (8 : ℤ) = 2 ^ 3 := by norm_num
      _ ≤ 2 ^ (3 * R) := pow_le_pow_right₀ (by norm_num) (by omega)
  constructor
  · norm_num
  · norm_num
    omega


/-! ## Sign asymmetry (the door-thesis datum) -/

/-- S1: the `(8,5)` subcritical rung: `D' = 2^8 - 3^5 = 13`, the
Christoffel core is `842/13 > 0` -- POSITIVE realizer, no positivity
obstruction (the floor reads exactly `sign(3^k - 2^p)`). -/
theorem s_subcritical_85 :
    wordC 3 w85 = 842 ∧ wordD 3 w85 = 13 ∧
      xwQ 3 1 w85 = 842 / 13 ∧ 0 < xwQ 3 1 w85 := by
  refine ⟨by decide, by decide, ?_, ?_⟩
  · unfold xwQ
    rw [show wordC 3 w85 = 842 from by decide,
      show wordD 3 w85 = 13 from by decide]
    norm_num
  · unfold xwQ
    rw [show wordC 3 w85 = 842 from by decide,
      show wordD 3 w85 = 13 from by decide]
    norm_num

/-- S2: subcritical sustaining is value-DESCENT: the witness orbit
`242 → 233` across one `(8,5)` Christoffel block. -/
theorem s_descent_witness :
    RealizesWord 3 1 (242 : ℤ) w85 ∧
      (TInt 3 1)^[8] (242 : ℤ) = 233 ∧ (233 : ℤ) < 242 := by
  refine ⟨by decide, by decide, by norm_num⟩

/-- S3, supercritical side of the straddle: any positive sustainer of
two `(19,12)` Christoffel blocks obeys `2^38 ≤ 7153 x + 4436782`. -/
theorem s_straddle_1912 {x : ℤ} (hx : 1 ≤ x)
    (h : AgreesTo 3 1 x w19 38) :
    (2 : ℤ) ^ 38 ≤ 7153 * x + 4436782 := by
  have hfl := defect_floor (q := 3) ⟨1, by norm_num⟩ (by norm_num)
    (by decide : w19 ≠ []) (by decide) hx h
  rw [show wordK w19 = 12 from by decide,
    show (w19.length : ℕ) = 19 from by decide,
    show wordC 3 w19 = 4436782 from by decide] at hfl
  norm_num at hfl
  exact hfl

/-- S3, subcritical side: a SMALL positive sustainer of two `(8,5)`
Christoffel blocks exists (`x = 5106`). -/
theorem s_small_sustainer : RealizesWord 3 1 (5106 : ℤ) (w85 ++ w85) := by
  decide


end Collatz
