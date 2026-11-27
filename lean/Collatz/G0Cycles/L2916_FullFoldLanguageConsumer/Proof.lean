/-
Collatz/G0Cycles/L2916_FullFoldLanguageConsumer/Proof.lean -- proof of
claim L2916.

Wiki claim: wiki/theory/g0_cycles/L2916_full_fold_language_consumer (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* The folded cycle: L2914's structural lemmas give the integer folded
  cycle of a source (`setup`, `Fold`): rank rotation (`Ordered`), the
  slopes `9n < 22c` and `2c < n`, and the tile adjacencies, read as the
  transition relation `tr` of the six rows (`Fold.tr_succ`). Down rows
  are isolated and no three consecutive rows are up (`Fold.no_dd`,
  `Fold.three`).
* Transfer count: `words x bs` holds the row words that follow a down
  row `x` along a binary pattern `bs`. For a pattern of `a` one-up and
  `b` two-up complete gaps (`Gaps`), the positive vector `v = (3, 2)`
  gives `2^a * 2 |words x bs| <= v_x 5^a 4^b` (`weight_one`,
  `weight_two`, `card_words`); no commutativity is used.
* Endpoint accounting: every length-`l` context is the restriction of
  the word between the last down row before it and the first down row
  after it, both read from its length-`l + 6` binary window (`bwin`,
  `dsel`, `esel`, `segb`, `dec`, `Fold.mem_dec`). The pattern between
  them is a pattern of complete gaps (`Fold.gaps_of`) with mechanical
  balance `9L <= 22r + 21` (`Fold.balance`); the exact identities
  `(5/2)^22 = 25000^2 (125/128)^4`, `4^22 = 25000^3 (128/125)^5` give
  `|dec|^22 < 26^22 25000^l` (`dec_real`, `Fold.card_dec`), and at most
  `l + 7` binary windows occur (`card_gbits`), so
  `p(l) < 26 (l + 7) 25000^(l/22)` (`Fold.count`). The row word of a
  source is unique (`row_unique`, `context_eq`, `context_part`).
* Spacing: for `n > Q_t` two positions share a context of length `22t`;
  L2914's integer spacing gives `Delta' >= 3^(2l + floor(9l/22))`, and
  L2914's `Delta' < 2m/27` the minimum bound (`width_spacing`,
  `min_spacing`, `spacing_part`).
* Large periods: the greatest `t` with `Q_t < n` (`exists_band`),
  `3^106 > 128 * 25000^11` and the tail
  `729 * 128^t > 4 (26 (22t + 29) 25000)^11` for `t >= 48`
  (`tail_ineq`) give `m^2 > n^11` (`large_nat`, `large_part`).
* Logarithm intervals: the series `2 atanh(1/B)`, with floor rounding
  and a geometric tail, bounds `log 2` and `log 3` at scale `2^2048`
  (`log_bounds`, `log2_lo`, `log2_hi`, `log3_lo`, `log3_hi`).
