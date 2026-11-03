/-
Collatz/G1Tower/L826_RationalResetBudgetObstruction/Proof.lean -- proof of
claim L826.

Wiki claim: wiki/theory/g1_tower/L826_rational_reset_budget_obstruction (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Block geometry of the prescribed word: `blockStart` is strictly
  increasing, `word` is true on each run and false on each gap, every
  time lies in a unique block (`decomp`), and `runDepth` is read off on
  runs and gaps (`rd_run`, `rd_gap`, `rd_start`).
* State formulas: along a run `state` is `3^r 2^(d-r) m - 1`, along a gap
  `(3^d m - 1) / 2^s`, and the recurrence makes the block endpoints
  `2^d_i m_i - 1` (`state_run`, `state_gap`, `state_start`); positivity
  and `z_k + 1 >= 2^runDepth` follow (`state_pos`).
* Positional H1 and the reset score peak from the growth inequalities
  `2 g_l + 3 d_l <= 3 d_(l+1) + 2` and `3 d_(l+1) < 5 d_l + 2 g_l`: the first
  gives H1 (`ph1`), the second makes `3 d_l - 2 blockStart l` strictly
  decreasing, hence the unique maximum at the next run start
  (`score_reset`).
* Ternary valuations: `3`-adic valuations of `2^k`, `3^k q` and dyadic
  rationals (`v2`, `v_mul3`, `v_dyadic`), the lifting-the-exponent bound
  `n + 1 <= v_3(2^(2 * 3^n) - 1)` (`valB_ge`), and the valuation laws
  `e_(i+1) = min(a_i, b_i)` for `a_i != b_i` and `a_i <= e_(i+1)`
  otherwise (`cond_ne`, `cond_eq`).
* The construction: a deterministic state machine `st` on
  `(d, m, flag)` that takes a cheap block (`g = 1`) while `m` grows by a
  factor `9/8`, and an expensive reset (`g = 2 * 3^(d-1)`, `d` raised to
  `Dn d`) as soon as the size condition `big` holds right after a cheap
  block. Cheap blocks cannot continue forever, so resets are infinite
  (`R_inf`) and `d` tends to infinity (`dd_tendsto`); resets are exactly
  the indices of `IsReset` (`isReset_of_R`, `R_of_isReset`), the start
  is `m 0 = 1`, `d 0 = 2`, `m 1 = 5/4`, `d 1 = 2`, and `m 1` is not an
  integer, so not every `m i` is an odd integer.
-/
import Collatz.G1Tower.L826_RationalResetBudgetObstruction.Statement
import Mathlib.Algebra.Order.Archimedean.Basic
import Mathlib.NumberTheory.Basic
import Mathlib.NumberTheory.Padics.PadicVal.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace Collatz.L826

open Filter


section generic
variable (d g : ℕ → ℕ)

lemma bs_succ (i : ℕ) : blockStart d g (i + 1) = blockStart d g i + d i + g i := by
  simp [blockStart, Finset.sum_range_succ]; omega

lemma bs_zero : blockStart d g 0 = 0 := by simp [blockStart]

variable {d g}

lemma bs_mono (hd : ∀ i, 1 ≤ d i) : StrictMono (blockStart d g) :=
  strictMono_nat_of_lt_succ (fun i => by rw [bs_succ]; have := hd i; omega)

lemma word_run (i r : ℕ) (hr : r < d i) : word d g (blockStart d g i + r) = true := by
  unfold word; simp only [decide_eq_true_eq]; exact ⟨i, by omega, by omega⟩

lemma word_gap (hd : ∀ i, 1 ≤ d i) (i s : ℕ) (hs : s < g i) :
    word d g (blockStart d g i + d i + s) = false := by
  unfold word; simp only [decide_eq_false_iff_not, not_exists, not_and]
  intro j hj1 hj2
  rcases lt_trichotomy j i with h | h | h
  · have := (bs_mono (g := g) hd).monotone (Nat.succ_le_of_lt h)
    rw [bs_succ] at this; omega
  · subst h; omega
  · have := (bs_mono (g := g) hd).monotone (Nat.succ_le_of_lt h)
    rw [bs_succ] at this; omega

lemma decomp (hd : ∀ i, 1 ≤ d i) (k : ℕ) :
    ∃ i, blockStart d g i ≤ k ∧ k < blockStart d g (i + 1) := by
  have hex : ∃ i, k < blockStart d g (i + 1) :=
    ⟨k, by have := (bs_mono (g := g) hd).le_apply (x := k + 1); omega⟩
  refine ⟨Nat.find hex, ?_, Nat.find_spec hex⟩
  rcases h : Nat.find hex with _ | j
  · simp [bs_zero]
  · have := Nat.find_min hex (show j < Nat.find hex by omega)
    omega

lemma idx_le (hd : ∀ i, 1 ≤ d i) {L i k : ℕ} (hk : blockStart d g L ≤ k)
    (hi : k < blockStart d g (i + 1)) : L ≤ i := by
  by_contra h
  have := (bs_mono (g := g) hd).monotone (show i + 1 ≤ L by omega)
  omega

lemma rd_run (hd : ∀ i, 1 ≤ d i) (hg : ∀ i, 1 ≤ g i) (i r : ℕ) (hr : r < d i) :
    runDepth (word d g) (blockStart d g i + r) = d i - r := by
  have hz : word d g (blockStart d g i + r + (d i - r)) = false := by
    rw [show blockStart d g i + r + (d i - r) = blockStart d g i + d i + 0 by omega]
    exact word_gap hd i 0 (hg i)
  have h : ∃ r', word d g (blockStart d g i + r + r') = false := ⟨_, hz⟩
  unfold runDepth; rw [dif_pos h, Nat.find_eq_iff]
  refine ⟨hz, fun n hn => ?_⟩
  rw [show blockStart d g i + r + n = blockStart d g i + (r + n) by omega,
    word_run i (r + n) (by omega)]
  simp

