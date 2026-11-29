/-
Collatz/SpinePotential/L8945_DominantStreamPartition/Proof.lean -- proof of
claim L8945.

Wiki claim: wiki/theory/spine_potential/L8945_dominant_stream_partition (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Positive carry: `lambda_t(n) n <= T^t(n)` (`lam_mul_le`), so a return
  `T^q y = y` has `lambda_q(y) < 1` (`lam_return`); with `u < 13
  (n+1)^(-9/8)` of L8943 the value of a pair is bounded by
  `13 y^(1/4) (n+1)^(-9/8)` (`val_le_bound`) and the descent threshold
  forces `val^4 (y+1)^5 < 1` (`val_pow4_lt_one`).
* The competitor: the all-odd predecessor of `m` (source transport of
  L8943) pays `v(m) lambda_t(m)^(1/4)` at every horizon
  (`competitor`), whence `K >= v`, the finiteness of the pairs above a
  positive level (`finite_level`), attainment and finitely many
  maximizers (`exists_maximizer`, `maximizers_finite`).
* Ownership: both pairs of a nonowned pair and its winner pick up the same
  next multiplier (`val_succ`), so nonownership propagates and the owned
  times of a source form an initial segment (`owned_succ`, `owned_iff`);
  every endpoint has exactly one owner (`owner_exists`, `owner_unique`);
  a repeat is never owned (`not_owned_repeat`) and neither is a time
  past the descent threshold (`not_owned_desc`).
* The extended identity is the rearrangement of the owner pairs
  (`sum_identity`); `S <= DESC` is termwise (`sum_le_desc`); finiteness of
  `DESC` bounds `min(delta, rho)` (`minTime_ne_top`), and strong
  induction gives eventual periodicity (`eventually_periodic`); the
  coefficient bound follows from the competitor (`lam_bound`).
-/
import Collatz.SpinePotential.L8945_DominantStreamPartition.Statement
import Collatz.SpinePotential.L8943_AllOddSourceTransport.Proof

open scoped ENNReal

namespace Collatz.L8945

open Collatz.L8943

/-! ### Orbits and multipliers -/

theorem T_pos {n : ℕ} (hn : 1 ≤ n) : 1 ≤ collatzT n := by
  unfold collatzT; split_ifs <;> omega

theorem iter_pos {n : ℕ} (hn : 1 ≤ n) : ∀ t, 1 ≤ collatzT^[t] n := by
  intro t
  induction t with
  | zero => simpa
  | succ t ih => rw [Function.iterate_succ_apply']; exact T_pos ih

theorem iter_add' (r t n : ℕ) : collatzT^[r + t] n = collatzT^[t] (collatzT^[r] n) := by
  rw [add_comm, Function.iterate_add_apply]

theorem lam_one (m : ℕ) : lam 1 m = if m % 2 = 1 then 3 / 2 else 1 / 2 := by
  unfold lam oddCount
  by_cases h : m % 2 = 1 <;> simp [h, Finset.filter_singleton]

theorem lam_pos (t n : ℕ) : 0 < lam t n := by unfold lam; positivity

theorem lam_one_mul_le (m : ℕ) : lam 1 m * m ≤ collatzT m := by
  rcases Nat.even_or_odd' m with ⟨k, hk | hk⟩
  · subst hk
    have h : (2 * k) % 2 = 0 := by omega
    have hl : lam 1 (2 * k) = 1 / 2 := by rw [lam_one]; simp
    rw [hl, collatzT_of_even h, Nat.mul_div_cancel_left _ (by norm_num)]
    push_cast; linarith
  · subst hk
    have h : (2 * k + 1) % 2 = 1 := by omega
    have hl : lam 1 (2 * k + 1) = 3 / 2 := by rw [lam_one]; simp [h]
    rw [hl, collatzT_of_odd h, show (3 * (2 * k + 1) + 1) / 2 = 3 * k + 2 by omega]
    push_cast; linarith

theorem lam_mul_le (n : ℕ) : ∀ t, lam t n * n ≤ (collatzT^[t] n : ℕ) := by
  intro t
  induction t with
  | zero => simp [lam, oddCount]
  | succ t ih =>
    rw [lam_add t 1 n, Function.iterate_succ_apply']
    have h2 := lam_one_mul_le (collatzT^[t] n)
    have h3 : 0 ≤ lam 1 (collatzT^[t] n) := (lam_pos _ _).le
    calc lam t n * lam 1 (collatzT^[t] n) * n
        = lam 1 (collatzT^[t] n) * (lam t n * n) := by ring
      _ ≤ lam 1 (collatzT^[t] n) * (collatzT^[t] n : ℕ) :=
          mul_le_mul_of_nonneg_left ih h3
      _ ≤ _ := h2

theorem lam_le_div {n : ℕ} (hn : 1 ≤ n) (t : ℕ) : lam t n ≤ (collatzT^[t] n : ℕ) / n := by
  have hn' : (0 : ℝ) < n := by exact_mod_cast hn
  rw [le_div_iff₀ hn']
  exact lam_mul_le n t

theorem lam_return {y q : ℕ} (hy : 1 ≤ y) (hq : 1 ≤ q) (h : collatzT^[q] y = y) :
    lam q y < 1 := by
  have h1 := lam_mul_le y q
  rw [h] at h1
  have hy' : (1 : ℝ) ≤ y := by exact_mod_cast hy
  have hle : lam q y ≤ 1 := by nlinarith
  refine lt_of_le_of_ne hle ?_
  intro heq
  unfold lam at heq
  have h1 : (3 : ℝ) ^ oddCount q y = 2 ^ q := by
    rw [div_eq_one_iff_eq (by positivity)] at heq; exact heq
  have h2 : (3 : ℕ) ^ oddCount q y = 2 ^ q := by exact_mod_cast h1
  have h3 : Odd ((3 : ℕ) ^ oddCount q y) := Odd.pow (by decide)
  have h4 : Even ((2 : ℕ) ^ q) := (Nat.even_pow.mpr ⟨even_two, by omega⟩)
  rw [h2] at h3
  exact (Nat.not_even_iff_odd.mpr h3) h4

/-! ### Values of pairs -/

theorem u_nonneg (n : ℕ) : 0 ≤ u n := by
  have hc := cConst_pos
  unfold u
  split_ifs
  · exact mul_nonneg (Real.rpow_nonneg (by positivity) _)
      (Finset.sum_nonneg fun r _ => pow_nonneg hc.le r)
  · exact le_rfl

theorem val_nonneg (p : ℕ × ℕ) : 0 ≤ val p :=
  mul_nonneg (u_nonneg _) (Real.rpow_nonneg (lam_pos _ _).le _)

theorem val_succ (n t : ℕ) :
    val (n, t + 1) = val (n, t) * lam 1 (collatzT^[t] n) ^ sExp := by
  unfold val
  simp only
  rw [lam_add t 1 n, Real.mul_rpow (lam_pos _ _).le (lam_pos _ _).le]
  ring

theorem val_le_bound {n t : ℕ} (hn : 1 ≤ n) :
    val (n, t) ≤ 13 * ((collatzT^[t] n : ℕ) : ℝ) ^ (1 / 4 : ℝ) *
      ((n : ℝ) + 1) ^ (-(9 / 8 : ℝ)) := by
  have hu := u_lt hn
  have hy1 : (1 : ℝ) ≤ n := by exact_mod_cast hn
  have hl : lam t n ^ sExp ≤ ((collatzT^[t] n : ℕ) : ℝ) ^ (1 / 4 : ℝ) := by
    rw [sExp]
    apply Real.rpow_le_rpow (lam_pos _ _).le _ (by norm_num)
    calc lam t n ≤ (collatzT^[t] n : ℕ) / n := lam_le_div hn t
      _ ≤ (collatzT^[t] n : ℕ) := div_le_self (Nat.cast_nonneg _) hy1
  unfold val
  simp only
  have h0 : 0 ≤ lam t n ^ sExp := Real.rpow_nonneg (lam_pos _ _).le _
  calc u n * lam t n ^ sExp ≤ (13 * ((n : ℝ) + 1) ^ (-(9 / 8 : ℝ))) *
        ((collatzT^[t] n : ℕ) : ℝ) ^ (1 / 4 : ℝ) :=
        mul_le_mul hu.le hl h0 (by positivity)
    _ = _ := by ring

theorem val_le_const {n t : ℕ} (hn : 1 ≤ n) :
    val (n, t) ≤ 13 * ((collatzT^[t] n : ℕ) : ℝ) ^ (1 / 4 : ℝ) := by
  refine (val_le_bound hn).trans ?_
  have h1 : ((n : ℝ) + 1) ^ (-(9 / 8 : ℝ)) ≤ 1 :=
    Real.rpow_le_one_of_one_le_of_nonpos (by have : (0 : ℝ) ≤ n := Nat.cast_nonneg _; linarith)
      (by norm_num)
  have h2 : 0 ≤ ((collatzT^[t] n : ℕ) : ℝ) ^ (1 / 4 : ℝ) := Real.rpow_nonneg (Nat.cast_nonneg _) _
  nlinarith

theorem val_pow4 (n t : ℕ) : val (n, t) ^ 4 = u n ^ 4 * lam t n := by
  unfold val
  simp only
  rw [mul_pow, ← Real.rpow_natCast (lam t n ^ sExp) 4, ← Real.rpow_mul (lam_pos _ _).le]
  rw [sExp]; norm_num

theorem val_pow4_lt_one {n t : ℕ} (hn : 1 ≤ n)
    (hthr : ((collatzT^[t] n : ℕ) : ℝ) + 1 <
      ((n : ℝ) + 1) ^ (11 / 12 : ℝ) / ((2 : ℝ) ^ (1 / 6 : ℝ) * (13 : ℝ) ^ (2 / 3 : ℝ))) :
    val (n, t) ^ 4 * (((collatzT^[t] n : ℕ) : ℝ) + 1) ^ 5 < 1 := by
  have hn1 : (1 : ℝ) ≤ n := by exact_mod_cast hn
  have hv4 := val_pow4 n t
  have hlam : lam t n ≤ ((collatzT^[t] n : ℕ) : ℝ) / n := lam_le_div hn t
  have hu := u_lt hn
  have hu0 := u_nonneg n
  have hy0 : (0 : ℝ) ≤ ((collatzT^[t] n : ℕ) : ℝ) := Nat.cast_nonneg _
  generalize ((collatzT^[t] n : ℕ) : ℝ) = y at hthr hlam hy0 ⊢
  have hX : (0 : ℝ) < (n : ℝ) + 1 := by positivity
  have hyn : y / n ≤ 2 * (y + 1) / ((n : ℝ) + 1) := by
    rw [div_le_div_iff₀ (by positivity) hX]
    nlinarith
  have hQ : (0 : ℝ) < ((n : ℝ) + 1) ^ (-(9 / 2 : ℝ)) := Real.rpow_pos_of_pos hX _
  have hQR : ((n : ℝ) + 1) ^ (-(9 / 2 : ℝ)) * ((n : ℝ) + 1) ^ (11 / 2 : ℝ) = (n : ℝ) + 1 := by
    rw [← Real.rpow_add hX]; norm_num
  have hA4 : (((n : ℝ) + 1) ^ (-(9 / 8 : ℝ))) ^ 4 = ((n : ℝ) + 1) ^ (-(9 / 2 : ℝ)) := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul hX.le]; norm_num
  have hu4 : u n ^ 4 ≤ 13 ^ 4 * ((n : ℝ) + 1) ^ (-(9 / 2 : ℝ)) := by
    have := pow_le_pow_left₀ hu0 hu.le 4
    rw [mul_pow, hA4] at this
    exact this
  have hB6 : (y + 1) ^ 6 < ((n : ℝ) + 1) ^ (11 / 2 : ℝ) / (2 * 13 ^ 4) := by
    have h := pow_lt_pow_left₀ hthr (by positivity) (by norm_num : (6 : ℕ) ≠ 0)
    have e : (((n : ℝ) + 1) ^ (11 / 12 : ℝ) / ((2 : ℝ) ^ (1 / 6 : ℝ) * (13 : ℝ) ^ (2 / 3 : ℝ))) ^ 6 =
        ((n : ℝ) + 1) ^ (11 / 2 : ℝ) / (2 * 13 ^ 4) := by
      rw [div_pow, mul_pow, ← Real.rpow_natCast (((n : ℝ) + 1) ^ (11 / 12 : ℝ)) 6]
      rw [← Real.rpow_natCast ((2 : ℝ) ^ (1 / 6 : ℝ)) 6, ← Real.rpow_natCast ((13 : ℝ) ^ (2 / 3 : ℝ)) 6]
      rw [← Real.rpow_mul hX.le, ← Real.rpow_mul (by norm_num), ← Real.rpow_mul (by norm_num)]
      norm_num
    rwa [e] at h
  rw [hv4]
  calc u n ^ 4 * lam t n * (y + 1) ^ 5
      ≤ u n ^ 4 * (2 * (y + 1) / ((n : ℝ) + 1)) * (y + 1) ^ 5 := by
        gcongr
        exact hlam.trans hyn
    _ = 2 * u n ^ 4 * (y + 1) ^ 6 / ((n : ℝ) + 1) := by field_simp
    _ ≤ 2 * (13 ^ 4 * ((n : ℝ) + 1) ^ (-(9 / 2 : ℝ))) * (y + 1) ^ 6 / ((n : ℝ) + 1) := by
        gcongr
    _ < 2 * (13 ^ 4 * ((n : ℝ) + 1) ^ (-(9 / 2 : ℝ))) *
          (((n : ℝ) + 1) ^ (11 / 2 : ℝ) / (2 * 13 ^ 4)) / ((n : ℝ) + 1) := by
        gcongr
    _ = 1 := by
        rw [show 2 * (13 ^ 4 * ((n : ℝ) + 1) ^ (-(9 / 2 : ℝ))) *
          (((n : ℝ) + 1) ^ (11 / 2 : ℝ) / (2 * 13 ^ 4)) / ((n : ℝ) + 1) =
          (((n : ℝ) + 1) ^ (-(9 / 2 : ℝ)) * ((n : ℝ) + 1) ^ (11 / 2 : ℝ)) / ((n : ℝ) + 1) by
            field_simp, hQR]
        field_simp

/-! ### The competitor and the level sets -/

theorem lam_zero (m : ℕ) : lam 0 m = 1 := by simp [lam, oddCount]

theorem v_pos {y : ℕ} (hy : 1 ≤ y) : 0 < v y := by
  simp only [v, hy, ↓reduceIte]
  positivity

theorem competitor {m : ℕ} (hm : 1 ≤ m) : ∃ n r : ℕ, 1 ≤ n ∧ collatzT^[r] n = m ∧
    ∀ t, v m * lam t m ^ sExp ≤ val (n, r + t) := by
  obtain ⟨p, hp, hsrc⟩ := src_surj hm
  obtain ⟨b, hb, h3, hbn⟩ := pairs_decomp hp
  refine ⟨p.1, p.2, hp.1, ?_, ?_⟩
  · rw [iter_src hb hbn, hsrc]
  · intro t
    have hv := v_src hp
    rw [hsrc] at hv
    have hu : wt p ≤ u p.1 := by
      have hn1 := hp.1
      have h3' := hp.2.1
      have e : u p.1 = ((p.1 : ℝ) + 1) ^ (-alphaExp) *
          ∑ r ∈ Finset.range (padicValNat 2 (p.1 + 1) + 1), cConst ^ r := by
        simp only [u, hn1, h3', and_self, not_false_eq_true, ↓reduceIte]
      rw [e, wt]
      apply mul_le_mul_of_nonneg_left _ (Real.rpow_nonneg (by positivity) _)
      exact Finset.single_le_sum (f := fun r => cConst ^ r)
        (fun r _ => pow_nonneg cConst_pos.le r) (Finset.mem_range.mpr (by have := hp.2.2; omega))
    have hl := lam_pos p.2 p.1
    have hl' := lam_pos t m
    unfold val
    simp only
    rw [lam_add p.2 t p.1, iter_src hb hbn, hsrc, Real.mul_rpow hl.le hl'.le, hv]
    have := Real.rpow_nonneg hl.le sExp
    have := Real.rpow_nonneg hl'.le sExp
    have := Real.rpow_nonneg hl.le sExp
    calc wt p * lam p.2 p.1 ^ sExp * lam t m ^ sExp
        ≤ u p.1 * (lam p.2 p.1 ^ sExp * lam t m ^ sExp) := by
          rw [← mul_assoc]
          exact mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right hu (by assumption))
            (by assumption)
      _ = _ := by ring

theorem valSet_bdd (y : ℕ) : BddAbove (valSet y) := by
  refine ⟨13 * (y : ℝ) ^ (1 / 4 : ℝ), ?_⟩
  rintro x ⟨n, t, hn, hy, rfl⟩
  have := val_le_const (t := t) hn
  rwa [hy] at this

theorem valSet_zero : valSet 0 = ∅ := by
  refine Set.eq_empty_of_forall_notMem ?_
  rintro x ⟨n, t, hn, hy, -⟩
  have := iter_pos hn t
  omega

theorem K_zero : K 0 = 0 := by
  rw [K, valSet_zero, Real.sSup_empty]

theorem val_le_K {n t : ℕ} (hn : 1 ≤ n) : val (n, t) ≤ K (collatzT^[t] n) :=
  le_csSup (valSet_bdd _) ⟨n, t, hn, rfl, rfl⟩

theorem v_lam_le_K {m : ℕ} (hm : 1 ≤ m) (t : ℕ) :
    v m * lam t m ^ sExp ≤ K (collatzT^[t] m) := by
  obtain ⟨n, r, hn, hr, h⟩ := competitor hm
  have h1 := val_le_K (n := n) (t := r + t) hn
  rw [iter_add', hr] at h1
  exact (h t).trans h1

theorem v_le_K (y : ℕ) : v y ≤ K y := by
  rcases Nat.eq_zero_or_pos y with h | h
  · subst h
    rw [K_zero]
    simp [v]
  · have := v_lam_le_K h 0
    rw [lam_zero, Real.one_rpow, mul_one] at this
    simpa using this

theorem lam_iter_mul {y p : ℕ} (hp : collatzT^[p] y = y) :
    ∀ k, lam (p * k) y = lam p y ^ k := by
  intro k
  induction k with
  | zero => simp [lam_zero]
  | succ k ih =>
    have hfix : collatzT^[p * k] y = y := by
      rw [Function.iterate_mul]
      exact Function.IsFixedPt.iterate hp k
    rw [mul_add, mul_one, lam_add, hfix, ih, pow_succ]

theorem finite_times {n : ℕ} (hn : 1 ≤ n) (y : ℕ) {ε : ℝ} (hε : 0 < ε) :
    {t : ℕ | collatzT^[t] n = y ∧ ε ≤ val (n, t)}.Finite := by
  by_cases H : ∃ t0, collatzT^[t0] n = y
  · classical
    obtain ⟨t0, ht0, hmin⟩ : ∃ t0, collatzT^[t0] n = y ∧ ∀ t, collatzT^[t] n = y → t0 ≤ t :=
      ⟨Nat.find H, Nat.find_spec H, fun t ht => Nat.find_min' H ht⟩
    have hy1 : 1 ≤ y := ht0 ▸ iter_pos hn t0
    set C : ℝ := u n ^ 4 * lam t0 n with hC
    have hC0 : 0 ≤ C := mul_nonneg (by have := u_nonneg n; positivity) (lam_pos _ _).le
    by_cases hret : ∃ q, 0 < q ∧ collatzT^[q] y = y
    · obtain ⟨q0, hq0, hq0y⟩ := hret
      have hper : Function.IsPeriodicPt collatzT q0 y := hq0y
      set p := Function.minimalPeriod collatzT y with hpdef
      have hp : 0 < p := hper.minimalPeriod_pos hq0
      have hpy : collatzT^[p] y = y := Function.iterate_minimalPeriod
      have hΛ : lam p y < 1 := lam_return hy1 hp hpy
      have hΛ0 : 0 ≤ lam p y := (lam_pos _ _).le
      obtain ⟨K0, hK0⟩ := exists_pow_lt_of_lt_one (show 0 < ε ^ 4 / (C + 1) by positivity) hΛ
      refine (Set.finite_Iic (t0 + p * K0)).subset ?_
      rintro t ⟨hty, hval⟩
      have hle := hmin t hty
      obtain ⟨q, rfl⟩ := Nat.exists_eq_add_of_le hle
      show t0 + q ≤ t0 + p * K0
      by_cases hq : q = 0
      · subst hq; simp
      · have hqy : collatzT^[q] y = y := by
          rw [iter_add', ht0] at hty
          exact hty
        have hdvd : p ∣ q := Function.IsPeriodicPt.minimalPeriod_dvd hqy
        obtain ⟨k, rfl⟩ := hdvd
        have hk : k < K0 := by
          by_contra hk
          push Not at hk
          have h4 := pow_le_pow_left₀ hε.le hval 4
          rw [val_pow4, lam_add, ht0, lam_iter_mul hpy, ← mul_assoc, ← hC] at h4
          have h5 : lam p y ^ k ≤ lam p y ^ K0 := pow_le_pow_of_le_one hΛ0 hΛ.le hk
          have h6 : C * lam p y ^ k < ε ^ 4 := by
            calc C * lam p y ^ k ≤ C * (ε ^ 4 / (C + 1)) :=
                  mul_le_mul_of_nonneg_left (h5.trans hK0.le) hC0
              _ < ε ^ 4 := by
                  rw [mul_div_assoc', div_lt_iff₀ (by positivity)]
                  nlinarith [pow_pos hε 4]
          linarith
        have : p * k ≤ p * K0 := Nat.mul_le_mul_left p hk.le
        omega
    · push Not at hret
      refine (Set.finite_Iic t0).subset ?_
      rintro t ⟨hty, -⟩
      have hle := hmin t hty
      obtain ⟨q, rfl⟩ := Nat.exists_eq_add_of_le hle
      by_cases hq : q = 0
      · subst hq; simp
      · exfalso
        rw [iter_add', ht0] at hty
        exact hret q (by omega) hty
  · push Not at H
    refine Set.Finite.subset Set.finite_empty ?_
    rintro t ⟨hty, -⟩
    exact absurd hty (H t)

theorem finite_level (y : ℕ) {ε : ℝ} (hε : 0 < ε) :
    {p : ℕ × ℕ | 1 ≤ p.1 ∧ collatzT^[p.2] p.1 = y ∧ ε ≤ val p}.Finite := by
  set N := ⌈13 * (y : ℝ) ^ (1 / 4 : ℝ) / ε⌉₊ with hN
  refine Set.Finite.subset (Set.Finite.biUnion (Finset.Icc 1 N).finite_toSet
    (fun n hn => (finite_times (Finset.mem_Icc.mp hn).1 y hε).image (fun t => (n, t)))) ?_
  rintro ⟨n, t⟩ ⟨hn, hy, hval⟩
  simp only at hn hy hval
  have hb := val_le_bound (t := t) hn
  rw [hy] at hb
  have hX0 : (0 : ℝ) < (n : ℝ) + 1 := by positivity
  have hX1 : (1 : ℝ) ≤ (n : ℝ) + 1 := by have : (0 : ℝ) ≤ n := Nat.cast_nonneg _; linarith
  have hX98 : (n : ℝ) + 1 ≤ ((n : ℝ) + 1) ^ (9 / 8 : ℝ) := by
    calc (n : ℝ) + 1 = ((n : ℝ) + 1) ^ (1 : ℝ) := (Real.rpow_one _).symm
      _ ≤ _ := Real.rpow_le_rpow_of_exponent_le hX1 (by norm_num)
  have hp : 0 < ((n : ℝ) + 1) ^ (9 / 8 : ℝ) := Real.rpow_pos_of_pos hX0 _
  have h1 := hval.trans hb
  rw [Real.rpow_neg hX0.le] at h1
  have h2 : ε * ((n : ℝ) + 1) ^ (9 / 8 : ℝ) ≤ 13 * (y : ℝ) ^ (1 / 4 : ℝ) := by
    calc ε * ((n : ℝ) + 1) ^ (9 / 8 : ℝ)
        ≤ (13 * (y : ℝ) ^ (1 / 4 : ℝ) * (((n : ℝ) + 1) ^ (9 / 8 : ℝ))⁻¹) *
          ((n : ℝ) + 1) ^ (9 / 8 : ℝ) := by gcongr
      _ = _ := by field_simp
  have h3 : (n : ℝ) + 1 ≤ 13 * (y : ℝ) ^ (1 / 4 : ℝ) / ε := by
    rw [le_div_iff₀ hε]
    nlinarith
  have h4 : (n : ℝ) + 1 ≤ N := h3.trans (Nat.le_ceil _)
  have h5 : n + 1 ≤ N := by exact_mod_cast h4
  simp only [Set.mem_iUnion, Set.mem_image]
  exact ⟨n, Finset.mem_Icc.mpr ⟨hn, by omega⟩, t, ⟨hy, hval⟩, rfl⟩

theorem exists_maximizer {y : ℕ} (hy : 1 ≤ y) : ∃ p : ℕ × ℕ, IsMaximizer y p := by
  have hv := v_pos hy
  obtain ⟨n, r, hn, hr, hc⟩ := competitor hy
  have hcomp : (n, r) ∈ {p : ℕ × ℕ | 1 ≤ p.1 ∧ collatzT^[p.2] p.1 = y ∧ v y ≤ val p} := by
    refine ⟨hn, hr, ?_⟩
    have := hc 0
    rwa [lam_zero, Real.one_rpow, mul_one, add_zero] at this
  obtain ⟨p, hp, hmax⟩ := Set.exists_max_image _ val (finite_level y hv) ⟨_, hcomp⟩
  have hK : K y = val p := by
    refine IsGreatest.csSup_eq ⟨⟨p.1, p.2, hp.1, hp.2.1, rfl⟩, ?_⟩
    rintro x ⟨n', t', hn', hy', rfl⟩
    by_cases h : v y ≤ val (n', t')
    · exact hmax (n', t') ⟨hn', hy', h⟩
    · push Not at h
      exact h.le.trans hp.2.2
  exact ⟨p, hp.1, hp.2.1, hK.symm⟩

theorem maximizers_finite (y : ℕ) : {p : ℕ × ℕ | IsMaximizer y p}.Finite := by
  rcases Nat.eq_zero_or_pos y with h | h
  · subst h
    refine Set.Finite.subset Set.finite_empty ?_
    rintro p ⟨hn, hy, -⟩
    have := iter_pos hn p.2
    omega
  · refine (finite_level y (v_pos h)).subset ?_
    rintro p ⟨hn, hy, hv⟩
    exact ⟨hn, hy, hv ▸ v_le_K y⟩

/-! ### Ownership -/

theorem owner_exists {y : ℕ} (hy : 1 ≤ y) :
    ∃ n t : ℕ, IsOwned n t ∧ collatzT^[t] n = y := by
  obtain ⟨p0, hp0⟩ := exists_maximizer hy
  obtain ⟨p, hp, hmin⟩ := Set.exists_min_image _ (fun q : ℕ × ℕ => toLex q)
    (maximizers_finite y) ⟨p0, hp0⟩
  refine ⟨p.1, p.2, ?_, hp.2.1⟩
  have hp' : IsMaximizer (collatzT^[p.2] p.1) (p.1, p.2) := by rw [hp.2.1]; exact hp
  refine ⟨hp', fun q hq => ?_⟩
  rw [hp.2.1] at hq
  exact Prod.Lex.le_iff.mp (hmin q hq)

theorem owner_unique {n t n' t' : ℕ} (h : IsOwned n t) (h' : IsOwned n' t')
    (hy : collatzT^[t] n = collatzT^[t'] n') : n = n' ∧ t = t' := by
  have h1 := h.2 (n', t') (by rw [hy]; exact h'.1)
  have h2 := h'.2 (n, t) (by rw [← hy]; exact h.1)
  simp only at h1 h2
  omega

theorem owned_succ {n t : ℕ} (h : IsOwned n (t + 1)) : IsOwned n t := by
  obtain ⟨⟨hn, hy, hv⟩, hmin⟩ := h
  rw [Function.iterate_succ_apply'] at hy hv hmin
  simp only at hn hy hv hmin
  have hy1 : 1 ≤ collatzT^[t] n := iter_pos hn t
  obtain ⟨n0, t0, ⟨⟨hn0, hy0, hv0⟩, hmin0⟩, hyo⟩ := owner_exists hy1
  simp only at hn0 hy0 hv0 hmin0
  have hr : 0 < lam 1 (collatzT^[t] n) ^ sExp := Real.rpow_pos_of_pos (lam_pos _ _) _
  have hs0 : val (n0, t0 + 1) = K (collatzT^[t] n) * lam 1 (collatzT^[t] n) ^ sExp := by
    rw [val_succ, hv0, hyo]
  have hs : val (n, t + 1) = val (n, t) * lam 1 (collatzT^[t] n) ^ sExp := val_succ n t
  have hle : val (n0, t0 + 1) ≤ val (n, t + 1) := by
    have := val_le_K (n := n0) (t := t0 + 1) hn0
    rw [Function.iterate_succ_apply', hyo] at this
    exact this.trans hv.symm.le
  have hvt : val (n, t) = K (collatzT^[t] n) := by
    rw [hs0, hs] at hle
    have h1 : K (collatzT^[t] n) ≤ val (n, t) := le_of_mul_le_mul_right hle hr
    exact le_antisymm (val_le_K hn) h1
  have hmaxt : IsMaximizer (collatzT^[t] n) (n, t) := ⟨hn, rfl, hvt⟩
  have hlex := hmin0 (n, t) (by rw [hyo]; exact hmaxt)
  simp only at hlex
  have hmax1 : IsMaximizer (collatzT (collatzT^[t] n)) (n0, t0 + 1) := by
    refine ⟨hn0, ?_, ?_⟩
    · show collatzT^[t0 + 1] n0 = _
      rw [Function.iterate_succ_apply', hyo]
    · show val (n0, t0 + 1) = _
      rw [hs0, ← hvt, ← hs, hv]
  have h2 := hmin (n0, t0 + 1) hmax1
  simp only at h2
  have e : n0 = n ∧ t0 = t := by omega
  obtain ⟨rfl, rfl⟩ := e
  exact ⟨hmaxt, fun q hq => hmin0 q (by rw [hyo]; exact hq)⟩

theorem owned_down {n t : ℕ} (d : ℕ) (h : IsOwned n (t + d)) : IsOwned n t := by
  induction d with
  | zero => exact h
  | succ d ih => exact ih (owned_succ h)

theorem owned_iff (n t : ℕ) : IsOwned n t ↔ (t : ℕ∞) < sigmaStar n := by
  constructor
  · intro h
    have : ((t + 1 : ℕ) : ℕ∞) ≤ sigmaStar n := by
      refine le_iInf₂ fun t' ht' => ?_
      have : t < t' := by
        by_contra hc
        push Not at hc
        obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le hc
        exact ht' (owned_down d h)
      exact_mod_cast this
    exact lt_of_lt_of_le (by exact_mod_cast Nat.lt_succ_self t) this
  · intro h
    by_contra hno
    exact absurd h (not_lt.mpr (iInf₂_le t hno))

theorem v_pow4 {m : ℕ} (hm : 1 ≤ m) :
    v m ^ 4 = (2 : ℝ) ^ (4 * padicValNat 3 (m + 1)) / ((m : ℝ) + 1) ^ 5 := by
  have h : (((m : ℝ) + 1) ^ alphaExp) ^ 4 = ((m : ℝ) + 1) ^ 5 := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by positivity), alphaExp]
    norm_num
  simp only [v, hm, ↓reduceIte]
  rw [div_pow, ← pow_mul, h, mul_comm]

theorem v_pow4_mul {y : ℕ} (hy : 1 ≤ y) : 1 ≤ v y ^ 4 * ((y : ℝ) + 1) ^ 5 := by
  rw [v_pow4 hy, div_mul_cancel₀ _ (by positivity)]
  exact one_le_pow₀ (by norm_num)

theorem owned_val_pos {n t : ℕ} (h : IsOwned n t) : 0 < val (n, t) := by
  obtain ⟨⟨hn, hy, hv⟩, -⟩ := h
  have := v_pos (y := collatzT^[t] n) (iter_pos hn t)
  have h2 := v_le_K (collatzT^[t] n)
  have hv' : val (n, t) = K (collatzT^[t] n) := hv
  linarith

theorem not_owned_repeat {n s t : ℕ} (hn : 1 ≤ n) (hst : s < t)
    (h : collatzT^[s] n = collatzT^[t] n) : ¬ IsOwned n t := by
  intro ho
  have hpos := owned_val_pos ho
  obtain ⟨q, rfl⟩ : ∃ q, t = s + (q + 1) := ⟨t - s - 1, by omega⟩
  have hq : collatzT^[q + 1] (collatzT^[s] n) = collatzT^[s] n :=
    (iter_add' s (q + 1) n).symm.trans h.symm
  have hlam : lam (s + (q + 1)) n < lam s n := by
    rw [lam_add]
    have := lam_return (iter_pos hn s) (Nat.succ_pos q) hq
    have h0 := lam_pos s n
    nlinarith
  have hu : 0 < u n := by
    by_contra hu
    have hu0 : u n = 0 := le_antisymm (not_lt.mp hu) (u_nonneg n)
    have : val (n, s + (q + 1)) = 0 := by unfold val; simp [hu0]
    linarith
  have h4 : val (n, s + (q + 1)) ^ 4 < val (n, s) ^ 4 := by
    rw [val_pow4, val_pow4]
    exact mul_lt_mul_of_pos_left hlam (by positivity)
  have h5 : val (n, s + (q + 1)) < val (n, s) :=
    lt_of_pow_lt_pow_left₀ 4 (val_nonneg _) h4
  have h6 := val_le_K (n := n) (t := s) hn
  rw [h] at h6
  have h7 : val (n, s + (q + 1)) = K (collatzT^[s + (q + 1)] n) := ho.1.2.2
  linarith

theorem not_owned_desc {n t : ℕ} (hn : 1 ≤ n)
    (hthr : ((collatzT^[t] n : ℕ) : ℝ) + 1 <
      ((n : ℝ) + 1) ^ (11 / 12 : ℝ) / ((2 : ℝ) ^ (1 / 6 : ℝ) * (13 : ℝ) ^ (2 / 3 : ℝ))) :
    ¬ IsOwned n t := by
  intro ho
  have hy := iter_pos hn t
  have h1 := val_pow4_lt_one hn hthr
  have h2 := v_pow4_mul hy
  have h3 : val (n, t) = K (collatzT^[t] n) := ho.1.2.2
  have h4 : v (collatzT^[t] n) ≤ val (n, t) := h3 ▸ v_le_K _
  have h5 := pow_le_pow_left₀ (v_pos hy).le h4 4
  have h6 : (0 : ℝ) < (((collatzT^[t] n : ℕ) : ℝ) + 1) ^ 5 := by positivity
  nlinarith

theorem sigmaStar_le {n : ℕ} (hn : 1 ≤ n) :
    sigmaStar n ≤ min (descTime n) (repeatTime n) := by
  refine le_min ?_ ?_
  · refine le_iInf₂ fun t ht => ?_
    exact iInf₂_le t (not_owned_desc hn ht)
  · refine le_iInf₂ fun t ht => ?_
    obtain ⟨s, hs, h⟩ := ht
    exact iInf₂_le t (not_owned_repeat hn hs h)

/-! ### The extended identity -/

theorem val_sq (n t : ℕ) : val (n, t) ^ 2 = u n ^ 2 * lam t n ^ (1 / 2 : ℝ) := by
  unfold val
  simp only
  rw [mul_pow, ← Real.rpow_natCast (lam t n ^ sExp) 2, ← Real.rpow_mul (lam_pos _ _).le]
  rw [sExp]; norm_num

open scoped Classical in
theorem endpoint_sum (y : ℕ) :
    ENNReal.ofReal (K y ^ 2) = ∑' p : ℕ × ℕ,
      if IsOwned p.1 p.2 ∧ collatzT^[p.2] p.1 = y then ENNReal.ofReal (val p ^ 2) else 0 := by
  rcases Nat.eq_zero_or_pos y with h | h
  · subst h
    rw [K_zero]
    simp only [ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true, zero_pow, ENNReal.ofReal_zero]
    symm
    refine ENNReal.tsum_eq_zero.mpr fun p => ?_
    have : ¬ (IsOwned p.1 p.2 ∧ collatzT^[p.2] p.1 = 0) := by
      rintro ⟨ho, h0⟩
      have := iter_pos (n := p.1) ho.1.1 p.2
      omega
    simp [this]
  · obtain ⟨n0, t0, ho, hy⟩ := owner_exists h
    rw [tsum_eq_single (n0, t0)]
    · have : IsOwned (n0, t0).1 (n0, t0).2 ∧ collatzT^[(n0, t0).2] (n0, t0).1 = y := ⟨ho, hy⟩
      simp only [this, and_self, ↓reduceIte]
      have h3 : val (n0, t0) = K y := hy ▸ ho.1.2.2
      rw [h3]
    · rintro ⟨n, t⟩ hne
      have : ¬ (IsOwned (n, t).1 (n, t).2 ∧ collatzT^[(n, t).2] (n, t).1 = y) := by
        rintro ⟨ho', hy'⟩
        obtain ⟨e1, e2⟩ := owner_unique ho ho' (by rw [hy]; exact hy'.symm)
        exact hne (by rw [e1, e2])
      simp only [this, ↓reduceIte]

open scoped Classical in
theorem sum_identity :
    ∑' y : ℕ, ENNReal.ofReal (K y ^ 2) =
      ∑' n : ℕ, ENNReal.ofReal (u n ^ 2) *
        ∑' t : ℕ, (if (t : ℕ∞) < sigmaStar n then
          ENNReal.ofReal (lam t n ^ (1 / 2 : ℝ)) else 0) := by
  simp_rw [endpoint_sum]
  rw [ENNReal.tsum_comm]
  have h1 : ∀ p : ℕ × ℕ, (∑' y : ℕ,
      if IsOwned p.1 p.2 ∧ collatzT^[p.2] p.1 = y then ENNReal.ofReal (val p ^ 2) else 0) =
      if IsOwned p.1 p.2 then ENNReal.ofReal (val p ^ 2) else 0 := by
    intro p
    rw [tsum_eq_single (collatzT^[p.2] p.1)]
    · by_cases ho : IsOwned p.1 p.2 <;> simp [ho]
    · intro y hy
      have : ¬ (IsOwned p.1 p.2 ∧ collatzT^[p.2] p.1 = y) := fun h => hy h.2.symm
      simp only [this, ↓reduceIte]
  simp_rw [h1]
  refine (ENNReal.tsum_prod (f := fun n t =>
    if IsOwned n t then ENNReal.ofReal (val (n, t) ^ 2) else 0)).trans ?_
  refine tsum_congr fun n => ?_
  rw [← ENNReal.tsum_mul_left]
  refine tsum_congr fun t => ?_
  by_cases ho : IsOwned n t
  · simp only [ho, (owned_iff n t).mp ho, ↓reduceIte]
    rw [← ENNReal.ofReal_mul (sq_nonneg _), val_sq]
  · have h2 : ¬ ((t : ℕ∞) < sigmaStar n) := fun h => ho ((owned_iff n t).mpr h)
    simp only [ho, h2, ↓reduceIte, mul_zero]

/-! ### The descent sum -/

theorem u_sq_le {n : ℕ} (hn : 1 ≤ n) :
    u n ^ 2 ≤ 169 * ((n : ℝ) + 1) ^ (-(9 / 4 : ℝ)) := by
  have hu := u_lt hn
  have hX : (0 : ℝ) < (n : ℝ) + 1 := by positivity
  have h := pow_le_pow_left₀ (u_nonneg n) hu.le 2
  have e : (((n : ℝ) + 1) ^ (-(9 / 8 : ℝ))) ^ 2 = ((n : ℝ) + 1) ^ (-(9 / 4 : ℝ)) := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul hX.le]; norm_num
  rw [mul_pow, e] at h
  norm_num at h
  exact h

theorem sum_le_desc : ∑' y : ℕ, ENNReal.ofReal (K y ^ 2) ≤ descSum := by
  classical
  rw [sum_identity]
  unfold descSum
  refine ENNReal.tsum_le_tsum fun n => ?_
  by_cases hn : 1 ≤ n
  · simp only [hn, ↓reduceIte]
    refine mul_le_mul' (ENNReal.ofReal_le_ofReal (u_sq_le hn)) ?_
    refine ENNReal.tsum_le_tsum fun t => ?_
    by_cases h1 : (t : ℕ∞) < sigmaStar n
    · have h2 : (t : ℕ∞) < min (descTime n) (repeatTime n) :=
        lt_of_lt_of_le h1 (sigmaStar_le hn)
      simp only [h1, h2, ↓reduceIte]
      exact ENNReal.ofReal_le_ofReal
        (Real.rpow_le_rpow (lam_pos _ _).le (lam_le_div hn t) (by norm_num))
    · simp only [h1, ↓reduceIte, zero_le]
  · have hu0 : u n = 0 := by
      have : n = 0 := by omega
      subst this
      simp [u]
    simp [hu0]

theorem minTime_ne_top (hd : descSum ≠ ⊤) {n : ℕ} (hn : 1 ≤ n) :
    min (descTime n) (repeatTime n) ≠ ⊤ := by
  classical
  intro hmin
  have hle := ENNReal.le_tsum (f := fun n : ℕ => if 1 ≤ n then
    ENNReal.ofReal (169 * ((n : ℝ) + 1) ^ (-(9 / 4 : ℝ))) *
      ∑' t : ℕ, if (t : ℕ∞) < min (descTime n) (repeatTime n) then
        ENNReal.ofReal ((((collatzT^[t] n : ℕ) : ℝ) / n) ^ (1 / 2 : ℝ)) else 0
    else 0) n
  have hne : (∑' n : ℕ, if 1 ≤ n then
    ENNReal.ofReal (169 * ((n : ℝ) + 1) ^ (-(9 / 4 : ℝ))) *
      ∑' t : ℕ, if (t : ℕ∞) < min (descTime n) (repeatTime n) then
        ENNReal.ofReal ((((collatzT^[t] n : ℕ) : ℝ) / n) ^ (1 / 2 : ℝ)) else 0
    else 0) ≠ ⊤ := hd
  have hlt := lt_of_le_of_lt hle (lt_top_iff_ne_top.mpr hne)
  simp only [hn, ↓reduceIte, hmin, ENat.natCast_lt_top] at hlt
  have hn' : (0 : ℝ) < n := by exact_mod_cast hn
  have hcpos : 0 < ENNReal.ofReal (((1 : ℝ) / n) ^ (1 / 2 : ℝ)) :=
    ENNReal.ofReal_pos.mpr (Real.rpow_pos_of_pos (by positivity) _)
  have h1 : ∑' _t : ℕ, ENNReal.ofReal (((1 : ℝ) / n) ^ (1 / 2 : ℝ)) = ⊤ :=
    ENNReal.tsum_const_eq_top_of_ne_zero hcpos.ne'
  have hinner : ∑' t : ℕ, ENNReal.ofReal ((((collatzT^[t] n : ℕ) : ℝ) / n) ^ (1 / 2 : ℝ)) = ⊤ := by
    refine top_unique (h1 ▸ ENNReal.tsum_le_tsum fun t => ENNReal.ofReal_le_ofReal ?_)
    have hy : (1 : ℝ) ≤ ((collatzT^[t] n : ℕ) : ℝ) := by exact_mod_cast iter_pos hn t
    exact Real.rpow_le_rpow (by positivity) (div_le_div_of_nonneg_right hy hn'.le) (by norm_num)
  rw [hinner, ENNReal.mul_top (ENNReal.ofReal_pos.mpr (by positivity)).ne'] at hlt
  exact lt_irrefl _ hlt

theorem exists_repeat {n : ℕ} (h : repeatTime n ≠ ⊤) :
    ∃ s t : ℕ, s < t ∧ collatzT^[s] n = collatzT^[t] n := by
  by_contra hcon
  apply h
  simp only [repeatTime, iInf_eq_top]
  intro t ht
  exact absurd (by obtain ⟨s, hs, hst⟩ := ht; exact ⟨s, t, hs, hst⟩) hcon

theorem exists_desc {n : ℕ} (h : descTime n ≠ ⊤) :
    ∃ t : ℕ, ((collatzT^[t] n : ℕ) : ℝ) + 1 <
      ((n : ℝ) + 1) ^ (11 / 12 : ℝ) / ((2 : ℝ) ^ (1 / 6 : ℝ) * (13 : ℝ) ^ (2 / 3 : ℝ)) := by
  by_contra hcon
  apply h
  simp only [descTime, iInf_eq_top]
  intro t ht
  exact absurd ⟨t, ht⟩ hcon

theorem desc_lt {n : ℕ} {y : ℕ}
    (h : (y : ℝ) + 1 <
      ((n : ℝ) + 1) ^ (11 / 12 : ℝ) / ((2 : ℝ) ^ (1 / 6 : ℝ) * (13 : ℝ) ^ (2 / 3 : ℝ))) :
    y < n := by
  have hX : (1 : ℝ) ≤ (n : ℝ) + 1 := by have : (0 : ℝ) ≤ n := Nat.cast_nonneg _; linarith
  have hd : (1 : ℝ) ≤ (2 : ℝ) ^ (1 / 6 : ℝ) * (13 : ℝ) ^ (2 / 3 : ℝ) :=
    one_le_mul_of_one_le_of_one_le (Real.one_le_rpow (by norm_num) (by norm_num))
      (Real.one_le_rpow (by norm_num) (by norm_num))
  have h1 : ((n : ℝ) + 1) ^ (11 / 12 : ℝ) ≤ (n : ℝ) + 1 := by
    calc ((n : ℝ) + 1) ^ (11 / 12 : ℝ) ≤ ((n : ℝ) + 1) ^ (1 : ℝ) :=
          Real.rpow_le_rpow_of_exponent_le hX (by norm_num)
      _ = _ := Real.rpow_one _
  have h2 : ((n : ℝ) + 1) ^ (11 / 12 : ℝ) / ((2 : ℝ) ^ (1 / 6 : ℝ) * (13 : ℝ) ^ (2 / 3 : ℝ)) ≤
      ((n : ℝ) + 1) ^ (11 / 12 : ℝ) :=
    div_le_self (Real.rpow_nonneg (by positivity) _) hd
  have : (y : ℝ) < n := by linarith
  exact_mod_cast this

theorem eventually_periodic (hd : descSum ≠ ⊤) (n : ℕ) :
    ∃ a p : ℕ, 0 < p ∧ collatzT^[a + p] n = collatzT^[a] n := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    rcases Nat.eq_zero_or_pos n with h0 | hn
    · subst h0
      refine ⟨0, 1, Nat.one_pos, ?_⟩
      simp [collatzT]
    · have hm := minTime_ne_top hd hn
      by_cases hρ : repeatTime n = ⊤
      · have hδ : descTime n ≠ ⊤ := by
          intro hδ
          exact hm (by rw [hδ, hρ]; simp)
        obtain ⟨t, ht⟩ := exists_desc hδ
        have hlt := desc_lt ht
        obtain ⟨a, p, hp, hap⟩ := ih _ hlt
        refine ⟨a + t, p, hp, ?_⟩
        have e1 : collatzT^[a + t + p] n = collatzT^[a + p] (collatzT^[t] n) := by
          rw [show a + t + p = (a + p) + t by omega, Function.iterate_add_apply]
        have e2 : collatzT^[a + t] n = collatzT^[a] (collatzT^[t] n) :=
          Function.iterate_add_apply _ _ _ _
        rw [e1, e2]
        exact hap
      · obtain ⟨s, t, hst, h⟩ := exists_repeat hρ
        refine ⟨s, t - s, by omega, ?_⟩
        rw [show s + (t - s) = t by omega, h]

/-! ### The coefficient bound and the claim -/

theorem lam_sExp_pow4 (t m : ℕ) : (lam t m ^ sExp) ^ 4 = lam t m := by
  rw [← Real.rpow_natCast, ← Real.rpow_mul (lam_pos _ _).le, sExp]
  norm_num

theorem lam_bound (hS : ∑' y : ℕ, ENNReal.ofReal (K y ^ 2) ≠ ⊤) {m : ℕ} (hm : 1 ≤ m) (t : ℕ) :
    lam t m ≤ (∑' y : ℕ, ENNReal.ofReal (K y ^ 2)).toReal ^ 2 * ((m : ℝ) + 1) ^ 5 /
      2 ^ (4 * padicValNat 3 (m + 1)) := by
  set S := (∑' y : ℕ, ENNReal.ofReal (K y ^ 2)).toReal with hSdef
  have hK : K (collatzT^[t] m) ^ 2 ≤ S :=
    (ENNReal.ofReal_le_iff_le_toReal hS).mp (ENNReal.le_tsum (f := fun y : ℕ =>
      ENNReal.ofReal (K y ^ 2)) (collatzT^[t] m))
  have h1 := v_lam_le_K hm t
  have hv0 := (v_pos hm).le
  have hw0 := Real.rpow_nonneg (lam_pos t m).le sExp
  have h2 : (v m * lam t m ^ sExp) ^ 2 ≤ S :=
    (pow_le_pow_left₀ (mul_nonneg hv0 hw0) h1 2).trans hK
  have h3 : (v m * lam t m ^ sExp) ^ 4 ≤ S ^ 2 := by
    have := pow_le_pow_left₀ (sq_nonneg _) h2 2
    rw [← pow_mul] at this
    exact this
  rw [mul_pow, lam_sExp_pow4, v_pow4 hm] at h3
  have hpos : (0 : ℝ) < (2 : ℝ) ^ (4 * padicValNat 3 (m + 1)) := by positivity
  have hm5 : (0 : ℝ) < ((m : ℝ) + 1) ^ 5 := by positivity
  rw [le_div_iff₀ hpos]
  rw [div_mul_eq_mul_div, div_le_iff₀ hm5] at h3
  nlinarith

theorem claim : statement := by
  refine ⟨valSet_bdd, v_le_K, fun y hy => exists_maximizer hy, maximizers_finite,
    owned_iff, ?_, sum_identity, fun n hn => sigmaStar_le hn, ?_, ?_⟩
  · intro n t t' ht ht' h
    exact (owner_unique ((owned_iff n t).mpr ht) ((owned_iff n t').mpr ht') h).2
  · intro hd
    exact ⟨ne_top_of_le_ne_top hd sum_le_desc, eventually_periodic hd⟩
  · intro hS m t hm
    exact lam_bound hS hm t

end Collatz.L8945
