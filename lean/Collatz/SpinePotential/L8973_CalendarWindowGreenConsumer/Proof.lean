/-
Collatz/SpinePotential/L8973_CalendarWindowGreenConsumer/Proof.lean -- proof
of claim L8973.

Wiki claim: wiki/theory/spine_potential/L8973_calendar_window_green_consumer
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Window times: `retR^[j] m = T^(tau_j(m)) m`, `tau` is strictly
  increasing, and `lambda` is multiplicative along the orbit, so the
  coefficient of the next window start is the coefficient of the
  current one times `r` of the current endpoint (`wt_succ`).
* The measures are sums over the pairs `(m, j)`; pushing a weight
  through the endpoint map gives `tsum_AL_mul`, hence the pointwise
  calendar identity `GA_L + v = A_L + B_L` in `ℝ≥0∞` (`per_source`,
  `calendar_ennreal`) and the mass identity (`sum_identity`); `G^j v`
  is computed in closed form (`opGE_iter`) and `Gtot` is the sum of all
  window coefficients (`gtot_eq`), the supremum of the masses of `A_L`
  (`tsum_le_of_pairs`).
* `v` is summable by counting the multiples of `3^i` (`summable_two_pow_div`),
  and `A_L`, `B_L`, `GA_L` are finite (`tsum_AL_ne_top`, `tsum_BL_ne_top`,
  `tsum_GA_ne_top`) using `r(x) <= (x+1)^(3/16)` (`rWeight_le`).
* The pointwise core payment: a visit of `m` to an endpoint `x` has
  coefficient at most `x/m` (carry identity of L13350), and returns to
  a periodic endpoint contract by `3x/(3x+1)` (`lam_return_le`,
  `visits_le`), so `A_L(x)` is bounded independently of `L` (`AL_le`).
* The drift hypothesis bounds the mass outside the finite core
  (`rest_mass_bound`, over the size bands `bandE`), so `Gtot` is finite.
* The sampled mass consumer: with `Gtot` finite, `lambda_(tau_j(m)) <=
  (C/v(m))^4`; on a distinct prefix the largest sampled state `X`
  satisfies a polynomial bound by the carry bound of L13350, the window
  count and `log_2(X+1) <= 8 sqrt X` (`exc_sample`); every state of the
  prefix lies in a window started at a sampled state (`exc_window`),
  the orbit repeats, and the bound passes to all times (`exc_all`,
  `excConsumer_holds`); a bounded orbit does not diverge
  (`noDivergent_of_exc`).
* The absolute supplier: the product identity of L8972 turns the
  hypothesis into the drift (`exists_drift_of_absolute`) and bounds the
  payment of every window started in a band (`band_P_bound`); the
  ordinary times partition into windows (`green_le`), so `M` is finite
  (`absoluteConsumer_holds`).
-/
import Collatz.SpinePotential.L8973_CalendarWindowGreenConsumer.Statement
import Collatz.SpinePotential.L8972_SizeWindowWalshIdentity.Proof
import Collatz.SpinePotential.L13350_DistinctPrefixCarryBound.Proof

namespace Collatz.L8973

open Collatz.L8972

/-! ## The window times -/

theorem ite_yes {α : Type} {P : Prop} [Decidable P] {a b : α} (h : P) :
    (if P then a else b) = a := by simp [h]

theorem ite_no {α : Type} {P : Prop} [Decidable P] {a b : α} (h : ¬ P) :
    (if P then a else b) = b := by simp [h]

theorem iter_add (a b m : ℕ) :
    collatzT^[a + b] m = collatzT^[b] (collatzT^[a] m) := by
  rw [add_comm, Function.iterate_add_apply]

theorem lam_zero (x : ℕ) : lam 0 x = 1 := by
  simp [lam, oddSteps]

theorem lam_add (a b m : ℕ) :
    lam (a + b) m = lam a m * lam b (collatzT^[a] m) := by
  induction b with
  | zero => simp [lam_zero]
  | succ b ih =>
    rw [← add_assoc, lam_succ, ih, lam_succ, iter_add]
    ring

theorem lam_pos (t x : ℕ) : 0 < lam t x := by
  unfold lam; positivity

theorem lam_le_pow (t x : ℕ) : lam t x ≤ (3 / 2 : ℝ) ^ t := by
  induction t with
  | zero => simp [lam_zero]
  | succ t ih =>
    rw [lam_succ, pow_succ]
    have h1 := lam_pos t x
    have h2 : (0 : ℝ) < (3 / 2) ^ t := by positivity
    split_ifs <;> nlinarith

theorem vW_pos (x : ℕ) : 0 < vW x := by
  unfold vW; positivity

theorem ell_pos (x : ℕ) : 1 ≤ ell x := le_max_left _ _

theorem tau_succ_ge (m j : ℕ) : tau m j + 1 ≤ tau m (j + 1) := by
  simp only [tau]
  have := ell_pos (retR^[j] m)
  omega

theorem tau_strictMono (m : ℕ) : StrictMono (tau m) :=
  strictMono_nat_of_lt_succ fun j => tau_succ_ge m j

theorem le_tau (m j : ℕ) : j ≤ tau m j := by
  induction j with
  | zero => exact le_refl _
  | succ j ih => have := tau_succ_ge m j; omega

