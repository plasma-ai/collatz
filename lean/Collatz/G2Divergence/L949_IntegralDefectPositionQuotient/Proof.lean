/-
Collatz/G2Divergence/L949_IntegralDefectPositionQuotient/Proof.lean -- proof of
claim L949.

Wiki claim: wiki/theory/g2_divergence/L949_integral_defect_position_quotient (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Integral formal division: `fdivTrunc_spec` (`G trunc_h(P/G) = P` modulo
  `X^(h+1)` when `G(0)=1`), `fdivTrunc_unique`, and `X_pow_dvd_of_dvd_mul`
  (`G` is a unit modulo `X^n`). Kernel membership is the congruence
  `Q Fh = P` modulo `X^(3r+1)` with `deg P <= 2r` (`mem_kernelSet_iff`).
* The entire cross polynomial: `cross_forward` derives
  `QJ - PG = X^N B_z` (2) with one integer `b`, the top coefficient of a
  polynomial of degree at most `3r+1` divisible by `X^(3r+1)`;
  `cross_backward` divides (2) formally by `G` and recovers membership.
* Remainders modulo `G` over `Q[X]`: the unit leading coefficient keeps
  remainders and divisibility integral (`remG_toQ`, `toQ_dvd_iff`);
  `remG_eq_of` is uniqueness of the remainder; `invModG_spec` and `U_spec`
  give `J U_h = X^N` modulo `G`.
* Denominators: `lcd_spec` (the least common denominator exists), and
  `lcd_step`/`lcd_shift`/`dOf_indep`: multiplication by `X` and by its
  integral inverse `-(G-1)/X` modulo `G` preserve integrality, so `d`
  does not depend on `h`.
* Parameters: `z -> rem_G(u_h B_z)` is additive (`RzHom`, `Rz_sum`) with
  integral values (`Rz_int`); `dot_cRow` identifies it with the integer
  matrix `C`, `mem_Lset_iff` reads `L_h` as `Cz = 0 mod d`, and
  `Wz_spec` gives `d W_z = rem_G(u_h B_z)` on `L_h`.
* The section: `Qz_sub_Az`, `natDegree_Qz_le`, `cross_Qz`
  (`Q_z J = X^N B_z` modulo `G`), `Qz_cross_int` (the integral quotient
  `P`), `Qz_mem`, `character_Qz` (evaluation of (2) at 1), and the free
  shifts `shift_mem`.
* Decomposition: `decompose` (every member is `Q_z + X^(h+1) G S`: the
  remainder of `Q` is `W_z`, so `G` divides `Q - Q_z`, and `G(0)=1` puts
  `X^(h+1)` on the quotient) and `decompose_unique` (the initial jet fixes
  `k`, coprimality of `G` and `X` fixes `b`).
* Full rank: `smul_mem_Lset` (`d Z^(h+2)` lies in `L_h`) and
  `fullRank_holds`.
* The basis algorithm: transvection eliminations (`kill_step`,
  `clear_all`) give `exists_unimod` (`wV = (gcd w, 0, ..., 0)`);
  `dvd_mul_iff_div_gcd` and `update_invariant` prove that one update
  intersects exactly one congruence with nonzero determinant; `run_spec`
  and `basisRun_holds` give existence of a run and the exact basis.
* Transport: `fdivTrunc_jet` (`trunc_h(X^h/G) = X^h`), the membership and
  `Q_h(1) = Q*(1)` from (1) and `delta epsilon = delta0`, and the height
  bound from `abs_coeff_fdivTrunc_le` and `abs_coeff_mul_le`
  (`transport_holds`).
* `claim` composes these parts.
-/
import Collatz.G2Divergence.L949_IntegralDefectPositionQuotient.Statement

namespace Collatz.L949

open Polynomial

/-! Truncation and integral formal division -/

theorem coeff_truncThrough (h : ℕ) (f : PowerSeries ℤ) (m : ℕ) :
    (truncThrough h f).coeff m = if m ≤ h then PowerSeries.coeff m f else 0 := by
  simp [truncThrough, PowerSeries.coeff_trunc]

theorem natDegree_truncThrough_le (h : ℕ) (f : PowerSeries ℤ) :
    (truncThrough h f).natDegree ≤ h :=
  natDegree_le_iff_coeff_eq_zero.mpr fun m hm => by
    rw [coeff_truncThrough]; simp only [show ¬ m ≤ h by omega, ↓reduceIte]

theorem X_pow_dvd_sub_truncThrough (h : ℕ) (p : ℤ[X]) :
    X ^ (h + 1) ∣ p - truncThrough h (p : PowerSeries ℤ) := by
  rw [X_pow_dvd_iff]
  intro m hm
  rw [coeff_sub, coeff_truncThrough, coeff_coe]; simp only [show m ≤ h by omega, ↓reduceIte, sub_self]

theorem natDegree_fdivTrunc_le (h : ℕ) (P G : ℤ[X]) : (fdivTrunc h P G).natDegree ≤ h :=
  natDegree_truncThrough_le h _

theorem invOfUnit_mul {G : ℤ[X]} (hG0 : G.coeff 0 = 1) :
    (G : PowerSeries ℤ) * PowerSeries.invOfUnit (G : PowerSeries ℤ) 1 = 1 :=
  PowerSeries.mul_invOfUnit _ _ (by simp [hG0])

theorem fdivTrunc_spec {G : ℤ[X]} (hG0 : G.coeff 0 = 1) (h : ℕ) (P : ℤ[X]) :
    X ^ (h + 1) ∣ G * fdivTrunc h P G - P := by
  rw [X_pow_dvd_iff]
  intro m hm
  have hP : PowerSeries.coeff m (P : PowerSeries ℤ) =
      PowerSeries.coeff m ((G : PowerSeries ℤ) *
        ((P : PowerSeries ℤ) * PowerSeries.invOfUnit (G : PowerSeries ℤ) 1)) := by
    rw [← mul_assoc, mul_comm (G : PowerSeries ℤ), mul_assoc, invOfUnit_mul hG0, mul_one]
  rw [coeff_sub, coeff_mul, ← coeff_coe P, hP, PowerSeries.coeff_mul, sub_eq_zero]
  refine Finset.sum_congr rfl fun x hx => ?_
  rw [Finset.HasAntidiagonal.mem_antidiagonal] at hx
  rw [coeff_coe, fdivTrunc, coeff_truncThrough]; simp only [show x.2 ≤ h by omega, ↓reduceIte]

/-! Divisibility by powers of `X` -/

theorem isCoprime_X_pow {G : ℤ[X]} (hG0 : G.coeff 0 = 1) (n : ℕ) :
    IsCoprime ((X : ℤ[X]) ^ n) G := by
  obtain ⟨G1, hG1⟩ : X ∣ G - 1 := by
    rw [X_dvd_iff]; simp [hG0]
  refine IsCoprime.pow_left ⟨-G1, 1, ?_⟩
  linear_combination hG1

theorem X_pow_dvd_of_dvd_mul {G : ℤ[X]} (hG0 : G.coeff 0 = 1) {n : ℕ} {p : ℤ[X]}
    (h : X ^ n ∣ G * p) : X ^ n ∣ p :=
  (isCoprime_X_pow hG0 n).dvd_of_dvd_mul_left h

theorem eq_C_mul_X_pow_of_dvd {D : ℤ[X]} {n : ℕ} (hd : D.natDegree ≤ n) (h : X ^ n ∣ D) :
    D = C (D.coeff n) * X ^ n := by
  ext i
  rw [coeff_C_mul_X_pow]
  rcases lt_trichotomy i n with hi | rfl | hi
  · simp only [show ¬ i = n by omega, ↓reduceIte]
    exact (X_pow_dvd_iff.mp h) i hi
  · simp
  · simp only [show ¬ i = n by omega, ↓reduceIte]
    exact coeff_eq_zero_of_natDegree_lt (by omega)

/-! Kernel membership as a congruence -/

theorem mem_kernelSet_iff (r h : ℕ) (δ : ℤ) (F0 Q : ℤ[X]) :
    Q ∈ kernelSet r h δ F0 ↔ Q.natDegree ≤ 2 * r ∧ ∃ P : ℤ[X], P.natDegree ≤ 2 * r ∧
      X ^ (3 * r + 1) ∣ Q * (F0 + C δ * X ^ (3 * r - h)) - P := by
  constructor
  · rintro ⟨hQ, hc⟩
    refine ⟨hQ, truncThrough (2 * r) ((Q * (F0 + C δ * X ^ (3 * r - h)) : ℤ[X]) : PowerSeries ℤ),
      natDegree_truncThrough_le _ _, ?_⟩
    rw [X_pow_dvd_iff]
    intro m hm
    rw [coeff_sub, coeff_truncThrough, coeff_coe]
    split_ifs with h1
    · ring
    · rw [hc m (by omega) (by omega), sub_zero]
  · rintro ⟨hQ, P, hP, hd⟩
    refine ⟨hQ, fun j hj1 hj2 => ?_⟩
    have := (X_pow_dvd_iff.mp hd) j (by omega)
    rw [coeff_sub, coeff_eq_zero_of_natDegree_lt (by omega : P.natDegree < j), sub_zero] at this
    exact this

theorem add_mem_kernelSet {r h : ℕ} {δ : ℤ} {F0 Q Q' : ℤ[X]} (hQ : Q ∈ kernelSet r h δ F0)
    (hQ' : Q' ∈ kernelSet r h δ F0) : Q + Q' ∈ kernelSet r h δ F0 :=
  ⟨(natDegree_add_le _ _).trans (max_le hQ.1 hQ'.1), fun j h1 h2 => by
    rw [add_mul, coeff_add, hQ.2 j h1 h2, hQ'.2 j h1 h2, add_zero]⟩

/-! The entire cross polynomial -/

theorem cross_forward {r h : ℕ} {δ : ℤ} {F0 G J Q : ℤ[X]} (hh : h + 1 ≤ r)
    (hG : G.natDegree = r + 1) (hJ : J.natDegree ≤ r + 1)
    (hGF : X ^ (3 * r + 1) ∣ G * F0 - J) (hQ : Q ∈ kernelSet r h δ F0) :
    ∃ P : ℤ[X], ∃ b : ℤ, P.natDegree ≤ 2 * r ∧
      Q * J - P * G = X ^ (3 * r - h) * (-C δ * truncThrough h
        ((G * truncThrough h (Q : PowerSeries ℤ) : ℤ[X]) : PowerSeries ℤ) + C b * X ^ (h + 1)) := by
  obtain ⟨hQd, P, hP, hd⟩ := (mem_kernelSet_iff r h δ F0 Q).mp hQ
  have hNh : 3 * r + 1 = (3 * r - h) + (h + 1) := by omega
  set N := 3 * r - h
  set A := truncThrough h (Q : PowerSeries ℤ)
  set T := truncThrough h ((G * A : ℤ[X]) : PowerSeries ℤ)
  have hA : X ^ (h + 1) ∣ Q - A := X_pow_dvd_sub_truncThrough h Q
  have hT : X ^ (h + 1) ∣ G * A - T := X_pow_dvd_sub_truncThrough h (G * A)
  have hXN : ∀ p : ℤ[X], X ^ (h + 1) ∣ p → X ^ (3 * r + 1) ∣ X ^ N * p := fun p hp => by
    rw [hNh, pow_add]; exact mul_dvd_mul_left _ hp
  have hDe : Q * J - P * G + C δ * X ^ N * T = G * (Q * (F0 + C δ * X ^ N) - P) -
      Q * (G * F0 - J) - C δ * G * (X ^ N * (Q - A)) - C δ * (X ^ N * (G * A - T)) := by ring
  have hDd : X ^ (3 * r + 1) ∣ Q * J - P * G + C δ * X ^ N * T := by
    rw [hDe]
    exact dvd_sub (dvd_sub (dvd_sub (dvd_mul_of_dvd_right hd _) (dvd_mul_of_dvd_right hGF _))
      (dvd_mul_of_dvd_right (hXN _ hA) _)) (dvd_mul_of_dvd_right (hXN _ hT) _)
  have hDdeg : (Q * J - P * G + C δ * X ^ N * T).natDegree ≤ 3 * r + 1 := by
    have h1 : (Q * J).natDegree ≤ 3 * r + 1 := natDegree_mul_le.trans (by omega)
    have h2 : (P * G).natDegree ≤ 3 * r + 1 := natDegree_mul_le.trans (by omega)
    have h3 : (C δ * X ^ N * T).natDegree ≤ 3 * r + 1 := by
      refine natDegree_mul_le.trans ?_
      have : T.natDegree ≤ h := natDegree_truncThrough_le h _
      have h4 : (C δ * X ^ N : ℤ[X]).natDegree ≤ N := natDegree_C_mul_X_pow_le δ N
      omega
    exact (natDegree_add_le _ _).trans (max_le ((natDegree_sub_le _ _).trans (max_le h1 h2)) h3)
  have hD := eq_C_mul_X_pow_of_dvd hDdeg hDd
  rw [hNh, pow_add] at hD
  exact ⟨P, _, hP, by linear_combination hD⟩

theorem cross_backward {r h : ℕ} {δ b : ℤ} {F0 G J Q P A T : ℤ[X]} (hh : h + 1 ≤ r)
    (hG0 : G.coeff 0 = 1) (hGF : X ^ (3 * r + 1) ∣ G * F0 - J)
    (hQd : Q.natDegree ≤ 2 * r) (hP : P.natDegree ≤ 2 * r)
    (hA : X ^ (h + 1) ∣ Q - A) (hT : X ^ (h + 1) ∣ G * A - T)
    (hx : Q * J - P * G = X ^ (3 * r - h) * (-C δ * T + C b * X ^ (h + 1))) :
    Q ∈ kernelSet r h δ F0 := by
  rw [mem_kernelSet_iff]
  refine ⟨hQd, P, hP, X_pow_dvd_of_dvd_mul hG0 ?_⟩
  have hNh : 3 * r + 1 = (3 * r - h) + (h + 1) := by omega
  set N := 3 * r - h
  have hXN : ∀ p : ℤ[X], X ^ (h + 1) ∣ p → X ^ (3 * r + 1) ∣ X ^ N * p := fun p hp => by
    rw [hNh, pow_add]; exact mul_dvd_mul_left _ hp
  have he : G * (Q * (F0 + C δ * X ^ N) - P) = Q * (G * F0 - J) +
      C δ * (X ^ N * (G * (Q - A) + (G * A - T))) + C b * X ^ (3 * r + 1) := by
    rw [hNh, pow_add]; linear_combination hx
  rw [he]
  refine dvd_add (dvd_add (dvd_mul_of_dvd_right hGF _) (dvd_mul_of_dvd_right (hXN _ ?_) _))
    (dvd_mul_left _ _)
  exact dvd_add (dvd_mul_of_dvd_right hA _) hT

/-! Remainders modulo `G` over `ℚ` -/

theorem toQ_injective : Function.Injective toQ :=
  map_injective _ (Int.castRingHom ℚ).injective_int

theorem monic_C_lead_mul {G : ℤ[X]} (hl : G.leadingCoeff = 1 ∨ G.leadingCoeff = -1) :
    (C G.leadingCoeff * G).Monic := by
  rcases hl with h | h <;> simp [Monic, h]

theorem isUnit_C_lead {G : ℤ[X]} (hl : G.leadingCoeff = 1 ∨ G.leadingCoeff = -1) :
    IsUnit (C G.leadingCoeff) := by
  rcases hl with h | h <;> simp [h]

theorem toQ_dvd_iff {G : ℤ[X]} (hl : G.leadingCoeff = 1 ∨ G.leadingCoeff = -1) (p : ℤ[X]) :
    toQ G ∣ toQ p ↔ G ∣ p := by
  rw [← (isUnit_C_lead hl).mul_left_dvd,
    ← map_dvd_map _ (Int.castRingHom ℚ).injective_int (monic_C_lead_mul hl)]
  have hu : IsUnit (toQ (C G.leadingCoeff)) := (isUnit_C_lead hl).map (mapRingHom _)
  rw [Polynomial.map_mul, hu.mul_left_dvd]

theorem natDegree_toQ (G : ℤ[X]) : (toQ G).natDegree = G.natDegree :=
  natDegree_map_eq_of_injective (Int.castRingHom ℚ).injective_int G

theorem toQ_ne_zero {G : ℤ[X]} {r : ℕ} (hG : G.natDegree = r + 1) : toQ G ≠ 0 := by
  intro h0
  have := natDegree_toQ G
  rw [h0, natDegree_zero] at this
  omega

theorem toQ_mul (a b : ℤ[X]) : toQ (a * b) = toQ a * toQ b := Polynomial.map_mul _
theorem toQ_add (a b : ℤ[X]) : toQ (a + b) = toQ a + toQ b := Polynomial.map_add _
theorem toQ_sub (a b : ℤ[X]) : toQ (a - b) = toQ a - toQ b := Polynomial.map_sub _
theorem toQ_neg (a : ℤ[X]) : toQ (-a) = -toQ a := Polynomial.map_neg _
theorem toQ_pow (a : ℤ[X]) (n : ℕ) : toQ (a ^ n) = toQ a ^ n := Polynomial.map_pow _ _
theorem toQ_X : toQ X = X := Polynomial.map_X _
theorem toQ_C (c : ℤ) : toQ (C c) = C (c : ℚ) := by simp

theorem remG_toQ {G : ℤ[X]} (hl : G.leadingCoeff = 1 ∨ G.leadingCoeff = -1) (p : ℤ[X]) :
    remG G (toQ p) = toQ (p %ₘ (C G.leadingCoeff * G)) := by
  unfold toQ
  rw [map_modByMonic _ (monic_C_lead_mul hl), remG, mod_def]
  congr 1
  rw [leadingCoeff_map_of_injective (Int.castRingHom ℚ).injective_int]
  rcases hl with h | h <;> simp [h, mul_comm]

theorem remG_eq_of {G : ℤ[X]} (hG : toQ G ≠ 0) {a b : ℚ[X]} (hd : toQ G ∣ a - b)
    (hb : b.degree < (toQ G).degree) : remG G a = b := by
  have h1 : toQ G ∣ remG G a - b := by
    rw [remG, EuclideanDomain.mod_eq_sub_mul_div]
    have : a - toQ G * (a / toQ G) - b = (a - b) - toQ G * (a / toQ G) := by ring
    rw [this]; exact dvd_sub hd (dvd_mul_right _ _)
  have h2 : (remG G a - b).degree < (toQ G).degree :=
    (degree_sub_le _ _).trans_lt (max_lt (degree_mod_lt _ hG) hb)
  exact sub_eq_zero.mp (eq_zero_of_dvd_of_degree_lt h1 h2)

theorem dvd_sub_remG (G : ℤ[X]) (a : ℚ[X]) : toQ G ∣ a - remG G a := by
  rw [remG, EuclideanDomain.mod_eq_sub_mul_div]
  exact ⟨a / toQ G, by ring⟩

theorem degree_remG_lt {G : ℤ[X]} (hG : toQ G ≠ 0) (a : ℚ[X]) :
    (remG G a).degree < (toQ G).degree :=
  degree_mod_lt _ hG

theorem invModG_spec {G J : ℤ[X]} (hc : IsCoprime (toQ G) (toQ J)) :
    toQ G ∣ toQ J * invModG G J - 1 := by
  have hb := EuclideanDomain.gcd_eq_gcd_ab (toQ J) (toQ G)
  set g := EuclideanDomain.gcd (toQ J) (toQ G)
  have hg : IsUnit g := by
    obtain ⟨a, b, hab⟩ := hc
    refine isUnit_of_dvd_one ?_
    rw [← hab]
    exact dvd_add (dvd_mul_of_dvd_right (EuclideanDomain.gcd_dvd_right _ _) _)
      (dvd_mul_of_dvd_right (EuclideanDomain.gcd_dvd_left _ _) _)
  obtain ⟨c, hcu, hcg⟩ := Polynomial.isUnit_iff.mp hg
  have hc0 : g.coeff 0 = c := by rw [← hcg, coeff_C_zero]
  have hcc : C c⁻¹ * C c = 1 := by rw [← C_mul, inv_mul_cancel₀ hcu.ne_zero, C_1]
  rw [invModG, hc0]
  exact ⟨-(C c⁻¹ * EuclideanDomain.gcdB (toQ J) (toQ G)), by
    linear_combination (-C c⁻¹) * hb + (-C c⁻¹) * hcg + hcc⟩

/-- `rem_G(X^N J^(-1))` for a general exponent. -/
theorem U_spec {G J : ℤ[X]} (hc : IsCoprime (toQ G) (toQ J)) (N : ℕ) :
    toQ G ∣ toQ J * remG G (X ^ N * invModG G J) - X ^ N := by
  have h1 := dvd_sub_remG G (X ^ N * invModG G J)
  have h2 := invModG_spec hc
  have : toQ J * remG G (X ^ N * invModG G J) - X ^ N =
      X ^ N * (toQ J * invModG G J - 1) - toQ J * (X ^ N * invModG G J - remG G (X ^ N * invModG G J)) := by
    ring
  rw [this]
  exact dvd_sub (dvd_mul_of_dvd_right h2 _) (dvd_mul_of_dvd_right h1 _)

/-! Least common denominators -/

theorem intScale_iff (m : ℕ) (p : ℚ[X]) :
    (∀ i, ∃ k : ℤ, (m : ℚ) * p.coeff i = k) ↔ ∃ q : ℤ[X], toQ q = C (m : ℚ) * p := by
  constructor
  · intro h
    have : C (m : ℚ) * p ∈ lifts (Int.castRingHom ℚ) := by
      rw [lifts_iff_coeff_lifts]
      intro n
      obtain ⟨k, hk⟩ := h n
      exact ⟨k, by rw [coeff_C_mul, hk]; rfl⟩
    exact (mem_lifts _).mp this
  · rintro ⟨q, hq⟩ i
    refine ⟨q.coeff i, ?_⟩
    rw [← coeff_C_mul, ← hq, coeff_map]
    rfl

theorem lcd_spec (p : ℚ[X]) :
    0 < lcd p ∧ ∀ i, ∃ k : ℤ, (lcd p : ℚ) * p.coeff i = k := by
  refine Nat.sInf_mem (s := {m : ℕ | 0 < m ∧ ∀ i, ∃ k : ℤ, (m : ℚ) * p.coeff i = k})
    ⟨∏ i ∈ p.support, (p.coeff i).den, Finset.prod_pos fun i _ => (p.coeff i).den_pos, ?_⟩
  intro i
  by_cases hi : i ∈ p.support
  · obtain ⟨t, ht⟩ := Finset.dvd_prod_of_mem (fun i => (p.coeff i).den) hi
    refine ⟨t * (p.coeff i).num, ?_⟩
    rw [ht, Nat.cast_mul]
    push_cast
    rw [← Rat.mul_den_eq_num]
    ring
  · exact ⟨0, by rw [notMem_support_iff.mp hi]; simp⟩

theorem intScale_transfer {G : ℤ[X]} (hl : G.leadingCoeff = 1 ∨ G.leadingCoeff = -1)
    (hG : toQ G ≠ 0) {a b : ℚ[X]} (c : ℤ[X]) (hb : b.degree < (toQ G).degree)
    (hd : toQ G ∣ b - toQ c * a) {m : ℕ} (ha : ∀ i, ∃ k : ℤ, (m : ℚ) * a.coeff i = k) :
    ∀ i, ∃ k : ℤ, (m : ℚ) * b.coeff i = k := by
  obtain ⟨q, hq⟩ := (intScale_iff m a).mp ha
  rw [intScale_iff]
  refine ⟨(c * q) %ₘ (C G.leadingCoeff * G), ?_⟩
  rw [← remG_toQ hl]
  refine remG_eq_of hG ?_ ?_
  swap
  · rw [← smul_eq_C_mul]; exact (degree_smul_le _ _).trans_lt hb
  rw [toQ_mul, hq]
  have : toQ c * (C (m : ℚ) * a) - C (m : ℚ) * b = -(C (m : ℚ) * (b - toQ c * a)) := by ring
  rw [this]
  exact (dvd_mul_of_dvd_right hd _).neg_right

theorem lcd_step {G J : ℤ[X]} (hl : G.leadingCoeff = 1 ∨ G.leadingCoeff = -1)
    (hG : toQ G ≠ 0) (hG0 : G.coeff 0 = 1) (N : ℕ) :
    lcd (remG G (X ^ N * invModG G J)) = lcd (remG G (X ^ (N + 1) * invModG G J)) := by
  obtain ⟨G1, hG1⟩ : X ∣ G - 1 := by
    rw [X_dvd_iff]; simp [hG0]
  set a := remG G (X ^ N * invModG G J)
  set b := remG G (X ^ (N + 1) * invModG G J)
  have ha := dvd_sub_remG G (X ^ N * invModG G J)
  have hb := dvd_sub_remG G (X ^ (N + 1) * invModG G J)
  have hab : toQ G ∣ b - toQ X * a := by
    have : b - toQ X * a = X * (X ^ N * invModG G J - a) -
        (X ^ (N + 1) * invModG G J - b) := by rw [toQ_X]; ring
    rw [this]; exact dvd_sub (dvd_mul_of_dvd_right ha _) hb
  have hba : toQ G ∣ a - toQ (-G1) * b := by
    have hG1' : toQ G - 1 = X * toQ G1 := by
      have := congrArg toQ hG1
      simpa using this
    have : a - toQ (-G1) * b = -(X ^ N * invModG G J - a) - toQ G1 * (X ^ (N + 1) * invModG G J - b)
        + toQ G * (X ^ N * invModG G J) := by
      rw [toQ_neg]
      linear_combination (-(X ^ N * invModG G J)) * hG1'
    rw [this]
    exact dvd_add (dvd_sub ha.neg_right (dvd_mul_of_dvd_right hb _)) (dvd_mul_right _ _)
  unfold lcd
  congr 1
  ext m
  exact and_congr_right fun _ => ⟨intScale_transfer hl hG X (degree_remG_lt hG _) hab,
    intScale_transfer hl hG (-G1) (degree_remG_lt hG _) hba⟩

theorem lcd_shift {G J : ℤ[X]} (hl : G.leadingCoeff = 1 ∨ G.leadingCoeff = -1)
    (hG : toQ G ≠ 0) (hG0 : G.coeff 0 = 1) (N k : ℕ) :
    lcd (remG G (X ^ N * invModG G J)) = lcd (remG G (X ^ (N + k) * invModG G J)) := by
  induction k with
  | zero => rfl
  | succ k ih => rw [ih, lcd_step hl hG hG0 (N + k)]; rfl

/-! The standing hypotheses -/

/-- The hypotheses of the statement on `r, F0, G, J`. -/
structure Hyp (r : ℕ) (F0 G J : ℤ[X]) : Prop where
  hr : 2 ≤ r
  hG : G.natDegree = r + 1
  hG0 : G.coeff 0 = 1
  hl : G.leadingCoeff = 1 ∨ G.leadingCoeff = -1
  hG1 : G.eval 1 = 0
  hJ : J.natDegree ≤ r + 1
  hc : IsCoprime (toQ G) (toQ J)
  hGF : X ^ (3 * r + 1) ∣ G * F0 - J

variable {r : ℕ} {F0 G J : ℤ[X]}

theorem dOf_indep (H : Hyp r F0 G J) {h h' : ℕ} (hh : h ≤ r - 1) (hh' : h' ≤ r - 1) :
    dOf r h G J = dOf r h' G J := by
  wlog hle : h ≤ h' generalizing h h'
  · exact (this hh' hh (by omega)).symm
  unfold dOf U
  have : 3 * r - h = (3 * r - h') + (h' - h) := by omega
  rw [this, ← lcd_shift H.hl (toQ_ne_zero H.hG) H.hG0]

theorem dOf_pos (r h : ℕ) (G J : ℤ[X]) : 0 < dOf r h G J :=
  (lcd_spec _).1

theorem dOf_ne_zero (r h : ℕ) (G J : ℤ[X]) : (dOf r h G J : ℚ) ≠ 0 := by
  exact_mod_cast (dOf_pos r h G J).ne'

theorem u_int (r h : ℕ) (G J : ℤ[X]) : ∃ q : ℤ[X], toQ q = u r h G J :=
  (intScale_iff _ _).mp (lcd_spec _).2

theorem degree_toQ_G (H : Hyp r F0 G J) : (toQ G).degree = ((r + 1 : ℕ) : WithBot ℕ) := by
  rw [degree_eq_natDegree (toQ_ne_zero H.hG), natDegree_toQ, H.hG]

/-! Parameters -/

theorem coeff_Az (h : ℕ) (z : Fin (h + 2) → ℤ) (m : ℕ) :
    (Az h z).coeff m = if hm : m ≤ h then z ⟨m, by omega⟩ else 0 := by
  unfold Az
  rw [finsetSum_coeff]
  simp only [coeff_C_mul_X_pow]
  split_ifs with hm
  · rw [Finset.sum_eq_single (⟨m, by omega⟩ : Fin (h + 1))]
    · simp only [↓reduceIte]; rfl
    · intro j _ hj
      have : ¬ m = (j : ℕ) := fun hmj => hj (Fin.ext hmj.symm)
      simp only [this, ↓reduceIte]
    · simp
  · refine Finset.sum_eq_zero fun j _ => ?_
    have : ¬ m = (j : ℕ) := by have := j.isLt; omega
    simp only [this, ↓reduceIte]

theorem natDegree_Az_le (h : ℕ) (z : Fin (h + 2) → ℤ) : (Az h z).natDegree ≤ h :=
  natDegree_le_iff_coeff_eq_zero.mpr fun m hm => by
    rw [coeff_Az]; simp only [show ¬ m ≤ h by omega, ↓reduceDIte]

theorem Az_add (h : ℕ) (z z' : Fin (h + 2) → ℤ) : Az h (z + z') = Az h z + Az h z' := by
  simp [Az, Finset.sum_add_distrib, add_mul]

theorem truncThrough_add (h : ℕ) (f g : PowerSeries ℤ) :
    truncThrough h (f + g) = truncThrough h f + truncThrough h g := by
  ext m
  simp only [coeff_add, coeff_truncThrough]
  split_ifs <;> simp

theorem Bz_add (h : ℕ) (δ : ℤ) (G : ℤ[X]) (z z' : Fin (h + 2) → ℤ) :
    Bz h δ G (z + z') = Bz h δ G z + Bz h δ G z' := by
  simp only [Bz, Az_add, mul_add, Polynomial.coe_add, truncThrough_add, Pi.add_apply, C_add]
  ring

theorem natDegree_Bz_le (h : ℕ) (δ : ℤ) (G : ℤ[X]) (z : Fin (h + 2) → ℤ) :
    (Bz h δ G z).natDegree ≤ h + 1 := by
  refine (natDegree_add_le _ _).trans (max_le ?_ ?_)
  · refine natDegree_mul_le.trans ?_
    have h1 : (-C δ : ℤ[X]).natDegree = 0 := by rw [natDegree_neg, natDegree_C]
    have h2 := natDegree_truncThrough_le h ((G * Az h z : ℤ[X]) : PowerSeries ℤ)
    omega
  · exact natDegree_C_mul_X_pow_le _ _

theorem remG_add {G : ℤ[X]} (hG : toQ G ≠ 0) (a b : ℚ[X]) :
    remG G (a + b) = remG G a + remG G b := by
  refine remG_eq_of hG ?_ ((degree_add_le _ _).trans_lt
    (max_lt (degree_remG_lt hG a) (degree_remG_lt hG b)))
  have := dvd_add (dvd_sub_remG G a) (dvd_sub_remG G b)
  convert this using 1
  ring

theorem Rz_add (H : Hyp r F0 G J) (h : ℕ) (δ : ℤ) (z z' : Fin (h + 2) → ℤ) :
    Rz r h δ G J (z + z') = Rz r h δ G J z + Rz r h δ G J z' := by
  simp only [Rz, Bz_add, toQ_add, mul_add]
  exact remG_add (toQ_ne_zero H.hG) _ _

/-- `z ↦ rem_G(u_h B_z)` as an additive map. -/
noncomputable def RzHom (H : Hyp r F0 G J) (h : ℕ) (δ : ℤ) : (Fin (h + 2) → ℤ) →+ ℚ[X] :=
  AddMonoidHom.mk' (Rz r h δ G J) (fun a b => Rz_add H h δ a b)

theorem Rz_sum (H : Hyp r F0 G J) (h : ℕ) (δ : ℤ) (z : Fin (h + 2) → ℤ) :
    Rz r h δ G J z = ∑ j, z j • Rz r h δ G J (Pi.single j 1) := by
  have hz : z = ∑ j, z j • (Pi.single j 1 : Fin (h + 2) → ℤ) := by
    ext k; simp [Finset.sum_apply, Pi.single_apply]
  have : Rz r h δ G J z = RzHom H h δ z := rfl
  rw [this]
  conv_lhs => rw [hz]
  rw [map_sum]
  simp only [map_zsmul]
  rfl

theorem Rz_int (r h : ℕ) (δ : ℤ) (hl : G.leadingCoeff = 1 ∨ G.leadingCoeff = -1)
    (z : Fin (h + 2) → ℤ) : ∃ q : ℤ[X], toQ q = Rz r h δ G J z := by
  obtain ⟨uq, huq⟩ := u_int r h G J
  exact ⟨(uq * Bz h δ G z) %ₘ (C G.leadingCoeff * G), by
    rw [← remG_toQ hl, toQ_mul, huq]; rfl⟩

theorem Rz_coeff_int (r h : ℕ) (δ : ℤ) (hl : G.leadingCoeff = 1 ∨ G.leadingCoeff = -1)
    (z : Fin (h + 2) → ℤ) (i : ℕ) : ∃ k : ℤ, (Rz r h δ G J z).coeff i = k := by
  obtain ⟨q, hq⟩ := Rz_int r h δ hl z (J := J)
  exact ⟨q.coeff i, by rw [← hq, coeff_map]; simp⟩

theorem cRow_cast (H : Hyp r F0 G J) (h : ℕ) (δ : ℤ) (i : ℕ) (j : Fin (h + 2)) :
    ((cRow r h δ G J i j : ℤ) : ℚ) = (Rz r h δ G J (Pi.single j 1)).coeff i := by
  obtain ⟨k, hk⟩ := Rz_coeff_int r h δ H.hl (Pi.single j 1) i (J := J)
  simp only [cRow, hk, Rat.num_intCast]

theorem dot_cRow (H : Hyp r F0 G J) (h : ℕ) (δ : ℤ) (i : ℕ) (z : Fin (h + 2) → ℤ) :
    ((cRow r h δ G J i ⬝ᵥ z : ℤ) : ℚ) = (Rz r h δ G J z).coeff i := by
  rw [Rz_sum H h δ z, finsetSum_coeff, dotProduct]
  push_cast
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [cRow_cast H, coeff_smul, zsmul_eq_mul]
  ring

theorem Rz_coeff_eq_zero (H : Hyp r F0 G J) (h : ℕ) (δ : ℤ) (z : Fin (h + 2) → ℤ) {i : ℕ}
    (hi : r + 1 ≤ i) : (Rz r h δ G J z).coeff i = 0 := by
  refine coeff_eq_zero_of_degree_lt ((degree_remG_lt (toQ_ne_zero H.hG) _).trans_le ?_)
  rw [degree_toQ_G H]
  exact_mod_cast hi

theorem mem_Lset_iff (H : Hyp r F0 G J) (h : ℕ) (δ : ℤ) (z : Fin (h + 2) → ℤ) :
    z ∈ Lset r h δ G J ↔ ∀ i < r + 1, (dOf r h G J : ℤ) ∣ cRow r h δ G J i ⬝ᵥ z := by
  constructor
  · intro hz i _
    obtain ⟨m, hm⟩ := hz i
    rw [← dot_cRow H] at hm
    exact ⟨m, by exact_mod_cast hm⟩
  · intro hz i
    by_cases hi : i < r + 1
    · obtain ⟨m, hm⟩ := hz i hi
      exact ⟨m, by rw [← dot_cRow H, hm]; push_cast; ring⟩
    · exact ⟨0, by rw [Rz_coeff_eq_zero H h δ z (by omega)]; simp⟩

theorem coeff_Wz (r h : ℕ) (δ : ℤ) (G J : ℤ[X]) (z : Fin (h + 2) → ℤ) (i : ℕ) :
    (Wz r h δ G J z).coeff i =
      if i < r + 1 then ((Rz r h δ G J z).coeff i / (dOf r h G J : ℚ)).num else 0 := by
  simp only [Wz, finsetSum_coeff, coeff_C_mul_X_pow]
  rw [Finset.sum_ite_eq]
  simp [Finset.mem_range]

theorem natDegree_Wz_le (r h : ℕ) (δ : ℤ) (G J : ℤ[X]) (z : Fin (h + 2) → ℤ) :
    (Wz r h δ G J z).natDegree ≤ r :=
  natDegree_le_iff_coeff_eq_zero.mpr fun m hm => by
    rw [coeff_Wz]; simp only [show ¬ m < r + 1 by omega, ↓reduceIte]

theorem Wz_spec (H : Hyp r F0 G J) {h : ℕ} {δ : ℤ} {z : Fin (h + 2) → ℤ}
    (hz : z ∈ Lset r h δ G J) : C (dOf r h G J : ℚ) * toQ (Wz r h δ G J z) = Rz r h δ G J z := by
  ext i
  rw [coeff_C_mul, coeff_map, coeff_Wz]
  split_ifs with hi
  · obtain ⟨m, hm⟩ := hz i
    rw [hm, mul_div_cancel_left₀ _ (dOf_ne_zero r h G J), Rat.num_intCast]
    simp
  · rw [Rz_coeff_eq_zero H h δ z (by omega)]
    simp

/-! The section `z ↦ Q_z` -/

theorem Qz_sub_Az (H : Hyp r F0 G J) (h : ℕ) (δ : ℤ) (z : Fin (h + 2) → ℤ) :
    X ^ (h + 1) ∣ Qz r h δ G J z - Az h z := by
  have := fdivTrunc_spec H.hG0 h (Az h z - Wz r h δ G J z)
  convert this using 1
  unfold Qz
  ring

theorem natDegree_Qz_le (H : Hyp r F0 G J) (h : ℕ) (δ : ℤ) (z : Fin (h + 2) → ℤ) :
    (Qz r h δ G J z).natDegree ≤ r + 1 + h := by
  refine (natDegree_add_le _ _).trans (max_le ((natDegree_Wz_le r h δ G J z).trans (by omega)) ?_)
  refine natDegree_mul_le.trans ?_
  have := natDegree_fdivTrunc_le h (Az h z - Wz r h δ G J z) G
  rw [H.hG]
  omega

theorem cross_Qz (H : Hyp r F0 G J) {h : ℕ} {δ : ℤ} {z : Fin (h + 2) → ℤ}
    (hz : z ∈ Lset r h δ G J) :
    toQ G ∣ toQ (Qz r h δ G J z) * toQ J - X ^ (3 * r - h) * toQ (Bz h δ G z) := by
  have hW := Wz_spec H hz
  have hR : toQ G ∣ u r h G J * toQ (Bz h δ G z) - Rz r h δ G J z := dvd_sub_remG _ _
  have hU : toQ G ∣ toQ J * U r h G J - X ^ (3 * r - h) := U_spec H.hc (3 * r - h)
  have hQW : toQ (Qz r h δ G J z) - toQ (Wz r h δ G J z) =
      toQ G * toQ (fdivTrunc h (Az h z - Wz r h δ G J z) G) := by
    rw [Qz, toQ_add, toQ_mul]; ring
  have hu : u r h G J = C (dOf r h G J : ℚ) * U r h G J := rfl
  rw [← (isUnit_C.mpr (Ne.isUnit (dOf_ne_zero r h G J))).dvd_mul_left]
  have he : C (dOf r h G J : ℚ) * (toQ (Qz r h δ G J z) * toQ J - X ^ (3 * r - h) * toQ (Bz h δ G z)) =
      C (dOf r h G J : ℚ) * (toQ (Qz r h δ G J z) - toQ (Wz r h δ G J z)) * toQ J +
      (C (dOf r h G J : ℚ) * toQ (Wz r h δ G J z) - Rz r h δ G J z) * toQ J -
      (u r h G J * toQ (Bz h δ G z) - Rz r h δ G J z) * toQ J +
      C (dOf r h G J : ℚ) * toQ (Bz h δ G z) * (toQ J * U r h G J - X ^ (3 * r - h)) := by
    rw [hu]; ring
  rw [he, hW, sub_self, zero_mul, add_zero, hQW]
  exact dvd_add (dvd_sub (dvd_mul_of_dvd_left (dvd_mul_of_dvd_right (dvd_mul_right _ _) _) _)
    (dvd_mul_of_dvd_left hR _)) (dvd_mul_of_dvd_right hU _)

theorem Qz_cross_int (H : Hyp r F0 G J) {h : ℕ} (hh : h + 1 ≤ r) {δ : ℤ}
    {z : Fin (h + 2) → ℤ} (hz : z ∈ Lset r h δ G J) :
    ∃ P : ℤ[X], P.natDegree ≤ 2 * r ∧
      Qz r h δ G J z * J - P * G = X ^ (3 * r - h) * Bz h δ G z := by
  have hd := cross_Qz H hz
  rw [← toQ_X, ← toQ_pow, ← toQ_mul, ← toQ_mul, ← toQ_sub, toQ_dvd_iff H.hl] at hd
  obtain ⟨P, hP⟩ := hd
  refine ⟨P, ?_, by linear_combination hP⟩
  by_cases hP0 : P = 0
  · rw [hP0, natDegree_zero]; omega
  have hG0 : G ≠ 0 := fun h0 => by have := H.hG; rw [h0, natDegree_zero] at this; omega
  have h1 : (G * P).natDegree = r + 1 + P.natDegree := by rw [natDegree_mul hG0 hP0, H.hG]
  have h2 : (Qz r h δ G J z * J - X ^ (3 * r - h) * Bz h δ G z).natDegree ≤ 3 * r + 1 := by
    refine (natDegree_sub_le _ _).trans (max_le ?_ ?_)
    · have := natDegree_Qz_le H h δ z
      have := H.hJ
      exact natDegree_mul_le.trans (by omega)
    · have := natDegree_Bz_le h δ G z
      have := natDegree_X_pow_le (R := ℤ) (3 * r - h)
      exact natDegree_mul_le.trans (by omega)
  rw [hP, h1] at h2
  omega

theorem Qz_mem (H : Hyp r F0 G J) {h : ℕ} (hh : h + 1 ≤ r) {δ : ℤ}
    {z : Fin (h + 2) → ℤ} (hz : z ∈ Lset r h δ G J) : Qz r h δ G J z ∈ kernelSet r h δ F0 := by
  obtain ⟨P, hP, hx⟩ := Qz_cross_int H hh hz
  exact cross_backward hh H.hG0 H.hGF ((natDegree_Qz_le H h δ z).trans (by omega)) hP
    (Qz_sub_Az H h δ z) (X_pow_dvd_sub_truncThrough h (G * Az h z)) hx

theorem character_Qz (H : Hyp r F0 G J) {h : ℕ} (hh : h + 1 ≤ r) {δ : ℤ}
    {z : Fin (h + 2) → ℤ} (hz : z ∈ Lset r h δ G J) :
    J.eval 1 * (Qz r h δ G J z).eval 1 = (Bz h δ G z).eval 1 := by
  obtain ⟨P, _, hx⟩ := Qz_cross_int H hh hz
  have := congrArg (eval 1) hx
  simp only [eval_sub, eval_mul, eval_pow, eval_X, one_pow, one_mul, H.hG1, mul_zero,
    sub_zero] at this
  linear_combination this

theorem shift_mem (H : Hyp r F0 G J) {h : ℕ} (hh : h + 1 ≤ r) (δ : ℤ) {S : ℤ[X]}
    (hS : S.degree < ((r - h - 1 : ℕ) : WithBot ℕ)) : X ^ (h + 1) * G * S ∈ kernelSet r h δ F0 := by
  by_cases hS0 : S = 0
  · rw [hS0, mul_zero]
    exact ⟨by simp, fun j _ _ => by simp⟩
  have hSd : S.natDegree < r - h - 1 := (natDegree_lt_iff_degree_lt hS0).mpr hS
  have hXd := natDegree_X_pow_le (R := ℤ) (h + 1)
  rw [mem_kernelSet_iff]
  refine ⟨?_, X ^ (h + 1) * S * J, ?_, ?_⟩
  · refine natDegree_mul_le.trans ?_
    have := natDegree_mul_le (p := (X ^ (h + 1) : ℤ[X])) (q := G)
    rw [H.hG] at this
    omega
  · refine natDegree_mul_le.trans ?_
    have := natDegree_mul_le (p := (X ^ (h + 1) : ℤ[X])) (q := S)
    have := H.hJ
    omega
  · have hNh : 3 * r + 1 = (3 * r - h) + (h + 1) := by omega
    have : X ^ (h + 1) * G * S * (F0 + C δ * X ^ (3 * r - h)) - X ^ (h + 1) * S * J =
        X ^ (h + 1) * S * (G * F0 - J) + C δ * G * S * X ^ (3 * r + 1) := by
      rw [hNh, pow_add]; ring
    rw [this]
    exact dvd_add (dvd_mul_of_dvd_right H.hGF _) (dvd_mul_left _ _)

theorem coeff_shift_eq_zero (h : ℕ) (G S : ℤ[X]) {m : ℕ} (hm : m ≤ h) :
    (X ^ (h + 1) * G * S).coeff m = 0 := by
  rw [mul_assoc, coeff_X_pow_mul']
  simp only [show ¬ h + 1 ≤ m by omega, ↓reduceIte]

theorem coeff_Qz_low (H : Hyp r F0 G J) {h : ℕ} (δ : ℤ) (z : Fin (h + 2) → ℤ) {m : ℕ}
    (hm : m ≤ h) : (Qz r h δ G J z).coeff m = z ⟨m, by omega⟩ := by
  have := (X_pow_dvd_iff.mp (Qz_sub_Az H h δ z)) m (by omega)
  rw [coeff_sub, sub_eq_zero, coeff_Az] at this
  rw [this]
  simp only [hm, ↓reduceDIte]

/-! Every kernel member decomposes -/

theorem degree_lt_of_natDegree_lt {S : ℤ[X]} (hS : S ≠ 0) {n : ℕ} (h : S.natDegree < n) :
    S.degree < (n : WithBot ℕ) := by
  rw [degree_eq_natDegree hS]
  exact_mod_cast h

theorem decompose (H : Hyp r F0 G J) {h : ℕ} (hh : h + 1 ≤ r) {δ : ℤ} {Q : ℤ[X]}
    (hQ : Q ∈ kernelSet r h δ F0) :
    ∃ z ∈ Lset r h δ G J, ∃ S : ℤ[X], S.degree < ((r - h - 1 : ℕ) : WithBot ℕ) ∧
      Q = Qz r h δ G J z + X ^ (h + 1) * G * S := by
  obtain ⟨P, b, hP, hx⟩ := cross_forward hh H.hG H.hJ H.hGF hQ
  set z : Fin (h + 2) → ℤ := fun j => if (j : ℕ) ≤ h then Q.coeff j else b with hzdef
  have hAz : Az h z = truncThrough h (Q : PowerSeries ℤ) := by
    ext m
    rw [coeff_Az, coeff_truncThrough, coeff_coe]
    split_ifs with h1 <;> simp [hzdef, h1]
  have hzl : z (Fin.last (h + 1)) = b := by simp [hzdef]
  have hB : Bz h δ G z = -C δ * truncThrough h ((G * truncThrough h (Q : PowerSeries ℤ) : ℤ[X]) :
      PowerSeries ℤ) + C b * X ^ (h + 1) := by
    rw [Bz, hAz, hzl]
  rw [← hB] at hx
  have hGn := toQ_ne_zero H.hG
  have hcross : toQ J * (U r h G J * toQ (Bz h δ G z) - toQ Q) =
      (toQ J * U r h G J - X ^ (3 * r - h)) * toQ (Bz h δ G z) - toQ P * toQ G := by
    have := congrArg toQ hx
    rw [toQ_sub, toQ_mul, toQ_mul, toQ_mul, toQ_pow, toQ_X] at this
    linear_combination -this
  have hUB : toQ G ∣ U r h G J * toQ (Bz h δ G z) - toQ Q := by
    refine H.hc.dvd_of_dvd_mul_left ?_
    rw [hcross]
    exact dvd_sub (dvd_mul_of_dvd_left (U_spec H.hc _) _) (dvd_mul_left _ _)
  obtain ⟨q, hq⟩ : ∃ q : ℤ[X], toQ q = remG G (toQ Q) := ⟨_, (remG_toQ H.hl Q).symm⟩
  have hRz : Rz r h δ G J z = C (dOf r h G J : ℚ) * remG G (toQ Q) := by
    refine remG_eq_of hGn ?_ ?_
    · have : u r h G J * toQ (Bz h δ G z) - C (dOf r h G J : ℚ) * remG G (toQ Q) =
          C (dOf r h G J : ℚ) * (U r h G J * toQ (Bz h δ G z) - toQ Q) +
          C (dOf r h G J : ℚ) * (toQ Q - remG G (toQ Q)) := by
        rw [u]; ring
      rw [this]
      exact dvd_add (dvd_mul_of_dvd_right hUB _) (dvd_mul_of_dvd_right (dvd_sub_remG _ _) _)
    · rw [← smul_eq_C_mul]
      exact (degree_smul_le _ _).trans_lt (degree_remG_lt hGn _)
  have hzL : z ∈ Lset r h δ G J := fun i => ⟨q.coeff i, by
    rw [hRz, coeff_C_mul, ← hq, coeff_map]; simp⟩
  have hW : toQ (Wz r h δ G J z) = remG G (toQ Q) := by
    have := Wz_spec H hzL
    rw [hRz] at this
    exact mul_left_cancel₀ (C_ne_zero.mpr (dOf_ne_zero r h G J)) this
  have hGQ : G ∣ Q - Qz r h δ G J z := by
    rw [← toQ_dvd_iff H.hl]
    have : toQ (Q - Qz r h δ G J z) = (toQ Q - remG G (toQ Q)) -
        toQ G * toQ (fdivTrunc h (Az h z - Wz r h δ G J z) G) := by
      rw [← hW, Qz, toQ_sub, toQ_add, toQ_mul]; ring
    rw [this]
    exact dvd_sub (dvd_sub_remG _ _) (dvd_mul_right _ _)
  obtain ⟨R0, hR0⟩ := hGQ
  have hXQ : X ^ (h + 1) ∣ G * R0 := by
    rw [← hR0]
    have : Q - Qz r h δ G J z = (Q - truncThrough h (Q : PowerSeries ℤ)) -
        (Qz r h δ G J z - Az h z) := by rw [hAz]; ring
    rw [this]
    exact dvd_sub (X_pow_dvd_sub_truncThrough h Q) (Qz_sub_Az H h δ z)
  obtain ⟨S, hS⟩ := X_pow_dvd_of_dvd_mul H.hG0 hXQ
  refine ⟨z, hzL, S, ?_, by linear_combination hR0 + G * hS⟩
  by_cases hS0 : S = 0
  · rw [hS0, degree_zero]; exact WithBot.bot_lt_coe _
  refine degree_lt_of_natDegree_lt hS0 ?_
  have hG0 : G ≠ 0 := fun h0 => by have := H.hG; rw [h0, natDegree_zero] at this; omega
  have hdeg : (X ^ (h + 1) * G * S).natDegree = h + 1 + (r + 1) + S.natDegree := by
    rw [natDegree_mul (mul_ne_zero (pow_ne_zero _ X_ne_zero) hG0) hS0,
      natDegree_mul (pow_ne_zero _ X_ne_zero) hG0, natDegree_X_pow, H.hG]
  have hle : (Q - Qz r h δ G J z).natDegree ≤ 2 * r :=
    (natDegree_sub_le _ _).trans (max_le hQ.1 ((natDegree_Qz_le H h δ z).trans (by omega)))
  have : Q - Qz r h δ G J z = X ^ (h + 1) * G * S := by rw [hR0, hS]; ring
  rw [this, hdeg] at hle
  omega

theorem decompose_unique (H : Hyp r F0 G J) {h : ℕ} {δ : ℤ}
    {z z' : Fin (h + 2) → ℤ} (hz : z ∈ Lset r h δ G J) (hz' : z' ∈ Lset r h δ G J)
    {S S' : ℤ[X]} (he : Qz r h δ G J z + X ^ (h + 1) * G * S = Qz r h δ G J z' + X ^ (h + 1) * G * S') :
    z = z' ∧ S = S' := by
  have hk : ∀ m (hm : m ≤ h), z ⟨m, by omega⟩ = z' ⟨m, by omega⟩ := fun m hm => by
    have := congrArg (fun p => p.coeff m) he
    simp only [coeff_add, coeff_shift_eq_zero h G _ hm, add_zero, coeff_Qz_low H δ _ hm] at this
    exact this
  have hAz : Az h z = Az h z' := by
    ext m
    rw [coeff_Az, coeff_Az]
    split_ifs with hm
    · exact hk m hm
    · rfl
  have hBz : Bz h δ G z - Bz h δ G z' =
      C (z (Fin.last (h + 1)) - z' (Fin.last (h + 1))) * X ^ (h + 1) := by
    rw [Bz, Bz, hAz, C_sub]; ring
  have hd : toQ G ∣ X ^ (3 * r - h) * toQ (Bz h δ G z - Bz h δ G z') := by
    have h1 := cross_Qz H hz
    have h2 := cross_Qz H hz'
    have hQQ : toQ (Qz r h δ G J z) - toQ (Qz r h δ G J z') = toQ G * toQ (X ^ (h + 1) * (S' - S)) := by
      have := congrArg toQ he
      simp only [toQ_add, toQ_mul, toQ_sub] at this ⊢
      linear_combination this
    have : X ^ (3 * r - h) * toQ (Bz h δ G z - Bz h δ G z') =
        (toQ (Qz r h δ G J z') * toQ J - X ^ (3 * r - h) * toQ (Bz h δ G z')) -
        (toQ (Qz r h δ G J z) * toQ J - X ^ (3 * r - h) * toQ (Bz h δ G z)) +
        (toQ (Qz r h δ G J z) - toQ (Qz r h δ G J z')) * toQ J := by
      rw [toQ_sub]; ring
    rw [this, hQQ]
    exact dvd_add (dvd_sub h2 h1) (dvd_mul_of_dvd_left (dvd_mul_right _ _) _)
  have hb : z (Fin.last (h + 1)) = z' (Fin.last (h + 1)) := by
    rw [hBz, toQ_mul, toQ_C, toQ_pow, toQ_X, ← mul_assoc, mul_comm (X ^ (3 * r - h)),
      mul_assoc, ← pow_add] at hd
    have hcop : IsCoprime (toQ G) (X ^ (3 * r - h + (h + 1))) := by
      have := (isCoprime_X_pow H.hG0 (3 * r - h + (h + 1))).map (mapRingHom (Int.castRingHom ℚ))
      simpa using this.symm
    have hdC := hcop.dvd_of_dvd_mul_right hd
    by_contra hne
    have hne' : ((z (Fin.last (h + 1)) - z' (Fin.last (h + 1)) : ℤ) : ℚ) ≠ 0 := by
      exact_mod_cast sub_ne_zero.mpr hne
    have := natDegree_le_of_dvd hdC (C_ne_zero.mpr hne')
    rw [natDegree_C, natDegree_toQ, H.hG] at this
    omega
  have hzz : z = z' := by
    funext j
    by_cases hj : (j : ℕ) ≤ h
    · exact hk j hj
    · have : j = Fin.last (h + 1) := Fin.ext (by simp; omega)
      rw [this, hb]
  subst hzz
  refine ⟨rfl, ?_⟩
  have hG0 : G ≠ 0 := fun h0 => by have := H.hG; rw [h0, natDegree_zero] at this; omega
  exact mul_left_cancel₀ (mul_ne_zero (pow_ne_zero _ X_ne_zero) hG0) (add_left_cancel he)

/-! Full rank -/

theorem smul_mem_Lset (H : Hyp r F0 G J) (h : ℕ) (δ : ℤ) (z : Fin (h + 2) → ℤ) :
    (dOf r h G J : ℤ) • z ∈ Lset r h δ G J := by
  intro i
  have : Rz r h δ G J ((dOf r h G J : ℤ) • z) = (dOf r h G J : ℤ) • Rz r h δ G J z :=
    map_zsmul (RzHom H h δ) _ _
  obtain ⟨k, hk⟩ := Rz_coeff_int r h δ H.hl z i (J := J)
  exact ⟨k, by rw [this, coeff_smul, hk, zsmul_eq_mul]; push_cast; ring⟩

theorem fullRank_holds (H : Hyp r F0 G J) (h : ℕ) (δ : ℤ) : fullRank r h δ G J := by
  unfold fullRank
  apply le_antisymm
  · exact (Submodule.finrank_le _).trans (by rw [Module.finrank_fin_fun])
  · set v : Fin (h + 2) → (Fin (h + 2) → ℤ) := fun j => (dOf r h G J : ℤ) • Pi.single j 1
    have hv : LinearIndependent ℤ v := by
      rw [Fintype.linearIndependent_iff]
      intro g hg i
      have := congrFun hg i
      simp [v, Finset.sum_apply, Pi.single_apply] at this
      rcases this with h1 | h1
      · exact h1
      · exact absurd h1 (by exact_mod_cast (dOf_pos r h G J).ne')
    have h1 := finrank_span_eq_card hv
    rw [Fintype.card_fin] at h1
    refine h1.ge.trans ?_
    exact Submodule.finrank_mono (Submodule.span_mono (by
      rintro _ ⟨j, rfl⟩
      exact smul_mem_Lset H h δ _))

/-! The exact basis algorithm -/

theorem vecMul_transvection {n : ℕ} (w : Fin n → ℤ) (i j : Fin n) (c : ℤ) (k : Fin n) :
    (Matrix.vecMul w (Matrix.transvection i j c)) k = w k + if k = j then w i * c else 0 := by
  simp only [Matrix.transvection, Matrix.vecMul, dotProduct, Matrix.add_apply, Matrix.single_apply,
    mul_add, Finset.sum_add_distrib, Matrix.one_apply, mul_ite, mul_one, mul_zero,
    Finset.sum_ite_eq', Finset.mem_univ, ↓reduceIte]
  by_cases hk : k = j
  · subst hk; simp
  · simp [hk, Ne.symm hk]

theorem isUnit_det_transvection {n : ℕ} {i j : Fin n} (hij : i ≠ j) (c : ℤ) :
    IsUnit (Matrix.transvection i j c).det := by
  rw [Matrix.det_transvection_of_ne i j hij]; exact isUnit_one

/-- One extended gcd elimination: clear the entry at `q` against the entry
at `p` by unimodular column operations, leaving the other entries. -/
theorem kill_step {n : ℕ} : ∀ (m : ℕ) (p q : Fin n) (w : Fin n → ℤ), p ≠ q → (w q).natAbs ≤ m →
    ∃ V : Matrix (Fin n) (Fin n) ℤ, IsUnit V.det ∧ (Matrix.vecMul w V) q = 0 ∧
      ∀ k, k ≠ p → k ≠ q → (Matrix.vecMul w V) k = w k := by
  intro m
  induction m with
  | zero =>
    intro p q w _ hw
    exact ⟨1, by simp, by rw [Matrix.vecMul_one]; omega, fun k _ _ => by rw [Matrix.vecMul_one]⟩
  | succ m ih =>
    intro p q w hpq hw
    by_cases h0 : w q = 0
    · exact ⟨1, by simp, by rw [Matrix.vecMul_one, h0], fun k _ _ => by rw [Matrix.vecMul_one]⟩
    set w1 := Matrix.vecMul w (Matrix.transvection q p (-(w p / w q))) with hw1
    have hw1p : w1 p = w p % w q := by
      rw [hw1, vecMul_transvection, Int.emod_def]; simp only [↓reduceIte]; ring
    have hw1k : ∀ k, k ≠ p → w1 k = w k := fun k hk => by
      rw [hw1, vecMul_transvection]; simp [hk]
    have hlt : (w1 p).natAbs ≤ m := by
      rw [hw1p]
      have h1 := Int.emod_lt (w p) h0
      have h2 := Int.emod_nonneg (w p) h0
      have h3 : ((w p % w q).natAbs : ℤ) = w p % w q := Int.natAbs_of_nonneg h2
      omega
    obtain ⟨V2, hV2, hV2p, hV2k⟩ := ih q p w1 hpq.symm hlt
    set w2 := Matrix.vecMul w1 V2 with hw2
    set w3 := Matrix.vecMul w2 (Matrix.transvection q p 1) with hw3
    have hw3p : w3 p = w2 q := by rw [hw3, vecMul_transvection, hV2p]; simp
    have hw3q : w3 q = w2 q := by rw [hw3, vecMul_transvection]; simp [hpq.symm]
    have hw3k : ∀ k, k ≠ p → w3 k = w2 k := fun k hk => by
      rw [hw3, vecMul_transvection]; simp [hk]
    refine ⟨Matrix.transvection q p (-(w p / w q)) * V2 * Matrix.transvection q p 1 *
      Matrix.transvection p q (-1), ?_, ?_, ?_⟩
    · rw [Matrix.det_mul, Matrix.det_mul, Matrix.det_mul]
      exact (((isUnit_det_transvection hpq.symm _).mul hV2).mul
        (isUnit_det_transvection hpq.symm _)).mul (isUnit_det_transvection hpq _)
    · rw [← Matrix.vecMul_vecMul, ← Matrix.vecMul_vecMul, ← Matrix.vecMul_vecMul, ← hw1, ← hw2,
        ← hw3, vecMul_transvection, hw3p, hw3q]
      simp
    · intro k hkp hkq
      rw [← Matrix.vecMul_vecMul, ← Matrix.vecMul_vecMul, ← Matrix.vecMul_vecMul, ← hw1, ← hw2,
        ← hw3, vecMul_transvection]
      simp only [hkq, ↓reduceIte, add_zero]
      rw [hw3k k hkp]
      exact (hV2k k hkq hkp).trans (hw1k k hkp)

theorem clear_all {n : ℕ} (w : Fin (n + 1) → ℤ) :
    ∃ V : Matrix (Fin (n + 1)) (Fin (n + 1)) ℤ, IsUnit V.det ∧
      ∀ k, k ≠ 0 → (Matrix.vecMul w V) k = 0 := by
  suffices hS : ∀ S : Finset (Fin (n + 1)), (0 : Fin (n + 1)) ∉ S →
      ∃ V : Matrix (Fin (n + 1)) (Fin (n + 1)) ℤ, IsUnit V.det ∧
        (∀ k ∈ S, (Matrix.vecMul w V) k = 0) ∧ ∀ k, k ∉ S → k ≠ 0 → (Matrix.vecMul w V) k = w k by
    obtain ⟨V, hV, h1, _⟩ := hS (Finset.univ.erase 0) (by simp)
    exact ⟨V, hV, fun k hk => h1 k (by simp [hk])⟩
  intro S
  induction S using Finset.induction_on with
  | empty => intro _; exact ⟨1, by simp, by simp, fun k _ _ => by rw [Matrix.vecMul_one]⟩
  | insert a S ha ih =>
    intro h0
    obtain ⟨V, hV, h1, h2⟩ := ih (fun h => h0 (Finset.mem_insert_of_mem h))
    have ha0 : (0 : Fin (n + 1)) ≠ a := fun h => h0 (h ▸ Finset.mem_insert_self _ _)
    obtain ⟨V', hV', h1', h2'⟩ := kill_step _ 0 a (Matrix.vecMul w V) ha0 le_rfl
    refine ⟨V * V', by rw [Matrix.det_mul]; exact hV.mul hV', ?_, ?_⟩
    · intro k hk
      rw [← Matrix.vecMul_vecMul]
      rcases Finset.mem_insert.mp hk with rfl | hk
      · exact h1'
      · have hk0 : k ≠ 0 := fun h => h0 (Finset.mem_insert_of_mem (h ▸ hk))
        have hka : k ≠ a := fun h => ha (h ▸ hk)
        rw [h2' k hk0 hka]; exact h1 k hk
    · intro k hk hk0
      rw [← Matrix.vecMul_vecMul, h2' k hk0 (fun h => hk (h ▸ Finset.mem_insert_self _ _)),
        h2 k (fun h => hk (Finset.mem_insert_of_mem h)) hk0]

theorem exists_unimod {n : ℕ} (w : Fin (n + 1) → ℤ) :
    ∃ V : Matrix (Fin (n + 1)) (Fin (n + 1)) ℤ, IsUnit V.det ∧
      Matrix.vecMul w V = Pi.single 0 (Finset.univ.gcd w) := by
  obtain ⟨V, hV, h⟩ := clear_all w
  set s := (Matrix.vecMul w V) 0 with hs
  have hwV : Matrix.vecMul w V = Pi.single 0 s := by
    funext k
    by_cases hk : k = 0
    · subst hk; simp [s]
    · rw [h k hk]; simp [hk]
  have hinv : w = Matrix.vecMul (Matrix.vecMul w V) V⁻¹ := by
    rw [Matrix.vecMul_vecMul, Matrix.mul_nonsing_inv _ hV, Matrix.vecMul_one]
  have hs1 : s ∣ Finset.univ.gcd w := Finset.dvd_gcd_iff.mpr fun j _ => by
    rw [hinv, hwV]
    exact ⟨V⁻¹ 0 j, by simp [Matrix.vecMul, dotProduct, Pi.single_apply]⟩
  have hs2 : Finset.univ.gcd w ∣ s := by
    rw [hs]
    simp only [Matrix.vecMul, dotProduct]
    exact Finset.dvd_sum fun j _ => dvd_mul_of_dvd_left (Finset.gcd_dvd (Finset.mem_univ j)) _
  rcases Int.natAbs_eq_natAbs_iff.mp (Nat.dvd_antisymm (Int.natAbs_dvd_natAbs.mpr hs1)
    (Int.natAbs_dvd_natAbs.mpr hs2)) with he | he
  · exact ⟨V, hV, by rw [hwV, he]⟩
  · refine ⟨V * Matrix.diagonal (Function.update 1 0 (-1)), ?_, ?_⟩
    · rw [Matrix.det_mul, Matrix.det_diagonal]
      refine hV.mul ?_
      rw [Finset.prod_update_of_mem (Finset.mem_univ 0)]
      simp
    · rw [← Matrix.vecMul_vecMul, hwV, he]
      funext k
      rw [Matrix.vecMul_diagonal]
      by_cases hk : k = 0
      · subst hk; simp
      · simp [hk]

theorem update_exists {n : ℕ} (d : ℕ) (c : Fin (n + 1) → ℤ)
    (B : Matrix (Fin (n + 1)) (Fin (n + 1)) ℤ) : ∃ B', unimodularUpdate d c B B' := by
  by_cases hw : ∀ j, (d : ℤ) ∣ (Matrix.vecMul c B) j
  · exact ⟨B, Or.inl ⟨hw, rfl⟩⟩
  · obtain ⟨V, hV, hwV⟩ := exists_unimod (Matrix.vecMul c B)
    exact ⟨_, Or.inr ⟨hw, V, hV, hwV, rfl⟩⟩

theorem dvd_mul_iff_div_gcd {d : ℕ} (hd : 0 < d) (s t : ℤ) :
    (d : ℤ) ∣ s * t ↔ (d : ℤ) / (Int.gcd d s : ℤ) ∣ t := by
  have hg : 0 < Int.gcd d s := Int.gcd_pos_of_ne_zero_left _ (by exact_mod_cast hd.ne')
  have hcop0 := Int.gcd_div_gcd_div_gcd hg
  have hgd := Int.gcd_dvd_left (d : ℤ) s
  have hgs := Int.gcd_dvd_right (d : ℤ) s
  have hg0 : ((Int.gcd d s : ℕ) : ℤ) ≠ 0 := by exact_mod_cast hg.ne'
  generalize ((Int.gcd d s : ℕ) : ℤ) = g at hcop0 hgd hgs hg0 ⊢
  obtain ⟨a, ha⟩ := hgd
  obtain ⟨s1, hs1⟩ := hgs
  have hda : (d : ℤ) / g = a := by rw [ha, Int.mul_ediv_cancel_left _ hg0]
  have hcop : IsCoprime a s1 := by
    rw [Int.isCoprime_iff_gcd_eq_one]
    rwa [hda, hs1, Int.mul_ediv_cancel_left _ hg0] at hcop0
  rw [hda]
  constructor
  · intro hdiv
    rw [ha, hs1, mul_assoc] at hdiv
    exact hcop.dvd_of_dvd_mul_left ((mul_dvd_mul_iff_left hg0).mp hdiv)
  · rintro ⟨t', rfl⟩
    exact ⟨s1 * t', by rw [ha, hs1]; ring⟩

theorem update_invariant {n : ℕ} {d : ℕ} (hd : 0 < d) {c : Fin (n + 1) → ℤ}
    {B B' : Matrix (Fin (n + 1)) (Fin (n + 1)) ℤ} (hu : unimodularUpdate d c B B')
    (hB : B.det ≠ 0) :
    (∀ z, ((∃ y, B.mulVec y = z) ∧ (d : ℤ) ∣ c ⬝ᵥ z) ↔ ∃ y, B'.mulVec y = z) ∧ B'.det ≠ 0 := by
  rcases hu with ⟨hw, rfl⟩ | ⟨_, V, hV, hwV, rfl⟩
  · refine ⟨fun z => ⟨fun h => h.1, fun ⟨y, hy⟩ => ⟨⟨y, hy⟩, ?_⟩⟩, hB⟩
    rw [← hy, Matrix.dotProduct_mulVec]
    exact Finset.dvd_sum fun j _ => dvd_mul_of_dvd_left (hw j) _
  set w := Matrix.vecMul c B
  set s := Finset.univ.gcd w
  set a := (d : ℤ) / (Int.gcd d s : ℤ) with ha
  have hkey := dvd_mul_iff_div_gcd hd s
  have hwy : ∀ y, c ⬝ᵥ (B * V).mulVec y = s * y 0 := fun y => by
    rw [Matrix.dotProduct_mulVec, ← Matrix.vecMul_vecMul, hwV, single_dotProduct]
  have ha0 : a ≠ 0 := by
    intro h0
    have hag : a * (Int.gcd d s : ℤ) = d := Int.ediv_mul_cancel (Int.gcd_dvd_left _ _)
    rw [h0, zero_mul] at hag
    exact hd.ne' (by exact_mod_cast hag.symm)
  refine ⟨fun z => ⟨?_, ?_⟩, ?_⟩
  · rintro ⟨⟨y, rfl⟩, hdz⟩
    set y' := V⁻¹.mulVec y
    have hy : V.mulVec y' = y := by
      rw [Matrix.mulVec_mulVec, Matrix.mul_nonsing_inv _ hV, Matrix.one_mulVec]
    rw [← hy, Matrix.mulVec_mulVec, hwy, hkey] at hdz
    obtain ⟨t, ht⟩ := hdz
    refine ⟨Function.update y' 0 t, ?_⟩
    have hD : (Matrix.diagonal (Function.update 1 0 a)).mulVec (Function.update y' 0 t) = y' := by
      funext k
      rw [Matrix.mulVec_diagonal]
      by_cases hk : k = 0
      · subst hk; simp [ht, ha]
      · simp [hk]
    rw [← Matrix.mulVec_mulVec, hD, ← Matrix.mulVec_mulVec, hy]
  · rintro ⟨y, rfl⟩
    refine ⟨⟨V.mulVec ((Matrix.diagonal (Function.update 1 0 a)).mulVec y), ?_⟩, ?_⟩
    · rw [Matrix.mulVec_mulVec, Matrix.mulVec_mulVec]
    · rw [← Matrix.mulVec_mulVec, hwy, hkey, Matrix.mulVec_diagonal]
      simp only [Function.update_self]
      exact dvd_mul_right _ _
  · rw [Matrix.det_mul, Matrix.det_mul, Matrix.det_diagonal,
      Finset.prod_update_of_mem (Finset.mem_univ 0)]
    simp only [Pi.one_apply, Finset.prod_const_one, mul_one]
    exact mul_ne_zero (mul_ne_zero hB hV.ne_zero) ha0

theorem run_spec (h : ℕ) (δ : ℤ)
    {Bs : ℕ → Matrix (Fin (h + 2)) (Fin (h + 2)) ℤ} (hrun : IsRun r h δ G J Bs) :
    ∀ i ≤ r + 1, (∀ z, (∀ k < i, (dOf r h G J : ℤ) ∣ cRow r h δ G J k ⬝ᵥ z) ↔
      ∃ y, (Bs i).mulVec y = z) ∧ (Bs i).det ≠ 0 := by
  intro i
  induction i with
  | zero =>
    intro _
    rw [hrun.1]
    exact ⟨fun z => ⟨fun _ => ⟨z, by simp⟩, fun _ k hk => absurd hk (Nat.not_lt_zero _)⟩,
      by simp⟩
  | succ i ih =>
    intro hi
    obtain ⟨h1, h2⟩ := ih (by omega)
    obtain ⟨h3, h4⟩ := update_invariant (dOf_pos r h G J) (hrun.2 i (by omega)) h2
    refine ⟨fun z => ?_, h4⟩
    rw [← h3 z, ← h1 z]
    constructor
    · intro hz
      exact ⟨fun k hk => hz k (by omega), hz i (by omega)⟩
    · rintro ⟨hz, hzi⟩ k hk
      rcases Nat.lt_succ_iff_lt_or_eq.mp hk with hk | rfl
      · exact hz k hk
      · exact hzi

theorem basisRun_holds (H : Hyp r F0 G J) (h : ℕ) (δ : ℤ) : basisRun r h δ G J := by
  refine ⟨?_, fun Bs hrun => ?_⟩
  · choose f hf using fun (c : Fin (h + 2) → ℤ) (B : Matrix (Fin (h + 2)) (Fin (h + 2)) ℤ) =>
      update_exists (n := h + 1) (dOf r h G J) c B
    exact ⟨fun i => Nat.rec 1 (fun i Bi => f (cRow r h δ G J i) Bi) i, rfl, fun i _ => hf _ _⟩
  · obtain ⟨h1, h2⟩ := run_spec h δ hrun (r + 1) le_rfl
    exact ⟨fun z => by rw [mem_Lset_iff H, h1], h2⟩

/-! The paid triangular transport -/

theorem fdivTrunc_unique {G : ℤ[X]} (hG0 : G.coeff 0 = 1) {h : ℕ} {P T : ℤ[X]}
    (hT : T.natDegree ≤ h) (hs : X ^ (h + 1) ∣ G * T - P) : fdivTrunc h P G = T := by
  have h1 := fdivTrunc_spec hG0 h P
  have h2 : X ^ (h + 1) ∣ G * (fdivTrunc h P G - T) := by
    have := dvd_sub h1 hs
    convert this using 1
    ring
  have h3 := X_pow_dvd_of_dvd_mul hG0 h2
  have hdeg : (fdivTrunc h P G - T).natDegree ≤ h :=
    (natDegree_sub_le _ _).trans (max_le (natDegree_fdivTrunc_le _ _ _) hT)
  by_contra hne
  have := natDegree_le_of_dvd h3 (sub_ne_zero.mpr hne)
  rw [natDegree_X_pow] at this
  omega

theorem fdivTrunc_jet {G : ℤ[X]} (hG0 : G.coeff 0 = 1) (h : ℕ) (a : ℤ) (P : ℤ[X]) :
    fdivTrunc h (C a * X ^ h - P) G = C a * X ^ h - fdivTrunc h P G := by
  refine fdivTrunc_unique hG0 ((natDegree_sub_le _ _).trans
    (max_le (natDegree_C_mul_X_pow_le _ _) (natDegree_fdivTrunc_le _ _ _))) ?_
  obtain ⟨G1, hG1⟩ : X ∣ G - 1 := by
    rw [X_dvd_iff]; simp [hG0]
  have he : G * (C a * X ^ h - fdivTrunc h P G) - (C a * X ^ h - P) =
      C a * X ^ (h + 1) * G1 - (G * fdivTrunc h P G - P) := by
    rw [pow_succ]; linear_combination (C a * X ^ h) * hG1
  rw [he]
  exact dvd_sub (dvd_mul_of_dvd_left (dvd_mul_left _ _) _) (fdivTrunc_spec hG0 h P)

theorem coeff_fdivTrunc (h : ℕ) (P G : ℤ[X]) {j : ℕ} (hj : j ≤ h) :
    (fdivTrunc h P G).coeff j = ∑ x ∈ Finset.HasAntidiagonal.antidiagonal j,
      P.coeff x.1 * PowerSeries.coeff x.2 (PowerSeries.invOfUnit (G : PowerSeries ℤ) 1) := by
  rw [fdivTrunc, coeff_truncThrough]
  simp only [hj, ↓reduceIte, PowerSeries.coeff_mul, coeff_coe]

theorem abs_coeff_le_hgt (p : ℤ[X]) (i : ℕ) : |p.coeff i| ≤ (hgt p : ℤ) := by
  by_cases hi : i ∈ p.support
  · rw [← Int.natCast_natAbs]
    exact_mod_cast Finset.le_sup (f := fun i => (p.coeff i).natAbs) hi
  · rw [notMem_support_iff.mp hi]; simp

theorem hgt_le_of (p : ℤ[X]) (B : ℤ) (hB : ∀ i, |p.coeff i| ≤ B) : (hgt p : ℤ) ≤ B := by
  have h0 : 0 ≤ B := (abs_nonneg _).trans (hB 0)
  have : hgt p ≤ B.toNat := Finset.sup_le fun i _ => by
    have := hB i
    rw [← Int.natCast_natAbs] at this
    omega
  omega

theorem sum_range_abs_le_wt (p : ℤ[X]) (m : ℕ) :
    ∑ a ∈ Finset.range m, |p.coeff a| ≤ (wt p : ℤ) := by
  unfold wt
  simp only [Nat.cast_sum, Int.natCast_natAbs]
  have h1 : ∑ a ∈ Finset.range m, |p.coeff a| ≤ ∑ a ∈ Finset.range m ∪ p.support, |p.coeff a| :=
    Finset.sum_le_sum_of_subset_of_nonneg Finset.subset_union_left (fun _ _ _ => abs_nonneg _)
  have h2 : ∑ a ∈ p.support, |p.coeff a| = ∑ a ∈ Finset.range m ∪ p.support, |p.coeff a| :=
    Finset.sum_subset Finset.subset_union_right
      (fun a _ ha => by rw [notMem_support_iff.mp ha, abs_zero])
  linarith

theorem abs_coeff_mul_le (G T : ℤ[X]) (B : ℤ) (hB : ∀ i, |T.coeff i| ≤ B) (m : ℕ) :
    |(G * T).coeff m| ≤ (wt G : ℤ) * B := by
  have hB0 : 0 ≤ B := (abs_nonneg _).trans (hB 0)
  rw [coeff_mul]
  calc |∑ x ∈ Finset.HasAntidiagonal.antidiagonal m, G.coeff x.1 * T.coeff x.2|
      ≤ ∑ x ∈ Finset.HasAntidiagonal.antidiagonal m, |G.coeff x.1| * |T.coeff x.2| := by
        refine (Finset.abs_sum_le_sum_abs _ _).trans (le_of_eq ?_)
        simp only [abs_mul]
    _ ≤ ∑ x ∈ Finset.HasAntidiagonal.antidiagonal m, |G.coeff x.1| * B :=
        Finset.sum_le_sum fun x _ => mul_le_mul_of_nonneg_left (hB _) (abs_nonneg _)
    _ = (∑ a ∈ Finset.range (m + 1), |G.coeff a|) * B := by
        rw [← Finset.sum_mul, Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk]
    _ ≤ (wt G : ℤ) * B := mul_le_mul_of_nonneg_right (sum_range_abs_le_wt G _) hB0

theorem abs_coeff_fdivTrunc_le (h : ℕ) (P G : ℤ[X]) {j : ℕ} (hj : j ≤ h) :
    |(fdivTrunc h P G).coeff j| ≤ (hgt P : ℤ) * (invWeight h G : ℤ) := by
  set g := PowerSeries.invOfUnit (G : PowerSeries ℤ) 1
  rw [coeff_fdivTrunc h P G hj]
  calc |∑ x ∈ Finset.HasAntidiagonal.antidiagonal j, P.coeff x.1 * PowerSeries.coeff x.2 g|
      ≤ ∑ x ∈ Finset.HasAntidiagonal.antidiagonal j, |P.coeff x.1| * |PowerSeries.coeff x.2 g| := by
        refine (Finset.abs_sum_le_sum_abs _ _).trans (le_of_eq ?_)
        simp only [abs_mul]
    _ ≤ ∑ x ∈ Finset.HasAntidiagonal.antidiagonal j, (hgt P : ℤ) * |PowerSeries.coeff x.2 g| :=
        Finset.sum_le_sum fun x _ => mul_le_mul_of_nonneg_right (abs_coeff_le_hgt _ _) (abs_nonneg _)
    _ = (hgt P : ℤ) * ∑ b ∈ Finset.range (j + 1), |PowerSeries.coeff b g| := by
        rw [← Finset.mul_sum]
        congr 1
        rw [← Finset.Nat.sum_antidiagonal_swap]
        exact Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk (fun x => |PowerSeries.coeff x.1 g|) j
    _ ≤ (hgt P : ℤ) * (invWeight h G : ℤ) := by
        refine mul_le_mul_of_nonneg_left ?_ (by positivity)
        unfold invWeight
        simp only [Nat.cast_sum, Int.natCast_natAbs]
        exact Finset.sum_le_sum_of_subset_of_nonneg (Finset.range_subset_range.mpr (by omega))
          (fun _ _ _ => abs_nonneg _)

theorem transport_holds (H : Hyp r F0 G J) {h : ℕ} (hh : h + 1 ≤ r) (δ : ℤ) :
    transport r h δ F0 G := by
  intro Qs δ0 hQs _ hdiv
  set ε := δ0 / δ
  set k := Qs.coeff 0
  have hεδ : δ * ε = δ0 := Int.mul_ediv_cancel' hdiv
  set T := fdivTrunc h (C (ε * k) * X ^ h - Qs) G with hT
  have hTe : T = C (ε * k) * X ^ h - fdivTrunc h Qs G := fdivTrunc_jet H.hG0 h _ _
  have hQh : Qtrans h G Qs ε = Qs + G * T := rfl
  have hTd : T.natDegree ≤ h := natDegree_fdivTrunc_le _ _ _
  refine ⟨?_, ?_, ?_⟩
  · obtain ⟨hQsd, Ps, hPs, hds⟩ := (mem_kernelSet_iff r 0 δ0 F0 Qs).mp hQs
    rw [Nat.sub_zero] at hds
    rw [mem_kernelSet_iff, hQh]
    have hGT : (G * T).natDegree ≤ 2 * r := natDegree_mul_le.trans (by rw [H.hG]; omega)
    refine ⟨(natDegree_add_le _ _).trans (max_le hQsd hGT), Ps + T * J,
      (natDegree_add_le _ _).trans (max_le hPs (natDegree_mul_le.trans (by have := H.hJ; omega))), ?_⟩
    have hjet : X ^ (h + 1) ∣ Qs + G * T - C (ε * k) * X ^ h := by
      have := fdivTrunc_spec H.hG0 h (C (ε * k) * X ^ h - Qs)
      rw [← hT] at this
      convert this using 1
      ring
    have hk : X ∣ Qs - C k := by
      rw [X_dvd_iff, coeff_sub, coeff_C_zero, sub_self]
    have hX : (X : ℤ[X]) ^ (3 * r - h) * X ^ h = X ^ (3 * r) := by
      rw [← pow_add]; congr 1; omega
    have hC : C δ * C (ε * k) = C δ0 * C k := by
      rw [← C_mul, ← C_mul, ← mul_assoc, hεδ]
    have he : (Qs + G * T) * (F0 + C δ * X ^ (3 * r - h)) - (Ps + T * J) =
        (Qs * (F0 + C δ0 * X ^ (3 * r)) - Ps) + T * (G * F0 - J) -
        C δ0 * (X ^ (3 * r) * (Qs - C k)) +
        C δ * (X ^ (3 * r - h) * (Qs + G * T - C (ε * k) * X ^ h)) := by
      linear_combination (C δ * C (ε * k)) * hX + X ^ (3 * r) * hC
    rw [he]
    have hN : 3 * r + 1 = (3 * r - h) + (h + 1) := by omega
    refine dvd_add (dvd_sub (dvd_add hds (dvd_mul_of_dvd_right H.hGF _))
      (dvd_mul_of_dvd_right ?_ _)) (dvd_mul_of_dvd_right ?_ _)
    · rw [pow_succ]; exact mul_dvd_mul_left _ hk
    · rw [hN, pow_add]; exact mul_dvd_mul_left _ hjet
  · rw [hQh, eval_add, eval_mul, H.hG1, zero_mul, add_zero]
  · have hk : |k| ≤ (hgt Qs : ℤ) := abs_coeff_le_hgt Qs 0
    have hI0 : (0 : ℤ) ≤ invWeight h G := by positivity
    have hH0 : (0 : ℤ) ≤ hgt Qs := by positivity
    have hTb : ∀ i, |T.coeff i| ≤ (hgt Qs : ℤ) * (|ε| + (invWeight h G : ℤ)) := by
      intro i
      by_cases hi : i ≤ h
      · rw [hTe, coeff_sub, coeff_C_mul_X_pow]
        have h2 := abs_coeff_fdivTrunc_le h Qs G hi
        have h3 : |(if i = h then ε * k else 0)| ≤ |ε| * (hgt Qs : ℤ) := by
          split_ifs
          · rw [abs_mul]; exact mul_le_mul_of_nonneg_left hk (abs_nonneg _)
          · rw [abs_zero]; positivity
        calc _ ≤ |(if i = h then ε * k else 0)| + |(fdivTrunc h Qs G).coeff i| := abs_sub _ _
          _ ≤ _ := by nlinarith
      · rw [coeff_eq_zero_of_natDegree_lt (by omega), abs_zero]
        positivity
    refine hgt_le_of _ _ fun i => ?_
    rw [hQh, coeff_add]
    have h1 := abs_coeff_le_hgt Qs i
    have h2 := abs_coeff_mul_le G T _ hTb i
    calc _ ≤ |Qs.coeff i| + |(G * T).coeff i| := abs_add_le _ _
      _ ≤ _ := by nlinarith

/-! The claim -/

theorem claim : statement := by
  intro r F0 G J hr _ hG hG0 hl hG1 hJ hc hGF
  have H : Hyp r F0 G J := ⟨hr, hG, hG0, hl, hG1, hJ, hc, hGF⟩
  refine ⟨fun h h' hh hh' => dOf_indep H hh hh', fun h hh δ _ => ?_⟩
  have hh1 : h + 1 ≤ r := by omega
  refine ⟨dOf_pos r h G J, ?_, ?_, fullRank_holds H h δ, ?_, basisRun_holds H h δ,
    transport_holds H hh1 δ⟩
  · intro Q hQ
    obtain ⟨z, hz, S, hS, hQe⟩ := decompose H hh1 hQ
    refine ⟨(z, S), ⟨hz, hS, hQe⟩, ?_⟩
    rintro ⟨z', S'⟩ ⟨hz', _, hQe'⟩
    obtain ⟨h1, h2⟩ := decompose_unique H hz' hz (hQe'.symm.trans hQe)
    exact Prod.ext h1 h2
  · intro z hz S hS
    exact add_mem_kernelSet (Qz_mem H hh1 hz) (shift_mem H hh1 δ hS)
  · intro z hz
    exact ⟨natDegree_Qz_le H h δ z, character_Qz H hh1 hz⟩

end Collatz.L949
