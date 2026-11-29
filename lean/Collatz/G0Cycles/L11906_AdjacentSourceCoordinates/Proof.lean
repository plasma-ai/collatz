/-
Collatz/G0Cycles/L11906_AdjacentSourceCoordinates/Proof.lean -- proof of
claim L11906.

Wiki claim: wiki/theory/g0_cycles/shifted_gcd/L11906_adjacent_source_coordinates
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Local rationals: `Lp n y` says the reduced denominator of `y` is prime to
  `n`; it is closed under sums, products and division by integers prime to
  `n`, and `Lp 6` of a quotient by `2^a 3^b` is the integrality at two and
  three that the card uses throughout.
* Word algebra: the append recursion gives the concatenation laws of
  `(P, Q, S)`, `P = 3^(sum r)`, `Q = 2^(sum s)`, and for a nonempty word
  `D = Q - P` is prime to six, `closedPhase` satisfies the one-step rotation
  relation (`closedPhase_snoc`), `closedPhase ≡ C` modulo `3^266`, and its
  dyadic valuation is exactly that of its input letter.
* Itineraries: the phase values of a periodic itinerary follow the rotation
  (`phaseVal_succ`) and the denominator is preserved (`den_succ_eq`).
* Full-context CRT: the dyadic residue satisfies the inverted-row congruence
  (`dyad_dvd`), the triadic fold the forward-row congruence
  (`triadStep_dvd`); induction along the future (`dyad_two`) and the past
  (`triad_fold`) shows every compatible rational reference is congruent to
  `rho` modulo `M` two- and three-adically (`ref_six`).
* Claim 1: the coordinates are integral (`refCoord_int`) and (A2) is the
  algebra of the row and the modulus ratio (`A2_alg`, `ctxMod_next`).
* Claim 2: the wrap divisors differ by one letter, so they are coprime
  (`coprime_pair`, `gcd_core`); `lcm_den_eq` turns the integrality of the two
  adjacent coordinates and this coprimality into the lcm of denominators
  (`wrapRef_props`, `adjacent_denominator_lcm`).
* Claim 3: the five-fold scaling is checked residue by residue
  (`dyad_five`, `triad_five`) and the least residue gives `mu`
  (`five_scaling`).
* Claim 4: the wrap coordinate identity (A5) is the polynomial identity
  `A5_alg` after the period-radius context is read off the period word
  (`wrap_coordinate_identity`).
* Claim 5: the scaled coordinates `(Y_(i+1) - Y_i)/(2*3^266)` have
  denominators dividing that of `Y`, and at an A/B turn the two integer
  cofactors `3^r - 2^s` are coprime (`coprime_c`, `scaled_props`,
  `scaled_denominator_lcm`).
-/
import Collatz.G0Cycles.L11906_AdjacentSourceCoordinates.Statement

namespace Collatz.L11906
/-! Local rationals: denominators prime to `n` -/

/-- The rational `y` has denominator prime to `n`. -/
def Lp (n : ℕ) (y : ℚ) : Prop := Nat.Coprime y.den n

theorem Lp.add {n : ℕ} {x y : ℚ} (hx : Lp n x) (hy : Lp n y) : Lp n (x + y) :=
  Nat.Coprime.coprime_dvd_left (Rat.add_den_dvd x y) (Nat.Coprime.mul_left hx hy)

theorem Lp.mul {n : ℕ} {x y : ℚ} (hx : Lp n x) (hy : Lp n y) : Lp n (x * y) :=
  Nat.Coprime.coprime_dvd_left (Rat.mul_den_dvd x y) (Nat.Coprime.mul_left hx hy)

theorem Lp.neg {n : ℕ} {x : ℚ} (hx : Lp n x) : Lp n (-x) := by
  unfold Lp at *; simpa using hx

theorem Lp.sub {n : ℕ} {x y : ℚ} (hx : Lp n x) (hy : Lp n y) : Lp n (x - y) := by
  rw [sub_eq_add_neg]; exact hx.add hy.neg

theorem Lp.intCast (n : ℕ) (z : ℤ) : Lp n (z : ℚ) := by
  unfold Lp; simp

theorem Lp.natCast (n m : ℕ) : Lp n (m : ℚ) := by
  unfold Lp; simp

theorem Lp.zero (n : ℕ) : Lp n 0 := by
  simpa using Lp.natCast n 0

theorem Lp.inv_natCast {n m : ℕ} (h : Nat.Coprime m n) : Lp n ((m : ℚ)⁻¹) := by
  unfold Lp
  rw [Rat.inv_natCast_den]
  split_ifs with h0
  · simp
  · exact h

theorem Lp.div_natCast {n m : ℕ} {x : ℚ} (hx : Lp n x) (h : Nat.Coprime m n) :
    Lp n (x / m) := by
  rw [div_eq_mul_inv]; exact hx.mul (Lp.inv_natCast h)

theorem Lp.mono {n m : ℕ} {x : ℚ} (h : m ∣ n) (hx : Lp n x) : Lp m x :=
  Nat.Coprime.coprime_dvd_right h hx

theorem Lp.of_two_three {x : ℚ} (h2 : Lp 2 x) (h3 : Lp 3 x) : Lp 6 x := by
  unfold Lp at *
  have := Nat.Coprime.mul_right h2 h3
  simpa using this

theorem Lp.two {x : ℚ} (h : Lp 6 x) : Lp 2 x := Lp.mono (by norm_num) h

theorem Lp.three {x : ℚ} (h : Lp 6 x) : Lp 3 x := Lp.mono (by norm_num) h

/-- Integrality from a denominator bound. -/
theorem isInt_of_den_dvd {q : ℚ} {e : ℕ} (h : q.den ∣ e) : ∃ z : ℤ, (e : ℚ) * q = z := by
  obtain ⟨c, hc⟩ := h
  refine ⟨c * q.num, ?_⟩
  rw [hc]
  have := Rat.mul_den_eq_num q
  push_cast
  calc (q.den : ℚ) * c * q = c * (q * q.den) := by ring
    _ = c * q.num := by rw [this]

/-- A denominator bound from integrality. -/
theorem den_dvd_of_isInt {q : ℚ} {e : ℕ} (he : e ≠ 0) (z : ℤ) (h : (e : ℚ) * q = z) :
    q.den ∣ e := by
  have hq : q = (z : ℚ) / e := by
    field_simp; linarith
  have h1 := Rat.den_dvd z (e : ℤ)
  rw [Rat.divInt_eq_div] at h1
  push_cast at h1
  rw [hq]
  exact_mod_cast h1

/-! Word algebra -/

theorem wP_nil : wP [] = 1 := rfl
theorem wQ_nil : wQ [] = 1 := rfl
theorem wS_nil : wS [] = 0 := rfl

theorem pqs_cons_aux (x : Bool) (t : List Bool)
    (ih : ∀ P Q S : ℕ,
      t.foldl pqsStep (P, Q, S) = (P * wP t, Q * wQ t, wP t * S + Q * wS t)) :
    pqs (x :: t) =
      (3 ^ rr x * wP t, 2 ^ ss x * wQ t, wP t * 2 ^ ss x + 2 ^ ss x * wS t) := by
  unfold pqs
  rw [List.foldl_cons]
  have := ih (pqsStep (1, 1, 0) x).1 (pqsStep (1, 1, 0) x).2.1 (pqsStep (1, 1, 0) x).2.2
  simp only [pqsStep] at this ⊢
  rw [this]
  simp only [mul_one, mul_zero, zero_add]

theorem pqs_foldl (w : List Bool) : ∀ P Q S : ℕ,
    w.foldl pqsStep (P, Q, S) = (P * wP w, Q * wQ w, wP w * S + Q * wS w) := by
  induction w with
  | nil => intro P Q S; simp [wP_nil, wQ_nil, wS_nil]
  | cons x t ih =>
    intro P Q S
    have h0 := pqs_cons_aux x t ih
    have hP : wP (x :: t) = 3 ^ rr x * wP t := by
      show (pqs (x :: t)).1 = _; rw [h0]
    have hQ : wQ (x :: t) = 2 ^ ss x * wQ t := by
      show (pqs (x :: t)).2.1 = _; rw [h0]
    have hS : wS (x :: t) = wP t * 2 ^ ss x + 2 ^ ss x * wS t := by
      show (pqs (x :: t)).2.2 = _; rw [h0]
    rw [List.foldl_cons]
    have := ih (pqsStep (P, Q, S) x).1 (pqsStep (P, Q, S) x).2.1 (pqsStep (P, Q, S) x).2.2
    simp only [pqsStep] at this
    rw [hP, hQ, hS]
    simp only [pqsStep]
    rw [this]
    refine Prod.ext (by simp; ring) (Prod.ext (by simp; ring) (by simp; ring))

theorem wP_cons (x : Bool) (t : List Bool) : wP (x :: t) = 3 ^ rr x * wP t := by
  show (pqs (x :: t)).1 = _; rw [pqs_cons_aux x t (pqs_foldl t)]

theorem wQ_cons (x : Bool) (t : List Bool) : wQ (x :: t) = 2 ^ ss x * wQ t := by
  show (pqs (x :: t)).2.1 = _; rw [pqs_cons_aux x t (pqs_foldl t)]

theorem wS_cons (x : Bool) (t : List Bool) :
    wS (x :: t) = 2 ^ ss x * (wP t + wS t) := by
  show (pqs (x :: t)).2.2 = _; rw [pqs_cons_aux x t (pqs_foldl t)]; ring

theorem pqs_append (u v : List Bool) :
    wP (u ++ v) = wP u * wP v ∧ wQ (u ++ v) = wQ u * wQ v ∧
      wS (u ++ v) = wP v * wS u + wQ u * wS v := by
  have h : pqs (u ++ v) = (wP u * wP v, wQ u * wQ v, wP v * wS u + wQ u * wS v) := by
    unfold pqs
    rw [List.foldl_append]
    have : u.foldl pqsStep (1, 1, 0) = (wP u, wQ u, wS u) := rfl
    rw [this, pqs_foldl v]
  exact ⟨congrArg Prod.fst h, congrArg (fun t => t.2.1) h, congrArg (fun t => t.2.2) h⟩

theorem wP_append (u v : List Bool) : wP (u ++ v) = wP u * wP v := (pqs_append u v).1
theorem wQ_append (u v : List Bool) : wQ (u ++ v) = wQ u * wQ v := (pqs_append u v).2.1
theorem wS_append (u v : List Bool) :
    wS (u ++ v) = wP v * wS u + wQ u * wS v := (pqs_append u v).2.2

theorem wP_eq (w : List Bool) : wP w = 3 ^ (w.map rr).sum := by
  induction w with
  | nil => rfl
  | cons x t ih => rw [wP_cons, ih]; simp [pow_add]

theorem wQ_eq (w : List Bool) : wQ w = 2 ^ (w.map ss).sum := by
  induction w with
  | nil => rfl
  | cons x t ih => rw [wQ_cons, ih]; simp [pow_add]

theorem wS_single (x : Bool) : wS [x] = 2 ^ ss x := by
  rw [wS_cons]; simp [wP_nil, wS_nil]

/-- `3^266 ∣ P + S - Q` for every word. -/
theorem three_dvd_PSQ (w : List Bool) :
    ((3 : ℤ) ^ 266) ∣ (wP w : ℤ) + wS w - wQ w := by
  induction w with
  | nil => simp [wP_nil, wQ_nil, wS_nil]
  | cons x t ih =>
    rw [wP_cons, wQ_cons, wS_cons]
    have h1 : ((3 : ℤ) ^ 266) ∣ (3 : ℤ) ^ rr x := pow_dvd_pow 3 (by unfold rr; omega)
    have : (↑(3 ^ rr x * wP t) + ↑(2 ^ ss x * (wP t + wS t)) - ↑(2 ^ ss x * wQ t) : ℤ) =
        (3 : ℤ) ^ rr x * wP t + 2 ^ ss x * ((wP t : ℤ) + wS t - wQ t) := by
      push_cast; ring
    rw [this]
    exact dvd_add (dvd_mul_of_dvd_left h1 _) (dvd_mul_of_dvd_right ih _)

theorem wS_even (x : Bool) (t : List Bool) : 2 ∣ wS (x :: t) := by
  rw [wS_cons]
  exact dvd_mul_of_dvd_left (dvd_pow_self 2 (by unfold ss; omega)) _

theorem wS_two_dvd (t : List Bool) : t ≠ [] → 2 ∣ wS t := by
  intro h
  cases t with
  | nil => exact absurd rfl h
  | cons x t => exact wS_even x t

theorem wP_odd (w : List Bool) : ¬ 2 ∣ wP w := by
  rw [wP_eq]
  intro h
  have := (Nat.Prime.dvd_of_dvd_pow Nat.prime_two h)
  omega

