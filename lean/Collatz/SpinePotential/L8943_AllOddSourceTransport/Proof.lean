/-
Collatz/SpinePotential/L8943_AllOddSourceTransport/Proof.lean -- proof of
claim L8943.

Wiki claim: wiki/theory/spine_potential/L8943_all_odd_source_transport (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* All-odd prefixes: from `n = 2^a b - 1` the first `a` steps are odd and
  `T^j n = 3^j 2^(a-j) b - 1`, so `lambda_j(n) = (3/2)^j` for `j <= a`
  (`iter_allOdd`, `oddCount_allOdd`, `lam_allOdd`); `lambda_(r+t)` splits
  at the odd-step cocycle (`oddCount_add`, `lam_add`).
* The source-pair bijection: the pairs `(n, r)` with `n >= 1`,
  `3 ∤ n + 1`, `r <= v_2(n+1)` map injectively and onto the positive
  sources `m = 3^r (n+1)/2^r - 1` (`src_injOn`, `src_surj`).
* Identity (1): the constants `c`, `z`, `b0` are polynomial in the fourth
  roots of 2 and 3, giving `v(m) = (n+1)^(-alpha) c^r lambda_r(n)^s`
  (`weight_identity`, `v_src`) and the per-pair Green identity
  (`green_src`); both sums are rearranged over the pairs in `ℝ≥0∞`
  (`sumV_eq`, `sumU_eq`) and the shifted horizon split off
  (`green_split`, `split_eq`).
* The exact correction: for `j < r` the factor is `b0^j`
  (`prefix_green`); the pairs with `j < r` are reparametrized by
  `(b, j, r', a')` with `b` coprime to 6 (`Phi`, `corr_triple`), which
  factors the correction into three geometric series and the sum over
  `b` (`corr_product`); the Euler factors at 2 and 3 relate that sum to
  the Dirichlet series (`Theta`, `euler_split`, `coprime6_sum`,
  `zetaAlpha_eq`), giving the closed form `delta` (`corr_value`).
* Numerics: `zeta(5/4) <= 5` by integral comparison (`zeta_le_five`),
  `zc < 1/2` and `zc b0 < 2/3` from `2^9 < 3^6` and the fourth roots
  (`zc_lt_half`, `zcb0_lt`), hence `0 <= delta < 15`; the power
  majorant uses `c > 13/12`, `c < 2^(1/8)` and `2^a <= n + 1`
  (`geom_lt`, `u_lt`).
-/
import Collatz.SpinePotential.L8943_AllOddSourceTransport.Statement

open scoped ENNReal

namespace Collatz.L8943

/-! ### All-odd prefixes -/

theorem iter_allOdd {a b : ℕ} (hb : 1 ≤ b) :
    ∀ j, j ≤ a → collatzT^[j] (2 ^ a * b - 1) = 3 ^ j * 2 ^ (a - j) * b - 1 := by
  intro j
  induction j with
  | zero => intro _; simp
  | succ j ih =>
    intro hj
    have h1 : 1 ≤ 3 ^ j * 2 ^ (a - (j + 1)) * b :=
      Nat.one_le_iff_ne_zero.mpr (by positivity)
    have hx : 3 ^ j * 2 ^ (a - j) * b = 2 * (3 ^ j * 2 ^ (a - (j + 1)) * b) := by
      have : a - j = (a - (j + 1)) + 1 := by omega
      rw [this, pow_succ]; ring
    have hy : 3 ^ (j + 1) * 2 ^ (a - (j + 1)) * b = 3 * (3 ^ j * 2 ^ (a - (j + 1)) * b) := by
      rw [pow_succ]; ring
    rw [Function.iterate_succ_apply', ih (by omega), hx, hy]
    generalize 3 ^ j * 2 ^ (a - (j + 1)) * b = y at h1 ⊢
    have hodd : (2 * y - 1) % 2 = 1 := by omega
    rw [collatzT_of_odd hodd]
    omega

theorem oddCount_allOdd {a b : ℕ} (hb : 1 ≤ b) {j : ℕ} (hj : j ≤ a) :
    oddCount j (2 ^ a * b - 1) = j := by
  unfold oddCount
  rw [Finset.filter_true_of_mem, Finset.card_range]
  intro i hi
  have hi' : i < j := Finset.mem_range.mp hi
  rw [iter_allOdd hb i (by omega)]
  have h1 : 1 ≤ 3 ^ i * 2 ^ (a - i - 1) * b := Nat.one_le_iff_ne_zero.mpr (by positivity)
  have hx : 3 ^ i * 2 ^ (a - i) * b = 2 * (3 ^ i * 2 ^ (a - i - 1) * b) := by
    rw [show 2 ^ (a - i) = 2 ^ (a - i - 1) * 2 by rw [← pow_succ]; congr 1; omega]; ring
  rw [hx]
  generalize 3 ^ i * 2 ^ (a - i - 1) * b = y at h1 ⊢
  omega

theorem lam_allOdd {a b : ℕ} (hb : 1 ≤ b) {j : ℕ} (hj : j ≤ a) :
    lam j (2 ^ a * b - 1) = (3 / 2 : ℝ) ^ j := by
  rw [lam, oddCount_allOdd hb hj, div_pow]

theorem oddCount_add (r t m : ℕ) :
    oddCount (r + t) m = oddCount r m + oddCount t (collatzT^[r] m) := by
  simp only [oddCount, Finset.card_filter]
  rw [Finset.sum_range_add]
  congr 1
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [add_comm r i, Function.iterate_add_apply]

theorem lam_add (r t m : ℕ) :
    lam (r + t) m = lam r m * lam t (collatzT^[r] m) := by
  rw [lam, lam, lam, oddCount_add, pow_add, pow_add]
  field_simp

/-! ### The constants -/

noncomputable def root2 : ℝ := (2 : ℝ) ^ (1 / 4 : ℝ)

noncomputable def root3 : ℝ := (3 : ℝ) ^ (1 / 4 : ℝ)

theorem root2_pos : 0 < root2 := Real.rpow_pos_of_pos (by norm_num) _

theorem root3_pos : 0 < root3 := Real.rpow_pos_of_pos (by norm_num) _

theorem root2_pow4 : root2 ^ 4 = 2 := by
  rw [root2, Real.rpow_pow_comm (by norm_num)]
  norm_num

theorem root3_pow4 : root3 ^ 4 = 3 := by
  rw [root3, Real.rpow_pow_comm (by norm_num)]
  norm_num

theorem two_rpow_alpha : (2 : ℝ) ^ alphaExp = 2 * root2 := by
  rw [alphaExp, show (5 / 4 : ℝ) = 1 + 1 / 4 by norm_num, Real.rpow_add (by norm_num),
    Real.rpow_one, root2]

theorem three_rpow_alpha : (3 : ℝ) ^ alphaExp = 3 * root3 := by
  rw [alphaExp, show (5 / 4 : ℝ) = 1 + 1 / 4 by norm_num, Real.rpow_add (by norm_num),
    Real.rpow_one, root3]

theorem b0Const_eq : b0Const = root3 / root2 := by
  rw [b0Const, sExp, Real.div_rpow (by norm_num) (by norm_num), root3, root2]

theorem zConst_eq : zConst = 1 / (2 * root2) := by
  rw [zConst, Real.rpow_neg (by norm_num), two_rpow_alpha, one_div]

theorem cConst_eq : cConst = 4 * root2 ^ 2 / (3 * root3 ^ 2) := by
  have h2 := root2_pos
  have h3 := root3_pos
  have hX : 0 ≤ 4 * root2 ^ 2 / (3 * root3 ^ 2) := by positivity
  have hsq : (32 / 27 : ℝ) = (4 * root2 ^ 2 / (3 * root3 ^ 2)) ^ 2 := by
    rw [div_pow, mul_pow, mul_pow, ← pow_mul, ← pow_mul]
    have e2 : root2 ^ (2 * 2) = 2 := by rw [show 2 * 2 = 4 by rfl]; exact root2_pow4
    have e3 : root3 ^ (2 * 2) = 3 := by rw [show 2 * 2 = 4 by rfl]; exact root3_pow4
    rw [e2, e3]; norm_num
  rw [cConst, hsq, Real.sqrt_sq hX]

theorem cConst_pos : 0 < cConst := by
  rw [cConst_eq]; have := root2_pos; have := root3_pos; positivity

theorem cConst_sq : cConst ^ 2 = 32 / 27 := by
  rw [cConst, Real.sq_sqrt (by norm_num)]

theorem zConst_pos : 0 < zConst := by
  rw [zConst_eq]; have := root2_pos; positivity

theorem b0Const_pos : 0 < b0Const := by
  rw [b0Const_eq]; have := root2_pos; have := root3_pos; positivity

/-- Identity (1) at the level of the scalar weights. -/
theorem weight_identity (r : ℕ) {b : ℝ} (hb : 0 < b) :
    (2 : ℝ) ^ r / ((3 : ℝ) ^ r * b) ^ alphaExp =
      ((2 : ℝ) ^ r * b) ^ (-alphaExp) * cConst ^ r * (((3 / 2 : ℝ) ^ r) ^ sExp) := by
  have h2 := root2_pos
  have h3 := root3_pos
  rw [Real.mul_rpow (by positivity) hb.le, Real.mul_rpow (by positivity) hb.le,
    Real.rpow_neg (by positivity), ← Real.rpow_pow_comm (by norm_num),
    ← Real.rpow_pow_comm (by norm_num), ← Real.rpow_pow_comm (by norm_num),
    two_rpow_alpha, three_rpow_alpha, cConst_eq]
  have hs : (3 / 2 : ℝ) ^ sExp = root3 / root2 := b0Const_eq
  rw [hs]
  have hb' : 0 < b ^ alphaExp := Real.rpow_pos_of_pos hb _
  have hkey : (2 : ℝ) * (2 * root2) =
      3 * root3 * (4 * root2 ^ 2 / (3 * root3 ^ 2)) * (root3 / root2) := by
    field_simp
    norm_num
  have e : (3 * root3) ^ r * (4 * root2 ^ 2 / (3 * root3 ^ 2)) ^ r * (root3 / root2) ^ r =
      2 ^ r * (2 * root2) ^ r := by
    rw [← mul_pow, ← mul_pow, ← mul_pow, ← hkey]
  rw [Real.rpow_neg hb.le, div_eq_iff (by positivity)]
  calc (2 : ℝ) ^ r = ((2 * root2) ^ r)⁻¹ * (2 ^ r * (2 * root2) ^ r) := by field_simp
    _ = _ := by rw [← e]; field_simp

/-! ### The source-pair bijection -/

/-- The pairs `(n, r)`: `n ≥ 1`, `3 ∤ n + 1`, `r ≤ v_2(n+1)`. -/
def pairs : Set (ℕ × ℕ) :=
  {p | 1 ≤ p.1 ∧ ¬ 3 ∣ p.1 + 1 ∧ p.2 ≤ padicValNat 2 (p.1 + 1)}

/-- The original source `m = 3^r (n+1)/2^r - 1` of a pair. -/
def src (p : ℕ × ℕ) : ℕ := 3 ^ p.2 * ((p.1 + 1) / 2 ^ p.2) - 1

/-- The weight `(n+1)^(-alpha) c^r` of a pair. -/
noncomputable def wt (p : ℕ × ℕ) : ℝ := ((p.1 : ℝ) + 1) ^ (-alphaExp) * cConst ^ p.2

theorem pairs_decomp {p : ℕ × ℕ} (hp : p ∈ pairs) :
    ∃ b : ℕ, 1 ≤ b ∧ ¬ 3 ∣ b ∧ p.1 + 1 = 2 ^ p.2 * b := by
  obtain ⟨h1, h3, hr⟩ := hp
  have hd : 2 ^ p.2 ∣ p.1 + 1 :=
    (pow_dvd_pow 2 hr).trans pow_padicValNat_dvd
  obtain ⟨b, hb⟩ := hd
  refine ⟨b, ?_, ?_, hb⟩
  · rcases Nat.eq_zero_or_pos b with h | h
    · rw [h] at hb; omega
    · exact h
  · intro h
    exact h3 (hb ▸ Dvd.dvd.mul_left h _)

theorem n_eq {n r b : ℕ} (h : n + 1 = 2 ^ r * b) : n = 2 ^ r * b - 1 := by omega

theorem src_eq {p : ℕ × ℕ} {b : ℕ} (hb : p.1 + 1 = 2 ^ p.2 * b) :
    src p = 3 ^ p.2 * b - 1 := by
  rw [src, hb, Nat.mul_div_cancel_left _ (by positivity)]

theorem three_pow_mul_pos {r b : ℕ} (hb : 1 ≤ b) : 1 ≤ 3 ^ r * b :=
  Nat.one_le_iff_ne_zero.mpr (by positivity)

theorem padicValNat_three_src {r b : ℕ} (hb : 1 ≤ b) (h3 : ¬ 3 ∣ b) :
    padicValNat 3 (3 ^ r * b - 1 + 1) = r := by
  have := three_pow_mul_pos (r := r) hb
  rw [Nat.sub_add_cancel this,
    padicValNat.mul (pow_ne_zero _ (by norm_num)) (by omega), padicValNat.prime_pow,
    padicValNat.eq_zero_of_not_dvd h3, add_zero]

theorem src_one_le {p : ℕ × ℕ} (hp : p ∈ pairs) : 1 ≤ src p := by
  obtain ⟨b, hb, h3, hn⟩ := pairs_decomp hp
  rw [src_eq hn]
  have h1 : 2 ^ p.2 * b ≥ 2 := by have := hp.1; omega
  have : 2 ^ p.2 ≤ 3 ^ p.2 := Nat.pow_le_pow_left (by norm_num) _
  have := Nat.mul_le_mul_right b this
  omega

theorem src_injOn : Set.InjOn src pairs := by
  intro p hp q hq h
  obtain ⟨b, hb, h3, hn⟩ := pairs_decomp hp
  obtain ⟨b', hb', h3', hn'⟩ := pairs_decomp hq
  have hr : p.2 = q.2 := by
    have e1 := padicValNat_three_src (r := p.2) hb h3
    have e2 := padicValNat_three_src (r := q.2) hb' h3'
    rw [← src_eq hn] at e1
    rw [← src_eq hn'] at e2
    rw [h] at e1
    omega
  have hbb : b = b' := by
    have := h
    rw [src_eq hn, src_eq hn', hr] at this
    have h1 := three_pow_mul_pos (r := q.2) hb
    have h2 := three_pow_mul_pos (r := q.2) hb'
    have : 3 ^ q.2 * b = 3 ^ q.2 * b' := by omega
    exact Nat.eq_of_mul_eq_mul_left (by positivity) this
  refine Prod.ext ?_ hr
  have := hn.trans (by rw [hr, hbb]) |>.trans hn'.symm
  omega

theorem src_surj {m : ℕ} (hm : 1 ≤ m) : ∃ p ∈ pairs, src p = m := by
  set r := padicValNat 3 (m + 1) with hr
  have hd : 3 ^ r ∣ m + 1 := pow_padicValNat_dvd
  obtain ⟨b, hb⟩ := hd
  have hb1 : 1 ≤ b := by
    rcases Nat.eq_zero_or_pos b with h | h
    · rw [h] at hb; omega
    · exact h
  have h3 : ¬ 3 ∣ b := by
    intro h
    have : 3 ^ (r + 1) ∣ m + 1 := by
      rw [hb, pow_succ]; exact mul_dvd_mul_left _ (by simpa using h)
    have := (padicValNat_dvd_iff_le (p := 3) (by omega)).mp this
    omega
  refine ⟨(2 ^ r * b - 1, r), ⟨?_, ?_, ?_⟩, ?_⟩
  · show 1 ≤ 2 ^ r * b - 1
    rcases Nat.eq_zero_or_pos r with h0 | h0
    · rw [h0] at hb ⊢
      simp only [pow_zero, one_mul] at hb ⊢
      omega
    · have h2 : 2 ≤ 2 ^ r := by
        calc 2 = 2 ^ 1 := by norm_num
          _ ≤ 2 ^ r := Nat.pow_le_pow_right (by norm_num) h0
      have := Nat.mul_le_mul_right b h2
      omega
  · show ¬ 3 ∣ 2 ^ r * b - 1 + 1
    have : 1 ≤ 2 ^ r * b := Nat.one_le_iff_ne_zero.mpr (by positivity)
    rw [Nat.sub_add_cancel this]
    intro h
    rcases (Nat.Prime.dvd_mul Nat.prime_three).mp h with h | h
    · have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three h
      omega
    · exact h3 h
  · show r ≤ padicValNat 2 (2 ^ r * b - 1 + 1)
    have : 1 ≤ 2 ^ r * b := Nat.one_le_iff_ne_zero.mpr (by positivity)
    rw [Nat.sub_add_cancel this,
      padicValNat.mul (pow_ne_zero _ (by norm_num)) (by omega), padicValNat.prime_pow]
    omega
  · rw [src_eq (p := (2 ^ r * b - 1, r)) (b := b) (by
      show 2 ^ r * b - 1 + 1 = 2 ^ r * b
      have : 1 ≤ 2 ^ r * b := Nat.one_le_iff_ne_zero.mpr (by positivity)
      omega)]
    show 3 ^ r * b - 1 = m
    omega

/-! ### Identity (1): the transported source price -/

theorem wt_nonneg (p : ℕ × ℕ) : 0 ≤ wt p := by
  have := cConst_pos
  unfold wt; positivity

theorem iter_src {p : ℕ × ℕ} {b : ℕ} (hb : 1 ≤ b) (hn : p.1 + 1 = 2 ^ p.2 * b) :
    collatzT^[p.2] p.1 = src p := by
  rw [src_eq hn, n_eq hn, iter_allOdd hb p.2 le_rfl]
  simp

theorem lam_pair {p : ℕ × ℕ} {b : ℕ} (hb : 1 ≤ b) (hn : p.1 + 1 = 2 ^ p.2 * b) :
    lam p.2 p.1 = (3 / 2 : ℝ) ^ p.2 := by
  rw [n_eq hn, lam_allOdd hb le_rfl]

theorem v_src {p : ℕ × ℕ} (hp : p ∈ pairs) : v (src p) = wt p * lam p.2 p.1 ^ sExp := by
  obtain ⟨b, hb, h3, hn⟩ := pairs_decomp hp
  have hm := src_one_le hp
  have hsrc : src p + 1 = 3 ^ p.2 * b := by
    rw [src_eq hn]; have := three_pow_mul_pos (r := p.2) hb; omega
  have hv : padicValNat 3 (src p + 1) = p.2 := by
    rw [hsrc]
    have := padicValNat_three_src (r := p.2) hb h3
    rwa [Nat.sub_add_cancel (three_pow_mul_pos hb)] at this
  have hcast : ((src p : ℕ) : ℝ) + 1 = (3 : ℝ) ^ p.2 * b := by
    exact_mod_cast hsrc
  have hcast' : ((p.1 : ℕ) : ℝ) + 1 = (2 : ℝ) ^ p.2 * b := by
    exact_mod_cast hn
  simp only [v, hm, ↓reduceIte]
  rw [hv, hcast, wt, hcast', lam_pair hb hn,
    weight_identity p.2 (by exact_mod_cast hb)]

theorem v_src_nonneg {p : ℕ × ℕ} (hp : p ∈ pairs) : 0 ≤ v (src p) := by
  rw [v_src hp]
  have := wt_nonneg p
  exact mul_nonneg this (Real.rpow_nonneg (by unfold lam; positivity) _)

theorem green_src {p : ℕ × ℕ} (hp : p ∈ pairs) :
    ENNReal.ofReal (v (src p)) * green (src p) =
      ENNReal.ofReal (wt p) *
        ∑' t : ℕ, ENNReal.ofReal (lam (t + p.2) p.1 ^ sExp) := by
  rw [green, ← ENNReal.tsum_mul_left, ← ENNReal.tsum_mul_left]
  refine tsum_congr fun t => ?_
  obtain ⟨b, hb, h3, hn⟩ := pairs_decomp hp
  rw [← ENNReal.ofReal_mul (v_src_nonneg hp), ← ENNReal.ofReal_mul (wt_nonneg p),
    v_src hp, mul_assoc, ← Real.mul_rpow (by unfold lam; positivity) (by unfold lam; positivity),
    add_comm t, lam_add, iter_src hb hn]

/-! ### Rearranging the two sums over the pairs -/

theorem green_split (n r : ℕ) :
    green n = ∑ j ∈ Finset.range r, ENNReal.ofReal (lam j n ^ sExp) +
      ∑' t : ℕ, ENNReal.ofReal (lam (t + r) n ^ sExp) :=
  (Summable.sum_add_tsum_nat_add' (f := fun t => ENNReal.ofReal (lam t n ^ sExp)) (k := r)
    ENNReal.summable).symm

theorem sumV_eq :
    ∑' m : ℕ, ENNReal.ofReal (v m) * green m =
      ∑' p : pairs, ENNReal.ofReal (wt p.1) *
        ∑' t : ℕ, ENNReal.ofReal (lam (t + p.1.2) p.1.1 ^ sExp) := by
  have hinj : Function.Injective (fun p : pairs => src p.1) := by
    intro p q h
    exact Subtype.ext (src_injOn p.2 q.2 h)
  have hsupp : Function.support (fun m : ℕ => ENNReal.ofReal (v m) * green m) ⊆
      Set.range (fun p : pairs => src p.1) := by
    intro m hm
    have hm1 : 1 ≤ m := by
      by_contra h
      have : m = 0 := by omega
      apply hm
      simp [this, v]
    obtain ⟨p, hp, hpm⟩ := src_surj hm1
    exact ⟨⟨p, hp⟩, hpm⟩
  rw [← hinj.tsum_eq hsupp]
  exact tsum_congr fun p => green_src p.2

theorem sumU_eq :
    ∑' n : ℕ, ENNReal.ofReal (u n) * green n =
      ∑' p : pairs, ENNReal.ofReal (wt p.1) * green p.1.1 := by
  have h1 : ∀ n : ℕ, ENNReal.ofReal (u n) * green n =
      ∑' r : ℕ, pairs.indicator (fun p : ℕ × ℕ => ENNReal.ofReal (wt p) * green p.1) (n, r) := by
    intro n
    by_cases hn : 1 ≤ n ∧ ¬ 3 ∣ n + 1
    · have hu : u n = ∑ r ∈ Finset.range (padicValNat 2 (n + 1) + 1), wt (n, r) := by
        simp only [u, hn.1, hn.2, and_self, not_false_eq_true, ↓reduceIte, Finset.mul_sum, wt]
      rw [hu, ENNReal.ofReal_sum_of_nonneg (fun r _ => wt_nonneg _), Finset.sum_mul,
        tsum_eq_sum (s := Finset.range (padicValNat 2 (n + 1) + 1))]
      · refine Finset.sum_congr rfl fun r hr => ?_
        have hr' : r ≤ padicValNat 2 (n + 1) := by
          have := Finset.mem_range.mp hr; omega
        rw [Set.indicator_of_mem (show (n, r) ∈ pairs from ⟨hn.1, hn.2, hr'⟩)]
      · intro r hr
        have : ¬ r ≤ padicValNat 2 (n + 1) := by
          intro h; exact hr (Finset.mem_range.mpr (by omega))
        rw [Set.indicator_of_notMem]
        intro hmem
        exact this hmem.2.2
    · have hu : u n = 0 := by simp only [u, hn, ↓reduceIte]
      rw [hu, ENNReal.ofReal_zero, zero_mul]
      symm
      refine ENNReal.tsum_eq_zero.mpr fun r => ?_
      rw [Set.indicator_of_notMem]
      intro hmem
      exact hn ⟨hmem.1, hmem.2.1⟩
  rw [tsum_congr h1, ← ENNReal.tsum_prod (f := fun n r =>
    pairs.indicator (fun p : ℕ × ℕ => ENNReal.ofReal (wt p) * green p.1) (n, r)),
    ← tsum_subtype pairs (fun p : ℕ × ℕ => ENNReal.ofReal (wt p) * green p.1)]

/-! ### The exact prefix correction -/

theorem prefix_green {p : ℕ × ℕ} (hp : p ∈ pairs) :
    ∑ j ∈ Finset.range p.2, ENNReal.ofReal (lam j p.1 ^ sExp) =
      ENNReal.ofReal (∑ j ∈ Finset.range p.2, b0Const ^ j) := by
  obtain ⟨b, hb, h3, hn⟩ := pairs_decomp hp
  rw [ENNReal.ofReal_sum_of_nonneg (fun j _ => pow_nonneg b0Const_pos.le _)]
  refine Finset.sum_congr rfl fun j hj => ?_
  have hj' : j ≤ p.2 := (Finset.mem_range.mp hj).le
  rw [n_eq hn, lam_allOdd hb hj', ← Real.rpow_pow_comm (by norm_num), b0Const]

theorem split_eq :
    ∑' n : ℕ, ENNReal.ofReal (u n) * green n =
      ∑' m : ℕ, ENNReal.ofReal (v m) * green m +
        ∑' p : pairs, ENNReal.ofReal (wt p.1 * ∑ j ∈ Finset.range p.1.2, b0Const ^ j) := by
  rw [sumU_eq, sumV_eq, ← ENNReal.tsum_add]
  refine tsum_congr fun p => ?_
  rw [green_split p.1.1 p.1.2, mul_add, ENNReal.ofReal_mul (wt_nonneg _), prefix_green p.2]
  rw [add_comm]

/-! ### The triple parametrization of the correction -/

/-- The positive integers coprime to `6`. -/
def coprime6 : Set ℕ := {b | 1 ≤ b ∧ ¬ 2 ∣ b ∧ ¬ 3 ∣ b}

theorem padicValNat_two_pow_mul {a b : ℕ} (h2 : ¬ 2 ∣ b) :
    padicValNat 2 (2 ^ a * b) = a := by
  rw [padicValNat.mul (pow_ne_zero _ (by norm_num)) (by omega), padicValNat.prime_pow,
    padicValNat.eq_zero_of_not_dvd h2, add_zero]

theorem not_three_dvd_two_pow_mul {a b : ℕ} (h3 : ¬ 3 ∣ b) : ¬ 3 ∣ 2 ^ a * b := by
  intro h
  rcases (Nat.Prime.dvd_mul Nat.prime_three).mp h with h | h
  · have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three h
    omega
  · exact h3 h

theorem two_pow_mul_ge {a b : ℕ} (ha : 1 ≤ a) (hb : 1 ≤ b) : 2 ≤ 2 ^ a * b := by
  have h2 : 2 ≤ 2 ^ a := by
    calc 2 = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ a := Nat.pow_le_pow_right (by norm_num) ha
  calc 2 ≤ 2 ^ a := h2
    _ = 2 ^ a * 1 := (mul_one _).symm
    _ ≤ 2 ^ a * b := Nat.mul_le_mul_left _ hb

theorem mem_pairs_of_coprime6 {a b r : ℕ} (hb : b ∈ coprime6) (ha : 1 ≤ a) (hr : r ≤ a) :
    (2 ^ a * b - 1, r) ∈ pairs := by
  obtain ⟨h1, h2, h3⟩ := hb
  have hge := two_pow_mul_ge ha h1
  refine ⟨?_, ?_, ?_⟩
  · show 1 ≤ 2 ^ a * b - 1
    omega
  · show ¬ 3 ∣ 2 ^ a * b - 1 + 1
    rw [Nat.sub_add_cancel (by omega)]
    exact not_three_dvd_two_pow_mul h3
  · show r ≤ padicValNat 2 (2 ^ a * b - 1 + 1)
    rw [Nat.sub_add_cancel (by omega), padicValNat_two_pow_mul h2]
    exact hr

theorem pairs_decomp_odd {p : ℕ × ℕ} (hp : p ∈ pairs) :
    ∃ b ∈ coprime6, p.1 + 1 = 2 ^ padicValNat 2 (p.1 + 1) * b := by
  obtain ⟨h1, h3, hr⟩ := hp
  obtain ⟨b, hb⟩ : 2 ^ padicValNat 2 (p.1 + 1) ∣ p.1 + 1 := pow_padicValNat_dvd
  generalize hv : padicValNat 2 (p.1 + 1) = v at hb ⊢
  have hb1 : 1 ≤ b := by
    rcases Nat.eq_zero_or_pos b with h | h
    · rw [h] at hb; omega
    · exact h
  refine ⟨b, ⟨hb1, ?_, ?_⟩, hb⟩
  · intro h
    have h' : 2 ^ (v + 1) ∣ p.1 + 1 := by
      rw [hb, pow_succ]
      exact mul_dvd_mul_left _ h
    have := (padicValNat_dvd_iff_le (p := 2) (by omega)).mp h'
    omega
  · intro h
    exact h3 (hb ▸ Dvd.dvd.mul_left h _)

/-- The correction summand over triples `(n, r, j)`: `j < r ≤ v_2(n+1)`. -/
noncomputable def corrTerm (x : ℕ × ℕ × ℕ) : ℝ≥0∞ :=
  if 1 ≤ x.1 ∧ ¬ 3 ∣ x.1 + 1 ∧ x.2.1 ≤ padicValNat 2 (x.1 + 1) ∧ x.2.2 < x.2.1 then
    ENNReal.ofReal (wt (x.1, x.2.1) * b0Const ^ x.2.2)
  else 0

/-- `(b, j, r', a') ↦ (n, r, j)` with `n + 1 = 2^a b`, `a = j + 1 + r' + a'` and
`r = j + 1 + r'`. -/
def Phi (y : coprime6 × ℕ × ℕ × ℕ) : ℕ × ℕ × ℕ :=
  (2 ^ (y.2.1 + 1 + y.2.2.1 + y.2.2.2) * y.1.1 - 1, (y.2.1 + 1 + y.2.2.1, y.2.1))

theorem Phi_injective : Function.Injective Phi := by
  rintro ⟨⟨b, hb1, hb2, hb3⟩, j, r, a⟩ ⟨⟨b', hb1', hb2', hb3'⟩, j', r', a'⟩ h
  simp only [Phi, Prod.mk.injEq] at h
  obtain ⟨hn, hr, hj⟩ := h
  subst hj
  have e1 := two_pow_mul_ge (a := j + 1 + r + a) (by omega) hb1
  have e2 := two_pow_mul_ge (a := j + 1 + r' + a') (by omega) hb1'
  have hn' : 2 ^ (j + 1 + r + a) * b = 2 ^ (j + 1 + r' + a') * b' := by omega
  have hv := congrArg (padicValNat 2) hn'
  rw [padicValNat_two_pow_mul hb2, padicValNat_two_pow_mul hb2'] at hv
  have hbb : b = b' := by
    rw [← hv] at hn'
    exact Nat.eq_of_mul_eq_mul_left (by positivity) hn'
  have hrr : r = r' := by omega
  have haa : a = a' := by omega
  subst hbb hrr haa
  rfl

theorem corrTerm_Phi (y : coprime6 × ℕ × ℕ × ℕ) :
    corrTerm (Phi y) = ENNReal.ofReal ((y.1.1 : ℝ) ^ (-alphaExp)) *
      ENNReal.ofReal ((zConst * cConst * b0Const) ^ y.2.1 * (zConst * cConst) *
        (zConst * cConst) ^ y.2.2.1 * zConst ^ y.2.2.2) := by
  obtain ⟨⟨b, hbm⟩, j, r, a⟩ := y
  have hb1 : 1 ≤ b := hbm.1
  have hb2 : ¬ 2 ∣ b := hbm.2.1
  have hge := two_pow_mul_ge (a := j + 1 + r + a) (by omega) hb1
  have hmem := mem_pairs_of_coprime6 (a := j + 1 + r + a) (r := j + 1 + r) hbm
    (by omega) (by omega)
  have hv : padicValNat 2 (2 ^ (j + 1 + r + a) * b - 1 + 1) = j + 1 + r + a := by
    rw [Nat.sub_add_cancel (by omega), padicValNat_two_pow_mul hb2]
  have hcond : 1 ≤ 2 ^ (j + 1 + r + a) * b - 1 ∧ ¬ 3 ∣ 2 ^ (j + 1 + r + a) * b - 1 + 1 ∧
      j + 1 + r ≤ padicValNat 2 (2 ^ (j + 1 + r + a) * b - 1 + 1) ∧ j < j + 1 + r :=
    ⟨hmem.1, hmem.2.1, hmem.2.2, by omega⟩
  have hcast : (((2 ^ (j + 1 + r + a) * b - 1 : ℕ) : ℝ) + 1) = (2 : ℝ) ^ (j + 1 + r + a) * b := by
    have : (2 ^ (j + 1 + r + a) * b - 1) + 1 = 2 ^ (j + 1 + r + a) * b := by omega
    exact_mod_cast this
  have hb0 : (0 : ℝ) < b := by exact_mod_cast hb1
  simp only [corrTerm, Phi]
  simp only [hcond, and_self, not_false_eq_true, ↓reduceIte]
  rw [← ENNReal.ofReal_mul (Real.rpow_nonneg (by positivity) _), wt]
  congr 1
  simp only
  rw [hcast, Real.mul_rpow (by positivity) hb0.le, ← Real.rpow_pow_comm (by norm_num), zConst]
  ring

theorem corrTerm_support : Function.support corrTerm ⊆ Set.range Phi := by
  rintro ⟨n, r, j⟩ hx
  have hc : 1 ≤ n ∧ ¬ 3 ∣ n + 1 ∧ r ≤ padicValNat 2 (n + 1) ∧ j < r := by
    by_contra h
    exact hx (by simp only [corrTerm]; rw [ite_eq_right_iff.mpr (fun h' => absurd h' h)])
  obtain ⟨b, hbm, hnb⟩ := pairs_decomp_odd (p := (n, r)) ⟨hc.1, hc.2.1, hc.2.2.1⟩
  simp only at hnb
  refine ⟨(⟨b, hbm⟩, j, r - j - 1, padicValNat 2 (n + 1) - r), ?_⟩
  have hexp : j + 1 + (r - j - 1) + (padicValNat 2 (n + 1) - r) = padicValNat 2 (n + 1) := by
    omega
  simp only [Phi, hexp]
  rw [← hnb]
  simp only [Prod.mk.injEq]
  exact ⟨by omega, by omega, trivial⟩

theorem corr_triple :
    ∑' p : pairs, ENNReal.ofReal (wt p.1 * ∑ j ∈ Finset.range p.1.2, b0Const ^ j) =
      ∑' x : ℕ × ℕ × ℕ, corrTerm x := by
  have h1 : ∀ n r : ℕ, pairs.indicator (fun p : ℕ × ℕ =>
      ENNReal.ofReal (wt p * ∑ j ∈ Finset.range p.2, b0Const ^ j)) (n, r) =
        ∑' j : ℕ, corrTerm (n, r, j) := by
    intro n r
    by_cases hp : (n, r) ∈ pairs
    · rw [Set.indicator_of_mem hp, Finset.mul_sum,
        ENNReal.ofReal_sum_of_nonneg (fun j _ =>
          mul_nonneg (wt_nonneg _) (pow_nonneg b0Const_pos.le _)),
        tsum_eq_sum (s := Finset.range r)]
      · refine Finset.sum_congr rfl fun j hj => ?_
        have hj' : j < r := Finset.mem_range.mp hj
        have e1 : 1 ≤ n := hp.1
        have e2 : ¬ 3 ∣ n + 1 := hp.2.1
        have e3 : r ≤ padicValNat 2 (n + 1) := hp.2.2
        simp only [corrTerm, e1, e2, e3, hj', and_self, not_false_eq_true, ↓reduceIte]
      · intro j hj
        have : ¬ j < r := fun h => hj (Finset.mem_range.mpr h)
        simp only [corrTerm]
        rw [ite_eq_right_iff.mpr (fun h' => absurd h'.2.2.2 this)]
    · rw [Set.indicator_of_notMem hp]
      symm
      refine ENNReal.tsum_eq_zero.mpr fun j => ?_
      simp only [corrTerm]
      rw [ite_eq_right_iff.mpr (fun h' => absurd ⟨h'.1, h'.2.1, h'.2.2.1⟩ hp)]
  rw [tsum_subtype pairs (fun p : ℕ × ℕ =>
    ENNReal.ofReal (wt p * ∑ j ∈ Finset.range p.2, b0Const ^ j)),
    ENNReal.tsum_prod' (f := fun p : ℕ × ℕ => pairs.indicator (fun p : ℕ × ℕ =>
      ENNReal.ofReal (wt p * ∑ j ∈ Finset.range p.2, b0Const ^ j)) p),
    ENNReal.tsum_prod' (f := corrTerm)]
  refine tsum_congr fun n => ?_
  rw [ENNReal.tsum_prod' (f := fun y : ℕ × ℕ => corrTerm (n, y))]
  exact tsum_congr fun r => h1 n r

theorem corr_product :
    ∑' x : ℕ × ℕ × ℕ, corrTerm x =
      (∑' b : coprime6, ENNReal.ofReal ((b.1 : ℝ) ^ (-alphaExp))) *
        ((∑' j : ℕ, ENNReal.ofReal ((zConst * cConst * b0Const) ^ j)) *
          (ENNReal.ofReal (zConst * cConst) *
            ((∑' j : ℕ, ENNReal.ofReal ((zConst * cConst) ^ j)) *
              ∑' j : ℕ, ENNReal.ofReal (zConst ^ j)))) := by
  have hz := zConst_pos
  have hc := cConst_pos
  have hb := b0Const_pos
  rw [← Phi_injective.tsum_eq corrTerm_support]
  have h1 : ∀ y : coprime6 × ℕ × ℕ × ℕ, corrTerm (Phi y) =
      ENNReal.ofReal ((y.1.1 : ℝ) ^ (-alphaExp)) *
        (ENNReal.ofReal ((zConst * cConst * b0Const) ^ y.2.1) *
          (ENNReal.ofReal (zConst * cConst) *
            (ENNReal.ofReal ((zConst * cConst) ^ y.2.2.1) *
              ENNReal.ofReal (zConst ^ y.2.2.2)))) := by
    intro y
    rw [corrTerm_Phi, ENNReal.ofReal_mul (by positivity), ENNReal.ofReal_mul (by positivity),
      ENNReal.ofReal_mul (by positivity), mul_assoc, mul_assoc]
  rw [tsum_congr h1, ENNReal.tsum_prod']
  simp_rw [ENNReal.tsum_prod', ENNReal.tsum_mul_left, ENNReal.tsum_mul_right]

/-! ### The zeta factor and the Euler factors -/

theorem geom_ennreal {x : ℝ} (h0 : 0 ≤ x) (h1 : x < 1) :
    ∑' j : ℕ, ENNReal.ofReal (x ^ j) = ENNReal.ofReal (1 - x)⁻¹ := by
  rw [← ENNReal.ofReal_tsum_of_nonneg (fun j => pow_nonneg h0 j)
    (summable_geometric_of_lt_one h0 h1), tsum_geometric_of_lt_one h0 h1]

theorem summable_zeta : Summable fun n : ℕ => (((n : ℝ) + 1) ^ (-alphaExp)) := by
  have h := (Real.summable_nat_rpow (p := -alphaExp)).mpr (by rw [alphaExp]; norm_num)
  have := (summable_nat_add_iff 1).mpr h
  refine this.congr fun n => ?_
  push_cast
  rfl

theorem zetaAlpha_eq : zetaAlpha = ∑' n : ℕ, (((n : ℝ) + 1) ^ (-alphaExp)) := by
  have h1 : 1 < ((alphaExp : ℝ) : ℂ).re := by
    rw [Complex.ofReal_re, alphaExp]; norm_num
  rw [zetaAlpha, zeta_eq_tsum_one_div_nat_add_one_cpow h1]
  have : ∀ n : ℕ, 1 / ((n : ℂ) + 1) ^ ((alphaExp : ℝ) : ℂ) =
      ((((n : ℝ) + 1) ^ (-alphaExp) : ℝ) : ℂ) := by
    intro n
    have hx : (0 : ℝ) ≤ (n : ℝ) + 1 := by positivity
    rw [Complex.ofReal_cpow hx]
    push_cast
    rw [Complex.cpow_neg, one_div]
  rw [tsum_congr this, ← Complex.ofReal_tsum, Complex.ofReal_re]

/-- `(a, e, b) ↦ 2^a 3^e b - 1`, the factorization of `k + 1`. -/
def Theta (y : ℕ × ℕ × coprime6) : ℕ := 2 ^ y.1 * 3 ^ y.2.1 * y.2.2.1 - 1

theorem Theta_succ (y : ℕ × ℕ × coprime6) : Theta y + 1 = 2 ^ y.1 * 3 ^ y.2.1 * y.2.2.1 := by
  have : 1 ≤ y.2.2.1 := y.2.2.2.1
  have : 1 ≤ 2 ^ y.1 * 3 ^ y.2.1 * y.2.2.1 := Nat.one_le_iff_ne_zero.mpr (by positivity)
  rw [Theta]; omega

theorem padicValNat_two_fact {a e b : ℕ} (hb : ¬ 2 ∣ b) :
    padicValNat 2 (2 ^ a * 3 ^ e * b) = a := by
  have h3 : padicValNat 2 (3 ^ e) = 0 := by
    apply padicValNat.eq_zero_of_not_dvd
    intro h
    have := Nat.Prime.dvd_of_dvd_pow Nat.prime_two h
    omega
  rw [padicValNat.mul (by positivity) (by omega),
    padicValNat.mul (pow_ne_zero _ (by norm_num)) (pow_ne_zero _ (by norm_num)),
    padicValNat.prime_pow, h3, padicValNat.eq_zero_of_not_dvd hb]
  simp

theorem padicValNat_three_fact {a e b : ℕ} (hb1 : 1 ≤ b) (hb : ¬ 3 ∣ b) :
    padicValNat 3 (2 ^ a * 3 ^ e * b) = e := by
  have h2 : padicValNat 3 (2 ^ a) = 0 := by
    apply padicValNat.eq_zero_of_not_dvd
    intro h
    have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three h
    omega
  rw [padicValNat.mul (by positivity) (by omega),
    padicValNat.mul (pow_ne_zero _ (by norm_num)) (pow_ne_zero _ (by norm_num)),
    padicValNat.prime_pow, h2, padicValNat.eq_zero_of_not_dvd hb]
  simp

theorem Theta_injective : Function.Injective Theta := by
  rintro ⟨a, e, ⟨b, hb⟩⟩ ⟨a', e', ⟨b', hb'⟩⟩ h
  have h1 := Theta_succ (a, e, (⟨b, hb⟩ : coprime6))
  have h2 := Theta_succ (a', e', (⟨b', hb'⟩ : coprime6))
  simp only at h1 h2
  have hh : 2 ^ a * 3 ^ e * b = 2 ^ a' * 3 ^ e' * b' := by
    rw [← h1, ← h2, h]
  have haa : a = a' := by
    have := congrArg (padicValNat 2) hh
    rwa [padicValNat_two_fact hb.2.1, padicValNat_two_fact hb'.2.1] at this
  have hee : e = e' := by
    have := congrArg (padicValNat 3) hh
    rwa [padicValNat_three_fact hb.1 hb.2.2, padicValNat_three_fact hb'.1 hb'.2.2] at this
  subst haa hee
  have : b = b' := Nat.eq_of_mul_eq_mul_left (by positivity) hh
  subst this
  rfl

theorem Theta_surjective (k : ℕ) : ∃ y, Theta y = k := by
  obtain ⟨a, m, h2, hk⟩ := Nat.exists_eq_pow_mul_and_not_dvd (n := k + 1) (by omega) 2 (by norm_num)
  have hm : m ≠ 0 := by rintro rfl; simp at hk
  obtain ⟨e, b, h3, hm'⟩ := Nat.exists_eq_pow_mul_and_not_dvd hm 3 (by norm_num)
  have hb : b ∈ coprime6 := by
    refine ⟨?_, ?_, h3⟩
    · rcases Nat.eq_zero_or_pos b with h | h
      · rw [h] at hm'; simp at hm'; exact absurd hm' hm
      · exact h
    · intro h; exact h2 (hm' ▸ Dvd.dvd.mul_left h _)
  refine ⟨(a, e, (⟨b, hb⟩ : coprime6)), ?_⟩
  have := Theta_succ (a, e, (⟨b, hb⟩ : coprime6))
  simp only at this
  rw [mul_assoc, ← hm', ← hk] at this
  omega

theorem euler_split :
    ENNReal.ofReal (∑' n : ℕ, (((n : ℝ) + 1) ^ (-alphaExp))) =
      (∑' j : ℕ, ENNReal.ofReal (zConst ^ j)) *
        ((∑' j : ℕ, ENNReal.ofReal (((3 : ℝ) ^ (-alphaExp)) ^ j)) *
          ∑' b : coprime6, ENNReal.ofReal ((b.1 : ℝ) ^ (-alphaExp))) := by
  rw [ENNReal.ofReal_tsum_of_nonneg (fun n => by positivity) summable_zeta]
  have hsupp : Function.support (fun n : ℕ => ENNReal.ofReal (((n : ℝ) + 1) ^ (-alphaExp))) ⊆
      Set.range Theta := fun k _ => Theta_surjective k
  rw [← Theta_injective.tsum_eq hsupp]
  have h1 : ∀ y : ℕ × ℕ × coprime6,
      ENNReal.ofReal ((((Theta y : ℕ) : ℝ) + 1) ^ (-alphaExp)) =
        ENNReal.ofReal (zConst ^ y.1) *
          (ENNReal.ofReal (((3 : ℝ) ^ (-alphaExp)) ^ y.2.1) *
            ENNReal.ofReal ((y.2.2.1 : ℝ) ^ (-alphaExp))) := by
    intro y
    have hb0 : (0 : ℝ) < y.2.2.1 := by exact_mod_cast y.2.2.2.1
    have hcast : (((Theta y : ℕ) : ℝ) + 1) = (2 : ℝ) ^ y.1 * 3 ^ y.2.1 * y.2.2.1 := by
      exact_mod_cast Theta_succ y
    rw [hcast, Real.mul_rpow (by positivity) hb0.le, Real.mul_rpow (by positivity) (by positivity),
      ← Real.rpow_pow_comm (by norm_num), ← Real.rpow_pow_comm (by norm_num), zConst,
      ENNReal.ofReal_mul (by positivity), ENNReal.ofReal_mul (by positivity), mul_assoc]
  rw [tsum_congr h1, ENNReal.tsum_prod']
  simp_rw [ENNReal.tsum_prod', ENNReal.tsum_mul_left, ENNReal.tsum_mul_right]

/-! ### The numerical bounds -/

theorem partial_zeta_le (N : ℕ) :
    ∑ i ∈ Finset.range N, (((i : ℝ) + 2) ^ (-alphaExp)) ≤ 4 := by
  have hanti : AntitoneOn (fun x : ℝ => x ^ (-alphaExp)) (Set.Icc 1 (1 + N)) := by
    intro x hx y hy hxy
    exact Real.rpow_le_rpow_of_nonpos (by linarith [hx.1]) hxy (by rw [alphaExp]; norm_num)
  have h := hanti.sum_le_integral
  have hi : ∫ x in (1 : ℝ)..1 + N, x ^ (-alphaExp) =
      ((1 + N) ^ (-alphaExp + 1) - 1 ^ (-alphaExp + 1)) / (-alphaExp + 1) := by
    apply integral_rpow
    right
    refine ⟨by rw [alphaExp]; norm_num, ?_⟩
    rw [Set.mem_uIcc]
    push Not
    constructor <;> intro h <;> linarith [(Nat.cast_nonneg N : (0 : ℝ) ≤ N)]
  have hle : ((1 + (N : ℝ)) ^ (-alphaExp + 1) - 1 ^ (-alphaExp + 1)) / (-alphaExp + 1) ≤ 4 := by
    rw [alphaExp, show (-(5 / 4 : ℝ) + 1) = -(1 / 4) by norm_num, Real.one_rpow,
      div_le_iff_of_neg (by norm_num)]
    have : 0 ≤ (1 + (N : ℝ)) ^ (-(1 / 4 : ℝ)) := Real.rpow_nonneg (by positivity) _
    linarith
  refine le_trans ?_ (hi ▸ hle)
  refine le_trans (le_of_eq ?_) h
  refine Finset.sum_congr rfl fun i _ => ?_
  push_cast
  ring_nf

theorem zeta_le_five : ∑' n : ℕ, (((n : ℝ) + 1) ^ (-alphaExp)) ≤ 5 := by
  refine summable_zeta.tsum_le_of_sum_range_le fun N => ?_
  rcases N with _ | N
  · simp
  · rw [Finset.sum_range_succ']
    have := partial_zeta_le N
    have e : ∀ i : ℕ, (((i + 1 : ℕ) : ℝ) + 1) ^ (-alphaExp) = (((i : ℝ) + 2) ^ (-alphaExp)) := by
      intro i; push_cast; ring_nf
    simp only [e, Nat.cast_zero, zero_add, Real.one_rpow]
    linarith

theorem root2_gt_one : 1 < root2 := by
  by_contra h
  push Not at h
  have := pow_le_one₀ root2_pos.le h (n := 4)
  rw [root2_pow4] at this
  norm_num at this

theorem root3_gt_one : 1 < root3 := by
  by_contra h
  push Not at h
  have := pow_le_one₀ root3_pos.le h (n := 4)
  rw [root3_pow4] at this
  norm_num at this

theorem zConst_lt_one : zConst < 1 := by
  rw [zConst_eq]
  have := root2_gt_one
  rw [div_lt_one (by positivity)]
  linarith

theorem three_rpow_neg_alpha : (3 : ℝ) ^ (-alphaExp) = 1 / (3 * root3) := by
  rw [Real.rpow_neg (by norm_num), three_rpow_alpha, one_div]

theorem three_rpow_neg_alpha_lt_one : (3 : ℝ) ^ (-alphaExp) < 1 := by
  rw [three_rpow_neg_alpha]
  have := root3_gt_one
  rw [div_lt_one (by positivity)]
  linarith

theorem zc_eq : zConst * cConst = 2 * root2 / (3 * root3 ^ 2) := by
  have := root2_pos
  have := root3_pos
  rw [zConst_eq, cConst_eq]
  field_simp
  ring

theorem zc_lt_half : zConst * cConst < 1 / 2 := by
  have h2 := root2_pos
  have h3 := root3_pos
  rw [zc_eq, div_lt_div_iff₀ (by positivity) (by norm_num)]
  have h : 4 * root2 < 3 * root3 ^ 2 := by
    refine lt_of_pow_lt_pow_left₀ 4 (by positivity) ?_
    have e2 := root2_pow4
    have e3 : (root3 ^ 2) ^ 4 = 9 := by
      rw [← pow_mul, show 2 * 4 = 4 * 2 by rfl, pow_mul, root3_pow4]; norm_num
    rw [mul_pow, mul_pow, e2, e3]
    norm_num
  linarith

theorem zcb0_lt : zConst * cConst * b0Const < 2 / 3 := by
  have h2 := root2_pos
  have h3 := root3_pos
  have h31 := root3_gt_one
  have : zConst * cConst * b0Const = 2 / (3 * root3) := by
    rw [zc_eq, b0Const_eq]
    field_simp
  rw [this, div_lt_div_iff₀ (by positivity) (by norm_num)]
  linarith

theorem zc_pos : 0 < zConst * cConst := mul_pos zConst_pos cConst_pos

theorem delta_nonneg : 0 ≤ delta := by
  have h1 := zc_lt_half
  have h2 := zcb0_lt
  have h3 := zc_pos
  have h4 := three_rpow_neg_alpha_lt_one
  have h5 : 0 ≤ zetaAlpha := by
    rw [zetaAlpha_eq]; exact tsum_nonneg fun n => by positivity
  have h6 := b0Const_pos
  unfold delta
  have : 0 < 1 - zConst * cConst := by linarith
  have : 0 < 1 - zConst * cConst * b0Const := by linarith
  have : 0 ≤ 1 - (3 : ℝ) ^ (-alphaExp) := by linarith
  positivity

theorem delta_lt : delta < 15 := by
  have h1 := zc_lt_half
  have h2 := zcb0_lt
  have h3 := zc_pos
  have h4 := three_rpow_neg_alpha_lt_one
  have h5 : 0 ≤ zetaAlpha := by
    rw [zetaAlpha_eq]; exact tsum_nonneg fun n => by positivity
  have h6 : zetaAlpha ≤ 5 := by rw [zetaAlpha_eq]; exact zeta_le_five
  have h7 : 0 < (3 : ℝ) ^ (-alphaExp) := by positivity
  have hq : 0 < 1 - zConst * cConst := by linarith
  have hy : 0 < 1 - zConst * cConst * b0Const := by linarith
  have hB : zConst * cConst / ((1 - zConst * cConst) * (1 - zConst * cConst * b0Const)) < 3 := by
    rw [div_lt_iff₀ (by positivity)]
    nlinarith
  have hB0 : 0 ≤ zConst * cConst / ((1 - zConst * cConst) * (1 - zConst * cConst * b0Const)) := by
    positivity
  have hA : (1 - (3 : ℝ) ^ (-alphaExp)) * zetaAlpha ≤ 5 := by nlinarith
  have hA0 : 0 ≤ (1 - (3 : ℝ) ^ (-alphaExp)) * zetaAlpha := by
    apply mul_nonneg <;> linarith
  have : delta = (1 - (3 : ℝ) ^ (-alphaExp)) * zetaAlpha *
      (zConst * cConst / ((1 - zConst * cConst) * (1 - zConst * cConst * b0Const))) := by
    unfold delta; ring
  rw [this]
  nlinarith

/-! ### The power majorant -/

theorem cConst_gt : 13 / 12 < cConst := by
  have hc := cConst_pos
  have := cConst_sq
  nlinarith

theorem cConst_pow8 : cConst ^ 8 < 2 := by
  have h : cConst ^ 8 = (cConst ^ 2) ^ 4 := by rw [← pow_mul]
  rw [h, cConst_sq]
  norm_num

theorem cConst_lt_root : cConst < (2 : ℝ) ^ (1 / 8 : ℝ) := by
  have hc := cConst_pos
  refine lt_of_pow_lt_pow_left₀ 8 (by positivity) ?_
  have e : ((2 : ℝ) ^ (1 / 8 : ℝ)) ^ 8 = 2 := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
    norm_num
  rw [e]
  exact cConst_pow8

theorem geom_lt (a : ℕ) : ∑ r ∈ Finset.range (a + 1), cConst ^ r < 13 * cConst ^ a := by
  have hc := cConst_pos
  have hg := cConst_gt
  have hS : (∑ r ∈ Finset.range (a + 1), cConst ^ r) * (cConst - 1) = cConst ^ (a + 1) - 1 :=
    geom_sum_mul cConst (a + 1)
  have hp : 0 < cConst ^ a := by positivity
  rw [pow_succ] at hS
  by_contra h
  push Not at h
  nlinarith

theorem u_lt {n : ℕ} (hn : 1 ≤ n) : u n < 13 * ((n : ℝ) + 1) ^ (-(9 / 8 : ℝ)) := by
  have hn0 : (0 : ℝ) < (n : ℝ) + 1 := by positivity
  by_cases h3 : 3 ∣ n + 1
  · have : u n = 0 := by simp only [u, h3, and_false, not_true_eq_false, ↓reduceIte]
    rw [this]
    positivity
  · have hu : u n = ((n : ℝ) + 1) ^ (-alphaExp) *
        ∑ r ∈ Finset.range (padicValNat 2 (n + 1) + 1), cConst ^ r := by
      simp only [u, hn, h3, and_self, not_false_eq_true, ↓reduceIte]
    rw [hu]
    set a := padicValNat 2 (n + 1) with ha
    have hS := geom_lt a
    have hca : cConst ^ a ≤ ((n : ℝ) + 1) ^ (1 / 8 : ℝ) := by
      have h2 : (2 : ℕ) ^ a ≤ n + 1 := Nat.le_of_dvd (by omega) pow_padicValNat_dvd
      have h2' : (2 : ℝ) ^ a ≤ (n : ℝ) + 1 := by exact_mod_cast h2
      calc cConst ^ a ≤ ((2 : ℝ) ^ (1 / 8 : ℝ)) ^ a :=
            pow_le_pow_left₀ cConst_pos.le cConst_lt_root.le a
        _ = ((2 : ℝ) ^ a) ^ (1 / 8 : ℝ) := Real.rpow_pow_comm (by norm_num) _ _
        _ ≤ ((n : ℝ) + 1) ^ (1 / 8 : ℝ) :=
            Real.rpow_le_rpow (by positivity) h2' (by norm_num)
    have hpos : 0 < ((n : ℝ) + 1) ^ (-alphaExp) := Real.rpow_pos_of_pos hn0 _
    calc ((n : ℝ) + 1) ^ (-alphaExp) * ∑ r ∈ Finset.range (a + 1), cConst ^ r
        < ((n : ℝ) + 1) ^ (-alphaExp) * (13 * ((n : ℝ) + 1) ^ (1 / 8 : ℝ)) := by
          apply mul_lt_mul_of_pos_left _ hpos
          linarith
      _ = 13 * ((n : ℝ) + 1) ^ (-(9 / 8 : ℝ)) := by
          rw [show -(9 / 8 : ℝ) = -alphaExp + 1 / 8 by rw [alphaExp]; norm_num,
            Real.rpow_add hn0]
          ring

/-! ### The value of the correction and the claim -/

theorem coprime6_sum :
    ∑' b : coprime6, ENNReal.ofReal ((b.1 : ℝ) ^ (-alphaExp)) =
      ENNReal.ofReal ((1 - zConst) * (1 - (3 : ℝ) ^ (-alphaExp)) * zetaAlpha) := by
  have hz0 := zConst_pos
  have hz1 := zConst_lt_one
  have hq0 : 0 < (3 : ℝ) ^ (-alphaExp) := by positivity
  have hq1 := three_rpow_neg_alpha_lt_one
  have h := euler_split
  rw [geom_ennreal hz0.le hz1, geom_ennreal hq0.le hq1, ← zetaAlpha_eq] at h
  have hX : 0 < 1 - zConst := by linarith
  have hY : 0 < 1 - (3 : ℝ) ^ (-alphaExp) := by linarith
  have e1 : ENNReal.ofReal (1 - zConst) * ENNReal.ofReal (1 - zConst)⁻¹ = 1 := by
    rw [← ENNReal.ofReal_mul hX.le, mul_inv_cancel₀ hX.ne', ENNReal.ofReal_one]
  have e2 : ENNReal.ofReal (1 - (3 : ℝ) ^ (-alphaExp)) *
      ENNReal.ofReal (1 - (3 : ℝ) ^ (-alphaExp))⁻¹ = 1 := by
    rw [← ENNReal.ofReal_mul hY.le, mul_inv_cancel₀ hY.ne', ENNReal.ofReal_one]
  have hζ : 0 ≤ zetaAlpha := by
    rw [zetaAlpha_eq]; exact tsum_nonneg fun n => by positivity
  rw [ENNReal.ofReal_mul (by positivity), ENNReal.ofReal_mul hX.le, h]
  calc ∑' b : coprime6, ENNReal.ofReal ((b.1 : ℝ) ^ (-alphaExp))
      = (ENNReal.ofReal (1 - zConst) * ENNReal.ofReal (1 - zConst)⁻¹) *
          ((ENNReal.ofReal (1 - (3 : ℝ) ^ (-alphaExp)) *
            ENNReal.ofReal (1 - (3 : ℝ) ^ (-alphaExp))⁻¹) *
            ∑' b : coprime6, ENNReal.ofReal ((b.1 : ℝ) ^ (-alphaExp))) := by
        rw [e1, e2]; ring
    _ = _ := by ring

theorem corr_value :
    ∑' p : pairs, ENNReal.ofReal (wt p.1 * ∑ j ∈ Finset.range p.1.2, b0Const ^ j) =
      ENNReal.ofReal delta := by
  have hz0 := zConst_pos
  have hz1 := zConst_lt_one
  have hx0 := zc_pos
  have hx1 := zc_lt_half
  have hy1 := zcb0_lt
  have hb0 := b0Const_pos
  have hy0 : 0 < zConst * cConst * b0Const := by positivity
  rw [corr_triple, corr_product, coprime6_sum, geom_ennreal hy0.le (by linarith),
    geom_ennreal hx0.le (by linarith), geom_ennreal hz0.le hz1]
  have hq0 : 0 < (3 : ℝ) ^ (-alphaExp) := by positivity
  have hq1 := three_rpow_neg_alpha_lt_one
  have hζ : 0 ≤ zetaAlpha := by
    rw [zetaAlpha_eq]; exact tsum_nonneg fun n => by positivity
  have h1 : 0 < 1 - zConst := by linarith
  have h2 : 0 < 1 - zConst * cConst := by linarith
  have h3 : 0 < 1 - zConst * cConst * b0Const := by linarith
  have h4 : 0 < 1 - (3 : ℝ) ^ (-alphaExp) := by linarith
  rw [← ENNReal.ofReal_mul (by positivity), ← ENNReal.ofReal_mul (by positivity),
    ← ENNReal.ofReal_mul (by positivity), ← ENNReal.ofReal_mul (by positivity)]
  congr 1
  unfold delta
  field_simp

theorem claim : statement := by
  refine ⟨?_, delta_nonneg, delta_lt, fun n hn => u_lt hn⟩
  rw [split_eq, corr_value]

end Collatz.L8943