theorem retR_iter_eq (m j : ℕ) : retR^[j] m = collatzT^[tau m j] m := by
  induction j with
  | zero => simp [tau]
  | succ j ih =>
    have h : tau m (j + 1) = tau m j + ell (collatzT^[tau m j] m) := by
      simp only [tau]; rw [ih]
    rw [Function.iterate_succ_apply', ih, h, iter_add]
    rfl

theorem retR_iter_pos {m : ℕ} (hm : 0 < m) (j : ℕ) : 0 < retR^[j] m := by
  rw [retR_iter_eq]; exact iterate_pos _ hm

theorem lam_tau_succ (m j : ℕ) :
    lam (tau m (j + 1)) m = lam (tau m j) m * lam (ell (retR^[j] m)) (retR^[j] m) := by
  have h : tau m (j + 1) = tau m j + ell (retR^[j] m) := rfl
  rw [h, lam_add, ← retR_iter_eq]

/-! ## The window coefficients -/

/-- The coefficient `v(m) lambda_(tau_j(m))(m)^s` of the `j`-th window start of
`m`, as an `ℝ≥0∞` value. -/
noncomputable def wt (m j : ℕ) : ENNReal :=
  ENNReal.ofReal (vW m * lam (tau m j) m ^ s)

theorem wt_zero (m : ℕ) : wt m 0 = ENNReal.ofReal (vW m) := by
  simp [wt, tau, lam_zero]

theorem wt_succ (m j : ℕ) :
    wt m (j + 1) = wt m j * ENNReal.ofReal (rWeight (retR^[j] m)) := by
  unfold wt rWeight
  rw [lam_tau_succ, Real.mul_rpow (lam_pos _ _).le (lam_pos _ _).le,
    ← ENNReal.ofReal_mul (mul_nonneg (vW_pos m).le (Real.rpow_nonneg (lam_pos _ _).le _))]
  congr 1
  ring

/-! ## Pushforward sums over the positive integers -/

theorem tsum_pnat_ite (c : ℕ) (hc : 0 < c) (g : ℕ → ENNReal) :
    ∑' x : ℕ+, (if c = (x : ℕ) then g x else 0) = g c := by
  rw [tsum_eq_single ⟨c, hc⟩]
  · simp
  · intro b hb
    have : c ≠ (b : ℕ) := fun h => hb (PNat.eq h.symm)
    simp [this]

theorem tsum_push {ι : Type} (c : ι → ℕ) (hc : ∀ i, 0 < c i) (w : ι → ENNReal)
    (g : ℕ → ENNReal) :
    ∑' x : ℕ+, g x * ∑' i, (if c i = (x : ℕ) then w i else 0) = ∑' i, g (c i) * w i := by
  simp_rw [← ENNReal.tsum_mul_left]
  rw [ENNReal.tsum_comm]
  refine tsum_congr fun i => ?_
  have h : ∀ x : ℕ+, g x * (if c i = (x : ℕ) then w i else 0) =
      if c i = (x : ℕ) then g (c i) * w i else 0 := by
    intro x
    split_ifs with h
    · rw [← h]
    · simp
  simp_rw [h]
  exact tsum_pnat_ite (c i) (hc i) (fun _ => g (c i) * w i)

/-! ## Conditional-sum bookkeeping -/

theorem ite_nest (A B C : Prop) [Decidable A] [Decidable B] [Decidable C] (W : ENNReal) :
    (if A ∧ B ∧ C then W else 0) = if C then (if A ∧ B then W else 0) else 0 := by
  by_cases hA : A <;> by_cases hB : B <;> by_cases hC : C <;> simp [hA, hB, hC]

theorem ite_swap (A C : Prop) [Decidable A] [Decidable C] (W : ENNReal) :
    (if C then (if A then W else 0) else 0) = if A ∧ C then W else 0 := by
  by_cases hA : A <;> by_cases hC : C <;> simp [hA, hC]

theorem ite_split (A A' B P : Prop) [Decidable A] [Decidable A'] [Decidable B] [Decidable P]
    (W : ENNReal) (h1 : A' → A) (h2 : B ↔ ¬A') :
    (if A ∧ P then W else 0) = (if A' ∧ P then W else 0) + (if A ∧ B ∧ P then W else 0) := by
  by_cases hA : A <;> by_cases hA' : A' <;> by_cases hB : B <;> by_cases hP : P <;>
    simp [hA, hA', hB, hP] <;> tauto

/-! ## The measures as sums over the pairs `(m, j)` -/

/-- The point `R^j(m)` of the pair `(m, j)`. -/
def pt (p : ℕ+ × ℕ) : ℕ := retR^[p.2] p.1

theorem pt_pos (p : ℕ+ × ℕ) : 0 < pt p := retR_iter_pos p.1.pos p.2

/-- The coefficient of `(m, j)` if its window start is included. -/
noncomputable def pairW (L : ℕ) (p : ℕ+ × ℕ) : ENNReal :=
  if tau p.1 p.2 ≤ L then wt p.1 p.2 else 0

theorem AL_eq (L : ℕ) (x : ℕ+) :
    AL L x = ∑' p : ℕ+ × ℕ, if pt p = (x : ℕ) then pairW L p else 0 := by
  have e : ∑' p : ℕ+ × ℕ, (if pt p = (x : ℕ) then pairW L p else 0) =
      ∑' m : ℕ+, ∑' j : ℕ, if pt (m, j) = (x : ℕ) then pairW L (m, j) else 0 :=
    ENNReal.tsum_prod (f := fun m j => if pt (m, j) = (x : ℕ) then pairW L (m, j) else 0)
  rw [e]
  unfold AL
  refine tsum_congr fun m => tsum_congr fun j => ?_
  simp only [pt, pairW, wt]
  by_cases h : tau m j ≤ L <;> simp [h]

theorem tsum_AL_mul (L : ℕ) (g : ℕ → ENNReal) :
    ∑' x : ℕ+, g x * AL L x = ∑' p : ℕ+ × ℕ, g (pt p) * pairW L p := by
  simp_rw [AL_eq]
  exact tsum_push pt pt_pos (pairW L) g

/-- The point `R^(j+1)(m)` of the pair `(m, j)`. -/
def pt' (p : ℕ+ × ℕ) : ℕ := retR^[p.2 + 1] p.1

theorem pt'_pos (p : ℕ+ × ℕ) : 0 < pt' p := retR_iter_pos p.1.pos (p.2 + 1)

/-- The coefficient of the endpoint `R^(j+1)(m)` of `(m, j)` if `j` is the
last included start. -/
noncomputable def pairB (L : ℕ) (p : ℕ+ × ℕ) : ENNReal :=
  if tau p.1 p.2 ≤ L ∧ L < tau p.1 (p.2 + 1) then wt p.1 (p.2 + 1) else 0

theorem BL_eq (L : ℕ) (x : ℕ+) :
    BL L x = ∑' p : ℕ+ × ℕ, if pt' p = (x : ℕ) then pairB L p else 0 := by
  have e : ∑' p : ℕ+ × ℕ, (if pt' p = (x : ℕ) then pairB L p else 0) =
      ∑' m : ℕ+, ∑' j : ℕ, if pt' (m, j) = (x : ℕ) then pairB L (m, j) else 0 :=
    ENNReal.tsum_prod (f := fun (m : ℕ+) (j : ℕ) => if pt' (m, j) = (x : ℕ) then pairB L (m, j) else 0)
  rw [e]
  unfold BL
  refine tsum_congr fun m => tsum_congr fun j => ?_
  simp only [pt', pairB, wt]
  exact ite_nest _ _ _ _

theorem tsum_BL (L : ℕ) : ∑' x : ℕ+, BL L x = ∑' p : ℕ+ × ℕ, pairB L p := by
  have := tsum_push pt' pt'_pos (pairB L) (fun _ => 1)
  simp only [one_mul] at this
  rw [← this]
  exact tsum_congr fun x => by rw [BL_eq]

theorem tsum_AL (L : ℕ) : ∑' x : ℕ+, AL L x = ∑' p : ℕ+ × ℕ, pairW L p := by
  have := tsum_AL_mul L (fun _ => 1)
  simpa using this

theorem GA_eq (L : ℕ) (y : ℕ+) :
    opGE (AL L) y = ∑' p : ℕ+ × ℕ,
      if tau p.1 p.2 ≤ L ∧ pt' p = (y : ℕ) then wt p.1 (p.2 + 1) else 0 := by
  have h1 : opGE (AL L) y = ∑' x : ℕ+,
      (if retR x = (y : ℕ) then ENNReal.ofReal (rWeight x) else 0) * AL L x := by
    unfold opGE
    refine tsum_congr fun x => ?_
    by_cases h : retR x = (y : ℕ) <;> simp [h]
  rw [h1]
  refine (tsum_AL_mul L (fun n : ℕ => if retR n = (y : ℕ) then ENNReal.ofReal (rWeight n)
    else 0)).trans ?_
  refine tsum_congr fun p => ?_
  show ((if retR (pt p) = (y : ℕ) then ENNReal.ofReal (rWeight (pt p)) else 0) * pairW L p) =
    if tau p.1 p.2 ≤ L ∧ pt' p = (y : ℕ) then wt p.1 (p.2 + 1) else 0
  have hr : retR (pt p) = pt' p := (Function.iterate_succ_apply' retR p.2 p.1).symm
  have hw : wt p.1 (p.2 + 1) = wt p.1 p.2 * ENNReal.ofReal (rWeight (pt p)) := wt_succ _ _
  rw [hw]
  unfold pairW
  by_cases h1 : tau p.1 p.2 ≤ L <;> by_cases h2 : pt' p = (y : ℕ)
  · have h2' : retR (pt p) = (y : ℕ) := by rw [hr]; exact h2
    simp [h1, h2, h2', mul_comm]
  · have h2' : ¬ retR (pt p) = (y : ℕ) := by rw [hr]; exact h2
    simp [h1, h2, h2']
  · simp [h1]
  · simp [h1]

theorem per_source (L : ℕ) (m y : ℕ+) :
    (∑' j : ℕ, if tau m j ≤ L ∧ retR^[j + 1] m = (y : ℕ) then wt m (j + 1) else 0) +
        (if (m : ℕ) = (y : ℕ) then wt m 0 else 0) =
      (∑' j : ℕ, if tau m j ≤ L ∧ retR^[j] m = (y : ℕ) then wt m j else 0) +
        ∑' j : ℕ, if tau m j ≤ L ∧ L < tau m (j + 1) ∧ retR^[j + 1] m = (y : ℕ)
          then wt m (j + 1) else 0 := by
  rw [tsum_eq_zero_add' (f := fun j => if tau m j ≤ L ∧ retR^[j] m = (y : ℕ) then wt m j else 0)
    ENNReal.summable]
  have hsplit : (∑' j : ℕ, if tau m j ≤ L ∧ retR^[j + 1] m = (y : ℕ) then wt m (j + 1) else 0) =
      (∑' j : ℕ, if tau m (j + 1) ≤ L ∧ retR^[j + 1] m = (y : ℕ) then wt m (j + 1) else 0) +
        ∑' j : ℕ, if tau m j ≤ L ∧ L < tau m (j + 1) ∧ retR^[j + 1] m = (y : ℕ)
          then wt m (j + 1) else 0 := by
    rw [← ENNReal.tsum_add]
    refine tsum_congr fun j => ?_
    have := tau_succ_ge m j
    exact ite_split (tau m j ≤ L) (tau m (j + 1) ≤ L) (L < tau m (j + 1))
      (retR^[j + 1] m = (y : ℕ)) _ (fun h => by omega) (by omega)
  rw [hsplit]
  simp only [tau, Function.iterate_zero, id_eq, zero_le, true_and]
  ring

theorem calendar_ennreal (L : ℕ) (y : ℕ+) :
    opGE (AL L) y + ENNReal.ofReal (vW y) = AL L y + BL L y := by
  have hv : ENNReal.ofReal (vW y) = ∑' m : ℕ+, if (m : ℕ) = (y : ℕ) then wt m 0 else 0 := by
    rw [tsum_eq_single y]
    · simp [wt_zero]
    · intro b hb
      have : (b : ℕ) ≠ (y : ℕ) := fun h => hb (PNat.eq h)
      simp [this]
  rw [GA_eq, hv, AL_eq, BL_eq]
  rw [ENNReal.tsum_prod (f := fun (m : ℕ+) (j : ℕ) => if tau m j ≤ L ∧ pt' (m, j) = (y : ℕ)
      then wt m (j + 1) else 0),
    ENNReal.tsum_prod (f := fun (m : ℕ+) (j : ℕ) =>
      if pt (m, j) = (y : ℕ) then pairW L (m, j) else 0),
    ENNReal.tsum_prod (f := fun (m : ℕ+) (j : ℕ) =>
      if pt' (m, j) = (y : ℕ) then pairB L (m, j) else 0)]
  rw [← ENNReal.tsum_add, ← ENNReal.tsum_add]
  refine tsum_congr fun m => ?_
  have e1 : ∀ b : ℕ, (if pt (m, b) = (y : ℕ) then pairW L (m, b) else 0) =
      if tau m b ≤ L ∧ retR^[b] m = (y : ℕ) then wt m b else 0 := fun b => by
    simp only [pt, pairW]
    exact ite_swap _ _ _
  have e2 : ∀ b : ℕ, (if pt' (m, b) = (y : ℕ) then pairB L (m, b) else 0) =
      if tau m b ≤ L ∧ L < tau m (b + 1) ∧ retR^[b + 1] m = (y : ℕ) then wt m (b + 1)
      else 0 := fun b => by
    simp only [pt', pairB]
    exact (ite_nest _ _ _ _).symm
  rw [tsum_congr e1, tsum_congr e2]
  exact per_source L m y

theorem retR_pos {x : ℕ} (hx : 0 < x) : 0 < retR x := iterate_pos _ hx

theorem opGE_apply (a : ℕ+ → ENNReal) (y : ℕ+) :
    opGE a y = ∑' x : ℕ+, if retR x = (y : ℕ) then ENNReal.ofReal (rWeight x) * a x else 0 :=
  rfl

theorem tsum_opGE (a : ℕ+ → ENNReal) :
    ∑' y : ℕ+, opGE a y = ∑' x : ℕ+, ENNReal.ofReal (rWeight x) * a x := by
  unfold opGE
  rw [ENNReal.tsum_comm]
  refine tsum_congr fun x => ?_
  exact tsum_pnat_ite (retR x) (retR_pos x.pos) (fun _ => ENNReal.ofReal (rWeight x) * a x)

theorem sum_identity (L : ℕ) :
    ∑' x : ℕ+, ENNReal.ofReal (rWeight x) * AL L x + ∑' y : ℕ+, ENNReal.ofReal (vW y) =
      ∑' x : ℕ+, AL L x + ∑' x : ℕ+, BL L x := by
  rw [← tsum_opGE, ← ENNReal.tsum_add, ← ENNReal.tsum_add]
  exact tsum_congr fun y => calendar_ennreal L y

theorem vE_eq (y : ℕ+) :
    ENNReal.ofReal (vW y) = ∑' m : ℕ+, if (m : ℕ) = (y : ℕ) then wt m 0 else 0 := by
  rw [tsum_eq_single y]
  · simp [wt_zero]
  · intro b hb
    have : (b : ℕ) ≠ (y : ℕ) := fun h => hb (PNat.eq h)
    simp [this]

theorem opGE_iter (j : ℕ) (y : ℕ+) :
    (opGE^[j] (fun x : ℕ+ => ENNReal.ofReal (vW x))) y =
      ∑' m : ℕ+, if retR^[j] (m : ℕ) = (y : ℕ) then wt m j else 0 := by
  induction j generalizing y with
  | zero =>
    rw [Function.iterate_zero, id_eq, vE_eq]
    simp
  | succ j ih =>
    rw [Function.iterate_succ_apply']
    have h1 : opGE (opGE^[j] (fun x : ℕ+ => ENNReal.ofReal (vW x))) y = ∑' x : ℕ+,
        (if retR x = (y : ℕ) then ENNReal.ofReal (rWeight x) else 0) *
          ∑' m : ℕ+, (if retR^[j] (m : ℕ) = (x : ℕ) then wt m j else 0) := by
      rw [opGE_apply]
      refine tsum_congr fun x => ?_
      rw [ih x]
      by_cases h : retR x = (y : ℕ) <;> simp [h]
    rw [h1]
    refine (tsum_push (fun m : ℕ+ => retR^[j] (m : ℕ)) (fun m => retR_iter_pos m.pos j)
      (fun m => wt m j)
      (fun n : ℕ => if retR n = (y : ℕ) then ENNReal.ofReal (rWeight n) else 0)).trans ?_
    refine tsum_congr fun m => ?_
    have hr : retR (retR^[j] (m : ℕ)) = retR^[j + 1] (m : ℕ) :=
      (Function.iterate_succ_apply' retR j m).symm
    have hw : wt m (j + 1) = wt m j * ENNReal.ofReal (rWeight (retR^[j] (m : ℕ))) := wt_succ _ _
    show (if retR (retR^[j] (m : ℕ)) = (y : ℕ) then ENNReal.ofReal (rWeight (retR^[j] (m : ℕ)))
      else 0) * wt m j = if retR^[j + 1] (m : ℕ) = (y : ℕ) then wt m (j + 1) else 0
    rw [hw]
    by_cases h : retR^[j + 1] (m : ℕ) = (y : ℕ)
    · have h' : retR (retR^[j] (m : ℕ)) = (y : ℕ) := by rw [hr]; exact h
      simp only [h, h', ↓reduceIte]
      exact mul_comm _ _
    · have h' : ¬ retR (retR^[j] (m : ℕ)) = (y : ℕ) := by rw [hr]; exact h
      simp only [h, h', ↓reduceIte, zero_mul]

theorem gtot_eq : gtot = ∑' p : ℕ+ × ℕ, wt p.1 p.2 := by
  unfold gtot
  simp_rw [opGE_iter]
  have h1 : ∀ j : ℕ, ∑' y : ℕ+, ∑' m : ℕ+, (if retR^[j] (m : ℕ) = (y : ℕ) then wt m j else 0) =
      ∑' m : ℕ+, wt m j := by
    intro j
    rw [ENNReal.tsum_comm]
    exact tsum_congr fun m => tsum_pnat_ite (retR^[j] (m : ℕ)) (retR_iter_pos m.pos j)
      (fun _ => wt m j)
  simp_rw [h1]
  rw [ENNReal.tsum_comm]
  exact (ENNReal.tsum_prod (f := fun (m : ℕ+) (j : ℕ) => wt m j)).symm

theorem tsum_le_of_pairs (f : ℕ+ × ℕ → ENNReal) (K : ENNReal)
    (h : ∀ L : ℕ, ∑' p : ℕ+ × ℕ, (if tau p.1 p.2 ≤ L then f p else 0) ≤ K) :
    ∑' p : ℕ+ × ℕ, f p ≤ K := by
  rw [ENNReal.tsum_eq_iSup_sum]
  refine iSup_le fun s => ?_
  refine le_trans ?_ (h (s.sup fun p => tau p.1 p.2))
  refine le_trans (Finset.sum_le_sum fun p hp => ?_)
    (ENNReal.sum_le_tsum (f := fun p : ℕ+ × ℕ =>
      if tau p.1 p.2 ≤ (s.sup fun p => tau p.1 p.2) then f p else 0) s)
  have := Finset.le_sup (f := fun p : ℕ+ × ℕ => tau p.1 p.2) hp
  simp [this]

theorem gtot_le (K : ENNReal) (h : ∀ L : ℕ, ∑' p : ℕ+ × ℕ, pairW L p ≤ K) : gtot ≤ K := by
  rw [gtot_eq]
  exact tsum_le_of_pairs _ K h

theorem wt_le_gtot (m : ℕ+) (j : ℕ) : wt m j ≤ gtot := by
  rw [gtot_eq]
  exact ENNReal.le_tsum (f := fun p : ℕ+ × ℕ => wt p.1 p.2) (m, j)

/-! ## The source weight `v` is summable -/

theorem factor_rpow (p : ℝ) (i k : ℕ) :
    (2 : ℝ) ^ i / (((3 ^ i * (k + 1) : ℕ) : ℝ)) ^ p =
      (2 / (3 : ℝ) ^ p) ^ i * ((k : ℝ) + 1) ^ (-p) := by
  push_cast
  rw [Real.mul_rpow (by positivity) (by positivity), Real.rpow_neg (by positivity), div_pow]
  have h3 : ((3 : ℝ) ^ i) ^ p = ((3 : ℝ) ^ p) ^ i := by
    rw [← Real.rpow_natCast, ← Real.rpow_natCast, ← Real.rpow_mul (by norm_num),
      ← Real.rpow_mul (by norm_num), mul_comm]
  rw [h3]
  field_simp

theorem summable_two_pow_div (p : ℝ) (hp : 1 < p) :
    Summable fun n : ℕ => (2 : ℝ) ^ padicValNat 3 (n + 1) / ((n : ℝ) + 1) ^ p := by
  set f : ℕ → ℝ := fun n => (2 : ℝ) ^ padicValNat 3 (n + 1) / ((n : ℝ) + 1) ^ p with hf
  have hf0 : ∀ n, 0 ≤ f n := fun n => by simp only [hf]; positivity
  set θ : ℝ := 2 / (3 : ℝ) ^ p with hθ
  have h3p : (3 : ℝ) < (3 : ℝ) ^ p := by
    simpa using Real.rpow_lt_rpow_of_exponent_lt (by norm_num : (1 : ℝ) < 3) hp
  have hθ0 : 0 ≤ θ := by positivity
  have hθ1 : θ < 1 := by
    rw [hθ, div_lt_one (by positivity)]; linarith
  set G : ℕ × ℕ → ENNReal := fun q =>
    ENNReal.ofReal (θ ^ q.1) * ENNReal.ofReal (((q.2 : ℝ) + 1) ^ (-p)) with hG
  have hFG : ∀ n : ℕ, ENNReal.ofReal (f n) ≤
      ∑' q : ℕ × ℕ, if 3 ^ q.1 * (q.2 + 1) = n + 1 then G q else 0 := by
    intro n
    set v := padicValNat 3 (n + 1) with hv
    obtain ⟨c, hc⟩ : 3 ^ v ∣ n + 1 := pow_padicValNat_dvd
    have hcpos : 0 < c := by
      rcases Nat.eq_zero_or_pos c with h | h
      · rw [h] at hc; omega
      · exact h
    have hq : 3 ^ (v, c - 1).1 * ((v, c - 1).2 + 1) = n + 1 := by
      simp only
      rw [Nat.sub_add_cancel hcpos]; exact hc.symm
    refine le_trans ?_ (ENNReal.le_tsum (v, c - 1))
    simp only [hq, ↓reduceIte]
    have : f n = θ ^ v * ((((c - 1 : ℕ)) : ℝ) + 1) ^ (-p) := by
      rw [hf]
      simp only
      have := factor_rpow p v (c - 1)
      rw [hθ, ← this]
      congr 3
      rw [Nat.sub_add_cancel hcpos] at *
      exact_mod_cast hc
    rw [this, hG]
    simp only
    rw [ENNReal.ofReal_mul (by positivity)]
  have hsum : ∑' n : ℕ, ENNReal.ofReal (f n) ≤ ∑' q : ℕ × ℕ, G q := by
    calc ∑' n : ℕ, ENNReal.ofReal (f n)
        ≤ ∑' n : ℕ, ∑' q : ℕ × ℕ, if 3 ^ q.1 * (q.2 + 1) = n + 1 then G q else 0 :=
          ENNReal.tsum_le_tsum hFG
      _ = ∑' q : ℕ × ℕ, ∑' n : ℕ, if 3 ^ q.1 * (q.2 + 1) = n + 1 then G q else 0 :=
          ENNReal.tsum_comm
      _ = ∑' q : ℕ × ℕ, G q := by
          refine tsum_congr fun q => ?_
          have hpos : 0 < 3 ^ q.1 * (q.2 + 1) := by positivity
          rw [tsum_eq_single (3 ^ q.1 * (q.2 + 1) - 1)]
          · split_ifs with h
            · rfl
            · exact absurd (by omega) h
          · intro n hn
            split_ifs with h
            · exact absurd (by omega) hn
            · rfl
  have hG1 : ∑' q : ℕ × ℕ, G q =
      (∑' i : ℕ, ENNReal.ofReal (θ ^ i)) *
        ∑' k : ℕ, ENNReal.ofReal (((k : ℝ) + 1) ^ (-p)) := by
    rw [hG, ENNReal.tsum_prod (f := fun i k : ℕ => ENNReal.ofReal (θ ^ i) *
      ENNReal.ofReal (((k : ℝ) + 1) ^ (-p)))]
    simp_rw [ENNReal.tsum_mul_left, ENNReal.tsum_mul_right]
  have hgeo : ∑' i : ℕ, ENNReal.ofReal (θ ^ i) ≠ ⊤ := by
    rw [← ENNReal.ofReal_tsum_of_nonneg (fun i => by positivity)
      (summable_geometric_of_lt_one hθ0 hθ1)]
    exact ENNReal.ofReal_ne_top
  have hpser : Summable fun k : ℕ => ((k : ℝ) + 1) ^ (-p) := by
    have := (Real.summable_nat_rpow (p := -p)).2 (by linarith)
    simpa using (summable_nat_add_iff 1).2 this
  have hser : ∑' k : ℕ, ENNReal.ofReal (((k : ℝ) + 1) ^ (-p)) ≠ ⊤ := by
    rw [← ENNReal.ofReal_tsum_of_nonneg (fun k => by positivity) hpser]
    exact ENNReal.ofReal_ne_top
  have hfin : ∑' n : ℕ, ENNReal.ofReal (f n) ≠ ⊤ :=
    ne_top_of_le_ne_top (by rw [hG1]; exact ENNReal.mul_ne_top hgeo hser) hsum
  have := ENNReal.summable_toReal hfin
  simpa [ENNReal.toReal_ofReal (hf0 _)] using this

theorem summable_vW : Summable fun n : ℕ => vW n := by
  simpa [vW] using summable_two_pow_div (5 / 4) (by norm_num)

theorem vtot_ne_top : ∑' m : ℕ+, ENNReal.ofReal (vW m) ≠ ⊤ := by
  have hs : Summable fun m : ℕ+ => vW m := summable_vW.comp_injective PNat.coe_injective
  rw [← ENNReal.ofReal_tsum_of_nonneg (f := fun m : ℕ+ => vW m) (fun m => (vW_pos m).le) hs]
  exact ENNReal.ofReal_ne_top

/-! ## The ordinary Green mass at an endpoint -/

theorem lam_eq_coeffLambda (m t : ℕ) : lam t m = Collatz.L13350.coeffLambda m t := by
  unfold lam Collatz.L13350.coeffLambda Collatz.L13350.oddCount
  congr 2
  unfold oddSteps parityVec
  rw [Finset.card_filter]
  refine Finset.sum_congr rfl fun i _ => ?_
  unfold Collatz.L13350.orbit
  rcases Nat.mod_two_eq_zero_or_one (collatzT^[i] m) with h | h <;> simp [h]

theorem carry_ge_one (m t : ℕ) : 1 ≤ Collatz.L13350.carry m t := by
  induction t with
  | zero => simp [Collatz.L13350.carry]
  | succ t ih =>
    rw [Collatz.L13350.carry_succ]
    split_ifs
    · have h1 : (0 : ℝ) ≤ 1 / (3 * (Collatz.L13350.orbit m t : ℝ)) := by positivity
      nlinarith
    · linarith

theorem carry_mono (m : ℕ) : Monotone (Collatz.L13350.carry m) := by
  refine monotone_nat_of_le_succ fun t => ?_
  have h1 := carry_ge_one m t
  rw [Collatz.L13350.carry_succ]
  split_ifs
  · have h2 : (0 : ℝ) ≤ 1 / (3 * (Collatz.L13350.orbit m t : ℝ)) := by positivity
    nlinarith
  · linarith

theorem mul_lam_le {m : ℕ} (hm : 1 ≤ m) (t : ℕ) :
    (m : ℝ) * lam t m ≤ (collatzT^[t] m : ℝ) := by
  have h := Collatz.L13350.carry_identity hm t
  have hc := carry_ge_one m t
  have h0 : 0 ≤ (m : ℝ) * lam t m := mul_nonneg (by positivity) (lam_pos t m).le
  rw [lam_eq_coeffLambda]
  unfold Collatz.L13350.orbit at h
  rw [h]
  nlinarith

theorem collatzT_two_pow_succ_mul (a w : ℕ) : collatzT (2 ^ (a + 1) * w) = 2 ^ a * w := by
  have h : 2 ^ (a + 1) * w = 2 * (2 ^ a * w) := by ring
  rw [h, collatzT_of_even (by omega)]
  omega

theorem iter_two_pow_mul (k w i : ℕ) (hi : i ≤ k) :
    collatzT^[i] (2 ^ k * w) = 2 ^ (k - i) * w := by
  induction i with
  | zero => simp
  | succ i ih =>
    rw [Function.iterate_succ_apply', ih (by omega)]
    obtain ⟨a, ha⟩ : ∃ a, k - i = a + 1 := ⟨k - i - 1, by omega⟩
    rw [ha, collatzT_two_pow_succ_mul]
    congr 2
    omega

/-- A positive integer that returns to itself after `n ≥ 1` shortcut steps has
return coefficient at most `3x/(3x+1)`. -/
theorem lam_return_le {x n : ℕ} (hx : 1 ≤ x) (hn : 0 < n) (h : collatzT^[n] x = x) :
    lam n x ≤ 3 * (x : ℝ) / (3 * x + 1) := by
  obtain ⟨k, w, hw, hxw⟩ := Nat.exists_eq_two_pow_mul_odd (by omega : x ≠ 0)
  have hwpos : 0 < w := hw.pos
  have hkn : k < n := by
    by_contra hcon
    have h1 := iter_two_pow_mul k w n (by omega)
    rw [← hxw, h] at h1
    have h2 : 2 ^ (k - n) * w = 2 ^ k * w := by rw [← h1, hxw]
    have h3 : 2 ^ (k - n) = 2 ^ k := Nat.eq_of_mul_eq_mul_right hwpos h2
    have h4 : k - n = k := Nat.pow_right_injective (le_refl 2) h3
    omega
  have hz : Collatz.L13350.orbit x k = w := by
    unfold Collatz.L13350.orbit
    rw [hxw, iter_two_pow_mul k w k (le_refl k)]
    simp
  have hwx : w ≤ x := by rw [hxw]; exact Nat.le_mul_of_pos_left w (by positivity)
  have hwodd : Collatz.L13350.orbit x k % 2 = 1 := by rw [hz]; exact Nat.odd_iff.mp hw
  have hcar : 1 + 1 / (3 * (x : ℝ)) ≤ Collatz.L13350.carry x n := by
    have h1 : Collatz.L13350.carry x (k + 1) ≤ Collatz.L13350.carry x n :=
      carry_mono x (by omega)
    refine le_trans ?_ h1
    rw [Collatz.L13350.carry_succ]
    simp only [hwodd, ↓reduceIte]
    rw [hz]
    have h2 := carry_ge_one x k
    have h3 : 1 + 1 / (3 * (x : ℝ)) ≤ 1 + 1 / (3 * (w : ℝ)) := by
      have : (w : ℝ) ≤ x := by exact_mod_cast hwx
      have hw0 : (0 : ℝ) < w := by exact_mod_cast hwpos
      have : 1 / (3 * (x : ℝ)) ≤ 1 / (3 * (w : ℝ)) :=
        one_div_le_one_div_of_le (by positivity) (by linarith)
      linarith
    have h4 : (0 : ℝ) ≤ 1 + 1 / (3 * (x : ℝ)) := by positivity
    nlinarith
  have hid := Collatz.L13350.carry_identity hx n
  unfold Collatz.L13350.orbit at hid
  rw [h, ← lam_eq_coeffLambda] at hid
  have hxr : (0 : ℝ) < x := by exact_mod_cast hx
  have hlc : lam n x * Collatz.L13350.carry x n = 1 := by
    have : (x : ℝ) * (lam n x * Collatz.L13350.carry x n) = x * 1 := by rw [mul_one]; linarith
    exact mul_left_cancel₀ hxr.ne' this
  have hcpos : 0 < Collatz.L13350.carry x n := by linarith [carry_ge_one x n]
  have hlam : lam n x = 1 / Collatz.L13350.carry x n := by field_simp; linarith
  rw [hlam]
  have : 1 / Collatz.L13350.carry x n ≤ 1 / (1 + 1 / (3 * (x : ℝ))) :=
    one_div_le_one_div_of_le (by positivity) hcar
  refine le_trans this (le_of_eq ?_)
  field_simp

theorem s_eq : s = 1 / 4 := rfl

theorem s_pos : 0 < s := by rw [s_eq]; norm_num

/-- The return ratio of an endpoint `x`: `((3x)/(3x+1))^s`. -/
noncomputable def theta (x : ℕ) : ℝ := (3 * (x : ℝ) / (3 * x + 1)) ^ s

theorem theta_pos {x : ℕ} (hx : 1 ≤ x) : 0 < theta x := by
  unfold theta
  have : (0 : ℝ) < x := by exact_mod_cast hx
  positivity

theorem theta_lt_one {x : ℕ} (hx : 1 ≤ x) : theta x < 1 := by
  unfold theta
  have : (0 : ℝ) < x := by exact_mod_cast hx
  exact Real.rpow_lt_one (by positivity) (by rw [div_lt_one (by positivity)]; linarith) s_pos

theorem lam_le_of_visit {m x t : ℕ} (hm : 1 ≤ m) (h : collatzT^[t] m = x) : lam t m ≤ x := by
  have h1 := mul_lam_le hm t
  rw [h] at h1
  have : (1 : ℝ) ≤ m := by exact_mod_cast hm
  nlinarith [lam_pos t m]

theorem lam_rpow_le_of_visit {m x t : ℕ} (hm : 1 ≤ m) (h : collatzT^[t] m = x) :
    lam t m ^ s ≤ (x : ℝ) ^ s :=
  Real.rpow_le_rpow (lam_pos t m).le (lam_le_of_visit hm h) s_pos.le

theorem lam_iter_period {x p : ℕ} (hp : Function.IsPeriodicPt collatzT p x) (k : ℕ) :
    lam (p * k) x = lam p x ^ k := by
  induction k with
  | zero => simp [lam_zero]
  | succ k ih =>
    rw [Nat.mul_succ, lam_add, ih, pow_succ]
    have : collatzT^[p * k] x = x := (hp.mul_const k)
    rw [this]

theorem rpow_pow_comm {a : ℝ} (ha : 0 ≤ a) (k : ℕ) : (a ^ k) ^ s = (a ^ s) ^ k := by
  rw [← Real.rpow_natCast, ← Real.rpow_mul ha, mul_comm, Real.rpow_mul ha, Real.rpow_natCast]

theorem visits_le {m x : ℕ} (hm : 1 ≤ m) (hx : 1 ≤ x) :
    ∑' t : ℕ, (if collatzT^[t] m = x then ENNReal.ofReal (lam t m ^ s) else 0) ≤
      ENNReal.ofReal ((x : ℝ) ^ s * (1 - theta x)⁻¹) := by
  have hθ0 := theta_pos hx
  have hθ1 := theta_lt_one hx
  have hinv : 1 ≤ (1 - theta x)⁻¹ := by
    rw [one_le_inv₀ (by linarith)]; linarith
  have hxs : (0 : ℝ) ≤ (x : ℝ) ^ s := by positivity
  by_cases hex : ∃ t0, collatzT^[t0] m = x
  · by_cases hper : ∃ n, 0 < n ∧ collatzT^[n] x = x
    · -- periodic endpoint
      obtain ⟨n, hn, hnx⟩ := hper
      have hmem : x ∈ Function.periodicPts collatzT := Function.mk_mem_periodicPts hn hnx
      set p := Function.minimalPeriod collatzT x with hp
      have hppos : 0 < p := Function.minimalPeriod_pos_of_mem_periodicPts hmem
      have hpp : Function.IsPeriodicPt collatzT p x := Function.isPeriodicPt_minimalPeriod _ _
      have hlp : lam p x ^ s ≤ theta x := by
        unfold theta
        exact Real.rpow_le_rpow (lam_pos _ _).le (lam_return_le hx hppos hpp) s_pos.le
      classical
      set t0 := Nat.find hex with ht0
      have ht0x : collatzT^[t0] m = x := Nat.find_spec hex
      set a : ENNReal := ENNReal.ofReal (lam t0 m ^ s) with ha
      have hvisit : ∀ t, collatzT^[t] m = x → t = t0 + p * ((t - t0) / p) := by
        intro t ht
        have hle : t0 ≤ t := Nat.find_min' hex ht
        have h1 : collatzT^[t - t0] x = x := by
          have := iter_add t0 (t - t0) m
          rw [Nat.add_sub_cancel' hle, ht, ht0x] at this
          exact this.symm
        have hd : p ∣ t - t0 := Function.IsPeriodicPt.minimalPeriod_dvd h1
        have := Nat.mul_div_cancel' hd
        omega
      have hterm : ∀ t, collatzT^[t] m = x →
          ENNReal.ofReal (lam t m ^ s) ≤ a * ENNReal.ofReal (theta x) ^ ((t - t0) / p) := by
        intro t ht
        have h1 : lam t m = lam t0 m * lam p x ^ ((t - t0) / p) := by
          conv_lhs => rw [hvisit t ht]
          rw [lam_add, ← lam_iter_period hpp, ht0x]
        rw [h1, Real.mul_rpow (lam_pos _ _).le (pow_nonneg (lam_pos _ _).le _),
          rpow_pow_comm (lam_pos _ _).le, ha, ← ENNReal.ofReal_pow hθ0.le,
          ← ENNReal.ofReal_mul (Real.rpow_nonneg (lam_pos _ _).le _)]
        refine ENNReal.ofReal_le_ofReal (mul_le_mul_of_nonneg_left ?_
          (Real.rpow_nonneg (lam_pos _ _).le _))
        exact pow_le_pow_left₀ (Real.rpow_nonneg (lam_pos _ _).le _) hlp _
      have hsub : ∑' t : ℕ, (if collatzT^[t] m = x then ENNReal.ofReal (lam t m ^ s) else 0) =
          ∑' t : {t : ℕ | collatzT^[t] m = x}, ENNReal.ofReal (lam t m ^ s) := by
        rw [tsum_subtype ({t : ℕ | collatzT^[t] m = x}) (fun t => ENNReal.ofReal (lam t m ^ s))]
        refine tsum_congr fun t => ?_
        by_cases h : collatzT^[t] m = x <;> simp [Set.indicator, h]
      rw [hsub]
      calc ∑' t : {t : ℕ | collatzT^[t] m = x}, ENNReal.ofReal (lam t m ^ s)
          ≤ ∑' t : {t : ℕ | collatzT^[t] m = x},
              a * ENNReal.ofReal (theta x) ^ ((t.1 - t0) / p) :=
            ENNReal.tsum_le_tsum fun t => hterm t.1 t.2
        _ ≤ ∑' k : ℕ, a * ENNReal.ofReal (theta x) ^ k := by
            refine ENNReal.tsum_comp_le_tsum_of_injective (f := fun t :
              {t : ℕ | collatzT^[t] m = x} => (t.1 - t0) / p) ?_
              (fun k => a * ENNReal.ofReal (theta x) ^ k)
            intro t t' h
            apply Subtype.ext
            have h1 := hvisit t.1 t.2
            have h2 := hvisit t'.1 t'.2
            simp only at h
            rw [h1, h2, h]
        _ = ENNReal.ofReal ((lam t0 m ^ s) * (1 - theta x)⁻¹) := by
            rw [ENNReal.tsum_mul_left, ha]
            simp_rw [← ENNReal.ofReal_pow hθ0.le]
            rw [← ENNReal.ofReal_tsum_of_nonneg (fun k => pow_nonneg hθ0.le k)
              (summable_geometric_of_lt_one hθ0.le hθ1), tsum_geometric_of_lt_one hθ0.le hθ1,
              ← ENNReal.ofReal_mul (Real.rpow_nonneg (lam_pos _ _).le _)]
        _ ≤ ENNReal.ofReal ((x : ℝ) ^ s * (1 - theta x)⁻¹) :=
            ENNReal.ofReal_le_ofReal (mul_le_mul_of_nonneg_right
              (lam_rpow_le_of_visit hm ht0x) (by linarith))
    · -- aperiodic endpoint: at most one visit
      have hper' : ∀ n, 0 < n → collatzT^[n] x ≠ x := fun n hn h => hper ⟨n, hn, h⟩
      obtain ⟨t0, ht0⟩ := hex
      have huniq : ∀ t, collatzT^[t] m = x → t = t0 := by
        intro t ht
        by_contra hne
        rcases lt_or_gt_of_ne hne with hlt | hgt
        · apply hper' (t0 - t) (by omega)
          have := iter_add t (t0 - t) m
          rw [Nat.add_sub_cancel' hlt.le, ht0, ht] at this
          exact this.symm
        · apply hper' (t - t0) (by omega)
          have := iter_add t0 (t - t0) m
          rw [Nat.add_sub_cancel' hgt.le, ht, ht0] at this
          exact this.symm
      rw [tsum_eq_single t0]
      · simp only [ht0, ↓reduceIte]
        refine le_trans (ENNReal.ofReal_le_ofReal (lam_rpow_le_of_visit hm ht0)) ?_
        exact ENNReal.ofReal_le_ofReal (by nlinarith)
      · intro t ht
        simp only [show ¬ collatzT^[t] m = x from fun h => ht (huniq t h), ↓reduceIte]
  · have hex' : ∀ t, collatzT^[t] m ≠ x := fun t h => hex ⟨t, h⟩
    simp [hex']

/-- The core bound `A_L(x) <= W(x) <= U(x)`: `A_L(x)` is at most the total mass
times the endpoint constant. -/
theorem AL_le (L : ℕ) (x : ℕ+) :
    AL L x ≤ (∑' m : ℕ+, ENNReal.ofReal (vW m)) *
      ENNReal.ofReal ((x : ℝ) ^ s * (1 - theta x)⁻¹) := by
  rw [← ENNReal.tsum_mul_right]
  refine ENNReal.tsum_le_tsum fun m => ?_
  have hm : 1 ≤ (m : ℕ) := m.pos
  have h1 : ∑' j : ℕ, (if tau m j ≤ L ∧ retR^[j] (m : ℕ) = (x : ℕ) then wt m j else 0) ≤
      ENNReal.ofReal (vW m) * ∑' t : ℕ, (if collatzT^[t] (m : ℕ) = (x : ℕ)
        then ENNReal.ofReal (lam t m ^ s) else 0) := by
    rw [← ENNReal.tsum_mul_left]
    calc ∑' j : ℕ, (if tau m j ≤ L ∧ retR^[j] (m : ℕ) = (x : ℕ) then wt m j else 0)
        ≤ ∑' j : ℕ, ENNReal.ofReal (vW m) * (if collatzT^[tau m j] (m : ℕ) = (x : ℕ)
          then ENNReal.ofReal (lam (tau m j) m ^ s) else 0) := by
          refine ENNReal.tsum_le_tsum fun j => ?_
          by_cases h : tau m j ≤ L ∧ retR^[j] (m : ℕ) = (x : ℕ)
          · have h2 : collatzT^[tau m j] (m : ℕ) = (x : ℕ) := by rw [← retR_iter_eq]; exact h.2
            simp only [h, h2, and_self, ↓reduceIte]
            unfold wt
            rw [ENNReal.ofReal_mul (vW_pos m).le]
          · simp [h]
      _ ≤ ∑' t : ℕ, ENNReal.ofReal (vW m) * (if collatzT^[t] (m : ℕ) = (x : ℕ)
          then ENNReal.ofReal (lam t m ^ s) else 0) :=
          ENNReal.tsum_comp_le_tsum_of_injective (tau_strictMono m).injective
            (fun t => ENNReal.ofReal (vW m) * (if collatzT^[t] (m : ℕ) = (x : ℕ)
              then ENNReal.ofReal (lam t m ^ s) else 0))
  refine le_trans h1 ?_
  exact mul_le_mul' le_rfl (visits_le hm x.pos)

/-! ## Finiteness of the measures -/

theorem T_add_one_le (m t : ℕ) :
    (collatzT^[t] m : ℝ) + 1 ≤ (3 / 2 : ℝ) ^ t * ((m : ℝ) + 1) := by
  induction t with
  | zero => simp
  | succ t ih =>
    rw [Function.iterate_succ_apply', pow_succ]
    have h : (collatzT (collatzT^[t] m) : ℝ) + 1 ≤ 3 / 2 * ((collatzT^[t] m : ℝ) + 1) := by
      generalize collatzT^[t] m = y
      rcases Nat.mod_two_eq_zero_or_one y with h | h
      · rw [collatzT_of_even h, Nat.cast_div (Nat.dvd_of_mod_eq_zero h) (by norm_num)]
        push_cast
        have : (0 : ℝ) ≤ y := by positivity
        linarith
      · rw [collatzT_of_odd h, Nat.cast_div (Nat.dvd_of_mod_eq_zero (by omega)) (by norm_num)]
        push_cast
        linarith
    have h2 : (0 : ℝ) ≤ (3 / 2) ^ t := by positivity
    nlinarith

theorem wt_le (m j L : ℕ) (h : tau m j ≤ L) :
    wt m j ≤ ENNReal.ofReal (vW m) * ENNReal.ofReal (((3 / 2 : ℝ) ^ L) ^ s) := by
  unfold wt
  rw [← ENNReal.ofReal_mul (vW_pos m).le]
  refine ENNReal.ofReal_le_ofReal (mul_le_mul_of_nonneg_left ?_ (vW_pos m).le)
  have h1 : lam (tau m j) m ≤ (3 / 2 : ℝ) ^ L :=
    le_trans (lam_le_pow _ _) (pow_le_pow_right₀ (by norm_num) h)
  exact Real.rpow_le_rpow (lam_pos _ _).le h1 s_pos.le

theorem tsum_AL_ne_top (L : ℕ) : ∑' x : ℕ+, AL L x ≠ ⊤ := by
  rw [tsum_AL, ENNReal.tsum_prod (f := fun (m : ℕ+) (j : ℕ) => pairW L (m, j))]
  have hm : ∀ m : ℕ+, ∑' j : ℕ, pairW L (m, j) ≤
      ((L + 1 : ℕ) : ENNReal) * (ENNReal.ofReal (vW m) *
        ENNReal.ofReal (((3 / 2 : ℝ) ^ L) ^ s)) := by
    intro m
    rw [tsum_eq_sum (s := Finset.range (L + 1))]
    · calc ∑ j ∈ Finset.range (L + 1), pairW L (m, j)
          ≤ ∑ j ∈ Finset.range (L + 1), (ENNReal.ofReal (vW m) *
              ENNReal.ofReal (((3 / 2 : ℝ) ^ L) ^ s)) := by
            refine Finset.sum_le_sum fun j _ => ?_
            unfold pairW
            by_cases h : tau m j ≤ L
            · simp only [h, ↓reduceIte]; exact wt_le m j L h
            · simp [h]
        _ = _ := by simp
    · intro j hj
      unfold pairW
      have : ¬ tau m j ≤ L := by
        have := le_tau m j
        simp only [Finset.mem_range] at hj
        omega
      simp [this]
  refine ne_top_of_le_ne_top ?_ (ENNReal.tsum_le_tsum hm)
  rw [ENNReal.tsum_mul_left, ENNReal.tsum_mul_right]
  exact ENNReal.mul_ne_top (by simp) (ENNReal.mul_ne_top vtot_ne_top ENNReal.ofReal_ne_top)

theorem rWeight_le {x : ℕ} (hx : 1 ≤ x) : rWeight x ≤ ((x : ℝ) + 1) ^ (3 / 16 : ℝ) := by
  unfold rWeight
  set e := ell x with he
  have h2 : (2 : ℝ) ^ e ≤ (x : ℝ) + 1 := by
    have : 2 ^ e ≤ x + 1 := by
      rcases le_total 1 (Nat.log 2 x) with h | h
      · have : e = Nat.log 2 x := by rw [he]; unfold ell; exact max_eq_right h
        rw [this]
        have := Nat.pow_log_le_self 2 (by omega : x ≠ 0)
        omega
      · have : e = 1 := by rw [he]; unfold ell; exact max_eq_left h
        rw [this]; omega
    exact_mod_cast this
  have h3 : lam e x ^ s ≤ ((2 : ℝ) ^ e) ^ (3 / 16 : ℝ) := by
    have hl : lam e x ≤ (3 / 2 : ℝ) ^ e := lam_le_pow e x
    have ha : lam e x ^ s ≤ (((3 / 2 : ℝ) ^ e)) ^ s :=
      Real.rpow_le_rpow (lam_pos _ _).le hl s_pos.le
    refine le_trans ha ?_
    have hb0 : (0 : ℝ) ≤ ((3 / 2 : ℝ) ^ e) ^ s := by positivity
    have hb1 : (0 : ℝ) ≤ ((2 : ℝ) ^ e) ^ (3 / 16 : ℝ) := by positivity
    refine le_of_pow_le_pow_left₀ (n := 16) (by norm_num) hb1 ?_
    have hu : (0 : ℝ) ≤ (3 / 2 : ℝ) ^ e := by positivity
    have e0 : ((((3 / 2 : ℝ) ^ e)) ^ s) ^ 4 = (3 / 2 : ℝ) ^ e := by
      rw [s_eq, ← Real.rpow_natCast, ← Real.rpow_mul hu]
      norm_num
    have e1 : ((((3 / 2 : ℝ) ^ e)) ^ s) ^ 16 = ((3 / 2 : ℝ) ^ e) ^ 4 := by
      rw [show (16 : ℕ) = 4 * 4 from rfl, pow_mul, e0]
    have e2 : (((2 : ℝ) ^ e) ^ (3 / 16 : ℝ)) ^ 16 = ((2 : ℝ) ^ e) ^ 3 := by
      rw [← Real.rpow_natCast, ← Real.rpow_mul (by positivity)]
      norm_num
    rw [e1, e2]
    calc ((3 / 2 : ℝ) ^ e) ^ 4 = ((3 / 2 : ℝ) ^ 4) ^ e := by rw [← pow_mul, ← pow_mul, mul_comm]
      _ ≤ ((2 : ℝ) ^ 3) ^ e := pow_le_pow_left₀ (by positivity) (by norm_num) e
      _ = ((2 : ℝ) ^ e) ^ 3 := by rw [← pow_mul, ← pow_mul, mul_comm]
  exact le_trans h3 (Real.rpow_le_rpow (by positivity) h2 (by norm_num))

theorem wt_succ_le (m j L : ℕ) (hm : 1 ≤ m) (h : tau m j ≤ L) :
    wt m (j + 1) ≤ ENNReal.ofReal (vW m * ((3 / 2 : ℝ) ^ L) ^ s *
      ((3 / 2 : ℝ) ^ L * ((m : ℝ) + 1)) ^ (3 / 16 : ℝ)) := by
  have hx : ((retR^[j] m : ℕ) : ℝ) + 1 ≤ (3 / 2 : ℝ) ^ L * ((m : ℝ) + 1) := by
    rw [retR_iter_eq]
    refine le_trans (T_add_one_le m (tau m j)) ?_
    exact mul_le_mul_of_nonneg_right (pow_le_pow_right₀ (by norm_num) h) (by positivity)
  have hr := rWeight_le (retR_iter_pos (by omega : 0 < m) j)
  have hc : 0 ≤ ((3 / 2 : ℝ) ^ L) ^ s := by positivity
  calc wt m (j + 1) = wt m j * ENNReal.ofReal (rWeight (retR^[j] m)) := wt_succ m j
    _ ≤ (ENNReal.ofReal (vW m) * ENNReal.ofReal (((3 / 2 : ℝ) ^ L) ^ s)) *
          ENNReal.ofReal ((((retR^[j] m : ℕ) : ℝ) + 1) ^ (3 / 16 : ℝ)) :=
        mul_le_mul' (wt_le m j L h) (ENNReal.ofReal_le_ofReal hr)
    _ = ENNReal.ofReal (vW m * ((3 / 2 : ℝ) ^ L) ^ s *
          (((retR^[j] m : ℕ) : ℝ) + 1) ^ (3 / 16 : ℝ)) := by
        rw [← ENNReal.ofReal_mul (vW_pos m).le, ← ENNReal.ofReal_mul (mul_nonneg (vW_pos m).le hc)]
    _ ≤ _ := by
        refine ENNReal.ofReal_le_ofReal (mul_le_mul_of_nonneg_left ?_
          (mul_nonneg (vW_pos m).le hc))
        exact Real.rpow_le_rpow (by positivity) hx (by norm_num)

theorem tsum_BL_ne_top (L : ℕ) : ∑' x : ℕ+, BL L x ≠ ⊤ := by
  rw [tsum_BL, ENNReal.tsum_prod (f := fun (m : ℕ+) (j : ℕ) => pairB L (m, j))]
  set D : ℕ+ → ℝ := fun m => vW m * ((3 / 2 : ℝ) ^ L) ^ s *
    ((3 / 2 : ℝ) ^ L * ((m : ℝ) + 1)) ^ (3 / 16 : ℝ) with hD
  have hm : ∀ m : ℕ+, ∑' j : ℕ, pairB L (m, j) ≤ ENNReal.ofReal (D m) := by
    intro m
    by_cases hex : ∃ j0, tau m j0 ≤ L ∧ L < tau m (j0 + 1)
    · obtain ⟨j0, hj0⟩ := hex
      rw [tsum_eq_single j0]
      · unfold pairB
        simp only [hj0, and_self, ↓reduceIte]
        exact wt_succ_le m j0 L m.pos hj0.1
      · intro j hj
        unfold pairB
        have : ¬ (tau m j ≤ L ∧ L < tau m (j + 1)) := by
          rintro ⟨h1, h2⟩
          rcases lt_or_gt_of_ne hj with hlt | hgt
          · have := (tau_strictMono m).monotone (show j + 1 ≤ j0 by omega)
            omega
          · have := (tau_strictMono m).monotone (show j0 + 1 ≤ j by omega)
            omega
        simp only [this, ↓reduceIte]
    · have : ∀ j, pairB L (m, j) = 0 := fun j => by
        unfold pairB
        have : ¬ (tau m j ≤ L ∧ L < tau m (j + 1)) := fun h => hex ⟨j, h⟩
        simp only [this, ↓reduceIte]
      simp [this]
  refine ne_top_of_le_ne_top ?_ (ENNReal.tsum_le_tsum hm)
  have hs : Summable fun n : ℕ => vW n * ((n : ℝ) + 1) ^ (3 / 16 : ℝ) := by
    refine (summable_two_pow_div (17 / 16) (by norm_num)).congr fun n => ?_
    simp only [vW]
    rw [div_mul_eq_mul_div, div_eq_div_iff (by positivity) (by positivity), mul_assoc,
      ← Real.rpow_add (by positivity)]
    ring_nf
  have hs' : Summable fun m : ℕ+ => D m := by
    have := (hs.comp_injective PNat.coe_injective).mul_left
      (((3 / 2 : ℝ) ^ L) ^ s * ((3 / 2 : ℝ) ^ L) ^ (3 / 16 : ℝ))
    refine this.congr fun m => ?_
    simp only [Function.comp, hD]
    rw [Real.mul_rpow (by positivity) (by positivity)]
    ring
  rw [← ENNReal.ofReal_tsum_of_nonneg (fun m => by simp only [hD]; have := vW_pos m; positivity) hs']
  exact ENNReal.ofReal_ne_top

theorem tsum_GA_ne_top (L : ℕ) : ∑' x : ℕ+, opGE (AL L) x ≠ ⊤ := by
  rw [tsum_opGE]
  have h := sum_identity L
  refine ne_top_of_le_ne_top ?_ (le_trans le_self_add h.le)
  exact ENNReal.add_ne_top.2 ⟨tsum_AL_ne_top L, tsum_BL_ne_top L⟩

/-! ## The finite-measure part of the claim -/

theorem rWeight_nonneg (x : ℕ) : 0 ≤ rWeight x :=
  Real.rpow_nonneg (lam_pos _ _).le _

theorem ne_top_pt {f : ℕ+ → ENNReal} (h : ∑' x : ℕ+, f x ≠ ⊤) (x : ℕ+) : f x ≠ ⊤ :=
  ne_top_of_le_ne_top h (ENNReal.le_tsum x)

theorem vSummable_holds : vSummable :=
  summable_vW.comp_injective PNat.coe_injective

theorem finiteMeasures_holds : finiteMeasures :=
  fun L => ⟨tsum_AL_ne_top L, tsum_BL_ne_top L, tsum_GA_ne_top L⟩

theorem calendarIdentity_holds : calendarIdentity := by
  intro L x
  have h := calendar_ennreal L x
  have hGA := ne_top_pt (tsum_GA_ne_top L) x
  have hA := ne_top_pt (tsum_AL_ne_top L) x
  have hB := ne_top_pt (tsum_BL_ne_top L) x
  have h2 := congrArg ENNReal.toReal h
  rw [ENNReal.toReal_add hGA ENNReal.ofReal_ne_top, ENNReal.toReal_add hA hB,
    ENNReal.toReal_ofReal (vW_pos x).le] at h2
  linarith

theorem massIdentity_holds : massIdentity := by
  intro L
  have hA := tsum_AL_ne_top L
  have hB := tsum_BL_ne_top L
  have hG := tsum_GA_ne_top L
  have sA := ENNReal.summable_toReal hA
  have sB := ENNReal.summable_toReal hB
  have sG := ENNReal.summable_toReal hG
  have hrA : ∑' x : ℕ+, ENNReal.ofReal (rWeight x) * AL L x ≠ ⊤ := by rw [← tsum_opGE]; exact hG
  have sR := ENNReal.summable_toReal hrA
  have hrt : ∀ x : ℕ+, (ENNReal.ofReal (rWeight x) * AL L x).toReal =
      rWeight x * (AL L x).toReal := fun x => by
    rw [ENNReal.toReal_mul, ENNReal.toReal_ofReal (rWeight_nonneg x)]
  simp_rw [hrt] at sR
  have hsum1 : ∑' y : ℕ+, (opGE (AL L) y).toReal = ∑' x : ℕ+, rWeight x * (AL L x).toReal := by
    rw [← ENNReal.tsum_toReal_eq (fun y => ne_top_pt hG y), tsum_opGE,
      ENNReal.tsum_toReal_eq (fun x => ENNReal.mul_ne_top ENNReal.ofReal_ne_top
        (ne_top_pt hA x))]
    exact tsum_congr hrt
  have hv : Summable fun x : ℕ+ => vW x := vSummable_holds
  have hcal : ∀ y : ℕ+, (opGE (AL L) y).toReal = (AL L y).toReal - vW y + (BL L y).toReal :=
    calendarIdentity_holds L
  have hsum2 : ∑' y : ℕ+, (opGE (AL L) y).toReal =
      ∑' y : ℕ+, (AL L y).toReal - ∑' y : ℕ+, vW y + ∑' y : ℕ+, (BL L y).toReal := by
    simp_rw [hcal]
    rw [Summable.tsum_add (sA.sub hv) sB, Summable.tsum_sub sA hv]
  have hsum3 : ∑' x : ℕ+, (1 - rWeight x) * (AL L x).toReal =
      ∑' x : ℕ+, (AL L x).toReal - ∑' x : ℕ+, rWeight x * (AL L x).toReal := by
    rw [← Summable.tsum_sub sA sR]
    exact tsum_congr fun x => by ring
  rw [hsum3, ← hsum1, hsum2]
  ring

theorem coreBounds_holds : coreBounds := by
  intro S
  set K : ℕ+ → ℝ := fun x => ((∑' m : ℕ+, ENNReal.ofReal (vW m)) *
    ENNReal.ofReal ((x : ℝ) ^ s * (1 - theta x)⁻¹)).toReal with hK
  have hKfin : ∀ x : ℕ+, (∑' m : ℕ+, ENNReal.ofReal (vW m)) *
      ENNReal.ofReal ((x : ℝ) ^ s * (1 - theta x)⁻¹) ≠ ⊤ := fun x =>
    ENNReal.mul_ne_top vtot_ne_top ENNReal.ofReal_ne_top
  have hAK : ∀ (L : ℕ) (x : ℕ+), (AL L x).toReal ≤ K x := fun L x =>
    ENNReal.toReal_mono (hKfin x) (AL_le L x)
  have hA0 : ∀ (L : ℕ) (x : ℕ+), 0 ≤ (AL L x).toReal := fun L x => ENNReal.toReal_nonneg
  have hK0 : ∀ x : ℕ+, 0 ≤ K x := fun x => ENNReal.toReal_nonneg
  refine ⟨∑ x ∈ S, (1 + max (rWeight x - 1) 0 + max (1 - rWeight x) 0) * K x, fun L => ?_⟩
  have hc1 : ∀ x : ℕ+, 0 ≤ max (rWeight x - 1) 0 := fun x => le_max_right _ _
  have hc2 : ∀ x : ℕ+, 0 ≤ max (1 - rWeight x) 0 := fun x => le_max_right _ _
  refine ⟨Finset.sum_le_sum fun x _ => ?_, Finset.sum_le_sum fun x _ => ?_,
    Finset.sum_le_sum fun x _ => ?_⟩
  · have := hAK L x
    nlinarith [hc1 x, hc2 x, hK0 x]
  · have := hAK L x
    nlinarith [hc1 x, hc2 x, hK0 x, hA0 L x, mul_le_mul_of_nonneg_left this (hc1 x)]
  · have := hAK L x
    nlinarith [hc1 x, hc2 x, hK0 x, hA0 L x, mul_le_mul_of_nonneg_left this (hc2 x)]

/-! ## Size bands -/

open Classical in
/-- The mass of a measure `f` on the band `B_H`. -/
noncomputable def bandE (f : ℕ+ → ENNReal) (H : ℕ) : ENNReal :=
  ∑' x : ℕ+, if (x : ℕ) ∈ sizeBand H then f x else 0

open Classical in
theorem bandE_eq_sum (f : ℕ+ → ENNReal) (H : ℕ) : bandE f H = ∑ x ∈ bandSet H, f x := by
  unfold bandE
  rw [tsum_eq_sum (s := bandSet H) (fun x hx => by
    rw [ite_no (fun h => hx (mem_bandSet.2 h))])]
  exact Finset.sum_congr rfl fun x hx => by rw [ite_yes (mem_bandSet.1 hx)]

theorem bandE_ne_top {f : ℕ+ → ENNReal} (hf : ∀ x, f x ≠ ⊤) (H : ℕ) : bandE f H ≠ ⊤ := by
  rw [bandE_eq_sum]
  exact (ENNReal.sum_lt_top.2 fun x _ => (hf x).lt_top).ne

theorem bandE_mono {f g : ℕ+ → ENNReal} (h : ∀ x, f x ≤ g x) (H : ℕ) : bandE f H ≤ bandE g H := by
  unfold bandE
  refine ENNReal.tsum_le_tsum fun x => ?_
  split_ifs
  · exact h x
  · exact le_rfl

theorem bandE_add (f g : ℕ+ → ENNReal) (H : ℕ) :
    bandE (fun x => f x + g x) H = bandE f H + bandE g H := by
  unfold bandE
  rw [← ENNReal.tsum_add]
  refine tsum_congr fun x => ?_
  split_ifs <;> simp

open Classical in
theorem band_decomp (f : ℕ+ → ENNReal) : ∑' x : ℕ+, f x = ∑' H : ℕ, bandE f H := by
  unfold bandE
  rw [ENNReal.tsum_comm]
  refine tsum_congr fun x => ?_
  have hx : (x : ℕ) ≠ 0 := x.ne_zero
  have hmem : (x : ℕ) ∈ sizeBand (Nat.log 2 x) :=
    ⟨Nat.pow_log_le_self 2 hx, Nat.lt_pow_succ_log_self (by norm_num) _⟩
  rw [tsum_eq_single (Nat.log 2 x)]
  · rw [ite_yes hmem]
  · intro H hH
    have : (x : ℕ) ∉ sizeBand H := fun h => by
      have h1 : Nat.log 2 (x : ℕ) = H := (Nat.log_eq_iff (Or.inr ⟨by norm_num, hx⟩)).2 h
      exact hH h1.symm
    rw [ite_no this]

theorem tsum_split (g : ℕ → ENNReal) (H0 : ℕ) :
    ∑' H : ℕ, g H = ∑ H ∈ Finset.range H0, g H + ∑' H : ℕ, (if H0 ≤ H then g H else 0) := by
  have h1 : ∑' H : ℕ, g H = ∑' H : ℕ, ((if H < H0 then g H else 0) +
      (if H0 ≤ H then g H else 0)) := by
    refine tsum_congr fun H => ?_
    by_cases h : H < H0
    · simp [h, not_le.2 h]
    · simp [h, not_lt.1 h]
  rw [h1, ENNReal.tsum_add]
  congr 1
  rw [tsum_eq_sum (s := Finset.range H0) (fun H hH => by
    rw [ite_no (by simpa using hH)])]
  exact Finset.sum_congr rfl fun H hH => by rw [ite_yes (by simpa using hH)]

/-! ## The drift hypothesis bounds the mass outside a finite core -/

open Classical in
theorem bandMass_eq (L H : ℕ) : bandMass L H = (bandE (AL L) H).toReal := by
  unfold bandMass bandE
  have hfin : ∀ x : ℕ+, (if (x : ℕ) ∈ sizeBand H then AL L x else 0) ≠ ⊤ := fun x => by
    split_ifs
    · exact ne_top_pt (tsum_AL_ne_top L) x
    · simp
  rw [ENNReal.tsum_toReal_eq hfin]
  refine tsum_congr fun x => ?_
  split_ifs <;> simp

open Classical in
theorem bandFlux_eq (L H : ℕ) :
    bandFlux L H = (bandE (fun x => ENNReal.ofReal (rWeight x) * AL L x) H).toReal := by
  unfold bandFlux bandE
  have hfin : ∀ x : ℕ+, (if (x : ℕ) ∈ sizeBand H then ENNReal.ofReal (rWeight x) * AL L x
      else 0) ≠ ⊤ := fun x => by
    split_ifs
    · exact ENNReal.mul_ne_top ENNReal.ofReal_ne_top (ne_top_pt (tsum_AL_ne_top L) x)
    · simp
  rw [ENNReal.tsum_toReal_eq hfin]
  refine tsum_congr fun x => ?_
  split_ifs
  · rw [ENNReal.toReal_mul, ENNReal.toReal_ofReal (rWeight_nonneg x), mul_comm]
  · simp

theorem drift_ennreal (ρ : ℝ) (L H : ℕ) (h : bandFlux L H ≤ ρ * bandMass L H) :
    bandE (fun x => ENNReal.ofReal (rWeight x) * AL L x) H ≤
      ENNReal.ofReal ρ * bandE (AL L) H := by
  have hM : bandE (AL L) H ≠ ⊤ := bandE_ne_top (fun x => ne_top_pt (tsum_AL_ne_top L) x) H
  have hF : bandE (fun x => ENNReal.ofReal (rWeight x) * AL L x) H ≠ ⊤ :=
    bandE_ne_top (fun x => ENNReal.mul_ne_top ENNReal.ofReal_ne_top
      (ne_top_pt (tsum_AL_ne_top L) x)) H
  rw [bandFlux_eq, bandMass_eq] at h
  rw [← ENNReal.ofReal_toReal hF, ← ENNReal.ofReal_toReal hM,
    ← ENNReal.ofReal_mul' ENNReal.toReal_nonneg]
  exact ENNReal.ofReal_le_ofReal h

theorem rest_mass_bound (H0 : ℕ) (ρ : ℝ) (hρ : ρ < 1)
    (hdr : ∀ L H : ℕ, H0 ≤ H → bandFlux L H ≤ ρ * bandMass L H) :
    ∃ Kc Kr : ENNReal, Kc ≠ ⊤ ∧ Kr ≠ ⊤ ∧ ∀ L : ℕ,
      ∑ H ∈ Finset.range H0, bandE (AL L) H ≤ Kc ∧
        ∑' H : ℕ, (if H0 ≤ H then bandE (AL L) H else 0) ≤ Kr := by
  set vtot : ENNReal := ∑' m : ℕ+, ENNReal.ofReal (vW m) with hvtot
  set Bx : ℕ+ → ENNReal := fun x => vtot * ENNReal.ofReal ((x : ℝ) ^ s * (1 - theta x)⁻¹)
    with hBx
  have hBx_fin : ∀ x, Bx x ≠ ⊤ := fun x => ENNReal.mul_ne_top vtot_ne_top ENNReal.ofReal_ne_top
  set cc : ℕ+ → ENNReal := fun x => ENNReal.ofReal (max (rWeight x - 1) 0) with hcc
  set Kc : ENNReal := ∑ H ∈ Finset.range H0, bandE Bx H with hKc
  set Cb : ENNReal := ∑ H ∈ Finset.range H0, bandE (fun x => cc x * Bx x) H with hCb
  have hKc_fin : Kc ≠ ⊤ :=
    (ENNReal.sum_lt_top.2 fun H _ => (bandE_ne_top hBx_fin H).lt_top).ne
  have hCb_fin : Cb ≠ ⊤ :=
    (ENNReal.sum_lt_top.2 fun H _ => (bandE_ne_top (fun x =>
      ENNReal.mul_ne_top ENNReal.ofReal_ne_top (hBx_fin x)) H).lt_top).ne
  set ρ' : ℝ := max ρ 0 with hρ'
  have hρ'1 : ρ' < 1 := max_lt hρ one_pos
  have hρ'0 : 0 ≤ ρ' := le_max_right _ _
  set Kr : ENNReal := ENNReal.ofReal ((Cb.toReal + vtot.toReal) / (1 - ρ')) with hKr
  refine ⟨Kc, Kr, hKc_fin, ENNReal.ofReal_ne_top, fun L => ⟨?_, ?_⟩⟩
  · exact Finset.sum_le_sum fun H _ => bandE_mono (AL_le L) H
  -- the rest mass
  set Ac : ENNReal := ∑ H ∈ Finset.range H0, bandE (AL L) H with hAc
  set Ar : ENNReal := ∑' H : ℕ, (if H0 ≤ H then bandE (AL L) H else 0) with hAr
  have hAtot : ∑' x : ℕ+, AL L x = Ac + Ar := by
    rw [band_decomp, tsum_split _ H0]
  have hAc_fin : Ac ≠ ⊤ := ne_top_of_le_ne_top (by rw [← hAtot]; exact tsum_AL_ne_top L)
    le_self_add
  have hAr_fin : Ar ≠ ⊤ := ne_top_of_le_ne_top (by rw [← hAtot]; exact tsum_AL_ne_top L)
    le_add_self
  set Fc : ENNReal := ∑ H ∈ Finset.range H0,
    bandE (fun x => ENNReal.ofReal (rWeight x) * AL L x) H with hFc
  set Fr : ENNReal := ∑' H : ℕ, (if H0 ≤ H then
    bandE (fun x => ENNReal.ofReal (rWeight x) * AL L x) H else 0) with hFr
  have hFtot : ∑' x : ℕ+, ENNReal.ofReal (rWeight x) * AL L x = Fc + Fr := by
    rw [band_decomp, tsum_split _ H0]
  have hid : Fc + Fr + vtot = Ac + Ar + ∑' x : ℕ+, BL L x := by
    rw [← hFtot, ← hAtot]; exact sum_identity L
  have hFr : Fr ≤ ENNReal.ofReal ρ * Ar := by
    rw [hAr, ← ENNReal.tsum_mul_left]
    refine ENNReal.tsum_le_tsum fun H => ?_
    by_cases hH : H0 ≤ H
    · simp only [hH, ↓reduceIte]
      exact drift_ennreal ρ L H (hdr L H hH)
    · simp [hH]
  have hFc : Fc ≤ Ac + Cb := by
    have h1 : ∀ H, bandE (fun x => ENNReal.ofReal (rWeight x) * AL L x) H ≤
        bandE (AL L) H + bandE (fun x => cc x * Bx x) H := by
      intro H
      rw [← bandE_add]
      refine le_trans (bandE_mono (g := fun x => AL L x + cc x * AL L x) (fun x => ?_) H)
        (bandE_mono (fun x => add_le_add le_rfl (mul_le_mul' le_rfl (AL_le L x))) H)
      have : ENNReal.ofReal (rWeight x) ≤ 1 + cc x := by
        rw [hcc]
        simp only
        rw [← ENNReal.ofReal_one, ← ENNReal.ofReal_add zero_le_one (le_max_right _ _)]
        exact ENNReal.ofReal_le_ofReal (by linarith [le_max_left (rWeight x - 1) 0])
      calc ENNReal.ofReal (rWeight x) * AL L x ≤ (1 + cc x) * AL L x := mul_le_mul' this le_rfl
        _ = AL L x + cc x * AL L x := by ring
    calc Fc ≤ ∑ H ∈ Finset.range H0, (bandE (AL L) H + bandE (fun x => cc x * Bx x) H) :=
          Finset.sum_le_sum fun H _ => h1 H
      _ = Ac + Cb := Finset.sum_add_distrib
  have hmain : Ar ≤ Cb + ENNReal.ofReal ρ * Ar + vtot := by
    refine (ENNReal.add_le_add_iff_left hAc_fin).1 ?_
    calc Ac + Ar ≤ Ac + Ar + ∑' x : ℕ+, BL L x := le_self_add
      _ = Fc + Fr + vtot := hid.symm
      _ ≤ (Ac + Cb) + ENNReal.ofReal ρ * Ar + vtot := by gcongr
      _ = Ac + (Cb + ENNReal.ofReal ρ * Ar + vtot) := by ring
  have hRHS : Cb + ENNReal.ofReal ρ * Ar + vtot ≠ ⊤ :=
    ENNReal.add_ne_top.2 ⟨ENNReal.add_ne_top.2 ⟨hCb_fin,
      ENNReal.mul_ne_top ENNReal.ofReal_ne_top hAr_fin⟩, vtot_ne_top⟩
  have hreal := ENNReal.toReal_mono hRHS hmain
  rw [ENNReal.toReal_add (ENNReal.add_ne_top.2 ⟨hCb_fin,
      ENNReal.mul_ne_top ENNReal.ofReal_ne_top hAr_fin⟩) vtot_ne_top,
    ENNReal.toReal_add hCb_fin (ENNReal.mul_ne_top ENNReal.ofReal_ne_top hAr_fin),
    ENNReal.toReal_mul, ENNReal.toReal_ofReal'] at hreal
  rw [hKr, ENNReal.le_ofReal_iff_toReal_le hAr_fin (by
    have := ENNReal.toReal_nonneg (a := Cb)
    have := ENNReal.toReal_nonneg (a := vtot)
    have : 0 < 1 - ρ' := by linarith
    positivity), le_div_iff₀ (by linarith)]
  nlinarith

/-! ## The sampled mass consumer: window arithmetic -/

theorem tau_eq_sum (m j : ℕ) : tau m j = ∑ i ∈ Finset.range j, ell (retR^[i] m) := by
  induction j with
  | zero => simp [tau]
  | succ j ih => rw [Finset.sum_range_succ, ← ih]; rfl

theorem two_pow_ell_le {x : ℕ} (hx : 1 ≤ x) : 2 ^ ell x ≤ x + 1 := by
  rcases le_total 1 (Nat.log 2 x) with h | h
  · have : ell x = Nat.log 2 x := by unfold ell; exact max_eq_right h
    rw [this]
    have := Nat.pow_log_le_self 2 (by omega : x ≠ 0)
    omega
  · have : ell x = 1 := by unfold ell; exact max_eq_left h
    rw [this]; omega

theorem ell_le_logb {y X : ℕ} (hy : 1 ≤ y) (hyX : y ≤ X) :
    (ell y : ℝ) ≤ Real.logb 2 ((X : ℝ) + 1) := by
  rw [Real.le_logb_iff_rpow_le (by norm_num) (by positivity), Real.rpow_natCast]
  have h1 : (2 : ℝ) ^ ell y ≤ (y : ℝ) + 1 := by exact_mod_cast two_pow_ell_le hy
  have h2 : (y : ℝ) ≤ X := by exact_mod_cast hyX
  linarith

theorem one_le_logb {X : ℕ} (hX : 1 ≤ X) : 1 ≤ Real.logb 2 ((X : ℝ) + 1) := by
  rw [Real.le_logb_iff_rpow_le (by norm_num) (by positivity), Real.rpow_one]
  have : (1 : ℝ) ≤ X := by exact_mod_cast hX
  linarith

theorem logb_le_sqrt {X : ℝ} (hX : 1 ≤ X) : Real.logb 2 (X + 1) ≤ 8 * Real.sqrt X := by
  have h1 : Real.log (X + 1) ≤ (X + 1) ^ (1 / 2 : ℝ) / (1 / 2) :=
    Real.log_le_rpow_div (by linarith) (by norm_num)
  rw [← Real.sqrt_eq_rpow] at h1
  have h2 : Real.sqrt (X + 1) ≤ 2 * Real.sqrt X := by
    rw [Real.sqrt_le_iff]
    refine ⟨by positivity, ?_⟩
    rw [mul_pow, Real.sq_sqrt (by linarith)]
    nlinarith
  have hl2 : (1 / 2 : ℝ) < Real.log 2 := by linarith [Real.log_two_gt_d9]
  unfold Real.logb
  rw [div_le_iff₀ (by linarith)]
  have h3 : 0 ≤ Real.sqrt X := Real.sqrt_nonneg X
  have h4 : 0 ≤ Real.sqrt (X + 1) := Real.sqrt_nonneg _
  have h5 : Real.log (X + 1) ≤ 2 * Real.sqrt (X + 1) := by linarith
  nlinarith

theorem step_growth {y w : ℕ} (hy : 1 ≤ y) (hw : w ≤ ell y) :
    (collatzT^[w] y : ℝ) + 1 ≤ ((y : ℝ) + 1) ^ (Real.logb 2 3) := by
  set c : ℝ := Real.logb 2 (3 / 2) with hc
  have hc0 : 0 ≤ c := Real.logb_nonneg (by norm_num) (by norm_num)
  have hy0 : (0 : ℝ) < (y : ℝ) + 1 := by positivity
  have h3 : (3 / 2 : ℝ) = 2 ^ c := (Real.rpow_logb (by norm_num) (by norm_num) (by norm_num)).symm
  have hell : (2 : ℝ) ^ ell y ≤ (y : ℝ) + 1 := by exact_mod_cast two_pow_ell_le hy
  have h4 : (3 / 2 : ℝ) ^ ell y ≤ ((y : ℝ) + 1) ^ c := by
    have : (3 / 2 : ℝ) ^ ell y = ((2 : ℝ) ^ ell y) ^ c := by
      rw [h3, ← Real.rpow_natCast, ← Real.rpow_mul (by norm_num), ← Real.rpow_natCast,
        ← Real.rpow_mul (by norm_num), mul_comm]
    rw [this]
    exact Real.rpow_le_rpow (by positivity) hell hc0
  have h5 : (3 / 2 : ℝ) ^ w ≤ (3 / 2 : ℝ) ^ ell y := pow_le_pow_right₀ (by norm_num) hw
  have h6 : Real.logb 2 3 = c + 1 := by
    rw [hc, show (3 : ℝ) = 3 / 2 * 2 by norm_num, Real.logb_mul (by norm_num) (by norm_num),
      Real.logb_self_eq_one (by norm_num)]
    norm_num
  rw [h6, Real.rpow_add hy0, Real.rpow_one]
  refine le_trans (T_add_one_le y w) ?_
  exact mul_le_mul_of_nonneg_right (le_trans h5 h4) hy0.le

/-- The ordinary prefix `x_0, ..., x_t` of the orbit of `m` is distinct. -/
def Dist (m t : ℕ) : Prop :=
  ∀ i j : ℕ, i ≤ t → j ≤ t → collatzT^[i] m = collatzT^[j] m → i = j

/-- The largest sampled state on a distinct prefix is bounded by the
sampled-mass consumer's polynomial bound. -/
theorem exc_sample {m : ℕ} (hm : 1 ≤ m) {Bm : ℝ} (hB : ∀ j, lam (tau m j) m ≤ Bm) {t : ℕ}
    (hd : Dist m t) {j : ℕ} (hj : tau m j ≤ t) :
    ((retR^[j] m : ℕ) : ℝ) ≤ (48 * ((m : ℝ) * Bm) ^ 6) ^ (2 / 9 : ℝ) := by
  classical
  set J : Finset ℕ := (Finset.range (t + 1)).filter (fun j' => tau m j' ≤ t) with hJ
  have hjJ : j ∈ J := by
    rw [hJ, Finset.mem_filter, Finset.mem_range]
    exact ⟨by have := le_tau m j; omega, hj⟩
  obtain ⟨jm, hjmJ, hmax⟩ := Finset.exists_max_image J (fun j' => retR^[j'] m) ⟨j, hjJ⟩
  have hjmt : tau m jm ≤ t := (Finset.mem_filter.1 hjmJ).2
  suffices h : ((retR^[jm] m : ℕ) : ℝ) ≤ (48 * ((m : ℝ) * Bm) ^ 6) ^ (2 / 9 : ℝ) by
    refine le_trans ?_ h
    exact_mod_cast hmax j hjJ
  set X : ℕ := retR^[jm] m with hX
  have hXpos : 1 ≤ X := retR_iter_pos (by omega) jm
  have hle : ∀ j' ≤ jm, retR^[j'] m ≤ X := by
    intro j' hj'
    refine hmax j' ?_
    rw [hJ, Finset.mem_filter, Finset.mem_range]
    have h1 := (tau_strictMono m).monotone hj'
    have h2 := le_tau m jm
    refine ⟨by omega, by omega⟩
  have hinj : Set.InjOn (fun j' => retR^[j'] m) (Finset.range (jm + 1) : Set ℕ) := by
    intro a ha b hb hab
    simp only [Finset.coe_range, Set.mem_Iio] at ha hb
    simp only at hab
    rw [retR_iter_eq, retR_iter_eq] at hab
    have h1 := (tau_strictMono m).monotone (show a ≤ jm by omega)
    have h2 := (tau_strictMono m).monotone (show b ≤ jm by omega)
    exact (tau_strictMono m).injective (hd _ _ (by omega) (by omega) hab)
  have hcard : jm + 1 ≤ X := by
    have := Finset.card_le_card_of_injOn (fun j' => retR^[j'] m) (s := Finset.range (jm + 1))
      (t := Finset.Icc 1 X) (fun j' hj' => by
        simp only [Finset.coe_Icc, Set.mem_Icc]
        simp only [Finset.mem_coe, Finset.mem_range] at hj'
        exact ⟨retR_iter_pos (by omega) j', hle j' (by omega)⟩) hinj
    simpa using this
  set L2 : ℝ := Real.logb 2 ((X : ℝ) + 1) with hL2
  have hL21 : 1 ≤ L2 := one_le_logb hXpos
  have hτ : (tau m jm : ℝ) ≤ jm * L2 := by
    rw [tau_eq_sum]
    push_cast
    calc ∑ i ∈ Finset.range jm, (ell (retR^[i] m) : ℝ) ≤ ∑ i ∈ Finset.range jm, L2 := by
          refine Finset.sum_le_sum fun i hi => ?_
          simp only [Finset.mem_range] at hi
          exact ell_le_logb (retR_iter_pos (by omega) i) (hle i (by omega))
      _ = jm * L2 := by simp
  have hτ1 : (tau m jm : ℝ) + 1 ≤ X * L2 := by
    have : (jm : ℝ) + 1 ≤ X := by exact_mod_cast hcard
    nlinarith
  have hdτ : ∀ i j : ℕ, i ≤ tau m jm → j ≤ tau m jm →
      Collatz.L13350.orbit m i = Collatz.L13350.orbit m j → i = j :=
    fun i j hi hj h => hd i j (by omega) (by omega) h
  have hc6 := Collatz.L13350.carry_pow_six_le (m := m) (tau m jm) hdτ
  have hid := Collatz.L13350.carry_identity hm (tau m jm)
  have hXτ : Collatz.L13350.orbit m (tau m jm) = X := by
    unfold Collatz.L13350.orbit; rw [← retR_iter_eq]
  rw [hXτ, ← lam_eq_coeffLambda] at hid
  set q : ℝ := (m : ℝ) * lam (tau m jm) m with hq
  set cc : ℝ := Collatz.L13350.carry m (tau m jm) with hcc
  have hq0 : 0 ≤ q := mul_nonneg (by positivity) (lam_pos _ _).le
  have hqa : q ≤ (m : ℝ) * Bm :=
    mul_le_mul_of_nonneg_left (hB jm) (by positivity)
  have hcc0 : 0 ≤ cc := by linarith [carry_ge_one m (tau m jm)]
  have hX6 : (X : ℝ) ^ 6 ≤ ((m : ℝ) * Bm) ^ 6 * (6 * ((tau m jm : ℝ) + 1)) := by
    have : (X : ℝ) = q * cc := by rw [hid]
    rw [this, mul_pow]
    exact mul_le_mul (pow_le_pow_left₀ hq0 hqa 6) hc6 (by positivity) (by
      have := hq0.trans hqa; positivity)
  have ha0 : 0 ≤ ((m : ℝ) * Bm) ^ 6 := by
    have := hq0.trans hqa; positivity
  have hXr : (0 : ℝ) < X := by exact_mod_cast hXpos
  have hX5 : (X : ℝ) ^ 5 ≤ 6 * ((m : ℝ) * Bm) ^ 6 * L2 := by
    have h1 : (X : ℝ) * (X : ℝ) ^ 5 ≤ (X : ℝ) * (6 * ((m : ℝ) * Bm) ^ 6 * L2) := by
      calc (X : ℝ) * (X : ℝ) ^ 5 = (X : ℝ) ^ 6 := by ring
        _ ≤ ((m : ℝ) * Bm) ^ 6 * (6 * ((tau m jm : ℝ) + 1)) := hX6
        _ ≤ ((m : ℝ) * Bm) ^ 6 * (6 * (X * L2)) :=
            mul_le_mul_of_nonneg_left (by linarith) ha0
        _ = (X : ℝ) * (6 * ((m : ℝ) * Bm) ^ 6 * L2) := by ring
    exact le_of_mul_le_mul_left h1 hXr
  have hX5' : (X : ℝ) ^ 5 ≤ 48 * ((m : ℝ) * Bm) ^ 6 * Real.sqrt X := by
    have := logb_le_sqrt (X := (X : ℝ)) (by exact_mod_cast hXpos)
    calc (X : ℝ) ^ 5 ≤ 6 * ((m : ℝ) * Bm) ^ 6 * L2 := hX5
      _ ≤ 6 * ((m : ℝ) * Bm) ^ 6 * (8 * Real.sqrt X) :=
          mul_le_mul_of_nonneg_left this (by positivity)
      _ = 48 * ((m : ℝ) * Bm) ^ 6 * Real.sqrt X := by ring
  have hX9 : (X : ℝ) ^ 9 ≤ (48 * ((m : ℝ) * Bm) ^ 6) ^ 2 := by
    have h1 : ((X : ℝ) ^ 5) ^ 2 ≤ (48 * ((m : ℝ) * Bm) ^ 6 * Real.sqrt X) ^ 2 :=
      pow_le_pow_left₀ (by positivity) hX5' 2
    rw [mul_pow, Real.sq_sqrt hXr.le] at h1
    have h2 : (X : ℝ) * (X : ℝ) ^ 9 ≤ (X : ℝ) * (48 * ((m : ℝ) * Bm) ^ 6) ^ 2 := by
      calc (X : ℝ) * (X : ℝ) ^ 9 = ((X : ℝ) ^ 5) ^ 2 := by ring
        _ ≤ _ := h1
        _ = _ := by ring
    exact le_of_mul_le_mul_left h2 hXr
  have hY : ((48 * ((m : ℝ) * Bm) ^ 6) ^ (2 / 9 : ℝ)) ^ 9 = (48 * ((m : ℝ) * Bm) ^ 6) ^ 2 := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by positivity)]
    norm_num
  refine le_of_pow_le_pow_left₀ (n := 9) (by norm_num) (by positivity) ?_
  rw [hY]; exact hX9

/-- On a distinct prefix every state is below the polynomial height bound. -/
theorem exc_window {m : ℕ} (hm : 1 ≤ m) {Bm : ℝ} (hB : ∀ j, lam (tau m j) m ≤ Bm) {t : ℕ}
    (hd : Dist m t) {u : ℕ} (hu : u ≤ t) :
    (collatzT^[u] m : ℝ) + 1 ≤
      (((48 * ((m : ℝ) * Bm) ^ 6) ^ (2 / 9 : ℝ)) + 1) ^ (Real.logb 2 3) := by
  classical
  set j : ℕ := Nat.findGreatest (fun j' => tau m j' ≤ u) u with hj
  have hj1 : tau m j ≤ u := Nat.findGreatest_spec (P := fun j' => tau m j' ≤ u) (m := 0) (Nat.zero_le u)
    (by simp [tau])
  have hj2 : u < tau m (j + 1) := by
    by_contra hcon
    have h1 : tau m (j + 1) ≤ u := not_lt.1 hcon
    have h2 := le_tau m (j + 1)
    exact Nat.findGreatest_is_greatest (P := fun j' => tau m j' ≤ u) (Nat.lt_succ_self j)
      (by omega) h1
  set w : ℕ := u - tau m j with hw
  have hu' : u = tau m j + w := by omega
  have hwell : w ≤ ell (retR^[j] m) := by
    have : tau m (j + 1) = tau m j + ell (retR^[j] m) := rfl
    omega
  have hy : 1 ≤ retR^[j] m := retR_iter_pos (by omega) j
  have hstep := step_growth hy hwell
  have hT : collatzT^[u] m = collatzT^[w] (retR^[j] m) := by
    rw [retR_iter_eq, ← iter_add, ← hu']
  rw [hT]
  refine le_trans hstep ?_
  have hY := exc_sample hm hB hd (j := j) (by omega)
  have he : 0 ≤ Real.logb 2 3 := Real.logb_nonneg (by norm_num) (by norm_num)
  exact Real.rpow_le_rpow (by positivity) (by linarith) he

theorem exc_all {m : ℕ} (hm : 1 ≤ m) {Bm : ℝ} (hB : ∀ j, lam (tau m j) m ≤ Bm) (t : ℕ) :
    (collatzT^[t] m : ℝ) + 1 ≤
      (((48 * ((m : ℝ) * Bm) ^ 6) ^ (2 / 9 : ℝ)) + 1) ^ (Real.logb 2 3) := by
  classical
  set E : ℝ := (((48 * ((m : ℝ) * Bm) ^ 6) ^ (2 / 9 : ℝ)) + 1) ^ (Real.logb 2 3) with hE
  set N : ℕ := ⌈E⌉₊ with hN
  have hbound : ∀ t', Dist m t' → ∀ u ≤ t', collatzT^[u] m ≤ N := by
    intro t' hd u hu
    have h := exc_window hm hB hd hu
    have h2 : (collatzT^[u] m : ℝ) ≤ N := by
      have := Nat.le_ceil E
      linarith
    exact_mod_cast h2
  have hlen : ∀ t', Dist m t' → t' + 1 ≤ N := by
    intro t' hd
    have := Finset.card_le_card_of_injOn (fun u => collatzT^[u] m) (s := Finset.range (t' + 1))
      (t := Finset.Icc 1 N) (fun u hu => by
        simp only [Finset.coe_Icc, Set.mem_Icc]
        simp only [Finset.mem_coe, Finset.mem_range] at hu
        exact ⟨iterate_pos u (by omega), hbound t' hd u (by omega)⟩) (by
        intro a ha b hb hab
        simp only [Finset.coe_range, Set.mem_Iio] at ha hb
        exact hd a b (by omega) (by omega) hab)
    simpa using this
  have hnd : ¬ Dist m N := fun hd => by have := hlen N hd; omega
  have hex : ∃ j, ∃ i, i < j ∧ collatzT^[i] m = collatzT^[j] m := by
    unfold Dist at hnd
    push Not at hnd
    obtain ⟨i, j, _, _, hij, hne⟩ := hnd
    rcases lt_or_gt_of_ne hne with h | h
    · exact ⟨j, i, h, hij⟩
    · exact ⟨i, j, h, hij.symm⟩
  set r : ℕ := Nat.find hex with hr
  have hr1 : 1 ≤ r := by
    rcases Nat.eq_zero_or_pos r with h | h
    · have := Nat.find_spec hex
      rw [← hr, h] at this
      obtain ⟨i, hi, _⟩ := this
      omega
    · exact h
  obtain ⟨i0, hi0, hi0e⟩ := Nat.find_spec hex
  have hdr : Dist m (r - 1) := by
    intro a b ha hb hab
    by_contra hne
    rcases lt_or_gt_of_ne hne with h | h
    · exact Nat.find_min hex (show b < r by omega) ⟨a, h, hab⟩
    · exact Nat.find_min hex (show a < r by omega) ⟨b, h, hab.symm⟩
  have hcl : ∀ t', ∃ u ≤ r - 1, collatzT^[t'] m = collatzT^[u] m := by
    intro t'
    induction t' with
    | zero => exact ⟨0, by omega, rfl⟩
    | succ t' ih =>
      obtain ⟨u, hu, hue⟩ := ih
      have e : collatzT (collatzT^[u] m) = collatzT^[u + 1] m :=
        (Function.iterate_succ_apply' collatzT u m).symm
      rw [Function.iterate_succ_apply', hue, e]
      by_cases hlt : u + 1 ≤ r - 1
      · exact ⟨u + 1, hlt, rfl⟩
      · have : u + 1 = r := by omega
        rw [this]
        exact ⟨i0, by omega, hi0e.symm⟩
  obtain ⟨u, hu, hue⟩ := hcl t
  rw [hue]
  exact exc_window hm hB hdr hu

/-! ## `Gtot` finite gives the orbit-height bound -/

theorem rpow_s_pow_four {u : ℝ} (hu : 0 ≤ u) : (u ^ s) ^ 4 = u := by
  rw [s_eq, ← Real.rpow_natCast, ← Real.rpow_mul hu]
  norm_num

theorem vW_ge (m : ℕ) : 1 / ((m : ℝ) + 1) ^ (5 / 4 : ℝ) ≤ vW m := by
  unfold vW
  have h1 : (1 : ℝ) ≤ 2 ^ padicValNat 3 (m + 1) := one_le_pow₀ (by norm_num)
  exact div_le_div_of_nonneg_right h1 (by positivity)

theorem rpow_five_quarter_pow_four (y : ℝ) (hy : 0 ≤ y) :
    (y ^ (5 / 4 : ℝ)) ^ 4 = y ^ 5 := by
  rw [← Real.rpow_natCast, ← Real.rpow_mul hy]
  norm_num

theorem a_bound {m : ℕ} {C0 : ℝ} (hC0 : 0 ≤ C0) :
    (m : ℝ) * (C0 / vW m) ^ 4 ≤ C0 ^ 4 * ((m : ℝ) + 1) ^ 6 := by
  have hy : (0 : ℝ) < (m : ℝ) + 1 := by positivity
  have hv := vW_ge m
  have hvpos : 0 < vW m := by
    unfold vW; positivity
  have h1 : C0 / vW m ≤ C0 * ((m : ℝ) + 1) ^ (5 / 4 : ℝ) := by
    rw [div_le_iff₀ hvpos]
    have : C0 * ((m : ℝ) + 1) ^ (5 / 4 : ℝ) * vW m ≥ C0 * ((m : ℝ) + 1) ^ (5 / 4 : ℝ) *
        (1 / ((m : ℝ) + 1) ^ (5 / 4 : ℝ)) :=
      mul_le_mul_of_nonneg_left hv (by positivity)
    have h2 : C0 * ((m : ℝ) + 1) ^ (5 / 4 : ℝ) * (1 / ((m : ℝ) + 1) ^ (5 / 4 : ℝ)) = C0 := by
      field_simp
    linarith
  have h3 : (C0 / vW m) ^ 4 ≤ (C0 * ((m : ℝ) + 1) ^ (5 / 4 : ℝ)) ^ 4 :=
    pow_le_pow_left₀ (by positivity) h1 4
  rw [mul_pow, rpow_five_quarter_pow_four _ hy.le] at h3
  have hm : (m : ℝ) ≤ (m : ℝ) + 1 := by linarith
  calc (m : ℝ) * (C0 / vW m) ^ 4 ≤ ((m : ℝ) + 1) * (C0 ^ 4 * ((m : ℝ) + 1) ^ 5) :=
        mul_le_mul hm h3 (by positivity) (by positivity)
    _ = C0 ^ 4 * ((m : ℝ) + 1) ^ 6 := by ring

theorem excConsumer_holds : excConsumer := by
  intro hg
  set C0 : ℝ := gtot.toReal with hC0
  have hC00 : 0 ≤ C0 := ENNReal.toReal_nonneg
  set K1 : ℝ := (48 * C0 ^ 24) ^ (2 / 9 : ℝ) + 1 with hK1
  set e : ℝ := Real.logb 2 3 with he
  have he0 : 0 ≤ e := Real.logb_nonneg (by norm_num) (by norm_num)
  have hK10 : 0 ≤ K1 := by positivity
  refine ⟨K1 ^ e, fun m hm t => ?_⟩
  set m' : ℕ+ := ⟨m, hm⟩ with hm'
  have hvpos : 0 < vW m := vW_pos m
  have hB : ∀ j, lam (tau m j) m ≤ (C0 / vW m) ^ 4 := by
    intro j
    have h1 : vW m * lam (tau m j) m ^ s ≤ C0 := by
      have := wt_le_gtot m' j
      unfold wt at this
      exact (ENNReal.ofReal_le_iff_le_toReal hg).1 this
    have h2 : lam (tau m j) m ^ s ≤ C0 / vW m := by
      rw [le_div_iff₀ hvpos]; linarith
    calc lam (tau m j) m = (lam (tau m j) m ^ s) ^ 4 := (rpow_s_pow_four (lam_pos _ _).le).symm
      _ ≤ (C0 / vW m) ^ 4 := pow_le_pow_left₀ (Real.rpow_nonneg (lam_pos _ _).le _) h2 4
  have hmain := exc_all hm hB t
  set a : ℝ := (m : ℝ) * (C0 / vW m) ^ 4 with ha
  have ha0 : 0 ≤ a := by positivity
  have ha1 : a ≤ C0 ^ 4 * ((m : ℝ) + 1) ^ 6 := a_bound hC00
  have hy : (1 : ℝ) ≤ (m : ℝ) + 1 := by
    have : (0 : ℝ) ≤ m := by positivity
    linarith
  set y : ℝ := (m : ℝ) + 1 with hy_def
  have hy0 : 0 ≤ y := by linarith
  have ha6 : 48 * a ^ 6 ≤ 48 * C0 ^ 24 * y ^ 36 := by
    have h1 : a ^ 6 ≤ (C0 ^ 4 * y ^ 6) ^ 6 := pow_le_pow_left₀ ha0 ha1 6
    calc 48 * a ^ 6 ≤ 48 * (C0 ^ 4 * y ^ 6) ^ 6 := by linarith
      _ = 48 * C0 ^ 24 * y ^ 36 := by ring
  have hY : (48 * a ^ 6) ^ (2 / 9 : ℝ) ≤ (48 * C0 ^ 24) ^ (2 / 9 : ℝ) * y ^ 8 := by
    have h1 : (48 * a ^ 6) ^ (2 / 9 : ℝ) ≤ (48 * C0 ^ 24 * y ^ 36) ^ (2 / 9 : ℝ) :=
      Real.rpow_le_rpow (by positivity) ha6 (by norm_num)
    refine le_trans h1 (le_of_eq ?_)
    rw [Real.mul_rpow (by positivity) (by positivity)]
    congr 1
    rw [← Real.rpow_natCast, ← Real.rpow_mul hy0]
    norm_num
  have hy8 : (1 : ℝ) ≤ y ^ 8 := one_le_pow₀ hy
  have hYK : (48 * a ^ 6) ^ (2 / 9 : ℝ) + 1 ≤ K1 * y ^ 8 := by
    rw [hK1]
    nlinarith [Real.rpow_nonneg (show (0 : ℝ) ≤ 48 * C0 ^ 24 by positivity) (2 / 9 : ℝ)]
  calc (collatzT^[t] m : ℝ) + 1 ≤ ((48 * a ^ 6) ^ (2 / 9 : ℝ) + 1) ^ e := hmain
    _ ≤ (K1 * y ^ 8) ^ e := Real.rpow_le_rpow (by positivity) hYK he0
    _ = K1 ^ e * y ^ (8 * e) := by
        rw [Real.mul_rpow hK10 (by positivity)]
        congr 1
        rw [← Real.rpow_natCast, ← Real.rpow_mul hy0]
        norm_num

theorem noDivergent_of_exc (hexc : ∃ C : ℝ, ∀ m : ℕ, 1 ≤ m → ∀ t : ℕ,
    (collatzT^[t] m : ℝ) + 1 ≤ C * ((m : ℝ) + 1) ^ (8 * Real.logb 2 3)) :
    Collatz.L529.statement := by
  intro n hn hdiv
  obtain ⟨C, hC⟩ := hexc
  have hev := hdiv.eventually_gt_atTop ⌈C * ((n : ℝ) + 1) ^ (8 * Real.logb 2 3)⌉₊
  obtain ⟨k, hk⟩ := hev.exists
  have h1 := hC n hn k
  have h2 : (⌈C * ((n : ℝ) + 1) ^ (8 * Real.logb 2 3)⌉₊ : ℝ) < (collatzT^[k] n : ℝ) := by
    exact_mod_cast hk
  have h3 := Nat.le_ceil (C * ((n : ℝ) + 1) ^ (8 * Real.logb 2 3))
  linarith

theorem gtot_ne_top_of_drift {H0 : ℕ} {ρ : ℝ} (hρ : ρ < 1)
    (hdr : ∀ L H : ℕ, H0 ≤ H → bandFlux L H ≤ ρ * bandMass L H) : gtot ≠ ⊤ := by
  obtain ⟨Kc, Kr, hKc, hKr, h⟩ := rest_mass_bound H0 ρ hρ hdr
  refine ne_top_of_le_ne_top (ENNReal.add_ne_top.2 ⟨hKc, hKr⟩) (gtot_le (Kc + Kr) fun L => ?_)
  rw [← tsum_AL, band_decomp, tsum_split _ H0]
  exact add_le_add (h L).1 (h L).2

theorem driftConsumer_holds : driftConsumer := by
  rintro ⟨H0, ρ, hρ, hdr⟩
  have hg := gtot_ne_top_of_drift hρ hdr
  exact ⟨hg, noDivergent_of_exc (excConsumer_holds hg)⟩

/-! ## The absolute supplier -/

theorem phi_pos : 0 < phi := by
  unfold phi; linarith [c0_pos, c1_pos]

theorem phi_lt_one : phi < 1 := by
  have h0 : c0 < 0.85 := by
    refine lt_of_pow_lt_pow_left₀ 4 (by norm_num) ?_
    have : c0 ^ 4 = 1 / 2 := by
      unfold c0
      rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
      norm_num
    rw [this]; norm_num
  have h1 : c1 < 1.11 := by
    refine lt_of_pow_lt_pow_left₀ 4 (by norm_num) ?_
    have : c1 ^ 4 = 3 / 2 := by
      unfold c1
      rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
      norm_num
    rw [this]; norm_num
  unfold phi; linarith

open Classical in
theorem bandRestrict_nonneg (L H : ℕ) (x : ℕ+) : 0 ≤ bandRestrict L H x := by
  unfold bandRestrict
  split_ifs
  · exact ENNReal.toReal_nonneg
  · exact le_rfl

open Classical in
theorem bandRestrict_supp (L H : ℕ) (x : ℕ+) (hx : (x : ℕ) ∉ sizeBand H) :
    bandRestrict L H x = 0 := by
  unfold bandRestrict
  rw [ite_no hx]

theorem bandRestrict_summable (L H : ℕ) : Summable (bandRestrict L H) :=
  summable_of_ne_finset_zero (s := bandSet H) fun x hx =>
    bandRestrict_supp L H x (fun h => hx (mem_bandSet.2 h))

theorem tsum_bandRestrict (L H : ℕ) : ∑' x : ℕ+, bandRestrict L H x = bandMass L H := rfl

theorem bandMass_nonneg (L H : ℕ) : 0 ≤ bandMass L H := by
  rw [← tsum_bandRestrict]
  exact tsum_nonneg (bandRestrict_nonneg L H)

theorem walsh_prod_le (S0 : ℝ) (H1 : ℕ)
    (hS : ∀ L H : ℕ, H1 ≤ H → bandMass L H ≠ 0 →
      (∑ xi ∈ (Finset.range H).powerset,
        |kappa| ^ xi.card * |walsh (bandRestrict L H) xi|) / bandMass L H ≤ S0)
    (L H u : ℕ) (hu : u ≤ H) (hH : H1 ≤ H) :
    ∑' x : ℕ+, bandRestrict L H x * lam u x ^ (1 / 4 : ℝ) ≤
      phi ^ u * (max S0 0 * bandMass L H) := by
  rw [(productIdentity_holds) _ (bandRestrict_nonneg L H) (bandRestrict_summable L H) u]
  refine mul_le_mul_of_nonneg_left ?_ (pow_nonneg phi_pos.le u)
  by_cases hm : bandMass L H = 0
  · have h0 : ∀ x, bandRestrict L H x = 0 := by
      intro x
      have hs := bandRestrict_summable L H
      have h1 : bandRestrict L H x ≤ ∑' y : ℕ+, bandRestrict L H y :=
        hs.le_tsum x (fun j _ => bandRestrict_nonneg L H j)
      rw [tsum_bandRestrict, hm] at h1
      exact le_antisymm h1 (bandRestrict_nonneg L H x)
    have hw : ∀ xi, walsh (bandRestrict L H) xi = 0 := fun xi => by
      unfold walsh; simp [h0]
    simp [hw, hm]
  · have hpos : 0 < bandMass L H := lt_of_le_of_ne (bandMass_nonneg L H) (Ne.symm hm)
    have h1 := hS L H hH hm
    rw [div_le_iff₀ hpos] at h1
    calc ∑ xi ∈ (Finset.range u).powerset, kappa ^ xi.card * walsh (bandRestrict L H) xi
        ≤ ∑ xi ∈ (Finset.range u).powerset, |kappa| ^ xi.card * |walsh (bandRestrict L H) xi| := by
          refine Finset.sum_le_sum fun xi _ => ?_
          rw [← abs_pow, ← abs_mul]
          exact le_abs_self _
      _ ≤ ∑ xi ∈ (Finset.range H).powerset, |kappa| ^ xi.card * |walsh (bandRestrict L H) xi| :=
          Finset.sum_le_sum_of_subset_of_nonneg
            (Finset.powerset_mono.2 (Finset.range_mono hu))
            (fun xi _ _ => by positivity)
      _ ≤ S0 * bandMass L H := h1
      _ ≤ max S0 0 * bandMass L H := mul_le_mul_of_nonneg_right (le_max_left _ _) hpos.le

open Classical in
theorem flux_le (S0 : ℝ) (H1 : ℕ)
    (hS : ∀ L H : ℕ, H1 ≤ H → bandMass L H ≠ 0 →
      (∑ xi ∈ (Finset.range H).powerset,
        |kappa| ^ xi.card * |walsh (bandRestrict L H) xi|) / bandMass L H ≤ S0)
    (L H : ℕ) (hH : H1 ≤ H) (hH1 : 1 ≤ H) :
    bandFlux L H ≤ phi ^ H * (max S0 0 * bandMass L H) := by
  have h := walsh_prod_le S0 H1 hS L H H le_rfl hH
  refine le_trans (le_of_eq ?_) h
  unfold bandFlux
  refine tsum_congr fun x => ?_
  unfold bandRestrict
  by_cases hx : (x : ℕ) ∈ sizeBand H
  · rw [ite_yes hx, ite_yes hx]
    unfold rWeight
    rw [ell_of_mem_band hH1 hx]
    rfl
  · rw [ite_no hx, ite_no hx, zero_mul]

theorem exists_drift_of_absolute (S0 : ℝ) (H1 : ℕ)
    (hS : ∀ L H : ℕ, H1 ≤ H → bandMass L H ≠ 0 →
      (∑ xi ∈ (Finset.range H).powerset,
        |kappa| ^ xi.card * |walsh (bandRestrict L H) xi|) / bandMass L H ≤ S0) :
    ∃ (H0 : ℕ) (ρ : ℝ), 1 ≤ H0 ∧ H1 ≤ H0 ∧ ρ < 1 ∧
      ∀ L H : ℕ, H0 ≤ H → bandFlux L H ≤ ρ * bandMass L H := by
  set S0' : ℝ := max S0 0 with hS0'
  have hS00 : 0 ≤ S0' := le_max_right _ _
  obtain ⟨n, hn⟩ := exists_pow_lt_of_lt_one (show (0 : ℝ) < 1 / (S0' + 1) by positivity)
    phi_lt_one
  refine ⟨max (max H1 n) 1, phi ^ (max (max H1 n) 1) * S0', le_max_right _ _,
    le_trans (le_max_left _ _) (le_max_left _ _), ?_, fun L H hH => ?_⟩
  · have h1 : phi ^ (max (max H1 n) 1) ≤ phi ^ n :=
      pow_le_pow_of_le_one phi_pos.le phi_lt_one.le
        (le_trans (le_max_right _ _) (le_max_left _ _))
    have h2 : phi ^ n * S0' < 1 := by
      have : phi ^ n * (S0' + 1) < 1 := by
        have := mul_lt_mul_of_pos_right hn (show (0 : ℝ) < S0' + 1 by positivity)
        rwa [one_div, inv_mul_cancel₀ (by positivity)] at this
      nlinarith [pow_pos phi_pos n]
    calc phi ^ (max (max H1 n) 1) * S0' ≤ phi ^ n * S0' := mul_le_mul_of_nonneg_right h1 hS00
      _ < 1 := h2
  · have hH1' : H1 ≤ H := le_trans (le_trans (le_max_left _ _) (le_max_left _ _)) hH
    have hH1'' : 1 ≤ H := le_trans (le_max_right _ _) hH
    refine le_trans (flux_le S0 H1 hS L H hH1' hH1'') ?_
    have h1 : phi ^ H ≤ phi ^ (max (max H1 n) 1) := pow_le_pow_of_le_one phi_pos.le
      phi_lt_one.le hH
    have h2 : 0 ≤ S0' * bandMass L H := mul_nonneg hS00 (bandMass_nonneg L H)
    calc phi ^ H * (S0' * bandMass L H) ≤ phi ^ (max (max H1 n) 1) * (S0' * bandMass L H) :=
          mul_le_mul_of_nonneg_right h1 h2
      _ = phi ^ (max (max H1 n) 1) * S0' * bandMass L H := by ring

/-! ## The ordinary Green norm as a sum over windows -/

/-- The payment `sum_(u < ell(x)) lambda_u(x)^s` of one window started at `x`. -/
noncomputable def winP (x : ℕ) : ENNReal :=
  ∑ u ∈ Finset.range (ell x), ENNReal.ofReal (lam u x ^ s)

theorem winP_ne_top (x : ℕ) : winP x ≠ ⊤ :=
  (ENNReal.sum_lt_top.2 fun _ _ => ENNReal.ofReal_lt_top).ne

theorem window_index (m t : ℕ) :
    tau m (Nat.findGreatest (fun j => tau m j ≤ t) t) ≤ t ∧
      t < tau m (Nat.findGreatest (fun j => tau m j ≤ t) t + 1) := by
  classical
  set j : ℕ := Nat.findGreatest (fun j' => tau m j' ≤ t) t with hj
  have hj1 : tau m j ≤ t := Nat.findGreatest_spec (P := fun j' => tau m j' ≤ t) (m := 0)
    (Nat.zero_le t) (by simp [tau])
  refine ⟨hj1, ?_⟩
  by_contra hcon
  have h1 : tau m (j + 1) ≤ t := not_lt.1 hcon
  have h2 := le_tau m (j + 1)
  exact Nat.findGreatest_is_greatest (P := fun j' => tau m j' ≤ t) (Nat.lt_succ_self j)
    (by omega) h1

theorem window_term (m j u : ℕ) :
    ENNReal.ofReal (vW m * lam (tau m j + u) m ^ s) =
      wt m j * ENNReal.ofReal (lam u (retR^[j] m) ^ s) := by
  unfold wt
  rw [lam_add, ← retR_iter_eq, Real.mul_rpow (lam_pos _ _).le (lam_pos _ _).le,
    ← ENNReal.ofReal_mul (mul_nonneg (vW_pos m).le (Real.rpow_nonneg (lam_pos _ _).le _))]
  congr 1
  ring

theorem green_source_le (m : ℕ) :
    ∑' t : ℕ, ENNReal.ofReal (vW m * lam t m ^ s) ≤ ∑' j : ℕ, wt m j * winP (retR^[j] m) := by
  classical
  set J : ℕ → ℕ := fun t => Nat.findGreatest (fun j => tau m j ≤ t) t with hJ
  set G : ℕ × ℕ → ENNReal := fun q => if q.2 < ell (retR^[q.1] m) then
    ENNReal.ofReal (vW m * lam (tau m q.1 + q.2) m ^ s) else 0 with hG
  set g : ℕ → ℕ × ℕ := fun t => (J t, t - tau m (J t)) with hg
  have hspec : ∀ t, tau m (J t) ≤ t ∧ t < tau m (J t + 1) := fun t => window_index m t
  have hinj : Function.Injective g := by
    intro t t' h
    simp only [hg, Prod.mk.injEq] at h
    have h1 := (hspec t).1
    have h2 := (hspec t').1
    obtain ⟨hJe, hue⟩ := h
    have : tau m (J t) = tau m (J t') := by rw [hJe]
    omega
  have hGg : ∀ t, G (g t) = ENNReal.ofReal (vW m * lam t m ^ s) := by
    intro t
    obtain ⟨h1, h2⟩ := hspec t
    have h3 : t - tau m (J t) < ell (retR^[J t] m) := by
      have : tau m (J t + 1) = tau m (J t) + ell (retR^[J t] m) := rfl
      omega
    have e : tau m (J t) + (t - tau m (J t)) = t := by omega
    simp only [hG, hg]
    rw [ite_yes h3, e]
  calc ∑' t : ℕ, ENNReal.ofReal (vW m * lam t m ^ s) = ∑' t : ℕ, G (g t) :=
        tsum_congr fun t => (hGg t).symm
    _ ≤ ∑' q : ℕ × ℕ, G q := ENNReal.tsum_comp_le_tsum_of_injective hinj G
    _ = ∑' j : ℕ, ∑' u : ℕ, G (j, u) := ENNReal.tsum_prod (f := fun j u => G (j, u))
    _ = ∑' j : ℕ, wt m j * winP (retR^[j] m) := by
        refine tsum_congr fun j => ?_
        rw [tsum_eq_sum (s := Finset.range (ell (retR^[j] m))) (fun u hu => by
          simp only [hG]
          rw [ite_no (by simpa using hu)])]
        unfold winP
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun u hu => ?_
        simp only [hG]
        rw [ite_yes (by simpa using hu), window_term]

theorem green_le : greenM ≤ ∑' p : ℕ+ × ℕ, wt p.1 p.2 * winP (pt p) := by
  unfold greenM
  rw [ENNReal.tsum_prod (f := fun (m : ℕ+) (j : ℕ) => wt m j * winP (pt (m, j)))]
  exact ENNReal.tsum_le_tsum fun m => green_source_le m

open Classical in
theorem band_P_bound (S0 : ℝ) (H1 : ℕ)
    (hS : ∀ L H : ℕ, H1 ≤ H → bandMass L H ≠ 0 →
      (∑ xi ∈ (Finset.range H).powerset,
        |kappa| ^ xi.card * |walsh (bandRestrict L H) xi|) / bandMass L H ≤ S0)
    (L H : ℕ) (hH : 1 ≤ H) (hH1 : H1 ≤ H) :
    bandE (fun x => winP x * AL L x) H ≤
      ENNReal.ofReal (max S0 0 * (1 - phi)⁻¹) * bandE (AL L) H := by
  have hS00 : 0 ≤ max S0 0 := le_max_right _ _
  have h1phi : 0 < 1 - phi := by linarith [phi_lt_one]
  have hmass : bandE (AL L) H = ENNReal.ofReal (bandMass L H) := by
    rw [bandMass_eq, ENNReal.ofReal_toReal
      (bandE_ne_top (fun x => ne_top_pt (tsum_AL_ne_top L) x) H)]
  have h1 : ∀ x ∈ bandSet H, winP x * AL L x =
      ∑ u ∈ Finset.range H, ENNReal.ofReal (bandRestrict L H x * lam u x ^ (1 / 4 : ℝ)) := by
    intro x hx
    have hxb := mem_bandSet.1 hx
    have hell := ell_of_mem_band hH hxb
    have hA : AL L x = ENNReal.ofReal (bandRestrict L H x) := by
      unfold bandRestrict
      rw [ite_yes hxb, ENNReal.ofReal_toReal (ne_top_pt (tsum_AL_ne_top L) x)]
    unfold winP
    rw [hell, Finset.sum_mul]
    refine Finset.sum_congr rfl fun u _ => ?_
    rw [hA, ← ENNReal.ofReal_mul (Real.rpow_nonneg (lam_pos _ _).le _), mul_comm]
    rfl
  have hnn : ∀ (u : ℕ) (x : ℕ+), 0 ≤ bandRestrict L H x * lam u x ^ (1 / 4 : ℝ) :=
    fun u x => mul_nonneg (bandRestrict_nonneg L H x) (Real.rpow_nonneg (lam_pos _ _).le _)
  rw [bandE_eq_sum, Finset.sum_congr rfl h1, Finset.sum_comm]
  have hgeo : ∑ u ∈ Finset.range H, phi ^ u ≤ (1 - phi)⁻¹ := by
    have := (summable_geometric_of_lt_one phi_pos.le phi_lt_one).sum_le_tsum (Finset.range H)
      (fun u _ => pow_nonneg phi_pos.le u)
    rwa [tsum_geometric_of_lt_one phi_pos.le phi_lt_one] at this
  calc ∑ u ∈ Finset.range H, ∑ x ∈ bandSet H,
          ENNReal.ofReal (bandRestrict L H x * lam u x ^ (1 / 4 : ℝ))
      = ∑ u ∈ Finset.range H,
          ENNReal.ofReal (∑' x : ℕ+, bandRestrict L H x * lam u x ^ (1 / 4 : ℝ)) := by
        refine Finset.sum_congr rfl fun u _ => ?_
        rw [← ENNReal.ofReal_sum_of_nonneg (fun x _ => hnn u x)]
        congr 1
        refine (tsum_eq_sum fun x hx => ?_).symm
        rw [bandRestrict_supp L H x (fun h => hx (mem_bandSet.2 h)), zero_mul]
    _ ≤ ∑ u ∈ Finset.range H, ENNReal.ofReal (phi ^ u * (max S0 0 * bandMass L H)) := by
        refine Finset.sum_le_sum fun u hu => ENNReal.ofReal_le_ofReal ?_
        exact walsh_prod_le S0 H1 hS L H u (Finset.mem_range.1 hu).le hH1
    _ = ENNReal.ofReal (∑ u ∈ Finset.range H, phi ^ u * (max S0 0 * bandMass L H)) :=
        (ENNReal.ofReal_sum_of_nonneg fun u _ =>
          mul_nonneg (pow_nonneg phi_pos.le u) (mul_nonneg hS00 (bandMass_nonneg L H))).symm
    _ ≤ ENNReal.ofReal (max S0 0 * (1 - phi)⁻¹ * bandMass L H) := by
        refine ENNReal.ofReal_le_ofReal ?_
        rw [← Finset.sum_mul]
        have h2 : 0 ≤ max S0 0 * bandMass L H := mul_nonneg hS00 (bandMass_nonneg L H)
        calc (∑ u ∈ Finset.range H, phi ^ u) * (max S0 0 * bandMass L H)
            ≤ (1 - phi)⁻¹ * (max S0 0 * bandMass L H) := mul_le_mul_of_nonneg_right hgeo h2
          _ = max S0 0 * (1 - phi)⁻¹ * bandMass L H := by ring
    _ = ENNReal.ofReal (max S0 0 * (1 - phi)⁻¹) * bandE (AL L) H := by
        rw [hmass, ← ENNReal.ofReal_mul (mul_nonneg hS00 (inv_nonneg.2 h1phi.le))]

theorem absoluteConsumer_holds : absoluteConsumer := by
  rintro ⟨S0, H1, hS⟩
  obtain ⟨H0, ρ, hH0, hH1, hρ, hdr⟩ := exists_drift_of_absolute S0 H1 hS
  obtain ⟨Kc, Kr, hKc, hKr, hK⟩ := rest_mass_bound H0 ρ hρ hdr
  set vtot : ENNReal := ∑' m : ℕ+, ENNReal.ofReal (vW m) with hvtot
  set Bx : ℕ+ → ENNReal := fun x => vtot * ENNReal.ofReal ((x : ℝ) ^ s * (1 - theta x)⁻¹)
    with hBx
  have hBx_fin : ∀ x, Bx x ≠ ⊤ := fun x => ENNReal.mul_ne_top vtot_ne_top ENNReal.ofReal_ne_top
  set Kc2 : ENNReal := ∑ H ∈ Finset.range H0, bandE (fun x => winP x * Bx x) H with hKc2
  have hKc2_fin : Kc2 ≠ ⊤ :=
    (ENNReal.sum_lt_top.2 fun H _ => (bandE_ne_top (fun x =>
      ENNReal.mul_ne_top (winP_ne_top x) (hBx_fin x)) H).lt_top).ne
  set c : ENNReal := ENNReal.ofReal (max S0 0 * (1 - phi)⁻¹) with hc
  have hfin : Kc2 + c * Kr ≠ ⊤ :=
    ENNReal.add_ne_top.2 ⟨hKc2_fin, ENNReal.mul_ne_top ENNReal.ofReal_ne_top hKr⟩
  refine ne_top_of_le_ne_top hfin (le_trans green_le (tsum_le_of_pairs _ (Kc2 + c * Kr)
    fun L => ?_))
  have hpairs : ∑' p : ℕ+ × ℕ, (if tau p.1 p.2 ≤ L then wt p.1 p.2 * winP (pt p) else 0) =
      ∑' x : ℕ+, winP x * AL L x := by
    rw [tsum_AL_mul]
    refine tsum_congr fun p => ?_
    unfold pairW
    by_cases h : tau p.1 p.2 ≤ L
    · simp only [h, ↓reduceIte]; exact mul_comm _ _
    · simp [h]
  rw [hpairs, band_decomp, tsum_split _ H0]
  refine add_le_add ?_ ?_
  · exact le_trans (Finset.sum_le_sum fun H _ =>
      bandE_mono (fun x => mul_le_mul' le_rfl (AL_le L x)) H) le_rfl
  · calc ∑' H : ℕ, (if H0 ≤ H then bandE (fun x => winP x * AL L x) H else 0)
        ≤ ∑' H : ℕ, c * (if H0 ≤ H then bandE (AL L) H else 0) := by
          refine ENNReal.tsum_le_tsum fun H => ?_
          by_cases hH : H0 ≤ H
          · simp only [hH, ↓reduceIte]
            exact band_P_bound S0 H1 hS L H (le_trans hH0 hH) (le_trans hH1 hH)
          · simp [hH]
      _ = c * ∑' H : ℕ, (if H0 ≤ H then bandE (AL L) H else 0) := ENNReal.tsum_mul_left
      _ ≤ c * Kr := mul_le_mul' le_rfl (hK L).2

/-- Claim L8973. -/
theorem claim : statement :=
  ⟨vSummable_holds, finiteMeasures_holds, calendarIdentity_holds, massIdentity_holds,
    coreBounds_holds, driftConsumer_holds, excConsumer_holds, absoluteConsumer_holds⟩

end Collatz.L8973