theorem wP_three_dvd (x : Bool) (t : List Bool) : 3 ∣ wP (x :: t) := by
  rw [wP_cons]
  exact dvd_mul_of_dvd_left (dvd_pow_self 3 (by unfold rr; omega)) _

theorem wQ_even (x : Bool) (t : List Bool) : 2 ∣ wQ (x :: t) := by
  rw [wQ_cons]
  exact dvd_mul_of_dvd_left (dvd_pow_self 2 (by unfold ss; omega)) _

theorem wQ_not_three (w : List Bool) : ¬ 3 ∣ wQ w := by
  rw [wQ_eq]
  intro h
  have := (Nat.Prime.dvd_of_dvd_pow Nat.prime_three h)
  omega

theorem wD_odd (x : Bool) (t : List Bool) : ¬ (2 : ℤ) ∣ wD (x :: t) := by
  unfold wD
  intro h
  have h1 : (2 : ℤ) ∣ (wQ (x :: t) : ℤ) := by exact_mod_cast wQ_even x t
  have h2 : (2 : ℤ) ∣ (wP (x :: t) : ℤ) := by
    have := dvd_sub h1 h
    simpa using this
  exact wP_odd _ (by exact_mod_cast h2)

theorem wD_not_three (x : Bool) (t : List Bool) : ¬ (3 : ℤ) ∣ wD (x :: t) := by
  unfold wD
  intro h
  have h1 : (3 : ℤ) ∣ (wP (x :: t) : ℤ) := by exact_mod_cast wP_three_dvd x t
  have h2 : (3 : ℤ) ∣ (wQ (x :: t) : ℤ) := by
    have := dvd_add h h1
    simpa using this
  exact wQ_not_three _ (by exact_mod_cast h2)

theorem wD_ne_zero (x : Bool) (t : List Bool) : wD (x :: t) ≠ 0 := by
  intro h
  exact wD_odd x t (by rw [h]; exact dvd_zero _)

theorem wD_coprime_six (x : Bool) (t : List Bool) : Nat.Coprime (wD (x :: t)).natAbs 6 := by
  have h2 : Nat.Coprime (wD (x :: t)).natAbs 2 := by
    rw [Nat.coprime_comm, Nat.Prime.coprime_iff_not_dvd Nat.prime_two]
    intro h
    exact wD_odd x t (Int.natCast_dvd.mpr h)
  have h3 : Nat.Coprime (wD (x :: t)).natAbs 3 := by
    rw [Nat.coprime_comm, Nat.Prime.coprime_iff_not_dvd Nat.prime_three]
    intro h
    exact wD_not_three x t (Int.natCast_dvd.mpr h)
  have := Nat.Coprime.mul_right h2 h3
  simpa using this

/-! Closed phases of words -/

theorem Lp_intDiv {n : ℕ} (z d : ℤ) (hc : Nat.Coprime d.natAbs n) : Lp n ((z : ℚ) / d) := by
  by_cases hd : d = 0
  · subst hd
    simp only [Int.cast_zero, div_zero]
    exact Lp.zero n
  · have h1 := Rat.den_dvd z d
    rw [Rat.divInt_eq_div] at h1
    unfold Lp
    have h2 : ((z : ℚ) / d).den ∣ d.natAbs := by
      have := Int.natAbs_dvd_natAbs.mpr h1
      simpa using this
    exact Nat.Coprime.coprime_dvd_left h2 hc

theorem wD_cast_cons (x : Bool) (t : List Bool) :
    (wD (x :: t) : ℚ) = 2 ^ ss x * wQ t - 3 ^ rr x * wP t := by
  unfold wD
  rw [wP_cons, wQ_cons]
  push_cast
  ring

theorem closedPhase_cons (C : ℕ) (x : Bool) (t : List Bool) :
    closedPhase C (x :: t) = (C : ℚ) * (2 ^ ss x * (wP t + wS t)) / (wD (x :: t) : ℚ) := by
  unfold closedPhase
  rw [wS_cons]
  push_cast
  ring

