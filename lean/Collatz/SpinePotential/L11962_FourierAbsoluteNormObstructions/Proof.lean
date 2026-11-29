/-
Collatz/SpinePotential/L11962_FourierAbsoluteNormObstructions/Proof.lean
-- proof of claim L11962.

Wiki claim: wiki/theory/spine_potential/L11962_fourier_absolute_norm_obstructions
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Parity calculus: `oddCount_even`, `oddCount_odd` split the shortcut
  orbit by the first parity, `oddCount_add` gives `2^n`-periodicity, and
  `kernelF_even`, `kernelF_odd`, `kernelF_add` transfer this to `f_n`.
* Reindexing: `sum_reindex` rewrites a sum of a periodic function over
  one period along an affine unit change of variable; with `inv3_spec` it
  turns the odd half of `phi_n` into `phi_(n-1)` at the frequency
  `k 3^(-1)` (`recurrence_aux`), giving the recurrence and mean one.
* Block operator: `blockOp_phi` composes the recurrence, `blockOp_le`
  bounds every row by the incoming sup norm, and `blockOp_one_near` shows
  that at frequency `3^j` with `b <= j` the constant vector is sent within
  `b * 2 pi 3^J / 2^(n-b)` of one (all path phases are near one); hence
  the supremum is one and no contraction factor below one exists.
* Atomic law: `Fourier_inversion` (orthogonality of characters,
  `sum_char`) gives `sum_x h(x) f_n(x+d) = sum_k phi_n(k) H_n(k) e(kd/2^n)`;
  with `d = -1 - x0` and `oddCount n (-1) = n` the atom contributes
  `w (z/a)^n` and the rest is nonnegative.
-/
import Collatz.SpinePotential.L11962_FourierAbsoluteNormObstructions.Statement

namespace Collatz.L11962

lemma stepT_even (y : ℤ) : stepT (2 * y) = y := by
  unfold stepT; split_ifs <;> omega

lemma stepT_odd (y : ℤ) : stepT (2 * y + 1) = 3 * y + 2 := by
  unfold stepT; split_ifs <;> omega

lemma oddCount_even (n : ℕ) (y : ℤ) : oddCount (n + 1) (2 * y) = oddCount n y := by
  have h : (2 * y) % 2 = 0 := by omega
  simp [oddCount, h, stepT_even]

lemma oddCount_odd (n : ℕ) (y : ℤ) :
    oddCount (n + 1) (2 * y + 1) = 1 + oddCount n (3 * y + 2) := by
  simp [oddCount, stepT_odd]

lemma oddCount_add (n : ℕ) : ∀ (x m : ℤ), oddCount n (x + 2 ^ n * m) = oddCount n x := by
  induction n with
  | zero => intro x m; simp [oddCount]
  | succ n ih =>
    intro x m
    obtain ⟨y, hy | hy⟩ : ∃ y, x = 2 * y ∨ x = 2 * y + 1 := ⟨x / 2, by omega⟩
    · have : x + 2 ^ (n + 1) * m = 2 * (y + 2 ^ n * m) := by rw [hy]; ring
      rw [this, hy, oddCount_even, oddCount_even, ih]
    · have : x + 2 ^ (n + 1) * m = 2 * (y + 2 ^ n * m) + 1 := by rw [hy]; ring
      rw [this, hy, oddCount_odd, oddCount_odd]
      have h2 : 3 * (y + 2 ^ n * m) + 2 = (3 * y + 2) + 2 ^ n * (3 * m) := by ring
      rw [h2, ih]

lemma oddCount_neg_one (n : ℕ) : oddCount n (-1) = n := by
  induction n with
  | zero => simp [oddCount]
  | succ n ih =>
    have h2 : stepT (-1) = -1 := by unfold stepT; simp
    simp [oddCount, h2, ih]
    omega

lemma kernelF_even (q : ℝ) (n : ℕ) (y : ℤ) :
    kernelF q (n + 1) (2 * y) = kernelF q n y / ((1 + (3 : ℝ) ^ q) / 2) := by
  unfold kernelF
  rw [oddCount_even, pow_succ]
  field_simp

lemma kernelF_odd (q : ℝ) (n : ℕ) (y : ℤ) :
    kernelF q (n + 1) (2 * y + 1) =
      (3 : ℝ) ^ q * kernelF q n (3 * y + 2) / ((1 + (3 : ℝ) ^ q) / 2) := by
  unfold kernelF
  rw [oddCount_odd, pow_succ, pow_add, pow_one]
  field_simp

lemma kernelF_add (q : ℝ) (n : ℕ) (x m : ℤ) : kernelF q n (x + 2 ^ n * m) = kernelF q n x := by
  unfold kernelF; rw [oddCount_add]

lemma inv3_spec (n : ℕ) : 3 * inv3 n ≡ 1 [ZMOD 2 ^ n] := by
  have hc : Nat.Coprime 3 (2 ^ n) := Nat.Coprime.pow_right _ (by norm_num)
  have h := ZMod.coe_mul_inv_eq_one 3 hc
  have h2 : (((3 * inv3 n : ℤ)) : ZMod (2 ^ n)) = ((1 : ℤ) : ZMod (2 ^ n)) := by
    unfold inv3
    push_cast
    simpa using h
  have h3 := (ZMod.intCast_eq_intCast_iff (3 * inv3 n) 1 (2 ^ n)).1 h2
  simpa using h3

lemma periodic_mod {G : ℤ → ℂ} {N : ℤ} (hG : Function.Periodic G N) (z : ℤ) :
    G (z % N) = G z := by
  have := (hG.int_mul (z / N)) (z % N)
  simp only [Int.cast_id] at this
  rw [show z % N + z / N * N = z by rw [mul_comm]; exact Int.emod_add_mul_ediv z N] at this
  exact this.symm

