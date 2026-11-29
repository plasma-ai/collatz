/-
Collatz/G1Tower/L3480_NonlinearOrbitCertificate/Proof.lean -- proof of
claim L3480.

Wiki claim: wiki/theory/g1_tower/L3480_nonlinear_orbit_certificate (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Orbit combinatorics: the step relations for `Y = (p-2) x + e`, the
  infinitude of odd steps, the times `oddTime n = n + E_n`, monotone
  `E`, and the integer recurrences `2 W_0 = N + e c_0`,
  `2 W_n = p W_(n-1) + e c_n` (`WW_zero`, `WW_succ`).
* Exact factorization: the recurrences give `(2 - p q) W = N + e f`
  modulo `q^(M+1)` (`exists_window_remainder`); the difference-of-powers
  identity then gives `P(q, f) - P(q, -eN) = e (2 - p q) X` modulo
  `q^(M+1)` (`window_identity`), whence the window recurrence
  `2 X_n = p X_(n-1)` for `L < n <= M` (`window_step`, `window_iter`) and
  the evaluation `C = -e 2^(L+1) X_L` at `q = 2/p`
  (`certificate_identity`, by telescoping).
* Divisibility: `gmin` is the min-plus valuation over exactly `r` parts;
  coefficients of `W f^(r-1)` are divisible by `2^(gmin r m)`
  (`two_pow_dvd_coeff_wf`), `sigma_D` is monotone and bounded by each
  `gmin` (`sigmaD_le_gmin`), so `2^sigma_D(M-L)` divides `X_M`
  (`two_pow_dvd_xPoly`) and `2^(M+1+sigma_D(M-L))` divides `C`
  (`two_pow_dvd_certificate`); the bound `sigma_D(m) >= E_(ceil(m/D)-1)`
  is the pigeonhole `sigmaD_lower`.
* Real place (`e = 1`): positive `W_n` with `W_(n-1) <= (2/p) W_n`,
  `2^(n+1) W_n = p^n alpha_n` (`WW_alpha`); a truncated weighted `l^1`
  norm `nrm` that is subadditive and submultiplicative bounds `X_L` by
  `W_L` times the norm of `S` (`xL_bound`, `nrm_sPoly`), and the
  geometric sums give `|C| < (2p/(p-2)) p^L H alpha^D` (`real_bound`).
* Distinct values: `alpha_L = N prod (1 + 1/Y_s)` over the even times
  (`alpha_eq_prod`), and a product over distinct integers at least 2 is
  at most `(m+2)/2` (`prod_one_add_inv_le`), giving
  `alpha_L <= N (L + E_L + 1)` (`alpha_le_of_injOn`).
-/
import Collatz.G1Tower.L3480_NonlinearOrbitCertificate.Statement

namespace Collatz.L3480

open Polynomial

/-! Orbit combinatorics -/

section Orbit

variable (p : ℕ) (e x₀ : ℤ)

/-- The standing hypotheses of the claim on `p`, `e`, `x₀`. -/
structure Hyp : Prop where
  three_le : 3 ≤ p
  odd_p : Odd p
  sign : e = 1 ∨ e = -1
  pos : 0 < x₀

variable {p e x₀}

theorem Hyp.odd_e (h : Hyp p e x₀) : Odd e := by
  rcases h.sign with rfl | rfl <;> decide

theorem Hyp.odd_pz (h : Hyp p e x₀) : Odd (p : ℤ) := by
  exact_mod_cast h.odd_p

theorem Hyp.odd_pm2 (h : Hyp p e x₀) : Odd ((p : ℤ) - 2) := by
  obtain ⟨a, ha⟩ := h.odd_pz
  exact ⟨a - 1, by omega⟩

theorem step_even {x : ℤ} (hx : Even x) : 2 * orbitStep p e x = x := by
  simp only [orbitStep, hx, ↓reduceIte]
  exact Int.mul_ediv_cancel' hx.two_dvd

theorem step_odd (h : Hyp p e x₀) {x : ℤ} (hx : ¬ Even x) :
    2 * orbitStep p e x = p * x + e := by
  simp only [orbitStep, hx, ↓reduceIte]
  apply Int.mul_ediv_cancel'
  have : Odd x := Int.not_even_iff_odd.mp hx
  exact ((h.odd_pz.mul this).add_odd h.odd_e).two_dvd

theorem orbit_succ (t : ℕ) : orbit p e x₀ (t + 1) = orbitStep p e (orbit p e x₀ t) := rfl

theorem orbit_pos (h : Hyp p e x₀) (t : ℕ) : 0 < orbit p e x₀ t := by
  induction t with
  | zero => exact h.pos
  | succ t ih =>
    rw [orbit_succ]
    by_cases hev : Even (orbit p e x₀ t)
    · have := step_even (p := p) (e := e) hev
      omega
    · have := step_odd h hev
      have h3 : (3 : ℤ) ≤ p := by exact_mod_cast h.three_le
      have : (3 : ℤ) * orbit p e x₀ t ≤ p * orbit p e x₀ t := by nlinarith
      rcases h.sign with rfl | rfl <;> omega

/-- `Y_t = (p-2) x_t + e`. -/
def Yv (p : ℕ) (e x₀ : ℤ) (t : ℕ) : ℤ := (p - 2) * orbit p e x₀ t + e

theorem Yv_zero : Yv p e x₀ 0 = nOrb p e x₀ := rfl

theorem Yv_even {t : ℕ} (hev : Even (orbit p e x₀ t)) :
    2 * Yv p e x₀ (t + 1) = Yv p e x₀ t + e := by
  have := step_even (p := p) (e := e) hev
  unfold Yv
  rw [orbit_succ]
  linear_combination ((p : ℤ) - 2) * this

theorem Yv_odd (h : Hyp p e x₀) {t : ℕ} (hev : ¬ Even (orbit p e x₀ t)) :
    2 * Yv p e x₀ (t + 1) = p * Yv p e x₀ t := by
  have := step_odd h hev
  unfold Yv
  rw [orbit_succ]
  linear_combination ((p : ℤ) - 2) * this

theorem Yv_even_odd_step (h : Hyp p e x₀) {t : ℕ} (hodd : Odd (orbit p e x₀ t)) :
    Even (Yv p e x₀ t) := by
  unfold Yv
  exact ((h.odd_pm2.mul hodd).add_odd h.odd_e)

theorem Yv_pos (h : Hyp p e x₀) (he1 : e = 1) (t : ℕ) : 0 < Yv p e x₀ t := by
  have h3 : (3 : ℤ) ≤ p := by exact_mod_cast h.three_le
  have := orbit_pos h t
  unfold Yv
  subst he1
  nlinarith

/-- A run of even steps: `2^k Y_(s+k) = Y_s + e (2^k - 1)`. -/
theorem Yv_run {s : ℕ} (k : ℕ) (hk : ∀ r, s ≤ r → r < s + k → Even (orbit p e x₀ r)) :
    2 ^ k * Yv p e x₀ (s + k) = Yv p e x₀ s + e * (2 ^ k - 1) := by
  induction k with
  | zero => simp
  | succ k ih =>
    have ih := ih (fun r h1 h2 => hk r h1 (by omega))
    have h2 := Yv_even (p := p) (e := e) (x₀ := x₀) (hk (s + k) (by omega) (by omega))
    rw [← add_assoc, pow_succ]
    linear_combination (2 : ℤ) ^ k * h2 + ih

end Orbit

/-! Odd steps, their times, and the even counts -/

section Times

variable {p : ℕ} {e x₀ : ℤ}

theorem odd_infinite (h : Hyp p e x₀) :
    {t | Odd (orbit p e x₀ t)}.Infinite := by
  refine Set.infinite_of_forall_exists_gt fun a => ?_
  by_contra hcon
  have hev : ∀ r, a < r → Even (orbit p e x₀ r) := by
    intro r hr
    by_contra hne
    exact hcon ⟨r, Int.not_even_iff_odd.mp hne, hr⟩
  have key : ∀ k, 2 ^ k * orbit p e x₀ (a + 1 + k) = orbit p e x₀ (a + 1) := by
    intro k
    induction k with
    | zero => simp
    | succ k ih =>
      have h2 := step_even (p := p) (e := e) (hev (a + 1 + k) (by omega))
      rw [← add_assoc, pow_succ, orbit_succ]
      linear_combination (2 : ℤ) ^ k * h2 + ih
  have hpos := orbit_pos h (a + 1 + (orbit p e x₀ (a + 1)).toNat)
  have hk := key (orbit p e x₀ (a + 1)).toNat
  have hlt : ((orbit p e x₀ (a + 1)).toNat : ℤ) < 2 ^ (orbit p e x₀ (a + 1)).toNat := by
    exact_mod_cast Nat.lt_two_pow_self
  have hx0 := orbit_pos h (a + 1)
  have : (orbit p e x₀ (a + 1)).toNat = orbit p e x₀ (a + 1) := Int.toNat_of_nonneg hx0.le
  nlinarith

theorem oddTime_odd (h : Hyp p e x₀) (n : ℕ) : Odd (orbit p e x₀ (oddTime p e x₀ n)) :=
  Nat.nth_mem_of_infinite (odd_infinite h) n

theorem oddTime_strictMono (h : Hyp p e x₀) : StrictMono (oddTime p e x₀) :=
  Nat.nth_strictMono (odd_infinite h)

theorem exists_oddTime_eq {r : ℕ} (hr : Odd (orbit p e x₀ r)) :
    ∃ m, oddTime p e x₀ m = r :=
  ⟨_, Nat.nth_count (p := fun t => Odd (orbit p e x₀ t)) hr⟩

theorem count_even_add_odd (t : ℕ) :
    Nat.count (fun t => Even (orbit p e x₀ t)) t +
      Nat.count (fun t => Odd (orbit p e x₀ t)) t = t := by
  induction t with
  | zero => simp
  | succ t ih =>
    rw [Nat.count_succ, Nat.count_succ]
    by_cases hev : Even (orbit p e x₀ t)
    · have : ¬ Odd (orbit p e x₀ t) := Int.not_odd_iff_even.mpr hev
      simp [hev, this]
      omega
    · have : Odd (orbit p e x₀ t) := Int.not_even_iff_odd.mp hev
      simp [hev, this]
      omega

theorem oddTime_eq (h : Hyp p e x₀) (n : ℕ) :
    oddTime p e x₀ n = n + E p e x₀ n := by
  have h1 := count_even_add_odd (p := p) (e := e) (x₀ := x₀) (oddTime p e x₀ n)
  have h2 : Nat.count (fun t => Odd (orbit p e x₀ t)) (oddTime p e x₀ n) = n :=
    Nat.count_nth_of_infinite (odd_infinite h) n
  unfold E
  omega

theorem even_before_oddTime_zero (h : Hyp p e x₀) {r : ℕ} (hr : r < oddTime p e x₀ 0) :
    Even (orbit p e x₀ r) := by
  by_contra hne
  obtain ⟨m, hm⟩ := exists_oddTime_eq (Int.not_even_iff_odd.mp hne)
  have := (oddTime_strictMono h).monotone (Nat.zero_le m)
  omega

theorem even_between_oddTime (h : Hyp p e x₀) {n r : ℕ} (h1 : oddTime p e x₀ n < r)
    (h2 : r < oddTime p e x₀ (n + 1)) : Even (orbit p e x₀ r) := by
  by_contra hne
  obtain ⟨m, hm⟩ := exists_oddTime_eq (Int.not_even_iff_odd.mp hne)
  have a1 := (oddTime_strictMono h).lt_iff_lt.mp (hm ▸ h1 : oddTime p e x₀ n < oddTime p e x₀ m)
  have a2 := (oddTime_strictMono h).lt_iff_lt.mp (hm ▸ h2 : oddTime p e x₀ m < oddTime p e x₀ (n + 1))
  omega

theorem E_mono (h : Hyp p e x₀) (n : ℕ) : E p e x₀ n ≤ E p e x₀ (n + 1) := by
  have h1 := oddTime_eq h n
  have h2 := oddTime_eq h (n + 1)
  have h3 : oddTime p e x₀ n < oddTime p e x₀ (n + 1) :=
    oddTime_strictMono h (Nat.lt_succ_self n)
  omega

theorem E_monotone (h : Hyp p e x₀) : Monotone (E p e x₀) :=
  monotone_nat_of_le_succ (E_mono h)

theorem Eprev_le_E (h : Hyp p e x₀) (n : ℕ) : Eprev p e x₀ n ≤ E p e x₀ n := by
  cases n with
  | zero => exact Nat.zero_le _
  | succ n => exact E_mono h n

theorem Eprev_monotone (h : Hyp p e x₀) : Monotone (Eprev p e x₀) := by
  intro a b hab
  cases a with
  | zero => exact Nat.zero_le _
  | succ a =>
    cases b with
    | zero => omega
    | succ b => exact E_monotone h (by omega)

theorem E_le_E_of_le (h : Hyp p e x₀) {a b : ℕ} (hab : a ≤ b) : E p e x₀ a ≤ E p e x₀ b :=
  E_monotone h hab

end Times

/-! The integer orbit recurrences for `W_n` -/

section Recurrence

variable {p : ℕ} {e x₀ : ℤ}

theorem WW_spec (h : Hyp p e x₀) (n : ℕ) :
    ∃ z : ℤ, Yv p e x₀ (oddTime p e x₀ n) = 2 * z ∧ WW p e x₀ n = 2 ^ E p e x₀ n * z := by
  obtain ⟨z, hz⟩ := Yv_even_odd_step h (oddTime_odd h n)
  refine ⟨z, by omega, ?_⟩
  have h1 : WW p e x₀ n = (2 ^ E p e x₀ n * Yv p e x₀ (oddTime p e x₀ n)) / 2 := by
    unfold WW Yv
    rw [oddTime_eq h n]
  rw [h1, hz]
  have : 2 ^ E p e x₀ n * (z + z) = 2 * (2 ^ E p e x₀ n * z) := by ring
  rw [this]
  exact Int.mul_ediv_cancel_left _ (by norm_num)

theorem two_WW (h : Hyp p e x₀) (n : ℕ) :
    2 * WW p e x₀ n = 2 ^ E p e x₀ n * Yv p e x₀ (oddTime p e x₀ n) := by
  obtain ⟨z, hz, hW⟩ := WW_spec h n
  rw [hz, hW]
  ring

theorem two_pow_dvd_WW (h : Hyp p e x₀) (n : ℕ) : (2 : ℤ) ^ E p e x₀ n ∣ WW p e x₀ n := by
  obtain ⟨z, _, hW⟩ := WW_spec h n
  exact ⟨z, hW⟩

theorem two_pow_dvd_cc (h : Hyp p e x₀) (n : ℕ) : (2 : ℤ) ^ Eprev p e x₀ n ∣ cc p e x₀ n := by
  unfold cc
  exact dvd_sub (pow_dvd_pow _ (Eprev_le_E h n)) dvd_rfl

theorem cc_nonneg (h : Hyp p e x₀) (n : ℕ) : 0 ≤ cc p e x₀ n := by
  unfold cc
  have : (2 : ℤ) ^ Eprev p e x₀ n ≤ 2 ^ E p e x₀ n :=
    pow_le_pow_right₀ (by norm_num) (Eprev_le_E h n)
  omega

theorem WW_zero (h : Hyp p e x₀) : 2 * WW p e x₀ 0 = nOrb p e x₀ + e * cc p e x₀ 0 := by
  have h0 := oddTime_eq h 0
  have hrun := Yv_run (p := p) (e := e) (x₀ := x₀) (s := 0) (E p e x₀ 0) (fun r _ hr =>
    even_before_oddTime_zero h (by omega))
  rw [two_WW h 0, h0]
  simp only [zero_add] at hrun ⊢
  rw [hrun, Yv_zero]
  simp [cc, Eprev]

theorem WW_succ (h : Hyp p e x₀) (n : ℕ) :
    2 * WW p e x₀ (n + 1) = p * WW p e x₀ n + e * cc p e x₀ (n + 1) := by
  obtain ⟨k, hk⟩ := Nat.exists_eq_add_of_le (E_mono h (p := p) (e := e) (x₀ := x₀) n)
  have ht1 := oddTime_eq h n
  have ht2 := oddTime_eq h (n + 1)
  have hodd := oddTime_odd h n
  have hY1 := Yv_odd h (Int.not_even_iff_odd.mpr hodd)
  have hrun := Yv_run (p := p) (e := e) (x₀ := x₀) (s := oddTime p e x₀ n + 1) k (fun r h1 h2 =>
    even_between_oddTime h (n := n) (by omega) (by omega))
  have hW1 := two_WW h n
  have hW2 := two_WW h (n + 1)
  have e2 : oddTime p e x₀ (n + 1) = oddTime p e x₀ n + 1 + k := by omega
  rw [e2] at hW2
  rw [hk] at hW2
  have hcc : cc p e x₀ (n + 1) = 2 ^ (E p e x₀ n + k) - 2 ^ E p e x₀ n := by
    simp [cc, Eprev, hk]
  rw [hcc]
  have hp : (2 : ℤ) ≠ 0 := by norm_num
  apply mul_left_cancel₀ hp
  have hpw : (2 : ℤ) ^ (E p e x₀ n + k) = 2 ^ E p e x₀ n * 2 ^ k := pow_add _ _ _
  rw [hpw] at hW2 ⊢
  have := hW1
  calc 2 * (2 * WW p e x₀ (n + 1))
      = 2 * (2 ^ E p e x₀ n * 2 ^ k * Yv p e x₀ (oddTime p e x₀ n + 1 + k)) := by rw [hW2]
    _ = _ := by
      rw [mul_assoc (2 ^ E p e x₀ n), hrun]
      linear_combination (2 ^ E p e x₀ n) * hY1 - (p : ℤ) * hW1

end Recurrence

/-! Truncated polynomials and the window identity -/

section PolyIdentity

variable {p : ℕ} {e x₀ : ℤ}

theorem coeff_sumCX (g : ℕ → ℤ) (M n : ℕ) :
    (∑ i ∈ Finset.range (M + 1), C (g i) * X ^ i).coeff n = if n ≤ M then g n else 0 := by
  rw [finsetSum_coeff]
  simp

theorem coeff_fpoly (M n : ℕ) :
    (fpoly p e x₀ M).coeff n = if n ≤ M then cc p e x₀ n else 0 :=
  coeff_sumCX _ _ _

theorem coeff_wpoly (M n : ℕ) :
    (wpoly p e x₀ M).coeff n = if n ≤ M then WW p e x₀ n else 0 :=
  coeff_sumCX _ _ _

theorem coeff_truncPoly (L : ℕ) (P : ℤ[X]) (n : ℕ) :
    (truncPoly L P).coeff n = if n ≤ L then P.coeff n else 0 :=
  coeff_sumCX _ _ _

theorem coeff_lin_zero (a b : ℤ) (q : ℤ[X]) :
    ((C a - C b * X) * q).coeff 0 = a * q.coeff 0 := by
  rw [sub_mul, coeff_sub, coeff_C_mul, mul_assoc, coeff_C_mul, coeff_X_mul_zero]
  simp

theorem coeff_lin_succ (a b : ℤ) (q : ℤ[X]) (m : ℕ) :
    ((C a - C b * X) * q).coeff (m + 1) = a * q.coeff (m + 1) - b * q.coeff m := by
  rw [sub_mul, coeff_sub, coeff_C_mul, mul_assoc, coeff_C_mul, coeff_X_mul]

theorem exists_window_remainder (h : Hyp p e x₀) (M : ℕ) :
    ∃ G : ℤ[X], (C 2 - C (p : ℤ) * X) * wpoly p e x₀ M =
      C (nOrb p e x₀) + C e * fpoly p e x₀ M + X ^ (M + 1) * G := by
  have hd : X ^ (M + 1) ∣ (C 2 - C (p : ℤ) * X) * wpoly p e x₀ M -
      (C (nOrb p e x₀) + C e * fpoly p e x₀ M) := by
    rw [X_pow_dvd_iff]
    intro d hd
    have hdM : d ≤ M := by omega
    cases d with
    | zero =>
      rw [coeff_sub, coeff_lin_zero, coeff_add, coeff_C_mul, coeff_C, coeff_wpoly,
        coeff_fpoly]
      simp only [hdM, ↓reduceIte]
      have := WW_zero h
      linarith
    | succ d =>
      rw [coeff_sub, coeff_lin_succ, coeff_add, coeff_C_mul, coeff_C_succ, coeff_wpoly,
        coeff_wpoly, coeff_fpoly]
      have h1 : d ≤ M := by omega
      simp only [hdM, h1, ↓reduceIte]
      have := WW_succ h d
      linarith
  obtain ⟨G, hG⟩ := hd
  exact ⟨G, by linear_combination hG⟩

end PolyIdentity

/-! The factorization identity and its coefficients -/

section Factorization

variable {p : ℕ} {e x₀ : ℤ}

/-- `∑ C(w^k) A_k`, the polynomial `P(q, -eN)`. -/
noncomputable def pw (D : ℕ) (A : ℕ → ℤ[X]) (w : ℤ) : ℤ[X] :=
  ∑ k ∈ Finset.Icc 1 D, C (w ^ k) * A k

theorem geom_identity (D : ℕ) (A : ℕ → ℤ[X]) (F : ℤ[X]) (w : ℤ) :
    ∑ k ∈ Finset.Icc 1 D, A k * F ^ k - pw D A w =
      (F - C w) * ∑ k ∈ Finset.Icc 1 D,
        A k * ∑ j ∈ Finset.range k, F ^ (k - 1 - j) * C (w ^ j) := by
  unfold pw
  rw [← Finset.sum_sub_distrib, Finset.mul_sum]
  refine Finset.sum_congr rfl fun k _ => ?_
  have h1 := (Commute.all (C w : ℤ[X]) F).mul_neg_geom_sum₂ k
  have h2 : ∑ j ∈ Finset.range k, F ^ (k - 1 - j) * C (w ^ j) =
      ∑ j ∈ Finset.range k, (C w) ^ j * F ^ (k - 1 - j) :=
    Finset.sum_congr rfl fun j _ => by rw [mul_comm, C_pow]
  rw [h2]
  calc A k * F ^ k - C (w ^ k) * A k
      = A k * (F ^ k - C w ^ k) := by rw [C_pow]; ring
    _ = _ := by rw [← h1]; ring

theorem window_identity (D M : ℕ) (A : ℕ → ℤ[X]) (G : ℤ[X]) (hee : e * e = 1)
    (hG : (C 2 - C (p : ℤ) * X) * wpoly p e x₀ M =
      C (nOrb p e x₀) + C e * fpoly p e x₀ M + X ^ (M + 1) * G) :
    pf p e x₀ D M A - pw D A (-e * nOrb p e x₀) =
      C e * ((C 2 - C (p : ℤ) * X) * xPoly p e x₀ D M A) -
        X ^ (M + 1) * (C e * G * sPoly p e x₀ D M A) := by
  have hee' : (C e : ℤ[X]) * C e = 1 := by rw [← C_mul, hee, C_1]
  have hxe : (C 2 - C (p : ℤ) * X) * xPoly p e x₀ D M A =
      (C (nOrb p e x₀) + C e * fpoly p e x₀ M + X ^ (M + 1) * G) * sPoly p e x₀ D M A := by
    rw [← hG, xPoly, mul_assoc]
  rw [hxe]
  have := geom_identity D A (fpoly p e x₀ M) (-e * nOrb p e x₀)
  unfold pf
  rw [this]
  unfold sPoly
  simp only [map_neg, map_mul]
  linear_combination (-(fpoly p e x₀ M) *
    ∑ k ∈ Finset.Icc 1 D, A k * ∑ j ∈ Finset.range k,
      fpoly p e x₀ M ^ (k - 1 - j) * C ((-e * nOrb p e x₀) ^ j)) * hee'

theorem coeff_pw_eq_zero (D L : ℕ) (A : ℕ → ℤ[X]) (w : ℤ)
    (hdeg : ∀ k ∈ Finset.Icc 1 D, (A k).natDegree ≤ L) {n : ℕ} (hn : L < n) :
    (pw D A w).coeff n = 0 := by
  unfold pw
  rw [finsetSum_coeff]
  refine Finset.sum_eq_zero fun k hk => ?_
  rw [coeff_C_mul, coeff_eq_zero_of_natDegree_lt (lt_of_le_of_lt (hdeg k hk) hn), mul_zero]

theorem coeff_window_diff (D M : ℕ) (A : ℕ → ℤ[X]) (G : ℤ[X]) (hee : e * e = 1)
    (hG : (C 2 - C (p : ℤ) * X) * wpoly p e x₀ M =
      C (nOrb p e x₀) + C e * fpoly p e x₀ M + X ^ (M + 1) * G) {n : ℕ} (hn : n ≤ M) :
    (pf p e x₀ D M A).coeff n - (pw D A (-e * nOrb p e x₀)).coeff n =
      e * (if n = 0 then 2 * (xPoly p e x₀ D M A).coeff 0
        else 2 * (xPoly p e x₀ D M A).coeff n - p * (xPoly p e x₀ D M A).coeff (n - 1)) := by
  have := congrArg (fun P => P.coeff n) (window_identity (x₀ := x₀) D M A G hee hG)
  simp only [coeff_sub, coeff_C_mul] at this
  rw [this, coeff_X_pow_mul']
  have h0 : ¬ (M + 1 ≤ n) := by omega
  simp only [h0, ↓reduceIte, sub_zero]
  cases n with
  | zero => rw [coeff_lin_zero]; simp
  | succ m => rw [coeff_lin_succ]; simp

theorem window_step (h : Hyp p e x₀) (D L M : ℕ) (A : ℕ → ℤ[X])
    (hdeg : ∀ k ∈ Finset.Icc 1 D, (A k).natDegree ≤ L)
    (hwin : ∀ n, L < n → n ≤ M → (pf p e x₀ D M A).coeff n = 0) {n : ℕ}
    (h1 : L < n) (h2 : n ≤ M) :
    2 * (xPoly p e x₀ D M A).coeff n = p * (xPoly p e x₀ D M A).coeff (n - 1) := by
  have hee : e * e = 1 := by rcases h.sign with rfl | rfl <;> norm_num
  obtain ⟨G, hG⟩ := exists_window_remainder h M
  have := coeff_window_diff (x₀ := x₀) D M A G hee hG h2
  have hn0 : n ≠ 0 := by omega
  rw [hwin n h1 h2, coeff_pw_eq_zero D L A _ hdeg h1, sub_zero] at this
  simp only [hn0, ↓reduceIte] at this
  have he0 : e ≠ 0 := by rcases h.sign with rfl | rfl <;> norm_num
  have := (mul_eq_zero.mp this.symm).resolve_left he0
  linarith

theorem window_iter (h : Hyp p e x₀) (D L M : ℕ) (A : ℕ → ℤ[X])
    (hdeg : ∀ k ∈ Finset.Icc 1 D, (A k).natDegree ≤ L)
    (hwin : ∀ n, L < n → n ≤ M → (pf p e x₀ D M A).coeff n = 0) (j : ℕ) (hj : L + j ≤ M) :
    2 ^ j * (xPoly p e x₀ D M A).coeff (L + j) = p ^ j * (xPoly p e x₀ D M A).coeff L := by
  induction j with
  | zero => simp
  | succ j ih =>
    have ih := ih (by omega)
    have hs := window_step h D L M A hdeg hwin (n := L + (j + 1)) (by omega) hj
    have e1 : L + (j + 1) - 1 = L + j := by omega
    rw [e1] at hs
    rw [pow_succ, pow_succ]
    linear_combination (2 : ℤ) ^ j * hs + (p : ℤ) * ih

end Factorization

/-! The exact certificate identity -/

section Certificate

variable {p : ℕ} {e x₀ : ℤ}

theorem eval_map_eq (Q : ℤ[X]) (L : ℕ) (hQ : ∀ n, L < n → Q.coeff n = 0) (r : ℚ) :
    (Q.map (Int.castRingHom ℚ)).eval r = ∑ n ∈ Finset.range (L + 1), (Q.coeff n : ℚ) * r ^ n := by
  have hnat : Q.natDegree ≤ L := natDegree_le_iff_coeff_eq_zero.mpr hQ
  rw [eval_eq_sum_range' (n := L + 1)]
  · simp [coeff_map]
  · exact lt_of_le_of_lt (natDegree_map_le) (by omega)

theorem telescope (p : ℕ) (hp : (p : ℚ) ≠ 0) (x : ℕ → ℚ) (L : ℕ) :
    ∑ n ∈ Finset.range (L + 1),
      (if n = 0 then 2 * x 0 else 2 * x n - p * x (n - 1)) * (2 / (p : ℚ)) ^ n =
      2 * x L * (2 / (p : ℚ)) ^ L := by
  induction L with
  | zero => simp
  | succ L ih =>
    rw [Finset.sum_range_succ, ih]
    simp only [Nat.succ_ne_zero, ↓reduceIte, Nat.add_sub_cancel]
    have hpr : (p : ℚ) * (2 / (p : ℚ)) = 2 := by field_simp
    rw [pow_succ]
    linear_combination (-(x L) * (2 / (p : ℚ)) ^ L) * hpr

theorem certificate_identity (h : Hyp p e x₀) (D L M : ℕ) (A : ℕ → ℤ[X]) (hLM : L ≤ M)
    (hdeg : ∀ k ∈ Finset.Icc 1 D, (A k).natDegree ≤ L) :
    ∑ k ∈ Finset.Icc 1 D, aCoeff p L (A k) * (-e * nOrb p e x₀ : ℚ) ^ k -
        (p : ℚ) ^ L * (((truncPoly L (pf p e x₀ D M A)).map (Int.castRingHom ℚ)).eval
          (2 / (p : ℚ))) =
      -e * 2 ^ (L + 1) * ((xPoly p e x₀ D M A).coeff L : ℚ) := by
  have hp : (p : ℚ) ≠ 0 := by
    have : (3 : ℚ) ≤ p := by exact_mod_cast h.three_le
    linarith
  have hee : e * e = 1 := by rcases h.sign with rfl | rfl <;> norm_num
  obtain ⟨G, hG⟩ := exists_window_remainder h M
  set r : ℚ := 2 / (p : ℚ) with hr
  set w : ℤ := -e * nOrb p e x₀ with hw
  -- the two evaluations as truncated sums
  have hA : ∀ k ∈ Finset.Icc 1 D, aCoeff p L (A k) =
      (p : ℚ) ^ L * ∑ n ∈ Finset.range (L + 1), ((A k).coeff n : ℚ) * r ^ n := by
    intro k hk
    unfold aCoeff
    rw [eval_map_eq (A k) L (fun n hn => coeff_eq_zero_of_natDegree_lt
      (lt_of_le_of_lt (hdeg k hk) hn))]
  have hB : (((truncPoly L (pf p e x₀ D M A)).map (Int.castRingHom ℚ)).eval r) =
      ∑ n ∈ Finset.range (L + 1), ((pf p e x₀ D M A).coeff n : ℚ) * r ^ n := by
    rw [eval_map_eq _ L (fun n hn => by
      have : ¬ n ≤ L := by omega
      simp [coeff_truncPoly, this])]
    refine Finset.sum_congr rfl fun n hn => ?_
    have : n ≤ L := by simpa [Nat.lt_succ_iff] using hn
    simp [coeff_truncPoly, this]
  have hP : ∑ k ∈ Finset.Icc 1 D, ((w : ℚ) ^ k) *
      ∑ n ∈ Finset.range (L + 1), ((A k).coeff n : ℚ) * r ^ n =
      ∑ n ∈ Finset.range (L + 1), ((pw D A w).coeff n : ℚ) * r ^ n := by
    unfold pw
    simp only [finsetSum_coeff, coeff_C_mul, Int.cast_sum, Int.cast_mul, Int.cast_pow,
      Finset.sum_mul, Finset.mul_sum]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun n _ => Finset.sum_congr rfl fun k _ => by ring
  have hlhs : ∑ k ∈ Finset.Icc 1 D, aCoeff p L (A k) * (-e * nOrb p e x₀ : ℚ) ^ k =
      (p : ℚ) ^ L * ∑ k ∈ Finset.Icc 1 D, ((w : ℚ) ^ k) *
        ∑ n ∈ Finset.range (L + 1), ((A k).coeff n : ℚ) * r ^ n := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun k hk => ?_
    rw [hA k hk]
    push_cast [hw]
    ring
  rw [hlhs, hP, hB]
  have hd : ∀ n ∈ Finset.range (L + 1), ((pf p e x₀ D M A).coeff n : ℚ) * r ^ n -
      ((pw D A w).coeff n : ℚ) * r ^ n =
      e * (if n = 0 then 2 * ((xPoly p e x₀ D M A).coeff 0 : ℚ)
        else 2 * ((xPoly p e x₀ D M A).coeff n : ℚ) - p * ((xPoly p e x₀ D M A).coeff (n - 1) : ℚ))
        * r ^ n := by
    intro n hn
    have hnL : n ≤ L := by simpa [Nat.lt_succ_iff] using hn
    have := coeff_window_diff (x₀ := x₀) D M A G hee hG (n := n) (by omega)
    have hc := congrArg (fun z : ℤ => (z : ℚ)) this
    simp only [Int.cast_sub, Int.cast_mul] at hc
    rw [← sub_mul, hc]
    by_cases hn0 : n = 0
    · simp [hn0]
    · simp [hn0]
  have hsum : ∑ n ∈ Finset.range (L + 1), ((pf p e x₀ D M A).coeff n : ℚ) * r ^ n -
      ∑ n ∈ Finset.range (L + 1), ((pw D A w).coeff n : ℚ) * r ^ n =
      e * (2 * ((xPoly p e x₀ D M A).coeff L : ℚ) * r ^ L) := by
    rw [← Finset.sum_sub_distrib, Finset.sum_congr rfl hd]
    have := telescope p hp (fun n => ((xPoly p e x₀ D M A).coeff n : ℚ)) L
    rw [← this, Finset.mul_sum]
    refine Finset.sum_congr rfl fun n _ => ?_
    ring
  have hpr : (p : ℚ) ^ L * r ^ L = 2 ^ L := by
    rw [← mul_pow, hr]
    field_simp
  calc (p : ℚ) ^ L * ∑ n ∈ Finset.range (L + 1), ((pw D A w).coeff n : ℚ) * r ^ n -
        (p : ℚ) ^ L * ∑ n ∈ Finset.range (L + 1), ((pf p e x₀ D M A).coeff n : ℚ) * r ^ n
      = -((p : ℚ) ^ L * (∑ n ∈ Finset.range (L + 1), ((pf p e x₀ D M A).coeff n : ℚ) * r ^ n -
          ∑ n ∈ Finset.range (L + 1), ((pw D A w).coeff n : ℚ) * r ^ n)) := by
        ring
    _ = _ := by
        rw [hsum]
        have : (p : ℚ) ^ L * (e * (2 * ((xPoly p e x₀ D M A).coeff L : ℚ) * r ^ L)) =
            e * 2 * ((xPoly p e x₀ D M A).coeff L : ℚ) * ((p : ℚ) ^ L * r ^ L) := by ring
        rw [this, hpr]
        ring

end Certificate

/-! The min-plus divisibility -/

section Valuation

variable {p : ℕ} {e x₀ : ℤ}

/-- The value of a partition `n` of length `r` for the min-plus bound. -/
noncomputable def partVal (p : ℕ) (e x₀ : ℤ) (r : ℕ) (n : ℕ → ℕ) : ℕ :=
  E p e x₀ (n 0) + ∑ i ∈ Finset.Ico 1 r, Eprev p e x₀ (n i)

/-- `g_r(m)`: the minimum partition value over exactly `r` parts. -/
noncomputable def gmin (p : ℕ) (e x₀ : ℤ) (r m : ℕ) : ℕ :=
  sInf {s : ℕ | ∃ n : ℕ → ℕ, ∑ i ∈ Finset.range r, n i = m ∧ s = partVal p e x₀ r n}

theorem gmin_nonempty (r m : ℕ) (hr : 1 ≤ r) :
    {s : ℕ | ∃ n : ℕ → ℕ, ∑ i ∈ Finset.range r, n i = m ∧ s = partVal p e x₀ r n}.Nonempty := by
  refine ⟨_, fun i => if i = 0 then m else 0, ?_, rfl⟩
  simp [Finset.sum_ite_eq', Finset.mem_range, Nat.pos_of_ne_zero (by omega : r ≠ 0)]

theorem gmin_spec (r m : ℕ) (hr : 1 ≤ r) :
    ∃ n : ℕ → ℕ, ∑ i ∈ Finset.range r, n i = m ∧ gmin p e x₀ r m = partVal p e x₀ r n :=
  Nat.sInf_mem (gmin_nonempty r m hr)

theorem gmin_le {r m : ℕ} {n : ℕ → ℕ} (hn : ∑ i ∈ Finset.range r, n i = m) :
    gmin p e x₀ r m ≤ partVal p e x₀ r n :=
  Nat.sInf_le ⟨n, hn, rfl⟩

theorem gmin_succ_le (r a b : ℕ) (hr : 1 ≤ r) :
    gmin p e x₀ (r + 1) (a + b) ≤ gmin p e x₀ r a + Eprev p e x₀ b := by
  obtain ⟨n, hn, hg⟩ := gmin_spec (p := p) (e := e) (x₀ := x₀) r a hr
  let n' : ℕ → ℕ := fun i => if i < r then n i else b
  have hsum : ∑ i ∈ Finset.range (r + 1), n' i = a + b := by
    rw [Finset.sum_range_succ]
    have : ∑ i ∈ Finset.range r, n' i = ∑ i ∈ Finset.range r, n i :=
      Finset.sum_congr rfl fun i hi => by simp [n', Finset.mem_range.mp hi]
    simp [this, hn, n']
  refine (gmin_le hsum).trans ?_
  unfold partVal at hg ⊢
  have h0 : n' 0 = n 0 := by simp [n', Nat.pos_of_ne_zero (by omega : r ≠ 0)]
  have hI : ∑ i ∈ Finset.Ico 1 r, Eprev p e x₀ (n' i) =
      ∑ i ∈ Finset.Ico 1 r, Eprev p e x₀ (n i) :=
    Finset.sum_congr rfl fun i hi => by simp [n', (Finset.mem_Ico.mp hi).2]
  rw [Finset.sum_Ico_succ_top hr, hI, h0]
  have : n' r = b := by simp [n']
  rw [this, hg]
  omega

theorem exists_le_partition (r : ℕ) : ∀ (n : ℕ → ℕ) (m : ℕ), m ≤ ∑ i ∈ Finset.range r, n i →
    ∃ n' : ℕ → ℕ, (∀ i, n' i ≤ n i) ∧ ∑ i ∈ Finset.range r, n' i = m := by
  induction r with
  | zero =>
    intro n m hm
    exact ⟨fun _ => 0, fun i => Nat.zero_le _, by simp at hm ⊢; omega⟩
  | succ r ih =>
    intro n m hm
    rw [Finset.sum_range_succ] at hm
    obtain ⟨n1, hn1, hs1⟩ := ih n (min m (∑ i ∈ Finset.range r, n i)) (min_le_right _ _)
    refine ⟨fun i => if i < r then n1 i else if i = r then m - min m (∑ i ∈ Finset.range r, n i) else 0,
      fun i => ?_, ?_⟩
    · by_cases h1 : i < r
      · simp [h1, hn1 i]
      · by_cases h2 : i = r
        · subst h2
          simp
          omega
        · simp [h1, h2]
    · rw [Finset.sum_range_succ]
      have : ∑ i ∈ Finset.range r, (if i < r then n1 i else if i = r then
          m - min m (∑ i ∈ Finset.range r, n i) else 0) = ∑ i ∈ Finset.range r, n1 i :=
        Finset.sum_congr rfl fun i hi => by simp [Finset.mem_range.mp hi]
      rw [this, hs1]
      simp

theorem sigmaD_le_gmin (h : Hyp p e x₀) {D r m m' : ℕ} (hr1 : 1 ≤ r) (hrD : r ≤ D) (hm : m ≤ m') :
    sigmaD p e x₀ D m ≤ gmin p e x₀ r m' := by
  obtain ⟨n, hn, hg⟩ := gmin_spec (p := p) (e := e) (x₀ := x₀) r m' hr1
  obtain ⟨n', hn', hs'⟩ := exists_le_partition r n m (by omega)
  have hle : sigmaD p e x₀ D m ≤ partVal p e x₀ r n' :=
    Nat.sInf_le ⟨r, Finset.mem_Icc.mpr ⟨hr1, hrD⟩, n', hs', rfl⟩
  refine hle.trans ?_
  rw [hg]
  unfold partVal
  have h1 : E p e x₀ (n' 0) ≤ E p e x₀ (n 0) := E_monotone h (hn' 0)
  have h2 : ∑ i ∈ Finset.Ico 1 r, Eprev p e x₀ (n' i) ≤ ∑ i ∈ Finset.Ico 1 r, Eprev p e x₀ (n i) :=
    Finset.sum_le_sum fun i _ => Eprev_monotone h (hn' i)
  omega

theorem two_pow_dvd_coeff_wf (h : Hyp p e x₀) (M : ℕ) (r' : ℕ) :
    ∀ m ≤ M, (2 : ℤ) ^ gmin p e x₀ (r' + 1) m ∣
      (wpoly p e x₀ M * fpoly p e x₀ M ^ r').coeff m := by
  induction r' with
  | zero =>
    intro m hm
    rw [pow_zero, mul_one, coeff_wpoly]
    simp only [hm, ↓reduceIte]
    refine (pow_dvd_pow _ ?_).trans (two_pow_dvd_WW h m)
    have := gmin_le (p := p) (e := e) (x₀ := x₀) (r := 1) (m := m) (n := fun _ => m) (by simp)
    simpa [partVal] using this
  | succ r' ih =>
    intro m hm
    rw [pow_succ, ← mul_assoc, coeff_mul]
    refine Finset.dvd_sum fun x hx => ?_
    have hx' := Finset.HasAntidiagonal.mem_antidiagonal.mp hx
    have h1 : x.1 ≤ M := by omega
    have h2 : x.2 ≤ M := by omega
    rw [coeff_fpoly]
    simp only [h2, ↓reduceIte]
    have hd1 := ih x.1 h1
    have hd2 := two_pow_dvd_cc h x.2
    have hle : gmin p e x₀ (r' + 1 + 1) m ≤ gmin p e x₀ (r' + 1) x.1 + Eprev p e x₀ x.2 := by
      have := gmin_succ_le (p := p) (e := e) (x₀ := x₀) (r' + 1) x.1 x.2 (by omega)
      rwa [hx'] at this
    refine (pow_dvd_pow _ hle).trans ?_
    rw [pow_add]
    exact mul_dvd_mul hd1 hd2

theorem two_pow_dvd_xPoly (h : Hyp p e x₀) (D L M : ℕ) (A : ℕ → ℤ[X])
    (hdeg : ∀ k ∈ Finset.Icc 1 D, (A k).natDegree ≤ L) :
    (2 : ℤ) ^ sigmaD p e x₀ D (M - L) ∣ (xPoly p e x₀ D M A).coeff M := by
  have hx : xPoly p e x₀ D M A = ∑ k ∈ Finset.Icc 1 D, ∑ j ∈ Finset.range k,
      C ((-e * nOrb p e x₀) ^ j) *
        (A k * (wpoly p e x₀ M * fpoly p e x₀ M ^ (k - 1 - j))) := by
    unfold xPoly sPoly
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [Finset.mul_sum, Finset.mul_sum]
    exact Finset.sum_congr rfl fun j _ => by ring
  rw [hx, finsetSum_coeff]
  refine Finset.dvd_sum fun k hk => ?_
  rw [finsetSum_coeff]
  refine Finset.dvd_sum fun j hj => ?_
  have hj' := Finset.mem_range.mp hj
  have hk' := Finset.mem_Icc.mp hk
  rw [coeff_C_mul]
  refine Dvd.dvd.mul_left ?_ _
  rw [coeff_mul]
  refine Finset.dvd_sum fun x hx => ?_
  have hx' := Finset.HasAntidiagonal.mem_antidiagonal.mp hx
  by_cases hi : L < x.1
  · rw [coeff_eq_zero_of_natDegree_lt (lt_of_le_of_lt (hdeg k hk) hi), zero_mul]
    exact dvd_zero _
  · refine Dvd.dvd.mul_left ?_ _
    have hr : k - 1 - j + 1 = k - j := by omega
    have hd := two_pow_dvd_coeff_wf h M (k - 1 - j) x.2 (by omega)
    rw [hr] at hd
    refine (pow_dvd_pow _ ?_).trans hd
    exact sigmaD_le_gmin h (by omega) (by omega) (by omega)

theorem two_pow_dvd_certificate (h : Hyp p e x₀) (D L M : ℕ) (A : ℕ → ℤ[X]) (hLM : L ≤ M)
    (hdeg : ∀ k ∈ Finset.Icc 1 D, (A k).natDegree ≤ L)
    (hwin : ∀ n, L < n → n ≤ M → (pf p e x₀ D M A).coeff n = 0) :
    (2 : ℤ) ^ (M + 1 + sigmaD p e x₀ D (M - L)) ∣
      -e * 2 ^ (L + 1) * (xPoly p e x₀ D M A).coeff L := by
  obtain ⟨u, hu⟩ := two_pow_dvd_xPoly h D L M A hdeg
  have hit := window_iter h D L M A hdeg hwin (M - L) (by omega)
  rw [show L + (M - L) = M by omega, hu] at hit
  set σ := sigmaD p e x₀ D (M - L)
  have hcop : IsCoprime ((2 : ℤ) ^ (M - L + σ)) ((p : ℤ) ^ (M - L)) := by
    refine IsCoprime.pow ?_
    exact Nat.isCoprime_iff_coprime.mpr (Nat.coprime_two_left.mpr h.odd_p)
  have h1 : (2 : ℤ) ^ (M - L + σ) ∣ (xPoly p e x₀ D M A).coeff L * (p : ℤ) ^ (M - L) := by
    refine ⟨u, ?_⟩
    rw [mul_comm, ← hit, pow_add]
    ring
  have h2 := hcop.dvd_of_dvd_mul_right h1
  have : M + 1 + σ = (L + 1) + (M - L + σ) := by omega
  rw [this, pow_add]
  obtain ⟨v, hv⟩ := h2
  exact ⟨-e * v, by rw [hv]; ring⟩

end Valuation

/-! The simple lower bound for `sigma_D` -/

section SigmaBound

variable {p : ℕ} {e x₀ : ℤ}

theorem sigmaD_lower (h : Hyp p e x₀) {D : ℕ} (hD : 1 ≤ D) (m : ℕ) :
    Eprev p e x₀ ⌈(m : ℚ) / D⌉₊ ≤ sigmaD p e x₀ D m := by
  have hne : {s : ℕ | ∃ r ∈ Finset.Icc 1 D, ∃ n : ℕ → ℕ,
      ∑ i ∈ Finset.range r, n i = m ∧
        s = E p e x₀ (n 0) + ∑ i ∈ Finset.Ico 1 r, Eprev p e x₀ (n i)}.Nonempty :=
    ⟨_, 1, Finset.mem_Icc.mpr ⟨le_rfl, hD⟩, fun _ => m, by simp, rfl⟩
  obtain ⟨r, hr, n, hsum, hs⟩ := Nat.sInf_mem hne
  have hr' := Finset.mem_Icc.mp hr
  change Eprev p e x₀ ⌈(m : ℚ) / D⌉₊ ≤ sInf _
  rw [hs]
  rcases Nat.eq_zero_or_pos m with hm | hm
  · subst hm
    simp [Eprev]
  have hDq : (0 : ℚ) < D := by exact_mod_cast hD
  set c := ⌈(m : ℚ) / D⌉₊ with hc
  have hcpos : 0 < c := Nat.ceil_pos.mpr (by positivity)
  have hlt : D * (c - 1) < m := by
    have h1 : ((c - 1 : ℕ) : ℚ) < (m : ℚ) / D := Nat.lt_ceil.mp (by omega)
    have h2 : ((c - 1 : ℕ) : ℚ) * D < m := (lt_div_iff₀ hDq).mp h1
    exact_mod_cast (by linarith : (D : ℚ) * ((c - 1 : ℕ) : ℚ) < m)
  have hex : ∃ i < r, c ≤ n i := by
    by_contra hcon
    push Not at hcon
    have : ∑ i ∈ Finset.range r, n i ≤ ∑ i ∈ Finset.range r, (c - 1) :=
      Finset.sum_le_sum fun i hi => by
        have := hcon i (Finset.mem_range.mp hi)
        omega
    simp only [Finset.sum_const, Finset.card_range, smul_eq_mul] at this
    have : r * (c - 1) ≤ D * (c - 1) := Nat.mul_le_mul_right _ hr'.2
    omega
  obtain ⟨i, hi, hci⟩ := hex
  have h1 : Eprev p e x₀ c ≤ Eprev p e x₀ (n i) := Eprev_monotone h hci
  rcases Nat.eq_zero_or_pos i with hi0 | hi0
  · subst hi0
    have := Eprev_le_E h (n 0)
    omega
  · have : Eprev p e x₀ (n i) ≤ ∑ j ∈ Finset.Ico 1 r, Eprev p e x₀ (n j) :=
      Finset.single_le_sum (f := fun j => Eprev p e x₀ (n j)) (fun _ _ => Nat.zero_le _)
        (Finset.mem_Ico.mpr ⟨hi0, hi⟩)
    omega

end SigmaBound

/-! A truncated weighted norm -/

section Norm

/-- `∑_(n≤L) |Q_n| r^n`, the truncated weighted `ℓ¹` norm. -/
noncomputable def nrm (r : ℚ) (L : ℕ) (Q : ℤ[X]) : ℚ :=
  ∑ n ∈ Finset.range (L + 1), |(Q.coeff n : ℚ)| * r ^ n

variable {r : ℚ} {L : ℕ}

theorem nrm_nonneg (hr : 0 ≤ r) (Q : ℤ[X]) : 0 ≤ nrm r L Q :=
  Finset.sum_nonneg fun n _ => by positivity

theorem nrm_zero : nrm r L 0 = 0 := by simp [nrm]

theorem nrm_add (hr : 0 ≤ r) (Q R : ℤ[X]) : nrm r L (Q + R) ≤ nrm r L Q + nrm r L R := by
  unfold nrm
  rw [← Finset.sum_add_distrib]
  refine Finset.sum_le_sum fun n _ => ?_
  rw [← add_mul]
  refine mul_le_mul_of_nonneg_right ?_ (by positivity)
  simpa using abs_add_le (Q.coeff n : ℚ) (R.coeff n : ℚ)

theorem nrm_sum {ι : Type} (hr : 0 ≤ r) (s : Finset ι) (Q : ι → ℤ[X]) :
    nrm r L (∑ i ∈ s, Q i) ≤ ∑ i ∈ s, nrm r L (Q i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp [nrm_zero]
  | insert a s ha ih =>
    rw [Finset.sum_insert ha, Finset.sum_insert ha]
    exact (nrm_add hr _ _).trans (by linarith)

theorem nrm_C_mul (c : ℤ) (Q : ℤ[X]) : nrm r L (C c * Q) = |(c : ℚ)| * nrm r L Q := by
  unfold nrm
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun n _ => ?_
  rw [coeff_C_mul]
  push_cast
  rw [abs_mul]
  ring

theorem nrm_one : nrm r L 1 = 1 := by
  unfold nrm
  rw [Finset.sum_eq_single 0]
  · simp
  · intro b _ hb
    simp [coeff_one, hb]
  · simp

theorem coeff_sumCXq (g : ℕ → ℚ) (M n : ℕ) :
    (∑ i ∈ Finset.range (M + 1), C (g i) * X ^ i).coeff n = if n ≤ M then g n else 0 := by
  rw [finsetSum_coeff]
  simp

theorem nrm_mul (hr : 0 ≤ r) (Q R : ℤ[X]) : nrm r L (Q * R) ≤ nrm r L Q * nrm r L R := by
  set aQ : ℚ[X] := ∑ i ∈ Finset.range (L + 1), C (|(Q.coeff i : ℚ)|) * X ^ i with haQ
  set aR : ℚ[X] := ∑ i ∈ Finset.range (L + 1), C (|(R.coeff i : ℚ)|) * X ^ i with haR
  have cQ : ∀ n, aQ.coeff n = if n ≤ L then |(Q.coeff n : ℚ)| else 0 := fun n =>
    coeff_sumCXq _ _ _
  have cR : ∀ n, aR.coeff n = if n ≤ L then |(R.coeff n : ℚ)| else 0 := fun n =>
    coeff_sumCXq _ _ _
  have eQ : aQ.eval r = nrm r L Q := by simp [haQ, nrm, eval_finsetSum]
  have eR : aR.eval r = nrm r L R := by simp [haR, nrm, eval_finsetSum]
  have nQ : ∀ n, 0 ≤ aQ.coeff n := fun n => by rw [cQ]; split_ifs <;> positivity
  have nR : ∀ n, 0 ≤ aR.coeff n := fun n => by rw [cR]; split_ifs <;> positivity
  have dQ : aQ.natDegree ≤ L := natDegree_le_iff_coeff_eq_zero.mpr fun n hn => by
    have : ¬ n ≤ L := by omega
    simp [cQ, this]
  have dR : aR.natDegree ≤ L := natDegree_le_iff_coeff_eq_zero.mpr fun n hn => by
    have : ¬ n ≤ L := by omega
    simp [cR, this]
  have hdom : ∀ n ≤ L, |((Q * R).coeff n : ℚ)| ≤ (aQ * aR).coeff n := by
    intro n hn
    rw [coeff_mul, coeff_mul]
    push_cast
    refine (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum fun x hx => ?_)
    have hx' := Finset.HasAntidiagonal.mem_antidiagonal.mp hx
    have h1 : x.1 ≤ L := by omega
    have h2 : x.2 ≤ L := by omega
    rw [abs_mul]
    simp [cQ, cR, h1, h2]
  have hnn : ∀ n, 0 ≤ (aQ * aR).coeff n := fun n => by
    rw [coeff_mul]
    exact Finset.sum_nonneg fun x _ => mul_nonneg (nQ _) (nR _)
  have hdeg : (aQ * aR).natDegree < 2 * L + 1 :=
    lt_of_le_of_lt natDegree_mul_le (by omega)
  calc nrm r L (Q * R)
      ≤ ∑ n ∈ Finset.range (L + 1), (aQ * aR).coeff n * r ^ n := by
        unfold nrm
        exact Finset.sum_le_sum fun n hn =>
          mul_le_mul_of_nonneg_right (hdom n (by simpa [Nat.lt_succ_iff] using hn)) (by positivity)
    _ ≤ ∑ n ∈ Finset.range (2 * L + 1), (aQ * aR).coeff n * r ^ n :=
        Finset.sum_le_sum_of_subset_of_nonneg (Finset.range_subset_range.mpr (by omega))
          fun n _ _ => mul_nonneg (hnn n) (by positivity)
    _ = (aQ * aR).eval r := (eval_eq_sum_range' hdeg r).symm
    _ = nrm r L Q * nrm r L R := by rw [eval_mul, eQ, eR]

theorem nrm_pow (hr : 0 ≤ r) (Q : ℤ[X]) (k : ℕ) : nrm r L (Q ^ k) ≤ nrm r L Q ^ k := by
  induction k with
  | zero => simp [nrm_one]
  | succ k ih =>
    rw [pow_succ, pow_succ]
    exact (nrm_mul hr _ _).trans (mul_le_mul_of_nonneg_right ih (nrm_nonneg hr _))

end Norm

/-! The positive-orbit bound at the real place, `e = 1` -/

section RealBound

variable {p : ℕ} {x₀ : ℤ}

theorem p_pos_q (h : Hyp p 1 x₀) : (0 : ℚ) < p := by
  have : (3 : ℚ) ≤ p := by exact_mod_cast h.three_le
  linarith

theorem WW_pos (h : Hyp p 1 x₀) (n : ℕ) : 0 < WW p 1 x₀ n := by
  obtain ⟨z, hz, hW⟩ := WW_spec h n
  have := Yv_pos h rfl (oddTime p 1 x₀ n)
  rw [hW]
  have hz0 : 0 < z := by omega
  positivity

theorem WW_le (h : Hyp p 1 x₀) (n : ℕ) :
    (WW p 1 x₀ n : ℚ) ≤ 2 / (p : ℚ) * WW p 1 x₀ (n + 1) := by
  have hp := p_pos_q h
  have h1 := WW_succ h n
  have h2 := cc_nonneg h (n + 1)
  have h3 : (p : ℚ) * WW p 1 x₀ n ≤ 2 * WW p 1 x₀ (n + 1) := by
    have : (p : ℤ) * WW p 1 x₀ n ≤ 2 * WW p 1 x₀ (n + 1) := by linarith
    exact_mod_cast this
  rw [div_mul_eq_mul_div, le_div_iff₀ hp]
  linarith

theorem WW_down (h : Hyp p 1 x₀) (L : ℕ) : ∀ j ≤ L,
    (WW p 1 x₀ (L - j) : ℚ) ≤ (2 / (p : ℚ)) ^ j * WW p 1 x₀ L := by
  have hp := p_pos_q h
  intro j
  induction j with
  | zero => intro _; simp
  | succ j ih =>
    intro hj
    have h1 := ih (by omega)
    have h2 := WW_le h (L - (j + 1))
    have e1 : L - (j + 1) + 1 = L - j := by omega
    rw [e1] at h2
    calc (WW p 1 x₀ (L - (j + 1)) : ℚ) ≤ 2 / (p : ℚ) * WW p 1 x₀ (L - j) := h2
      _ ≤ 2 / (p : ℚ) * ((2 / (p : ℚ)) ^ j * WW p 1 x₀ L) :=
          mul_le_mul_of_nonneg_left h1 (by positivity)
      _ = _ := by ring

theorem WW_alpha (h : Hyp p 1 x₀) (n : ℕ) :
    (2 : ℚ) ^ (n + 1) * WW p 1 x₀ n =
      (p : ℚ) ^ n * (nOrb p 1 x₀ + ∑ m ∈ Finset.range (n + 1),
        (cc p 1 x₀ m : ℚ) * (2 / (p : ℚ)) ^ m) := by
  have hp := p_pos_q h
  induction n with
  | zero =>
    have := WW_zero h
    have : (2 : ℚ) * WW p 1 x₀ 0 = nOrb p 1 x₀ + 1 * cc p 1 x₀ 0 := by exact_mod_cast this
    simp
    linarith
  | succ n ih =>
    have h1 := WW_succ h n
    have h1' : (2 : ℚ) * WW p 1 x₀ (n + 1) = p * WW p 1 x₀ n + cc p 1 x₀ (n + 1) := by
      exact_mod_cast (by linarith : 2 * WW p 1 x₀ (n + 1) = p * WW p 1 x₀ n + cc p 1 x₀ (n + 1))
    rw [Finset.sum_range_succ]
    have hr : (p : ℚ) ^ (n + 1) * (2 / (p : ℚ)) ^ (n + 1) = 2 ^ (n + 1) := by
      rw [← mul_pow]; field_simp
    calc (2 : ℚ) ^ (n + 1 + 1) * WW p 1 x₀ (n + 1)
        = 2 ^ (n + 1) * (2 * WW p 1 x₀ (n + 1)) := by ring
      _ = 2 ^ (n + 1) * (p * WW p 1 x₀ n + cc p 1 x₀ (n + 1)) := by rw [h1']
      _ = p * ((2 : ℚ) ^ (n + 1) * WW p 1 x₀ n) + 2 ^ (n + 1) * cc p 1 x₀ (n + 1) := by ring
      _ = _ := by
        rw [ih, ← hr]
        ring

end RealBound

/-! The size bound for `X_L` and the norm of `S` -/

section SizeBound

variable {p : ℕ} {x₀ : ℤ}

theorem nOrb_ge_two (h : Hyp p 1 x₀) : (2 : ℚ) ≤ nOrb p 1 x₀ := by
  have h3 : (3 : ℚ) ≤ p := by exact_mod_cast h.three_le
  have hx : (1 : ℚ) ≤ x₀ := by exact_mod_cast h.pos
  unfold nOrb
  push_cast
  nlinarith

theorem xL_bound (h : Hyp p 1 x₀) (D L M : ℕ) (A : ℕ → ℤ[X]) (hLM : L ≤ M) :
    |((xPoly p 1 x₀ D M A).coeff L : ℚ)| ≤
      WW p 1 x₀ L * nrm (2 / (p : ℚ)) L (sPoly p 1 x₀ D M A) := by
  have hp := p_pos_q h
  rw [xPoly, mul_comm, coeff_mul, Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk]
  push_cast
  refine (Finset.abs_sum_le_sum_abs _ _).trans ?_
  unfold nrm
  rw [Finset.mul_sum]
  refine Finset.sum_le_sum fun k hk => ?_
  have hk' : k ≤ L := by simpa [Nat.lt_succ_iff] using hk
  rw [abs_mul, coeff_wpoly]
  simp only [show L - k ≤ M by omega, ↓reduceIte]
  have hW : |(WW p 1 x₀ (L - k) : ℚ)| = WW p 1 x₀ (L - k) :=
    abs_of_pos (by exact_mod_cast WW_pos h (L - k))
  rw [hW]
  have := WW_down h L k hk'
  calc |((sPoly p 1 x₀ D M A).coeff k : ℚ)| * (WW p 1 x₀ (L - k) : ℚ)
      ≤ |((sPoly p 1 x₀ D M A).coeff k : ℚ)| * ((2 / (p : ℚ)) ^ k * WW p 1 x₀ L) :=
        mul_le_mul_of_nonneg_left this (abs_nonneg _)
    _ = _ := by ring

theorem nrm_fpoly (h : Hyp p 1 x₀) {L M : ℕ} (hLM : L ≤ M) :
    nrm (2 / (p : ℚ)) L (fpoly p 1 x₀ M) =
      ∑ n ∈ Finset.range (L + 1), (cc p 1 x₀ n : ℚ) * (2 / (p : ℚ)) ^ n := by
  unfold nrm
  refine Finset.sum_congr rfl fun n hn => ?_
  have hn' : n ≤ L := by simpa [Nat.lt_succ_iff] using hn
  rw [coeff_fpoly]
  simp only [show n ≤ M by omega, ↓reduceIte]
  rw [abs_of_nonneg (by exact_mod_cast cc_nonneg h n)]

theorem abs_coeff_le_sup (D : ℕ) (A : ℕ → ℤ[X]) {k : ℕ} (hk : k ∈ Finset.Icc 1 D) (n : ℕ) :
    |((A k).coeff n : ℚ)| ≤ (((Finset.Icc 1 D).sup fun k => height (A k) : ℕ) : ℚ) := by
  have h1 : ((A k).coeff n).natAbs ≤ (Finset.Icc 1 D).sup fun k => height (A k) := by
    by_cases h0 : (A k).coeff n = 0
    · simp [h0]
    · exact (Finset.le_sup (f := fun m => ((A k).coeff m).natAbs)
        (mem_support_iff.mpr h0)).trans (Finset.le_sup (f := fun k => height (A k)) hk)
  have h2 : |((A k).coeff n : ℚ)| = (((A k).coeff n).natAbs : ℚ) := by
    rw [← Int.cast_abs, Int.abs_eq_natAbs]
    simp
  rw [h2]
  exact_mod_cast h1

theorem nrm_sPoly (h : Hyp p 1 x₀) (D L M : ℕ) (A : ℕ → ℤ[X]) (hLM : L ≤ M) :
    nrm (2 / (p : ℚ)) L (sPoly p 1 x₀ D M A) ≤
      (((Finset.Icc 1 D).sup fun k => height (A k) : ℕ) : ℚ) *
        (∑ i ∈ Finset.range (L + 1), (2 / (p : ℚ)) ^ i) *
        ∑ k ∈ Finset.Icc 1 D, ∑ j ∈ Finset.range k,
          (nOrb p 1 x₀ : ℚ) ^ j * (∑ n ∈ Finset.range (L + 1),
            (cc p 1 x₀ n : ℚ) * (2 / (p : ℚ)) ^ n) ^ (k - 1 - j) := by
  have hp := p_pos_q h
  have hr : (0 : ℚ) ≤ 2 / (p : ℚ) := by positivity
  set Hq : ℚ := (((Finset.Icc 1 D).sup fun k => height (A k) : ℕ) : ℚ) with hHq
  set G : ℚ := ∑ i ∈ Finset.range (L + 1), (2 / (p : ℚ)) ^ i with hG
  set Fl : ℚ := ∑ n ∈ Finset.range (L + 1), (cc p 1 x₀ n : ℚ) * (2 / (p : ℚ)) ^ n with hFl
  have hN : (0 : ℚ) ≤ nOrb p 1 x₀ := by linarith [nOrb_ge_two h]
  unfold sPoly
  refine (nrm_sum hr _ _).trans ?_
  rw [Finset.mul_sum]
  refine Finset.sum_le_sum fun k hk => ?_
  have hA : nrm (2 / (p : ℚ)) L (A k) ≤ Hq * G := by
    unfold nrm
    rw [hG, Finset.mul_sum]
    exact Finset.sum_le_sum fun n _ =>
      mul_le_mul_of_nonneg_right (abs_coeff_le_sup D A hk n) (by positivity)
  have hT : nrm (2 / (p : ℚ)) L (∑ j ∈ Finset.range k,
      fpoly p 1 x₀ M ^ (k - 1 - j) * C ((-1 * nOrb p 1 x₀) ^ j)) ≤
      ∑ j ∈ Finset.range k, (nOrb p 1 x₀ : ℚ) ^ j * Fl ^ (k - 1 - j) := by
    refine (nrm_sum hr _ _).trans (Finset.sum_le_sum fun j _ => ?_)
    rw [mul_comm, nrm_C_mul]
    have h1 : |(((-1 * nOrb p 1 x₀) ^ j : ℤ) : ℚ)| = (nOrb p 1 x₀ : ℚ) ^ j := by
      push_cast
      rw [abs_pow, abs_mul, abs_neg, abs_one, one_mul, abs_of_nonneg hN]
    rw [h1]
    refine mul_le_mul_of_nonneg_left ?_ (by positivity)
    refine (nrm_pow hr _ _).trans ?_
    rw [nrm_fpoly h hLM]
  refine (nrm_mul hr _ _).trans ?_
  calc nrm (2 / (p : ℚ)) L (A k) * nrm (2 / (p : ℚ)) L (∑ j ∈ Finset.range k,
        fpoly p 1 x₀ M ^ (k - 1 - j) * C ((-1 * nOrb p 1 x₀) ^ j))
      ≤ (Hq * G) * ∑ j ∈ Finset.range k, (nOrb p 1 x₀ : ℚ) ^ j * Fl ^ (k - 1 - j) :=
        mul_le_mul hA hT (nrm_nonneg hr _) (by positivity)
    _ = _ := by
        rw [Finset.mul_sum]

end SizeBound

/-! Assembling the real-place bound -/

section Assembly

variable {p : ℕ} {x₀ : ℤ}

theorem geom_inner_le (N F : ℚ) (hN : 0 ≤ N) (hF : 0 ≤ F) (k : ℕ) (hk : 1 ≤ k) :
    ∑ j ∈ Finset.range k, N ^ j * F ^ (k - 1 - j) ≤ (N + F) ^ (k - 1) := by
  obtain ⟨n, rfl⟩ : ∃ n, k = n + 1 := ⟨k - 1, by omega⟩
  rw [add_pow]
  simp only [Nat.add_sub_cancel]
  refine Finset.sum_le_sum fun m hm => ?_
  have h1 : (1 : ℚ) ≤ (n.choose m : ℚ) :=
    Nat.one_le_cast.mpr (Nat.choose_pos (by simpa [Nat.lt_succ_iff] using hm))
  exact le_mul_of_one_le_right (by positivity) h1

theorem geom_outer_le (α : ℚ) (hα : 2 ≤ α) (D : ℕ) (hD : 1 ≤ D) :
    ∑ k ∈ Finset.Icc 1 D, α ^ (k - 1) ≤ 2 * α ^ (D - 1) := by
  induction D, hD using Nat.le_induction with
  | base => simp
  | succ D hD ih =>
    rw [Finset.sum_Icc_succ_top (by omega)]
    have h1 : 2 * α ^ (D - 1) ≤ α ^ D := by
      obtain ⟨n, rfl⟩ : ∃ n, D = n + 1 := ⟨D - 1, by omega⟩
      simp only [Nat.add_sub_cancel]
      rw [pow_succ]
      nlinarith [pow_nonneg (by linarith : (0 : ℚ) ≤ α) n]
    simp only [Nat.add_sub_cancel]
    linarith

theorem geom_lt (h : Hyp p 1 x₀) (L : ℕ) :
    ∑ i ∈ Finset.range (L + 1), (2 / (p : ℚ)) ^ i < p / (p - 2) := by
  have hp := p_pos_q h
  have h3 : (3 : ℚ) ≤ p := by exact_mod_cast h.three_le
  have hr0 : (0 : ℚ) < 2 / p := by positivity
  have hg := geom_sum_mul_neg (2 / (p : ℚ)) (L + 1)
  have hpos : (0 : ℚ) < (2 / (p : ℚ)) ^ (L + 1) := by positivity
  rw [lt_div_iff₀ (by linarith : (0 : ℚ) < p - 2)]
  have e1 : (∑ i ∈ Finset.range (L + 1), (2 / (p : ℚ)) ^ i) * ((p : ℚ) - 2) =
      p * ((∑ i ∈ Finset.range (L + 1), (2 / (p : ℚ)) ^ i) * (1 - 2 / (p : ℚ))) := by
    field_simp
  rw [e1, hg]
  nlinarith

theorem height_pos (D : ℕ) (A : ℕ → ℤ[X]) (hnz : ∃ k ∈ Finset.Icc 1 D, A k ≠ 0) :
    (1 : ℚ) ≤ (((Finset.Icc 1 D).sup fun k => height (A k) : ℕ) : ℚ) := by
  obtain ⟨k, hk, hne⟩ := hnz
  have h1 : (A k).leadingCoeff ≠ 0 := leadingCoeff_ne_zero.mpr hne
  have h2 : 1 ≤ ((A k).coeff (A k).natDegree).natAbs := Int.natAbs_pos.mpr h1
  have h3 : ((A k).coeff (A k).natDegree).natAbs ≤ (Finset.Icc 1 D).sup fun k => height (A k) :=
    (Finset.le_sup (f := fun m => ((A k).coeff m).natAbs)
      (mem_support_iff.mpr h1)).trans (Finset.le_sup (f := fun k => height (A k)) hk)
  exact_mod_cast h2.trans h3

theorem real_bound (h : Hyp p 1 x₀) (D L M : ℕ) (A : ℕ → ℤ[X]) (hD : 1 ≤ D) (hLM : L ≤ M)
    (hnz : ∃ k ∈ Finset.Icc 1 D, A k ≠ 0) :
    (2 : ℚ) ^ (L + 1) * |((xPoly p 1 x₀ D M A).coeff L : ℚ)| <
      2 * p / (p - 2) * (p : ℚ) ^ L *
        (((Finset.Icc 1 D).sup fun k => height (A k) : ℕ) : ℚ) *
        ((nOrb p 1 x₀ : ℚ) + ∑ n ∈ Finset.range (L + 1),
          (cc p 1 x₀ n : ℚ) * (2 / (p : ℚ)) ^ n) ^ D := by
  have hp := p_pos_q h
  have hr : (0 : ℚ) ≤ 2 / (p : ℚ) := by positivity
  set Hq : ℚ := (((Finset.Icc 1 D).sup fun k => height (A k) : ℕ) : ℚ) with hHq
  set G : ℚ := ∑ i ∈ Finset.range (L + 1), (2 / (p : ℚ)) ^ i with hG
  set Fl : ℚ := ∑ n ∈ Finset.range (L + 1), (cc p 1 x₀ n : ℚ) * (2 / (p : ℚ)) ^ n with hFl
  set N : ℚ := (nOrb p 1 x₀ : ℚ) with hNdef
  have hN2 : (2 : ℚ) ≤ N := nOrb_ge_two h
  have hFl0 : 0 ≤ Fl := Finset.sum_nonneg fun n _ => by
    have := cc_nonneg h n
    have : (0 : ℚ) ≤ cc p 1 x₀ n := by exact_mod_cast this
    positivity
  have hα : 2 ≤ N + Fl := by linarith
  have hH1 := height_pos D A hnz
  have hG0 : 0 ≤ G := Finset.sum_nonneg fun n _ => by positivity
  have hGlt := geom_lt h L
  have hX := xL_bound h D L M A hLM
  have hS := nrm_sPoly h D L M A hLM
  have hB : ∑ k ∈ Finset.Icc 1 D, ∑ j ∈ Finset.range k, N ^ j * Fl ^ (k - 1 - j) ≤
      2 * (N + Fl) ^ (D - 1) :=
    (Finset.sum_le_sum fun k hk =>
      geom_inner_le N Fl (by linarith) hFl0 k (Finset.mem_Icc.mp hk).1).trans
      (geom_outer_le _ hα D hD)
  have h5 := WW_alpha h L
  have hWpos : (0 : ℚ) < WW p 1 x₀ L := by exact_mod_cast WW_pos h L
  have hnrm0 := nrm_nonneg (L := L) hr (sPoly p 1 x₀ D M A)
  obtain ⟨D', rfl⟩ : ∃ D', D = D' + 1 := ⟨D - 1, by omega⟩
  simp only [Nat.add_sub_cancel] at hB hS
  have hα0 : 0 < N + Fl := by linarith
  have hHG : 0 ≤ Hq * G := by positivity
  calc (2 : ℚ) ^ (L + 1) * |((xPoly p 1 x₀ (D' + 1) M A).coeff L : ℚ)|
      ≤ 2 ^ (L + 1) * (WW p 1 x₀ L * (Hq * G * (2 * (N + Fl) ^ D'))) := by
        refine mul_le_mul_of_nonneg_left (hX.trans ?_) (by positivity)
        refine mul_le_mul_of_nonneg_left (hS.trans ?_) hWpos.le
        exact mul_le_mul_of_nonneg_left hB hHG
    _ = (2 ^ (L + 1) * WW p 1 x₀ L) * (Hq * G * (2 * (N + Fl) ^ D')) := by ring
    _ = 2 * (p : ℚ) ^ L * Hq * G * (N + Fl) ^ (D' + 1) := by
        rw [h5, pow_succ]
        ring
    _ < 2 * p / (p - 2) * (p : ℚ) ^ L * Hq * (N + Fl) ^ (D' + 1) := by
        have hpos : 0 < 2 * (p : ℚ) ^ L * Hq * (N + Fl) ^ (D' + 1) := by positivity
        calc 2 * (p : ℚ) ^ L * Hq * G * (N + Fl) ^ (D' + 1)
            = (2 * (p : ℚ) ^ L * Hq * (N + Fl) ^ (D' + 1)) * G := by ring
          _ < (2 * (p : ℚ) ^ L * Hq * (N + Fl) ^ (D' + 1)) * (p / (p - 2)) :=
              mul_lt_mul_of_pos_left hGlt hpos
          _ = _ := by ring

end Assembly

/-! The distinct-values bound on `alpha_L` -/

section Distinct

variable {p : ℕ} {x₀ : ℤ}

theorem Yv_ge_two (h : Hyp p 1 x₀) (t : ℕ) : 2 ≤ Yv p 1 x₀ t := by
  have h3 : (3 : ℤ) ≤ p := by exact_mod_cast h.three_le
  have := orbit_pos h t
  unfold Yv
  nlinarith

theorem Yv_prod (h : Hyp p 1 x₀) (t : ℕ) :
    (2 : ℚ) ^ t * Yv p 1 x₀ t =
      (p : ℚ) ^ (Nat.count (fun s => Odd (orbit p 1 x₀ s)) t) * nOrb p 1 x₀ *
        ∏ s ∈ Finset.range t,
          (if Even (orbit p 1 x₀ s) then (1 + 1 / (Yv p 1 x₀ s : ℚ)) else 1) := by
  induction t with
  | zero => simp [Yv_zero]
  | succ t ih =>
    rw [Finset.prod_range_succ, Nat.count_succ]
    have hY : (Yv p 1 x₀ t : ℚ) ≠ 0 := by
      have := Yv_ge_two h t
      have : (2 : ℚ) ≤ Yv p 1 x₀ t := by exact_mod_cast this
      linarith
    by_cases hev : Even (orbit p 1 x₀ t)
    · have h1 := Yv_even (p := p) (e := 1) (x₀ := x₀) hev
      have h1' : (2 : ℚ) * Yv p 1 x₀ (t + 1) = Yv p 1 x₀ t + 1 := by exact_mod_cast h1
      have hno : ¬ Odd (orbit p 1 x₀ t) := Int.not_odd_iff_even.mpr hev
      simp only [hev, hno, ↓reduceIte, add_zero]
      calc (2 : ℚ) ^ (t + 1) * Yv p 1 x₀ (t + 1)
          = 2 ^ t * (2 * Yv p 1 x₀ (t + 1)) := by ring
        _ = 2 ^ t * Yv p 1 x₀ t * (1 + 1 / (Yv p 1 x₀ t : ℚ)) := by
            rw [h1']; field_simp
        _ = _ := by rw [ih]; ring
    · have h1 := Yv_odd h (p := p) (x₀ := x₀) hev
      have h1' : (2 : ℚ) * Yv p 1 x₀ (t + 1) = p * Yv p 1 x₀ t := by exact_mod_cast h1
      have hodd : Odd (orbit p 1 x₀ t) := Int.not_even_iff_odd.mp hev
      simp only [hev, hodd, ↓reduceIte, mul_one]
      calc (2 : ℚ) ^ (t + 1) * Yv p 1 x₀ (t + 1)
          = 2 ^ t * (2 * Yv p 1 x₀ (t + 1)) := by ring
        _ = p * (2 ^ t * Yv p 1 x₀ t) := by rw [h1']; ring
        _ = _ := by rw [ih, pow_succ]; ring

theorem alpha_eq_prod (h : Hyp p 1 x₀) (L : ℕ) :
    (nOrb p 1 x₀ : ℚ) + ∑ n ∈ Finset.range (L + 1), (cc p 1 x₀ n : ℚ) * (2 / (p : ℚ)) ^ n =
      nOrb p 1 x₀ * ∏ s ∈ Finset.range (oddTime p 1 x₀ L),
        (if Even (orbit p 1 x₀ s) then (1 + 1 / (Yv p 1 x₀ s : ℚ)) else 1) := by
  have hp := p_pos_q h
  have h1 := Yv_prod h (oddTime p 1 x₀ L)
  have hc : Nat.count (fun s => Odd (orbit p 1 x₀ s)) (oddTime p 1 x₀ L) = L :=
    Nat.count_nth_of_infinite (odd_infinite h) L
  rw [hc] at h1
  have h2 := WW_alpha h L
  have h3 : (2 : ℚ) * WW p 1 x₀ L =
      2 ^ E p 1 x₀ L * Yv p 1 x₀ (oddTime p 1 x₀ L) := by exact_mod_cast two_WW h L
  have h4 : oddTime p 1 x₀ L = L + E p 1 x₀ L := oddTime_eq h L
  have h5 : (2 : ℚ) ^ (oddTime p 1 x₀ L) * Yv p 1 x₀ (oddTime p 1 x₀ L) =
      (p : ℚ) ^ L * (nOrb p 1 x₀ + ∑ n ∈ Finset.range (L + 1),
        (cc p 1 x₀ n : ℚ) * (2 / (p : ℚ)) ^ n) := by
    rw [← h2, h4, pow_add, pow_succ]
    rw [h4] at h3
    linear_combination (-(2 : ℚ) ^ L) * h3
  rw [h5] at h1
  have hpL : (p : ℚ) ^ L ≠ 0 := by positivity
  apply mul_left_cancel₀ hpL
  rw [h1]
  ring

theorem prod_one_add_inv_le (S : Finset ℤ) (hS : ∀ y ∈ S, 2 ≤ y) :
    ∏ y ∈ S, (1 + 1 / (y : ℚ)) ≤ ((S.card : ℚ) + 2) / 2 := by
  induction S using Finset.induction_on_max with
  | empty => simp
  | insert a s hlt ih =>
    have has : a ∉ s := fun ha => lt_irrefl a (hlt a ha)
    have ha2 : 2 ≤ a := hS a (Finset.mem_insert_self a s)
    have ih' := ih fun y hy => hS y (Finset.mem_insert_of_mem hy)
    rw [Finset.prod_insert has, Finset.card_insert_of_notMem has]
    have hsub : s ⊆ Finset.Icc 2 (a - 1) := fun y hy => by
      have := hS y (Finset.mem_insert_of_mem hy)
      have := hlt y hy
      simp only [Finset.mem_Icc]
      omega
    have hcard : (s.card : ℤ) ≤ a - 2 := by
      have := Finset.card_le_card hsub
      rw [Int.card_Icc] at this
      omega
    have hcard' : (s.card : ℚ) ≤ (a : ℚ) - 2 := by exact_mod_cast hcard
    have ha0 : (0 : ℚ) < a := by exact_mod_cast (by omega : (0 : ℤ) < a)
    push_cast
    calc (1 + 1 / (a : ℚ)) * ∏ y ∈ s, (1 + 1 / (y : ℚ))
        ≤ (1 + 1 / (a : ℚ)) * (((s.card : ℚ) + 2) / 2) :=
          mul_le_mul_of_nonneg_left ih' (by positivity)
      _ ≤ ((s.card : ℚ) + 1 + 2) / 2 := by
          rw [show (1 + 1 / (a : ℚ)) * (((s.card : ℚ) + 2) / 2) =
            ((a + 1) * ((s.card : ℚ) + 2)) / (2 * a) by field_simp]
          rw [div_le_div_iff₀ (by positivity) (by norm_num)]
          nlinarith

theorem alpha_le_of_injOn (h : Hyp p 1 x₀) (L : ℕ)
    (hinj : Set.InjOn (orbit p 1 x₀) (Set.Iio (L + E p 1 x₀ L))) :
    (nOrb p 1 x₀ : ℚ) + ∑ n ∈ Finset.range (L + 1), (cc p 1 x₀ n : ℚ) * (2 / (p : ℚ)) ^ n ≤
      nOrb p 1 x₀ * (L + E p 1 x₀ L + 1) := by
  have hN2 := nOrb_ge_two h
  rw [alpha_eq_prod h L]
  have ht : oddTime p 1 x₀ L = L + E p 1 x₀ L := oddTime_eq h L
  set t := oddTime p 1 x₀ L with htdef
  rw [Finset.prod_ite, Finset.prod_const_one, mul_one]
  set T := (Finset.range t).filter fun s => Even (orbit p 1 x₀ s) with hT
  have hYinj : Set.InjOn (Yv p 1 x₀) (T : Set ℕ) := by
    intro a ha b hb hab
    have ha' : a < t := by
      have := (Finset.mem_filter.mp ha).1
      simpa using this
    have hb' : b < t := by
      have := (Finset.mem_filter.mp hb).1
      simpa using this
    have h3 : (p : ℤ) - 2 ≠ 0 := by
      have : (3 : ℤ) ≤ p := by exact_mod_cast h.three_le
      omega
    apply hinj (by simp only [Set.mem_Iio]; omega) (by simp only [Set.mem_Iio]; omega)
    unfold Yv at hab
    exact mul_left_cancel₀ h3 (by linarith)
  have hprod : ∏ s ∈ T, (1 + 1 / (Yv p 1 x₀ s : ℚ)) =
      ∏ y ∈ T.image (Yv p 1 x₀), (1 + 1 / (y : ℚ)) :=
    (Finset.prod_image (f := fun y : ℤ => 1 + 1 / (y : ℚ)) hYinj).symm
  rw [hprod]
  have hb := prod_one_add_inv_le (T.image (Yv p 1 x₀)) (by
    intro y hy
    obtain ⟨s, _, rfl⟩ := Finset.mem_image.mp hy
    exact Yv_ge_two h s)
  have hcard : ((T.image (Yv p 1 x₀)).card : ℚ) ≤ t := by
    have h1 := Finset.card_image_le (s := T) (f := Yv p 1 x₀)
    have h2 : T.card ≤ t := by
      have := Finset.card_filter_le (Finset.range t) fun s => Even (orbit p 1 x₀ s)
      simpa using this
    exact_mod_cast h1.trans h2
  have hN0 : (0 : ℚ) ≤ nOrb p 1 x₀ := by linarith
  have ht' : (t : ℚ) = (L : ℚ) + (E p 1 x₀ L : ℚ) := by exact_mod_cast ht
  calc (nOrb p 1 x₀ : ℚ) * ∏ y ∈ T.image (Yv p 1 x₀), (1 + 1 / (y : ℚ))
      ≤ nOrb p 1 x₀ * ((t + 2) / 2) :=
        mul_le_mul_of_nonneg_left (hb.trans (by linarith)) hN0
    _ ≤ nOrb p 1 x₀ * (L + E p 1 x₀ L + 1) := by
        refine mul_le_mul_of_nonneg_left ?_ hN0
        rw [ht']
        have : (0 : ℚ) ≤ L := Nat.cast_nonneg L
        have : (0 : ℚ) ≤ E p 1 x₀ L := Nat.cast_nonneg _
        linarith

end Distinct

/-! The claim -/

theorem claim : statement := by
  intro p e x₀ M D L A hp3 hpo he hx hD hLM hdeg hwin
  have h : Hyp p e x₀ := ⟨hp3, hpo, he, hx⟩
  refine ⟨⟨-e * 2 ^ (L + 1) * (xPoly p e x₀ D M A).coeff L, ?_, ?_,
    two_pow_dvd_certificate h D L M A hLM.le hdeg hwin, ?_⟩,
    fun m => sigmaD_lower h hD m⟩
  · rw [certificate_identity h D L M A hLM.le hdeg]
    push_cast
    ring
  · push_cast
    ring
  · intro he1 hnz
    subst he1
    have habs : |(((-1 * 2 ^ (L + 1) * (xPoly p 1 x₀ D M A).coeff L : ℤ)) : ℚ)| =
        2 ^ (L + 1) * |((xPoly p 1 x₀ D M A).coeff L : ℚ)| := by
      push_cast
      rw [abs_mul, abs_mul, abs_neg, abs_one, abs_pow, abs_two, one_mul]
    refine ⟨?_, fun hinj => ?_⟩
    · rw [habs]
      exact real_bound h D L M A hD hLM.le hnz
    · have hp := p_pos_q h
      have hp2 : (0 : ℚ) < p - 2 := by
        have : (3 : ℚ) ≤ p := by exact_mod_cast h.three_le
        linarith
      have hH0 : (0 : ℚ) ≤ (((Finset.Icc 1 D).sup fun k => height (A k) : ℕ) : ℚ) :=
        Nat.cast_nonneg _
      have hFl0 : 0 ≤ ∑ n ∈ Finset.range (L + 1),
          (cc p 1 x₀ n : ℚ) * (2 / (p : ℚ)) ^ n := Finset.sum_nonneg fun n _ => by
        have : (0 : ℚ) ≤ cc p 1 x₀ n := by exact_mod_cast cc_nonneg h n
        positivity
      have hα0 : 0 ≤ (nOrb p 1 x₀ : ℚ) + ∑ n ∈ Finset.range (L + 1),
          (cc p 1 x₀ n : ℚ) * (2 / (p : ℚ)) ^ n := by
        linarith [nOrb_ge_two h]
      have hle := alpha_le_of_injOn h L hinj
      exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hα0 hle D) (by positivity)

end Collatz.L3480
