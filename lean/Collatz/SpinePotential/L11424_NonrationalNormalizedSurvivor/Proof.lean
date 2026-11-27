/-
Collatz/SpinePotential/L11424_NonrationalNormalizedSurvivor/Proof.lean -- proof
of claim L11424.

Wiki claim: wiki/theory/spine_potential/paid_excursion/L11424_nonrational_normalized_survivor
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Literal source normalization: one shortcut step satisfies
  `2 T(x) = 3^e x + e` with `e = x mod 2` (`two_mul_collatzT`); four
  steps give `16 X_(n+1) = 3^(r(w)) X_n + carry(w)` and
  `O_(n+1) = O_n + r(w)` for the four-bit parity word `w = word m n`
  (`block_step`, `blockO_succ`), so `b_n = carry(w)` (`blockB_eq`). The
  complete 16-word check `carry_inj` (the carry determines the word) and
  `carry_three` (a nonzero carry is prime to 3) is kernel `decide`.
* `16 Y_(n+1) = Y_n + g_n` gives `(16 - z) Y(z) = 16 m + z G(z)`
  (`series_identity`), so a rational `Y` makes `G` rational
  (`rational_G_of_rational_Y`).
* Rationality forces a recurrence: `Q G = P` with `Q ≠ 0` gives, from the
  trailing coefficient of `Q`, a homogeneous forward recurrence of order
  `d` for the tail of `g` (`recurrence_of_rational`).
* Projective states: a window of `d` consecutive `g` equals `3^(-O_k)`
  times a function of the `d` parity words (`seriesG_scaled`, with the
  composite counts `compS`), so by pigeonhole two windows `n1 < n2`
  share their words; the recurrence propagates
  `3^(O_n2) g_(n2+i) = 3^(O_n1) g_(n1+i)` to every `i`, and comparison
  of 3-adic units (`eq_of_mul_three_pow`) gives `b_(n2+i) = b_(n1+i)`,
  hence periodic parity words (`exists_periodic_words`), in place of the
  prose's ℓ-adic valuation step.
* Eventual cycle (`no_periodic_words`): over a period the block map is
  `x -> (A x + B)/Q` with `A = 3^t`, `Q = 16^L` (`block_comp`);
  `D_j = Z_(j+1) - Z_j` obeys `Q^j D_j = A^j D_0`, so every `Q^j`
  divides `D_0` and the state repeats. Positivity then gives `A < Q`,
  while `sigma(m) = ∞` gives `16^n <= 3^(O_n)` (`sigma_top_bound`),
  contradicted after enough periods.
* `claim` composes these for `G`, and transfers to `Y`.
-/
import Collatz.SpinePotential.L11424_NonrationalNormalizedSurvivor.Statement
import Mathlib.Algebra.Order.Archimedean.Basic
import Mathlib.Algebra.Polynomial.Degree.TrailingDegree
import Mathlib.Data.Fintype.Pi
import Mathlib.Tactic

namespace Collatz.L11424

open Finset

/-! ## Literal source normalization -/

theorem two_mul_collatzT (x : ℕ) : 2 * collatzT x = 3 ^ (x % 2) * x + x % 2 := by
  rcases Nat.mod_two_eq_zero_or_one x with h | h
  · rw [collatzT_of_even h, h]; omega
  · rw [collatzT_of_odd h, h]; omega

theorem collatzT_pos {x : ℕ} (hx : 0 < x) : 0 < collatzT x := by
  rcases Nat.mod_two_eq_zero_or_one x with h | h
  · rw [collatzT_of_even h]; omega
  · rw [collatzT_of_odd h]; omega

