/-
Collatz/G0Cycles/L2338_ReversalUnitConductorCriterion/Proof.lean -- proof of
claim L2338.

Wiki claim: wiki/theory/g0_cycles/L2338_reversal_unit_conductor_criterion (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Ordinary numerators and exact odd chains: the front recursion
  `ordNum_cons`, the converse of the parity-cylinder step
  (`OddChain.eq`, `OddChain.of_eq`), and oddness and three-freeness of
  numerators.
* The conductor `C`: `rho = 1 + v3(H)` by lifting the exponent, and its
  odd, three-free quotient.
* The skip-two composition: reindexing of the odd cycle
  (`prod_range_two_mul`), the accumulators `kerD`, `kerN`, `kerK` and
  their closure `D_r = 2^(2a)`, `N_r = 3^(2t)`, the composition identity
  (`composition`), and the kernel formula `(2^(2a) - 3^(2t)) u_s = C K_s`
  (`kernel_formula`) giving positivity and uniqueness; existence by
  injectivity of the finite-dimensional linear map `Phi`.
* Denominators and valuations: `u_s = C K_s / (D M)` with `K_s` odd and
  prime to three, `D M` prime to six, the transport of the denominator
  along the equations, and the denominator formula.
* The criterion: the reconstructed phases satisfy the two endpoint
  equations (`endpoint_eqs`); a paired return gives a solution of the
  cyclic equations, hence the reconstructed phases and integrality
  (`return_phases`, `return_integral`); the grid congruence propagates
  (`cong_all`); integral data with the congruence build the return
  (`exists_return`); `claim` composes them.
-/
import Collatz.G0Cycles.L2338_ReversalUnitConductorCriterion.Statement

namespace Collatz.L2338

/-! Ordinary numerators and exact odd chains -/

theorem ordNum_nil : ordNum [] = 0 := by
  simp [ordNum]

theorem ordNum_cons (e : ℕ) (t : List ℕ) :
    ordNum (e :: t) = 3 ^ t.length + 2 ^ e * ordNum t := by
  unfold ordNum
  rw [List.length_cons, Finset.sum_range_succ', Finset.mul_sum]
  simp only [List.take_zero, List.sum_nil, pow_zero, mul_one, List.take_succ_cons,
    List.sum_cons, Nat.add_sub_cancel]
  rw [add_comm]
  congr 1
  refine Finset.sum_congr rfl fun j _ => ?_
  have : t.length - (j + 1) = t.length - 1 - j := by omega
  rw [this, pow_add]
  ring

theorem ordNum_singleton (e : ℕ) : ordNum [e] = 1 := by
  simp [ordNum_cons, ordNum_nil]

theorem ordNum_append_singleton (w : List ℕ) (e e' : ℕ) :
    ordNum (w ++ [e]) = ordNum (w ++ [e']) := by
  induction w with
  | nil => simp [ordNum_singleton]
  | cons x w ih => simp only [List.cons_append, ordNum_cons, List.length_append, List.length_singleton, ih]

theorem ordNum_odd {w : List ℕ} (hw : w ≠ []) (h : ∀ e ∈ w, 1 ≤ e) : Odd (ordNum w) := by
  cases w with
  | nil => exact absurd rfl hw
  | cons e t =>
    rw [ordNum_cons]
    have he : 1 ≤ e := h e (by simp)
    have h2 : Even (2 ^ e * ordNum t) :=
      (Nat.even_pow.mpr ⟨even_two, by omega⟩).mul_right _
    exact (Odd.pow (by decide : Odd 3)).add_even h2

theorem ordNum_not_dvd_three {w : List ℕ} (hw : w ≠ []) : ¬ 3 ∣ ordNum w := by
  induction w with
  | nil => exact absurd rfl hw
  | cons e t ih =>
    rw [ordNum_cons]
    cases t with
    | nil => simp [ordNum_nil]
    | cons e' t' =>
      have h1 : 3 ∣ 3 ^ (e' :: t').length := dvd_pow_self 3 (by simp)
      intro h
      have h2 : 3 ∣ 2 ^ e * ordNum (e' :: t') := (Nat.dvd_add_right h1).mp h
      have h3 : Nat.Coprime 3 (2 ^ e) := Nat.Coprime.pow_right _ (by norm_num)
      exact ih (by simp) (h3.dvd_of_dvd_mul_left h2)

theorem OddChain.eq {w : List ℕ} {x y : ℕ} (h : OddChain w x y) :
    2 ^ w.sum * y = 3 ^ w.length * x + ordNum w := by
  induction w generalizing x with
  | nil => obtain ⟨rfl, -⟩ := h; simp [ordNum_nil]
  | cons e t ih =>
    obtain ⟨-, x₁, hx₁, hc⟩ := h
    have := ih hc
    rw [ordNum_cons, List.sum_cons, List.length_cons]
    calc 2 ^ (e + t.sum) * y = 2 ^ e * (2 ^ t.sum * y) := by ring
      _ = 2 ^ e * (3 ^ t.length * x₁ + ordNum t) := by rw [this]
      _ = 3 ^ t.length * (2 ^ e * x₁) + 2 ^ e * ordNum t := by ring
      _ = _ := by rw [hx₁]; ring

theorem OddChain.of_eq {w : List ℕ} (hw : ∀ e ∈ w, 1 ≤ e) {x y : ℕ} (hx : Odd x) (hy : Odd y)
    (h : 2 ^ w.sum * y = 3 ^ w.length * x + ordNum w) : OddChain w x y := by
  induction w generalizing x with
  | nil =>
    simp only [List.sum_nil, List.length_nil, pow_zero, one_mul, ordNum_nil, add_zero] at h
    exact ⟨h.symm, hx⟩
  | cons e t ih =>
    have he : 1 ≤ e := hw e (by simp)
    have ht : ∀ f ∈ t, 1 ≤ f := fun f hf => hw f (by simp [hf])
    rw [ordNum_cons, List.sum_cons, List.length_cons] at h
    -- divisibility of 3x+1 by 2^e
    have hdvd : 2 ^ e ∣ 3 * x + 1 := by
      have h1 : 2 ^ e ∣ 3 ^ t.length * (3 * x + 1) := by
        have : 3 ^ t.length * (3 * x + 1) + 2 ^ e * ordNum t = 2 ^ (e + t.sum) * y := by
          rw [h]; ring
        have h2 : 2 ^ e ∣ 3 ^ t.length * (3 * x + 1) + 2 ^ e * ordNum t := by
          rw [this]; exact ⟨2 ^ t.sum * y, by ring⟩
        exact (Nat.dvd_add_left (Dvd.intro _ rfl)).mp h2
      have hcop : Nat.Coprime (2 ^ e) (3 ^ t.length) := Nat.Coprime.pow _ _ (by norm_num)
      exact (Nat.Coprime.dvd_mul_left hcop).mp h1
    obtain ⟨x₁, hx₁⟩ := hdvd
    have heq : 2 ^ t.sum * y = 3 ^ t.length * x₁ + ordNum t := by
      have : 2 ^ e * (2 ^ t.sum * y) = 2 ^ e * (3 ^ t.length * x₁ + ordNum t) :=
        calc 2 ^ e * (2 ^ t.sum * y) = 2 ^ (e + t.sum) * y := by ring
          _ = 3 ^ t.length * (3 * x + 1) + 2 ^ e * ordNum t := by rw [h]; ring
          _ = _ := by rw [hx₁]; ring
      exact Nat.eq_of_mul_eq_mul_left (by positivity) this
    have hodd : Odd x₁ := by
      cases t with
      | nil =>
        simp only [List.sum_nil, List.length_nil, pow_zero, one_mul, ordNum_nil, add_zero] at heq
        rw [← heq]; exact hy
      | cons e' t' =>
        by_contra hx1
        have hev : Even x₁ := Nat.not_odd_iff_even.mp hx1
        have hne : (e' :: t').sum ≠ 0 := by
          have := ht e' (by simp)
          simp only [List.sum_cons]; omega
        have h3 : Odd (3 ^ (e' :: t').length * x₁ + ordNum (e' :: t')) :=
          (Even.mul_left hev _).add_odd (ordNum_odd (by simp) ht)
        rw [← heq] at h3
        exact Nat.not_even_iff_odd.mpr h3
          (Even.mul_right (Nat.even_pow.mpr ⟨even_two, hne⟩) y)
    exact ⟨hx, x₁, hx₁.symm, ih ht hodd heq⟩

/-! Rational denominators -/

theorem den_dvd_of_mul_eq (q : ℚ) (N : ℕ) (z : ℤ) (h : q * N = z) : q.den ∣ N := by
  have h1 : (q.num : ℚ) * N = z * q.den := by
    calc (q.num : ℚ) * N = (q * q.den) * N := by rw [Rat.mul_den_eq_num]
      _ = (q * N) * q.den := by ring
      _ = _ := by rw [h]
  have h2 : q.num * (N : ℤ) = z * q.den := by exact_mod_cast h1
  have h3 : (q.den : ℤ) ∣ q.num * N := ⟨z, by rw [h2]; ring⟩
  have h4 : q.den ∣ q.num.natAbs * N := by
    have := Int.natAbs_dvd_natAbs.mpr h3
    simpa [Int.natAbs_mul] using this
  exact (Nat.Coprime.dvd_of_dvd_mul_left q.reduced.symm h4)

/-! The conductor `C` -/

theorem rho_eq {H : ℕ} (hH : 1 ≤ H) : rho H = 1 + padicValNat 3 H := by
  unfold rho
  have h := @padicValNat.pow_sub_pow 4 1 3 ⟨by norm_num⟩ (by decide) (by norm_num)
    (by norm_num) (by norm_num) H (by omega)
  rw [show (2 ^ H) ^ 2 = 4 ^ H by rw [← pow_mul, mul_comm, pow_mul]; norm_num]
  simpa using h

theorem sq_pow_two_sub_one_odd {H : ℕ} (hH : 1 ≤ H) : Odd ((2 ^ H) ^ 2 - 1) := by
  obtain ⟨k, hk⟩ : 2 ∣ (2 ^ H) ^ 2 :=
    dvd_pow (dvd_pow_self 2 (by omega)) (by norm_num)
  have : 0 < (2 ^ H) ^ 2 := by positivity
  exact ⟨k - 1, by omega⟩

theorem three_pow_rho_mul_conductor (H : ℕ) : 3 ^ rho H * conductor H = (2 ^ H) ^ 2 - 1 :=
  Nat.mul_div_cancel' pow_padicValNat_dvd

theorem conductor_odd {H : ℕ} (hH : 1 ≤ H) : Odd (conductor H) := by
  have := sq_pow_two_sub_one_odd hH
  rw [← three_pow_rho_mul_conductor] at this
  exact (Nat.odd_mul.mp this).2

theorem conductor_not_dvd_three {H : ℕ} (hH : 1 ≤ H) : ¬ 3 ∣ conductor H := by
  intro h
  have hne : (2 ^ H) ^ 2 - 1 ≠ 0 := (sq_pow_two_sub_one_odd hH).pos.ne'
  obtain ⟨c, hc⟩ := h
  have h2 : 3 ^ (rho H + 1) ∣ (2 ^ H) ^ 2 - 1 := by
    rw [← three_pow_rho_mul_conductor H, hc]; exact ⟨c, by ring⟩
  exact pow_succ_padicValNat_not_dvd (p := 3) hne h2

theorem conductor_pos {H : ℕ} (hH : 1 ≤ H) : 0 < conductor H :=
  (conductor_odd hH).pos

/-! Pattern facts -/

namespace Pattern

variable {H r : ℕ}

theorem m_pos (P : Pattern H r) (i : ZMod r) : 1 ≤ P.m i := by
  simp [m]

theorem T_pos (P : Pattern H r) (i : ZMod r) : 1 ≤ P.T i := by
  have := P.terminal_gt i
  simp only [T, A]; omega

theorem A_eq (P : Pattern H r) (i : ZMod r) : P.A i = P.T i + H := by
  have := P.terminal_gt i
  simp only [T, A]; omega

theorem R_odd (P : Pattern H r) (i : ZMod r) : Odd (P.R i) := by
  refine ordNum_odd (by simp) fun e he => ?_
  rcases List.mem_append.mp he with h | h
  · exact P.normals_pos i e h
  · simp at h; have := P.terminal_gt i; omega

theorem R_not_dvd_three (P : Pattern H r) (i : ZMod r) : ¬ 3 ∣ P.R i :=
  ordNum_not_dvd_three (by simp)

theorem R_pos (P : Pattern H r) (i : ZMod r) : 0 < P.R i :=
  (P.R_odd i).pos

end Pattern

/-! Skip-two reindexing of the odd cycle -/

theorem exists_two_mul {r : ℕ} (hr : Odd r) (v : ZMod r) : ∃ j : ℕ, v = 2 * (j : ZMod r) := by
  obtain ⟨k, hk⟩ := hr
  refine ⟨v.val * (k + 1), ?_⟩
  have h1 : ((r + 1 : ℕ) : ZMod r) = 1 := by
    push_cast; simp
  have h2 : (2 : ZMod r) * ((k + 1 : ℕ) : ZMod r) = 1 := by
    rw [← h1, show r + 1 = 2 * (k + 1) by omega]; push_cast; ring
  have h3 : (2 : ZMod r) * ((k : ZMod r) + 1) = 1 := by exact_mod_cast h2
  have : NeZero r := ⟨by omega⟩
  push_cast
  rw [mul_left_comm, h3, mul_one, ZMod.natCast_zmod_val]

theorem prod_range_two_mul {r : ℕ} [NeZero r] (hr : Odd r) {M : Type*} [CommMonoid M]
    (f : ZMod r → M) (c : ZMod r) :
    ∏ j ∈ Finset.range r, f (c + 2 * (j : ZMod r)) = ∏ i, f i := by
  have hcop : Nat.gcd r 2 = 1 := by
    obtain ⟨k, hk⟩ := hr
    subst hk
    simp
  have hinj : Set.InjOn (fun j : ℕ => c + 2 * (j : ZMod r)) (Finset.range r) := by
    intro j hj j' hj' h
    simp only [add_right_inj] at h
    have h1 : ((2 * j : ℕ) : ZMod r) = ((2 * j' : ℕ) : ZMod r) := by push_cast; exact h
    rw [ZMod.natCast_eq_natCast_iff] at h1
    exact Nat.ModEq.eq_of_lt_of_lt (Nat.ModEq.cancel_left_of_coprime hcop h1)
      (Finset.mem_range.mp hj) (Finset.mem_range.mp hj')
  have himg : (Finset.range r).image (fun j : ℕ => c + 2 * (j : ZMod r)) = Finset.univ := by
    apply Finset.eq_univ_of_card
    rw [Finset.card_image_of_injOn hinj, Finset.card_range, ZMod.card]
  rw [← Finset.prod_image (f := f) hinj, himg]

/-! The kernel accumulators -/

namespace Pattern

variable {H r : ℕ}

/-- The numerator accumulator `N_(j+1) = stepN * N_j`, `N_0 = 1`. -/
def kerN (P : Pattern H r) (s : ZMod r) : ℕ → ℕ
  | 0 => 1
  | j + 1 => stepN P (s + 2 * (j : ZMod r) + 1) * kerN P s j

theorem stepD_eq (P : Pattern H r) (i : ZMod r) :
    stepD P i = 2 ^ (2 * H + P.T i + P.T (i + 1)) := by
  simp only [stepD]
  rw [← pow_mul, ← pow_add]
  congr 1
  ring

theorem kerD_eq_prod (P : Pattern H r) (s : ZMod r) (j : ℕ) :
    kerD P s j = ∏ k ∈ Finset.range j, stepD P (s + 2 * (k : ZMod r) + 1) := by
  induction j with
  | zero => simp [kerD]
  | succ j ih => rw [Finset.prod_range_succ, kerD, ih, mul_comm]

theorem kerN_eq_prod (P : Pattern H r) (s : ZMod r) (j : ℕ) :
    kerN P s j = ∏ k ∈ Finset.range j, stepN P (s + 2 * (k : ZMod r) + 1) := by
  induction j with
  | zero => simp [kerN]
  | succ j ih => rw [Finset.prod_range_succ, kerN, ih, mul_comm]

theorem kerD_r [NeZero r] (P : Pattern H r) (hr : Odd r) (s : ZMod r) :
    kerD P s r = 2 ^ (2 * P.a) := by
  rw [kerD_eq_prod]
  have h := prod_range_two_mul hr (fun i => stepD P i) (s + 1)
  simp_rw [show ∀ k : ℕ, s + 2 * (k : ZMod r) + 1 = s + 1 + 2 * (k : ZMod r) from
    fun k => by ring]
  rw [h]
  simp only [stepD_eq]
  rw [Finset.prod_pow_eq_pow_sum]
  congr 1
  have hT : ∑ i : ZMod r, P.T (i + 1) = ∑ i : ZMod r, P.T i :=
    Equiv.sum_comp (Equiv.addRight (1 : ZMod r)) P.T
  have ha : P.a = ∑ i : ZMod r, (P.T i + H) := by
    unfold a; exact Finset.sum_congr rfl fun i _ => P.A_eq i
  rw [ha]
  simp only [Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ, ZMod.card, smul_eq_mul, hT]
  ring

theorem kerN_r [NeZero r] (P : Pattern H r) (hr : Odd r) (s : ZMod r) :
    kerN P s r = 3 ^ (2 * P.t) := by
  rw [kerN_eq_prod]
  have h := prod_range_two_mul hr (fun i => stepN P i) (s + 1)
  simp_rw [show ∀ k : ℕ, s + 2 * (k : ZMod r) + 1 = s + 1 + 2 * (k : ZMod r) from
    fun k => by ring]
  rw [h]
  simp only [stepN]
  rw [Finset.prod_pow_eq_pow_sum]
  congr 1
  have hm : ∑ i : ZMod r, P.m (i - 1) = ∑ i : ZMod r, P.m i :=
    Equiv.sum_comp (Equiv.subRight (1 : ZMod r)) P.m
  rw [Finset.sum_add_distrib, hm]
  unfold t
  ring

theorem kerD_two_pow (P : Pattern H r) (s : ZMod r) (j : ℕ) : ∃ e, kerD P s j = 2 ^ e := by
  induction j with
  | zero => exact ⟨0, by simp [kerD]⟩
  | succ j ih =>
    obtain ⟨e, he⟩ := ih
    exact ⟨2 * H + P.T (s + 2 * (j : ZMod r) + 1) + P.T (s + 2 * (j : ZMod r) + 1 + 1) + e,
      by rw [kerD, he, stepD_eq]; ring⟩

theorem kerD_succ_even (P : Pattern H r) (hH : 1 ≤ H) (s : ZMod r) (j : ℕ) :
    2 ∣ kerD P s (j + 1) := by
  rw [kerD, stepD_eq]
  exact Dvd.dvd.mul_right (dvd_pow_self 2 (by omega)) _

theorem kerD_not_dvd_three (P : Pattern H r) (s : ZMod r) (j : ℕ) : ¬ 3 ∣ kerD P s j := by
  obtain ⟨e, he⟩ := kerD_two_pow P s j
  rw [he]
  intro h
  have := (Nat.Prime.dvd_of_dvd_pow Nat.prime_three h)
  omega

theorem stepN_odd (P : Pattern H r) (i : ZMod r) : Odd (stepN P i) :=
  Odd.pow (by decide)

theorem three_dvd_stepN (P : Pattern H r) (i : ZMod r) : 3 ∣ stepN P i :=
  dvd_pow_self 3 (by have := P.m_pos i; omega)

theorem kerK_succ_odd_not_dvd (P : Pattern H r) (hH : 1 ≤ H) (s : ZMod r) (j : ℕ) :
    Odd (kerK P s (j + 1)) ∧ ¬ 3 ∣ kerK P s (j + 1) := by
  induction j with
  | zero =>
    simp only [kerK, kerD, mul_zero, zero_add, one_mul]
    exact ⟨P.R_odd _, P.R_not_dvd_three _⟩
  | succ j ih =>
    obtain ⟨ho, hn⟩ := ih
    rw [kerK]
    constructor
    · have h2 : Even (kerD P s (j + 1) * P.R (s + 2 * ((j + 1 : ℕ) : ZMod r) + 1)) :=
        (even_iff_two_dvd.mpr (kerD_succ_even P hH s j)).mul_right _
      exact ((stepN_odd P _).mul ho).add_even h2
    · intro h
      have h1 : 3 ∣ stepN P (s + 2 * ((j + 1 : ℕ) : ZMod r) + 1) * kerK P s (j + 1) :=
        Dvd.dvd.mul_right (three_dvd_stepN P _) _
      have h2 := (Nat.dvd_add_right h1).mp h
      rcases (Nat.Prime.dvd_mul Nat.prime_three).mp h2 with h3 | h3
      · exact kerD_not_dvd_three P s _ h3
      · exact P.R_not_dvd_three _ h3

end Pattern

/-! The skip-two composition and the kernel formula -/

namespace Pattern

variable {H r : ℕ}

/-- The kernel accumulator for a general right-hand side `c`. -/
def genK (P : Pattern H r) (c : ZMod r → ℚ) (s : ZMod r) : ℕ → ℚ
  | 0 => 0
  | j + 1 =>
    stepN P (s + 2 * (j : ZMod r) + 1) * genK P c s j +
      kerD P s j * c (s + 2 * (j : ZMod r) + 1)

theorem genK_zero (P : Pattern H r) (s : ZMod r) (j : ℕ) : genK P 0 s j = 0 := by
  induction j with
  | zero => simp [genK]
  | succ j ih => simp [genK, ih]

theorem genK_cast (P : Pattern H r) (s : ZMod r) (j : ℕ) :
    genK P (fun i => (conductor H : ℚ) * P.R i) s j = (conductor H : ℚ) * kerK P s j := by
  induction j with
  | zero => simp [genK, kerK]
  | succ j ih => rw [genK, kerK, ih]; push_cast; ring

theorem composition (P : Pattern H r) (c : ZMod r → ℚ) (u : ZMod r → ℚ)
    (hu : ∀ i, (stepD P i : ℚ) * u (i + 1) = stepN P i * u (i - 1) + c i) (s : ZMod r)
    (j : ℕ) :
    (kerD P s j : ℚ) * u (s + 2 * (j : ZMod r)) =
      kerN P s j * u s + genK P c s j := by
  induction j with
  | zero => simp [kerD, kerN, genK]
  | succ j ih =>
    have h := hu (s + 2 * (j : ZMod r) + 1)
    have e1 : s + 2 * (j : ZMod r) + 1 + 1 = s + 2 * ((j : ZMod r) + 1) := by ring
    have e2 : s + 2 * (j : ZMod r) + 1 - 1 = s + 2 * (j : ZMod r) := by ring
    rw [e1, e2] at h
    rw [kerD, kerN, genK]
    push_cast
    calc ((stepD P (s + 2 * (j : ZMod r) + 1) : ℚ) * kerD P s j) *
          u (s + 2 * ((j : ZMod r) + 1))
        = kerD P s j * ((stepD P (s + 2 * (j : ZMod r) + 1) : ℚ) *
          u (s + 2 * ((j : ZMod r) + 1))) := by ring
      _ = _ := by
        rw [h]
        have := ih
        linear_combination (stepN P (s + 2 * (j : ZMod r) + 1) : ℚ) * this

theorem genK_formula [NeZero r] (P : Pattern H r) (hr : Odd r) (c : ZMod r → ℚ)
    (u : ZMod r → ℚ)
    (hu : ∀ i, (stepD P i : ℚ) * u (i + 1) = stepN P i * u (i - 1) + c i) (s : ZMod r) :
    ((2 : ℚ) ^ (2 * P.a) - 3 ^ (2 * P.t)) * u s = genK P c s r := by
  have h := composition P c u hu s r
  rw [kerD_r P hr, kerN_r P hr, ZMod.natCast_self, mul_zero, add_zero] at h
  push_cast at h
  linear_combination h

end Pattern

/-! Existence, uniqueness and positivity of the solution -/

namespace Pattern

variable {H r : ℕ}

/-- The cyclic equations, without positivity. -/
def Eqns (P : Pattern H r) (u : ZMod r → ℚ) : Prop :=
  ∀ i, (stepD P i : ℚ) * u (i + 1) = stepN P i * u (i - 1) + (conductor H : ℚ) * P.R i

theorem two_pow_gt [NeZero r] (P : Pattern H r) (hlt : 3 ^ P.t < 2 ^ P.a) :
    (0 : ℚ) < 2 ^ (2 * P.a) - 3 ^ (2 * P.t) := by
  have h : (3 : ℚ) ^ P.t < 2 ^ P.a := by exact_mod_cast hlt
  have h0 : (0 : ℚ) ≤ 3 ^ P.t := by positivity
  have := pow_lt_pow_left₀ h h0 (by norm_num : (2 : ℕ) ≠ 0)
  rw [← pow_mul, ← pow_mul, mul_comm P.t, mul_comm P.a] at this
  linarith

theorem kerK_r_pos [NeZero r] (P : Pattern H r) (hH : 1 ≤ H) (s : ZMod r) :
    0 < kerK P s r := by
  obtain ⟨r', hr'⟩ := Nat.exists_eq_succ_of_ne_zero (NeZero.ne r)
  have := (kerK_succ_odd_not_dvd P hH s r').1.pos
  rw [← Nat.succ_eq_add_one, ← hr'] at this
  exact this

theorem kernel_formula [NeZero r] (P : Pattern H r) (hr : Odd r) {u : ZMod r → ℚ}
    (hu : P.Eqns u) (s : ZMod r) :
    ((2 : ℚ) ^ (2 * P.a) - 3 ^ (2 * P.t)) * u s = conductor H * kerK P s r := by
  rw [genK_formula P hr (fun i => (conductor H : ℚ) * P.R i) u hu s, genK_cast]

theorem Eqns.pos [NeZero r] (P : Pattern H r) (hH : 1 ≤ H) (hr : Odd r)
    (hlt : 3 ^ P.t < 2 ^ P.a) {u : ZMod r → ℚ} (hu : P.Eqns u) (s : ZMod r) : 0 < u s := by
  have h := kernel_formula P hr hu s
  have hD := two_pow_gt P hlt
  have hK : (0 : ℚ) < conductor H * kerK P s r := by
    have := conductor_pos hH
    have := kerK_r_pos P hH s
    positivity
  rw [← h] at hK
  exact pos_of_mul_pos_right hK hD.le

theorem Eqns.unique [NeZero r] (P : Pattern H r) (hr : Odd r)
    (hlt : 3 ^ P.t < 2 ^ P.a) {u v : ZMod r → ℚ} (hu : P.Eqns u) (hv : P.Eqns v) : u = v := by
  funext s
  have h1 := kernel_formula P hr hu s
  have h2 := kernel_formula P hr hv s
  have hD := two_pow_gt P hlt
  exact mul_left_cancel₀ hD.ne' (h1.trans h2.symm)

/-- The linear map of the cyclic equations' left-hand side minus the `u_(i-1)` term. -/
def Phi (P : Pattern H r) : (ZMod r → ℚ) →ₗ[ℚ] (ZMod r → ℚ) where
  toFun u i := (stepD P i : ℚ) * u (i + 1) - stepN P i * u (i - 1)
  map_add' u v := by funext i; simp only [Pi.add_apply]; ring
  map_smul' c u := by funext i; simp only [Pi.smul_apply, smul_eq_mul, RingHom.id_apply]; ring

theorem exists_eqns [NeZero r] (P : Pattern H r) (hr : Odd r) (hlt : 3 ^ P.t < 2 ^ P.a) :
    ∃ u, P.Eqns u := by
  have hinj : Function.Injective (Phi P) := by
    rw [injective_iff_map_eq_zero]
    intro u hu
    funext s
    have h0 : ∀ i, (stepD P i : ℚ) * u (i + 1) = stepN P i * u (i - 1) + (0 : ZMod r → ℚ) i := by
      intro i
      have := congrFun hu i
      simp only [Phi, LinearMap.coe_mk, AddHom.coe_mk, Pi.zero_apply] at this
      simp only [Pi.zero_apply, add_zero]
      linarith
    have h := genK_formula P hr 0 u h0 s
    rw [genK_zero] at h
    have hD := two_pow_gt P hlt
    exact (mul_eq_zero.mp h).resolve_left hD.ne'
  obtain ⟨u, hu⟩ := LinearMap.injective_iff_surjective.mp hinj (fun i => (conductor H : ℚ) * P.R i)
  refine ⟨u, fun i => ?_⟩
  have := congrFun hu i
  simp only [Phi, LinearMap.coe_mk, AddHom.coe_mk] at this
  linarith

end Pattern

/-! Denominators and valuations of the solution -/

theorem den_formula (a b : ℤ) (hb : 0 < b) :
    ((a : ℚ) / b).den = b.natAbs / Int.gcd b a := by
  by_cases ha : a = 0
  · subst ha
    have h0 : Int.gcd b 0 = b.natAbs := by simp
    rw [h0, Nat.div_self (by omega)]; simp
  have hg : 0 < Int.gcd a b := Int.gcd_pos_of_ne_zero_left _ ha
  have hdiv : ((a : ℚ) / b) = ((a / Int.gcd a b : ℤ) : ℚ) / ((b / Int.gcd a b : ℤ) : ℚ) := by
    have h1 : ((Int.gcd a b : ℤ)) ∣ a := Int.gcd_dvd_left a b
    have h2 : ((Int.gcd a b : ℤ)) ∣ b := Int.gcd_dvd_right a b
    rw [Int.cast_div h1 (by exact_mod_cast hg.ne'), Int.cast_div h2 (by exact_mod_cast hg.ne')]
    have : ((Int.gcd a b : ℤ) : ℚ) ≠ 0 := by exact_mod_cast hg.ne'
    field_simp
  have hbpos : 0 < b / Int.gcd a b :=
    Int.ediv_pos_of_pos_of_dvd hb (by positivity) (Int.gcd_dvd_right a b)
  have hcop : Nat.Coprime (a / Int.gcd a b).natAbs (b / Int.gcd a b).natAbs :=
    Int.gcd_div_gcd_div_gcd hg
  have := Rat.den_div_eq_of_coprime hbpos hcop
  rw [hdiv, Int.gcd_comm b a]
  have key : (((a / Int.gcd a b : ℤ) / (b / Int.gcd a b : ℤ) : ℚ).den : ℤ) =
      ((b.natAbs / Int.gcd a b : ℕ) : ℤ) := by
    rw [Int.natCast_div, Int.natAbs_of_nonneg hb.le]; exact this
  exact_mod_cast key

namespace Pattern

variable {H r : ℕ}

theorem a_pos [NeZero r] (P : Pattern H r) (hH : 1 ≤ H) : 1 ≤ P.a := by
  have h1 : P.A 0 ≤ P.a := Finset.single_le_sum (f := P.A) (fun i _ => Nat.zero_le _) (Finset.mem_univ 0)
  have := P.A_eq 0
  have := P.T_pos 0
  omega

theorem t_pos [NeZero r] (P : Pattern H r) : 1 ≤ P.t := by
  have h1 : P.m 0 ≤ P.t := Finset.single_le_sum (f := P.m) (fun i _ => Nat.zero_le _) (Finset.mem_univ 0)
  have := P.m_pos 0
  omega

/-- `D M = 2^(2a) - 3^(2t)` as a natural number. -/
def dm [NeZero r] (P : Pattern H r) : ℕ := 2 ^ (2 * P.a) - 3 ^ (2 * P.t)

theorem dm_cast [NeZero r] (P : Pattern H r) (hlt : 3 ^ P.t < 2 ^ P.a) :
    (((2 : ℤ) ^ P.a - 3 ^ P.t) * (2 ^ P.a + 3 ^ P.t) : ℤ) = (P.dm : ℤ) := by
  have h : 3 ^ (2 * P.t) ≤ 2 ^ (2 * P.a) := by
    have := Nat.pow_lt_pow_left hlt (by norm_num : (2 : ℕ) ≠ 0)
    rw [← pow_mul, ← pow_mul, mul_comm P.t, mul_comm P.a] at this
    exact this.le
  unfold dm
  push_cast [Nat.cast_sub h]
  ring

theorem dm_not_dvd_two [NeZero r] (P : Pattern H r) (hH : 1 ≤ H) (hlt : 3 ^ P.t < 2 ^ P.a) :
    ¬ 2 ∣ P.dm := by
  intro h
  have h1 : 3 ^ (2 * P.t) ≤ 2 ^ (2 * P.a) := by
    have := Nat.pow_lt_pow_left hlt (by norm_num : (2 : ℕ) ≠ 0)
    rw [← pow_mul, ← pow_mul, mul_comm P.t, mul_comm P.a] at this
    exact this.le
  have h2 : 2 ∣ 2 ^ (2 * P.a) := dvd_pow_self 2 (by have := P.a_pos hH; omega)
  have h3 : 2 ∣ 3 ^ (2 * P.t) := by
    unfold dm at h
    have := (Nat.dvd_sub h2 h)
    rwa [Nat.sub_sub_self h1] at this
  have := Nat.Prime.dvd_of_dvd_pow Nat.prime_two h3
  omega

theorem dm_not_dvd_three [NeZero r] (P : Pattern H r) (hlt : 3 ^ P.t < 2 ^ P.a) :
    ¬ 3 ∣ P.dm := by
  intro h
  have h1 : 3 ^ (2 * P.t) ≤ 2 ^ (2 * P.a) := by
    have := Nat.pow_lt_pow_left hlt (by norm_num : (2 : ℕ) ≠ 0)
    rw [← pow_mul, ← pow_mul, mul_comm P.t, mul_comm P.a] at this
    exact this.le
  have h2 : 3 ∣ 3 ^ (2 * P.t) := dvd_pow_self 3 (by have := P.t_pos; omega)
  have h3 : 3 ∣ 2 ^ (2 * P.a) := by
    have := Nat.dvd_add h h2
    unfold dm at this
    rwa [Nat.sub_add_cancel h1] at this
  have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three h3
  omega

end Pattern

/-! Valuations and the common denominator -/

theorem padicValRat_div_nat_zero (p : ℕ) [Fact p.Prime] (a b : ℕ) (ha : ¬ p ∣ a) (hb : ¬ p ∣ b) :
    padicValRat p ((a : ℚ) / b) = 0 := by
  have ha0 : (a : ℚ) ≠ 0 := by
    have : a ≠ 0 := fun h => ha (h ▸ dvd_zero p)
    exact_mod_cast this
  have hb0 : (b : ℚ) ≠ 0 := by
    have : b ≠ 0 := fun h => hb (h ▸ dvd_zero p)
    exact_mod_cast this
  rw [padicValRat.div ha0 hb0, padicValRat.of_nat, padicValRat.of_nat,
    padicValNat.eq_zero_of_not_dvd ha, padicValNat.eq_zero_of_not_dvd hb]
  simp

namespace Pattern

variable {H r : ℕ}

theorem kerK_r_facts [NeZero r] (P : Pattern H r) (hH : 1 ≤ H) (s : ZMod r) :
    Odd (kerK P s r) ∧ ¬ 3 ∣ kerK P s r := by
  obtain ⟨r', hr'⟩ := Nat.exists_eq_succ_of_ne_zero (NeZero.ne r)
  have := kerK_succ_odd_not_dvd P hH s r'
  rw [← Nat.succ_eq_add_one, ← hr'] at this
  exact this

theorem dm_cast_Q [NeZero r] (P : Pattern H r) (hlt : 3 ^ P.t < 2 ^ P.a) :
    (P.dm : ℚ) = 2 ^ (2 * P.a) - 3 ^ (2 * P.t) := by
  have h : 3 ^ (2 * P.t) ≤ 2 ^ (2 * P.a) := by
    have := Nat.pow_lt_pow_left hlt (by norm_num : (2 : ℕ) ≠ 0)
    rw [← pow_mul, ← pow_mul, mul_comm P.t, mul_comm P.a] at this
    exact this.le
  unfold dm
  push_cast [Nat.cast_sub h]
  ring

theorem u_eq_div [NeZero r] (P : Pattern H r) (_hH : 1 ≤ H) (hr : Odd r)
    (hlt : 3 ^ P.t < 2 ^ P.a) {u : ZMod r → ℚ} (hu : P.Eqns u) (s : ZMod r) :
    u s = ((conductor H * kerK P s r : ℕ) : ℚ) / (P.dm : ℚ) := by
  have h := kernel_formula P hr hu s
  have hD := two_pow_gt P hlt
  rw [← dm_cast_Q P hlt] at h hD
  rw [eq_div_iff hD.ne']
  push_cast
  linarith

theorem u_mul_dm [NeZero r] (P : Pattern H r) (_hH : 1 ≤ H) (hr : Odd r)
    (hlt : 3 ^ P.t < 2 ^ P.a) {u : ZMod r → ℚ} (hu : P.Eqns u) (s : ZMod r) :
    u s * (P.dm : ℕ) = (((conductor H * kerK P s r : ℕ)) : ℤ) := by
  have h := kernel_formula P hr hu s
  rw [← dm_cast_Q P hlt] at h
  push_cast
  linarith

theorem u_val [NeZero r] (P : Pattern H r) (hH : 1 ≤ H) (hr : Odd r)
    (hlt : 3 ^ P.t < 2 ^ P.a) {u : ZMod r → ℚ} (hu : P.Eqns u) (s : ZMod r) :
    padicValRat 2 (u s) = 0 ∧ padicValRat 3 (u s) = 0 := by
  rw [u_eq_div P hH hr hlt hu s]
  obtain ⟨hKo, hK3⟩ := kerK_r_facts P hH s
  have hC := conductor_odd hH
  have hC3 := conductor_not_dvd_three hH
  refine ⟨?_, ?_⟩
  · have : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩
    refine padicValRat_div_nat_zero 2 _ _ ?_ (P.dm_not_dvd_two hH hlt)
    intro h
    rcases (Nat.Prime.dvd_mul Nat.prime_two).mp h with h | h
    · exact (Nat.not_even_iff_odd.mpr hC) (even_iff_two_dvd.mpr h)
    · exact (Nat.not_even_iff_odd.mpr hKo) (even_iff_two_dvd.mpr h)
  · have : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
    refine padicValRat_div_nat_zero 3 _ _ ?_ (P.dm_not_dvd_three hlt)
    intro h
    rcases (Nat.Prime.dvd_mul Nat.prime_three).mp h with h | h
    · exact hC3 h
    · exact hK3 h

theorem den_dvd_dm [NeZero r] (P : Pattern H r) (hH : 1 ≤ H) (hr : Odd r)
    (hlt : 3 ^ P.t < 2 ^ P.a) {u : ZMod r → ℚ} (hu : P.Eqns u) (s : ZMod r) :
    (u s).den ∣ P.dm :=
  den_dvd_of_mul_eq _ _ _ (u_mul_dm P hH hr hlt hu s)

theorem den_step [NeZero r] (P : Pattern H r) (hH : 1 ≤ H) (hr : Odd r)
    (hlt : 3 ^ P.t < 2 ^ P.a) {u : ZMod r → ℚ} (hu : P.Eqns u) (i : ZMod r) :
    (u (i + 1)).den = (u (i - 1)).den := by
  have h := hu i
  have hq' := den_dvd_dm P hH hr hlt hu (i + 1)
  have hq := den_dvd_dm P hH hr hlt hu (i - 1)
  have hq2' : Nat.Coprime (u (i + 1)).den (stepD P i) := by
    rw [stepD_eq]
    refine Nat.Coprime.pow_right _ ?_
    refine (Nat.Coprime.symm ((Nat.Prime.coprime_iff_not_dvd Nat.prime_two).mpr ?_))
    exact fun h2 => P.dm_not_dvd_two hH hlt (h2.trans hq')
  have hq3 : Nat.Coprime (u (i - 1)).den (stepN P i) := by
    unfold stepN
    refine Nat.Coprime.pow_right _ ?_
    refine (Nat.Coprime.symm ((Nat.Prime.coprime_iff_not_dvd Nat.prime_three).mpr ?_))
    exact fun h3 => P.dm_not_dvd_three hlt (h3.trans hq)
  apply Nat.dvd_antisymm
  · -- den(u_(i+1)) divides den(u_(i-1))
    refine hq2'.dvd_of_dvd_mul_left ?_
    refine den_dvd_of_mul_eq (u (i + 1)) (stepD P i * (u (i - 1)).den)
      (stepN P i * (u (i - 1)).num + conductor H * P.R i * (u (i - 1)).den) ?_
    have := Rat.mul_den_eq_num (u (i - 1))
    push_cast
    calc u (i + 1) * ((stepD P i : ℚ) * (u (i - 1)).den)
        = ((stepD P i : ℚ) * u (i + 1)) * (u (i - 1)).den := by ring
      _ = _ := by
        rw [h]
        linear_combination (stepN P i : ℚ) * this
  · refine hq3.dvd_of_dvd_mul_left ?_
    refine den_dvd_of_mul_eq (u (i - 1)) (stepN P i * (u (i + 1)).den)
      (stepD P i * (u (i + 1)).num - conductor H * P.R i * (u (i + 1)).den) ?_
    have := Rat.mul_den_eq_num (u (i + 1))
    push_cast
    calc u (i - 1) * ((stepN P i : ℚ) * (u (i + 1)).den)
        = ((stepN P i : ℚ) * u (i - 1)) * (u (i + 1)).den := by ring
      _ = _ := by
        have h' : (stepN P i : ℚ) * u (i - 1) = stepD P i * u (i + 1) - conductor H * P.R i := by
          linarith
        rw [h']
        linear_combination (stepD P i : ℚ) * this

theorem den_const [NeZero r] (P : Pattern H r) (hH : 1 ≤ H) (hr : Odd r)
    (hlt : 3 ^ P.t < 2 ^ P.a) {u : ZMod r → ℚ} (hu : P.Eqns u) (s : ZMod r) :
    (u s).den = (u 0).den := by
  obtain ⟨j, rfl⟩ := exists_two_mul hr s
  induction j with
  | zero => simp
  | succ j ih =>
    have := den_step P hH hr hlt hu (2 * (j : ZMod r) + 1)
    rw [show 2 * (j : ZMod r) + 1 - 1 = 2 * (j : ZMod r) by ring] at this
    rw [show 2 * ((j + 1 : ℕ) : ZMod r) = 2 * (j : ZMod r) + 1 + 1 by push_cast; ring, this, ih]

end Pattern

/-! The reconstructed phases satisfy the endpoint equations -/

theorem rho_cast {H : ℕ} (_hH : 1 ≤ H) :
    ((3 : ℚ) ^ rho H) * conductor H = ((2 : ℚ) ^ H) ^ 2 - 1 := by
  have h := three_pow_rho_mul_conductor H
  have h1 : 1 ≤ (2 ^ H) ^ 2 := Nat.one_le_pow _ _ (by positivity)
  have h2 : ((3 ^ rho H * conductor H : ℕ) : ℚ) = (((2 ^ H) ^ 2 - 1 : ℕ) : ℚ) := by rw [h]
  push_cast [Nat.cast_sub h1] at h2
  exact h2

namespace Pattern

variable {H r : ℕ}

theorem grid_succ (P : Pattern H r) (u : ZMod r → ℚ) (i : ZMod r) :
    P.grid u (i + 1) = 2 ^ P.T (i + 1) * u (i + 1) + 3 ^ P.m i * u i := by
  simp [grid]

theorem endpoint_eqs (P : Pattern H r) (hH : 1 ≤ H) {u : ZMod r → ℚ} (hu : P.Eqns u)
    (σ l : ZMod r → ℚ) (hσ : ∀ i, σ i = P.grid u i / conductor H)
    (hl : ∀ i, l i = σ i + 3 ^ rho H * 2 ^ P.T i * u i) (i : ZMod r) :
    2 ^ P.T i * l (i + 1) = 3 ^ P.m i * σ i + P.R i ∧
      2 ^ (P.T i + 2 * H) * σ (i + 1) = 3 ^ P.m i * l i + P.R i := by
  have hC : (conductor H : ℚ) ≠ 0 := by
    have := conductor_pos hH
    positivity
  have hrho := rho_cast hH
  have hs1 : (conductor H : ℚ) * σ (i + 1) = 2 ^ P.T (i + 1) * u (i + 1) + 3 ^ P.m i * u i := by
    rw [hσ, mul_div_cancel₀ _ hC, grid_succ]
  have hs0 : (conductor H : ℚ) * σ i = 2 ^ P.T i * u i + 3 ^ P.m (i - 1) * u (i - 1) := by
    rw [hσ, mul_div_cancel₀ _ hC]; rfl
  have heq := hu i
  simp only [stepD, stepN] at heq
  push_cast at heq
  constructor
  · apply mul_left_cancel₀ hC
    rw [hl (i + 1)]
    linear_combination (2 ^ P.T i : ℚ) * hs1 +
      (2 ^ P.T i * 2 ^ P.T (i + 1) * u (i + 1)) * hrho - (3 ^ P.m i : ℚ) * hs0 + heq
  · apply mul_left_cancel₀ hC
    rw [hl i]
    linear_combination (2 ^ P.T i * (2 ^ H) ^ 2 : ℚ) * hs1 +
      (-(3 ^ P.m i * 2 ^ P.T i * u i)) * hrho - (3 ^ P.m i : ℚ) * hs0 + heq

end Pattern

/-! Paired returns and the endpoint equations -/

namespace Pattern

variable {H r : ℕ}

theorem word_hi_sum (P : Pattern H r) (i : ZMod r) :
    (P.normals i ++ [P.terminal i + H]).sum = P.T i + 2 * H := by
  have := P.terminal_gt i
  simp only [List.sum_append, List.sum_singleton, T, A]; omega

theorem word_lo_sum (P : Pattern H r) (i : ZMod r) :
    (P.normals i ++ [P.terminal i - H]).sum = P.T i := by
  have := P.terminal_gt i
  simp only [List.sum_append, List.sum_singleton, T, A]; omega

theorem word_length (P : Pattern H r) (i : ZMod r) (e : ℕ) :
    (P.normals i ++ [e]).length = P.m i := by
  simp [m]

theorem word_ordNum (P : Pattern H r) (i : ZMod r) (e : ℕ) :
    ordNum (P.normals i ++ [e]) = P.R i :=
  ordNum_append_singleton _ _ _

theorem word_pos_hi (P : Pattern H r) (i : ZMod r) :
    ∀ e ∈ P.normals i ++ [P.terminal i + H], 1 ≤ e := by
  intro e he
  have := P.terminal_gt i
  rcases List.mem_append.mp he with h | h
  · exact P.normals_pos i e h
  · simp at h; omega

theorem word_pos_lo (P : Pattern H r) (i : ZMod r) :
    ∀ e ∈ P.normals i ++ [P.terminal i - H], 1 ≤ e := by
  intro e he
  have := P.terminal_gt i
  rcases List.mem_append.mp he with h | h
  · exact P.normals_pos i e h
  · simp at h; omega

theorem isReturn_of_eqs (P : Pattern H r) (l σ : ZMod r → ℕ) (hl : ∀ i, Odd (l i))
    (hσ : ∀ i, Odd (σ i))
    (h5a : ∀ i, 2 ^ P.T i * l (i + 1) = 3 ^ P.m i * σ i + P.R i)
    (h5b : ∀ i, 2 ^ (P.T i + 2 * H) * σ (i + 1) = 3 ^ P.m i * l i + P.R i) :
    P.IsReturn l σ := by
  intro i
  constructor
  · refine OddChain.of_eq (P.word_pos_hi i) (hl i) (hσ (i + 1)) ?_
    rw [word_hi_sum, word_length, word_ordNum]
    exact h5b i
  · refine OddChain.of_eq (P.word_pos_lo i) (hσ i) (hl (i + 1)) ?_
    rw [word_lo_sum, word_length, word_ordNum]
    exact h5a i

theorem eqs_of_isReturn (P : Pattern H r) {l σ : ZMod r → ℕ} (h : P.IsReturn l σ) (i : ZMod r) :
    2 ^ P.T i * l (i + 1) = 3 ^ P.m i * σ i + P.R i ∧
      2 ^ (P.T i + 2 * H) * σ (i + 1) = 3 ^ P.m i * l i + P.R i := by
  obtain ⟨h1, h2⟩ := h i
  have e1 := h1.eq
  have e2 := h2.eq
  rw [word_hi_sum, word_length, word_ordNum] at e1
  rw [word_lo_sum, word_length, word_ordNum] at e2
  exact ⟨e2, e1⟩

end Pattern

/-! A paired return forces the reconstructed phases -/

namespace Pattern

variable {H r : ℕ}

theorem return_phases [NeZero r] (P : Pattern H r) (hH : 1 ≤ H) (hr : Odd r)
    (hlt : 3 ^ P.t < 2 ^ P.a) {u : ZMod r → ℚ} (hu : P.Eqns u) {l σ : ZMod r → ℕ}
    (hret : P.IsReturn l σ) (i : ZMod r) :
    (σ i : ℚ) = P.grid u i / conductor H ∧
      (l i : ℚ) = σ i + 3 ^ rho H * 2 ^ P.T i * u i := by
  have hC : (conductor H : ℚ) ≠ 0 := by
    have := conductor_pos hH
    positivity
  have hrho := rho_cast hH
  have h3 : (3 : ℚ) ^ rho H ≠ 0 := by positivity
  have hX : ∀ i, (2 : ℚ) ^ P.T i ≠ 0 := fun i => by positivity
  have a5 : ∀ i, 2 ^ P.T i * (l (i + 1) : ℚ) = 3 ^ P.m i * σ i + P.R i ∧
      2 ^ (P.T i + 2 * H) * (σ (i + 1) : ℚ) = 3 ^ P.m i * l i + P.R i := by
    intro i
    obtain ⟨h1, h2⟩ := P.eqs_of_isReturn hret i
    exact ⟨by exact_mod_cast h1, by exact_mod_cast h2⟩
  set v : ZMod r → ℚ := fun i => ((l i : ℚ) - σ i) / (3 ^ rho H * 2 ^ P.T i) with hvdef
  have hv : ∀ i, 3 ^ rho H * 2 ^ P.T i * v i = (l i : ℚ) - σ i := by
    intro i
    simp only [hvdef]
    rw [mul_div_cancel₀ _ (mul_ne_zero h3 (hX i))]
  have hdiff : ∀ i, ((2 : ℚ) ^ H) ^ 2 * σ (i + 1) - l (i + 1) = 3 ^ P.m i * (3 ^ rho H * v i) := by
    intro i
    apply mul_left_cancel₀ (hX i)
    have := a5 i
    have := hv i
    linear_combination (a5 i).2 - (a5 i).1 - (3 ^ P.m i : ℚ) * hv i
  have hs : ∀ i, (conductor H : ℚ) * σ (i + 1) = 3 ^ P.m i * v i + 2 ^ P.T (i + 1) * v (i + 1) := by
    intro i
    apply mul_left_cancel₀ h3
    linear_combination (σ (i + 1) : ℚ) * hrho + hdiff i - hv (i + 1)
  have hEq : P.Eqns v := by
    intro i
    have hsp := hs (i - 1)
    rw [sub_add_cancel] at hsp
    simp only [stepD, stepN]
    push_cast
    linear_combination (conductor H : ℚ) * (a5 i).1 +
      ((conductor H : ℚ) * 2 ^ P.T i) * hv (i + 1) - (2 ^ P.T i : ℚ) * hs i -
      ((2 ^ P.T i : ℚ) * 2 ^ P.T (i + 1) * v (i + 1)) * hrho + (3 ^ P.m i : ℚ) * hsp
  have hvu : v = u := Eqns.unique P hr hlt hEq hu
  have hsp := hs (i - 1)
  rw [sub_add_cancel, hvu] at hsp
  have hvi := hv i
  rw [hvu] at hvi
  refine ⟨?_, ?_⟩
  · rw [eq_div_iff hC]
    unfold grid
    linear_combination hsp
  · linear_combination -hvi

end Pattern

/-! Integrality of the kernel values -/

namespace Pattern

variable {H r : ℕ}

theorem odd_CK [NeZero r] (P : Pattern H r) (hH : 1 ≤ H) (s : ZMod r) :
    Odd (conductor H * kerK P s r) :=
  (conductor_odd hH).mul (kerK_r_facts P hH s).1

theorem u_nat [NeZero r] (P : Pattern H r) (hH : 1 ≤ H) (hr : Odd r)
    (hlt : 3 ^ P.t < 2 ^ P.a) {u : ZMod r → ℚ} (hu : P.Eqns u) (hpos : ∀ i, 0 < u i)
    (hdvd : P.dm ∣ conductor H * kerK P 0 r) (s : ZMod r) :
    ∃ n : ℕ, u s = n ∧ Odd n := by
  have hdm0 : (P.dm : ℚ) ≠ 0 := by
    have := two_pow_gt P hlt
    rw [← dm_cast_Q P hlt] at this
    exact this.ne'
  have hden0 : (u 0).den = 1 := by
    obtain ⟨k, hk⟩ := hdvd
    have h := u_mul_dm P hH hr hlt hu 0
    rw [hk] at h
    have : u 0 = k := by
      have h' : u 0 * (P.dm : ℚ) = (P.dm : ℚ) * k := by exact_mod_cast h
      exact mul_right_cancel₀ hdm0 (by rw [h']; ring)
    rw [this]; exact Rat.den_natCast k
  have hden : (u s).den = 1 := (den_const P hH hr hlt hu s).trans hden0
  have hnum : (u s) = ((u s).num : ℚ) := (Rat.coe_int_num_of_den_eq_one hden).symm
  have hnumpos : 0 < (u s).num := Rat.num_pos.mpr (hpos s)
  refine ⟨(u s).num.toNat, ?_, ?_⟩
  · have h4 : (((u s).num.toNat : ℕ) : ℤ) = (u s).num := Int.toNat_of_nonneg hnumpos.le
    exact hnum.trans (by exact_mod_cast h4.symm)
  · have h := u_mul_dm P hH hr hlt hu s
    rw [hnum] at h
    have h2 : (u s).num.toNat * P.dm = conductor H * kerK P s r := by
      have : ((u s).num : ℚ) * (P.dm : ℚ) = ((conductor H * kerK P s r : ℕ) : ℚ) := by
        exact_mod_cast h
      have h3 : (u s).num * (P.dm : ℤ) = ((conductor H * kerK P s r : ℕ) : ℤ) := by
        exact_mod_cast this
      have h4 : (((u s).num.toNat : ℕ) : ℤ) = (u s).num := Int.toNat_of_nonneg hnumpos.le
      rw [← h4] at h3
      exact_mod_cast h3
    have := P.odd_CK hH s
    rw [← h2] at this
    exact (Nat.odd_mul.mp this).1

theorem return_integral [NeZero r] (P : Pattern H r) (hH : 1 ≤ H) (hr : Odd r)
    (hlt : 3 ^ P.t < 2 ^ P.a) {u : ZMod r → ℚ} (hu : P.Eqns u) {l σ : ZMod r → ℕ}
    (hret : P.IsReturn l σ) : P.dm ∣ conductor H * kerK P 0 r := by
  obtain ⟨-, hl⟩ := P.return_phases hH hr hlt hu hret 0
  have hdvd : (u 0).den ∣ 3 ^ rho H * 2 ^ P.T 0 := by
    refine den_dvd_of_mul_eq _ _ ((l 0 : ℤ) - σ 0) ?_
    push_cast
    rw [hl]; ring
  have hq := den_dvd_dm P hH hr hlt hu 0
  have hcop : Nat.Coprime (u 0).den (3 ^ rho H * 2 ^ P.T 0) := by
    refine Nat.Coprime.mul_right (Nat.Coprime.pow_right _ ?_) (Nat.Coprime.pow_right _ ?_)
    · exact (Nat.Coprime.symm ((Nat.Prime.coprime_iff_not_dvd Nat.prime_three).mpr
        fun h3 => P.dm_not_dvd_three hlt (h3.trans hq)))
    · exact (Nat.Coprime.symm ((Nat.Prime.coprime_iff_not_dvd Nat.prime_two).mpr
        fun h2 => P.dm_not_dvd_two hH hlt (h2.trans hq)))
  have hden : (u 0).den = 1 := Nat.Coprime.eq_one_of_dvd hcop hdvd
  have hnum : (u 0) = ((u 0).num : ℚ) := (Rat.coe_int_num_of_den_eq_one hden).symm
  have h := u_mul_dm P hH hr hlt hu 0
  rw [hnum] at h
  have h3 : (u 0).num * (P.dm : ℤ) = ((conductor H * kerK P 0 r : ℕ) : ℤ) := by
    exact_mod_cast h
  exact Int.natCast_dvd_natCast.mp ⟨(u 0).num, by rw [← h3]; ring⟩

end Pattern

/-! Propagation of the grid congruence and construction of the return -/

namespace Pattern

variable {H r : ℕ}

theorem cong_all [NeZero r] (P : Pattern H r) (hH : 1 ≤ H) (hr : Odd r)
    (hlt : 3 ^ P.t < 2 ^ P.a) {u : ZMod r → ℚ} (hu : P.Eqns u) (hpos : ∀ i, 0 < u i)
    (hdvd : P.dm ∣ conductor H * kerK P 0 r) (i0 : ZMod r) (z0 : ℤ)
    (hz0 : P.grid u i0 = (conductor H : ℚ) * z0) :
    ∀ i : ZMod r, ∃ z : ℤ, P.grid u i = (conductor H : ℚ) * z := by
  choose n hn using u_nat P hH hr hlt hu hpos hdvd
  set g : ZMod r → ℤ := fun i => 2 ^ P.T i * n i + 3 ^ P.m (i - 1) * n (i - 1) with hg
  have hgrid : ∀ i, P.grid u i = (g i : ℚ) := by
    intro i
    simp only [grid, hg, (hn _).1]
    push_cast; ring
  have hdiv : ∀ i, (∃ z : ℤ, P.grid u i = (conductor H : ℚ) * z) ↔ (conductor H : ℤ) ∣ g i := by
    intro i
    rw [hgrid]
    constructor
    · rintro ⟨z, hz⟩
      exact ⟨z, by exact_mod_cast hz⟩
    · rintro ⟨z, hz⟩
      exact ⟨z, by rw [hz]; push_cast; ring⟩
  have hrhoZ : (3 : ℤ) ^ rho H * conductor H = ((2 : ℤ) ^ H) ^ 2 - 1 := by
    have h := rho_cast hH
    exact_mod_cast h
  have hcop : IsCoprime (conductor H : ℤ) (2 : ℤ) := by
    have : Nat.Coprime (conductor H) 2 :=
      Nat.Coprime.symm ((Nat.Prime.coprime_iff_not_dvd Nat.prime_two).mpr
        (fun h => (Nat.not_even_iff_odd.mpr (conductor_odd hH)) (even_iff_two_dvd.mpr h)))
    exact_mod_cast (Nat.isCoprime_iff_coprime.mpr this)
  have hstep : ∀ i, (conductor H : ℤ) ∣ g i → (conductor H : ℤ) ∣ g (i + 1) := by
    intro i hi
    have heq := hu i
    simp only [stepD, stepN, (hn _).1] at heq
    have heqZ : ((2 : ℤ) ^ H) ^ 2 * 2 ^ (P.T i + P.T (i + 1)) * n (i + 1) =
        3 ^ (P.m i + P.m (i - 1)) * n (i - 1) + conductor H * P.R i := by
      exact_mod_cast heq
    have hg1 : g (i + 1) = 2 ^ P.T (i + 1) * n (i + 1) + 3 ^ P.m i * n i := by
      simp [hg]
    have id4 : 2 ^ P.T i * g (i + 1) - 3 ^ P.m i * g i =
        conductor H * (P.R i - 3 ^ rho H * 2 ^ (P.T i + P.T (i + 1)) * n (i + 1)) := by
      rw [hg1]
      simp only [hg]
      linear_combination heqZ + (2 ^ (P.T i + P.T (i + 1)) * (n (i + 1) : ℤ)) * hrhoZ
    have h1 : (conductor H : ℤ) ∣ 2 ^ P.T i * g (i + 1) := by
      have : 2 ^ P.T i * g (i + 1) = 3 ^ P.m i * g i +
          conductor H * (P.R i - 3 ^ rho H * 2 ^ (P.T i + P.T (i + 1)) * n (i + 1)) := by
        linear_combination id4
      rw [this]
      exact Dvd.dvd.add (Dvd.dvd.mul_left hi _) (Dvd.intro _ rfl)
    exact (IsCoprime.pow_right hcop).dvd_of_dvd_mul_left h1
  have hall : ∀ j : ℕ, (conductor H : ℤ) ∣ g (i0 + j) := by
    intro j
    induction j with
    | zero => simpa using (hdiv i0).mp ⟨z0, hz0⟩
    | succ j ih =>
      have := hstep _ ih
      rwa [show i0 + ((j + 1 : ℕ) : ZMod r) = i0 + (j : ZMod r) + 1 by push_cast; ring]
  intro i
  rw [hdiv]
  have := hall (i - i0).val
  rwa [ZMod.natCast_zmod_val, add_sub_cancel] at this

theorem exists_return [NeZero r] (P : Pattern H r) (hH : 1 ≤ H) (hr : Odd r)
    (hlt : 3 ^ P.t < 2 ^ P.a) {u : ZMod r → ℚ} (hu : P.Eqns u) (hpos : ∀ i, 0 < u i)
    (hdvd : P.dm ∣ conductor H * kerK P 0 r)
    (hcong : ∀ i : ZMod r, ∃ z : ℤ, P.grid u i = (conductor H : ℚ) * z) :
    ∃ l σ : ZMod r → ℕ, P.IsReturn l σ := by
  choose n hn using u_nat P hH hr hlt hu hpos hdvd
  choose z hz using hcong
  have hC : (0 : ℚ) < conductor H := by exact_mod_cast conductor_pos hH
  have hgridpos : ∀ i, 0 < P.grid u i := by
    intro i
    unfold grid
    have := hpos i
    have := hpos (i - 1)
    positivity
  have hzpos : ∀ i, 0 < z i := by
    intro i
    have h := hgridpos i
    rw [hz i] at h
    have : (0 : ℚ) < z i := pos_of_mul_pos_right h hC.le
    exact_mod_cast this
  set σ : ZMod r → ℕ := fun i => (z i).toNat with hσdef
  have hσz : ∀ i, ((σ i : ℕ) : ℤ) = z i := fun i => Int.toNat_of_nonneg (hzpos i).le
  have hσQ : ∀ i, (σ i : ℚ) = P.grid u i / conductor H := by
    intro i
    rw [eq_div_iff hC.ne', hz i]
    have : ((σ i : ℕ) : ℚ) = ((z i : ℤ) : ℚ) := by exact_mod_cast hσz i
    rw [this]; ring
  set l : ZMod r → ℕ := fun i => σ i + 3 ^ rho H * 2 ^ P.T i * n i with hldef
  have hlQ : ∀ i, (l i : ℚ) = σ i + 3 ^ rho H * 2 ^ P.T i * u i := by
    intro i
    simp only [hldef, (hn i).1]; push_cast; ring
  have hCσ : ∀ i, conductor H * σ i = 2 ^ P.T i * n i + 3 ^ P.m (i - 1) * n (i - 1) := by
    intro i
    have h := hσQ i
    rw [eq_div_iff hC.ne'] at h
    unfold grid at h
    rw [(hn i).1, (hn (i - 1)).1] at h
    exact_mod_cast (by linarith : (conductor H : ℚ) * σ i =
      2 ^ P.T i * n i + 3 ^ P.m (i - 1) * n (i - 1))
  have hσodd : ∀ i, Odd (σ i) := by
    intro i
    have h1 : Odd (conductor H * σ i) := by
      rw [hCσ i]
      have h2 : Even (2 ^ P.T i * n i) :=
        (Nat.even_pow.mpr ⟨even_two, by have := P.T_pos i; omega⟩).mul_right _
      exact h2.add_odd ((Odd.pow (by decide : Odd 3)).mul (hn _).2)
    exact (Nat.odd_mul.mp h1).2
  have hlodd : ∀ i, Odd (l i) := by
    intro i
    have h2 : Even (3 ^ rho H * 2 ^ P.T i * n i) :=
      (((Nat.even_pow.mpr ⟨even_two, by have := P.T_pos i; omega⟩).mul_left _)).mul_right _
    exact (hσodd i).add_even h2
  have hend := fun i => P.endpoint_eqs hH hu (fun i => (σ i : ℚ)) (fun i => (l i : ℚ)) hσQ hlQ i
  refine ⟨l, σ, P.isReturn_of_eqs l σ hlodd hσodd (fun i => ?_) (fun i => ?_)⟩
  · exact_mod_cast (hend i).1
  · exact_mod_cast (hend i).2

end Pattern

/-! The claim -/

theorem dvd_iff_dm {H r : ℕ} [NeZero r] (P : Pattern H r) (hlt : 3 ^ P.t < 2 ^ P.a) :
    ((((2 : ℤ) ^ P.a - 3 ^ P.t) * (2 ^ P.a + 3 ^ P.t) : ℤ) ∣
        (conductor H : ℤ) * (P.kerK 0 r : ℤ)) ↔ P.dm ∣ conductor H * P.kerK 0 r := by
  rw [P.dm_cast hlt]
  exact_mod_cast Int.natCast_dvd_natCast (m := P.dm) (n := conductor H * P.kerK 0 r)

theorem claim : statement := by
  intro H hH r _ hr P hlt
  refine ⟨rho_eq hH, ?_, ?_⟩
  · obtain ⟨u, hu⟩ := P.exists_eqns hr hlt
    refine ⟨u, ⟨fun i => Pattern.Eqns.pos P hH hr hlt hu i, hu⟩, ?_⟩
    rintro v ⟨-, hv⟩
    exact Pattern.Eqns.unique P hr hlt hv hu
  · rintro u ⟨hpos, hu⟩
    have hdm : (0 : ℤ) < (P.dm : ℤ) := by
      have := Pattern.two_pow_gt P hlt
      rw [← Pattern.dm_cast_Q P hlt] at this
      exact_mod_cast this
    have hu0 : u 0 = (((conductor H : ℤ) * (P.kerK 0 r : ℤ) : ℤ) : ℚ) /
        ((((2 : ℤ) ^ P.a - 3 ^ P.t) * (2 ^ P.a + 3 ^ P.t) : ℤ) : ℚ) := by
      rw [P.dm_cast hlt, Pattern.u_eq_div P hH hr hlt hu 0]
      push_cast; rfl
    refine ⟨fun i => Pattern.u_val P hH hr hlt hu i, fun i => Pattern.den_const P hH hr hlt hu i,
      ?_, ?_, ?_, ?_, ?_⟩
    · rw [hu0]; push_cast; rfl
    · rw [hu0, den_formula _ _ (by rw [P.dm_cast hlt]; exact hdm)]
    · rw [dvd_iff_dm P hlt]
      constructor
      · rintro ⟨l, σ, hret⟩
        refine ⟨Pattern.return_integral P hH hr hlt hu hret, 0, σ 0, ?_⟩
        have := (Pattern.return_phases P hH hr hlt hu hret 0).1
        have hC : (conductor H : ℚ) ≠ 0 := by exact_mod_cast (conductor_pos hH).ne'
        rw [eq_div_iff hC] at this
        push_cast
        linarith
      · rintro ⟨hdvd, i0, z0, hz0⟩
        exact Pattern.exists_return P hH hr hlt hu hpos hdvd
          (Pattern.cong_all P hH hr hlt hu hpos hdvd i0 z0 hz0)
    · rw [dvd_iff_dm P hlt]
      rintro ⟨hdvd, i0, z0, hz0⟩
      exact Pattern.cong_all P hH hr hlt hu hpos hdvd i0 z0 hz0
    · intro l σ hret i
      exact Pattern.return_phases P hH hr hlt hu hret i

end Collatz.L2338