lemma rd_gap (hd : ∀ i, 1 ≤ d i) (i s : ℕ) (hs : s < g i) :
    runDepth (word d g) (blockStart d g i + d i + s) = 0 := by
  have h : ∃ r', word d g (blockStart d g i + d i + s + r') = false :=
    ⟨0, by simpa using word_gap hd i s hs⟩
  unfold runDepth; rw [dif_pos h, Nat.find_eq_zero]
  simpa using word_gap hd i s hs

lemma rd_start (hd : ∀ i, 1 ≤ d i) (hg : ∀ i, 1 ≤ g i) (i : ℕ) :
    runDepth (word d g) (blockStart d g i) = d i := by
  simpa using rd_run hd hg i 0 (hd i)

variable {m : ℕ → ℚ}

lemma state_run (i : ℕ) (h0 : state d g m (blockStart d g i) = 2 ^ d i * m i - 1) :
    ∀ r ≤ d i, state d g m (blockStart d g i + r) = 3 ^ r * 2 ^ (d i - r) * m i - 1 := by
  intro r
  induction r with
  | zero => intro _; simpa using h0
  | succ r ih =>
    intro hr
    rw [← add_assoc, state, word_run i r (by omega), if_pos rfl, ih (by omega)]
    obtain ⟨t, ht⟩ : ∃ t, d i - r = t + 1 := ⟨d i - r - 1, by omega⟩
    rw [ht, show d i - (r + 1) = t by omega, pow_succ, pow_succ]
    ring

lemma state_gap (hd : ∀ i, 1 ≤ d i) (i : ℕ)
    (h0 : state d g m (blockStart d g i) = 2 ^ d i * m i - 1) :
    ∀ s ≤ g i, state d g m (blockStart d g i + d i + s) = (3 ^ d i * m i - 1) / 2 ^ s := by
  intro s
  induction s with
  | zero => intro _; simpa using state_run i h0 (d i) le_rfl
  | succ s ih =>
    intro hs
    rw [← add_assoc, state, word_gap hd i s (by omega), ih (by omega), pow_succ, div_div]
    simp

lemma state_start (hd : ∀ i, 1 ≤ d i)
    (hrec : ∀ i, (2 : ℚ) ^ (d (i + 1) + g i) * m (i + 1) = 3 ^ d i * m i + 2 ^ g i - 1) :
    ∀ i, state d g m (blockStart d g i) = 2 ^ d i * m i - 1 := by
  intro i
  induction i with
  | zero => simp [bs_zero, state]
  | succ i ih =>
    rw [bs_succ, state_gap hd i ih (g i) le_rfl]
    have := hrec i
    rw [pow_add] at this
    rw [div_eq_iff (by positivity)]
    linear_combination -this

