/-
Collatz/ModelsComputation/L5348_ClosedEndpointSupport/Proof.lean -- proof of claim L5348.

Wiki claim: wiki/theory/models_computation/weak_proper_interpretations/L5348_closed_endpoint_support
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof, whose construction this module follows, with
its probabilistic and graph-period steps replaced by counting and by
eventually periodic reachable sets).

Proof route:

* Binary words: `bw k v` is the `k`-letter word of `v`; tails split along
  `2^b x + y` (`binTail_two_pow_mul_add`, `binTail_of_mem`) and `bval`
  reads a word back.
* Additive fairness `AF H w τ` (every interval and block count within `τ`
  of its mean) is additive under concatenation up to `H` straddling
  windows (`AF_append`), holds with `τ = |w|` (`AF_length`), and with
  `τ` a small multiple of `|w|` gives `IsFair` (`AF.isFair`). Prefix
  counts at a grid control all intervals (`AF_of_prefix`,
  `prefix_of_grid`).
* Most words are fair: indicator sums over all words of length `m`
  (`card_fix`, `sum_ind`, `sum_ind_mul_far`) give the second moment
  (`second_moment`); Chebyshev (`cheb`, `card_dev_le`) and a union over
  the grid give `random_fair`.
* Digits of `r / 3^t`: `2` has order `2 * 3^(t-1)` modulo `3^t` by
  lifting the exponent (`three_pow_dvd_two_pow_per`, `per_dvd_of_dvd`),
  so a period of `r 2^k mod 3^t` visits every unit once
  (`image_period`); counting units in a dyadic interval (`cJ_bound`)
  gives the block frequencies of the digit word `Dw t r n` within
  `3/3^t` (`Dw_AF`) and an occurrence of any short block in every
  period (`Dw_occ`).
* Automata (section 1 of the prose): the reachable sets `reach A n p`
  are eventually periodic in `n` (`reach_periodic`); a state reached
  from the start returns to itself after any word (`exists_recurrent`);
  from it the reachable sets depend only on total length
  (`reach_homog`); a word `u` of minimal rank on these sets gives the
  equality (E) (`min_rank`). This replaces the bottom component, its
  cyclic classes and the Markov-chain lower bound: a fixed-length
  steering suffix reaches every state of `S` (`steer`), and a word of
  the right length class lands in `S` (`land_in_image`).
* Phases (section 3, condition (P)): rotation by `log_2(3/2) / N0`
  (`logb_two_three_irrational`, `exists_fract_mem`) gives arbitrarily
  large `d = K + t` with `3^d` of binary length `F + 1`, mantissa at
  most `(B+2)/(B+1)`, and `F - d ≡ 1 (mod N0)` (`exists_good_d`).
* The segment (section 2): `x = 2^t c - 1`, `c = Q0 2^(K+1) + ρ 2^(K+1) / 3^t`
  with `ρ 2^(K+1) ≡ 1 (mod 3^t)`, and `y = 3^K (3^t Q0 + ρ) - 1`
  (`joined_of`). With `Q0 = 2^R (2^m' B + z) + g` both tails start with
  the fixed word `π` entering the recurrent state, and both end in the
  fixed word `f = f1 u f2` of formula (F), whose middle contains the
  minimal-rank word `u` (`binTail_x`, `binTail_y`, `exists_g`).
* Counting (section 4, `witness`): the steering choices of `z` number
  `2^(m'-k)`; the unfair `z` for the middle of `x`, the middle bits of
  `y` (a bijection of `z`) and the high bits of `y` (fibers of size at
  most `2^c1 + 1`, `fiber_card`) number at most `5/8` of that, so some
  steered `z` makes both tails fair. The lengths give
  `L(y) ≥ (q0 - ε) L(x)` (`length_ratio`).
* `claim`: choose the automaton data, `t` with `3^t` large, the suffix
  `f = f1 u f2` and `S = f2`-image of the minimal-rank image; `witness`
  supplies the endpoints for every state of `S` and every bound.
-/
import Collatz.ModelsComputation.L5348_ClosedEndpointSupport.Statement

namespace Collatz.L5348

/-! ## Binary words of numbers -/

/-- The `k`-letter binary word of `v`: its bits `k-1, …, 0`, most
significant first. -/
def bw (k v : ℕ) : List Bool :=
  List.ofFn fun i : Fin k => v.testBit (k - 1 - i)

@[simp] lemma length_bw (k v : ℕ) : (bw k v).length = k := by
  simp [bw]

lemma getElem_bw (k v i : ℕ) (hi : i < (bw k v).length) :
    (bw k v)[i] = v.testBit (k - 1 - i) := by
  simp [bw]

/-- Concatenation: the high bits `x` then the `b` low bits `y`. -/
lemma bw_append (a b x y : ℕ) (hy : y < 2 ^ b) :
    bw (a + b) (2 ^ b * x + y) = bw a x ++ bw b y := by
  apply List.ext_getElem
  · simp
  · intro i h1 h2
    simp only [length_bw] at h1
    rw [getElem_bw, List.getElem_append, Nat.testBit_two_pow_mul_add _ hy]
    simp only [length_bw]
    split_ifs with h3 h4 h4
    · omega
    · rw [getElem_bw]
      congr 1
      omega
    · rw [getElem_bw]
      congr 1
      omega
    · omega

lemma bw_split (a b v : ℕ) : bw (a + b) v = bw a (v / 2 ^ b) ++ bw b (v % 2 ^ b) := by
  conv_lhs => rw [← Nat.div_add_mod v (2 ^ b)]
  exact bw_append a b _ _ (Nat.mod_lt _ (by positivity))

lemma bw_mod (k v : ℕ) : bw k (v % 2 ^ k) = bw k v := by
  apply List.ext_getElem
  · simp
  · intro i h1 h2
    simp only [length_bw] at h1
    rw [getElem_bw, getElem_bw, Nat.testBit_mod_two_pow]
    simp only [Bool.and_eq_right_iff_imp, decide_eq_true_eq]
    intro _
    omega

lemma testBit_of_bw_eq {k v v' : ℕ} (h : bw k v = bw k v') {i : ℕ} (hi : i < k) :
    v.testBit i = v'.testBit i := by
  have h1 : (bw k v)[k - 1 - i]'(by simp; omega) = (bw k v')[k - 1 - i]'(by simp; omega) := by
    simp only [h]
  rw [getElem_bw, getElem_bw] at h1
  have e : k - 1 - (k - 1 - i) = i := by omega
  rwa [e] at h1

lemma bw_inj {k v v' : ℕ} (hv : v < 2 ^ k) (hv' : v' < 2 ^ k) (h : bw k v = bw k v') :
    v = v' := by
  apply Nat.eq_of_testBit_eq
  intro i
  by_cases hi : i < k
  · exact testBit_of_bw_eq h hi
  · have hk : 2 ^ k ≤ 2 ^ i := Nat.pow_le_pow_right (by norm_num) (by omega)
    rw [Nat.testBit_lt_two_pow (by omega), Nat.testBit_lt_two_pow (by omega)]

lemma bw_two_pow_sub_one (t : ℕ) : bw t (2 ^ t - 1) = List.replicate t true := by
  apply List.ext_getElem
  · simp
  · intro i h1 h2
    simp only [length_bw] at h1
    rw [getElem_bw, Nat.testBit_two_pow_sub_one, List.getElem_replicate]
    simp only [decide_eq_true_eq]
    omega

lemma bw_one_zero : bw 1 0 = [false] := by
  decide

lemma binTail_eq_bw (n : ℕ) : binTail n = bw (Nat.log 2 n) n := rfl

@[simp] lemma length_binTail (n : ℕ) : (binTail n).length = Nat.log 2 n := by
  simp [binTail]

lemma log_two_pow_mul_add {b x y : ℕ} (hx : 1 ≤ x) (hy : y < 2 ^ b) :
    Nat.log 2 (2 ^ b * x + y) = Nat.log 2 x + b := by
  have h1 : 2 ^ Nat.log 2 x ≤ x := Nat.pow_log_le_self 2 (by omega)
  have h2 : x < 2 ^ (Nat.log 2 x + 1) := Nat.lt_pow_succ_log_self (by norm_num) x
  apply Nat.log_eq_of_pow_le_of_lt_pow
  · calc 2 ^ (Nat.log 2 x + b) = 2 ^ b * 2 ^ Nat.log 2 x := by rw [pow_add, mul_comm]
      _ ≤ 2 ^ b * x := Nat.mul_le_mul_left _ h1
      _ ≤ 2 ^ b * x + y := Nat.le_add_right _ _
  · have h3 : x + 1 ≤ 2 ^ (Nat.log 2 x + 1) := h2
    calc 2 ^ b * x + y < 2 ^ b * x + 2 ^ b := by omega
      _ = 2 ^ b * (x + 1) := by ring
      _ ≤ 2 ^ b * 2 ^ (Nat.log 2 x + 1) := Nat.mul_le_mul_left _ h3
      _ = 2 ^ (Nat.log 2 x + b + 1) := by rw [← pow_add]; ring_nf

lemma binTail_two_pow_mul_add {b x y : ℕ} (hx : 1 ≤ x) (hy : y < 2 ^ b) :
    binTail (2 ^ b * x + y) = binTail x ++ bw b y := by
  rw [binTail_eq_bw, log_two_pow_mul_add hx hy, bw_append _ _ _ _ hy, binTail_eq_bw]

lemma binTail_of_mem {B E y : ℕ} (hB : 1 ≤ B) (h1 : B * 2 ^ E ≤ y) (h2 : y < (B + 1) * 2 ^ E) :
    binTail y = binTail B ++ bw E (y % 2 ^ E) := by
  have hq : y / 2 ^ E = B := Nat.div_eq_of_lt_le h1 h2
  have hy : y = 2 ^ E * B + y % 2 ^ E := by
    conv_lhs => rw [← Nat.div_add_mod y (2 ^ E), hq]
  rw [hy, binTail_two_pow_mul_add hB (Nat.mod_lt _ (by positivity)), ← hy]

/-- The value of a word read in binary, most significant first. -/
def bval : List Bool → ℕ
  | [] => 0
  | b :: w => 2 ^ w.length * (if b then 1 else 0) + bval w

lemma bval_lt (w : List Bool) : bval w < 2 ^ w.length := by
  induction w with
  | nil => simp [bval]
  | cons b w ih =>
    simp only [bval, List.length_cons, pow_succ]
    split_ifs <;> omega

lemma bw_bval (w : List Bool) : bw w.length (bval w) = w := by
  induction w with
  | nil => rfl
  | cons b w ih =>
    simp only [bval, List.length_cons]
    rw [add_comm w.length 1, bw_append 1 w.length _ _ (bval_lt w), ih]
    cases b <;> rfl

lemma exists_bw (w : List Bool) : ∃ v < 2 ^ w.length, bw w.length v = w :=
  ⟨bval w, bval_lt w, bw_bval w⟩

/-- The number `1w` whose tail is `w`. -/
def lead (w : List Bool) : ℕ :=
  2 ^ w.length + bval w

lemma binTail_lead (w : List Bool) : binTail (lead w) = w := by
  have h := binTail_two_pow_mul_add (b := w.length) (x := 1) (le_refl 1) (bval_lt w)
  rw [mul_one] at h
  rw [lead, h, bw_bval]
  rfl

lemma one_le_lead (w : List Bool) : 1 ≤ lead w := by
  unfold lead
  have := Nat.one_le_two_pow (n := w.length)
  omega

lemma lead_lt (w : List Bool) : lead w < 2 ^ (w.length + 1) := by
  unfold lead
  have := bval_lt w
  rw [pow_succ]
  omega

/-! ## Block counts and additive fairness -/

/-- `2^(-h)`. -/
noncomputable def ph (h : ℕ) : ℝ :=
  ((2 : ℝ) ^ h)⁻¹

lemma ph_pos (h : ℕ) : 0 < ph h := by
  unfold ph; positivity

lemma ph_le_one (h : ℕ) : ph h ≤ 1 := by
  unfold ph
  exact inv_le_one_of_one_le₀ (one_le_pow₀ (by norm_num))

lemma ph_anti {h H : ℕ} (hh : h ≤ H) : ph H ≤ ph h := by
  unfold ph
  exact inv_anti₀ (by positivity) (pow_le_pow_right₀ (by norm_num) hh)

lemma blockCount_le (w β : List Bool) (i j : ℕ) : blockCount w i j β ≤ j - i :=
  (Finset.card_filter_le _ _).trans (Nat.card_Ico i j).le

/-- Splitting an interval at `m` loses at most `|β|` straddling windows. -/
lemma blockCount_split (w β : List Bool) {i m j : ℕ} (him : i ≤ m) (hmj : m ≤ j) :
    blockCount w i m β + blockCount w m j β ≤ blockCount w i j β ∧
    blockCount w i j β ≤ blockCount w i m β + blockCount w m j β + β.length := by
  unfold blockCount
  rw [← Finset.Ico_union_Ico_eq_Ico him hmj, Finset.filter_union,
    Finset.card_union_of_disjoint
      (Finset.disjoint_filter_filter (Finset.Ico_disjoint_Ico_consecutive i m j))]
  constructor
  · apply Nat.add_le_add_right
    apply Finset.card_le_card
    intro k hk
    simp only [Finset.mem_filter, Finset.mem_Ico] at hk ⊢
    exact ⟨hk.1, by omega, hk.2.2⟩
  · have hsub : ((Finset.Ico i m).filter fun k =>
          k + β.length ≤ j ∧ (w.drop k).take β.length = β) ⊆
        ((Finset.Ico i m).filter fun k =>
          k + β.length ≤ m ∧ (w.drop k).take β.length = β) ∪
          Finset.Ico (m + 1 - β.length) m := by
      intro k hk
      simp only [Finset.mem_filter, Finset.mem_Ico, Finset.mem_union] at hk ⊢
      by_cases hkm : k + β.length ≤ m
      · exact Or.inl ⟨hk.1, hkm, hk.2.2⟩
      · exact Or.inr ⟨by omega, hk.1.2⟩
    have h1 := Finset.card_le_card hsub
    have h2 := Finset.card_union_le ((Finset.Ico i m).filter fun k =>
          k + β.length ≤ m ∧ (w.drop k).take β.length = β) (Finset.Ico (m + 1 - β.length) m)
    have h3 : (Finset.Ico (m + 1 - β.length) m).card ≤ β.length := by
      rw [Nat.card_Ico]; omega
    omega

lemma blockCount_append_left (w1 w2 β : List Bool) {i j : ℕ} (hj : j ≤ w1.length) :
    blockCount (w1 ++ w2) i j β = blockCount w1 i j β := by
  unfold blockCount
  congr 1
  apply Finset.filter_congr
  intro k _
  constructor
  · rintro ⟨h1, h2⟩
    refine ⟨h1, ?_⟩
    rwa [List.drop_append_of_le_length (by omega),
      List.take_append_of_le_length (by simp; omega)] at h2
  · rintro ⟨h1, h2⟩
    refine ⟨h1, ?_⟩
    rwa [List.drop_append_of_le_length (by omega),
      List.take_append_of_le_length (by simp; omega)]

lemma blockCount_append_right (w1 w2 β : List Bool) {i j : ℕ} (hi : w1.length ≤ i) :
    blockCount (w1 ++ w2) i j β = blockCount w2 (i - w1.length) (j - w1.length) β := by
  unfold blockCount
  apply Finset.card_nbij' (fun k => k - w1.length) (fun k => k + w1.length)
  · intro k hk
    simp only [Finset.coe_filter, Finset.mem_Ico, Set.mem_ofPred_eq] at hk ⊢
    obtain ⟨⟨h1, h2⟩, h3, h4⟩ := hk
    refine ⟨⟨by omega, by omega⟩, by omega, ?_⟩
    rw [List.drop_append, List.drop_eq_nil_of_le (by omega), List.nil_append] at h4
    exact h4
  · intro k hk
    simp only [Finset.coe_filter, Finset.mem_Ico, Set.mem_ofPred_eq] at hk ⊢
    obtain ⟨⟨h1, h2⟩, h3, h4⟩ := hk
    refine ⟨⟨by omega, by omega⟩, by omega, ?_⟩
    rw [List.drop_append, List.drop_eq_nil_of_le (by omega), List.nil_append,
      Nat.add_sub_cancel]
    exact h4
  · intro k hk
    simp only [Finset.coe_filter, Finset.mem_Ico, Set.mem_ofPred_eq] at hk
    dsimp only
    omega
  · intro k _
    simp

/-- Additive fairness: every interval and block of length `1 ≤ h ≤ H`
has block count within `τ` of `(j - i) 2^(-h)`. -/
def AF (H : ℕ) (w : List Bool) (τ : ℝ) : Prop :=
  ∀ i j : ℕ, i ≤ j → j ≤ w.length → ∀ β : List Bool, 1 ≤ β.length → β.length ≤ H →
    |(blockCount w i j β : ℝ) - ((j - i : ℕ) : ℝ) * ph β.length| ≤ τ

lemma AF.mono {H : ℕ} {w : List Bool} {τ τ' : ℝ} (h : AF H w τ) (hτ : τ ≤ τ') : AF H w τ' :=
  fun i j hij hj β h1 h2 => (h i j hij hj β h1 h2).trans hτ

lemma AF.nonneg {H : ℕ} {w : List Bool} {τ : ℝ} (h : AF H w τ) (hH : 1 ≤ H) : 0 ≤ τ := by
  have := h 0 0 le_rfl (Nat.zero_le _) [false] (by simp) (by simpa using hH)
  exact (abs_nonneg _).trans this

lemma AF_length (H : ℕ) (w : List Bool) : AF H w w.length := by
  intro i j hij hj β _ _
  have hb := blockCount_le w β i j
  have hp0 := (ph_pos β.length).le
  have hp1 := ph_le_one β.length
  have hji : ((j - i : ℕ) : ℝ) ≤ w.length := by exact_mod_cast (by omega : j - i ≤ w.length)
  have hb' : (blockCount w i j β : ℝ) ≤ ((j - i : ℕ) : ℝ) := by exact_mod_cast hb
  have hc0 : (0 : ℝ) ≤ blockCount w i j β := Nat.cast_nonneg _
  have hj0 : (0 : ℝ) ≤ ((j - i : ℕ) : ℝ) := Nat.cast_nonneg _
  rw [abs_le]
  constructor <;> nlinarith

lemma AF_append {H : ℕ} (hH : 1 ≤ H) {w1 w2 : List Bool} {τ1 τ2 : ℝ}
    (h1 : AF H w1 τ1) (h2 : AF H w2 τ2) : AF H (w1 ++ w2) (τ1 + τ2 + H) := by
  have n1 := h1.nonneg hH
  have n2 := h2.nonneg hH
  intro i j hij hj β hb1 hb2
  have hHr : (β.length : ℝ) ≤ H := by exact_mod_cast hb2
  rw [List.length_append] at hj
  set L := w1.length with hL
  by_cases hjL : j ≤ L
  · rw [blockCount_append_left _ _ _ hjL]
    have := h1 i j hij hjL β hb1 hb2
    linarith
  by_cases hiL : L ≤ i
  · rw [blockCount_append_right _ _ _ hiL]
    have := h2 (i - L) (j - L) (by omega) (by omega) β hb1 hb2
    have e : j - L - (i - L) = j - i := by omega
    rw [e] at this
    linarith
  · have hs := blockCount_split (w1 ++ w2) β (i := i) (m := L) (j := j) (by omega) (by omega)
    rw [blockCount_append_left _ _ _ le_rfl, blockCount_append_right _ _ _ le_rfl,
      Nat.sub_self] at hs
    have a1 := h1 i L (by omega) le_rfl β hb1 hb2
    have a2 := h2 0 (j - L) (by omega) (by omega) β hb1 hb2
    have e1 : ((j - i : ℕ) : ℝ) = ((L - i : ℕ) : ℝ) + ((j - L - 0 : ℕ) : ℝ) := by
      rw [← Nat.cast_add]; congr 1; omega
    have c1 : ((blockCount w1 i L β + blockCount w2 0 (j - L) β : ℕ) : ℝ) ≤
        blockCount (w1 ++ w2) i j β := by exact_mod_cast hs.1
    have c2 : (blockCount (w1 ++ w2) i j β : ℝ) ≤
        ((blockCount w1 i L β + blockCount w2 0 (j - L) β + β.length : ℕ) : ℝ) := by
      exact_mod_cast hs.2
    push_cast at c1 c2
    rw [e1, abs_le]
    rw [abs_le] at a1 a2
    have hp := ph_pos β.length
    constructor <;> nlinarith

