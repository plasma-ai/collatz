/-
Collatz/ModelsComputation/L5250_FiniteSourceStages/Proof.lean -- proof of
claim L5250.

Wiki claim: wiki/theory/models_computation/source_elimination/L5250_finite_source_stages
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Cochain algebra: `delta_y` is `dirac y`, `L delta_y = delta_(Q y)` for
  `y` in `X ∪ {o}` (`pushL_dirac`), and a merger `MergerC x p h c` records
  `delta_x - delta_p = (I - L) h` with `||h||_1 <= c`; mergers add along a
  chain (`MergerC.add`, `mergerC_sum`).
* The rules: the A/B merger (`merger_ab`, from the exact mergers
  `merge_seven` and `merge_three` of L5150), a chain of them to the end of
  `R_*`'s reassignments (`merger_chain`), one return (`merger_ret`) and a
  composite of returns (`merger_returns`, with the rank growth
  `rank (R_* y) <= rank y ^ 2` giving the cost `73 * 2^m * (1 + log rho)`),
  the incoming D fold (`fold_spec`, from `pred_bwd` of L5151, with the
  contraction `9 rho(p) <= 8 rho(x)` from `v3(N) >= 2`), and the two-burst
  merger (`two_burst_Q1`, `two_burst_Q2`, `two_burst_rank`). Every rule
  contracts the rank by `8/9` or absorbs, preserves `Q`-termination
  (`term_ab`, `term_rstar_iter`, `terminates_succ`), and
  has cost at most `73 * 2^K * (1 + log rho)` (`step_spec`).
* Normalization: the rank contracts at every step, so the set of stopping
  times is nonempty (`norm_exists`), the stop count is at most
  `12 (1 + log rho)` (`steps_le_log`) and the total cost at most
  `876 * 2^K * (1 + log rho)^2` (`norm_spec`, `norm_spec'`).
* Stages: the weighted sums of the stage cochains are summable and satisfy
  `b - N_K b = (I - L) h` by Fubini against the log-square moment
  (`lift_spec`, `stage_lift`); the log-square moment does not increase
  (`stage_moment`); `b_J` is the pushforward of `a` along the composite
  `Phi J` (`pushMap_comp`, `bSeq_nonneg_summable`), whence finite stages.
* The moment: `(1 + j log 2 + log v)` is at most `(1 + j)(1 + log v)`,
  the `j`-series sums to `11` by a closed-form telescoping and the
  `v`-series (`v = 1` or `v >= 5`) to at most `6` by `(1 + log v)^2 <= 5
  sqrt v` and a square-root telescoping (`moment_holds`).
* The limit: ranks decrease along the labels, so every label stabilizes
  (`Phi_stabilizes`, `Phiinf`); `b_J - b_infinity` is bounded by twice the
  moving source mass, which tends to `0` by dominated convergence
  (`diff_le`, `moving_tendsto`, `limit_tendsto`). A stable label that
  `Q`-terminates would be moved by a return certificate at a large stage
  (`Phiinf_eq_origin`), and every move preserves termination, so the mass
  of the limit is the `a`-mass of the nonterminating states (`limit_mass`).
* The shortcut orbit of an odd `n` visits `T^k n = 3^j v - 1` and then
  `oddPart` of it (`orbit_to_next`), the next `Q`-address
  (`reaches_of_Q`, `Q_of_reaches`), so termination of every state is the
  Collatz conjecture (`collatz_bridge`); the mass of the limit vanishes
  exactly then (`residualLimit_holds`). `claim` composes the three parts.
-/
import Collatz.ModelsComputation.L5250_FiniteSourceStages.Statement
import Collatz.ModelsComputation.L5151_CoreReturnClock.Proof
import Mathlib

namespace Collatz.L5250

open Collatz.L5150 Collatz.L5151
open scoped ENNReal

/-! ## Termination of `Q` -/

theorem terminates_origin : Terminates (1, 1) := ⟨0, rfl⟩

theorem terminates_succ (y : ℕ × ℕ) : Terminates y ↔ Terminates (burstSucc y) := by
  by_cases hy : y = (1, 1)
  · subst hy
    rw [burstSucc_origin]
  · constructor
    · rintro ⟨n, hn⟩
      cases n with
      | zero => exact absurd hn hy
      | succ n => exact ⟨n, by rwa [Function.iterate_succ_apply] at hn⟩
    · rintro ⟨n, hn⟩
      exact ⟨n + 1, by rw [Function.iterate_succ_apply]; exact hn⟩

/-! ## The cochain algebra -/

theorem dirac_summable (y : ℕ × ℕ) : Summable (dirac y) := by
  apply summable_of_hasFiniteSupport
  show (Function.support (dirac y)).Finite
  apply Set.Subsingleton.finite
  intro a ha b hb
  have ha' : a.1 = y := by
    by_contra h; exact ha (by simp [dirac, h])
  have hb' : b.1 = y := by
    by_contra h; exact hb (by simp [dirac, h])
  exact Subtype.ext (ha'.trans hb'.symm)

theorem dirac_origin (z : State) : dirac (1, 1) z = 0 := by
  have := z.2.2.2.2
  simp [dirac, this]

theorem l1norm_dirac_le (y : ℕ × ℕ) : l1norm (dirac y) ≤ 1 := by
  by_cases h : ∃ s : State, s.1 = y
  · obtain ⟨s, hs⟩ := h
    have : ∀ z : State, |dirac y z| = if z = s then 1 else 0 := by
      intro z
      by_cases hz : z = s
      · subst hz; simp [dirac, hs]
      · have : z.1 ≠ y := fun h' => hz (Subtype.ext (h'.trans hs.symm))
        simp [dirac, this, hz]
    unfold l1norm
    simp_rw [this]
    rw [tsum_ite_eq]
  · have : ∀ z : State, |dirac y z| = 0 := by
      intro z
      have : z.1 ≠ y := fun h' => h ⟨z, h'⟩
      simp [dirac, this]
    unfold l1norm
    simp [this]

theorem pushL_dirac {y : ℕ × ℕ} (hy : Val y) : pushL (dirac y) = dirac (burstSucc y) := by
  funext z
  by_cases ho : y = (1, 1)
  · subst ho
    rw [burstSucc_origin, dirac_origin]
    unfold pushL
    have : ∀ x : State, (if burstSucc x.1 = z.1 then dirac (1, 1) x else 0) = 0 := by
      intro x; rw [dirac_origin]; simp
    simp [this]
  · let s : State := ⟨y, hy.1, hy.2.1, hy.2.2, ho⟩
    unfold pushL
    rw [tsum_eq_single s]
    · simp only [s, dirac, ite_true]
      exact if_congr eq_comm rfl rfl
    · intro b hb
      have : b.1 ≠ y := fun h => hb (Subtype.ext h)
      simp [dirac, this]

theorem l1norm_add_le {f g : State → ℝ} (hf : Summable f) (hg : Summable g) :
    l1norm (f + g) ≤ l1norm f + l1norm g := by
  unfold l1norm
  rw [← Summable.tsum_add hf.abs hg.abs]
  exact Summable.tsum_le_tsum (fun x => abs_add_le _ _) (hf.add hg).abs (hf.abs.add hg.abs)

theorem l1norm_neg (f : State → ℝ) : l1norm (-f) = l1norm f := by
  unfold l1norm
  simp

/-- `h` merges `x` into `p`: `delta_x - delta_p = (I - L) h`, with an
`ell1` cost bound `c`. -/
def MergerC (x p : ℕ × ℕ) (h : State → ℝ) (c : ℝ) : Prop :=
  Summable h ∧ l1norm h ≤ c ∧ ∀ z, dirac x z - dirac p z = h z - pushL h z

theorem MergerC.add {x p r : ℕ × ℕ} {h h' : State → ℝ} {c c' : ℝ} (m1 : MergerC x p h c)
    (m2 : MergerC p r h' c') : MergerC x r (h + h') (c + c') := by
  obtain ⟨s1, n1, e1⟩ := m1
  obtain ⟨s2, n2, e2⟩ := m2
  refine ⟨s1.add s2, (l1norm_add_le s1 s2).trans (add_le_add n1 n2), fun z => ?_⟩
  have := congrFun (pushL_add s1 s2) z
  simp only [Pi.add_apply] at this ⊢
  rw [this]
  linarith [e1 z, e2 z]