lemma state_pos (hd : ∀ i, 1 ≤ d i) (hg : ∀ i, 1 ≤ g i) (hm : ∀ i, 1 ≤ m i)
    (hrec : ∀ i, (2 : ℚ) ^ (d (i + 1) + g i) * m (i + 1) = 3 ^ d i * m i + 2 ^ g i - 1) (k : ℕ) :
    0 < state d g m k ∧ (2 : ℚ) ^ runDepth (word d g) k ≤ state d g m k + 1 := by
  obtain ⟨i, h1, h2⟩ := decomp (g := g) hd k
  rw [bs_succ] at h2
  have h0 := state_start hd hrec i
  have hmi := hm i
  by_cases hk : k < blockStart d g i + d i
  · obtain ⟨r, rfl⟩ : ∃ r, k = blockStart d g i + r := ⟨k - blockStart d g i, by omega⟩
    rw [rd_run hd hg i r (by omega), state_run i h0 r (by omega)]
    have a : (1 : ℚ) ≤ 3 ^ r := one_le_pow₀ (by norm_num)
    have b : (2 : ℚ) ≤ 2 ^ (d i - r) := by
      calc (2 : ℚ) = 2 ^ 1 := by norm_num
        _ ≤ 2 ^ (d i - r) := pow_le_pow_right₀ (by norm_num) (by omega)
    have e : (1 : ℚ) ≤ 3 ^ r * m i := one_le_mul_of_one_le_of_one_le a hmi
    have f := mul_le_mul_of_nonneg_left e (by positivity : (0 : ℚ) ≤ 2 ^ (d i - r))
    constructor <;> nlinarith
  · obtain ⟨s, rfl⟩ : ∃ s, k = blockStart d g i + d i + s :=
      ⟨k - blockStart d g i - d i, by omega⟩
    rw [rd_gap hd i s (by omega), state_gap hd i h0 s (by omega)]
    have a : (3 : ℚ) ≤ 3 ^ d i := by
      calc (3 : ℚ) = 3 ^ 1 := by norm_num
        _ ≤ 3 ^ d i := pow_le_pow_right₀ (by norm_num) (hd i)
    have hp : (0 : ℚ) < 3 ^ d i * m i - 1 := by nlinarith
    have := div_pos hp (by positivity : (0 : ℚ) < 2 ^ s)
    constructor
    · exact this
    · simp; linarith

lemma ph1 (hd : ∀ i, 1 ≤ d i) (hg : ∀ i, 1 ≤ g i)
    (hF : ∀ l, 2 * g l + 3 * d l ≤ 3 * d (l + 1) + 2) (hdt : Tendsto d atTop atTop) :
    PositionalH1 (word d g) := by
  intro V
  obtain ⟨L, hL⟩ := eventually_atTop.1 (tendsto_atTop.1 hdt (2 * V + 2))
  refine ⟨blockStart d g L, fun k hk H => ?_⟩
  obtain ⟨i, h1, h2⟩ := decomp (g := g) hd k
  have hLi := idx_le hd hk h2
  have hdi := hL i hLi
  have hFi := hF i
  rw [bs_succ] at h2
  by_cases hk' : k < blockStart d g i + d i
  · obtain ⟨r, rfl⟩ : ∃ r, k = blockStart d g i + r := ⟨k - blockStart d g i, by omega⟩
    have := H (d i - r + g i)
    rw [show blockStart d g i + r + (d i - r + g i) = blockStart d g (i + 1) by
        rw [bs_succ]; omega, rd_start hd hg, rd_run hd hg i r (by omega)] at this
    rw [rd_run hd hg i r (by omega)]
    by_contra hV
    rw [not_lt] at hV
    omega
  · obtain ⟨s, rfl⟩ : ∃ s, k = blockStart d g i + d i + s :=
      ⟨k - blockStart d g i - d i, by omega⟩
    have := H (g i - s)
    rw [show blockStart d g i + d i + s + (g i - s) = blockStart d g (i + 1) by
        rw [bs_succ]; omega, rd_start hd hg, rd_gap hd i s (by omega)] at this
    omega