/-- From additive fairness to the statement's relative fairness. -/
lemma AF.isFair {H : ℕ} (hH : 1 ≤ H) {δ η : ℝ} (hδ : 0 < δ) {w : List Bool}
    {τ : ℝ} (h : AF H w τ) (hτ : τ + H + δ * ph H * H ≤ δ * ph H * (η * w.length)) :
    IsFair H δ η w := by
  intro i j hij hj hlen β hb1 hb2
  have n0 := h.nonneg hH
  have hpH := ph_pos H
  have hpb := ph_anti hb2
  have hHr : (β.length : ℝ) ≤ H := by exact_mod_cast hb2
  have hb1r : (1 : ℝ) ≤ β.length := by exact_mod_cast hb1
  -- the interval is long: `η |w| > H`
  have hlong : (H : ℝ) < η * w.length := by
    have : δ * ph H * H < δ * ph H * (η * w.length) := by nlinarith
    have hdp : 0 < δ * ph H := by positivity
    exact lt_of_mul_lt_mul_left this hdp.le
  have hji : (H : ℝ) < ((j - i : ℕ) : ℝ) := lt_of_lt_of_le hlong hlen
  have hjiN : H < j - i := by exact_mod_cast hji
  have hwin : windowCount i j β.length = (j - i) + 1 - β.length := by
    unfold windowCount; omega
  have hwinR : (windowCount i j β.length : ℝ) = ((j - i : ℕ) : ℝ) + 1 - β.length := by
    rw [hwin, Nat.cast_sub (by omega)]; push_cast; ring
  have hwpos : (0 : ℝ) < windowCount i j β.length := by rw [hwinR]; linarith
  have key := h i j hij hj β hb1 hb2
  rw [div_sub' hwpos.ne', abs_div, abs_of_pos hwpos, div_le_iff₀ hwpos]
  have e : (blockCount w i j β : ℝ) - windowCount i j β.length * ph β.length =
      ((blockCount w i j β : ℝ) - ((j - i : ℕ) : ℝ) * ph β.length) +
        (β.length - 1) * ph β.length := by
    rw [hwinR]; ring
  have hpl1 := ph_le_one β.length
  calc |(blockCount w i j β : ℝ) - windowCount i j β.length * ph β.length|
      ≤ τ + H := by
        rw [e]
        refine (abs_add_le _ _).trans ?_
        have : |((β.length : ℝ) - 1) * ph β.length| ≤ H := by
          rw [abs_of_nonneg (by have := ph_pos β.length; nlinarith)]
          nlinarith [ph_pos β.length]
        linarith
    _ ≤ δ * ph H * (η * w.length) - δ * ph H * H := by linarith
    _ ≤ δ * ph β.length * windowCount i j β.length := by
        rw [hwinR]
        have hl : η * w.length ≤ ((j - i : ℕ) : ℝ) := hlen
        have : δ * ph H * (η * w.length - H) ≤ δ * ph β.length * (((j - i : ℕ) : ℝ) + 1 - β.length) := by
          apply mul_le_mul (mul_le_mul_of_nonneg_left hpb hδ.le) (by linarith) (by linarith)
            (mul_pos hδ (ph_pos _)).le
        linarith
  -- (the goal shape after `div_le_iff₀`)

/-! ## Prefix counts and grids -/

lemma AF_of_prefix {H : ℕ} {w : List Bool} {τ : ℝ}
    (h : ∀ j ≤ w.length, ∀ β : List Bool, 1 ≤ β.length → β.length ≤ H →
      |(blockCount w 0 j β : ℝ) - (j : ℝ) * ph β.length| ≤ τ) :
    AF H w (2 * τ + H) := by
  intro i j hij hj β hb1 hb2
  have hs := blockCount_split w β (i := 0) (m := i) (j := j) (Nat.zero_le _) hij
  have a1 := h i (by omega) β hb1 hb2
  have a2 := h j hj β hb1 hb2
  have hHr : (β.length : ℝ) ≤ H := by exact_mod_cast hb2
  have c1 : ((blockCount w 0 i β + blockCount w i j β : ℕ) : ℝ) ≤ blockCount w 0 j β := by
    exact_mod_cast hs.1
  have c2 : (blockCount w 0 j β : ℝ) ≤ ((blockCount w 0 i β + blockCount w i j β + β.length : ℕ) : ℝ) := by
    exact_mod_cast hs.2
  push_cast at c1 c2
  have e : ((j - i : ℕ) : ℝ) = (j : ℝ) - i := by rw [Nat.cast_sub hij]
  rw [e, abs_le]
  rw [abs_le] at a1 a2
  constructor <;> nlinarith

lemma prefix_of_grid {H : ℕ} {w : List Bool} {s : ℕ} (hs : 1 ≤ s) {τ : ℝ}
    (h : ∀ k, s * k ≤ w.length → ∀ β : List Bool, 1 ≤ β.length → β.length ≤ H →
      |(blockCount w 0 (s * k) β : ℝ) - ((s * k : ℕ) : ℝ) * ph β.length| ≤ τ) :
    ∀ j ≤ w.length, ∀ β : List Bool, 1 ≤ β.length → β.length ≤ H →
      |(blockCount w 0 j β : ℝ) - (j : ℝ) * ph β.length| ≤ τ + 2 * s + H := by
  intro j hj β hb1 hb2
  set g := s * (j / s) with hg
  have hgj : g ≤ j := Nat.mul_div_le j s
  have hjg : j < g + s := by
    have := Nat.lt_mul_div_succ j (show 0 < s by omega)
    rw [hg]; nlinarith
  have a := h (j / s) (by omega) β hb1 hb2
  rw [← hg] at a
  have hsp := blockCount_split w β (i := 0) (m := g) (j := j) (Nat.zero_le _) hgj
  have hb := blockCount_le w β g j
  have hHr : (β.length : ℝ) ≤ H := by exact_mod_cast hb2
  have c1 : (blockCount w 0 g β : ℝ) ≤ blockCount w 0 j β := by exact_mod_cast (by omega)
  have c2 : (blockCount w 0 j β : ℝ) ≤ blockCount w 0 g β + (j - g : ℕ) + β.length := by
    exact_mod_cast (by omega)
  have hjg' : ((j - g : ℕ) : ℝ) ≤ s := by exact_mod_cast (by omega)
  have hjr : (j : ℝ) = g + ((j - g : ℕ) : ℝ) := by
    rw [← Nat.cast_add]; congr 1; omega
  have hp0 := ph_pos β.length
  have hp1 := ph_le_one β.length
  have hjg0 : (0 : ℝ) ≤ ((j - g : ℕ) : ℝ) := Nat.cast_nonneg _
  rw [hjr, abs_le]
  rw [abs_le] at a
  constructor <;> nlinarith

/-! ## Most words are fair (second moment and a grid) -/