theorem MergerC.mono {x p : ℕ × ℕ} {h : State → ℝ} {c c' : ℝ} (m : MergerC x p h c)
    (hc : c ≤ c') : MergerC x p h c' :=
  ⟨m.1, m.2.1.trans hc, m.2.2⟩

theorem mergerC_refl {x : ℕ × ℕ} : MergerC x x 0 0 := by
  refine ⟨summable_zero, by simp [l1norm], fun z => ?_⟩
  have : pushL (0 : State → ℝ) z = 0 := by simp [pushL]
  simp [this]

/-- A finite sum of mergers along a chain. -/
theorem mergerC_sum {a : ℕ → ℕ × ℕ} {h : ℕ → State → ℝ} {c : ℕ → ℝ}
    (hm : ∀ i, MergerC (a i) (a (i + 1)) (h i) (c i)) (n : ℕ) :
    MergerC (a 0) (a n) (∑ i ∈ Finset.range n, h i) (∑ i ∈ Finset.range n, c i) := by
  induction n with
  | zero => simpa using mergerC_refl
  | succ n ih =>
    rw [Finset.sum_range_succ, Finset.sum_range_succ]
    exact ih.add (hm n)

/-! ## The rank -/

/-- `1 + log rho`. -/
noncomputable def lg (y : ℕ × ℕ) : ℝ :=
  1 + Real.log (rank y)

theorem rank_ge_two {y : ℕ × ℕ} (hy : Val y) : 2 ≤ rank y := by
  have h1 : 2 ^ 1 ≤ 2 ^ y.1 := Nat.pow_le_pow_right (by norm_num) hy.1
  have h2 := hy.2.1
  unfold rank
  nlinarith

theorem rank_ge_four {y : ℕ × ℕ} (hy : Val y) (hne : y ≠ (1, 1)) : 4 ≤ rank y := by
  obtain ⟨j, v⟩ := y
  obtain ⟨h1, h2, h3⟩ := hy
  simp only at h1 h2 h3
  unfold rank
  simp only
  by_cases hj : j = 1
  · subst hj
    have : 2 ≤ v := by
      by_contra h
      exact hne (by rw [show v = 1 by omega])
    simp only [pow_one]; omega
  · have : 2 ^ 2 ≤ 2 ^ j := Nat.pow_le_pow_right (by norm_num) (by omega)
    nlinarith

theorem rank_origin : rank (1, 1) = 2 := by simp [rank]

theorem lg_ge_one {y : ℕ × ℕ} (hy : Val y) : 1 ≤ lg y := by
  have h := rank_ge_two hy
  have : (0 : ℝ) ≤ Real.log (rank y) := Real.log_nonneg (by exact_mod_cast (by omega : 1 ≤ rank y))
  unfold lg; linarith

theorem lg_mono {a b : ℕ × ℕ} (ha : Val a) (h : rank a ≤ rank b) : lg a ≤ lg b := by
  have h2 := rank_ge_two ha
  unfold lg
  have := Real.log_le_log (by exact_mod_cast (by omega : 0 < rank a)) (by exact_mod_cast h : (rank a : ℝ) ≤ rank b)
  linarith

theorem lg_sq {a b : ℕ × ℕ} (ha : Val a) (hb : Val b) (h : rank a ≤ rank b ^ 2) :
    lg a ≤ 2 * lg b := by
  have h2 := rank_ge_two ha
  have h3 := rank_ge_two hb
  unfold lg
  have := Real.log_le_log (by exact_mod_cast (by omega : 0 < rank a))
    (by exact_mod_cast h : (rank a : ℝ) ≤ (rank b : ℝ) ^ 2)
  rw [Real.log_pow] at this
  have h0 : (0 : ℝ) ≤ Real.log (rank b) :=
    Real.log_nonneg (by exact_mod_cast (by omega : 1 ≤ rank b))
  push_cast at this
  linarith

/-- The rank of the address of an odd number. -/
theorem rank_burstAddr_le {n : ℕ} (hn : Odd n) : rank (burstAddr n) ≤ n + 1 := by
  obtain ⟨c, rfl⟩ := hn
  obtain ⟨a, b, q, hq, hc⟩ := exists_decomp (show c + 1 ≠ 0 by omega)
  have hn1 : 2 * c + 1 + 1 = 2 ^ (a + 1) * 3 ^ b * q := by
    rw [show 2 * c + 1 + 1 = 2 * (c + 1) by ring, hc]; ring
  rw [burstAddr_eq, hn1, addr_eq _ _ _ hq]
  simp only [rank]
  have : 2 ^ (a + 1 + b) ≤ 2 ^ (a + 1) * 3 ^ b := by
    rw [pow_add]
    exact Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (by norm_num) b)
  exact Nat.mul_le_mul_right _ this

theorem two_oddPart_le {N : ℕ} (hN : N ≠ 0) (hev : 2 ∣ N) : 2 * oddPart N ≤ N := by
  have hN' := two_pow_padicValNat_mul_oddPart N
  have he : 1 ≤ padicValNat 2 N := one_le_padicValNat_of_dvd hN hev
  calc 2 * oddPart N = 2 ^ 1 * oddPart N := by ring
    _ ≤ 2 ^ padicValNat 2 N * oddPart N :=
      Nat.mul_le_mul_right _ (Nat.pow_le_pow_right (by norm_num) he)
    _ = N := hN'

/-- `2 rho(Q y) <= 3^j v + 1`. -/
theorem two_rank_succ_le {y : ℕ × ℕ} (hy : Val y) : 2 * rank (burstSucc y) ≤ 3 ^ y.1 * y.2 + 1 := by
  have h3 := three_pow_mul_ge hy.1 hy.2.1
  have hodd := val_odd hy
  have hN : 3 ^ y.1 * y.2 - 1 ≠ 0 := by omega
  have hev : 2 ∣ 3 ^ y.1 * y.2 - 1 := by
    have := three_pow_mul_odd y.1 y.2 hodd
    omega
  have h1 := two_oddPart_le hN hev
  have h2 := rank_burstAddr_le (oddPart_odd hN)
  have : burstSucc y = burstAddr (oddPart (3 ^ y.1 * y.2 - 1)) := rfl
  rw [this]
  omega

theorem rank_succ_le_sq {y : ℕ × ℕ} (hy : Val y) : rank (burstSucc y) ≤ rank y ^ 2 := by
  have h := two_rank_succ_le hy
  have h3 := three_pow_mul_ge hy.1 hy.2.1
  have h4 : 3 ^ y.1 ≤ 4 ^ y.1 := Nat.pow_le_pow_left (by norm_num) _
  have h5 : y.2 ≤ y.2 ^ 2 := by nlinarith [hy.2.1]
  have h6 : 3 ^ y.1 * y.2 ≤ 4 ^ y.1 * y.2 ^ 2 := Nat.mul_le_mul h4 h5
  have h7 : rank y ^ 2 = 4 ^ y.1 * y.2 ^ 2 := by
    unfold rank; rw [mul_pow, ← pow_mul, mul_comm y.1 2, pow_mul]; norm_num
  omega

/-! ## A/B reassignments -/

theorem ab_contract {y : ℕ × ℕ} (hE : y ∈ coreE) :
    Val (reassign y) ∧ 9 * rank (reassign y) ≤ 8 * rank y := by
  refine ⟨(mval hE).1, ?_⟩
  obtain ⟨hy, hne, hcase⟩ := mem_coreE.mp hE
  obtain ⟨j, v⟩ := y
  simp only at hy hne hcase
  by_cases hj : j = 1
  · subst hj
    have hv : 2 ≤ v := by
      by_contra hv
      exact hne (by rw [show v = 1 by have := hy.2.1; omega])
    have hv5 : 5 ≤ v := by
      have h1 := coprime_six_mod hy.2.2
      omega
    have h := two_rank_succ_le hy
    have hred : reassign (1, v) = burstSucc (1, v) := by simp [reassign]
    rw [hred]
    simp only [pow_one] at h
    simp only [rank] at h ⊢
    simp only [pow_one] at h ⊢
    omega
  · have hred : reassign (j, v) = (j - 1, v) := by simp [reassign, hj]
    rw [hred]
    obtain ⟨k, rfl⟩ : ∃ k, j = k + 1 := ⟨j - 1, by have := hy.1; omega⟩
    simp only [rank, Nat.add_sub_cancel]
    have : 2 ^ (k + 1) * v = 2 * (2 ^ k * v) := by ring
    rw [this]; omega

/-- Chain: the stop time and the rank along an A/B chain. -/
theorem chain_rank {y : ℕ × ℕ} (hy : Val y) :
    9 ^ stopTime y * rank (endPt y) ≤ 8 ^ stopTime y * rank y := by
  refine chain_induction (fun y => 9 ^ stopTime y * rank (endPt y) ≤ 8 ^ stopTime y * rank y)
    ?_ ?_ y hy
  · intro y _ hE
    rw [stopTime_zero hE, endPt_of_not hE]
    simp
  · intro y hy hE ih
    obtain ⟨hv, hc⟩ := ab_contract hE
    rw [stopTime_succ hy hE, endPt_of_mem hy hE, pow_succ, pow_succ]
    calc 9 ^ stopTime (reassign y) * 9 * rank (endPt (reassign y))
        = 9 * (9 ^ stopTime (reassign y) * rank (endPt (reassign y))) := by ring
      _ ≤ 9 * (8 ^ stopTime (reassign y) * rank (reassign y)) := Nat.mul_le_mul_left _ ih
      _ = 8 ^ stopTime (reassign y) * (9 * rank (reassign y)) := by ring
      _ ≤ 8 ^ stopTime (reassign y) * (8 * rank y) := Nat.mul_le_mul_left _ hc
      _ = _ := by ring

theorem val_endPt {y : ℕ × ℕ} (hy : Val y) : Val (endPt y) := by
  rcases endPt_mem hy with h | h
  · exact (mem_coreD.mp h).1
  · rw [h]; exact val_origin

theorem rank_endPt_le {y : ℕ × ℕ} (hy : Val y) : rank (endPt y) ≤ rank y := by
  have h := chain_rank hy
  have h2 : 8 ^ stopTime y ≤ 9 ^ stopTime y := Nat.pow_le_pow_left (by norm_num) _
  have h3 : 0 < 8 ^ stopTime y := by positivity
  by_contra hc
  have hc := not_le.mp hc
  have : 8 ^ stopTime y * rank y < 9 ^ stopTime y * rank (endPt y) :=
    lt_of_lt_of_le (Nat.mul_lt_mul_of_pos_left hc h3) (Nat.mul_le_mul_right _ h2)
  omega

/-! ## Counting contracting steps -/

theorem steps_le_log (n r0 rn : ℕ) (hn : 2 ≤ rn) (h : 9 ^ n * rn ≤ 8 ^ n * r0) :
    (n : ℝ) ≤ 12 * (1 + Real.log r0) := by
  set q := n / 6 with hq
  set r := n % 6 with hr
  have hnqr : n = 6 * q + r := by omega
  have hr6 : r < 6 := Nat.mod_lt _ (by norm_num)
  have h96 : 2 * 8 ^ 6 ≤ 9 ^ 6 := by norm_num
  have h1 : (2 * 8 ^ 6) ^ q ≤ (9 ^ 6) ^ q := Nat.pow_le_pow_left h96 q
  have h2 : 8 ^ r ≤ 9 ^ r := Nat.pow_le_pow_left (by norm_num) r
  have h3 : 2 ^ q * 8 ^ n ≤ 9 ^ n := by
    have : 2 ^ q * 8 ^ n = (2 * 8 ^ 6) ^ q * 8 ^ r := by
      rw [mul_pow, ← pow_mul, hnqr, pow_add]; ring
    rw [this]
    calc (2 * 8 ^ 6) ^ q * 8 ^ r ≤ (9 ^ 6) ^ q * 9 ^ r := Nat.mul_le_mul h1 h2
      _ = 9 ^ n := by rw [← pow_mul, ← pow_add, hnqr]
  have h4 : 2 ^ q * rn * 8 ^ n ≤ 8 ^ n * r0 := by
    calc 2 ^ q * rn * 8 ^ n = (2 ^ q * 8 ^ n) * rn := by ring
      _ ≤ 9 ^ n * rn := Nat.mul_le_mul_right _ h3
      _ ≤ _ := h
  have h5 : 2 ^ q * rn ≤ r0 := by
    have h8 : 0 < 8 ^ n := by positivity
    nlinarith
  have h6 : 2 ^ q ≤ r0 := le_trans (Nat.le_mul_of_pos_right _ (by omega)) h5
  have hr0 : 1 ≤ r0 := le_trans Nat.one_le_two_pow h6
  have h7 : (q : ℝ) * Real.log 2 ≤ Real.log r0 := by
    rw [← Real.log_pow]
    exact Real.log_le_log (by positivity) (by exact_mod_cast h6)
  have hl2 : (1 / 2 : ℝ) < Real.log 2 := by
    have := Real.log_two_gt_d9; linarith
  have hq0 : (0 : ℝ) ≤ q := Nat.cast_nonneg q
  have h8 : (q : ℝ) ≤ 2 * Real.log r0 := by nlinarith
  have hn6 : (n : ℝ) ≤ 6 * q + 5 := by
    have : n ≤ 6 * q + 5 := by omega
    exact_mod_cast this
  have h9 : (0 : ℝ) ≤ Real.log r0 := Real.log_nonneg (by exact_mod_cast hr0)
  linarith

theorem stopTime_le {y : ℕ × ℕ} (hy : Val y) : (stopTime y : ℝ) ≤ 12 * lg y :=
  steps_le_log _ _ _ (rank_ge_two (val_endPt hy)) (chain_rank hy)

theorem reassign_A {y : ℕ × ℕ} (h : y.1 = 1) : reassign y = burstSucc y := by simp [reassign, h]

theorem val_pushL_dirac_succ {y : ℕ × ℕ} (hy : Val y) :
    pushL (pushL (dirac y)) = dirac (burstSucc (burstSucc y)) := by
  rw [pushL_dirac hy, pushL_dirac (val_burstSucc hy)]

/-! ## General mergers -/

theorem merger_one {x p : ℕ × ℕ} (hx : Val x) (hp : Val p) (h : burstSucc x = burstSucc p) :
    MergerC x p (dirac x - dirac p) 3 := by
  refine ⟨(dirac_summable _).sub (dirac_summable _), ?_, fun z => ?_⟩
  · have := l1norm_sub_le (dirac_summable x) (dirac_summable p)
    have h1 := l1norm_dirac_le x
    have h2 := l1norm_dirac_le p
    linarith
  · have e := congrFun (pushL_sub (dirac_summable x) (dirac_summable p)) z
    simp only [Pi.sub_apply] at e ⊢
    rw [e, congrFun (pushL_dirac hx) z, congrFun (pushL_dirac hp) z, h]
    ring

theorem merger_two {x p : ℕ × ℕ} (hx : Val x) (hp : Val p)
    (h : burstSucc x = burstSucc (burstSucc p)) :
    MergerC x p (dirac x - dirac p - pushL (dirac p)) 3 := by
  have hs : Summable (dirac x - dirac p) := (dirac_summable _).sub (dirac_summable _)
  have hs2 : Summable (pushL (dirac p)) := (pushL_summable (dirac_summable p)).1
  refine ⟨hs.sub hs2, ?_, fun z => ?_⟩
  · have h0 := l1norm_sub_le hs hs2
    have h1 := l1norm_sub_le (dirac_summable x) (dirac_summable p)
    have h2 := l1norm_dirac_le x
    have h3 := l1norm_dirac_le p
    have h4 := (pushL_summable (dirac_summable p)).2
    linarith
  · have e1 := congrFun (pushL_sub hs hs2) z
    have e2 := congrFun (pushL_sub (dirac_summable x) (dirac_summable p)) z
    simp only [Pi.sub_apply] at e1 e2 ⊢
    rw [e1, e2, congrFun (pushL_dirac hx) z, congrFun (pushL_dirac hp) z,
      congrFun (val_pushL_dirac_succ hp) z, h]
    ring

theorem merger_neg {x p : ℕ × ℕ} (hp : Val p) (h : burstSucc p = x) :
    MergerC x p (-dirac p) 1 := by
  refine ⟨(dirac_summable p).neg, by rw [l1norm_neg]; exact l1norm_dirac_le p, fun z => ?_⟩
  have e := congrFun (pushL_smul (-1) (dirac p)) z
  simp only [Pi.smul_apply, smul_eq_mul, neg_one_mul] at e
  have e' : pushL (-dirac p) z = -pushL (dirac p) z := by
    rw [← e]; congr 1; funext w; simp
  simp only [Pi.neg_apply]
  rw [e', congrFun (pushL_dirac hp) z, h]
  ring

theorem merger_dirac {x : ℕ × ℕ} (hx : Val x) : MergerC x (burstSucc x) (dirac x) 1 := by
  refine ⟨dirac_summable x, l1norm_dirac_le x, fun z => ?_⟩
  rw [congrFun (pushL_dirac hx) z]

theorem merger_twoBurst {x : ℕ × ℕ} (hx : Val x) :
    MergerC x (burstSucc (burstSucc x)) (dirac x + pushL (dirac x)) 2 := by
  have hs2 : Summable (pushL (dirac x)) := (pushL_summable (dirac_summable x)).1
  refine ⟨(dirac_summable x).add hs2, ?_, fun z => ?_⟩
  · have h0 := l1norm_add_le (dirac_summable x) hs2
    have h2 := l1norm_dirac_le x
    have h4 := (pushL_summable (dirac_summable x)).2
    linarith
  · have e1 := congrFun (pushL_add (dirac_summable x) hs2) z
    simp only [Pi.add_apply] at e1 ⊢
    rw [e1, congrFun (val_pushL_dirac_succ hx) z, congrFun (pushL_dirac hx) z]
    ring

/-! ## The A/B reassignment -/

theorem merger_ab {y : ℕ × ℕ} (hE : y ∈ coreE) : MergerC y (reassign y) (abCochain y) 3 := by
  obtain ⟨hy, hne, hcase⟩ := mem_coreE.mp hE
  have hp := (ab_contract hE).1
  unfold abCochain
  by_cases hA : y.1 = 1 ∨ y = (2, 1)
  · rw [ite_eq_left hA]
    refine ⟨dirac_summable _, (l1norm_dirac_le _).trans (by norm_num), fun z => ?_⟩
    rcases hA with h | h
    · rw [reassign_A h, congrFun (pushL_dirac hy) z]
    · have hr : reassign y = (1, 1) := by rw [h]; simp [reassign]
      rw [hr, congrFun (pushL_dirac hy) z, h, burstSucc_two_one]
  · rw [ite_eq_right hA]
    obtain ⟨hA1, hA2⟩ := not_or.mp hA
    obtain ⟨j, v⟩ := y
    simp only at hy hne hcase hA1 hA2 ⊢
    obtain ⟨k, rfl⟩ : ∃ k, j = k + 1 := ⟨j - 1, by have := hy.1; omega⟩
    have hred : reassign (k + 1, v) = (k, v) := by simp [reassign, show k ≠ 0 by omega]
    rw [hred] at hp ⊢
    have hz4 : 3 ^ (k + 1) * v % 4 = 1 := by
      rcases hcase with h | h
      · exact absurd h hA1
      · exact h.2
    have hk3 : 3 ^ (k + 1) * v = 3 * (3 ^ k * v) := by ring
    have hz : 3 ^ k * v % 8 = 7 ∨ 3 ^ k * v % 8 = 3 := by omega
    simp only [Nat.add_sub_cancel]
    by_cases h7 : 3 ^ k * v % 8 = 7
    · rw [ite_eq_left h7]
      exact merger_one hy hp (merge_seven k v h7)
    · rw [ite_eq_right h7]
      have h3 : 3 ^ k * v % 8 = 3 := by omega
      exact merger_two hy hp (merge_three k v h3)

theorem term_ab {y : ℕ × ℕ} (hE : y ∈ coreE) : Terminates y ↔ Terminates (reassign y) := by
  obtain ⟨hy, hne, hcase⟩ := mem_coreE.mp hE
  obtain ⟨j, v⟩ := y
  simp only at hy hne hcase
  by_cases hj : j = 1
  · subst hj
    rw [reassign_A rfl]
    exact terminates_succ _
  · obtain ⟨k, rfl⟩ : ∃ k, j = k + 1 := ⟨j - 1, by have := hy.1; omega⟩
    have hred : reassign (k + 1, v) = (k, v) := by simp [reassign, show k ≠ 0 by omega]
    rw [hred]
    have hz4 : 3 ^ (k + 1) * v % 4 = 1 := by
      rcases hcase with h | h
      · exact absurd h hj
      · exact h.2
    have hk3 : 3 ^ (k + 1) * v = 3 * (3 ^ k * v) := by ring
    rw [terminates_succ (k + 1, v), terminates_succ (k, v)]
    by_cases h7 : 3 ^ k * v % 8 = 7
    · rw [merge_seven k v h7]
    · have h3 : 3 ^ k * v % 8 = 3 := by omega
      rw [merge_three k v h3]
      exact (terminates_succ _).symm

/-! ## The chain of A/B reassignments -/

theorem merger_chain_aux {y : ℕ × ℕ} (hy : Val y) :
    ∀ n ≤ stopTime y, MergerC y (reassign^[n] y)
      (∑ i ∈ Finset.range n, abCochain (reassign^[i] y)) (3 * n) := by
  intro n
  induction n with
  | zero => intro _; simpa using mergerC_refl
  | succ n ih =>
    intro hn
    have h1 := ih (by omega)
    obtain ⟨-, hlt⟩ := stopTime_spec (stop_exists y hy)
    have h2 := merger_ab (hlt n (by omega))
    rw [← Function.iterate_succ_apply' reassign n y] at h2
    rw [Finset.sum_range_succ]
    have := h1.add h2
    rw [show (3 * ((n + 1 : ℕ) : ℝ)) = 3 * (n : ℝ) + 3 by push_cast; ring]
    exact this

theorem merger_chain {y : ℕ × ℕ} (hy : Val y) :
    MergerC y (endPt y) (∑ i ∈ Finset.range (stopTime y), abCochain (reassign^[i] y))
      (3 * stopTime y) :=
  merger_chain_aux hy _ le_rfl

/-! ## The induced return -/

theorem val_rstar {y : ℕ × ℕ} (hy : Val y) : Val (rstar y) := by
  rw [rstar_eq]; exact val_endPt (val_burstSucc hy)

theorem val_rstar_iter {x : ℕ × ℕ} (hx : Val x) (i : ℕ) : Val (rstar^[i] x) := by
  induction i with
  | zero => exact hx
  | succ i ih => rw [Function.iterate_succ_apply']; exact val_rstar ih

theorem merger_ret {y : ℕ × ℕ} (hy : Val y) :
    MergerC y (rstar y) (retCochain y) (1 + 3 * stopTime (burstSucc y)) := by
  have h1 := merger_dirac hy
  have h2 := merger_chain (val_burstSucc hy)
  have := h1.add h2
  rw [rstar_eq]
  unfold retCochain
  exact this

theorem lg_rstar {y : ℕ × ℕ} (hy : Val y) : lg (rstar y) ≤ 2 * lg y := by
  refine lg_sq (val_rstar hy) hy ?_
  rw [rstar_eq]
  exact (rank_endPt_le (val_burstSucc hy)).trans (rank_succ_le_sq hy)

theorem lg_rstar_iter {x : ℕ × ℕ} (hx : Val x) (i : ℕ) : lg (rstar^[i] x) ≤ 2 ^ i * lg x := by
  induction i with
  | zero => simp
  | succ i ih =>
    rw [Function.iterate_succ_apply', pow_succ]
    calc lg (rstar (rstar^[i] x)) ≤ 2 * lg (rstar^[i] x) := lg_rstar (val_rstar_iter hx i)
      _ ≤ 2 * (2 ^ i * lg x) := by linarith
      _ = 2 ^ i * 2 * lg x := by ring

theorem ret_cost {y : ℕ × ℕ} (hy : Val y) : 1 + 3 * (stopTime (burstSucc y) : ℝ) ≤ 73 * lg y := by
  have h1 := stopTime_le (val_burstSucc hy)
  have h2 : lg (burstSucc y) ≤ 2 * lg y :=
    lg_sq (val_burstSucc hy) hy (rank_succ_le_sq hy)
  have h3 := lg_ge_one hy
  linarith

theorem sum_two_pow_le (m : ℕ) : ∑ i ∈ Finset.range m, (2 : ℝ) ^ i ≤ 2 ^ m := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [Finset.sum_range_succ, pow_succ]
    linarith

theorem merger_returns {x : ℕ × ℕ} (hx : Val x) (m : ℕ) :
    MergerC x (rstar^[m] x) (∑ i ∈ Finset.range m, retCochain (rstar^[i] x))
      (73 * 2 ^ m * lg x) := by
  have key : MergerC (rstar^[0] x) (rstar^[m] x) (∑ i ∈ Finset.range m, retCochain (rstar^[i] x))
      (∑ i ∈ Finset.range m, (1 + 3 * (stopTime (burstSucc (rstar^[i] x)) : ℝ))) := by
    refine mergerC_sum (a := fun i => rstar^[i] x)
      (h := fun i => retCochain (rstar^[i] x))
      (c := fun i => 1 + 3 * (stopTime (burstSucc (rstar^[i] x)) : ℝ)) (fun i => ?_) m
    have := merger_ret (val_rstar_iter hx i)
    rwa [← Function.iterate_succ_apply' rstar i x] at this
  refine (key.mono ?_)
  calc ∑ i ∈ Finset.range m, (1 + 3 * (stopTime (burstSucc (rstar^[i] x)) : ℝ))
      ≤ ∑ i ∈ Finset.range m, 73 * (2 ^ i * lg x) := by
        apply Finset.sum_le_sum
        intro i _
        have h1 := ret_cost (val_rstar_iter hx i)
        have h2 := lg_rstar_iter hx i
        linarith
    _ = 73 * lg x * ∑ i ∈ Finset.range m, (2 : ℝ) ^ i := by
        rw [Finset.mul_sum]; apply Finset.sum_congr rfl; intro i _; ring
    _ ≤ 73 * lg x * 2 ^ m := by
        have h3 := lg_ge_one hx
        exact mul_le_mul_of_nonneg_left (sum_two_pow_le m) (by linarith)
    _ = 73 * 2 ^ m * lg x := by ring

theorem term_rstar {y : ℕ × ℕ} (hy : y ∈ coreD ∨ y = (1, 1)) :
    Terminates y ↔ Terminates (rstar y) := by
  rcases hy with hy | hy
  · constructor
    · rintro ⟨n, hn⟩
      obtain ⟨n', hn'⟩ := exists_hit ⟨n, hn⟩
      obtain ⟨m, hm, -⟩ := (time_identity hy).1 n' hn'
      exact ⟨m, hm.1⟩
    · rintro ⟨n, hn⟩
      obtain ⟨n', hn'⟩ := exists_hit ⟨n, hn⟩
      obtain ⟨m, hm, -⟩ := (time_identity hy).2 n' hn'
      exact ⟨m, hm.1⟩
  · subst hy
    rw [rstar_origin]

theorem rstar_iter_mem {x : ℕ × ℕ} (hx : x ∈ coreD ∨ x = (1, 1)) (i : ℕ) :
    rstar^[i] x ∈ coreD ∨ rstar^[i] x = (1, 1) := by
  induction i with
  | zero => exact hx
  | succ i ih =>
    rw [Function.iterate_succ_apply']
    rcases ih with h | h
    · exact rstar_mem_holds _ h
    · right; rw [h, rstar_origin]

theorem term_rstar_iter {x : ℕ × ℕ} (hx : x ∈ coreD ∨ x = (1, 1)) (m : ℕ) :
    Terminates x ↔ Terminates (rstar^[m] x) := by
  induction m with
  | zero => exact Iff.rfl
  | succ m ih =>
    rw [Function.iterate_succ_apply', ← term_rstar (rstar_iter_mem hx m)]
    exact ih

/-! ## The incoming D fold -/

theorem fold_spec {x : ℕ × ℕ} (hx : Val x) (hJ : 2 ≤ padicValNat 3 (foldN x)) :
    Val (foldPred x) ∧ burstSucc (foldPred x) = x ∧ 9 * rank (foldPred x) ≤ 8 * rank x := by
  have hb := pred_bwd (h := x.1) (u := x.2) hx.1 hx.2.1 hx.2.2 (N := foldN x) rfl hJ
  have hpred : foldPred x = (padicValNat 3 (foldN x), foldN x / 3 ^ padicValNat 3 (foldN x)) := rfl
  rw [← hpred] at hb
  obtain ⟨hD, hQ⟩ := hb
  refine ⟨(mem_coreD.mp hD).1, hQ, ?_⟩
  set N := foldN x with hN
  set J := padicValNat 3 N with hJdef
  have hdec : N = 3 ^ J * (N / 3 ^ J) := (Nat.mul_div_cancel' pow_padicValNat_dvd).symm
  set m := N / 3 ^ J with hm
  obtain ⟨J', hJ'⟩ : ∃ J', J = J' + 2 := ⟨J - 2, by omega⟩
  have hN1 : N + 1 = 2 * (2 ^ x.1 * x.2) := by
    have : 1 ≤ 2 ^ (x.1 + 1) * x.2 := Nat.one_le_iff_ne_zero.mpr (by have := hx.2.1; positivity)
    have h2 : 2 ^ (x.1 + 1) * x.2 = 2 * (2 ^ x.1 * x.2) := by ring
    rw [hN]; unfold foldN; omega
  have h2 : 2 ^ J' ≤ 3 ^ J' := Nat.pow_le_pow_left (by norm_num) _
  have h3 : 2 ^ J' * m ≤ 3 ^ J' * m := Nat.mul_le_mul_right _ h2
  have h4 : N = 9 * (3 ^ J' * m) := by
    rw [hdec, hJ', pow_add]; ring
  have h5 : rank (foldPred x) = 4 * (2 ^ J' * m) := by
    rw [hpred]; simp only [rank]; rw [hJ', pow_add]; ring
  have h6 : rank x = 2 ^ x.1 * x.2 := rfl
  rw [h5, h6]
  omega

/-! ## The two-burst merger -/

theorem two_burst_Q1 {z : ℕ} :
    burstSucc (3, 1 + 32 * z) = (1, 7 + 216 * z) := by
  have h1 : 3 ^ (3 : ℕ) * (1 + 32 * z) - 1 = 2 ^ 1 * (13 + 432 * z) := by
    norm_num; omega
  show burstAddr (oddPart (3 ^ (3 : ℕ) * (1 + 32 * z) - 1)) = _
  rw [h1, oddPart_two_pow_mul ⟨216 * z + 6, by ring⟩, burstAddr_eq,
    show 13 + 432 * z + 1 = 2 ^ 1 * 3 ^ 0 * (7 + 216 * z) by ring,
    addr_eq _ _ _ (coprime_six_iff.mpr ⟨by omega, by omega⟩)]

theorem two_burst_Q2 {z : ℕ} :
    burstSucc (1, 7 + 216 * z) = burstAddr (5 + 162 * z) := by
  have h1 : 3 ^ (1 : ℕ) * (7 + 216 * z) - 1 = 2 ^ 2 * (5 + 162 * z) := by
    norm_num; omega
  show burstAddr (oddPart (3 ^ (1 : ℕ) * (7 + 216 * z) - 1)) = _
  rw [h1, oddPart_two_pow_mul ⟨81 * z + 2, by ring⟩]

theorem two_burst_rank (z : ℕ) : rank (burstAddr (5 + 162 * z)) = 4 * (1 + 27 * z) := by
  obtain ⟨a, b, q, hq, hM⟩ := exists_decomp (show 1 + 27 * z ≠ 0 by omega)
  have hb : b = 0 := by
    by_contra hb
    have : 3 ∣ 1 + 27 * z := by
      rw [hM]
      exact dvd_mul_of_dvd_left (dvd_mul_of_dvd_right (dvd_pow_self 3 hb) _) _
    omega
  subst hb
  have h1 : 5 + 162 * z + 1 = 2 ^ (a + 1) * 3 ^ 1 * q := by
    have : 5 + 162 * z + 1 = 6 * (1 + 27 * z) := by ring
    rw [this, hM]; ring
  rw [burstAddr_eq, h1, addr_eq _ _ _ hq]
  simp only [rank]
  rw [hM]; ring

theorem val_burstAddr_odd {n : ℕ} (hn : Odd n) : Val (burstAddr n) := burstAddr_mem hn

/-! ## One step of the catalogue -/

theorem step_spec (K : ℕ) {x : ℕ × ℕ} (hx : Val x) (hm : moves K x) :
    Val (stepMap K x) ∧ 9 * rank (stepMap K x) ≤ 8 * rank x ∧
      (Terminates x ↔ Terminates (stepMap K x)) ∧
      MergerC x (stepMap K x) (stepCochain K x) (73 * 2 ^ K * lg x) := by
  obtain ⟨hne, hcases⟩ := hm
  have hlg := lg_ge_one hx
  have hK : (1 : ℝ) ≤ 2 ^ K := one_le_pow₀ (by norm_num)
  have hbase : (3 : ℝ) ≤ 73 * 2 ^ K * lg x := by nlinarith
  by_cases hE : x ∈ coreE
  · have e1 : stepMap K x = reassign x := by unfold stepMap; rw [ite_eq_left hE]
    have e2 : stepCochain K x = abCochain x := by unfold stepCochain; rw [ite_eq_left hE]
    rw [e1, e2]
    obtain ⟨hv, hc⟩ := ab_contract hE
    exact ⟨hv, hc, term_ab hE, (merger_ab hE).mono hbase⟩
  · by_cases hJ : 2 ≤ padicValNat 3 (foldN x)
    · have e1 : stepMap K x = foldPred x := by unfold stepMap; rw [ite_eq_right hE, ite_eq_left hJ]
      have e2 : stepCochain K x = -dirac (foldPred x) := by
        unfold stepCochain; rw [ite_eq_right hE, ite_eq_left hJ]
      rw [e1, e2]
      obtain ⟨hv, hQ, hc⟩ := fold_spec hx hJ
      refine ⟨hv, hc, ?_, (merger_neg hv hQ).mono (by linarith)⟩
      rw [terminates_succ (foldPred x), hQ]
    · by_cases hT : twoBurst x
      · have e1 : stepMap K x = twoBurstEnd x := by
          unfold stepMap; rw [ite_eq_right hE, ite_eq_right hJ, ite_eq_left hT]
        have e2 : stepCochain K x = dirac x + pushL (dirac x) := by
          unfold stepCochain; rw [ite_eq_right hE, ite_eq_right hJ, ite_eq_left hT]
        rw [e1, e2]
        obtain ⟨h3, z, hz, hz3⟩ := hT
        obtain ⟨j, v⟩ := x
        simp only at h3 hz
        subst h3 hz
        have hQ1 := two_burst_Q1 (z := z)
        have hQ2 := two_burst_Q2 (z := z)
        have hend : twoBurstEnd (3, 1 + 32 * z) = burstSucc (burstSucc (3, 1 + 32 * z)) := by
          rw [hQ1, hQ2]
          unfold twoBurstEnd
          simp only
          rw [show (1 + 32 * z - 1) / 32 = z by omega]
        rw [hend]
        have hvQ := val_burstSucc hx
        refine ⟨val_burstSucc hvQ, ?_, ?_, (merger_twoBurst hx).mono (by linarith)⟩
        · rw [hQ1, hQ2, two_burst_rank]
          simp only [rank]
          omega
        · rw [terminates_succ (3, 1 + 32 * z), terminates_succ (burstSucc (3, 1 + 32 * z))]
      · have hq : ∃ m, returnQualifies K x m := by
          rcases hcases with h | h | h | h
          · exact absurd h hE
          · exact absurd h hJ
          · exact absurd h hT
          · exact h
        have e1 : stepMap K x = rstar^[returnDepth K x] x := by
          unfold stepMap; rw [ite_eq_right hE, ite_eq_right hJ, ite_eq_right hT]
        have e2 : stepCochain K x = returnCochain K x := by
          unfold stepCochain; rw [ite_eq_right hE, ite_eq_right hJ, ite_eq_right hT]
        rw [e1, e2]
        have hm0 : returnQualifies K x (returnDepth K x) := Nat.sInf_mem hq
        have hD : x ∈ coreD ∨ x = (1, 1) := by
          rcases not_mem_E hx hE with h | h
          · exact Or.inr h
          · exact Or.inl h
        have hD' : x ∈ coreD := by
          rcases hD with h | h
          · exact h
          · exact absurd h hne
        have hval := val_rstar_iter hx (returnDepth K x)
        refine ⟨hval, ?_, term_rstar_iter (Or.inl hD') _, ?_⟩
        · rcases hm0.2.2 with h | h
          · rw [h, rank_origin]
            have := rank_ge_four hx hne
            omega
          · exact h
        · refine (merger_returns hx _).mono ?_
          have h2 : (2 : ℝ) ^ returnDepth K x ≤ 2 ^ K :=
            pow_le_pow_right₀ (by norm_num) hm0.2.1
          have h3 : (0 : ℝ) ≤ lg x := by linarith
          nlinarith

/-! ## Normalization -/

theorem norm_exists (K : ℕ) : ∀ x : ℕ × ℕ, Val x → ∃ n, ¬ moves K ((stepMap K)^[n] x) := by
  intro x
  induction' hN : rank x using Nat.strong_induction_on with N ih generalizing x
  intro hx
  by_cases hm : moves K x
  · obtain ⟨hv, hc, -, -⟩ := step_spec K hx hm
    have h2 := rank_ge_two hx
    obtain ⟨n, hn⟩ := ih (rank (stepMap K x)) (by omega) (stepMap K x) rfl hv
    exact ⟨n + 1, by rwa [Function.iterate_succ_apply]⟩
  · exact ⟨0, by simpa using hm⟩

theorem normStop_zero {K : ℕ} {x : ℕ × ℕ} (h : ¬ moves K x) : normStop K x = 0 :=
  Nat.eq_zero_of_le_zero (Nat.sInf_le (by simpa using h))

theorem normStop_succ {K : ℕ} {x : ℕ × ℕ} (hx : Val x) (hm : moves K x) :
    normStop K x = normStop K (stepMap K x) + 1 := by
  obtain ⟨hv, -, -, -⟩ := step_spec K hx hm
  have hne := norm_exists K x hx
  have hne' := norm_exists K _ hv
  have hs : ¬ moves K ((stepMap K)^[normStop K x] x) := Nat.sInf_mem hne
  have hs' : ¬ moves K ((stepMap K)^[normStop K (stepMap K x)] (stepMap K x)) := Nat.sInf_mem hne'
  apply le_antisymm
  · apply Nat.sInf_le
    show ¬ moves K ((stepMap K)^[normStop K (stepMap K x) + 1] x)
    rwa [Function.iterate_succ_apply]
  · rcases ht : normStop K x with _ | t
    · rw [ht] at hs
      exact absurd hm (by simpa using hs)
    · rw [ht] at hs
      have : normStop K (stepMap K x) ≤ t := by
        apply Nat.sInf_le
        show ¬ moves K ((stepMap K)^[t] (stepMap K x))
        rwa [Function.iterate_succ_apply] at hs
      omega

theorem normMap_succ {K : ℕ} {x : ℕ × ℕ} (hx : Val x) (hm : moves K x) :
    normMap K x = normMap K (stepMap K x) := by
  unfold normMap
  rw [normStop_succ hx hm, Function.iterate_succ_apply]

theorem normCochain_succ {K : ℕ} {x : ℕ × ℕ} (hx : Val x) (hm : moves K x) :
    normCochain K x = stepCochain K x + normCochain K (stepMap K x) := by
  unfold normCochain
  rw [normStop_succ hx hm, Finset.sum_range_succ']
  simp only [Function.iterate_succ_apply, Function.iterate_zero, id]
  abel

theorem norm_spec (K : ℕ) : ∀ x : ℕ × ℕ, Val x →
    Val (normMap K x) ∧ ¬ moves K (normMap K x) ∧
      9 ^ normStop K x * rank (normMap K x) ≤ 8 ^ normStop K x * rank x ∧
      (Terminates x ↔ Terminates (normMap K x)) ∧
      MergerC x (normMap K x) (normCochain K x) (73 * 2 ^ K * lg x * normStop K x) := by
  intro x
  induction' hN : rank x using Nat.strong_induction_on with N ih generalizing x
  intro hx
  subst hN
  have hlg := lg_ge_one hx
  have hK : (1 : ℝ) ≤ 2 ^ K := one_le_pow₀ (by norm_num)
  by_cases hm : moves K x
  · obtain ⟨hv, hc, ht, hmer⟩ := step_spec K hx hm
    have h2 := rank_ge_two hx
    obtain ⟨h1', h2', h3', h4', h5'⟩ := ih (rank (stepMap K x)) (by omega) (stepMap K x) rfl hv
    rw [normStop_succ hx hm, normMap_succ hx hm, normCochain_succ hx hm]
    refine ⟨h1', h2', ?_, ht.trans h4', ?_⟩
    · rw [pow_succ, pow_succ]
      calc 9 ^ normStop K (stepMap K x) * 9 * rank (normMap K (stepMap K x))
          = 9 * (9 ^ normStop K (stepMap K x) * rank (normMap K (stepMap K x))) := by ring
        _ ≤ 9 * (8 ^ normStop K (stepMap K x) * rank (stepMap K x)) := Nat.mul_le_mul_left _ h3'
        _ = 8 ^ normStop K (stepMap K x) * (9 * rank (stepMap K x)) := by ring
        _ ≤ 8 ^ normStop K (stepMap K x) * (8 * rank x) := Nat.mul_le_mul_left _ hc
        _ = _ := by ring
    · have hlg' : lg (stepMap K x) ≤ lg x := lg_mono hv (by omega)
      have := hmer.add h5'
      refine this.mono ?_
      push_cast
      have h6 : (0 : ℝ) ≤ normStop K (stepMap K x) := Nat.cast_nonneg _
      have h7 : (0 : ℝ) ≤ 73 * 2 ^ K := by positivity
      nlinarith [mul_le_mul_of_nonneg_left hlg' h7, mul_nonneg h7 h6,
        mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left hlg' h7) h6]
  · have hs := normStop_zero hm
    unfold normMap normCochain
    rw [hs]
    refine ⟨by simpa using hx, by simpa using hm, by simp, Iff.rfl, ?_⟩
    simp only [Function.iterate_zero, id, Finset.range_zero, Finset.sum_empty, Nat.cast_zero,
      mul_zero]
    exact mergerC_refl

theorem norm_spec' (K : ℕ) {x : ℕ × ℕ} (hx : Val x) :
    Val (normMap K x) ∧ ¬ moves K (normMap K x) ∧ rank (normMap K x) ≤ rank x ∧
      (Terminates x ↔ Terminates (normMap K x)) ∧
      MergerC x (normMap K x) (normCochain K x) (876 * 2 ^ K * lg x ^ 2) := by
  obtain ⟨h1, h2, h3, h4, h5⟩ := norm_spec K x hx
  have hn : (normStop K x : ℝ) ≤ 12 * lg x :=
    steps_le_log _ _ _ (rank_ge_two h1) h3
  have hlg := lg_ge_one hx
  refine ⟨h1, h2, ?_, h4, h5.mono ?_⟩
  · have h8 : 8 ^ normStop K x ≤ 9 ^ normStop K x := Nat.pow_le_pow_left (by norm_num) _
    have h9 : 0 < 8 ^ normStop K x := by positivity
    by_contra hc
    have hc := not_le.mp hc
    have : 8 ^ normStop K x * rank x < 9 ^ normStop K x * rank (normMap K x) :=
      lt_of_lt_of_le (Nat.mul_lt_mul_of_pos_left hc h9) (Nat.mul_le_mul_right _ h8)
    omega
  · have h7 : (0 : ℝ) ≤ 73 * 2 ^ K * lg x := by positivity
    nlinarith [mul_le_mul_of_nonneg_left hn h7]

/-! ## Pushforward along a map of pairs -/

/-- The pushforward of `b` along `φ`, absorbed mass dropped. -/
noncomputable def pushMap (φ : ℕ × ℕ → ℕ × ℕ) (b : State → ℝ) (y : State) : ℝ :=
  ∑' x : State, if φ x.1 = y.1 then b x else 0

theorem normPush_eq (K : ℕ) (b : State → ℝ) : normPush K b = pushMap (normMap K) b := rfl

noncomputable def pushEM (φ : ℕ × ℕ → ℕ × ℕ) (g : State → ℝ≥0∞) (y : State) : ℝ≥0∞ :=
  ∑' x : State, if φ x.1 = y.1 then g x else 0

theorem pushMap_nonneg (φ : ℕ × ℕ → ℕ × ℕ) {b : State → ℝ} (hb : 0 ≤ b) : 0 ≤ pushMap φ b :=
  fun _ => tsum_nonneg (fun x => by split_ifs; exacts [hb x, le_rfl])

theorem pushEM_ofReal (φ : ℕ × ℕ → ℕ × ℕ) {b : State → ℝ} (hb0 : 0 ≤ b) (hb : Summable b)
    (y : State) : ENNReal.ofReal (pushMap φ b y) = pushEM φ (fun x => ENNReal.ofReal (b x)) y := by
  unfold pushMap pushEM
  rw [ENNReal.ofReal_tsum_of_nonneg (fun x => by split_ifs; exacts [hb0 x, le_rfl])
    (summable_ite hb _)]
  congr 1; funext x; split_ifs <;> simp

open Classical in
theorem tsum_val_eq (c : ℕ × ℕ) (e : ℝ≥0∞) :
    ∑' y : State, (if c = y.1 then e else 0) = if ∃ y0 : State, y0.1 = c then e else 0 := by
  by_cases h : ∃ y0 : State, y0.1 = c
  · obtain ⟨y0, rfl⟩ := h
    rw [tsum_eq_single y0 (fun b hb => ite_eq_right_iff.mpr
      (fun h => absurd h (fun h => hb (Subtype.ext h.symm))))]
    simp
  · have : ∀ y : State, (if c = y.1 then e else 0) = 0 := fun y =>
      ite_eq_right_iff.mpr (fun h' => absurd ⟨y, h'.symm⟩ h)
    simp [this, h]

open Classical in
theorem pushEM_tsum (φ : ℕ × ℕ → ℕ × ℕ) (g : State → ℝ≥0∞) :
    ∑' y, pushEM φ g y = ∑' x : State, if ∃ y0 : State, y0.1 = φ x.1 then g x else 0 := by
  unfold pushEM
  rw [ENNReal.tsum_comm]
  congr 1; funext x
  exact tsum_val_eq (φ x.1) (g x)

open Classical in
theorem pushMap_summable (φ : ℕ × ℕ → ℕ × ℕ) {b : State → ℝ} (hb0 : 0 ≤ b) (hb : Summable b) :
    Summable (pushMap φ b) ∧
      ∑' y, pushMap φ b y = ∑' x : State, if ∃ y0 : State, y0.1 = φ x.1 then b x else 0 := by
  have hR0 : ∀ x : State, 0 ≤ (if ∃ y0 : State, y0.1 = φ x.1 then b x else 0) :=
    fun x => by split_ifs; exacts [hb0 x, le_rfl]
  have hRs : Summable (fun x : State => if ∃ y0 : State, y0.1 = φ x.1 then b x else 0) :=
    summable_ite hb _
  have key : ∑' y, ENNReal.ofReal (pushMap φ b y) =
      ENNReal.ofReal (∑' x : State, if ∃ y0 : State, y0.1 = φ x.1 then b x else 0) := by
    simp_rw [pushEM_ofReal φ hb0 hb]
    rw [pushEM_tsum, ENNReal.ofReal_tsum_of_nonneg hR0 hRs]
    congr 1; funext x; split_ifs <;> simp
  have hs : Summable (pushMap φ b) := by
    have := ENNReal.summable_toReal (ne_top_of_le_ne_top ENNReal.ofReal_ne_top key.le)
    exact this.congr (fun y => ENNReal.toReal_ofReal (pushMap_nonneg φ hb0 y))
  refine ⟨hs, ?_⟩
  rw [← ENNReal.ofReal_eq_ofReal_iff (tsum_nonneg (pushMap_nonneg φ hb0)) (tsum_nonneg hR0),
    ENNReal.ofReal_tsum_of_nonneg (pushMap_nonneg φ hb0) hs]
  exact key

open Classical in
theorem pushMap_tsum_le (φ : ℕ × ℕ → ℕ × ℕ) {b : State → ℝ} (hb0 : 0 ≤ b) (hb : Summable b) :
    ∑' y, pushMap φ b y ≤ ∑' x, b x := by
  rw [(pushMap_summable φ hb0 hb).2]
  exact Summable.tsum_le_tsum (fun x => by split_ifs; exacts [le_rfl, hb0 x])
    (summable_ite hb _) hb

theorem inner_comp (φ : ℕ × ℕ → ℕ × ℕ) (hφ : φ (1, 1) = (1, 1)) {c : ℕ × ℕ} (hc : Val c)
    (z : State) (e : ℝ≥0∞) :
    ∑' y : State, (if φ y.1 = z.1 then (if c = y.1 then e else 0) else 0) =
      if φ c = z.1 then e else 0 := by
  by_cases ho : c = (1, 1)
  · subst ho
    have : ∀ y : State, (if φ y.1 = z.1 then (if (1, 1) = y.1 then e else 0) else 0) = 0 := by
      intro y
      have : (1, 1) ≠ y.1 := fun h => y.2.2.2.2 h.symm
      simp [this]
    simp [this, hφ, Ne.symm z.2.2.2.2]
  · let s : State := ⟨c, hc.1, hc.2.1, hc.2.2, ho⟩
    rw [tsum_eq_single s]
    · simp [s]
    · intro b hb
      have : c ≠ b.1 := fun h => hb (Subtype.ext h.symm)
      simp [this]

theorem pushMap_comp {φ ψ : ℕ × ℕ → ℕ × ℕ} (hφ : φ (1, 1) = (1, 1))
    (hψ : ∀ x : State, Val (ψ x.1)) {b : State → ℝ} (hb0 : 0 ≤ b) (hb : Summable b) (z : State) :
    pushMap φ (pushMap ψ b) z = pushMap (fun c => φ (ψ c)) b z := by
  have h1 := pushEM_ofReal φ (pushMap_nonneg ψ hb0) (pushMap_summable ψ hb0 hb).1 z
  have h2 : (fun y => ENNReal.ofReal (pushMap ψ b y)) = pushEM ψ (fun x => ENNReal.ofReal (b x)) :=
    funext (pushEM_ofReal ψ hb0 hb)
  have h3 : pushEM φ (pushEM ψ (fun x => ENNReal.ofReal (b x))) z =
      pushEM (fun c => φ (ψ c)) (fun x => ENNReal.ofReal (b x)) z := by
    unfold pushEM
    calc ∑' y : State, (if φ y.1 = z.1 then
          ∑' x : State, (if ψ x.1 = y.1 then ENNReal.ofReal (b x) else 0) else 0)
        = ∑' y : State, ∑' x : State, (if φ y.1 = z.1 then
            (if ψ x.1 = y.1 then ENNReal.ofReal (b x) else 0) else 0) := by
          congr 1; funext y; split_ifs <;> simp
      _ = ∑' x : State, ∑' y : State, (if φ y.1 = z.1 then
            (if ψ x.1 = y.1 then ENNReal.ofReal (b x) else 0) else 0) := ENNReal.tsum_comm
      _ = _ := by
          congr 1; funext x
          exact inner_comp φ hφ (hψ x) z _
  rw [h2] at h1
  rw [h3] at h1
  rw [← pushEM_ofReal _ hb0 hb] at h1
  exact (ENNReal.ofReal_eq_ofReal_iff
    (pushMap_nonneg φ (pushMap_nonneg ψ hb0) z) (pushMap_nonneg _ hb0 z)).mp h1

/-! ## The lifted cochain -/

theorem summable_mul_dirac_le {b d : State → ℝ} (hb0 : ∀ x, 0 ≤ b x) (hb : Summable b)
    (hd0 : ∀ x, 0 ≤ d x) (hd1 : ∀ x, d x ≤ 1) : Summable (fun x => b x * d x) :=
  Summable.of_nonneg_of_le (fun x => mul_nonneg (hb0 x) (hd0 x))
    (fun x => mul_le_of_le_one_right (hb0 x) (hd1 x)) hb

theorem dirac_nonneg (y : ℕ × ℕ) (z : State) : 0 ≤ dirac y z := by
  unfold dirac; split_ifs <;> norm_num

theorem dirac_le_one (y : ℕ × ℕ) (z : State) : dirac y z ≤ 1 := by
  unfold dirac; split_ifs <;> norm_num

theorem lift_spec {φ : ℕ × ℕ → ℕ × ℕ} {c : State → State → ℝ} {b : State → ℝ}
    (hb0 : ∀ x, 0 ≤ b x) (hb : Summable b)
    (hF : Summable (fun p : State × State => |b p.1 * c p.1 p.2|))
    (hc : ∀ x z, dirac x.1 z - dirac (φ x.1) z = c x z - pushL (c x) z) :
    Summable (fun z => ∑' x : State, b x * c x z) ∧
      ∀ z, b z - pushMap φ b z =
        (∑' x : State, b x * c x z) - pushL (fun z => ∑' x : State, b x * c x z) z := by
  have hF0 : Summable (fun p : State × State => b p.1 * c p.1 p.2) := hF.of_abs
  refine ⟨?_, fun z => ?_⟩
  · have := hF0.prod_symm.prod
    simpa using this
  · -- the pieces
    have hzx : Summable fun x : State => b x * c x z :=
      hF0.comp_injective (i := fun x : State => (x, z)) (fun a b h => congrArg Prod.fst h)
    have hG : Summable (fun p : State × State =>
        if burstSucc p.2.1 = z.1 then b p.1 * c p.1 p.2 else 0) := by
      refine Summable.of_norm_bounded (hF.prod_symm.comp_injective
        (i := fun p : State × State => (p.2, p.1)) ?_) ?_
      · intro a b h; exact Prod.ext (congrArg Prod.snd h) (congrArg Prod.fst h)
      · intro p
        simp only [Function.comp, Prod.swap, Real.norm_eq_abs]
        split_ifs <;> simp; positivity
    have hGx : Summable (fun x : State => ∑' w : State,
        if burstSucc w.1 = z.1 then b x * c x w else 0) := hG.prod
    have hpx_eq : ∀ x : State, ∑' w : State, (if burstSucc w.1 = z.1 then b x * c x w else 0) =
        b x * pushL (c x) z := by
      intro x
      unfold pushL
      rw [← tsum_mul_left]
      congr 1; funext w; split_ifs <;> simp
    have hpx : Summable (fun x : State => b x * pushL (c x) z) :=
      hGx.congr hpx_eq
    -- pushL of the lift
    have hcomm : pushL (fun z => ∑' x : State, b x * c x z) z =
        ∑' x : State, b x * pushL (c x) z := by
      unfold pushL
      have e1 : ∀ w : State, (if burstSucc w.1 = z.1 then ∑' x : State, b x * c x w else 0) =
          ∑' x : State, (if burstSucc w.1 = z.1 then b x * c x w else 0) := by
        intro w; split_ifs <;> simp
      simp_rw [e1]
      have := Summable.tsum_comm (f := fun (x : State) (w : State) =>
        if burstSucc w.1 = z.1 then b x * c x w else 0)
        hG
      rw [this]
      congr 1; funext x
      exact hpx_eq x
    -- the left side
    have hS1 : Summable (fun x : State => b x * dirac x.1 z) :=
      summable_mul_dirac_le hb0 hb (fun x => dirac_nonneg _ _) (fun x => dirac_le_one _ _)
    have hS2 : Summable (fun x : State => b x * dirac (φ x.1) z) :=
      summable_mul_dirac_le hb0 hb (fun x => dirac_nonneg _ _) (fun x => dirac_le_one _ _)
    have hS1v : ∑' x : State, b x * dirac x.1 z = b z := by
      rw [tsum_eq_single z]
      · simp [dirac]
      · intro x hx
        have : z.1 ≠ x.1 := fun h => hx (Subtype.ext h.symm)
        simp [dirac, this]
    have hS2v : ∑' x : State, b x * dirac (φ x.1) z = pushMap φ b z := by
      unfold pushMap
      congr 1; funext x
      unfold dirac
      by_cases h : φ x.1 = z.1
      · simp [h]
      · have : z.1 ≠ φ x.1 := fun h' => h h'.symm
        simp [h, this]
    have key : ∑' x : State, b x * (dirac x.1 z - dirac (φ x.1) z) =
        ∑' x : State, b x * (c x z - pushL (c x) z) := by
      congr 1; funext x; rw [hc x z]
    rw [show (fun x : State => b x * (dirac x.1 z - dirac (φ x.1) z)) =
      fun x => b x * dirac x.1 z - b x * dirac (φ x.1) z by funext x; ring] at key
    rw [show (fun x : State => b x * (c x z - pushL (c x) z)) =
      fun x => b x * c x z - b x * pushL (c x) z by funext x; ring] at key
    rw [Summable.tsum_sub hS1 hS2, Summable.tsum_sub hzx hpx, hS1v, hS2v, ← hcomm] at key
    exact key

theorem logSq_eq (x : State) : logSq x = lg x.1 ^ 2 := rfl

theorem moves_origin (K : ℕ) : ¬ moves K (1, 1) := fun h => h.1 rfl

theorem normMap_origin (K : ℕ) : normMap K (1, 1) = (1, 1) := by
  unfold normMap
  rw [normStop_zero (moves_origin K)]
  rfl

theorem val_state (x : State) : Val x.1 := ⟨x.2.1, x.2.2.1, x.2.2.2.1⟩

/-! ## One stage -/

theorem stage_lift {K : ℕ} {b : State → ℝ} (hb0 : ∀ x, 0 ≤ b x) (hb : Summable b)
    (hm : Summable (fun x => b x * logSq x)) :
    Summable (normLift K b) ∧
      ∀ z, b z - normPush K b z = normLift K b z - pushL (normLift K b) z := by
  have hspec : ∀ x : State, MergerC x.1 (normMap K x.1) (normCochain K x.1)
      (876 * 2 ^ K * lg x.1 ^ 2) := fun x => (norm_spec' K (val_state x)).2.2.2.2
  have hF : Summable (fun p : State × State => |b p.1 * normCochain K p.1.1 p.2|) := by
    have hnn : (0 : State × State → ℝ) ≤ fun p => |b p.1 * normCochain K p.1.1 p.2| :=
      fun p => abs_nonneg _
    refine ((summable_prod_of_nonneg hnn).2 ⟨fun x => ?_, ?_⟩)
    · have := (hspec x).1.abs.mul_left (b x)
      refine this.congr (fun z => ?_)
      simp [abs_mul, abs_of_nonneg (hb0 x)]
    · have hrow : ∀ x : State, ∑' z : State, |b x * normCochain K x.1 z| ≤
          876 * 2 ^ K * (b x * logSq x) := by
        intro x
        have : ∑' z : State, |b x * normCochain K x.1 z| = b x * l1norm (normCochain K x.1) := by
          unfold l1norm
          rw [← tsum_mul_left]
          congr 1; funext z
          rw [abs_mul, abs_of_nonneg (hb0 x)]
        rw [this]
        have h2 := (hspec x).2.1
        have h3 := hb0 x
        rw [logSq_eq]
        nlinarith
      refine Summable.of_nonneg_of_le (fun x => tsum_nonneg (fun z => abs_nonneg _)) hrow
        (hm.mul_left _)
  have hc : ∀ x z : State, dirac x.1 z - dirac (normMap K x.1) z =
      normCochain K x.1 z - pushL (normCochain K x.1) z := fun x z => (hspec x).2.2 z
  exact lift_spec (φ := normMap K) (c := fun x z => normCochain K x.1 z) hb0 hb hF hc

theorem rank_norm_le (K : ℕ) (x : State) :
    Val (normMap K x.1) ∧ rank (normMap K x.1) ≤ rank x.1 :=
  let h := norm_spec' K (val_state x)
  ⟨h.1, h.2.2.1⟩

theorem sq_lg_le {a b : ℕ × ℕ} (ha : Val a) (h : rank a ≤ rank b) : lg a ^ 2 ≤ lg b ^ 2 := by
  have h1 := lg_ge_one ha
  have h2 := lg_mono ha h
  exact pow_le_pow_left₀ (by linarith) h2 2

theorem stage_moment {φ : ℕ × ℕ → ℕ × ℕ} (hφ : ∀ x : State, Val (φ x.1) ∧ rank (φ x.1) ≤ rank x.1)
    {b : State → ℝ} (hb0 : ∀ x, 0 ≤ b x)
    (hm : Summable (fun x => b x * logSq x)) :
    Summable (fun y => pushMap φ b y * logSq y) ∧
      ∑' y, pushMap φ b y * logSq y ≤ ∑' x, b x * logSq x := by
  set b' : State → ℝ := fun x => b x * lg (φ x.1) ^ 2 with hb'
  have hb'0 : 0 ≤ b' := fun x => mul_nonneg (hb0 x) (sq_nonneg _)
  have hle : ∀ x : State, b' x ≤ b x * logSq x := fun x =>
    mul_le_mul_of_nonneg_left (by rw [logSq_eq]; exact sq_lg_le (hφ x).1 (hφ x).2) (hb0 x)
  have hb's : Summable b' := Summable.of_nonneg_of_le hb'0 hle hm
  have heq : ∀ y, pushMap φ b' y = pushMap φ b y * logSq y := by
    intro y
    unfold pushMap
    rw [← tsum_mul_right]
    congr 1; funext x
    by_cases h : φ x.1 = y.1
    · simp only [h, ite_true, hb', logSq_eq]
    · simp [h]
  obtain ⟨hs, -⟩ := pushMap_summable φ hb'0 hb's
  have hsum := pushMap_tsum_le φ hb'0 hb's
  refine ⟨(hs.congr heq), ?_⟩
  calc ∑' y, pushMap φ b y * logSq y = ∑' y, pushMap φ b' y := by
        congr 1; funext y; rw [heq]
    _ ≤ ∑' x, b' x := hsum
    _ ≤ ∑' x, b x * logSq x := Summable.tsum_le_tsum hle hb's hm

/-! ## The stage sequence -/

/-- The composite of the first `J` normal forms. -/
noncomputable def Phi : ℕ → ℕ × ℕ → ℕ × ℕ
  | 0 => id
  | J + 1 => fun c => normMap (J + 1) (Phi J c)

theorem Phi_spec (J : ℕ) : ∀ c : ℕ × ℕ, Val c →
    Val (Phi J c) ∧ rank (Phi J c) ≤ rank c ∧ (Terminates c ↔ Terminates (Phi J c)) := by
  induction J with
  | zero => intro c hc; exact ⟨hc, le_rfl, Iff.rfl⟩
  | succ J ih =>
    intro c hc
    obtain ⟨h1, h2, h3⟩ := ih c hc
    obtain ⟨g1, -, g3, g4, -⟩ := norm_spec' (J + 1) h1
    exact ⟨g1, g3.trans h2, h3.trans g4⟩

theorem Phi_origin (J : ℕ) : Phi J (1, 1) = (1, 1) := by
  induction J with
  | zero => rfl
  | succ J ih => show normMap (J + 1) (Phi J (1, 1)) = (1, 1); rw [ih, normMap_origin]

theorem pushMap_id (b : State → ℝ) : pushMap id b = b := by
  funext y
  unfold pushMap
  rw [tsum_eq_single y]
  · simp
  · intro x hx
    have : x.1 ≠ y.1 := fun h => hx (Subtype.ext h)
    simp [this]

theorem bSeq_nonneg_summable (hmom : Summable (fun x => source x * logSq x)) (J : ℕ) :
    (∀ x, 0 ≤ bSeq J x) ∧ Summable (bSeq J) ∧ Summable (fun x => bSeq J x * logSq x) ∧
      Summable (HSeq J) ∧
      (∀ x, source x - bSeq J x = HSeq J x - pushL (HSeq J) x) ∧
      bSeq J = pushMap (Phi J) source := by
  induction J with
  | zero =>
    refine ⟨fun x => source_nonneg x, source_summable, hmom, ?_, fun x => ?_, ?_⟩
    · have : HSeq 0 = 0 := by simp [HSeq]
      rw [this]; exact summable_zero
    · simp [HSeq, bSeq, pushL]
    · show source = pushMap id source
      rw [pushMap_id]
  | succ J ih =>
    obtain ⟨h0, hs, hm, hH, hid, hpush⟩ := ih
    obtain ⟨hls, hlid⟩ := stage_lift (K := J + 1) h0 hs hm
    have hmom' := stage_moment (φ := normMap (J + 1)) (fun x => rank_norm_le (J + 1) x) h0 hm
    have hb1 : bSeq (J + 1) = pushMap (Phi (J + 1)) source := by
      show pushMap (normMap (J + 1)) (bSeq J) = _
      rw [hpush]
      funext z
      refine pushMap_comp (normMap_origin _) (fun x => (Phi_spec J x.1 (val_state x)).1)
        (fun x => source_nonneg x) source_summable z
    have hpm := pushMap_summable (normMap (J + 1)) h0 hs
    have hHs : HSeq (J + 1) = HSeq J + stageH J := by
      unfold HSeq; rw [Finset.sum_range_succ]
    refine ⟨?_, ?_, ?_, ?_, ?_, hb1⟩
    · intro x
      exact pushMap_nonneg _ h0 x
    · exact hpm.1
    · exact hmom'.1
    · rw [hHs]; exact hH.add hls
    · intro x
      have e4 : pushL (HSeq J + stageH J) x = pushL (HSeq J) x + pushL (stageH J) x :=
        congrFun (pushL_add hH hls) x
      have e5 : (HSeq J + stageH J) x = HSeq J x + stageH J x := rfl
      have e1 : bSeq J x - bSeq (J + 1) x = stageH J x - pushL (stageH J) x := hlid x
      have e2 := hid x
      rw [hHs, e4, e5]
      linarith

/-! ## The log-square moment of the source -/

/-- `2^(-(j+1)) (j+2)^2`: the `j`-sum, shifted. -/
noncomputable def fcoef (j : ℕ) : ℝ := (1 / 2 : ℝ) ^ (j + 1) * ((j : ℝ) + 2) ^ 2

/-- The `v`-majorant of `(1 + log v)^2 / v^2` on `v = 1` and `v ≥ 5`. -/
noncomputable def gcoef (v : ℕ) : ℝ :=
  if v = 1 then 1 else if 5 ≤ v then 5 / ((v : ℝ) * Real.sqrt v) else 0

theorem fcoef_nonneg (j : ℕ) : 0 ≤ fcoef j := by unfold fcoef; positivity

theorem gcoef_nonneg (v : ℕ) : 0 ≤ gcoef v := by
  unfold gcoef; split_ifs <;> positivity

theorem fcoef_partial (n : ℕ) :
    ∑ j ∈ Finset.range n, fcoef j = 11 - (1 / 2 : ℝ) ^ n * ((n : ℝ) ^ 2 + 6 * n + 11) := by
  induction n with
  | zero => norm_num
  | succ n ih =>
    rw [Finset.sum_range_succ, ih]
    unfold fcoef
    push_cast
    rw [pow_succ, pow_succ]
    ring

theorem fcoef_summable : Summable fcoef ∧ ∑' j, fcoef j ≤ 11 := by
  have hb : ∀ n, ∑ j ∈ Finset.range n, fcoef j ≤ 11 := by
    intro n
    rw [fcoef_partial]
    have : 0 ≤ (1 / 2 : ℝ) ^ n * ((n : ℝ) ^ 2 + 6 * n + 11) := by positivity
    linarith
  exact ⟨summable_of_sum_range_le fcoef_nonneg hb, Real.tsum_le_of_sum_range_le fcoef_nonneg hb⟩

theorem sqrt_tel {n : ℕ} (hn : 2 ≤ n) :
    5 / ((n : ℝ) * Real.sqrt n) ≤ 10 * (1 / Real.sqrt ((n : ℝ) - 1) - 1 / Real.sqrt n) := by
  have hn' : (2 : ℝ) ≤ n := by exact_mod_cast hn
  set a := Real.sqrt ((n : ℝ) - 1) with ha
  set b := Real.sqrt (n : ℝ) with hb
  have ha2 : a ^ 2 = (n : ℝ) - 1 := Real.sq_sqrt (by linarith)
  have hb2 : b ^ 2 = (n : ℝ) := Real.sq_sqrt (by linarith)
  have ha0 : 0 < a := Real.sqrt_pos.mpr (by linarith)
  have hb0 : 0 < b := Real.sqrt_pos.mpr (by linarith)
  have hab : a < b := by nlinarith
  have hn2 : (n : ℝ) = b ^ 2 := hb2.symm
  rw [hn2]
  rw [div_le_iff₀ (by positivity)]
  have h1 : 10 * (1 / a - 1 / b) * (b ^ 2 * b) = 10 * (b - a) * b ^ 3 / (a * b) := by
    field_simp
  have key : 5 * (a * b) ≤ 10 * (b - a) * b ^ 3 := by
    have : (b - a) * (b + a) = 1 := by nlinarith
    nlinarith [mul_pos ha0 hb0, mul_pos (sub_pos.mpr hab) hb0, mul_pos (mul_pos ha0 hb0) hb0,
      mul_pos (sub_pos.mpr hab) (mul_pos hb0 hb0), mul_pos (sub_pos.mpr hab) ha0]
  rw [h1, le_div_iff₀ (by positivity)]
  exact key

theorem gcoef_partial : ∀ n : ℕ, 5 ≤ n →
    ∑ v ∈ Finset.range n, gcoef v ≤ 6 - 10 / Real.sqrt ((n : ℝ) - 1) := by
  intro n hn
  induction n, hn using Nat.le_induction with
  | base =>
    simp [Finset.sum_range_succ, gcoef]
    have : Real.sqrt 4 = 2 := by
      rw [show (4 : ℝ) = 2 ^ 2 by norm_num, Real.sqrt_sq (by norm_num)]
    norm_num [this]
  | succ n hn ih =>
    rw [Finset.sum_range_succ]
    have h1 : gcoef n = 5 / ((n : ℝ) * Real.sqrt n) := by
      unfold gcoef
      rw [ite_eq_right (by omega), ite_eq_left hn]
    have h2 := sqrt_tel (n := n) (by omega)
    push_cast
    rw [h1]
    have : (n : ℝ) + 1 - 1 = n := by ring
    rw [this]
    have e : 10 / Real.sqrt ((n : ℝ) - 1) - 10 / Real.sqrt n =
        10 * (1 / Real.sqrt ((n : ℝ) - 1) - 1 / Real.sqrt n) := by ring
    linarith

theorem gcoef_summable : Summable gcoef ∧ ∑' v, gcoef v ≤ 6 := by
  have hb : ∀ n, ∑ v ∈ Finset.range n, gcoef v ≤ 6 := by
    intro n
    by_cases hn : 5 ≤ n
    · have := gcoef_partial n hn
      have h0 : 0 ≤ 10 / Real.sqrt ((n : ℝ) - 1) := by positivity
      linarith
    · have h5 := gcoef_partial 5 le_rfl
      have hmono : ∑ v ∈ Finset.range n, gcoef v ≤ ∑ v ∈ Finset.range 5, gcoef v :=
        Finset.sum_le_sum_of_subset_of_nonneg (Finset.range_subset_range.mpr (by omega))
          (fun v _ _ => gcoef_nonneg v)
      have h0 : 0 ≤ 10 / Real.sqrt (((5 : ℕ) : ℝ) - 1) := by positivity
      linarith
  exact ⟨summable_of_sum_range_le gcoef_nonneg hb, Real.tsum_le_of_sum_range_le gcoef_nonneg hb⟩

theorem log_sq_le_sqrt {v : ℝ} (hv : 1 ≤ v) : (1 + Real.log v) ^ 2 ≤ 5 * Real.sqrt v := by
  have ht : 0 ≤ Real.log v := Real.log_nonneg hv
  have hs : Real.sqrt v = Real.exp (Real.log v / 2) := by
    rw [Real.sqrt_eq_rpow, Real.rpow_def_of_pos (by linarith)]
    congr 1; ring
  rw [hs]
  have h4 := Real.sum_le_exp_of_nonneg (x := Real.log v / 2) (by positivity) 4
  simp only [Finset.sum_range_succ, Finset.sum_range_zero] at h4
  norm_num [Nat.factorial] at h4
  set t := Real.log v
  nlinarith [sq_nonneg t, mul_nonneg ht (sq_nonneg t), sq_nonneg (t - 3), mul_nonneg ht ht]

theorem moment_pointwise (x : State) :
    source x * logSq x ≤ fcoef (x.1.1 - 1) * gcoef x.1.2 := by
  obtain ⟨⟨j, v⟩, hj, hv, hcop, hne⟩ := x
  simp only at hj hv hcop
  obtain ⟨k, rfl⟩ : ∃ k, j = k + 1 := ⟨j - 1, by omega⟩
  simp only [source, logSq, rank, Nat.add_sub_cancel]
  have hv1 : (1 : ℝ) ≤ v := by exact_mod_cast hv
  have hlv : 0 ≤ Real.log v := Real.log_nonneg hv1
  have hlog : Real.log (((2 ^ (k + 1) * v : ℕ) : ℝ)) = (k + 1 : ℝ) * Real.log 2 + Real.log v := by
    push_cast
    rw [Real.log_mul (by positivity) (by positivity), Real.log_pow]
    push_cast; ring
  rw [hlog]
  have hl2 : Real.log 2 < 1 := by have := Real.log_two_lt_d9; linarith
  have hl20 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hk : (0 : ℝ) ≤ k := Nat.cast_nonneg k
  have h1 : 1 + ((k + 1 : ℝ) * Real.log 2 + Real.log v) ≤ ((k : ℝ) + 2) * (1 + Real.log v) := by
    nlinarith [mul_nonneg hk hlv, mul_nonneg hk hl20.le]
  have h2 : (1 + ((k + 1 : ℝ) * Real.log 2 + Real.log v)) ^ 2 ≤
      (((k : ℝ) + 2) * (1 + Real.log v)) ^ 2 :=
    pow_le_pow_left₀ (by nlinarith [mul_nonneg hk hl20.le]) h1 2
  have hv0 : (0 : ℝ) < v := by linarith
  have hg : (1 + Real.log v) ^ 2 / (v : ℝ) ^ 2 ≤ gcoef v := by
    obtain ⟨hm2, hm3⟩ := coprime_six_mod hcop
    unfold gcoef
    by_cases h1v : v = 1
    · subst h1v; simp
    · have h5 : 5 ≤ v := by omega
      rw [ite_eq_right h1v, ite_eq_left h5]
      have h3 := log_sq_le_sqrt hv1
      have hs : 0 < Real.sqrt v := Real.sqrt_pos.mpr hv0
      have hss : Real.sqrt v * Real.sqrt v = v := Real.mul_self_sqrt hv0.le
      rw [div_le_div_iff₀ (by positivity) (by positivity)]
      calc (1 + Real.log v) ^ 2 * ((v : ℝ) * Real.sqrt v)
          ≤ 5 * Real.sqrt v * ((v : ℝ) * Real.sqrt v) :=
            mul_le_mul_of_nonneg_right h3 (by positivity)
        _ = 5 * (v : ℝ) ^ 2 := by
            rw [show 5 * Real.sqrt v * ((v : ℝ) * Real.sqrt v) =
              5 * (v : ℝ) * (Real.sqrt v * Real.sqrt v) by ring, hss]; ring
  calc 1 / (2 ^ (k + 1) * (v : ℝ) ^ 2) * (1 + ((k + 1 : ℝ) * Real.log 2 + Real.log v)) ^ 2
      ≤ 1 / (2 ^ (k + 1) * (v : ℝ) ^ 2) * (((k : ℝ) + 2) * (1 + Real.log v)) ^ 2 :=
        mul_le_mul_of_nonneg_left h2 (by positivity)
    _ = ((1 / 2 : ℝ) ^ (k + 1) * ((k : ℝ) + 2) ^ 2) * ((1 + Real.log v) ^ 2 / (v : ℝ) ^ 2) := by
        rw [one_div_pow]; field_simp
    _ ≤ ((1 / 2 : ℝ) ^ (k + 1) * ((k : ℝ) + 2) ^ 2) * gcoef v :=
        mul_le_mul_of_nonneg_left hg (by positivity)

/-- The injection of `X` into `ℕ × ℕ` by `(j, v) ↦ (j - 1, v)`. -/
def momIota (x : State) : ℕ × ℕ := (x.1.1 - 1, x.1.2)

theorem momIota_injective : Function.Injective momIota := by
  intro x y h
  simp only [momIota, Prod.mk.injEq] at h
  have hx := x.2.1
  have hy := y.2.1
  refine Subtype.ext (Prod.ext ?_ h.2)
  omega

theorem moment_holds : logSquareMoment := by
  obtain ⟨hfs, hf11⟩ := fcoef_summable
  obtain ⟨hgs, hg6⟩ := gcoef_summable
  have hH : Summable (fun p : ℕ × ℕ => fcoef p.1 * gcoef p.2) :=
    Summable.mul_of_nonneg hfs hgs (fun j => fcoef_nonneg j) (fun v => gcoef_nonneg v)
  have hHc : Summable (fun x : State => fcoef (momIota x).1 * gcoef (momIota x).2) :=
    hH.comp_injective momIota_injective
  have hnn : ∀ x : State, 0 ≤ source x * logSq x :=
    fun x => mul_nonneg (source_nonneg x) (sq_nonneg _)
  have hs : Summable (fun x : State => source x * logSq x) :=
    Summable.of_nonneg_of_le hnn (fun x => moment_pointwise x) hHc
  refine ⟨hs, ?_⟩
  have h1 : ∑' x : State, source x * logSq x ≤
      ∑' x : State, fcoef (momIota x).1 * gcoef (momIota x).2 :=
    Summable.tsum_le_tsum (fun x => moment_pointwise x) hs hHc
  have h2 : ∑' x : State, fcoef (momIota x).1 * gcoef (momIota x).2 ≤
      ∑' p : ℕ × ℕ, fcoef p.1 * gcoef p.2 :=
    tsum_comp_le_tsum_of_inj hH (fun p => mul_nonneg (fcoef_nonneg _) (gcoef_nonneg _))
      momIota_injective
  have h3 : ∑' p : ℕ × ℕ, fcoef p.1 * gcoef p.2 = (∑' j, fcoef j) * (∑' v, gcoef v) :=
    (tsum_mul_tsum_of_summable_norm (f := fcoef) (g := gcoef)
      (summable_norm_iff.mpr hfs) (summable_norm_iff.mpr hgs)).symm
  have h0 : 0 ≤ ∑' j, fcoef j := tsum_nonneg fcoef_nonneg
  have h4 : 0 ≤ ∑' v, gcoef v := tsum_nonneg gcoef_nonneg
  have h5 : (∑' j, fcoef j) * (∑' v, gcoef v) ≤ 11 * 6 := mul_le_mul hf11 hg6 h4 (by norm_num)
  linarith

/-! ## Rank contraction of a stage -/

theorem norm_lt_of_moves (K : ℕ) {y : ℕ × ℕ} (hy : Val y) (hm : moves K y) :
    rank (normMap K y) < rank y := by
  obtain ⟨-, -, h3, -, -⟩ := norm_spec K y hy
  rw [normStop_succ hy hm] at h3
  have h2 := rank_ge_two hy
  by_contra hc
  have hc := not_lt.mp hc
  have h8 : 8 ^ (normStop K (stepMap K y) + 1) < 9 ^ (normStop K (stepMap K y) + 1) :=
    Nat.pow_lt_pow_left (by norm_num) (by omega)
  have : 8 ^ (normStop K (stepMap K y) + 1) * rank y <
      9 ^ (normStop K (stepMap K y) + 1) * rank (normMap K y) := by
    calc 8 ^ (normStop K (stepMap K y) + 1) * rank y
        < 9 ^ (normStop K (stepMap K y) + 1) * rank y := Nat.mul_lt_mul_of_pos_right h8 (by omega)
      _ ≤ _ := Nat.mul_le_mul_left _ (by omega)
  omega

theorem norm_eq_of_not_moves (K : ℕ) {y : ℕ × ℕ} (hm : ¬ moves K y) : normMap K y = y := by
  unfold normMap
  rw [normStop_zero hm]
  rfl

theorem norm_ne_imp_moves (K : ℕ) {y : ℕ × ℕ} (h : normMap K y ≠ y) : moves K y := by
  by_contra hm
  exact h (norm_eq_of_not_moves K hm)

/-! ## Stabilization of the labels -/

theorem Phi_succ_rank (J : ℕ) {c : ℕ × ℕ} (hc : Val c) :
    rank (Phi (J + 1) c) ≤ rank (Phi J c) ∧
      (Phi (J + 1) c ≠ Phi J c → rank (Phi (J + 1) c) < rank (Phi J c)) := by
  have hv := (Phi_spec J c hc).1
  refine ⟨(norm_spec' (J + 1) hv).2.2.1, fun h => ?_⟩
  exact norm_lt_of_moves (J + 1) hv (norm_ne_imp_moves (J + 1) h)

open Classical in
theorem Phi_stabilizes {c : ℕ × ℕ} (hc : Val c) : ∃ J0, ∀ J, J0 ≤ J → Phi J c = Phi J0 c := by
  have hne : ∃ n, ∃ J, rank (Phi J c) = n := ⟨_, 0, rfl⟩
  obtain ⟨J0, hJ0⟩ := Nat.find_spec hne
  have hmin : ∀ J, rank (Phi J c) ≥ Nat.find hne := fun J => Nat.find_min' hne ⟨J, rfl⟩
  refine ⟨J0, fun J hJ => ?_⟩
  induction J, hJ using Nat.le_induction with
  | base => rfl
  | succ J hJ ih =>
    by_contra hne'
    have hlt := (Phi_succ_rank J hc).2 (by rw [ih]; exact hne')
    have h1 := hmin (J + 1)
    have h2 : rank (Phi J c) = Nat.find hne := by
      rw [ih, hJ0]
    omega

open Classical in
/-- The stable value of the label of `c`. -/
noncomputable def Phiinf (c : ℕ × ℕ) : ℕ × ℕ :=
  if h : Val c then Phi (Classical.choose (Phi_stabilizes h)) c else c

theorem Phiinf_eventually {c : ℕ × ℕ} (hc : Val c) :
    ∃ J0, ∀ J, J0 ≤ J → Phi J c = Phiinf c := by
  refine ⟨Classical.choose (Phi_stabilizes hc), fun J hJ => ?_⟩
  rw [Classical.choose_spec (Phi_stabilizes hc) J hJ]
  unfold Phiinf
  rw [dite_eq_left hc]

theorem val_Phiinf {c : ℕ × ℕ} (hc : Val c) : Val (Phiinf c) := by
  obtain ⟨J0, hJ0⟩ := Phiinf_eventually hc
  rw [← hJ0 J0 le_rfl]
  exact (Phi_spec J0 c hc).1

theorem terminates_Phiinf {c : ℕ × ℕ} (hc : Val c) : Terminates c ↔ Terminates (Phiinf c) := by
  obtain ⟨J0, hJ0⟩ := Phiinf_eventually hc
  rw [← hJ0 J0 le_rfl]
  exact (Phi_spec J0 c hc).2.2

/-- A terminating label is eventually absorbed. -/
theorem Phiinf_eq_origin {c : ℕ × ℕ} (hc : Val c) (ht : Terminates c) : Phiinf c = (1, 1) := by
  by_contra hne
  set z := Phiinf c with hz
  have hvz : Val z := val_Phiinf hc
  have htz : Terminates z := (terminates_Phiinf hc).mp ht
  obtain ⟨J0, hJ0⟩ := Phiinf_eventually hc
  -- the stable value is a fixed point of every later stage
  have hfix : ∀ K, J0 + 1 ≤ K → normMap K z = z := by
    intro K hK
    obtain ⟨J, rfl⟩ : ∃ J, K = J + 1 := ⟨K - 1, by omega⟩
    have e1 : Phi J c = z := hJ0 J (by omega)
    have e2 : Phi (J + 1) c = z := hJ0 (J + 1) (by omega)
    calc normMap (J + 1) z = normMap (J + 1) (Phi J c) := by rw [e1]
      _ = Phi (J + 1) c := rfl
      _ = z := e2
  -- some rule applies to `z` at a large stage
  have hmv : ∃ K, J0 + 1 ≤ K ∧ moves K z := by
    by_cases hE : z ∈ coreE
    · exact ⟨J0 + 1, le_rfl, hne, Or.inl hE⟩
    · have hD : z ∈ coreD := by
        rcases not_mem_E hvz hE with h | h
        · exact absurd h hne
        · exact h
      obtain ⟨k, hk⟩ := (termination_holds z hD).mpr htz
      have hk1 : 1 ≤ k := by
        rcases Nat.eq_zero_or_pos k with h0 | h0
        · subst h0; simp only [Function.iterate_zero, id] at hk; exact absurd hk hne
        · exact h0
      refine ⟨max k (J0 + 1), le_max_right _ _, hne, Or.inr (Or.inr (Or.inr ⟨k, hk1,
        le_max_left _ _, Or.inl hk⟩))⟩
  obtain ⟨K, hK, hm⟩ := hmv
  have := norm_lt_of_moves K hvz hm
  rw [hfix K hK] at this
  exact lt_irrefl _ this

/-! ## The limit -/

theorem pushMap_add (φ : ℕ × ℕ → ℕ × ℕ) {f g : State → ℝ} (hf : Summable f) (hg : Summable g) :
    pushMap φ (f + g) = pushMap φ f + pushMap φ g := by
  funext y
  simp only [pushMap, Pi.add_apply]
  rw [← Summable.tsum_add (summable_ite hf _) (summable_ite hg _)]
  congr 1; funext x; split_ifs <;> simp

/-- The part of the source whose label is still moving at stage `J`. -/
noncomputable def moving (J : ℕ) (x : State) : ℝ :=
  if Phi J x.1 = Phiinf x.1 then 0 else source x

theorem moving_nonneg (J : ℕ) (x : State) : 0 ≤ moving J x := by
  unfold moving; split_ifs
  · exact le_rfl
  · exact source_nonneg x

theorem moving_le (J : ℕ) (x : State) : moving J x ≤ source x := by
  unfold moving; split_ifs
  · exact source_nonneg x
  · exact le_rfl

theorem moving_summable (J : ℕ) : Summable (moving J) :=
  Summable.of_nonneg_of_le (moving_nonneg J) (moving_le J) source_summable

theorem moving_tendsto : Filter.Tendsto (fun J => ∑' x, moving J x) Filter.atTop (nhds 0) := by
  have h := tendsto_tsum_of_dominated_convergence (𝓕 := Filter.atTop) (f := fun J x => moving J x)
    (g := fun _ => (0 : ℝ)) (bound := source) source_summable ?_ ?_
  · simpa using h
  · intro x
    obtain ⟨J0, hJ0⟩ := Phiinf_eventually (val_state x)
    refine tendsto_const_nhds.congr' ?_
    filter_upwards [Filter.eventually_ge_atTop J0] with J hJ
    unfold moving
    rw [ite_eq_left (hJ0 J hJ)]
  · refine Filter.Eventually.of_forall (fun J x => ?_)
    rw [Real.norm_eq_abs, abs_of_nonneg (moving_nonneg J x)]
    exact moving_le J x

theorem bSeq_eq (hmom : Summable (fun x => source x * logSq x)) (J : ℕ) :
    bSeq J = pushMap (Phi J) source :=
  (bSeq_nonneg_summable hmom J).2.2.2.2.2

theorem diff_le (hmom : Summable (fun x => source x * logSq x)) (J : ℕ) :
    l1norm (fun x => bSeq J x - pushMap Phiinf source x) ≤ 2 * ∑' x, moving J x := by
  have hsplit : ∀ φ : ℕ × ℕ → ℕ × ℕ, pushMap φ source =
      pushMap φ (fun x => source x - moving J x) + pushMap φ (moving J) := by
    intro φ
    have := pushMap_add φ (source_summable.sub (moving_summable J)) (moving_summable J)
    rw [← this]
    congr 1; funext x; simp
  have hsame : pushMap (Phi J) (fun x => source x - moving J x) =
      pushMap Phiinf (fun x => source x - moving J x) := by
    funext y
    unfold pushMap
    congr 1; funext x
    by_cases h : Phi J x.1 = Phiinf x.1
    · simp [h]
    · have : source x - moving J x = 0 := by unfold moving; rw [ite_eq_right h]; ring
      simp [this]
  have hdiff : (fun x => bSeq J x - pushMap Phiinf source x) =
      fun x => pushMap (Phi J) (moving J) x - pushMap Phiinf (moving J) x := by
    funext x
    rw [bSeq_eq hmom, hsplit (Phi J), hsplit Phiinf, hsame]
    simp only [Pi.add_apply]
    ring
  rw [hdiff]
  obtain ⟨hs1, hl1⟩ := pushMap_summable (Phi J) (fun x => moving_nonneg J x) (moving_summable J)
  obtain ⟨hs2, hl2⟩ := pushMap_summable Phiinf (fun x => moving_nonneg J x) (moving_summable J)
  have hn1 := pushMap_tsum_le (Phi J) (fun x => moving_nonneg J x) (moving_summable J)
  have hn2 := pushMap_tsum_le Phiinf (fun x => moving_nonneg J x) (moving_summable J)
  unfold l1norm
  calc ∑' x, |pushMap (Phi J) (moving J) x - pushMap Phiinf (moving J) x|
      ≤ ∑' x, (pushMap (Phi J) (moving J) x + pushMap Phiinf (moving J) x) := by
        refine Summable.tsum_le_tsum (fun x => ?_) ((hs1.sub hs2).abs) (hs1.add hs2)
        have h1 : 0 ≤ pushMap (Phi J) (moving J) x :=
          pushMap_nonneg (Phi J) (fun x => moving_nonneg J x) x
        have h2 : 0 ≤ pushMap Phiinf (moving J) x :=
          pushMap_nonneg Phiinf (fun x => moving_nonneg J x) x
        rw [abs_le]; constructor <;> linarith
    _ = ∑' x, pushMap (Phi J) (moving J) x + ∑' x, pushMap Phiinf (moving J) x :=
        Summable.tsum_add hs1 hs2
    _ ≤ 2 * ∑' x, moving J x := by linarith

theorem limit_tendsto (hmom : Summable (fun x => source x * logSq x)) :
    Filter.Tendsto (fun J => l1norm (fun x => bSeq J x - pushMap Phiinf source x)) Filter.atTop
      (nhds 0) := by
  have h2 : Filter.Tendsto (fun J => 2 * ∑' x, moving J x) Filter.atTop (nhds 0) := by
    simpa using moving_tendsto.const_mul 2
  refine squeeze_zero (fun J => ?_) (fun J => diff_le hmom J) h2
  unfold l1norm
  exact tsum_nonneg (fun x => abs_nonneg _)

/-! ## The mass of the limit -/

theorem exists_state_iff {c : ℕ × ℕ} (hc : Val c) : (∃ y0 : State, y0.1 = c) ↔ c ≠ (1, 1) := by
  constructor
  · rintro ⟨y0, rfl⟩; exact y0.2.2.2.2
  · intro h; exact ⟨⟨c, hc.1, hc.2.1, hc.2.2, h⟩, rfl⟩

open Classical in
theorem limit_mass :
    ∑' x, pushMap Phiinf source x =
      ∑' y : State, {y : State | ¬ Terminates y.1}.indicator source y := by
  rw [(pushMap_summable Phiinf (fun x => source_nonneg x) source_summable).2]
  congr 1; funext x
  have hv := val_Phiinf (val_state x)
  have h1 := exists_state_iff hv
  have h2 : Phiinf x.1 ≠ (1, 1) ↔ ¬ Terminates x.1 := by
    constructor
    · intro h ht; exact h (Phiinf_eq_origin (val_state x) ht)
    · intro h h'
      exact h ((terminates_Phiinf (val_state x)).mpr (by rw [h']; exact terminates_origin))
  by_cases ht : Terminates x.1
  · have : ¬ (∃ y0 : State, y0.1 = Phiinf x.1) := fun h => (h2.mp (h1.mp h)) ht
    simp [this, Set.indicator, ht]
  · have : ∃ y0 : State, y0.1 = Phiinf x.1 := h1.mpr (h2.mpr ht)
    simp [this, Set.indicator, ht]

/-! ## The shortcut orbit against the bursts -/

/-- Repeated halving: `T^i y = y / 2^i` while `2^i ∣ y`. -/
theorem T_iter_even (y : ℕ) : ∀ i : ℕ, 2 ^ i ∣ y → collatzT^[i] y = y / 2 ^ i := by
  intro i
  induction i with
  | zero => intro _; simp
  | succ i ih =>
    intro h
    have h1 : 2 ^ i ∣ y := (pow_dvd_pow 2 (Nat.le_succ i)).trans h
    rw [Function.iterate_succ_apply', ih h1]
    obtain ⟨r, hr⟩ := h
    have e1 : y / 2 ^ i = 2 * r :=
      Nat.div_eq_of_eq_mul_left (by positivity) (by rw [hr, pow_succ]; ring)
    have e2 : y / 2 ^ (i + 1) = r := Nat.div_eq_of_eq_mul_left (by positivity) (by rw [hr]; ring)
    rw [e1, collatzT_of_even (by omega), e2]
    omega

/-- The odd phase: `T^i n + 1 = 2^(k-i) 3^i W` for `n + 1 = 2^k W`. -/
theorem T_iter_odd {n k W : ℕ} (hW : 1 ≤ W) (hn : n + 1 = 2 ^ k * W) :
    ∀ i : ℕ, i ≤ k → collatzT^[i] n + 1 = 2 ^ (k - i) * 3 ^ i * W := by
  intro i
  induction i with
  | zero => intro _; simpa using hn
  | succ i ih =>
    intro hi
    have h1 := ih (by omega)
    obtain ⟨e, he⟩ : ∃ e, k - i = e + 1 := ⟨k - i - 1, by omega⟩
    have hW0 : 0 < W := hW
    have hP : 1 ≤ 2 ^ e * 3 ^ i * W := Nat.one_le_iff_ne_zero.mpr (by positivity)
    have h2 : collatzT^[i] n + 1 = 2 * (2 ^ e * 3 ^ i * W) := by
      rw [h1, he, pow_succ]; ring
    rw [Function.iterate_succ_apply', collatzT_of_odd (by omega)]
    have : k - (i + 1) = e := by omega
    rw [this]
    have h3 : (3 * collatzT^[i] n + 1) / 2 + 1 = 3 * (2 ^ e * 3 ^ i * W) := by omega
    rw [h3]; ring

/-- The decomposition of an odd `n`. -/
theorem odd_decomp {n : ℕ} (hn : Odd n) :
    ∃ a b q : ℕ, Nat.Coprime q 6 ∧ n + 1 = 2 ^ (a + 1) * (3 ^ b * q) ∧
      burstAddr n = (a + 1 + b, q) := by
  obtain ⟨c, rfl⟩ := hn
  obtain ⟨a, b, q, hq, hc⟩ := exists_decomp (show c + 1 ≠ 0 by omega)
  have h1 : 2 * c + 1 + 1 = 2 ^ (a + 1) * (3 ^ b * q) := by
    rw [show 2 * c + 1 + 1 = 2 * (c + 1) by ring, hc]; ring
  refine ⟨a, b, q, hq, h1, ?_⟩
  rw [burstAddr_eq, h1, show 2 ^ (a + 1) * (3 ^ b * q) = 2 ^ (a + 1) * 3 ^ b * q by ring,
    addr_eq _ _ _ hq]

/-- The step `N = 3^j q - 1`, `m = oddPart N` after the odd phase. -/
theorem odd_next {n a b q : ℕ} (hq : Nat.Coprime q 6) (h1 : n + 1 = 2 ^ (a + 1) * (3 ^ b * q)) :
    collatzT^[a + 1] n = 3 ^ (a + 1 + b) * q - 1 := by
  have hW : 1 ≤ 3 ^ b * q := by
    have := (coprime_six_mod hq).1
    have hq0 : 0 < q := by omega
    exact Nat.one_le_iff_ne_zero.mpr (by positivity)
  have h2 := T_iter_odd hW h1 (a + 1) le_rfl
  rw [Nat.sub_self, pow_zero, one_mul] at h2
  have : 3 ^ (a + 1) * (3 ^ b * q) = 3 ^ (a + 1 + b) * q := by ring
  omega

theorem N_facts {j q : ℕ} (hj : 1 ≤ j) (hq : Nat.Coprime q 6) :
    2 ∣ 3 ^ j * q - 1 ∧ 3 ^ j * q - 1 ≠ 0 := by
  have h3 := three_pow_mul_ge (v := q) hj (by have := (coprime_six_mod hq).1; omega)
  have := three_pow_mul_odd j q (coprime_six_mod hq).1
  omega

/-- From `n`, the orbit reaches `m = oddPart N` in `a + 1 + d` steps. -/
theorem orbit_to_next {n a b q : ℕ} (hq : Nat.Coprime q 6)
    (h1 : n + 1 = 2 ^ (a + 1) * (3 ^ b * q)) :
    collatzT^[a + 1 + padicValNat 2 (3 ^ (a + 1 + b) * q - 1)] n =
      oddPart (3 ^ (a + 1 + b) * q - 1) := by
  have hN := N_facts (j := a + 1 + b) (by omega) hq
  rw [add_comm, Function.iterate_add_apply, odd_next hq h1]
  rw [T_iter_even _ _ pow_padicValNat_dvd]
  rfl

/-- Claim B: termination of the address gives a shortcut orbit to `1`. -/
theorem reaches_of_Q : ∀ k n : ℕ, Odd n → burstSucc^[k] (burstAddr n) = (1, 1) →
    ReachesOne collatzT n := by
  intro k
  induction k with
  | zero =>
    intro n hn h
    have := burstAddr_eq_origin hn h
    subst this
    exact ⟨0, rfl⟩
  | succ k ih =>
    intro n hn h
    obtain ⟨a, b, q, hq, h1, h2⟩ := odd_decomp hn
    have hN := N_facts (j := a + 1 + b) (by omega) hq
    have hm : Odd (oddPart (3 ^ (a + 1 + b) * q - 1)) := oddPart_odd hN.2
    have hs : burstSucc (burstAddr n) = burstAddr (oddPart (3 ^ (a + 1 + b) * q - 1)) := by
      rw [h2]; rfl
    rw [Function.iterate_succ_apply, hs] at h
    obtain ⟨t, ht⟩ := ih _ hm h
    refine ⟨t + (a + 1 + padicValNat 2 (3 ^ (a + 1 + b) * q - 1)), ?_⟩
    rw [Function.iterate_add_apply, orbit_to_next hq h1]
    exact ht

/-- Claim A: a shortcut orbit to `1` gives termination of the address. -/
theorem Q_of_reaches : ∀ t n : ℕ, Odd n → collatzT^[t] n = 1 → Terminates (burstAddr n) := by
  intro t
  induction t using Nat.strong_induction_on with
  | _ t ih =>
    intro n hn ht
    by_cases hn1 : n = 1
    · subst hn1; rw [burstAddr_one]; exact terminates_origin
    obtain ⟨a, b, q, hq, h1, h2⟩ := odd_decomp hn
    set N := 3 ^ (a + 1 + b) * q - 1 with hNdef
    have hN := N_facts (j := a + 1 + b) (by omega) hq
    set d := padicValNat 2 N with hd
    have hW : 1 ≤ 3 ^ b * q := by
      have := (coprime_six_mod hq).1
      have hq0 : 0 < q := by omega
      exact Nat.one_le_iff_ne_zero.mpr (by positivity)
    have hnext := orbit_to_next hq h1
    have hTk := odd_next hq h1
    -- the orbit avoids 1 before `a + 1 + d` steps
    have havoid : ∀ i, i < a + 1 + d → collatzT^[i] n ≠ 1 := by
      intro i hi h1i
      by_cases hik : i < a + 1
      · have h3 := T_iter_odd hW h1 i (by omega)
        rw [h1i] at h3
        have h4 : 2 ≤ 2 ^ (a + 1 - i) := by
          calc 2 = 2 ^ 1 := by norm_num
            _ ≤ _ := Nat.pow_le_pow_right (by norm_num) (by omega)
        have hq0 : 0 < q := by have := (coprime_six_mod hq).1; omega
        have h5 : 1 ≤ 3 ^ i * (3 ^ b * q) := Nat.one_le_iff_ne_zero.mpr (by positivity)
        have h6 : 2 ^ (a + 1 - i) * (3 ^ i * (3 ^ b * q)) = 2 := by
          rw [← mul_assoc]; omega
        have h7 : 3 ^ i * (3 ^ b * q) = 1 := by nlinarith
        have h8 : i = 0 := by
          by_contra hi0
          have : 3 ^ 1 ≤ 3 ^ i := Nat.pow_le_pow_right (by norm_num) (by omega)
          nlinarith [Nat.pos_of_ne_zero (show 3 ^ b * q ≠ 0 by omega)]
        subst h8
        exact hn1 (by simpa using h1i)
      · obtain ⟨i', rfl⟩ : ∃ i', i = i' + (a + 1) := ⟨i - (a + 1), by omega⟩
        have hi' : i' < d := by omega
        rw [Function.iterate_add_apply, hTk] at h1i
        have hdvd : 2 ^ (i' + 1) ∣ N :=
          (pow_dvd_pow 2 (by omega : i' + 1 ≤ d)).trans pow_padicValNat_dvd
        rw [T_iter_even _ _ ((pow_dvd_pow 2 (Nat.le_succ i')).trans hdvd)] at h1i
        obtain ⟨r, hr⟩ := hdvd
        have e1 : N / 2 ^ i' = 2 * r :=
          Nat.div_eq_of_eq_mul_left (by positivity) (by rw [hr, pow_succ]; ring)
        rw [e1] at h1i
        omega
    have htk : a + 1 + d ≤ t := by
      by_contra hc
      exact havoid t (by omega) ht
    obtain ⟨t', rfl⟩ : ∃ t', t = t' + (a + 1 + d) := ⟨t - (a + 1 + d), by omega⟩
    rw [Function.iterate_add_apply, hnext] at ht
    have hm : Odd (oddPart N) := oddPart_odd hN.2
    have := ih t' (by omega) _ hm ht
    have hs : burstSucc (burstAddr n) = burstAddr (oddPart N) := by
      rw [h2]; rfl
    rw [terminates_succ, hs]
    exact this

/-- Termination of every state is the Collatz conjecture (shortcut form). -/
theorem collatz_bridge : (∀ x : State, Terminates x.1) ↔ CollatzConjectureT := by
  constructor
  · intro hall n hn
    obtain ⟨e, n', hn', rfl⟩ := Nat.exists_eq_pow_mul_and_not_dvd (show n ≠ 0 by omega) 2
      (by norm_num)
    have hodd : Odd n' := Nat.odd_iff.mpr (by omega)
    have he : collatzT^[e] (2 ^ e * n') = n' := by
      rw [T_iter_even _ _ (dvd_mul_right _ _), Nat.mul_div_cancel_left _ (by positivity : 0 < 2 ^ e)]
    by_cases h1 : n' = 1
    · exact ⟨e, by rw [he, h1]⟩
    · have hv := burstAddr_mem hodd
      have hne : burstAddr n' ≠ (1, 1) := fun h => h1 (burstAddr_eq_origin hodd h)
      obtain ⟨k, hk⟩ := hall ⟨burstAddr n', hv.1, hv.2.1, hv.2.2, hne⟩
      obtain ⟨t, ht⟩ := reaches_of_Q k n' hodd hk
      exact ⟨t + e, by rw [Function.iterate_add_apply, he]; exact ht⟩
  · intro hC x
    obtain ⟨⟨j, v⟩, hj, hv, hcop, hne⟩ := x
    simp only at hj hv hcop
    have hrank : 1 ≤ 2 ^ j * v := Nat.one_le_iff_ne_zero.mpr (by positivity)
    have hodd : Odd (2 ^ j * v - 1) := by
      have h2 : 2 ∣ 2 ^ j := dvd_pow_self 2 (by omega)
      have h3 := (coprime_six_mod hcop).1
      obtain ⟨u, hu⟩ := h2
      rw [Nat.odd_iff]
      have : 2 ^ j * v = 2 * (u * v) := by rw [hu]; ring
      omega
    have hadd : burstAddr (2 ^ j * v - 1) = (j, v) := by
      rw [burstAddr_eq, Nat.sub_add_cancel hrank,
        show 2 ^ j * v = 2 ^ j * 3 ^ 0 * v by ring, addr_eq _ _ _ hcop]
      simp
    obtain ⟨t, ht⟩ := hC (2 ^ j * v - 1) (by
      have h3 := (coprime_six_mod hcop).1
      have : 2 ≤ 2 ^ j * v := by
        calc 2 = 2 ^ 1 * 1 := by norm_num
          _ ≤ 2 ^ j * v := Nat.mul_le_mul (Nat.pow_le_pow_right (by norm_num) hj) hv
      omega)
    have := Q_of_reaches t _ hodd ht
    rwa [hadd] at this

theorem finiteStages_holds : finiteStages := by
  intro J
  obtain ⟨h0, hs, -, hH, hid, -⟩ := bSeq_nonneg_summable moment_holds.1 J
  exact ⟨h0, hs, hH, hid⟩

theorem eq_zero_of_tsum_zero {f : State → ℝ} (hs : Summable f) (h0 : ∀ y, 0 ≤ f y)
    (h : ∑' y, f y = 0) : f = 0 :=
  (hasSum_zero_iff_of_nonneg h0).mp (h ▸ hs.hasSum)

theorem indicator_summable : Summable (fun y : State =>
    {y : State | ¬ Terminates y.1}.indicator source y) :=
  Summable.of_nonneg_of_le (fun y => Set.indicator_nonneg (fun x _ => source_nonneg x) y)
    (fun y => Set.indicator_le_self' (fun x _ => source_nonneg x) y) source_summable

theorem residualLimit_holds : residualLimit := by
  have hmom := moment_holds.1
  have hb0 : ∀ x, 0 ≤ pushMap Phiinf source x :=
    fun x => pushMap_nonneg _ (fun y => source_nonneg y) x
  have hbs := (pushMap_summable Phiinf (fun y => source_nonneg y) source_summable).1
  refine ⟨pushMap Phiinf source, hb0, hbs, limit_tendsto hmom, limit_mass, ?_⟩
  rw [← collatz_bridge]
  have hind0 : ∀ y : State, 0 ≤ {y : State | ¬ Terminates y.1}.indicator source y :=
    fun y => Set.indicator_nonneg (fun x _ => source_nonneg x) y
  constructor
  · intro h0 x
    by_contra ht
    have hsum : ∑' y : State, {y : State | ¬ Terminates y.1}.indicator source y = 0 := by
      rw [← limit_mass, h0]; simp
    have := congrFun (eq_zero_of_tsum_zero indicator_summable hind0 hsum) x
    rw [Set.indicator_of_mem (show x ∈ {y : State | ¬ Terminates y.1} from ht)] at this
    exact (source_pos x).ne' this
  · intro hall
    have hsum : ∑' y : State, {y : State | ¬ Terminates y.1}.indicator source y = 0 := by
      have : ∀ y : State, {y : State | ¬ Terminates y.1}.indicator source y = 0 := fun y =>
        Set.indicator_of_notMem (show y ∉ {y : State | ¬ Terminates y.1} from fun h => h (hall y)) _
      simp [this]
    have h2 : ∑' x, pushMap Phiinf source x = 0 := by rw [limit_mass, hsum]
    exact eq_zero_of_tsum_zero hbs hb0 h2

theorem claim : statement :=
  ⟨finiteStages_holds, moment_holds, residualLimit_holds⟩

end Collatz.L5250
