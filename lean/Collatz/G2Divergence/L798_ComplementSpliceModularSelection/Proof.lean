/-
Collatz/G2Divergence/L798_ComplementSpliceModularSelection/Proof.lean -- proof of
claim L798.

Wiki claim: wiki/theory/g2_divergence/L798_complement_splice_modular_selection
(see Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof of the construction).

Proof route:

* The base word: closed forms for the run starts `runStart`, zero positions of
  `b` (`z`, `b_eq_zero_iff`), and the quadratic growth of the runs.
* The construction: stage-field closed forms (`Pn`, `curN`, `wlN`, `stage_fields`)
  and the block layout (`P`-prefix, `C` block, `W` block) of `stage c m`, with
  the word `xiOf c` and `IsWord` stability of written letters.
* Well-definedness and the modular witnesses: the copied tail lies in the
  preceding `W` block (`part1`); on the `C` block `a_j = -a_(j - L)`, so
  `Q = 1 + X^L` annihilates the window `2r+1 <= j <= 3r` and has coordinate sum 2
  (`modWit`, `part2`).
* Uncountability: from stage 18 on a flippable run exists (`flip_exists`), so
  distinct choice sequences give distinct words (`part3`, Cantor diagonal).
* Aperiodicity and placement: agreement runs between positions are sublinear
  in their position (disjoint quadratic-gap intervals), giving finite collision
  excess (`FCE`), positive upper densities of both symbols, the exclusion of
  `b[0:55]` after position 64 (`prefix_occ`), the QP and TW exclusions
  (`noQP`, `noTW`), and the exclusion of Thue-Morse and paperfolding tails
  (`noShift` with `tm_no3`, `pf_no4`).
-/
import Collatz.G2Divergence.L798_ComplementSpliceModularSelection.Statement

open Filter Polynomial

namespace Collatz.L798

/-! ## The base word -/

def z (a : ℕ) : ℕ := runStart a + a

lemma runStart_succ (a : ℕ) (ha : 1 ≤ a) : runStart (a+1) = runStart a + a + 1 := by
  obtain ⟨c, rfl⟩ : ∃ c, a = c + 1 := ⟨a - 1, by omega⟩
  simp only [runStart]
  rw [show c + 1 + 1 - 1 = c + 1 by omega, show c + 1 - 1 = c by omega, Finset.sum_range_succ]
  omega

lemma z_succ (a : ℕ) (ha : 1 ≤ a) : z (a+1) = z a + a + 2 := by
  unfold z; rw [runStart_succ a ha]; omega

lemma z_zero : z 0 = 0 := by simp [z, runStart]
lemma z_one : z 1 = 1 := by simp [z, runStart]

lemma z_lt (a a' : ℕ) (ha : 1 ≤ a) (h : a < a') : z a + a + 2 ≤ z a' := by
  induction a' with
  | zero => omega
  | succ n ih =>
    rcases Nat.lt_succ_iff_lt_or_eq.mp h with h | h
    · have := ih h; rw [z_succ n (by omega)]; omega
    · subst h; rw [z_succ a ha]

lemma z_mono (a a' : ℕ) (h : a ≤ a') : z a ≤ z a' := by
  rcases Nat.eq_zero_or_pos a with rfl | ha
  · rw [z_zero]; omega
  rcases h.lt_or_eq with h | rfl
  · have := z_lt a a' ha h; omega
  · exact le_refl _

lemma z_ge (a : ℕ) : a ≤ z a := by unfold z; omega

lemma z_sq (a : ℕ) : a * a ≤ 2 * z a := by
  induction a with
  | zero => simp [z_zero]
  | succ n ih =>
    rcases Nat.eq_zero_or_pos n with rfl | hn
    · simp [z_one]
    · rw [z_succ n hn]; nlinarith

lemma b_le (y : ℕ) : b y ≤ 1 := by unfold b; split_ifs <;> omega

lemma b_eq_zero_iff (y : ℕ) : b y = 0 ↔ ∃ a, 1 ≤ a ∧ y = z a := by
  unfold b z; split_ifs with h <;> simp_all

lemma b_z (a : ℕ) (ha : 1 ≤ a) : b (z a) = 0 := (b_eq_zero_iff _).2 ⟨a, ha, rfl⟩

lemma b_one_of (y : ℕ) (h : ∀ a, 1 ≤ a → y ≠ z a) : b y = 1 := by
  have := b_le y
  by_contra hne
  obtain ⟨a, ha, rfl⟩ := (b_eq_zero_iff y).1 (by omega)
  exact h a ha rfl

lemma b_between (a y : ℕ) (ha : 1 ≤ a) (h1 : z a < y) (h2 : y < z (a+1)) : b y = 1 := by
  apply b_one_of
  intro a' ha' rfl
  rcases Nat.lt_or_ge a a' with h | h
  · rcases Nat.lt_or_ge a' (a+1) with h' | h'
    · omega
    · have := z_mono _ _ h'; omega
  · have := z_mono _ _ h; omega

lemma b_zero_val : b 0 = 1 := by
  apply b_one_of; intro a ha h
  have := z_mono 1 a ha; rw [z_one] at this; omega

lemma runStart_eq (n : ℕ) (hn : 2 ≤ n) : runStart n = z (n-1) + 1 := by
  obtain ⟨c, rfl⟩ : ∃ c, n = c + 1 := ⟨n - 1, by omega⟩
  rw [runStart_succ c (by omega)]; simp [z]

lemma b_run (n y : ℕ) (hn : 1 ≤ n) (h1 : runStart n ≤ y) (h2 : y < runStart n + n) : b y = 1 := by
  rcases Nat.lt_or_ge n 2 with h | h
  · have : n = 1 := by omega
    subst this
    have : y = 0 := by simp [runStart] at h2; omega
    subst this; exact b_zero_val
  · rw [runStart_eq n h] at h1 h2
    apply b_between (n-1) y (by omega) (by omega)
    rw [show n - 1 + 1 = n by omega]; unfold z; rw [runStart_eq n h]; omega

lemma b_gap (y y' : ℕ) (h : b y = 0) (h' : b y' = 0) (hlt : y < y') : y + 3 ≤ y' := by
  obtain ⟨a, ha, rfl⟩ := (b_eq_zero_iff _).1 h
  obtain ⟨a', ha', rfl⟩ := (b_eq_zero_iff _).1 h'
  rcases Nat.lt_or_ge a a' with h1 | h1
  · have := z_lt a a' ha h1; omega
  · have := z_mono _ _ h1; omega

lemma b_CZ (y g : ℕ) (h0 : b y = 0) (hg : b (y+g) = 0)
    (h1 : ∀ i, 0 < i → i < g → b (y+i) = 1) (hpos : 0 < g) : y = z (g-2) ∧ 3 ≤ g := by
  obtain ⟨a, ha, hy⟩ := (b_eq_zero_iff _).1 h0
  obtain ⟨a', ha', hy'⟩ := (b_eq_zero_iff _).1 hg
  have hlt : a < a' := by
    by_contra hh; push Not at hh
    have := z_mono _ _ hh; omega
  rcases Nat.lt_or_ge (a+1) a' with h2 | h2
  · have e1 := z_lt (a+1) a' (by omega) h2
    have e2 := z_succ a ha
    have := h1 (z (a+1) - y) (by omega) (by omega)
    rw [show y + (z (a+1) - y) = z (a+1) by omega, b_z _ (by omega)] at this
    exact absurd this (by norm_num)
  · have : a' = a + 1 := by omega
    subst this
    have := z_succ a ha
    refine ⟨?_, by omega⟩
    rw [show g - 2 = a by omega]; exact hy

lemma b3 (y : ℕ) : ∃ i j, i < j ∧ j ≤ 2 ∧ b (y+i) = 1 ∧ b (y+j) = 1 := by
  have h0 := b_le y; have h1 := b_le (y+1); have h2 := b_le (y+2)
  have g01 : ¬ (b y = 0 ∧ b (y+1) = 0) := fun ⟨p, q⟩ => by have := b_gap _ _ p q (by omega); omega
  have g02 : ¬ (b y = 0 ∧ b (y+2) = 0) := fun ⟨p, q⟩ => by have := b_gap _ _ p q (by omega); omega
  have g12 : ¬ (b (y+1) = 0 ∧ b (y+2) = 0) :=
    fun ⟨p, q⟩ => by have := b_gap _ _ p q (by omega); omega
  by_cases hy : b y = 0
  · exact ⟨1, 2, by omega, le_refl _, by omega, by omega⟩
  · by_cases hy1 : b (y+1) = 0
    · exact ⟨0, 2, by omega, le_refl _, by simp; omega, by omega⟩
    · exact ⟨0, 1, by omega, by omega, by simp; omega, by omega⟩

/-! ## Flip positions -/

lemma flip_b (cur P u : ℕ) (h : FlipPos cur P u) :
    b u = 1 ∧ ∀ y, b y = 0 → y + 3 ≤ u ∨ u + 3 ≤ y := by
  obtain ⟨n, hn21, hcur, hend, hmin, rfl⟩ := h
  refine ⟨b_run n _ (by omega) (by omega) (by omega), ?_⟩
  intro y hy
  obtain ⟨a, ha, rfl⟩ := (b_eq_zero_iff _).1 hy
  have hrs := runStart_eq n (by omega)
  rcases Nat.lt_or_ge a n with h | h
  · left
    have := z_mono a (n-1) (by omega)
    omega
  · right
    have := z_mono n a h
    simp only [z] at this ⊢
    omega