/-- Functions `Fin m → Bool` agreeing with `c` on `T` number `2^(m - |T|)`. -/
lemma card_fix {m : ℕ} (T : Finset (Fin m)) (c : Fin m → Bool) :
    (Finset.univ.filter fun w : Fin m → Bool => ∀ i ∈ T, w i = c i).card = 2 ^ (m - T.card) := by
  rw [← Fintype.card_subtype]
  let e : {w : Fin m → Bool // ∀ i ∈ T, w i = c i} ≃ ({i : Fin m // i ∉ T} → Bool) :=
    { toFun := fun w i => w.1 i.1
      invFun := fun g => ⟨fun i => if h : i ∈ T then c i else g ⟨i, h⟩, fun i hi => by simp [hi]⟩
      left_inv := fun w => by
        apply Subtype.ext
        funext i
        by_cases hi : i ∈ T
        · simp [hi, w.2 i hi]
        · simp [hi]
      right_inv := fun g => by
        funext ⟨i, hi⟩
        simp [hi] }
  rw [Fintype.card_congr e, Fintype.card_fun, Fintype.card_bool, Fintype.card_subtype_compl,
    Fintype.card_coe, Fintype.card_fin]

/-- The positions `k, …, k+h-1` of a word of length `m`. -/
def win (m k h : ℕ) : Finset (Fin m) :=
  Finset.univ.filter fun i => k ≤ i.val ∧ i.val < k + h

/-- The letters of `β` placed at positions `k, k+1, …`. -/
def pat (m k : ℕ) (β : List Bool) : Fin m → Bool :=
  fun i => β.getD (i.val - k) false

lemma card_win {m k h : ℕ} (hk : k + h ≤ m) : (win m k h).card = h := by
  have : (win m k h).map Fin.valEmbedding = Finset.Ico k (k + h) := by
    ext x
    simp only [win, Finset.mem_map, Finset.mem_filter, Finset.mem_univ, true_and,
      Fin.valEmbedding_apply, Finset.mem_Ico]
    constructor
    · rintro ⟨i, hi, rfl⟩; exact hi
    · intro hx; exact ⟨⟨x, by omega⟩, hx, rfl⟩
  rw [← Finset.card_map, this, Nat.card_Ico]
  omega

lemma window_iff {m k : ℕ} (w : Fin m → Bool) (β : List Bool) (hk : k + β.length ≤ m) :
    ((List.ofFn w).drop k).take β.length = β ↔ ∀ i ∈ win m k β.length, w i = pat m k β i := by
  rw [List.ext_getElem_iff]
  simp only [List.length_take, List.length_drop, List.length_ofFn, List.getElem_take,
    List.getElem_drop, List.getElem_ofFn, win, pat, Finset.mem_filter, Finset.mem_univ, true_and]
  constructor
  · rintro ⟨_, h2⟩ i ⟨hi1, hi2⟩
    have := h2 (i.val - k) (by omega) (by omega)
    have e : k + (i.val - k) = i.val := by omega
    simp only [e] at this
    rw [this, List.getD_eq_getElem _ _ (by omega)]
  · intro h
    refine ⟨by omega, fun n h1 h2 => ?_⟩
    have := h ⟨k + n, by omega⟩ ⟨by simp, by simp; omega⟩
    simp only [Nat.add_sub_cancel_left] at this
    rw [this, List.getD_eq_getElem _ _ h2]

/-- The indicator of a match of `β` at position `k`. -/
noncomputable def ind {m : ℕ} (β : List Bool) (k : ℕ) (w : Fin m → Bool) : ℝ :=
  if ((List.ofFn w).drop k).take β.length = β then 1 else 0

lemma ind_nonneg {m : ℕ} (β : List Bool) (k : ℕ) (w : Fin m → Bool) : 0 ≤ ind β k w := by
  unfold ind; split_ifs <;> norm_num

lemma ind_le_one {m : ℕ} (β : List Bool) (k : ℕ) (w : Fin m → Bool) : ind β k w ≤ 1 := by
  unfold ind; split_ifs <;> norm_num

lemma two_pow_sub_real {m h : ℕ} (hh : h ≤ m) : ((2 : ℝ) ^ (m - h)) = ph h * 2 ^ m := by
  unfold ph
  rw [show m = (m - h) + h from by omega, pow_add]
  rw [show m - h + h - h = m - h from by omega]
  field_simp

lemma sum_ind {m k : ℕ} (β : List Bool) (hk : k + β.length ≤ m) :
    ∑ w : Fin m → Bool, ind β k w = ph β.length * 2 ^ m := by
  unfold ind
  rw [Finset.sum_boole]
  simp only [window_iff _ β hk]
  rw [card_fix, card_win hk]
  push_cast
  exact two_pow_sub_real (by omega)

lemma sum_ind_mul_far {m k l : ℕ} (β : List Bool) (hk : k + β.length ≤ l)
    (hl : l + β.length ≤ m) :
    ∑ w : Fin m → Bool, ind β k w * ind β l w = ph β.length ^ 2 * 2 ^ m := by
  have hdisj : Disjoint (win m k β.length) (win m l β.length) := by
    rw [Finset.disjoint_left]
    intro i hi hi'
    simp only [win, Finset.mem_filter, Finset.mem_univ, true_and] at hi hi'
    omega
  have hcard : (win m k β.length ∪ win m l β.length).card = 2 * β.length := by
    rw [Finset.card_union_of_disjoint hdisj, card_win (by omega), card_win hl]
    ring
  have hiff : ∀ w : Fin m → Bool,
      (((List.ofFn w).drop k).take β.length = β ∧ ((List.ofFn w).drop l).take β.length = β) ↔
      ∀ i ∈ win m k β.length ∪ win m l β.length,
          w i = (if i ∈ win m k β.length then pat m k β i else pat m l β i) := by
    intro w
    rw [window_iff w β (by omega), window_iff w β hl]
    constructor
    · rintro ⟨h1, h2⟩ i hi
      rcases Finset.mem_union.mp hi with hi | hi
      · simp only [hi, ite_true]; exact h1 i hi
      · have : i ∉ win m k β.length := Finset.disjoint_right.mp hdisj hi
        simp only [this, ite_false]; exact h2 i hi
    · intro hall
      constructor
      · intro i hi
        have := hall i (Finset.mem_union_left _ hi)
        simpa only [hi, ite_true] using this
      · intro i hi
        have := hall i (Finset.mem_union_right _ hi)
        have hni : i ∉ win m k β.length := Finset.disjoint_right.mp hdisj hi
        simpa only [hni, ite_false] using this
  have key : ∀ w : Fin m → Bool, ind β k w * ind β l w =
      if (((List.ofFn w).drop k).take β.length = β ∧
        ((List.ofFn w).drop l).take β.length = β) then 1 else 0 := by
    intro w
    unfold ind
    split_ifs <;> simp_all
  simp only [key]
  rw [Finset.sum_boole, Finset.filter_congr (fun w _ => hiff w), card_fix, hcard]
  push_cast
  rw [two_pow_sub_real (by omega)]
  unfold ph
  rw [mul_comm 2 β.length, pow_mul, inv_pow]

/-- `blockCount` of a prefix as a sum of match indicators. -/
lemma blockCount_eq_sum {m n : ℕ} (w : Fin m → Bool) {β : List Bool} (hb : 1 ≤ β.length) :
    (blockCount (List.ofFn w) 0 n β : ℝ) =
      ∑ k ∈ Finset.range (n + 1 - β.length), ind β k w := by
  unfold blockCount ind
  rw [Finset.sum_boole]
  congr 2
  ext k
  simp only [Finset.mem_filter, Finset.mem_Ico, Finset.mem_range]
  constructor
  · rintro ⟨_, h1, h2⟩; exact ⟨by omega, h2⟩
  · rintro ⟨h1, h2⟩
    exact ⟨⟨Nat.zero_le _, by omega⟩, by omega, h2⟩

/-- The second moment of a prefix block count over all words. -/
lemma second_moment {m n : ℕ} (hn : n ≤ m) {β : List Bool} (hb : 1 ≤ β.length) :
    ∑ w : Fin m → Bool,
        ((blockCount (List.ofFn w) 0 n β : ℝ) - ((n + 1 - β.length : ℕ) : ℝ) * ph β.length) ^ 2
      ≤ 2 * β.length * n * 2 ^ m := by
  set h := β.length with hh
  set N := n + 1 - h with hN
  set p := ph h with hp
  have hp0 : 0 < p := ph_pos h
  have hp1 : p ≤ 1 := ph_le_one h
  -- expand the square into pair sums
  have hexp : ∀ w : Fin m → Bool,
      ((blockCount (List.ofFn w) 0 n β : ℝ) - (N : ℝ) * p) ^ 2 =
        ∑ k ∈ Finset.range N, ∑ l ∈ Finset.range N, (ind β k w - p) * (ind β l w - p) := by
    intro w
    rw [blockCount_eq_sum w hb, ← hh, ← hN, ← Finset.sum_mul_sum, sq]
    congr 1 <;> rw [Finset.sum_sub_distrib] <;> simp
  simp only [hexp]
  rw [Finset.sum_comm]
  -- each row sum is at most `2h 2^m`
  have hrow : ∀ k ∈ Finset.range N,
      ∑ w : Fin m → Bool, ∑ l ∈ Finset.range N, (ind β k w - p) * (ind β l w - p) ≤
        2 * h * 2 ^ m := by
    intro k hk
    rw [Finset.mem_range] at hk
    rw [Finset.sum_comm]
    have hterm : ∀ l ∈ Finset.range N,
        ∑ w : Fin m → Bool, (ind β k w - p) * (ind β l w - p) ≤
          if l ∈ Finset.Ico (k + 1 - h) (k + h) then (2 : ℝ) ^ m else 0 := by
      intro l hl
      rw [Finset.mem_range] at hl
      have hk' : k + h ≤ m := by omega
      have hl' : l + h ≤ m := by omega
      have hexp2 : ∑ w : Fin m → Bool, (ind β k w - p) * (ind β l w - p) =
          ∑ w : Fin m → Bool, ind β k w * ind β l w - p * ∑ w : Fin m → Bool, ind β k w -
            p * ∑ w : Fin m → Bool, ind β l w + p ^ 2 * 2 ^ m := by
        have e : ∀ w : Fin m → Bool, (ind β k w - p) * (ind β l w - p) =
            ind β k w * ind β l w - p * ind β k w - p * ind β l w + p ^ 2 := by
          intro w; ring
        simp only [e, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum,
          Finset.sum_const, Finset.card_univ, Fintype.card_fun, Fintype.card_bool,
          Fintype.card_fin, nsmul_eq_mul]
        push_cast
        ring
      rw [hexp2, sum_ind β hk', sum_ind β hl']
      split_ifs with hnear
      · have hle : ∑ w : Fin m → Bool, ind β k w * ind β l w ≤ ∑ w : Fin m → Bool, ind β k w := by
          apply Finset.sum_le_sum
          intro w _
          have := ind_nonneg β k w
          have := ind_le_one β l w
          nlinarith
        rw [sum_ind β hk'] at hle
        have h2m : (0 : ℝ) < 2 ^ m := by positivity
        nlinarith
      · rw [Finset.mem_Ico] at hnear
        have hfar : k + h ≤ l ∨ l + h ≤ k := by omega
        rcases hfar with hf | hf
        · rw [sum_ind_mul_far β hf hl', show ph β.length = p from rfl]
          apply le_of_eq; ring
        · have : ∑ w : Fin m → Bool, ind β k w * ind β l w =
              ∑ w : Fin m → Bool, ind β l w * ind β k w := by
            congr 1; ext w; ring
          rw [this, sum_ind_mul_far β hf hk', show ph β.length = p from rfl]
          apply le_of_eq; ring
    calc ∑ l ∈ Finset.range N, ∑ w : Fin m → Bool, (ind β k w - p) * (ind β l w - p)
        ≤ ∑ l ∈ Finset.range N, (if l ∈ Finset.Ico (k + 1 - h) (k + h) then (2 : ℝ) ^ m else 0) :=
          Finset.sum_le_sum hterm
      _ ≤ ∑ l ∈ Finset.Ico (k + 1 - h) (k + h), (2 : ℝ) ^ m := by
          rw [← Finset.sum_filter]
          apply Finset.sum_le_sum_of_subset_of_nonneg
          · intro l; simp only [Finset.mem_filter]; exact fun h => h.2
          · intro _ _ _; positivity
      _ ≤ 2 * h * 2 ^ m := by
          rw [Finset.sum_const, Nat.card_Ico, nsmul_eq_mul]
          have : ((k + h - (k + 1 - h) : ℕ) : ℝ) ≤ 2 * h := by
            exact_mod_cast (by omega : k + h - (k + 1 - h) ≤ 2 * h)
          have h2m : (0 : ℝ) < 2 ^ m := by positivity
          nlinarith
  calc ∑ k ∈ Finset.range N, ∑ w : Fin m → Bool, ∑ l ∈ Finset.range N,
          (ind β k w - p) * (ind β l w - p)
      ≤ ∑ k ∈ Finset.range N, 2 * (h : ℝ) * 2 ^ m := Finset.sum_le_sum hrow
    _ = N * (2 * h * 2 ^ m) := by rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul]
    _ ≤ 2 * h * n * 2 ^ m := by
        have : (N : ℝ) ≤ n := by exact_mod_cast (by omega : N ≤ n)
        have : (0 : ℝ) ≤ 2 * h * 2 ^ m := by positivity
        nlinarith

/-- Chebyshev's inequality in counting form. -/
lemma cheb {α : Type} [Fintype α] (f : α → ℝ) {T : ℝ} (hT : 0 < T) :
    ((Finset.univ.filter fun a => T < |f a|).card : ℝ) * T ^ 2 ≤ ∑ a, f a ^ 2 := by
  calc ((Finset.univ.filter fun a => T < |f a|).card : ℝ) * T ^ 2
      = ∑ a ∈ Finset.univ.filter (fun a => T < |f a|), T ^ 2 := by
        rw [Finset.sum_const, nsmul_eq_mul]
    _ ≤ ∑ a ∈ Finset.univ.filter (fun a => T < |f a|), f a ^ 2 := by
        apply Finset.sum_le_sum
        intro a ha
        simp only [Finset.mem_filter] at ha
        rw [← sq_abs (f a)]
        exact pow_le_pow_left₀ hT.le ha.2.le 2
    _ ≤ ∑ a, f a ^ 2 :=
        Finset.sum_le_sum_of_subset_of_nonneg (Finset.filter_subset _ _)
          (fun _ _ _ => sq_nonneg _)

/-- Few words deviate at one prefix. -/
lemma card_dev_le {m g : ℕ} (hg : g ≤ m) {β : List Bool} (hb : 1 ≤ β.length) {T : ℝ}
    (hT : 1 < T) :
    ((Finset.univ.filter fun w : Fin m → Bool =>
        T < |(blockCount (List.ofFn w) 0 g β : ℝ) - (g : ℝ) * ph β.length|).card : ℝ) ≤
      2 * β.length * m * 2 ^ m / (T - 1) ^ 2 := by
  set h := β.length
  have hp0 := ph_pos h
  have hhp : (h : ℝ) * ph h ≤ 1 := by
    unfold ph
    rw [← div_eq_mul_inv, div_le_one (by positivity)]
    exact_mod_cast (Nat.lt_two_pow_self).le
  have hsub : (Finset.univ.filter fun w : Fin m → Bool =>
        T < |(blockCount (List.ofFn w) 0 g β : ℝ) - (g : ℝ) * ph h|) ⊆
      Finset.univ.filter fun w : Fin m → Bool =>
        T - 1 < |(blockCount (List.ofFn w) 0 g β : ℝ) - ((g + 1 - h : ℕ) : ℝ) * ph h| := by
    intro w hw
    simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hw ⊢
    have hgN : |(g : ℝ) * ph h - ((g + 1 - h : ℕ) : ℝ) * ph h| ≤ 1 := by
      rw [← sub_mul, abs_mul, abs_of_pos hp0]
      have : |(g : ℝ) - ((g + 1 - h : ℕ) : ℝ)| ≤ h := by
        have hb1 : (1 : ℝ) ≤ h := by exact_mod_cast hb
        rcases le_or_gt h (g + 1) with hc | hc
        · rw [Nat.cast_sub hc]; push_cast
          rw [abs_le]; constructor <;> linarith
        · rw [Nat.sub_eq_zero_of_le hc.le]
          have : (g : ℝ) < h := by exact_mod_cast (by omega : g < h)
          rw [Nat.cast_zero, sub_zero, abs_of_nonneg (Nat.cast_nonneg _)]; linarith
      nlinarith
    have := abs_sub_abs_le_abs_sub
      ((blockCount (List.ofFn w) 0 g β : ℝ) - (g : ℝ) * ph h)
      ((blockCount (List.ofFn w) 0 g β : ℝ) - ((g + 1 - h : ℕ) : ℝ) * ph h)
    have e : ((blockCount (List.ofFn w) 0 g β : ℝ) - (g : ℝ) * ph h) -
        ((blockCount (List.ofFn w) 0 g β : ℝ) - ((g + 1 - h : ℕ) : ℝ) * ph h) =
        -((g : ℝ) * ph h - ((g + 1 - h : ℕ) : ℝ) * ph h) := by ring
    rw [e, abs_neg] at this
    linarith
  have hc := cheb (fun w : Fin m → Bool =>
      (blockCount (List.ofFn w) 0 g β : ℝ) - ((g + 1 - h : ℕ) : ℝ) * ph h) (by linarith : 0 < T - 1)
  have hsm := second_moment (m := m) hg hb
  have hgm : (2 * h * g * 2 ^ m : ℝ) ≤ 2 * h * m * 2 ^ m := by
    have : (g : ℝ) ≤ m := by exact_mod_cast hg
    have : (0 : ℝ) ≤ 2 * h * 2 ^ m := by positivity
    nlinarith
  have hT1 : 0 < (T - 1) ^ 2 := by nlinarith
  rw [le_div_iff₀ hT1]
  calc _ ≤ ((Finset.univ.filter fun w : Fin m → Bool =>
        T - 1 < |(blockCount (List.ofFn w) 0 g β : ℝ) - ((g + 1 - h : ℕ) : ℝ) * ph h|).card : ℝ) *
          (T - 1) ^ 2 := by
        apply mul_le_mul_of_nonneg_right _ hT1.le
        exact_mod_cast Finset.card_le_card hsub
    _ ≤ _ := hc
    _ ≤ _ := hsm
    _ ≤ _ := hgm

open Classical in
/-- Most `m`-letter words are additively fair at tolerance `ε m`. -/
lemma random_fair {H : ℕ} (hH : 1 ≤ H) {ε c : ℝ} (hε : 0 < ε) (hc : 0 < c) :
    ∃ m0 : ℕ, ∀ m ≥ m0,
      (((Finset.range (2 ^ m)).filter fun v => ¬ AF H (bw m v) (ε * m)).card : ℝ) ≤
        c * 2 ^ m := by
  set e := ε / 12 with he
  have he0 : 0 < e := by positivity
  set K0 : ℝ := (1 / e + 1) * (H * 2 ^ H) * (2 * H) * 4 / e ^ 2 with hK0
  have hK00 : 0 ≤ K0 := by positivity
  obtain ⟨m0, hm0⟩ := exists_nat_gt (K0 / c + 2 / e + 2 * (4 + 3 * H) / ε)
  refine ⟨m0, fun m hm => ?_⟩
  have hmr : K0 / c + 2 / e + 2 * (4 + 3 * H) / ε < m :=
    lt_of_lt_of_le hm0 (by exact_mod_cast hm)
  have hKc : K0 / c ≥ 0 := by positivity
  have h2e : 2 / e ≥ 0 := by positivity
  have h3H : 2 * (4 + 3 * (H : ℝ)) / ε ≥ 0 := by positivity
  have hm_pos : (0 : ℝ) < m := by linarith
  set T : ℝ := e * m with hT
  have hT2 : 2 ≤ T := by
    have : 2 / e < m := by linarith
    rw [div_lt_iff₀ he0] at this
    rw [hT]; linarith
  set s : ℕ := ⌈e * m⌉₊ with hs
  have hse : e * m ≤ s := Nat.le_ceil _
  have hs1 : 1 ≤ s := by
    have : (0 : ℝ) < s := by linarith
    exact_mod_cast this
  have hsr : (s : ℝ) ≤ e * m + 1 := (Nat.ceil_lt_add_one (by positivity)).le
  have hHr : (1 : ℝ) ≤ H := by exact_mod_cast hH
  let bad : Finset (Fin m → Bool) :=
    Finset.univ.filter fun w => ¬ AF H (List.ofFn w) (ε * m)
  let D : ℕ → List Bool → Finset (Fin m → Bool) := fun g β => Finset.univ.filter fun w =>
      T < |(blockCount (List.ofFn w) 0 g β : ℝ) - (g : ℝ) * ph β.length|
  have hcover : bad ⊆ (Finset.range (m / s + 1)).biUnion fun k =>
      (Finset.Icc 1 H).biUnion fun h =>
        (Finset.range (2 ^ h)).biUnion fun v => D (s * k) (bw h v) := by
    intro w hw
    simp only [bad, Finset.mem_filter, Finset.mem_univ, true_and] at hw
    by_contra hnot
    apply hw
    have hgrid : ∀ k, s * k ≤ (List.ofFn w).length → ∀ β : List Bool, 1 ≤ β.length →
        β.length ≤ H →
        |(blockCount (List.ofFn w) 0 (s * k) β : ℝ) - ((s * k : ℕ) : ℝ) * ph β.length| ≤ T := by
      intro k hk β hb1 hb2
      by_contra hlt
      push Not at hlt
      apply hnot
      rw [List.length_ofFn] at hk
      simp only [Finset.mem_biUnion, Finset.mem_range, Finset.mem_Icc]
      obtain ⟨v, hv, hvβ⟩ := exists_bw β
      refine ⟨k, ?_, β.length, ⟨hb1, hb2⟩, v, hv, ?_⟩
      · have h1 : s * k / s ≤ m / s := Nat.div_le_div_right hk
        rw [Nat.mul_div_cancel_left k (by omega)] at h1
        omega
      · simp only [D, Finset.mem_filter, Finset.mem_univ, true_and, hvβ]
        exact hlt
    have haf := AF_of_prefix (prefix_of_grid hs1 hgrid)
    apply haf.mono
    have : 2 * (T + 2 * s + H) + H ≤ 6 * e * m + 4 + 3 * H := by rw [hT]; nlinarith
    have h6 : 6 * e * m = ε * m / 2 := by rw [he]; ring
    have hbig : 2 * (4 + 3 * H) / ε < m := by linarith
    rw [div_lt_iff₀ hε] at hbig
    nlinarith
  -- count the cover
  have hD : ∀ k ∈ Finset.range (m / s + 1), ∀ h ∈ Finset.Icc 1 H, ∀ v ∈ Finset.range (2 ^ h),
      ((D (s * k) (bw h v)).card : ℝ) ≤ 2 * H * m * 2 ^ m / (T - 1) ^ 2 := by
    intro k hk h hh v _
    rw [Finset.mem_range] at hk
    rw [Finset.mem_Icc] at hh
    have hsk : s * k ≤ m := by
      have := Nat.mul_div_le m s
      have : s * k ≤ s * (m / s) := Nat.mul_le_mul_left _ (by omega)
      linarith
    have := card_dev_le (m := m) hsk (β := bw h v) (by simp; omega) (T := T) (by linarith)
    refine this.trans ?_
    simp only [length_bw]
    apply div_le_div_of_nonneg_right _ (by nlinarith)
    have : (h : ℝ) ≤ H := by exact_mod_cast hh.2
    have : (0 : ℝ) ≤ m * 2 ^ m := by positivity
    nlinarith
  have hcard : (bad.card : ℝ) ≤ (m / s + 1 : ℕ) * ((H * 2 ^ H : ℕ) *
      (2 * H * m * 2 ^ m / (T - 1) ^ 2)) := by
    have h1 := Finset.card_le_card hcover
    have h2 : (((Finset.range (m / s + 1)).biUnion fun k =>
        (Finset.Icc 1 H).biUnion fun h =>
          (Finset.range (2 ^ h)).biUnion fun v => D (s * k) (bw h v)).card : ℝ) ≤
        ∑ k ∈ Finset.range (m / s + 1), ∑ h ∈ Finset.Icc 1 H, ∑ v ∈ Finset.range (2 ^ h),
          ((D (s * k) (bw h v)).card : ℝ) := by
      refine (Nat.cast_le.mpr (Finset.card_biUnion_le)).trans ?_
      push_cast
      apply Finset.sum_le_sum
      intro k _
      refine (Nat.cast_le.mpr (Finset.card_biUnion_le)).trans ?_
      push_cast
      apply Finset.sum_le_sum
      intro h _
      exact_mod_cast Finset.card_biUnion_le
    have h3 : ∑ k ∈ Finset.range (m / s + 1), ∑ h ∈ Finset.Icc 1 H, ∑ v ∈ Finset.range (2 ^ h),
          ((D (s * k) (bw h v)).card : ℝ) ≤
        ∑ k ∈ Finset.range (m / s + 1), ∑ h ∈ Finset.Icc 1 H,
          (2 ^ H * (2 * H * m * 2 ^ m / (T - 1) ^ 2)) := by
      apply Finset.sum_le_sum
      intro k hk
      apply Finset.sum_le_sum
      intro h hh
      refine (Finset.sum_le_sum (hD k hk h hh)).trans ?_
      rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul]
      apply mul_le_mul_of_nonneg_right _ (by
        have : (0 : ℝ) < (T - 1) ^ 2 := by nlinarith
        positivity)
      rw [Finset.mem_Icc] at hh
      exact_mod_cast Nat.pow_le_pow_right (by norm_num) hh.2
    have h4 := h2.trans h3
    simp only [Finset.sum_const, Finset.card_range, Nat.card_Icc, nsmul_eq_mul] at h4
    have h5 : (bad.card : ℝ) ≤ _ := (Nat.cast_le.mpr h1).trans h4
    refine h5.trans (le_of_eq ?_)
    push_cast
    ring
  -- the arithmetic bound
  have hms : ((m / s : ℕ) : ℝ) ≤ 1 / e := by
    refine (Nat.cast_div_le).trans ?_
    rw [div_le_div_iff₀ (by positivity) he0]
    nlinarith
  have hT1 : T ^ 2 / 4 ≤ (T - 1) ^ 2 := by nlinarith
  have hX : 2 * H * m * 2 ^ m / (T - 1) ^ 2 ≤ 2 * H * m * 2 ^ m / (T ^ 2 / 4) :=
    div_le_div_of_nonneg_left (by positivity) (by positivity) hT1
  have hfin : (m / s + 1 : ℕ) * ((H * 2 ^ H : ℕ) * (2 * H * m * 2 ^ m / (T - 1) ^ 2) : ℝ) ≤
      K0 / m * 2 ^ m := by
    push_cast
    have hA : ((m / s : ℕ) : ℝ) + 1 ≤ 1 / e + 1 := by linarith
    have hB : (0 : ℝ) ≤ H * 2 ^ H * (2 * H * m * 2 ^ m / (T - 1) ^ 2) := by
      have : (0 : ℝ) < (T - 1) ^ 2 := by nlinarith
      positivity
    calc (((m / s : ℕ) : ℝ) + 1) * (H * 2 ^ H * (2 * H * m * 2 ^ m / (T - 1) ^ 2))
        ≤ (1 / e + 1) * (H * 2 ^ H * (2 * H * m * 2 ^ m / (T ^ 2 / 4))) := by
          apply mul_le_mul hA _ hB (by positivity)
          exact mul_le_mul_of_nonneg_left hX (by positivity)
      _ = K0 / m * 2 ^ m := by
          rw [hK0, hT]
          field_simp
  have hKm : K0 / m ≤ c := by
    rw [div_le_iff₀ hm_pos]
    have : K0 / c < m := by linarith
    rw [div_lt_iff₀ hc] at this
    linarith
  have hbad : (bad.card : ℝ) ≤ c * 2 ^ m :=
    hcard.trans (hfin.trans (mul_le_mul_of_nonneg_right hKm (by positivity)))
  refine le_trans ?_ hbad
  exact_mod_cast Finset.card_le_card_of_injOn (fun (v : ℕ) (i : Fin m) => v.testBit (m - 1 - i))
    (by
      intro v hv
      simp only [Finset.coe_filter, Finset.mem_range, Set.mem_ofPred_eq] at hv
      simp only [bad, Finset.coe_filter, Finset.mem_univ, true_and, Set.mem_ofPred_eq]
      exact hv.2)
    (by
      intro v hv v' hv' heq
      simp only [Finset.coe_filter, Finset.mem_range, Set.mem_ofPred_eq] at hv hv'
      apply bw_inj hv.1 hv'.1
      exact congrArg List.ofFn heq)

/-! ## The order of 2 modulo `3^t` -/

lemma three_pow_dvd_two_pow_per {t : ℕ} (ht : 1 ≤ t) : 3 ^ t ∣ 2 ^ (2 * 3 ^ (t - 1)) - 1 := by
  have : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
  have hn : 3 ^ (t - 1) ≠ 0 := by positivity
  have hv := padicValNat.pow_sub_pow (p := 3) (by decide) (x := 4) (y := 1) (by norm_num)
    (by norm_num) (by norm_num) hn
  rw [one_pow, padicValNat.prime_pow] at hv
  have h3 : padicValNat 3 (4 - 1) = 1 := by norm_num
  rw [h3] at hv
  rw [pow_mul]
  norm_num only
  have hne : 4 ^ 3 ^ (t - 1) - 1 ≠ 0 := by
    have : 1 < 4 ^ 3 ^ (t - 1) := Nat.one_lt_pow hn (by norm_num)
    omega
  rw [padicValNat_dvd_iff_le hne, hv]
  omega

lemma per_dvd_of_dvd {t k : ℕ} (ht : 1 ≤ t) (hk : 3 ^ t ∣ 2 ^ k - 1) : 2 * 3 ^ (t - 1) ∣ k := by
  have : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
  have h3 : 3 ∣ 2 ^ k - 1 := (dvd_pow_self 3 (by omega)).trans hk
  obtain ⟨j, rfl | rfl⟩ := Nat.even_or_odd' k
  · rcases Nat.eq_zero_or_pos j with rfl | hj
    · simp
    rw [pow_mul] at hk
    norm_num only at hk
    have hne : 4 ^ j - 1 ≠ 0 := by
      have : 1 < 4 ^ j := Nat.one_lt_pow (by omega) (by norm_num)
      omega
    have hv := padicValNat.pow_sub_pow (p := 3) (by decide) (x := 4) (y := 1) (by norm_num)
      (by norm_num) (by norm_num) (n := j) (by omega)
    rw [one_pow] at hv
    have h3' : padicValNat 3 (4 - 1) = 1 := by norm_num
    rw [h3'] at hv
    rw [padicValNat_dvd_iff_le hne, hv] at hk
    have : 3 ^ (t - 1) ∣ j := (padicValNat_dvd_iff_le (by omega)).mpr (by omega)
    exact Nat.mul_dvd_mul_left 2 this
  · exfalso
    rw [pow_succ, pow_mul] at h3
    norm_num only at h3
    have h4 : 4 ^ j % 3 = 1 := by rw [Nat.pow_mod]; norm_num
    have hpos : 1 ≤ 4 ^ j := Nat.one_le_pow _ _ (by norm_num)
    omega

/-- The units of `3^t` below `3^t`, as the residues prime to 3. -/
def units3 (t : ℕ) : Finset ℕ :=
  (Finset.range (3 ^ t)).filter fun u => ¬ 3 ∣ u

lemma card_units3 {t : ℕ} (ht : 1 ≤ t) : (units3 t).card = 2 * 3 ^ (t - 1) := by
  have h := Nat.totient_prime_pow Nat.prime_three (n := t) (by omega)
  rw [Nat.totient] at h
  rw [units3, mul_comm]
  rw [← h]
  congr 1
  apply Finset.filter_congr
  intro u _
  rw [Nat.coprime_pow_left_iff (by omega), Nat.Prime.coprime_iff_not_dvd Nat.prime_three]

lemma coprime_three_pow {t a : ℕ} (ha : ¬ 3 ∣ a) : Nat.Coprime (3 ^ t) a :=
  Nat.Coprime.pow_left _ ((Nat.Prime.coprime_iff_not_dvd Nat.prime_three).mpr ha)

lemma not_three_dvd_mul_two_pow {r k : ℕ} (hr : ¬ 3 ∣ r) : ¬ 3 ∣ r * 2 ^ k := by
  intro h
  rcases (Nat.Prime.dvd_mul Nat.prime_three).mp h with h | h
  · exact hr h
  · have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three h
    omega

lemma mod_inj {t r a k k' : ℕ} (ht : 1 ≤ t) (hr : ¬ 3 ∣ r) (hk : a ≤ k) (hkk : k < k')
    (hk' : k' < a + 2 * 3 ^ (t - 1)) : r * 2 ^ k % 3 ^ t ≠ r * 2 ^ k' % 3 ^ t := by
  intro h
  have hm : (r * 2 ^ k) * 1 ≡ (r * 2 ^ k) * 2 ^ (k' - k) [MOD 3 ^ t] := by
    rw [mul_one, mul_assoc, ← pow_add, show k + (k' - k) = k' from by omega]
    exact h
  have hc := Nat.ModEq.cancel_left_of_coprime
    (coprime_three_pow (not_three_dvd_mul_two_pow (k := k) hr)) hm
  have hd := (Nat.modEq_iff_dvd' (Nat.one_le_two_pow)).mp hc
  have := Nat.le_of_dvd (by omega) (per_dvd_of_dvd ht hd)
  omega

lemma mod_mem_units3 {t r k : ℕ} (ht : 1 ≤ t) (hr : ¬ 3 ∣ r) : r * 2 ^ k % 3 ^ t ∈ units3 t := by
  simp only [units3, Finset.mem_filter, Finset.mem_range]
  refine ⟨Nat.mod_lt _ (by positivity), fun h => ?_⟩
  exact not_three_dvd_mul_two_pow hr ((Nat.dvd_mod_iff (dvd_pow_self 3 (by omega))).mp h)

lemma image_period {t r : ℕ} (ht : 1 ≤ t) (hr : ¬ 3 ∣ r) (a : ℕ) :
    (Finset.Ico a (a + 2 * 3 ^ (t - 1))).image (fun k => r * 2 ^ k % 3 ^ t) = units3 t := by
  apply Finset.eq_of_subset_of_card_le
  · intro u hu
    obtain ⟨k, _, rfl⟩ := Finset.mem_image.mp hu
    exact mod_mem_units3 ht hr
  · rw [card_units3 ht, Finset.card_image_of_injOn, Nat.card_Ico]
    · omega
    · intro k hk k' hk' heq
      simp only [Finset.coe_Ico, Set.mem_Ico] at hk hk'
      by_contra hne
      rcases lt_or_gt_of_ne hne with hlt | hlt
      · exact mod_inj ht hr hk.1 hlt hk'.2 heq
      · exact mod_inj ht hr hk'.1 hlt hk.2 heq.symm

lemma count_period {t r : ℕ} (ht : 1 ≤ t) (hr : ¬ 3 ∣ r) (Q : ℕ → Prop) [DecidablePred Q]
    (a : ℕ) :
    ((Finset.Ico a (a + 2 * 3 ^ (t - 1))).filter fun k => Q (r * 2 ^ k % 3 ^ t)).card =
      ((units3 t).filter Q).card := by
  rw [← image_period ht hr a, Finset.filter_image, Finset.card_image_of_injOn]
  intro k hk k' hk' heq
  simp only [Finset.coe_filter, Finset.mem_Ico, Set.mem_ofPred_eq] at hk hk'
  by_contra hne
  rcases lt_or_gt_of_ne hne with hlt | hlt
  · exact mod_inj ht hr hk.1.1 hlt hk'.1.2 heq
  · exact mod_inj ht hr hk'.1.1 hlt hk.1.2 heq.symm

lemma count_periods {t r : ℕ} (ht : 1 ≤ t) (hr : ¬ 3 ∣ r) (Q : ℕ → Prop) [DecidablePred Q] :
    ∀ j a ρ : ℕ,
      j * ((units3 t).filter Q).card ≤
        ((Finset.Ico a (a + j * (2 * 3 ^ (t - 1)) + ρ)).filter fun k => Q (r * 2 ^ k % 3 ^ t)).card ∧
      ((Finset.Ico a (a + j * (2 * 3 ^ (t - 1)) + ρ)).filter fun k => Q (r * 2 ^ k % 3 ^ t)).card ≤
        j * ((units3 t).filter Q).card + ρ := by
  intro j
  induction j with
  | zero =>
    intro a ρ
    simp only [zero_mul, add_zero, zero_add, Nat.zero_le, true_and]
    refine (Finset.card_filter_le _ _).trans ?_
    rw [Nat.card_Ico]; omega
  | succ j ih =>
    intro a ρ
    set P := 2 * 3 ^ (t - 1)
    have hsplit : Finset.Ico a (a + (j + 1) * P + ρ) =
        Finset.Ico a (a + P) ∪ Finset.Ico (a + P) (a + P + j * P + ρ) := by
      rw [Finset.Ico_union_Ico_eq_Ico (by omega) (by nlinarith)]
      congr 1; ring
    rw [hsplit, Finset.filter_union, Finset.card_union_of_disjoint
      (Finset.disjoint_filter_filter (Finset.Ico_disjoint_Ico_consecutive _ _ _)),
      count_period ht hr Q a]
    have := ih (a + P) ρ
    constructor <;> nlinarith [this.1, this.2]

/-! ## Digit words of `r / 3^t` -/

/-- The first `n` binary digits of `r / 3^t`. -/
def Dw (t r n : ℕ) : List Bool :=
  bw n (r * 2 ^ n / 3 ^ t)

lemma Dw_add (t r a b : ℕ) :
    Dw t r (a + b) = Dw t r a ++ Dw t (r * 2 ^ a % 3 ^ t) b := by
  unfold Dw
  have hq : 0 < 3 ^ t := by positivity
  have key : r * 2 ^ (a + b) / 3 ^ t =
      2 ^ b * (r * 2 ^ a / 3 ^ t) + (r * 2 ^ a % 3 ^ t) * 2 ^ b / 3 ^ t := by
    have e : r * 2 ^ (a + b) = (r * 2 ^ a % 3 ^ t) * 2 ^ b + 3 ^ t * (2 ^ b * (r * 2 ^ a / 3 ^ t)) := by
      have := Nat.div_add_mod (r * 2 ^ a) (3 ^ t)
      calc r * 2 ^ (a + b) = (r * 2 ^ a) * 2 ^ b := by rw [pow_add]; ring
        _ = (3 ^ t * (r * 2 ^ a / 3 ^ t) + r * 2 ^ a % 3 ^ t) * 2 ^ b := by rw [this]
        _ = _ := by ring
    rw [e, Nat.add_mul_div_left _ _ hq]
    ring
  rw [key, bw_append]
  have hlt : r * 2 ^ a % 3 ^ t < 3 ^ t := Nat.mod_lt _ hq
  rw [Nat.div_lt_iff_lt_mul hq]
  nlinarith [Nat.two_pow_pos b]

@[simp] lemma length_Dw (t r n : ℕ) : (Dw t r n).length = n := by
  simp [Dw]

lemma Dw_window {t r n k h : ℕ} (hkh : k + h ≤ n) :
    ((Dw t r n).drop k).take h = Dw t (r * 2 ^ k % 3 ^ t) h := by
  rw [show n = k + (h + (n - k - h)) from by omega, Dw_add,
    List.drop_left' (by simp), Dw_add, List.take_left' (by simp)]

lemma Dw_eq_iff {t r' : ℕ} (hr : r' < 3 ^ t) (β : List Bool) :
    Dw t r' β.length = β ↔
      3 ^ t * bval β ≤ r' * 2 ^ β.length ∧ r' * 2 ^ β.length < 3 ^ t * (bval β + 1) := by
  have hq : 0 < 3 ^ t := by positivity
  have hlt : r' * 2 ^ β.length / 3 ^ t < 2 ^ β.length := by
    rw [Nat.div_lt_iff_lt_mul hq]
    nlinarith [Nat.two_pow_pos β.length]
  constructor
  · intro h
    have h2 : r' * 2 ^ β.length / 3 ^ t = bval β := by
      apply bw_inj hlt (bval_lt β)
      rw [bw_bval]; exact h
    rw [← h2]
    exact ⟨Nat.mul_div_le _ _, Nat.lt_mul_div_succ _ hq⟩
  · rintro ⟨h1, h2⟩
    have h3 : r' * 2 ^ β.length / 3 ^ t = bval β := by
      apply le_antisymm
      · exact Nat.le_of_lt_succ ((Nat.div_lt_iff_lt_mul hq).mpr (by linarith [mul_comm (3 ^ t) (bval β + 1)]))
      · rw [Nat.le_div_iff_mul_le hq]; nlinarith
    unfold Dw
    rw [h3, bw_bval]

/-! ## Counting units in a dyadic interval -/

lemma card_nondiv (n : ℕ) :
    ((Finset.range n).filter fun u => ¬ 3 ∣ u).card = n - (n + 2) / 3 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.range_add_one, Finset.filter_insert]
    split_ifs with h
    · rw [ih]
      rw [Nat.dvd_iff_mod_eq_zero] at h
      omega
    · rw [Finset.card_insert_of_notMem (by simp), ih]
      rw [Nat.dvd_iff_mod_eq_zero] at h
      omega

lemma card_units_lt {t h X : ℕ} (hX : X ≤ 3 ^ t * 2 ^ h) :
    ((units3 t).filter fun u => u * 2 ^ h < X).card =
      (X + 2 ^ h - 1) / 2 ^ h - ((X + 2 ^ h - 1) / 2 ^ h + 2) / 3 := by
  have hM : 0 < 2 ^ h := Nat.two_pow_pos h
  set c := (X + 2 ^ h - 1) / 2 ^ h with hc
  have hcq : c ≤ 3 ^ t := by
    apply Nat.le_of_lt_succ
    rw [hc, Nat.div_lt_iff_lt_mul hM, Nat.succ_mul]
    omega
  have hiff : ∀ u, u * 2 ^ h < X ↔ u < c := by
    intro u
    rw [show u < c ↔ u + 1 ≤ c from Iff.rfl, hc, Nat.le_div_iff_mul_le hM, Nat.add_mul, one_mul]
    omega
  rw [← card_nondiv c]
  congr 1
  ext u
  simp only [units3, Finset.mem_filter, Finset.mem_range, hiff]
  constructor
  · rintro ⟨⟨_, h1⟩, h2⟩; exact ⟨h2, h1⟩
  · rintro ⟨h1, h2⟩; exact ⟨⟨by omega, h2⟩, h1⟩

lemma cJ_bound {t : ℕ} (v h : ℕ) (hv : v < 2 ^ h) :
    |(((units3 t).filter fun u => 3 ^ t * v ≤ u * 2 ^ h ∧ u * 2 ^ h < 3 ^ t * (v + 1)).card : ℝ) -
        2 / 3 * 3 ^ t * ph h| ≤ 2 := by
  have hM : 0 < 2 ^ h := Nat.two_pow_pos h
  have hX1 : 3 ^ t * (v + 1) ≤ 3 ^ t * 2 ^ h := Nat.mul_le_mul_left _ hv
  have hX0 : 3 ^ t * v ≤ 3 ^ t * 2 ^ h := Nat.mul_le_mul_left _ hv.le
  have e1 := card_units_lt (t := t) (h := h) hX1
  have e0 := card_units_lt (t := t) (h := h) hX0
  have hsplit : ((units3 t).filter fun u => u * 2 ^ h < 3 ^ t * (v + 1)).card =
      ((units3 t).filter fun u => u * 2 ^ h < 3 ^ t * v).card +
      ((units3 t).filter fun u => 3 ^ t * v ≤ u * 2 ^ h ∧ u * 2 ^ h < 3 ^ t * (v + 1)).card := by
    rw [← Finset.card_filter_add_card_filter_not (fun u => u * 2 ^ h < 3 ^ t * v),
      Finset.filter_filter, Finset.filter_filter]
    congr 2
    · ext u; simp only [Finset.mem_filter]
      constructor
      · rintro ⟨h1, _, h3⟩; exact ⟨h1, h3⟩
      · rintro ⟨h1, h3⟩; refine ⟨h1, ?_, h3⟩; nlinarith
    · ext u; simp only [Finset.mem_filter, not_lt]
      constructor
      · rintro ⟨h1, h2, h3⟩; exact ⟨h1, h3, h2⟩
      · rintro ⟨h1, h2, h3⟩; exact ⟨h1, h3, h2⟩
  set q := 3 ^ t with hq
  set M := 2 ^ h with hMdef
  set c1 := (q * (v + 1) + M - 1) / M with hc1
  set c0 := (q * v + M - 1) / M with hc0
  set cJ := ((units3 t).filter fun u => q * v ≤ u * M ∧ u * M < q * (v + 1)).card
  have f1a : c1 * M ≤ q * (v + 1) + M - 1 := Nat.div_mul_le_self _ _
  have f1b : q * (v + 1) + M - 1 < M * (c1 + 1) := Nat.lt_mul_div_succ _ hM
  have f0a : c0 * M ≤ q * v + M - 1 := Nat.div_mul_le_self _ _
  have f0b : q * v + M - 1 < M * (c0 + 1) := Nat.lt_mul_div_succ _ hM
  have g1 : 2 * c1 ≤ 3 * (c1 - (c1 + 2) / 3) + 2 := by omega
  have g1' : 3 * (c1 - (c1 + 2) / 3) ≤ 2 * c1 := by omega
  have g0 : 2 * c0 ≤ 3 * (c0 - (c0 + 2) / 3) + 2 := by omega
  have g0' : 3 * (c0 - (c0 + 2) / 3) ≤ 2 * c0 := by omega
  have hJ : cJ + (c0 - (c0 + 2) / 3) = c1 - (c1 + 2) / 3 := by omega
  -- to the reals
  have hMr : (0 : ℝ) < M := by exact_mod_cast hM
  have n1a : c1 * M + 1 ≤ q * (v + 1) + M := by omega
  have n1b : q * (v + 1) ≤ M * c1 := by rw [mul_add M c1 1, mul_one] at f1b; omega
  have n0a : c0 * M + 1 ≤ q * v + M := by omega
  have n0b : q * v ≤ M * c0 := by rw [mul_add M c0 1, mul_one] at f0b; omega
  have r1a : (c1 : ℝ) * M + 1 ≤ q * (v + 1) + M := by exact_mod_cast n1a
  have r1b : (q : ℝ) * (v + 1) ≤ M * c1 := by exact_mod_cast n1b
  have r0a : (c0 : ℝ) * M + 1 ≤ q * v + M := by exact_mod_cast n0a
  have r0b : (q : ℝ) * v ≤ M * c0 := by exact_mod_cast n0b
  set f1 := c1 - (c1 + 2) / 3
  set f0 := c0 - (c0 + 2) / 3
  have rg1 : 2 * (c1 : ℝ) ≤ 3 * f1 + 2 := by exact_mod_cast g1
  have rg1' : 3 * (f1 : ℝ) ≤ 2 * c1 := by exact_mod_cast g1'
  have rg0 : 2 * (c0 : ℝ) ≤ 3 * f0 + 2 := by exact_mod_cast g0
  have rg0' : 3 * (f0 : ℝ) ≤ 2 * c0 := by exact_mod_cast g0'
  have rJ : (cJ : ℝ) + f0 = f1 := by exact_mod_cast hJ
  -- divide by `M`
  set Q : ℝ := (q : ℝ) * (M : ℝ)⁻¹ with hQ
  set A : ℝ := (q : ℝ) * v * (M : ℝ)⁻¹ with hA
  have hMi : (M : ℝ) * (M : ℝ)⁻¹ = 1 := mul_inv_cancel₀ hMr.ne'
  have d1lo : A + Q ≤ c1 := by
    have := mul_le_mul_of_nonneg_right r1b (inv_nonneg.mpr hMr.le)
    have e : (M : ℝ) * c1 * (M : ℝ)⁻¹ = c1 := by field_simp
    have e2 : (q : ℝ) * (v + 1) * (M : ℝ)⁻¹ = A + Q := by rw [hA, hQ]; ring
    linarith
  have d1hi : (c1 : ℝ) ≤ A + Q + 1 := by
    have := mul_le_mul_of_nonneg_right r1a (inv_nonneg.mpr hMr.le)
    have e : ((c1 : ℝ) * M + 1) * (M : ℝ)⁻¹ = c1 + (M : ℝ)⁻¹ := by field_simp
    have e2 : ((q : ℝ) * (v + 1) + M) * (M : ℝ)⁻¹ = A + Q + 1 := by
      rw [hA, hQ]; field_simp
    have : (0 : ℝ) ≤ (M : ℝ)⁻¹ := inv_nonneg.mpr hMr.le
    linarith
  have d0lo : A ≤ c0 := by
    have := mul_le_mul_of_nonneg_right r0b (inv_nonneg.mpr hMr.le)
    have e : (M : ℝ) * c0 * (M : ℝ)⁻¹ = c0 := by field_simp
    have e2 : (q : ℝ) * v * (M : ℝ)⁻¹ = A := by rw [hA]
    linarith
  have d0hi : (c0 : ℝ) ≤ A + 1 := by
    have := mul_le_mul_of_nonneg_right r0a (inv_nonneg.mpr hMr.le)
    have e : ((c0 : ℝ) * M + 1) * (M : ℝ)⁻¹ = c0 + (M : ℝ)⁻¹ := by field_simp
    have e2 : ((q : ℝ) * v + M) * (M : ℝ)⁻¹ = A + 1 := by
      rw [hA]; field_simp
    have : (0 : ℝ) ≤ (M : ℝ)⁻¹ := inv_nonneg.mpr hMr.le
    linarith
  have hph : 2 / 3 * (3 : ℝ) ^ t * ph h = 2 / 3 * Q := by
    rw [hQ, hq, hMdef]; unfold ph; push_cast; ring
  rw [hph, abs_le]
  constructor <;> linarith

/-! ## Fairness and occurrences in digit words -/

/-- The block count of a digit word as a count of residues in the block's interval. -/
lemma blockCount_Dw {t r n : ℕ} {i j : ℕ} (hj : j ≤ n) {β : List Bool}
    (hb : 1 ≤ β.length) :
    blockCount (Dw t r n) i j β =
      ((Finset.Ico i (i + (j + 1 - β.length - i))).filter fun k =>
        (fun u => 3 ^ t * bval β ≤ u * 2 ^ β.length ∧ u * 2 ^ β.length < 3 ^ t * (bval β + 1))
          (r * 2 ^ k % 3 ^ t)).card := by
  unfold blockCount
  congr 1
  ext k
  simp only [Finset.mem_filter, Finset.mem_Ico]
  constructor
  · rintro ⟨⟨h1, _⟩, h3, h4⟩
    rw [Dw_window (by omega), Dw_eq_iff (Nat.mod_lt _ (by positivity))] at h4
    exact ⟨⟨h1, by omega⟩, h4⟩
  · rintro ⟨⟨h1, h2⟩, h4⟩
    refine ⟨⟨h1, by omega⟩, by omega, ?_⟩
    rw [Dw_window (by omega), Dw_eq_iff (Nat.mod_lt _ (by positivity))]
    exact h4

lemma Dw_AF {t r : ℕ} (ht : 1 ≤ t) (hr3 : ¬ 3 ∣ r) (H n : ℕ) :
    AF H (Dw t r n) (3 * n / 3 ^ t + 2 * (2 * 3 ^ (t - 1)) + H) := by
  intro i j hij hj β hb1 hb2
  rw [length_Dw] at hj
  rw [blockCount_Dw hj hb1]
  set h := β.length
  set P := 2 * 3 ^ (t - 1) with hP
  have hP0 : 0 < P := by positivity
  set N := j + 1 - h - i with hN
  set jj := N / P
  set ρ := N % P
  have hNe : N = jj * P + ρ := by rw [mul_comm]; exact (Nat.div_add_mod N P).symm
  have hρ : ρ < P := Nat.mod_lt _ hP0
  set Q := fun u => 3 ^ t * bval β ≤ u * 2 ^ h ∧ u * 2 ^ h < 3 ^ t * (bval β + 1)
  have hcp := count_periods ht hr3 Q jj i ρ
  rw [show i + jj * (2 * 3 ^ (t - 1)) + ρ = i + N from by rw [hNe, hP]; ring] at hcp
  set cnt := ((Finset.Ico i (i + N)).filter fun k => Q (r * 2 ^ k % 3 ^ t)).card
  set cJ := ((units3 t).filter Q).card
  have hcJ := cJ_bound (t := t) (bval β) h (bval_lt β)
  have hc1 : (jj : ℝ) * cJ ≤ cnt := by exact_mod_cast hcp.1
  have hc2 : (cnt : ℝ) ≤ jj * cJ + ρ := by exact_mod_cast hcp.2
  have hρr : (ρ : ℝ) ≤ P := by exact_mod_cast hρ.le
  have hp0 := ph_pos h
  have hp1 := ph_le_one h
  have hHr : (h : ℝ) ≤ H := by exact_mod_cast hb2
  -- `P 2^(-h)` is the expected count per period
  have hq3 : (3 : ℝ) ^ t = 3 * 3 ^ (t - 1) := by
    rw [← pow_succ']; congr 1; omega
  have hPr : (P : ℝ) = 2 * 3 ^ (t - 1) := by rw [hP]; push_cast; ring
  have hPp : |(cJ : ℝ) - P * ph h| ≤ 2 := by
    have : (2 : ℝ) / 3 * 3 ^ t * ph h = P * ph h := by rw [hq3, hPr]; ring
    rwa [this] at hcJ
  -- the number of periods
  have hjjN : (jj : ℝ) * P ≤ n := by
    have : jj * P ≤ n := by omega
    exact_mod_cast this
  have hq0 : (0 : ℝ) < 3 ^ t := by positivity
  have hjj2 : 2 * (jj : ℝ) ≤ 3 * n / 3 ^ t := by
    rw [le_div_iff₀ hq0, hq3]
    have : (0 : ℝ) ≤ jj := Nat.cast_nonneg _
    nlinarith
  -- `j - i` against `jj P`
  have hji : |((j - i : ℕ) : ℝ) - jj * P| ≤ P + H := by
    have h1 : ((j - i : ℕ) : ℝ) ≤ N + h := by exact_mod_cast (by omega : j - i ≤ N + h)
    have h2 : (N : ℝ) ≤ ((j - i : ℕ) : ℝ) + 1 := by exact_mod_cast (by omega : N ≤ (j - i) + 1)
    have h3 : (N : ℝ) = jj * P + ρ := by exact_mod_cast hNe
    have h0 : (0 : ℝ) ≤ ρ := Nat.cast_nonneg _
    have hb1r : (1 : ℝ) ≤ h := by exact_mod_cast hb1
    rw [abs_le]; constructor <;> linarith
  have hjj0 : (0 : ℝ) ≤ jj := Nat.cast_nonneg _
  rw [abs_le] at hPp hji ⊢
  have k1 : (jj : ℝ) * (cJ - P * ph h) ≤ jj * 2 := mul_le_mul_of_nonneg_left hPp.2 hjj0
  have k2 : (jj : ℝ) * (-2) ≤ jj * (cJ - P * ph h) := mul_le_mul_of_nonneg_left hPp.1 hjj0
  have k3 : (((j - i : ℕ) : ℝ) - jj * P) * ph h ≤ (P + H) * 1 :=
    mul_le_mul hji.2 hp1 hp0.le (by positivity)
  have k4 : -(P + H) * 1 ≤ (((j - i : ℕ) : ℝ) - jj * P) * ph h := by
    have := mul_le_mul_of_nonneg_right hji.1 hp0.le
    nlinarith
  constructor <;> nlinarith

lemma Dw_occ {t r : ℕ} (ht : 1 ≤ t) (hr3 : ¬ 3 ∣ r) (β : List Bool)
    (hq : 3 * 2 ^ β.length < 3 ^ t) {n : ℕ} (hn : 2 * 3 ^ (t - 1) + β.length ≤ n) :
    ∃ k, k < 2 * 3 ^ (t - 1) ∧ ((Dw t r n).drop k).take β.length = β := by
  set h := β.length
  have hcJ := cJ_bound (t := t) (bval β) h (bval_lt β)
  set Q := fun u => 3 ^ t * bval β ≤ u * 2 ^ h ∧ u * 2 ^ h < 3 ^ t * (bval β + 1)
  have hpos : 0 < ((units3 t).filter Q).card := by
    have h1 : (3 : ℝ) < 3 ^ t * ph h := by
      unfold ph
      rw [← div_eq_mul_inv, lt_div_iff₀ (by positivity)]
      exact_mod_cast hq
    have : (0 : ℝ) < ((units3 t).filter Q).card := by
      rw [abs_le] at hcJ; linarith
    exact_mod_cast this
  obtain ⟨u, hu⟩ := Finset.card_pos.mp hpos
  rw [Finset.mem_filter, ← image_period ht hr3 0, Finset.mem_image] at hu
  obtain ⟨⟨k, hk, rfl⟩, hQ⟩ := hu
  rw [zero_add, Finset.mem_Ico] at hk
  refine ⟨k, hk.2, ?_⟩
  rw [Dw_window (by omega), Dw_eq_iff (Nat.mod_lt _ (by positivity))]
  exact hQ

/-- Removing the final 1 of an odd floor `r 2^(n+1) / 3^t`. -/
lemma bw_floor_pred {t r n : ℕ} (h1 : r * 2 ^ (n + 1) % 3 ^ t = 1) :
    bw (n + 1) (r * 2 ^ (n + 1) / 3 ^ t - 1) = Dw t r n ++ [false] := by
  set c := r * 2 ^ (n + 1) / 3 ^ t with hc
  have hdm := Nat.div_add_mod (r * 2 ^ (n + 1)) (3 ^ t)
  rw [h1, ← hc] at hdm
  have hodd3 : Odd (3 ^ t) := Odd.pow (by decide)
  have heven : Even (r * 2 ^ (n + 1)) := by
    rw [pow_succ, ← mul_assoc]; exact even_two.mul_left (r * 2 ^ n)
  have hc_odd : Odd c := by
    by_contra hce
    rw [Nat.not_odd_iff_even] at hce
    have : Even (3 ^ t * c + 1) := by rw [hdm]; exact heven
    have h2 : Even (3 ^ t * c) := hce.mul_left _
    rw [Nat.even_add_one] at this
    exact this h2
  have hc2 : c / 2 = r * 2 ^ n / 3 ^ t := by
    rw [hc, Nat.div_div_eq_div_mul, pow_succ, ← mul_assoc]
    rw [Nat.mul_div_mul_right _ _ (by norm_num : 0 < 2)]
  have hcm : c - 1 = 2 ^ 1 * (c / 2) + 0 := by
    obtain ⟨k, hk⟩ := hc_odd
    rw [hk]; omega
  rw [hcm, bw_append n 1 _ 0 (by norm_num), hc2, bw_one_zero]
  rfl

/-! ## Finite automata: reachable sets, a recurrent state, minimal rank -/

section Automata

open Classical

variable {σ : Type} [Fintype σ]

/-- The state reached from `p` after reading `w`. -/
def runFrom (A : DFA σ) (p : σ) (w : List Bool) : σ :=
  w.foldl A.step p

omit [Fintype σ] in
lemma runFrom_append (A : DFA σ) (p : σ) (u v : List Bool) :
    runFrom A p (u ++ v) = runFrom A (runFrom A p u) v :=
  List.foldl_append

/-- The states reachable from `p` by words of length `n`. -/
noncomputable def reach (A : DFA σ) (n : ℕ) (p : σ) : Finset σ :=
  Finset.univ.filter fun s => ∃ w : List Bool, w.length = n ∧ runFrom A p w = s

lemma mem_reach {A : DFA σ} {n : ℕ} {p s : σ} :
    s ∈ reach A n p ↔ ∃ w : List Bool, w.length = n ∧ runFrom A p w = s := by
  simp [reach]

lemma reach_succ (A : DFA σ) (n : ℕ) (p : σ) :
    reach A (n + 1) p = (reach A n p).biUnion fun s => {A.step s false, A.step s true} := by
  ext s
  rw [mem_reach, Finset.mem_biUnion]
  constructor
  · rintro ⟨w, hw, rfl⟩
    rcases List.eq_nil_or_concat w with rfl | ⟨u, b, rfl⟩
    · simp at hw
    · refine ⟨runFrom A p u, mem_reach.mpr ⟨u, by simpa using hw, rfl⟩, ?_⟩
      rw [List.concat_eq_append, runFrom_append]
      cases b <;> simp [runFrom]
  · rintro ⟨s', hs', hs⟩
    obtain ⟨u, hu, rfl⟩ := mem_reach.mp hs'
    simp only [Finset.mem_insert, Finset.mem_singleton] at hs
    rcases hs with rfl | rfl
    · exact ⟨u ++ [false], by simp [hu], by rw [runFrom_append]; rfl⟩
    · exact ⟨u ++ [true], by simp [hu], by rw [runFrom_append]; rfl⟩

lemma reach_periodic (A : DFA σ) :
    ∃ n0 N0 : ℕ, 1 ≤ N0 ∧ ∀ n ≥ n0, ∀ k : ℕ, ∀ p : σ, reach A (n + k * N0) p = reach A n p := by
  obtain ⟨x, y, hne, heq⟩ := Finite.exists_ne_map_eq_of_infinite
    (fun n : ℕ => fun p : σ => reach A n p)
  -- shifting an equality of reach families
  have shift : ∀ a b : ℕ, (fun p : σ => reach A a p) = (fun p => reach A b p) →
      ∀ m, (fun p : σ => reach A (a + m) p) = (fun p => reach A (b + m) p) := by
    intro a b hab m
    induction m with
    | zero => simpa using hab
    | succ m ih =>
      funext p
      rw [← add_assoc, ← add_assoc, reach_succ, reach_succ]
      have := congrFun ih p
      rw [this]
  rcases lt_or_gt_of_ne hne with hxy | hxy
  · refine ⟨x, y - x, by omega, ?_⟩
    intro n hn k
    induction k with
    | zero => simp
    | succ k ih =>
      intro p
      have h1 := congrFun (shift x y heq (n - x + k * (y - x))) p
      rw [show n + (k + 1) * (y - x) = y + (n - x + k * (y - x)) from by
        rw [add_mul, one_mul]; omega, ← h1,
        show x + (n - x + k * (y - x)) = n + k * (y - x) from by omega, ih p]
  · refine ⟨y, x - y, by omega, ?_⟩
    intro n hn k
    induction k with
    | zero => simp
    | succ k ih =>
      intro p
      have h1 := congrFun (shift y x heq.symm (n - y + k * (x - y))) p
      rw [show n + (k + 1) * (x - y) = x + (n - y + k * (x - y)) from by
        rw [add_mul, one_mul]; omega, ← h1,
        show y + (n - y + k * (x - y)) = n + k * (x - y) from by omega, ih p]

lemma reach_congr (A : DFA σ) {n0 N0 : ℕ}
    (hper : ∀ n ≥ n0, ∀ k : ℕ, ∀ p : σ, reach A (n + k * N0) p = reach A n p)
    {a b : ℕ} (ha : n0 ≤ a) (hb : n0 ≤ b) (hab : a % N0 = b % N0) (p : σ) :
    reach A a p = reach A b p := by
  rcases le_total a b with h | h
  · have hd : N0 ∣ b - a := Nat.dvd_of_mod_eq_zero (Nat.sub_mod_eq_zero_of_mod_eq hab.symm)
    obtain ⟨k, hk⟩ := hd
    rw [show b = a + k * N0 from by rw [mul_comm, ← hk]; omega, hper a ha]
  · have hd : N0 ∣ a - b := Nat.dvd_of_mod_eq_zero (Nat.sub_mod_eq_zero_of_mod_eq hab)
    obtain ⟨k, hk⟩ := hd
    rw [show a = b + k * N0 from by rw [mul_comm, ← hk]; omega, hper b hb]

/-- Every state reachable from the start reaches a recurrent state. -/
lemma exists_recurrent (A : DFA σ) :
    ∃ π : List Bool, ∀ w : List Bool, ∃ w' : List Bool,
      runFrom A (A.run π) (w ++ w') = A.run π := by
  let R : σ → Finset σ := fun p => Finset.univ.filter fun s => ∃ w, runFrom A p w = s
  have hRs : (R A.start).Nonempty := ⟨A.start, by simp [R]; exact ⟨[], rfl⟩⟩
  obtain ⟨e, he, hmin⟩ := Finset.exists_min_image (R A.start) (fun p => (R p).card) hRs
  simp only [R, Finset.mem_filter, Finset.mem_univ, true_and] at he
  obtain ⟨π, hπ⟩ := he
  refine ⟨π, fun w => ?_⟩
  have hrun : A.run π = e := hπ
  rw [hrun]
  set e' := runFrom A e w
  have hsub : R e' ⊆ R e := by
    intro s hs
    simp only [R, Finset.mem_filter, Finset.mem_univ, true_and] at hs ⊢
    obtain ⟨u, rfl⟩ := hs
    exact ⟨w ++ u, by rw [runFrom_append]⟩
  have he' : e' ∈ R A.start := by
    simp only [R, Finset.mem_filter, Finset.mem_univ, true_and]
    exact ⟨π ++ w, by rw [runFrom_append, hπ]⟩
  have heq := Finset.eq_of_subset_of_card_le hsub (hmin e' he')
  have hee : e ∈ R e := by simp only [R, Finset.mem_filter, Finset.mem_univ, true_and]; exact ⟨[], rfl⟩
  rw [← heq] at hee
  simp only [R, Finset.mem_filter, Finset.mem_univ, true_and] at hee
  obtain ⟨w', hw'⟩ := hee
  exact ⟨w', by rw [runFrom_append]; exact hw'⟩

omit [Fintype σ] in
lemma runFrom_flatten_replicate (A : DFA σ) {e : σ} {c : List Bool} (hc : runFrom A e c = e) :
    ∀ j : ℕ, runFrom A e (List.replicate j c).flatten = e := by
  intro j
  induction j with
  | zero => rfl
  | succ j ih => rw [List.replicate_succ, List.flatten_cons, runFrom_append, hc, ih]

/-- Reachable sets from a recurrent state depend only on the total length. -/
lemma reach_homog (A : DFA σ) {n0 N0 : ℕ} (hN0 : 1 ≤ N0)
    (hper : ∀ n ≥ n0, ∀ k : ℕ, ∀ p : σ, reach A (n + k * N0) p = reach A n p) {e : σ}
    (hrec : ∀ w : List Bool, ∃ w' : List Bool, runFrom A e (w ++ w') = e)
    (W : List Bool) {n : ℕ} (hn : n0 ≤ n) :
    reach A n (runFrom A e W) = reach A (n + W.length) e := by
  ext s
  constructor
  · intro hs
    obtain ⟨u, hu, rfl⟩ := mem_reach.mp hs
    exact mem_reach.mpr ⟨W ++ u, by simp [hu, add_comm], by rw [runFrom_append]⟩
  · intro hs
    obtain ⟨u, hu, rfl⟩ := mem_reach.mp hs
    obtain ⟨r, hr⟩ := hrec W
    set c := W ++ r
    have hrep := runFrom_flatten_replicate A hr (N0 - 1)
    set r' := r ++ (List.replicate (N0 - 1) c).flatten
    have hr' : runFrom A (runFrom A e W) r' = e := by
      rw [runFrom_append, ← runFrom_append A e W r]
      show runFrom A (runFrom A e c) _ = e
      rw [hr, hrep]
    have hlen : (r' ++ u).length = n + (W.length + r.length) * N0 := by
      simp only [r', c, List.length_append, List.length_flatten, List.map_replicate,
        List.sum_replicate, smul_eq_mul, hu]
      have : N0 = (N0 - 1) + 1 := by omega
      conv_rhs => rw [this]
      ring
    have := hper n hn (W.length + r.length) (runFrom A e W)
    rw [← this]
    exact mem_reach.mpr ⟨r' ++ u, hlen, by rw [runFrom_append, hr']⟩

/-- The image of a set of states under a word. -/
noncomputable def img (A : DFA σ) (X : Finset σ) (u : List Bool) : Finset σ :=
  X.image fun s => runFrom A s u

omit [Fintype σ] in
lemma img_append (A : DFA σ) (X : Finset σ) (u v : List Bool) :
    img A X (u ++ v) = img A (img A X u) v := by
  simp only [img, Finset.image_image]
  congr 1
  funext s
  simp [runFrom_append]

lemma img_reach_sub (A : DFA σ) (n : ℕ) (p : σ) (u : List Bool) :
    img A (reach A n p) u ⊆ reach A (n + u.length) p := by
  intro s hs
  obtain ⟨s', hs', rfl⟩ := Finset.mem_image.mp hs
  obtain ⟨w, hw, rfl⟩ := mem_reach.mp hs'
  exact mem_reach.mpr ⟨w ++ u, by simp [hw], by rw [runFrom_append]⟩

/-- A word of minimal rank on the reachable sets: appending it after any
word of the right length gives the same image. -/
lemma min_rank (A : DFA σ) {n0 N0 : ℕ}
    (hper : ∀ n ≥ n0, ∀ k : ℕ, ∀ p : σ, reach A (n + k * N0) p = reach A n p) (e : σ) :
    ∃ n1, n0 ≤ n1 ∧ ∃ u : List Bool, ∀ n, n0 ≤ n → ∀ v : List Bool,
      (n + v.length) % N0 = n1 % N0 → img A (reach A n e) (v ++ u) = img A (reach A n1 e) u := by
  have hex : ∃ c, ∃ n, n0 ≤ n ∧ ∃ u : List Bool, (img A (reach A n e) u).card = c :=
    ⟨_, n0, le_rfl, [], rfl⟩
  obtain ⟨n1, hn1, u, hu⟩ := Nat.find_spec hex
  refine ⟨n1, hn1, u, fun n hn v hv => ?_⟩
  apply Finset.eq_of_subset_of_card_le
  · rw [img_append]
    intro s hs
    obtain ⟨s', hs', rfl⟩ := Finset.mem_image.mp hs
    have h1 := img_reach_sub A n e v hs'
    rw [reach_congr A hper (by omega) hn1 hv] at h1
    exact Finset.mem_image.mpr ⟨s', h1, rfl⟩
  · rw [hu]
    exact Nat.find_min' hex ⟨n, hn, v ++ u, rfl⟩

end Automata

/-! ## Rotation by an irrational: the length phases -/

lemma logb_two_three_irrational : Irrational (Real.logb 2 3) := by
  rintro ⟨r, hr⟩
  have hpos : 0 < Real.logb 2 3 := Real.logb_pos (by norm_num) (by norm_num)
  have hr0 : (0 : ℝ) < r := by rw [hr]; exact hpos
  have hrq : (0 : ℚ) < r := by exact_mod_cast hr0
  have h23 : (2 : ℝ) ^ (r : ℝ) = 3 := by
    rw [hr]; exact Real.rpow_logb (by norm_num) (by norm_num) (by norm_num)
  have hnum : 0 < r.num := Rat.num_pos.mpr hrq
  have hden : (r.den : ℝ) * r = r.num := by
    have := Rat.mul_den_eq_num r
    have h' : ((r * r.den : ℚ) : ℝ) = (r.num : ℝ) := by rw [this]; simp
    push_cast at h'
    linarith
  obtain ⟨n, hn⟩ : ∃ n : ℕ, r.num = n := ⟨r.num.toNat, by omega⟩
  have key : (2 : ℝ) ^ n = 3 ^ r.den := by
    have h1 : ((2 : ℝ) ^ (r : ℝ)) ^ r.den = 3 ^ r.den := by rw [h23]
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)] at h1
    rw [← h1, ← Real.rpow_natCast]
    congr 1
    rw [mul_comm, hden, hn]
    simp
  have key' : 2 ^ n = 3 ^ r.den := by exact_mod_cast key
  have hn0 : n ≠ 0 := by omega
  have he : Even (2 ^ n) := (Nat.even_pow.mpr ⟨even_two, hn0⟩)
  have ho : Odd (3 ^ r.den) := Odd.pow (by decide)
  rw [key'] at he
  exact (Nat.not_even_iff_odd.mpr ho) he

/-- Multiples of an irrational enter every interval of `[0, 1)` beyond any bound. -/
lemma exists_fract_mem {ξ : ℝ} (hξ : Irrational ξ) {a b : ℝ} (ha : 0 ≤ a) (hab : a < b)
    (hb : b ≤ 1) (D : ℕ) :
    ∃ d : ℕ, D ≤ d ∧ a ≤ Int.fract (d * ξ) ∧ Int.fract (d * ξ) < b := by
  obtain ⟨n, hn⟩ := exists_nat_gt (1 / (b - a))
  have hn0 : 0 < n := by
    have : (0 : ℝ) < 1 / (b - a) := by have := sub_pos.mpr hab; positivity
    exact_mod_cast this.trans hn
  obtain ⟨k, hk0, _, hk⟩ := Real.exists_nat_abs_mul_sub_round_le ξ hn0
  set δ := (k : ℝ) * ξ - round ((k : ℝ) * ξ) with hδ
  have hδb : |δ| < b - a := by
    refine lt_of_le_of_lt hk ?_
    rw [div_lt_iff₀ (by positivity)]
    rw [div_lt_iff₀ (sub_pos.mpr hab)] at hn
    nlinarith
  have hδ0 : δ ≠ 0 := by
    intro h0
    have : (k : ℝ) * ξ = (round ((k : ℝ) * ξ) : ℤ) := by linarith
    exact (hξ.natCast_mul (m := k) (by omega)).ne_int (round ((k : ℝ) * ξ)) this
  set x0 := Int.fract ((D : ℝ) * ξ) with hx0
  have hx00 : 0 ≤ x0 := Int.fract_nonneg _
  have hx01 : x0 < 1 := Int.fract_lt_one _
  -- the value of `d ξ` modulo 1 for `d = D + i k`
  have hval : ∀ i : ℕ, ∃ z : ℤ, (((D + i * k : ℕ) : ℝ) * ξ) = z + (x0 + i * δ) := by
    intro i
    refine ⟨⌊(D : ℝ) * ξ⌋ + i * round ((k : ℝ) * ξ), ?_⟩
    rw [hx0, hδ, Int.fract]
    push_cast
    ring
  rcases lt_or_gt_of_ne hδ0 with hneg | hpos
  · -- negative steps: the first `i` with `x0 + i δ < b - 1`
    set y := (x0 - b + 1) / (-δ)
    have hy0 : 0 ≤ y := div_nonneg (by linarith) (by linarith)
    set i := ⌊y⌋₊ + 1
    have h1 : y < i := by simp only [i]; push_cast; exact Nat.lt_floor_add_one y
    have h2 : ((i : ℝ) - 1) ≤ y := by simp only [i]; push_cast; simp; exact Nat.floor_le hy0
    have hu : x0 + i * δ < b - 1 := by
      have := (div_lt_iff₀ (by linarith : (0 : ℝ) < -δ)).mp h1
      linarith
    have hl : b - 1 + δ ≤ x0 + i * δ := by
      have := (le_div_iff₀ (by linarith : (0 : ℝ) < -δ)).mp h2
      nlinarith
    have hδa : -(b - a) < δ := by rw [abs_lt] at hδb; linarith
    obtain ⟨z, hz⟩ := hval i
    refine ⟨D + i * k, by omega, ?_⟩
    have hf : Int.fract (((D + i * k : ℕ) : ℝ) * ξ) = x0 + i * δ + 1 := by
      rw [hz, Int.fract_intCast_add, Int.fract_eq_iff]
      refine ⟨by linarith, by linarith, -1, by push_cast; ring⟩
    rw [hf]
    constructor <;> linarith
  · -- positive steps: the first `i` with `x0 + i δ ≥ a + 1`
    set y := (a + 1 - x0) / δ
    set i := ⌈y⌉₊
    have h1 : y ≤ i := Nat.le_ceil y
    have h2 : (i : ℝ) < y + 1 := Nat.ceil_lt_add_one (div_nonneg (by linarith) hpos.le)
    have hl : a + 1 ≤ x0 + i * δ := by
      have := (div_le_iff₀ hpos).mp h1
      linarith
    have hu : x0 + i * δ < a + 1 + δ := by
      have : ((i : ℝ) - 1) < y := by linarith
      have := (lt_div_iff₀ hpos).mp this
      nlinarith
    have hδa : δ < b - a := by rw [abs_lt] at hδb; linarith
    obtain ⟨z, hz⟩ := hval i
    refine ⟨D + i * k, by omega, ?_⟩
    have hf : Int.fract (((D + i * k : ℕ) : ℝ) * ξ) = x0 + i * δ - 1 := by
      rw [hz, Int.fract_intCast_add, Int.fract_eq_iff]
      refine ⟨by linarith, by linarith, 1, by push_cast; ring⟩
    rw [hf]
    constructor <;> linarith

/-- Arbitrarily large `d` whose power `3^d` has binary length `F + 1` with
`F - d ≡ 1 (mod N0)` and mantissa `3^d / 2^F ≤ (B+2)/(B+1)`. -/
lemma exists_good_d {N0 : ℕ} (hN0 : 1 ≤ N0) (B D : ℕ) :
    ∃ d F : ℕ, D ≤ d ∧ d ≤ F ∧ (F - d) % N0 = 1 % N0 ∧ 2 ^ F ≤ 3 ^ d ∧ 3 ^ d < 2 ^ (F + 1) ∧
      (B + 1) * 3 ^ d ≤ (B + 2) * 2 ^ F := by
  set θ := Real.logb 2 3 with hθ
  have hθ1 : 1 < θ := by
    rw [hθ, Real.lt_logb_iff_rpow_lt (by norm_num) (by norm_num)]
    norm_num
  set α := θ - 1 with hα
  have hα0 : 0 < α := by linarith
  have hN0r : (0 : ℝ) < N0 := by exact_mod_cast hN0
  set ξ := α / N0 with hξdef
  have hξ : Irrational ξ := by
    have h1 := logb_two_three_irrational.sub_natCast 1
    rw [Nat.cast_one] at h1
    exact h1.div_natCast (by omega)
  have hBr : (0 : ℝ) < B + 1 := by positivity
  set g := Real.logb 2 ((B + 2) / (B + 1)) with hg
  have hg0 : 0 < g := by
    apply Real.logb_pos (by norm_num)
    rw [one_lt_div hBr]; linarith
  set g' := min g (1 / 2) with hg'
  have hg'0 : 0 < g' := lt_min hg0 (by norm_num)
  have hg'g : g' ≤ g := min_le_left _ _
  have hg'h : g' ≤ 1 / 2 := min_le_right _ _
  set ρ := 1 % N0 with hρ
  have hρN : ρ < N0 := Nat.mod_lt _ (by omega)
  have hρN' : (ρ : ℝ) + 1 ≤ N0 := by exact_mod_cast hρN
  obtain ⟨d, hdD, hf1, hf2⟩ := exists_fract_mem hξ (a := ρ / N0) (b := (ρ + g') / N0)
    (by positivity) (by rw [div_lt_div_iff_of_pos_right hN0r]; linarith)
    (by rw [div_le_one hN0r]; linarith) D
  set J := ⌊(d : ℝ) * ξ⌋ with hJ
  have hJ0 : 0 ≤ J := Int.floor_nonneg.mpr (by positivity)
  set F := d + N0 * J.toNat + ρ with hF
  have hJr : ((J.toNat : ℕ) : ℝ) = (J : ℝ) := by
    rw [← Int.cast_natCast, Int.toNat_of_nonneg hJ0]
  have hfr : Int.fract ((d : ℝ) * ξ) = (d : ℝ) * ξ - J := rfl
  -- `d θ - F = N0 fract(d ξ) - ρ ∈ [0, g')`
  have hFr : (F : ℝ) = d + N0 * J + ρ := by rw [hF]; push_cast; rw [hJr]
  have hdθ : (d : ℝ) * θ - F = N0 * Int.fract ((d : ℝ) * ξ) - ρ := by
    rw [hFr, hfr, hξdef, hα]; field_simp; ring
  have hlo : (F : ℝ) ≤ d * θ := by
    have : (ρ : ℝ) ≤ N0 * Int.fract ((d : ℝ) * ξ) := by
      rw [div_le_iff₀ hN0r] at hf1; linarith
    linarith
  have hhi : (d : ℝ) * θ < F + g' := by
    have : N0 * Int.fract ((d : ℝ) * ξ) < ρ + g' := by
      rw [lt_div_iff₀ hN0r] at hf2; linarith
    linarith
  -- powers of 2
  have h3d : (2 : ℝ) ^ ((d : ℝ) * θ) = (3 : ℝ) ^ d := by
    rw [mul_comm, Real.rpow_mul (by norm_num), hθ, Real.rpow_logb (by norm_num) (by norm_num)
      (by norm_num), Real.rpow_natCast]
  have hlow : (2 : ℝ) ^ F ≤ (3 : ℝ) ^ d := by
    rw [← h3d, ← Real.rpow_natCast]
    exact Real.rpow_le_rpow_of_exponent_le (by norm_num) hlo
  have hup : (3 : ℝ) ^ d < (2 : ℝ) ^ F * 2 ^ g' := by
    rw [← h3d, ← Real.rpow_natCast, ← Real.rpow_add (by norm_num)]
    exact Real.rpow_lt_rpow_of_exponent_lt (by norm_num) hhi
  have hg2 : (2 : ℝ) ^ g' ≤ (B + 2) / (B + 1) := by
    calc (2 : ℝ) ^ g' ≤ 2 ^ g := Real.rpow_le_rpow_of_exponent_le (by norm_num) hg'g
      _ = (B + 2) / (B + 1) := by
        rw [hg, Real.rpow_logb (by norm_num) (by norm_num) (by positivity)]
  have hg1 : (2 : ℝ) ^ g' ≤ 2 := by
    calc (2 : ℝ) ^ g' ≤ 2 ^ (1 : ℝ) := Real.rpow_le_rpow_of_exponent_le (by norm_num) (by linarith)
      _ = 2 := Real.rpow_one 2
  have h2F : (0 : ℝ) < 2 ^ F := by positivity
  refine ⟨d, F, hdD, by omega, ?_, by exact_mod_cast hlow, ?_, ?_⟩
  · rw [show F - d = N0 * J.toNat + ρ from by omega, hρ]
    simp [Nat.add_mod]
  · have : (3 : ℝ) ^ d < 2 ^ (F + 1) := by
      rw [pow_succ]; nlinarith
    exact_mod_cast this
  · have : ((B : ℝ) + 1) * 3 ^ d ≤ (B + 2) * 2 ^ F := by
      have h1 : (3 : ℝ) ^ d ≤ 2 ^ F * ((B + 2) / (B + 1)) := by nlinarith
      rw [mul_div_assoc', le_div_iff₀ hBr] at h1
      linarith
    exact_mod_cast this

/-! ## The Collatz segment -/

lemma collatzT_two_pow_mul_sub_one (s u : ℕ) (hu : 1 ≤ u) :
    collatzT (2 ^ (s + 1) * u - 1) = 2 ^ s * (3 * u) - 1 := by
  have hp : 1 ≤ 2 ^ s * u := Nat.one_le_iff_ne_zero.mpr (by positivity)
  have hodd : (2 ^ (s + 1) * u - 1) % 2 = 1 := by
    have : 2 ^ (s + 1) * u = 2 * (2 ^ s * u) := by ring
    rw [this]; omega
  rw [collatzT_of_odd hodd, pow_succ]
  have e : 3 * (2 ^ s * 2 * u - 1) + 1 = 2 * (2 ^ s * (3 * u) - 1) := by
    have : 2 ^ s * 2 * u = 2 * (2 ^ s * u) := by ring
    rw [this]
    have : 2 ^ s * (3 * u) = 3 * (2 ^ s * u) := by ring
    rw [this]
    omega
  rw [e, Nat.mul_div_cancel_left _ (by norm_num)]

lemma iterate_odd_run :
    ∀ i u s : ℕ, 1 ≤ u → collatzT^[i] (2 ^ (s + i) * u - 1) = 2 ^ s * (3 ^ i * u) - 1 := by
  intro i
  induction i with
  | zero => intro u s _; simp
  | succ i ih =>
    intro u s hu
    rw [Function.iterate_succ_apply, show s + (i + 1) = (s + i) + 1 from by ring,
      collatzT_two_pow_mul_sub_one _ _ hu, ih (3 * u) s (by omega)]
    congr 2
    ring

lemma odd_two_pow_mul_sub_one {k m : ℕ} (hk : 1 ≤ k) (hm : 1 ≤ m) : Odd (2 ^ k * m - 1) := by
  rw [Nat.odd_iff]
  have : 2 ^ k * m = 2 * (2 ^ (k - 1) * m) := by
    rw [← mul_assoc, ← pow_succ']; congr 2; omega
  have h1 : 1 ≤ 2 ^ (k - 1) * m := Nat.one_le_iff_ne_zero.mpr (by positivity)
  omega

lemma le_two_pow_mul_three_pow_mul (k i m : ℕ) : m ≤ 2 ^ k * (3 ^ i * m) :=
  (Nat.le_mul_of_pos_left m (by positivity)).trans (Nat.le_mul_of_pos_left _ (by positivity))

/-- `x = 2^t c - 1` reaches `y = 3^K a - 1` by `t` odd steps, one even step and
`K` odd steps when `3^t c + 1 = a 2^(K+1)`. -/
lemma joined_of {t K a c : ℕ} (hc : 3 ≤ c) (ha : 3 ≤ a) (h : 3 ^ t * c + 1 = a * 2 ^ (K + 1)) :
    Joined (2 ^ t * c - 1) t K (3 ^ K * a - 1) := by
  have hx : ∀ i ≤ t, collatzT^[i] (2 ^ t * c - 1) = 2 ^ (t - i) * (3 ^ i * c) - 1 := by
    intro i hi
    have := iterate_odd_run i c (t - i) (by omega)
    rwa [show t - i + i = t from by omega] at this
  have hT : collatzT^[t] (2 ^ t * c - 1) = 2 * (2 ^ K * a - 1) := by
    rw [hx t le_rfl, Nat.sub_self, pow_zero, one_mul]
    have h1 : 1 ≤ 2 ^ K * a := Nat.one_le_iff_ne_zero.mpr (by positivity)
    have h2 : a * 2 ^ (K + 1) = 2 * (2 ^ K * a) := by ring
    omega
  have hT1 : collatzT^[t + 1] (2 ^ t * c - 1) = 2 ^ K * a - 1 := by
    rw [Function.iterate_succ_apply', hT, collatzT_of_even (by omega)]
    omega
  have hy : ∀ j ≤ K, collatzT^[t + 1 + j] (2 ^ t * c - 1) = 2 ^ (K - j) * (3 ^ j * a) - 1 := by
    intro j hj
    rw [show t + 1 + j = j + (t + 1) from by ring, Function.iterate_add_apply, hT1]
    have := iterate_odd_run j a (K - j) (by omega)
    rwa [show K - j + j = K from by omega] at this
  refine ⟨fun i hi => ?_, ?_, fun j hj => ?_, ?_, fun i hi => ?_⟩
  · rw [hx i hi.le]
    exact odd_two_pow_mul_sub_one (by omega) (Nat.one_le_iff_ne_zero.mpr (by positivity))
  · rw [hT]; exact even_two_mul _
  · rw [hy j hj.le]
    exact odd_two_pow_mul_sub_one (by omega) (Nat.one_le_iff_ne_zero.mpr (by positivity))
  · rw [hy K le_rfl, Nat.sub_self, pow_zero, one_mul]
  · by_cases hit : i ≤ t
    · rw [hx i hit]
      have := le_two_pow_mul_three_pow_mul (t - i) i c
      omega
    · obtain ⟨j, rfl⟩ : ∃ j, i = t + 1 + j := ⟨i - (t + 1), by omega⟩
      rw [hy j (by omega)]
      have := le_two_pow_mul_three_pow_mul (K - j) j a
      omega

/-! ## Arithmetic of the construction -/

lemma exists_shift {N0 : ℕ} (hN0 : 1 ≤ N0) (X r : ℕ) (hr : r < N0) :
    ∃ c, 1 ≤ c ∧ c ≤ N0 ∧ (X + c) % N0 = r := by
  have hX := Nat.div_add_mod X N0
  have hrx := Nat.mod_lt X (show 0 < N0 by omega)
  set rx := X % N0
  set Y := X / N0
  by_cases h : rx < r
  · refine ⟨r - rx, by omega, by omega, ?_⟩
    rw [show X + (r - rx) = N0 * Y + r from by omega, Nat.mul_add_mod, Nat.mod_eq_of_lt hr]
  · refine ⟨N0 + r - rx, by omega, by omega, ?_⟩
    rw [show X + (N0 + r - rx) = N0 * (Y + 1) + r from by rw [Nat.mul_add]; omega,
      Nat.mul_add_mod, Nat.mod_eq_of_lt hr]

lemma exists_g (R D0 E0 v : ℕ) (hodd : Odd D0) :
    ∃ g < 2 ^ R, (g * D0 + E0) % 2 ^ R = v % 2 ^ R := by
  have : NeZero (2 ^ R) := ⟨by positivity⟩
  have hcop : Nat.Coprime D0 (2 ^ R) := Nat.Coprime.pow_right _ (Nat.coprime_two_right.mpr hodd)
  set w := ZMod.unitOfCoprime D0 hcop
  set g := ((((v : ℕ) : ZMod (2 ^ R)) - ((E0 : ℕ) : ZMod (2 ^ R))) *
    ((w⁻¹ : (ZMod (2 ^ R))ˣ) : ZMod (2 ^ R))).val
  refine ⟨g, ZMod.val_lt _, ?_⟩
  rw [← ZMod.natCast_eq_natCast_iff']
  push_cast
  rw [ZMod.natCast_zmod_val]
  have hw : ((w : (ZMod (2 ^ R))ˣ) : ZMod (2 ^ R)) = (D0 : ZMod (2 ^ R)) :=
    ZMod.coe_unitOfCoprime D0 hcop
  rw [← hw, mul_assoc, Units.inv_mul, mul_one]
  ring

/-- At most `D / A + 1` arguments `z` share a quotient `(z A + C) / D`. -/
lemma fiber_card (A0 C0 Dv V Z : ℕ) (hA : 0 < A0) (hD : 0 < Dv) :
    ((Finset.range Z).filter fun z => (z * A0 + C0) / Dv = V).card ≤ Dv / A0 + 1 := by
  set S := (Finset.range Z).filter fun z => (z * A0 + C0) / Dv = V
  rcases S.eq_empty_or_nonempty with h | h
  · rw [h]; simp
  · set z0 := S.min' h
    have hz0 : z0 ∈ S := S.min'_mem h
    have hsub : S ⊆ Finset.Icc z0 (z0 + Dv / A0) := by
      intro z hz
      have hle : z0 ≤ z := S.min'_le z hz
      rw [Finset.mem_Icc]
      refine ⟨hle, ?_⟩
      simp only [S, Finset.mem_filter] at hz hz0
      -- both values lie in `[V D, (V+1) D)`
      have a1 := Nat.div_mul_le_self (z0 * A0 + C0) Dv
      have a2 := Nat.lt_mul_div_succ (z * A0 + C0) hD
      rw [hz0.2] at a1
      rw [hz.2] at a2
      have hlt : (z - z0) * A0 < Dv := by
        have e : (z - z0) * A0 + z0 * A0 = z * A0 := by
          rw [← Nat.add_mul, Nat.sub_add_cancel hle]
        have e2 : Dv * (V + 1) = V * Dv + Dv := by ring
        omega
      have : z - z0 ≤ Dv / A0 := by
        rw [Nat.le_div_iff_mul_le hA]
        omega
      omega
    refine (Finset.card_le_card hsub).trans ?_
    rw [Nat.card_Icc, add_assoc, Nat.add_sub_cancel_left]

lemma bval_append_true (w : List Bool) : bval (w ++ [true]) = 2 * bval w + 1 := by
  induction w with
  | nil => rfl
  | cons b w ih =>
    simp only [List.cons_append, bval, List.length_append, List.length_cons, List.length_nil,
      ih, pow_succ]
    ring

/-- The binary tail of `x = 2^t (Q0 2^(K+1) + ρ 2^(K+1) / 3^t) - 1`. -/
lemma binTail_x {t K n' Q0 ρ : ℕ} (hn' : 1 ≤ n') (hK : n' ≤ K + 1) (hρ : ρ < 3 ^ t)
    (hρ1 : ρ * 2 ^ (K + 1) % 3 ^ t = 1) (hQ0 : 1 ≤ Q0) :
    binTail (2 ^ t * (Q0 * 2 ^ (K + 1) + ρ * 2 ^ (K + 1) / 3 ^ t) - 1) =
      binTail Q0 ++ Dw t ρ (K + 1 - n') ++
        (Dw t (ρ * 2 ^ (K + 1 - n') % 3 ^ t) (n' - 1) ++ [false] ++ List.replicate t true) := by
  have hq : 0 < 3 ^ t := by positivity
  set cl := ρ * 2 ^ (K + 1) / 3 ^ t with hcl
  have hdm := Nat.div_add_mod (ρ * 2 ^ (K + 1)) (3 ^ t)
  rw [hρ1, ← hcl] at hdm
  have hcl1 : 1 ≤ cl := by
    rcases Nat.eq_zero_or_pos cl with h0 | h0
    · rw [h0, mul_zero, zero_add] at hdm
      have : 2 ≤ ρ * 2 ^ (K + 1) := by
        have hρ0 : 1 ≤ ρ := by
          rcases Nat.eq_zero_or_pos ρ with h | h
          · rw [h] at hρ1; simp at hρ1
          · exact h
        have : 2 ≤ 2 ^ (K + 1) := by
          calc 2 = 2 ^ 1 := by norm_num
            _ ≤ 2 ^ (K + 1) := Nat.pow_le_pow_right (by norm_num) (by omega)
        nlinarith
      omega
    · exact h0
  have hclt : cl < 2 ^ (K + 1) := by
    rw [hcl, Nat.div_lt_iff_lt_mul hq]
    nlinarith [Nat.two_pow_pos (K + 1)]
  have hL : 2 ^ t * (cl - 1) + (2 ^ t - 1) < 2 ^ (K + 1 + t) := by
    have h1 : 1 ≤ 2 ^ t := Nat.one_le_two_pow
    have h2 : 2 ^ t * (cl - 1) + 2 ^ t ≤ 2 ^ t * 2 ^ (K + 1) := by
      rw [← Nat.mul_add_one]; exact Nat.mul_le_mul_left _ (by omega)
    rw [pow_add, mul_comm (2 ^ (K + 1))]
    omega
  have hx : 2 ^ t * (Q0 * 2 ^ (K + 1) + cl) - 1 =
      2 ^ (K + 1 + t) * Q0 + (2 ^ t * (cl - 1) + (2 ^ t - 1)) := by
    have h1 : 1 ≤ 2 ^ t := Nat.one_le_two_pow
    have e1 : 2 ^ t * (Q0 * 2 ^ (K + 1) + cl) = 2 ^ (K + 1 + t) * Q0 + 2 ^ t * cl := by
      rw [pow_add]; ring
    have e2 : 2 ^ t * cl = 2 ^ t * (cl - 1) + 2 ^ t := by
      rw [← Nat.mul_add_one, Nat.sub_add_cancel hcl1]
    rw [e1, e2]
    omega
  have hsplit : Dw t ρ K =
      Dw t ρ (K + 1 - n') ++ Dw t (ρ * 2 ^ (K + 1 - n') % 3 ^ t) (n' - 1) := by
    rw [← Dw_add]; congr 1; omega
  have h2t : 2 ^ t - 1 < 2 ^ t := by have := Nat.one_le_two_pow (n := t); omega
  rw [hx, binTail_two_pow_mul_add hQ0 hL, bw_append _ _ _ _ h2t, bw_two_pow_sub_one,
    bw_floor_pred hρ1, hsplit]
  simp only [List.append_assoc]

/-- The binary tail of `y` with a fixed leading word, split into the high
part, the middle `m'` bits and the low `R` bits. -/
lemma binTail_y {B' E F m' R y : ℕ} (hB' : 1 ≤ B') (hE : E = (F + 1) + (m' + R))
    (h1 : B' * 2 ^ E ≤ y) (h2 : y < (B' + 1) * 2 ^ E) :
    binTail y = binTail B' ++ (bw (F + 1) (y % 2 ^ E / 2 ^ (m' + R)) ++
      bw m' (y / 2 ^ R % 2 ^ m') ++ bw R (y % 2 ^ R)) := by
  rw [binTail_of_mem hB' h1 h2, hE, bw_split, hE.symm]
  have hdvd : 2 ^ (m' + R) ∣ 2 ^ E := pow_dvd_pow 2 (by omega)
  rw [Nat.mod_mod_of_dvd _ hdvd, bw_split m' R,
    Nat.mod_mod_of_dvd _ (pow_dvd_pow 2 (by omega : R ≤ m' + R)),
    show 2 ^ (m' + R) = 2 ^ R * 2 ^ m' from by rw [← pow_add, add_comm],
    Nat.mod_mul_right_div_self]
  simp only [List.append_assoc]

/-! ## Steering, closure, counting and the length ratio -/

section Steering

open Classical

variable {σ : Type} [Fintype σ]

/-- Steering: after any prefix `W0` read from the recurrent state, a
suffix of length `k` reaches every state of the minimal-rank image. -/
lemma steer (A : DFA σ) {n0 N0 n1 : ℕ} (hN0 : 1 ≤ N0)
    (hper : ∀ n ≥ n0, ∀ k : ℕ, ∀ p : σ, reach A (n + k * N0) p = reach A n p) {e : σ}
    (hrec : ∀ w : List Bool, ∃ w' : List Bool, runFrom A e (w ++ w') = e) {u : List Bool}
    (hu : ∀ n, n0 ≤ n → ∀ v : List Bool,
      (n + v.length) % N0 = n1 % N0 → img A (reach A n e) (v ++ u) = img A (reach A n1 e) u)
    {s0 : σ} (hs0 : s0 ∈ img A (reach A n1 e) u) (W0 v : List Bool) {k : ℕ} (hk : n0 ≤ k)
    (hres : (k + W0.length + v.length) % N0 = n1 % N0) :
    ∃ Z < 2 ^ k, runFrom A (runFrom A e W0) (bw k Z ++ v ++ u) = s0 := by
  have h1 := reach_homog A hN0 hper hrec W0 hk
  have h2 := hu (k + W0.length) (by omega) v hres
  rw [← h2, ← h1] at hs0
  obtain ⟨p, hp, hps⟩ := Finset.mem_image.mp hs0
  obtain ⟨w, hw, rfl⟩ := mem_reach.mp hp
  obtain ⟨Z, hZ, hZw⟩ := exists_bw w
  rw [hw] at hZ hZw
  refine ⟨Z, hZ, ?_⟩
  rw [hZw, List.append_assoc, runFrom_append]
  exact hps

/-- Closure: a word read from the recurrent state of the right length
class lands in the minimal-rank image. -/
lemma land_in_image (A : DFA σ) {n0 N0 n1 : ℕ}
    (hper : ∀ n ≥ n0, ∀ k : ℕ, ∀ p : σ, reach A (n + k * N0) p = reach A n p) (hn1 : n0 ≤ n1)
    (e : σ) (u Y : List Bool) (hY : n0 ≤ Y.length) (hres : Y.length % N0 = n1 % N0) :
    runFrom A e (Y ++ u) ∈ img A (reach A n1 e) u := by
  rw [runFrom_append]
  apply Finset.mem_image.mpr
  refine ⟨runFrom A e Y, ?_, rfl⟩
  rw [← reach_congr A hper hY hn1 hres]
  exact mem_reach.mpr ⟨Y, rfl, rfl⟩

end Steering

lemma exists_good_mem {St B1 B2 B3 : Finset ℕ}
    (h : (B1.card : ℝ) + B2.card + B3.card < St.card) :
    ∃ z ∈ St, z ∉ B1 ∧ z ∉ B2 ∧ z ∉ B3 := by
  by_contra hno
  push Not at hno
  have hsub : St ⊆ B1 ∪ B2 ∪ B3 := by
    intro z hz
    by_cases h1 : z ∈ B1
    · exact Finset.mem_union_left _ (Finset.mem_union_left _ h1)
    by_cases h2 : z ∈ B2
    · exact Finset.mem_union_left _ (Finset.mem_union_right _ h2)
    exact Finset.mem_union_right _ (hno z hz h1 h2)
  have hc := Finset.card_le_card hsub
  have h12 := Finset.card_union_le (B1 ∪ B2) B3
  have h1' := Finset.card_union_le B1 B2
  have : (St.card : ℝ) ≤ B1.card + B2.card + B3.card := by exact_mod_cast (by omega)
  linarith

lemma card_filter_comp_le {Z m : ℕ} (f : ℕ → ℕ) (hf : ∀ z < Z, f z < 2 ^ m)
    (hinj : ∀ z < Z, ∀ z' < Z, f z = f z' → z = z') (Pr : ℕ → Prop) [DecidablePred Pr] :
    ((Finset.range Z).filter fun z => Pr (f z)).card ≤
      ((Finset.range (2 ^ m)).filter Pr).card := by
  apply Finset.card_le_card_of_injOn f
  · intro z hz
    simp only [Finset.coe_filter, Finset.mem_range, Set.mem_ofPred_eq] at hz ⊢
    exact ⟨hf z hz.1, hz.2⟩
  · intro z hz z' hz' h
    simp only [Finset.coe_filter, Finset.mem_range, Set.mem_ofPred_eq] at hz hz'
    exact hinj z hz.1 z' hz'.1 h

/-- The ratio of binary lengths. -/
lemma length_ratio {d F : ℕ} (h2F : 2 ^ F ≤ 3 ^ d) (h3F : 3 ^ d < 2 ^ (F + 1)) {ε : ℝ}
    (hε : 0 < ε) {Lx Ly Cr : ℝ} (hCr : 0 ≤ Cr) (hLx0 : 0 ≤ Lx) (hLx : Lx ≤ F + d + Cr)
    (hLy : 2 * F + 2 ≤ Ly) (hd : 2 * Cr ≤ ε * d) :
    (q0 - ε) * Lx ≤ Ly := by
  set θ := Real.logb 2 3 with hθ
  have hθ1 : 1 < θ := by
    rw [hθ, Real.lt_logb_iff_rpow_lt (by norm_num) (by norm_num)]
    norm_num
  have hFlo : (F : ℝ) ≤ d * θ := by
    have h : ((2 : ℕ) ^ F : ℝ) ≤ ((3 : ℕ) ^ d : ℝ) := by exact_mod_cast h2F
    push_cast at h
    have := Real.logb_le_logb_of_le (b := 2) (by norm_num) (by positivity) h
    rwa [Real.logb_pow, Real.logb_pow, Real.logb_self_eq_one (by norm_num), mul_one] at this
  have hFhi : (d : ℝ) * θ < F + 1 := by
    have h : ((3 : ℕ) ^ d : ℝ) < ((2 : ℕ) ^ (F + 1) : ℝ) := by exact_mod_cast h3F
    push_cast at h
    have := Real.logb_lt_logb (b := 2) (by norm_num) (by positivity) h
    rw [Real.logb_pow, Real.logb_pow, Real.logb_self_eq_one (by norm_num), mul_one] at this
    push_cast at this
    exact this
  have hq0 : q0 * (1 + θ) = 2 * θ := by
    unfold q0; rw [← hθ]; field_simp
  have hq02 : q0 ≤ 2 := by
    unfold q0; rw [← hθ, div_le_iff₀ (by linarith)]; linarith
  rcases le_or_gt (q0 - ε) 0 with hneg | hpos
  · have : (q0 - ε) * Lx ≤ 0 := mul_nonpos_of_nonpos_of_nonneg hneg hLx0
    have : (0 : ℝ) ≤ Ly := by have : (0 : ℝ) ≤ F := Nat.cast_nonneg _; linarith
    linarith
  · have hd0 : (0 : ℝ) ≤ d := Nat.cast_nonneg _
    calc (q0 - ε) * Lx ≤ (q0 - ε) * (d * θ + d + Cr) := by
          apply mul_le_mul_of_nonneg_left _ hpos.le; linarith
      _ = 2 * θ * d - ε * (1 + θ) * d + (q0 - ε) * Cr := by
          have : (q0 - ε) * (d * θ + d + Cr) = q0 * (1 + θ) * d - ε * (1 + θ) * d + (q0 - ε) * Cr := by
            ring
          rw [this, hq0]
      _ ≤ 2 * θ * d := by
          have h1 : ε * d ≤ ε * (1 + θ) * d := by
            have : ε * d * 1 ≤ ε * d * (1 + θ) := by
              apply mul_le_mul_of_nonneg_left (by linarith) (by positivity)
            linarith
          have h2 : (q0 - ε) * Cr ≤ 2 * Cr := by
            apply mul_le_mul_of_nonneg_right (by linarith) hCr
          linarith
      _ ≤ Ly := by linarith

open Classical in
set_option maxHeartbeats 1000000 in
/-- The witnesses for one source state and one size bound. -/
lemma witness {σ : Type} [Fintype σ] (A : DFA σ) {H : ℕ} (hH : 1 ≤ H) {δ η ε : ℝ}
    (hδ : 0 < δ) (hη : 0 < η) (hε : 0 < ε) {n0 N0 : ℕ} (hN0 : 1 ≤ N0)
    (hper : ∀ n ≥ n0, ∀ k : ℕ, ∀ p : σ, reach A (n + k * N0) p = reach A n p)
    {π : List Bool}
    (hrec : ∀ w : List Bool, ∃ w' : List Bool, runFrom A (A.run π) (w ++ w') = A.run π)
    {n1 : ℕ} (hn1 : n0 ≤ n1) {u : List Bool}
    (hu : ∀ n, n0 ≤ n → ∀ v : List Bool, (n + v.length) % N0 = n1 % N0 →
      img A (reach A n (A.run π)) (v ++ u) = img A (reach A n1 (A.run π)) u)
    {t : ℕ} (ht : 1 ≤ t) (htq : (3 : ℝ) / 3 ^ t ≤ δ * ph H * η / 16)
    {n' r' : ℕ} (hn' : 1 ≤ n') (hr'q : r' < 3 ^ t) (hr'1 : r' * 2 ^ n' % 3 ^ t = 1)
    {f1 f2 : List Bool}
    (hf : Dw t r' (n' - 1) ++ [false] ++ List.replicate t true = f1 ++ u ++ f2)
    {s0 : σ} (hs0 : s0 ∈ img A (reach A n1 (A.run π)) u) (N : ℕ) :
    ∃ x y K : ℕ, N ≤ x ∧ N ≤ y ∧ Odd x ∧ Odd y ∧ Joined x t K y ∧
      A.run (binTail x) = runFrom A s0 f2 ∧
      (∃ s1 ∈ img A (reach A n1 (A.run π)) u, A.run (binTail y) = runFrom A s1 f2) ∧
      IsFair H δ η (binTail x) ∧ IsFair H δ η (binTail y) ∧
      (q0 - ε) * binLength x ≤ binLength y := by
  set e := A.run π with he
  have hq0 : 0 < 3 ^ t := by positivity
  set R := n' + t with hR
  set f := Dw t r' (n' - 1) ++ [false] ++ List.replicate t true with hfdef
  have hflen : f.length = R := by simp [hfdef, hR]; omega
  set c0 := δ * ph H with hc0
  have hc0p : 0 < c0 := mul_pos hδ (ph_pos H)
  set κ := c0 * η with hκ
  have hκ0 : 0 < κ := mul_pos hc0p hη
  set ε0 := κ / 32 with hε0
  have hε00 : 0 < ε0 := by positivity
  set k := n0 with hk
  set B' := lead π with hB'
  have hB'1 : 1 ≤ B' := one_le_lead π
  set B := 2 * B' with hB
  have hBt : binTail B = π ++ [false] := by
    have := binTail_two_pow_mul_add (b := 1) (x := B') (y := 0) hB'1 (by norm_num)
    rw [pow_one, add_zero, hB', binTail_lead, bw_one_zero] at this
    rw [hB]; exact this
  obtain ⟨m0, hm0⟩ := random_fair hH hε00 (c := 1 / (8 * 2 ^ k)) (by positivity)
  set P := 2 * 3 ^ (t - 1) with hP
  set Cx : ℝ := π.length + 1 + 2 * R + 2 * P + 7 * H + c0 * H with hCx
  set Cy : ℝ := π.length + R + 4 * H + c0 * H with hCy
  set Cr : ℝ := π.length + N0 + R + 3 with hCr
  set Dbig := t + n' + m0 + k + N + 1 + ⌈2 * Cx / κ⌉₊ + ⌈2 * Cy / κ⌉₊ + ⌈2 * Cr / ε⌉₊ with hDbig
  obtain ⟨d, F, hdD, hdF, hFd, h2F, h3F, hmant⟩ := exists_good_d hN0 B Dbig
  set K := d - t with hK
  have hdK : d = K + t := by omega
  obtain ⟨c1, hc1, hc1N, hc1res⟩ :=
    exists_shift hN0 (2 * F + 1 + f1.length) (n1 % N0) (Nat.mod_lt _ (by omega))
  set m' := F + c1 with hm'
  -- largeness of `d`
  have hdt : t + n' ≤ d := by omega
  have hdm0 : m0 ≤ d := by omega
  have hdk : k ≤ d := by omega
  have hdN : N + 1 ≤ d := by omega
  have hdCx : 2 * Cx / κ ≤ d := by
    have : ⌈2 * Cx / κ⌉₊ ≤ d := by omega
    exact (Nat.le_ceil _).trans (by exact_mod_cast this)
  have hdCy : 2 * Cy / κ ≤ d := by
    have : ⌈2 * Cy / κ⌉₊ ≤ d := by omega
    exact (Nat.le_ceil _).trans (by exact_mod_cast this)
  have hdCr : 2 * Cr / ε ≤ d := by
    have : ⌈2 * Cr / ε⌉₊ ≤ d := by omega
    exact (Nat.le_ceil _).trans (by exact_mod_cast this)
  -- the residue `ρ = 2^(-(K+1))` modulo `3^t`
  have hPt : 1 ≤ P := by
    rw [hP]; have := Nat.one_le_pow (t - 1) 3 (by norm_num); omega
  have h2P : 1 ≡ 2 ^ P [MOD 3 ^ t] :=
    (Nat.modEq_iff_dvd' Nat.one_le_two_pow).mpr (three_pow_dvd_two_pow_per ht)
  set ρ := 1 * 2 ^ ((P - 1) * (K + 1)) % 3 ^ t with hρ
  have hρq : ρ < 3 ^ t := Nat.mod_lt _ hq0
  have hρ3 : ¬ 3 ∣ ρ := by
    have := mod_mem_units3 (r := 1) (k := (P - 1) * (K + 1)) ht (by norm_num)
    simp only [units3, Finset.mem_filter] at this
    exact this.2
  have hρ1 : ρ * 2 ^ (K + 1) % 3 ^ t = 1 := by
    have h1 : ρ * 2 ^ (K + 1) ≡ 2 ^ ((P - 1) * (K + 1)) * 2 ^ (K + 1) [MOD 3 ^ t] := by
      apply Nat.ModEq.mul_right
      rw [hρ, one_mul]; exact Nat.mod_modEq _ _
    have h2 : 2 ^ ((P - 1) * (K + 1)) * 2 ^ (K + 1) = (2 ^ P) ^ (K + 1) := by
      rw [← pow_add, ← pow_mul]; congr 1
      rw [show P = (P - 1) + 1 from by omega, Nat.add_mul, one_mul, Nat.add_sub_cancel]
    rw [h2] at h1
    have h3 := h1.trans (h2P.pow (K + 1)).symm
    rw [one_pow] at h3
    rw [h3, Nat.mod_eq_of_lt (by
      calc 1 < 3 := by norm_num
        _ ≤ 3 ^ t := Nat.le_self_pow (by omega) 3)]
  have hr'id : ρ * 2 ^ (K + 1 - n') % 3 ^ t = r' := by
    have hcop : Nat.gcd (3 ^ t) (2 ^ n') = 1 := by
      have := coprime_three_pow (t := t) (not_three_dvd_mul_two_pow (r := 1) (k := n') (by norm_num))
      rw [one_mul] at this; exact this
    have h1 : ρ * 2 ^ (K + 1 - n') * 2 ^ n' ≡ r' * 2 ^ n' [MOD 3 ^ t] := by
      rw [mul_assoc, ← pow_add, show K + 1 - n' + n' = K + 1 from by omega]
      show _ % _ = _ % _
      rw [hρ1, hr'1]
    have h2 := Nat.ModEq.cancel_right_of_coprime hcop h1
    rw [h2, Nat.mod_eq_of_lt hr'q]
  -- the low bits `g` of `Q0`
  obtain ⟨g, hgR, hgmod⟩ := exists_g R (3 ^ d) (ρ * 3 ^ K) (bval f + 1) (Odd.pow (by decide))
  -- the numbers along the construction
  obtain ⟨Q0, hQ0⟩ : ∃ Q0 : ℕ → ℕ, ∀ z, Q0 z = 2 ^ R * (2 ^ m' * B + z) + g := ⟨_, fun _ => rfl⟩
  obtain ⟨cv, hcv⟩ : ∃ cv : ℕ → ℕ, ∀ z, cv z = Q0 z * 2 ^ (K + 1) + ρ * 2 ^ (K + 1) / 3 ^ t :=
    ⟨_, fun _ => rfl⟩
  obtain ⟨av, hav⟩ : ∃ av : ℕ → ℕ, ∀ z, av z = 3 ^ t * Q0 z + ρ := ⟨_, fun _ => rfl⟩
  obtain ⟨xv, hxv⟩ : ∃ xv : ℕ → ℕ, ∀ z, xv z = 2 ^ t * cv z - 1 := ⟨_, fun _ => rfl⟩
  obtain ⟨yv, hyv⟩ : ∃ yv : ℕ → ℕ, ∀ z, yv z = 3 ^ K * av z - 1 := ⟨_, fun _ => rfl⟩
  have hq3 : 3 ^ K * 3 ^ t = 3 ^ d := by rw [← pow_add, hdK]
  have hρ0 : 1 ≤ ρ := by
    rcases Nat.eq_zero_or_pos ρ with h | h
    · rw [h, zero_mul, Nat.zero_mod] at hρ1; omega
    · exact h
  have hB1 : 1 ≤ B := by omega
  have hQ0ge : ∀ z, 2 ^ m' ≤ Q0 z := by
    intro z
    rw [hQ0]
    calc 2 ^ m' ≤ 2 ^ m' * B := Nat.le_mul_of_pos_right _ (by omega)
      _ ≤ 2 ^ m' * B + z := Nat.le_add_right _ _
      _ ≤ 2 ^ R * (2 ^ m' * B + z) := Nat.le_mul_of_pos_left _ (by positivity)
      _ ≤ _ := Nat.le_add_right _ _
  have hdm' : d < m' := by omega
  have hm'big : N + 1 ≤ 2 ^ m' := by
    have := Nat.lt_two_pow_self (n := m')
    omega
  -- `yv z + 1 = Q0 z 3^d + ρ 3^K`
  have hyv1 : ∀ z, yv z + 1 = Q0 z * 3 ^ d + ρ * 3 ^ K := by
    intro z
    rw [hyv, hav]
    have : 3 ^ K * (3 ^ t * Q0 z + ρ) = Q0 z * 3 ^ d + ρ * 3 ^ K := by rw [← hq3]; ring
    have : 1 ≤ ρ * 3 ^ K := Nat.one_le_iff_ne_zero.mpr (by positivity)
    omega
  -- `yv` is affine in `z`
  have hyaff : ∀ z, yv z = z * (2 ^ R * 3 ^ d) + yv 0 := by
    intro z
    have h1 := hyv1 z
    have h0 := hyv1 0
    rw [hQ0] at h1 h0
    have : (2 ^ R * (2 ^ m' * B + z) + g) * 3 ^ d =
        z * (2 ^ R * 3 ^ d) + (2 ^ R * (2 ^ m' * B + 0) + g) * 3 ^ d := by ring
    omega
  set E := (F + 1) + (m' + R) with hE
  have hBB : B' * 2 ^ E = B * 2 ^ (m' + R) * 2 ^ F := by
    rw [hE, hB, pow_add, pow_add, pow_add]; ring
  have hBB1 : (B' + 1) * 2 ^ E = (B + 2) * 2 ^ (m' + R) * 2 ^ F := by
    rw [hE, hB, pow_add, pow_add, pow_add]; ring
  -- `y` lies in the dyadic block of its leading word
  have hymem : ∀ z < 2 ^ m', B' * 2 ^ E ≤ yv z ∧ yv z < (B' + 1) * 2 ^ E := by
    intro z hz
    have h1 := hyv1 z
    have hQlo : B * 2 ^ (m' + R) ≤ Q0 z := by
      rw [hQ0, show 2 ^ (m' + R) = 2 ^ m' * 2 ^ R from pow_add 2 m' R]
      calc B * (2 ^ m' * 2 ^ R) = 2 ^ R * (2 ^ m' * B) := by ring
        _ ≤ 2 ^ R * (2 ^ m' * B + z) := Nat.mul_le_mul_left _ (Nat.le_add_right _ _)
        _ ≤ _ := Nat.le_add_right _ _
    have hQhi : Q0 z + 1 ≤ (B + 1) * 2 ^ (m' + R) := by
      rw [hQ0, show 2 ^ (m' + R) = 2 ^ m' * 2 ^ R from pow_add 2 m' R]
      have : g + 1 ≤ 2 ^ R := hgR
      have : z + 1 ≤ 2 ^ m' := hz
      calc 2 ^ R * (2 ^ m' * B + z) + g + 1 ≤ 2 ^ R * (2 ^ m' * B + z) + 2 ^ R := by omega
        _ = 2 ^ R * (2 ^ m' * B + (z + 1)) := by ring
        _ ≤ 2 ^ R * (2 ^ m' * B + 2 ^ m') := Nat.mul_le_mul_left _ (by omega)
        _ = (B + 1) * (2 ^ m' * 2 ^ R) := by ring
    have hρK : ρ * 3 ^ K < 3 ^ d := by
      rw [← hq3, mul_comm (3 ^ K)]
      exact Nat.mul_lt_mul_of_lt_of_le hρq le_rfl (by positivity)
    have hρK1 : 1 ≤ ρ * 3 ^ K := Nat.mul_le_mul hρ0 (Nat.one_le_pow _ _ (by norm_num))
    constructor
    · rw [hBB]
      calc B * 2 ^ (m' + R) * 2 ^ F ≤ Q0 z * 3 ^ d := Nat.mul_le_mul hQlo h2F
        _ ≤ yv z := by omega
    · rw [hBB1]
      have : yv z + 1 ≤ (Q0 z + 1) * 3 ^ d := by rw [h1, Nat.add_mul, one_mul]; omega
      calc yv z < (Q0 z + 1) * 3 ^ d := by omega
        _ ≤ (B + 1) * 2 ^ (m' + R) * 3 ^ d := Nat.mul_le_mul_right _ hQhi
        _ = 2 ^ (m' + R) * ((B + 1) * 3 ^ d) := by ring
        _ ≤ 2 ^ (m' + R) * ((B + 2) * 2 ^ F) := Nat.mul_le_mul_left _ hmant
        _ = (B + 2) * 2 ^ (m' + R) * 2 ^ F := by ring
  -- the low `R` bits of `y` spell `f`
  have hbvf : bval f < 2 ^ R := hflen ▸ bval_lt f
  have hymod : ∀ z, yv z % 2 ^ R = bval f := by
    intro z
    have h1 : (yv z + 1) % 2 ^ R = (bval f + 1) % 2 ^ R := by
      rw [hyv1, ← hgmod]
      have : Q0 z % 2 ^ R = g % 2 ^ R := by
        rw [hQ0, Nat.mul_add_mod]
      exact (Nat.ModEq.add_right _ (Nat.ModEq.mul_right _ this))
    have h2 : yv z ≡ bval f [MOD 2 ^ R] := Nat.ModEq.add_right_cancel' 1 h1
    rw [h2, Nat.mod_eq_of_lt hbvf]
  have hbwf : bw R (bval f) = f := by rw [← hflen]; exact bw_bval f
  -- the binary tails
  have hytail : ∀ z < 2 ^ m', binTail (yv z) = π ++ (bw (F + 1) (yv z % 2 ^ E / 2 ^ (m' + R)) ++
      bw m' (yv z / 2 ^ R % 2 ^ m') ++ f) := by
    intro z hz
    obtain ⟨h1, h2⟩ := hymem z hz
    rw [binTail_y hB'1 hE h1 h2, hymod, hbwf, hB', binTail_lead]
  have hxtail : ∀ z < 2 ^ m', binTail (xv z) =
      π ++ ([false] ++ (bw m' z ++ (bw R g ++ (Dw t ρ (K + 1 - n') ++ f)))) := by
    intro z hz
    rw [hxv, hcv, binTail_x hn' (by omega) hρq hρ1 (by have := hQ0ge z; have := Nat.one_le_two_pow (n := m'); omega),
      hr'id, hQ0, binTail_two_pow_mul_add (by have := Nat.le_mul_of_pos_left B (Nat.two_pow_pos m'); omega) hgR,
      binTail_two_pow_mul_add hB1 hz, hBt]
    simp only [List.append_assoc, hfdef]
  -- the Collatz segment
  have hjoin : ∀ z, Joined (xv z) t K (yv z) := by
    intro z
    rw [hxv, hyv]
    apply joined_of
    · rw [hcv]
      generalize ρ * 2 ^ (K + 1) / 3 ^ t = cl
      have := hQ0ge z
      have : m' ≥ 2 := by omega
      have : 4 ≤ 2 ^ m' := by
        calc 4 = 2 ^ 2 := by norm_num
          _ ≤ 2 ^ m' := Nat.pow_le_pow_right (by norm_num) (by omega)
      have : Q0 z ≤ Q0 z * 2 ^ (K + 1) := Nat.le_mul_of_pos_right _ (by positivity)
      omega
    · rw [hav]
      have := hQ0ge z
      have : m' ≥ 2 := by omega
      have : 4 ≤ 2 ^ m' := by
        calc 4 = 2 ^ 2 := by norm_num
          _ ≤ 2 ^ m' := Nat.pow_le_pow_right (by norm_num) (by omega)
      have : Q0 z ≤ 3 ^ t * Q0 z := Nat.le_mul_of_pos_left _ hq0
      omega
    · rw [hcv, hav]
      have hdm := Nat.div_add_mod (ρ * 2 ^ (K + 1)) (3 ^ t)
      rw [hρ1] at hdm
      calc 3 ^ t * (Q0 z * 2 ^ (K + 1) + ρ * 2 ^ (K + 1) / 3 ^ t) + 1 =
          3 ^ t * Q0 z * 2 ^ (K + 1) + (3 ^ t * (ρ * 2 ^ (K + 1) / 3 ^ t) + 1) := by ring
        _ = (3 ^ t * Q0 z + ρ) * 2 ^ (K + 1) := by rw [hdm]; ring
  -- steering
  have hkm : k ≤ m' := by omega
  set v := bw R g ++ (Dw t ρ (K + 1 - n') ++ f1) with hv
  have hsteer : ∀ W : ℕ, ∃ Z < 2 ^ k,
      runFrom A (runFrom A e ([false] ++ bw (m' - k) W)) (bw k Z ++ v ++ u) = s0 := by
    intro W
    apply steer A hN0 hper hrec hu hs0 _ _ le_rfl
    have e1 : k + ([false] ++ bw (m' - k) W).length + v.length =
        (F + c1 + d + 1 + f1.length) + 1 := by
      simp only [hv, List.length_append, List.length_cons, List.length_nil, length_bw, length_Dw]
      omega
    have e2 : 2 * F + 1 + f1.length + c1 = (F + c1 + d + 1 + f1.length) + (F - d) := by omega
    have hm : F - d ≡ 1 [MOD N0] := hFd
    calc (k + ([false] ++ bw (m' - k) W).length + v.length) % N0
        = ((F + c1 + d + 1 + f1.length) + 1) % N0 := by rw [e1]
      _ = ((F + c1 + d + 1 + f1.length) + (F - d)) % N0 := (Nat.ModEq.add_left _ hm).symm
      _ = n1 % N0 := by rw [← e2]; exact hc1res
  choose Zf hZf hZs using hsteer
  set St := (Finset.range (2 ^ (m' - k))).image fun W => 2 ^ k * W + Zf W with hSt
  have hStcard : St.card = 2 ^ (m' - k) := by
    rw [hSt, Finset.card_image_of_injOn, Finset.card_range]
    intro W _ W' _ h
    have h1 : (2 ^ k * W + Zf W) / 2 ^ k = W := by
      rw [add_comm, Nat.add_mul_div_left _ _ (by positivity), Nat.div_eq_of_lt (hZf W), zero_add]
    have h2 : (2 ^ k * W' + Zf W') / 2 ^ k = W' := by
      rw [add_comm, Nat.add_mul_div_left _ _ (by positivity), Nat.div_eq_of_lt (hZf W'), zero_add]
    simp only at h
    rw [← h1, ← h2, h]
  have hStlt : ∀ z ∈ St, z < 2 ^ m' := by
    intro z hz
    obtain ⟨W, hW, rfl⟩ := Finset.mem_image.mp hz
    rw [Finset.mem_range] at hW
    have := hZf W
    calc 2 ^ k * W + Zf W < 2 ^ k * W + 2 ^ k := by omega
      _ = 2 ^ k * (W + 1) := by ring
      _ ≤ 2 ^ k * 2 ^ (m' - k) := Nat.mul_le_mul_left _ hW
      _ = 2 ^ m' := by rw [← pow_add]; congr 1; omega
  have hStstate : ∀ z ∈ St, A.run (binTail (xv z)) = runFrom A s0 f2 := by
    intro z hz
    obtain ⟨W, hW, rfl⟩ := Finset.mem_image.mp hz
    rw [hxtail _ (hStlt _ hz)]
    have hbwz : bw m' (2 ^ k * W + Zf W) = bw (m' - k) W ++ bw k (Zf W) := by
      rw [← bw_append _ _ _ _ (hZf W)]; congr 1; omega
    have hrun : ∀ w : List Bool, A.run (π ++ w) = runFrom A e w := by
      intro w; show runFrom A A.start (π ++ w) = _; rw [runFrom_append]; rfl
    rw [hrun, hbwz, hf]
    have := hZs W
    rw [← this]
    simp only [hv, List.append_assoc, runFrom_append]
  -- counting the unfair choices
  set cc : ℝ := 1 / (8 * 2 ^ k) with hcc
  have hcc0 : 0 < cc := by positivity
  set bz := (Finset.range (2 ^ m')).filter fun z => ¬ AF H (bw m' z) (ε0 * m') with hbz
  set bl := (Finset.range (2 ^ m')).filter fun z =>
    ¬ AF H (bw m' (yv z / 2 ^ R % 2 ^ m')) (ε0 * m') with hbl
  set bh := (Finset.range (2 ^ m')).filter fun z =>
    ¬ AF H (bw (F + 1) (yv z % 2 ^ E / 2 ^ (m' + R))) (ε0 * ((F + 1 : ℕ) : ℝ)) with hbh
  have hcz : (bz.card : ℝ) ≤ cc * 2 ^ m' := hm0 m' (by omega)
  have hcl : (bl.card : ℝ) ≤ cc * 2 ^ m' := by
    refine le_trans ?_ (hm0 m' (by omega))
    have hdiv : ∀ z, yv z / 2 ^ R = z * 3 ^ d + yv 0 / 2 ^ R := by
      intro z
      rw [hyaff z, show z * (2 ^ R * 3 ^ d) = 2 ^ R * (z * 3 ^ d) from by ring, add_comm,
        Nat.add_mul_div_left _ _ (by positivity), add_comm]
    have hcop : Nat.gcd (2 ^ m') (3 ^ d) = 1 := Nat.Coprime.pow m' d (by norm_num)
    exact_mod_cast card_filter_comp_le (fun z => yv z / 2 ^ R % 2 ^ m')
      (fun z _ => Nat.mod_lt _ (by positivity))
      (fun z hz z' hz' h => by
        rw [hdiv z, hdiv z'] at h
        have h1 : z * 3 ^ d ≡ z' * 3 ^ d [MOD 2 ^ m'] := Nat.ModEq.add_right_cancel' _ h
        have h2 := Nat.ModEq.cancel_right_of_coprime hcop h1
        rwa [Nat.ModEq, Nat.mod_eq_of_lt hz, Nat.mod_eq_of_lt hz'] at h2)
      (fun v => ¬ AF H (bw m' v) (ε0 * m'))
  have hch : (bh.card : ℝ) ≤ (2 ^ c1 + 1) * (cc * 2 ^ (F + 1)) := by
    set badF := (Finset.range (2 ^ (F + 1))).filter fun v => ¬ AF H (bw (F + 1) v) (ε0 * ((F + 1 : ℕ) : ℝ))
    have hbadF : (badF.card : ℝ) ≤ cc * 2 ^ (F + 1) := hm0 (F + 1) (by omega)
    have hmaps : ∀ z ∈ bh, yv z % 2 ^ E / 2 ^ (m' + R) ∈ badF := by
      intro z hz
      simp only [hbh, Finset.mem_filter, Finset.mem_range] at hz
      simp only [badF, Finset.mem_filter, Finset.mem_range]
      refine ⟨?_, hz.2⟩
      rw [Nat.div_lt_iff_lt_mul (by positivity), ← pow_add, show F + 1 + (m' + R) = E from rfl]
      exact Nat.mod_lt _ (by positivity)
    have hfib : ∀ w ∈ badF, (bh.filter fun z => yv z % 2 ^ E / 2 ^ (m' + R) = w).card ≤ 2 ^ c1 + 1 := by
      intro w _
      have hsub : (bh.filter fun z => yv z % 2 ^ E / 2 ^ (m' + R) = w) ⊆
          (Finset.range (2 ^ m')).filter fun z =>
            (z * (2 ^ R * 3 ^ d) + yv 0) / 2 ^ (m' + R) = w + B' * 2 ^ (F + 1) := by
        intro z hz
        simp only [hbh, Finset.mem_filter, Finset.mem_range] at hz ⊢
        refine ⟨hz.1.1, ?_⟩
        rw [← hyaff z]
        obtain ⟨h1, h2⟩ := hymem z hz.1.1
        have hq : yv z / 2 ^ E = B' := Nat.div_eq_of_lt_le h1 h2
        have hsplit : yv z = 2 ^ (m' + R) * (2 ^ (F + 1) * B') + yv z % 2 ^ E := by
          rw [← mul_assoc, ← pow_add, show m' + R + (F + 1) = E from by omega]
          conv_lhs => rw [← Nat.div_add_mod (yv z) (2 ^ E), hq]
        conv_lhs => rw [hsplit]
        rw [Nat.mul_add_div (by positivity), hz.2]
        ring
      refine (Finset.card_le_card hsub).trans ((fiber_card _ _ _ _ _ (by positivity)
        (by positivity)).trans ?_)
      have : 2 ^ (m' + R) / (2 ^ R * 3 ^ d) ≤ 2 ^ c1 := by
        rw [show 2 ^ (m' + R) = 2 ^ R * 2 ^ m' from by rw [← pow_add, add_comm],
          Nat.mul_div_mul_left _ _ (by positivity)]
        apply Nat.div_le_of_le_mul
        rw [hm', pow_add]
        exact Nat.mul_le_mul_right _ h2F
      omega
    have h1 := Finset.card_le_mul_card_image_of_maps_to hmaps (2 ^ c1 + 1) hfib
    calc (bh.card : ℝ) ≤ ((2 ^ c1 + 1) * badF.card : ℕ) := by exact_mod_cast h1
      _ = (2 ^ c1 + 1) * (badF.card : ℝ) := by push_cast; ring
      _ ≤ (2 ^ c1 + 1) * (cc * 2 ^ (F + 1)) :=
          mul_le_mul_of_nonneg_left hbadF (by positivity)
  have htotal : (bz.card : ℝ) + bl.card + bh.card < St.card := by
    rw [hStcard]
    have h2m : (2 : ℝ) ^ (m' - k) * 2 ^ k = 2 ^ m' := by rw [← pow_add]; congr 1; omega
    have hF1 : (2 : ℝ) ^ (F + 1) ≤ 2 ^ m' :=
      pow_le_pow_right₀ (by norm_num) (by omega)
    have hc1F : (2 : ℝ) ^ c1 * 2 ^ (F + 1) = 2 * 2 ^ m' := by
      rw [← pow_add, hm']; ring
    have hbound : (bz.card : ℝ) + bl.card + bh.card ≤ 5 * cc * 2 ^ m' := by
      have : (2 ^ c1 + 1) * (cc * 2 ^ (F + 1)) ≤ 3 * cc * 2 ^ m' := by nlinarith
      linarith
    have hpk : (0 : ℝ) < 2 ^ k := by positivity
    have : 5 * cc * 2 ^ m' < (2 : ℝ) ^ (m' - k) := by
      rw [hcc, ← h2m]
      field_simp
      nlinarith [show (0 : ℝ) < 2 ^ (m' - k) from by positivity]
    push_cast
    linarith
  obtain ⟨z, hzSt, hzbz, hzbl, hzbh⟩ := exists_good_mem htotal
  have hzm := hStlt z hzSt
  simp only [hbz, hbl, hbh, Finset.mem_filter, Finset.mem_range, not_and, not_not] at hzbz hzbl hzbh
  have afz := hzbz hzm
  have afl := hzbl hzm
  have afh := hzbh hzm
  refine ⟨xv z, yv z, K, ?_, ?_, ?_, ?_, hjoin z, hStstate z hzSt, ?_, ?_, ?_, ?_⟩
  · -- `N ≤ x`
    rw [hxv, hcv]
    have := hQ0ge z
    have : Q0 z ≤ Q0 z * 2 ^ (K + 1) := Nat.le_mul_of_pos_right _ (by positivity)
    generalize ρ * 2 ^ (K + 1) / 3 ^ t = cl
    have : Q0 z * 2 ^ (K + 1) + cl ≤ 2 ^ t * (Q0 z * 2 ^ (K + 1) + cl) :=
      Nat.le_mul_of_pos_left _ (by positivity)
    omega
  · -- `N ≤ y`
    have h1 := (hymem z hzm).1
    have : 2 ^ m' ≤ 2 ^ E := Nat.pow_le_pow_right (by norm_num) (by omega)
    have : 2 ^ E ≤ B' * 2 ^ E := Nat.le_mul_of_pos_left _ (by omega)
    omega
  · -- `x` is odd
    rw [hxv]
    exact odd_two_pow_mul_sub_one ht (by
      rw [hcv]; have := hQ0ge z; have := Nat.one_le_two_pow (n := m')
      have : Q0 z ≤ Q0 z * 2 ^ (K + 1) := Nat.le_mul_of_pos_right _ (by positivity)
      generalize ρ * 2 ^ (K + 1) / 3 ^ t = cl
      omega)
  · -- `y` is odd: its last bit is the last bit of `f`
    rw [Nat.odd_iff, ← Nat.mod_mod_of_dvd (yv z) (dvd_pow_self 2 (by omega : R ≠ 0)), hymod]
    have hrep : List.replicate t true = List.replicate (t - 1) true ++ [true] := by
      rw [← List.replicate_succ', show t - 1 + 1 = t from by omega]
    rw [hfdef, hrep, ← List.append_assoc, bval_append_true]
    omega
  · -- the target state lies in `S`
    set Yw := bw (F + 1) (yv z % 2 ^ E / 2 ^ (m' + R)) ++ bw m' (yv z / 2 ^ R % 2 ^ m') with hYw
    have hlenY : (Yw ++ f1).length = 2 * F + 1 + f1.length + c1 := by
      simp only [hYw, List.length_append, length_bw]; omega
    refine ⟨runFrom A e ((Yw ++ f1) ++ u),
      land_in_image A hper hn1 e u (Yw ++ f1) (by rw [hlenY]; omega)
        (by rw [hlenY]; exact hc1res), ?_⟩
    rw [hytail z hzm, hf]
    show runFrom A A.start _ = _
    simp only [hYw, List.append_assoc, runFrom_append]
    rfl
  · -- fairness of `x`
    rw [hxtail z hzm]
    have a5 := Dw_AF ht hρ3 H (K + 1 - n')
    have chain := AF_append hH (AF_length H π) (AF_append hH (AF_length H [false])
      (AF_append hH afz (AF_append hH (AF_length H (bw R g))
        (AF_append hH a5 (AF_length H f)))))
    apply chain.isFair hH hδ
    simp only [List.length_append, List.length_cons, List.length_nil, length_bw, length_Dw, hflen]
    push_cast
    set T : ℝ := (m' : ℝ) + ((K + 1 - n' : ℕ) : ℝ) with hT
    have hT0 : (0 : ℝ) ≤ ((K + 1 - n' : ℕ) : ℝ) := Nat.cast_nonneg _
    have hDw : 3 * ((K + 1 - n' : ℕ) : ℝ) / 3 ^ t ≤ κ / 16 * ((K + 1 - n' : ℕ) : ℝ) := by
      have : 3 * ((K + 1 - n' : ℕ) : ℝ) / 3 ^ t = ((K + 1 - n' : ℕ) : ℝ) * (3 / 3 ^ t) := by ring
      rw [this, mul_comm (κ / 16)]
      exact mul_le_mul_of_nonneg_left (by rw [hκ, hc0]; linarith) hT0
    have hdT : (d : ℝ) ≤ T := by
      have : (d : ℝ) ≤ m' := by exact_mod_cast hdm'.le
      linarith
    have hCxd : Cx ≤ κ / 2 * d := by
      rw [div_le_iff₀ hκ0] at hdCx; linarith
    have hPr : ((P : ℕ) : ℝ) = 2 * 3 ^ (t - 1) := by rw [hP]; push_cast; ring
    have hRr : (R : ℝ) = n' + t := by rw [hR]; push_cast; ring
    have hlen : T ≤ (π.length : ℝ) + (1 + (m' + (R + ((K + 1 - n' : ℕ) + R)))) := by
      have : (0 : ℝ) ≤ π.length := Nat.cast_nonneg _
      have : (0 : ℝ) ≤ R := Nat.cast_nonneg _
      linarith
    have hm'0 : (0 : ℝ) ≤ m' := Nat.cast_nonneg _
    have hgoal : δ * ph H * (η * ((π.length : ℝ) + (1 + (m' + (R + ((K + 1 - n' : ℕ) + R)))))) =
        κ * ((π.length : ℝ) + (1 + (m' + (R + ((K + 1 - n' : ℕ) + R))))) := by
      rw [hκ, hc0]; ring
    rw [hgoal]
    have hε0m : ε0 * m' ≤ κ / 16 * m' := by
      rw [hε0]; apply mul_le_mul_of_nonneg_right _ hm'0; linarith
    rw [hCx] at hCxd
    rw [hPr] at hCxd
    nlinarith
  · -- fairness of `y`
    rw [hytail z hzm]
    have chain := AF_append hH (AF_length H π) (AF_append hH afh (AF_append hH afl (AF_length H f)))
    simp only [List.append_assoc]
    apply chain.isFair hH hδ
    simp only [List.length_append, length_bw, hflen]
    push_cast
    have hCyd : Cy ≤ κ / 2 * d := by
      rw [div_le_iff₀ hκ0] at hdCy; linarith
    have hdT : (d : ℝ) ≤ (F : ℝ) + 1 + m' := by
      have : (d : ℝ) ≤ m' := by exact_mod_cast hdm'.le
      have : (0 : ℝ) ≤ F := Nat.cast_nonneg _
      linarith
    have hgoal : δ * ph H * (η * ((π.length : ℝ) + ((F + 1) + (m' + R)))) =
        κ * ((π.length : ℝ) + ((F + 1) + (m' + R))) := by
      rw [hκ, hc0]; ring
    rw [hgoal]
    have hm'0 : (0 : ℝ) ≤ m' := Nat.cast_nonneg _
    have : (0 : ℝ) ≤ π.length := Nat.cast_nonneg _
    have : (0 : ℝ) ≤ R := Nat.cast_nonneg _
    rw [hCy] at hCyd
    nlinarith
  · -- the length ratio
    have hLx : (binLength (xv z) : ℝ) = (π.length : ℝ) + (m' + R + ((K + 1 - n' : ℕ) + R)) + 2 := by
      rw [binLength, ← length_binTail, hxtail z hzm]
      simp only [List.length_append, List.length_cons, List.length_nil, length_bw, length_Dw, hflen]
      push_cast; ring
    have hLy : (binLength (yv z) : ℝ) = (π.length : ℝ) + ((F + 1) + (m' + R)) + 1 := by
      rw [binLength, ← length_binTail, hytail z hzm]
      simp only [List.length_append, length_bw, hflen]
      push_cast; ring
    rw [hLx, hLy]
    have hCr0 : 0 ≤ Cr := by rw [hCr]; positivity
    apply length_ratio h2F h3F hε hCr0 (by positivity)
    · have e1 : ((K + 1 - n' : ℕ) : ℝ) + R = d + 1 := by
        rw [hR]
        have : K + 1 - n' + (n' + t) = d + 1 := by omega
        exact_mod_cast this
      have : (c1 : ℝ) ≤ N0 := by exact_mod_cast hc1N
      rw [hm', hCr]
      push_cast
      linarith
    · rw [hm']; push_cast
      have : (0 : ℝ) ≤ π.length := Nat.cast_nonneg _
      have : (0 : ℝ) ≤ c1 := Nat.cast_nonneg _
      have : (0 : ℝ) ≤ R := Nat.cast_nonneg _
      linarith
    · rw [div_le_iff₀ hε] at hdCr; linarith

/-- `2^((P-1) n) mod 3^t` inverts `2^n` modulo `3^t`, `P = 2 * 3^(t-1)`. -/
lemma two_pow_inv {t : ℕ} (ht : 1 ≤ t) (n : ℕ) :
    1 * 2 ^ ((2 * 3 ^ (t - 1) - 1) * n) % 3 ^ t * 2 ^ n % 3 ^ t = 1 := by
  set P := 2 * 3 ^ (t - 1) with hP
  have hPt : 1 ≤ P := by
    rw [hP]; have := Nat.one_le_pow (t - 1) 3 (by norm_num); omega
  have h2P : 1 ≡ 2 ^ P [MOD 3 ^ t] :=
    (Nat.modEq_iff_dvd' Nat.one_le_two_pow).mpr (three_pow_dvd_two_pow_per ht)
  have h1 : 1 * 2 ^ ((P - 1) * n) % 3 ^ t * 2 ^ n ≡ 2 ^ ((P - 1) * n) * 2 ^ n [MOD 3 ^ t] := by
    apply Nat.ModEq.mul_right
    rw [one_mul]; exact Nat.mod_modEq _ _
  have h2 : 2 ^ ((P - 1) * n) * 2 ^ n = (2 ^ P) ^ n := by
    rw [← pow_add, ← pow_mul]; congr 1
    rw [show P = (P - 1) + 1 from by omega, Nat.add_mul, one_mul, Nat.add_sub_cancel]
  rw [h2] at h1
  have h3 := h1.trans (h2P.pow n).symm
  rw [one_pow] at h3
  rw [h3, Nat.mod_eq_of_lt (by
    calc 1 < 3 := by norm_num
      _ ≤ 3 ^ t := Nat.le_self_pow (by omega) 3)]

theorem claim : statement := by
  intro σ _ A H hH δ η ε hδ hη _ hε
  classical
  obtain ⟨n0, N0, hN0, hper⟩ := reach_periodic A
  obtain ⟨π, hrec⟩ := exists_recurrent A
  obtain ⟨n1, hn1, u, hu⟩ := min_rank A hper (A.run π)
  -- the number of leading odd steps
  set κ := δ * ph H * η with hκ
  have hκ0 : 0 < κ := by have := ph_pos H; positivity
  obtain ⟨t', ht'⟩ := pow_unbounded_of_one_lt ((3 : ℝ) * 2 ^ u.length + 48 / κ)
    (by norm_num : (1 : ℝ) < 3)
  set t := t' + 1 with htdef
  have ht : 1 ≤ t := by omega
  have h3t : (3 : ℝ) * 2 ^ u.length + 48 / κ < 3 ^ t :=
    ht'.trans (pow_lt_pow_right₀ (by norm_num) (by omega))
  have h48 : 0 ≤ 48 / κ := by positivity
  have h2u : (0 : ℝ) ≤ 3 * 2 ^ u.length := by positivity
  have htq : (3 : ℝ) / 3 ^ t ≤ δ * ph H * η / 16 := by
    rw [div_le_iff₀ (by positivity), ← hκ]
    have : 48 / κ < 3 ^ t := by linarith
    rw [div_lt_iff₀ hκ0] at this
    linarith
  have hqu : 3 * 2 ^ u.length < 3 ^ t := by
    have : (3 : ℝ) * 2 ^ u.length < 3 ^ t := by linarith
    exact_mod_cast this
  -- the fixed suffix `f = f1 u f2`
  set P := 2 * 3 ^ (t - 1) with hP
  set n' := P + u.length + 2 with hn'
  set r' := 1 * 2 ^ ((P - 1) * n') % 3 ^ t with hr'
  have hr'q : r' < 3 ^ t := Nat.mod_lt _ (by positivity)
  have hr'3 : ¬ 3 ∣ r' := by
    have := mod_mem_units3 (r := 1) (k := (P - 1) * n') ht (by norm_num)
    simp only [units3, Finset.mem_filter] at this
    exact this.2
  have hr'1 : r' * 2 ^ n' % 3 ^ t = 1 := two_pow_inv ht n'
  obtain ⟨k0, _, hocc⟩ := Dw_occ ht hr'3 u hqu (n := n' - 1) (by omega)
  set fw := Dw t r' (n' - 1) with hfw
  set f1 := fw.take k0 with hf1
  set f2 := fw.drop (k0 + u.length) ++ [false] ++ List.replicate t true with hf2
  have hf : fw ++ [false] ++ List.replicate t true = f1 ++ u ++ f2 := by
    have hsplit : fw = f1 ++ u ++ fw.drop (k0 + u.length) := by
      conv_lhs => rw [← List.take_append_drop k0 fw,
        ← List.take_append_drop u.length (fw.drop k0)]
      rw [hocc, List.drop_drop, hf1, List.append_assoc]
    conv_lhs => rw [hsplit]
    simp only [hf2, List.append_assoc]
  refine ⟨t, ht, {s | ∃ s0 ∈ img A (reach A n1 (A.run π)) u, runFrom A s0 f2 = s}, ?_, ?_⟩
  · refine ⟨runFrom A (runFrom A (runFrom A (A.run π) (List.replicate n1 false)) u) f2,
      runFrom A (runFrom A (A.run π) (List.replicate n1 false)) u, ?_, rfl⟩
    exact Finset.mem_image.mpr
      ⟨_, mem_reach.mpr ⟨List.replicate n1 false, by simp, rfl⟩, rfl⟩
  · rintro s ⟨s0, hs0, rfl⟩ N
    obtain ⟨x, y, K, hx, hy, hxo, hyo, hj, hxs, ⟨s1, hs1, hys⟩, hfx, hfy, hr⟩ :=
      witness A hH hδ hη hε hN0 hper hrec hn1 hu ht htq (by omega) hr'q hr'1 hf hs0 N
    exact ⟨x, y, K, hx, hy, hxo, hyo, hj, hxs, ⟨s1, hs1, hys.symm⟩, hfx, hfy, hr⟩

end Collatz.L5348