theorem closedPhase_snoc (C : ℕ) (x : Bool) (t : List Bool) :
    closedPhase C (t ++ [x]) = step C x (closedPhase C (x :: t)) := by
  have hD : (wD (x :: t) : ℚ) ≠ 0 := by exact_mod_cast wD_ne_zero x t
  have hP1 : wP [x] = 3 ^ rr x := by rw [wP_cons]; simp [wP_nil]
  have hQ1 : wQ [x] = 2 ^ ss x := by rw [wQ_cons]; simp [wQ_nil]
  have hD' : (wD (t ++ [x]) : ℚ) = (wD (x :: t) : ℚ) := by
    unfold wD
    rw [wP_append, wQ_append, hP1, hQ1, wP_cons, wQ_cons]
    push_cast; ring
  unfold closedPhase step
  rw [hD', wS_append, wS_single, hP1, wS_cons]
  have hDeq := wD_cast_cons x t
  generalize (wD (x :: t) : ℚ) = D at *
  push_cast
  field_simp
  rw [hDeq]
  ring

theorem closedPhase_eq_int (C : ℕ) (w : List Bool) :
    closedPhase C w = (((C : ℤ) * wS w : ℤ) : ℚ) / ((wD w : ℤ) : ℚ) := by
  unfold closedPhase; push_cast; rfl

theorem closedPhase_six (C : ℕ) (x : Bool) (t : List Bool) : Lp 6 (closedPhase C (x :: t)) := by
  rw [closedPhase_eq_int]
  exact Lp_intDiv _ _ (wD_coprime_six x t)

theorem closedPhase_three (C : ℕ) (x : Bool) (t : List Bool) :
    Lp 3 ((closedPhase C (x :: t) - C) / 3 ^ 266) := by
  obtain ⟨J, hJ⟩ := three_dvd_PSQ (x :: t)
  have hD : (wD (x :: t) : ℚ) ≠ 0 := by exact_mod_cast wD_ne_zero x t
  have hJ' : ((wP (x :: t) : ℚ) + wS (x :: t) - wQ (x :: t)) = 3 ^ 266 * J := by
    exact_mod_cast hJ
  have hDd : (wD (x :: t) : ℚ) = wQ (x :: t) - wP (x :: t) := by
    unfold wD; push_cast; rfl
  have key : (closedPhase C (x :: t) - C) / 3 ^ 266 =
      (((C : ℤ) * J : ℤ) : ℚ) / ((wD (x :: t) : ℤ) : ℚ) := by
    unfold closedPhase
    generalize (wD (x :: t) : ℚ) = D at *
    push_cast
    field_simp
    rw [hDd]
    linear_combination (C : ℚ) * hJ'
  rw [key]
  exact Lp_intDiv _ _ (Nat.Coprime.coprime_dvd_right (by norm_num) (wD_coprime_six x t))

theorem closedPhase_two (C : ℕ) (hC : Odd C) (x : Bool) (t : List Bool) :
    Lp 2 ((closedPhase C (x :: t) - 2 ^ ss x) / 2 ^ (1 + ss x)) := by
  have hPS : ¬ 2 ∣ (wP t + wS t) := by
    have h1 := wP_odd t
    by_cases ht : t = []
    · subst ht; simp [wP_nil, wS_nil]
    · have := wS_two_dvd t ht; omega
  have hEven : ∃ J : ℤ, (C : ℤ) * ((wP t + wS t : ℕ) : ℤ) - wD (x :: t) = J + J := by
    obtain ⟨c, hc⟩ := hC
    obtain ⟨k, hk⟩ : ∃ k, wP t + wS t = 2 * k + 1 := ⟨(wP t + wS t) / 2, by omega⟩
    have hD := wD_odd x t
    obtain ⟨d, hd⟩ : ∃ d : ℤ, wD (x :: t) = 2 * d + 1 := ⟨wD (x :: t) / 2, by omega⟩
    refine ⟨2 * c * k + c + k - d, ?_⟩
    rw [hk, hc, hd]
    push_cast
    ring
  obtain ⟨J, hJ⟩ := hEven
  have hD : (wD (x :: t) : ℚ) ≠ 0 := by exact_mod_cast wD_ne_zero x t
  have hJ' : (C : ℚ) * (wP t + wS t : ℕ) - (wD (x :: t) : ℚ) = J + J := by exact_mod_cast hJ
  have key : (closedPhase C (x :: t) - 2 ^ ss x) / 2 ^ (1 + ss x) =
      ((J : ℤ) : ℚ) / ((wD (x :: t) : ℤ) : ℚ) := by
    rw [closedPhase_cons]
    generalize (wD (x :: t) : ℚ) = D at *
    push_cast at hJ' ⊢
    field_simp
    linear_combination (2 : ℚ) ^ ss x * hJ'
  rw [key]
  exact Lp_intDiv _ _ (Nat.Coprime.coprime_dvd_right (by norm_num) (wD_coprime_six x t))

/-! Itineraries -/

theorem periodWord_cons (m : ℕ) (g : ℤ → Bool) :
    periodWord (m + 1) g = g 0 :: periodWord m (fun t => g (t + 1)) := by
  unfold periodWord
  rw [List.range_succ_eq_map, List.map_cons, List.map_map]
  simp [Function.comp_def]

theorem periodWord_snoc (m : ℕ) (g : ℤ → Bool) :
    periodWord (m + 1) g = periodWord m g ++ [g m] := by
  unfold periodWord
  rw [List.range_succ, List.map_append]
  simp

theorem phaseVal_cons (C n : ℕ) (u : ℤ → Bool) (hn : 0 < n) (h : ℤ) :
    phaseVal C n u h = closedPhase C (u h :: periodWord (n - 1) (fun t => u (h + 1 + t))) := by
  obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
  unfold phaseVal
  rw [periodWord_cons]
  simp only [add_zero, Nat.add_sub_cancel]
  congr 3
  funext t
  rw [add_assoc, add_comm (t : ℤ) 1]

theorem phaseVal_succ (C n : ℕ) (u : ℤ → Bool) (hu : IsPeriodic n u) (h : ℤ) :
    phaseVal C n u (h + 1) = step C (u h) (phaseVal C n u h) := by
  obtain ⟨hn, hp⟩ := hu
  obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
  rw [phaseVal_cons C (m + 1) u hn h, ← closedPhase_snoc]
  unfold phaseVal
  rw [periodWord_snoc]
  have h1 : u (h + 1 + (m : ℤ)) = u h := by
    have := hp h
    rw [← this]; congr 1; push_cast; ring
  simp only [Nat.add_sub_cancel]
  rw [h1]

theorem phaseVal_six (C n : ℕ) (u : ℤ → Bool) (hn : 0 < n) (h : ℤ) :
    Lp 6 (phaseVal C n u h) := by
  rw [phaseVal_cons C n u hn h]
  exact closedPhase_six _ _ _

theorem phaseVal_three (C n : ℕ) (u : ℤ → Bool) (hn : 0 < n) (h : ℤ) :
    Lp 3 ((phaseVal C n u h - C) / 3 ^ 266) := by
  rw [phaseVal_cons C n u hn h]
  exact closedPhase_three _ _ _

theorem phaseVal_two (C n : ℕ) (hC : Odd C) (u : ℤ → Bool) (hn : 0 < n) (h : ℤ) :
    Lp 2 ((phaseVal C n u h - 2 ^ ss (u h)) / 2 ^ (1 + ss (u h))) := by
  rw [phaseVal_cons C n u hn h]
  exact closedPhase_two C hC _ _

theorem futOf_succ (u : ℤ → Bool) (i : ℤ) (f : ℕ) :
    futOf u i (f + 1) = u i :: futOf u (i + 1) f := by
  unfold futOf
  rw [List.range_succ_eq_map, List.map_cons, List.map_map]
  simp only [Function.comp_def, Nat.cast_zero, add_zero, Nat.succ_eq_add_one,
    Nat.cast_add, Nat.cast_one, List.cons.injEq, true_and]
  apply List.map_congr_left
  intro t _
  congr 1; ring

theorem futOf_snoc (u : ℤ → Bool) (i : ℤ) (f : ℕ) :
    futOf u i (f + 1) = futOf u i f ++ [u (i + f)] := by
  unfold futOf
  rw [List.range_succ, List.map_append]
  simp

theorem length_futOf (u : ℤ → Bool) (i : ℤ) (f : ℕ) : (futOf u i f).length = f := by
  simp [futOf]

theorem length_pastOf (u : ℤ → Bool) (i : ℤ) (p : ℕ) : (pastOf u i p).length = p := by
  simp [pastOf]

theorem pastOf_eq_futOf (u : ℤ → Bool) (i : ℤ) (p : ℕ) :
    pastOf u i p = futOf u (i - p) p := rfl

/-! Dyadic residues -/

theorem dyadMod_cons (x : Bool) (rest : List Bool) :
    dyadMod (x :: rest) = 2 ^ ss x * dyadMod rest := by
  unfold dyadMod
  rw [← pow_add]
  congr 1
  simp only [List.map_cons, List.sum_cons]
  omega

theorem dyadMod_pos (fw : List Bool) : 0 < dyadMod fw := by
  unfold dyadMod; positivity

theorem dyad_single (C : ℕ) (x : Bool) : dyad C [x] = 2 ^ ss x := rfl

theorem dyad_dvd (C : ℕ) (x : Bool) (rest : List Bool) (hr : rest ≠ []) :
    ((dyadMod (x :: rest) : ℕ) : ℤ) ∣
      3 ^ rr x * (dyad C (x :: rest) : ℤ) - 2 ^ ss x * ((dyad C rest : ℤ) - C) := by
  obtain ⟨y, t, rfl⟩ : ∃ y t, rest = y :: t := by
    cases rest with
    | nil => exact absurd rfl hr
    | cons y t => exact ⟨y, t, rfl⟩
  have : NeZero (dyadMod (x :: y :: t)) := ⟨(dyadMod_pos _).ne'⟩
  have hcop : Nat.Coprime (3 ^ rr x) (dyadMod (x :: y :: t)) := by
    unfold dyadMod
    exact Nat.Coprime.pow _ _ (by norm_num)
  have h : (dyad C (x :: y :: t) : ZMod (dyadMod (x :: y :: t))) =
      2 ^ ss x * ((dyad C (y :: t) : ZMod (dyadMod (x :: y :: t))) - C) *
        ((3 : ZMod (dyadMod (x :: y :: t))) ^ rr x)⁻¹ := by
    rw [dyad, ZMod.natCast_zmod_val]
  have h3 : (3 : ZMod (dyadMod (x :: y :: t))) ^ rr x *
      ((3 : ZMod (dyadMod (x :: y :: t))) ^ rr x)⁻¹ = 1 := by
    have := ZMod.coe_mul_inv_eq_one (3 ^ rr x) hcop
    simpa using this
  rw [← ZMod.intCast_zmod_eq_zero_iff_dvd]
  push_cast
  rw [h]
  calc (3 : ZMod (dyadMod (x :: y :: t))) ^ rr x * (2 ^ ss x * (↑(dyad C (y :: t)) - ↑C) *
        ((3 : ZMod (dyadMod (x :: y :: t))) ^ rr x)⁻¹) -
        2 ^ ss x * (↑(dyad C (y :: t)) - ↑C)
      = 2 ^ ss x * (↑(dyad C (y :: t)) - ↑C) *
          ((3 : ZMod (dyadMod (x :: y :: t))) ^ rr x *
            ((3 : ZMod (dyadMod (x :: y :: t))) ^ rr x)⁻¹ - 1) := by ring
    _ = 0 := by rw [h3]; ring

theorem dyad_two (C n : ℕ) (hC : Odd C) (u : ℤ → Bool) (hu : IsPeriodic n u) :
    ∀ (f : ℕ) (i : ℤ), Lp 2 ((phaseVal C n u i - dyad C (futOf u i (f + 1))) /
      dyadMod (futOf u i (f + 1))) := by
  intro f
  induction f with
  | zero =>
    intro i
    have h1 := phaseVal_two C n hC u hu.1 i
    have e1 : futOf u i (0 + 1) = [u i] := by
      rw [futOf_succ]; simp [futOf]
    rw [e1, dyad_single]
    unfold dyadMod
    simpa using h1
  | succ f ih =>
    intro i
    have ih1 := ih (i + 1)
    set rest := futOf u (i + 1) (f + 1) with hrest
    have e1 : futOf u i (f + 1 + 1) = u i :: rest := futOf_succ u i (f + 1)
    have hne : rest ≠ [] := by
      rw [hrest, futOf_succ]; exact List.cons_ne_nil _ _
    rw [e1]
    obtain ⟨m, hm⟩ := dyad_dvd C (u i) rest hne
    rw [dyadMod_cons]
    have hstep := phaseVal_succ C n u hu i
    unfold step at hstep
    set N' := dyadMod rest with hN'
    have hN'pos : (0 : ℚ) < N' := by exact_mod_cast dyadMod_pos rest
    set d0 := dyad C (u i :: rest)
    set d1 := dyad C rest
    set z0 := phaseVal C n u i
    set z1 := phaseVal C n u (i + 1)
    have hm' : (3 : ℚ) ^ rr (u i) * d0 - 2 ^ ss (u i) * ((d1 : ℚ) - C) =
        (2 ^ ss (u i) * N' : ℕ) * m := by
      have := congrArg (fun z : ℤ => (z : ℚ)) hm
      rw [dyadMod_cons] at this
      push_cast at this ⊢
      linarith
    have key : (z0 - d0) / ((2 ^ ss (u i) * N' : ℕ) : ℚ) =
        ((z1 - d1) / N' - m) / (3 : ℚ) ^ rr (u i) := by
      push_cast
      field_simp
      have h2 : (3 : ℚ) ^ rr (u i) * z0 = 2 ^ ss (u i) * (z1 - C) := by
        rw [hstep]; field_simp; ring
      push_cast at hm'
      linear_combination h2 - hm'
    rw [key]
    have h3 : Lp 2 (((z1 - d1) / N' - m)) := ih1.sub (Lp.intCast 2 m)
    have : (3 : ℚ) ^ rr (u i) = ((3 ^ rr (u i) : ℕ) : ℚ) := by push_cast; rfl
    rw [this]
    exact Lp.div_natCast (m := 3 ^ rr (u i)) h3 (Nat.Coprime.pow_left _ (by norm_num))

/-! Triadic residues -/

theorem triadStep_dvd (C t m : ℕ) (x : Bool) (hm : 0 < m) (hc : Nat.Coprime 2 m) :
    ((m * 3 ^ rr x : ℕ) : ℤ) ∣
      2 ^ ss x * ((triadStep C (t, m) x).1 : ℤ) - (3 ^ rr x * t + 2 ^ ss x * C) := by
  have : NeZero (m * 3 ^ rr x) := ⟨(Nat.mul_pos hm (by positivity)).ne'⟩
  have hcop : Nat.Coprime (2 ^ ss x) (m * 3 ^ rr x) :=
    Nat.Coprime.pow_left _ (Nat.Coprime.mul_right hc (Nat.Coprime.pow_right _ (by norm_num)))
  have h : ((triadStep C (t, m) x).1 : ZMod (m * 3 ^ rr x)) =
      (3 : ZMod (m * 3 ^ rr x)) ^ rr x * (t : ZMod (m * 3 ^ rr x)) *
        ((2 : ZMod (m * 3 ^ rr x)) ^ ss x)⁻¹ + C := by
    unfold triadStep
    simp only
    rw [ZMod.natCast_zmod_val]
  have h2 : (2 : ZMod (m * 3 ^ rr x)) ^ ss x * ((2 : ZMod (m * 3 ^ rr x)) ^ ss x)⁻¹ = 1 := by
    have := ZMod.coe_mul_inv_eq_one (2 ^ ss x) hcop
    simpa using this
  rw [← ZMod.intCast_zmod_eq_zero_iff_dvd]
  push_cast
  rw [h]
  calc (2 : ZMod (m * 3 ^ rr x)) ^ ss x * ((3 : ZMod (m * 3 ^ rr x)) ^ rr x * (t : ZMod (m * 3 ^ rr x)) *
        ((2 : ZMod (m * 3 ^ rr x)) ^ ss x)⁻¹ + C) -
        (3 ^ rr x * t + 2 ^ ss x * C)
      = 3 ^ rr x * t * ((2 : ZMod (m * 3 ^ rr x)) ^ ss x *
          ((2 : ZMod (m * 3 ^ rr x)) ^ ss x)⁻¹ - 1) := by ring
    _ = 0 := by rw [h2]; ring

theorem triadStep_snd (C : ℕ) (st : ℕ × ℕ) (x : Bool) :
    (triadStep C st x).2 = st.2 * 3 ^ rr x := rfl

theorem triad_fold (C n : ℕ) (u : ℤ → Bool) (hu : IsPeriodic n u) :
    ∀ (L : ℕ) (i : ℤ) (t m : ℕ), 0 < m → Nat.Coprime 2 m →
      Lp 3 ((phaseVal C n u i - t) / m) →
      ((futOf u i L).foldl (triadStep C) (t, m)).2 = m * 3 ^ ((futOf u i L).map rr).sum ∧
        Lp 3 ((phaseVal C n u (i + L) - ((futOf u i L).foldl (triadStep C) (t, m)).1) /
          ((futOf u i L).foldl (triadStep C) (t, m)).2) := by
  intro L
  induction L with
  | zero =>
    intro i t m hm hc h
    simp only [futOf, List.range_zero, List.map_nil, List.foldl_nil, List.sum_nil, pow_zero,
      mul_one, Nat.cast_zero, add_zero]
    exact ⟨trivial, h⟩
  | succ L ih =>
    intro i t m hm hc h
    rw [futOf_succ, List.foldl_cons, List.map_cons, List.sum_cons]
    set st1 := triadStep C (t, m) (u i) with hst1
    have hsnd : st1.2 = m * 3 ^ rr (u i) := rfl
    have hm1 : 0 < st1.2 := by rw [hsnd]; exact Nat.mul_pos hm (by positivity)
    have hc1 : Nat.Coprime 2 st1.2 := by
      rw [hsnd]; exact Nat.Coprime.mul_right hc (Nat.Coprime.pow_right _ (by norm_num))
    have hdvd := triadStep_dvd C t m (u i) hm hc
    obtain ⟨e, he⟩ := hdvd
    have hstep := phaseVal_succ C n u hu i
    unfold step at hstep
    have hlp : Lp 3 ((phaseVal C n u (i + 1) - st1.1) / st1.2) := by
      have hmq : (m : ℚ) ≠ 0 := by exact_mod_cast hm.ne'
      have he' : (2 : ℚ) ^ ss (u i) * (st1.1 : ℚ) - (3 ^ rr (u i) * t + 2 ^ ss (u i) * C) =
          (m : ℚ) * 3 ^ rr (u i) * e := by
        have := congrArg (fun z : ℤ => (z : ℚ)) he
        simp only [Int.cast_mul, Int.cast_sub, Int.cast_add, Int.cast_pow, Int.cast_natCast,
          Int.cast_ofNat] at this
        push_cast at this
        linarith
      have key : (phaseVal C n u (i + 1) - st1.1) / ((st1.2 : ℕ) : ℚ) =
          (((phaseVal C n u i - t) / m - e) / ((2 ^ ss (u i) : ℕ) : ℚ)) := by
        rw [hsnd]
        push_cast
        field_simp
        rw [hstep]
        field_simp
        linear_combination (-1 : ℚ) * he'
      rw [key]
      exact Lp.div_natCast (h.sub (Lp.intCast 3 e)) (Nat.Coprime.pow_left _ (by norm_num))
    obtain ⟨h1, h2⟩ := ih (i + 1) st1.1 st1.2 hm1 hc1 hlp
    refine ⟨?_, ?_⟩
    · rw [h1, hsnd, mul_assoc, ← pow_add]
    · have : i + ((L + 1 : ℕ) : ℤ) = i + 1 + L := by push_cast; ring
      rw [this]
      exact h2

/-! The reference-versus-source congruence -/

theorem rho_modEq (C : ℕ) (pw fw : List Bool) :
    rho C pw fw ≡ dyad C fw [MOD 2 ^ (1 + (fw.map ss).sum)] ∧
      rho C pw fw ≡ triad C pw [MOD 3 ^ (266 + (pw.map rr).sum)] :=
  (Nat.chineseRemainder (n := 2 ^ (1 + (fw.map ss).sum)) (m := 3 ^ (266 + (pw.map rr).sum))
    (Nat.Coprime.pow _ _ (by norm_num)) (dyad C fw) (triad C pw)).2

theorem rho_lt (C : ℕ) (pw fw : List Bool) : rho C pw fw < ctxMod pw fw :=
  Nat.chineseRemainder_lt_mul (n := 2 ^ (1 + (fw.map ss).sum)) (m := 3 ^ (266 + (pw.map rr).sum))
    (Nat.Coprime.pow _ _ (by norm_num)) (dyad C fw) (triad C pw)
    (by positivity) (by positivity)

theorem ctxMod_pos (pw fw : List Bool) : 0 < ctxMod pw fw := by
  unfold ctxMod; positivity

theorem ref_two (C n : ℕ) (hC : Odd C) (u : ℤ → Bool) (hu : IsPeriodic n u) (i : ℤ)
    (pw : List Bool) (g : ℕ) :
    Lp 2 ((phaseVal C n u i - rho C pw (futOf u i (g + 1))) /
      (2 ^ (1 + ((futOf u i (g + 1)).map ss).sum) : ℕ)) := by
  have h1 := dyad_two C n hC u hu g i
  have h2 := ((rho_modEq C pw (futOf u i (g + 1))).1)
  rw [Nat.modEq_iff_dvd] at h2
  obtain ⟨e, he⟩ := h2
  have key : (phaseVal C n u i - rho C pw (futOf u i (g + 1))) /
      ((2 ^ (1 + ((futOf u i (g + 1)).map ss).sum) : ℕ) : ℚ) =
      (phaseVal C n u i - dyad C (futOf u i (g + 1))) /
        (dyadMod (futOf u i (g + 1)) : ℕ) + e := by
    have he' : ((dyad C (futOf u i (g + 1)) : ℚ) - rho C pw (futOf u i (g + 1))) =
        ((2 ^ (1 + ((futOf u i (g + 1)).map ss).sum) : ℕ) : ℚ) * e := by
      have := congrArg (fun z : ℤ => (z : ℚ)) he
      push_cast at this ⊢
      linarith
    have hpos : ((2 ^ (1 + ((futOf u i (g + 1)).map ss).sum) : ℕ) : ℚ) ≠ 0 := by positivity
    have hd : ((dyadMod (futOf u i (g + 1)) : ℕ) : ℚ) =
        ((2 ^ (1 + ((futOf u i (g + 1)).map ss).sum) : ℕ) : ℚ) := rfl
    rw [hd]
    field_simp
    linear_combination he'
  rw [key]
  exact h1.add (Lp.intCast 2 e)

theorem ref_three (C n : ℕ) (u : ℤ → Bool) (hu : IsPeriodic n u) (i : ℤ) (p : ℕ)
    (fw : List Bool) :
    Lp 3 ((phaseVal C n u i - rho C (pastOf u i p) fw) /
      (3 ^ (266 + ((pastOf u i p).map rr).sum) : ℕ)) := by
  have h2 := ((rho_modEq C (pastOf u i p) fw).2)
  rw [Nat.modEq_iff_dvd] at h2
  obtain ⟨e, he⟩ := h2
  have h0 : Lp 3 ((phaseVal C n u (i - p) - ((C % 3 ^ 266 : ℕ) : ℕ)) / ((3 ^ 266 : ℕ) : ℚ)) := by
    have h := phaseVal_three C n u hu.1 (i - p)
    have hC' : (C : ℚ) = 3 ^ 266 * ((C / 3 ^ 266 : ℕ) : ℚ) + ((C % 3 ^ 266 : ℕ) : ℚ) := by
      exact_mod_cast (Nat.div_add_mod C (3 ^ 266)).symm
    have : (phaseVal C n u (i - p) - ((C % 3 ^ 266 : ℕ) : ℚ)) / ((3 ^ 266 : ℕ) : ℚ) =
        (phaseVal C n u (i - p) - C) / 3 ^ 266 + ((C / 3 ^ 266 : ℕ) : ℚ) := by
      push_cast
      field_simp
      linear_combination hC'
    push_cast at this ⊢
    rw [this]
    exact h.add (Lp.natCast 3 _)
  obtain ⟨_, h3⟩ := triad_fold C n u hu p (i - p) (C % 3 ^ 266) (3 ^ 266) (by positivity)
    (Nat.Coprime.pow_right _ (by norm_num)) h0
  have e1 : i - (p : ℤ) + p = i := by ring
  rw [e1] at h3
  have e2 : ((futOf u (i - p) p).foldl (triadStep C) (C % 3 ^ 266, 3 ^ 266)).2 =
      3 ^ (266 + ((pastOf u i p).map rr).sum) := by
    rw [(triad_fold C n u hu p (i - p) (C % 3 ^ 266) (3 ^ 266) (by positivity)
      (Nat.Coprime.pow_right _ (by norm_num)) h0).1, pow_add]
    rfl
  have e3 : ((futOf u (i - p) p).foldl (triadStep C) (C % 3 ^ 266, 3 ^ 266)).1 =
      triad C (pastOf u i p) := rfl
  rw [e2, e3] at h3
  have key : (phaseVal C n u i - rho C (pastOf u i p) fw) /
      ((3 ^ (266 + ((pastOf u i p).map rr).sum) : ℕ) : ℚ) =
      (phaseVal C n u i - triad C (pastOf u i p)) /
        ((3 ^ (266 + ((pastOf u i p).map rr).sum) : ℕ) : ℚ) + e := by
    have he' : ((triad C (pastOf u i p) : ℚ) - rho C (pastOf u i p) fw) =
        ((3 ^ (266 + ((pastOf u i p).map rr).sum) : ℕ) : ℚ) * e := by
      have := congrArg (fun z : ℤ => (z : ℚ)) he
      push_cast at this ⊢
      linarith
    have hpos : ((3 ^ (266 + ((pastOf u i p).map rr).sum) : ℕ) : ℚ) ≠ 0 := by positivity
    field_simp
    linear_combination he'
  rw [key]
  exact h3.add (Lp.intCast 3 e)

theorem ref_six (C n : ℕ) (hC : Odd C) (u : ℤ → Bool) (hu : IsPeriodic n u) (i : ℤ)
    (p f : ℕ) (hf : 0 < f) :
    Lp 6 ((phaseVal C n u i - rho C (pastOf u i p) (futOf u i f)) /
      ctxMod (pastOf u i p) (futOf u i f)) := by
  obtain ⟨g, rfl⟩ : ∃ g, f = g + 1 := ⟨f - 1, by omega⟩
  have h2 := ref_two C n hC u hu i (pastOf u i p) g
  have h3 := ref_three C n u hu i p (futOf u i (g + 1))
  have hM : ((ctxMod (pastOf u i p) (futOf u i (g + 1)) : ℕ) : ℚ) =
      ((2 ^ (1 + ((futOf u i (g + 1)).map ss).sum) : ℕ) : ℚ) *
        ((3 ^ (266 + ((pastOf u i p).map rr).sum) : ℕ) : ℚ) := by
    unfold ctxMod; push_cast; ring
  rw [hM]
  set X := phaseVal C n u i - rho C (pastOf u i p) (futOf u i (g + 1)) with hX
  have e1 : X / (((2 ^ (1 + ((futOf u i (g + 1)).map ss).sum) : ℕ) : ℚ) *
      ((3 ^ (266 + ((pastOf u i p).map rr).sum) : ℕ) : ℚ)) =
      (X / ((2 ^ (1 + ((futOf u i (g + 1)).map ss).sum) : ℕ) : ℚ)) /
        ((3 ^ (266 + ((pastOf u i p).map rr).sum) : ℕ) : ℚ) := by
    rw [div_div]
  have e2 : X / (((2 ^ (1 + ((futOf u i (g + 1)).map ss).sum) : ℕ) : ℚ) *
      ((3 ^ (266 + ((pastOf u i p).map rr).sum) : ℕ) : ℚ)) =
      (X / ((3 ^ (266 + ((pastOf u i p).map rr).sum) : ℕ) : ℚ)) /
        ((2 ^ (1 + ((futOf u i (g + 1)).map ss).sum) : ℕ) : ℚ) := by
    rw [div_div, mul_comm]
  apply Lp.of_two_three
  · rw [e1]
    exact Lp.div_natCast h2 (Nat.Coprime.pow_left _ (by norm_num))
  · rw [e2]
    exact Lp.div_natCast h3 (Nat.Coprime.pow_left _ (by norm_num))

/-! Claim 1: the adjacent identity -/

theorem K_odd : Odd K := by
  unfold K; exact Nat.odd_iff.mpr (by norm_num)

theorem K_eq : K = 5 * K0 := by
  unfold K0 K; norm_num

theorem K0_odd : Odd K0 := by
  unfold K0 K; exact Nat.odd_iff.mpr (by norm_num)

theorem odd_of_offset {C : ℕ} (h : C = K ∨ C = K0) : Odd C := by
  rcases h with h | h <;> subst h
  · exact K_odd
  · exact K0_odd

theorem lp6_coprime_ctxMod {y : ℚ} (h : Lp 6 y) (pw fw : List Bool) :
    Nat.Coprime y.den (ctxMod pw fw) := by
  unfold ctxMod
  have h2 : Nat.Coprime y.den 2 := (Lp.two h)
  have h3 : Nat.Coprime y.den 3 := (Lp.three h)
  exact Nat.Coprime.mul_right (Nat.Coprime.pow_right _ h2) (Nat.Coprime.pow_right _ h3)

theorem refCoord_int (C n : ℕ) (hC : Odd C) (v : ℤ → Bool) (hv : IsPeriodic n v)
    (pw fw : List Bool) (hfw : fw ≠ []) (hcomp : Compatible v pw fw) :
    ∃ k : ℤ, refCoord C pw fw n v = k := by
  have hf : 0 < fw.length := List.length_pos_of_ne_nil hfw
  have h6 := ref_six C n hC v hv 0 pw.length fw.length hf
  rw [hcomp.1, hcomp.2] at h6
  set ζ := phaseVal C n v 0 with hζ
  have hq : ((ζ.den : ℕ) : ℚ) ≠ 0 := by exact_mod_cast ζ.den_nz
  have hp : (ζ.num : ℚ) = ζ * ζ.den := (Rat.mul_den_eq_num ζ).symm
  have hM : ((ctxMod pw fw : ℕ) : ℚ) ≠ 0 := by exact_mod_cast (ctxMod_pos pw fw).ne'
  have key : refCoord C pw fw n v =
      -((ζ.den : ℚ) * ((ζ - rho C pw fw) / ctxMod pw fw)) := by
    unfold refCoord
    rw [← hζ, hp]
    field_simp
    ring
  have hk6 : Lp 6 (refCoord C pw fw n v) := by
    rw [key]
    exact ((Lp.natCast 6 _).mul h6).neg
  have hint : ((ctxMod pw fw : ℕ) : ℚ) * refCoord C pw fw n v =
      (((ζ.den : ℤ) * rho C pw fw - ζ.num : ℤ) : ℚ) := by
    unfold refCoord
    rw [← hζ]
    push_cast
    field_simp
  have hdvd := den_dvd_of_isInt (ctxMod_pos pw fw).ne' _ hint
  have h1 : (refCoord C pw fw n v).den = 1 :=
    Nat.Coprime.eq_one_of_dvd (lp6_coprime_ctxMod hk6 pw fw) hdvd
  exact ⟨(refCoord C pw fw n v).num, ((Rat.den_eq_one_iff _).mp h1).symm⟩

theorem A2_alg (A B Cc Dd M M' ρ ρ' ζ ζ' q q' c : ℚ) (hq : q ≠ 0) (hq' : q' ≠ 0)
    (hM : M ≠ 0) (hM' : M' ≠ 0) (hA : A ≠ 0) (hB : B ≠ 0) (hCc : Cc ≠ 0) (hDd : Dd ≠ 0)
    (hrel : A * Dd * M = Cc * B * M') :
    ((q' * ρ' - ζ' * q') / M') / q' + ((A * ρ / B + c) - ρ') / M' =
      Cc / Dd * (((q * ρ - ζ * q) / M) / q) + ((A * ζ / B + c) - ζ') / M' := by
  have hM'eq : M' = A * Dd * M / (Cc * B) := by
    field_simp; linarith
  subst hM'eq
  field_simp
  ring

theorem pw_split (pw : List Bool) (w0 : Bool) :
    pw ++ [w0] = pw.headD w0 :: (pw ++ [w0]).drop 1 := by
  cases pw <;> simp

theorem ctxMod_next (pw : List Bool) (w0 : Bool) (rest : List Bool) (x : Bool) :
    3 ^ rr w0 * 2 ^ ss x * ctxMod pw (w0 :: rest) =
      3 ^ rr (pw.headD w0) * 2 ^ ss w0 * ctxMod ((pw ++ [w0]).drop 1) (rest ++ [x]) := by
  have hs : ((pw ++ [w0]).map rr).sum = rr (pw.headD w0) + (((pw ++ [w0]).drop 1).map rr).sum := by
    conv_lhs => rw [pw_split pw w0]
    simp
  have hs' : (pw.map rr).sum + rr w0 = rr (pw.headD w0) + (((pw ++ [w0]).drop 1).map rr).sum := by
    rw [← hs]; simp
  have h2 : (2 : ℕ) ^ ss x * 2 ^ (1 + (ss w0 + (rest.map ss).sum)) =
      2 ^ ss w0 * 2 ^ (1 + ((rest ++ [x]).map ss).sum) := by
    rw [← pow_add, ← pow_add]
    congr 1
    simp only [List.map_append, List.sum_append, List.map_cons, List.sum_cons, List.map_nil,
      List.sum_nil]
    omega
  have h3 : (3 : ℕ) ^ rr w0 * 3 ^ (266 + (pw.map rr).sum) =
      3 ^ rr (pw.headD w0) * 3 ^ (266 + (((pw ++ [w0]).drop 1).map rr).sum) := by
    rw [← pow_add, ← pow_add]
    congr 1
    omega
  unfold ctxMod
  simp only [List.map_cons, List.sum_cons]
  calc 3 ^ rr w0 * 2 ^ ss x * (2 ^ (1 + (ss w0 + (rest.map ss).sum)) * 3 ^ (266 + (pw.map rr).sum))
      = (2 ^ ss x * 2 ^ (1 + (ss w0 + (rest.map ss).sum))) *
          (3 ^ rr w0 * 3 ^ (266 + (pw.map rr).sum)) := by ring
    _ = (2 ^ ss w0 * 2 ^ (1 + ((rest ++ [x]).map ss).sum)) *
          (3 ^ rr (pw.headD w0) * 3 ^ (266 + (((pw ++ [w0]).drop 1).map rr).sum)) := by
        rw [h2, h3]
    _ = _ := by ring

theorem adjacent_identity : adjacentIdentity := by
  intro C hC pw w0 rest x n n' v v' hv hv' hcomp hcomp'
  have hodd := odd_of_offset hC
  refine ⟨refCoord_int C n hodd v hv pw (w0 :: rest) (List.cons_ne_nil _ _) hcomp,
    refCoord_int C n' hodd v' hv' _ (rest ++ [x]) (by simp) hcomp', ?_⟩
  set ζ := phaseVal C n v 0
  set ζ' := phaseVal C n' v' 0
  set ρ := rho C pw (w0 :: rest)
  set ρ' := rho C ((pw ++ [w0]).drop 1) (rest ++ [x])
  have hrel := ctxMod_next pw w0 rest x
  have hrelQ : (3 : ℚ) ^ rr w0 * 2 ^ ss x * (ctxMod pw (w0 :: rest) : ℚ) =
      3 ^ rr (pw.headD w0) * 2 ^ ss w0 * (ctxMod ((pw ++ [w0]).drop 1) (rest ++ [x]) : ℚ) := by
    exact_mod_cast hrel
  have hp : (ζ.num : ℚ) = ζ * ζ.den := (Rat.mul_den_eq_num ζ).symm
  have hp' : (ζ'.num : ℚ) = ζ' * ζ'.den := (Rat.mul_den_eq_num ζ').symm
  unfold refCoord step
  rw [hp, hp']
  exact A2_alg (3 ^ rr w0) (2 ^ ss w0) (3 ^ rr (pw.headD w0)) (2 ^ ss x)
    (ctxMod pw (w0 :: rest)) (ctxMod ((pw ++ [w0]).drop 1) (rest ++ [x])) ρ ρ' ζ ζ'
    ζ.den ζ'.den C (by exact_mod_cast ζ.den_nz) (by exact_mod_cast ζ'.den_nz)
    (by exact_mod_cast (ctxMod_pos _ _).ne') (by exact_mod_cast (ctxMod_pos _ _).ne')
    (by positivity) (by positivity) (by positivity) (by positivity) hrelQ

/-! Claim 3: the five-fold scaling of sources -/

theorem dyad_five : ∀ fw : List Bool, fw ≠ [] →
    ((dyadMod fw : ℕ) : ℤ) ∣ (dyad K fw : ℤ) - 5 * dyad K0 fw := by
  intro fw
  induction fw with
  | nil => intro h; exact absurd rfl h
  | cons x rest ih =>
    intro _
    by_cases hr : rest = []
    · subst hr
      rw [dyad_single, dyad_single]
      unfold dyadMod
      simp only [List.map_cons, List.map_nil, List.sum_cons, List.sum_nil, add_zero]
      push_cast
      exact ⟨-2, by ring⟩
    · have hK := dyad_dvd K x rest hr
      have hK0 := dyad_dvd K0 x rest hr
      have hih := ih hr
      rw [dyadMod_cons] at hK hK0 ⊢
      push_cast at hK hK0 hih ⊢
      have hKe : (K : ℤ) = 5 * K0 := by exact_mod_cast K_eq
      have hdiv : ((2 : ℤ) ^ ss x * (dyadMod rest : ℕ)) ∣
          3 ^ rr x * ((dyad K (x :: rest) : ℤ) - 5 * dyad K0 (x :: rest)) := by
        have h1 : (3 : ℤ) ^ rr x * ((dyad K (x :: rest) : ℤ) - 5 * dyad K0 (x :: rest)) =
            (3 ^ rr x * (dyad K (x :: rest) : ℤ) - 2 ^ ss x * ((dyad K rest : ℤ) - K)) -
              5 * (3 ^ rr x * (dyad K0 (x :: rest) : ℤ) - 2 ^ ss x * ((dyad K0 rest : ℤ) - K0)) +
              2 ^ ss x * ((dyad K rest : ℤ) - 5 * dyad K0 rest) := by
          rw [hKe]; ring
        rw [h1]
        exact dvd_add (dvd_sub hK (dvd_mul_of_dvd_right hK0 _))
          (mul_dvd_mul_left _ hih)
      have hcop : IsCoprime ((2 : ℤ) ^ ss x * (dyadMod rest : ℕ)) ((3 : ℤ) ^ rr x) := by
        have : Nat.Coprime (2 ^ ss x * dyadMod rest) (3 ^ rr x) := by
          unfold dyadMod
          rw [← pow_add]
          exact Nat.Coprime.pow _ _ (by norm_num)
        have h2 := Nat.isCoprime_iff_coprime.mpr this
        push_cast at h2
        exact h2
      exact hcop.dvd_of_dvd_mul_left hdiv

theorem triad_five (pw : List Bool) : ∀ (t t0 m : ℕ), 0 < m → Nat.Coprime 2 m →
    (m : ℤ) ∣ (t : ℤ) - 5 * t0 →
    (pw.foldl (triadStep K) (t, m)).2 = m * 3 ^ (pw.map rr).sum ∧
      ((m * 3 ^ (pw.map rr).sum : ℕ) : ℤ) ∣
        ((pw.foldl (triadStep K) (t, m)).1 : ℤ) - 5 * (pw.foldl (triadStep K0) (t0, m)).1 := by
  induction pw with
  | nil =>
    intro t t0 m _ _ h
    simpa using h
  | cons x pw ih =>
    intro t t0 m hm hc h
    rw [List.foldl_cons, List.foldl_cons, List.map_cons, List.sum_cons]
    set st1 := triadStep K (t, m) x with hst1
    set st1' := triadStep K0 (t0, m) x with hst1'
    have hsnd : st1.2 = m * 3 ^ rr x := rfl
    have hsnd' : st1'.2 = m * 3 ^ rr x := rfl
    have hm1 : 0 < st1.2 := by rw [hsnd]; exact Nat.mul_pos hm (by positivity)
    have hc1 : Nat.Coprime 2 st1.2 := by
      rw [hsnd]; exact Nat.Coprime.mul_right hc (Nat.Coprime.pow_right _ (by norm_num))
    have hK := triadStep_dvd K t m x hm hc
    have hK0 := triadStep_dvd K0 t0 m x hm hc
    have hKe : (K : ℤ) = 5 * K0 := by exact_mod_cast K_eq
    have hdiv : ((m * 3 ^ rr x : ℕ) : ℤ) ∣ 2 ^ ss x * ((st1.1 : ℤ) - 5 * st1'.1) := by
      have h1 : (2 : ℤ) ^ ss x * ((st1.1 : ℤ) - 5 * st1'.1) =
          (2 ^ ss x * (st1.1 : ℤ) - (3 ^ rr x * t + 2 ^ ss x * K)) -
            5 * (2 ^ ss x * (st1'.1 : ℤ) - (3 ^ rr x * t0 + 2 ^ ss x * K0)) +
            3 ^ rr x * ((t : ℤ) - 5 * t0) := by
        rw [hKe]; ring
      rw [h1]
      refine dvd_add (dvd_sub hK (dvd_mul_of_dvd_right hK0 _)) ?_
      push_cast
      rw [mul_comm (m : ℤ)]
      exact mul_dvd_mul_left _ h
    have hcop : IsCoprime ((m * 3 ^ rr x : ℕ) : ℤ) ((2 : ℤ) ^ ss x) := by
      have : Nat.Coprime (m * 3 ^ rr x) (2 ^ ss x) :=
        Nat.Coprime.pow_right _ (Nat.Coprime.mul_left hc.symm
          (Nat.Coprime.pow_left _ (by norm_num)))
      have h2 := Nat.isCoprime_iff_coprime.mpr this
      push_cast at h2 ⊢
      exact h2
    have hd2 : ((m * 3 ^ rr x : ℕ) : ℤ) ∣ (st1.1 : ℤ) - 5 * st1'.1 :=
      hcop.dvd_of_dvd_mul_left hdiv
    have hd2' : (st1.2 : ℤ) ∣ (st1.1 : ℤ) - 5 * st1'.1 := by rw [hsnd]; exact hd2
    have hsnd0 : st1'.2 = st1.2 := by rw [hsnd, hsnd']
    have := ih st1.1 st1'.1 st1.2 hm1 hc1 hd2'
    have e' : st1' = (st1'.1, st1.2) := Prod.ext rfl hsnd0
    rw [e']
    obtain ⟨e1, e2⟩ := this
    refine ⟨?_, ?_⟩
    · rw [show st1 = (st1.1, st1.2) from rfl, e1, hsnd, mul_assoc, ← pow_add]
    · rw [show st1 = (st1.1, st1.2) from rfl]
      rw [hsnd] at e2 ⊢
      rw [mul_assoc, ← pow_add] at e2
      exact e2

theorem triad_five_dvd (pw : List Bool) :
    ((3 ^ (266 + (pw.map rr).sum) : ℕ) : ℤ) ∣ (triad K pw : ℤ) - 5 * triad K0 pw := by
  have hK : ((3 ^ 266 : ℕ) : ℤ) ∣ (K : ℤ) - ((K % 3 ^ 266 : ℕ) : ℤ) := by
    have := (Int.mod_modEq (K : ℤ) ((3 ^ 266 : ℕ) : ℤ)).dvd
    have e : ((K % 3 ^ 266 : ℕ) : ℤ) = (K : ℤ) % ((3 ^ 266 : ℕ) : ℤ) := by push_cast; rfl
    rw [e]; exact this
  have hK0 : ((3 ^ 266 : ℕ) : ℤ) ∣ (K0 : ℤ) - ((K0 % 3 ^ 266 : ℕ) : ℤ) := by
    have := (Int.mod_modEq (K0 : ℤ) ((3 ^ 266 : ℕ) : ℤ)).dvd
    have e : ((K0 % 3 ^ 266 : ℕ) : ℤ) = (K0 : ℤ) % ((3 ^ 266 : ℕ) : ℤ) := by push_cast; rfl
    rw [e]; exact this
  have hKe : (K : ℤ) = 5 * K0 := by exact_mod_cast K_eq
  have h0 : ((3 ^ 266 : ℕ) : ℤ) ∣ ((K % 3 ^ 266 : ℕ) : ℤ) - 5 * ((K0 % 3 ^ 266 : ℕ) : ℤ) := by
    have h1 : ((K % 3 ^ 266 : ℕ) : ℤ) - 5 * ((K0 % 3 ^ 266 : ℕ) : ℤ) =
        -((K : ℤ) - ((K % 3 ^ 266 : ℕ) : ℤ)) + 5 * ((K0 : ℤ) - ((K0 % 3 ^ 266 : ℕ) : ℤ)) := by
      rw [hKe]; ring
    rw [h1]
    exact dvd_add (dvd_neg.mpr hK) (dvd_mul_of_dvd_right hK0 _)
  obtain ⟨_, h⟩ := triad_five pw (K % 3 ^ 266) (K0 % 3 ^ 266) (3 ^ 266) (by positivity)
    (Nat.Coprime.pow_right _ (by norm_num)) h0
  unfold triad
  rw [pow_add]
  exact h

theorem rho_five (pw fw : List Bool) (hfw : fw ≠ []) :
    ((ctxMod pw fw : ℕ) : ℤ) ∣ (rho K pw fw : ℤ) - 5 * rho K0 pw fw := by
  have a1 := (rho_modEq K pw fw).1
  have a2 := (rho_modEq K0 pw fw).1
  have b1 := (rho_modEq K pw fw).2
  have b2 := (rho_modEq K0 pw fw).2
  rw [Nat.modEq_iff_dvd] at a1 a2 b1 b2
  have hd := dyad_five fw hfw
  have ht := triad_five_dvd pw
  have hdv2 : ((2 ^ (1 + (fw.map ss).sum) : ℕ) : ℤ) ∣ (rho K pw fw : ℤ) - 5 * rho K0 pw fw := by
    have h1 : (rho K pw fw : ℤ) - 5 * rho K0 pw fw =
        -((dyad K fw : ℤ) - rho K pw fw) + ((dyad K fw : ℤ) - 5 * dyad K0 fw) +
          5 * ((dyad K0 fw : ℤ) - rho K0 pw fw) := by ring
    rw [h1]
    exact dvd_add (dvd_add (dvd_neg.mpr a1) hd) (dvd_mul_of_dvd_right a2 _)
  have hdv3 : ((3 ^ (266 + (pw.map rr).sum) : ℕ) : ℤ) ∣ (rho K pw fw : ℤ) - 5 * rho K0 pw fw := by
    have h1 : (rho K pw fw : ℤ) - 5 * rho K0 pw fw =
        -((triad K pw : ℤ) - rho K pw fw) + ((triad K pw : ℤ) - 5 * triad K0 pw) +
          5 * ((triad K0 pw : ℤ) - rho K0 pw fw) := by ring
    rw [h1]
    exact dvd_add (dvd_add (dvd_neg.mpr b1) ht) (dvd_mul_of_dvd_right b2 _)
  have hcop : IsCoprime ((2 ^ (1 + (fw.map ss).sum) : ℕ) : ℤ)
      ((3 ^ (266 + (pw.map rr).sum) : ℕ) : ℤ) :=
    Nat.isCoprime_iff_coprime.mpr (Nat.Coprime.pow _ _ (by norm_num))
  have := hcop.mul_dvd hdv2 hdv3
  unfold ctxMod
  push_cast at this ⊢
  exact this

theorem five_scaling : fiveScaling := by
  intro pw fw hfw
  have hdvd := rho_five pw fw hfw
  have hmod : 5 * rho K0 pw fw ≡ rho K pw fw [MOD ctxMod pw fw] :=
    Nat.modEq_iff_dvd.mpr hdvd
  have hlt := rho_lt K pw fw
  have hlt0 := rho_lt K0 pw fw
  have hpos := ctxMod_pos pw fw
  have hcop : Nat.Coprime 5 (ctxMod pw fw) := by
    unfold ctxMod
    exact Nat.Coprime.mul_right (Nat.Coprime.pow_right _ (by norm_num))
      (Nat.Coprime.pow_right _ (by norm_num))
  have hmodeq : 5 * rho K0 pw fw % ctxMod pw fw = rho K pw fw := by
    rw [hmod]; exact Nat.mod_eq_of_lt hlt
  have hdm := Nat.div_add_mod (5 * rho K0 pw fw) (ctxMod pw fw)
  generalize ctxMod pw fw = M at *
  generalize hmu : 5 * rho K0 pw fw / M = mu at *
  have hlt5 : mu < 5 := by
    rw [← hmu, Nat.div_lt_iff_lt_mul hpos]
    nlinarith
  have hE : 5 * rho K0 pw fw = rho K pw fw + mu * M := by
    rw [hmodeq] at hdm
    linarith
  refine ⟨mu, by omega, hE, ?_⟩
  constructor
  · intro h5
    have h5' : 5 ∣ mu * M := by
      have : 5 ∣ rho K pw fw + mu * M := by rw [← hE]; exact dvd_mul_right _ _
      exact (Nat.dvd_add_right h5).mp this
    have h6 := hcop.dvd_of_dvd_mul_right h5'
    by_contra hne
    have := Nat.le_of_dvd (by omega) h6
    omega
  · intro h0
    rw [h0] at hE
    exact ⟨rho K0 pw fw, by omega⟩

/-! Claim 2a: coprime wrap divisors -/

theorem pw_sum (f : Bool → ℕ) (pw : List Bool) (w0 : Bool) :
    (pw.map f).sum + f w0 = f (pw.headD w0) + (((pw ++ [w0]).drop 1).map f).sum := by
  cases pw with
  | nil => simp
  | cons a t => simp [add_assoc]

theorem coprime_pair (X Y : ℤ) (h : IsCoprime X Y) : IsCoprime (X - Y) (2 * X - 3 * Y) := by
  have h1 : IsCoprime (X - Y) Y := by
    have := h.add_mul_left_left (-1)
    simpa [sub_eq_add_neg] using this
  have h2 : IsCoprime (X - Y) (-Y + (X - Y) * 2) := (h1.neg_right).add_mul_left_right 2
  have : 2 * X - 3 * Y = -Y + (X - Y) * 2 := by ring
  rw [this]; exact h2

theorem wrap_exps (pw : List Bool) (w0 : Bool) (rest : List Bool) (x : Bool) :
    wP ((w0 :: rest) ++ pw) =
        3 ^ ((rest.map rr).sum + (((pw ++ [w0]).drop 1).map rr).sum + rr (pw.headD w0)) ∧
    wP ((rest ++ [x]) ++ (pw ++ [w0]).drop 1) =
        3 ^ ((rest.map rr).sum + (((pw ++ [w0]).drop 1).map rr).sum + rr x) ∧
    wQ ((w0 :: rest) ++ pw) =
        2 ^ ((rest.map ss).sum + (((pw ++ [w0]).drop 1).map ss).sum + ss (pw.headD w0)) ∧
    wQ ((rest ++ [x]) ++ (pw ++ [w0]).drop 1) =
        2 ^ ((rest.map ss).sum + (((pw ++ [w0]).drop 1).map ss).sum + ss x) := by
  have h1 := pw_sum rr pw w0
  have h2 := pw_sum ss pw w0
  refine ⟨?_, ?_, ?_, ?_⟩
  · rw [wP_eq]; congr 1; simp only [List.map_append, List.sum_append, List.map_cons, List.sum_cons]; omega
  · rw [wP_eq]; congr 1; simp only [List.map_append, List.sum_append, List.map_cons, List.sum_cons,
      List.map_nil, List.sum_nil]; omega
  · rw [wQ_eq]; congr 1; simp only [List.map_append, List.sum_append, List.map_cons, List.sum_cons]; omega
  · rw [wQ_eq]; congr 1; simp only [List.map_append, List.sum_append, List.map_cons, List.sum_cons,
      List.map_nil, List.sum_nil]; omega

theorem gcd_core (A B : ℕ) (d x : Bool) (hx : x ≠ d) :
    Int.gcd ((2 : ℤ) ^ (B + ss d) - 3 ^ (A + rr d)) ((2 : ℤ) ^ (B + ss x) - 3 ^ (A + rr x)) = 1 := by
  have hXY : IsCoprime ((2 : ℤ) ^ (B + 422)) ((3 : ℤ) ^ (A + 266)) :=
    IsCoprime.pow (Int.isCoprime_iff_gcd_eq_one.mpr (by norm_num))
  have hcp := Int.isCoprime_iff_gcd_eq_one.mp (coprime_pair _ _ hXY)
  have e2 : (2 : ℤ) ^ (B + (422 + 1)) = 2 * 2 ^ (B + 422) := by
    rw [← add_assoc, pow_succ]; ring
  have e3 : (3 : ℤ) ^ (A + (266 + 1)) = 3 * 3 ^ (A + 266) := by
    rw [← add_assoc, pow_succ]; ring
  cases d <;> cases x <;> simp only [ss, rr, Bool.toNat_false, Bool.toNat_true, add_zero, ne_eq,
    not_true_eq_false] at hx ⊢
  · rw [e2, e3]; exact hcp
  · rw [e2, e3, Int.gcd_comm]; exact hcp

theorem wrap_divisors_coprime : wrapDivisorsCoprime := by
  intro pw w0 rest x hx
  obtain ⟨hP1, hP2, hQ1, hQ2⟩ := wrap_exps pw w0 rest x
  unfold wD
  rw [hP1, hP2, hQ1, hQ2]
  have := gcd_core ((rest.map rr).sum + (((pw ++ [w0]).drop 1).map rr).sum)
    ((rest.map ss).sum + (((pw ++ [w0]).drop 1).map ss).sum) (pw.headD w0) x hx
  push_cast
  exact this

/-! Claim 4: the period-radius wrap coordinate -/

theorem fut_period (u : ℤ → Bool) (n : ℕ) (hu : IsPeriodic n u) (j : ℤ) (m : ℕ) :
    futOf u (j + n) m = futOf u j m := by
  unfold futOf
  apply List.map_congr_left
  intro t _
  have := hu.2 (j + t)
  rw [← this]
  congr 1
  ring

theorem past_period (u : ℤ → Bool) (m : ℕ) (hu : IsPeriodic (m + 1) u) (i : ℤ) :
    pastOf u i m = futOf u (i + 1) m := by
  rw [pastOf_eq_futOf]
  have : i + 1 = (i - m) + ((m + 1 : ℕ) : ℤ) := by push_cast; ring
  rw [this, fut_period u (m + 1) hu]

theorem phaseVal_eq_cons (C m : ℕ) (u : ℤ → Bool) (i : ℤ) :
    phaseVal C (m + 1) u i = closedPhase C (u i :: futOf u (i + 1) m) := by
  rw [phaseVal_cons C (m + 1) u (Nat.succ_pos m) i]
  rfl

theorem A5_alg (A R S' Pu Qu Su Kc D : ℚ) (hD : D = S' * Qu - R * Pu) (hD0 : D ≠ 0)
    (hS : S' ≠ 0) (hQ : Qu ≠ 0) (hA : A ≠ 0) (hP : Pu ≠ 0) :
    ((S' * Qu * Qu - R * Pu * Pu) * (Kc * (S' * (Pu + Su)) / D) -
        Kc * (Pu * (S' * (Pu + Su)) + S' * Qu * Su)) / (2 * (S' * Qu) * A * Pu) =
      ((R * (Kc * (S' * (Pu + Su)) / D) / S' + Kc) - Kc * (S' * (Pu + Su)) / D) / (2 * A) := by
  field_simp
  rw [hD]
  ring

theorem ctxMod_wrap (x : Bool) (U : List Bool) :
    ctxMod U (x :: U) = 2 * (2 ^ ss x * wQ U) * 3 ^ 266 * wP U := by
  unfold ctxMod
  rw [wQ_eq, wP_eq]
  simp only [List.map_cons, List.sum_cons]
  rw [pow_add, pow_add]
  ring

theorem wrap_coordinate_identity : wrapCoordinateIdentity := by
  intro n u hu i
  obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by have := hu.1; omega⟩
  simp only [Nat.add_sub_cancel]
  have hfw : futOf u i (m + 1) = u i :: futOf u (i + 1) m := futOf_succ u i m
  have hpw : pastOf u i m = futOf u (i + 1) m := past_period u m hu i
  have hZ1 := phaseVal_succ K (m + 1) u hu i
  have hZ0 := phaseVal_eq_cons K m u i
  rw [hfw, hpw, hZ1, hZ0]
  set U := futOf u (i + 1) m with hU
  set x := u i with hx
  unfold wrapCoord step
  have eD : (wD ((x :: U) ++ U) : ℚ) =
      2 ^ ss x * wQ U * wQ U - 3 ^ rr x * wP U * wP U := by
    unfold wD
    rw [wP_append, wQ_append, wP_cons, wQ_cons]
    push_cast; ring
  have eS : (wS ((x :: U) ++ U) : ℚ) =
      wP U * (2 ^ ss x * (wP U + wS U)) + 2 ^ ss x * wQ U * wS U := by
    rw [wS_append, wQ_cons, wS_cons]
    push_cast; ring
  have eM : (ctxMod U (x :: U) : ℚ) = 2 * (2 ^ ss x * wQ U) * 3 ^ 266 * wP U := by
    rw [ctxMod_wrap]; push_cast; ring
  have hD : (wD (x :: U) : ℚ) = 2 ^ ss x * wQ U - 3 ^ rr x * wP U := wD_cast_cons x U
  have hD0 : (wD (x :: U) : ℚ) ≠ 0 := by exact_mod_cast wD_ne_zero x U
  rw [closedPhase_cons, eD, eS, eM]
  have hP0 : (wP U : ℚ) ≠ 0 := by
    have : 0 < wP U := by rw [wP_eq]; positivity
    exact_mod_cast this.ne'
  have hQ0 : (wQ U : ℚ) ≠ 0 := by
    have : 0 < wQ U := by rw [wQ_eq]; positivity
    exact_mod_cast this.ne'
  exact A5_alg (3 ^ 266) (3 ^ rr x) (2 ^ ss x) (wP U) (wQ U) (wS U) K (wD (x :: U)) hD hD0
    (by positivity) hQ0 (by positivity) hP0

/-! Word itineraries and denominator bookkeeping -/

/-- The periodic itinerary of a nonempty word. -/
def listPer (W : List Bool) : ℤ → Bool := fun h => W.getD (h % W.length).toNat false

theorem listPer_periodic (W : List Bool) (hW : W ≠ []) : IsPeriodic W.length (listPer W) := by
  refine ⟨List.length_pos_of_ne_nil hW, fun h => ?_⟩
  unfold listPer
  rw [Int.add_emod_right]

theorem periodWord_listPer (W : List Bool) (hW : W ≠ []) :
    periodWord W.length (fun t : ℤ => listPer W (0 + t)) = W := by
  have hpos : 0 < W.length := List.length_pos_of_ne_nil hW
  apply List.ext_getElem
  · simp [periodWord]
  · intro k h1 h2
    simp only [periodWord, List.getElem_map, List.getElem_range, listPer, zero_add]
    have : ((k : ℤ) % (W.length : ℤ)).toNat = k := by
      rw [Int.emod_eq_of_lt (by positivity) (by exact_mod_cast h2)]
      simp
    rw [this]
    simp [List.getD_eq_getElem?_getD, h2]

theorem phaseVal_listPer (C : ℕ) (W : List Bool) (hW : W ≠ []) :
    phaseVal C W.length (listPer W) 0 = closedPhase C W := by
  unfold phaseVal
  rw [periodWord_listPer W hW]

theorem listPer_ctx (fw pw : List Bool) (hfw : fw ≠ []) :
    futOf (listPer (fw ++ pw)) 0 fw.length = fw ∧
      pastOf (listPer (fw ++ pw)) 0 pw.length = pw := by
  have hW : fw ++ pw ≠ [] := by simp [hfw]
  have hlen : (fw ++ pw).length = fw.length + pw.length := by simp
  constructor
  · apply List.ext_getElem
    · simp [futOf]
    · intro k h1 h2
      simp only [futOf, List.getElem_map, List.getElem_range, listPer, zero_add]
      have h3 : k < (fw ++ pw).length := by rw [hlen]; omega
      have : ((k : ℤ) % ((fw ++ pw).length : ℤ)).toNat = k := by
        rw [Int.emod_eq_of_lt (by positivity) (by exact_mod_cast h3)]
        simp
      rw [this]
      simp [List.getD_eq_getElem?_getD, h2, List.getElem?_append_left h2]
  · apply List.ext_getElem
    · simp [pastOf]
    · intro k h1 h2
      simp only [pastOf, List.getElem_map, List.getElem_range, listPer]
      have h2' : k < pw.length := by simpa [pastOf] using h1
      have e1 : ((0 : ℤ) - (pw.length : ℤ) + k) % ((fw ++ pw).length : ℤ) =
          ((fw.length + k : ℕ) : ℤ) := by
        have : ((0 : ℤ) - (pw.length : ℤ) + k) =
            ((fw.length + k : ℕ) : ℤ) - ((fw ++ pw).length : ℤ) := by
          rw [hlen]; push_cast; ring
        rw [this, Int.sub_emod, Int.emod_self, sub_zero, Int.emod_emod_of_dvd _ (dvd_refl _)]
        rw [Int.emod_eq_of_lt (by positivity) (by rw [hlen]; push_cast; omega)]
      rw [e1]
      simp only [Int.toNat_natCast]
      simp [List.getD_eq_getElem?_getD, h2']

theorem den_succ_eq (C n : ℕ) (u : ℤ → Bool) (hu : IsPeriodic n u) (i : ℤ) :
    (phaseVal C n u (i + 1)).den = (phaseVal C n u i).den := by
  have hstep := phaseVal_succ C n u hu i
  unfold step at hstep
  have h6 := phaseVal_six C n u hu.1 i
  have h6' := phaseVal_six C n u hu.1 (i + 1)
  apply Nat.dvd_antisymm
  · -- den of the step divides 2^s * den
    have hint := isInt_of_den_dvd (dvd_refl (phaseVal C n u i).den)
    obtain ⟨z, hz⟩ := hint
    have : ((2 ^ ss (u i) * (phaseVal C n u i).den : ℕ) : ℚ) * phaseVal C n u (i + 1) =
        (3 ^ rr (u i) * z + C * (2 ^ ss (u i) * (phaseVal C n u i).den : ℕ) : ℤ) := by
      rw [hstep]
      push_cast
      field_simp
      linear_combination (3 : ℚ) ^ rr (u i) * hz
    have hd := den_dvd_of_isInt (by positivity) _ this
    have hcop : Nat.Coprime (phaseVal C n u (i + 1)).den (2 ^ ss (u i)) :=
      Nat.Coprime.pow_right _ (Lp.two h6')
    exact hcop.dvd_of_dvd_mul_left hd
  · have hint := isInt_of_den_dvd (dvd_refl (phaseVal C n u (i + 1)).den)
    obtain ⟨z, hz⟩ := hint
    have : ((3 ^ rr (u i) * (phaseVal C n u (i + 1)).den : ℕ) : ℚ) * phaseVal C n u i =
        (2 ^ ss (u i) * z - C * 2 ^ ss (u i) * (phaseVal C n u (i + 1)).den : ℤ) := by
      have h3 : (3 : ℚ) ^ rr (u i) * phaseVal C n u i =
          2 ^ ss (u i) * (phaseVal C n u (i + 1) - C) := by
        rw [hstep]; field_simp; ring
      push_cast
      linear_combination (phaseVal C n u (i + 1)).den * h3 + (2 : ℚ) ^ ss (u i) * hz
    have hd := den_dvd_of_isInt (by positivity) _ this
    have hcop : Nat.Coprime (phaseVal C n u i).den (3 ^ rr (u i)) :=
      Nat.Coprime.pow_right _ (Lp.three h6)
    exact hcop.dvd_of_dvd_mul_left hd

/-! Claim 2b: adjacent coordinate denominators -/

theorem lcm_den_eq (d : ℕ) (k1 k2 : ℚ) (c1 c2 : ℤ) (hc : IsCoprime c1 c2)
    (h1 : k1.den ∣ d) (h2 : k2.den ∣ d)
    (g1 : ∀ e : ℕ, k1.den ∣ e → (d : ℤ) ∣ (e : ℤ) * c1)
    (g2 : ∀ e : ℕ, k2.den ∣ e → (d : ℤ) ∣ (e : ℤ) * c2) :
    Nat.lcm k1.den k2.den = d := by
  apply Nat.dvd_antisymm (Nat.lcm_dvd h1 h2)
  have a1 := g1 _ (Nat.dvd_lcm_left k1.den k2.den)
  have a2 := g2 _ (Nat.dvd_lcm_right k1.den k2.den)
  obtain ⟨u, v, huv⟩ := hc
  have : (d : ℤ) ∣ (Nat.lcm k1.den k2.den : ℤ) := by
    have e : (Nat.lcm k1.den k2.den : ℤ) =
        u * ((Nat.lcm k1.den k2.den : ℤ) * c1) + v * ((Nat.lcm k1.den k2.den : ℤ) * c2) := by
      linear_combination (-(Nat.lcm k1.den k2.den : ℤ)) * huv
    rw [e]
    exact dvd_add (dvd_mul_of_dvd_right a1 _) (dvd_mul_of_dvd_right a2 _)
  exact_mod_cast this

theorem wD_ne_zero_of_ne_nil (W : List Bool) (h : W ≠ []) : wD W ≠ 0 := by
  cases W with
  | nil => exact absurd rfl h
  | cons x t => exact wD_ne_zero x t

theorem diff_six (C n : ℕ) (hC : Odd C) (u : ℤ → Bool) (hu : IsPeriodic n u) (i : ℤ)
    (p f : ℕ) (hf : 0 < f) :
    Lp 6 ((phaseVal C n u i - closedPhase C (futOf u i f ++ pastOf u i p)) /
      ctxMod (pastOf u i p) (futOf u i f)) := by
  have hfw : futOf u i f ≠ [] := by
    intro h
    have := length_futOf u i f
    rw [h] at this
    simp at this
    omega
  have hW : futOf u i f ++ pastOf u i p ≠ [] := by simp [hfw]
  have ha := ref_six C n hC u hu i p f hf
  have hb := ref_six C (futOf u i f ++ pastOf u i p).length hC
    (listPer (futOf u i f ++ pastOf u i p)) (listPer_periodic _ hW) 0
    (pastOf u i p).length (futOf u i f).length (by rw [length_futOf]; exact hf)
  obtain ⟨hc1, hc2⟩ := listPer_ctx (futOf u i f) (pastOf u i p) hfw
  rw [hc1, hc2, phaseVal_listPer C _ hW] at hb
  have e : (phaseVal C n u i - closedPhase C (futOf u i f ++ pastOf u i p)) /
      ctxMod (pastOf u i p) (futOf u i f) =
      (phaseVal C n u i - rho C (pastOf u i p) (futOf u i f)) /
          ctxMod (pastOf u i p) (futOf u i f) -
        (closedPhase C (futOf u i f ++ pastOf u i p) -
            rho C (pastOf u i p) (futOf u i f)) / ctxMod (pastOf u i p) (futOf u i f) := by
    ring
  rw [e]
  exact ha.sub hb

theorem den_closedPhase_dvd (C : ℕ) (W : List Bool) :
    (((closedPhase C W).den : ℕ) : ℤ) ∣ wD W := by
  rw [closedPhase_eq_int]
  have := Rat.den_dvd ((C : ℤ) * wS W) (wD W)
  rw [Rat.divInt_eq_div] at this
  exact this

theorem rat_isCoprime (ζ : ℚ) : IsCoprime (ζ.den : ℤ) ζ.num :=
  Int.isCoprime_iff_gcd_eq_one.mpr (by simpa [Int.gcd] using ζ.reduced.symm)

theorem wrapRef_props (C n : ℕ) (hC : Odd C) (u : ℤ → Bool) (hu : IsPeriodic n u) (i : ℤ)
    (p f : ℕ) (hf : 0 < f) :
    Lp 6 (wrapRefCoord C (pastOf u i p) (futOf u i f) (phaseVal C n u i)) ∧
    (wrapRefCoord C (pastOf u i p) (futOf u i f) (phaseVal C n u i)).den ∣
      (phaseVal C n u i).den ∧
    ∀ e : ℕ, (wrapRefCoord C (pastOf u i p) (futOf u i f) (phaseVal C n u i)).den ∣ e →
      ((phaseVal C n u i).den : ℤ) ∣
        (e : ℤ) * ((closedPhase C (futOf u i f ++ pastOf u i p)).den : ℤ) := by
  have hd := diff_six C n hC u hu i p f hf
  set pw := pastOf u i p with hpw
  set fw := futOf u i f with hfw
  set ζ := phaseVal C n u i with hζ
  set ζW := closedPhase C (fw ++ pw) with hζW
  set M := ctxMod pw fw with hMdef
  set k := wrapRefCoord C pw fw ζ with hk
  have hM : (M : ℚ) ≠ 0 := by exact_mod_cast (ctxMod_pos pw fw).ne'
  have hpW : (ζW.num : ℚ) = ζW * ζW.den := (Rat.mul_den_eq_num ζW).symm
  have hkM : (M : ℚ) * k = ζW.den * ζ - ζW.num := by
    rw [hk]; unfold wrapRefCoord; rw [← hζW, ← hMdef]; field_simp
  have hkdef : k = (ζW.den : ℚ) * ((ζ - ζW) / M) := by
    have : (M : ℚ) * k = (M : ℚ) * ((ζW.den : ℚ) * ((ζ - ζW) / M)) := by
      rw [hkM, hpW]; field_simp
    exact mul_left_cancel₀ hM this
  have hk6 : Lp 6 k := by rw [hkdef]; exact (Lp.natCast 6 _).mul hd
  have hz : ζ * ζ.den = ζ.num := Rat.mul_den_eq_num ζ
  refine ⟨hk6, ?_, ?_⟩
  · have hint : (((M * ζ.den : ℕ)) : ℚ) * k =
        ((ζW.den * ζ.num - ζW.num * ζ.den : ℤ) : ℚ) := by
      push_cast
      linear_combination (ζ.den : ℚ) * hkM + (ζW.den : ℚ) * hz
    have h1 := den_dvd_of_isInt (Nat.mul_ne_zero (ctxMod_pos pw fw).ne' ζ.den_nz) _ hint
    exact (lp6_coprime_ctxMod hk6 pw fw).dvd_of_dvd_mul_left h1
  · intro e he
    obtain ⟨z, hzz⟩ := isInt_of_den_dvd he
    have key : (((e : ℤ) * ζW.den * ζ.num : ℤ) : ℚ) =
        (((ζ.den : ℤ) * (e * ζW.num + M * z) : ℤ) : ℚ) := by
      push_cast
      have h2 : (e : ℚ) * ζW.den * ζ = e * ζW.num + M * z := by
        linear_combination (-(e : ℚ)) * hkM + (M : ℚ) * hzz
      linear_combination (ζ.den : ℚ) * h2 - (e : ℚ) * ζW.den * hz
    have key' := Int.cast_injective key
    have hdv : (ζ.den : ℤ) ∣ ((e : ℤ) * ζW.den) * ζ.num := ⟨_, key'⟩
    exact (rat_isCoprime ζ).dvd_of_dvd_mul_right hdv

theorem pastOf_head (u : ℤ → Bool) (i : ℤ) (p : ℕ) : (pastOf u i p).headD (u i) = u (i - p) := by
  cases p with
  | zero => simp [pastOf]
  | succ q =>
    rw [pastOf_eq_futOf, futOf_succ]
    simp

theorem pastOf_succ_drop (u : ℤ → Bool) (i : ℤ) (p : ℕ) :
    pastOf u (i + 1) p = (pastOf u i p ++ [u i]).drop 1 := by
  cases p with
  | zero => simp [pastOf]
  | succ q =>
    have e1 : i + 1 - ((q + 1 : ℕ) : ℤ) = i - ((q + 1 : ℕ) : ℤ) + 1 := by ring
    have e2 : i - ((q + 1 : ℕ) : ℤ) + 1 + (q : ℤ) = i := by push_cast; ring
    have hL : pastOf u (i + 1) (q + 1) = futOf u (i - ((q + 1 : ℕ) : ℤ) + 1) q ++ [u i] := by
      rw [pastOf_eq_futOf, futOf_snoc, e1, e2]
    have hR : pastOf u i (q + 1) =
        u (i - ((q + 1 : ℕ) : ℤ)) :: futOf u (i - ((q + 1 : ℕ) : ℤ) + 1) q := by
      rw [pastOf_eq_futOf, futOf_succ]
    rw [hL, hR]
    simp

theorem adjacent_denominator_lcm : adjacentDenominatorLcm := by
  intro C hC n u hu i p f hf hne
  have hodd := odd_of_offset hC
  obtain ⟨hk1, hd1, hg1⟩ := wrapRef_props C n hodd u hu i p f hf
  obtain ⟨hk2, hd2, hg2⟩ := wrapRef_props C n hodd u hu (i + 1) p f hf
  have hden := den_succ_eq C n u hu i
  rw [hden] at hd2 hg2
  obtain ⟨g, rfl⟩ : ∃ g, f = g + 1 := ⟨f - 1, by omega⟩
  have hx : u (i + 1 + g) ≠ (pastOf u i p).headD (u i) := by
    rw [pastOf_head]
    intro h
    apply hne
    rw [← h]
    congr 1
    push_cast; ring
  have hg := wrap_divisors_coprime (pastOf u i p) (u i) (futOf u (i + 1) g) (u (i + 1 + g)) hx
  have e1 : futOf u i (g + 1) ++ pastOf u i p = (u i :: futOf u (i + 1) g) ++ pastOf u i p := by
    rw [futOf_succ]
  have e2 : futOf u (i + 1) (g + 1) ++ pastOf u (i + 1) p =
      (futOf u (i + 1) g ++ [u (i + 1 + g)]) ++ (pastOf u i p ++ [u i]).drop 1 := by
    rw [futOf_snoc, pastOf_succ_drop]
  have hcop : IsCoprime (((closedPhase C (futOf u i (g + 1) ++ pastOf u i p)).den : ℕ) : ℤ)
      (((closedPhase C (futOf u (i + 1) (g + 1) ++ pastOf u (i + 1) p)).den : ℕ) : ℤ) := by
    rw [e1, e2]
    have h1 := Int.isCoprime_iff_gcd_eq_one.mpr hg
    exact (h1.of_isCoprime_of_dvd_left (den_closedPhase_dvd C _)).of_isCoprime_of_dvd_right
      (den_closedPhase_dvd C _)
  exact lcm_den_eq _ _ _ _ _ hcop hd1 hd2 hg1 hg2

/-! Claim 5: scaled adjacent denominators -/

theorem phaseVal_K_div (n : ℕ) (u : ℤ → Bool) (h : ℤ) :
    phaseVal K n u h / 5 = phaseVal K0 n u h := by
  unfold phaseVal closedPhase
  have hK : (K : ℚ) = 5 * K0 := by exact_mod_cast K_eq
  rw [hK]
  ring

theorem coprime_c (x y : Bool) (h : x ≠ y) :
    IsCoprime ((3 : ℤ) ^ rr x - 2 ^ ss x) ((3 : ℤ) ^ rr y - 2 ^ ss y) := by
  have hab : IsCoprime ((3 : ℤ) ^ 266) ((2 : ℤ) ^ 422) :=
    IsCoprime.pow (Int.isCoprime_iff_gcd_eq_one.mpr (by norm_num))
  have h1 : IsCoprime ((3 : ℤ) ^ 266 - 2 ^ 422) ((3 : ℤ) ^ 266) := by
    have := (hab.symm.neg_left).add_mul_left_left 1
    simpa [sub_eq_add_neg, add_comm] using this
  have h2 : IsCoprime ((3 : ℤ) ^ 266 - 2 ^ 422) ((3 : ℤ) ^ 266 + ((3 : ℤ) ^ 266 - 2 ^ 422) * 2) :=
    h1.add_mul_left_right 2
  have e : (3 : ℤ) ^ (266 + 1) - 2 ^ (422 + 1) = (3 : ℤ) ^ 266 + ((3 : ℤ) ^ 266 - 2 ^ 422) * 2 := by
    rw [pow_succ (3 : ℤ) 266, pow_succ (2 : ℤ) 422]
    generalize (3 : ℤ) ^ 266 = a
    generalize (2 : ℤ) ^ 422 = b
    ring
  cases x <;> cases y <;> simp only [rr, ss, Bool.toNat_false, Bool.toNat_true, add_zero] <;>
    simp only [ne_eq, not_true_eq_false] at h
  · rw [e]; exact h2
  · rw [e]; exact h2.symm

theorem scaled_props (n : ℕ) (u : ℤ → Bool) (hu : IsPeriodic n u) (i : ℤ) (k : ℚ)
    (hkdef : k = wrapCoord K (pastOf u i (n - 1)) (futOf u i n) (phaseVal K n u i) / 5) :
    Lp 6 k ∧ k.den ∣ (phaseVal K0 n u i).den ∧
      ∀ e : ℕ, k.den ∣ e →
        ((phaseVal K0 n u i).den : ℤ) ∣ (e : ℤ) * ((3 : ℤ) ^ rr (u i) - 2 ^ ss (u i)) := by
  obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by have := hu.1; omega⟩
  simp only [Nat.add_sub_cancel] at hkdef
  have hkdef0 := hkdef
  have hA5 := wrap_coordinate_identity (m + 1) u hu i
  simp only [Nat.add_sub_cancel] at hA5
  rw [hA5] at hkdef
  have hY1 := phaseVal_K_div (m + 1) u i
  have hY2 := phaseVal_K_div (m + 1) u (i + 1)
  set Y0 := phaseVal K0 (m + 1) u i with hY0
  set Y1 := phaseVal K0 (m + 1) u (i + 1) with hY1'
  have hk : k = (Y1 - Y0) / (2 * 3 ^ 266) := by
    rw [hkdef, ← hY1, ← hY2]; ring
  -- Lp 6
  have hk6 : Lp 6 k := by
    have hd := diff_six K (m + 1) K_odd u hu i m (m + 1) (Nat.succ_pos m)
    have hne : wD (futOf u i (m + 1) ++ pastOf u i m) ≠ 0 := by
      apply wD_ne_zero_of_ne_nil
      rw [futOf_succ]; simp
    have hκ : wrapCoord K (pastOf u i m) (futOf u i (m + 1)) (phaseVal K (m + 1) u i) =
        (wD (futOf u i (m + 1) ++ pastOf u i m) : ℚ) *
          ((phaseVal K (m + 1) u i - closedPhase K (futOf u i (m + 1) ++ pastOf u i m)) /
            ctxMod (pastOf u i m) (futOf u i (m + 1))) := by
      unfold wrapCoord closedPhase
      have : (wD (futOf u i (m + 1) ++ pastOf u i m) : ℚ) ≠ 0 := by exact_mod_cast hne
      field_simp
    have h1 : Lp 6 (wrapCoord K (pastOf u i m) (futOf u i (m + 1)) (phaseVal K (m + 1) u i)) := by
      rw [hκ]; exact (Lp.intCast 6 _).mul hd
    rw [hkdef0]
    exact Lp.div_natCast (m := 5) h1 (by norm_num)
  have hz1 : Y1 * (Y1.den : ℚ) = Y1.num := Rat.mul_den_eq_num Y1
  have hz0 : Y0 * (Y0.den : ℚ) = Y0.num := Rat.mul_den_eq_num Y0
  have hden : Y1.den = Y0.den := den_succ_eq K0 (m + 1) u hu i
  refine ⟨hk6, ?_, ?_⟩
  · have hint : ((2 * 3 ^ 266 * Y0.den : ℕ) : ℚ) * k = ((Y1.num - Y0.num : ℤ) : ℚ) := by
      push_cast
      rw [hk, ← hz1, ← hz0, hden]
      field_simp
    have h1 := den_dvd_of_isInt (by positivity) _ hint
    have hcop : Nat.Coprime k.den (2 * 3 ^ 266) :=
      Nat.Coprime.mul_right (Lp.two hk6) (Nat.Coprime.pow_right _ (Lp.three hk6))
    exact hcop.dvd_of_dvd_mul_left h1
  · intro e he
    obtain ⟨z, hz⟩ := isInt_of_den_dvd he
    have hstep := phaseVal_succ K0 (m + 1) u hu i
    unfold step at hstep
    rw [← hY0, ← hY1'] at hstep
    have hstep' : (2 : ℚ) ^ ss (u i) * Y1 = 3 ^ rr (u i) * Y0 + 2 ^ ss (u i) * K0 := by
      rw [hstep]; field_simp
    have hzk : (e : ℚ) * (Y1 - Y0) = z * (2 * 3 ^ 266) := by
      rw [hk] at hz
      field_simp at hz
      linear_combination hz
    have hE : (e : ℚ) * ((3 : ℚ) ^ rr (u i) - 2 ^ ss (u i)) * Y0 =
        2 ^ ss (u i) * (2 * 3 ^ 266 * z - e * K0) := by
      linear_combination (2 : ℚ) ^ ss (u i) * hzk - (e : ℚ) * hstep'
    have key : (((e : ℤ) * ((3 : ℤ) ^ rr (u i) - 2 ^ ss (u i)) * Y0.num : ℤ) : ℚ) =
        (((Y0.den : ℤ) * (2 ^ ss (u i) * (2 * 3 ^ 266 * z - e * K0)) : ℤ) : ℚ) := by
      push_cast
      linear_combination (Y0.den : ℚ) * hE - (e : ℚ) * ((3 : ℚ) ^ rr (u i) - 2 ^ ss (u i)) * hz0
    have key' := Int.cast_injective key
    have hdv : (Y0.den : ℤ) ∣ ((e : ℤ) * ((3 : ℤ) ^ rr (u i) - 2 ^ ss (u i))) * Y0.num :=
      ⟨_, key'⟩
    exact (rat_isCoprime Y0).dvd_of_dvd_mul_right hdv

theorem scaled_denominator_lcm : scaledDenominatorLcm := by
  intro n u hu i hne
  obtain ⟨hk1, hd1, hg1⟩ := scaled_props n u hu i _ rfl
  obtain ⟨hk2, hd2, hg2⟩ := scaled_props n u hu (i + 1) _ rfl
  rw [phaseVal_K_div]
  have hden := den_succ_eq K0 n u hu i
  rw [hden] at hd2 hg2
  exact lcm_den_eq _ _ _ _ _ (coprime_c _ _ hne) hd1 hd2 hg1 hg2

/-- The claim `statement` of L11906. -/
theorem claim : statement :=
  ⟨adjacent_identity, wrap_divisors_coprime, adjacent_denominator_lcm, five_scaling,
    wrap_coordinate_identity, scaled_denominator_lcm⟩

end Collatz.L11906