lemma score_reset (hd : ∀ i, 1 ≤ d i) (hg : ∀ i, 1 ≤ g i)
    (hG : ∀ l, 3 * d (l + 1) < 5 * d l + 2 * g l) (i : ℕ) (h2 : 2 * g i < 3 * d (i + 1)) :
    ∀ j, j ≠ g i → score (word d g) (blockStart d g i + d i) j <
        score (word d g) (blockStart d g i + d i) (g i) := by
  have hS : StrictAnti (fun l => 3 * (d l : ℤ) - 2 * blockStart d g l) := by
    refine strictAnti_nat_of_succ_lt (fun l => ?_)
    show 3 * (d (l + 1) : ℤ) - 2 * blockStart d g (l + 1) < 3 * (d l : ℤ) - 2 * blockStart d g l
    rw [bs_succ]
    have := hG l
    push_cast
    omega
  intro j hj
  unfold score
  rw [show blockStart d g i + d i + g i = blockStart d g (i + 1) by rw [bs_succ],
    rd_start hd hg]
  obtain ⟨l, h1, h2'⟩ := decomp (g := g) hd (blockStart d g i + d i + j)
  have hli : i ≤ l := idx_le hd (show blockStart d g i ≤ _ by omega) h2'
  rw [bs_succ] at h2'
  have hTi1 := bs_succ d g i
  by_cases hk' : blockStart d g i + d i + j < blockStart d g l + d l
  · obtain ⟨r, hr⟩ : ∃ r, blockStart d g i + d i + j = blockStart d g l + r :=
      ⟨_, (Nat.add_sub_of_le h1).symm⟩
    rw [hr, rd_run hd hg l r (by omega)]
    have hil : i + 1 ≤ l := by
      by_contra hc
      have : l = i := by omega
      subst this; omega
    rcases Nat.eq_or_lt_of_le hil with he | hlt
    · subst he
      have : r ≠ 0 := by intro h0; apply hj; omega
      omega
    · have : 3 * (d l : ℤ) - 2 * blockStart d g l <
          3 * (d (i + 1) : ℤ) - 2 * blockStart d g (i + 1) := hS hlt
      omega
  · obtain ⟨s, hs⟩ : ∃ s, blockStart d g i + d i + j = blockStart d g l + d l + s :=
      ⟨_, (Nat.add_sub_of_le (by omega)).symm⟩
    rw [hs, rd_gap hd l s (by omega)]
    omega

end generic

section valuations

lemma v2 (k : ℕ) : padicValRat 3 ((2 : ℚ) ^ k) = 0 := by
  rw [padicValRat.pow]
  have h := @padicValRat.of_nat 3 2
  rw [Nat.cast_ofNat] at h
  rw [h, padicValNat.eq_zero_of_not_dvd (by norm_num)]
  simp

lemma v_mul2 {q : ℚ} (hq : q ≠ 0) (k : ℕ) : padicValRat 3 (2 ^ k * q) = padicValRat 3 q := by
  rw [padicValRat.mul (by positivity) hq, v2, zero_add]

lemma v_mul3 {q : ℚ} (hq : q ≠ 0) (k : ℕ) : padicValRat 3 (3 ^ k * q) = k + padicValRat 3 q := by
  have h3 : padicValRat 3 (3 : ℚ) = 1 := by simpa using padicValRat.self (p := 3) (by norm_num)
  rw [padicValRat.mul (by positivity) hq, padicValRat.pow, h3, mul_one]

lemma v_dyadic {q : ℚ} (hq : IsDyadic q) (h0 : q ≠ 0) : 0 ≤ padicValRat 3 q := by
  obtain ⟨n, k, rfl⟩ := hq
  have hn : (n : ℚ) ≠ 0 := by intro h; apply h0; rw [h, zero_div]
  rw [padicValRat.div hn (by positivity), v2, padicValRat.of_int]
  simp

lemma dyadic_step {q : ℚ} (hq : IsDyadic q) (a b c : ℕ) :
    IsDyadic ((3 ^ a * q + 2 ^ b - 1) / 2 ^ c) := by
  obtain ⟨n, k, rfl⟩ := hq
  refine ⟨3 ^ a * n + (2 ^ b - 1) * 2 ^ k, k + c, ?_⟩
  push_cast
  field_simp
  ring

lemma valB_ge (n : ℕ) : ((n + 1 : ℕ) : ℤ) ≤ padicValRat 3 ((2 : ℚ) ^ (2 * 3 ^ n) - 1) := by
  obtain ⟨c, hc⟩ := dvd_sub_pow_of_dvd_sub (R := ℤ) (p := 3) (a := 4) (b := 1) (by norm_num) n
  rw [one_pow] at hc
  have hq : (2 : ℚ) ^ (2 * 3 ^ n) - 1 = 3 ^ (n + 1) * c := by
    rw [pow_mul]
    norm_num
    exact_mod_cast hc
  have h3n : 2 ≤ 2 * 3 ^ n := by
    have : 0 < 3 ^ n := by positivity
    omega
  have h4 : (4 : ℚ) ≤ 2 ^ (2 * 3 ^ n) := by
    calc (4 : ℚ) = 2 ^ 2 := by norm_num
      _ ≤ 2 ^ (2 * 3 ^ n) := pow_le_pow_right₀ (by norm_num) h3n
  have hc0 : (c : ℚ) ≠ 0 := by
    intro h; rw [h, mul_zero] at hq; linarith
  rw [hq, v_mul3 hc0, padicValRat.of_int]
  simp

