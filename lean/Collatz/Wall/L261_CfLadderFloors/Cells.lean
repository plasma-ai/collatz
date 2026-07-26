/-
Collatz/Wall/L261_CfLadderFloors/Cells.lean -- the Theorem-Z kill
cells of claim L261. The kill schema (a failing certificate
inequality at an upper bound kills realization), the chunked
rotation sweeps bounding the rotation constants c84/c1054 (eight
`decide +kernel` chunks -- the engineered workaround for the kernel
wall at 1054 rotations), the segment/agreement certificates of the
literal against the rung profiles, the defect bounds, and the FOUR
kernel-certified cells: (84,53, L=600, b0=60); (1054,665, 2400, 60);
(1054,665, 4200, 180); (1054,665, 4200, 1000).

The card's remaining TEN cells are DERIVED here from the four by
two monotonicities of the cell statement (no new kernel decides, no
literal beyond 4200 letters): (a) in the value bound -- a kill at
larger b0 entails the kill at smaller b0, since a realizer under
2^60 is in particular a realizer under 2^180/2^1000; (b) in the
window length -- a kill at length L entails the kill at any
L' >= L, since a length-L' realizer restricts to its [0, L) prefix
with the same value bound (`mechLetter` is the closed-form word, so
the longer cells' statements never read the 4200-letter literal).
Per-cell provenance (kernel-certified vs derived-from-which-cell)
is disclosed in `Fidelity.lean`.
-/
import Collatz.Wall.L261_CfLadderFloors.MechWord
import Collatz.Wall.L261_CfLadderFloors.Ladder

set_option maxRecDepth 200000
set_option exponentiation.threshold 30000
set_option maxHeartbeats 4000000

namespace Collatz

/-! ## The kill schema, sweeps, certificates, and the four kernel cells -/

/-! ### The kill cells -/

/-- Kill schema: if the certificate inequality fails at an UPPER bound
`d` on the defect count, no orbit fits (monotone transfer through
Theorem A). -/
theorem z_kill_of_bound {w0 : List Bool} (hw : w0 ≠ [])
    (hsup : (2 : ℤ) ^ w0.length < 3 ^ wordK w0) {C : ℤ}
    (hC : ∀ r : ℕ, wordC 3 (w0.rotate r) ≤ C) {X : ℤ} (hX : 1 ≤ X)
    {L d ph : ℕ} (hdL : d ≤ L)
    (hkill : ((3 ^ wordK w0 - 2 ^ w0.length) * X + C) ^ (d + 1) <
      2 ^ (L - d))
    {x : ℤ} (hx : 1 ≤ x) (hval : ∀ i < L, (TInt 3 1)^[i] x ≤ X)
    (hdef : defectCard w0 ph x L ≤ d) : False := by
  have hA := chained_defect_floor_values hw hsup hC hX L ph x hx hval
  have hB1 : (1 : ℤ) ≤ (3 ^ wordK w0 - 2 ^ w0.length) * X + C := by
    have hD1 : (1 : ℤ) ≤ 3 ^ wordK w0 - 2 ^ w0.length := by omega
    have hm : (3 ^ wordK w0 - 2 ^ w0.length : ℤ) * 1 ≤
        (3 ^ wordK w0 - 2 ^ w0.length) * X :=
      mul_le_mul_of_nonneg_left hX (by omega)
    have hC0 : 0 ≤ C := by
      have h0 := hC 0
      rw [List.rotate_zero] at h0
      have := wordC_nonneg (q := 3) (by norm_num) w0
      omega
    omega
  have h1 : (2 : ℤ) ^ (L - d) ≤ 2 ^ (L - defectCard w0 ph x L) :=
    pow_le_pow_right₀ (by norm_num) (by omega)
  have h2 : ((3 ^ wordK w0 - 2 ^ w0.length) * X + C) ^
      (defectCard w0 ph x L + 1) ≤
        ((3 ^ wordK w0 - 2 ^ w0.length) * X + C) ^ (d + 1) :=
    pow_le_pow_right₀ hB1 (by omega)
  linarith

/-- Odd-parity letters agree with the mechanical word: transfer of a
segment certificate to non-defectness. -/
theorem noDefect_of_segments {w0 : List Bool} (_hw : w0 ≠ [])
    {ph L : ℕ} {x : ℤ}
    (hmech : ∀ i < L, (Odd ((TInt 3 1)^[i] x) ↔ mechLetter i = 1))
    (hL : L ≤ 4200)
    {i : ℕ} (hi : i < L)
    (hseg : mechW.getD i false = w0.getD ((i + ph) % w0.length) false) :
    ¬ DefectAt w0 ph x i := by
  unfold DefectAt
  rw [not_not]
  have h1 := hmech i hi
  have h2 := mechW_letters i (by omega)
  rw [← hseg]
  rw [h1, ← h2]


/-- `getD` through a `drop`-`take` window. -/
theorem getD_drop_take {l : List Bool} {a n j : ℕ} (hj : j < n)
    (hlen : a + n ≤ l.length) :
    ((l.drop a).take n).getD j false = l.getD (a + j) false := by
  have h1 : j < ((l.drop a).take n).length := by
    rw [List.length_take, List.length_drop]
    omega
  rw [List.getD_eq_getElem _ _ h1, List.getElem_take, List.getElem_drop,
    List.getD_eq_getElem _ _ (by omega)]

/-- Rotation-constant bound for the `(84,53)` rung (kernel sweep). -/
def c84 : ℤ := 735438554372440462658460362

/-- Every rotation constant of the `(84,53)` profile is at most
`c84` (kernel sweep over one period). -/
theorem c84_bound : ∀ r : ℕ, wordC 3 (prof8453.rotate r) ≤ c84 := by
  have hsweep : rotSweep c84 84 prof8453 = true := by decide
  intro r
  have hmod : prof8453.rotate r = prof8453.rotate (r % 84) := by
    conv_rhs => rw [show (84 : ℕ) = prof8453.length from by decide]
    rw [List.rotate_mod]
  rw [hmod]
  exact rotSweep_spec c84 84 prof8453 hsweep (r % 84)
    (Nat.mod_lt _ (by norm_num))

/-- Rotation-constant bound for the `(1054,665)` rung (kernel sweep). -/
def c1054 : ℤ := 92547509975313318769169609132093306050594311511732446475197165864654822213872541916664303684107687023237688371496634607632170428263342866986078843158024360252312185044255255315101897106084668761947630378820500405891325886862602469363766065478745943738755210027849940776427265488431179166746471799157414221336821644274922

/-- Linear-time companion evaluator: one right-fold pass carrying
`(wordC q w, q ^ wordK w)` -- avoids `wordC`'s per-letter `wordK`
recomputation, which makes direct kernel evaluation of a 1054-letter
word quadratic (the kernel wall that blocks the monolithic
`rotSweep` at this rung). -/
def wordCP (q : ℤ) : List Bool → ℤ × ℤ
  | [] => (0, 1)
  | b :: v =>
    match wordCP q v, b with
    | (c, p), true => (p + 2 * c, q * p)
    | (c, p), false => (2 * c, p)

/-- `wordCP` computes exactly `(wordC, q ^ wordK)`. -/
theorem wordCP_spec (q : ℤ) : ∀ w : List Bool,
    wordCP q w = (wordC q w, q ^ wordK w)
  | [] => by simp [wordCP, wordC, wordK]
  | b :: v => by
    have ih := wordCP_spec q v
    cases b <;>
      simp [wordCP, ih, wordC, wordK, pow_succ, mul_comm]

/-- Chunked rotation sweep against `c1054`: rotations `[lo, lo+n)`,
each computed fresh from the literal via the linear evaluator (a
fresh kernel invocation per chunk keeps term traces bounded). -/
def chkRot1054 (lo n : ℕ) : Bool :=
  (List.range n).all fun i =>
    decide ((wordCP 3 (prof1054.rotate (lo + i))).1 ≤ c1054)

/-- Fidelity bridge: a passing chunk check bounds `wordC` on every
rotation in the chunk's range. -/
theorem chkRot1054_spec {lo n : ℕ} (h : chkRot1054 lo n = true) :
    ∀ m, lo ≤ m → m < lo + n → wordC 3 (prof1054.rotate m) ≤ c1054 := by
  intro m hlo hhi
  have hi : m - lo < n := by omega
  have := List.all_eq_true.mp h (m - lo)
    (List.mem_range.mpr hi)
  rw [show lo + (m - lo) = m from by omega] at this
  have hle := of_decide_eq_true this
  rwa [wordCP_spec] at hle

/-- Sweep chunk 1 of 8, rotations `[0, 132)`. -/
theorem chk1054_c0 : chkRot1054 0 132 = true := by decide +kernel

/-- Sweep chunk 2 of 8, rotations `[132, 264)`. -/
theorem chk1054_c1 : chkRot1054 132 132 = true := by decide +kernel

/-- Sweep chunk 3 of 8, rotations `[264, 396)`. -/
theorem chk1054_c2 : chkRot1054 264 132 = true := by decide +kernel

/-- Sweep chunk 4 of 8, rotations `[396, 528)`. -/
theorem chk1054_c3 : chkRot1054 396 132 = true := by decide +kernel

/-- Sweep chunk 5 of 8, rotations `[528, 660)`. -/
theorem chk1054_c4 : chkRot1054 528 132 = true := by decide +kernel

/-- Sweep chunk 6 of 8, rotations `[660, 792)`. -/
theorem chk1054_c5 : chkRot1054 660 132 = true := by decide +kernel

/-- Sweep chunk 7 of 8, rotations `[792, 924)`. -/
theorem chk1054_c6 : chkRot1054 792 132 = true := by decide +kernel

/-- Sweep chunk 8 of 8, rotations `[924, 1054)`. -/
theorem chk1054_c7 : chkRot1054 924 130 = true := by decide +kernel

/-- Every rotation constant of the `(1054,665)` profile is at most
`c1054` (assembled from the eight chunk sweeps). -/
theorem c1054_bound : ∀ r : ℕ, wordC 3 (prof1054.rotate r) ≤ c1054 := by
  intro r
  have hmod : prof1054.rotate r = prof1054.rotate (r % 1054) := by
    conv_rhs => rw [show (1054 : ℕ) = prof1054.length from by decide]
    rw [List.rotate_mod]
  rw [hmod]
  have hlt : r % 1054 < 1054 := Nat.mod_lt _ (by norm_num)
  by_cases c0 : r % 1054 < 132
  · exact chkRot1054_spec chk1054_c0 _ (Nat.zero_le _) (by omega)
  by_cases c1 : r % 1054 < 264
  · exact chkRot1054_spec chk1054_c1 _ (by omega) (by omega)
  by_cases c2 : r % 1054 < 396
  · exact chkRot1054_spec chk1054_c2 _ (by omega) (by omega)
  by_cases c3 : r % 1054 < 528
  · exact chkRot1054_spec chk1054_c3 _ (by omega) (by omega)
  by_cases c4 : r % 1054 < 660
  · exact chkRot1054_spec chk1054_c4 _ (by omega) (by omega)
  by_cases c5 : r % 1054 < 792
  · exact chkRot1054_spec chk1054_c5 _ (by omega) (by omega)
  by_cases c6 : r % 1054 < 924
  · exact chkRot1054_spec chk1054_c6 _ (by omega) (by omega)
  · exact chkRot1054_spec chk1054_c7 _ (by omega) (by omega)

/-- Segment certificate, `(84,53)` rung, window `[1, 568)` at
offset `20` (kernel fold). -/
theorem seg8453_1 : rotAgree prof8453 ((mechW.drop 1).take 567)
    (prof8453.drop 20) = true := by decide

/-- Segment certificate, `(84,53)` rung, window `[570, 600)` at
offset `1` (kernel fold). -/
theorem seg8453_2 : rotAgree prof8453 ((mechW.drop 570).take 30)
    (prof8453.drop 1) = true := by decide

/-- Segment certificate, `(1054,665)` rung, window `[1, 4200)` at
offset `570` (kernel fold; serves both the `L = 2400` and
`L = 4200` cells). -/
theorem seg1054 : rotAgree prof1054 ((mechW.drop 1).take 4199)
    (prof1054.drop 570) = true := by decide

/-- Positionwise agreement for the `(84,53)` rung at phase `19`:
away from the three defects `{0, 568, 569}`, the mechanical word
matches the rotated profile. -/
theorem agree8453 : ∀ i < 600, i ≠ 0 → i ≠ 568 → i ≠ 569 →
    mechW.getD i false = prof8453.getD ((i + 19) % 84) false := by
  intro i hi h0 h568 h569
  rcases Nat.lt_or_ge i 568 with hlt | hge
  · have hj : i - 1 < 567 := by omega
    have hspec := rotAgree_spec prof8453 ((mechW.drop 1).take 567) 20
      (by decide) seg8453_1 (i - 1)
      (by rw [List.length_take, List.length_drop, mechW_length]; omega)
    rw [getD_drop_take hj (by rw [mechW_length]; norm_num),
      show 1 + (i - 1) = i by omega,
      show (prof8453.length : ℕ) = 84 from by decide] at hspec
    rw [hspec]
    congr 1
    omega
  · have hj : i - 570 < 30 := by omega
    have hspec := rotAgree_spec prof8453 ((mechW.drop 570).take 30) 1
      (by decide) seg8453_2 (i - 570)
      (by rw [List.length_take, List.length_drop, mechW_length]; omega)
    rw [getD_drop_take hj (by rw [mechW_length]; norm_num),
      show 570 + (i - 570) = i by omega,
      show (prof8453.length : ℕ) = 84 from by decide] at hspec
    rw [hspec]
    congr 1
    rw [show i + 19 = (1 + (i - 570)) + 7 * 84 by omega,
      Nat.add_mul_mod_self_right]

/-- Positionwise agreement for the `(1054,665)` rung at phase `569`:
away from the single defect `{0}` (through position `4199`). -/
theorem agree1054 : ∀ i < 4200, i ≠ 0 →
    mechW.getD i false = prof1054.getD ((i + 569) % 1054) false := by
  intro i hi h0
  have hj : i - 1 < 4199 := by omega
  have hspec := rotAgree_spec prof1054 ((mechW.drop 1).take 4199) 570
    (by decide) seg1054 (i - 1)
    (by rw [List.length_take, List.length_drop, mechW_length]; omega)
  rw [getD_drop_take hj (by rw [mechW_length]),
    show 1 + (i - 1) = i by omega,
    show (prof1054.length : ℕ) = 1054 from by decide] at hspec
  rw [hspec]
  congr 1
  omega

/-- Defect bound for a `(84,53)`-phase-19 window of any orbit whose
letters follow the mechanical word. -/
theorem defect_bound_8453 {x : ℤ} {L : ℕ} (hL : L ≤ 600)
    (hmech : ∀ i < L, (Odd ((TInt 3 1)^[i] x) ↔ mechLetter i = 1)) :
    defectCard prof8453 19 x L ≤ 3 := by
  unfold defectCard
  calc ((Finset.range L).filter (DefectAt prof8453 19 x)).card
      ≤ ({0, 568, 569} : Finset ℕ).card := by
        apply Finset.card_le_card
        intro i hi
        rw [Finset.mem_filter, Finset.mem_range] at hi
        obtain ⟨hiL, hdef⟩ := hi
        simp only [Finset.mem_insert, Finset.mem_singleton]
        by_contra hcon
        simp only [not_or] at hcon
        obtain ⟨h0, h568, h569⟩ := hcon
        have hseg : mechW.getD i false =
            prof8453.getD ((i + 19) % prof8453.length) false := by
          rw [show (prof8453.length : ℕ) = 84 from by decide]
          exact agree8453 i (by omega) h0 h568 h569
        exact noDefect_of_segments (by decide) hmech (by omega) hiL
          hseg hdef
    _ = 3 := by decide

/-- Defect bound for a `(1054,665)`-phase-569 window. -/
theorem defect_bound_1054 {x : ℤ} {L : ℕ} (hL : L ≤ 4200)
    (hmech : ∀ i < L, (Odd ((TInt 3 1)^[i] x) ↔ mechLetter i = 1)) :
    defectCard prof1054 569 x L ≤ 1 := by
  unfold defectCard
  calc ((Finset.range L).filter (DefectAt prof1054 569 x)).card
      ≤ ({0} : Finset ℕ).card := by
        apply Finset.card_le_card
        intro i hi
        rw [Finset.mem_filter, Finset.mem_range] at hi
        obtain ⟨hiL, hdef⟩ := hi
        simp only [Finset.mem_singleton]
        by_contra h0
        have hseg : mechW.getD i false =
            prof1054.getD ((i + 569) % prof1054.length) false := by
          rw [show (prof1054.length : ℕ) = 1054 from by decide]
          exact agree1054 i (by omega) h0
        exact noDefect_of_segments (by decide) hmech (by omega) hiL
          hseg hdef
    _ = 1 := by decide

/-- **Theorem Z, cell `(84,53), L = 600, b0 = 60`**: no integral
`T`-orbit with window values `≤ 2^60` realizes the first 600 letters
of the canonical mechanical word. -/
theorem z_kill_8453_600_60 :
    ¬ ∃ x : ℤ, 1 ≤ x ∧ (∀ i < 600, (TInt 3 1)^[i] x ≤ 2 ^ 60) ∧
      (∀ i < 600, (Odd ((TInt 3 1)^[i] x) ↔ mechLetter i = 1)) := by
  rintro ⟨x, hx1, hval, hmech⟩
  refine z_kill_of_bound (w0 := prof8453) (by decide) ?_ c84_bound
    (X := 2 ^ 60) (by norm_num) (d := 3) (ph := 19) (by norm_num) ?_
    hx1 hval (defect_bound_8453 (by norm_num) hmech)
  · rw [show (prof8453.length : ℕ) = 84 from by decide,
      show wordK prof8453 = 53 from by decide]
    norm_num
  · rw [show (prof8453.length : ℕ) = 84 from by decide,
      show wordK prof8453 = 53 from by decide]
    norm_num [c84]

/-- **Theorem Z, cell `(1054,665), L = 2400, b0 = 60`**. -/
theorem z_kill_1054_2400_60 :
    ¬ ∃ x : ℤ, 1 ≤ x ∧ (∀ i < 2400, (TInt 3 1)^[i] x ≤ 2 ^ 60) ∧
      (∀ i < 2400, (Odd ((TInt 3 1)^[i] x) ↔ mechLetter i = 1)) := by
  rintro ⟨x, hx1, hval, hmech⟩
  refine z_kill_of_bound (w0 := prof1054) (by decide) ?_ c1054_bound
    (X := 2 ^ 60) (by norm_num) (d := 1) (ph := 569) (by norm_num) ?_
    hx1 hval (defect_bound_1054 (by norm_num) hmech)
  · rw [show (prof1054.length : ℕ) = 1054 from by decide,
      show wordK prof1054 = 665 from by decide]
    norm_num
  · rw [show (prof1054.length : ℕ) = 1054 from by decide,
      show wordK prof1054 = 665 from by decide]
    norm_num [c1054]

/-- **Theorem Z, cell `(1054,665), L = 4200, b0 = 180`**. -/
theorem z_kill_1054_4200_180 :
    ¬ ∃ x : ℤ, 1 ≤ x ∧ (∀ i < 4200, (TInt 3 1)^[i] x ≤ 2 ^ 180) ∧
      (∀ i < 4200, (Odd ((TInt 3 1)^[i] x) ↔ mechLetter i = 1)) := by
  rintro ⟨x, hx1, hval, hmech⟩
  refine z_kill_of_bound (w0 := prof1054) (by decide) ?_ c1054_bound
    (X := 2 ^ 180) (by norm_num) (d := 1) (ph := 569) (by norm_num) ?_
    hx1 hval (defect_bound_1054 (by norm_num) hmech)
  · rw [show (prof1054.length : ℕ) = 1054 from by decide,
      show wordK prof1054 = 665 from by decide]
    norm_num
  · rw [show (prof1054.length : ℕ) = 1054 from by decide,
      show wordK prof1054 = 665 from by decide]
    norm_num [c1054]

/-- **Theorem Z, cell `(1054,665), L = 4200, b0 = 1000`**. -/
theorem z_kill_1054_4200_1000 :
    ¬ ∃ x : ℤ, 1 ≤ x ∧ (∀ i < 4200, (TInt 3 1)^[i] x ≤ 2 ^ 1000) ∧
      (∀ i < 4200, (Odd ((TInt 3 1)^[i] x) ↔ mechLetter i = 1)) := by
  rintro ⟨x, hx1, hval, hmech⟩
  refine z_kill_of_bound (w0 := prof1054) (by decide) ?_ c1054_bound
    (X := 2 ^ 1000) (by norm_num) (d := 1) (ph := 569) (by norm_num) ?_
    hx1 hval (defect_bound_1054 (by norm_num) hmech)
  · rw [show (prof1054.length : ℕ) = 1054 from by decide,
      show wordK prof1054 = 665 from by decide]
    norm_num
  · rw [show (prof1054.length : ℕ) = 1054 from by decide,
      show wordK prof1054 = 665 from by decide]
    norm_num [c1054]


/-! ## The derived cells (monotonicity; provenance disclosed above) -/

/-- Length monotonicity of the cell statement: a kill at window
length `L` entails the kill at any `L' ≥ L` (prefix restriction at
the same value bound). -/
theorem z_kill_of_le {L L' : ℕ} (hLL : L ≤ L') {b0 : ℕ}
    (h : ¬ ∃ x : ℤ, 1 ≤ x ∧ (∀ i < L, (TInt 3 1)^[i] x ≤ 2 ^ b0) ∧
      (∀ i < L, (Odd ((TInt 3 1)^[i] x) ↔ mechLetter i = 1))) :
    ¬ ∃ x : ℤ, 1 ≤ x ∧ (∀ i < L', (TInt 3 1)^[i] x ≤ 2 ^ b0) ∧
      (∀ i < L', (Odd ((TInt 3 1)^[i] x) ↔ mechLetter i = 1)) :=
  fun ⟨x, hx, hval, hmech⟩ =>
    h ⟨x, hx, fun i hi => hval i (by omega), fun i hi => hmech i (by omega)⟩

/-- Value-bound monotonicity of the cell statement: a kill at a
larger bound `2^b1` entails the kill at any smaller `2^b0 ≤ 2^b1`
(a realizer under the small bound realizes under the large one). -/
theorem z_kill_of_bound_le {b0 b1 : ℕ} (hb : b0 ≤ b1) {L : ℕ}
    (h : ¬ ∃ x : ℤ, 1 ≤ x ∧ (∀ i < L, (TInt 3 1)^[i] x ≤ 2 ^ b1) ∧
      (∀ i < L, (Odd ((TInt 3 1)^[i] x) ↔ mechLetter i = 1))) :
    ¬ ∃ x : ℤ, 1 ≤ x ∧ (∀ i < L, (TInt 3 1)^[i] x ≤ 2 ^ b0) ∧
      (∀ i < L, (Odd ((TInt 3 1)^[i] x) ↔ mechLetter i = 1)) :=
  fun ⟨x, hx, hval, hmech⟩ =>
    h ⟨x, hx, fun i hi => le_trans (hval i hi)
      (pow_le_pow_right₀ (by norm_num) hb), hmech⟩

/-- **Theorem Z, cell `(1054,665), L = 4200, b0 = 60`** (derived
from the kernel cell at `(4200, 180)` by value-bound
monotonicity). -/
theorem z_kill_1054_4200_60 :
    ¬ ∃ x : ℤ, 1 ≤ x ∧ (∀ i < 4200, (TInt 3 1)^[i] x ≤ 2 ^ 60) ∧
      (∀ i < 4200, (Odd ((TInt 3 1)^[i] x) ↔ mechLetter i = 1)) :=
  z_kill_of_bound_le (by norm_num) z_kill_1054_4200_180

/-- **Theorem Z, cells `(1054,665), L ∈ {12000, 18000, 26000},
b0 = 60`** (derived from the kernel cell at `(2400, 60)` by length
monotonicity). -/
theorem z_kill_1054_12000_60 :
    ¬ ∃ x : ℤ, 1 ≤ x ∧ (∀ i < 12000, (TInt 3 1)^[i] x ≤ 2 ^ 60) ∧
      (∀ i < 12000, (Odd ((TInt 3 1)^[i] x) ↔ mechLetter i = 1)) :=
  z_kill_of_le (by norm_num) z_kill_1054_2400_60

theorem z_kill_1054_18000_60 :
    ¬ ∃ x : ℤ, 1 ≤ x ∧ (∀ i < 18000, (TInt 3 1)^[i] x ≤ 2 ^ 60) ∧
      (∀ i < 18000, (Odd ((TInt 3 1)^[i] x) ↔ mechLetter i = 1)) :=
  z_kill_of_le (by norm_num) z_kill_1054_2400_60

theorem z_kill_1054_26000_60 :
    ¬ ∃ x : ℤ, 1 ≤ x ∧ (∀ i < 26000, (TInt 3 1)^[i] x ≤ 2 ^ 60) ∧
      (∀ i < 26000, (Odd ((TInt 3 1)^[i] x) ↔ mechLetter i = 1)) :=
  z_kill_of_le (by norm_num) z_kill_1054_2400_60

/-- **Theorem Z, cells `(1054,665), L ∈ {12000, 18000, 26000},
b0 = 180`** (derived from the kernel cell at `(4200, 180)` by
length monotonicity). -/
theorem z_kill_1054_12000_180 :
    ¬ ∃ x : ℤ, 1 ≤ x ∧ (∀ i < 12000, (TInt 3 1)^[i] x ≤ 2 ^ 180) ∧
      (∀ i < 12000, (Odd ((TInt 3 1)^[i] x) ↔ mechLetter i = 1)) :=
  z_kill_of_le (by norm_num) z_kill_1054_4200_180

theorem z_kill_1054_18000_180 :
    ¬ ∃ x : ℤ, 1 ≤ x ∧ (∀ i < 18000, (TInt 3 1)^[i] x ≤ 2 ^ 180) ∧
      (∀ i < 18000, (Odd ((TInt 3 1)^[i] x) ↔ mechLetter i = 1)) :=
  z_kill_of_le (by norm_num) z_kill_1054_4200_180

theorem z_kill_1054_26000_180 :
    ¬ ∃ x : ℤ, 1 ≤ x ∧ (∀ i < 26000, (TInt 3 1)^[i] x ≤ 2 ^ 180) ∧
      (∀ i < 26000, (Odd ((TInt 3 1)^[i] x) ↔ mechLetter i = 1)) :=
  z_kill_of_le (by norm_num) z_kill_1054_4200_180

/-- **Theorem Z, cells `(1054,665), L ∈ {12000, 18000, 26000},
b0 = 1000`** (derived from the kernel cell at `(4200, 1000)` by
length monotonicity). -/
theorem z_kill_1054_12000_1000 :
    ¬ ∃ x : ℤ, 1 ≤ x ∧ (∀ i < 12000, (TInt 3 1)^[i] x ≤ 2 ^ 1000) ∧
      (∀ i < 12000, (Odd ((TInt 3 1)^[i] x) ↔ mechLetter i = 1)) :=
  z_kill_of_le (by norm_num) z_kill_1054_4200_1000

theorem z_kill_1054_18000_1000 :
    ¬ ∃ x : ℤ, 1 ≤ x ∧ (∀ i < 18000, (TInt 3 1)^[i] x ≤ 2 ^ 1000) ∧
      (∀ i < 18000, (Odd ((TInt 3 1)^[i] x) ↔ mechLetter i = 1)) :=
  z_kill_of_le (by norm_num) z_kill_1054_4200_1000

theorem z_kill_1054_26000_1000 :
    ¬ ∃ x : ℤ, 1 ≤ x ∧ (∀ i < 26000, (TInt 3 1)^[i] x ≤ 2 ^ 1000) ∧
      (∀ i < 26000, (Odd ((TInt 3 1)^[i] x) ↔ mechLetter i = 1)) :=
  z_kill_of_le (by norm_num) z_kill_1054_4200_1000

end Collatz
