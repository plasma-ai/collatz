/-
Collatz/G0Cycles/L11683_OddPhaseAdmissionIdeal/Proof.lean -- proof of
claim L11683.

Wiki claim: wiki/theory/g0_cycles/L11683_odd_phase_admission_ideal (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Front recursion `wordRho (a :: t) = 3 ^ |t| + 2 ^ a * wordRho t`, and
  the rotation recurrence `2 ^ a * rho(t ++ [a]) = 3 * rho(a :: t) + D`
  (`wordRho_rotate_one`), so `2 ^ a_i C_(i+1) = 3 C_i + D`.
* Parity and 3-adic legs: for step words, `rho` is odd and prime to
  three, `D` is prime to six (`wordRho_odd`, `wordRho_not_three_dvd`,
  `wordDenom_coprime_six`), and they hold at every rotation.
* The recurrence makes `gcd(D, C_i)` independent of `i`
  (`gcd_denom_phase_succ`, `gcd_denom_phase`), and `gcd(C_0, C_1)`
  equal to it (`gcd_phase_zero_one`).
* An odd coefficient sum makes `N` odd, so nonzero
  (`phaseCombination_odd`); a divisor of `N` prime to six divides
  `core6 N`, so is at most it (`le_core6_of_dvd`). With `D | C_0`
  propagated to every phase this gives the admission leg and, with
  `g | C_i` for all `i`, the lower bound `g <= core6 N`.
* The optimum is attained by the Bezout combination of `C_0, C_1`
  (odd coefficient sum by parity), and by `c = 1` for `K = 1`.
-/
import Mathlib
import Collatz.G0Cycles.L11683_OddPhaseAdmissionIdeal.Statement

namespace Collatz.L11683

theorem wordRho_cons (a : ℕ) (t : List ℕ) :
    wordRho (a :: t) = 3 ^ t.length + 2 ^ a * wordRho t := by
  unfold wordRho
  rw [List.length_cons, Finset.sum_range_succ', Finset.mul_sum]
  simp only [List.take_zero, List.sum_nil, pow_zero, mul_one, List.take_succ_cons,
    List.sum_cons, Nat.add_sub_cancel, Nat.sub_zero]
  rw [add_comm]
  congr 1
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [show t.length - (i + 1) = t.length - 1 - i by omega, pow_add]
  ring

theorem wordRho_append_singleton (t : List ℕ) (a : ℕ) :
    wordRho (t ++ [a]) = 3 * wordRho t + 2 ^ t.sum := by
  induction t with
  | nil => simp [wordRho]
  | cons b t ih =>
    rw [List.cons_append, wordRho_cons, wordRho_cons, ih, List.length_append,
      List.length_singleton, List.sum_cons, pow_add]
    ring

theorem wordRho_rotate_one (a : ℕ) (t : List ℕ) :
    2 ^ a * wordRho ((a :: t).rotate 1) = 3 * wordRho (a :: t) + wordDenom (a :: t) := by
  rw [List.rotate_cons_succ, List.rotate_zero, wordRho_append_singleton, wordRho_cons]
  unfold wordDenom
  simp only [List.sum_cons, List.length_cons, pow_add, pow_succ]
  ring

theorem wordDenom_rotate (w : List ℕ) (i : ℕ) : wordDenom (w.rotate i) = wordDenom w := by
  unfold wordDenom
  rw [(List.rotate_perm w i).sum_eq, List.length_rotate]

theorem wordRho_odd {w : List ℕ} (hne : w ≠ []) (hpos : ∀ a ∈ w, 1 ≤ a) :
    Odd (wordRho w) := by
  cases w with
  | nil => exact absurd rfl hne
  | cons a t =>
    rw [wordRho_cons]
    have ha : Even (2 ^ a * wordRho t) :=
      (even_two.pow_of_ne_zero (by have := hpos a (by simp); omega) :
        Even ((2 : ℤ) ^ a)).mul_right _
    exact (Odd.pow (by decide : Odd (3 : ℤ))).add_even ha

theorem wordRho_not_three_dvd {w : List ℕ} (hne : w ≠ []) (hpos : ∀ a ∈ w, 1 ≤ a) :
    ¬ (3 : ℤ) ∣ wordRho w := by
  induction w with
  | nil => exact absurd rfl hne
  | cons a t ih =>
    rw [wordRho_cons]
    cases t with
    | nil => simp [wordRho]
    | cons b s =>
      intro h
      have h3 : (3 : ℤ) ∣ 3 ^ (b :: s).length :=
        dvd_pow_self 3 (by simp)
      have h2 : (3 : ℤ) ∣ 2 ^ a * wordRho (b :: s) := (dvd_add_right h3).mp h
      have hc : IsCoprime (3 : ℤ) (2 ^ a) :=
        (by norm_num : IsCoprime (3 : ℤ) 2).pow_right
      exact ih (by simp) (fun x hx => hpos x (by simp [hx])) (hc.dvd_of_dvd_mul_left h2)

theorem sum_pos {w : List ℕ} (hne : w ≠ []) (hpos : ∀ a ∈ w, 1 ≤ a) : 1 ≤ w.sum := by
  cases w with
  | nil => exact absurd rfl hne
  | cons a t =>
    have := hpos a (by simp)
    simp only [List.sum_cons]
    omega

theorem wordDenom_odd {w : List ℕ} (hne : w ≠ []) (hpos : ∀ a ∈ w, 1 ≤ a) :
    Odd (wordDenom w) := by
  unfold wordDenom
  have h2 : Even ((2 : ℤ) ^ w.sum) :=
    even_two.pow_of_ne_zero (by have := sum_pos hne hpos; omega)
  exact h2.sub_odd (Odd.pow (by decide : Odd (3 : ℤ)))

theorem wordDenom_not_three_dvd {w : List ℕ} (hne : w ≠ []) :
    ¬ (3 : ℤ) ∣ wordDenom w := by
  unfold wordDenom
  intro h
  have h3 : (3 : ℤ) ∣ 3 ^ w.length := dvd_pow_self 3 (by simpa using hne)
  have h2 : (3 : ℤ) ∣ 2 ^ w.sum := by
    simpa using dvd_add h h3
  have := (Int.prime_three.dvd_of_dvd_pow h2)
  omega

theorem rotate_ne_nil {w : List ℕ} (hne : w ≠ []) (i : ℕ) : w.rotate i ≠ [] := by
  intro h
  exact hne (List.rotate_eq_nil_iff.mp h)

theorem rotate_pos {w : List ℕ} (hpos : ∀ a ∈ w, 1 ≤ a) (i : ℕ) :
    ∀ a ∈ w.rotate i, 1 ≤ a :=
  fun a ha => hpos a ((List.rotate_perm w i).subset ha)

theorem phaseNumerator_odd {w : List ℕ} (hne : w ≠ []) (hpos : ∀ a ∈ w, 1 ≤ a) (i : ℕ) :
    Odd (phaseNumerator w i) :=
  wordRho_odd (rotate_ne_nil hne i) (rotate_pos hpos i)

theorem phaseNumerator_not_three_dvd {w : List ℕ} (hne : w ≠ []) (hpos : ∀ a ∈ w, 1 ≤ a)
    (i : ℕ) : ¬ (3 : ℤ) ∣ phaseNumerator w i :=
  wordRho_not_three_dvd (rotate_ne_nil hne i) (rotate_pos hpos i)

/-- The phase recurrence `2 ^ a_i C_(i+1) = 3 C_i + D`. -/
theorem phase_recurrence {w : List ℕ} (hne : w ≠ []) (hpos : ∀ a ∈ w, 1 ≤ a) (i : ℕ) :
    ∃ a : ℕ, 1 ≤ a ∧ 2 ^ a * phaseNumerator w (i + 1) =
      3 * phaseNumerator w i + wordDenom w := by
  have hr := rotate_ne_nil hne i
  have hp := rotate_pos hpos i
  generalize hl : w.rotate i = l at hr hp
  cases l with
  | nil => exact absurd rfl hr
  | cons a t =>
    refine ⟨a, hp a (by simp), ?_⟩
    have h1 : phaseNumerator w (i + 1) = wordRho ((a :: t).rotate 1) := by
      unfold phaseNumerator
      rw [← hl, List.rotate_rotate]
    have h0 : phaseNumerator w i = wordRho (a :: t) := by
      unfold phaseNumerator
      rw [hl]
    have hd : wordDenom w = wordDenom (a :: t) := by
      rw [← hl, wordDenom_rotate]
    rw [h1, h0, hd]
    exact wordRho_rotate_one a t

theorem gcd_eq_of_common_divisors {x y z : ℤ}
    (h : ∀ d : ℤ, d ∣ x → (d ∣ y ↔ d ∣ z)) : Int.gcd x y = Int.gcd x z := by
  exact Nat.dvd_antisymm
    (Int.dvd_gcd (Int.gcd_dvd_left x y) ((h _ (Int.gcd_dvd_left x y)).mp (Int.gcd_dvd_right x y)))
    (Int.dvd_gcd (Int.gcd_dvd_left x z) ((h _ (Int.gcd_dvd_left x z)).mpr (Int.gcd_dvd_right x z)))

theorem isCoprime_two_of_odd {n : ℤ} (h : Odd n) : IsCoprime n 2 := by
  obtain ⟨k, hk⟩ := h
  exact ⟨1, -k, by rw [hk]; ring⟩

theorem isCoprime_three_of_not_dvd {n : ℤ} (h : ¬ (3 : ℤ) ∣ n) : IsCoprime n 3 :=
  (Int.prime_three.irreducible.coprime_iff_not_dvd.mpr h).symm

/-- A common divisor with `D` is prime to every power of two. -/
theorem isCoprime_two_pow_of_dvd_denom {w : List ℕ} (hne : w ≠ []) (hpos : ∀ a ∈ w, 1 ≤ a)
    {d : ℤ} (hd : d ∣ wordDenom w) (a : ℕ) : IsCoprime d (2 ^ a) :=
  (((isCoprime_two_of_odd (wordDenom_odd hne hpos)).of_isCoprime_of_dvd_left hd)).pow_right

/-- A common divisor with `D` is prime to three. -/
theorem isCoprime_three_of_dvd_denom {w : List ℕ} (hne : w ≠ [])
    {d : ℤ} (hd : d ∣ wordDenom w) : IsCoprime d 3 :=
  (isCoprime_three_of_not_dvd (wordDenom_not_three_dvd hne)).of_isCoprime_of_dvd_left hd

theorem gcd_denom_phase_succ {w : List ℕ} (hne : w ≠ []) (hpos : ∀ a ∈ w, 1 ≤ a) (i : ℕ) :
    Int.gcd (wordDenom w) (phaseNumerator w (i + 1)) =
      Int.gcd (wordDenom w) (phaseNumerator w i) := by
  obtain ⟨a, -, hrec⟩ := phase_recurrence hne hpos i
  refine gcd_eq_of_common_divisors fun d hd => ?_
  have h2 := isCoprime_two_pow_of_dvd_denom hne hpos hd a
  have h3 := isCoprime_three_of_dvd_denom hne hd
  constructor
  · intro h1
    have : d ∣ 3 * phaseNumerator w i := by
      have h := dvd_sub (dvd_mul_of_dvd_right h1 (2 ^ a)) hd
      rwa [hrec, add_sub_cancel_right] at h
    exact h3.dvd_of_dvd_mul_left this
  · intro h0
    have : d ∣ 2 ^ a * phaseNumerator w (i + 1) := by
      rw [hrec]
      exact dvd_add (dvd_mul_of_dvd_right h0 3) hd
    exact h2.dvd_of_dvd_mul_left this

theorem gcd_denom_phase {w : List ℕ} (hne : w ≠ []) (hpos : ∀ a ∈ w, 1 ≤ a) (i : ℕ) :
    Int.gcd (wordDenom w) (phaseNumerator w i) =
      Int.gcd (wordDenom w) (phaseNumerator w 0) := by
  induction i with
  | zero => rfl
  | succ i ih => rw [gcd_denom_phase_succ hne hpos, ih]

theorem gcd_phase_zero_one {w : List ℕ} (hne : w ≠ []) (hpos : ∀ a ∈ w, 1 ≤ a) :
    Int.gcd (phaseNumerator w 0) (phaseNumerator w 1) =
      Int.gcd (wordDenom w) (phaseNumerator w 0) := by
  obtain ⟨a, -, hrec⟩ := phase_recurrence hne hpos 0
  rw [Int.gcd_comm (wordDenom w)]
  refine gcd_eq_of_common_divisors fun d hd => ?_
  constructor
  · intro h1
    have h := dvd_sub (dvd_mul_of_dvd_right h1 (2 ^ a)) (dvd_mul_of_dvd_right hd 3)
    rwa [hrec, add_sub_cancel_left] at h
  · intro h0
    have h2 := isCoprime_two_pow_of_dvd_denom hne hpos h0 a
    have : d ∣ 2 ^ a * phaseNumerator w 1 := by
      rw [hrec]
      exact dvd_add (dvd_mul_of_dvd_right hd 3) h0
    exact h2.dvd_of_dvd_mul_left this

theorem denom_dvd_phase_succ {w : List ℕ} (hne : w ≠ []) (hpos : ∀ a ∈ w, 1 ≤ a) (i : ℕ)
    (h : wordDenom w ∣ phaseNumerator w i) : wordDenom w ∣ phaseNumerator w (i + 1) := by
  obtain ⟨a, -, hrec⟩ := phase_recurrence hne hpos i
  have h2 := isCoprime_two_pow_of_dvd_denom hne hpos (dvd_refl (wordDenom w)) a
  have : wordDenom w ∣ 2 ^ a * phaseNumerator w (i + 1) := by
    rw [hrec]
    exact dvd_add (dvd_mul_of_dvd_right h 3) (dvd_refl _)
  exact h2.dvd_of_dvd_mul_left this

theorem denom_dvd_phase {w : List ℕ} (hne : w ≠ []) (hpos : ∀ a ∈ w, 1 ≤ a)
    (h : wordDenom w ∣ phaseNumerator w 0) (i : ℕ) : wordDenom w ∣ phaseNumerator w i := by
  induction i with
  | zero => exact h
  | succ i ih => exact denom_dvd_phase_succ hne hpos i ih

theorem dvd_phaseCombination {w : List ℕ} {d : ℤ} (h : ∀ i, d ∣ phaseNumerator w i)
    (c : ℕ → ℤ) : d ∣ phaseCombination w c :=
  Finset.dvd_sum fun i _ => dvd_mul_of_dvd_right (h i) _

theorem phaseCombination_odd {w : List ℕ} (hne : w ≠ []) (hpos : ∀ a ∈ w, 1 ≤ a)
    (c : ℕ → ℤ) (hc : Odd (∑ i ∈ Finset.range w.length, c i)) :
    Odd (phaseCombination w c) := by
  have h : (2 : ℤ) ∣ phaseCombination w c - ∑ i ∈ Finset.range w.length, c i := by
    unfold phaseCombination
    rw [← Finset.sum_sub_distrib]
    refine Finset.dvd_sum fun i _ => ?_
    obtain ⟨k, hk⟩ := phaseNumerator_odd hne hpos i
    exact ⟨c i * k, by rw [← mul_sub_one, hk]; ring⟩
  have h2 : phaseCombination w c = (phaseCombination w c - ∑ i ∈ Finset.range w.length, c i) +
      ∑ i ∈ Finset.range w.length, c i := by ring
  rw [h2]
  exact (even_iff_two_dvd.mpr h).add_odd hc

theorem coprime_six_natAbs {x : ℤ} (h2 : Odd x) (h3 : ¬ (3 : ℤ) ∣ x) :
    Nat.Coprime x.natAbs 6 := by
  have c2 : Nat.Coprime x.natAbs 2 := by
    rw [Nat.coprime_comm, Nat.Prime.coprime_iff_not_dvd Nat.prime_two]
    intro h
    have : (2 : ℤ) ∣ x := by exact_mod_cast Int.natCast_dvd.mpr h
    exact (Int.not_even_iff_odd.mpr h2) (even_iff_two_dvd.mpr this)
  have c3 : Nat.Coprime x.natAbs 3 := by
    rw [Nat.coprime_comm, Nat.Prime.coprime_iff_not_dvd Nat.prime_three]
    intro h
    exact h3 (by exact_mod_cast Int.natCast_dvd.mpr h)
  exact Nat.Coprime.mul_right c2 c3

theorem le_core6_of_dvd {d : ℕ} (hd : Nat.Coprime d 6) {N : ℤ} (hN : N ≠ 0)
    (hdN : (d : ℤ) ∣ N) : d ≤ core6 N := by
  have hn : N.natAbs ≠ 0 := Int.natAbs_ne_zero.mpr hN
  have c2 : Nat.Coprime d 2 := Nat.Coprime.coprime_dvd_right (by norm_num) hd
  have c3 : Nat.Coprime d 3 := Nat.Coprime.coprime_dvd_right (by norm_num) hd
  have hdiv : 2 ^ N.natAbs.factorization 2 * 3 ^ N.natAbs.factorization 3 ∣ N.natAbs :=
    Nat.Coprime.mul_dvd_of_dvd_of_dvd
      (Nat.Coprime.pow _ _ (by norm_num))
      (Nat.ordProj_dvd N.natAbs 2) (Nat.ordProj_dvd N.natAbs 3)
  have hmul : (2 ^ N.natAbs.factorization 2 * 3 ^ N.natAbs.factorization 3) * core6 N =
      N.natAbs := Nat.mul_div_cancel' hdiv
  have hdn : d ∣ N.natAbs := Int.natCast_dvd.mp hdN
  have hcop : Nat.Coprime d (2 ^ N.natAbs.factorization 2 * 3 ^ N.natAbs.factorization 3) :=
    Nat.Coprime.mul_right (c2.pow_right _) (c3.pow_right _)
  have hdc : d ∣ core6 N := by
    rw [← hmul] at hdn
    exact hcop.dvd_of_dvd_mul_left hdn
  have hpos : 0 < core6 N := by
    rcases Nat.eq_zero_or_pos (core6 N) with h | h
    · rw [h, mul_zero] at hmul
      exact absurd hmul.symm hn
    · exact h
  exact Nat.le_of_dvd hpos hdc

theorem core6_natCast {g : ℕ} (hg : Nat.Coprime g 6) : core6 (g : ℤ) = g := by
  have c2 : ¬ 2 ∣ g := fun h => by
    have := Nat.dvd_gcd h (by norm_num : 2 ∣ 6)
    rw [hg] at this
    omega
  have c3 : ¬ 3 ∣ g := fun h => by
    have := Nat.dvd_gcd h (by norm_num : 3 ∣ 6)
    rw [hg] at this
    omega
  unfold core6
  rw [Int.natAbs_natCast, Nat.factorization_eq_zero_of_not_dvd c2,
    Nat.factorization_eq_zero_of_not_dvd c3]
  simp

theorem phaseCombination_ne_zero {w : List ℕ} (hne : w ≠ []) (hpos : ∀ a ∈ w, 1 ≤ a)
    (c : ℕ → ℤ) (hc : Odd (∑ i ∈ Finset.range w.length, c i)) :
    phaseCombination w c ≠ 0 := by
  intro h
  have := phaseCombination_odd hne hpos c hc
  rw [h] at this
  exact absurd this (by decide)

/-- The Bezout combination of the phases `C_0, C_1` attains `g` when `K ≥ 2`. -/
theorem exists_bezout_combination {w : List ℕ} (hne : w ≠ []) (hpos : ∀ a ∈ w, 1 ≤ a)
    (hg : Odd (Int.gcd (wordDenom w) (phaseNumerator w 0) : ℤ)) (m : ℕ)
    (hm : w.length = m + 2) :
    ∃ c : ℕ → ℤ, Odd (∑ i ∈ Finset.range w.length, c i) ∧
      phaseCombination w c = (Int.gcd (wordDenom w) (phaseNumerator w 0) : ℤ) := by
  have hb := Int.gcd_eq_gcd_ab (phaseNumerator w 0) (phaseNumerator w 1)
  rw [gcd_phase_zero_one hne hpos] at hb
  set u := Int.gcdA (phaseNumerator w 0) (phaseNumerator w 1)
  set v := Int.gcdB (phaseNumerator w 0) (phaseNumerator w 1)
  refine ⟨fun i => if i = 0 then u else if i = 1 then v else 0, ?_, ?_⟩
  · have huv : Odd (u + v) := by
      obtain ⟨a, ha⟩ := phaseNumerator_odd hne hpos 0
      obtain ⟨b, hb'⟩ := phaseNumerator_odd hne hpos 1
      have h : u + v = (Int.gcd (wordDenom w) (phaseNumerator w 0) : ℤ) -
          2 * (a * u + b * v) := by
        rw [hb, ha, hb']
        ring
      rw [h]
      exact hg.sub_even (even_two_mul _)
    rw [hm]
    simp only [Finset.sum_range_succ']
    simp
    rwa [add_comm]
  · unfold phaseCombination
    rw [hm]
    simp [Finset.sum_range_succ', hb]
    ring

theorem claim : statement := by
  intro w hne hpos hD
  have hDo := wordDenom_odd hne hpos
  have hD3 := wordDenom_not_three_dvd hne
  have hDc := coprime_six_natAbs hDo hD3
  have hgD : ((Int.gcd (wordDenom w) (phaseNumerator w 0) : ℕ) : ℤ) ∣ wordDenom w :=
    Int.gcd_dvd_left _ _
  have hgC : ∀ i, ((Int.gcd (wordDenom w) (phaseNumerator w 0) : ℕ) : ℤ) ∣
      phaseNumerator w i := fun i => by
    rw [← gcd_denom_phase hne hpos i]
    exact Int.gcd_dvd_right _ _
  have hgc : Nat.Coprime (Int.gcd (wordDenom w) (phaseNumerator w 0)) 6 :=
    Nat.Coprime.coprime_dvd_left (Int.natCast_dvd.mp hgD) hDc
  have hodd : ∀ c : ℕ → ℤ, Odd (∑ i ∈ Finset.range w.length, c i) →
      Odd (phaseCombination w c) ∧ phaseCombination w c ≠ 0 := fun c hc =>
    ⟨phaseCombination_odd hne hpos c hc, phaseCombination_ne_zero hne hpos c hc⟩
  refine ⟨hodd, fun hdiv c hc => ?_, ?_, ?_⟩
  · have hN : wordDenom w ∣ phaseCombination w c :=
      dvd_phaseCombination (denom_dvd_phase hne hpos hdiv) c
    refine ⟨hN, ?_⟩
    have hle := le_core6_of_dvd hDc (phaseCombination_ne_zero hne hpos c hc)
      (by rwa [Int.natAbs_dvd] )
    have : ((wordDenom w).natAbs : ℤ) = wordDenom w := Int.natAbs_of_nonneg hD.le
    rw [← this]
    exact_mod_cast hle
  · -- the minimum is attained
    have hgo : Odd (Int.gcd (wordDenom w) (phaseNumerator w 0) : ℤ) := by
      have h2 : ¬ 2 ∣ Int.gcd (wordDenom w) (phaseNumerator w 0) := fun h => by
        have := Nat.dvd_gcd h (by norm_num : 2 ∣ 6)
        rw [hgc] at this
        omega
      exact Int.odd_coe_nat _ |>.mpr (Nat.odd_iff.mpr (by omega))
    have hatt : ∃ c : ℕ → ℤ, Odd (∑ i ∈ Finset.range w.length, c i) ∧
        phaseCombination w c = (Int.gcd (wordDenom w) (phaseNumerator w 0) : ℤ) := by
      have hlen0 : 0 < w.length := List.length_pos_iff.mpr hne
      by_cases h1 : w.length = 1
      · obtain ⟨a, rfl⟩ : ∃ a, w = [a] := List.length_eq_one_iff.mp h1
        refine ⟨fun _ => 1, by simp, ?_⟩
        simp [phaseCombination, phaseNumerator, wordRho]
      · exact exists_bezout_combination hne hpos hgo (w.length - 2) (by omega)
    obtain ⟨c, hc, hcN⟩ := hatt
    refine ⟨c, hc, ?_⟩
    rw [hcN, core6_natCast hgc]
  · rintro m ⟨c, hc, rfl⟩
    exact le_core6_of_dvd hgc (phaseCombination_ne_zero hne hpos c hc)
      (dvd_phaseCombination hgC c)

end Collatz.L11683