* Band exclusion: for `36000000 < n <= N0`, `m > (25/4) n^2`
  (`band_check`), so positive unit forcing (`defect`) puts `F/K` within
  `1/(2K^2)` of `log_2 3`. The continued-fraction pairs of the interval
  `[lo3/hi2, hi3/lo2]` form a kernel-checked chain (`cert`,
  `certOK_eq`): consecutive pairs are unimodular and lie on opposite
  sides of `log_2 3`, and the last denominator exceeds `3 N0`. A pair
  of the chain with `q <= K < q'` (`cert_find`) forces `F/K = p/q`
  (`lattice`, Legendre's criterion through the unimodular pair), and
  the checked defect bound (12) of that upper pair contradicts the
  spacing (`band_contra`, `band_part`).
* Conditional consumer: the premise at `A = F >= 3n >= H0` and unit
  forcing give `81 m^4 <= K^4 F^17`, against `m^2 > n^11`, `2K < 5n`
  and `F < 4n` (`cond_aux`, `cond_part`).
-/
import Collatz.G0Cycles.L2916_FullFoldLanguageConsumer.Statement
import Collatz.G0Cycles.L2914_UnguardedIntegralReturnFold.Proof

namespace Collatz.L2916

open Collatz.L2914

/-! ### The folded cycle of a source -/

/-- The integer folded cycle of a source: values `u` and rows `L` in
rank rotation, the down count `c`, the adjacency facts of the tiles and
the slopes `9/22 < c/N < 1/2`. -/
structure Fold (N : ℕ) (u : ℕ → ℤ) (L : ℕ → Row) (c : ℕ) : Prop where
  O : Ordered N u L
  hc : cdown N L = c
  hA : ∀ j, L j = .A → L (j + 1) = .B ∨ L (j + 1) = .E
  hDE : ∀ j, L j = .D ∨ L j = .E → L (j + 1) = .B
  hB : ∀ j, L (j + 1) = .B → L j = .A ∨ L j = .D ∨ L j = .E
  hE : ∀ j, L (j + 1) = .E → L j = .A
  s1 : 9 * N < 22 * c
  s2 : 2 * c < N

section Setup

variable {H : ℕ} {x : ℕ → ℕ} {K : ℕ}

theorem setup (hC : OddCycle x K) (hR : ReturnWords H x) :
    ∃ (u : ℕ → ℤ) (L : ℕ → Row),
      Fold (numVertices H x K) u L (countWord H x K wordR) ∧
      folded H x K = (List.range (numVertices H x K)).map fun j => (u j : ℚ) := by
  obtain ⟨z, hzq, hz1, hz2⟩ := ztop_int hC hR
  have S := src_of hC hR hz1 hz2
  have O := S.ordered
  have hNv : (PL H x K).length = numVertices H x K := len_PL hC hR
  have hc : cdown (PL H x K).length (flab (wv H x K) (lv H x K) z) = countWord H x K wordR := by
    rw [S.cdown_eq, countR_eq hC hR]
  have hexp := expanded_range hC hR
  have hfold : folded H x K =
      (List.range (PL H x K).length).map fun j => (fw (wv H x K) z j : ℚ) := by
    rw [folded, hexp, List.map_map, hzq]
    apply List.map_congr_left
    intro j _
    exact S.foldVertex_eq j
  obtain ⟨_, _, ⟨_, _, _, _, hq1, hq2, _, _⟩, _⟩ := Collatz.L2914.claim H x K hC hR
  have hN := PL_pos hC hR
  have hpos : (0 : ℚ) < numVertices H x K := by rw [← hNv]; exact_mod_cast hN
  rw [div_lt_div_iff₀ (by norm_num) hpos] at hq1
  rw [div_lt_div_iff₀ hpos (by norm_num)] at hq2
  have hs1 : 9 * numVertices H x K < 22 * countWord H x K wordR := by
    have : ((9 * numVertices H x K : ℕ) : ℚ) < ((countWord H x K wordR * 22 : ℕ) : ℚ) := by
      push_cast; linarith
    have := Nat.cast_lt.mp this
    omega
  have hs2 : 2 * countWord H x K wordR < numVertices H x K := by
    have : ((countWord H x K wordR * 2 : ℕ) : ℚ) < ((1 * numVertices H x K : ℕ) : ℚ) := by
      push_cast; linarith
    have := Nat.cast_lt.mp this
    omega
  rw [hNv] at O hc hfold
  refine ⟨fw (wv H x K) z, flab (wv H x K) (lv H x K) z,
    ⟨O, hc, fun j h => ?_, fun j h => S.F_D h, fun j h => S.F_B h, fun j h => S.F_E h,
      hs1, hs2⟩, hfold⟩
  rcases S.F_A h with h1 | ⟨h1, _⟩
  · exact Or.inl h1
  · exact Or.inr h1

end Setup

/-! ### The tile grammar as a transition relation -/

/-- The successor rows the tile grammar allows: `A` is followed by `B`
or `E`, `D` and `E` by `B`, and `P`, `R`, `B` by a tile start
`P, R, A, D`. -/
def tr : Row → Row → Bool
  | .A, .B => true
  | .A, .E => true
  | .D, .B => true
  | .E, .B => true
  | .P, .P => true
  | .P, .R => true
  | .P, .A => true
  | .P, .D => true
  | .R, .P => true
  | .R, .R => true
  | .R, .A => true
  | .R, .D => true
  | .B, .P => true
  | .B, .R => true
  | .B, .A => true
  | .B, .D => true
  | _, _ => false

/-- The six rows. -/
def allRows : Finset Row :=
  [Row.P, Row.A, Row.B, Row.R, Row.D, Row.E].toFinset

theorem mem_allRows (r : Row) : r ∈ allRows := by
  cases r <;> decide

/-- The row words that follow a row `x` and carry the down/up pattern
`bs`, every transition allowed. -/
def words : Row → List Bool → Finset (List Row)
  | _, [] => {[]}
  | x, b :: bs => (allRows.filter fun y => tr x y = true ∧ y.isDown = b).biUnion
      fun y => (words y bs).image (List.cons y)

/-- The transfer weight `v = (3, 2)`: `3` after `R`, `2` after `D` or
`E`. -/
def V : Row → ℕ
  | .R => 3
  | _ => 2

/-- A pattern of complete gaps, each a down row after one or two up
rows: `a` one-up gaps and `b` two-up gaps. -/
inductive Gaps : List Bool → ℕ → ℕ → Prop
  | nil : Gaps [] 0 0
  | one {bs : List Bool} {a b : ℕ} : Gaps bs a b → Gaps (false :: true :: bs) (a + 1) b
  | two {bs : List Bool} {a b : ℕ} : Gaps bs a b → Gaps (false :: false :: true :: bs) a (b + 1)

theorem tr_DE (y : Row) : tr .D y = tr .E y := by
  cases y <;> rfl

theorem words_DE (bs : List Bool) : words .D bs = words .E bs := by
  cases bs with
  | nil => rfl
  | cons b bs => simp only [words, tr_DE]

/-- The first transfer step: one up row, then a down row. -/
theorem weight_one (x : Row) (hx : x.isDown = true) :
    2 * ∑ y ∈ allRows.filter (fun y => tr x y = true ∧ y.isDown = false),
      ∑ z ∈ allRows.filter (fun z => tr y z = true ∧ z.isDown = true), V z ≤ 5 * V x := by
  cases x <;> simp only [Row.isDown, Bool.false_eq_true] at hx <;> decide

/-- The second transfer step: two up rows, then a down row. -/
theorem weight_two (x : Row) (hx : x.isDown = true) :
    ∑ y ∈ allRows.filter (fun y => tr x y = true ∧ y.isDown = false),
      ∑ y' ∈ allRows.filter (fun y' => tr y y' = true ∧ y'.isDown = false),
        ∑ z ∈ allRows.filter (fun z => tr y' z = true ∧ z.isDown = true), V z ≤ 4 * V x := by
  cases x <;> simp only [Row.isDown, Bool.false_eq_true] at hx <;> decide

theorem card_words_cons (x : Row) (b : Bool) (bs : List Bool) :
    (words x (b :: bs)).card ≤
      ∑ y ∈ allRows.filter (fun y => tr x y = true ∧ y.isDown = b), (words y bs).card := by
  simp only [words]
  exact Finset.card_biUnion_le.trans (Finset.sum_le_sum fun y _ => Finset.card_image_le)

/-- The transfer bound: after a down row `x`, a pattern of `a` one-up
and `b` two-up gaps carries at most `(v_x / 2) (5/2)^a 4^b` words. -/
theorem card_words {bs : List Bool} {a b : ℕ} (hg : Gaps bs a b) :
    ∀ x : Row, x.isDown = true → 2 ^ a * (2 * (words x bs).card) ≤ V x * 5 ^ a * 4 ^ b := by
  induction hg with
  | nil =>
    intro x _
    cases x <;> simp [words, V]
  | @one bs a b _ ih =>
    intro x hx
    have h1 := card_words_cons x false (true :: bs)
    have h2 : ∀ y, (words y (true :: bs)).card ≤
        ∑ z ∈ allRows.filter (fun z => tr y z = true ∧ z.isDown = true), (words z bs).card :=
      fun y => card_words_cons y true bs
    have h3 : 2 ^ a * (2 * (words x (false :: true :: bs)).card) ≤
        ∑ y ∈ allRows.filter (fun y => tr x y = true ∧ y.isDown = false),
          ∑ z ∈ allRows.filter (fun z => tr y z = true ∧ z.isDown = true),
            V z * 5 ^ a * 4 ^ b := by
      calc 2 ^ a * (2 * (words x (false :: true :: bs)).card)
          ≤ 2 ^ a * (2 * ∑ y ∈ allRows.filter (fun y => tr x y = true ∧ y.isDown = false),
              ∑ z ∈ allRows.filter (fun z => tr y z = true ∧ z.isDown = true),
                (words z bs).card) :=
            Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _
              (h1.trans (Finset.sum_le_sum fun y _ => h2 y)))
        _ = ∑ y ∈ allRows.filter (fun y => tr x y = true ∧ y.isDown = false),
              ∑ z ∈ allRows.filter (fun z => tr y z = true ∧ z.isDown = true),
                2 ^ a * (2 * (words z bs).card) := by
            rw [Finset.mul_sum, Finset.mul_sum]
            apply Finset.sum_congr rfl
            intro y _
            rw [Finset.mul_sum, Finset.mul_sum]
        _ ≤ _ := by
            apply Finset.sum_le_sum
            intro y _
            apply Finset.sum_le_sum
            intro z hz
            exact ih z (Finset.mem_filter.mp hz).2.2
    have h4 := weight_one x hx
    simp only [← Finset.sum_mul] at h3
    calc 2 ^ (a + 1) * (2 * (words x (false :: true :: bs)).card)
        = 2 * (2 ^ a * (2 * (words x (false :: true :: bs)).card)) := by ring
      _ ≤ 2 * ((∑ y ∈ allRows.filter (fun y => tr x y = true ∧ y.isDown = false),
            ∑ z ∈ allRows.filter (fun z => tr y z = true ∧ z.isDown = true), V z) *
              5 ^ a * 4 ^ b) := Nat.mul_le_mul_left _ h3
      _ = (2 * ∑ y ∈ allRows.filter (fun y => tr x y = true ∧ y.isDown = false),
            ∑ z ∈ allRows.filter (fun z => tr y z = true ∧ z.isDown = true), V z) *
              (5 ^ a * 4 ^ b) := by ring
      _ ≤ (5 * V x) * (5 ^ a * 4 ^ b) := Nat.mul_le_mul_right _ h4
      _ = V x * 5 ^ (a + 1) * 4 ^ b := by ring
  | @two bs a b _ ih =>
    intro x hx
    have h1 := card_words_cons x false (false :: true :: bs)
    have h2 : ∀ y, (words y (false :: true :: bs)).card ≤
        ∑ y' ∈ allRows.filter (fun y' => tr y y' = true ∧ y'.isDown = false),
          ∑ z ∈ allRows.filter (fun z => tr y' z = true ∧ z.isDown = true),
            (words z bs).card :=
      fun y => (card_words_cons y false (true :: bs)).trans
        (Finset.sum_le_sum fun y' _ => card_words_cons y' true bs)
    have h3 : 2 ^ a * (2 * (words x (false :: false :: true :: bs)).card) ≤
        ∑ y ∈ allRows.filter (fun y => tr x y = true ∧ y.isDown = false),
          ∑ y' ∈ allRows.filter (fun y' => tr y y' = true ∧ y'.isDown = false),
            ∑ z ∈ allRows.filter (fun z => tr y' z = true ∧ z.isDown = true),
              V z * 5 ^ a * 4 ^ b := by
      calc 2 ^ a * (2 * (words x (false :: false :: true :: bs)).card)
          ≤ 2 ^ a * (2 * ∑ y ∈ allRows.filter (fun y => tr x y = true ∧ y.isDown = false),
              ∑ y' ∈ allRows.filter (fun y' => tr y y' = true ∧ y'.isDown = false),
                ∑ z ∈ allRows.filter (fun z => tr y' z = true ∧ z.isDown = true),
                  (words z bs).card) :=
            Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _
              (h1.trans (Finset.sum_le_sum fun y _ => h2 y)))
        _ = ∑ y ∈ allRows.filter (fun y => tr x y = true ∧ y.isDown = false),
              ∑ y' ∈ allRows.filter (fun y' => tr y y' = true ∧ y'.isDown = false),
                ∑ z ∈ allRows.filter (fun z => tr y' z = true ∧ z.isDown = true),
                  2 ^ a * (2 * (words z bs).card) := by
            simp only [Finset.mul_sum]
        _ ≤ _ := by
            apply Finset.sum_le_sum
            intro y _
            apply Finset.sum_le_sum
            intro y' _
            apply Finset.sum_le_sum
            intro z hz
            exact ih z (Finset.mem_filter.mp hz).2.2
    have h4 := weight_two x hx
    simp only [← Finset.sum_mul] at h3
    calc 2 ^ a * (2 * (words x (false :: false :: true :: bs)).card)
        ≤ (∑ y ∈ allRows.filter (fun y => tr x y = true ∧ y.isDown = false),
            ∑ y' ∈ allRows.filter (fun y' => tr y y' = true ∧ y'.isDown = false),
              ∑ z ∈ allRows.filter (fun z => tr y' z = true ∧ z.isDown = true), V z) *
                5 ^ a * 4 ^ b := h3
      _ = (∑ y ∈ allRows.filter (fun y => tr x y = true ∧ y.isDown = false),
            ∑ y' ∈ allRows.filter (fun y' => tr y y' = true ∧ y'.isDown = false),
              ∑ z ∈ allRows.filter (fun z => tr y' z = true ∧ z.isDown = true), V z) *
                (5 ^ a * 4 ^ b) := by ring
      _ ≤ (4 * V x) * (5 ^ a * 4 ^ b) := Nat.mul_le_mul_right _ h4
      _ = V x * 5 ^ a * 4 ^ (b + 1) := by ring

/-! ### Windows of the folded cycle -/

theorem win_two (L : ℕ → Row) (i e : ℕ) :
    win L i (e + 2) = L i :: L (i + 1) :: win L (i + 2) e := by
  rw [win_succ, win_succ]

theorem win_three (L : ℕ → Row) (i e : ℕ) :
    win L i (e + 3) = L i :: L (i + 1) :: L (i + 2) :: win L (i + 3) e := by
  rw [win_succ, win_succ, win_succ]

theorem dcount_succ (L : ℕ → Row) (i l : ℕ) :
    dcount L i (l + 1) = (if (L i).isDown = true then 1 else 0) + dcount L (i + 1) l := by
  unfold dcount
  rw [Finset.sum_range_succ', Nat.add_zero, Nat.add_comm]
  congr 1
  apply Finset.sum_congr rfl
  intro k _
  rw [show i + (k + 1) = i + 1 + k by omega]

namespace Fold

variable {N : ℕ} {u : ℕ → ℤ} {L : ℕ → Row} {c : ℕ}

theorem cN (F : Fold N u L c) : cdown N L < N := by
  have := F.s2
  rw [← F.hc] at this
  omega

theorem tr_succ (F : Fold N u L c) (j : ℕ) : tr (L j) (L (j + 1)) = true := by
  have hA := F.hA j
  have hDE := F.hDE j
  have hB := F.hB j
  have hE := F.hE j
  cases h1 : L j <;> cases h2 : L (j + 1) <;> simp_all [tr]

theorem no_dd (F : Fold N u L c) (j : ℕ) (h : (L j).isDown = true) :
    (L (j + 1)).isDown = false :=
  F.O.no_dd (by rw [F.hc]; exact F.s2) j h

theorem three (F : Fold N u L c) (j : ℕ) (h1 : (L j).isDown = false)
    (h2 : (L (j + 1)).isDown = false) : (L (j + 2)).isDown = true := by
  have h := F.O.dcount_eq F.cN j 3
  have hc1 := F.s1
  rw [← F.hc] at hc1
  have hge : 1 ≤ (rk N u j + 3 * cdown N L) / N :=
    (Nat.le_div_iff_mul_le F.O.npos).mpr (by omega)
  rw [← h, dcount_succ, dcount_succ, dcount_succ, h1, h2] at hge
  simp only [Bool.false_eq_true, ite_false, Nat.zero_add] at hge
  rw [show j + 1 + 1 = j + 2 by omega] at hge
  by_contra h3
  rw [Bool.not_eq_true] at h3
  rw [h3] at hge
  simp [dcount] at hge

/-- The binary pattern between two down rows is a pattern of complete
gaps, with its exact length and down count. -/
theorem gaps_of (F : Fold N u L c) : ∀ d p, (L p).isDown = true → (L (p + d)).isDown = true →
    0 < d → ∃ a b, Gaps ((win L (p + 1) d).map Row.isDown) a b ∧ 2 * a + 3 * b = d ∧
      a + b = dcount L (p + 1) d := by
  intro d
  induction d using Nat.strong_induction_on with
  | _ d ih =>
    intro p hp hq hd
    have h1 := F.no_dd p hp
    have hd1 : d ≠ 1 := by
      rintro rfl
      rw [h1] at hq
      cases hq
    cases h2 : (L (p + 2)).isDown
    · have h3 := F.three (p + 1) h1 (by rw [show p + 1 + 1 = p + 2 by omega]; exact h2)
      rw [show p + 1 + 2 = p + 3 by omega] at h3
      have hd2 : d ≠ 2 := by
        rintro rfl
        rw [h2] at hq
        cases hq
      obtain ⟨e, rfl⟩ : ∃ e, d = e + 3 := ⟨d - 3, by omega⟩
      rw [win_three, dcount_succ, dcount_succ, dcount_succ]
      simp only [List.map_cons]
      rw [show p + 1 + 1 = p + 2 by omega, show p + 1 + 2 = p + 3 by omega, h1, h2, h3,
        show p + 2 + 1 = p + 3 by omega, show p + 1 + 3 = p + 3 + 1 by omega]
      rcases Nat.eq_zero_or_pos e with he | he
      · subst he
        exact ⟨0, 1, Gaps.two Gaps.nil, rfl, by simp [dcount]⟩
      · obtain ⟨a, b, hg, hl, hn⟩ := ih e (by omega) (p + 3) h3
          (by rw [show p + 3 + e = p + (e + 3) by omega]; exact hq) he
        refine ⟨a, b + 1, Gaps.two hg, by omega, ?_⟩
        simp only [Bool.false_eq_true, ite_false, ite_true]
        omega
    · obtain ⟨e, rfl⟩ : ∃ e, d = e + 2 := ⟨d - 2, by omega⟩
      rw [win_two, dcount_succ, dcount_succ]
      simp only [List.map_cons]
      rw [show p + 1 + 1 = p + 2 by omega, h1, h2, show p + 1 + 2 = p + 2 + 1 by omega]
      rcases Nat.eq_zero_or_pos e with he | he
      · subst he
        exact ⟨1, 0, Gaps.one Gaps.nil, rfl, by simp [dcount]⟩
      · obtain ⟨a, b, hg, hl, hn⟩ := ih e (by omega) (p + 2) h2
          (by rw [show p + 2 + e = p + (e + 2) by omega]; exact hq) he
        refine ⟨a + 1, b, Gaps.one hg, by omega, ?_⟩
        simp only [Bool.false_eq_true, ite_false, ite_true]
        omega

/-- Mechanical balance: a window of length `d` holds more than
`9d/22 - 1` down rows. -/
theorem balance (F : Fold N u L c) (i d : ℕ) : 9 * d ≤ 22 * dcount L i d + 21 := by
  rw [F.O.dcount_eq F.cN i d]
  have hc1 := F.s1
  rw [← F.hc] at hc1
  have hN := F.O.npos
  have h1 : d * cdown N L / N ≤ (rk N u i + d * cdown N L) / N :=
    Nat.div_le_div_right (by omega)
  have h2 := Nat.lt_div_mul_add (a := d * cdown N L) hN
  generalize d * cdown N L / N = r at h1 h2
  have h3 : 9 * d * N < 22 * (d * cdown N L) + 1 := by nlinarith
  have h4 : 9 * d * N < 22 * (r * N + N) := by nlinarith
  have h5 : 9 * d < 22 * (r + 1) := by
    by_contra h
    push Not at h
    nlinarith
  omega

theorem words_mem (F : Fold N u L c) : ∀ k p,
    win L (p + 1) k ∈ words (L p) ((win L (p + 1) k).map Row.isDown) := by
  intro k
  induction k with
  | zero => intro p; simp [win, words]
  | succ k ih =>
    intro p
    rw [win_succ, List.map_cons]
    simp only [words, Finset.mem_biUnion, Finset.mem_image, Finset.mem_filter]
    exact ⟨L (p + 1), ⟨mem_allRows _, F.tr_succ p, rfl⟩, win L (p + 1 + 1) k, ih (p + 1), rfl⟩

end Fold

/-! ### Extended binary windows and the decorations they admit -/

/-- The binary down/up window of length `l + 6` at position `j`. -/
def bwin (L : ℕ → Row) (j l : ℕ) : List Bool :=
  (List.range (l + 6)).map fun k => (L (j + k)).isDown

/-- The offset of the last down row before the context (offsets
`0, 1, 2`). -/
def dsel (β : List Bool) : ℕ :=
  if β.getD 2 false = true then 2 else if β.getD 1 false = true then 1 else 0

/-- The offset of the first down row after the context (offsets
`l + 3, l + 4, l + 5`). -/
def esel (β : List Bool) (l : ℕ) : ℕ :=
  if β.getD (l + 3) false = true then l + 3
  else if β.getD (l + 4) false = true then l + 4 else l + 5

/-- The binary pattern strictly after the first and up to the last
of these two down rows. -/
def segb (β : List Bool) (l : ℕ) : List Bool :=
  (β.drop (dsel β + 1)).take (esel β l - dsel β)

/-- The contexts admitted by an extended binary window: restrictions
of the words after an `R` or after a `D` (equivalently an `E`). -/
def dec (β : List Bool) (l : ℕ) : Finset (List Row) :=
  (words .R (segb β l) ∪ words .D (segb β l)).image fun s => (s.drop (2 - dsel β)).take l

theorem drop_take_map_range {α : Type} (g : ℕ → α) (n a b : ℕ) (h : a + b ≤ n) :
    (((List.range n).map g).drop a).take b = (List.range b).map fun k => g (a + k) := by
  apply List.ext_getElem
  · simp
    omega
  · intro k h1 h2
    simp

theorem win_eq_map (L : ℕ → Row) (i l : ℕ) :
    win L i l = (List.range l).map fun k => L (i + k) :=
  rfl

theorem bwin_getD (L : ℕ → Row) (j l : ℕ) {k : ℕ} (hk : k < l + 6) :
    (bwin L j l).getD k false = (L (j + k)).isDown :=
  getD_map_range _ _ _ hk

theorem bwin_drop_take (L : ℕ → Row) (j l a b : ℕ) (h : a + b ≤ l + 6) :
    ((bwin L j l).drop a).take b = (List.range b).map fun k => (L (j + (a + k))).isDown :=
  drop_take_map_range _ _ _ _ h

/-- The real form of the transfer bound for one extended window. -/
theorem dec_real {m a b l : ℕ} (h1 : 2 ^ a * (2 * m) ≤ 5 * 5 ^ a * 4 ^ b)
    (h2 : 2 * a + 3 * b ≤ l + 5) (h3 : 9 * (2 * a + 3 * b) ≤ 22 * (a + b) + 21) :
    (m : ℝ) ^ 22 < 26 ^ 22 * 25000 ^ l := by
  have hm : (m : ℝ) ≤ 5 / 2 * ((5 / 2) ^ a * 4 ^ b) := by
    have : ((2 ^ a * (2 * m) : ℕ) : ℝ) ≤ ((5 * 5 ^ a * 4 ^ b : ℕ) : ℝ) := by exact_mod_cast h1
    push_cast at this
    rw [div_pow]
    have h2a : (0 : ℝ) < 2 ^ a := by positivity
    rw [show (5 : ℝ) / 2 * (5 ^ a / 2 ^ a * 4 ^ b) = (5 * 5 ^ a * 4 ^ b) / (2 * 2 ^ a) by
      field_simp]
    rw [le_div_iff₀ (by positivity)]
    linarith
  have hb : 5 * b ≤ 4 * a + 21 := by omega
  have e1 : ((5 : ℝ) / 2) ^ 22 = 25000 ^ 2 * (125 / 128) ^ 4 := by norm_num
  have e2 : (4 : ℝ) ^ 22 = 25000 ^ 3 * (128 / 125) ^ 5 := by norm_num
  have hY : ((5 / 2 : ℝ) ^ a * 4 ^ b) ^ 22 ≤ (128 / 125) ^ 21 * 25000 ^ (l + 5) := by
    rw [mul_pow, ← pow_mul, ← pow_mul, mul_comm a 22, mul_comm b 22, pow_mul, pow_mul, e1, e2,
      mul_pow, mul_pow, ← pow_mul, ← pow_mul, ← pow_mul, ← pow_mul]
    have k1 : ((128 : ℝ) / 125) ^ (5 * b) ≤ (128 / 125) ^ (4 * a + 21) :=
      pow_le_pow_right₀ (by norm_num) hb
    have k2 : ((125 : ℝ) / 128) ^ (4 * a) * (128 / 125) ^ (4 * a) = 1 := by
      rw [← mul_pow]
      norm_num
    have k3 : (25000 : ℝ) ^ (2 * a) * 25000 ^ (3 * b) ≤ 25000 ^ (l + 5) := by
      rw [← pow_add]
      exact pow_le_pow_right₀ (by norm_num) (by omega)
    have k4 : (0 : ℝ) ≤ (125 / 128) ^ (4 * a) := by positivity
    rw [pow_add] at k1
    calc (25000 : ℝ) ^ (2 * a) * (125 / 128) ^ (4 * a) * (25000 ^ (3 * b) * (128 / 125) ^ (5 * b))
        = ((25000 : ℝ) ^ (2 * a) * 25000 ^ (3 * b)) *
            ((125 / 128) ^ (4 * a) * (128 / 125) ^ (5 * b)) := by ring
      _ ≤ (25000 : ℝ) ^ (l + 5) * ((125 / 128) ^ (4 * a) * ((128 / 125) ^ (4 * a) *
            (128 / 125) ^ 21)) := by
          apply mul_le_mul k3 (mul_le_mul_of_nonneg_left k1 k4) (by positivity) (by positivity)
      _ = (128 / 125) ^ 21 * 25000 ^ (l + 5) := by
          rw [← mul_assoc ((125 / 128 : ℝ) ^ (4 * a)), k2]
          ring
  have hm22 : (m : ℝ) ^ 22 ≤ (5 / 2) ^ 22 * ((128 / 125) ^ 21 * 25000 ^ (l + 5)) := by
    calc (m : ℝ) ^ 22 ≤ (5 / 2 * ((5 / 2) ^ a * 4 ^ b)) ^ 22 :=
          pow_le_pow_left₀ (by positivity) hm 22
      _ = (5 / 2) ^ 22 * ((5 / 2) ^ a * 4 ^ b) ^ 22 := by rw [mul_pow]
      _ ≤ _ := mul_le_mul_of_nonneg_left hY (by positivity)
  calc (m : ℝ) ^ 22 ≤ (5 / 2) ^ 22 * ((128 / 125) ^ 21 * 25000 ^ (l + 5)) := hm22
    _ = ((5 / 2) ^ 22 * (128 / 125) ^ 21 * 25000 ^ 5) * 25000 ^ l := by ring
    _ < 26 ^ 22 * 25000 ^ l := by
        apply mul_lt_mul_of_pos_right (by norm_num) (by positivity)

namespace Fold

variable {N : ℕ} {u : ℕ → ℤ} {L : ℕ → Row} {c : ℕ}

theorem dsel_spec (F : Fold N u L c) (j l : ℕ) :
    dsel (bwin L j l) ≤ 2 ∧ (L (j + dsel (bwin L j l))).isDown = true := by
  unfold dsel
  rw [bwin_getD L j l (by omega), bwin_getD L j l (by omega)]
  split_ifs with h2 h1
  · exact ⟨le_refl _, h2⟩
  · exact ⟨by norm_num, h1⟩
  · refine ⟨by norm_num, ?_⟩
    rw [Bool.not_eq_true] at h1 h2
    by_contra h0
    rw [Bool.not_eq_true, Nat.add_zero] at h0
    have := F.three j h0 h1
    rw [h2] at this
    cases this

theorem esel_spec (F : Fold N u L c) (j l : ℕ) :
    l + 3 ≤ esel (bwin L j l) l ∧ esel (bwin L j l) l ≤ l + 5 ∧
      (L (j + esel (bwin L j l) l)).isDown = true := by
  unfold esel
  rw [bwin_getD L j l (by omega), bwin_getD L j l (by omega)]
  split_ifs with h3 h4
  · exact ⟨le_refl _, by omega, h3⟩
  · exact ⟨by omega, by omega, h4⟩
  · refine ⟨by omega, le_refl _, ?_⟩
    rw [Bool.not_eq_true] at h3 h4
    have := F.three (j + (l + 3)) h3 (by rw [show j + (l + 3) + 1 = j + (l + 4) by omega]; exact h4)
    rwa [show j + (l + 3) + 2 = j + (l + 5) by omega] at this

theorem segb_eq (F : Fold N u L c) (j l : ℕ) :
    segb (bwin L j l) l = (win L (j + dsel (bwin L j l) + 1)
      (esel (bwin L j l) l - dsel (bwin L j l))).map Row.isDown := by
  obtain ⟨hd2, _⟩ := F.dsel_spec j l
  obtain ⟨_, he5, _⟩ := F.esel_spec j l
  unfold segb
  rw [bwin_drop_take L j l _ _ (by omega), win_eq_map, List.map_map]
  apply List.map_congr_left
  intro k _
  simp only [Function.comp]
  congr 2
  omega

theorem ctx_eq (F : Fold N u L c) (j l : ℕ) :
    win L (j + 3) l = ((win L (j + dsel (bwin L j l) + 1)
      (esel (bwin L j l) l - dsel (bwin L j l))).drop (2 - dsel (bwin L j l))).take l := by
  obtain ⟨hd2, _⟩ := F.dsel_spec j l
  obtain ⟨he3, _, _⟩ := F.esel_spec j l
  rw [win_eq_map L (j + dsel (bwin L j l) + 1), drop_take_map_range _ _ _ _ (by omega),
    win_eq_map]
  apply List.map_congr_left
  intro k _
  congr 1
  omega

theorem mem_dec (F : Fold N u L c) (j l : ℕ) : win L (j + 3) l ∈ dec (bwin L j l) l := by
  obtain ⟨_, hd⟩ := F.dsel_spec j l
  unfold dec
  rw [Finset.mem_image]
  refine ⟨win L (j + dsel (bwin L j l) + 1) (esel (bwin L j l) l - dsel (bwin L j l)), ?_,
    (F.ctx_eq j l).symm⟩
  rw [F.segb_eq j l, Finset.mem_union]
  have hm := F.words_mem (esel (bwin L j l) l - dsel (bwin L j l)) (j + dsel (bwin L j l))
  generalize L (j + dsel (bwin L j l)) = r at hd hm
  cases r <;> simp only [Row.isDown, Bool.false_eq_true] at hd
  · exact Or.inl hm
  · exact Or.inr hm
  · rw [← words_DE] at hm
    exact Or.inr hm

theorem card_dec (F : Fold N u L c) (j l : ℕ) :
    ((dec (bwin L j l) l).card : ℝ) ^ 22 < 26 ^ 22 * 25000 ^ l := by
  obtain ⟨hd2, hd⟩ := F.dsel_spec j l
  obtain ⟨he3, he5, he⟩ := F.esel_spec j l
  obtain ⟨a, b, hg, hl, hn⟩ := F.gaps_of (esel (bwin L j l) l - dsel (bwin L j l))
    (j + dsel (bwin L j l)) hd (by rw [show j + dsel (bwin L j l) +
      (esel (bwin L j l) l - dsel (bwin L j l)) = j + esel (bwin L j l) l by omega]; exact he)
    (by omega)
  rw [← F.segb_eq j l] at hg
  have hR := card_words hg .R rfl
  have hD := card_words hg .D rfl
  have hc : (dec (bwin L j l) l).card ≤ (words .R (segb (bwin L j l) l)).card +
      (words .D (segb (bwin L j l) l)).card :=
    Finset.card_image_le.trans (Finset.card_union_le _ _)
  have hb := F.balance (j + dsel (bwin L j l) + 1) (esel (bwin L j l) l - dsel (bwin L j l))
  rw [← hn, ← hl] at hb
  apply dec_real (a := a) (b := b) _ (by omega) hb
  simp only [V] at hR hD
  calc 2 ^ a * (2 * (dec (bwin L j l) l).card)
      ≤ 2 ^ a * (2 * ((words .R (segb (bwin L j l) l)).card +
          (words .D (segb (bwin L j l) l)).card)) :=
        Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ hc)
    _ = 2 ^ a * (2 * (words .R (segb (bwin L j l) l)).card) +
          2 ^ a * (2 * (words .D (segb (bwin L j l) l)).card) := by ring
    _ ≤ 3 * 5 ^ a * 4 ^ b + 2 * 5 ^ a * 4 ^ b := Nat.add_le_add hR hD
    _ = 5 * 5 ^ a * 4 ^ b := by ring

end Fold

/-! ### The complete context bound -/

namespace Fold

variable {N : ℕ} {u : ℕ → ℤ} {L : ℕ → Row} {c : ℕ}

theorem bwin_eq (F : Fold N u L c) (j l : ℕ) :
    bwin L j l = gbits N (cdown N L) (rk N u j) (l + 6) := by
  unfold bwin gbits
  apply List.map_congr_left
  intro k _
  have h := F.O.isDown_iff (j + k)
  rw [F.O.rk_add j k] at h
  cases hb : (L (j + k)).isDown
  · rw [hb] at h
    simp only [Bool.false_eq_true, false_iff] at h
    simp [h]
  · rw [hb] at h
    simp only [true_iff] at h
    simp [h]

theorem win_per (F : Fold N u L c) (i l : ℕ) : win L (i + N) l = win L i l := by
  unfold win
  apply List.map_congr_left
  intro k _
  rw [show i + N + k = i + k + N by omega, F.O.Lper]

theorem three_le (F : Fold N u L c) : 3 ≤ N := by
  have := F.s1
  have := F.s2
  omega

/-- `p(l) < 26 (l + 7) 25000^(l/22)` for the windows of the folded
cycle. -/
theorem count (F : Fold N u L c) (l : ℕ) :
    (((Finset.range N).image fun i => win L i l).card : ℝ) <
      26 * ((l : ℝ) + 7) * (25000 : ℝ) ^ ((l : ℝ) / 22) := by
  set Y : ℝ := 26 * (25000 : ℝ) ^ ((l : ℝ) / 22) with hYdef
  have hY0 : 0 ≤ Y := by positivity
  have hY22 : Y ^ 22 = 26 ^ 22 * 25000 ^ l := by
    rw [hYdef, mul_pow, ← Real.rpow_natCast ((25000 : ℝ) ^ ((l : ℝ) / 22)) 22,
      ← Real.rpow_mul (by norm_num)]
    congr 1
    rw [show (l : ℝ) / 22 * ((22 : ℕ) : ℝ) = (l : ℕ) by push_cast; ring, Real.rpow_natCast]
  have hdec : ∀ j, ((dec (bwin L j l) l).card : ℝ) < Y := by
    intro j
    have h := F.card_dec j l
    rw [← hY22] at h
    exact lt_of_pow_lt_pow_left₀ 22 hY0 h
  set Bset := (Finset.range N).image fun j => bwin L j l with hBset
  have hN3 := F.three_le
  have hsub : ((Finset.range N).image fun i => win L i l) ⊆ Bset.biUnion fun β => dec β l := by
    intro w hw
    rw [Finset.mem_image] at hw
    obtain ⟨i, hi, rfl⟩ := hw
    rw [Finset.mem_range] at hi
    obtain ⟨j, hj, hji⟩ : ∃ j, j < N ∧ win L i l = win L (j + 3) l := by
      by_cases h3 : 3 ≤ i
      · exact ⟨i - 3, by omega, by rw [show i - 3 + 3 = i by omega]⟩
      · exact ⟨i + N - 3, by omega, by rw [show i + N - 3 + 3 = i + N by omega, F.win_per]⟩
    rw [hji, Finset.mem_biUnion]
    exact ⟨bwin L j l, Finset.mem_image.mpr ⟨j, Finset.mem_range.mpr hj, rfl⟩, F.mem_dec j l⟩
  have hBcard : Bset.card ≤ l + 7 := by
    have hs : Bset ⊆ (Finset.range N).image fun t => gbits N (cdown N L) t (l + 6) := by
      intro β hβ
      rw [hBset, Finset.mem_image] at hβ
      obtain ⟨j, _, rfl⟩ := hβ
      rw [Finset.mem_image]
      exact ⟨rk N u j, Finset.mem_range.mpr (F.O.rk_lt j), (F.bwin_eq j l).symm⟩
    have h2 : 2 * cdown N L < N := by rw [F.hc]; exact F.s2
    exact (Finset.card_le_card hs).trans (card_gbits N _ _ (by omega) h2)
  have hne : Bset.Nonempty := ⟨bwin L 0 l, Finset.mem_image.mpr ⟨0, by simp; omega, rfl⟩⟩
  have h1 : (((Finset.range N).image fun i => win L i l).card : ℝ) ≤
      ∑ β ∈ Bset, ((dec β l).card : ℝ) := by
    have := (Finset.card_le_card hsub).trans Finset.card_biUnion_le
    exact_mod_cast this
  have h2 : ∑ β ∈ Bset, ((dec β l).card : ℝ) < ∑ β ∈ Bset, Y := by
    apply Finset.sum_lt_sum_of_nonempty hne
    intro β hβ
    rw [hBset, Finset.mem_image] at hβ
    obtain ⟨j, _, rfl⟩ := hβ
    exact hdec j
  rw [Finset.sum_const, nsmul_eq_mul] at h2
  have h3 : (Bset.card : ℝ) * Y ≤ ((l : ℝ) + 7) * Y := by
    apply mul_le_mul_of_nonneg_right _ hY0
    exact_mod_cast hBcard
  calc (((Finset.range N).image fun i => win L i l).card : ℝ) < ((l : ℝ) + 7) * Y := by linarith
    _ = 26 * ((l : ℝ) + 7) * (25000 : ℝ) ^ ((l : ℝ) / 22) := by rw [hYdef]; ring

end Fold

/-! ### The context bound and the spacing bound of a source -/

theorem row_unique {r s : Row} {a b : ℤ} (h1 : r.eqZ a b) (h2 : s.eqZ a b) : r = s := by
  cases r <;> cases s <;> simp only [Row.eqZ] at h1 h2 <;> first | rfl | omega

theorem width_ge {N : ℕ} (hN : 0 < N) {u : ℕ → ℤ} (hper : ∀ j, u (j + N) = u j) (a b : ℕ) :
    ((u a - u b : ℤ) : ℚ) ≤ width ((List.range N).map fun j => (u j : ℚ)) := by
  obtain ⟨p, q, _, _, ep, eq, hpq⟩ := extremes hN u
  rw [width, ep, eq]
  have ha := (hpq (a % N) (Nat.mod_lt _ hN)).2
  have hb := (hpq (b % N) (Nat.mod_lt _ hN)).1
  rw [← per_mod hper] at ha hb
  push_cast
  have ha' : (u a : ℚ) ≤ u p := by exact_mod_cast ha
  have hb' : (u q : ℚ) ≤ u b := by exact_mod_cast hb
  linarith

section Source

variable {H : ℕ} {x : ℕ → ℕ} {K : ℕ}

theorem context_eq {u : ℕ → ℤ} {L : ℕ → Row}
    (F : Fold (numVertices H x K) u L (countWord H x K wordR))
    (hfold : folded H x K = (List.range (numVertices H x K)).map fun j => (u j : ℚ))
    {L' : List Row} (hL' : IsRowWord H x K L') (i l : ℕ) :
    context L' i l = win L i l := by
  obtain ⟨hlen, hrow⟩ := hL'
  have hN := F.O.npos
  have hget : ∀ j, j < numVertices H x K → L'.getD j Row.P = L j := by
    intro j hj
    have h := hrow j hj
    rw [hfold, getD_map_range _ _ _ (Nat.mod_lt _ hN), getD_map_range _ _ _ hj,
      ← per_mod F.O.uper] at h
    exact row_unique ((Row.apply_eq_iff _ _ _).mp h.symm) (F.O.row j)
  unfold context win
  apply List.map_congr_left
  intro k _
  rw [hlen, hget _ (Nat.mod_lt _ hN), ← per_mod F.O.Lper]

theorem context_part (hC : OddCycle x K) (hR : ReturnWords H x) : contextBound H x K := by
  intro L' hL' l _
  obtain ⟨u, L, F, hfold⟩ := setup hC hR
  have e : contextCount L' l =
      ((Finset.range (numVertices H x K)).image fun i => win L i l).card := by
    unfold contextCount
    rw [hL'.1]
    congr 1
    apply Finset.image_congr
    intro i _
    exact context_eq F hfold hL' i l
  rw [e]
  exact F.count l

/-- `n > Q_t` gives a repeated context of length `22t`, hence
`Delta' ≥ 3^(53t)`. -/
theorem width_spacing (hC : OddCycle x K) (hR : ReturnWords H x) {t : ℕ}
    (hQ : Q t < numVertices H x K) : (3 : ℚ) ^ (53 * t) ≤ width (folded H x K) := by
  obtain ⟨u, L, F, hfold⟩ := setup hC hR
  have hcnt := F.count (22 * t)
  have e : (26 : ℝ) * (((22 * t : ℕ) : ℝ) + 7) * (25000 : ℝ) ^ (((22 * t : ℕ) : ℝ) / 22) =
      ((Q t : ℕ) : ℝ) := by
    rw [show ((22 * t : ℕ) : ℝ) / 22 = ((t : ℕ) : ℝ) by push_cast; ring, Real.rpow_natCast]
    simp only [Q]
    push_cast
    ring
  rw [e] at hcnt
  have hlt : ((Finset.range (numVertices H x K)).image fun i => win L i (22 * t)).card <
      (Finset.range (numVertices H x K)).card := by
    rw [Finset.card_range]
    have : ((Finset.range (numVertices H x K)).image fun i => win L i (22 * t)).card < Q t := by
      exact_mod_cast hcnt
    omega
  obtain ⟨i, hi, i', hi', hne, heq⟩ := Finset.exists_ne_map_eq_of_card_lt_of_maps_to hlt
    (fun i hi => Finset.mem_coe.mpr (Finset.mem_image.mpr ⟨i, Finset.mem_coe.mp hi, rfl⟩))
  rw [Finset.mem_range] at hi hi'
  have hmod : i % numVertices H x K ≠ i' % numVertices H x K := by
    rwa [Nat.mod_eq_of_lt hi, Nat.mod_eq_of_lt hi']
  have hsp := F.O.spacing hmod heq
  rw [wJ_win] at hsp
  have hdc : 9 * t ≤ dcount L i (22 * t) := by
    rw [F.O.dcount_eq F.cN i]
    have hs1 := F.s1
    rw [← F.hc] at hs1
    calc 9 * t ≤ 22 * t * cdown (numVertices H x K) L / numVertices H x K :=
          (Nat.le_div_iff_mul_le F.O.npos).mpr (by nlinarith)
      _ ≤ _ := Nat.div_le_div_right (by omega)
  have hpow : (3 : ℤ) ^ (53 * t) ≤ 3 ^ (2 * (22 * t) + dcount L i (22 * t)) :=
    pow_le_pow_right₀ (by norm_num) (by omega)
  have habs := hpow.trans hsp
  rw [hfold]
  rcases abs_cases (u (i + 22 * t) - u (i' + 22 * t)) with ⟨h1, _⟩ | ⟨h1, _⟩
  · have hw := width_ge F.O.npos F.O.uper (i + 22 * t) (i' + 22 * t)
    have : ((3 : ℤ) ^ (53 * t) : ℚ) ≤ ((u (i + 22 * t) - u (i' + 22 * t) : ℤ) : ℚ) := by
      exact_mod_cast (h1 ▸ habs)
    push_cast at this hw ⊢
    linarith
  · have hw := width_ge F.O.npos F.O.uper (i' + 22 * t) (i + 22 * t)
    have : ((3 : ℤ) ^ (53 * t) : ℚ) ≤ ((u (i' + 22 * t) - u (i + 22 * t) : ℤ) : ℚ) := by
      rw [h1] at habs
      exact_mod_cast (by linarith : (3 : ℤ) ^ (53 * t) ≤ u (i' + 22 * t) - u (i + 22 * t))
    push_cast at this hw ⊢
    linarith

/-- `n > Q_t` gives `2m > 27 * 3^(53t)`. -/
theorem min_spacing (hC : OddCycle x K) (hR : ReturnWords H x) {t : ℕ}
    (hQ : Q t < numVertices H x K) : 27 * 3 ^ (53 * t) < 2 * minState x := by
  have h1 := width_spacing hC hR hQ
  obtain ⟨_, _, ⟨_, _, _, _, _, _, _, hw⟩, _⟩ := Collatz.L2914.claim H x K hC hR
  have h2 : ((27 * 3 ^ (53 * t) : ℕ) : ℚ) < ((2 * minState x : ℕ) : ℚ) := by
    push_cast
    rw [lt_div_iff₀ (by norm_num)] at hw
    linarith
  exact_mod_cast h2

theorem spacing_part (hC : OddCycle x K) (hR : ReturnWords H x) : spacingBound H x K := by
  intro t _ hQ
  refine ⟨width_spacing hC hR hQ, ?_⟩
  have h := min_spacing hC hR hQ
  have h2 : ((27 * 3 ^ (53 * t) : ℕ) : ℚ) < ((2 * minState x : ℕ) : ℚ) := by exact_mod_cast h
  push_cast at h2
  linarith

end Source

/-! ### The large-period minimum bound -/

theorem Q_mono {a b : ℕ} (h : a ≤ b) : Q a ≤ Q b := by
  unfold Q
  apply Nat.mul_le_mul (Nat.mul_le_mul_left _ (by omega))
  exact Nat.pow_le_pow_right (by norm_num) h

/-- The greatest `t` with `Q_t < n`: `Q_t < n ≤ Q_(t+1)`. -/
theorem exists_band {n s : ℕ} (hs : Q s < n) :
    ∃ t, s ≤ t ∧ Q t < n ∧ n ≤ Q (t + 1) := by
  have hex : ∃ t, n ≤ Q (t + 1) := by
    refine ⟨n, ?_⟩
    have h1 : n < 25000 ^ (n + 1) := (Nat.lt_pow_self (by norm_num)).trans
      (Nat.pow_lt_pow_right (by norm_num) (by omega))
    unfold Q
    have h2 : 25000 ^ (n + 1) ≤ 26 * (22 * (n + 1) + 7) * 25000 ^ (n + 1) :=
      Nat.le_mul_of_pos_left _ (by positivity)
    omega
  classical
  refine ⟨Nat.find hex, ?_, ?_, Nat.find_spec hex⟩
  · by_contra h
    push Not at h
    have := Nat.find_spec hex
    have := Q_mono (show Nat.find hex + 1 ≤ s by omega)
    omega
  · rcases Nat.eq_zero_or_pos (Nat.find hex) with h0 | h0
    · have := Q_mono (show Nat.find hex ≤ s by omega)
      omega
    · have := Nat.find_min hex (show Nat.find hex - 1 < Nat.find hex by omega)
      rw [show Nat.find hex - 1 + 1 = Nat.find hex by omega] at this
      omega

theorem tail_step {A B P : ℕ} (h1 : 2 ^ 11 * B ≤ 3 ^ 11 * A) (ih : 4 * A < 729 * P) :
    4 * B < 729 * (P * 128) := by
  norm_num at h1
  omega

theorem tail_ineq : ∀ t, 48 ≤ t → 4 * (26 * (22 * t + 29) * 25000) ^ 11 < 729 * 128 ^ t := by
  intro t ht
  induction t, ht using Nat.le_induction with
  | base => decide +kernel
  | succ t _ ih =>
    have h1 : (2 * (26 * (22 * (t + 1) + 29) * 25000)) ^ 11 ≤
        (3 * (26 * (22 * t + 29) * 25000)) ^ 11 :=
      Nat.pow_le_pow_left (by omega) 11
    rw [mul_pow, mul_pow 3] at h1
    rw [pow_succ]
    exact tail_step h1 ih

theorem large_aux {n m A Z T P : ℕ} (h4 : P * Z ≤ T) (h5 : 4 * A < 729 * P)
    (h6 : 729 * T < (2 * m) ^ 2) (h7 : n ^ 11 ≤ A * Z) (hZ : 0 < Z) : n ^ 11 < m ^ 2 := by
  have h8 : 4 * A * Z < 729 * P * Z := Nat.mul_lt_mul_of_pos_right h5 hZ
  have h9 : 729 * P * Z ≤ 729 * T := by
    rw [mul_assoc]
    exact Nat.mul_le_mul_left _ h4
  have h10 : (2 * m) ^ 2 = 4 * m ^ 2 := by ring
  nlinarith

section Source

variable {H : ℕ} {x : ℕ → ℕ} {K : ℕ}

/-- `n ≥ N0` gives `m^2 > n^11`. -/
theorem large_nat (hC : OddCycle x K) (hR : ReturnWords H x) (h : N0 ≤ numVertices H x K) :
    numVertices H x K ^ 11 < minState x ^ 2 := by
  have h48 : Q 48 < numVertices H x K := by
    have : Q 48 < N0 := by decide +kernel
    omega
  obtain ⟨t, ht, hQt, hQt1⟩ := exists_band h48
  have hm := min_spacing hC hR hQt
  have h3 : 128 * 25000 ^ 11 < 3 ^ 106 := by decide +kernel
  have h4 : 128 ^ t * 25000 ^ (11 * t) ≤ 3 ^ (106 * t) := by
    have := Nat.pow_le_pow_left h3.le t
    rwa [mul_pow, ← pow_mul, ← pow_mul] at this
  have h5 := tail_ineq t (by omega)
  have h6 : 729 * 3 ^ (106 * t) < (2 * minState x) ^ 2 := by
    have := Nat.pow_lt_pow_left hm (show 2 ≠ 0 by norm_num)
    rwa [mul_pow, ← pow_mul, show 53 * t * 2 = 106 * t by ring,
      show (27 : ℕ) ^ 2 = 729 by norm_num] at this
  have h7 : numVertices H x K ^ 11 ≤ (26 * (22 * t + 29) * 25000) ^ 11 * 25000 ^ (11 * t) := by
    have e : Q (t + 1) = 26 * (22 * t + 29) * 25000 * 25000 ^ t := by
      unfold Q
      rw [show 22 * (t + 1) + 7 = 22 * t + 29 by ring, pow_succ]
      ring
    have := Nat.pow_le_pow_left hQt1 11
    rwa [e, mul_pow, ← pow_mul, mul_comm t 11] at this
  exact large_aux h4 h5 h6 h7 (by positivity)

theorem large_part (hC : OddCycle x K) (hR : ReturnWords H x) : largeBound H x K := by
  intro h
  have h1 := large_nat hC hR h
  have h2 : ((numVertices H x K : ℝ) ^ ((11 : ℝ) / 2)) ^ 2 < (minState x : ℝ) ^ 2 := by
    rw [← Real.rpow_natCast ((numVertices H x K : ℝ) ^ ((11 : ℝ) / 2)) 2,
      ← Real.rpow_mul (by positivity)]
    rw [show (11 : ℝ) / 2 * ((2 : ℕ) : ℝ) = ((11 : ℕ) : ℝ) by norm_num, Real.rpow_natCast]
    exact_mod_cast h1
  exact lt_of_pow_lt_pow_left₀ 2 (by positivity) h2

end Source

/-! ### Exact logarithm intervals -/

/-- `sum_(j<k) floor(S / ((2j+1) B^(2j+1)))`. -/
def sumLo (S B : ℕ) : ℕ → ℕ
  | 0 => 0
  | j + 1 => sumLo S B j + S / ((2 * j + 1) * B ^ (2 * j + 1))

/-- The lower numerator of `log((B+1)/(B-1)) = 2 atanh(1/B)` at scale
`S` with `R` series terms. -/
def logLo (S B R : ℕ) : ℕ := 2 * sumLo S B R

/-- The upper numerator: the rounding errors and the geometric tail. -/
def logHi (S B R : ℕ) : ℕ := logLo S B R + 2 * R + (4 * S / B ^ (2 * R + 1) + 1)

theorem sumLo_eq (S B k : ℕ) :
    sumLo S B k = ∑ j ∈ Finset.range k, S / ((2 * j + 1) * B ^ (2 * j + 1)) := by
  induction k with
  | zero => rfl
  | succ k ih => rw [sumLo, ih, Finset.sum_range_succ]

theorem nat_div_lt (a b : ℕ) (hb : 0 < b) : (a : ℝ) / b < ((a / b : ℕ) : ℝ) + 1 := by
  have h := Nat.lt_div_mul_add (a := a) hb
  have h' : (a : ℝ) < ((a / b : ℕ) : ℝ) * b + b := by exact_mod_cast h
  rw [div_lt_iff₀ (by exact_mod_cast hb)]
  linarith

/-- `logLo / S ≤ log((B+1)/(B-1)) ≤ logHi / S` for `B ≥ 2`. -/
theorem log_bounds (S B R : ℕ) (hB : 2 ≤ B) :
    (logLo S B R : ℝ) ≤ S * (Real.log (1 + 1 / B) - Real.log (1 - 1 / B)) ∧
      S * (Real.log (1 + 1 / B) - Real.log (1 - 1 / B)) ≤ logHi S B R := by
  have hBr : (2 : ℝ) ≤ B := by exact_mod_cast hB
  have hx0 : (0 : ℝ) < 1 / B := by positivity
  have hx1 : |(1 : ℝ) / B| < 1 := by
    rw [abs_of_pos hx0, div_lt_one (by linarith)]
    linarith
  have hf := Real.hasSum_log_sub_log_of_abs_lt_one hx1
  set f := fun k : ℕ => (2 : ℝ) * (1 / (2 * k + 1)) * (1 / (B : ℝ)) ^ (2 * k + 1) with hfdef
  have hS : (0 : ℝ) ≤ S := by positivity
  have hfk : ∀ k : ℕ, (S : ℝ) * f k =
      2 * ((S : ℝ) / ((((2 * k + 1) * B ^ (2 * k + 1) : ℕ)) : ℝ)) := by
    intro k
    simp only [hfdef]
    rw [one_div_pow]
    push_cast
    field_simp
  have hf0 : ∀ k, 0 ≤ f k := fun k => by simp only [hfdef]; positivity
  have hd0 : ∀ k : ℕ, 0 < (2 * k + 1) * B ^ (2 * k + 1) := fun k => by positivity
  constructor
  · have h1 := sum_le_hasSum (Finset.range R) (fun i _ => hf0 i) hf
    have h2 : (logLo S B R : ℝ) ≤ S * ∑ k ∈ Finset.range R, f k := by
      rw [logLo, sumLo_eq, Nat.cast_mul, Nat.cast_sum, Finset.mul_sum, Finset.mul_sum]
      apply Finset.sum_le_sum
      intro k _
      rw [hfk k]
      have := Nat.cast_div_le (α := ℝ) (m := S) (n := (2 * k + 1) * B ^ (2 * k + 1))
      push_cast at this ⊢
      linarith
    exact h2.trans (mul_le_mul_of_nonneg_left h1 hS)
  · have ht := (hasSum_nat_add_iff' R).mpr hf
    set x : ℝ := 1 / B with hxdef
    have hx2 : x ^ 2 ≤ 1 / 4 := by
      rw [hxdef, div_pow, one_pow, div_le_div_iff₀ (by positivity) (by norm_num)]
      nlinarith
    have hg := (hasSum_geometric_of_lt_one (r := x ^ 2) (by positivity) (by nlinarith)).mul_left
      (2 * x ^ (2 * R + 1))
    have htail := hasSum_le (fun k => by
      show f (k + R) ≤ 2 * x ^ (2 * R + 1) * (x ^ 2) ^ k
      simp only [hfdef]
      have e : x ^ (2 * (k + R) + 1) = x ^ (2 * R + 1) * (x ^ 2) ^ k := by
        rw [← pow_mul, ← pow_add]
        congr 1
        ring
      rw [e]
      have hc : 1 / (2 * ((k + R : ℕ) : ℝ) + 1) ≤ 1 := by
        rw [div_le_one (by positivity)]
        have : (0 : ℝ) ≤ ((k + R : ℕ) : ℝ) := by positivity
        linarith
      have hX : 0 ≤ x ^ (2 * R + 1) * (x ^ 2) ^ k := by positivity
      nlinarith) ht hg
    have hgeo : 2 * x ^ (2 * R + 1) * (1 - x ^ 2)⁻¹ ≤ 4 * x ^ (2 * R + 1) := by
      have h1 : (1 - x ^ 2)⁻¹ ≤ 2 := by
        rw [inv_le_comm₀ (by linarith) (by norm_num)]
        linarith
      have : 0 ≤ x ^ (2 * R + 1) := by positivity
      nlinarith
    have hsum : (S : ℝ) * ∑ k ∈ Finset.range R, f k ≤ 2 * sumLo S B R + 2 * R := by
      rw [sumLo_eq, Finset.mul_sum, Nat.cast_sum, Finset.mul_sum]
      have : (2 * R : ℝ) = ∑ k ∈ Finset.range R, (2 : ℝ) := by simp; ring
      rw [this, ← Finset.sum_add_distrib]
      apply Finset.sum_le_sum
      intro k _
      rw [hfk k]
      have := nat_div_lt S _ (hd0 k)
      linarith
    have htl : (S : ℝ) * (4 * x ^ (2 * R + 1)) ≤ ((4 * S / B ^ (2 * R + 1) : ℕ) : ℝ) + 1 := by
      have := nat_div_lt (4 * S) (B ^ (2 * R + 1)) (by positivity)
      have e : (S : ℝ) * (4 * x ^ (2 * R + 1)) = ((4 * S : ℕ) : ℝ) / ((B ^ (2 * R + 1) : ℕ) : ℝ) := by
        rw [hxdef, one_div_pow]
        push_cast
        field_simp
      linarith
    have hsplit : Real.log (1 + x) - Real.log (1 - x) =
        ∑ k ∈ Finset.range R, f k + (Real.log (1 + x) - Real.log (1 - x) -
          ∑ k ∈ Finset.range R, f k) := by ring
    rw [hsplit, mul_add, logHi, logLo]
    have := mul_le_mul_of_nonneg_left (htail.trans hgeo) hS
    push_cast
    linarith

theorem log_two_eq : Real.log (1 + 1 / ((3 : ℕ) : ℝ)) - Real.log (1 - 1 / ((3 : ℕ) : ℝ)) =
    Real.log 2 := by
  rw [← Real.log_div (by norm_num) (by norm_num)]
  norm_num

theorem log_three_eq : Real.log (1 + 1 / ((2 : ℕ) : ℝ)) - Real.log (1 - 1 / ((2 : ℕ) : ℝ)) =
    Real.log 3 := by
  rw [← Real.log_div (by norm_num) (by norm_num)]
  norm_num

/-! ### The finite continued-fraction certificate -/

/-- The scale `S = 2^2048` of the logarithm intervals. -/
def scale : ℕ := 2 ^ 2048

/-- The number `R = 1056` of series terms. -/
def nTerms : ℕ := 1056

/-- `lo2 / S ≤ log 2`. -/
def lo2 : ℕ := logLo scale 3 nTerms

/-- `log 2 ≤ hi2 / S`. -/
def hi2 : ℕ := logHi scale 3 nTerms

/-- `lo3 / S ≤ log 3`. -/
def lo3 : ℕ := logLo scale 2 nTerms

/-- `log 3 ≤ hi3 / S`. -/
def hi3 : ℕ := logHi scale 2 nTerms

theorem scale_pos : (0 : ℝ) < scale := by
  unfold scale
  positivity

theorem log2_lo : (lo2 : ℝ) ≤ scale * Real.log 2 := by
  have := (log_bounds scale 3 nTerms (by norm_num)).1
  rwa [log_two_eq] at this

theorem log2_hi : (scale : ℝ) * Real.log 2 ≤ hi2 := by
  have := (log_bounds scale 3 nTerms (by norm_num)).2
  rwa [log_two_eq] at this

theorem log3_lo : (lo3 : ℝ) ≤ scale * Real.log 3 := by
  have := (log_bounds scale 2 nTerms (by norm_num)).1
  rwa [log_three_eq] at this

theorem log3_hi : (scale : ℝ) * Real.log 3 ≤ hi3 := by
  have := (log_bounds scale 2 nTerms (by norm_num)).2
  rwa [log_three_eq] at this

/-- The continued-fraction pairs `(p_k, q_k)` of the rational interval
`[ln/ld, rn/rd]`, until `q_k > 3 N0`. -/
def cfList : ℕ → ℕ → ℕ → ℕ → ℕ → ℕ → ℕ → ℕ → ℕ → List (ℕ × ℕ)
  | 0, _, _, _, _, _, _, _, _ => []
  | fuel + 1, ln, ld, rn, rd, pm2, pm1, qm2, qm1 =>
    let a := ln / ld
    let p := a * pm1 + pm2
    let q := a * qm1 + qm2
    if 3 * N0 < q then [(p, q)]
    else (p, q) :: cfList fuel rd (rn - a * rd) ld (ln - a * ld) pm1 p qm1 q

/-- The certificate: the pairs of `[lo3/hi2, hi3/lo2]`, an interval
containing `log_2 3`. -/
def cert : List (ℕ × ℕ) :=
  cfList 500 lo3 hi2 hi3 lo2 0 1 1 0

/-- `p/q` certified above `log_2 3`. -/
def isUp (a : ℕ × ℕ) : Bool :=
  decide (a.2 * hi3 < a.1 * lo2)

/-- `p/q` certified below `log_2 3`. -/
def isLow (a : ℕ × ℕ) : Bool :=
  decide (a.1 * hi2 < a.2 * lo3)

/-- The greatest `t < 60` with `Q_t < n` (`0` if none). -/
def tsel (n : ℕ) : ℕ :=
  ((List.range 60).filter fun t => decide (Q t < n)).length - 1

/-- The check of one upper pair `(A, K)`: when its `n = 2K - A` and
`c = 2A - 3K` lie in the band, the defect bound (12) holds. -/
def candOK (a : ℕ × ℕ) : Bool :=
  if isUp a && decide (36000000 < 2 * a.2 - a.1) && decide (2 * a.2 - a.1 ≤ N0) &&
      decide (9 * (2 * a.2 - a.1) < 22 * (2 * a.1 - 3 * a.2)) &&
      decide (2 * (2 * a.1 - 3 * a.2) < 2 * a.2 - a.1) then
    decide (1 ≤ tsel (2 * a.2 - a.1)) && decide (Q (tsel (2 * a.2 - a.1)) < 2 * a.2 - a.1) &&
      decide (2 * a.2 * scale <
        (a.1 * lo2 - a.2 * hi3) * 81 * 3 ^ (53 * tsel (2 * a.2 - a.1)))
  else true

/-- Consecutive pairs: unimodular, and on opposite sides of
`log_2 3`. -/
def pairOK (a b : ℕ × ℕ) : Bool :=
  (decide (a.1 * b.2 + 1 = b.1 * a.2) || decide (b.1 * a.2 + 1 = a.1 * b.2)) &&
    ((isUp a && isLow b) || (isLow a && isUp b))

/-- Every pair passes `candOK` and every consecutive pair passes
`pairOK`. -/
def chainOK : List (ℕ × ℕ) → Bool
  | [] => true
  | [a] => candOK a
  | a :: b :: rest => candOK a && pairOK a b && chainOK (b :: rest)

/-- The denominator of the last pair. -/
def lastQ : List (ℕ × ℕ) → ℕ
  | [] => 0
  | [a] => a.2
  | _ :: b :: rest => lastQ (b :: rest)

/-- The whole certificate check. -/
def certOK : Bool :=
  match cert with
  | [] => false
  | a :: rest => decide (a = (1, 1)) && chainOK (a :: rest) && decide (3 * N0 < lastQ (a :: rest))

theorem certOK_eq : certOK = true := by
  decide +kernel

theorem chain_find : ∀ (l : List (ℕ × ℕ)) (a : ℕ × ℕ) (K : ℕ), chainOK (a :: l) = true →
    a.2 ≤ K → K < lastQ (a :: l) →
      ∃ p q, pairOK p q = true ∧ candOK p = true ∧ p.2 ≤ K ∧ K < q.2 := by
  intro l
  induction l with
  | nil =>
    intro a K _ h1 h2
    simp only [lastQ] at h2
    omega
  | cons b l ih =>
    intro a K h h1 h2
    simp only [chainOK, Bool.and_eq_true] at h
    obtain ⟨⟨hc, hp⟩, hr⟩ := h
    by_cases hb : K < b.2
    · exact ⟨a, b, hp, hc, h1, hb⟩
    · exact ih b K hr (by omega) h2

theorem cert_find (K : ℕ) (hK1 : 1 ≤ K) (hK : K ≤ 3 * N0) :
    ∃ p q, pairOK p q = true ∧ candOK p = true ∧ p.2 ≤ K ∧ K < q.2 := by
  have h := certOK_eq
  unfold certOK at h
  generalize cert = l at h
  match l, h with
  | a :: rest, h =>
    simp only [Bool.and_eq_true, decide_eq_true_eq] at h
    obtain ⟨⟨ha, hc⟩, hl⟩ := h
    subst ha
    exact chain_find rest (1, 1) K hc hK1 (by omega)

theorem isUp_spec {a : ℕ × ℕ} (h : isUp a = true) :
    (a.2 : ℝ) * Real.log 3 < a.1 * Real.log 2 := by
  simp only [isUp, decide_eq_true_eq] at h
  have h' : ((a.2 * hi3 : ℕ) : ℝ) < ((a.1 * lo2 : ℕ) : ℝ) := by exact_mod_cast h
  push_cast at h'
  have h1 := mul_le_mul_of_nonneg_left log3_hi (Nat.cast_nonneg (α := ℝ) a.2)
  have h2 := mul_le_mul_of_nonneg_left log2_lo (Nat.cast_nonneg (α := ℝ) a.1)
  have h3 : (scale : ℝ) * (a.2 * Real.log 3) < scale * (a.1 * Real.log 2) :=
    calc (scale : ℝ) * (a.2 * Real.log 3) = a.2 * (scale * Real.log 3) := mul_left_comm _ _ _
      _ ≤ a.2 * hi3 := h1
      _ < a.1 * lo2 := h'
      _ ≤ a.1 * (scale * Real.log 2) := h2
      _ = scale * (a.1 * Real.log 2) := mul_left_comm _ _ _
  exact lt_of_mul_lt_mul_left h3 scale_pos.le

theorem isLow_spec {a : ℕ × ℕ} (h : isLow a = true) :
    (a.1 : ℝ) * Real.log 2 < a.2 * Real.log 3 := by
  simp only [isLow, decide_eq_true_eq] at h
  have h' : ((a.1 * hi2 : ℕ) : ℝ) < ((a.2 * lo3 : ℕ) : ℝ) := by exact_mod_cast h
  push_cast at h'
  have h1 := mul_le_mul_of_nonneg_left log2_hi (Nat.cast_nonneg (α := ℝ) a.1)
  have h2 := mul_le_mul_of_nonneg_left log3_lo (Nat.cast_nonneg (α := ℝ) a.2)
  have h3 : (scale : ℝ) * (a.1 * Real.log 2) < scale * (a.2 * Real.log 3) :=
    calc (scale : ℝ) * (a.1 * Real.log 2) = a.1 * (scale * Real.log 2) := mul_left_comm _ _ _
      _ ≤ a.1 * hi2 := h1
      _ < a.2 * lo3 := h'
      _ ≤ a.2 * (scale * Real.log 3) := h2
      _ = scale * (a.2 * Real.log 3) := mul_left_comm _ _ _
  exact lt_of_mul_lt_mul_left h3 scale_pos.le

/-! ### Legendre's criterion through a unimodular pair -/

/-- If `p/q` and `p'/q'` are unimodular, lie on opposite sides of
`alpha / beta`, and `q ≤ K < q'`, then a fraction `A/K` with
`2K |K alpha - A beta| < beta` equals `p/q`. -/
theorem lattice {α β : ℝ} (hβ : 0 < β) {A K p q p' q' : ℤ} (hq : 0 ≤ q) (hqK : q ≤ K)
    (hKq : K < q') (hdet : p * q' - p' * q = 1 ∨ p * q' - p' * q = -1)
    (hside : (q * α - p * β) * (q' * α - p' * β) < 0)
    (happ : 2 * K * |K * α - A * β| < β) : A * q = p * K := by
  by_contra hne
  obtain ⟨d, hd, hd2⟩ : ∃ d : ℤ, p * q' - p' * q = d ∧ d * d = 1 := by
    rcases hdet with h | h <;> exact ⟨_, h, by norm_num⟩
  set u := d * (A * q' - p' * K) with hu
  set v := d * (p * K - A * q) with hv
  have hA : u * p + v * p' = A := by
    have : u * p + v * p' = d * d * A := by rw [hu, hv, ← hd]; ring
    rw [this, hd2, one_mul]
  have hK : u * q + v * q' = K := by
    have : u * q + v * q' = d * d * K := by rw [hu, hv, ← hd]; ring
    rw [this, hd2, one_mul]
  have hv0 : v ≠ 0 := by
    intro h0
    rw [hv] at h0
    rcases mul_eq_zero.mp h0 with h | h
    · rw [h] at hd2
      norm_num at hd2
    · exact hne (by linarith)
  have hu0 : u ≠ 0 := by
    intro h0
    rw [h0, zero_mul, zero_add] at hK
    rcases lt_or_gt_of_ne hv0 with h | h
    · nlinarith
    · nlinarith
  have huv : u * v < 0 := by
    rcases lt_or_gt_of_ne hu0 with h1 | h1 <;> rcases lt_or_gt_of_ne hv0 with h2 | h2
    · nlinarith
    · nlinarith
    · nlinarith
    · nlinarith
  have hKr : ((K : ℝ) * α - A * β) = (u : ℝ) * (q * α - p * β) + v * (q' * α - p' * β) := by
    have e1 : ((A : ℤ) : ℝ) = ((u * p + v * p' : ℤ) : ℝ) := by rw [hA]
    have e2 : ((K : ℤ) : ℝ) = ((u * q + v * q' : ℤ) : ℝ) := by rw [hK]
    rw [e1, e2]
    push_cast
    ring
  have huv' : ((u : ℝ) * v) < 0 := by exact_mod_cast huv
  have hu1 : (1 : ℝ) ≤ |(u : ℝ)| := by
    have : (1 : ℤ) ≤ |u| := Int.one_le_abs hu0
    exact_mod_cast this
  have hge : |(q : ℝ) * α - p * β| ≤ |(K : ℝ) * α - A * β| := by
    rw [hKr]
    set δ := (q : ℝ) * α - p * β
    set δ' := (q' : ℝ) * α - p' * β
    have hprod : 0 < ((u : ℝ) * δ) * (v * δ') := by
      have : ((u : ℝ) * δ) * (v * δ') = (u * v) * (δ * δ') := by ring
      rw [this]
      exact mul_pos_of_neg_of_neg huv' hside
    have h1 : |(u : ℝ) * δ| ≤ |(u : ℝ) * δ + v * δ'| := by
      rcases le_or_gt 0 ((u : ℝ) * δ) with h | h
      · have h' : 0 < (v : ℝ) * δ' := by
          rcases lt_or_eq_of_le h with h | h
          · exact pos_of_mul_pos_right hprod h.le
          · rw [← h, zero_mul] at hprod
            exact absurd hprod (lt_irrefl 0)
        rw [abs_of_nonneg h, abs_of_pos (by linarith)]
        linarith
      · have h' : (v : ℝ) * δ' < 0 := by
          by_contra hc
          push Not at hc
          nlinarith
        rw [abs_of_neg h, abs_of_neg (by linarith)]
        linarith
    have h2 : |δ| ≤ |(u : ℝ) * δ| := by
      rw [abs_mul]
      nlinarith [abs_nonneg δ]
    linarith
  have hid : β * ((p * K - A * q : ℤ) : ℝ) =
      (q : ℝ) * ((K : ℝ) * α - A * β) - K * ((q : ℝ) * α - p * β) := by
    push_cast
    ring
  have hqr : (0 : ℝ) ≤ q := by exact_mod_cast hq
  have hqKr : (q : ℝ) ≤ K := by exact_mod_cast hqK
  have hbound : β * |((p * K - A * q : ℤ) : ℝ)| < β := by
    rw [← abs_of_pos hβ, ← abs_mul, abs_of_pos hβ, hid]
    calc |(q : ℝ) * ((K : ℝ) * α - A * β) - K * ((q : ℝ) * α - p * β)|
        ≤ |(q : ℝ) * ((K : ℝ) * α - A * β)| + |(K : ℝ) * ((q : ℝ) * α - p * β)| :=
          abs_sub _ _
      _ = q * |(K : ℝ) * α - A * β| + K * |(q : ℝ) * α - p * β| := by
          rw [abs_mul, abs_mul, abs_of_nonneg hqr, abs_of_nonneg (hqr.trans hqKr)]
      _ ≤ K * |(K : ℝ) * α - A * β| + K * |(K : ℝ) * α - A * β| := by
          apply add_le_add
          · exact mul_le_mul_of_nonneg_right hqKr (abs_nonneg _)
          · exact mul_le_mul_of_nonneg_left hge (hqr.trans hqKr)
      _ = 2 * K * |(K : ℝ) * α - A * β| := by ring
      _ < β := happ
  have h1 : |((p * K - A * q : ℤ) : ℝ)| < 1 := by
    by_contra hc
    push Not at hc
    nlinarith
  have h2 : p * K - A * q = 0 := by
    have : |p * K - A * q| < 1 := by
      have : ((|p * K - A * q| : ℤ) : ℝ) < 1 := by push_cast; exact_mod_cast h1
      exact_mod_cast this
    exact Int.abs_lt_one_iff.mp this
  exact hne (by linarith)

/-! ### Positive unit forcing -/

section Source

variable {H : ℕ} {x : ℕ → ℕ} {K : ℕ}

theorem minState_pos (hC : OddCycle x K) : 1 ≤ minState x := by
  obtain ⟨i, hi⟩ : minState x ∈ Set.range x := Nat.sInf_mem (Set.range_nonempty x)
  rw [← hi]
  exact (hC.odd i).pos

/-- `0 < Lambda = F log 2 - K log 3 ≤ K / (3m)`. -/
theorem defect (hC : OddCycle x K) :
    0 < (totalExpo x K : ℝ) * Real.log 2 - K * Real.log 3 ∧
      ((totalExpo x K : ℝ) * Real.log 2 - K * Real.log 3) * (3 * minState x) ≤ K := by
  obtain ⟨hlow, hupm⟩ := unit_forcing hC
  have hup := hupm (minState x) (fun i => Nat.sInf_le ⟨i, rfl⟩)
  have hm1 := minState_pos hC
  have hmr : (0 : ℝ) < minState x := by exact_mod_cast hm1
  have hKr : (0 : ℝ) ≤ K := by positivity
  have hlow' : (K : ℝ) * Real.log 3 < totalExpo x K * Real.log 2 := by
    have h1 : ((3 : ℝ) ^ K) < 2 ^ totalExpo x K := by exact_mod_cast hlow
    have h2 := Real.log_lt_log (by positivity) h1
    rwa [Real.log_pow, Real.log_pow] at h2
  have hup' : (totalExpo x K : ℝ) * Real.log 2 + K * Real.log (minState x) ≤
      K * Real.log (3 * minState x + 1) := by
    have h1 : ((2 : ℝ) ^ totalExpo x K * (minState x : ℝ) ^ K) ≤ (3 * (minState x : ℝ) + 1) ^ K := by
      exact_mod_cast hup
    have h2 := Real.log_le_log (by positivity) h1
    rwa [Real.log_mul (by positivity) (by positivity), Real.log_pow, Real.log_pow,
      Real.log_pow] at h2
  have hl : Real.log (3 * minState x + 1) ≤
      Real.log 3 + Real.log (minState x) + 1 / (3 * minState x) := by
    have h1 : Real.log ((3 * minState x + 1) / (3 * minState x)) ≤
        (3 * minState x + 1) / (3 * minState x) - 1 :=
      Real.log_le_sub_one_of_pos (by positivity)
    rw [Real.log_div (by positivity) (by positivity),
      Real.log_mul (by norm_num) (by positivity)] at h1
    have h3 : (3 * (minState x : ℝ) + 1) / (3 * minState x) - 1 = 1 / (3 * minState x) := by
      field_simp
      ring
    linarith
  refine ⟨by linarith, ?_⟩
  have h4 : (totalExpo x K : ℝ) * Real.log 2 - K * Real.log 3 ≤ K * (1 / (3 * minState x)) := by
    nlinarith
  calc ((totalExpo x K : ℝ) * Real.log 2 - K * Real.log 3) * (3 * minState x)
      ≤ K * (1 / (3 * minState x)) * (3 * minState x) :=
        mul_le_mul_of_nonneg_right h4 (by positivity)
    _ = K := by field_simp

/-! ### The band exclusion -/

/-- `(27/2) 3^(53t) > (25/4) Q_(t+1)^2` for `1 ≤ t < 50`. -/
theorem band_check : ∀ t, t < 50 → 1 ≤ t → 25 * Q (t + 1) ^ 2 < 54 * 3 ^ (53 * t) := by
  decide +kernel

/-- Equal reduced fractions `A/K = p/q` have equal terms. -/
theorem coprime_eq {A K p q : ℕ} (hK : 0 < K) (h : A * q = p * K) (hAK : Nat.gcd A K = 1)
    (hpq : Nat.gcd p q = 1) : p = A ∧ q = K := by
  have h1 : K ∣ q * A := ⟨p, by rw [mul_comm q A, h, mul_comm]⟩
  have h2 : K ∣ q := (Nat.Coprime.symm hAK).dvd_of_dvd_mul_right h1
  have h3 : q ∣ K * p := ⟨A, by rw [mul_comm K p, ← h, mul_comm]⟩
  have h4 : q ∣ K := (Nat.Coprime.symm hpq).dvd_of_dvd_mul_right h3
  have hq : q = K := Nat.dvd_antisymm h4 h2
  subst hq
  exact ⟨(Nat.eq_of_mul_eq_mul_right hK h).symm, rfl⟩

/-- A unimodular pair has reduced terms. -/
theorem det_coprime {p q p' q' : ℕ} (h : p * q' + 1 = p' * q ∨ p' * q + 1 = p * q') :
    Nat.gcd p q = 1 := by
  have hp := Nat.gcd_dvd_left p q
  have hq := Nat.gcd_dvd_right p q
  have h1 : Nat.gcd p q ∣ p * q' := Dvd.dvd.mul_right hp q'
  have h2 : Nat.gcd p q ∣ p' * q := Dvd.dvd.mul_left hq p'
  rcases h with h | h
  · rw [← h] at h2
    exact Nat.dvd_one.mp ((Nat.dvd_add_right h1).mp h2)
  · rw [← h] at h1
    exact Nat.dvd_one.mp ((Nat.dvd_add_right h2).mp h1)

/-- The defect bound (12) against the spacing: `Lambda S ≥ X` with
`2 K S < 81 X 3^(53t)` contradicts `3 m Lambda ≤ K` and
`2m > 27 * 3^(53t)`. -/
theorem band_contra {S Λ P K m X : ℝ} (hS : 0 < S) (hΛ : Λ * (3 * m) ≤ K) (hΛ0 : 0 < Λ)
    (hlo : X ≤ S * Λ) (h12 : 2 * K * S < X * 81 * P) (hm : 27 * P < 2 * m) (hP : 0 < P) :
    False := by
  have h1 : 2 * K * S < S * (Λ * 81 * P) := by nlinarith
  have h2 : 2 * K < Λ * 81 * P := by
    rw [mul_comm (2 * K)] at h1
    exact lt_of_mul_lt_mul_left h1 hS.le
  nlinarith

theorem band_part (hC : OddCycle x K) (hR : ReturnWords H x) : bandExclusion H x K := by
  rintro ⟨hn1, hn2⟩
  obtain ⟨u, L, F, _⟩ := setup hC hR
  obtain ⟨_, _, ⟨hK, hF, _, hgcd, _, _, _, _⟩, _⟩ := Collatz.L2914.claim H x K hC hR
  have hs1 := F.s1
  have hs2 := F.s2
  obtain ⟨hΛ0, hΛ⟩ := defect hC
  have hm1 := minState_pos hC
  -- the band `Q_t < n ≤ Q_(t+1)`
  have hQ1 : Q 1 < numVertices H x K := by
    have : Q 1 < 36000000 := by decide
    omega
  obtain ⟨t, ht1, hQt, hQt1⟩ := exists_band hQ1
  have ht50 : t < 50 := by
    by_contra h
    have h1 := Q_mono (show 50 ≤ t by omega)
    have h2 : N0 < Q 50 := by decide +kernel
    omega
  have hm := min_spacing hC hR hQt
  have hb := band_check t ht50 ht1
  have hn2' : 25 * numVertices H x K ^ 2 ≤ 25 * Q (t + 1) ^ 2 :=
    Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hQt1 2)
  have hKm : K ^ 2 < minState x := by
    have h1 : 2 * K < 5 * numVertices H x K := by omega
    have h2 : (2 * K) ^ 2 < (5 * numVertices H x K) ^ 2 := Nat.pow_lt_pow_left h1 (by norm_num)
    have h3 : 54 * 3 ^ (53 * t) < 4 * minState x := by omega
    nlinarith
  -- the Legendre condition `2K |K log 3 - F log 2| < log 2`
  have hKmr : (K : ℝ) ^ 2 < minState x := by exact_mod_cast hKm
  have hmr : (0 : ℝ) < minState x := by exact_mod_cast hm1
  have hl2 : (2 / 3 : ℝ) < Real.log 2 := by
    have := Real.log_two_gt_d9
    linarith
  have happ : 2 * ((K : ℤ) : ℝ) * |((K : ℤ) : ℝ) * Real.log 3 - ((totalExpo x K : ℤ) : ℝ) *
      Real.log 2| < Real.log 2 := by
    push_cast
    rw [abs_sub_comm, abs_of_pos hΛ0]
    have h1 : 2 * (K : ℝ) * ((totalExpo x K : ℝ) * Real.log 2 - K * Real.log 3) *
        (3 * minState x) ≤ 2 * K * K := by
      have := mul_le_mul_of_nonneg_left hΛ (by positivity : (0 : ℝ) ≤ 2 * K)
      linarith
    have h2 : 2 * (K : ℝ) * ((totalExpo x K : ℝ) * Real.log 2 - K * Real.log 3) * 3 < 2 := by
      by_contra hc
      push Not at hc
      nlinarith
    linarith
  -- the certificate pair
  obtain ⟨p, q, hpq, hcand, hpK, hKq⟩ :=
    cert_find K hC.period_pos (by omega)
  simp only [pairOK, Bool.and_eq_true, Bool.or_eq_true, decide_eq_true_eq] at hpq
  obtain ⟨hdet, hside⟩ := hpq
  have hsideR : (((p.2 : ℤ) : ℝ) * Real.log 3 - ((p.1 : ℤ) : ℝ) * Real.log 2) *
      (((q.2 : ℤ) : ℝ) * Real.log 3 - ((q.1 : ℤ) : ℝ) * Real.log 2) < 0 := by
    push_cast
    rcases hside with ⟨h1, h2⟩ | ⟨h1, h2⟩
    · have a := isUp_spec h1
      have b := isLow_spec h2
      exact mul_neg_of_neg_of_pos (by linarith) (by linarith)
    · have a := isLow_spec h1
      have b := isUp_spec h2
      exact mul_neg_of_pos_of_neg (by linarith) (by linarith)
  have hdetZ : (p.1 : ℤ) * q.2 - q.1 * p.2 = 1 ∨ (p.1 : ℤ) * q.2 - q.1 * p.2 = -1 := by
    rcases hdet with h | h
    · right
      have : ((p.1 * q.2 + 1 : ℕ) : ℤ) = ((q.1 * p.2 : ℕ) : ℤ) := by rw [h]
      push_cast at this
      linarith
    · left
      have : ((q.1 * p.2 + 1 : ℕ) : ℤ) = ((p.1 * q.2 : ℕ) : ℤ) := by rw [h]
      push_cast at this
      linarith
  have hlat := lattice (Real.log_pos (by norm_num : (1 : ℝ) < 2)) (A := totalExpo x K)
    (K := K) (p := p.1) (q := p.2) (p' := q.1) (q' := q.2) (by positivity)
    (by exact_mod_cast hpK) (by exact_mod_cast hKq) hdetZ hsideR happ
  have hlatN : totalExpo x K * p.2 = p.1 * K := by exact_mod_cast hlat
  obtain ⟨hp1, hp2⟩ := coprime_eq hC.period_pos hlatN hgcd (det_coprime hdet)
  have hp : p = (totalExpo x K, K) := Prod.ext hp1 hp2
  subst hp
  -- the pair is upper, and its defect bound contradicts the spacing
  have hup : isUp (totalExpo x K, K) = true := by
    rcases hside with ⟨h1, _⟩ | ⟨h1, _⟩
    · exact h1
    · have := isLow_spec h1
      simp only at this
      linarith
  have en : 2 * K - totalExpo x K = numVertices H x K := by omega
  have ec : 2 * totalExpo x K - 3 * K = countWord H x K wordR := by omega
  simp only [candOK, en, ec, hup, Bool.true_and, Bool.and_eq_true, decide_eq_true_eq] at hcand
  rw [ite_eq_left_of_eq_true _ _ (eq_true ⟨⟨⟨hn1, hn2⟩, hs1⟩, hs2⟩)] at hcand
  simp only [Bool.and_eq_true, decide_eq_true_eq] at hcand
  obtain ⟨⟨_, hQ'⟩, h12⟩ := hcand
  have hm' := min_spacing hC hR hQ'
  generalize tsel (numVertices H x K) = t' at hQ' h12 hm'
  have hupN : K * hi3 < totalExpo x K * lo2 := by
    simpa [isUp] using hup
  have hsub : ((totalExpo x K * lo2 - K * hi3 : ℕ) : ℝ) =
      (totalExpo x K : ℝ) * lo2 - K * hi3 := by
    rw [Nat.cast_sub hupN.le]
    push_cast
    ring
  have h12r : (2 * K * scale : ℝ) <
      ((totalExpo x K * lo2 - K * hi3 : ℕ) : ℝ) * 81 * 3 ^ (53 * t') := by exact_mod_cast h12
  rw [hsub] at h12r
  have hm'r : ((27 * 3 ^ (53 * t') : ℕ) : ℝ) < ((2 * minState x : ℕ) : ℝ) := by exact_mod_cast hm'
  push_cast at hm'r
  have hlo : (totalExpo x K : ℝ) * lo2 - K * hi3 ≤
      scale * ((totalExpo x K : ℝ) * Real.log 2 - K * Real.log 3) := by
    have h1 := mul_le_mul_of_nonneg_left log2_lo (Nat.cast_nonneg (α := ℝ) (totalExpo x K))
    have h2 := mul_le_mul_of_nonneg_left log3_hi (Nat.cast_nonneg (α := ℝ) K)
    have e : (scale : ℝ) * ((totalExpo x K : ℝ) * Real.log 2 - K * Real.log 3) =
        (totalExpo x K : ℝ) * (scale * Real.log 2) - K * (scale * Real.log 3) := by ring
    rw [e]
    linarith
  exact band_contra scale_pos hΛ hΛ0 hlo h12r hm'r (by positivity)

/-! ### The conditional consumer -/

theorem cond_aux {n m K A : ℕ} (hn : N0 ≤ n) (h4 : 81 * m ^ 4 ≤ K ^ 4 * A ^ 17)
    (hl : n ^ 11 < m ^ 2) (hK : 2 * K < 5 * n) (hA : A < 4 * n) : False := by
  have e1 : n ^ 22 < m ^ 4 := by
    have := Nat.pow_lt_pow_left hl (show 2 ≠ 0 by norm_num)
    rwa [← pow_mul, ← pow_mul] at this
  have e2 : (2 * K) ^ 4 ≤ (5 * n) ^ 4 := Nat.pow_le_pow_left hK.le 4
  have e3 : A ^ 17 ≤ (4 * n) ^ 17 := Nat.pow_le_pow_left hA.le 17
  rw [mul_pow, mul_pow] at e2
  rw [mul_pow] at e3
  have e4 : 2 ^ 4 * K ^ 4 * A ^ 17 ≤ 5 ^ 4 * n ^ 4 * (4 ^ 17 * n ^ 17) :=
    Nat.mul_le_mul e2 e3
  have e5 : 1296 * n ^ 22 < 2 ^ 4 * K ^ 4 * A ^ 17 := by nlinarith
  have e6 : 1296 * n * n ^ 21 < 5 ^ 4 * 4 ^ 17 * n ^ 21 := by
    have : n ^ 22 = n * n ^ 21 := by ring
    have : 5 ^ 4 * n ^ 4 * (4 ^ 17 * n ^ 17) = 5 ^ 4 * 4 ^ 17 * n ^ 21 := by ring
    nlinarith
  have e7 := Nat.lt_of_mul_lt_mul_right e6
  have e8 : 5 ^ 4 * 4 ^ 17 < 1296 * N0 := by decide +kernel
  omega

theorem cond_part (hC : OddCycle x K) (hR : ReturnWords H x) : conditionalBound H x K := by
  intro H0 hprem
  by_contra hcon
  push Not at hcon
  have hN0 : ((N0 : ℕ) : ℝ) ≤ numVertices H x K := le_trans (le_max_left _ _) hcon
  have hH : H0 / 3 ≤ numVertices H x K := le_trans (le_max_right _ _) hcon
  have hN0' : N0 ≤ numVertices H x K := by exact_mod_cast hN0
  have hl := large_nat hC hR hN0'
  obtain ⟨u, L, F, _⟩ := setup hC hR
  obtain ⟨_, _, ⟨hK, hF, _, _, _, _, _, _⟩, _⟩ := Collatz.L2914.claim H x K hC hR
  have hs2 := F.s2
  obtain ⟨hΛ0, hΛ⟩ := defect hC
  have hK0 := hC.period_pos
  have hA0 : 0 < totalExpo x K := by
    have := F.O.npos
    omega
  have hAH : H0 ≤ (totalExpo x K : ℝ) := by
    have : (3 * numVertices H x K : ℕ) ≤ totalExpo x K := by omega
    have : ((3 * numVertices H x K : ℕ) : ℝ) ≤ totalExpo x K := by exact_mod_cast this
    push_cast at this
    linarith
  have hp := hprem (totalExpo x K) K hA0 hK0 hAH
  rw [abs_of_pos hΛ0] at hp
  have hApos : (0 : ℝ) < (totalExpo x K : ℝ) ^ ((17 / 4 : ℝ)) := by positivity
  have h1 : (totalExpo x K : ℝ) ^ (-(17 / 4 : ℝ)) * (3 * minState x) ≤ K :=
    (mul_le_mul_of_nonneg_right hp (by positivity)).trans hΛ
  rw [Real.rpow_neg (by positivity), inv_mul_le_iff₀ hApos] at h1
  have h3 : (3 * (minState x : ℝ)) ^ 4 ≤ ((totalExpo x K : ℝ) ^ ((17 / 4 : ℝ)) * K) ^ 4 :=
    pow_le_pow_left₀ (by positivity) h1 4
  rw [mul_pow, mul_pow, ← Real.rpow_natCast ((totalExpo x K : ℝ) ^ ((17 / 4 : ℝ))) 4,
    ← Real.rpow_mul (by positivity), show (17 / 4 : ℝ) * ((4 : ℕ) : ℝ) = ((17 : ℕ) : ℝ) by norm_num,
    Real.rpow_natCast] at h3
  have h4 : 81 * minState x ^ 4 ≤ K ^ 4 * totalExpo x K ^ 17 := by
    have : ((81 * minState x ^ 4 : ℕ) : ℝ) ≤ ((K ^ 4 * totalExpo x K ^ 17 : ℕ) : ℝ) := by
      push_cast
      nlinarith
    exact_mod_cast this
  exact cond_aux hN0' h4 hl (by omega) (by omega)

end Source

/-! ### Assembly -/

theorem claim : statement := fun _ _ _ hC hR =>
  ⟨context_part hC hR, spacing_part hC hR, large_part hC hR, band_part hC hR, cond_part hC hR⟩

end Collatz.L2916
