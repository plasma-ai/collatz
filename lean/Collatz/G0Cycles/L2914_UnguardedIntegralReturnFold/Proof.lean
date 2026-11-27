/-
Collatz/G0Cycles/L2914_UnguardedIntegralReturnFold/Proof.lean -- proof of
claim L2914.

Wiki claim: wiki/theory/g0_cycles/L2914_unguarded_integral_return_fold (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Return structure: sources in `J_H` with their first returns
  (`RetStr`) chain the per-return blocks into one cyclic list
  (`RetStr.chain`, `cyclic_of_isChain`), decompose sums over a period
  into returns (`RetStr.sum_Ico`) and cover every state
  (`RetStr.cover`).
* Physical returns: the words `P, R, V` give the exact step equations
  (`ret_cases`), the source residue `h = 3 mod 8`, the coordinate rows
  and residues `0 mod 8`, `27 mod 32`, `11 mod 64` (`ret_int`), and
  `b + 16 <= 6w`, `4w <= b` from `b mod 16 = 0` (`b_dvd`, `W_bounds`).
  The labelled blocks `pblk` form the expanded cyclic list `PL`, whose
  values are distinct (`PL_nodup`) and which is an abstract source
  `Src` (`src_of`); the statement's expanded list is its value list
  (`expanded_range`).
* The fold: every vertex above `(8z+5)/9` is an isolated `R` input whose
  predecessor is `P` or `B` (`Src.high_R`, `Src.high_next`,
  `Src.high_prev`); the folded rows are `P, A, B, R, D, E`
  (`Src.flab_row`), the folded values are distinct (`Src.fw_inj`) and
  satisfy `4 a' - 3 z' >= 4` (`Src.fw_delta`).
* Rank rotation: integer separation of up and down inputs and outputs
  and order preservation inside each group (`sep_in`, `sep_out`,
  `mono_up`, `mono_down`) give `rank(j+1) = rank(j) + c mod n`
  (`Ordered.rk_succ`), and a single cycle forces `gcd(n,c) = 1`
  (`Ordered.coprime`); the down count equals `#R` (`Src.cdown_eq`).
* Tiles: the adjacency facts `Src.F_A`, `Src.F_D`, `Src.F_B`, `Src.F_E`
  parse the folded word from a tile start (`Src.tiling`,
  `Src.cyclic_tiling`), one `D` or `E` per `DB` or `AEB`.
* Totals: `K = 2n + c` and `F = 3n + 2c` by summing over the returns
  (`K_eq`, `F_eq`); every state is at least `(9w-5)/2` and `47`
  (`state_lb`); the unit-forcing product gives
  `3^K < 2^F` and `2^F m^K <= (3m+1)^K` (`unit_forcing`), hence the
  slopes (`slope_low`, `slope_high`) and, for large `m`, `100K < 241n`
  (`slope_sharp`).
* Bounded fold: the binary skeleton is mechanical, with at most `L+1`
  windows of length `L` (`card_gbits`); a window avoiding `D, E` is
  decoded from its extended binary window and its `A` positions inside
  the double-up slots (`decode_ok`, `mask_card`), and at most
  `(l+2) f` windows meet a `D` or `E`; repeated contexts give integer
  spacing `3^(2l + floor(9l/22))` (`Ordered.spacing`,
  `Ordered.collision`). L328's measure bounds the least state
  (`m_bound`), and the tail inequalities, checked at `s = 34..38` and
  propagated by `s -> s + 5`, `l -> l + 22` (`tail_window`), contradict
  the spacing (`final_contra`).
-/
import Collatz.G0Cycles.L2914_UnguardedIntegralReturnFold.Statement

namespace Collatz.L2914

/-! ### Periodic sequences, finite sums and lists -/

theorem per_add_mul {α : Type} {n : ℕ} {g : ℕ → α} (hg : ∀ j, g (j + n) = g j)
    (j k : ℕ) : g (j + n * k) = g j := by
  induction k with
  | zero => simp
  | succ k ih => rw [Nat.mul_succ, ← Nat.add_assoc, hg, ih]

theorem per_mod {α : Type} {n : ℕ} {g : ℕ → α} (hg : ∀ j, g (j + n) = g j) (j : ℕ) :
    g j = g (j % n) := by
  conv_lhs => rw [← Nat.mod_add_div j n]
  exact per_add_mul hg _ _

theorem sum_shift {M : Type} [AddCancelCommMonoid M] {n : ℕ} {g : ℕ → M}
    (hg : ∀ j, g (j + n) = g j) :
    ∑ j ∈ Finset.range n, g (j + 1) = ∑ j ∈ Finset.range n, g j := by
  have h1 := Finset.sum_range_succ' g n
  have h2 := Finset.sum_range_succ g n
  have h3 : g n = g 0 := by simpa using hg 0
  rw [h3] at h2
  exact add_right_cancel (h1.symm.trans h2)

theorem sum_shift_k {M : Type} [AddCancelCommMonoid M] {n : ℕ} {g : ℕ → M}
    (hg : ∀ j, g (j + n) = g j) (k : ℕ) :
    ∑ j ∈ Finset.range n, g (j + k) = ∑ j ∈ Finset.range n, g j := by
  induction k with
  | zero => simp
  | succ k ih =>
    have h := sum_shift (g := fun j => g (j + k)) (n := n)
      (fun j => by rw [Nat.add_right_comm]; exact hg (j + k))
    have e : ∀ j, j + (k + 1) = j + 1 + k := fun j => by omega
    simp only [e]
    rw [h, ih]

theorem sum_Ico_per {M : Type} [AddCancelCommMonoid M] {n : ℕ} {g : ℕ → M}
    (hg : ∀ j, g (j + n) = g j) (a : ℕ) :
    ∑ j ∈ Finset.Ico a (a + n), g j = ∑ j ∈ Finset.range n, g j := by
  rw [Finset.sum_Ico_eq_sum_range, Nat.add_sub_cancel_left]
  simp only [Nat.add_comm a]
  exact sum_shift_k hg a

theorem card_shift_k {n : ℕ} {p : ℕ → Prop} [DecidablePred p] (hp : ∀ j, p (j + n) ↔ p j)
    (k : ℕ) :
    ((Finset.range n).filter fun j => p (j + k)).card = ((Finset.range n).filter p).card := by
  rw [Finset.card_filter, Finset.card_filter]
  exact sum_shift_k (g := fun j => if p j then 1 else 0)
    (fun j => by simp only [hp j]) k

theorem length_filter_map_range {α : Type} (n : ℕ) (g : ℕ → α) (p : α → Bool) :
    (((List.range n).map g).filter p).length =
      ((Finset.range n).filter fun j => p (g j) = true).card := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [List.range_succ, List.map_append, List.filter_append, List.length_append, ih,
      Finset.range_add_one, Finset.filter_insert]
    by_cases h : p (g n) = true
    · rw [if_pos h, Finset.card_insert_of_notMem (by simp)]
      simp [h]
    · rw [if_neg h]
      simp [h]

theorem getD_map_range {α : Type} (n : ℕ) (g : ℕ → α) (d : α) {j : ℕ} (hj : j < n) :
    ((List.range n).map g).getD j d = g j := by
  simp [hj]

theorem max?_spec {l : List ℚ} (hl : l ≠ []) :
    l.max?.getD 0 ∈ l ∧ ∀ v ∈ l, v ≤ l.max?.getD 0 := by
  cases h : l.max? with
  | none => exact absurd (List.max?_eq_none_iff.mp h) hl
  | some a =>
    simp only [Option.getD_some]
    exact List.max?_eq_some_iff.mp h

theorem min?_spec {l : List ℚ} (hl : l ≠ []) :
    l.min?.getD 0 ∈ l ∧ ∀ v ∈ l, l.min?.getD 0 ≤ v := by
  cases h : l.min? with
  | none => exact absurd (List.min?_eq_none_iff.mp h) hl
  | some a =>
    simp only [Option.getD_some]
    exact List.min?_eq_some_iff.mp h

theorem cyclic_of_isChain {α : Type} {R : α → α → Prop} {L : List α} (d : α)
    (hL : L ≠ []) (h : List.IsChain R (L ++ L.take 1)) :
    ∀ i, i < L.length → R (L.getD i d) (L.getD ((i + 1) % L.length) d) := by
  intro i hi
  have hpos : 0 < L.length := List.length_pos_of_ne_nil hL
  have hlen : (L ++ L.take 1).length = L.length + 1 := by simp; omega
  have hc := (List.isChain_iff_getElem.mp h) i (by rw [hlen]; omega)
  have e1 : (L ++ L.take 1)[i]'(by rw [hlen]; omega) = L.getD i d := by
    rw [List.getElem_append_left hi, List.getD_eq_getElem _ _ hi]
  rw [e1] at hc
  rcases Nat.lt_or_ge (i + 1) L.length with h1 | h1
  · rw [Nat.mod_eq_of_lt h1, List.getD_eq_getElem _ _ h1]
    rwa [List.getElem_append_left h1] at hc
  · have h2 : i + 1 = L.length := by omega
    rw [h2, Nat.mod_self, List.getD_eq_getElem _ _ hpos]
    rw [List.getElem_append_right (by omega)] at hc
    simpa [h2] using hc

/-- The abstract return structure: sources, each with its next source,
and no source strictly between. -/
structure RetStr (src : ℕ → Prop) (nxt : ℕ → ℕ) : Prop where
  lt : ∀ s, src s → s < nxt s
  src_nxt : ∀ s, src s → src (nxt s)
  gap : ∀ s, src s → ∀ t, s < t → t < nxt s → ¬ src t

theorem RetStr.nxt_le {src : ℕ → Prop} {nxt : ℕ → ℕ} (hR : RetStr src nxt) {s s' : ℕ}
    (hs : src s) (hs' : src s') (hlt : s < s') : nxt s ≤ s' := by
  by_contra hc
  exact hR.gap s hs s' hlt (by omega) hs'

theorem RetStr.chain {α : Type} {R : α → α → Prop} {src : ℕ → Prop} {nxt : ℕ → ℕ}
    (hR : RetStr src nxt) (blk : ℕ → List α) (hblk : ∀ t, ¬ src t → blk t = [])
    (hne : ∀ s, src s → blk s ≠ [])
    (hch : ∀ s, src s → List.IsChain R (blk s ++ (blk (nxt s)).take 1)) :
    ∀ d s s', s' - s = d → src s → src s' → s ≤ s' →
      List.IsChain R ((List.range' s (s' - s)).flatMap blk ++ (blk s').take 1) := by
  intro d
  induction d using Nat.strong_induction_on with
  | _ d ih =>
    intro s s' hd hs hs' hle
    rcases Nat.eq_or_lt_of_le hle with heq | hlt
    · subst heq
      simp only [Nat.sub_self, List.range'_zero, List.flatMap_nil, List.nil_append]
      cases blk s with
      | nil => simp
      | cons a l => simp
    · have ht := hR.nxt_le hs hs' hlt
      have hst := hR.lt s hs
      set t := nxt s with ht_def
      have hsplit : List.range' s (s' - s) =
          List.range' s (t - s) ++ List.range' t (s' - t) := by
        have := List.range'_append_1 (s := s) (m := t - s) (n := s' - t)
        rw [show s + (t - s) = t by omega, show t - s + (s' - t) = s' - s by omega] at this
        exact this.symm
      have hfirst : (List.range' s (t - s)).flatMap blk = blk s := by
        obtain ⟨k, hk⟩ : ∃ k, t - s = k + 1 := ⟨t - s - 1, by omega⟩
        rw [hk, List.range'_succ, List.flatMap_cons]
        have : (List.range' (s + 1) k).flatMap blk = [] := by
          rw [List.flatMap_eq_nil_iff]
          intro y hy
          rw [List.mem_range'_1] at hy
          exact hblk y (hR.gap s hs y (by omega) (by omega))
        rw [this, List.append_nil]
      set M := (List.range' t (s' - t)).flatMap blk ++ (blk s').take 1 with hM
      have hMc : List.IsChain R M := ih (s' - t) (by omega) t s' rfl (hR.src_nxt s hs) hs' ht
      have hMh : M.head? = (blk t).head? := by
        rcases Nat.eq_or_lt_of_le ht with h1 | h1
        · rw [hM, h1, Nat.sub_self, List.range'_zero, List.flatMap_nil, List.nil_append]
          cases blk s' with
          | nil => simp
          | cons a l => simp
        · obtain ⟨k, hk⟩ : ∃ k, s' - t = k + 1 := ⟨s' - t - 1, by omega⟩
          rw [hM, hk, List.range'_succ, List.flatMap_cons, List.append_assoc]
          have hb := hne t (hR.src_nxt s hs)
          cases hbt : blk t with
          | nil => exact absurd hbt hb
          | cons a l => simp
      rw [hsplit, List.flatMap_append, hfirst, List.append_assoc, ← hM]
      have hc := hch s hs
      rw [List.isChain_append] at hc ⊢
      refine ⟨hc.1, hMc, ?_⟩
      intro x hx y hy
      apply hc.2.2 x hx y
      rw [hMh] at hy
      cases hbt : blk t with
      | nil => rw [hbt] at hy; simp at hy
      | cons a l => rw [hbt] at hy; simpa using hy

theorem RetStr.sum_Ico {M : Type} [AddCommMonoid M] {src : ℕ → Prop} [DecidablePred src]
    {nxt : ℕ → ℕ} (hR : RetStr src nxt) (g : ℕ → M) :
    ∀ d s s', s' - s = d → src s → src s' → s ≤ s' →
      ∑ t ∈ Finset.Ico s s', g t =
        ∑ t ∈ Finset.Ico s s', if src t then ∑ k ∈ Finset.range (nxt t - t), g (t + k) else 0 := by
  intro d
  induction d using Nat.strong_induction_on with
  | _ d ih =>
    intro s s' hd hs hs' hle
    rcases Nat.eq_or_lt_of_le hle with heq | hlt
    · subst heq
      simp
    · have ht := hR.nxt_le hs hs' hlt
      have hst := hR.lt s hs
      rw [← Finset.sum_Ico_consecutive _ hst.le ht, ← Finset.sum_Ico_consecutive _ hst.le ht,
        ih (s' - nxt s) (by omega) (nxt s) s' rfl (hR.src_nxt s hs) hs' ht]
      congr 1
      conv_rhs => rw [Finset.sum_eq_single_of_mem s (by simp [hst]) (fun t ht' hne => by
        rw [Finset.mem_Ico] at ht'
        rw [if_neg (hR.gap s hs t (by omega) ht'.2)])]
      rw [if_pos hs, Finset.sum_Ico_eq_sum_range]

theorem RetStr.cover {src : ℕ → Prop} {nxt : ℕ → ℕ} (hR : RetStr src nxt) :
    ∀ d s s', s' - s = d → src s → src s' → ∀ i, s ≤ i → i < s' →
      ∃ r, src r ∧ r ≤ i ∧ i < nxt r := by
  intro d
  induction d using Nat.strong_induction_on with
  | _ d ih =>
    intro s s' hd hs hs' i hsi his
    have hlt : s < s' := by omega
    have ht := hR.nxt_le hs hs' hlt
    rcases Nat.lt_or_ge i (nxt s) with h1 | h1
    · exact ⟨s, hs, hsi, h1⟩
    · exact ih (s' - nxt s) (by have := hR.lt s hs; omega) (nxt s) s' rfl (hR.src_nxt s hs)
        hs' i h1 his

theorem mod_add_lt (a c n : ℕ) (ha : a < n) (hc : c < n) :
    (a + c) % n = if n ≤ a + c then a + c - n else a + c := by
  split_ifs with h
  · rw [Nat.mod_eq_sub_mod h, Nat.mod_eq_of_lt (by omega)]
  · exact Nat.mod_eq_of_lt (by omega)

/-! ### Integer rows and the abstract expanded cycle -/

/-- The integer form `q * u' = p * u + carry` of the row equation
`r(u) = u'`. -/
def Row.eqZ : Row → ℤ → ℤ → Prop
  | .P, u, u' => 8 * u' = 9 * u
  | .A, u, u' => 8 * u' = 9 * u + 5
  | .B, u, u' => 8 * u' = 9 * u - 5
  | .R, u, u' => 32 * u' = 27 * u + 7
  | .D, u, u' => 32 * u' = 27 * u + 24
  | .E, u, u' => 32 * u' = 27 * u + 9

theorem Row.apply_eq_iff (r : Row) (u u' : ℤ) :
    r.apply (u : ℚ) = (u' : ℚ) ↔ r.eqZ u u' := by
  cases r <;> simp only [Row.apply, Row.eqZ] <;> rw [div_eq_iff (by norm_num)] <;>
    constructor <;> intro h
  all_goals first
    | (qify; linarith)
    | (have h' := congrArg (Int.cast : ℤ → ℚ) h; push_cast at h'; linarith)

/-- The down rows `R, D, E`. -/
def Row.isDown : Row → Bool
  | .R => true
  | .D => true
  | .E => true
  | _ => false

/-- The rows `D, E`. -/
def Row.isDE : Row → Bool
  | .D => true
  | .E => true
  | _ => false

/-- The expanded source cycle in integers: period `n`, values `w`, rows
`lab` among `P, A, B, R` with every `A` followed by `B` and every `B`
preceded by `A`, distinct values, the height bounds `b + 16 ≤ 6w` and
`4w ≤ b`, and the greatest value `z`. -/
structure Src (n : ℕ) (w : ℕ → ℤ) (lab : ℕ → Row) (b z : ℤ) : Prop where
  npos : 0 < n
  wper : ∀ j, w (j + n) = w j
  lper : ∀ j, lab (j + n) = lab j
  row : ∀ j, (lab j).eqZ (w j) (w (j + 1))
  noDE : ∀ j, lab j ≠ .D ∧ lab j ≠ .E
  AB : ∀ j, lab j = .A → lab (j + 1) = .B
  BA : ∀ j, lab (j + 1) = .B → lab j = .A
  inj : ∀ i j, i < n → j < n → w i = w j → i = j
  lo : ∀ j, b + 16 ≤ 6 * w j
  hi : ∀ j, 4 * w j ≤ b
  ztop : ∀ j, w j ≤ z
  zmem : ∃ j, w j = z

/-- The folded value: `3(w+1)/4` above `(8z+5)/9`. -/
def fw (w : ℕ → ℤ) (z : ℤ) (j : ℕ) : ℤ :=
  if 8 * z + 5 < 9 * w j then 3 * (w j + 1) / 4 else w j

/-- The folded row: a high `R` becomes `B`, its predecessor `P` or `B`
becomes `D` or `E`. -/
def flab (w : ℕ → ℤ) (lab : ℕ → Row) (z : ℤ) (j : ℕ) : Row :=
  if 8 * z + 5 < 9 * w j then .B
  else if 8 * z + 5 < 9 * w (j + 1) then (if lab j = .P then .D else .E) else lab j

namespace Src

variable {n : ℕ} {w : ℕ → ℤ} {lab : ℕ → Row} {b z : ℤ}

theorem w_ge (S : Src n w lab b z) (j : ℕ) : 8 ≤ w j := by
  have := S.lo j
  have := S.hi j
  omega

theorem four_z (S : Src n w lab b z) : 4 * z ≤ b := by
  obtain ⟨j, hj⟩ := S.zmem
  rw [← hj]
  exact S.hi j

theorem prev (S : Src n w lab b z) (j : ℕ) : j + n = (j + n - 1) + 1 := by
  have := S.npos
  omega

theorem lab_cases (S : Src n w lab b z) (j : ℕ) :
    lab j = .P ∨ lab j = .A ∨ lab j = .B ∨ lab j = .R := by
  have := S.noDE j
  cases h : lab j <;> simp_all

theorem resP (S : Src n w lab b z) {j : ℕ} (h : lab j = .P) : w j % 8 = 0 := by
  have hr := S.row j
  rw [h] at hr
  simp only [Row.eqZ] at hr
  omega

theorem resR (S : Src n w lab b z) {j : ℕ} (h : lab j = .R) : w j % 32 = 27 := by
  have hr := S.row j
  rw [h] at hr
  simp only [Row.eqZ] at hr
  omega

theorem resA (S : Src n w lab b z) {j : ℕ} (h : lab j = .A) :
    w j % 64 = 11 ∧ w (j + 1) % 72 = 13 := by
  have hr := S.row j
  have hr2 := S.row (j + 1)
  have hb := S.AB j h
  rw [h] at hr
  rw [hb] at hr2
  simp only [Row.eqZ] at hr hr2
  omega

theorem resB (S : Src n w lab b z) {j : ℕ} (h : lab j = .B) : w j % 72 = 13 := by
  have e := S.prev j
  have h1 : lab (j + n - 1 + 1) = .B := by rw [← e, S.lper]; exact h
  have := (S.resA (S.BA _ h1)).2
  rw [← e, S.wper] at this
  exact this

theorem high_R (S : Src n w lab b z) {j : ℕ} (h : 8 * z + 5 < 9 * w j) : lab j = .R := by
  have hr := S.row j
  have hz := S.ztop (j + 1)
  rcases S.lab_cases j with hl | hl | hl | hl <;> rw [hl] at hr ⊢ <;>
    simp only [Row.eqZ] at hr <;> first | rfl | (exfalso; omega)

theorem high_next (S : Src n w lab b z) {j : ℕ} (h : 8 * z + 5 < 9 * w j) :
    ¬ 8 * z + 5 < 9 * w (j + 1) := by
  have hr := S.row j
  rw [S.high_R h] at hr
  simp only [Row.eqZ] at hr
  have := S.ztop j
  have := S.w_ge j
  omega

theorem high_prev (S : Src n w lab b z) {j : ℕ} (h : 8 * z + 5 < 9 * w (j + 1)) :
    lab j = .P ∨ lab j = .B := by
  rcases S.lab_cases j with hl | hl | hl | hl
  · exact Or.inl hl
  · exfalso
    have hb := S.AB j hl
    have hr := S.row (j + 1)
    rw [hb] at hr
    simp only [Row.eqZ] at hr
    have := S.ztop (j + 1 + 1)
    omega
  · exact Or.inr hl
  · exfalso
    have hr := S.row j
    rw [hl] at hr
    simp only [Row.eqZ] at hr
    have := S.ztop j
    have := S.w_ge j
    omega

theorem fw_high (S : Src n w lab b z) {j : ℕ} (h : 8 * z + 5 < 9 * w j) :
    4 * fw w z j = 3 * w j + 3 := by
  have := S.resR (S.high_R h)
  unfold fw
  rw [if_pos h]
  omega

theorem fw_low {j : ℕ} (h : ¬ 8 * z + 5 < 9 * w j) : fw w z j = w j := by
  unfold fw
  rw [if_neg h]

theorem fw_per (S : Src n w lab b z) (j : ℕ) : fw w z (j + n) = fw w z j := by
  unfold fw
  rw [S.wper]

theorem flab_per (S : Src n w lab b z) (j : ℕ) : flab w lab z (j + n) = flab w lab z j := by
  unfold flab
  rw [Nat.add_right_comm j n 1, S.wper, S.wper, S.lper]

theorem flab_row (S : Src n w lab b z) (j : ℕ) :
    (flab w lab z j).eqZ (fw w z j) (fw w z (j + 1)) := by
  have hr := S.row j
  by_cases h0 : 8 * z + 5 < 9 * w j
  · have hn := S.high_next h0
    have hl := S.high_R h0
    rw [hl] at hr
    simp only [flab, if_pos h0, Row.eqZ] at hr ⊢
    rw [fw_low hn]
    have := S.fw_high h0
    omega
  · by_cases h1 : 8 * z + 5 < 9 * w (j + 1)
    · have := S.fw_high h1
      rw [fw_low h0]
      rcases S.high_prev h1 with hl | hl
      · rw [hl] at hr
        simp only [flab, if_neg h0, if_pos h1, hl, if_true, Row.eqZ] at hr ⊢
        omega
      · rw [hl] at hr
        simp only [flab, if_neg h0, if_pos h1, hl, Row.eqZ, reduceCtorEq, if_false] at hr ⊢
        omega
    · simp only [flab, if_neg h0, if_neg h1]
      rw [fw_low h0, fw_low h1]
      exact hr

theorem fw_inj (S : Src n w lab b z) {i j : ℕ} (hi : i < n) (hj : j < n)
    (h : fw w z i = fw w z j) : i = j := by
  apply S.inj i j hi hj
  have key : ∀ {p q : ℕ}, 8 * z + 5 < 9 * w p → ¬ 8 * z + 5 < 9 * w q →
      fw w z p ≠ fw w z q := by
    intro p q hp hq he
    have a := S.fw_high hp
    have c := fw_low hq
    have r := S.resR (S.high_R hp)
    rcases S.lab_cases q with hl | hl | hl | hl
    · have := S.resP hl
      omega
    · have := (S.resA hl).1
      omega
    · have := S.resB hl
      omega
    · have := S.resR hl
      omega
  by_cases h0 : 8 * z + 5 < 9 * w i <;> by_cases h1 : 8 * z + 5 < 9 * w j
  · have := S.fw_high h0
    have := S.fw_high h1
    omega
  · exact absurd h (key h0 h1)
  · exact absurd h.symm (key h1 h0)
  · rw [fw_low h0, fw_low h1] at h
    exact h

theorem fw_le (S : Src n w lab b z) (q : ℕ) : 9 * fw w z q ≤ 8 * z + 5 := by
  by_cases h : 8 * z + 5 < 9 * w q
  · have := S.fw_high h
    have := S.ztop q
    have := S.w_ge q
    omega
  · rw [fw_low h]
    omega

theorem fw_ge (S : Src n w lab b z) (p : ℕ) : 8 * z + 15 ≤ 12 * fw w z p := by
  by_cases h : 8 * z + 5 < 9 * w p
  · have := S.fw_high h
    omega
  · rw [fw_low h]
    have := S.lo p
    have := S.four_z
    omega

theorem fw_delta (S : Src n w lab b z) (p q : ℕ) : 4 ≤ 4 * fw w z p - 3 * fw w z q := by
  have := S.fw_le q
  have := S.fw_ge p
  omega

theorem fw_pos (S : Src n w lab b z) (p : ℕ) : 0 < fw w z p := by
  have := S.fw_ge p
  have := S.w_ge 0
  have := S.ztop 0
  omega

end Src

/-! ### Order of the folded rows -/

theorem sep_in {r s : Row} (hr : r.isDown = true) (hs : s.isDown = false) {u u' v v' : ℤ}
    (h1 : r.eqZ u u') (h2 : s.eqZ v v') (hδ : 4 ≤ 4 * u' - 3 * v') :
    v < u := by
  cases r <;> cases s <;> simp only [Row.isDown, Row.eqZ, Bool.false_eq_true,
    Bool.true_eq_false] at hr hs h1 h2 <;> omega

theorem sep_out {r s : Row} (hr : r.isDown = true) (hs : s.isDown = false) {u u' v v' : ℤ}
    (h1 : r.eqZ u u') (h2 : s.eqZ v v') (hδ : 4 ≤ 4 * v - 3 * u) :
    u' < v' := by
  cases r <;> cases s <;> simp only [Row.isDown, Row.eqZ, Bool.false_eq_true,
    Bool.true_eq_false] at hr hs h1 h2 <;> omega

theorem mono_up {r s : Row} (hr : r.isDown = false) (hs : s.isDown = false) {u u' v v' : ℤ}
    (h1 : r.eqZ u u') (h2 : s.eqZ v v') (hlt : u < v) : u' < v' := by
  cases r <;> cases s <;> simp only [Row.isDown, Row.eqZ, Bool.true_eq_false] at hr hs h1 h2 <;>
    omega

theorem mono_down {r s : Row} (hr : r.isDown = true) (hs : s.isDown = true) {u u' v v' : ℤ}
    (h1 : r.eqZ u u') (h2 : s.eqZ v v') (hlt : u < v) : u' < v' := by
  cases r <;> cases s <;> simp only [Row.isDown, Row.eqZ, Bool.false_eq_true] at hr hs h1 h2 <;>
    omega

/-! ### Rank rotation of the folded cycle -/

/-- The folded cycle in integers: period `n`, values `u`, rows `L`,
distinct values and `4 u_p - 3 u_q ≥ 4` for all positions. -/
structure Ordered (n : ℕ) (u : ℕ → ℤ) (L : ℕ → Row) : Prop where
  npos : 0 < n
  uper : ∀ j, u (j + n) = u j
  Lper : ∀ j, L (j + n) = L j
  row : ∀ j, (L j).eqZ (u j) (u (j + 1))
  inj : ∀ i j, i < n → j < n → u i = u j → i = j
  delta : ∀ p q, 4 ≤ 4 * u p - 3 * u q

/-- The rank of position `j`: the number of positions in one period
with a smaller value. -/
def rk (n : ℕ) (u : ℕ → ℤ) (j : ℕ) : ℕ :=
  ((Finset.range n).filter fun k => u k < u j).card

/-- The number of down rows in one period. -/
def cdown (n : ℕ) (L : ℕ → Row) : ℕ :=
  ((Finset.range n).filter fun k => (L k).isDown = true).card

theorem sum_le_pred {n a : ℕ} (ha : a < n) (f : ℕ → ℕ) (h1 : ∀ k, f k ≤ 1) (h0 : f a = 0) :
    ∑ k ∈ Finset.range n, f k ≤ n - 1 := by
  rw [← Finset.add_sum_erase _ _ (Finset.mem_range.mpr ha), h0, zero_add]
  calc ∑ k ∈ (Finset.range n).erase a, f k ≤ ∑ k ∈ (Finset.range n).erase a, 1 :=
        Finset.sum_le_sum fun k _ => h1 k
    _ = n - 1 := by simp [Finset.card_erase_of_mem (Finset.mem_range.mpr ha)]

theorem rk_eq_sum (n : ℕ) (u : ℕ → ℤ) (j : ℕ) :
    rk n u j = ∑ k ∈ Finset.range n, if u k < u j then 1 else 0 :=
  Finset.card_filter _ _

theorem cdown_eq_sum (n : ℕ) (L : ℕ → Row) :
    cdown n L = ∑ k ∈ Finset.range n, if (L k).isDown = true then 1 else 0 :=
  Finset.card_filter _ _

namespace Ordered

variable {n : ℕ} {u : ℕ → ℤ} {L : ℕ → Row}

theorem u_eq (O : Ordered n u L) {i j : ℕ} (h : u i = u j) : i % n = j % n := by
  rw [per_mod O.uper i, per_mod O.uper j] at h
  exact O.inj _ _ (Nat.mod_lt _ O.npos) (Nat.mod_lt _ O.npos) h

theorem in_sep (O : Ordered n u L) {i j : ℕ} (hi : (L i).isDown = true)
    (hj : (L j).isDown = false) : u j < u i :=
  sep_in hi hj (O.row i) (O.row j) (O.delta (i + 1) (j + 1))

theorem out_sep (O : Ordered n u L) {i j : ℕ} (hi : (L i).isDown = true)
    (hj : (L j).isDown = false) : u (i + 1) < u (j + 1) :=
  sep_out hi hj (O.row i) (O.row j) (O.delta j i)

theorem up_iff (O : Ordered n u L) {i j : ℕ} (hi : (L i).isDown = false)
    (hj : (L j).isDown = false) : u (i + 1) < u (j + 1) ↔ u i < u j := by
  constructor
  · intro h
    rcases lt_trichotomy (u i) (u j) with h1 | h1 | h1
    · exact h1
    · exfalso
      have e : i % n = j % n := O.u_eq h1
      have e2 : (i + 1) % n = (j + 1) % n := Nat.ModEq.add_right 1 e
      rw [per_mod O.uper (i + 1), per_mod O.uper (j + 1), e2] at h
      exact lt_irrefl _ h
    · exfalso
      have := mono_up hj hi (O.row j) (O.row i) h1
      exact lt_asymm h this
  · intro h
    exact mono_up hi hj (O.row i) (O.row j) h

theorem down_iff (O : Ordered n u L) {i j : ℕ} (hi : (L i).isDown = true)
    (hj : (L j).isDown = true) : u (i + 1) < u (j + 1) ↔ u i < u j := by
  constructor
  · intro h
    rcases lt_trichotomy (u i) (u j) with h1 | h1 | h1
    · exact h1
    · exfalso
      have e : i % n = j % n := O.u_eq h1
      have e2 : (i + 1) % n = (j + 1) % n := Nat.ModEq.add_right 1 e
      rw [per_mod O.uper (i + 1), per_mod O.uper (j + 1), e2] at h
      exact lt_irrefl _ h
    · exfalso
      have := mono_down hj hi (O.row j) (O.row i) h1
      exact lt_asymm h this
  · intro h
    exact mono_down hi hj (O.row i) (O.row j) h

theorem rk_shift (O : Ordered n u L) (j : ℕ) :
    rk n u (j + 1) = ∑ k ∈ Finset.range n, if u (k + 1) < u (j + 1) then 1 else 0 := by
  rw [rk_eq_sum]
  exact (sum_shift (g := fun k => if u k < u (j + 1) then 1 else 0)
    (fun k => by simp only [O.uper])).symm

theorem self_mod (O : Ordered n u L) (j : ℕ) : u (j % n) = u j :=
  (per_mod O.uper j).symm

theorem rk_le (O : Ordered n u L) (j : ℕ) : rk n u j ≤ n - 1 := by
  rw [rk_eq_sum]
  apply sum_le_pred (Nat.mod_lt j O.npos) _ (fun k => by split_ifs <;> omega)
  rw [O.self_mod j]
  simp

theorem cdown_le (n : ℕ) (L : ℕ → Row) : cdown n L ≤ n := by
  unfold cdown
  exact (Finset.card_filter_le _ _).trans (by simp)

theorem rk_succ (O : Ordered n u L) (j : ℕ) :
    rk n u (j + 1) = (rk n u j + cdown n L) % n ∧
      ((L j).isDown = true ↔ n ≤ rk n u j + cdown n L) := by
  have hlt := O.rk_le j
  have hlt' := O.rk_le (j + 1)
  have hpos := O.npos
  have hcd := cdown_le n L
  have hr := O.rk_shift j
  cases hj : (L j).isDown
  · have key : ∀ k, (if u (k + 1) < u (j + 1) then 1 else 0) =
        (if (L k).isDown = true then 1 else 0) + (if u k < u j then 1 else 0) := by
      intro k
      cases hk : (L k).isDown
      · simp only [Bool.false_eq_true, if_false, zero_add]
        exact if_congr (O.up_iff hk hj) rfl rfl
      · have h1 := O.out_sep hk hj
        have h2 := O.in_sep hk hj
        simp [h1, not_lt.mpr h2.le]
    rw [Finset.sum_congr rfl (fun k _ => key k), Finset.sum_add_distrib, ← cdown_eq_sum,
      ← rk_eq_sum] at hr
    have hb : rk n u j + cdown n L ≤ n - 1 := by
      rw [rk_eq_sum, cdown_eq_sum, ← Finset.sum_add_distrib]
      apply sum_le_pred (Nat.mod_lt j O.npos)
      · intro k
        cases hk : (L k).isDown
        · split_ifs <;> simp_all
        · have h2 := O.in_sep hk hj
          simp [not_lt.mpr h2.le]
      · have e : L (j % n) = L j := (per_mod O.Lper j).symm
        rw [O.self_mod j, e, hj]
        simp
    refine ⟨?_, ?_⟩
    · rw [hr, Nat.mod_eq_of_lt (by omega)]
      ring
    · simp only [Bool.false_eq_true, false_iff, not_le]
      omega
  · have key : ∀ k, (if u (k + 1) < u (j + 1) then 1 else 0) +
        (if (L k).isDown = true then 0 else 1) = (if u k < u j then 1 else 0) := by
      intro k
      cases hk : (L k).isDown
      · have h1 := O.out_sep hj hk
        have h2 := O.in_sep hj hk
        simp [h2, not_lt.mpr h1.le]
      · simp only [if_true, add_zero]
        exact if_congr (O.down_iff hk hj) rfl rfl
    have hsum := Finset.sum_congr rfl (fun k (_ : k ∈ Finset.range n) => key k)
    rw [Finset.sum_add_distrib, ← hr, ← rk_eq_sum] at hsum
    have hsplit : (∑ k ∈ Finset.range n, if (L k).isDown = true then 0 else 1) +
        cdown n L = n := by
      rw [cdown_eq_sum, ← Finset.sum_add_distrib]
      rw [Finset.sum_congr rfl (fun k _ => show ((if (L k).isDown = true then 0 else 1) +
        (if (L k).isDown = true then 1 else 0) : ℕ) = 1 by split_ifs <;> rfl)]
      simp
    refine ⟨?_, ?_⟩
    · rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega)]
      omega
    · simp only [true_iff]
      omega

theorem rk_add (O : Ordered n u L) (i k : ℕ) :
    rk n u (i + k) = (rk n u i + k * cdown n L) % n := by
  induction k with
  | zero =>
    have := O.rk_le i
    have := O.npos
    simp only [Nat.add_zero, Nat.zero_mul]
    exact (Nat.mod_eq_of_lt (by omega)).symm
  | succ k ih =>
    rw [← Nat.add_assoc, (O.rk_succ _).1, ih, Nat.mod_add_mod]
    congr 1
    ring

theorem rk_strict {i j : ℕ} (hi : i < n) (h : u i < u j) : rk n u i < rk n u j := by
  rw [rk_eq_sum, rk_eq_sum]
  apply Finset.sum_lt_sum
  · intro k _
    split_ifs <;> omega
  · exact ⟨i, Finset.mem_range.mpr hi, by simp [h]⟩

theorem rk_inj (O : Ordered n u L) {i j : ℕ} (hi : i < n) (hj : j < n)
    (h : rk n u i = rk n u j) : i = j := by
  apply O.inj i j hi hj
  rcases lt_trichotomy (u i) (u j) with h1 | h1 | h1
  · have := rk_strict hi h1
    omega
  · exact h1
  · have := rk_strict hj h1
    omega

theorem coprime (O : Ordered n u L) : Nat.gcd n (cdown n L) = 1 := by
  obtain ⟨n', hn'⟩ := Nat.gcd_dvd_left n (cdown n L)
  obtain ⟨c', hc'⟩ := Nat.gcd_dvd_right n (cdown n L)
  have hd0 : 0 < Nat.gcd n (cdown n L) := Nat.gcd_pos_of_pos_left _ O.npos
  generalize Nat.gcd n (cdown n L) = d at hn' hc' hd0 ⊢
  by_contra hd
  have hd2 : 2 ≤ d := by omega
  have hpos := O.npos
  have hn'pos : 0 < n' := by
    rcases Nat.eq_zero_or_pos n' with h | h
    · rw [h, Nat.mul_zero] at hn'
      omega
    · exact h
  have hn'lt : n' < n := by nlinarith
  have e : n' * cdown n L = n * c' := by
    calc n' * cdown n L = n' * (d * c') := by rw [hc']
      _ = (d * n') * c' := by ring
      _ = n * c' := by rw [← hn']
  have h1 := O.rk_add 0 n'
  rw [e, Nat.zero_add, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt (by have := O.rk_le 0; omega),
    ← Nat.zero_add n'] at h1
  have := O.rk_inj (by omega) O.npos h1
  omega

end Ordered

/-! ### The folded cycle of an expanded source -/

namespace Src

variable {n : ℕ} {w : ℕ → ℤ} {lab : ℕ → Row} {b z : ℤ}

theorem ordered (S : Src n w lab b z) : Ordered n (fw w z) (flab w lab z) where
  npos := S.npos
  uper := S.fw_per
  Lper := S.flab_per
  row := S.flab_row
  inj := fun _ _ hi hj h => S.fw_inj hi hj h
  delta := S.fw_delta

theorem flab_high {j : ℕ} (h : 8 * z + 5 < 9 * w j) :
    flab w lab z j = .B := by
  simp [flab, h]

theorem flab_mid (S : Src n w lab b z) {j : ℕ} (h0 : ¬ 8 * z + 5 < 9 * w j)
    (h1 : 8 * z + 5 < 9 * w (j + 1)) :
    (flab w lab z j = .D ∧ lab j = .P) ∨ (flab w lab z j = .E ∧ lab j = .B) := by
  rcases S.high_prev h1 with hl | hl
  · left
    simp [flab, h0, h1, hl]
  · right
    simp [flab, h0, h1, hl]

theorem flab_low {j : ℕ} (h0 : ¬ 8 * z + 5 < 9 * w j) (h1 : ¬ 8 * z + 5 < 9 * w (j + 1)) :
    flab w lab z j = lab j := by
  simp [flab, h0, h1]

theorem F_A (S : Src n w lab b z) {j : ℕ} (h : flab w lab z j = .A) :
    flab w lab z (j + 1) = .B ∨ (flab w lab z (j + 1) = .E ∧ flab w lab z (j + 1 + 1) = .B) := by
  by_cases h0 : 8 * z + 5 < 9 * w j
  · rw [flab_high h0] at h
    cases h
  by_cases h1 : 8 * z + 5 < 9 * w (j + 1)
  · rcases S.flab_mid h0 h1 with ⟨h2, _⟩ | ⟨h2, _⟩ <;> rw [h2] at h <;> cases h
  rw [flab_low h0 h1] at h
  have hb := S.AB j h
  by_cases h2 : 8 * z + 5 < 9 * w (j + 1 + 1)
  · right
    rcases S.flab_mid h1 h2 with ⟨_, h3⟩ | ⟨h3, _⟩
    · rw [hb] at h3
      cases h3
    · exact ⟨h3, flab_high h2⟩
  · left
    rw [flab_low h1 h2, hb]

theorem F_DE (S : Src n w lab b z) {j : ℕ} :
    (flab w lab z j).isDE = true ↔ 8 * z + 5 < 9 * w (j + 1) := by
  by_cases h0 : 8 * z + 5 < 9 * w j
  · rw [flab_high h0]
    simp only [Row.isDE, Bool.false_eq_true, false_iff]
    exact S.high_next h0
  by_cases h1 : 8 * z + 5 < 9 * w (j + 1)
  · simp only [h1, iff_true]
    rcases S.flab_mid h0 h1 with ⟨h2, _⟩ | ⟨h2, _⟩ <;> rw [h2] <;> rfl
  · simp only [h1, iff_false]
    rw [flab_low h0 h1]
    have := S.noDE j
    rcases S.lab_cases j with hl | hl | hl | hl <;> rw [hl] <;> decide

theorem F_D (S : Src n w lab b z) {j : ℕ} (h : flab w lab z j = .D ∨ flab w lab z j = .E) :
    flab w lab z (j + 1) = .B := by
  have : (flab w lab z j).isDE = true := by rcases h with h | h <;> rw [h] <;> rfl
  exact flab_high (S.F_DE.mp this)

theorem F_B (S : Src n w lab b z) {j : ℕ} (h : flab w lab z (j + 1) = .B) :
    flab w lab z j = .A ∨ flab w lab z j = .D ∨ flab w lab z j = .E := by
  by_cases h1 : 8 * z + 5 < 9 * w (j + 1)
  · have h0 : ¬ 8 * z + 5 < 9 * w j := fun h0 => S.high_next h0 h1
    rcases S.flab_mid h0 h1 with ⟨h2, _⟩ | ⟨h2, _⟩
    · exact Or.inr (Or.inl h2)
    · exact Or.inr (Or.inr h2)
  · by_cases h2 : 8 * z + 5 < 9 * w (j + 1 + 1)
    · rcases S.flab_mid h1 h2 with ⟨h3, _⟩ | ⟨h3, _⟩ <;> rw [h3] at h <;> cases h
    · rw [flab_low h1 h2] at h
      have ha := S.BA j h
      have h0 : ¬ 8 * z + 5 < 9 * w j := fun h0 => by
        rw [S.high_R h0] at ha
        cases ha
      left
      rw [flab_low h0 h1, ha]

theorem F_E (S : Src n w lab b z) {j : ℕ} (h : flab w lab z (j + 1) = .E) :
    flab w lab z j = .A := by
  by_cases h1 : 8 * z + 5 < 9 * w (j + 1)
  · rw [flab_high h1] at h
    cases h
  by_cases h2 : 8 * z + 5 < 9 * w (j + 1 + 1)
  · rcases S.flab_mid h1 h2 with ⟨h3, _⟩ | ⟨_, h3⟩
    · rw [h3] at h
      cases h
    · have ha := S.BA j h3
      have h0 : ¬ 8 * z + 5 < 9 * w j := fun h0 => by
        rw [S.high_R h0] at ha
        cases ha
      rw [flab_low h0 h1, ha]
  · rw [flab_low h1 h2] at h
    exact absurd h (S.noDE (j + 1)).2

/-- A tile start: a row other than `B` and `E`. -/
def TStart (w : ℕ → ℤ) (lab : ℕ → Row) (z : ℤ) (j : ℕ) : Prop :=
  flab w lab z j ≠ .B ∧ flab w lab z j ≠ .E

theorem tstart_after (S : Src n w lab b z) {j : ℕ}
    (h : flab w lab z j = .P ∨ flab w lab z j = .R ∨ flab w lab z j = .B) :
    TStart w lab z (j + 1) := by
  constructor
  · intro hb
    rcases S.F_B hb with h1 | h1 | h1 <;> rcases h with h | h | h <;> rw [h] at h1 <;> cases h1
  · intro he
    have h1 := S.F_E he
    rcases h with h | h | h <;> rw [h] at h1 <;> cases h1

theorem tiling (S : Src n w lab b z) : ∀ d s e, e - s = d → s ≤ e →
    TStart w lab z s → TStart w lab z e →
    ∃ T : List Tile, (List.range' s (e - s)).map (flab w lab z) = (T.map Tile.word).flatten ∧
      (T.filter Tile.isFold).length =
        ∑ j ∈ Finset.Ico s e, if (flab w lab z j).isDE = true then 1 else 0 := by
  intro d
  induction d using Nat.strong_induction_on with
  | _ d ih =>
  intro s e hd hse hs he
  rcases Nat.eq_or_lt_of_le hse with heq | hlt
  · subst heq
    exact ⟨[], by simp, by simp⟩
  have step : ∀ (t : Tile) (k : ℕ), 0 < k → s + k ≤ e → TStart w lab z (s + k) →
      (List.range' s k).map (flab w lab z) = t.word →
      (if t.isFold = true then 1 else 0) =
        (∑ j ∈ Finset.range k, if (flab w lab z (s + j)).isDE = true then 1 else 0) →
      ∃ T : List Tile, (List.range' s (e - s)).map (flab w lab z) = (T.map Tile.word).flatten ∧
        (T.filter Tile.isFold).length =
          ∑ j ∈ Finset.Ico s e, if (flab w lab z j).isDE = true then 1 else 0 := by
    intro t k hk hle hst hw hc
    obtain ⟨T, hT1, hT2⟩ := ih (e - (s + k)) (by omega) (s + k) e rfl hle hst he
    refine ⟨t :: T, ?_, ?_⟩
    · rw [List.map_cons, List.flatten_cons, ← hT1, ← hw, ← List.map_append,
        List.range'_append_1]
      congr 2
      omega
    · rw [← Finset.sum_Ico_consecutive _ (by omega : s ≤ s + k) hle, ← hT2,
        Finset.sum_Ico_eq_sum_range, Nat.add_sub_cancel_left, ← hc, List.filter_cons]
      split_ifs <;> simp <;> omega
  have hns : ∀ {k}, ¬ TStart w lab z k → s + 1 = k → s + 1 < e := by
    intro k hk hk1
    rcases Nat.lt_or_ge (s + 1) e with h | h
    · exact h
    · exfalso
      have : e = k := by omega
      exact hk (this ▸ he)
  rcases (show ∀ r : Row, r = .P ∨ r = .A ∨ r = .B ∨ r = .R ∨ r = .D ∨ r = .E by
      intro r; cases r <;> simp) (flab w lab z s) with h | h | h | h | h | h
  · exact step .P 1 (by omega) (by omega) (S.tstart_after (Or.inl h)) (by simp [h, Tile.word])
      (by simp [h, Row.isDE, Tile.isFold])
  · rcases S.F_A h with h1 | ⟨h1, h2⟩
    · have hlt2 : s + 1 < e := hns (k := s + 1) (fun ht => ht.1 h1) rfl
      exact step .AB 2 (by omega) (by omega) (S.tstart_after (Or.inr (Or.inr h1)))
        (by simp [List.range'_succ, h, h1, Tile.word])
        (by simp [Finset.sum_range_succ, h, h1, Row.isDE, Tile.isFold])
    · have hlt2 : s + 1 < e := hns (k := s + 1) (fun ht => ht.2 h1) rfl
      have hlt3 : s + 2 < e := by
        rcases Nat.lt_or_ge (s + 2) e with h3 | h3
        · exact h3
        · exfalso
          have : e = s + 1 + 1 := by omega
          exact he.1 (this ▸ h2)
      exact step .AEB 3 (by omega) (by omega) (S.tstart_after (Or.inr (Or.inr h2)))
        (by simp [List.range'_succ, h, h1, h2, Tile.word])
        (by simp [Finset.sum_range_succ, h, h1, h2, Row.isDE, Tile.isFold])
  · exact absurd h hs.1
  · exact step .R 1 (by omega) (by omega) (S.tstart_after (Or.inr (Or.inl h)))
      (by simp [h, Tile.word]) (by simp [h, Row.isDE, Tile.isFold])
  · have h1 := S.F_D (Or.inl h)
    have hlt2 : s + 1 < e := hns (k := s + 1) (fun ht => ht.1 h1) rfl
    exact step .DB 2 (by omega) (by omega) (S.tstart_after (Or.inr (Or.inr h1)))
      (by simp [List.range'_succ, h, h1, Tile.word])
      (by simp [Finset.sum_range_succ, h, h1, Row.isDE, Tile.isFold])
  · exact absurd h hs.2

theorem tstart_per (S : Src n w lab b z) (j : ℕ) :
    TStart w lab z (j + n) ↔ TStart w lab z j := by
  unfold TStart
  rw [S.flab_per]

theorem tstart_exists (S : Src n w lab b z) : ∃ j0, j0 < n ∧ TStart w lab z j0 := by
  have h2 : ∃ j, TStart w lab z j := by
    by_cases ht : TStart w lab z 2
    · exact ⟨2, ht⟩
    · unfold TStart at ht
      rw [not_and_or, not_not, not_not] at ht
      rcases ht with hb | he
      · rcases S.F_B (j := 1) hb with h1 | h1 | h1
        · exact ⟨1, by unfold TStart; rw [h1]; simp⟩
        · exact ⟨1, by unfold TStart; rw [h1]; simp⟩
        · exact ⟨0, by unfold TStart; rw [S.F_E (j := 0) h1]; simp⟩
      · exact ⟨1, by unfold TStart; rw [S.F_E (j := 1) he]; simp⟩
  obtain ⟨j, hj⟩ := h2
  refine ⟨j % n, Nat.mod_lt _ S.npos, ?_⟩
  unfold TStart at hj ⊢
  rw [← per_mod S.flab_per j]
  exact hj

theorem rotate_map_range {α : Type} {m : ℕ} {f : ℕ → α} (hf : ∀ j, f (j + m) = f j)
    (j0 : ℕ) :
    ((List.range m).map f).rotate j0 = (List.range' j0 m).map f := by
  apply List.ext_getElem
  · simp
  · intro i h1 h2
    rw [List.getElem_rotate]
    simp only [List.getElem_map, List.getElem_range, List.getElem_range', List.length_map,
      List.length_range, Nat.one_mul]
    rw [← per_mod hf, Nat.add_comm]

theorem cyclic_tiling (S : Src n w lab b z) :
    ∃ j : ℕ, ∃ T : List Tile, ((List.range n).map (flab w lab z)).rotate j =
      (T.map Tile.word).flatten ∧
      (T.filter Tile.isFold).length =
        ((Finset.range n).filter fun j => 8 * z + 5 < 9 * w j).card := by
  obtain ⟨j0, hj0, hst⟩ := S.tstart_exists
  obtain ⟨T, hT1, hT2⟩ := S.tiling n j0 (j0 + n) (by omega) (by omega) hst
    ((S.tstart_per j0).mpr hst)
  refine ⟨j0, T, ?_, ?_⟩
  · rw [rotate_map_range S.flab_per j0, ← hT1, Nat.add_sub_cancel_left]
  · rw [hT2, sum_Ico_per (g := fun j => if (flab w lab z j).isDE = true then 1 else 0)
      (fun j => by simp only [S.flab_per]), Finset.card_filter]
    rw [Finset.sum_congr rfl (fun j _ => if_congr (S.F_DE (j := j)) rfl rfl)]
    exact sum_shift (g := fun j => if 8 * z + 5 < 9 * w j then 1 else 0)
      (fun j => by simp only [S.wper])

theorem cdown_eq (S : Src n w lab b z) :
    cdown n (flab w lab z) = ((Finset.range n).filter fun j => lab j = .R).card := by
  have key : ∀ j, (if (flab w lab z j).isDown = true then 1 else 0) +
      (if 8 * z + 5 < 9 * w j then 1 else 0) =
      (if lab j = .R then 1 else 0) + (if 8 * z + 5 < 9 * w (j + 1) then 1 else 0) := by
    intro j
    by_cases h0 : 8 * z + 5 < 9 * w j
    · have h1 := S.high_next h0
      simp [flab_high h0, S.high_R h0, h0, h1, Row.isDown]
    by_cases h1 : 8 * z + 5 < 9 * w (j + 1)
    · rcases S.flab_mid h0 h1 with ⟨h2, h3⟩ | ⟨h2, h3⟩ <;> simp [h0, h1, h2, h3, Row.isDown]
    · rw [flab_low h0 h1]
      simp only [h0, h1, if_false, add_zero]
      rcases S.lab_cases j with hl | hl | hl | hl <;> simp [hl, Row.isDown]
  have hs := Finset.sum_congr rfl (fun j (_ : j ∈ Finset.range n) => key j)
  rw [Finset.sum_add_distrib, Finset.sum_add_distrib,
    sum_shift (g := fun j => if 8 * z + 5 < 9 * w j then 1 else 0)
      (fun j => by simp only [S.wper])] at hs
  rw [cdown_eq_sum, Finset.card_filter]
  omega

end Src

/-! ### Affine composition along a window and integer spacing -/

/-- The power of 3 in a row's numerator. -/
def Row.p3 (r : Row) : ℕ := if r.isDown = true then 3 else 2

/-- The power of 2 in a row's denominator. -/
def Row.q2 (r : Row) : ℕ := if r.isDown = true then 5 else 3

/-- A row's carry. -/
def Row.car : Row → ℤ
  | .P => 0
  | .A => 5
  | .B => -5
  | .R => 7
  | .D => 24
  | .E => 9

theorem Row.eqZ_iff (r : Row) (u u' : ℤ) :
    r.eqZ u u' ↔ 2 ^ r.q2 * u' = 3 ^ r.p3 * u + r.car := by
  cases r <;> simp only [Row.eqZ, Row.q2, Row.p3, Row.isDown, Row.car] <;> norm_num <;>
    constructor <;> intro h <;> linarith

/-- The numerator weight `J` of a row word. -/
def wJ (ω : List Row) : ℕ := (ω.map Row.p3).sum

/-- The denominator exponent `Q` of a row word. -/
def wQ (ω : List Row) : ℕ := (ω.map Row.q2).sum

/-- The carry of a row word: `2^Q y = 3^J x + C` along the word. -/
def wC : List Row → ℤ
  | [] => 0
  | r :: ω => 3 ^ wJ ω * r.car + 2 ^ r.q2 * wC ω

/-- The length-`l` row window at position `i`. -/
def win (L : ℕ → Row) (i l : ℕ) : List Row :=
  (List.range l).map fun k => L (i + k)

theorem win_succ (L : ℕ → Row) (i l : ℕ) : win L i (l + 1) = L i :: win L (i + 1) l := by
  simp only [win, List.range_succ_eq_map, List.map_cons, List.map_map, Nat.add_zero]
  congr 1
  apply List.map_congr_left
  intro k _
  simp only [Function.comp, Nat.succ_eq_add_one]
  congr 1
  omega

/-- The number of down rows among positions `i, ..., i + l - 1`. -/
def dcount (L : ℕ → Row) (i l : ℕ) : ℕ :=
  ∑ k ∈ Finset.range l, if (L (i + k)).isDown = true then 1 else 0

theorem wJ_win (L : ℕ → Row) : ∀ l i, wJ (win L i l) = 2 * l + dcount L i l := by
  intro l
  induction l with
  | zero => intro i; simp [win, wJ, dcount]
  | succ l ih =>
    intro i
    rw [win_succ]
    have h := ih (i + 1)
    simp only [wJ, List.map_cons, List.sum_cons] at h ⊢
    rw [h]
    simp only [dcount, Finset.sum_range_succ', Nat.add_zero]
    have e2 : (∑ k ∈ Finset.range l, if (L (i + (k + 1))).isDown = true then 1 else 0) =
        ∑ k ∈ Finset.range l, if (L (i + 1 + k)).isDown = true then 1 else 0 :=
      Finset.sum_congr rfl (fun k _ => by rw [show i + (k + 1) = i + 1 + k by omega])
    rw [e2]
    unfold Row.p3
    split_ifs <;> omega

namespace Ordered

variable {n : ℕ} {u : ℕ → ℤ} {L : ℕ → Row}

theorem compose (O : Ordered n u L) : ∀ l i,
    2 ^ wQ (win L i l) * u (i + l) = 3 ^ wJ (win L i l) * u i + wC (win L i l) := by
  intro l
  induction l with
  | zero => intro i; simp [win, wQ, wJ, wC]
  | succ l ih =>
    intro i
    rw [win_succ]
    have h1 := ih (i + 1)
    have h2 := (Row.eqZ_iff _ _ _).mp (O.row i)
    simp only [wQ, wJ, wC, List.map_cons, List.sum_cons] at h1 ⊢
    rw [show i + (l + 1) = i + 1 + l by omega, pow_add, pow_add]
    linear_combination (2 ^ (L i).q2 : ℤ) * h1 + (3 ^ (List.map Row.p3 (win L (i + 1) l)).sum : ℤ) * h2

theorem spacing (O : Ordered n u L) {i i' l : ℕ} (hne : i % n ≠ i' % n)
    (hw : win L i l = win L i' l) :
    (3 : ℤ) ^ wJ (win L i l) ≤ |u (i + l) - u (i' + l)| := by
  have h1 := O.compose l i
  have h2 := O.compose l i'
  rw [← hw] at h2
  have hd : (2 : ℤ) ^ wQ (win L i l) * (u (i + l) - u (i' + l)) =
      3 ^ wJ (win L i l) * (u i - u i') := by
    linear_combination h1 - h2
  have hdvd : (3 : ℤ) ^ wJ (win L i l) ∣ (u (i + l) - u (i' + l)) * 2 ^ wQ (win L i l) := by
    rw [mul_comm, hd]
    exact dvd_mul_right _ _
  have hcop : IsCoprime ((3 : ℤ) ^ wJ (win L i l)) (2 ^ wQ (win L i l)) :=
    IsCoprime.pow (by norm_num)
  have h3 := hcop.dvd_of_dvd_mul_right hdvd
  have hnz : u (i + l) - u (i' + l) ≠ 0 := by
    intro h
    have e := O.u_eq (sub_eq_zero.mp h)
    exact hne (Nat.ModEq.add_right_cancel' l e)
  exact Int.le_of_dvd (abs_pos.mpr hnz) ((dvd_abs _ _).mpr h3)

theorem rk_lt (O : Ordered n u L) (j : ℕ) : rk n u j < n := by
  have := O.rk_le j
  have := O.npos
  omega

theorem isDown_iff (O : Ordered n u L) (j : ℕ) :
    (L j).isDown = true ↔ n ≤ rk n u j + cdown n L :=
  (O.rk_succ j).2

theorem dcount_eq (O : Ordered n u L) (hc : cdown n L < n) (i : ℕ) :
    ∀ l, dcount L i l = (rk n u i + l * cdown n L) / n := by
  intro l
  induction l with
  | zero =>
    simp only [dcount, Finset.range_zero, Finset.sum_empty, Nat.zero_mul, Nat.add_zero]
    exact (Nat.div_eq_of_lt (O.rk_lt i)).symm
  | succ l ih =>
    have h1 : dcount L i (l + 1) = dcount L i l +
        (if (L (i + l)).isDown = true then 1 else 0) := Finset.sum_range_succ _ _
    have h2 := Nat.add_div O.npos (a := rk n u i + l * cdown n L) (b := cdown n L)
    rw [Nat.div_eq_of_lt hc, Nat.mod_eq_of_lt hc] at h2
    rw [h1, ih, if_congr (O.isDown_iff (i + l)) rfl rfl, O.rk_add i l,
      show rk n u i + (l + 1) * cdown n L = (rk n u i + l * cdown n L) + cdown n L by ring, h2]
    split_ifs <;> omega

end Ordered

/-! ### Mechanical windows: at most `L' + 1` binary contexts -/

/-- The binary down/up window of length `L'` read from rank `t`. -/
def gbits (n c t L' : ℕ) : List Bool :=
  (List.range L').map fun k => decide (n ≤ (t + k * c) % n + c)

theorem card_image_changes {α : Type} [DecidableEq α] (g : ℕ → α) : ∀ m,
    ((Finset.range (m + 1)).image g).card ≤
      1 + ((Finset.range m).filter fun t => g t ≠ g (t + 1)).card := by
  intro m
  induction m with
  | zero => simp
  | succ m ih =>
    have e1 : Finset.range (m + 1 + 1) = insert (m + 1) (Finset.range (m + 1)) :=
      Finset.range_add_one
    have e2 : Finset.range (m + 1) = insert m (Finset.range m) := Finset.range_add_one
    rw [e1, Finset.image_insert]
    conv_rhs => rw [e2, Finset.filter_insert]
    by_cases h : g m = g (m + 1)
    · have hm : g (m + 1) ∈ (Finset.range (m + 1)).image g :=
        Finset.mem_image.mpr ⟨m, by simp, h⟩
      rw [Finset.insert_eq_of_mem hm, if_neg (not_not.mpr h)]
      exact ih
    · rw [if_pos h, Finset.card_insert_of_notMem (s := (Finset.range m).filter _) (a := m)
        (by simp)]
      exact (Finset.card_insert_le _ _).trans (by omega)

theorem gbits_change {n c t L' : ℕ} (hn : 1 < n) (hc : 2 * c < n) (ht : t + 1 < n)
    (h : gbits n c t L' ≠ gbits n c (t + 1) L') :
    ∃ j, 1 ≤ j ∧ j ≤ L' ∧ (t + 1 + j * c) % n = 0 := by
  have : ∃ k, k < L' ∧ decide (n ≤ (t + k * c) % n + c) ≠
      decide (n ≤ (t + 1 + k * c) % n + c) := by
    by_contra hcon
    push Not at hcon
    apply h
    unfold gbits
    apply List.map_congr_left
    intro k hk
    exact hcon k (List.mem_range.mp hk)
  obtain ⟨k, hk, hne⟩ := this
  have ha := Nat.mod_lt (t + k * c) (by omega : 0 < n)
  have hm1 : (t + 1 + k * c) % n = ((t + k * c) % n + 1) % n := by
    rw [show t + 1 + k * c = (t + k * c) + 1 by ring, Nat.add_mod (t + k * c),
      Nat.mod_eq_of_lt hn]
  have hm2 : (t + 1 + (k + 1) * c) % n = ((t + k * c) % n + (1 + c)) % n := by
    rw [show t + 1 + (k + 1) * c = (t + k * c) + (1 + c) by ring, Nat.add_mod (t + k * c),
      Nat.mod_eq_of_lt (by omega : 1 + c < n)]
  have hk0 : k = 0 → (t + k * c) % n = t := fun h => by
    subst h
    simp only [Nat.zero_mul, Nat.add_zero]
    exact Nat.mod_eq_of_lt (by omega)
  rw [hm1] at hne
  generalize (t + k * c) % n = a at ha hne hm1 hm2 hk0
  rcases Nat.lt_or_ge (a + 1) n with h3 | h3
  · rw [Nat.mod_eq_of_lt h3] at hne
    refine ⟨k + 1, by omega, by omega, ?_⟩
    have h4 : a + 1 + c = n := by
      by_contra h5
      apply hne
      simp only [decide_eq_decide]
      omega
    rw [hm2, show a + (1 + c) = n by omega, Nat.mod_self]
  · have h4 : a + 1 = n := by omega
    refine ⟨k, ?_, hk.le, ?_⟩
    · rcases Nat.eq_zero_or_pos k with h0 | h0
      · have := hk0 h0
        omega
      · exact h0
    · rw [hm1, h4, Nat.mod_self]

theorem card_gbits (n c L' : ℕ) (hn : 1 < n) (hc : 2 * c < n) :
    ((Finset.range n).image fun t => gbits n c t L').card ≤ L' + 1 := by
  have h1 := card_image_changes (fun t => gbits n c t L') (n - 1)
  rw [show n - 1 + 1 = n by omega] at h1
  have h2 : ((Finset.range (n - 1)).filter fun t => gbits n c t L' ≠ gbits n c (t + 1) L') ⊆
      (Finset.Icc 1 L').biUnion fun j =>
        (Finset.range (n - 1)).filter fun t => (t + 1 + j * c) % n = 0 := by
    intro t ht
    rw [Finset.mem_filter, Finset.mem_range] at ht
    obtain ⟨j, hj1, hj2, hj3⟩ := gbits_change hn hc (by omega) ht.2
    rw [Finset.mem_biUnion]
    exact ⟨j, Finset.mem_Icc.mpr ⟨hj1, hj2⟩, Finset.mem_filter.mpr ⟨by simp; omega, hj3⟩⟩
  have h3 := (Finset.card_le_card h2).trans Finset.card_biUnion_le
  have h4 : ∀ j ∈ Finset.Icc 1 L',
      ((Finset.range (n - 1)).filter fun t => (t + 1 + j * c) % n = 0).card ≤ 1 := by
    intro j _
    apply Finset.card_le_one.mpr
    intro a ha a' ha'
    rw [Finset.mem_filter, Finset.mem_range] at ha ha'
    have e : (a + 1 + j * c) % n = (a' + 1 + j * c) % n := by rw [ha.2, ha'.2]
    have e2 : a % n = a' % n := Nat.ModEq.add_right_cancel' 1
      (Nat.ModEq.add_right_cancel' (j * c) e)
    rwa [Nat.mod_eq_of_lt (by omega), Nat.mod_eq_of_lt (by omega)] at e2
  have h5 := Finset.sum_le_sum h4
  simp only [Finset.sum_const, Nat.card_Icc, smul_eq_mul, Nat.mul_one, Nat.add_sub_cancel] at h5
  omega

/-! ### Decorated contexts and the bounded-decoration collision -/

/-- The binary down/up window of length `l + 2` at position `i`. -/
def ext (L : ℕ → Row) (i l : ℕ) : List Bool :=
  (List.range (l + 2)).map fun k => (L (i + k)).isDown

/-- The double-up slots of an extended binary window: positions
`k ≤ l` with up rows at `k` and `k + 1`. -/
def maskOf (l : ℕ) (e : List Bool) : Finset ℕ :=
  (Finset.range (l + 1)).filter fun k => e.getD k true = false ∧ e.getD (k + 1) true = false

/-- The context word read from an extended binary window and a set of
`A` positions. -/
def decode (l : ℕ) (e : List Bool) (s : Finset ℕ) : List Row :=
  (List.range l).map fun k =>
    if e.getD (k + 1) false = true then .R
    else if k + 1 ∈ s then .A else if k ∈ s then .B else .P

/-- The `A` positions of the window at `i` (offsets `0, ..., l`). -/
def aset (L : ℕ → Row) (i l : ℕ) : Finset ℕ :=
  (Finset.range (l + 1)).filter fun k => L (i + k) = .A

/-- A window meeting a `D` or `E` row (offsets `0, ..., l + 1`). -/
def bad (L : ℕ → Row) (i l : ℕ) : Prop :=
  ∃ k, k < l + 2 ∧ (L (i + k)).isDE = true

instance instDecidableBadL2914 (L : ℕ → Row) (i l : ℕ) : Decidable (bad L i l) := by
  unfold bad
  infer_instance

theorem ext_getD (L : ℕ → Row) (i l : ℕ) {k : ℕ} (hk : k < l + 2) (d : Bool) :
    (ext L i l).getD k d = (L (i + k)).isDown :=
  getD_map_range _ _ _ hk

theorem row_up {r : Row} (h : r.isDown = false) : r = .P ∨ r = .A ∨ r = .B := by
  cases r <;> simp_all [Row.isDown]

theorem row_down {r : Row} (h : r.isDown = true) (h2 : r.isDE = false) : r = .R := by
  cases r <;> simp_all [Row.isDown, Row.isDE]

namespace Ordered

variable {n : ℕ} {u : ℕ → ℤ} {L : ℕ → Row}

theorem no_dd (O : Ordered n u L) (hc : 2 * cdown n L < n) (j : ℕ)
    (h1 : (L j).isDown = true) : (L (j + 1)).isDown = false := by
  have a := (O.isDown_iff j).mp h1
  have r := (O.rk_succ j).1
  have hl := O.rk_lt j
  by_contra h2
  rw [Bool.not_eq_false] at h2
  have b := (O.isDown_iff (j + 1)).mp h2
  rw [r, Nat.mod_eq_sub_mod a, Nat.mod_eq_of_lt (by omega)] at b
  omega

theorem ext_eq (O : Ordered n u L) (i l : ℕ) :
    ext L i l = gbits n (cdown n L) (rk n u i) (l + 2) := by
  unfold ext gbits
  apply List.map_congr_left
  intro k _
  have h := O.isDown_iff (i + k)
  rw [O.rk_add i k] at h
  cases hb : (L (i + k)).isDown
  · rw [hb] at h
    simp only [Bool.false_eq_true, false_iff] at h
    simp [h]
  · rw [hb] at h
    simp only [true_iff] at h
    simp [h]

theorem decode_ok (hA : ∀ j, L j = .A → L (j + 1) = .B ∨ L (j + 1) = .E)
    (hB : ∀ j, L (j + 1) = .B → L j = .A ∨ L j = .D ∨ L j = .E) {i l : ℕ}
    (hb : ¬ bad L i l) : win L (i + 1) l = decode l (ext L i l) (aset L i l) := by
  unfold win decode
  apply List.map_congr_left
  intro k hk
  rw [List.mem_range] at hk
  have nb : ∀ m, m < l + 2 → (L (i + m)).isDE = false := by
    intro m hm
    by_contra h
    exact hb ⟨m, hm, by simpa using h⟩
  rw [ext_getD L i l (by omega)]
  have e : i + 1 + k = i + k + 1 := by omega
  have e2 : i + (k + 1) = i + k + 1 := by omega
  rw [e, e2]
  have m1 : k + 1 ∈ aset L i l ↔ L (i + k + 1) = .A := by
    simp only [aset, Finset.mem_filter, Finset.mem_range, e2]
    exact ⟨fun h => h.2, fun h => ⟨by omega, h⟩⟩
  have m0 : k ∈ aset L i l ↔ L (i + k) = .A := by
    simp only [aset, Finset.mem_filter, Finset.mem_range]
    exact ⟨fun h => h.2, fun h => ⟨by omega, h⟩⟩
  have n1 := nb (k + 1) (by omega)
  have n0 := nb k (by omega)
  rw [e2] at n1
  simp only [m1, m0]
  cases hd : (L (i + k + 1)).isDown
  · rcases row_up hd with h | h | h
    · have h0 : L (i + k) ≠ .A := by
        intro ha
        rcases hA (i + k) ha with h' | h' <;> rw [h] at h' <;> cases h'
      simp [h, h0]
    · simp [h]
    · have h0 : L (i + k) = .A := by
        rcases hB (i + k) h with h' | h' | h'
        · exact h'
        · rw [h'] at n0
          cases n0
        · rw [h'] at n0
          cases n0
      simp [h, h0]
  · have := row_down hd n1
    simp [this]

theorem aset_sub (hA : ∀ j, L j = .A → L (j + 1) = .B ∨ L (j + 1) = .E) {i l : ℕ}
    (hb : ¬ bad L i l) : aset L i l ⊆ maskOf l (ext L i l) := by
  intro k hk
  simp only [aset, Finset.mem_filter, Finset.mem_range] at hk
  simp only [maskOf, Finset.mem_filter, Finset.mem_range]
  refine ⟨hk.1, ?_, ?_⟩
  · rw [ext_getD L i l (by omega), hk.2]
    rfl
  · rw [ext_getD L i l (by omega)]
    rcases hA (i + k) hk.2 with h | h
    · rw [show i + (k + 1) = i + k + 1 by omega, h]
      rfl
    · exfalso
      exact hb ⟨k + 1, by omega, by rw [show i + (k + 1) = i + k + 1 by omega, h]; rfl⟩

theorem mask_card (O : Ordered n u L) (hc : 2 * cdown n L < n) (i l : ℕ) :
    (maskOf l (ext L i l)).card + 2 * dcount L (i + 1) l ≤ l + 1 := by
  have hm : (maskOf l (ext L i l)).card = ∑ k ∈ Finset.range (l + 1),
      if (L (i + k)).isDown = false ∧ (L (i + (k + 1))).isDown = false then 1 else 0 := by
    rw [maskOf, Finset.card_filter]
    apply Finset.sum_congr rfl
    intro k hk
    rw [Finset.mem_range] at hk
    rw [ext_getD L i l (by omega), ext_getD L i l (by omega)]
  have hpt : ∀ k, (if (L (i + k)).isDown = false ∧ (L (i + (k + 1))).isDown = false then 1 else 0)
      + (if (L (i + k)).isDown = true then 1 else 0)
      + (if (L (i + (k + 1))).isDown = true then 1 else 0) ≤ 1 := by
    intro k
    have hnd := O.no_dd hc (i + k)
    rw [show i + k + 1 = i + (k + 1) by omega] at hnd
    cases h1 : (L (i + k)).isDown <;> cases h2 : (L (i + (k + 1))).isDown <;> simp_all
  have hs := Finset.sum_le_sum (fun k (_ : k ∈ Finset.range (l + 1)) => hpt k)
  rw [Finset.sum_add_distrib, Finset.sum_add_distrib, ← hm] at hs
  simp only [Finset.sum_const, Finset.card_range, smul_eq_mul, Nat.mul_one] at hs
  have hd : dcount L (i + 1) l = ∑ k ∈ Finset.range l,
      if (L (i + (k + 1))).isDown = true then 1 else 0 :=
    Finset.sum_congr rfl (fun k _ => by rw [show i + 1 + k = i + (k + 1) by omega])
  have h1 : dcount L (i + 1) l ≤ ∑ k ∈ Finset.range (l + 1),
      if (L (i + k)).isDown = true then 1 else 0 := by
    rw [Finset.sum_range_succ', hd]
    omega
  have h2 : dcount L (i + 1) l ≤ ∑ k ∈ Finset.range (l + 1),
      if (L (i + (k + 1))).isDown = true then 1 else 0 := by
    rw [Finset.sum_range_succ, hd]
    omega
  omega

theorem collision (O : Ordered n u L)
    (hA : ∀ j, L j = .A → L (j + 1) = .B ∨ L (j + 1) = .E)
    (hB : ∀ j, L (j + 1) = .B → L j = .A ∨ L j = .D ∨ L j = .E)
    (hs1 : 9 * n < 22 * cdown n L) (hs2 : 2 * cdown n L < n) {l : ℕ}
    (hcount : (l + 3) * 2 ^ (l + 1 - 2 * (9 * l / 22)) +
      (l + 2) * ((Finset.range n).filter fun j => (L j).isDE = true).card < n) :
    ∃ p q, (3 : ℤ) ^ (2 * l + 9 * l / 22) ≤ u p - u q := by
  have hn1 : 1 < n := by omega
  have hcn : cdown n L < n := by omega
  set f' := ((Finset.range n).filter fun j => (L j).isDE = true).card with hf'
  set ExtS := (Finset.range n).image fun i => ext L i l with hExtS
  set G := ExtS.biUnion fun e => (maskOf l e).powerset.image (decode l e) with hG
  set Bd := (Finset.range n).filter fun i => bad L i l with hBd
  have hmaps : Set.MapsTo (fun i => win L (i + 1) l) ↑(Finset.range n)
      ↑(Bd.image (fun i => win L (i + 1) l) ∪ G : Finset (List Row)) := by
    intro i hi
    rw [Finset.mem_coe, Finset.mem_union]
    by_cases hb : bad L i l
    · left
      exact Finset.mem_image.mpr ⟨i, Finset.mem_filter.mpr ⟨hi, hb⟩, rfl⟩
    · right
      rw [hG, Finset.mem_biUnion]
      refine ⟨ext L i l, Finset.mem_image.mpr ⟨i, hi, rfl⟩, ?_⟩
      rw [Finset.mem_image]
      exact ⟨aset L i l, Finset.mem_powerset.mpr (aset_sub hA hb), (decode_ok hA hB hb).symm⟩
  have hBd : Bd.card ≤ (l + 2) * f' := by
    have hsub : Bd ⊆ (Finset.range (l + 2)).biUnion fun k =>
        (Finset.range n).filter fun i => (L (i + k)).isDE = true := by
      intro i hi
      rw [hBd, Finset.mem_filter] at hi
      obtain ⟨k, hk, hk2⟩ := hi.2
      rw [Finset.mem_biUnion]
      exact ⟨k, Finset.mem_range.mpr hk, Finset.mem_filter.mpr ⟨hi.1, hk2⟩⟩
    refine (Finset.card_le_card hsub).trans (Finset.card_biUnion_le.trans ?_)
    rw [Finset.sum_congr rfl (fun k _ => card_shift_k (p := fun j => (L j).isDE = true)
      (fun j => by rw [O.Lper]) k)]
    rw [Finset.sum_const, Finset.card_range, smul_eq_mul]
  have hext : ExtS.card ≤ l + 3 := by
    have hsub : ExtS ⊆ (Finset.range n).image fun t => gbits n (cdown n L) t (l + 2) := by
      intro e he
      rw [hExtS, Finset.mem_image] at he
      obtain ⟨i, _, rfl⟩ := he
      rw [Finset.mem_image]
      exact ⟨rk n u i, Finset.mem_range.mpr (O.rk_lt i), (O.ext_eq i l).symm⟩
    exact (Finset.card_le_card hsub).trans (card_gbits n _ _ hn1 hs2)
  have hq : 9 * l / 22 * n ≤ l * cdown n L := by
    have h1 := Nat.div_mul_le_self (9 * l) 22
    nlinarith [Nat.mul_le_mul_right n h1, Nat.mul_le_mul_left l hs1.le]
  have hdc : ∀ i, 9 * l / 22 ≤ dcount L (i + 1) l := by
    intro i
    rw [O.dcount_eq hcn]
    calc 9 * l / 22 ≤ l * cdown n L / n := (Nat.le_div_iff_mul_le O.npos).mpr hq
      _ ≤ _ := Nat.div_le_div_right (by omega)
  have hG' : G.card ≤ (l + 3) * 2 ^ (l + 1 - 2 * (9 * l / 22)) := by
    refine Finset.card_biUnion_le.trans ?_
    calc ∑ e ∈ ExtS, ((maskOf l e).powerset.image (decode l e)).card
        ≤ ∑ e ∈ ExtS, 2 ^ (l + 1 - 2 * (9 * l / 22)) := by
          apply Finset.sum_le_sum
          intro e he
          rw [hExtS, Finset.mem_image] at he
          obtain ⟨i, _, rfl⟩ := he
          refine Finset.card_image_le.trans ?_
          rw [Finset.card_powerset]
          apply Nat.pow_le_pow_right (by norm_num)
          have := O.mask_card hs2 i l
          have := hdc i
          omega
      _ ≤ (l + 3) * 2 ^ (l + 1 - 2 * (9 * l / 22)) := by
          rw [Finset.sum_const, smul_eq_mul]
          exact Nat.mul_le_mul_right _ hext
  have hcard : (Bd.image (fun i => win L (i + 1) l) ∪ G).card < (Finset.range n).card := by
    rw [Finset.card_range]
    refine lt_of_le_of_lt (Finset.card_union_le _ _) ?_
    have := Finset.card_image_le (s := Bd) (f := fun i => win L (i + 1) l)
    omega
  obtain ⟨i, hi, i', hi', hne, heq⟩ :=
    Finset.exists_ne_map_eq_of_card_lt_of_maps_to hcard hmaps
  rw [Finset.mem_range] at hi hi'
  have hmod : (i + 1) % n ≠ (i' + 1) % n := by
    intro h
    exact hne (by
      have := Nat.ModEq.add_right_cancel' 1 h
      rwa [Nat.ModEq, Nat.mod_eq_of_lt hi, Nat.mod_eq_of_lt hi'] at this)
  have hsp := O.spacing hmod heq
  rw [wJ_win] at hsp
  have hpow : (3 : ℤ) ^ (2 * l + 9 * l / 22) ≤ 3 ^ (2 * l + dcount L (i + 1) l) :=
    pow_le_pow_right₀ (by norm_num) (by have := hdc i; omega)
  rcases abs_cases (u (i + 1 + l) - u (i' + 1 + l)) with ⟨h1, _⟩ | ⟨h1, _⟩
  · exact ⟨i + 1 + l, i' + 1 + l, by linarith⟩
  · exact ⟨i' + 1 + l, i + 1 + l, by linarith⟩

end Ordered

/-! ### Slopes from positive unit forcing, and the effective tail -/

theorem slope_low {F K n c : ℕ} (hF : F = 3 * n + 2 * c) (hK : K = 2 * n + c) (hK0 : 0 < K)
    (hlow : 3 ^ K < 2 ^ F) : 9 * n < 22 * c := by
  by_contra h
  have h1 : 53 * F ≤ 84 * K := by omega
  have h2 : (3 ^ 53) ^ K < (2 ^ 84) ^ K := by
    calc (3 ^ 53) ^ K = (3 ^ K) ^ 53 := by rw [← pow_mul, ← pow_mul, Nat.mul_comm]
      _ < (2 ^ F) ^ 53 := Nat.pow_lt_pow_left hlow (by norm_num)
      _ = 2 ^ (53 * F) := by rw [← pow_mul, Nat.mul_comm]
      _ ≤ 2 ^ (84 * K) := Nat.pow_le_pow_right (by norm_num) h1
      _ = (2 ^ 84) ^ K := by rw [← pow_mul]
  have h3 := (Nat.pow_lt_pow_iff_left (by omega)).mp h2
  norm_num at h3

theorem slope_high {F K n c m : ℕ} (hF : F = 3 * n + 2 * c) (hK : K = 2 * n + c)
    (hK0 : 0 < K) (hm : 47 ≤ m) (hup : 2 ^ F * m ^ K ≤ (3 * m + 1) ^ K) : 2 * c < n := by
  by_contra h
  have h1 : 8 * K ≤ 5 * F := by omega
  have h2 : (2 ^ 8 * m ^ 5) ^ K ≤ ((3 * m + 1) ^ 5) ^ K := by
    calc (2 ^ 8 * m ^ 5) ^ K = 2 ^ (8 * K) * (m ^ K) ^ 5 := by
          rw [mul_pow, ← pow_mul, ← pow_mul, ← pow_mul, Nat.mul_comm K 5]
      _ ≤ 2 ^ (5 * F) * (m ^ K) ^ 5 :=
          Nat.mul_le_mul_right _ (Nat.pow_le_pow_right (by norm_num) h1)
      _ = (2 ^ F * m ^ K) ^ 5 := by ring
      _ ≤ ((3 * m + 1) ^ K) ^ 5 := Nat.pow_le_pow_left hup 5
      _ = ((3 * m + 1) ^ 5) ^ K := by rw [← pow_mul, ← pow_mul, Nat.mul_comm K 5]
  have h3 := (Nat.pow_le_pow_iff_left (by omega)).mp h2
  have h4 : (3 * m + 1) ^ 5 * 47 ^ 5 ≤ 142 ^ 5 * m ^ 5 := by
    rw [← mul_pow, ← mul_pow]
    exact Nat.pow_le_pow_left (by omega) 5
  have h5 : 142 ^ 5 * m ^ 5 < 2 ^ 8 * 47 ^ 5 * m ^ 5 :=
    Nat.mul_lt_mul_of_pos_right (by norm_num) (by positivity)
  have h6 : 2 ^ 8 * m ^ 5 * 47 ^ 5 ≤ (3 * m + 1) ^ 5 * 47 ^ 5 := Nat.mul_le_mul_right _ h3
  nlinarith

theorem slope_sharp {F K n c m : ℕ} (hF : F = 3 * n + 2 * c) (hK : K = 2 * n + c)
    (hK0 : 0 < K) (hm : 13822 ≤ m) (hup : 2 ^ F * m ^ K ≤ (3 * m + 1) ^ K) :
    100 * K < 241 * n := by
  by_contra h
  have h1 : 382 * K ≤ 241 * F := by omega
  have h2 : (2 ^ 382 * m ^ 241) ^ K ≤ ((3 * m + 1) ^ 241) ^ K := by
    calc (2 ^ 382 * m ^ 241) ^ K = 2 ^ (382 * K) * (m ^ K) ^ 241 := by
          rw [mul_pow, ← pow_mul, ← pow_mul, ← pow_mul, Nat.mul_comm K 241]
      _ ≤ 2 ^ (241 * F) * (m ^ K) ^ 241 :=
          Nat.mul_le_mul_right _ (Nat.pow_le_pow_right (by norm_num) h1)
      _ = (2 ^ F * m ^ K) ^ 241 := by ring
      _ ≤ ((3 * m + 1) ^ K) ^ 241 := Nat.pow_le_pow_left hup 241
      _ = ((3 * m + 1) ^ 241) ^ K := by rw [← pow_mul, ← pow_mul, Nat.mul_comm K 241]
  have h3 := (Nat.pow_le_pow_iff_left (by omega)).mp h2
  have h4 : (3 * m + 1) ^ 241 * 27643 ^ 241 ≤ 82931 ^ 241 * m ^ 241 := by
    rw [← mul_pow, ← mul_pow]
    exact Nat.pow_le_pow_left (by omega) 241
  have h5 : (82931 : ℕ) ^ 241 < 2 ^ 382 * 27643 ^ 241 := by decide +kernel
  have h6 : 82931 ^ 241 * m ^ 241 < 2 ^ 382 * 27643 ^ 241 * m ^ 241 :=
    Nat.mul_lt_mul_of_pos_right h5 (by positivity)
  have h7 : 2 ^ 382 * m ^ 241 * 27643 ^ 241 ≤ (3 * m + 1) ^ 241 * 27643 ^ 241 :=
    Nat.mul_le_mul_right _ h3
  have h8 : 2 ^ 382 * 27643 ^ 241 * m ^ 241 = 2 ^ 382 * m ^ 241 * 27643 ^ 241 := by ring
  omega

theorem tail_step {s l : ℕ} (hl : 20 ≤ l)
    (h1 : (l + 3) * 2 ^ (l + 1 - 2 * (9 * l / 22)) + 54000000 * l < 2 ^ s)
    (h2 : 20 ^ 10 * (241 * 2 ^ (s + 1)) ^ 143 <
      100 ^ 143 * 3 ^ (10 * (2 * l + 9 * l / 22))) :
    (l + 22 + 3) * 2 ^ (l + 22 + 1 - 2 * (9 * (l + 22) / 22)) + 54000000 * (l + 22) <
        2 ^ (s + 5) ∧
      20 ^ 10 * (241 * 2 ^ (s + 5 + 1)) ^ 143 <
        100 ^ 143 * 3 ^ (10 * (2 * (l + 22) + 9 * (l + 22) / 22)) := by
  have e1 : l + 22 + 1 - 2 * (9 * (l + 22) / 22) = (l + 1 - 2 * (9 * l / 22)) + 4 := by omega
  have e2 : 10 * (2 * (l + 22) + 9 * (l + 22) / 22) = 10 * (2 * l + 9 * l / 22) + 530 := by
    omega
  rw [e1, e2]
  generalize l + 1 - 2 * (9 * l / 22) = E at h1 ⊢
  generalize 10 * (2 * l + 9 * l / 22) = J at h2 ⊢
  constructor
  · have hX : 0 ≤ 2 ^ E := Nat.zero_le _
    rw [pow_add, pow_add]
    nlinarith
  · have e3 : (241 * 2 ^ (s + 5 + 1)) ^ 143 = (241 * 2 ^ (s + 1)) ^ 143 * 2 ^ 715 := by
      rw [show s + 5 + 1 = s + 1 + 5 by ring, pow_add, ← mul_assoc, mul_pow,
        ← pow_mul]
    rw [e3, pow_add 3 J 530]
    calc 20 ^ 10 * ((241 * 2 ^ (s + 1)) ^ 143 * 2 ^ 715)
        = (20 ^ 10 * (241 * 2 ^ (s + 1)) ^ 143) * 2 ^ 715 := by ring
      _ < (100 ^ 143 * 3 ^ J) * 3 ^ 530 := Nat.mul_lt_mul'' h2 (by decide +kernel)
      _ = 100 ^ 143 * (3 ^ J * 3 ^ 530) := by ring

theorem tail_window : ∀ s, 34 ≤ s → ∃ l, 20 ≤ l ∧
    (l + 3) * 2 ^ (l + 1 - 2 * (9 * l / 22)) + 54000000 * l < 2 ^ s ∧
    20 ^ 10 * (241 * 2 ^ (s + 1)) ^ 143 < 100 ^ 143 * 3 ^ (10 * (2 * l + 9 * l / 22)) := by
  intro s
  induction s using Nat.strong_induction_on with
  | _ s ih =>
    intro hs
    by_cases h39 : s < 39
    · interval_cases s
      · exact ⟨137, by norm_num, by decide +kernel, by decide +kernel⟩
      · exact ⟨142, by norm_num, by decide +kernel, by decide +kernel⟩
      · exact ⟨145, by norm_num, by decide +kernel, by decide +kernel⟩
      · exact ⟨150, by norm_num, by decide +kernel, by decide +kernel⟩
      · exact ⟨153, by norm_num, by decide +kernel, by decide +kernel⟩
    · obtain ⟨l, hl, h1, h2⟩ := ih (s - 5) (by omega) (by omega)
      have h := tail_step hl h1 h2
      rw [show s - 5 + 5 = s by omega] at h
      exact ⟨l + 22, by omega, h.1, h.2⟩

theorem final_contra {J s m K : ℕ}
    (hJ : 20 ^ 10 * (241 * 2 ^ (s + 1)) ^ 143 < 100 ^ 143 * 3 ^ (10 * J))
    (hm : 27 * 3 ^ J < 2 * m) (hmK : m ^ 10 < 240 ^ 10 * K ^ 143)
    (hK : 100 * K < 241 * 2 ^ (s + 1)) : False := by
  have h1 : (27 * 3 ^ J) ^ 10 < (2 * m) ^ 10 := Nat.pow_lt_pow_left hm (by norm_num)
  have h3 : (100 * K) ^ 143 < (241 * 2 ^ (s + 1)) ^ 143 := Nat.pow_lt_pow_left hK (by norm_num)
  rw [mul_pow, mul_pow] at h1
  rw [mul_pow] at h3
  rw [show 10 * J = J * 10 by ring, pow_mul] at hJ
  generalize (3 ^ J) ^ 10 = X at h1 hJ
  generalize (241 * 2 ^ (s + 1)) ^ 143 = B at h3 hJ
  generalize m ^ 10 = M at h1 hmK
  generalize K ^ 143 = Kp at h3 hmK
  norm_num at h1 h3 hJ hmK
  nlinarith

/-! ### The qualified logarithm inequality bounds the least state -/

theorem m_bound (hmeas : Collatz.L328.measure) {F K m : ℕ} (hK : 0 < K) (hm : 1 ≤ m)
    (hlow : 3 ^ K < 2 ^ F) (hup : 2 ^ F * m ^ K ≤ (3 * m + 1) ^ K) :
    m ^ 10 < 240 ^ 10 * K ^ 143 := by
  have h := hmeas (F : ℤ) (K : ℤ) (by exact_mod_cast hK)
  push_cast at h
  have hKr : (0 : ℝ) < K := by exact_mod_cast hK
  have hmr : (0 : ℝ) < m := by exact_mod_cast (show 0 < m by omega)
  have hlog2 : (1 / 2 : ℝ) < Real.log 2 := by
    have := Real.log_two_gt_d9
    linarith
  have hl2pos : (0 : ℝ) < Real.log 2 := by linarith
  have hL3 : Collatz.L328.L3 = Real.log 3 / Real.log 2 := rfl
  have hlow' : (K : ℝ) * Real.log 3 < F * Real.log 2 := by
    have h1 : ((3 : ℝ) ^ K) < 2 ^ F := by exact_mod_cast hlow
    have h2 := Real.log_lt_log (by positivity) h1
    rwa [Real.log_pow, Real.log_pow] at h2
  have hup' : (F : ℝ) * Real.log 2 + K * Real.log m ≤ K * Real.log (3 * m + 1) := by
    have h1 : ((2 : ℝ) ^ F * (m : ℝ) ^ K) ≤ (3 * (m : ℝ) + 1) ^ K := by exact_mod_cast hup
    have h2 := Real.log_le_log (by positivity) h1
    rwa [Real.log_mul (by positivity) (by positivity), Real.log_pow, Real.log_pow,
      Real.log_pow] at h2
  have hl : Real.log (3 * m + 1) ≤ Real.log 3 + Real.log m + 1 / (3 * m) := by
    have h1 : Real.log ((3 * m + 1) / (3 * m)) ≤ (3 * m + 1) / (3 * m) - 1 :=
      Real.log_le_sub_one_of_pos (by positivity)
    rw [Real.log_div (by positivity) (by positivity),
      Real.log_mul (by norm_num) (by positivity)] at h1
    have h3 : (3 * (m : ℝ) + 1) / (3 * m) - 1 = 1 / (3 * m) := by
      field_simp
      ring
    linarith
  have hF : (F : ℝ) * Real.log 2 - K * Real.log 3 ≤ K * (1 / (3 * m)) := by nlinarith
  have hpos : 0 < (F : ℝ) / K - Real.log 3 / Real.log 2 := by
    rw [sub_pos, div_lt_div_iff₀ hl2pos hKr]
    linarith
  have hε : (F : ℝ) / K - Real.log 3 / Real.log 2 ≤ 1 / (3 * m * Real.log 2) := by
    have e : (F : ℝ) / K - Real.log 3 / Real.log 2 =
        (F * Real.log 2 - K * Real.log 3) / (K * Real.log 2) := by
      field_simp
    rw [e, div_le_div_iff₀ (by positivity) (by positivity)]
    calc (F * Real.log 2 - K * Real.log 3) * (3 * m * Real.log 2)
        ≤ (K * (1 / (3 * m))) * (3 * m * Real.log 2) :=
          mul_le_mul_of_nonneg_right hF (by positivity)
      _ = 1 * (K * Real.log 2) := by
          field_simp
  rw [hL3, abs_sub_comm, abs_of_pos hpos] at h
  have h4 : 1 / (360 * (K : ℝ) ^ (143 / 10 : ℝ)) < 1 / (3 * m * Real.log 2) :=
    lt_of_lt_of_le h hε
  rw [one_div_lt_one_div (by positivity) (by positivity)] at h4
  have h5 : (m : ℝ) < 240 * (K : ℝ) ^ (143 / 10 : ℝ) := by nlinarith
  have h6 : (m : ℝ) ^ 10 < (240 * (K : ℝ) ^ (143 / 10 : ℝ)) ^ 10 :=
    pow_lt_pow_left₀ h5 (by positivity) (by norm_num)
  rw [mul_pow, ← Real.rpow_natCast ((K : ℝ) ^ (143 / 10 : ℝ)) 10,
    ← Real.rpow_mul (by positivity)] at h6
  have e7 : (143 / 10 : ℝ) * ((10 : ℕ) : ℝ) = ((143 : ℕ) : ℝ) := by norm_num
  rw [e7, Real.rpow_natCast] at h6
  exact_mod_cast h6

/-! ### The physical returns -/

section Physical

variable {H : ℕ} {x : ℕ → ℕ} {K : ℕ}

theorem step_eq (hC : OddCycle x K) (i : ℕ) : 2 ^ expo x i * x (i + 1) = 3 * x i + 1 := by
  rw [hC.step i, expo, syracuse]
  exact two_pow_padicValNat_mul_oddPart _

theorem src_facts {t : ℕ} (ht : (x t : ℤ) ∈ J H) :
    2 ^ H ≤ x t ∧ x t < 2 * 2 ^ H ∧ x t % 4 = 3 ∧ 4 * 2 ^ H ≤ 3 * x t + 1 := by
  simp only [J, Set.mem_setOf_eq] at ht
  have e : ((2 ^ H : ℕ) : ℤ) = (2 : ℤ) ^ H := by push_cast; rfl
  obtain ⟨h1, h2, h3, h4⟩ := ht
  rw [← e] at h1 h2 h4
  omega

theorem retWord_length (t : ℕ) : (retWord H x t).length = retTime H x t := by
  simp [retWord]

theorem ret_spec (hR : ReturnWords H x) {t : ℕ} (ht : (x t : ℤ) ∈ J H) :
    0 < retTime H x t ∧ (x (t + retTime H x t) : ℤ) ∈ J H ∧
      ∀ k, 0 < k → k < retTime H x t → (x (t + k) : ℤ) ∉ J H := by
  have hpos : 0 < retTime H x t := by
    rw [← retWord_length]
    rcases hR.2.2 t ht with h | h | h <;> rw [h] <;> simp [wordP, wordR, wordV]
  have hne : {j : ℕ | 0 < j ∧ (x (t + j) : ℤ) ∈ J H}.Nonempty := by
    by_contra hc
    rw [Set.not_nonempty_iff_eq_empty] at hc
    have : retTime H x t = 0 := by
      unfold retTime
      rw [hc, Nat.sInf_empty]
    omega
  have hm := Nat.sInf_mem hne
  refine ⟨hpos, hm.2, fun k hk1 hk2 hk3 => ?_⟩
  exact Nat.notMem_of_lt_sInf hk2 ⟨hk1, hk3⟩

theorem word_expo {t : ℕ} {w : List ℕ} (h : retWord H x t = w) :
    retTime H x t = w.length ∧ ∀ k, k < w.length → expo x (t + k) = w.getD k 0 := by
  refine ⟨by rw [← retWord_length, h], fun k hk => ?_⟩
  have hk' : k < retTime H x t := by rw [← retWord_length, h]; exact hk
  rw [← h, retWord]
  exact (getD_map_range _ (fun k => expo x (t + k)) _ hk').symm

theorem ret_cases (hC : OddCycle x K) (hR : ReturnWords H x) {t : ℕ} (ht : (x t : ℤ) ∈ J H) :
    (retWord H x t = wordP ∧ retTime H x t = 2 ∧ 2 * x (t + 1) = 3 * x t + 1 ∧
      4 * x (t + 2) = 3 * x (t + 1) + 1) ∨
    (retWord H x t = wordR ∧ retTime H x t = 3 ∧ 2 * x (t + 1) = 3 * x t + 1 ∧
      8 * x (t + 2) = 3 * x (t + 1) + 1 ∧ 2 * x (t + 3) = 3 * x (t + 2) + 1) ∨
    (retWord H x t = wordV ∧ retTime H x t = 4 ∧ 2 * x (t + 1) = 3 * x t + 1 ∧
      8 * x (t + 2) = 3 * x (t + 1) + 1 ∧ 2 * x (t + 3) = 3 * x (t + 2) + 1 ∧
      2 * x (t + 4) = 3 * x (t + 3) + 1) := by
  have st := step_eq hC
  have s0 : 2 ^ expo x t * x (t + 1) = 3 * x t + 1 := st t
  have s1 : 2 ^ expo x (t + 1) * x (t + 2) = 3 * x (t + 1) + 1 := st (t + 1)
  have s2 : 2 ^ expo x (t + 2) * x (t + 3) = 3 * x (t + 2) + 1 := st (t + 2)
  have s3 : 2 ^ expo x (t + 3) * x (t + 4) = 3 * x (t + 3) + 1 := st (t + 3)
  rcases hR.2.2 t ht with h | h | h
  · obtain ⟨hl, he⟩ := word_expo h
    have e0 := he 0 (by simp [wordP])
    have e1 := he 1 (by simp [wordP])
    simp only [wordP, Nat.add_zero, List.getD_cons_zero, List.getD_cons_succ,
      List.length_cons, List.length_nil] at hl e0 e1
    rw [e0] at s0
    rw [e1] at s1
    left
    exact ⟨h, hl, by simpa using s0, by simpa using s1⟩
  · obtain ⟨hl, he⟩ := word_expo h
    have e0 := he 0 (by simp [wordR])
    have e1 := he 1 (by simp [wordR])
    have e2 := he 2 (by simp [wordR])
    simp only [wordR, Nat.add_zero, List.getD_cons_zero, List.getD_cons_succ,
      List.length_cons, List.length_nil] at hl e0 e1 e2
    rw [e0] at s0
    rw [e1] at s1
    rw [e2] at s2
    right; left
    exact ⟨h, hl, by simpa using s0, by simpa using s1, by simpa using s2⟩
  · obtain ⟨hl, he⟩ := word_expo h
    have e0 := he 0 (by simp [wordV])
    have e1 := he 1 (by simp [wordV])
    have e2 := he 2 (by simp [wordV])
    have e3 := he 3 (by simp [wordV])
    simp only [wordV, Nat.add_zero, List.getD_cons_zero, List.getD_cons_succ,
      List.length_cons, List.length_nil] at hl e0 e1 e2 e3
    rw [e0] at s0
    rw [e1] at s1
    rw [e2] at s2
    rw [e3] at s3
    right; right
    exact ⟨h, hl, by simpa using s0, by simpa using s1, by simpa using s2, by simpa using s3⟩

theorem src_per (hC : OddCycle x K) (t : ℕ) :
    ((x (t + K) : ℤ) ∈ J H) ↔ ((x t : ℤ) ∈ J H) := by
  rw [hC.periodic]

theorem retTime_per (hC : OddCycle x K) (t : ℕ) : retTime H x (t + K) = retTime H x t := by
  unfold retTime
  congr 1
  ext j
  simp only [Set.mem_setOf_eq]
  rw [show t + K + j = t + j + K by ring, hC.periodic]

theorem expo_per (hC : OddCycle x K) (i : ℕ) : expo x (i + K) = expo x i := by
  unfold expo
  rw [hC.periodic]

theorem retWord_per (hC : OddCycle x K) (t : ℕ) : retWord H x (t + K) = retWord H x t := by
  unfold retWord
  rw [retTime_per hC]
  apply List.map_congr_left
  intro k _
  rw [show t + K + k = t + k + K by ring, expo_per hC]

/-- The integer coordinate `w = (h+5)/8` of a source `h = x_t`. -/
def Wc (x : ℕ → ℕ) (t : ℕ) : ℤ := ((x t : ℤ) + 5) / 8

theorem Wc_per (hC : OddCycle x K) (t : ℕ) : Wc x (t + K) = Wc x t := by
  unfold Wc
  rw [hC.periodic]

theorem src_mod8 (hC : OddCycle x K) (hR : ReturnWords H x) {t : ℕ} (ht : (x t : ℤ) ∈ J H) :
    x t % 8 = 3 := by
  have := src_facts ht
  rcases ret_cases hC hR ht with ⟨_, _, e1, e2⟩ | ⟨_, _, e1, e2, _⟩ | ⟨_, _, e1, e2, _, _⟩ <;>
    omega

theorem Wc_eq (hC : OddCycle x K) (hR : ReturnWords H x) {t : ℕ} (ht : (x t : ℤ) ∈ J H) :
    8 * Wc x t = x t + 5 := by
  have := src_mod8 hC hR ht
  unfold Wc
  omega

theorem ret_int (hC : OddCycle x K) (hR : ReturnWords H x) {t : ℕ} (ht : (x t : ℤ) ∈ J H) :
    (retWord H x t = wordP ∧ 8 * Wc x (t + retTime H x t) = 9 * Wc x t ∧ Wc x t % 8 = 0) ∨
    (retWord H x t = wordR ∧ 32 * Wc x (t + retTime H x t) = 27 * Wc x t + 7 ∧
      Wc x t % 32 = 27) ∨
    (retWord H x t = wordV ∧ 64 * Wc x (t + retTime H x t) = 81 * Wc x t + 5 ∧
      Wc x t % 64 = 11) := by
  have hn := (ret_spec hR ht).2.1
  have w0 := Wc_eq hC hR ht
  have w1 := Wc_eq hC hR hn
  rcases ret_cases hC hR ht with ⟨h, hr, e1, e2⟩ | ⟨h, hr, e1, e2, e3⟩ |
      ⟨h, hr, e1, e2, e3, e4⟩ <;> rw [hr] at w1 ⊢
  · left
    refine ⟨h, ?_, ?_⟩ <;> omega
  · right; left
    refine ⟨h, ?_, ?_⟩ <;> omega
  · right; right
    refine ⟨h, ?_, ?_⟩ <;> omega

theorem b_dvd (hC : OddCycle x K) (hR : ReturnWords H x) {t : ℕ} (ht : (x t : ℤ) ∈ J H) :
    32 ∣ 2 ^ H := by
  have hf := src_facts ht
  have w0 := Wc_eq hC hR ht
  have h59 : 59 ≤ x t := by
    rcases ret_int hC hR ht with ⟨_, _, r⟩ | ⟨_, _, r⟩ | ⟨_, _, r⟩ <;> omega
  have h5 : 5 ≤ H := by
    by_contra hc
    have : 2 ^ H ≤ 2 ^ 4 := Nat.pow_le_pow_right (by norm_num) (by omega)
    omega
  exact (pow_dvd_pow 2 h5 : 2 ^ 5 ∣ 2 ^ H)

theorem W_bounds (hC : OddCycle x K) (hR : ReturnWords H x) {t : ℕ} (ht : (x t : ℤ) ∈ J H) :
    (2 : ℤ) ^ H + 16 ≤ 6 * Wc x t ∧ 4 * Wc x t ≤ 2 ^ H := by
  have hf := src_facts ht
  have w0 := Wc_eq hC hR ht
  have hb := b_dvd hC hR ht
  have e : ((2 ^ H : ℕ) : ℤ) = (2 : ℤ) ^ H := by push_cast; rfl
  have hres : Wc x t % 8 = 0 ∨ Wc x t % 8 = 3 := by
    rcases ret_int hC hR ht with ⟨_, _, r⟩ | ⟨_, _, r⟩ | ⟨_, _, r⟩ <;> omega
  rw [← e]
  omega

open Classical in
/-- The labelled expanded vertices contributed at time `t`. -/
noncomputable def pblk (H : ℕ) (x : ℕ → ℕ) (t : ℕ) : List (Row × ℤ) :=
  if (x t : ℤ) ∈ J H then
    (if retWord H x t = wordP then [(.P, Wc x t)]
    else if retWord H x t = wordR then [(.R, Wc x t)]
    else [(.A, Wc x t), (.B, (9 * Wc x t + 5) / 8)])
  else []

/-- Consecutive labelled vertices: the row equation, `A` followed by `B`,
and `B` preceded by `A`. -/
def Rel (a b : Row × ℤ) : Prop :=
  a.1.eqZ a.2 b.2 ∧ (a.1 = .A → b.1 = .B) ∧ (b.1 = .B → a.1 = .A)

theorem pblk_per (hC : OddCycle x K) (t : ℕ) : pblk H x (t + K) = pblk H x t := by
  unfold pblk
  rw [src_per hC, retWord_per hC, Wc_per hC]

theorem pblk_head {s : ℕ} (hs : (x s : ℤ) ∈ J H) :
    ∃ r : Row, r ≠ .B ∧ (pblk H x s).take 1 = [(r, Wc x s)] := by
  unfold pblk
  rw [if_pos hs]
  split_ifs
  · exact ⟨.P, by decide, rfl⟩
  · exact ⟨.R, by decide, rfl⟩
  · exact ⟨.A, by decide, rfl⟩

theorem pblk_ne {s : ℕ} (hs : (x s : ℤ) ∈ J H) : pblk H x s ≠ [] := by
  unfold pblk
  rw [if_pos hs]
  split_ifs <;> simp

theorem pblk_chain (hC : OddCycle x K) (hR : ReturnWords H x) {s : ℕ} (hs : (x s : ℤ) ∈ J H) :
    List.IsChain Rel (pblk H x s ++ (pblk H x (s + retTime H x s)).take 1) := by
  have hn := (ret_spec hR hs).2.1
  obtain ⟨r, hr, hh⟩ := pblk_head hn
  rw [hh]
  unfold pblk
  rw [if_pos hs]
  rcases ret_int hC hR hs with ⟨h, e, m⟩ | ⟨h, e, m⟩ | ⟨h, e, m⟩
  · rw [if_pos h]
    simp only [List.cons_append, List.nil_append, List.isChain_cons_cons, List.isChain_singleton,
      and_true, Rel, Row.eqZ]
    exact ⟨e, by simp, fun h' => absurd h' hr⟩
  · have hP : retWord H x s ≠ wordP := by rw [h]; decide
    rw [if_neg hP, if_pos h]
    simp only [List.cons_append, List.nil_append, List.isChain_cons_cons, List.isChain_singleton,
      and_true, Rel, Row.eqZ]
    exact ⟨e, by simp, fun h' => absurd h' hr⟩
  · have hP : retWord H x s ≠ wordP := by rw [h]; decide
    have hR' : retWord H x s ≠ wordR := by rw [h]; decide
    rw [if_neg hP, if_neg hR']
    simp only [List.cons_append, List.nil_append, List.isChain_cons_cons, List.isChain_singleton,
      and_true, Rel, Row.eqZ]
    refine ⟨⟨by omega, fun _ => trivial, fun _ => trivial⟩, by omega, by simp, fun h' => absurd h' hr⟩

end Physical

/-! ### The expanded cyclic list of a physical cycle -/

section Expanded

variable {H : ℕ} {x : ℕ → ℕ} {K : ℕ}

theorem retStr (hR : ReturnWords H x) :
    RetStr (fun t => (x t : ℤ) ∈ J H) (fun t => t + retTime H x t) where
  lt := fun s hs => by have := (ret_spec hR hs).1; omega
  src_nxt := fun s hs => (ret_spec hR hs).2.1
  gap := fun s hs t h1 h2 => by
    have := (ret_spec hR hs).2.2 (t - s) (by omega) (by omega)
    rwa [show s + (t - s) = t by omega] at this

theorem first_src (hC : OddCycle x K) (hR : ReturnWords H x) :
    ∃ t0, t0 < K ∧ (x t0 : ℤ) ∈ J H ∧ ∀ t, t < t0 → (x t : ℤ) ∉ J H := by
  classical
  obtain ⟨i, hi⟩ := hR.1
  have hi' : (x (i % K) : ℤ) ∈ J H := by rw [← per_mod hC.periodic i]; exact hi
  have hex : ∃ t, (x t : ℤ) ∈ J H := ⟨i % K, hi'⟩
  exact ⟨Nat.find hex, lt_of_le_of_lt (Nat.find_min' hex hi') (Nat.mod_lt _ hC.period_pos),
    Nat.find_spec hex, fun t ht => Nat.find_min hex ht⟩

theorem pblk_nil {t : ℕ} (ht : (x t : ℤ) ∉ J H) : pblk H x t = [] := by
  unfold pblk
  rw [if_neg ht]

/-- The labelled expanded vertices of one period, in time order. -/
noncomputable def PL (H : ℕ) (x : ℕ → ℕ) (K : ℕ) : List (Row × ℤ) :=
  (List.range K).flatMap (pblk H x)

theorem PL_eq (hC : OddCycle x K) {t0 : ℕ} (ht0 : t0 < K)
    (hpre : ∀ t, t < t0 → (x t : ℤ) ∉ J H) :
    PL H x K = (List.range' t0 K).flatMap (pblk H x) := by
  have e1 : List.range K = List.range' 0 t0 ++ List.range' t0 (K - t0) := by
    rw [List.range_eq_range']
    have := List.range'_append_1 (s := 0) (m := t0) (n := K - t0)
    rw [show 0 + t0 = t0 by omega, show t0 + (K - t0) = K by omega] at this
    exact this.symm
  have e2 : List.range' t0 K = List.range' t0 (K - t0) ++ List.range' K t0 := by
    have := List.range'_append_1 (s := t0) (m := K - t0) (n := t0)
    rw [show t0 + (K - t0) = K by omega, show K - t0 + t0 = K by omega] at this
    exact this.symm
  have n1 : (List.range' 0 t0).flatMap (pblk H x) = [] := by
    rw [List.flatMap_eq_nil_iff]
    intro y hy
    rw [List.mem_range'_1] at hy
    exact pblk_nil (hpre y (by omega))
  have n2 : (List.range' K t0).flatMap (pblk H x) = [] := by
    rw [List.flatMap_eq_nil_iff]
    intro y hy
    rw [List.mem_range'_1] at hy
    rw [show y = (y - K) + K by omega, pblk_per hC]
    exact pblk_nil (hpre (y - K) (by omega))
  rw [PL, e1, e2, List.flatMap_append, List.flatMap_append, n1, n2, List.nil_append,
    List.append_nil]

theorem PL_cyclic (hC : OddCycle x K) (hR : ReturnWords H x) :
    PL H x K ≠ [] ∧ ∀ i, i < (PL H x K).length →
      Rel ((PL H x K).getD i (.P, 0)) ((PL H x K).getD ((i + 1) % (PL H x K).length) (.P, 0)) := by
  obtain ⟨t0, ht0, hs0, hpre⟩ := first_src hC hR
  have hsK : (x (t0 + K) : ℤ) ∈ J H := (src_per hC t0).mpr hs0
  have hch := (retStr hR).chain (R := Rel) (pblk H x) (fun t ht => pblk_nil ht)
    (fun s hs => pblk_ne hs) (fun s hs => pblk_chain hC hR hs) K t0 (t0 + K) (by omega) hs0 hsK
    (by omega)
  rw [show t0 + K - t0 = K by omega, pblk_per hC, ← PL_eq hC ht0 hpre] at hch
  have hstart : PL H x K = pblk H x t0 ++ (List.range' (t0 + 1) (K - 1)).flatMap (pblk H x) := by
    rw [PL_eq hC ht0 hpre]
    obtain ⟨k, hk⟩ : ∃ k, K = k + 1 := ⟨K - 1, by omega⟩
    rw [hk, List.range'_succ, List.flatMap_cons, show k + 1 - 1 = k by omega]
  have hne : PL H x K ≠ [] := by
    rw [hstart]
    simp [pblk_ne hs0]
  have htake : (pblk H x t0).take 1 = (PL H x K).take 1 := by
    rw [hstart, List.take_append_of_le_length]
    have := pblk_ne (H := H) (x := x) hs0
    cases h : pblk H x t0 with
    | nil => exact absurd h this
    | cons a l => simp
  rw [htake] at hch
  exact ⟨hne, cyclic_of_isChain (.P, 0) hne hch⟩

theorem mem_PL {p : Row × ℤ} (hp : p ∈ PL H x K) :
    ∃ t, t < K ∧ (x t : ℤ) ∈ J H ∧ p ∈ pblk H x t := by
  rw [PL, List.mem_flatMap] at hp
  obtain ⟨t, ht, hp⟩ := hp
  by_cases hs : (x t : ℤ) ∈ J H
  · exact ⟨t, List.mem_range.mp ht, hs, hp⟩
  · rw [pblk_nil hs] at hp
    simp at hp

theorem pblk_vals (hC : OddCycle x K) (hR : ReturnWords H x) {t : ℕ} (ht : (x t : ℤ) ∈ J H) :
    ∀ p ∈ pblk H x t, (p.2 = Wc x t ∧ p.1 ≠ .B) ∨
      (p.1 = .B ∧ retWord H x t = wordV ∧ 8 * p.2 = 9 * Wc x t + 5 ∧ p.2 % 8 = 5) := by
  intro p hp
  unfold pblk at hp
  rw [if_pos ht] at hp
  rcases ret_int hC hR ht with ⟨h, _, m⟩ | ⟨h, _, m⟩ | ⟨h, _, m⟩
  · rw [if_pos h] at hp
    simp only [List.mem_singleton] at hp
    subst hp
    left
    exact ⟨rfl, by simp⟩
  · have hP : retWord H x t ≠ wordP := by rw [h]; decide
    rw [if_neg hP, if_pos h] at hp
    simp only [List.mem_singleton] at hp
    subst hp
    left
    exact ⟨rfl, by simp⟩
  · have hP : retWord H x t ≠ wordP := by rw [h]; decide
    have hR' : retWord H x t ≠ wordR := by rw [h]; decide
    rw [if_neg hP, if_neg hR'] at hp
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hp
    rcases hp with hp | hp <;> subst hp
    · left
      exact ⟨rfl, by simp⟩
    · right
      refine ⟨rfl, h, ?_, ?_⟩ <;> simp only <;> omega

theorem PL_bounds (hC : OddCycle x K) (hR : ReturnWords H x) {p : Row × ℤ}
    (hp : p ∈ PL H x K) : (2 : ℤ) ^ H + 16 ≤ 6 * p.2 ∧ 4 * p.2 ≤ 2 ^ H := by
  obtain ⟨t, _, ht, hp⟩ := mem_PL hp
  have hb := W_bounds hC hR ht
  rcases pblk_vals hC hR ht p hp with ⟨h1, _⟩ | ⟨_, h2, h3, _⟩
  · rw [h1]
    exact hb
  · have hn := (ret_spec hR ht).2.1
    have hb' := W_bounds hC hR hn
    rcases ret_int hC hR ht with ⟨h, _, _⟩ | ⟨h, _, _⟩ | ⟨_, e, m⟩
    · rw [h] at h2
      exact absurd h2 (by decide)
    · rw [h] at h2
      exact absurd h2 (by decide)
    · constructor <;> omega

theorem pblk_label (t : ℕ) : ∀ p ∈ pblk H x t, p.1 ≠ .D ∧ p.1 ≠ .E := by
  unfold pblk
  split_ifs <;> simp

theorem PL_label {p : Row × ℤ} (hp : p ∈ PL H x K) : p.1 ≠ .D ∧ p.1 ≠ .E := by
  obtain ⟨t, _, _, hp⟩ := mem_PL hp
  exact pblk_label t p hp

theorem PL_nodup (hC : OddCycle x K) (hR : ReturnWords H x) :
    ((PL H x K).map Prod.snd).Nodup := by
  rw [PL, List.map_flatMap, List.nodup_flatMap]
  constructor
  · intro t _
    by_cases ht : (x t : ℤ) ∈ J H
    · unfold pblk
      rw [if_pos ht]
      have := pblk_vals hC hR ht
      split_ifs with h1 h2
      · simp
      · simp
      · have m : Wc x t % 64 = 11 := by
          rcases ret_int hC hR ht with ⟨h, _, _⟩ | ⟨h, _, _⟩ | ⟨_, _, m⟩
          · exact absurd h h1
          · exact absurd h h2
          · exact m
        have hne : Wc x t ≠ (9 * Wc x t + 5) / 8 := by omega
        simpa using hne
    · rw [pblk_nil ht]
      simp
  · apply List.Pairwise.imp_of_mem _ List.pairwise_lt_range
    intro t t' ht ht' hlt v hv hv'
    rw [List.mem_range] at ht ht'
    rw [List.mem_map] at hv hv'
    obtain ⟨p, hp, rfl⟩ := hv
    obtain ⟨p', hp', hpp⟩ := hv'
    have hs : (x t : ℤ) ∈ J H := by
      by_contra hc
      rw [pblk_nil hc] at hp
      simp at hp
    have hs' : (x t' : ℤ) ∈ J H := by
      by_contra hc
      rw [pblk_nil hc] at hp'
      simp at hp'
    have w0 := Wc_eq hC hR hs
    have w1 := Wc_eq hC hR hs'
    have r0 : Wc x t % 8 = 0 ∨ Wc x t % 8 = 3 := by
      rcases ret_int hC hR hs with ⟨_, _, m⟩ | ⟨_, _, m⟩ | ⟨_, _, m⟩ <;> omega
    have r1 : Wc x t' % 8 = 0 ∨ Wc x t' % 8 = 3 := by
      rcases ret_int hC hR hs' with ⟨_, _, m⟩ | ⟨_, _, m⟩ | ⟨_, _, m⟩ <;> omega
    have hxne : x t ≠ x t' := fun h => by
      have := hC.primitive t t' ht ht' h
      omega
    rcases pblk_vals hC hR hs p hp with ⟨a1, _⟩ | ⟨_, _, a2, a3⟩ <;>
      rcases pblk_vals hC hR hs' p' hp' with ⟨b1, _⟩ | ⟨_, _, b2, b3⟩ <;> omega

end Expanded

/-! ### The expanded cycle as an abstract source, and the physical totals -/

section Assemble

variable {H : ℕ} {x : ℕ → ℕ} {K : ℕ}

theorem block_eq (hC : OddCycle x K) (hR : ReturnWords H x) (t : ℕ) :
    block H x t = (pblk H x t).map fun p => (p.2 : ℚ) := by
  by_cases ht : (x t : ℤ) ∈ J H
  · have w0 := Wc_eq hC hR ht
    have hq : (8 : ℚ) * (Wc x t : ℚ) = (x t : ℚ) + 5 := by exact_mod_cast w0
    have hc : coord (x t) = ((Wc x t : ℤ) : ℚ) := by
      unfold coord
      rw [← hq]
      ring
    unfold block pblk
    rw [if_pos ht, if_pos ht]
    rcases ret_int hC hR ht with ⟨h, _, _⟩ | ⟨h, _, _⟩ | ⟨h, _, m⟩
    · rw [if_pos h, if_neg (by rw [h]; decide)]
      simp [hc]
    · rw [if_neg (by rw [h]; decide), if_pos h, if_neg (by rw [h]; decide)]
      simp [hc]
    · rw [if_pos h, if_neg (by rw [h]; decide), if_neg (by rw [h]; decide)]
      have hA : Row.A.apply ((Wc x t : ℤ) : ℚ) = (((9 * Wc x t + 5) / 8 : ℤ) : ℚ) :=
        (Row.apply_eq_iff _ _ _).mpr (by show 8 * ((9 * Wc x t + 5) / 8) = 9 * Wc x t + 5; omega)
      simp [hc, hA]
  · unfold block pblk
    rw [if_neg ht, if_neg ht]
    rfl

theorem expanded_eq (hC : OddCycle x K) (hR : ReturnWords H x) :
    expanded H x K = (PL H x K).map fun p => (p.2 : ℚ) := by
  have e : block H x = fun t => (pblk H x t).map fun p => (p.2 : ℚ) :=
    funext (block_eq hC hR)
  rw [expanded, PL, List.map_flatMap, e]

theorem list_eq_map_range {α : Type} (l : List α) (d : α) :
    l = (List.range l.length).map fun j => l.getD j d := by
  apply List.ext_getElem
  · simp
  · intro i h1 h2
    simp [List.getElem?_eq_getElem h1]

theorem getD_mem' {α : Type} {l : List α} {j : ℕ} (d : α) (hj : j < l.length) :
    l.getD j d ∈ l := by
  rw [List.getD_eq_getElem _ _ hj]
  exact List.getElem_mem hj

theorem list_sum_range (g : ℕ → ℕ) (K : ℕ) :
    ((List.range K).map g).sum = ∑ t ∈ Finset.range K, g t := by
  induction K with
  | zero => simp
  | succ K ih => rw [List.sum_range_succ, ih, Finset.sum_range_succ]

/-- The expanded values as a periodic sequence. -/
noncomputable def wv (H : ℕ) (x : ℕ → ℕ) (K : ℕ) (j : ℕ) : ℤ :=
  ((PL H x K).getD (j % (PL H x K).length) (.P, 0)).2

/-- The expanded rows as a periodic sequence. -/
noncomputable def lv (H : ℕ) (x : ℕ → ℕ) (K : ℕ) (j : ℕ) : Row :=
  ((PL H x K).getD (j % (PL H x K).length) (.P, 0)).1

theorem PL_pos (hC : OddCycle x K) (hR : ReturnWords H x) : 0 < (PL H x K).length :=
  List.length_pos_of_ne_nil (PL_cyclic hC hR).1

theorem expanded_range (hC : OddCycle x K) (hR : ReturnWords H x) :
    expanded H x K = (List.range (PL H x K).length).map fun j => (wv H x K j : ℚ) := by
  rw [expanded_eq hC hR]
  conv_lhs => rw [list_eq_map_range (PL H x K) (.P, 0)]
  rw [List.map_map]
  apply List.map_congr_left
  intro j hj
  rw [List.mem_range] at hj
  simp [wv, Nat.mod_eq_of_lt hj]

theorem src_of (hC : OddCycle x K) (hR : ReturnWords H x) {z : ℤ}
    (hz1 : ∃ j, wv H x K j = z) (hz2 : ∀ j, wv H x K j ≤ z) :
    Src (PL H x K).length (wv H x K) (lv H x K) (2 ^ H) z := by
  have hN := PL_pos hC hR
  have hcyc := (PL_cyclic hC hR).2
  have hmem : ∀ j, (PL H x K).getD (j % (PL H x K).length) (.P, 0) ∈ PL H x K :=
    fun j => getD_mem' _ (Nat.mod_lt _ hN)
  have hrel : ∀ j, Rel ((PL H x K).getD (j % (PL H x K).length) (.P, 0))
      ((PL H x K).getD ((j + 1) % (PL H x K).length) (.P, 0)) := by
    intro j
    have := hcyc (j % (PL H x K).length) (Nat.mod_lt _ hN)
    rwa [Nat.add_mod (j % _), Nat.mod_mod, ← Nat.add_mod] at this
  exact {
    npos := hN
    wper := fun j => by simp only [wv, Nat.add_mod_right]
    lper := fun j => by simp only [lv, Nat.add_mod_right]
    row := fun j => (hrel j).1
    noDE := fun j => PL_label (hmem j)
    AB := fun j => (hrel j).2.1
    BA := fun j => (hrel j).2.2
    inj := fun i j hi hj h => by
      have hnd := PL_nodup hC hR
      simp only [wv, Nat.mod_eq_of_lt hi, Nat.mod_eq_of_lt hj, List.getD_eq_getElem _ _ hi,
        List.getD_eq_getElem _ _ hj] at h
      have h' : ((PL H x K).map Prod.snd)[i]'(by simpa using hi) =
          ((PL H x K).map Prod.snd)[j]'(by simpa using hj) := by simpa using h
      exact (hnd.getElem_inj_iff).mp h'
    lo := fun j => (PL_bounds hC hR (hmem j)).1
    hi := fun j => (PL_bounds hC hR (hmem j)).2
    ztop := hz2
    zmem := hz1 }

theorem ztop_int (hC : OddCycle x K) (hR : ReturnWords H x) :
    ∃ z : ℤ, zTop H x K = (z : ℚ) ∧ (∃ j, wv H x K j = z) ∧ ∀ j, wv H x K j ≤ z := by
  have hN := PL_pos hC hR
  have hne : expanded H x K ≠ [] := by
    rw [expanded_range hC hR]
    intro h
    have := congrArg List.length h
    simp only [List.length_map, List.length_range, List.length_nil] at this
    omega
  obtain ⟨hm, hle⟩ := max?_spec hne
  rw [expanded_range hC hR] at hm hle
  rw [List.mem_map] at hm
  obtain ⟨j, _, hj⟩ := hm
  refine ⟨wv H x K j, ?_, ⟨j, rfl⟩, fun i => ?_⟩
  · rw [zTop, expanded_range hC hR, ← hj]
  · have h1 : wv H x K i = wv H x K (i % (PL H x K).length) := by
      simp only [wv, Nat.mod_mod]
    have := hle (wv H x K (i % (PL H x K).length))
      (List.mem_map.mpr ⟨i % (PL H x K).length, List.mem_range.mpr (Nat.mod_lt _ hN), rfl⟩)
    rw [← hj] at this
    rw [h1]
    exact_mod_cast this

theorem len_PL (hC : OddCycle x K) (hR : ReturnWords H x) :
    (PL H x K).length = numVertices H x K := by
  rw [PL, List.length_flatMap, list_sum_range, numVertices, countWord, countWord, countWord,
    Finset.card_filter, Finset.card_filter, Finset.card_filter, Finset.mul_sum,
    ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro t _
  by_cases ht : (x t : ℤ) ∈ J H
  · rcases ret_int hC hR ht with ⟨h, _⟩ | ⟨h, _⟩ | ⟨h, _⟩ <;>
      simp [pblk, ht, h, wordP, wordR, wordV]
  · simp [pblk, ht]

theorem countR_eq (hC : OddCycle x K) (hR : ReturnWords H x) :
    ((Finset.range (PL H x K).length).filter fun j => lv H x K j = .R).card =
      countWord H x K wordR := by
  have e1 := length_filter_map_range (PL H x K).length (fun j => (PL H x K).getD j (.P, 0))
    (fun q => decide (q.1 = .R))
  rw [← list_eq_map_range] at e1
  have e2 : ((Finset.range (PL H x K).length).filter fun j => lv H x K j = .R) =
      (Finset.range (PL H x K).length).filter fun j =>
        decide (((PL H x K).getD j (.P, 0)).1 = .R) = true := by
    apply Finset.filter_congr
    intro j hj
    rw [Finset.mem_range] at hj
    simp [lv, Nat.mod_eq_of_lt hj]
  rw [e2, ← e1, PL, List.filter_flatMap, List.length_flatMap, list_sum_range, countWord,
    Finset.card_filter]
  apply Finset.sum_congr rfl
  intro t _
  by_cases ht : (x t : ℤ) ∈ J H
  · rcases ret_int hC hR ht with ⟨h, _⟩ | ⟨h, _⟩ | ⟨h, _⟩ <;>
      simp [pblk, ht, h, wordP, wordR, wordV]
  · simp [pblk, ht]

end Assemble

/-! ### Period, total exponent, least state and the unit-forcing product -/

section Totals

variable {H : ℕ} {x : ℕ → ℕ} {K : ℕ}

open Classical in
theorem period_sum (hC : OddCycle x K) (hR : ReturnWords H x) (g : ℕ → ℕ)
    (hg : ∀ i, g (i + K) = g i) :
    ∑ i ∈ Finset.range K, g i = ∑ t ∈ Finset.range K,
      (if (x t : ℤ) ∈ J H then ∑ k ∈ Finset.range (retTime H x t), g (t + k) else 0) := by
  obtain ⟨t0, ht0, hs0, _⟩ := first_src hC hR
  have hsK : (x (t0 + K) : ℤ) ∈ J H := (src_per hC t0).mpr hs0
  have h := (retStr hR).sum_Ico g K t0 (t0 + K) (by omega) hs0 hsK (by omega)
  simp only [Nat.add_sub_cancel_left] at h
  rw [sum_Ico_per hg, sum_Ico_per] at h
  · exact h
  · intro t
    simp only [src_per hC, retTime_per hC]
    split_ifs
    · apply Finset.sum_congr rfl
      intro k _
      rw [show t + K + k = t + k + K by ring, hg]
    · rfl

theorem K_eq (hC : OddCycle x K) (hR : ReturnWords H x) :
    K = 2 * numVertices H x K + countWord H x K wordR := by
  have h := period_sum hC hR (fun _ => 1) (fun _ => rfl)
  simp only [Finset.sum_const, Finset.card_range, smul_eq_mul, Nat.mul_one] at h
  conv_lhs => rw [h]
  rw [numVertices, countWord, countWord, countWord, Finset.card_filter, Finset.card_filter,
    Finset.card_filter]
  simp only [mul_add, Finset.mul_sum, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro t _
  by_cases ht : (x t : ℤ) ∈ J H
  · rcases ret_cases hC hR ht with ⟨h1, h2, _⟩ | ⟨h1, h2, _⟩ | ⟨h1, h2, _⟩ <;>
      simp [ht, h1, h2, wordP, wordR, wordV]
  · simp [ht]

theorem retWord_sum (t : ℕ) :
    ∑ k ∈ Finset.range (retTime H x t), expo x (t + k) = (retWord H x t).sum := by
  rw [retWord, list_sum_range]

theorem F_eq (hC : OddCycle x K) (hR : ReturnWords H x) :
    totalExpo x K = 3 * numVertices H x K + 2 * countWord H x K wordR := by
  have h := period_sum hC hR (expo x) (expo_per hC)
  simp only [retWord_sum] at h
  rw [totalExpo, h, numVertices, countWord, countWord, countWord, Finset.card_filter,
    Finset.card_filter, Finset.card_filter]
  simp only [mul_add, Finset.mul_sum, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro t _
  by_cases ht : (x t : ℤ) ∈ J H
  · rcases ret_cases hC hR ht with ⟨h1, _⟩ | ⟨h1, _⟩ | ⟨h1, _⟩ <;>
      simp [ht, h1, wordP, wordR, wordV]
  · simp [ht]

theorem P_states {W : ℤ} {x0 x1 : ℕ} (h0 : 8 * W = x0 + 5) (e1 : 2 * x1 = 3 * x0 + 1)
    (m : W % 8 = 0) :
    (9 * W ≤ 2 * (x0 : ℤ) + 5 ∧ 47 ≤ x0) ∧ (9 * W ≤ 2 * (x1 : ℤ) + 5 ∧ 47 ≤ x1) := by
  refine ⟨⟨?_, ?_⟩, ?_, ?_⟩ <;> omega

theorem R_states {W : ℤ} {x0 x1 x2 : ℕ} (h0 : 8 * W = x0 + 5) (e1 : 2 * x1 = 3 * x0 + 1)
    (e2 : 8 * x2 = 3 * x1 + 1) (m : W % 32 = 27) :
    (9 * W ≤ 2 * (x0 : ℤ) + 5 ∧ 47 ≤ x0) ∧ (9 * W ≤ 2 * (x1 : ℤ) + 5 ∧ 47 ≤ x1) ∧
      (9 * W ≤ 2 * (x2 : ℤ) + 5 ∧ 47 ≤ x2) := by
  refine ⟨⟨?_, ?_⟩, ⟨?_, ?_⟩, ?_, ?_⟩ <;> omega

theorem V_states {W : ℤ} {x0 x1 x2 x3 : ℕ} (h0 : 8 * W = x0 + 5) (e1 : 2 * x1 = 3 * x0 + 1)
    (e2 : 8 * x2 = 3 * x1 + 1) (e3 : 2 * x3 = 3 * x2 + 1) (m : W % 64 = 11) :
    (9 * W ≤ 2 * (x0 : ℤ) + 5 ∧ 47 ≤ x0) ∧ (9 * W ≤ 2 * (x1 : ℤ) + 5 ∧ 47 ≤ x1) ∧
      (9 * W ≤ 2 * (x2 : ℤ) + 5 ∧ 47 ≤ x2) ∧ (9 * W ≤ 2 * (x3 : ℤ) + 5 ∧ 47 ≤ x3) := by
  refine ⟨⟨?_, ?_⟩, ⟨?_, ?_⟩, ⟨?_, ?_⟩, ?_, ?_⟩ <;> omega

theorem state_lb (hC : OddCycle x K) (hR : ReturnWords H x) (i : ℕ) :
    ∃ r, (x r : ℤ) ∈ J H ∧ 9 * Wc x r ≤ 2 * (x i : ℤ) + 5 ∧ 47 ≤ x i := by
  obtain ⟨t0, ht0, hs0, _⟩ := first_src hC hR
  have hsK : (x (t0 + K) : ℤ) ∈ J H := (src_per hC t0).mpr hs0
  have hK := hC.period_pos
  have hiK : x i = x (i % K) := per_mod hC.periodic i
  obtain ⟨i', hi1, hi2, hi3⟩ : ∃ i', t0 ≤ i' ∧ i' < t0 + K ∧ x i' = x i := by
    rcases Nat.lt_or_ge (i % K) t0 with h | h
    · refine ⟨i % K + K, by omega, by omega, ?_⟩
      rw [hC.periodic, hiK]
    · exact ⟨i % K, h, by have := Nat.mod_lt i hK; omega, hiK.symm⟩
  obtain ⟨r, hr, hr1, hr2⟩ := (retStr hR).cover K t0 (t0 + K) (by omega) hs0 hsK i' hi1 hi2
  refine ⟨r, hr, ?_⟩
  rw [← hi3]
  obtain ⟨k, rfl⟩ : ∃ k, i' = r + k := ⟨i' - r, by omega⟩
  have w0 := Wc_eq hC hR hr
  have hres := ret_int hC hR hr
  rcases ret_cases hC hR hr with ⟨h1, h2, e1, e2⟩ | ⟨h1, h2, e1, e2, e3⟩ |
      ⟨h1, h2, e1, e2, e3, e4⟩
  · have m : Wc x r % 8 = 0 := by
      rcases hres with ⟨_, _, m⟩ | ⟨h, _, _⟩ | ⟨h, _, _⟩
      · exact m
      · rw [h] at h1; exact absurd h1 (by decide)
      · rw [h] at h1; exact absurd h1 (by decide)
    rw [h2] at hr2
    have hs := P_states w0 e1 m
    rcases (by omega : k = 0 ∨ k = 1) with hk | hk <;> subst hk
    · exact hs.1
    · exact hs.2
  · have m : Wc x r % 32 = 27 := by
      rcases hres with ⟨h, _, _⟩ | ⟨_, _, m⟩ | ⟨h, _, _⟩
      · rw [h] at h1; exact absurd h1 (by decide)
      · exact m
      · rw [h] at h1; exact absurd h1 (by decide)
    rw [h2] at hr2
    have hs := R_states w0 e1 e2 m
    rcases (by omega : k = 0 ∨ k = 1 ∨ k = 2) with hk | hk | hk <;> subst hk
    · exact hs.1
    · exact hs.2.1
    · exact hs.2.2
  · have m : Wc x r % 64 = 11 := by
      rcases hres with ⟨h, _, _⟩ | ⟨h, _, _⟩ | ⟨_, _, m⟩
      · rw [h] at h1; exact absurd h1 (by decide)
      · rw [h] at h1; exact absurd h1 (by decide)
      · exact m
    rw [h2] at hr2
    have hs := V_states w0 e1 e2 e3 m
    rcases (by omega : k = 0 ∨ k = 1 ∨ k = 2 ∨ k = 3) with hk | hk | hk | hk <;> subst hk
    · exact hs.1
    · exact hs.2.1
    · exact hs.2.2.1
    · exact hs.2.2.2

theorem prod_shift (hC : OddCycle x K) :
    ∏ i ∈ Finset.range K, x (i + 1) = ∏ i ∈ Finset.range K, x i := by
  have h1 := Finset.prod_range_succ' x K
  have h2 := Finset.prod_range_succ x K
  have h3 : x K = x 0 := by simpa using hC.periodic 0
  rw [h3] at h2
  have h0 : 0 < x 0 := (hC.odd 0).pos
  exact Nat.eq_of_mul_eq_mul_right h0 (h1.symm.trans h2)

theorem unit_forcing (hC : OddCycle x K) :
    3 ^ K < 2 ^ totalExpo x K ∧
      ∀ m, (∀ i, m ≤ x i) → 2 ^ totalExpo x K * m ^ K ≤ (3 * m + 1) ^ K := by
  have hP : 0 < ∏ i ∈ Finset.range K, x i :=
    Finset.prod_pos fun i _ => (hC.odd i).pos
  have hQ : ∏ i ∈ Finset.range K, (3 * x i + 1) =
      2 ^ totalExpo x K * ∏ i ∈ Finset.range K, x i := by
    rw [← prod_shift hC, totalExpo, ← Finset.prod_pow_eq_pow_sum, ← Finset.prod_mul_distrib]
    exact Finset.prod_congr rfl fun i _ => (step_eq hC i).symm
  constructor
  · have h1 : 3 ^ K * ∏ i ∈ Finset.range K, x i ≤ ∏ i ∈ Finset.range K, (3 * x i + 1) := by
      calc 3 ^ K * ∏ i ∈ Finset.range K, x i = ∏ i ∈ Finset.range K, (3 * x i) := by
            rw [Finset.prod_mul_distrib, Finset.prod_const, Finset.card_range]
        _ ≤ _ := Finset.prod_le_prod fun i _ => by omega
    rw [hQ] at h1
    have h2 := Nat.le_of_mul_le_mul_right h1 hP
    have hF : 1 ≤ totalExpo x K := by
      have he : 1 ≤ expo x 0 := by
        by_contra hc
        have this : 2 ^ expo x 0 * x 1 = 3 * x 0 + 1 := step_eq hC 0
        rw [show expo x 0 = 0 by omega, pow_zero, one_mul] at this
        have ho := hC.odd 1
        have ho0 := hC.odd 0
        rw [Nat.odd_iff] at ho ho0
        omega
      have : expo x 0 ≤ totalExpo x K :=
        Finset.single_le_sum (f := expo x) (fun _ _ => Nat.zero_le _)
          (Finset.mem_range.mpr hC.period_pos)
      omega
    rcases Nat.lt_or_ge (3 ^ K) (2 ^ totalExpo x K) with h | h
    · exact h
    · exfalso
      have he : 3 ^ K = 2 ^ totalExpo x K := le_antisymm h2 h
      have h3 : Odd (3 ^ K) := Odd.pow (by decide)
      rw [he] at h3
      have h4 : Even (2 ^ totalExpo x K) := (Nat.even_pow' (by omega)).mpr even_two
      exact (Nat.not_even_iff_odd.mpr h3) h4
  · intro m hm
    have h1 : ∏ i ∈ Finset.range K, (m * (3 * x i + 1)) ≤
        ∏ i ∈ Finset.range K, ((3 * m + 1) * x i) :=
      Finset.prod_le_prod fun i _ => by nlinarith [hm i]
    rw [Finset.prod_mul_distrib, Finset.prod_mul_distrib, Finset.prod_const, Finset.prod_const,
      Finset.card_range, hQ] at h1
    have h2 : (2 ^ totalExpo x K * m ^ K) * ∏ i ∈ Finset.range K, x i ≤
        (3 * m + 1) ^ K * ∏ i ∈ Finset.range K, x i := by
      calc (2 ^ totalExpo x K * m ^ K) * ∏ i ∈ Finset.range K, x i =
          m ^ K * (2 ^ totalExpo x K * ∏ i ∈ Finset.range K, x i) := by ring
        _ ≤ _ := h1
    exact Nat.le_of_mul_le_mul_right h2 hP

end Totals

/-! ### Assembly -/

theorem threshold_lt_iff (z w : ℤ) : threshold (z : ℚ) < (w : ℚ) ↔ 8 * z + 5 < 9 * w := by
  unfold threshold
  rw [div_lt_iff₀ (by norm_num : (0 : ℚ) < 9)]
  constructor
  · intro h
    have h' : ((8 * z + 5 : ℤ) : ℚ) < ((9 * w : ℤ) : ℚ) := by push_cast; linarith
    exact Int.cast_lt.mp h'
  · intro h
    have h' : ((8 * z + 5 : ℤ) : ℚ) < ((9 * w : ℤ) : ℚ) := Int.cast_lt.mpr h
    push_cast at h'
    linarith

theorem Src.foldVertex_eq {n : ℕ} {w : ℕ → ℤ} {lab : ℕ → Row} {b z : ℤ}
    (S : Src n w lab b z) (j : ℕ) : foldVertex (z : ℚ) (w j : ℚ) = (fw w z j : ℚ) := by
  unfold foldVertex
  by_cases h : 8 * z + 5 < 9 * w j
  · rw [if_pos ((threshold_lt_iff z (w j)).mpr h)]
    have hq : (4 : ℚ) * (fw w z j : ℚ) = 3 * (w j : ℚ) + 3 := by exact_mod_cast S.fw_high h
    rw [div_eq_iff (by norm_num)]
    linarith
  · rw [if_neg (fun h' => h ((threshold_lt_iff z (w j)).mp h')), Src.fw_low h]

theorem Src.de_count {n : ℕ} {w : ℕ → ℤ} {lab : ℕ → Row} {b z : ℤ} (S : Src n w lab b z) :
    ((Finset.range n).filter fun j => (flab w lab z j).isDE = true).card =
      ((Finset.range n).filter fun j => 8 * z + 5 < 9 * w j).card := by
  rw [Finset.card_filter, Finset.card_filter,
    Finset.sum_congr rfl (fun j _ => if_congr (S.F_DE (j := j)) rfl rfl)]
  exact sum_shift (g := fun j => if 8 * z + 5 < 9 * w j then 1 else 0)
    (fun j => by simp only [S.wper])

theorem rank_eq (N : ℕ) (u : ℕ → ℤ) (k : ℕ) :
    rank ((List.range N).map fun j => (u j : ℚ)) (u k : ℚ) = rk N u k := by
  rw [rank, length_filter_map_range, rk]
  congr 1
  apply Finset.filter_congr
  intro j _
  simp [Int.cast_lt]

theorem extremes {N : ℕ} (hN : 0 < N) (u : ℕ → ℤ) :
    ∃ p q, p < N ∧ q < N ∧
      ((List.range N).map fun j => (u j : ℚ)).max?.getD 0 = (u p : ℚ) ∧
      ((List.range N).map fun j => (u j : ℚ)).min?.getD 0 = (u q : ℚ) ∧
      ∀ j, j < N → u q ≤ u j ∧ u j ≤ u p := by
  have hne : ((List.range N).map fun j => (u j : ℚ)) ≠ [] := by
    intro h
    have := congrArg List.length h
    simp only [List.length_map, List.length_range, List.length_nil] at this
    omega
  obtain ⟨h1, h2⟩ := max?_spec hne
  obtain ⟨h3, h4⟩ := min?_spec hne
  rw [List.mem_map] at h1 h3
  obtain ⟨p, hp, ep⟩ := h1
  obtain ⟨q, hq, eq⟩ := h3
  refine ⟨p, q, List.mem_range.mp hp, List.mem_range.mp hq, ep.symm, eq.symm, fun j hj => ?_⟩
  have hm : (u j : ℚ) ∈ (List.range N).map fun j => (u j : ℚ) :=
    List.mem_map.mpr ⟨j, List.mem_range.mpr hj, rfl⟩
  have a := h2 _ hm
  have c := h4 _ hm
  rw [← ep] at a
  rw [← eq] at c
  exact ⟨by exact_mod_cast c, by exact_mod_cast a⟩

theorem gcd_FK {N c : ℕ} (h : Nat.gcd N c = 1) : Nat.gcd (3 * N + 2 * c) (2 * N + c) = 1 := by
  have hdF := Nat.gcd_dvd_left (3 * N + 2 * c) (2 * N + c)
  have hdK := Nat.gcd_dvd_right (3 * N + 2 * c) (2 * N + c)
  generalize Nat.gcd (3 * N + 2 * c) (2 * N + c) = d at hdF hdK ⊢
  have hdN : d ∣ N := by
    have h2 : d ∣ 2 * (2 * N + c) := Dvd.dvd.mul_left hdK 2
    rw [show 2 * (2 * N + c) = (3 * N + 2 * c) + N by ring] at h2
    exact (Nat.dvd_add_right hdF).mp h2
  have hdc : d ∣ c := (Nat.dvd_add_right (Dvd.dvd.mul_left hdN 2)).mp hdK
  have := Nat.dvd_gcd hdN hdc
  rw [h] at this
  exact Nat.dvd_one.mp this

theorem claim : statement := by
  intro H x K hC hR
  obtain ⟨z, hzq, hz1, hz2⟩ := ztop_int hC hR
  have S := src_of hC hR hz1 hz2
  have O := S.ordered
  have hN := PL_pos hC hR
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
  have hhigh : numHigh H x K =
      ((Finset.range (PL H x K).length).filter fun j => 8 * z + 5 < 9 * wv H x K j).card := by
    rw [numHigh, hexp, hzq, length_filter_map_range]
    congr 1
    apply Finset.filter_congr
    intro j _
    simp [threshold_lt_iff]
  have hfget : ∀ k, k < (PL H x K).length →
      (folded H x K).getD k 0 = (fw (wv H x K) z k : ℚ) := by
    intro k hk
    rw [hfold]
    exact getD_map_range _ _ _ hk
  have hfper : ∀ i, fw (wv H x K) z ((i + 1) % (PL H x K).length) =
      fw (wv H x K) z (i + 1) := fun i => (per_mod S.fw_per (i + 1)).symm
  -- physical totals
  have hKeq := K_eq hC hR
  have hFeq := F_eq hC hR
  have hK0 := hC.period_pos
  obtain ⟨hlow, hupm⟩ := unit_forcing hC
  have hmmem : minState x ∈ Set.range x := Nat.sInf_mem (Set.range_nonempty x)
  obtain ⟨i0, hi0⟩ := hmmem
  have hmle : ∀ i, minState x ≤ x i := fun i => Nat.sInf_le ⟨i, rfl⟩
  have hup := hupm (minState x) hmle
  obtain ⟨r, hr, hr1, hr2⟩ := state_lb hC hR i0
  rw [hi0] at hr1 hr2
  have hWr := W_bounds hC hR hr
  have h4z := S.four_z
  have hmz : 6 * z + 19 ≤ 2 * (minState x : ℤ) := by omega
  -- slopes
  have hs1 := slope_low hFeq hKeq hK0 hlow
  have hs2 := slope_high hFeq hKeq hK0 hr2 hup
  -- extremes of the folded list
  obtain ⟨p, q, hp, hq, ep, eq, hpq⟩ := extremes hN (fw (wv H x K) z)
  have hwidth : width (folded H x K) = ((fw (wv H x K) z p - fw (wv H x K) z q : ℤ) : ℚ) := by
    rw [width, hfold, ep, eq]
    push_cast
    ring
  have hfp := S.fw_le p
  have hfq := S.fw_ge q
  have hΔ : 27 * (fw (wv H x K) z p - fw (wv H x K) z q) < 2 * (minState x : ℤ) := by omega
  refine ⟨⟨?_, ?_, ?_, ?_⟩, ?_, ⟨hKeq, hFeq, ?_, ?_, ?_, ?_, hr2, ?_⟩, ?_⟩
  · rw [hfold, List.length_map, List.length_range, hNv]
  · intro v hv
    rw [hfold, List.mem_map] at hv
    obtain ⟨j, _, rfl⟩ := hv
    have hpos := S.fw_pos j
    refine ⟨(fw (wv H x K) z j).toNat, by omega, ?_⟩
    rw [← Int.cast_natCast, Int.toNat_of_nonneg hpos.le]
  · rw [hfold]
    apply List.Nodup.map_on _ List.nodup_range
    intro a ha b hb hab
    exact S.fw_inj (List.mem_range.mp ha) (List.mem_range.mp hb) (by exact_mod_cast hab)
  · intro i hi
    rw [← hNv] at hi ⊢
    rw [hfget _ (Nat.mod_lt _ hN), hfget _ hi, hfper, hfold, rank_eq, rank_eq, ← hc]
    exact (O.rk_succ i).1
  · refine ⟨(List.range (PL H x K).length).map (flab (wv H x K) (lv H x K) z), by simp [hNv],
      ?_, ?_⟩
    · intro i hi
      rw [← hNv] at hi ⊢
      rw [hfget _ (Nat.mod_lt _ hN), hfget _ hi, hfper, getD_map_range _ _ _ hi]
      exact ((Row.apply_eq_iff _ _ _).mpr (S.flab_row i)).symm
    · obtain ⟨j, T, h1, h2⟩ := S.cyclic_tiling
      exact ⟨j, T, h1, by rw [h2, hhigh]⟩
  · rw [← hNv, ← hc]
    exact O.coprime
  · have h := gcd_FK (N := numVertices H x K) (c := countWord H x K wordR)
      (by rw [← hNv, ← hc]; exact O.coprime)
    rw [← hFeq, ← hKeq] at h
    exact h
  · have hpos : (0 : ℚ) < numVertices H x K := by rw [← hNv]; exact_mod_cast hN
    rw [div_lt_div_iff₀ (by norm_num) hpos]
    exact_mod_cast (by omega : 9 * numVertices H x K < countWord H x K wordR * 22)
  · have hpos : (0 : ℚ) < numVertices H x K := by rw [← hNv]; exact_mod_cast hN
    rw [div_lt_div_iff₀ hpos (by norm_num)]
    exact_mod_cast (by omega : countWord H x K wordR * 2 < 1 * numVertices H x K)
  · rw [hwidth, lt_div_iff₀ (by norm_num)]
    have : ((27 * (fw (wv H x K) z p - fw (wv H x K) z q) : ℤ) : ℚ) <
        ((2 * (minState x : ℤ) : ℤ) : ℚ) := Int.cast_lt.mpr hΔ
    push_cast at this ⊢
    linarith
  · intro hf hmeas
    have hnv : numVertices H x K < 2 ^ 34 := by
      by_contra hbig
      rw [not_lt, ← hNv] at hbig
      have hs1' : 2 ^ Nat.log 2 (PL H x K).length ≤ (PL H x K).length :=
        Nat.pow_log_le_self 2 (by omega)
      have hs2' : (PL H x K).length < 2 ^ (Nat.log 2 (PL H x K).length + 1) :=
        Nat.lt_pow_succ_log_self (by norm_num) _
      have hs34 : 34 ≤ Nat.log 2 (PL H x K).length := by
        by_contra hc'
        have : 2 ^ (Nat.log 2 (PL H x K).length + 1) ≤ 2 ^ 34 :=
          Nat.pow_le_pow_right (by norm_num) (by omega)
        omega
      generalize Nat.log 2 (PL H x K).length = s at hs1' hs2' hs34
      obtain ⟨l, hl20, hl1, hl2⟩ := tail_window s hs34
      have hde : ((Finset.range (PL H x K).length).filter fun j =>
          (flab (wv H x K) (lv H x K) z j).isDE = true).card ≤ 18000000 := by
        rw [S.de_count, ← hhigh]
        exact hf
      have hcount : (l + 3) * 2 ^ (l + 1 - 2 * (9 * l / 22)) +
          (l + 2) * ((Finset.range (PL H x K).length).filter fun j =>
            (flab (wv H x K) (lv H x K) z j).isDE = true).card < (PL H x K).length := by
        have := Nat.mul_le_mul_left (l + 2) hde
        omega
      have hA : ∀ j, flab (wv H x K) (lv H x K) z j = .A →
          flab (wv H x K) (lv H x K) z (j + 1) = .B ∨ flab (wv H x K) (lv H x K) z (j + 1) = .E :=
        fun j h => by
          rcases S.F_A h with h1 | ⟨h1, _⟩
          · exact Or.inl h1
          · exact Or.inr h1
      have hB : ∀ j, flab (wv H x K) (lv H x K) z (j + 1) = .B →
          flab (wv H x K) (lv H x K) z j = .A ∨ flab (wv H x K) (lv H x K) z j = .D ∨
            flab (wv H x K) (lv H x K) z j = .E := fun j h => S.F_B h
      have hsl1 : 9 * (PL H x K).length < 22 * cdown (PL H x K).length
          (flab (wv H x K) (lv H x K) z) := by rw [hc, hNv]; exact hs1
      have hsl2 : 2 * cdown (PL H x K).length (flab (wv H x K) (lv H x K) z) <
          (PL H x K).length := by rw [hc, hNv]; exact hs2
      obtain ⟨p', q', hpq'⟩ := O.collision hA hB hsl1 hsl2 hcount
      have hp' := hpq (p' % (PL H x K).length) (Nat.mod_lt _ hN)
      have hq' := hpq (q' % (PL H x K).length) (Nat.mod_lt _ hN)
      rw [← per_mod S.fw_per] at hp' hq'
      have h27 : (27 * 3 ^ (2 * l + 9 * l / 22) : ℤ) < 2 * (minState x : ℤ) := by
        have := hp'.2
        have := hq'.1
        linarith
      have h27n : 27 * 3 ^ (2 * l + 9 * l / 22) < 2 * minState x := by exact_mod_cast h27
      have hcardN : (PL H x K).length ≤
          (fw (wv H x K) z p + 1 - fw (wv H x K) z q).toNat := by
        have hsub : (Finset.range (PL H x K).length).image (fw (wv H x K) z) ⊆
            Finset.Icc (fw (wv H x K) z q) (fw (wv H x K) z p) := by
          intro v hv
          rw [Finset.mem_image] at hv
          obtain ⟨j, hj, rfl⟩ := hv
          rw [Finset.mem_Icc]
          exact hpq j (Finset.mem_range.mp hj)
        have := Finset.card_le_card hsub
        rw [Finset.card_image_of_injOn (fun a ha b hb hab =>
          S.fw_inj (Finset.mem_range.mp ha) (Finset.mem_range.mp hb) hab),
          Finset.card_range, Int.card_Icc] at this
        exact this
      have hm13822 : 13822 ≤ minState x := by omega
      have hmK := m_bound hmeas hK0 (by omega) hlow hup
      have hsharp := slope_sharp hFeq hKeq hK0 hm13822 hup
      rw [← hNv] at hsharp
      have hK241 : 100 * K < 241 * 2 ^ (s + 1) := by omega
      exact final_contra hl2 h27n hmK hK241
    have e34 : (2 : ℕ) ^ 34 = 17179869184 := by norm_num
    have e33 : (2 : ℕ) ^ 33 = 8589934592 := by norm_num
    refine ⟨hnv, ?_⟩
    rw [e33]
    rw [e34] at hnv
    omega

end Collatz.L2914