theorem iterate_pos {m : ℕ} (hm : 0 < m) (j : ℕ) : 0 < collatzT^[j] m := by
  induction j with
  | zero => simpa using hm
  | succ j ih =>
    rw [Function.iterate_succ_apply']
    exact collatzT_pos ih

theorem blockX_pos {m : ℕ} (hm : 0 < m) (n : ℕ) : 0 < blockX m n :=
  iterate_pos hm _

/-- A four-bit parity word. -/
abbrev Word : Type := Bool × Bool × Bool × Bool

/-- The parity bit of `T^j(m)`. -/
def pbit (m j : ℕ) : Bool :=
  decide (collatzT^[j] m % 2 = 1)

/-- The four-step parity word of block `n`. -/
def word (m n : ℕ) : Word :=
  (pbit m (4 * n), pbit m (4 * n + 1), pbit m (4 * n + 2), pbit m (4 * n + 3))

/-- The number of odd letters of a word. -/
def wr (w : Word) : ℕ :=
  w.1.toNat + w.2.1.toNat + w.2.2.1.toNat + w.2.2.2.toNat

/-- The exact carry of a four-step word. -/
def carry (w : Word) : ℕ :=
  3 ^ w.2.2.2.toNat * (3 ^ w.2.2.1.toNat * (3 ^ w.2.1.toNat * w.1.toNat + 2 * w.2.1.toNat) +
    4 * w.2.2.1.toNat) + 8 * w.2.2.2.toNat

theorem carry_inj : ∀ w w' : Word, carry w = carry w' → w = w' := by
  decide

theorem carry_three : ∀ w : Word, 3 ∣ carry w → carry w = 0 := by
  decide

theorem pbit_toNat (m j : ℕ) : (pbit m j).toNat = collatzT^[j] m % 2 := by
  unfold pbit
  rcases Nat.mod_two_eq_zero_or_one (collatzT^[j] m) with h | h <;> simp [h]

theorem parityVec_eq (m j : ℕ) : parityVec m j = (pbit m j).toNat := by
  rw [pbit_toNat]; rfl

theorem step_eq (m j : ℕ) :
    2 * collatzT^[j + 1] m = 3 ^ (pbit m j).toNat * collatzT^[j] m + (pbit m j).toNat := by
  rw [pbit_toNat, Function.iterate_succ_apply']
  exact two_mul_collatzT _

theorem block_step (m n : ℕ) :
    16 * blockX m (n + 1) = 3 ^ wr (word m n) * blockX m n + carry (word m n) := by
  have h0 := step_eq m (4 * n)
  have h1 := step_eq m (4 * n + 1)
  have h2 := step_eq m (4 * n + 2)
  have h3 := step_eq m (4 * n + 3)
  unfold blockX wr carry word
  simp only
  rw [show 4 * (n + 1) = 4 * n + 3 + 1 by ring]
  set e0 := (pbit m (4 * n)).toNat
  set e1 := (pbit m (4 * n + 1)).toNat
  set e2 := (pbit m (4 * n + 2)).toNat
  set e3 := (pbit m (4 * n + 3)).toNat
  rw [show 4 * n + 1 = 4 * n + 0 + 1 by ring] at h0
  rw [show 4 * n + 2 = 4 * n + 1 + 1 by ring] at h1
  rw [show 4 * n + 3 = 4 * n + 2 + 1 by ring] at h2
  simp only [add_zero] at h0
  zify at h0 h1 h2 h3 ⊢
  rw [pow_add, pow_add, pow_add]
  linear_combination 8 * h3 + 4 * (3 : ℤ) ^ e3 * h2 + 2 * (3 : ℤ) ^ e3 * (3 : ℤ) ^ e2 * h1 +
    (3 : ℤ) ^ e3 * (3 : ℤ) ^ e2 * (3 : ℤ) ^ e1 * h0

theorem blockO_succ (m n : ℕ) : blockO m (n + 1) = blockO m n + wr (word m n) := by
  unfold blockO oddSteps wr word
  rw [show 4 * (n + 1) = 4 * n + 3 + 1 by ring]
  simp only [sum_range_succ, parityVec_eq]
  ring

theorem blockB_eq (m n : ℕ) : blockB m n = carry (word m n) := by
  unfold blockB
  rw [blockO_succ, Nat.add_sub_cancel_left]
  have := block_step m n
  zify at this
  rw [this]; ring

/-! ## Composite block maps -/

/-- The odd count over the first `ℓ` words of `w`. -/
def compS (w : ℕ → Word) : ℕ → ℕ
  | 0 => 0
  | ℓ + 1 => compS w ℓ + wr (w ℓ)

/-- The carry of the composite of the first `ℓ` block maps of `w`. -/
def compB (w : ℕ → Word) : ℕ → ℕ
  | 0 => 0
  | ℓ + 1 => 3 ^ wr (w ℓ) * compB w ℓ + 16 ^ ℓ * carry (w ℓ)

theorem compS_congr {w w' : ℕ → Word} {ℓ : ℕ} (h : ∀ j < ℓ, w j = w' j) :
    compS w ℓ = compS w' ℓ := by
  induction ℓ with
  | zero => rfl
  | succ ℓ ih =>
    simp only [compS]
    rw [ih (fun j hj => h j (by omega)), h ℓ (by omega)]

theorem compB_congr {w w' : ℕ → Word} {ℓ : ℕ} (h : ∀ j < ℓ, w j = w' j) :
    compB w ℓ = compB w' ℓ := by
  induction ℓ with
  | zero => rfl
  | succ ℓ ih =>
    simp only [compB]
    rw [ih (fun j hj => h j (by omega)), h ℓ (by omega)]

theorem blockO_add (m n ℓ : ℕ) :
    blockO m (n + ℓ) = blockO m n + compS (fun j => word m (n + j)) ℓ := by
  induction ℓ with
  | zero => rfl
  | succ ℓ ih =>
    rw [← add_assoc, blockO_succ, ih]
    simp only [compS]
    ring

theorem block_comp (m n ℓ : ℕ) :
    16 ^ ℓ * blockX m (n + ℓ) =
      3 ^ compS (fun j => word m (n + j)) ℓ * blockX m n + compB (fun j => word m (n + j)) ℓ := by
  induction ℓ with
  | zero => simp [compS, compB]
  | succ ℓ ih =>
    rw [← add_assoc]
    simp only [compS, compB]
    have hs := block_step m (n + ℓ)
    calc 16 ^ (ℓ + 1) * blockX m (n + ℓ + 1)
        = 16 ^ ℓ * (16 * blockX m (n + ℓ + 1)) := by ring
      _ = 16 ^ ℓ * (3 ^ wr (word m (n + ℓ)) * blockX m (n + ℓ) + carry (word m (n + ℓ))) := by
          rw [hs]
      _ = 3 ^ wr (word m (n + ℓ)) * (16 ^ ℓ * blockX m (n + ℓ)) +
            16 ^ ℓ * carry (word m (n + ℓ)) := by ring
      _ = _ := by rw [ih]; ring

/-- `3^(O_n) g_(n+i)` is a function of the words `n, …, n+i`. -/
theorem seriesG_scaled (m n i : ℕ) :
    seriesG m (n + i) * 3 ^ blockO m n =
      (carry (word m (n + i)) : ℚ) / 3 ^ compS (fun j => word m (n + j)) (i + 1) := by
  unfold seriesG
  rw [blockB_eq, show n + i + 1 = n + (i + 1) by ring, blockO_add, pow_add]
  push_cast
  field_simp

/-! ## The series identity -/

theorem seriesY_succ (m n : ℕ) :
    16 * seriesY m (n + 1) = seriesY m n + seriesG m n := by
  unfold seriesY seriesG
  have hb : (blockB m n : ℚ) = 16 * (blockX m (n + 1) : ℚ) -
      3 ^ wr (word m n) * (blockX m n : ℚ) := by
    unfold blockB
    rw [blockO_succ, Nat.add_sub_cancel_left]
    push_cast; ring
  rw [hb, blockO_succ, pow_add]
  field_simp
  ring

theorem series_identity (m : ℕ) :
    (PowerSeries.C (16 : ℚ) - PowerSeries.X) * PowerSeries.mk (seriesY m) =
      PowerSeries.C (16 * (m : ℚ)) + PowerSeries.X * PowerSeries.mk (seriesG m) := by
  ext n
  rcases n with _ | n
  · simp [sub_mul, seriesY, blockX, blockO, oddSteps]
  · rw [sub_mul, map_sub, map_add, PowerSeries.coeff_C_mul, PowerSeries.coeff_succ_X_mul,
      PowerSeries.coeff_succ_X_mul, PowerSeries.coeff_C, PowerSeries.coeff_mk,
      PowerSeries.coeff_mk, PowerSeries.coeff_mk]
    simp only [Nat.succ_ne_zero, ite_false, zero_add]
    linarith [seriesY_succ m n]

theorem rational_G_of_rational_Y (m : ℕ)
    (h : IsRationalSeries (PowerSeries.mk (seriesY m))) :
    IsRationalSeries (PowerSeries.mk (seriesG m)) := by
  obtain ⟨P, Q, hQ, hPQ⟩ := h
  refine ⟨(Polynomial.C 16 - Polynomial.X) * P - Polynomial.C (16 * (m : ℚ)) * Q,
    Polynomial.X * Q, mul_ne_zero Polynomial.X_ne_zero hQ, ?_⟩
  have hs := series_identity m
  push_cast
  rw [← hPQ]
  calc PowerSeries.X * (Q : PowerSeries ℚ) * PowerSeries.mk (seriesG m)
      = (Q : PowerSeries ℚ) * (PowerSeries.X * PowerSeries.mk (seriesG m)) := by ring
    _ = (Q : PowerSeries ℚ) * ((PowerSeries.C (16 : ℚ) - PowerSeries.X) *
          PowerSeries.mk (seriesY m) - PowerSeries.C (16 * (m : ℚ))) := by
        rw [hs]; ring
    _ = _ := by ring

/-! ## Rationality forces a recurrence -/

theorem recurrence_of_rational (g : ℕ → ℚ) (P Q : Polynomial ℚ) (hQ : Q ≠ 0)
    (h : (Q : PowerSeries ℚ) * PowerSeries.mk g = (P : PowerSeries ℚ)) :
    ∃ K d : ℕ, ∃ c : ℕ → ℚ, ∀ k, K ≤ k → g (k + d) = ∑ j ∈ range d, c j * g (k + j) := by
  set i0 := Q.natTrailingDegree with hi0
  set e := Q.natDegree with he
  have hi0e : i0 ≤ e := Polynomial.natTrailingDegree_le_natDegree Q
  set d := e - i0 with hd
  have hq0 : Q.coeff i0 ≠ 0 := by
    have := mt Polynomial.trailingCoeff_eq_zero.mp hQ
    exact this
  refine ⟨P.natDegree + 1, d, fun j => -Q.coeff (e - j) / Q.coeff i0, ?_⟩
  intro k hk
  have hn := congrArg (PowerSeries.coeff (k + e)) h
  rw [Polynomial.coeff_coe, Polynomial.coeff_eq_zero_of_natDegree_lt (by omega),
    PowerSeries.coeff_mul, Finset.Nat.sum_antidiagonal_eq_sum_range_succ
      (fun a b => PowerSeries.coeff a (Q : PowerSeries ℚ) * PowerSeries.coeff b (PowerSeries.mk g))]
    at hn
  simp only [Polynomial.coeff_coe, PowerSeries.coeff_mk] at hn
  have hsub : ∑ i ∈ range (k + e).succ, Q.coeff i * g (k + e - i) =
      ∑ i ∈ Ico i0 (e + 1), Q.coeff i * g (k + e - i) := by
    symm
    apply Finset.sum_subset
    · intro i hi
      simp only [Finset.mem_Ico] at hi
      simp only [Finset.mem_range]
      omega
    · intro i _ hi
      simp only [Finset.mem_Ico, not_and_or, not_le, not_lt] at hi
      rcases hi with hi | hi
      · rw [Polynomial.coeff_eq_zero_of_lt_natTrailingDegree hi, zero_mul]
      · rw [Polynomial.coeff_eq_zero_of_natDegree_lt (by omega), zero_mul]
  rw [hsub, Finset.sum_Ico_eq_sum_range, show e + 1 - i0 = d + 1 by omega,
    ← Finset.sum_range_reflect, Finset.sum_range_succ] at hn
  have hterm : ∀ j ∈ range (d + 1), Q.coeff (i0 + (d + 1 - 1 - j)) * g (k + e - (i0 + (d + 1 - 1 - j)))
      = Q.coeff (e - j) * g (k + j) := by
    intro j hj
    simp only [Finset.mem_range] at hj
    rw [show i0 + (d + 1 - 1 - j) = e - j by omega, show k + e - (e - j) = k + j by omega]
  rw [Finset.sum_congr rfl (fun j hj => hterm j (Finset.mem_range.mpr
    (by simp only [Finset.mem_range] at hj; omega))), hterm d (by simp),
    show e - d = i0 by omega] at hn
  have hsum : ∑ j ∈ range d, -Q.coeff (e - j) / Q.coeff i0 * g (k + j) =
      -(∑ j ∈ range d, Q.coeff (e - j) * g (k + j)) / Q.coeff i0 := by
    rw [neg_div, Finset.sum_div, ← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl (fun j _ => ?_)
    ring
  rw [hsum]
  field_simp
  linear_combination hn

/-! ## Projective states and periodic parity words -/

/-- Comparison of 3-adic units: `a 3^s = b 3^t` with `a, b` either zero
or prime to 3 forces `a = b`. -/
theorem eq_of_mul_three_pow (a b s t : ℕ) (h : a * 3 ^ s = b * 3 ^ t)
    (ha : 3 ∣ a → a = 0) (hb : 3 ∣ b → b = 0) : a = b := by
  rcases le_total s t with hst | hst
  · obtain ⟨δ, rfl⟩ := Nat.exists_eq_add_of_le hst
    have h' : a = b * 3 ^ δ := by
      apply Nat.eq_of_mul_eq_mul_right (pow_pos (by norm_num : 0 < 3) s)
      rw [h, pow_add]; ring
    rcases δ with _ | δ
    · simpa using h'
    · have ha0 : a = 0 := ha ⟨b * 3 ^ δ, by rw [h', pow_succ]; ring⟩
      rw [ha0] at h' ⊢
      rcases Nat.mul_eq_zero.mp h'.symm with hb0 | hb0
      · exact hb0.symm
      · exact absurd hb0 (by positivity)
  · obtain ⟨δ, rfl⟩ := Nat.exists_eq_add_of_le hst
    have h' : a * 3 ^ δ = b := by
      apply Nat.eq_of_mul_eq_mul_right (pow_pos (by norm_num : 0 < 3) t)
      rw [← h, pow_add]; ring
    rcases δ with _ | δ
    · simpa using h'
    · have hb0 : b = 0 := hb ⟨a * 3 ^ δ, by rw [← h', pow_succ]; ring⟩
      rw [hb0] at h' ⊢
      rcases Nat.mul_eq_zero.mp h' with ha0 | ha0
      · exact ha0
      · exact absurd ha0 (by positivity)

/-- A rational carry series has eventually periodic parity words. -/
theorem exists_periodic_words (m : ℕ) (hrat : IsRationalSeries (PowerSeries.mk (seriesG m))) :
    ∃ n1 L : ℕ, 0 < L ∧ ∀ i, word m (n1 + L + i) = word m (n1 + i) := by
  obtain ⟨P, Q, hQ, h⟩ := hrat
  obtain ⟨K, d, c, hrec⟩ := recurrence_of_rational _ P Q hQ h
  let f : ℕ → (Fin d → Word) := fun k i => word m (K + k + i)
  obtain ⟨x, y, hxy, hf⟩ := Finite.exists_ne_map_eq_of_infinite f
  wlog hlt : x < y generalizing x y
  · exact this y x hxy.symm hf.symm (by omega)
  set n1 := K + x with hn1
  set L := y - x with hL
  have hw : ∀ i < d, word m (n1 + L + i) = word m (n1 + i) := by
    intro i hi
    have := congrFun hf ⟨i, hi⟩
    simp only [f] at this
    rw [show n1 + L = K + y by omega]
    exact this.symm
  have hscale : ∀ i, seriesG m (n1 + L + i) * 3 ^ blockO m (n1 + L) =
      seriesG m (n1 + i) * 3 ^ blockO m n1 := by
    intro i
    induction i using Nat.strong_induction_on with
    | _ i ih =>
    by_cases hi : i < d
    · rw [seriesG_scaled, seriesG_scaled, hw i hi,
        compS_congr (w := fun j => word m (n1 + L + j)) (w' := fun j => word m (n1 + j))
          (fun j hj => hw j (by omega))]
    · obtain ⟨i', rfl⟩ : ∃ i', i = i' + d := ⟨i - d, by omega⟩
      rw [show n1 + L + (i' + d) = n1 + L + i' + d by ring,
        show n1 + (i' + d) = n1 + i' + d by ring, hrec _ (by omega), hrec _ (by omega),
        Finset.sum_mul, Finset.sum_mul]
      refine Finset.sum_congr rfl (fun j hj => ?_)
      rw [Finset.mem_range] at hj
      rw [mul_assoc, mul_assoc, show n1 + L + i' + j = n1 + L + (i' + j) by ring,
        show n1 + i' + j = n1 + (i' + j) by ring, ih (i' + j) (by omega)]
  refine ⟨n1, L, by omega, fun i => ?_⟩
  have h1 := hscale i
  rw [seriesG_scaled, seriesG_scaled, div_eq_div_iff (by positivity) (by positivity)] at h1
  have h2 : carry (word m (n1 + L + i)) * 3 ^ compS (fun j => word m (n1 + j)) (i + 1) =
      carry (word m (n1 + i)) * 3 ^ compS (fun j => word m (n1 + L + j)) (i + 1) := by
    exact_mod_cast h1
  exact carry_inj _ _ (eq_of_mul_three_pow _ _ _ _ h2 (carry_three _) (carry_three _))

/-! ## Eventually periodic words force a cycle -/

theorem sigma_top_bound (m : ℕ) (hs : sigma m = ⊤) (u : ℕ) (hu : 1 ≤ u) :
    2 ^ u ≤ 3 ^ oddSteps m u := by
  unfold sigma at hs
  split_ifs at hs with hex
  · simp at hs
  · push Not at hex
    have := hex u hu
    rw [le_div_iff₀ (by positivity), one_mul] at this
    exact_mod_cast this

theorem no_periodic_words (m : ℕ) (hm : 0 < m) (hs : sigma m = ⊤) (n1 L : ℕ) (hL : 0 < L)
    (hper : ∀ i, word m (n1 + L + i) = word m (n1 + i)) : False := by
  have hper' : ∀ j i, word m (n1 + j * L + i) = word m (n1 + i) := by
    intro j
    induction j with
    | zero => simp
    | succ j ih =>
      intro i
      rw [show n1 + (j + 1) * L + i = n1 + L + (j * L + i) by ring, hper, ← add_assoc, ih]
  set w0 : ℕ → Word := fun i => word m (n1 + i) with hw0
  set t := compS w0 L with ht
  set B := compB w0 L with hB
  have hcongr : ∀ j, (fun i => word m (n1 + j * L + i)) = w0 := fun j => funext (hper' j)
  have hZ : ∀ j, 16 ^ L * blockX m (n1 + (j + 1) * L) = 3 ^ t * blockX m (n1 + j * L) + B := by
    intro j
    have := block_comp m (n1 + j * L) L
    rw [hcongr j] at this
    rw [show n1 + (j + 1) * L = n1 + j * L + L by ring]
    exact this
  have hO : ∀ j, blockO m (n1 + j * L) = blockO m n1 + j * t := by
    intro j
    induction j with
    | zero => simp
    | succ j ih =>
      rw [show n1 + (j + 1) * L = n1 + j * L + L by ring, blockO_add, hcongr j, ih]
      ring
  -- the drift `D_j = Z_(j+1) - Z_j` obeys `Q^j D_j = A^j D_0`
  set Z : ℕ → ℤ := fun j => (blockX m (n1 + j * L) : ℤ) with hZdef
  have hZ' : ∀ j, (16 : ℤ) ^ L * Z (j + 1) = 3 ^ t * Z j + B := by
    intro j
    simp only [Z]
    exact_mod_cast hZ j
  have hD : ∀ j, ((16 : ℤ) ^ L) ^ j * (Z (j + 1) - Z j) = ((3 : ℤ) ^ t) ^ j * (Z 1 - Z 0) := by
    intro j
    induction j with
    | zero => simp
    | succ j ih =>
      have h1 := hZ' (j + 1)
      have h2 := hZ' j
      calc ((16 : ℤ) ^ L) ^ (j + 1) * (Z (j + 1 + 1) - Z (j + 1))
          = ((16 : ℤ) ^ L) ^ j * ((16 : ℤ) ^ L * Z (j + 1 + 1) - (16 : ℤ) ^ L * Z (j + 1)) := by
            ring
        _ = (3 : ℤ) ^ t * (((16 : ℤ) ^ L) ^ j * (Z (j + 1) - Z j)) := by rw [h1, h2]; ring
        _ = ((3 : ℤ) ^ t) ^ (j + 1) * (Z 1 - Z 0) := by rw [ih]; ring
  have hcop : IsCoprime ((16 : ℤ) ^ L) ((3 : ℤ) ^ t) := by
    apply IsCoprime.pow
    rw [Int.isCoprime_iff_gcd_eq_one]
    rfl
  have hdvd : ∀ j, ((16 : ℤ) ^ L) ^ j ∣ (Z 1 - Z 0) := fun j =>
    (hcop.pow (m := j) (n := j)).dvd_of_dvd_mul_left ⟨_, (hD j).symm⟩
  have hD0 : Z 1 - Z 0 = 0 := by
    apply Int.eq_zero_of_dvd_of_natAbs_lt_natAbs (hdvd (Z 1 - Z 0).natAbs)
    rw [Int.natAbs_pow, Int.natAbs_pow]
    set N := (Z 1 - Z 0).natAbs
    calc N < 2 ^ N := Nat.lt_two_pow_self
      _ ≤ ((Int.natAbs 16) ^ L) ^ N := by
        apply Nat.pow_le_pow_left
        calc 2 ≤ 16 := by norm_num
          _ = (Int.natAbs 16) ^ 1 := by norm_num
          _ ≤ (Int.natAbs 16) ^ L := Nat.pow_le_pow_right (by norm_num) hL
  have hfix : 16 ^ L * blockX m n1 = 3 ^ t * blockX m n1 + B := by
    have h0 := hZ 0
    have h10 : blockX m (n1 + 1 * L) = blockX m (n1 + 0 * L) := by
      simp only [Z] at hD0
      omega
    rw [h10] at h0
    simpa using h0
  have hX := blockX_pos hm n1
  have hlt : 3 ^ t < 16 ^ L := by
    have hle : 3 ^ t ≤ 16 ^ L := by
      by_contra hc
      push Not at hc
      have := Nat.mul_lt_mul_of_pos_right hc hX
      omega
    have hne : 3 ^ t ≠ 16 ^ L := by
      intro h
      have h2 : 2 ∣ 3 ^ t := h ▸ dvd_pow (by norm_num : 2 ∣ 16) hL.ne'
      have h3 : Odd (3 ^ t) := Odd.pow (by decide)
      exact (Nat.not_even_iff_odd.mpr h3) (even_iff_two_dvd.mpr h2)
    omega
  -- `sigma(m) = ∞` keeps `3^(O_n) ≥ 16^n`
  have hb : ∀ j, 1 ≤ j → (16 ^ L) ^ j ≤ 3 ^ blockO m n1 * (3 ^ t) ^ j := by
    intro j hj
    have hsig := sigma_top_bound m hs (4 * (n1 + j * L)) (by nlinarith)
    calc (16 ^ L) ^ j ≤ 16 ^ n1 * (16 ^ L) ^ j := Nat.le_mul_of_pos_left _ (by positivity)
      _ = 2 ^ (4 * (n1 + j * L)) := by
        rw [pow_mul 2 4, show (2 : ℕ) ^ 4 = 16 by norm_num, pow_add, mul_comm j L, pow_mul]
      _ ≤ 3 ^ oddSteps m (4 * (n1 + j * L)) := hsig
      _ = 3 ^ blockO m n1 * (3 ^ t) ^ j := by
        rw [show oddSteps m (4 * (n1 + j * L)) = blockO m (n1 + j * L) from rfl, hO, pow_add,
          ← pow_mul, mul_comm t j]
  obtain ⟨j, hj⟩ := exists_pow_lt_of_lt_one (x := (1 : ℚ) / 3 ^ blockO m n1)
    (y := (3 : ℚ) ^ t / 16 ^ L) (by positivity)
    (by rw [div_lt_one (by positivity)]; exact_mod_cast hlt)
  have hj1 : ((3 : ℚ) ^ t / 16 ^ L) ^ (j + 1) < 1 / 3 ^ blockO m n1 :=
    lt_of_le_of_lt (pow_le_pow_of_le_one (by positivity)
      (by rw [div_le_one (by positivity)]; exact_mod_cast hlt.le) (by omega)) hj
  rw [div_pow, div_lt_div_iff₀ (by positivity) (by positivity), one_mul] at hj1
  have hc := hb (j + 1) (by omega)
  have hc' : ((16 : ℚ) ^ L) ^ (j + 1) ≤ 3 ^ blockO m n1 * ((3 : ℚ) ^ t) ^ (j + 1) := by
    exact_mod_cast hc
  linarith

/-! ## The claim -/

theorem claim : statement := by
  intro m hm hs
  have hG : ¬ IsRationalSeries (PowerSeries.mk (seriesG m)) := by
    intro h
    obtain ⟨n1, L, hL, hper⟩ := exists_periodic_words m h
    exact no_periodic_words m hm hs n1 L hL hper
  exact ⟨fun h => hG (rational_G_of_rational_Y m h), hG⟩

end Collatz.L11424
