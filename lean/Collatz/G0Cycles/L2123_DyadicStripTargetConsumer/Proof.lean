/-
Collatz/G0Cycles/L2123_DyadicStripTargetConsumer/Proof.lean -- proof of
claim L2123.

Wiki claim: wiki/theory/g0_cycles/L2123_dyadic_strip_target_consumer (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Generic periodic forced recurrence `2^w_i z_(i+1) = 3 z_i + f_i`: the
  unrolling identity (`unroll`), the closed form `D z_i = num_i`
  (`closed_form`), the numerator recurrence (`num_rec`) and from them
  existence, uniqueness and positivity of the periodic solution
  (`exists_solution`, `solution_unique`, `solution_pos`).
* The strip S and the target `y` are two instances (`Setup.exists_S`,
  `Setup.exists_target`); the strip bound `0 < 2^q y < S` is positivity of
  the periodic difference, whose forcing is `d (1 + 2^H - 2^q)`
  (`Setup.strip_bound`).
* Ordinary integrality: `D y_0` is the numerator, `2^q_0 * numZ` is the
  card's sum (`numZ_mul`); odd `D` makes the divisibility equivalent to
  `D ∣ numZ`, and an odd denominator that is also dyadic is trivial
  (`int_of_coprime`), so all `y_i` are integers, odd, with exact
  valuations (`ordinary_iff`).
* Fixed points: an ordinary target gives a closed edge path
  (`target_return`); a fixed point, extended periodically, gives heights
  `q_i = v2(R_i)`, the exponents `v_i` and the target (`return_target`);
  the valuation fixes the heights (`heights_inj`).
* The source gives two edge paths `R`, `T = S - R` that exchange at `t`
  (`srcR_edge`, `srcT_edge`, `src_two_cycle`).
* At unit forcing the numerator-difference bound makes `F_i` monotone when
  `α_i ≥ H_i` (`edge_mono`), so the return is monotone and cannot exchange
  two ordered values (`return_mono`, `claim_aux`).
-/
import Collatz.G0Cycles.L2123_DyadicStripTargetConsumer.Statement

namespace Collatz.L2123

open Finset

/-! ### Generic periodic forced recurrence -/

/-- Prefix sum of the exponent word `w` from phase `i`. -/
def pre (w : ℕ → ℕ) (i j : ℕ) : ℕ := ∑ k ∈ range j, w (i + k)

/-- The numerator of the periodic solution at phase `i`. -/
def num (t : ℕ) (w : ℕ → ℕ) (f : ℕ → ℚ) (i : ℕ) : ℚ :=
  ∑ j ∈ range t, (3 : ℚ) ^ (t - 1 - j) * 2 ^ pre w i j * f (i + j)

lemma pre_succ_left (w : ℕ → ℕ) (i j : ℕ) : pre w i (j + 1) = w i + pre w (i + 1) j := by
  unfold pre
  rw [Finset.sum_range_succ']
  simp only [Nat.add_zero, add_comm, Nat.add_left_comm]

lemma pre_period (w : ℕ → ℕ) (t a : ℕ) (hw : Function.Periodic w t)
    (ha : ∑ k ∈ range t, w k = a) (i : ℕ) : pre w i t = a := by
  induction i with
  | zero => simpa [pre] using ha
  | succ i ih =>
    have h1 := pre_succ_left w i t
    have h2 : pre w i (t + 1) = pre w i t + w (i + t) := by
      unfold pre; rw [Finset.sum_range_succ]
    have h3 := hw i
    omega

lemma unroll (w : ℕ → ℕ) (f : ℕ → ℚ) (z : ℕ → ℚ)
    (hz : ∀ i, (2 : ℚ) ^ w i * z (i + 1) = 3 * z i + f i) (i n : ℕ) :
    (2 : ℚ) ^ pre w i n * z (i + n) =
      3 ^ n * z i + ∑ j ∈ range n, (3 : ℚ) ^ (n - 1 - j) * 2 ^ pre w i j * f (i + j) := by
  induction n with
  | zero => simp [pre]
  | succ n ih =>
    have e1 : pre w i (n + 1) = pre w i n + w (i + n) := by
      unfold pre; rw [Finset.sum_range_succ]
    have e2 := hz (i + n)
    have hsum : ∑ j ∈ range n, (3 : ℚ) ^ (n + 1 - 1 - j) * 2 ^ pre w i j * f (i + j)
        = 3 * ∑ j ∈ range n, (3 : ℚ) ^ (n - 1 - j) * 2 ^ pre w i j * f (i + j) := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun j hj => ?_
      have hj' := Finset.mem_range.1 hj
      rw [show n + 1 - 1 - j = (n - 1 - j) + 1 by omega, pow_succ]
      ring
    rw [Finset.sum_range_succ, hsum, e1, show i + (n + 1) = i + n + 1 by ring]
    calc (2 : ℚ) ^ (pre w i n + w (i + n)) * z (i + n + 1)
        = 2 ^ pre w i n * (2 ^ w (i + n) * z (i + n + 1)) := by ring
      _ = 3 * (2 ^ pre w i n * z (i + n)) + 2 ^ pre w i n * f (i + n) := by rw [e2]; ring
      _ = _ := by rw [ih]; simp; ring
section generic

variable {t a : ℕ} {w : ℕ → ℕ} {f z : ℕ → ℚ}

lemma closed_form (hw : Function.Periodic w t) (hsum : ∑ k ∈ range t, w k = a)
    (hzp : Function.Periodic z t)
    (hz : ∀ i, (2 : ℚ) ^ w i * z (i + 1) = 3 * z i + f i) (i : ℕ) :
    ((2 : ℚ) ^ a - 3 ^ t) * z i = num t w f i := by
  have h := unroll w f z hz i t
  rw [pre_period w t a hw hsum i, hzp i] at h
  unfold num
  linarith

lemma num_pos (ht : 0 < t) (hf : ∀ i, 0 < f i) (i : ℕ) : 0 < num t w f i := by
  unfold num
  exact Finset.sum_pos (fun j _ => by have := hf (i + j); positivity)
    (Finset.nonempty_range_iff.2 ht.ne')

lemma num_period (hw : Function.Periodic w t) (hf : Function.Periodic f t) (i : ℕ) :
    num t w f (i + t) = num t w f i := by
  have hp : ∀ j, pre w (i + t) j = pre w i j := by
    intro j
    unfold pre
    exact Finset.sum_congr rfl fun k _ => by rw [add_right_comm]; exact hw _
  unfold num
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [hp, add_right_comm, hf]

lemma num_rec (hw : Function.Periodic w t) (hsum : ∑ k ∈ range t, w k = a)
    (hf : Function.Periodic f t) (i : ℕ) :
    (2 : ℚ) ^ w i * num t w f (i + 1) = 3 * num t w f i + ((2 : ℚ) ^ a - 3 ^ t) * f i := by
  set u : ℕ → ℚ := fun j => (3 : ℚ) ^ (t - j) * 2 ^ pre w i j * f (i + j) with hu
  have h1 : (2 : ℚ) ^ w i * num t w f (i + 1) = ∑ j ∈ range t, u (j + 1) := by
    unfold num
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [hu]
    simp only
    rw [pre_succ_left, show i + (j + 1) = i + 1 + j by ring, show t - (j + 1) = t - 1 - j by omega,
      pow_add]
    ring
  have h2 : 3 * num t w f i = ∑ j ∈ range t, u j := by
    unfold num
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun j hj => ?_
    have := Finset.mem_range.1 hj
    rw [hu]
    simp only
    rw [show t - j = (t - 1 - j) + 1 by omega, pow_succ]
    ring
  have h3 : ∑ j ∈ range t, u (j + 1) + u 0 = ∑ j ∈ range t, u j + u t := by
    have := Finset.sum_range_succ' u t
    rw [Finset.sum_range_succ] at this
    exact this.symm
  have hu0 : u 0 = 3 ^ t * f i := by simp [hu, pre]
  have hut : u t = 2 ^ a * f i := by
    simp only [hu, Nat.sub_self, pow_zero, one_mul, pre_period w t a hw hsum i, hf i]
  rw [h1, h2]
  rw [hu0, hut] at h3
  linarith

lemma exists_solution (hw : Function.Periodic w t) (hsum : ∑ k ∈ range t, w k = a)
    (hf : Function.Periodic f t) (hD : 3 ^ t < 2 ^ a) :
    ∃ z : ℕ → ℚ, Function.Periodic z t ∧ ∀ i, (2 : ℚ) ^ w i * z (i + 1) = 3 * z i + f i := by
  have hD' : ((2 : ℚ) ^ a - 3 ^ t) ≠ 0 := by
    have : (3 : ℚ) ^ t < 2 ^ a := by exact_mod_cast hD
    linarith
  refine ⟨fun i => num t w f i / ((2 : ℚ) ^ a - 3 ^ t), ?_, ?_⟩
  · intro i
    simp only [num_period hw hf]
  · intro i
    have := num_rec hw hsum hf i
    simp only
    field_simp
    linarith

lemma solution_unique (hw : Function.Periodic w t) (hsum : ∑ k ∈ range t, w k = a)
    (hD : 3 ^ t < 2 ^ a) {z z' : ℕ → ℚ} (hzp : Function.Periodic z t)
    (hz : ∀ i, (2 : ℚ) ^ w i * z (i + 1) = 3 * z i + f i) (hzp' : Function.Periodic z' t)
    (hz' : ∀ i, (2 : ℚ) ^ w i * z' (i + 1) = 3 * z' i + f i) : z = z' := by
  have hD' : ((2 : ℚ) ^ a - 3 ^ t) ≠ 0 := by
    have : (3 : ℚ) ^ t < 2 ^ a := by exact_mod_cast hD
    linarith
  funext i
  have h1 := closed_form hw hsum hzp hz i
  have h2 := closed_form hw hsum hzp' hz' i
  exact mul_left_cancel₀ hD' (h1.trans h2.symm)

lemma solution_pos (hw : Function.Periodic w t) (hsum : ∑ k ∈ range t, w k = a)
    (ht : 0 < t) (hD : 3 ^ t < 2 ^ a) (hf : ∀ i, 0 < f i) (hzp : Function.Periodic z t)
    (hz : ∀ i, (2 : ℚ) ^ w i * z (i + 1) = 3 * z i + f i) (i : ℕ) : 0 < z i := by
  have hD' : (0 : ℚ) < (2 : ℚ) ^ a - 3 ^ t := by
    have : (3 : ℚ) ^ t < 2 ^ a := by exact_mod_cast hD
    linarith
  have h := closed_form hw hsum hzp hz i
  have hn := num_pos (w := w) ht hf i
  rw [← h] at hn
  by_contra hc
  push Not at hc
  nlinarith

end generic
/-! ### The strip solution, the target and the strip bound -/

/-- The standing hypotheses of the statement. -/
structure Setup (d t a : ℕ) (α H : ℕ → ℕ) : Prop where
  dodd : Odd d
  tpos : 0 < t
  hD : 3 ^ t < 2 ^ a
  alpha_pos : ∀ i, 1 ≤ α i
  alpha_per : Function.Periodic α t
  alpha_sum : ∑ i ∈ range t, α i = a
  H_per : Function.Periodic H t
  beta_pos : ∀ i, 0 < (α i : ℤ) + H (i + 1) - H i

lemma Setup.dpos {d t a : ℕ} {α H : ℕ → ℕ} (h : Setup d t a α H) : 0 < d := h.dodd.pos

lemma Setup.dq {d t a : ℕ} {α H : ℕ → ℕ} (h : Setup d t a α H) : (0 : ℚ) < d := by
  exact_mod_cast h.dpos

lemma Setup.forceS_per {d t a : ℕ} {α H : ℕ → ℕ} (h : Setup d t a α H) :
    Function.Periodic (fun i => (d : ℚ) * (1 + 2 ^ H i)) t := by
  intro i
  simp only [h.H_per i]

lemma Setup.exists_S {d t a : ℕ} {α H : ℕ → ℕ} (h : Setup d t a α H) :
    ∃! S : ℕ → ℚ, IsStripS d t α H S ∧ ∀ i, 0 < S i := by
  obtain ⟨S, hSp, hS⟩ := exists_solution h.alpha_per h.alpha_sum h.forceS_per h.hD
  have hpos : ∀ i, 0 < S i := solution_pos h.alpha_per h.alpha_sum h.tpos h.hD
    (fun i => by have := h.dq; positivity) hSp hS
  refine ⟨S, ⟨⟨hSp, hS⟩, hpos⟩, ?_⟩
  rintro S' ⟨⟨hSp', hS'⟩, -⟩
  exact solution_unique h.alpha_per h.alpha_sum h.hD hSp' hS' hSp hS

lemma heights_sum {α q v : ℕ → ℕ}
    (hv : ∀ i, (v i : ℤ) = α i + q (i + 1) - q i) (n : ℕ) :
    ((∑ k ∈ range n, v k : ℕ) : ℤ) = ((∑ k ∈ range n, α k : ℕ) : ℤ) + q n - q 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, Finset.sum_range_succ]
    push_cast at ih ⊢
    rw [ih, hv n]
    ring

lemma heights_per {d t a : ℕ} {α H q v : ℕ → ℕ} (h : Setup d t a α H)
    (hq : IsStripHeights t α H q v) : Function.Periodic v t := by
  intro i
  have h1 := (hq.2.2 (i + t)).2
  have h2 := (hq.2.2 i).2
  have e1 := h.alpha_per i
  have e2 := hq.1 i
  have e3 := hq.1 (i + 1)
  rw [show i + t + 1 = i + 1 + t by ring] at h1
  omega

lemma heights_total {d t a : ℕ} {α H q v : ℕ → ℕ} (h : Setup d t a α H)
    (hq : IsStripHeights t α H q v) : ∑ k ∈ range t, v k = a := by
  have := heights_sum (α := α) (q := q) (v := v) (fun i => (hq.2.2 i).2) t
  have e := hq.1 0
  rw [zero_add] at e
  rw [h.alpha_sum] at this
  omega

lemma Setup.exists_target {d t a : ℕ} {α H q v : ℕ → ℕ} (h : Setup d t a α H)
    (hq : IsStripHeights t α H q v) : ∃! y : ℕ → ℚ, IsTarget d t v y ∧ ∀ i, 0 < y i := by
  have hvp := heights_per h hq
  have hvs := heights_total h hq
  have hfp : Function.Periodic (fun _ : ℕ => (d : ℚ)) t := fun _ => rfl
  obtain ⟨y, hyp, hy⟩ := exists_solution hvp hvs hfp h.hD
  have hpos : ∀ i, 0 < y i := solution_pos hvp hvs h.tpos h.hD (fun _ => h.dq) hyp hy
  refine ⟨y, ⟨⟨hyp, hy⟩, hpos⟩, ?_⟩
  rintro y' ⟨⟨hyp', hy'⟩, -⟩
  exact solution_unique hvp hvs h.hD hyp' hy' hyp hy

lemma Setup.strip_bound {d t a : ℕ} {α H q v : ℕ → ℕ} {S y : ℕ → ℚ} (h : Setup d t a α H)
    (hS : IsStripS d t α H S) (hq : IsStripHeights t α H q v) (hy : IsTarget d t v y)
    (i : ℕ) : 0 < (2 : ℚ) ^ q i * y i ∧ (2 : ℚ) ^ q i * y i < S i := by
  have hvp := heights_per h hq
  have hvs := heights_total h hq
  have hypos : ∀ i, 0 < y i := solution_pos hvp hvs h.tpos h.hD (fun _ => h.dq) hy.1 hy.2
  refine ⟨by have := hypos i; positivity, ?_⟩
  -- the normalized values satisfy the strip recurrence with forcing `d 2^q_i`
  have hR : ∀ i, (2 : ℚ) ^ α i * ((2 : ℚ) ^ q (i + 1) * y (i + 1)) =
      3 * ((2 : ℚ) ^ q i * y i) + d * 2 ^ q i := by
    intro i
    have e : α i + q (i + 1) = v i + q i := by
      have := (hq.2.2 i).2
      omega
    calc (2 : ℚ) ^ α i * ((2 : ℚ) ^ q (i + 1) * y (i + 1))
        = 2 ^ (α i + q (i + 1)) * y (i + 1) := by rw [pow_add]; ring
      _ = 2 ^ q i * (2 ^ v i * y (i + 1)) := by rw [e, pow_add]; ring
      _ = _ := by rw [hy.2 i]; ring
  -- the difference is a periodic solution with positive forcing
  have hdiff : ∀ i, (2 : ℚ) ^ α i * (S (i + 1) - (2 : ℚ) ^ q (i + 1) * y (i + 1)) =
      3 * (S i - (2 : ℚ) ^ q i * y i) + d * (1 + 2 ^ H i - 2 ^ q i) := by
    intro i
    have := hS.2 i
    have := hR i
    linear_combination (hS.2 i) - hR i
  have hdp : Function.Periodic (fun i => S i - (2 : ℚ) ^ q i * y i) t := by
    intro i
    simp only [hS.1 i, hq.1 i, hy.1 i]
  have hfp : Function.Periodic (fun i => (d : ℚ) * (1 + 2 ^ H i - 2 ^ q i)) t := by
    intro i
    simp only [h.H_per i, hq.1 i]
  have hfpos : ∀ i, 0 < (d : ℚ) * (1 + 2 ^ H i - 2 ^ q i) := by
    intro i
    have h1 : (2 : ℚ) ^ q i ≤ 2 ^ H i := pow_le_pow_right₀ (by norm_num) (hq.2.1 i)
    have := h.dq
    exact mul_pos this (by linarith)
  have := solution_pos h.alpha_per h.alpha_sum h.tpos h.hD hfpos hdp
    (f := fun i => (d : ℚ) * (1 + 2 ^ H i - 2 ^ q i))
    (z := fun i => S i - (2 : ℚ) ^ q i * y i) hdiff i
  linarith
/-! ### Ordinary integrality of the target -/

lemma v2_pow_mul (k m : ℕ) (hm : Odd m) : padicValNat 2 (2 ^ k * m) = k := by
  have : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩
  have hm0 : m ≠ 0 := hm.pos.ne'
  rw [padicValNat.mul (by positivity) hm0, padicValNat.prime_pow,
    padicValNat.eq_zero_of_not_dvd (by simpa [Nat.odd_iff, Nat.dvd_iff_mod_eq_zero] using hm)]
  simp

lemma int_of_coprime (D : ℤ) (k : ℕ) (hD : Odd D) (r : ℚ) (h1 : ∃ m : ℤ, (D : ℚ) * r = m)
    (h2 : ∃ m : ℤ, (2 : ℚ) ^ k * r = m) : ∃ m : ℤ, r = m := by
  have hc : IsCoprime D ((2 : ℤ) ^ k) := hD.isCoprime_two.pow_right
  obtain ⟨u, w, huw⟩ := hc
  obtain ⟨m1, hm1⟩ := h1
  obtain ⟨m2, hm2⟩ := h2
  refine ⟨u * m1 + w * m2, ?_⟩
  push_cast
  rw [← hm1, ← hm2]
  have : ((u * D + w * 2 ^ k : ℤ) : ℚ) = 1 := by rw [huw]; simp
  push_cast at this
  linear_combination (-r) * this

/-- The integer numerator of the target at phase `i`. -/
def numZ (t : ℕ) (w : ℕ → ℕ) (d : ℕ) (i : ℕ) : ℤ :=
  ∑ j ∈ range t, 3 ^ (t - 1 - j) * 2 ^ pre w i j * (d : ℤ)

lemma numZ_cast (t : ℕ) (w : ℕ → ℕ) (d i : ℕ) :
    ((numZ t w d i : ℤ) : ℚ) = num t w (fun _ => (d : ℚ)) i := by
  unfold numZ num
  push_cast
  rfl

lemma D_odd {t a : ℕ} (hD : 3 ^ t < 2 ^ a) : Odd ((2 : ℤ) ^ a - 3 ^ t) := by
  have ha : a ≠ 0 := by
    rintro rfl
    simp at hD
  have h1 : Even ((2 : ℤ) ^ a) := (Int.even_pow.2 ⟨by decide, ha⟩)
  have h2 : Odd ((3 : ℤ) ^ t) := Odd.pow (by decide)
  exact h1.sub_odd h2

lemma ordinary_of_int {d t a : ℕ} {α H q v : ℕ → ℕ} (h : Setup d t a α H)
    (hq : IsStripHeights t α H q v) {y : ℕ → ℚ} (hy : IsTarget d t v y) (hpos : ∀ i, 0 < y i)
    (hint : ∀ i, ∃ m : ℤ, y i = m) : IsOrdinaryTarget d v y := by
  have hn : ∀ i, ∃ n : ℕ, y i = n := by
    intro i
    obtain ⟨m, hm⟩ := hint i
    have : 0 < m := by have := hpos i; rw [hm] at this; exact_mod_cast this
    exact ⟨m.toNat, by rw [hm]; exact_mod_cast (Int.toNat_of_nonneg this.le).symm⟩
  choose n hn using hn
  have hrec : ∀ i, 2 ^ v i * n (i + 1) = 3 * n i + d := by
    intro i
    have := hy.2 i
    rw [hn i, hn (i + 1)] at this
    exact_mod_cast this
  have hodd : ∀ i, Odd (n i) := by
    intro i
    by_contra hc
    rw [Nat.not_odd_iff_even] at hc
    have h2 : 2 ∣ 2 ^ v i * n (i + 1) :=
      dvd_mul_of_dvd_left (dvd_pow_self 2 (by have := (hq.2.2 i).1; omega)) _
    rw [hrec i] at h2
    obtain ⟨c, hc⟩ := hc
    obtain ⟨e, he⟩ := h.dodd
    omega
  refine fun i => ⟨n i, hn i, ?_⟩
  rw [← hrec i, v2_pow_mul _ _ (hodd (i + 1))]
lemma numZ_mul {d t a : ℕ} {α H q v : ℕ → ℕ} (hq : IsStripHeights t α H q v) (_h : Setup d t a α H) :
    (2 : ℤ) ^ q 0 * numZ t v d 0 =
      (d : ℤ) * ∑ j ∈ range t, 3 ^ (t - 1 - j) * 2 ^ (∑ i ∈ range j, α i) * 2 ^ q j := by
  unfold numZ
  rw [Finset.mul_sum, Finset.mul_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  have e1 := heights_sum (α := α) (q := q) (v := v) (fun i => (hq.2.2 i).2) j
  have e2 : pre v 0 j = ∑ k ∈ range j, v k := by simp [pre]
  have e : (2 : ℤ) ^ q 0 * 2 ^ pre v 0 j = 2 ^ (∑ i ∈ range j, α i) * 2 ^ q j := by
    rw [← pow_add, ← pow_add]
    congr 1
    rw [e2]
    omega
  linear_combination (3 ^ (t - 1 - j) * (d : ℤ)) * e

lemma ordinary_iff {d t a : ℕ} {α H q v : ℕ → ℕ} (h : Setup d t a α H)
    (hq : IsStripHeights t α H q v) {y : ℕ → ℚ} (hy : IsTarget d t v y) (hpos : ∀ i, 0 < y i) :
    IsOrdinaryTarget d v y ↔ ((2 : ℤ) ^ a - 3 ^ t) ∣
      (d : ℤ) * ∑ j ∈ range t, 3 ^ (t - 1 - j) * 2 ^ (∑ i ∈ range j, α i) * 2 ^ q j := by
  have hvp := heights_per h hq
  have hvs := heights_total h hq
  have hclosed : ∀ i, (((2 : ℤ) ^ a - 3 ^ t : ℤ) : ℚ) * y i = ((numZ t v d i : ℤ) : ℚ) := by
    intro i
    rw [numZ_cast]
    have := closed_form hvp hvs hy.1 hy.2 i
    simpa using this
  have hDpos : (0 : ℤ) < (2 : ℤ) ^ a - 3 ^ t := by
    have : (3 : ℤ) ^ t < 2 ^ a := by exact_mod_cast h.hD
    linarith
  rw [← numZ_mul hq h]
  constructor
  · intro hord
    obtain ⟨n, hn, -⟩ := hord 0
    have := hclosed 0
    rw [hn] at this
    have h2 : ((2 : ℤ) ^ a - 3 ^ t) * n = numZ t v d 0 := by exact_mod_cast this
    exact (Dvd.intro _ h2).mul_left _
  · intro hdvd
    have hc : IsCoprime ((2 : ℤ) ^ a - 3 ^ t) ((2 : ℤ) ^ q 0) :=
      (D_odd h.hD).isCoprime_two.pow_right
    obtain ⟨m, hm⟩ := hc.dvd_of_dvd_mul_left hdvd
    have hy0 : y 0 = m := by
      have := hclosed 0
      rw [hm] at this
      push_cast at this
      have hD0 : (((2 : ℤ) ^ a - 3 ^ t : ℤ) : ℚ) ≠ 0 := by exact_mod_cast hDpos.ne'
      push_cast at hD0
      exact mul_left_cancel₀ hD0 this
    have hint : ∀ i, ∃ m : ℤ, y i = m := by
      intro i
      induction i with
      | zero => exact ⟨m, hy0⟩
      | succ i ih =>
        obtain ⟨m', hm'⟩ := ih
        refine int_of_coprime _ (v i) (D_odd h.hD) _ ⟨numZ t v d (i + 1), hclosed (i + 1)⟩
          ⟨3 * m' + d, ?_⟩
        rw [hy.2 i, hm']
        push_cast
        ring
    exact ordinary_of_int h hq hy hpos hint
/-! ### Fixed points of the strip return and ordinary closed targets -/

lemma nat_odd_of_rec {d : ℕ} (hd : Odd d) {k n m : ℕ} (hk : 1 ≤ k)
    (h : 2 ^ k * m = 3 * n + d) : Odd n := by
  by_contra hc
  rw [Nat.not_odd_iff_even] at hc
  have h2 : 2 ∣ 2 ^ k * m := dvd_mul_of_dvd_left (dvd_pow_self 2 (by omega)) _
  rw [h] at h2
  obtain ⟨c, hc⟩ := hc
  obtain ⟨e, he⟩ := hd
  omega

lemma ordinary_nat {d t a : ℕ} {α H q v : ℕ → ℕ} (h : Setup d t a α H)
    (hq : IsStripHeights t α H q v) {y : ℕ → ℚ} (hy : IsTarget d t v y)
    (hord : IsOrdinaryTarget d v y) :
    ∃ n : ℕ → ℕ, (∀ i, y i = n i) ∧ (∀ i, Odd (n i)) ∧
      ∀ i, 2 ^ v i * n (i + 1) = 3 * n i + d := by
  choose n hn _ using hord
  have hrec : ∀ i, 2 ^ v i * n (i + 1) = 3 * n i + d := by
    intro i
    have := hy.2 i
    rw [hn i, hn (i + 1)] at this
    exact_mod_cast this
  exact ⟨n, hn, fun i => nat_odd_of_rec h.dodd (hq.2.2 i).1 (hrec i), hrec⟩

lemma strip_edge_mod {d t : ℕ} {α H : ℕ → ℕ} {S : ℕ → ℚ}
    (hS : Function.Periodic S t) (hH : Function.Periodic H t) (hα : Function.Periodic α t)
    {i R R' : ℕ} (he : StripEdge d α S H (i % t) R R') : StripEdge d α S H i R R' := by
  have h1 : S (i % t) = S i := hS.map_mod_nat i
  have h2 : H (i % t) = H i := hH.map_mod_nat i
  have h3 : α (i % t) = α i := hα.map_mod_nat i
  have h4 : S (i % t + 1) = S (i + 1) := by
    have := hS.nat_mul (i / t) (i % t + 1)
    rw [show i + 1 = i % t + 1 + i / t * t by
      have := Nat.mod_add_div i t
      rw [mul_comm (i / t) t]; omega]
    exact this.symm
  have h5 : H (i % t + 1) = H (i + 1) := by
    have := hH.nat_mul (i / t) (i % t + 1)
    rw [show i + 1 = i % t + 1 + i / t * t by
      have := Nat.mod_add_div i t
      rw [mul_comm (i / t) t]; omega]
    exact this.symm
  obtain ⟨hR, hR', heq⟩ := he
  refine ⟨?_, ?_, ?_⟩
  · simpa [stripSet, h1, h2] using hR
  · simpa [stripSet, h4, h5] using hR'
  · rwa [h3] at heq

lemma decomp {Q : ℕ} (hQ : 0 < Q) : ∃ m, Odd m ∧ Q = 2 ^ padicValNat 2 Q * m := by
  obtain ⟨k, m, hm, hQm⟩ := Nat.exists_eq_two_pow_mul_odd hQ.ne'
  refine ⟨m, hm, ?_⟩
  rw [hQm, v2_pow_mul _ _ hm]
lemma R_rec {t : ℕ} {α H q v n : ℕ → ℕ} {d : ℕ} (hq : IsStripHeights t α H q v)
    (hrec : ∀ i, 2 ^ v i * n (i + 1) = 3 * n i + d) (i : ℕ) :
    3 * (2 ^ q i * n i) + d * 2 ^ q i = 2 ^ α i * (2 ^ q (i + 1) * n (i + 1)) := by
  have e : α i + q (i + 1) = v i + q i := by
    have := (hq.2.2 i).2
    omega
  calc 3 * (2 ^ q i * n i) + d * 2 ^ q i = 2 ^ q i * (3 * n i + d) := by ring
    _ = 2 ^ q i * (2 ^ v i * n (i + 1)) := by rw [hrec i]
    _ = 2 ^ α i * (2 ^ q (i + 1) * n (i + 1)) := by
      have : (2 : ℕ) ^ (α i + q (i + 1)) = 2 ^ (v i + q i) := by rw [e]
      rw [pow_add, pow_add] at this
      calc 2 ^ q i * (2 ^ v i * n (i + 1)) = 2 ^ v i * 2 ^ q i * n (i + 1) := by ring
        _ = 2 ^ α i * 2 ^ q (i + 1) * n (i + 1) := by rw [← this]
        _ = _ := by ring

lemma target_return {d t a : ℕ} {α H q v : ℕ → ℕ} {S y : ℕ → ℚ} (h : Setup d t a α H)
    (hS : IsStripS d t α H S) (hq : IsStripHeights t α H q v) (hy : IsTarget d t v y)
    (hord : IsOrdinaryTarget d v y) {R : ℕ}
    (hR : (R : ℚ) = 2 ^ q 0 * y 0) : StripReturn d t α S H R R := by
  obtain ⟨n, hn, hodd, hrec⟩ := ordinary_nat h hq hy hord
  have hnpos : ∀ i, 0 < n i := fun i => (hodd i).pos
  have hedge : ∀ i, StripEdge d α S H i (2 ^ q i * n i) (2 ^ q (i + 1) * n (i + 1)) := by
    intro i
    have hv2 : padicValNat 2 (2 ^ q i * n i) = q i := v2_pow_mul _ _ (hodd i)
    have hb := h.strip_bound hS hq hy i
    refine ⟨⟨by have := hnpos i; positivity, ?_, ?_⟩, ⟨by have := hnpos (i + 1); positivity, ?_, ?_⟩, ?_⟩
    · have := hb.2
      rw [hn i] at this
      exact_mod_cast this
    · rw [hv2]; exact hq.2.1 i
    · have := (h.strip_bound hS hq hy (i + 1)).2
      rw [hn (i + 1)] at this
      exact_mod_cast this
    · rw [v2_pow_mul _ _ (hodd (i + 1))]; exact hq.2.1 (i + 1)
    · rw [hv2]
      exact R_rec hq hrec i
  refine ⟨fun i => 2 ^ q i * n i, ?_, ?_, fun i _ => hedge i⟩
  · have : (R : ℚ) = ((2 ^ q 0 * n 0 : ℕ) : ℚ) := by rw [hR, hn 0]; push_cast; rfl
    exact_mod_cast this.symm
  · have h1 : n t = n 0 := by
      have := hy.1 0
      rw [zero_add, hn, hn] at this
      exact_mod_cast this
    have h2 := hq.1 0
    simp only [zero_add] at h2 ⊢
    have : (R : ℚ) = ((2 ^ q 0 * n 0 : ℕ) : ℚ) := by rw [hR, hn 0]; push_cast; rfl
    have : R = 2 ^ q 0 * n 0 := by exact_mod_cast this
    rw [h2, h1, this]
lemma return_target {d t a : ℕ} {α H : ℕ → ℕ} {S : ℕ → ℚ} (h : Setup d t a α H)
    (hS : IsStripS d t α H S) {R : ℕ} (hret : StripReturn d t α S H R R) :
    ∃ q v : ℕ → ℕ, ∃ y : ℕ → ℚ, IsStripHeights t α H q v ∧ IsTarget d t v y ∧
      (∀ i, 0 < y i) ∧ IsOrdinaryTarget d v y ∧ (R : ℚ) = 2 ^ q 0 * y 0 := by
  obtain ⟨P, hP0, hPt, hPe⟩ := hret
  have ht := h.tpos
  -- the periodic cycle through `R`
  set Q : ℕ → ℕ := fun i => P (i % t) with hQ
  have hQper : ∀ i, Q (i + t) = Q i := by
    intro i
    simp [hQ, Nat.add_mod_right]
  have hQedge : ∀ i, StripEdge d α S H i (Q i) (Q (i + 1)) := by
    intro i
    apply strip_edge_mod hS.1 h.H_per h.alpha_per
    have hlt : i % t < t := Nat.mod_lt _ ht
    have := hPe (i % t) hlt
    have hQ1 : Q (i + 1) = P (i % t + 1) := by
      simp only [hQ]
      by_cases hc : i % t + 1 < t
      · rw [Nat.add_mod_of_add_mod_lt (by rw [Nat.mod_eq_of_lt (show 1 < t by omega)]; exact hc),
          Nat.mod_eq_of_lt (show 1 < t by omega)]
      · have e : i % t + 1 = t := by omega
        have h0 : (i + 1) % t = 0 :=
          Nat.mod_eq_zero_of_dvd ⟨i / t + 1, by
            have := Nat.mod_add_div i t
            rw [Nat.mul_add, mul_one]; omega⟩
        rw [h0, e, hP0, hPt]
    rw [hQ1]
    exact this
  have hQ0 : Q 0 = R := by simp [hQ, hP0]
  have hQpos : ∀ i, 0 < Q i := fun i => (hQedge i).1.1
  set q : ℕ → ℕ := fun i => padicValNat 2 (Q i) with hq
  have hqper : Function.Periodic q t := fun i => by simp only [hq, hQper i]
  choose n hn using fun i => decomp (hQpos i)
  have hQn : ∀ i, Q i = 2 ^ q i * n i := fun i => (hn i).2
  have hnodd : ∀ i, Odd (n i) := fun i => (hn i).1
  have hnper : Function.Periodic n t := by
    intro i
    have h1 := hQn (i + t)
    rw [hQper i, hQn i, hqper i] at h1
    exact (Nat.eq_of_mul_eq_mul_left (by positivity) h1).symm
  have hE : ∀ i, 2 ^ q i * (3 * n i + d) = 2 ^ (α i + q (i + 1)) * n (i + 1) := by
    intro i
    have h1 := (hQedge i).2.2
    have h2 : padicValNat 2 (Q i) = q i := rfl
    rw [h2, hQn i, hQn (i + 1)] at h1
    rw [pow_add]
    calc 2 ^ q i * (3 * n i + d) = 3 * (2 ^ q i * n i) + d * 2 ^ q i := by ring
      _ = 2 ^ α i * (2 ^ q (i + 1) * n (i + 1)) := h1
      _ = _ := by ring
  have hKpos : ∀ i, 0 < 3 * n i + d := fun i => by have := h.dpos; omega
  have hKeven : ∀ i, 2 ∣ 3 * n i + d := by
    intro i
    obtain ⟨c, hc⟩ := hnodd i
    obtain ⟨e, he⟩ := h.dodd
    omega
  set v : ℕ → ℕ := fun i => padicValNat 2 (3 * n i + d) with hv
  have hv1 : ∀ i, 1 ≤ v i := fun i =>
    one_le_padicValNat_of_dvd (hKpos i).ne' (hKeven i)
  have hvq : ∀ i, q i + v i = α i + q (i + 1) := by
    intro i
    have h1 := congrArg (padicValNat 2) (hE i)
    have : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩
    rw [padicValNat.mul (by positivity) (hKpos i).ne', padicValNat.prime_pow,
      v2_pow_mul _ _ (hnodd (i + 1))] at h1
    exact h1
  have hrec : ∀ i, 2 ^ v i * n (i + 1) = 3 * n i + d := by
    intro i
    have h1 := hE i
    rw [← hvq i, pow_add, mul_assoc] at h1
    exact (Nat.eq_of_mul_eq_mul_left (by positivity) h1).symm
  refine ⟨q, v, fun i => (n i : ℚ), ⟨hqper, fun i => ?_, fun i => ⟨hv1 i, ?_⟩⟩, ⟨fun i => ?_, fun i => ?_⟩,
    fun i => by have := (hnodd i).pos; positivity, fun i => ⟨n i, rfl, rfl⟩, ?_⟩
  · exact (hQedge i).1.2.2
  · have := hvq i
    omega
  · simp only [hnper i]
  · show (2 : ℚ) ^ v i * (n (i + 1) : ℚ) = 3 * (n i : ℚ) + d
    exact_mod_cast hrec i
  · rw [← hQ0, hQn 0]
    push_cast
    rfl
lemma heights_inj {d t a : ℕ} {α H q v q' v' : ℕ → ℕ} {y y' : ℕ → ℚ} (h : Setup d t a α H)
    (hq : IsStripHeights t α H q v) (hy : IsTarget d t v y) (hord : IsOrdinaryTarget d v y)
    (hq' : IsStripHeights t α H q' v') (hy' : IsTarget d t v' y')
    (hord' : IsOrdinaryTarget d v' y') (heq : (2 : ℚ) ^ q 0 * y 0 = 2 ^ q' 0 * y' 0) :
    q = q' := by
  obtain ⟨n, hn, hodd, hrec⟩ := ordinary_nat h hq hy hord
  obtain ⟨n', hn', hodd', hrec'⟩ := ordinary_nat h hq' hy' hord'
  have hR : ∀ i, 2 ^ q i * n i = 2 ^ q' i * n' i := by
    intro i
    induction i with
    | zero =>
      rw [hn 0, hn' 0] at heq
      exact_mod_cast heq
    | succ i ih =>
      have hqq : q i = q' i := by
        have := congrArg (padicValNat 2) ih
        rwa [v2_pow_mul _ _ (hodd i), v2_pow_mul _ _ (hodd' i)] at this
      have e1 := R_rec hq hrec i
      have e2 := R_rec hq' hrec' i
      rw [ih, hqq] at e1
      have : 2 ^ α i * (2 ^ q (i + 1) * n (i + 1)) = 2 ^ α i * (2 ^ q' (i + 1) * n' (i + 1)) := by
        rw [← e1, e2]
      exact Nat.eq_of_mul_eq_mul_left (by positivity) this
  funext i
  have := congrArg (padicValNat 2) (hR i)
  rwa [v2_pow_mul _ _ (hodd i), v2_pow_mul _ _ (hodd' i)] at this
/-! ### The two-cycle of an ordinary source -/

section source

variable {d t a : ℕ} {α H : ℕ → ℕ} {S : ℕ → ℚ} {x : ℕ → ℕ}

lemma height_step (i : ℕ) :
    signedHeight d t a x (i + 1) - signedHeight d t a x i =
      (exps d x (i + t) : ℤ) - exps d x i := by
  have h1 : pre (exps d x) i (t + 1) = exps d x i + pre (exps d x) (i + 1) t :=
    pre_succ_left _ _ _
  have h2 : pre (exps d x) i (t + 1) = pre (exps d x) i t + exps d x (i + t) := by
    unfold pre; rw [Finset.sum_range_succ]
  unfold signedHeight
  have h3 : ∑ j ∈ range t, exps d x (i + 1 + j) = pre (exps d x) (i + 1) t := rfl
  have h4 : ∑ j ∈ range t, exps d x (i + j) = pre (exps d x) i t := rfl
  rw [h3, h4]
  omega

lemma height_half (hx : PrimitiveSource d t a α H S x) :
    signedHeight d t a x t = - signedHeight d t a x 0 := by
  have h1 := hx.total
  rw [two_mul, Finset.sum_range_add] at h1
  unfold signedHeight
  simp only [zero_add]
  omega

lemma x_next (hx : PrimitiveSource d t a α H S x) {i j : ℕ} (h : x i = x j) :
    x (i + 1) = x (j + 1) := by
  have e1 := hx.orbit i
  have e2 := hx.orbit j
  have hij : exps d x i = exps d x j := by unfold exps; rw [h]
  rw [← hij, ← h] at e2
  have := e1.symm.trans e2
  exact Nat.eq_of_mul_eq_mul_left (by positivity) this

lemma path_eq {z f q : ℕ → ℕ} (hz : ∀ i, 3 * z i + d = 2 ^ f i * z (i + 1))
    (hq : ∀ i, α i + q (i + 1) = f i + q i) (i : ℕ) :
    3 * (2 ^ q i * z i) + d * 2 ^ q i = 2 ^ α i * (2 ^ q (i + 1) * z (i + 1)) := by
  calc 3 * (2 ^ q i * z i) + d * 2 ^ q i = 2 ^ q i * (3 * z i + d) := by ring
    _ = 2 ^ q i * (2 ^ f i * z (i + 1)) := by rw [hz i]
    _ = 2 ^ (f i + q i) * z (i + 1) := by rw [pow_add]; ring
    _ = 2 ^ (α i + q (i + 1)) * z (i + 1) := by rw [hq i]
    _ = _ := by rw [pow_add]; ring


/-- The two normalized halves `R_i` and `T_i` of the source. -/
def srcR (d t a : ℕ) (x : ℕ → ℕ) (i : ℕ) : ℕ :=
  2 ^ (-signedHeight d t a x i).toNat * x i

def srcT (d t a : ℕ) (x : ℕ → ℕ) (i : ℕ) : ℕ :=
  2 ^ (signedHeight d t a x i).toNat * x (t + i)

lemma src_sum (hx : PrimitiveSource d t a α H S x) (i : ℕ) :
    (srcR d t a x i : ℚ) + srcT d t a x i = S i := by
  rw [hx.S_eq i]
  unfold srcR srcT
  set h := signedHeight d t a x i with hh
  have e1 : -min h 0 = ((-h).toNat : ℤ) := by omega
  have e2 : -min h 0 + h = (h.toNat : ℤ) := by omega
  rw [mul_add, ← mul_assoc, ← zpow_add₀ (by norm_num : (2 : ℚ) ≠ 0), e2, e1,
    zpow_natCast, zpow_natCast, add_comm i t]
  push_cast
  ring

lemma srcR_val (hx : PrimitiveSource d t a α H S x) (i : ℕ) :
    padicValNat 2 (srcR d t a x i) = (-signedHeight d t a x i).toNat :=
  v2_pow_mul _ _ (hx.odd i)

lemma srcT_val (hx : PrimitiveSource d t a α H S x) (i : ℕ) :
    padicValNat 2 (srcT d t a x i) = (signedHeight d t a x i).toNat :=
  v2_pow_mul _ _ (hx.odd (t + i))

lemma srcR_edge (hx : PrimitiveSource d t a α H S x) (i : ℕ) :
    StripEdge d α S H i (srcR d t a x i) (srcR d t a x (i + 1)) := by
  have hmem : ∀ j, srcR d t a x j ∈ stripSet S H j := by
    intro j
    refine ⟨by have := hx.pos j; unfold srcR; positivity, ?_, ?_⟩
    · have := src_sum hx j
      have hT : (0 : ℚ) < srcT d t a x j := by
        have := hx.pos (t + j); unfold srcT; positivity
      linarith
    · rw [srcR_val hx, hx.height_eq j]
      omega
  refine ⟨hmem i, hmem (i + 1), ?_⟩
  rw [srcR_val hx]
  have := path_eq (d := d) (α := α) (z := x) (f := exps d x)
    (q := fun i => (-signedHeight d t a x i).toNat) hx.orbit (fun i => by
      have h1 := hx.alpha_eq i
      omega) i
  exact this

lemma srcT_edge (hx : PrimitiveSource d t a α H S x) (i : ℕ) :
    StripEdge d α S H i (srcT d t a x i) (srcT d t a x (i + 1)) := by
  have hmem : ∀ j, srcT d t a x j ∈ stripSet S H j := by
    intro j
    refine ⟨by have := hx.pos (t + j); unfold srcT; positivity, ?_, ?_⟩
    · have := src_sum hx j
      have hT : (0 : ℚ) < srcR d t a x j := by
        have := hx.pos j; unfold srcR; positivity
      linarith
    · rw [srcT_val hx, hx.height_eq j]
      omega
  refine ⟨hmem i, hmem (i + 1), ?_⟩
  rw [srcT_val hx]
  have := path_eq (d := d) (α := α) (z := fun i => x (t + i)) (f := fun i => exps d x (t + i))
    (q := fun i => (signedHeight d t a x i).toNat) (fun i => hx.orbit (t + i)) (fun i => by
      have h1 := hx.alpha_eq i
      have h2 := height_step (d := d) (t := t) (a := a) (x := x) i
      rw [add_comm t i]
      omega) i
  exact this

lemma src_two_cycle (hx : PrimitiveSource d t a α H S x) (ht : 0 < t) :
    srcR d t a x 0 ≠ srcT d t a x 0 ∧
      StripReturn d t α S H (srcR d t a x 0) (srcT d t a x 0) ∧
      StripReturn d t α S H (srcT d t a x 0) (srcR d t a x 0) := by
  have hh := height_half hx
  refine ⟨?_, ⟨srcR d t a x, rfl, ?_, fun i _ => srcR_edge hx i⟩,
    ⟨srcT d t a x, rfl, ?_, fun i _ => srcT_edge hx i⟩⟩
  · intro heq
    by_cases h0 : signedHeight d t a x 0 = 0
    · have hx0 : x 0 = x t := by
        have := heq
        unfold srcR srcT at this
        rw [h0] at this
        simpa using this
      have hall : ∀ i, x (i + t) = x i := by
        intro i
        induction i with
        | zero => simpa using hx0.symm
        | succ i ih =>
          rw [show i + 1 + t = i + t + 1 by ring]
          exact x_next hx ih
      obtain ⟨i, hi⟩ := hx.primitive t ht (by omega)
      exact hi (hall i)
    · have h1 := congrArg (padicValNat 2) heq
      rw [srcR_val hx, srcT_val hx] at h1
      omega
  · unfold srcR srcT
    rw [hh]
    simp
  · unfold srcR srcT
    rw [hh]
    have := hx.periodic 0
    simp only [zero_add] at this
    rw [show t + t = 2 * t by ring, this]

end source
/-! ### Local order at unit forcing and the assembled claim -/

lemma edge_functional {d : ℕ} {α H : ℕ → ℕ} {S : ℕ → ℚ} {i R R' R'' : ℕ}
    (h1 : StripEdge d α S H i R R') (h2 : StripEdge d α S H i R R'') : R' = R'' := by
  have := h1.2.2.symm.trans h2.2.2
  exact Nat.eq_of_mul_eq_mul_left (by positivity) this

lemma edge_mono {α H : ℕ → ℕ} {S : ℕ → ℚ} {i R R' T T' : ℕ} (hH : H i ≤ α i)
    (h1 : StripEdge 1 α S H i R R') (h2 : StripEdge 1 α S H i T T') (hRT : R < T) : R' ≤ T' := by
  by_contra hc
  push Not at hc
  have e1 := h1.2.2
  have e2 := h2.2.2
  have hq : 2 ^ padicValNat 2 R ≤ 2 ^ α i :=
    Nat.pow_le_pow_right (by norm_num) (le_trans h1.1.2.2 hH)
  have hr : 1 ≤ 2 ^ padicValNat 2 T := Nat.one_le_two_pow
  have hm : 2 ^ α i * (T' + 1) ≤ 2 ^ α i * R' := Nat.mul_le_mul_left _ hc
  rw [mul_add] at hm
  nlinarith

lemma return_mono {t : ℕ} {α H : ℕ → ℕ} {S : ℕ → ℚ} (hall : ∀ i, i < t → H i ≤ α i)
    {R R' T T' : ℕ} (h1 : StripReturn 1 t α S H R R') (h2 : StripReturn 1 t α S H T T')
    (hRT : R ≤ T) : R' ≤ T' := by
  obtain ⟨P, hP0, hPt, hP⟩ := h1
  obtain ⟨P', hP0', hPt', hP'⟩ := h2
  have : ∀ i, i ≤ t → P i ≤ P' i := by
    intro i
    induction i with
    | zero => intro _; rw [hP0, hP0']; exact hRT
    | succ i ih =>
      intro hi
      have hle := ih (by omega)
      rcases hle.lt_or_eq with hlt | heq
      · exact edge_mono (hall i (by omega)) (hP i (by omega)) (hP' i (by omega)) hlt
      · have := hP i (by omega)
        rw [heq] at this
        exact (edge_functional this (hP' i (by omega))).le
  rw [← hPt, ← hPt']
  exact this t le_rfl

lemma claim_aux {d t a : ℕ} {α H : ℕ → ℕ} {S : ℕ → ℚ} (h : Setup d t a α H) (hd : d = 1)
    (x : ℕ → ℕ) (hx : PrimitiveSource d t a α H S x) : ¬ ∀ i, i < t → H i ≤ α i := by
  subst hd
  intro hall
  obtain ⟨hne, hRT, hTR⟩ := src_two_cycle hx h.tpos
  rcases lt_or_gt_of_ne hne with hlt | hlt
  · have := return_mono hall hRT hTR hlt.le
    omega
  · have := return_mono hall hTR hRT hlt.le
    omega

theorem claim : statement := by
  intro d t a α H hd ht hD h1 hper hsum hHper hβ
  have h : Setup d t a α H := ⟨hd, ht, hD, h1, hper, hsum, hHper, hβ⟩
  refine ⟨h.exists_S, fun S hS hSpos => ⟨?_, fun _ => ⟨⟨?_, ?_⟩, ?_, ?_⟩⟩⟩
  · intro q v hq
    refine ⟨h.exists_target hq, fun y hy hypos => ⟨ordinary_iff h hq hy hypos, fun i =>
      h.strip_bound hS hq hy i⟩⟩
  · intro R
    constructor
    · exact fun hret => return_target h hS hret
    · rintro ⟨q, v, y, hq, hy, hypos, hord, hR⟩
      exact target_return h hS hq hy hord hR
  · intro q v q' v' y y' hq hy _ hord hq' hy' _ hord' heq
    exact heights_inj h hq hy hord hq' hy' hord' heq
  · intro x hx
    obtain ⟨hne, hRT, hTR⟩ := src_two_cycle hx ht
    exact ⟨_, _, hne, hRT, hTR⟩
  · intro hd1
    refine ⟨fun i hi R R' T T' h1 h2 hlt => ?_, fun x hx => claim_aux h hd1 x hx⟩
    subst hd1
    exact edge_mono hi h1 h2 hlt

end Collatz.L2123