end valuations

section generic2
variable {d g : ℕ → ℕ} {m : ℕ → ℚ}
  (hm : ∀ i, 1 ≤ m i ∧ IsDyadic (m i)) (hg : ∀ i, 1 ≤ g i)
  (hrec : ∀ i, (2 : ℚ) ^ (d (i + 1) + g i) * m (i + 1) = 3 ^ d i * m i + 2 ^ g i - 1)
include hm hg hrec

lemma vE_succ (i : ℕ) : valE m (i + 1) = padicValRat 3 (3 ^ d i * m i + (2 ^ g i - 1)) := by
  unfold valE
  rw [← add_sub_assoc, ← hrec i, v_mul2 (by linarith [(hm (i + 1)).1])]

omit hg hrec in
lemma vA (i : ℕ) : valA d m i = padicValRat 3 (3 ^ d i * m i) := by
  unfold valA valE; rw [v_mul3 (by linarith [(hm i).1])]

lemma sum_facts (i : ℕ) : (3 : ℚ) ^ d i * m i ≠ 0 ∧ (2 : ℚ) ^ g i - 1 ≠ 0 ∧
    (3 : ℚ) ^ d i * m i + (2 ^ g i - 1) ≠ 0 := by
  have h1 : (0 : ℚ) < 3 ^ d i * m i := mul_pos (by positivity) (by linarith [(hm i).1])
  have h2 : (2 : ℚ) ≤ 2 ^ g i := by
    calc (2 : ℚ) = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ g i := pow_le_pow_right₀ (by norm_num) (hg i)
  refine ⟨h1.ne', by linarith, by linarith⟩

lemma cond_ne (i : ℕ) (h : valA d m i ≠ valB g i) :
    valE m (i + 1) = min (valA d m i) (valB g i) := by
  obtain ⟨h1, h2, h3⟩ := sum_facts hm hg hrec i
  rw [vA hm] at h ⊢
  rw [vE_succ hm hg hrec]
  exact padicValRat.add_eq_min h3 h1 h2 h

lemma cond_eq (i : ℕ) (h : valA d m i = valB g i) : valA d m i ≤ valE m (i + 1) := by
  obtain ⟨h1, h2, h3⟩ := sum_facts hm hg hrec i
  have := padicValRat.min_le_padicValRat_add (p := 3) h3
  rw [vA hm] at h ⊢
  rw [vE_succ hm hg hrec]
  unfold valB at h
  rw [h, min_self] at this
  rw [h]; exact this

end generic2

/-! ## The construction -/

def Gf (D : ℕ) : ℕ := 2 * 3 ^ (D - 1)
def Dn (D : ℕ) : ℕ := 4 * 3 ^ (D - 2) + D
def big (D : ℕ) (m : ℚ) : Prop := (2 : ℚ) ^ (Dn D + Gf D) ≤ 3 ^ D * m + 2 ^ Gf D - 1

open Classical in
noncomputable def step (s : ℕ × ℚ × Bool) : ℕ × ℚ × Bool :=
  if s.2.2 = true ∧ big s.1 s.2.1 then
    (Dn s.1, (3 ^ s.1 * s.2.1 + 2 ^ Gf s.1 - 1) / 2 ^ (Dn s.1 + Gf s.1), false)
  else (s.1, (3 ^ s.1 * s.2.1 + 1) / 2 ^ (s.1 + 1), true)

noncomputable def st : ℕ → ℕ × ℚ × Bool
  | 0 => (2, 1, true)
  | i + 1 => step (st i)

noncomputable def dd (i : ℕ) : ℕ := (st i).1
noncomputable def mm (i : ℕ) : ℚ := (st i).2.1
noncomputable def fl (i : ℕ) : Bool := (st i).2.2
def R (i : ℕ) : Prop := fl i = true ∧ big (dd i) (mm i)
open Classical in
noncomputable def gg (i : ℕ) : ℕ := if R i then Gf (dd i) else 1