lemma sum_reindex (N : ℕ) (hN : 0 < N) (G : ℤ → ℂ) (hG : Function.Periodic G (N : ℤ))
    (c c' t : ℤ) (hcc : c * c' ≡ 1 [ZMOD N]) :
    ∑ y ∈ Finset.range N, G y = ∑ u ∈ Finset.range N, G (c * u + t) := by
  symm
  refine Finset.sum_nbij' (fun u => ((c * u + t) % N).toNat)
    (fun y => ((c' * (y - t)) % N).toNat) ?_ ?_ ?_ ?_ ?_
  · intro u _
    simp only [Finset.mem_range]
    have h0 : 0 ≤ (c * u + t) % N := Int.emod_nonneg _ (by omega)
    have h1 : (c * u + t) % N < N := Int.emod_lt_of_pos _ (by omega)
    omega
  · intro u _
    simp only [Finset.mem_range]
    have h0 : 0 ≤ (c' * (u - t)) % N := Int.emod_nonneg _ (by omega)
    have h1 : (c' * (u - t)) % N < N := Int.emod_lt_of_pos _ (by omega)
    omega
  · intro u hu
    simp only [Finset.mem_range] at hu
    have h0 : 0 ≤ (c * u + t) % N := Int.emod_nonneg _ (by omega)
    have e1 : (((c * u + t) % N).toNat : ℤ) = (c * u + t) % N := Int.toNat_of_nonneg h0
    rw [e1]
    have e2 : c' * ((c * u + t) % N - t) ≡ u [ZMOD N] := by
      have a1 : (c * u + t) % N ≡ c * u + t [ZMOD N] := Int.mod_modEq _ _
      have a2 := (a1.sub_right t).mul_left c'
      have a3 : c' * (c * u + t - t) = (c * c') * u := by ring
      rw [a3] at a2
      have a4 := (hcc.mul_right u)
      simp only [one_mul] at a4
      exact a2.trans a4
    have e3 : (c' * ((c * u + t) % N - t)) % N = u := by
      rw [e2]; exact Int.emod_eq_of_lt (by omega) (by omega)
    rw [e3]; simp
  · intro y hy
    simp only [Finset.mem_range] at hy
    have h0 : 0 ≤ (c' * (y - t)) % N := Int.emod_nonneg _ (by omega)
    have e1 : (((c' * (y - t)) % N).toNat : ℤ) = (c' * (y - t)) % N := Int.toNat_of_nonneg h0
    rw [e1]
    have e2 : c * ((c' * (y - t)) % N) + t ≡ y [ZMOD N] := by
      have a1 : (c' * (y - t)) % N ≡ c' * (y - t) [ZMOD N] := Int.mod_modEq _ _
      have a2 := ((a1.mul_left c).add_right t)
      have a3 : c * (c' * (y - t)) + t = (c * c') * (y - t) + t := by ring
      rw [a3] at a2
      have a4 : (c * c') * (y - t) + t ≡ 1 * (y - t) + t [ZMOD N] := hcc.mul_right _ |>.add_right t
      refine a2.trans (a4.trans ?_)
      simp
    have e3 : (c * ((c' * (y - t)) % N) + t) % N = y := by
      rw [e2]; exact Int.emod_eq_of_lt (by omega) (by omega)
    rw [e3]; simp
  · intro u _
    have h0 : 0 ≤ (c * u + t) % N := Int.emod_nonneg _ (by omega)
    have e1 : (((c * u + t) % N).toNat : ℤ) = (c * u + t) % N := Int.toNat_of_nonneg h0
    rw [e1]
    exact (periodic_mod hG _).symm

lemma sum_range_two_mul (F : ℕ → ℂ) (N : ℕ) :
    ∑ x ∈ Finset.range (2 * N), F x = ∑ y ∈ Finset.range N, (F (2 * y) + F (2 * y + 1)) := by
  induction N with
  | zero => simp
  | succ N ih =>
    rw [show 2 * (N + 1) = 2 * N + 1 + 1 by ring, Finset.sum_range_succ, Finset.sum_range_succ,
      ih, Finset.sum_range_succ]
    ring

lemma eFun_add (a b : ℝ) : eFun (a + b) = eFun a * eFun b := by
  unfold eFun; rw [← Complex.exp_add]; congr 1; push_cast; ring

lemma eFun_int (n : ℤ) : eFun (n : ℝ) = 1 := by
  unfold eFun
  have := Complex.exp_int_mul_two_pi_mul_I n
  rw [← this]; congr 1; push_cast; ring

lemma eFun_add_int (a : ℝ) (n : ℤ) : eFun (a + n) = eFun a := by
  rw [eFun_add, eFun_int, mul_one]

lemma phi_sum (q : ℝ) (m : ℕ) (k : ℤ) :
    ∑ x ∈ Finset.range (2 ^ m), (kernelF q m x : ℂ) * eFun (-((k : ℝ) * (x : ℝ) / 2 ^ m)) =
      2 ^ m * phi q m k := by
  unfold phi
  have : (2 : ℂ) ^ m ≠ 0 := pow_ne_zero _ (by norm_num)
  field_simp

lemma odd_term (q : ℝ) (m : ℕ) (k c j : ℤ) (hj : 3 * c - 1 = 2 ^ (m + 1) * j) (u : ℤ) :
    ((((3 : ℝ) ^ q : ℝ) : ℂ) / ((1 + (((3 : ℝ) ^ q : ℝ) : ℂ)) / 2)) *
      (kernelF q m (3 * (c * u + -2 * c) + 2) : ℂ) *
      eFun (-((k : ℝ) * (2 * ((c * u + -2 * c : ℤ) : ℝ) + 1) / 2 ^ (m + 1))) =
    ((((3 : ℝ) ^ q : ℝ) : ℂ) / ((1 + (((3 : ℝ) ^ q : ℝ) : ℂ)) / 2)) * eFun ((k : ℝ) * (c : ℝ) / 2 ^ (m + 1)) *
      ((kernelF q m u : ℂ) * eFun (-(((k * c : ℤ) : ℝ) * (u : ℝ) / 2 ^ m))) := by
  have h1 : 3 * (c * u + -2 * c) + 2 = u + 2 ^ m * (2 * j * (u - 2)) := by
    have : (2 : ℤ) ^ (m + 1) = 2 ^ m * 2 := by ring
    rw [this] at hj
    linear_combination (u - 2) * hj
  have h2 : kernelF q m (3 * (c * u + -2 * c) + 2) = kernelF q m u := by
    rw [h1, kernelF_add]
  have hjR : (3 : ℝ) * c - 1 = 2 ^ (m + 1) * j := by exact_mod_cast hj
  have h3 : -((k : ℝ) * (2 * ((c * u + -2 * c : ℤ) : ℝ) + 1) / 2 ^ (m + 1)) =
      (-(((k * c : ℤ) : ℝ) * (u : ℝ) / 2 ^ m) + (k : ℝ) * (c : ℝ) / 2 ^ (m + 1)) +
        ((k * j : ℤ) : ℝ) := by
    push_cast
    have : (2 : ℝ) ^ m ≠ 0 := by positivity
    rw [pow_succ] at hjR ⊢
    field_simp
    linear_combination (k : ℝ) * hjR
  rw [h2, h3, eFun_add_int, eFun_add]
  ring

lemma phi_succ (q : ℝ) (m : ℕ) (k c : ℤ) (hc : 3 * c ≡ 1 [ZMOD 2 ^ (m + 1)]) :
    phi q (m + 1) k = (1 - (pWt q : ℂ)) * phi q m k
      + (pWt q : ℂ) * eFun ((k : ℝ) * (c : ℝ) / 2 ^ (m + 1)) * phi q m (k * c) := by
  obtain ⟨j, hj⟩ : (2 : ℤ) ^ (m + 1) ∣ 3 * c - 1 := (Int.modEq_iff_dvd.1 hc.symm)
  have hc2 : c * 3 ≡ 1 [ZMOD ((2 ^ m : ℕ) : ℤ)] := by
    have : 3 * c ≡ 1 [ZMOD ((2 ^ m : ℕ) : ℤ)] :=
      Int.ModEq.of_dvd ⟨2, by push_cast; ring⟩ hc
    rwa [mul_comm] at this
  -- the odd half, reindexed
  have hG : Function.Periodic (fun y : ℤ =>
      ((((3 : ℝ) ^ q : ℝ) : ℂ) / ((1 + (((3 : ℝ) ^ q : ℝ) : ℂ)) / 2)) * (kernelF q m (3 * y + 2) : ℂ) *
        eFun (-((k : ℝ) * (2 * (y : ℝ) + 1) / 2 ^ (m + 1)))) ((2 ^ m : ℕ) : ℤ) := by
    intro y
    have e1 : kernelF q m (3 * (y + ((2 ^ m : ℕ) : ℤ)) + 2) = kernelF q m (3 * y + 2) := by
      have : 3 * (y + ((2 ^ m : ℕ) : ℤ)) + 2 = (3 * y + 2) + 2 ^ m * 3 := by push_cast; ring
      rw [this, kernelF_add]
    have e2 : -((k : ℝ) * (2 * ((y + ((2 ^ m : ℕ) : ℤ) : ℤ) : ℝ) + 1) / 2 ^ (m + 1)) =
        -((k : ℝ) * (2 * (y : ℝ) + 1) / 2 ^ (m + 1)) + ((-k : ℤ) : ℝ) := by
      push_cast
      rw [pow_succ]
      have : (2 : ℝ) ^ m ≠ 0 := by positivity
      field_simp
      ring
    simp only
    rw [e1, e2, eFun_add_int]
  have hodd := sum_reindex (2 ^ m) (by positivity) _ hG c 3 (-2 * c) hc2
  have hodd2 : ∑ y ∈ Finset.range (2 ^ m),
      ((((3 : ℝ) ^ q : ℝ) : ℂ) / ((1 + (((3 : ℝ) ^ q : ℝ) : ℂ)) / 2)) * (kernelF q m (3 * (y : ℤ) + 2) : ℂ) *
        eFun (-((k : ℝ) * (2 * (y : ℝ) + 1) / 2 ^ (m + 1))) =
      ((((3 : ℝ) ^ q : ℝ) : ℂ) / ((1 + (((3 : ℝ) ^ q : ℝ) : ℂ)) / 2)) * eFun ((k : ℝ) * (c : ℝ) / 2 ^ (m + 1)) *
        (2 ^ m * phi q m (k * c)) := by
    simp only [Int.cast_natCast] at hodd
    rw [hodd]
    simp only [odd_term q m k c j hj]
    rw [← Finset.mul_sum, ← phi_sum]
    push_cast
    rfl
  have heven : ∑ y ∈ Finset.range (2 ^ m),
      (kernelF q m y : ℂ) / ((1 + (((3 : ℝ) ^ q : ℝ) : ℂ)) / 2) *
        eFun (-((k : ℝ) * (y : ℝ) / 2 ^ m)) =
      (2 ^ m * phi q m k) / ((1 + (((3 : ℝ) ^ q : ℝ) : ℂ)) / 2) := by
    rw [← phi_sum, Finset.sum_div]
    refine Finset.sum_congr rfl fun y _ => by ring
  have hE : ∀ y : ℕ, (kernelF q (m + 1) ((2 * y : ℕ) : ℤ) : ℂ) *
      eFun (-((k : ℝ) * ((2 * y : ℕ) : ℝ) / 2 ^ (m + 1))) =
      (kernelF q m y : ℂ) / ((1 + (((3 : ℝ) ^ q : ℝ) : ℂ)) / 2) * eFun (-((k : ℝ) * (y : ℝ) / 2 ^ m)) := by
    intro y
    push_cast
    rw [kernelF_even]
    push_cast
    have : -((k : ℝ) * (2 * (y : ℝ)) / 2 ^ (m + 1)) = -((k : ℝ) * (y : ℝ) / 2 ^ m) := by
      rw [pow_succ]; field_simp
    rw [this]
  have hO : ∀ y : ℕ, (kernelF q (m + 1) ((2 * y + 1 : ℕ) : ℤ) : ℂ) *
      eFun (-((k : ℝ) * ((2 * y + 1 : ℕ) : ℝ) / 2 ^ (m + 1))) =
      ((((3 : ℝ) ^ q : ℝ) : ℂ) / ((1 + (((3 : ℝ) ^ q : ℝ) : ℂ)) / 2)) * (kernelF q m (3 * (y : ℤ) + 2) : ℂ) *
        eFun (-((k : ℝ) * (2 * (y : ℝ) + 1) / 2 ^ (m + 1))) := by
    intro y
    push_cast
    rw [kernelF_odd]
    push_cast
    ring
  have hL : phi q (m + 1) k = (1 / 2 ^ (m + 1)) * ∑ x ∈ Finset.range (2 ^ (m + 1)),
      (kernelF q (m + 1) x : ℂ) * eFun (-((k : ℝ) * (x : ℝ) / 2 ^ (m + 1))) := rfl
  have hN : (2 : ℕ) ^ (m + 1) = 2 * 2 ^ m := by ring
  rw [hL, hN, sum_range_two_mul]
  simp only [hE, hO, Finset.sum_add_distrib, heven, hodd2]
  unfold pWt
  have h2 : (2 : ℂ) ^ m ≠ 0 := pow_ne_zero _ (by norm_num)
  have h3 : (((3 : ℝ) ^ q : ℝ) : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr (by positivity)
  have h4 : (1 + (((3 : ℝ) ^ q : ℝ) : ℂ)) ≠ 0 := by
    have : (1 + (((3 : ℝ) ^ q : ℝ) : ℂ)) = ((1 + (3 : ℝ) ^ q : ℝ) : ℂ) := by push_cast; ring
    rw [this]; exact_mod_cast (by positivity : (1 + (3 : ℝ) ^ q) ≠ 0)
  push_cast
  field_simp
  ring

lemma phi_periodic (q : ℝ) (m : ℕ) (k t : ℤ) : phi q m (k + 2 ^ m * t) = phi q m k := by
  unfold phi
  congr 1
  refine Finset.sum_congr rfl fun x _ => ?_
  have : -(((k + 2 ^ m * t : ℤ) : ℝ) * (x : ℝ) / 2 ^ m) =
      -((k : ℝ) * (x : ℝ) / 2 ^ m) + ((-(t * x) : ℤ) : ℝ) := by
    push_cast
    have : (2 : ℝ) ^ m ≠ 0 := by positivity
    field_simp
    ring
  rw [this, eFun_add_int]

lemma phi_zero_freq (q : ℝ) (n : ℕ) : phi q n 0 = 1 := by
  induction n with
  | zero => simp [phi, kernelF, oddCount, eFun]
  | succ m ih =>
    rw [phi_succ q m 0 (inv3 (m + 1)) (by simpa using inv3_spec (m + 1))]
    simp [eFun, ih]

lemma recurrence_holds (q : ℝ) : recurrence q := by
  intro n hn k c d hc hd
  obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
  simp only [Nat.add_sub_cancel] at hd ⊢
  rw [phi_succ q m k c (by simpa using hc)]
  congr 2
  have hc' : 3 * c ≡ 1 [ZMOD 2 ^ m] := Int.ModEq.of_dvd ⟨2, by ring⟩ hc
  have hcd : c ≡ d [ZMOD 2 ^ m] := by
    calc c = c * 1 := by ring
      _ ≡ c * (3 * d) [ZMOD 2 ^ m] := hd.symm.mul_left c
      _ = (3 * c) * d := by ring
      _ ≡ 1 * d [ZMOD 2 ^ m] := hc'.mul_right d
      _ = d := by ring
  obtain ⟨t, ht⟩ := (Int.modEq_iff_dvd.1 hcd)
  have : k * d = k * c + 2 ^ m * (k * t) := by linear_combination k * ht
  rw [this, phi_periodic]

lemma meanOne_holds (q : ℝ) : meanOne q := by
  intro n
  have h := phi_sum q n 0
  rw [phi_zero_freq] at h
  simp only [Int.cast_zero, zero_mul, zero_div, neg_zero, eFun, mul_zero, Complex.ofReal_zero,
    Complex.exp_zero, mul_one] at h
  exact_mod_cast h

lemma eFun_eq (t : ℝ) : eFun t = Complex.exp (Complex.I * ((2 * Real.pi * t : ℝ) : ℂ)) := by
  unfold eFun; congr 1; push_cast; ring

lemma norm_eFun (t : ℝ) : ‖eFun t‖ = 1 := by
  rw [eFun_eq, mul_comm, Complex.norm_exp_ofReal_mul_I]

lemma eFun_sub_one_le (t : ℝ) : ‖eFun t - 1‖ ≤ 2 * Real.pi * |t| := by
  rw [eFun_eq]
  refine Real.norm_exp_I_mul_ofReal_sub_one_le.trans ?_
  rw [Real.norm_eq_abs, abs_mul, abs_mul, abs_of_pos Real.pi_pos]
  simp

lemma pWt_nonneg (q : ℝ) : 0 ≤ pWt q := by unfold pWt; positivity

lemma pWt_le_one (q : ℝ) : pWt q ≤ 1 := by
  unfold pWt
  rw [div_le_one (by positivity)]
  linarith

lemma blockOp_phi (q : ℝ) : ∀ b n : ℕ, b ≤ n → ∀ k : ℤ,
    blockOp q b n (phi q (n - b)) k = phi q n k := by
  intro b
  induction b with
  | zero => intro n _ k; simp [blockOp]
  | succ b ih =>
    intro n hn k
    obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
    have h1 : blockOp q b m (phi q (m + 1 - (b + 1))) = phi q m := by
      funext k'
      have := ih m (by omega) k'
      rwa [show m + 1 - (b + 1) = m - b by omega]
    simp only [blockOp, Nat.add_sub_cancel]
    rw [h1, phi_succ q m k (inv3 (m + 1)) (by simpa using inv3_spec (m + 1))]
    simp only [stepOp]

lemma blockOp_le (q : ℝ) : ∀ (b n : ℕ) (ψ : ℤ → ℂ) (M : ℝ), (∀ x, ‖ψ x‖ ≤ M) →
    ∀ k : ℤ, ‖blockOp q b n ψ k‖ ≤ M := by
  intro b
  induction b with
  | zero => intro n ψ M h k; simpa [blockOp] using h k
  | succ b ih =>
    intro n ψ M h k
    have h1 := ih (n - 1) ψ M h
    simp only [blockOp, stepOp]
    have hp0 := pWt_nonneg q
    have hp1 := pWt_le_one q
    have e1 : ‖(1 - (pWt q : ℂ))‖ = 1 - pWt q := by
      rw [show (1 - (pWt q : ℂ)) = ((1 - pWt q : ℝ) : ℂ) by push_cast; ring,
        Complex.norm_real, Real.norm_of_nonneg (by linarith)]
    have e2 : ‖(pWt q : ℂ)‖ = pWt q := by
      rw [Complex.norm_real, Real.norm_of_nonneg hp0]
    have hM : 0 ≤ M := (norm_nonneg _).trans (h 0)
    calc _ ≤ ‖(1 - (pWt q : ℂ)) * blockOp q b (n - 1) ψ k‖ +
          ‖(pWt q : ℂ) * eFun ((k : ℝ) * (inv3 n : ℝ) / 2 ^ n) *
            blockOp q b (n - 1) ψ (k * inv3 n)‖ := norm_add_le _ _
      _ ≤ (1 - pWt q) * M + pWt q * M := by
        rw [norm_mul, norm_mul, norm_mul, e1, e2, norm_eFun, mul_one]
        gcongr
        · exact h1 k
        · exact h1 _
      _ = M := by ring

lemma blockOp_one_near (q : ℝ) (J : ℕ) : ∀ b n : ℕ, b ≤ n → ∀ (j : ℕ) (k : ℤ), b ≤ j → j ≤ J →
    k ≡ 3 ^ j [ZMOD 2 ^ n] →
    ‖blockOp q b n (fun _ => 1) k - 1‖ ≤ b * (2 * Real.pi * 3 ^ J / 2 ^ (n - b)) := by
  intro b
  induction b with
  | zero => intro n _ j k _ _ _; simp [blockOp]
  | succ b ih =>
    intro n hn j k hbj hjJ hk
    obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
    obtain ⟨j', rfl⟩ : ∃ j', j = j' + 1 := ⟨j - 1, by omega⟩
    have hc := inv3_spec (m + 1)
    have hk1 : k ≡ 3 ^ (j' + 1) [ZMOD 2 ^ m] := Int.ModEq.of_dvd ⟨2, by ring⟩ hk
    have hkc : k * inv3 (m + 1) ≡ 3 ^ j' [ZMOD 2 ^ (m + 1)] := by
      calc k * inv3 (m + 1) ≡ 3 ^ (j' + 1) * inv3 (m + 1) [ZMOD 2 ^ (m + 1)] := hk.mul_right _
        _ = 3 ^ j' * (3 * inv3 (m + 1)) := by ring
        _ ≡ 3 ^ j' * 1 [ZMOD 2 ^ (m + 1)] := hc.mul_left _
        _ = 3 ^ j' := by ring
    have hkc1 : k * inv3 (m + 1) ≡ 3 ^ j' [ZMOD 2 ^ m] := Int.ModEq.of_dvd ⟨2, by ring⟩ hkc
    have X1 := ih m (by omega) (j' + 1) k (by omega) hjJ hk1
    have X2 := ih m (by omega) j' (k * inv3 (m + 1)) (by omega) (by omega) hkc1
    obtain ⟨t, ht⟩ := Int.modEq_iff_dvd.1 hkc.symm
    have htR : (k : ℝ) * (inv3 (m + 1) : ℝ) = 3 ^ j' + 2 ^ (m + 1) * t := by
      exact_mod_cast (by linear_combination ht : k * inv3 (m + 1) = 3 ^ j' + 2 ^ (m + 1) * t)
    have hph : (k : ℝ) * (inv3 (m + 1) : ℝ) / 2 ^ (m + 1) = 3 ^ j' / 2 ^ (m + 1) + (t : ℤ) := by
      rw [htR]; field_simp
    have hδ : ‖eFun ((k : ℝ) * (inv3 (m + 1) : ℝ) / 2 ^ (m + 1)) - 1‖ ≤
        2 * Real.pi * 3 ^ J / 2 ^ (m - b) := by
      rw [hph, eFun_add_int]
      refine (eFun_sub_one_le _).trans ?_
      rw [abs_of_nonneg (by positivity)]
      have h3 : (3 : ℝ) ^ j' ≤ 3 ^ J := pow_le_pow_right₀ (by norm_num) (by omega)
      have h2 : (2 : ℝ) ^ (m - b) ≤ 2 ^ (m + 1) := pow_le_pow_right₀ (by norm_num) (by omega)
      calc 2 * Real.pi * (3 ^ j' / 2 ^ (m + 1)) = 2 * Real.pi * 3 ^ j' / 2 ^ (m + 1) := by ring
        _ ≤ 2 * Real.pi * 3 ^ J / 2 ^ (m - b) := by
          gcongr
    simp only [blockOp, stepOp, Nat.add_sub_cancel]
    rw [show m + 1 - (b + 1) = m - b by omega]
    set X := blockOp q b m (fun _ => 1) with hX
    set C : ℝ := 2 * Real.pi * 3 ^ J / 2 ^ (m - b) with hC
    have hp0 := pWt_nonneg q
    have hp1 := pWt_le_one q
    have e1 : ‖(1 - (pWt q : ℂ))‖ = 1 - pWt q := by
      rw [show (1 - (pWt q : ℂ)) = ((1 - pWt q : ℝ) : ℂ) by push_cast; ring,
        Complex.norm_real, Real.norm_of_nonneg (by linarith)]
    have e2 : ‖(pWt q : ℂ)‖ = pWt q := by
      rw [Complex.norm_real, Real.norm_of_nonneg hp0]
    have hC0 : 0 ≤ C := by positivity
    have key : (1 - (pWt q : ℂ)) * X k + (pWt q : ℂ) * eFun ((k : ℝ) * (inv3 (m + 1) : ℝ) / 2 ^ (m + 1)) *
        X (k * inv3 (m + 1)) - 1 =
        (1 - (pWt q : ℂ)) * (X k - 1) + (pWt q : ℂ) *
          (eFun ((k : ℝ) * (inv3 (m + 1) : ℝ) / 2 ^ (m + 1)) * (X (k * inv3 (m + 1)) - 1) +
            (eFun ((k : ℝ) * (inv3 (m + 1) : ℝ) / 2 ^ (m + 1)) - 1)) := by ring
    rw [key]
    calc _ ≤ ‖(1 - (pWt q : ℂ)) * (X k - 1)‖ + ‖(pWt q : ℂ) *
          (eFun ((k : ℝ) * (inv3 (m + 1) : ℝ) / 2 ^ (m + 1)) * (X (k * inv3 (m + 1)) - 1) +
            (eFun ((k : ℝ) * (inv3 (m + 1) : ℝ) / 2 ^ (m + 1)) - 1))‖ := norm_add_le _ _
      _ ≤ (1 - pWt q) * (b * C) + pWt q * (1 * (b * C) + C) := by
        rw [norm_mul, norm_mul, e1, e2]
        gcongr
        refine (norm_add_le _ _).trans ?_
        rw [norm_mul, norm_eFun]
        gcongr
      _ ≤ ((b + 1 : ℕ) : ℝ) * C := by
        push_cast
        nlinarith [mul_nonneg hp0 hC0, mul_nonneg (sub_nonneg.2 hp1) hC0]

lemma coprime_three_pow (b n : ℕ) : IsCoprime ((3 : ℤ) ^ b) ((2 : ℤ) ^ n) := by
  refine IsCoprime.pow ?_
  rw [Int.isCoprime_iff_gcd_eq_one]; norm_num

lemma exists_good_n (q : ℝ) (b : ℕ) {ε : ℝ} (hε : 0 < ε) :
    ∃ n : ℕ, b ≤ n ∧ 1 - ε < ‖blockOp q b n (fun _ => 1) ((3 : ℤ) ^ b)‖ := by
  set K : ℝ := b * (2 * Real.pi * 3 ^ b) with hK
  have hK0 : 0 ≤ K := by positivity
  obtain ⟨N, hN⟩ := exists_pow_lt_of_lt_one (show 0 < ε / (K + 1) by positivity)
    (show (1 / 2 : ℝ) < 1 by norm_num)
  refine ⟨b + N, by omega, ?_⟩
  have h := blockOp_one_near q b b (b + N) (by omega) b ((3 : ℤ) ^ b) le_rfl le_rfl
    (Int.ModEq.refl _)
  rw [show b + N - b = N by omega] at h
  have h2 : ‖blockOp q b (b + N) (fun _ => 1) ((3 : ℤ) ^ b) - 1‖ < ε := by
    refine h.trans_lt ?_
    have e : (b : ℝ) * (2 * Real.pi * 3 ^ b / 2 ^ N) = K * (1 / 2) ^ N := by
      rw [hK, one_div, inv_pow]; ring
    rw [e]
    have h3 : K * (1 / 2 : ℝ) ^ N ≤ (K + 1) * (1 / 2) ^ N := by
      gcongr; linarith
    refine h3.trans_lt ?_
    rw [lt_div_iff₀ (by positivity)] at hN
    linarith
  have h4 := norm_sub_norm_le (1 : ℂ) (blockOp q b (b + N) (fun _ => 1) ((3 : ℤ) ^ b))
  rw [norm_sub_rev] at h4
  simp only [norm_one] at h4
  linarith

lemma rowNorm_le_one (q : ℝ) (b n : ℕ) (k : ℤ) : rowNorm q b n k ≤ 1 := by
  unfold rowNorm
  refine csSup_le ⟨_, (fun _ => 1), fun x => by simp, fun x => by simp, rfl⟩ ?_
  rintro r ⟨ψ, _, hψ, rfl⟩
  exact blockOp_le q b n ψ 1 hψ k

lemma blockOp_one_le_rowNorm (q : ℝ) (b n : ℕ) (k : ℤ) :
    ‖blockOp q b n (fun _ => 1) k‖ ≤ rowNorm q b n k := by
  unfold rowNorm
  refine le_csSup ⟨1, ?_⟩ ⟨fun _ => 1, fun x => by simp, fun x => by simp, rfl⟩
  rintro r ⟨ψ, _, hψ, rfl⟩
  exact blockOp_le q b n ψ 1 hψ k

lemma blockNorm_holds (q : ℝ) : blockNorm q := by
  intro b hb
  refine ⟨fun n hn k => blockOp_phi q b n hn k, ⟨?_, ?_⟩, ?_⟩
  · rintro r ⟨n, _, k, _, rfl⟩
    exact rowNorm_le_one q b n k
  · intro u hu
    by_contra hlt
    have hlt := not_le.1 hlt
    obtain ⟨n, hn, hgood⟩ := exists_good_n q b (show 0 < 1 - u by linarith)
    have h1 := hu ⟨n, hn, (3 : ℤ) ^ b, coprime_three_pow b n, rfl⟩
    have h2 := blockOp_one_le_rowNorm q b n ((3 : ℤ) ^ b)
    linarith
  · rintro ⟨lam, hlam, h⟩
    obtain ⟨n, hn, hgood⟩ := exists_good_n q b (show 0 < 1 - lam by linarith)
    have := h n hn (fun _ => 1) (fun x => rfl) 1 (fun x => by simp) ((3 : ℤ) ^ b)
      (coprime_three_pow b n)
    linarith

lemma eFun_nat_mul (k : ℕ) (t : ℝ) : eFun ((k : ℝ) * t) = (eFun t) ^ k := by
  unfold eFun
  rw [← Complex.exp_nat_mul]
  congr 1
  push_cast
  ring

lemma sum_char (n : ℕ) (m : ℤ) :
    ∑ k ∈ Finset.range (2 ^ n), eFun ((k : ℝ) * (m : ℝ) / 2 ^ n) =
      if (2 : ℤ) ^ n ∣ m then (2 : ℂ) ^ n else 0 := by
  have hk : ∀ k : ℕ, eFun ((k : ℝ) * (m : ℝ) / 2 ^ n) = (eFun ((m : ℝ) / 2 ^ n)) ^ k := by
    intro k
    rw [← eFun_nat_mul]
    congr 1
    ring
  simp_rw [hk]
  have h2 : (2 : ℝ) ^ n ≠ 0 := by positivity
  have hζN : (eFun ((m : ℝ) / 2 ^ n)) ^ (2 ^ n) = 1 := by
    rw [← eFun_nat_mul]
    have : (((2 ^ n : ℕ) : ℝ)) * ((m : ℝ) / 2 ^ n) = (m : ℝ) := by
      push_cast; field_simp
    rw [this, eFun_int]
  split_ifs with hd
  · obtain ⟨t, ht⟩ := hd
    have : (m : ℝ) / 2 ^ n = (t : ℝ) := by
      rw [ht]; push_cast; field_simp
    rw [this, eFun_int]
    simp
  · have hne : eFun ((m : ℝ) / 2 ^ n) ≠ 1 := by
      intro h1
      unfold eFun at h1
      rw [Complex.exp_eq_one_iff] at h1
      obtain ⟨t, ht⟩ := h1
      have hpi : (2 * (Real.pi : ℂ) * Complex.I) ≠ 0 := by
        simp [Real.pi_ne_zero, Complex.I_ne_zero]
      have h3 : (((m : ℝ) / 2 ^ n : ℝ) : ℂ) = (t : ℂ) := by
        refine mul_left_cancel₀ hpi ?_
        rw [ht]; ring
      have h4 : (m : ℝ) / 2 ^ n = (t : ℝ) := by exact_mod_cast h3
      apply hd
      refine ⟨t, ?_⟩
      have : (m : ℝ) = 2 ^ n * t := by field_simp at h4; linarith
      exact_mod_cast this
    rw [geom_sum_eq hne, hζN]
    simp

lemma sum_kernel_sel (q : ℝ) (n : ℕ) (a : ℤ) :
    ∑ y ∈ Finset.range (2 ^ n),
      (kernelF q n y : ℂ) * (if (2 : ℤ) ^ n ∣ (a - y) then 1 else 0) = kernelF q n a := by
  have hN : (0 : ℤ) < 2 ^ n := by positivity
  have h0 : 0 ≤ a % 2 ^ n := Int.emod_nonneg _ hN.ne'
  have h1 : a % 2 ^ n < 2 ^ n := Int.emod_lt_of_pos _ hN
  have e1 : (((a % 2 ^ n).toNat : ℕ) : ℤ) = a % 2 ^ n := Int.toNat_of_nonneg h0
  have hdvd : (2 : ℤ) ^ n ∣ a - a % 2 ^ n :=
    ⟨a / 2 ^ n, by have := Int.emod_add_mul_ediv a (2 ^ n); linarith⟩
  rw [Finset.sum_eq_single ((a % 2 ^ n).toNat)]
  · have : a = a % 2 ^ n + 2 ^ n * (a / 2 ^ n) := (Int.emod_add_mul_ediv a _).symm
    have h2 := kernelF_add q n (a % 2 ^ n) (a / 2 ^ n)
    rw [← this] at h2
    simp [hdvd, e1, h2]
  · intro y hy hne
    have hnd : ¬ (2 : ℤ) ^ n ∣ (a - y) := by
      intro hd
      apply hne
      simp only [Finset.mem_range] at hy
      have hmod : (y : ℤ) ≡ a [ZMOD 2 ^ n] := Int.modEq_iff_dvd.2 hd
      have h3 : a % 2 ^ n = (y : ℤ) := by
        have : (y : ℤ) % 2 ^ n = a % 2 ^ n := hmod
        rw [← this]
        have hy' : (y : ℤ) < 2 ^ n := by exact_mod_cast hy
        exact Int.emod_eq_of_lt (by positivity) hy'
      exact_mod_cast h3.symm.trans e1.symm
    simp [hnd]
  · intro h
    exfalso
    apply h
    simp only [Finset.mem_range]
    have : (((a % 2 ^ n).toNat : ℕ) : ℤ) < 2 ^ n := e1 ▸ h1
    exact_mod_cast this

lemma inversion (q : ℝ) (n : ℕ) (h : ℤ →₀ ℝ) (d : ℤ) :
    ∑ x ∈ h.support, (h x : ℂ) * (kernelF q n (x + d) : ℂ) =
      ∑ k ∈ Finset.range (2 ^ n),
        phi q n k * Hfun h n k * eFun ((k : ℝ) * (d : ℝ) / 2 ^ n) := by
  have hN : (2 : ℂ) ^ n ≠ 0 := pow_ne_zero _ (by norm_num)
  have hterm : ∀ k : ℕ, phi q n k * Hfun h n k * eFun ((k : ℝ) * (d : ℝ) / 2 ^ n) =
      ∑ x ∈ h.support, ∑ y ∈ Finset.range (2 ^ n),
        ((1 / 2 ^ n : ℂ) * (h x : ℂ) * (kernelF q n y : ℂ)) *
          eFun ((k : ℝ) * ((x + d - y : ℤ) : ℝ) / 2 ^ n) := by
    intro k
    unfold phi Hfun
    simp only [Int.cast_natCast]
    simp only [Finset.mul_sum, Finset.sum_mul]
    refine Finset.sum_congr rfl fun x _ => Finset.sum_congr rfl fun y _ => ?_
    have key : eFun (-((k : ℝ) * (y : ℝ) / 2 ^ n)) * eFun ((k : ℝ) * (x : ℝ) / 2 ^ n) *
        eFun ((k : ℝ) * (d : ℝ) / 2 ^ n) = eFun ((k : ℝ) * ((x + d - y : ℤ) : ℝ) / 2 ^ n) := by
      rw [← eFun_add, ← eFun_add]
      congr 1
      push_cast
      ring
    rw [← key]
    ring
  have hsum : ∀ x : ℤ, ∑ k ∈ Finset.range (2 ^ n), ∑ y ∈ Finset.range (2 ^ n),
      ((1 / 2 ^ n : ℂ) * (h x : ℂ) * (kernelF q n y : ℂ)) *
        eFun ((k : ℝ) * ((x + d - y : ℤ) : ℝ) / 2 ^ n) =
      (h x : ℂ) * (kernelF q n (x + d) : ℂ) := by
    intro x
    rw [Finset.sum_comm]
    have : ∀ y ∈ Finset.range (2 ^ n), ∑ k ∈ Finset.range (2 ^ n),
        ((1 / 2 ^ n : ℂ) * (h x : ℂ) * (kernelF q n y : ℂ)) *
          eFun ((k : ℝ) * ((x + d - y : ℤ) : ℝ) / 2 ^ n) =
        (h x : ℂ) * ((kernelF q n y : ℂ) * (if (2 : ℤ) ^ n ∣ (x + d - y) then 1 else 0)) := by
      intro y _
      rw [← Finset.mul_sum, sum_char]
      split_ifs
      · field_simp
      · ring
    rw [Finset.sum_congr rfl this, ← Finset.mul_sum, sum_kernel_sel]
  rw [Finset.sum_congr rfl fun k _ => hterm k, Finset.sum_comm]
  exact Finset.sum_congr rfl fun x _ => (hsum x).symm

lemma kernelF_nonneg (q : ℝ) (n : ℕ) (x : ℤ) : 0 ≤ kernelF q n x := by
  unfold kernelF; positivity

lemma kernelF_neg_one (q : ℝ) (n : ℕ) :
    kernelF q n (-1) = (2 * (3 : ℝ) ^ q / (1 + (3 : ℝ) ^ q)) ^ n := by
  unfold kernelF
  rw [oddCount_neg_one, ← div_pow]
  congr 1
  field_simp

lemma atomicBound_holds (q : ℝ) (hq : 0 < q) : atomicBound q := by
  intro h hnn hsum x0 w hw hwpos
  have hx0 : x0 ∈ h.support := by
    rw [Finsupp.mem_support_iff, hw]; exact hwpos.ne'
  have hlow : ∀ n : ℕ, w * (2 * (3 : ℝ) ^ q / (1 + (3 : ℝ) ^ q)) ^ n ≤
      ∑ k ∈ Finset.range (2 ^ n), ‖phi q n k * Hfun h n k‖ := by
    intro n
    set L : ℝ := ∑ x ∈ h.support, h x * kernelF q n (x + (-1 - x0)) with hL
    have h1 : w * (2 * (3 : ℝ) ^ q / (1 + (3 : ℝ) ^ q)) ^ n ≤ L := by
      rw [← kernelF_neg_one, ← hw]
      have : x0 + (-1 - x0) = -1 := by ring
      calc h x0 * kernelF q n (-1) = h x0 * kernelF q n (x0 + (-1 - x0)) := by rw [this]
        _ ≤ L := Finset.single_le_sum (f := fun x => h x * kernelF q n (x + (-1 - x0)))
            (fun x _ => mul_nonneg (hnn x) (kernelF_nonneg _ _ _)) hx0
    have h2 : (L : ℂ) = ∑ k ∈ Finset.range (2 ^ n),
        phi q n k * Hfun h n k * eFun ((k : ℝ) * ((-1 - x0 : ℤ) : ℝ) / 2 ^ n) := by
      rw [← inversion q n h (-1 - x0), hL]
      push_cast
      rfl
    have h3 : L ≤ ∑ k ∈ Finset.range (2 ^ n), ‖phi q n k * Hfun h n k‖ := by
      have hL0 : 0 ≤ L := Finset.sum_nonneg fun x _ => mul_nonneg (hnn x) (kernelF_nonneg _ _ _)
      calc L = ‖(L : ℂ)‖ := by
            rw [Complex.norm_real, Real.norm_of_nonneg hL0]
        _ = ‖∑ k ∈ Finset.range (2 ^ n),
            phi q n k * Hfun h n k * eFun ((k : ℝ) * ((-1 - x0 : ℤ) : ℝ) / 2 ^ n)‖ := by rw [h2]
        _ ≤ ∑ k ∈ Finset.range (2 ^ n),
            ‖phi q n k * Hfun h n k * eFun ((k : ℝ) * ((-1 - x0 : ℤ) : ℝ) / 2 ^ n)‖ :=
          norm_sum_le _ _
        _ = _ := by
          refine Finset.sum_congr rfl fun k _ => ?_
          rw [norm_mul, norm_eFun, mul_one]
    exact h1.trans h3
  refine ⟨fun n => ⟨hlow n, ?_⟩, ?_⟩
  · have hκ : 0 ≤ (((1 + (3 : ℝ) ^ q) / 2) / 2 ^ q) ^ n := by positivity
    have e : (((1 + (3 : ℝ) ^ q) / 2) / 2 ^ q) ^ n *
        (w * (2 * (3 : ℝ) ^ q / (1 + (3 : ℝ) ^ q)) ^ n) = w * (3 / 2 : ℝ) ^ (q * n) := by
      have : ((1 + (3 : ℝ) ^ q) / 2) / 2 ^ q * (2 * (3 : ℝ) ^ q / (1 + (3 : ℝ) ^ q)) =
          (3 / 2 : ℝ) ^ q := by
        rw [Real.div_rpow (by norm_num) (by norm_num)]
        have h2 : (0 : ℝ) < 2 ^ q := by positivity
        have h3 : (0 : ℝ) < 1 + 3 ^ q := by positivity
        field_simp
      rw [Real.rpow_mul (by norm_num), Real.rpow_natCast, ← this, mul_pow]
      ring
    rw [← e]
    exact mul_le_mul_of_nonneg_left (hlow n) hκ |>.trans_eq' (by ring)
  · have hb : 1 < ((3 / 2 : ℝ) ^ q) := Real.one_lt_rpow (by norm_num) hq
    have : (fun n : ℕ => w * (3 / 2 : ℝ) ^ (q * n)) =
        fun n : ℕ => w * ((3 / 2 : ℝ) ^ q) ^ n := by
      funext n; rw [Real.rpow_mul (by norm_num), Real.rpow_natCast]
    rw [this]
    exact (tendsto_pow_atTop_atTop_of_one_lt hb).const_mul_atTop hwpos

theorem claim : statement := by
  intro q hq
  exact ⟨recurrence_holds q, meanOne_holds q, blockNorm_holds q, atomicBound_holds q hq⟩

end Collatz.L11962