lemma flip_unique (cur P u u' : ℕ) (h : FlipPos cur P u) (h' : FlipPos cur P u') : u = u' := by
  obtain ⟨n, hn21, hcur, hend, hmin, rfl⟩ := h
  obtain ⟨n', hn21', hcur', hend', hmin', rfl⟩ := h'
  have := hmin n' hn21' hcur' hend'
  have := hmin' n hn21 hcur hend
  have : n = n' := by omega
  subst this; rfl

lemma flip_range (cur P u : ℕ) (h : FlipPos cur P u) : cur ≤ u ∧ u < cur + P := by
  obtain ⟨n, hn21, hcur, hend, hmin, rfl⟩ := h
  omega

/-! ## Stage arithmetic -/

def Pn : ℕ → ℕ
  | 0 => 64
  | m+1 => 3 * Pn m + copyLen (Pn m)

def curN : ℕ → ℕ
  | 0 => 64
  | m+1 => curN m + 2 * Pn m

def wlN : ℕ → ℕ
  | 0 => 64
  | m+1 => 2 * Pn m

def wlo : ℕ → ℕ
  | 0 => 0
  | m+1 => Pn m + copyLen (Pn m)

def blo : ℕ → ℕ
  | 0 => 0
  | m+1 => curN m


lemma wlo_succ (m : ℕ) : wlo (m+1) = Pn m + copyLen (Pn m) := rfl
lemma blo_succ (m : ℕ) : blo (m+1) = curN m := rfl

lemma stage_fields (c : ℕ → Bool) (m : ℕ) :
    (stage c m).P = Pn m ∧ (stage c m).cur = curN m ∧ (stage c m).wLen = wlN m := by
  induction m with
  | zero => exact ⟨rfl, rfl, rfl⟩
  | succ n ih =>
    obtain ⟨h1, h2, h3⟩ := ih
    refine ⟨?_, ?_, ?_⟩ <;> simp [stage, step, Pn, curN, wlN, h1, h2]

lemma Pn_ge (m : ℕ) : 64 ≤ Pn m := by
  induction m with
  | zero => simp [Pn]
  | succ n ih => simp only [Pn]; omega

lemma Pn_pow (m : ℕ) : 64 * 2 ^ m ≤ Pn m := by
  induction m with
  | zero => simp [Pn]
  | succ n ih => simp only [Pn, pow_succ]; omega

lemma Pn_succ (m : ℕ) : Pn (m+1) = 3 * Pn m + copyLen (Pn m) := rfl

lemma Lc_eq (m : ℕ) : copyLen (Pn m) = (Pn m + 1) / 2 + 1 := rfl

lemma Lc_bounds (m : ℕ) : Pn m + 2 ≤ 2 * copyLen (Pn m) ∧ copyLen (Pn m) ≤ Pn m ∧ 33 ≤ copyLen (Pn m) ∧ 2 * copyLen (Pn m) ≤ Pn m + 3 := by
  have := Pn_ge m; rw [Lc_eq]; omega

lemma Pn_succ_le (m : ℕ) : Pn (m+1) ≤ 4 * Pn m := by
  have := Pn_ge m; rw [Pn_succ, Lc_eq]; omega

lemma Pn_mono (m m' : ℕ) (h : m ≤ m') : Pn m ≤ Pn m' := by
  induction m' with
  | zero => have : m = 0 := by omega
            subst this; exact le_refl _
  | succ n ih =>
    rcases Nat.lt_succ_iff_lt_or_eq.mp (Nat.lt_succ_of_le h) with h' | h'
    · have := ih (by omega); rw [Pn_succ]; omega
    · rw [h']

lemma Pn_gt (m : ℕ) : m < Pn m := by
  have := Pn_pow m
  have : m < 2 ^ m := Nat.lt_two_pow_self
  omega

lemma curN_le (m : ℕ) : curN m ≤ Pn m := by
  induction m with
  | zero => simp [curN, Pn]
  | succ n ih => simp only [curN, Pn]; omega

lemma curN_ge (m : ℕ) : 64 + m ≤ curN m := by
  induction m with
  | zero => simp [curN]
  | succ n ih => have := Pn_ge n; simp only [curN]; omega

lemma curN_mono (m m' : ℕ) (h : m ≤ m') : curN m ≤ curN m' := by
  induction m' with
  | zero => have : m = 0 := by omega
            subst this; exact le_refl _
  | succ n ih =>
    rcases Nat.lt_succ_iff_lt_or_eq.mp (Nat.lt_succ_of_le h) with h' | h'
    · have := ih (by omega); simp only [curN]; omega
    · rw [h']

lemma wlo_mono (k k' : ℕ) (h : k ≤ k') : wlo k ≤ wlo k' := by
  rcases Nat.eq_zero_or_pos k with rfl | hk
  · simp [wlo]
  obtain ⟨a, rfl⟩ : ∃ a, k = a + 1 := ⟨k - 1, by omega⟩
  obtain ⟨a', rfl⟩ : ∃ a', k' = a' + 1 := ⟨k' - 1, by omega⟩
  simp only [wlo]
  rcases (show a ≤ a' by omega).lt_or_eq with h' | rfl
  · have h1 := Pn_mono (a+1) a' h'
    have h2 := Pn_ge a
    rw [Pn_succ, Lc_eq] at h1
    show Pn a + copyLen (Pn a) ≤ Pn a' + copyLen (Pn a')
    rw [Lc_eq, Lc_eq]; omega
  · exact le_refl _

lemma wlo_lt (k : ℕ) : wlo k + 64 ≤ Pn k := by
  cases k with
  | zero => simp [wlo, Pn]
  | succ a => have := Pn_ge a; simp only [wlo, Pn]; omega

lemma Pn_lt_wlo (k : ℕ) : Pn k < wlo (k+1) := by
  simp only [wlo]; unfold copyLen; omega

lemma copy_in_W (m : ℕ) : wlo m + copyLen (Pn m) ≤ Pn m := by
  cases m with
  | zero => simp [wlo, Pn, copyLen]
  | succ a =>
    have := Pn_ge a
    show Pn a + copyLen (Pn a) + copyLen (Pn (a+1)) ≤ Pn (a+1)
    rw [Lc_eq (a+1), Pn_succ, Lc_eq]; omega

lemma bhi_eq (k : ℕ) : Pn k - wlo k + blo k = curN k := by
  cases k with
  | zero => simp [Pn, wlo, blo, curN]
  | succ a => simp only [Pn, wlo, blo, curN]; omega

lemma blo_ge (k : ℕ) (hk : 1 ≤ k) : 64 ≤ blo k := by
  obtain ⟨a, rfl⟩ : ∃ a, k = a + 1 := ⟨k - 1, by omega⟩
  simp only [blo]; have := curN_ge a; omega

/-- b-ranges of the W blocks are disjoint. -/
lemma brange_disj (k k' y : ℕ) (h1 : blo k ≤ y) (h2 : y < curN k) (h1' : blo k' ≤ y)
    (h2' : y < curN k') : k = k' := by
  by_contra hne
  rcases Nat.lt_or_gt_of_ne hne with h | h
  · obtain ⟨a', rfl⟩ : ∃ a', k' = a' + 1 := ⟨k' - 1, by omega⟩
    simp only [blo] at h1'
    have := curN_mono k a' (by omega); omega
  · obtain ⟨a, rfl⟩ : ∃ a, k = a + 1 := ⟨k - 1, by omega⟩
    simp only [blo] at h1
    have := curN_mono k' a (by omega); omega

lemma classify (i : ℕ) :
    (∃ k, wlo k ≤ i ∧ i < Pn k) ∨ (∃ m, Pn m ≤ i ∧ i < Pn m + copyLen (Pn m)) := by
  have hex : ∃ m, i < Pn m := ⟨i, Pn_gt i⟩
  set m := Nat.find hex with hm
  have hspec : i < Pn m := Nat.find_spec hex
  rcases Nat.eq_zero_or_pos m with h0 | hpos
  · left; exact ⟨0, by simp [wlo], by rw [← h0]; exact hspec⟩
  · obtain ⟨a, ha⟩ : ∃ a, m = a + 1 := ⟨m - 1, by omega⟩
    have hmin : ¬ i < Pn a := Nat.find_min hex (by omega)
    by_cases hc : i < Pn a + copyLen (Pn a)
    · right; exact ⟨a, by omega, hc⟩
    · left; refine ⟨a+1, ?_, by rw [← ha]; exact hspec⟩
      rw [wlo_succ]; omega

lemma W_adj (k k' q : ℕ) (h1 : wlo k ≤ q) (h2 : q < Pn k) (h1' : wlo k' ≤ q + 1)
    (h2' : q + 1 < Pn k') : k = k' := by
  by_contra hne
  rcases Nat.lt_or_gt_of_ne hne with h | h
  · have := wlo_mono (k+1) k' h; have := Pn_lt_wlo k; omega
  · have := wlo_mono (k'+1) k h; have := Pn_lt_wlo k'; omega

lemma C_adj (m m' q : ℕ) (h1 : Pn m ≤ q) (h2 : q < Pn m + copyLen (Pn m)) (h1' : Pn m' ≤ q + 1)
    (h2' : q + 1 < Pn m' + copyLen (Pn m')) : m = m' := by
  by_contra hne
  rcases Nat.lt_or_gt_of_ne hne with h | h
  · have h3 := Pn_mono (m+1) m' h; have := Pn_ge m; rw [Pn_succ] at h3; omega
  · have h3 := Pn_mono (m'+1) m h; have := Pn_ge m'; rw [Pn_succ] at h3; omega

/-! ## The word -/

def Fl (c : ℕ → Bool) : ℕ → ℕ → Prop
  | 0, _ => False
  | m+1, y => c m = true ∧ FlipPos (curN m) (Pn m) y

open scoped Classical in
noncomputable def vW (c : ℕ → Bool) (k y : ℕ) : ℕ := if Fl c k y then 1 - b y else b y

open scoped Classical in
lemma vW_succ (c : ℕ → Bool) (m y : ℕ) :
    vW c (m+1) y = if (c m = true ∧ FlipPos (curN m) (Pn m) y) then 1 - b y else b y := by
  unfold vW
  by_cases hF : c m = true ∧ FlipPos (curN m) (Pn m) y
  · rw [if_pos (show Fl c (m+1) y from hF), if_pos hF]
  · rw [if_neg (show ¬Fl c (m+1) y from hF), if_neg hF]

lemma Fl_b (c k y) (h : Fl c k y) : b y = 1 ∧ ∀ y', b y' = 0 → y' + 3 ≤ y ∨ y + 3 ≤ y' := by
  cases k with
  | zero => exact h.elim
  | succ a => exact flip_b _ _ _ h.2

lemma Fl_unique (c k y y') (h : Fl c k y) (h' : Fl c k y') : y = y' := by
  cases k with
  | zero => exact h.elim
  | succ a => exact flip_unique _ _ _ _ h.2 h'.2

lemma vW_le (c k y) : vW c k y ≤ 1 := by
  unfold vW; have := b_le y; split_ifs <;> omega

lemma vW_zero (c k y) (h : vW c k y = 0) : Fl c k y ∨ (¬ Fl c k y ∧ b y = 0) := by
  unfold vW at h; split_ifs at h with hf
  · exact Or.inl hf
  · exact Or.inr ⟨hf, h⟩

lemma vW_one (c k y) (h : vW c k y = 1) : ¬ Fl c k y ∧ b y = 1 := by
  unfold vW at h; split_ifs at h with hf
  · have := (Fl_b c k y hf).1; omega
  · exact ⟨hf, h⟩

lemma vW_of_not (c k y) (h : ¬ Fl c k y) : vW c k y = b y := by
  unfold vW; rw [if_neg h]

lemma vW_gap (c k y y') (h : vW c k y = 0) (h' : vW c k y' = 0) (hlt : y < y') :
    y + 3 ≤ y' := by
  rcases vW_zero c k y h with hf | ⟨hf, hb⟩ <;> rcases vW_zero c k y' h' with hf' | ⟨hf', hb'⟩
  · have := Fl_unique c k y y' hf hf'; omega
  · rcases (Fl_b c k y hf).2 y' hb' with h | h <;> omega
  · rcases (Fl_b c k y' hf').2 y hb with h | h <;> omega
  · exact b_gap y y' hb hb' hlt


lemma stage_w_le (c : ℕ → Bool) (m i : ℕ) : (stage c m).w i ≤ 1 := by
  induction m generalizing i with
  | zero => exact b_le i
  | succ n ih =>
    simp only [stage, step]
    split_ifs <;> first | exact ih _ | omega | exact b_le _

section word
variable {c : ℕ → Bool} {ξ : ℕ → ℕ}

lemma stage_w_stable (c : ℕ → Bool) (m i : ℕ) (h : i < Pn m) :
    (stage c (m+1)).w i = (stage c m).w i := by
  have := (stage_fields c m).1
  show (step (c m) (stage c m)).w i = _
  simp only [step]; rw [if_pos (by omega)]

lemma stage_w_stable' (c : ℕ → Bool) (m m' i : ℕ) (hm : m ≤ m') (h : i < Pn m) :
    (stage c m').w i = (stage c m).w i := by
  induction m' with
  | zero => have : m = 0 := by omega
            subst this; rfl
  | succ n ih =>
    rcases Nat.lt_succ_iff_lt_or_eq.mp (Nat.lt_succ_of_le hm) with h' | h'
    · rw [stage_w_stable c n i (by have := Pn_mono m n (by omega); omega), ih (by omega)]
    · rw [h']

lemma xi_le (hw : IsWord c ξ) (i : ℕ) : ξ i ≤ 1 := by
  rw [hw i i (by rw [(stage_fields c i).1]; exact Pn_gt i)]; exact stage_w_le c i i

lemma xi_W0 (hw : IsWord c ξ) (i : ℕ) (h : i < 64) : ξ i = b i := by
  rw [hw 0 i (by rw [(stage_fields c 0).1]; simpa [Pn] using h)]; rfl

lemma xi_C (hw : IsWord c ξ) (m i : ℕ) (h1 : Pn m ≤ i) (h2 : i < Pn m + copyLen (Pn m)) :
    ξ i = 1 - ξ (i - copyLen (Pn m)) := by
  have hP := (stage_fields c m).1
  have hL := Lc_bounds m
  rw [hw (m+1) i (by rw [(stage_fields c (m+1)).1, Pn_succ]; omega)]
  show (step (c m) (stage c m)).w i = _
  simp only [step, hP]
  rw [if_neg (by omega), if_pos (by omega)]
  rw [hw m (i - copyLen (Pn m)) (by rw [hP]; omega)]

lemma xi_W (hw : IsWord c ξ) (m i : ℕ) (h1 : Pn m + copyLen (Pn m) ≤ i) (h2 : i < Pn (m+1)) :
    ξ i = vW c (m+1) (i - wlo (m+1) + blo (m+1)) := by
  have hP := (stage_fields c m).1
  have hC := (stage_fields c m).2.1
  rw [hw (m+1) i (by rw [(stage_fields c (m+1)).1]; exact h2)]
  show (step (c m) (stage c m)).w i = _
  simp only [step, hP, hC, wlo_succ, blo_succ]
  rw [hC, hP]
  rw [if_neg (by omega), if_neg (by omega)]
  rw [show curN m + (i - (Pn m + copyLen (Pn m))) = i - (Pn m + copyLen (Pn m)) + curN m by omega]
  unfold vW
  by_cases hF : c m = true ∧ FlipPos (curN m) (Pn m) (i - (Pn m + copyLen (Pn m)) + curN m)
  · rw [if_pos hF, if_pos (show Fl c (m+1) _ from hF)]
  · rw [if_neg hF, if_neg (show ¬ Fl c (m+1) _ from hF)]

lemma xi_Wk (hw : IsWord c ξ) (k i : ℕ) (h1 : wlo k ≤ i) (h2 : i < Pn k) :
    ξ i = vW c k (i - wlo k + blo k) := by
  cases k with
  | zero =>
    simp only [wlo, blo, Nat.sub_zero, Nat.add_zero]
    unfold vW
    rw [if_neg (show ¬ Fl c 0 i from fun h => h.elim)]
    exact xi_W0 hw i (by simpa [Pn] using h2)
  | succ m => exact xi_W hw m i (by rw [wlo_succ] at h1; exact h1) h2

lemma Cones (hw : IsWord c ξ) (m q q' : ℕ) (h1 : Pn m ≤ q) (hqq : q < q') (h2 : q' < Pn m + copyLen (Pn m))
    (h3 : q' < q + 3) (hq : ξ q = 1) (hq' : ξ q' = 1) : False := by
  have hL := Lc_bounds m
  have hcw := copy_in_W m
  rw [xi_C hw m q h1 (by omega)] at hq
  rw [xi_C hw m q' (by omega) h2] at hq'
  have e1 : ξ (q - copyLen (Pn m)) = 0 := by have := xi_le hw (q - copyLen (Pn m)); omega
  have e2 : ξ (q' - copyLen (Pn m)) = 0 := by have := xi_le hw (q' - copyLen (Pn m)); omega
  rw [xi_Wk hw m (q - copyLen (Pn m)) (by omega) (by omega)] at e1
  rw [xi_Wk hw m (q' - copyLen (Pn m)) (by omega) (by omega)] at e2
  have := vW_gap c m _ _ e1 e2 (by omega)
  omega

lemma Wzeros (hw : IsWord c ξ) (k q q' : ℕ) (h1 : wlo k ≤ q) (hqq : q < q') (h2 : q' < Pn k)
    (h3 : q' < q + 3) (hq : ξ q = 0) (hq' : ξ q' = 0) : False := by
  rw [xi_Wk hw k q h1 (by omega)] at hq
  rw [xi_Wk hw k q' (by omega) h2] at hq'
  have := vW_gap c k _ _ hq hq' (by omega)
  omega

lemma interior_same {B : ℕ → ℕ → Prop} (adj : ∀ k k' q, B k q → B k' (q+1) → k = k')
    (x len : ℕ) (hlen : 5 ≤ len) (hall : ∀ q, x + 2 ≤ q → q + 2 < x + len → ∃ k, B k q) :
    ∃ k, ∀ q, x + 2 ≤ q → q + 2 < x + len → B k q := by
  obtain ⟨k, hk⟩ := hall (x+2) (le_refl _) (by omega)
  refine ⟨k, fun q hq1 hq2 => ?_⟩
  obtain ⟨r, rfl⟩ : ∃ r, q = x + 2 + r := ⟨q - (x+2), by omega⟩
  induction r with
  | zero => simpa using hk
  | succ r ih =>
    have ih' := ih (by omega) (by omega)
    obtain ⟨k', hk'⟩ := hall (x + 2 + (r+1)) hq1 hq2
    have := adj k k' _ ih' (by rw [show x + 2 + r + 1 = x + 2 + (r+1) by omega]; exact hk')
    subst this; exact hk'

lemma ILW (hw : IsWord c ξ) (x len : ℕ) (hlen : 5 ≤ len)
    (hwin : ∀ i, i + 2 < len → ∃ a a', a < a' ∧ a' ≤ 2 ∧ ξ (x+i+a) = 1 ∧ ξ (x+i+a') = 1) :
    ∃ k, ∀ q, x + 2 ≤ q → q + 2 < x + len → wlo k ≤ q ∧ q < Pn k := by
  apply interior_same (B := fun k q => wlo k ≤ q ∧ q < Pn k)
    (fun k k' q h h' => W_adj k k' q h.1 h.2 h'.1 h'.2) x len hlen
  intro q hq1 hq2
  rcases classify q with ⟨k, hk⟩ | ⟨m, hm1, hm2⟩
  · exact ⟨k, hk⟩
  · exfalso
    have hL := Lc_bounds m
    by_cases hq3 : q + 2 < Pn m + copyLen (Pn m)
    · obtain ⟨a, a', haa, ha', e1, e2⟩ := hwin (q - x) (by omega)
      rw [show x + (q - x) + a = q + a by omega] at e1
      rw [show x + (q - x) + a' = q + a' by omega] at e2
      exact Cones hw m (q+a) (q+a') (by omega) (by omega) (by omega) (by omega) e1 e2
    · obtain ⟨a, a', haa, ha', e1, e2⟩ := hwin (q - 2 - x) (by omega)
      rw [show x + (q - 2 - x) + a = q - 2 + a by omega] at e1
      rw [show x + (q - 2 - x) + a' = q - 2 + a' by omega] at e2
      exact Cones hw m (q-2+a) (q-2+a') (by omega) (by omega) (by omega) (by omega) e1 e2

lemma ILC (hw : IsWord c ξ) (x len : ℕ) (hlen : 5 ≤ len)
    (hwin : ∀ i, i + 2 < len → ∃ a a', a < a' ∧ a' ≤ 2 ∧ ξ (x+i+a) = 0 ∧ ξ (x+i+a') = 0) :
    ∃ m, ∀ q, x + 2 ≤ q → q + 2 < x + len → Pn m ≤ q ∧ q < Pn m + copyLen (Pn m) := by
  apply interior_same (B := fun m q => Pn m ≤ q ∧ q < Pn m + copyLen (Pn m))
    (fun k k' q h h' => C_adj k k' q h.1 h.2 h'.1 h'.2) x len hlen
  intro q hq1 hq2
  rcases classify q with ⟨k, hk1, hk2⟩ | ⟨m, hm⟩
  · exfalso
    have hL := wlo_lt k
    by_cases hq3 : q + 2 < Pn k
    · obtain ⟨a, a', haa, ha', e1, e2⟩ := hwin (q - x) (by omega)
      rw [show x + (q - x) + a = q + a by omega] at e1
      rw [show x + (q - x) + a' = q + a' by omega] at e2
      exact Wzeros hw k (q+a) (q+a') (by omega) (by omega) (by omega) (by omega) e1 e2
    · obtain ⟨a, a', haa, ha', e1, e2⟩ := hwin (q - 2 - x) (by omega)
      rw [show x + (q - 2 - x) + a = q - 2 + a by omega] at e1
      rw [show x + (q - 2 - x) + a' = q - 2 + a' by omega] at e2
      exact Wzeros hw k (q-2+a) (q-2+a') (by omega) (by omega) (by omega) (by omega) e1 e2
  · exact ⟨m, hm⟩

lemma BL (hw : IsWord c ξ) (k Z g : ℕ) (hg : 3 ≤ g) (hZ : wlo k ≤ Z) (hZ4 : Z + 3*g + 3 < Pn k)
    (h1 : ξ Z = 0) (h2 : ξ (Z+g) = 0) (h3 : ξ (Z + 2*g + 1) = 0) (h4 : ξ (Z + 3*g + 3) = 0)
    (o1 : ∀ i, 0 < i → i < g → ξ (Z+i) = 1)
    (o3 : ∀ i, 0 < i → i < g + 2 → ξ (Z + 2*g + 1 + i) = 1) :
    Z - wlo k + blo k = z (g-2) := by
  set Y := Z - wlo k + blo k with hY
  have tv : ∀ i, Z + i < Pn k → ∀ e, ξ (Z+i) = e → vW c k (Y + i) = e := by
    intro i hi e he
    rw [xi_Wk hw k (Z+i) (by omega) hi] at he
    rw [← he]; congr 1; omega
  have v1 := tv 0 (by omega) 0 (by simpa using h1)
  have v2 := tv g (by omega) 0 h2
  have v3 := tv (2*g+1) (by omega) 0 (by rw [← add_assoc]; exact h3)
  have v4 := tv (3*g+3) (by omega) 0 (by rw [← add_assoc]; exact h4)
  simp only [add_zero] at v1
  by_cases hF : Fl c k Y ∨ Fl c k (Y + g)
  · have nF3 : ¬ Fl c k (Y + (2*g+1)) := fun h => by
      rcases hF with hF | hF <;> have := Fl_unique c k _ _ hF h <;> omega
    have nF4 : ¬ Fl c k (Y + (3*g+3)) := fun h => by
      rcases hF with hF | hF <;> have := Fl_unique c k _ _ hF h <;> omega
    have b3' : b (Y + (2*g+1)) = 0 := by
      rcases vW_zero c k _ v3 with h | h
      · exact absurd h nF3
      · exact h.2
    have b4' : b (Y + (2*g+1) + (g+2)) = 0 := by
      rw [show Y + (2*g+1) + (g+2) = Y + (3*g+3) by omega]
      rcases vW_zero c k _ v4 with h | h
      · exact absurd h nF4
      · exact h.2
    have ones : ∀ i, 0 < i → i < g + 2 → b (Y + (2*g+1) + i) = 1 := by
      intro i hi1 hi2
      have := tv (2*g+1+i) (by omega) 1 (by rw [← add_assoc, ← add_assoc]; exact o3 i hi1 hi2)
      rw [← add_assoc] at this
      exact (vW_one c k _ this).2
    have hcz := (b_CZ _ _ b3' b4' ones (by omega)).1
    have e1 := z_succ (g-2) (by omega)
    have e2 := z_succ (g-1) (by omega)
    rw [show g - 2 + 1 = g - 1 by omega] at e1
    rw [show g - 1 + 1 = g by omega] at e2
    rw [show g + 2 - 2 = g by omega] at hcz
    omega
  · push Not at hF
    have b1 : b Y = 0 := by
      rcases vW_zero c k _ v1 with h | h
      · exact absurd h hF.1
      · exact h.2
    have b2 : b (Y + g) = 0 := by
      rcases vW_zero c k _ v2 with h | h
      · exact absurd h hF.2
      · exact h.2
    have ones : ∀ i, 0 < i → i < g → b (Y + i) = 1 := by
      intro i hi1 hi2
      exact (vW_one c k _ (tv i (by omega) 1 (o1 i hi1 hi2))).2
    exact (b_CZ _ _ b1 b2 ones (by omega)).1

def len (n : ℕ) : ℕ := z (n+3) + 5 - z n
def PW (ξ : ℕ → ℕ) (x n : ℕ) : Prop := ∀ j, j < len n → ξ (x + j) = b (z n - 2 + j)
def PC (ξ : ℕ → ℕ) (x n : ℕ) : Prop := ∀ j, j < len n → ξ (x + j) = 1 - b (z n - 2 + j)

lemma z_two : z 2 = 4 := by simp [z, runStart]

lemma z_facts (n : ℕ) (hn : 2 ≤ n) : z (n+1) = z n + n + 2 ∧ z (n+2) = z n + 2*n + 5 ∧
    z (n+3) = z n + 3*n + 9 ∧ 4 ≤ z n ∧ len n = 3*n + 14 := by
  have e1 : z (n+1) = z n + n + 2 := z_succ n (by omega)
  have e2 : z (n+2) = z (n+1) + (n+1) + 2 := z_succ (n+1) (by omega)
  have e3 : z (n+3) = z (n+2) + (n+2) + 2 := z_succ (n+2) (by omega)
  have e4 := z_mono 2 n hn
  rw [z_two] at e4
  unfold len
  omega

lemma UW_loc (hw : IsWord c ξ) (x n : ℕ) (hn : 2 ≤ n) (hp : PW ξ x n) :
    ∃ k, wlo k ≤ x + 2 ∧ x + 2 < Pn k ∧ x + 2 - wlo k + blo k = z n := by
  obtain ⟨e1, e2, e3, e4, e5⟩ := z_facts n hn
  obtain ⟨k, hk⟩ := ILW hw x (len n) (by omega) (fun i hi => by
    obtain ⟨a, a', h1, h2, f1, f2⟩ := b3 (z n - 2 + i)
    refine ⟨a, a', h1, h2, ?_, ?_⟩
    · rw [add_assoc, hp (i + a) (by omega), ← add_assoc]; exact f1
    · rw [add_assoc, hp (i + a') (by omega), ← add_assoc]; exact f2)
  have hk1 := hk (x+2) (by omega) (by omega)
  have hk4 := hk (x + 2 + 3*(n+2) + 3) (by omega) (by omega)
  refine ⟨k, hk1.1, hk1.2, ?_⟩
  have := BL hw k (x+2) (n+2) (by omega) hk1.1 hk4.2 ?_ ?_ ?_ ?_ ?_ ?_
  · rw [show n + 2 - 2 = n by omega] at this; exact this
  · rw [hp 2 (by omega), show z n - 2 + 2 = z n by omega]; exact b_z n (by omega)
  · rw [show x + 2 + (n+2) = x + (n+4) by ring, hp _ (by omega),
      show z n - 2 + (n+4) = z (n+1) by omega]; exact b_z _ (by omega)
  · rw [show x + 2 + 2*(n+2) + 1 = x + (2*n+7) by ring, hp _ (by omega),
      show z n - 2 + (2*n+7) = z (n+2) by omega]; exact b_z _ (by omega)
  · rw [show x + 2 + 3*(n+2) + 3 = x + (3*n+11) by ring, hp _ (by omega),
      show z n - 2 + (3*n+11) = z (n+3) by omega]; exact b_z _ (by omega)
  · intro i hi1 hi2
    rw [show x + 2 + i = x + (2+i) by ring, hp _ (by omega)]
    exact b_between n _ (by omega) (by omega) (by omega)
  · intro i hi1 hi2
    rw [show x + 2 + 2*(n+2) + 1 + i = x + (2*n+7+i) by ring, hp _ (by omega)]
    exact b_between (n+2) _ (by omega) (by omega) (by rw [show n + 2 + 1 = n + 3 from rfl]; omega)

lemma UW (hw : IsWord c ξ) (x x' n : ℕ) (hn : 2 ≤ n) (hp : PW ξ x n) (hp' : PW ξ x' n) :
    x = x' := by
  obtain ⟨k, h1, h2, h3⟩ := UW_loc hw x n hn hp
  obtain ⟨k', h1', h2', h3'⟩ := UW_loc hw x' n hn hp'
  have hb := bhi_eq k; have hb' := bhi_eq k'
  have : k = k' := brange_disj k k' (z n) (by omega) (by omega) (by omega) (by omega)
  subst this; omega

lemma UC_loc (hw : IsWord c ξ) (x n : ℕ) (hn : 2 ≤ n) (hp : PC ξ x n) :
    ∃ m, Pn m ≤ x + 2 ∧ wlo m ≤ x + 2 - copyLen (Pn m) ∧ x + 2 - copyLen (Pn m) < Pn m ∧
      x + 2 - copyLen (Pn m) - wlo m + blo m = z n := by
  obtain ⟨e1, e2, e3, e4, e5⟩ := z_facts n hn
  obtain ⟨m, hm⟩ := ILC hw x (len n) (by omega) (fun i hi => by
    obtain ⟨a, a', h1, h2, f1, f2⟩ := b3 (z n - 2 + i)
    refine ⟨a, a', h1, h2, ?_, ?_⟩
    · rw [add_assoc, hp (i + a) (by omega), ← add_assoc, f1]
    · rw [add_assoc, hp (i + a') (by omega), ← add_assoc, f2])
  have hL := Lc_bounds m
  have hcw := copy_in_W m
  have hk1 := hm (x+2) (by omega) (by omega)
  have hk4 := hm (x + 2 + 3*(n+2) + 3) (by omega) (by omega)
  have cv : ∀ j, 2 ≤ j → j + 2 < len n → ξ (x + 2 - copyLen (Pn m) + (j - 2)) = b (z n - 2 + j) := by
    intro j hj1 hj2
    have hq := hm (x + j) (by omega) (by omega)
    have e := xi_C hw m (x+j) hq.1 hq.2
    have f := hp j (by omega)
    have l1 := xi_le hw (x + j - copyLen (Pn m))
    have l2 := b_le (z n - 2 + j)
    rw [show x + 2 - copyLen (Pn m) + (j - 2) = x + j - copyLen (Pn m) by omega]
    omega
  refine ⟨m, hk1.1, by omega, by omega, ?_⟩
  have := BL hw m (x + 2 - copyLen (Pn m)) (n+2) (by omega) (by omega) (by omega) ?_ ?_ ?_ ?_ ?_ ?_
  · rw [show n + 2 - 2 = n by omega] at this; exact this
  · have := cv 2 (by omega) (by omega)
    rw [show z n - 2 + 2 = z n by omega, b_z n (by omega)] at this; simpa using this
  · have := cv (n+4) (by omega) (by omega)
    rw [show z n - 2 + (n+4) = z (n+1) by omega, b_z _ (by omega)] at this
    rw [show x + 2 - copyLen (Pn m) + (n + 2) = x + 2 - copyLen (Pn m) + (n + 4 - 2) by omega]; exact this
  · have := cv (2*n+7) (by omega) (by omega)
    rw [show z n - 2 + (2*n+7) = z (n+2) by omega, b_z _ (by omega)] at this
    rw [show x + 2 - copyLen (Pn m) + 2 * (n + 2) + 1 = x + 2 - copyLen (Pn m) + (2*n+7 - 2) by omega]; exact this
  · have := cv (3*n+11) (by omega) (by omega)
    rw [show z n - 2 + (3*n+11) = z (n+3) by omega, b_z _ (by omega)] at this
    rw [show x + 2 - copyLen (Pn m) + 3 * (n + 2) + 3 = x + 2 - copyLen (Pn m) + (3*n+11 - 2) by omega]; exact this
  · intro i hi1 hi2
    have := cv (2+i) (by omega) (by omega)
    rw [b_between n _ (by omega) (by omega) (by omega)] at this
    rw [show x + 2 - copyLen (Pn m) + i = x + 2 - copyLen (Pn m) + (2 + i - 2) by omega]; exact this
  · intro i hi1 hi2
    have := cv (2*n+7+i) (by omega) (by omega)
    rw [b_between (n+2) _ (by omega) (by omega)
      (by rw [show n + 2 + 1 = n + 3 from rfl]; omega)] at this
    rw [show x + 2 - copyLen (Pn m) + 2 * (n + 2) + 1 + i = x + 2 - copyLen (Pn m) + (2*n+7+i - 2) by omega]
    exact this

lemma UC (hw : IsWord c ξ) (x x' n : ℕ) (hn : 2 ≤ n) (hp : PC ξ x n) (hp' : PC ξ x' n) :
    x = x' := by
  obtain ⟨m, h0, h1, h2, h3⟩ := UC_loc hw x n hn hp
  obtain ⟨m', h0', h1', h2', h3'⟩ := UC_loc hw x' n hn hp'
  have hb := bhi_eq m; have hb' := bhi_eq m'
  have : m = m' := brange_disj m m' (z n) (by omega) (by omega) (by omega) (by omega)
  subst this
  have := Lc_bounds m
  omega

lemma Gprime (y0 ℓ N0 f : ℕ) (hN0 : 1 ≤ N0) (hz : z N0 ≤ y0)
    (hℓ : ∀ a, z a ≤ y0 + 2 → 8 * a + 60 ≤ ℓ) :
    ∃ n, N0 ≤ n ∧ y0 + 2 ≤ z n ∧ z (n+3) + 3 ≤ y0 + ℓ ∧ ¬ (z n ≤ f + 2 ∧ f < z (n+3) + 3) := by
  have hex : ∃ n, y0 + 2 ≤ z n := ⟨y0 + 2, z_ge _⟩
  have hn1 : y0 + 2 ≤ z (Nat.find hex) := Nat.find_spec hex
  have hgt : N0 < Nat.find hex := by
    by_contra h; push Not at h; have := z_mono _ _ h; omega
  have hprev : ¬ (y0 + 2 ≤ z (Nat.find hex - 1)) := Nat.find_min hex (by omega)
  generalize Nat.find hex = n1 at hn1 hgt hprev
  have hl := hℓ (n1 - 1) (by omega)
  have e0 : z (n1 - 1 + 1) = z (n1 - 1) + (n1 - 1) + 2 := z_succ (n1 - 1) (by omega)
  rw [show n1 - 1 + 1 = n1 by omega] at e0
  have e1 : z (n1 + 1) = z n1 + n1 + 2 := z_succ n1 (by omega)
  have e2 : z (n1 + 2) = z (n1+1) + (n1+1) + 2 := z_succ (n1+1) (by omega)
  have e3 : z (n1 + 3) = z (n1+2) + (n1+2) + 2 := z_succ (n1+2) (by omega)
  have e4 : z (n1 + 4) = z (n1+3) + (n1+3) + 2 := z_succ (n1+3) (by omega)
  have e5 : z (n1 + 5) = z (n1+4) + (n1+4) + 2 := z_succ (n1+4) (by omega)
  have e6 : z (n1 + 6) = z (n1+5) + (n1+5) + 2 := z_succ (n1+5) (by omega)
  have e7 : z (n1 + 7) = z (n1+6) + (n1+6) + 2 := z_succ (n1+6) (by omega)
  by_cases hf : z n1 ≤ f + 2 ∧ f < z (n1+3) + 3
  · refine ⟨n1 + 4, by omega, by omega, ?_, ?_⟩
    · show z (n1 + 7) + 3 ≤ y0 + ℓ
      omega
    · show ¬ (z (n1+4) ≤ f + 2 ∧ f < z (n1 + 7) + 3)
      omega
  · exact ⟨n1, by omega, hn1, by omega, hf⟩

lemma key_ineq (a Y ℓ : ℕ) (h1 : a * a ≤ 2 * Y + 4) (h2 : Y ≤ 4096 * ℓ) (h3 : 2^24 ≤ ℓ) :
    8 * a + 60 ≤ ℓ := by
  by_contra h
  push Not at h
  have ha : 2097144 < a := by norm_num at h3; omega
  have h4 : 2097144 * a ≤ a * a := Nat.mul_le_mul_right a ha.le
  have h5 : (2097144 * a : ℕ) ≤ 2 * (4096 * (8 * a + 60)) + 4 := by
    have : 2 * Y + 4 ≤ 2 * (4096 * (8 * a + 60)) + 4 := by omega
    linarith
  omega

lemma GV (c : ℕ → Bool) (k y0 ℓ N0 : ℕ) (hN0 : 2 ≤ N0) (hz : z N0 ≤ y0) (hY : y0 ≤ 4096 * ℓ)
    (hℓ : 2^24 ≤ ℓ) :
    ∃ n, N0 ≤ n ∧ y0 + 2 ≤ z n ∧ z (n+3) + 3 ≤ y0 + ℓ ∧
      ∀ j, j < len n → vW c k (z n - 2 + j) = b (z n - 2 + j) := by
  classical
  let f : ℕ := if h : ∃ y, Fl c k y then h.choose else 0
  have hf : ∀ y, Fl c k y → y = f := by
    intro y hy
    have hex : ∃ y, Fl c k y := ⟨y, hy⟩
    simp only [f, dif_pos hex]
    exact Fl_unique c k _ _ hy hex.choose_spec
  obtain ⟨n, h1, h2, h3, h4⟩ := Gprime y0 ℓ N0 f (by omega) hz
    (fun a ha => key_ineq a y0 ℓ (by have := z_sq a; omega) hY hℓ)
  refine ⟨n, h1, h2, h3, fun j hj => vW_of_not c k _ (fun hF => ?_)⟩
  have := hf _ hF
  have hzf := z_facts n (by omega)
  unfold len at hj
  omega

lemma GW (hw : IsWord c ξ) (k p0 ℓ N0 : ℕ) (hN0 : 2 ≤ N0) (hp1 : wlo k ≤ p0)
    (hp2 : p0 + ℓ ≤ Pn k) (hz : z N0 ≤ p0 - wlo k + blo k) (hY : p0 - wlo k + blo k ≤ 4096 * ℓ)
    (hℓ : 2^24 ≤ ℓ) : ∃ o n, N0 ≤ n ∧ o + len n ≤ ℓ ∧ PW ξ (p0 + o) n := by
  obtain ⟨n, h1, h2, h3, h4⟩ := GV c k (p0 - wlo k + blo k) ℓ N0 hN0 hz hY hℓ
  have hzf := z_facts n (by omega)
  refine ⟨z n - 2 - (p0 - wlo k + blo k), n, h1, by omega, fun j hj => ?_⟩
  rw [xi_Wk hw k _ (by omega) (by omega), ← h4 j hj]
  congr 1; omega

lemma GC (hw : IsWord c ξ) (m p0 ℓ N0 : ℕ) (hN0 : 2 ≤ N0) (hp1 : Pn m ≤ p0)
    (hp2 : p0 + ℓ ≤ Pn m + copyLen (Pn m)) (hz : z N0 ≤ p0 - copyLen (Pn m) - wlo m + blo m)
    (hY : p0 - copyLen (Pn m) - wlo m + blo m ≤ 4096 * ℓ) (hℓ : 2^24 ≤ ℓ) :
    ∃ o n, N0 ≤ n ∧ o + len n ≤ ℓ ∧ PC ξ (p0 + o) n := by
  obtain ⟨n, h1, h2, h3, h4⟩ := GV c m (p0 - copyLen (Pn m) - wlo m + blo m) ℓ N0 hN0 hz hY hℓ
  have hzf := z_facts n (by omega)
  have hcw := copy_in_W m
  have hL := Lc_bounds m
  refine ⟨z n - 2 - (p0 - copyLen (Pn m) - wlo m + blo m), n, h1, by omega, fun j hj => ?_⟩
  rw [xi_C hw m _ (by omega) (by omega), xi_Wk hw m _ (by omega) (by omega), ← h4 j hj]
  congr 2; omega

lemma Fac (hw : IsWord c ξ) (x ℓ : ℕ) (hℓ : 2^30 ≤ ℓ) (hx : x ≤ 64 * ℓ) :
    ∃ o n, 2 ≤ n ∧ o + len n ≤ ℓ ∧ (PW ξ (x+o) n ∨ PC ξ (x+o) n) := by
  have hℓ' : 1073741824 ≤ ℓ := by norm_num at hℓ; exact hℓ
  have hh24 : 2^24 ≤ ℓ / 8 := by norm_num; omega
  have hex : ∃ m, x + ℓ / 2 < Pn (m+1) := ⟨x + ℓ/2, by have := Pn_gt (x + ℓ/2 + 1); omega⟩
  have hm2 : x + ℓ/2 < Pn (Nat.find hex + 1) := Nat.find_spec hex
  have hm1 : Pn (Nat.find hex) ≤ x + ℓ/2 := by
    rcases Nat.eq_zero_or_pos (Nat.find hex) with h0 | hpos
    · rw [h0]; simp only [Pn]; omega
    · have := Nat.find_min hex (show Nat.find hex - 1 < Nat.find hex by omega)
      rw [show Nat.find hex - 1 + 1 = Nat.find hex by omega] at this; omega
  generalize Nat.find hex = m at hm1 hm2
  have hm_pos : 1 ≤ m := by
    by_contra h0; push Not at h0
    have : m = 0 := by omega
    subst this; simp [Pn, copyLen] at hm2; omega
  have hP4 := Pn_succ_le m
  have hLb := Lc_bounds m
  have hLb1 := Lc_bounds (m+1)
  have hPs := Pn_succ m
  have hcw := copy_in_W m
  have hcw1 := copy_in_W (m+1)
  have hbh := bhi_eq m
  have hbh1 := bhi_eq (m+1)
  have hcl := curN_le m
  have hcl1 := curN_le (m+1)
  have hcg := curN_ge m
  have hbg := blo_ge m hm_pos
  have hws := wlo_succ m
  have hbs := blo_succ m
  have hz2 := z_two
  by_cases hA : x + ℓ/2 < Pn m + copyLen (Pn m)
  · by_cases hA2 : x + ℓ/2 + ℓ/8 ≤ Pn m + copyLen (Pn m)
    · obtain ⟨o, n, h1, h2, h3⟩ := GC hw m (x + ℓ/2) (ℓ/8) 2 (le_refl _) hm1 hA2
        (by omega) (by omega) hh24
      exact ⟨ℓ/2 + o, n, h1, by omega, Or.inr (by rw [← add_assoc]; exact h3)⟩
    · obtain ⟨o, n, h1, h2, h3⟩ := GW hw (m+1) (Pn m + copyLen (Pn m)) (ℓ/8) 2 (le_refl _) (by omega)
        (by omega) (by omega) (by omega) hh24
      exact ⟨Pn m + copyLen (Pn m) - x + o, n, h1, by omega,
        Or.inl (by rw [show x + (Pn m + copyLen (Pn m) - x + o) = Pn m + copyLen (Pn m) + o by omega]; exact h3)⟩
  · by_cases hC2 : x + ℓ/2 + ℓ/8 ≤ Pn (m+1)
    · obtain ⟨o, n, h1, h2, h3⟩ := GW hw (m+1) (x + ℓ/2) (ℓ/8) 2 (le_refl _) (by omega)
        hC2 (by omega) (by omega) hh24
      exact ⟨ℓ/2 + o, n, h1, by omega, Or.inl (by rw [← add_assoc]; exact h3)⟩
    · obtain ⟨o, n, h1, h2, h3⟩ := GC hw (m+1) (Pn (m+1)) (ℓ/8) 2 (le_refl _) (le_refl _)
        (by omega) (by omega) (by omega) hh24
      exact ⟨Pn (m+1) - x + o, n, h1, by omega,
        Or.inr (by rw [show x + (Pn (m+1) - x + o) = Pn (m+1) + o by omega]; exact h3)⟩

lemma noRepeat (hw : IsWord c ξ) (s t ℓ : ℕ) (hst : s < t) (hℓ : 2^30 ≤ ℓ) (ht : t ≤ 64 * ℓ)
    (h : ∀ i < ℓ, ξ (s+i) = ξ (t+i)) : False := by
  obtain ⟨o, n, hn, hol, hp⟩ := Fac hw t ℓ hℓ ht
  rcases hp with hp | hp
  · have hp' : PW ξ (s + o) n := fun j hj => by
      rw [add_assoc, h (o+j) (by omega), ← add_assoc]; exact hp j hj
    have := UW hw _ _ n hn hp' hp; omega
  · have hp' : PC ξ (s + o) n := fun j hj => by
      rw [add_assoc, h (o+j) (by omega), ← add_assoc]; exact hp j hj
    have := UC hw _ _ n hn hp' hp; omega

lemma noConst (hw : IsWord c ξ) (x ℓ : ℕ) (hℓ : 2^30 ≤ ℓ) (hx : x ≤ 64 * ℓ)
    (h : ∀ i < ℓ, ξ (x+i) = ξ x) : False := by
  obtain ⟨o, n, hn, hol, hp⟩ := Fac hw x ℓ hℓ hx
  obtain ⟨e1, e2', e3', e4, e5⟩ := z_facts n hn
  have f2 := h (o+2) (by omega)
  have f3 := h (o+3) (by omega)
  rw [← add_assoc] at f2 f3
  rcases hp with hp | hp
  · have a2 := hp 2 (by omega)
    have a3 := hp 3 (by omega)
    rw [show z n - 2 + 2 = z n by omega, b_z n (by omega)] at a2
    rw [show z n - 2 + 3 = z n + 1 by omega, b_between n _ (by omega) (by omega) (by omega)] at a3
    omega
  · have a2 := hp 2 (by omega)
    have a3 := hp 3 (by omega)
    rw [show z n - 2 + 2 = z n by omega, b_z n (by omega)] at a2
    rw [show z n - 2 + 3 = z n + 1 by omega, b_between n _ (by omega) (by omega) (by omega)] at a3
    omega

lemma PW_vals (x n : ℕ) (hn : 2 ≤ n) (hp : PW ξ x n) :
    ξ (x+2) = 0 ∧ ∀ i, i ≤ n → ξ (x + 3 + i) = 1 := by
  obtain ⟨e1, e2, e3, e4, e5⟩ := z_facts n hn
  refine ⟨?_, fun i hi => ?_⟩
  · rw [hp 2 (by omega), show z n - 2 + 2 = z n by omega]; exact b_z n (by omega)
  · rw [add_assoc, hp (3+i) (by omega)]; exact b_between n _ (by omega) (by omega) (by omega)

lemma PC_vals (x n : ℕ) (hn : 2 ≤ n) (hp : PC ξ x n) :
    ξ (x+2) = 1 ∧ ∀ i, i ≤ n → ξ (x + 3 + i) = 0 := by
  obtain ⟨e1, e2, e3, e4, e5⟩ := z_facts n hn
  refine ⟨?_, fun i hi => ?_⟩
  · rw [hp 2 (by omega), show z n - 2 + 2 = z n by omega, b_z n (by omega)]
  · rw [add_assoc, hp (3+i) (by omega), b_between n _ (by omega) (by omega) (by omega)]

lemma pow_big (m : ℕ) (hm : 24 ≤ m) : 16777216 ≤ 2^m := by
  have := Nat.pow_le_pow_right (show 0 < 2 by norm_num) hm
  simpa using this

lemma LongW (hw : IsWord c ξ) (N N0 : ℕ) (hN0 : 2 ≤ N0) :
    ∃ x n, N ≤ x ∧ N0 ≤ n ∧ PW ξ x n := by
  have hpow := pow_big (N + z N0 + 24) (by omega)
  have hP := Pn_pow (N + z N0 + 24)
  have hc := curN_ge (N + z N0 + 24)
  have hcl := curN_le (N + z N0 + 24)
  have hg := Pn_gt (N + z N0 + 24)
  have hws := wlo_succ (N + z N0 + 24)
  have hbs := blo_succ (N + z N0 + 24)
  have hPs := Pn_succ (N + z N0 + 24)
  obtain ⟨o, n, h1, h2, h3⟩ := GW hw (N + z N0 + 24 + 1) (wlo (N + z N0 + 24 + 1))
    (2 * Pn (N + z N0 + 24)) N0 hN0 (le_refl _) (by omega) (by omega) (by omega)
    (by norm_num; omega)
  exact ⟨wlo (N + z N0 + 24 + 1) + o, n, by omega, h1, h3⟩

lemma LongC (hw : IsWord c ξ) (N N0 : ℕ) (hN0 : 2 ≤ N0) :
    ∃ x n, N ≤ x ∧ N0 ≤ n ∧ PC ξ x n := by
  have hpow := pow_big (N + z N0 + 24 + 1) (by omega)
  have hP := Pn_pow (N + z N0 + 24 + 1)
  have hc := curN_ge (N + z N0 + 24)
  have hL := Lc_bounds (N + z N0 + 24 + 1)
  have hcw := copy_in_W (N + z N0 + 24 + 1)
  have hb := bhi_eq (N + z N0 + 24 + 1)
  have hcl := curN_le (N + z N0 + 24 + 1)
  have hg := Pn_gt (N + z N0 + 24 + 1)
  have hbl := blo_succ (N + z N0 + 24)
  obtain ⟨o, n, h1, h2, h3⟩ := GC hw (N + z N0 + 24 + 1) (Pn (N + z N0 + 24 + 1))
    (copyLen (Pn (N + z N0 + 24 + 1))) N0 hN0 (le_refl _) (le_refl _) (by omega) (by omega)
    (by norm_num; omega)
  exact ⟨Pn (N + z N0 + 24 + 1) + o, n, by omega, h1, h3⟩

lemma z_vals : z 3 = 8 ∧ z 4 = 13 ∧ z 5 = 19 ∧ z 6 = 26 ∧ z 7 = 34 ∧ z 10 = 64 ∧ z 11 = 76 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> simp [z, runStart, Finset.sum_range_succ]

lemma prefix_occ (hw : IsWord c ξ) (j : ℕ) (h : ∀ i, i < 29 → ξ (j+i) = b i) : j = 0 := by
  obtain ⟨hz3, hz4, hz5, -⟩ := z_vals
  obtain ⟨k, hk⟩ := ILW hw j 29 (by omega) (fun i hi => by
    obtain ⟨a, a', h1, h2, f1, f2⟩ := b3 i
    exact ⟨a, a', h1, h2, by rw [add_assoc, h (i+a) (by omega)]; exact f1,
      by rw [add_assoc, h (i+a') (by omega)]; exact f2⟩)
  have hk1 := hk (j+4) (by omega) (by omega)
  have hk4 := hk (j+4+3*4+3) (by omega) (by omega)
  have := BL hw k (j+4) 4 (by omega) hk1.1 hk4.2 ?_ ?_ ?_ ?_ ?_ ?_
  · rw [show (4:ℕ) - 2 = 2 from rfl, z_two] at this
    cases k with
    | zero => simp only [wlo, blo] at this; omega
    | succ m => have hc := curN_ge m; have hb := blo_succ m; omega
  · rw [h 4 (by omega)]; have := b_z 2 (by omega); rwa [z_two] at this
  · rw [show j + 4 + 4 = j + 8 by ring, h 8 (by omega)]; have := b_z 3 (by omega); rwa [hz3] at this
  · rw [show j + 4 + 2*4 + 1 = j + 13 by ring, h 13 (by omega)]
    have := b_z 4 (by omega); rwa [hz4] at this
  · rw [show j + 4 + 3*4 + 3 = j + 19 by ring, h 19 (by omega)]
    have := b_z 5 (by omega); rwa [hz5] at this
  · intro i hi1 hi2
    rw [show j + 4 + i = j + (4+i) by ring, h _ (by omega)]
    exact b_between 2 _ (by omega) (by rw [z_two]; omega) (by rw [show 2 + 1 = 3 from rfl, hz3]; omega)
  · intro i hi1 hi2
    rw [show j + 4 + 2*4 + 1 + i = j + (13 + i) by ring, h _ (by omega)]
    exact b_between 4 _ (by omega) (by rw [hz4]; omega) (by rw [show 4 + 1 = 5 from rfl, hz5]; omega)

lemma b32 : b 32 = 1 := by
  obtain ⟨-, -, -, h6, h7, -⟩ := z_vals
  exact b_between 6 32 (by omega) (by omega) (by rw [show 6 + 1 = 7 from rfl, h7]; omega)

lemma b65 : b 65 = 1 := by
  obtain ⟨-, -, -, -, -, h10, h11⟩ := z_vals
  exact b_between 10 65 (by omega) (by omega) (by rw [show 10 + 1 = 11 from rfl, h11]; omega)

lemma xi65 (hw : IsWord c ξ) : ξ 65 = 0 := by
  rw [xi_C hw 0 65 (by simp [Pn]) (by simp [Pn, copyLen])]
  rw [show 65 - copyLen (Pn 0) = 32 by simp [Pn, copyLen], xi_W0 hw 32 (by omega), b32]

/-! ## Depth germs -/

lemma dG_even (ξ : ℕ → ℕ) (j : ℕ) : depthGerm ξ (2*j) = 2 + ξ j := by
  unfold depthGerm; rw [if_pos (by omega), show 2*j/2 = j by omega]

lemma dG_odd (ξ : ℕ → ℕ) (j : ℕ) : depthGerm ξ (2*j+1) = 3 - ξ j := by
  unfold depthGerm; rw [if_neg (by omega), show (2*j+1)/2 = j by omega]

lemma dG_bounds (hw : IsWord c ξ) (i : ℕ) : 2 ≤ depthGerm ξ i ∧ depthGerm ξ i ≤ 3 := by
  unfold depthGerm; have := xi_le hw (i/2); split_ifs <;> omega

lemma Nsum_eq (d : ℕ → ℕ) (t : ℕ) : Nsum d t = Dsum d t + t := by
  unfold Nsum Dsum; rw [Finset.sum_add_distrib]; simp

lemma Dsum_succ (d : ℕ → ℕ) (t : ℕ) : Dsum d (t+1) = Dsum d t + d t := by
  unfold Dsum; exact Finset.sum_range_succ _ _

lemma Dsum_pair (hw : IsWord c ξ) (u : ℕ) : Dsum (depthGerm ξ) (2*u) = 5*u := by
  induction u with
  | zero => simp [Dsum]
  | succ u ih =>
    rw [show 2*(u+1) = 2*u + 1 + 1 by ring, Dsum_succ, Dsum_succ, ih, dG_even, dG_odd]
    have := xi_le hw u; omega

lemma Dsum_lb (hw : IsWord c ξ) (t : ℕ) : 5 * t ≤ 2 * Dsum (depthGerm ξ) t + 1 := by
  obtain ⟨u, rfl | rfl⟩ := Nat.even_or_odd' t
  · rw [Dsum_pair hw]; omega
  · rw [Dsum_succ, Dsum_pair hw, dG_even]; omega

lemma Dsum_add_le (hw : IsWord c ξ) (t M : ℕ) :
    Dsum (depthGerm ξ) (t + M) ≤ Dsum (depthGerm ξ) t + 3 * M := by
  induction M with
  | zero => simp
  | succ M ih =>
    rw [← add_assoc, Dsum_succ]; have := (dG_bounds hw (t+M)).2; omega

lemma Dsum_ge2 (hw : IsWord c ξ) (t : ℕ) : 2 * t ≤ Dsum (depthGerm ξ) t := by
  induction t with
  | zero => simp
  | succ t ih => rw [Dsum_succ]; have := (dG_bounds hw t).1; omega

lemma logb23 : (3:ℝ)/2 ≤ Real.logb 2 3 := by
  have h2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have h8 : Real.log ((2:ℝ)^3) ≤ Real.log ((3:ℝ)^2) := Real.log_le_log (by norm_num) (by norm_num)
  rw [Real.log_pow, Real.log_pow] at h8
  push_cast at h8
  rw [Real.logb, le_div_iff₀ h2]
  linarith

lemma rep_bound (hw : IsWord c ξ) (s t M : ℕ) (hst : s < t)
    (hmatch : ∀ i < M, depthGerm ξ (s+i) = depthGerm ξ (t+i)) : M ≤ t / 32 + 4294967296 := by
  by_contra hM; push Not at hM
  have hℓ30 : 2^30 ≤ (M - 1) / 2 := by norm_num; omega
  by_cases hpar : s % 2 = t % 2
  · apply noRepeat hw ((t+1)/2 - (t - s)/2) ((t+1)/2) ((M-1)/2) (by omega) hℓ30 (by omega)
    intro i hi
    have := hmatch (2*((t+1)/2+i) - t) (by omega)
    rw [show s + (2*((t+1)/2+i) - t) = 2*((t+1)/2 - (t - s)/2 + i) by omega,
      show t + (2*((t+1)/2+i) - t) = 2*((t+1)/2+i) by omega, dG_even, dG_even] at this
    omega
  · have hcon : ∀ j, t / 2 ≤ j → j < t / 2 + (M-1)/2 → ξ (j+1) = ξ j := by
      intro j h1 h2
      have e1 := hmatch (2*j+1-t) (by omega)
      have e2 := hmatch (2*j+2-t) (by omega)
      rw [show s + (2*j+1-t) = 2*((s + (2*j+1-t))/2) by omega,
        show t + (2*j+1-t) = 2*j+1 by omega, dG_even, dG_odd] at e1
      rw [show s + (2*j+2-t) = 2*((s + (2*j+1-t))/2) + 1 by omega,
        show t + (2*j+2-t) = 2*(j+1) by omega, dG_odd, dG_even] at e2
      have := xi_le hw ((s + (2*j+1-t))/2); have := xi_le hw j; have := xi_le hw (j+1)
      omega
    apply noConst hw (t/2) ((M-1)/2) hℓ30 (by omega)
    intro i hi
    induction i with
    | zero => rfl
    | succ i ih =>
      rw [← add_assoc, hcon (t/2 + i) (by omega) (by omega)]; exact ih (by omega)

lemma FCE (hw : IsWord c ξ) : FiniteCollisionExcess (depthGerm ξ) := by
  refine ⟨8 * 4294967296 + 20, ?_⟩
  rintro y ⟨s, t, M, hst, hM, hmatch, rfl⟩
  have hb := rep_bound hw s t M hst hmatch
  have hN : Nsum (depthGerm ξ) (t+M) ≤ Dsum (depthGerm ξ) t + t + 4*M := by
    rw [Nsum_eq]; have := Dsum_add_le hw t M; omega
  have hD := Dsum_lb hw t
  have hlog := logb23
  have hN' : (Nsum (depthGerm ξ) (t+M) : ℝ) ≤ Dsum (depthGerm ξ) t + t + 4*M := by exact_mod_cast hN
  have hD' : (5:ℝ) * t ≤ 2 * Dsum (depthGerm ξ) t + 1 := by exact_mod_cast hD
  have hb' : (32:ℝ) * M ≤ t + 32 * 4294967296 := by
    have : 32 * M ≤ t + 32 * 4294967296 := by omega
    exact_mod_cast this
  have hDL : (Dsum (depthGerm ξ) t : ℝ) * (3/2) ≤ Dsum (depthGerm ξ) t * Real.logb 2 3 :=
    mul_le_mul_of_nonneg_left hlog (Nat.cast_nonneg _)
  linarith

/-! ## The TW class -/

lemma dGb0 : depthGerm b 0 = 3 := by
  have h := dG_even b 0; rw [mul_zero] at h; rw [h, b_zero_val]
lemma dGb1 : depthGerm b 1 = 2 := by
  have h := dG_odd b 0; rw [mul_zero, zero_add] at h; rw [h, b_zero_val]
lemma dGb2 : depthGerm b 2 = 2 := by
  have h := dG_even b 1; rw [mul_one] at h
  have := b_z 1 (le_refl _); rw [z_one] at this; rw [h, this]

lemma noTW (hw : IsWord c ξ) : ¬ InTW (depthGerm ξ) := by
  intro h
  obtain ⟨n, s, hn, hmatch, hB⟩ := h 500
  have hlog243 : 0 ≤ Real.logb 2 243 := Real.logb_nonneg (by norm_num) (by norm_num)
  have hlog := logb23
  have hH : Hn n ≤ 7 * (Jn n : ℝ) / 2 := by
    unfold Hn
    have : 0 ≤ ((n:ℝ)^2 + 2*n) * Real.logb 2 243 := mul_nonneg (by positivity) hlog243
    linarith
  have hdr : 0 ≤ drift (depthGerm ξ) s := by
    unfold drift
    have h1 := Nsum_eq (depthGerm ξ) s
    have h2 := Dsum_ge2 hw s
    have h1' : (Nsum (depthGerm ξ) s : ℝ) = Dsum (depthGerm ξ) s + s := by exact_mod_cast h1
    have h2' : (2:ℝ) * s ≤ Dsum (depthGerm ξ) s := by exact_mod_cast h2
    have hDL : (Dsum (depthGerm ξ) s : ℝ) * (3/2) ≤ Dsum (depthGerm ξ) s * Real.logb 2 3 :=
      mul_le_mul_of_nonneg_left hlog (Nat.cast_nonneg _)
    linarith
  have hJ : 143 ≤ Jn n := by
    have h7 : (1000:ℝ) ≤ 7 * Jn n := by linarith
    have : 1000 ≤ 7 * Jn n := by exact_mod_cast h7
    omega
  obtain ⟨j, rfl | rfl⟩ := Nat.even_or_odd' s
  · have hpre : ∀ i, i < 66 → ξ (j + i) = b i := by
      intro i hi
      have := hmatch (2*i) (by omega)
      rw [show 2*j + 2*i = 2*(j+i) by ring, dG_even, dG_even] at this; omega
    have hj0 := prefix_occ hw j (fun i hi => hpre i (by omega))
    subst hj0
    have := hpre 65 (by omega)
    rw [zero_add, xi65 hw, b65] at this
    exact absurd this (by norm_num)
  · have e0 := hmatch 0 (by omega)
    have e1 := hmatch 1 (by omega)
    have e2 := hmatch 2 (by omega)
    rw [add_zero, dG_odd, dGb0] at e0
    rw [show 2*j+1+1 = 2*(j+1) by ring, dG_even, dGb1] at e1
    rw [show 2*j+1+2 = 2*(j+1)+1 by ring, dG_odd, dGb2] at e2
    omega

/-! ## The QP class -/

lemma noQP (hw : IsWord c ξ) : ¬ InQP (depthGerm ξ) := by
  rintro ⟨ξ', hd, e, he, m, a, bb, k₀, hm, hfin⟩
  have hξ : ξ' = ξ := by
    funext i; have := congrFun hd (2*i); rw [dG_even, dG_even] at this; omega
  rw [hξ] at hfin
  obtain ⟨B, hB⟩ := hfin.bddAbove
  have notS : ∀ i, B < i → ((ξ i = e) ↔ ∃ k : ℕ, k₀ ≤ k ∧
      (i : ℤ) = m * (k.choose 2 : ℤ) + a * k + bb) := by
    intro i hi
    by_contra hh
    have := hB hh
    omega
  set f : ℕ → ℤ := fun k => m * (k.choose 2 : ℤ) + a * k + bb with hfdef
  have hstep : ∀ k, f (k+1) = f k + m * k + a := by
    intro k
    simp only [hfdef]
    rw [Nat.choose_succ_succ', Nat.choose_one_right]
    push_cast; ring
  set K1 := k₀ + (2 - a).toNat with hK1
  have hinc : ∀ k d, K1 ≤ k → f k + 2 * d ≤ f (k + d) := by
    intro k d hk
    induction d with
    | zero => simp
    | succ d ih =>
      rw [← add_assoc, hstep]
      have h1 : (2 - a) ≤ ((2 - a).toNat : ℤ) := Int.self_le_toNat _
      have h2 : ((k + d : ℕ) : ℤ) ≥ K1 := by push_cast; omega
      have h3 : (m : ℤ) * ((k + d : ℕ) : ℤ) ≥ ((k + d : ℕ) : ℤ) := by
        have : (1:ℤ) ≤ m := by exact_mod_cast hm
        nlinarith
      push_cast at h2 h3 ⊢
      have : (K1 : ℤ) = k₀ + ((2 - a).toNat : ℤ) := by rw [hK1]; push_cast; ring
      omega
  set B2 : ℤ := ∑ k ∈ Finset.range K1, |f k| with hB2
  have hsmall : ∀ k, k < K1 → f k ≤ B2 := by
    intro k hk
    have : |f k| ≤ B2 :=
      Finset.single_le_sum (f := fun k => |f k|) (fun i _ => abs_nonneg _) (Finset.mem_range.2 hk)
    exact (le_abs_self _).trans this
  obtain ⟨i, hi, he1, he2⟩ : ∃ i, B + B2.toNat < i ∧ ξ i = e ∧ ξ (i+1) = e := by
    rcases Nat.le_one_iff_eq_zero_or_eq_one.mp he with rfl | rfl
    · obtain ⟨x, n, hx, hn, hp⟩ := LongC hw (B + B2.toNat + 1) 2 (le_refl _)
      have hv := (PC_vals x n hn hp).2
      exact ⟨x + 3, by omega, by simpa using hv 0 (by omega), hv 1 (by omega)⟩
    · obtain ⟨x, n, hx, hn, hp⟩ := LongW hw (B + B2.toNat + 1) 2 (le_refl _)
      have hv := (PW_vals x n hn hp).2
      exact ⟨x + 3, by omega, by simpa using hv 0 (by omega), hv 1 (by omega)⟩
  obtain ⟨k, hk0, hk⟩ := (notS i (by omega)).1 he1
  obtain ⟨k', hk0', hk'⟩ := (notS (i+1) (by omega)).1 he2
  have hB2' : B2 ≤ (B2.toNat : ℤ) := Int.self_le_toNat _
  have hkK : K1 ≤ k := by
    by_contra hh; push Not at hh
    have := hsmall k hh
    have : (i : ℤ) = f k := hk
    omega
  have hkK' : K1 ≤ k' := by
    by_contra hh; push Not at hh
    have := hsmall k' hh
    have : ((i + 1 : ℕ) : ℤ) = f k' := hk'
    push_cast at this
    omega
  have e1 : (i : ℤ) = f k := hk
  have e2 : ((i:ℤ) + 1) = f k' := by have : ((i + 1 : ℕ) : ℤ) = f k' := hk'; push_cast at this; exact this
  rcases Nat.lt_or_ge k k' with hlt | hge
  · have := hinc k (k' - k) hkK
    rw [show k + (k' - k) = k' by omega] at this
    have : (1:ℤ) ≤ k' - k := by omega
    omega
  · have := hinc k' (k - k') hkK'
    rw [show k' + (k - k') = k by omega] at this
    omega

/-! ## Thue-Morse and paperfolding -/

lemma tm_pair (k : ℕ) : thueMorse (2*k+1) ≠ thueMorse (2*k) := by
  unfold thueMorse
  rw [Nat.digits_def' (by norm_num : 1 < 2) (by omega : 0 < 2*k+1)]
  rw [show (2*k+1) % 2 = 1 by omega, show (2*k+1)/2 = k by omega, List.sum_cons]
  rcases Nat.eq_zero_or_pos k with rfl | hk
  · simp
  · rw [Nat.digits_def' (by norm_num : 1 < 2) (by omega : 0 < 2*k)]
    rw [show (2*k) % 2 = 0 by omega, show (2*k)/2 = k by omega, List.sum_cons]
    omega

lemma tm_no3 (n : ℕ) : ¬ (thueMorse n = thueMorse (n+1) ∧ thueMorse (n+1) = thueMorse (n+2)) := by
  obtain ⟨k, rfl | rfl⟩ := Nat.even_or_odd' n
  · rintro ⟨h, -⟩; exact tm_pair k h.symm
  · rintro ⟨-, h⟩
    have := tm_pair (k+1)
    rw [show 2*(k+1) = 2*k+1+1 by ring, show 2*k+1+1+1 = 2*k+1+2 by ring] at this
    exact this h.symm

lemma tm_le (n : ℕ) : thueMorse n ≤ 1 := by unfold thueMorse; omega

lemma pf_even (k : ℕ) : paperfolding (2*k) = if (2*k+1) % 4 = 1 then 1 else 0 := by
  unfold paperfolding
  rw [padicValNat.eq_zero_of_not_dvd (by omega : ¬ 2 ∣ 2*k+1)]
  simp

lemma pf_pair (k : ℕ) : paperfolding (2*k) ≠ paperfolding (2*k+2) := by
  rw [show 2*k+2 = 2*(k+1) by ring, pf_even, pf_even]
  split_ifs <;> omega

lemma pf_no4 (n : ℕ) : ¬ (paperfolding n = paperfolding (n+1) ∧
    paperfolding (n+1) = paperfolding (n+2) ∧ paperfolding (n+2) = paperfolding (n+3)) := by
  obtain ⟨k, rfl | rfl⟩ := Nat.even_or_odd' n
  · rintro ⟨h1, h2, -⟩; exact pf_pair k (h1.trans h2)
  · rintro ⟨-, h2, h3⟩
    have := pf_pair (k+1)
    rw [show 2*(k+1) = 2*k+1+1 by ring, show 2*k+1+1+2 = 2*k+1+3 by ring] at this
    exact this (h2.trans h3)

lemma pf_le (n : ℕ) : paperfolding n ≤ 1 := by unfold paperfolding; split_ifs <;> omega

lemma noShift (hw : IsWord c ξ) (y : ℕ → ℕ)
    (hy : ∀ n, ¬ (y n = y (n+1) ∧ y (n+1) = y (n+2) ∧ y (n+2) = y (n+3))) :
    ¬ EventuallyShift ξ y := by
  rintro ⟨s, t, N, h⟩
  obtain ⟨x, n, hx, hn, hpw⟩ := LongW hw (N + s) 4 (by omega)
  have hv := (PW_vals x n (by omega) hpw).2
  have g : ∀ r, r ≤ 3 → y (x + 3 - s + t + r) = 1 := by
    intro r hr
    have := h (x + 3 - s + r) (by omega)
    rw [show x + 3 - s + r + s = x + 3 + r by omega, hv r (by omega),
      show x + 3 - s + r + t = x + 3 - s + t + r by omega] at this
    exact this.symm
  apply hy (x + 3 - s + t)
  have g0 := g 0 (by omega); have g1 := g 1 (by omega)
  have g2 := g 2 (by omega); have g3 := g 3 (by omega)
  simp only [add_zero] at g0
  exact ⟨by rw [g0, g1], by rw [g1, g2], by rw [g2, g3]⟩

/-! ## Densities -/

lemma count_pairs (f : ℕ → ℕ) (e a K : ℕ) (h : ∀ j < K, f (a + 2*j) = e ∨ f (a + 2*j + 1) = e) :
    K ≤ ((Finset.range (a + 2*K)).filter (fun i => f i = e)).card := by
  induction K with
  | zero => simp
  | succ K ih =>
    have ih' := ih (fun j hj => h j (by omega))
    rw [Finset.card_filter] at ih' ⊢
    rw [show a + 2 * (K+1) = a + 2*K + 1 + 1 by ring, Finset.sum_range_succ, Finset.sum_range_succ]
    rcases h K (by omega) with h1 | h1
    · rw [if_pos h1]; split_ifs <;> omega
    · rw [if_pos h1]; split_ifs <;> omega

lemma dens1 (hw : IsWord c ξ) : PosUpperDensity ξ 1 := by
  refine ⟨1/8, by norm_num, fun N => ⟨Pn (N+1), by have := Pn_gt (N+1); omega, ?_⟩⟩
  have hws := wlo_succ N
  have hPs := Pn_succ N
  have hcount := count_pairs ξ 1 (wlo (N+1)) (Pn N) (fun j hj => by
    by_contra hh; push Not at hh
    have l1 := xi_le hw (wlo (N+1) + 2*j); have l2 := xi_le hw (wlo (N+1) + 2*j+1)
    exact Wzeros hw (N+1) (wlo (N+1) + 2*j) (wlo (N+1) + 2*j + 1) (by omega) (by omega)
      (by omega) (by omega) (by omega) (by omega))
  rw [show wlo (N+1) + 2 * Pn N = Pn (N+1) by omega] at hcount
  have h4 := Pn_succ_le N
  have : (Pn (N+1) : ℝ) ≤ 8 * ((Finset.range (Pn (N+1))).filter (fun i => ξ i = 1)).card := by
    exact_mod_cast (by omega : Pn (N+1) ≤ 8 * ((Finset.range (Pn (N+1))).filter (fun i => ξ i = 1)).card)
  linarith

lemma dens0 (hw : IsWord c ξ) : PosUpperDensity ξ 0 := by
  refine ⟨1/8, by norm_num, fun N => ⟨Pn N + 2 * (copyLen (Pn N) / 2), by have := Pn_gt N; omega, ?_⟩⟩
  have hL := Lc_bounds N
  have hcount := count_pairs ξ 0 (Pn N) (copyLen (Pn N) / 2) (fun j hj => by
    by_contra hh; push Not at hh
    have l1 := xi_le hw (Pn N + 2*j); have l2 := xi_le hw (Pn N + 2*j+1)
    exact Cones hw N (Pn N + 2*j) (Pn N + 2*j + 1) (by omega) (by omega)
      (by omega) (by omega) (by omega) (by omega))
  have : ((Pn N + 2 * (copyLen (Pn N) / 2) : ℕ) : ℝ) ≤
      8 * ((Finset.range (Pn N + 2 * (copyLen (Pn N) / 2))).filter (fun i => ξ i = 0)).card := by
    exact_mod_cast (by omega : Pn N + 2 * (copyLen (Pn N) / 2) ≤
      8 * ((Finset.range (Pn N + 2 * (copyLen (Pn N) / 2))).filter (fun i => ξ i = 0)).card)
  linarith

lemma aperiodic (hw : IsWord c ξ) : ¬ ∃ p N : ℕ, 0 < p ∧ ∀ i, N ≤ i → ξ (i + p) = ξ i := by
  rintro ⟨p, N, hp, h⟩
  obtain ⟨x, n, hx, hn, hpw⟩ := LongW hw N (p+2) (by omega)
  have hv := (PW_vals x n (by omega) hpw).2
  have hall : ∀ r, ξ (x + 3 + r) = 1 := by
    intro r
    induction r using Nat.strong_induction_on with
    | _ r ih =>
      rcases Nat.lt_or_ge r (n+1) with hr | hr
      · exact hv r (by omega)
      · have := h (x + 3 + (r - p)) (by omega)
        rw [show x + 3 + (r - p) + p = x + 3 + r by omega] at this
        rw [this]; exact ih (r - p) (by omega)
  obtain ⟨x', n', hx', hn', hpc⟩ := LongC hw (x+3) 2 (le_refl _)
  have h1 := (PC_vals x' n' hn' hpc).2 0 (by omega)
  have h2 := hall (x' - x)
  rw [show x + 3 + (x' - x) = x' + 3 + 0 by omega] at h2
  omega

end word

/-! ## Uncountability -/

noncomputable def xiOf (c : ℕ → Bool) (i : ℕ) : ℕ := (stage c i).w i

lemma xiOf_word (c : ℕ → Bool) : IsWord c (xiOf c) := by
  intro m i hi
  rw [(stage_fields c m).1] at hi
  unfold xiOf
  rcases le_total i m with h | h
  · rw [stage_w_stable' c i m i h (Pn_gt i)]
  · exact stage_w_stable' c m i i h hi

def extc (c : ℕ → Bool) (m : ℕ) : Bool := if m < 18 then false else c (m - 18)

lemma flip_exists (m : ℕ) (hm : 18 ≤ m) : ∃ u, FlipPos (curN m) (Pn m) u := by
  obtain ⟨a, rfl⟩ : ∃ a, m = a + 1 := ⟨m - 1, by omega⟩
  have hpow := pow_big (a+1+6) (by omega)
  have hP := Pn_pow (a+1)
  have hPa := Pn_pow a
  have hcl := curN_le (a+1)
  have hcs : curN (a+1) = curN a + 2 * Pn a := rfl
  have h21 : z 21 = 251 := by simp [z, runStart, Finset.sum_range_succ]
  have hpa : 2^(a+1+6) = 64 * 2^(a+1) := by rw [pow_add]; ring
  have hpa' : 2^(a+1) = 2 * 2^a := by rw [pow_succ]; ring
  obtain ⟨n, h1, h2, h3, -⟩ := Gprime (curN (a+1)) (Pn (a+1)) 21 0 (by omega) (by omega)
    (fun x hx => key_ineq x (curN (a+1)) (Pn (a+1)) (by have := z_sq x; omega) (by omega)
      (by norm_num; omega))
  have hrs := runStart_succ n (by omega)
  have hzf := z_facts n (by omega)
  have hex : ∃ n', 21 ≤ n' ∧ curN (a+1) ≤ runStart n' ∧ runStart n' + n' ≤ curN (a+1) + Pn (a+1) :=
    ⟨n+1, by omega, by unfold z at h2; omega, by unfold z at hzf h3; omega⟩
  exact ⟨runStart (Nat.find hex) + (Nat.find hex - 1) / 2, Nat.find hex, (Nat.find_spec hex).1,
    (Nat.find_spec hex).2.1, (Nat.find_spec hex).2.2,
    fun n' h1 h2 h3 => Nat.find_min' hex ⟨h1, h2, h3⟩, rfl⟩

lemma part3 : ¬ AC.Countable := by
  intro hc
  have := hc.to_subtype
  let φ : (ℕ → Bool) → AC := fun c => ⟨xiOf (extc c), extc c, xiOf_word _⟩
  have hinj : Function.Injective φ := by
    intro c c' h
    have h' : xiOf (extc c) = xiOf (extc c') := congrArg Subtype.val h
    funext k
    obtain ⟨u, hu⟩ := flip_exists (k + 18) (by omega)
    have hur := flip_range _ _ _ hu
    have hL := Lc_bounds (k+18)
    have hPs := Pn_succ (k+18)
    have e1 := xi_W (xiOf_word (extc c)) (k+18) (Pn (k+18) + copyLen (Pn (k+18)) + (u - curN (k+18)))
      (by omega) (by omega)
    have e2 := xi_W (xiOf_word (extc c')) (k+18) (Pn (k+18) + copyLen (Pn (k+18)) + (u - curN (k+18)))
      (by omega) (by omega)
    rw [h', e2, wlo_succ, blo_succ,
      show Pn (k+18) + copyLen (Pn (k+18)) + (u - curN (k+18)) - (Pn (k+18) + copyLen (Pn (k+18))) + curN (k+18) = u
        by omega] at e1
    have hb := (flip_b _ _ _ hu).1
    have hec : extc c (k+18) = c k := by simp [extc]
    have hec' : extc c' (k+18) = c' k := by simp [extc]
    rw [vW_succ, vW_succ, hec, hec'] at e1
    cases hck : c k <;> cases hck' : c' k <;> simp_all
  have : Countable (ℕ → Bool) := hinj.countable
  obtain ⟨f, hf⟩ := exists_surjective_nat (ℕ → Bool)
  obtain ⟨n, hn⟩ := hf (fun i => !(f i i))
  have := congrFun hn n
  simp at this

/-! ## Remaining parts -/

lemma part1 (c : ℕ → Bool) (m : ℕ) : copyLen (stage c m).P ≤ (stage c m).wLen := by
  obtain ⟨h1, -, h3⟩ := stage_fields c m
  rw [h1, h3]
  cases m with
  | zero => simp [Pn, wlN, copyLen]
  | succ a =>
    show copyLen (Pn (a+1)) ≤ 2 * Pn a
    rw [Lc_eq (a+1), Pn_succ, Lc_eq]; have := Pn_ge a; omega

lemma modWit {c : ℕ → Bool} {ξ : ℕ → ℕ} (hw : IsWord c ξ) (m : ℕ) : ModularWitness ξ (Pn m) := by
  have hP := Pn_ge m
  have hL := Lc_bounds m
  have hcoef : ∀ k, (Qpoly (copyLen (Pn m))).coeff k =
      (if k = 0 then 1 else 0) + (if k = copyLen (Pn m) then 1 else 0) := by
    intro k; simp [Qpoly, Polynomial.coeff_one, Polynomial.coeff_X_pow]
  have hL0 : copyLen (Pn m) ≠ 0 := by omega
  have hrel : ∀ j, Pn m ≤ j → j < Pn m + copyLen (Pn m) →
      (-1:ℤ)^ξ j + (-1:ℤ)^ξ (j - copyLen (Pn m)) = 0 := by
    intro j h1 h2
    have e := xi_C hw m j h1 h2
    have l := xi_le hw (j - copyLen (Pn m))
    rcases Nat.lt_or_ge (ξ (j - copyLen (Pn m))) 1 with h | h
    · have h0 : ξ (j - copyLen (Pn m)) = 0 := by omega
      rw [e, h0]; norm_num
    · have h1' : ξ (j - copyLen (Pn m)) = 1 := by omega
      rw [e, h1']; norm_num
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · unfold Qpoly
    calc (1 + X ^ (copyLen (Pn m)) : ℤ[X]).natDegree
        ≤ max (1 : ℤ[X]).natDegree (X ^ (copyLen (Pn m)) : ℤ[X]).natDegree := Polynomial.natDegree_add_le _ _
      _ = copyLen (Pn m) := by simp
      _ ≤ 2 * (Pn m / 2) := by omega
  · apply le_antisymm
    · apply Finset.sup_le; intro j _; rw [hcoef]; split_ifs <;> simp_all
    · have h0 : (0:ℕ) ∈ (Qpoly (copyLen (Pn m))).support := by
        rw [Polynomial.mem_support_iff, hcoef, if_pos rfl, if_neg (Ne.symm hL0)]; norm_num
      have := Finset.le_sup (f := fun j => ((Qpoly (copyLen (Pn m))).coeff j).natAbs) h0
      rw [hcoef, if_pos rfl, if_neg (Ne.symm hL0)] at this
      simpa using this
  · simp [Qpoly]
  · intro j hj1 hj2
    simp only [Qpoly, Polynomial.coe_add, Polynomial.coe_one, Polynomial.coe_pow, Polynomial.coe_X,
      add_mul, one_mul, map_add, PowerSeries.coeff_X_pow_mul', PowerSeries.coeff_mk]
    rw [if_pos (by omega)]
    exact hrel j (by omega) (by omega)
  · rw [kernelLattice, LinearMap.mem_ker]
    funext j
    have hj := j.isLt
    simp only [Matrix.mulVecLin_apply, Matrix.mulVec, kernelMatrix, Matrix.of_apply, dotProduct,
      Pi.zero_apply]
    rw [Fin.sum_univ_eq_sum_range (fun k => (-1:ℤ)^ξ (2 * (Pn m / 2) + 1 + (j:ℕ) - k) *
      (Qpoly (copyLen (Pn m))).coeff k) (2 * (Pn m / 2) + 1)]
    simp only [hcoef, mul_add, mul_ite, mul_one, mul_zero, Finset.sum_add_distrib,
      Finset.sum_ite_eq', Finset.sum_ite_eq, Finset.mem_range]
    rw [if_pos (by omega), if_pos (by omega), Nat.sub_zero]
    exact hrel _ (by omega) (by omega)
  · rw [Fin.sum_univ_eq_sum_range (fun k => (Qpoly (copyLen (Pn m))).coeff k) (2 * (Pn m / 2) + 1)]
    simp only [hcoef, Finset.sum_add_distrib, Finset.sum_ite_eq', Finset.sum_ite_eq,
      Finset.mem_range]
    rw [if_pos (by omega), if_pos (by omega)]; norm_num
  · rw [Fin.sum_univ_eq_sum_range (fun k => (Qpoly (copyLen (Pn m))).coeff k) (2 * (Pn m / 2) + 1)]
    simp only [hcoef, Finset.sum_add_distrib, Finset.sum_ite_eq', Finset.sum_ite_eq,
      Finset.mem_range]
    rw [if_pos (by omega), if_pos (by omega)]; norm_num

lemma part2 (c : ℕ → Bool) (ξ : ℕ → ℕ) (hw : IsWord c ξ) :
    Filter.Tendsto (fun m => (stage c m).P / 2) Filter.atTop Filter.atTop ∧
    ∀ m, ModularWitness ξ (stage c m).P := by
  have : (fun m => (stage c m).P / 2) = fun m => Pn m / 2 :=
    funext fun m => by rw [(stage_fields c m).1]
  refine ⟨?_, fun m => ?_⟩
  · rw [this]
    exact Filter.tendsto_atTop_atTop.2 fun B => ⟨2*B, fun a ha => by have := Pn_gt a; omega⟩
  · rw [(stage_fields c m).1]; exact modWit hw m

theorem claim : statement := by
  refine ⟨fun c m => part1 c m, fun c ξ hw => part2 c ξ hw, part3, ?_, ?_⟩
  · rintro ξ ⟨c, hw⟩; exact aperiodic hw
  · rintro ξ ⟨c, hw⟩
    refine ⟨FCE hw, dens0 hw, dens1 hw, ?_, noQP hw, noTW hw, ?_, ?_, ?_, ?_⟩
    · intro p hp
      by_contra hh; push Not at hh
      have := prefix_occ hw p (fun i hi => hh i (by omega)); omega
    · exact noShift hw _ (fun n ⟨h1, h2, _⟩ => tm_no3 n ⟨h1, h2⟩)
    · refine noShift hw _ (fun n ⟨h1, h2, _⟩ => tm_no3 n ⟨?_, ?_⟩)
      · have := tm_le n; have := tm_le (n+1); omega
      · have := tm_le (n+1); have := tm_le (n+2); omega
    · exact noShift hw _ pf_no4
    · refine noShift hw _ (fun n ⟨h1, h2, h3⟩ => pf_no4 n ⟨?_, ?_, ?_⟩)
      · have := pf_le n; have := pf_le (n+1); omega
      · have := pf_le (n+1); have := pf_le (n+2); omega
      · have := pf_le (n+2); have := pf_le (n+3); omega

end Collatz.L798