lemma st_R {i : ℕ} (h : R i) : st (i + 1) = (Dn (dd i),
    (3 ^ dd i * mm i + 2 ^ Gf (dd i) - 1) / 2 ^ (Dn (dd i) + Gf (dd i)), false) := by
  have h' : (st i).2.2 = true ∧ big (st i).1 (st i).2.1 := h
  show step (st i) = _
  unfold step; rw [if_pos h']; rfl

lemma st_nR {i : ℕ} (h : ¬ R i) : st (i + 1) = (dd i, (3 ^ dd i * mm i + 1) / 2 ^ (dd i + 1), true) := by
  have h' : ¬ ((st i).2.2 = true ∧ big (st i).1 (st i).2.1) := h
  show step (st i) = _
  unfold step; rw [if_neg h']; rfl

lemma dd_R {i : ℕ} (h : R i) : dd (i + 1) = Dn (dd i) := by
  show (st (i + 1)).1 = _; rw [st_R h]
lemma dd_nR {i : ℕ} (h : ¬ R i) : dd (i + 1) = dd i := by
  show (st (i + 1)).1 = _; rw [st_nR h]
lemma mm_R {i : ℕ} (h : R i) : mm (i + 1) =
    (3 ^ dd i * mm i + 2 ^ Gf (dd i) - 1) / 2 ^ (Dn (dd i) + Gf (dd i)) := by
  show (st (i + 1)).2.1 = _; rw [st_R h]
lemma mm_nR {i : ℕ} (h : ¬ R i) : mm (i + 1) = (3 ^ dd i * mm i + 1) / 2 ^ (dd i + 1) := by
  show (st (i + 1)).2.1 = _; rw [st_nR h]
lemma fl_R {i : ℕ} (h : R i) : fl (i + 1) = false := by
  show (st (i + 1)).2.2 = _; rw [st_R h]
lemma fl_nR {i : ℕ} (h : ¬ R i) : fl (i + 1) = true := by
  show (st (i + 1)).2.2 = _; rw [st_nR h]
lemma gg_R {i : ℕ} (h : R i) : gg i = Gf (dd i) := if_pos h
lemma gg_nR {i : ℕ} (h : ¬ R i) : gg i = 1 := if_neg h

lemma Dn_eq {D : ℕ} (hD : 2 ≤ D) : 3 * Dn D = 2 * Gf D + 3 * D := by
  obtain ⟨n, rfl⟩ : ∃ n, D = n + 2 := ⟨D - 2, by omega⟩
  simp only [Dn, Gf, show n + 2 - 1 = n + 1 by omega, show n + 2 - 2 = n by omega, pow_succ]
  ring

lemma Dn_gt (D : ℕ) : D < Dn D := by
  unfold Dn; have : 0 < 3 ^ (D - 2) := by positivity
  omega

lemma Gf_ge (D : ℕ) : 2 ≤ Gf D := by
  unfold Gf; have : 0 < 3 ^ (D - 1) := by positivity
  omega

lemma dd_ge2 : ∀ i, 2 ≤ dd i := by
  intro i
  induction i with
  | zero => show 2 ≤ (st 0).1; simp [st]
  | succ i ih =>
    by_cases h : R i
    · rw [dd_R h]; have := Dn_gt (dd i); omega
    · rw [dd_nR h]; exact ih

lemma gg_ge1 (i : ℕ) : 1 ≤ gg i := by
  by_cases h : R i
  · rw [gg_R h]; have := Gf_ge (dd i); omega
  · rw [gg_nR h]

lemma hF_c (l : ℕ) : 2 * gg l + 3 * dd l ≤ 3 * dd (l + 1) + 2 := by
  by_cases h : R l
  · rw [gg_R h, dd_R h, Dn_eq (dd_ge2 l)]; omega
  · rw [gg_nR h, dd_nR h]; omega

lemma hG_c (l : ℕ) : 3 * dd (l + 1) < 5 * dd l + 2 * gg l := by
  have := dd_ge2 l
  by_cases h : R l
  · rw [gg_R h, dd_R h, Dn_eq (dd_ge2 l)]; omega
  · rw [gg_nR h, dd_nR h]; omega

lemma mm_succ (i : ℕ) : mm (i + 1) = (3 ^ dd i * mm i + 2 ^ gg i - 1) / 2 ^ (dd (i + 1) + gg i) := by
  by_cases h : R i
  · rw [mm_R h, gg_R h, dd_R h]
  · rw [mm_nR h, gg_nR h, dd_nR h]; ring

lemma pow_ineq (D : ℕ) (hD : 2 ≤ D) : 9 * 2 ^ D ≤ 4 * 3 ^ D := by
  induction D, hD using Nat.le_induction with
  | base => norm_num
  | succ n _ ih => rw [pow_succ, pow_succ]; omega

lemma mm_growth {i : ℕ} (h : ¬ R i) (hm : 0 ≤ mm i) : 9 / 8 * mm i ≤ mm (i + 1) := by
  rw [mm_nR h, le_div_iff₀ (by positivity)]
  have := pow_ineq (dd i) (dd_ge2 i)
  have h' : (9 : ℚ) * 2 ^ dd i ≤ 4 * 3 ^ dd i := by exact_mod_cast this
  rw [pow_succ]
  nlinarith

lemma mm_ge1 : ∀ i, 1 ≤ mm i ∧ IsDyadic (mm i) := by
  intro i
  induction i with
  | zero => exact ⟨by show (1 : ℚ) ≤ (st 0).2.1; simp [st], ⟨1, 0, by show (st 0).2.1 = _; simp [st]⟩⟩
  | succ i ih =>
    refine ⟨?_, by rw [mm_succ]; exact dyadic_step ih.2 _ _ _⟩
    by_cases h : R i
    · rw [mm_R h, le_div_iff₀ (by positivity), one_mul]
      exact h.2
    · have := mm_growth h (by linarith [ih.1])
      linarith [ih.1]

lemma hrec_c (i : ℕ) :
    (2 : ℚ) ^ (dd (i + 1) + gg i) * mm (i + 1) = 3 ^ dd i * mm i + 2 ^ gg i - 1 := by
  rw [mm_succ, mul_div_cancel₀ _ (by positivity)]

lemma fl_vE (i : ℕ) (h : fl i = true) : valE mm i = 0 := by
  cases i with
  | zero => show padicValRat 3 (st 0).2.1 = 0; simp [st]
  | succ j =>
    by_cases hR : R j
    · rw [fl_R hR] at h; exact absurd h (by simp)
    · have hB : valB gg j = 0 := by
        unfold valB; rw [gg_nR hR]; norm_num
      have hA : 2 ≤ valA dd mm j := by
        unfold valA
        have := v_dyadic (mm_ge1 j).2 (by linarith [(mm_ge1 j).1])
        have := dd_ge2 j
        unfold valE; omega
      rw [cond_ne mm_ge1 gg_ge1 hrec_c j (by omega), hB]
      omega

lemma isReset_of_R {i : ℕ} (h : R i) : IsReset dd gg mm i := by
  refine ⟨fl_vE i h.1, by rw [gg_R h]; rfl, ?_⟩
  obtain ⟨h1, h2, h3⟩ := sum_facts mm_ge1 gg_ge1 hrec_c i
  have hmin := padicValRat.min_le_padicValRat_add (p := 3) h3
  rw [← vE_succ mm_ge1 gg_ge1 hrec_c, ← vA mm_ge1] at hmin
  have hA : valA dd mm i = dd i := by unfold valA; rw [fl_vE i h.1, add_zero]
  have hB : (dd i : ℤ) ≤ padicValRat 3 (2 ^ gg i - 1) := by
    obtain ⟨n, hn⟩ : ∃ n, dd i = n + 1 := ⟨dd i - 1, by have := dd_ge2 i; omega⟩
    rw [gg_R h, Gf, hn, show n + 1 - 1 = n by omega]
    exact valB_ge n
  rw [hA] at hmin
  have : (dd i : ℤ) ≤ min (dd i : ℤ) (padicValRat 3 (2 ^ gg i - 1)) := le_min le_rfl hB
  exact this.trans hmin

lemma R_of_isReset {i : ℕ} (h : IsReset dd gg mm i) : R i := by
  by_contra hR
  have h2 := h.2.1
  rw [gg_nR hR] at h2
  have : 0 < 3 ^ (dd i - 1) := by positivity
  omega

lemma R_inf (N : ℕ) : ∃ i, N < i ∧ R i := by
  by_contra hc
  push Not at hc
  have key : ∀ n, dd (N + 1 + n) = dd (N + 1) ∧ (9 / 8 : ℚ) ^ n ≤ mm (N + 1 + n) ∧
      fl (N + 1 + n + 1) = true := by
    intro n
    induction n with
    | zero =>
      have hR := hc (N + 1) (by omega)
      exact ⟨rfl, by simpa using (mm_ge1 _).1, fl_nR hR⟩
    | succ n ih =>
      obtain ⟨a, b, c⟩ := ih
      have hR := hc (N + 1 + n) (by omega)
      have hR' := hc (N + 1 + n + 1) (by omega)
      refine ⟨?_, ?_, ?_⟩
      · rw [← add_assoc, dd_nR hR, a]
      · rw [← add_assoc]
        have := mm_growth hR (by linarith [(mm_ge1 (N + 1 + n)).1])
        rw [pow_succ]
        nlinarith
      · rw [← add_assoc]; exact fl_nR hR'
  obtain ⟨n, hn⟩ := pow_unbounded_of_one_lt
    ((2 : ℚ) ^ (Dn (dd (N + 1)) + Gf (dd (N + 1)))) (by norm_num : (1 : ℚ) < 9 / 8)
  have hR : R (N + 1 + (n + 1)) := by
    refine ⟨by rw [← add_assoc]; exact (key n).2.2, ?_⟩
    obtain ⟨a, b, _⟩ := key (n + 1)
    unfold big
    rw [a]
    have h3 : (1 : ℚ) ≤ 3 ^ dd (N + 1) := one_le_pow₀ (by norm_num)
    have h2 : (1 : ℚ) ≤ 2 ^ Gf (dd (N + 1)) := one_le_pow₀ (by norm_num)
    have hp : (9 / 8 : ℚ) ^ n ≤ (9 / 8) ^ (n + 1) := pow_le_pow_right₀ (by norm_num) (by omega)
    have hm0 : (0 : ℚ) ≤ mm (N + 1 + (n + 1)) := by linarith [(mm_ge1 (N + 1 + (n + 1))).1]
    nlinarith
  exact hc _ (by omega) hR

lemma dd_mono : Monotone dd :=
  monotone_nat_of_le_succ (fun i => by
    by_cases h : R i
    · rw [dd_R h]; exact (Dn_gt _).le
    · rw [dd_nR h])

lemma dd_tendsto : Tendsto dd atTop atTop := by
  refine tendsto_atTop_atTop_of_monotone dd_mono (fun B => ?_)
  induction B with
  | zero => exact ⟨0, Nat.zero_le _⟩
  | succ B ih =>
    obtain ⟨i, hi⟩ := ih
    obtain ⟨j, hj, hR⟩ := R_inf i
    refine ⟨j + 1, ?_⟩
    rw [dd_R hR]
    have := dd_mono hj.le
    have := Dn_gt (dd j)
    omega

lemma dd0 : dd 0 = 2 := rfl
lemma mm0 : mm 0 = 1 := rfl

lemma nR0 : ¬ R 0 := by
  intro h
  have := h.2
  rw [dd0, mm0] at this
  norm_num [big, Dn, Gf] at this

lemma dd1 : dd 1 = 2 := by rw [dd_nR nR0, dd0]
lemma mm1 : mm 1 = 5 / 4 := by rw [mm_nR nR0, dd0, mm0]; norm_num

theorem claim : statement := by
  have hd1 : ∀ i, 1 ≤ dd i := fun i => by have := dd_ge2 i; omega
  refine ⟨dd, gg, mm, dd_ge2, gg_ge1, mm_ge1, dd_tendsto, hrec_c,
    state_pos hd1 gg_ge1 (fun i => (mm_ge1 i).1) hrec_c,
    ph1 hd1 gg_ge1 hF_c dd_tendsto,
    fun i => v_dyadic (mm_ge1 i).2 (by linarith [(mm_ge1 i).1]),
    cond_ne mm_ge1 gg_ge1 hrec_c, cond_eq mm_ge1 gg_ge1 hrec_c, ?_, ?_, mm0, dd0, mm1, dd1, ?_⟩
  · refine Set.infinite_of_forall_exists_gt (fun a => ?_)
    obtain ⟨i, hi, hR⟩ := R_inf a
    exact ⟨i, isReset_of_R hR, hi⟩
  · intro i hI
    have hR := R_of_isReset hI
    have h2 : 2 * gg i < 3 * dd (i + 1) := by
      rw [gg_R hR, dd_R hR, Dn_eq (dd_ge2 i)]; have := dd_ge2 i; omega
    exact ⟨score_reset hd1 gg_ge1 hG_c i h2, h2⟩
  · intro h
    obtain ⟨n, _, hn⟩ := h 1
    rw [mm1] at hn
    have h4 : (4 : ℚ) * n = 5 := by rw [← hn]; norm_num
    have h4' : (4 : ℤ) * n = 5 := by exact_mod_cast h4
    omega

end Collatz.L826
