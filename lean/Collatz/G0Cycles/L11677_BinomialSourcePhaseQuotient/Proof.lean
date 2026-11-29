/-
Collatz/G0Cycles/L11677_BinomialSourcePhaseQuotient/Proof.lean -- proof of
claim L11677.

Wiki claim: wiki/theory/g0_cycles/L11677_binomial_source_phase_quotient (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Cyclic carry identity `2^(a_i) C_(i+1) = m C_i + D`, parity of `C_i`, `D`;
  the native cycle is `C_i / g`, positive-odd, `K`-periodic, and its
  recurrence is exact (`nativeCycle_eq`, `native_rec`).
* Phase distinctness from primitivity (`native_ne_of_primitive`).
* Evaluation of a group-ring element at the rational point
  `[(k,a)] -> 2^a m^(-k)` on the normal form `0 <= k < K`
  (`lin`); the telescoping `q_i X_i = X_0 + (d/m) sum_(j<i) q_j` gives the
  rational value of `N` (`lin_binomial`), nonzero by parity and
  distinctness.
* The surviving terms lie in the clock window and above exponent
  `min(0,b)`; the cleared numerator is `2^(-a_*) m^(k_*)` times the
  rational value, giving `g V / (2^alpha m^beta)`; integrality and
  `core6` follow.
* Rotation: the window beginning at clock `c` is the binomial of the
  rotated letter sequence.
-/
import Collatz.G0Cycles.L11677_BinomialSourcePhaseQuotient.Statement

namespace Collatz.L11677

/-- Window sum `a_i + ... + a_(i+t-1)`. -/
def S (a : ℕ → ℕ) (i t : ℕ) : ℕ := ∑ j ∈ Finset.range t, a (i + j)

/-- Carry of the rotation at clock `i`. -/
def Cr (m K : ℕ) (a : ℕ → ℕ) (i : ℕ) : ℤ :=
  ∑ t ∈ Finset.range K, (m : ℤ) ^ (K - 1 - t) * 2 ^ S a i t

lemma S_succ_left (a : ℕ → ℕ) (i t : ℕ) : a i + S a (i + 1) t = S a i (t + 1) := by
  unfold S
  rw [Finset.sum_range_succ' _ t, add_comm]
  congr 1
  exact Finset.sum_congr rfl (fun j _ => by rw [show i + (j + 1) = i + 1 + j by omega])

lemma S_periodic {K : ℕ} {a : ℕ → ℕ} (ha : ∀ i, a (i + K) = a i) (i : ℕ) :
    S a i K = S a 0 K := by
  induction i with
  | zero => rfl
  | succ i ih =>
    have h1 := S_succ_left a i K
    have h2 : S a i (K + 1) = S a i K + a (i + K) := by
      unfold S; rw [Finset.sum_range_succ]
    have h3 : a (i + K) = a i := ha i
    omega

lemma Cr_rec {K : ℕ} {a : ℕ → ℕ} (ha : ∀ i, a (i + K) = a i) (m i : ℕ) :
    2 ^ a i * Cr m K a (i + 1) =
      (m : ℤ) * Cr m K a i + (2 ^ S a 0 K - (m : ℤ) ^ K) := by
  unfold Cr
  rw [Finset.mul_sum, Finset.mul_sum]
  set f : ℕ → ℤ := fun t => (m : ℤ) ^ (K - t) * 2 ^ S a i t with hf
  have h1 : ∀ t ∈ Finset.range K,
      (2 : ℤ) ^ a i * ((m : ℤ) ^ (K - 1 - t) * 2 ^ S a (i + 1) t) = f (t + 1) := by
    intro t ht
    have ht' := Finset.mem_range.mp ht
    simp only [hf]
    rw [show K - (t + 1) = K - 1 - t by omega, ← S_succ_left, pow_add]
    ring
  have h2 : ∀ t ∈ Finset.range K,
      (m : ℤ) * ((m : ℤ) ^ (K - 1 - t) * 2 ^ S a i t) = f t := by
    intro t ht
    have ht' := Finset.mem_range.mp ht
    simp only [hf]
    rw [show K - t = (K - 1 - t) + 1 by omega, pow_succ]
    ring
  rw [Finset.sum_congr rfl h1, Finset.sum_congr rfl h2]
  have h3 := Finset.sum_range_succ f K
  have h4 := Finset.sum_range_succ' f K
  have h5 : f K = 2 ^ S a 0 K := by
    simp only [hf]; rw [S_periodic ha i]; simp
  have h6 : f 0 = (m : ℤ) ^ K := by
    simp only [hf]; simp [S]
  linarith

lemma S_pos {a : ℕ → ℕ} (hpos : ∀ i, 0 < a i) (i t : ℕ) : 0 < S a i (t + 1) := by
  have := S_succ_left a i t
  have := hpos i
  omega

lemma Cr_period {K : ℕ} {a : ℕ → ℕ} (ha : ∀ i, a (i + K) = a i) (m i : ℕ) :
    Cr m K a (i + K) = Cr m K a i := by
  unfold Cr
  refine Finset.sum_congr rfl (fun t _ => ?_)
  have : S a (i + K) t = S a i t :=
    Finset.sum_congr rfl (fun j _ => by rw [add_right_comm]; exact ha _)
  rw [this]

lemma Cr_odd {K : ℕ} {a : ℕ → ℕ} (hK : 0 < K) (hpos : ∀ i, 0 < a i) {m : ℕ}
    (hm : Odd m) (i : ℕ) : Odd (Cr m K a i) := by
  obtain ⟨K', rfl⟩ : ∃ K', K = K' + 1 := ⟨K - 1, by omega⟩
  unfold Cr
  rw [Finset.sum_range_succ']
  have hev : Even (∑ t ∈ Finset.range K',
      (m : ℤ) ^ (K' + 1 - 1 - (t + 1)) * 2 ^ S a i (t + 1)) := by
    refine Finset.even_sum _ (fun t _ => ?_)
    apply Even.mul_left
    have := S_pos hpos i t
    obtain ⟨u, hu⟩ : ∃ u, S a i (t + 1) = u + 1 := ⟨S a i (t + 1) - 1, by omega⟩
    rw [hu, pow_succ]
    exact even_two.mul_left _
  have hm' : Odd (m : ℤ) := by exact_mod_cast hm
  have h0 : Odd ((m : ℤ) ^ (K' + 1 - 1 - 0) * 2 ^ S a i 0) := by
    simp [S]
    exact hm'.pow
  exact hev.add_odd h0

lemma denom_odd {K : ℕ} {a : ℕ → ℕ} (hK : 0 < K) (hpos : ∀ i, 0 < a i) {m : ℕ}
    (hm : Odd m) : Odd ((2 : ℤ) ^ S a 0 K - (m : ℤ) ^ K) := by
  obtain ⟨K', rfl⟩ : ∃ K', K = K' + 1 := ⟨K - 1, by omega⟩
  have hm' : Odd (m : ℤ) := by exact_mod_cast hm
  have h1 : Even ((2 : ℤ) ^ S a 0 (K' + 1)) := by
    have := S_pos hpos 0 K'
    obtain ⟨u, hu⟩ : ∃ u, S a 0 (K' + 1) = u + 1 := ⟨S a 0 (K' + 1) - 1, by omega⟩
    rw [hu, pow_succ]
    exact even_two.mul_left _
  exact h1.sub_odd (hm'.pow)

section Bridge

variable {K : ℕ} (w : Fin K → ℕ)

lemma letter_period (i : ℕ) : letter w (i + K) = letter w i := by
  unfold letter
  split_ifs with h
  · simp
  · rfl

lemma letter_of_lt {i : ℕ} (hi : i < K) : letter w i = w ⟨i, hi⟩ := by
  have h : 0 < K := by omega
  simp [letter, h, Nat.mod_eq_of_lt hi]

lemma letter_pos (hpos : ∀ i, 0 < w i) (i : ℕ) (hK : 0 < K) : 0 < letter w i := by
  simp [letter, hK, hpos]

lemma S_letter_zero : S (letter w) 0 K = total w := by
  unfold S total
  rw [← Fin.sum_univ_eq_sum_range (fun j => letter w (0 + j)) K]
  refine Finset.sum_congr rfl (fun i _ => ?_)
  rw [zero_add, letter_of_lt w i.2]

lemma pref_eq (i : ℕ) : pref w i = S (letter w) 0 i := by
  simp [pref, S]

lemma carry_eq (m : ℕ) : carry m w = Cr m K (letter w) 0 := by
  unfold carry Cr
  exact Finset.sum_congr rfl (fun t _ => by rw [pref_eq])

lemma denom_eq (m : ℕ) : denom m w = 2 ^ S (letter w) 0 K - (m : ℤ) ^ K := by
  rw [S_letter_zero]; rfl

end Bridge

section Native

variable {K : ℕ} (w : Fin K → ℕ) (m : ℕ)

lemma denom_odd' (hK : 0 < K) (hpos : ∀ i, 0 < w i) (hm : Odd m) : Odd (denom m w) := by
  rw [denom_eq]
  exact denom_odd hK (letter_pos w hpos · hK) hm

lemma gcdDC_pos (hK : 0 < K) (hpos : ∀ i, 0 < w i) (hm : Odd m) : 0 < gcdDC m w := by
  have h := denom_odd' w m hK hpos hm
  have hne : denom m w ≠ 0 := by
    intro h0; rw [h0] at h; exact absurd h (by decide)
  unfold gcdDC
  exact Int.gcd_pos_of_ne_zero_left _ hne

lemma gcdDC_dvd_denom : (gcdDC m w : ℤ) ∣ denom m w := Int.gcd_dvd_left _ _

lemma gcdDC_dvd_carry : (gcdDC m w : ℤ) ∣ carry m w := Int.gcd_dvd_right _ _

lemma isCoprime_gcdDC_two (hK : 0 < K) (hpos : ∀ i, 0 < w i) (hm : Odd m) :
    IsCoprime (gcdDC m w : ℤ) 2 := by
  have h := denom_odd' w m hK hpos hm
  have h2 : IsCoprime (denom m w) 2 := by
    rw [Int.isCoprime_iff_gcd_eq_one]
    obtain ⟨u, hu⟩ := h
    rw [hu]
    simp [Int.gcd_comm]
  exact h2.of_isCoprime_of_dvd_left (gcdDC_dvd_denom w m)

lemma g_dvd_Cr (hK : 0 < K) (hpos : ∀ i, 0 < w i) (hm : Odd m) (i : ℕ) :
    (gcdDC m w : ℤ) ∣ Cr m K (letter w) i := by
  have ha : ∀ i, letter w (i + K) = letter w i := letter_period w
  induction i with
  | zero => rw [← carry_eq]; exact gcdDC_dvd_carry w m
  | succ i ih =>
    have hrec := Cr_rec ha m i
    rw [← denom_eq] at hrec
    have h1 : (gcdDC m w : ℤ) ∣ 2 ^ letter w i * Cr m K (letter w) (i + 1) := by
      rw [hrec]
      exact dvd_add (dvd_mul_of_dvd_right ih _) (gcdDC_dvd_denom w m)
    have hc : IsCoprime (gcdDC m w : ℤ) (2 ^ letter w i) :=
      (isCoprime_gcdDC_two w m hK hpos hm).pow_right
    exact hc.dvd_of_dvd_mul_left h1

lemma native_mul (hK : 0 < K) (hpos : ∀ i, 0 < w i) (hm : Odd m) (i : ℕ) :
    (gcdDC m w : ℤ) * nativeCycle m w i = Cr m K (letter w) i := by
  have ha : ∀ i, letter w (i + K) = letter w i := letter_period w
  have hg := gcdDC_pos w m hK hpos hm
  have hg' : (gcdDC m w : ℤ) ≠ 0 := by exact_mod_cast hg.ne'
  induction i with
  | zero =>
    simp only [nativeCycle]
    rw [← carry_eq]
    exact Int.mul_ediv_cancel' (gcdDC_dvd_carry w m)
  | succ i ih =>
    have hrec := Cr_rec ha m i
    rw [← denom_eq] at hrec
    obtain ⟨c, hc⟩ := g_dvd_Cr w m hK hpos hm (i + 1)
    obtain ⟨e, he⟩ := gcdDC_dvd_denom w m
    have hd : denom m w / (gcdDC m w : ℤ) = e := by
      rw [he]; exact Int.mul_ediv_cancel_left _ hg'
    have key : (m : ℤ) * nativeCycle m w i + denom m w / (gcdDC m w : ℤ) = 2 ^ letter w i * c := by
      rw [hd]
      apply mul_left_cancel₀ hg'
      have : (gcdDC m w : ℤ) * (2 ^ letter w i * c) = 2 ^ letter w i * Cr m K (letter w) (i + 1) := by
        rw [hc]; ring
      rw [this, hrec, ← ih, he]; ring
    have : nativeCycle m w (i + 1) = c := by
      simp only [nativeCycle]
      rw [key]
      exact Int.mul_ediv_cancel_left _ (by positivity)
    rw [this, hc]

lemma native_rec (hK : 0 < K) (hpos : ∀ i, 0 < w i) (hm : Odd m) (i : ℕ) :
    2 ^ letter w i * nativeCycle m w (i + 1) =
      (m : ℤ) * nativeCycle m w i + denom m w / (gcdDC m w : ℤ) := by
  have ha : ∀ i, letter w (i + K) = letter w i := letter_period w
  have hg := gcdDC_pos w m hK hpos hm
  have hg' : (gcdDC m w : ℤ) ≠ 0 := by exact_mod_cast hg.ne'
  obtain ⟨e, he⟩ := gcdDC_dvd_denom w m
  have hd : denom m w / (gcdDC m w : ℤ) = e := by
    rw [he]; exact Int.mul_ediv_cancel_left _ hg'
  rw [hd]
  apply mul_left_cancel₀ hg'
  have h1 := native_mul w m hK hpos hm (i + 1)
  have h2 := native_mul w m hK hpos hm i
  have hrec := Cr_rec ha m i
  rw [← denom_eq] at hrec
  calc (gcdDC m w : ℤ) * (2 ^ letter w i * nativeCycle m w (i + 1))
      = 2 ^ letter w i * ((gcdDC m w : ℤ) * nativeCycle m w (i + 1)) := by ring
    _ = _ := by rw [h1, hrec, ← h2, he]; ring

lemma native_odd (hK : 0 < K) (hpos : ∀ i, 0 < w i) (hm : Odd m) (i : ℕ) :
    Odd (nativeCycle m w i) := by
  have h := Cr_odd hK (letter_pos w hpos · hK) hm i
  rw [← native_mul w m hK hpos hm i] at h
  exact (Int.odd_mul.mp h).2

lemma native_period (hK : 0 < K) (hpos : ∀ i, 0 < w i) (hm : Odd m) (i : ℕ) :
    nativeCycle m w (i + K) = nativeCycle m w i := by
  have hg := gcdDC_pos w m hK hpos hm
  have hg' : (gcdDC m w : ℤ) ≠ 0 := by exact_mod_cast hg.ne'
  apply mul_left_cancel₀ hg'
  rw [native_mul w m hK hpos hm, native_mul w m hK hpos hm]
  exact Cr_period (letter_period w) m i

end Native

lemma pow_eq_of_odd {p q : ℕ} {u v : ℤ} (hu : Odd u) (hv : Odd v)
    (h : (2 : ℤ) ^ p * u = 2 ^ q * v) : p = q := by
  have key : ∀ p q : ℕ, ∀ u v : ℤ, Odd u → Odd v → (2 : ℤ) ^ p * u = 2 ^ q * v → p ≤ q := by
    intro p q u v hu hv h
    by_contra hlt
    push Not at hlt
    obtain ⟨k, rfl⟩ : ∃ k, p = q + k + 1 := ⟨p - q - 1, by omega⟩
    have h2 : (2 : ℤ) ^ q * (2 ^ (k + 1) * u) = 2 ^ q * v := by
      rw [← h]; ring
    have h3 := mul_left_cancel₀ (by positivity) h2
    have : Even v := by
      rw [← h3, pow_succ]
      exact (even_two.mul_left _).mul_right _
    exact (Int.not_even_iff_odd.mpr hv) this
  exact le_antisymm (key p q u v hu hv h) (key q p v u hv hu h.symm)

section Distinct

variable {K : ℕ} (w : Fin K → ℕ) (m : ℕ)

lemma letter_period_mul (i n : ℕ) : letter w (i + K * n) = letter w i := by
  induction n with
  | zero => simp
  | succ n ih => rw [Nat.mul_succ, ← add_assoc, letter_period, ih]

lemma native_ne_of_primitive (hK : 0 < K) (hpos : ∀ i, 0 < w i) (hm : Odd m)
    (hprim : IsPrimitive w) (c : ℕ) {l : ℕ} (hl0 : 0 < l) (hlK : l < K) :
    nativeCycle m w (c + l) ≠ nativeCycle m w c := by
  intro hEq
  have hstep : ∀ t, nativeCycle m w (c + l + t) = nativeCycle m w (c + t) →
      letter w (c + l + t) = letter w (c + t) ∧
        nativeCycle m w (c + l + t + 1) = nativeCycle m w (c + t + 1) := by
    intro t ht
    have h1 := native_rec w m hK hpos hm (c + l + t)
    have h2 := native_rec w m hK hpos hm (c + t)
    rw [ht, ← h2] at h1
    have hp := pow_eq_of_odd (native_odd w m hK hpos hm _) (native_odd w m hK hpos hm _) h1
    refine ⟨hp, ?_⟩
    rw [hp] at h1
    exact mul_left_cancel₀ (by positivity) h1
  have hall : ∀ t, nativeCycle m w (c + l + t) = nativeCycle m w (c + t) := by
    intro t
    induction t with
    | zero => simpa using hEq
    | succ t ih => exact (hstep t ih).2
  obtain ⟨i, hi⟩ := hprim l hl0 hlK
  apply hi
  have h := (hstep (i + (K - 1) * c) (hall _)).1
  have e1 : c + l + (i + (K - 1) * c) = (i + l) + K * c := by
    obtain ⟨K', rfl⟩ : ∃ K', K = K' + 1 := ⟨K - 1, by omega⟩
    simp only [Nat.add_sub_cancel]
    ring
  have e2 : c + (i + (K - 1) * c) = i + K * c := by
    obtain ⟨K', rfl⟩ : ∃ K', K = K' + 1 := ⟨K - 1, by omega⟩
    simp only [Nat.add_sub_cancel]
    ring
  rw [e1, e2, letter_period_mul, letter_period_mul] at h
  exact h

end Distinct

section Group

variable {K : ℕ} (w : Fin K → ℕ)

lemma coord_mk (hK : 0 < K) (p : ℤ × ℤ) :
    coord w (QuotientAddGroup.mk p) = (p.1 % (K : ℤ), p.2 - (p.1 / (K : ℤ)) * (total w : ℤ)) := by
  have hKz : (K : ℤ) ≠ 0 := by exact_mod_cast hK.ne'
  have h1 : QuotientAddGroup.mk (Quotient.out (QuotientAddGroup.mk p : PhaseGroup K (total w))) =
      (QuotientAddGroup.mk p : PhaseGroup K (total w)) :=
    Quotient.out_eq (QuotientAddGroup.mk p : PhaseGroup K (total w))
  rw [QuotientAddGroup.eq, AddSubgroup.mem_zmultiples_iff] at h1
  obtain ⟨n, hn⟩ := h1
  have e1 : p.1 = (Quotient.out (QuotientAddGroup.mk p : PhaseGroup K (total w))).1 +
      n * (K : ℤ) := by
    have := congrArg Prod.fst hn
    simp at this
    linarith
  have e2 : p.2 = (Quotient.out (QuotientAddGroup.mk p : PhaseGroup K (total w))).2 +
      n * (total w : ℤ) := by
    have := congrArg Prod.snd hn
    simp at this
    linarith
  unfold coord
  set o := Quotient.out (QuotientAddGroup.mk p : PhaseGroup K (total w)) with ho
  rw [e1, e2, Int.add_mul_emod_self_right, Int.add_mul_ediv_right _ _ hKz]
  ext
  · rfl
  · simp only; ring

end Group

section Lin

variable {K : ℕ} (w : Fin K → ℕ) (m : ℕ)

/-- Rational point of a group element: `[(k,a)] -> 2^a m^(-k)` on the normal form. -/
noncomputable def phi (x : PhaseGroup K (total w)) : ℚ :=
  (2 : ℚ) ^ (coord w x).2 * (m : ℚ) ^ (-(coord w x).1)

/-- The additive evaluation `sum_x c_x phi(x)`. -/
noncomputable def lin : AddMonoidAlgebra ℤ (PhaseGroup K (total w)) →+ ℚ :=
  (Finsupp.liftAddHom fun x =>
    (AddMonoidHom.mulRight (phi w m x)).comp (Int.castAddHom ℚ)).comp
    (AddMonoidAlgebra.coeffAddEquiv :
      AddMonoidAlgebra ℤ (PhaseGroup K (total w)) ≃+ (PhaseGroup K (total w) →₀ ℤ)).toAddMonoidHom

lemma lin_apply (f : AddMonoidAlgebra ℤ (PhaseGroup K (total w))) :
    lin w m f = ∑ x ∈ f.coeff.support, (f.coeff x : ℚ) * phi w m x := by
  simp [lin, Finsupp.liftAddHom_apply, Finsupp.sum]

lemma lin_single (x : PhaseGroup K (total w)) (c : ℤ) :
    lin w m (AddMonoidAlgebra.single x c) = c * phi w m x := by
  show (Finsupp.liftAddHom fun x =>
    (AddMonoidHom.mulRight (phi w m x)).comp (Int.castAddHom ℚ))
      (AddMonoidAlgebra.coeff (AddMonoidAlgebra.single x c)) = _
  rw [AddMonoidAlgebra.coeff_single, Finsupp.liftAddHom_apply_single]
  simp

lemma gterm_mul (p q : ℤ × ℤ) : gterm w p * gterm w q = gterm w (p + q) := by
  unfold gterm
  rw [AddMonoidAlgebra.single_mul_single, mul_one, QuotientAddGroup.mk_add]

lemma gterm_zero : gterm w (0, 0) = 1 := by
  unfold gterm
  rw [AddMonoidAlgebra.one_def]
  rfl

lemma lin_gterm (hK : 0 < K) (p : ℤ × ℤ) :
    lin w m (gterm w p) =
      (2 : ℚ) ^ (p.2 - (p.1 / (K : ℤ)) * (total w : ℤ)) * (m : ℚ) ^ (-(p.1 % (K : ℤ))) := by
  unfold gterm
  rw [lin_single, Int.cast_one, one_mul]
  unfold phi
  rw [coord_mk w hK]

/-- The binomial of the letter sequence `a` over the ambient group of `w`. -/
noncomputable def binomA (a : ℕ → ℕ) (ell : ℕ) (s : ℤ) :
    AddMonoidAlgebra ℤ (PhaseGroup K (total w)) :=
  (gterm w ((ell : ℤ), s) - 1) *
    ∑ i ∈ Finset.range K, gterm w ((i : ℤ), (S a 0 i : ℤ))

lemma binomA_expand (a : ℕ → ℕ) (ell : ℕ) (s : ℤ) :
    binomA w a ell s = ∑ i ∈ Finset.range K,
      (gterm w ((ell : ℤ) + i, s + (S a 0 i : ℤ)) - gterm w ((i : ℤ), (S a 0 i : ℤ))) := by
  unfold binomA
  rw [sub_mul, one_mul, Finset.mul_sum, ← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl (fun i _ => ?_)
  rw [gterm_mul]
  rfl

end Lin

section Rational

/-- `q_i = 2^(P_i) / m^i`. -/
noncomputable def qq (a : ℕ → ℕ) (m i : ℕ) : ℚ := (2 : ℚ) ^ S a 0 i / (m : ℚ) ^ i

lemma qq_tele {a : ℕ → ℕ} {m : ℕ} (hm : (m : ℚ) ≠ 0) (X : ℕ → ℤ) (d : ℤ)
    (hrec : ∀ i, 2 ^ a i * X (i + 1) = (m : ℤ) * X i + d) (i : ℕ) :
    qq a m i * X i = X 0 + (d : ℚ) / m * ∑ j ∈ Finset.range i, qq a m j := by
  induction i with
  | zero => simp [qq, S]
  | succ i ih =>
    rw [Finset.sum_range_succ]
    have h := hrec i
    have h' : (2 : ℚ) ^ a i * X (i + 1) = (m : ℚ) * X i + d := by exact_mod_cast h
    have hS : S a 0 (i + 1) = S a 0 i + a i := by
      have := S_succ_left a 0 i
      unfold S at *
      rw [Finset.sum_range_succ]
      simp
    have hq : qq a m (i + 1) = qq a m i * 2 ^ a i / m := by
      unfold qq
      rw [hS, pow_add, pow_succ]
      field_simp
    calc qq a m (i + 1) * X (i + 1)
        = qq a m i / m * (2 ^ a i * X (i + 1)) := by rw [hq]; ring
      _ = qq a m i / m * ((m : ℚ) * X i + d) := by rw [h']
      _ = qq a m i * X i + d / m * qq a m i := by field_simp
      _ = _ := by rw [ih]; ring

lemma alg_eval (q X : ℕ → ℚ) (x z m d : ℚ) (K l : ℕ) (hl : l ≤ K) (hz : z ≠ 0)
    (hm : m ≠ 0) (hd : d ≠ 0)
    (htele : ∀ i, q i * X i = X 0 + d / m * ∑ j ∈ Finset.range i, q j)
    (hqK : q K = z) (hXK : X K = X 0) :
    x * ∑ i ∈ Finset.range l, q i + x * z⁻¹ * ∑ i ∈ Finset.Ico l K, q i -
        ∑ i ∈ Finset.range K, q i =
      m * (z - 1) / d * (x * z⁻¹ * q l * X l - X 0) := by
  rw [Finset.sum_Ico_eq_sub _ hl]
  have h1 := htele K
  rw [hqK, hXK] at h1
  have h2 := htele l
  set QK := ∑ i ∈ Finset.range K, q i
  set Ql := ∑ i ∈ Finset.range l, q i
  have hQK : QK = m * (z - 1) * X 0 / d := by
    field_simp
    field_simp at h1
    linear_combination -h1
  have hQl : Ql = m * (q l * X l - X 0) / d := by
    field_simp
    field_simp at h2
    linear_combination -h2
  rw [hQK, hQl]
  field_simp
  ring

end Rational

section LinBinom

variable {K : ℕ} (w : Fin K → ℕ) (m : ℕ)

lemma divmod_small (u K : ℤ) (hK : 0 < K) (h0 : 0 ≤ u) (h1 : u < K) :
    u / K = 0 ∧ u % K = u := by
  rw [Int.ediv_emod_unique hK]
  refine ⟨?_, h0, h1⟩
  ring

lemma divmod_wrap (u K : ℤ) (hK : 0 < K) (h0 : K ≤ u) (h1 : u < 2 * K) :
    u / K = 1 ∧ u % K = u - K := by
  rw [Int.ediv_emod_unique hK]
  refine ⟨?_, by omega, by omega⟩
  ring

lemma lin_binomA (hK : 0 < K) (hm0 : 0 < m) {a : ℕ → ℕ} (hA : S a 0 K = total w)
    (X : ℕ → ℤ) (d : ℤ) (hd : d ≠ 0)
    (hrec : ∀ i, 2 ^ a i * X (i + 1) = (m : ℤ) * X i + d)
    (hXK : X K = X 0) {ell : ℕ} (hell : ell < K) (s : ℤ) :
    lin w m (binomA w a ell s) =
      (m : ℚ) * ((2 : ℚ) ^ (total w) / (m : ℚ) ^ K - 1) / d *
        ((2 : ℚ) ^ (s - ((∑ j ∈ Finset.Ico (K - ell) K, a j : ℕ) : ℤ)) * X (K - ell) - X 0) := by
  set l := K - ell with hl
  have hlK : l ≤ K := Nat.sub_le _ _
  have hmq : (m : ℚ) ≠ 0 := by exact_mod_cast hm0.ne'
  have hdq : (d : ℚ) ≠ 0 := by exact_mod_cast hd
  have hKz : (0 : ℤ) < K := by exact_mod_cast hK
  set x : ℚ := (2 : ℚ) ^ s / (m : ℚ) ^ ell with hx
  set z : ℚ := (2 : ℚ) ^ (total w) / (m : ℚ) ^ K with hz
  have hz0 : z ≠ 0 := by positivity
  have h2 : (2 : ℚ) ≠ 0 := by norm_num
  have hbase : ∀ i ∈ Finset.range K,
      lin w m (gterm w ((i : ℤ), (S a 0 i : ℤ))) = qq a m i := by
    intro i hi
    have hi' := Finset.mem_range.mp hi
    obtain ⟨hd0, hm0'⟩ := divmod_small (i : ℤ) K hKz (by positivity) (by exact_mod_cast hi')
    rw [lin_gterm w m hK]
    simp only [hd0, hm0', zero_mul, sub_zero]
    unfold qq
    simp only [zpow_neg, zpow_natCast]
    rw [div_eq_mul_inv]
  have hshift : ∀ i ∈ Finset.range K,
      lin w m (gterm w ((ell : ℤ) + i, s + (S a 0 i : ℤ))) =
        if i < l then x * qq a m i else x * z⁻¹ * qq a m i := by
    intro i hi
    have hi' := Finset.mem_range.mp hi
    split_ifs with hil
    · obtain ⟨hd0, hm0'⟩ := divmod_small ((ell : ℤ) + i) K hKz (by positivity)
        (by omega)
      rw [lin_gterm w m hK]
      simp only [hd0, hm0', zero_mul, sub_zero]
      simp only [hx, qq, zpow_add₀ h2, zpow_add₀ hmq, zpow_neg, zpow_natCast, neg_add]
      field_simp
    · obtain ⟨hd0, hm0'⟩ := divmod_wrap ((ell : ℤ) + i) K hKz (by omega) (by omega)
      rw [lin_gterm w m hK]
      simp only [hd0, hm0', one_mul]
      simp only [hx, hz, qq, zpow_add₀ h2, zpow_sub₀ h2, zpow_add₀ hmq, zpow_sub₀ hmq,
        zpow_natCast, neg_sub]
      field_simp
  have hsum : lin w m (binomA w a ell s) =
      x * ∑ i ∈ Finset.range l, qq a m i + x * z⁻¹ * ∑ i ∈ Finset.Ico l K, qq a m i -
        ∑ i ∈ Finset.range K, qq a m i := by
    have hite : ∑ i ∈ Finset.range K,
        (if i < l then x * qq a m i else x * z⁻¹ * qq a m i) =
          x * ∑ i ∈ Finset.range l, qq a m i + x * z⁻¹ * ∑ i ∈ Finset.Ico l K, qq a m i := by
      rw [← Finset.sum_range_add_sum_Ico _ hlK, Finset.mul_sum, Finset.mul_sum]
      congr 1
      · exact Finset.sum_congr rfl (fun i hi => by
          simp [Finset.mem_range.mp hi])
      · exact Finset.sum_congr rfl (fun i hi => by
          simp [not_lt.mpr (Finset.mem_Ico.mp hi).1])
    rw [binomA_expand, map_sum,
      Finset.sum_congr rfl (fun i hi => by rw [map_sub, hshift i hi, hbase i hi]),
      Finset.sum_sub_distrib, hite]
  have hqK : qq a m K = z := by
    unfold qq; rw [hA]
  have hXKq : (X K : ℚ) = X 0 := by exact_mod_cast hXK
  have halg := alg_eval (qq a m) (fun i => (X i : ℚ)) x z m d K l hlK hz0 hmq hdq
    (fun i => qq_tele hmq X d hrec i) hqK hXKq
  rw [hsum, halg]
  have hT : S a 0 l + ∑ j ∈ Finset.Ico l K, a j = total w := by
    rw [← hA]
    unfold S
    simp only [zero_add]
    exact Finset.sum_range_add_sum_Ico _ hlK
  have hKl : (m : ℚ) ^ K = (m : ℚ) ^ ell * (m : ℚ) ^ l := by
    rw [← pow_add]; congr 1; omega
  have hA2 : (2 : ℚ) ^ total w =
      (2 : ℚ) ^ S a 0 l * (2 : ℚ) ^ ∑ j ∈ Finset.Ico l K, a j := by
    rw [← pow_add, hT]
  have hkey : x * z⁻¹ * qq a m l =
      (2 : ℚ) ^ (s - ((∑ j ∈ Finset.Ico l K, a j : ℕ) : ℤ)) := by
    rw [zpow_sub₀ h2, zpow_natCast]
    simp only [hx, hz, qq]
    rw [hKl, hA2]
    field_simp
  rw [hkey]

end LinBinom

section Core

variable {K : ℕ} (w : Fin K → ℕ) (m : ℕ)

/-- The abstract data of the core argument: a rotated letter sequence `a`
with its native cycle `X`, divisor `g` and `d = D/g`. -/
structure CoreData (a : ℕ → ℕ) (g : ℕ) (d : ℤ) (X : ℕ → ℤ) : Prop where
  hK : 0 < K
  hm : Odd m
  hA : S a 0 K = total w
  hg : 0 < g
  hgd : (g : ℤ) * d = denom m w
  hDodd : Odd (denom m w)
  hrec : ∀ i, 2 ^ a i * X (i + 1) = (m : ℤ) * X i + d
  hodd : ∀ i, Odd (X i)
  hper : X K = X 0
  hdist : ∀ l, 0 < l → l < K → X l ≠ X 0

variable {w m} {a : ℕ → ℕ} {g : ℕ} {d : ℤ} {X : ℕ → ℤ}

lemma CoreData.hd (h : CoreData w m a g d X) : d ≠ 0 := by
  intro h0
  have := h.hgd
  rw [h0, mul_zero] at this
  have h2 := h.hDodd
  rw [← this] at h2
  exact absurd h2 (by decide)

lemma CoreData.hm0 (h : CoreData w m a g d X) : 0 < m := by
  obtain ⟨u, hu⟩ := h.hm
  omega

lemma CoreData.lin_value (h : CoreData w m a g d X) {ell : ℕ} (hell : ell < K) (s : ℤ) :
    lin w m (binomA w a ell s) =
      (m : ℚ) * g / (m : ℚ) ^ K *
        ((2 : ℚ) ^ (s - ((∑ j ∈ Finset.Ico (K - ell) K, a j : ℕ) : ℤ)) * X (K - ell) - X 0) := by
  rw [lin_binomA w m h.hK h.hm0 h.hA X d h.hd h.hrec h.hper hell s]
  have hmq : (m : ℚ) ≠ 0 := by exact_mod_cast h.hm0.ne'
  have hdq : (d : ℚ) ≠ 0 := by exact_mod_cast h.hd
  have hgd : (g : ℚ) * d = 2 ^ total w - (m : ℚ) ^ K := by
    have := h.hgd
    unfold denom at this
    exact_mod_cast this
  have : (2 : ℚ) ^ total w / (m : ℚ) ^ K - 1 = g * d / (m : ℚ) ^ K := by
    rw [hgd]; field_simp
  rw [this]
  field_simp

lemma bracket_ne (h : CoreData w m a g d X) {ell : ℕ} (hell : ell < K) {s : ℤ}
    (hs : ((ell : ℤ), s) ≠ (0, 0)) :
    (2 : ℚ) ^ (s - ((∑ j ∈ Finset.Ico (K - ell) K, a j : ℕ) : ℤ)) * X (K - ell) - X 0 ≠ 0 := by
  intro h0
  set b : ℤ := s - ((∑ j ∈ Finset.Ico (K - ell) K, a j : ℕ) : ℤ) with hb
  have h0' : (2 : ℚ) ^ b * X (K - ell) = X 0 := by linarith
  have hXl := h.hodd (K - ell)
  have hX0 := h.hodd 0
  rcases lt_trichotomy b 0 with hb0 | hb0 | hb0
  · obtain ⟨n, hn⟩ : ∃ n : ℕ, b = -((n + 1 : ℕ) : ℤ) := ⟨(-b - 1).toNat, by omega⟩
    rw [hn, zpow_neg, zpow_natCast] at h0'
    have : (X (K - ell) : ℚ) = 2 ^ (n + 1) * X 0 := by
      field_simp at h0'
      linarith
    have hz : X (K - ell) = 2 ^ (n + 1) * X 0 := by exact_mod_cast this
    have : Even (X (K - ell)) := by
      rw [hz, pow_succ]
      exact (even_two.mul_left _).mul_right _
    exact (Int.not_even_iff_odd.mpr hXl) this
  · rw [hb0, zpow_zero, one_mul] at h0'
    have hz : X (K - ell) = X 0 := by exact_mod_cast h0'
    by_cases hell0 : ell = 0
    · subst hell0
      have hT : (∑ j ∈ Finset.Ico (K - 0) K, a j) = 0 := by simp
      rw [hT] at hb
      have hs0 : s = 0 := by simpa [hb] using hb0
      exact hs (by simp [hs0])
    · exact h.hdist (K - ell) (by omega) (by omega) hz
  · obtain ⟨n, hn⟩ : ∃ n : ℕ, b = ((n + 1 : ℕ) : ℤ) := ⟨(b - 1).toNat, by omega⟩
    rw [hn, zpow_natCast, pow_succ] at h0'
    have hz : (2 : ℤ) ^ n * 2 * X (K - ell) = X 0 := by exact_mod_cast h0'
    have : Even (X 0) := by
      rw [← hz]
      exact (even_two.mul_left _).mul_right _
    exact (Int.not_even_iff_odd.mpr hX0) this

lemma S_add_tail (a : ℕ → ℕ) {K l : ℕ} (hl : l ≤ K) :
    S a 0 l + ∑ j ∈ Finset.Ico l K, a j = S a 0 K := by
  unfold S
  simp only [zero_add]
  exact Finset.sum_range_add_sum_Ico _ hl

lemma S_mono (a : ℕ → ℕ) {l i : ℕ} (hli : l ≤ i) : S a 0 l ≤ S a 0 i := by
  unfold S
  exact Finset.sum_le_sum_of_subset (Finset.range_mono hli)

lemma support_cases {ell : ℕ} (s : ℤ) (a : ℕ → ℕ) (x : PhaseGroup K (total w))
    (hx : x ∈ (binomA w a ell s).coeff.support) :
    ∃ i, i < K ∧ (x = QuotientAddGroup.mk ((ell : ℤ) + i, s + (S a 0 i : ℤ)) ∨
      x = QuotientAddGroup.mk ((i : ℤ), (S a 0 i : ℤ))) := by
  by_contra hcon
  push Not at hcon
  have hx' : (binomA w a ell s).coeff x ≠ 0 := Finsupp.mem_support_iff.mp hx
  apply hx'
  rw [binomA_expand, AddMonoidAlgebra.coeff_sum, Finsupp.finsetSum_apply]
  refine Finset.sum_eq_zero (fun i hi => ?_)
  have hi' := Finset.mem_range.mp hi
  obtain ⟨h1, h2⟩ := hcon i hi'
  simp only [AddMonoidAlgebra.coeff_sub, Finsupp.sub_apply, gterm, AddMonoidAlgebra.coeff_single,
    Finsupp.single_apply]
  simp [Ne.symm h1, Ne.symm h2]

lemma CoreData.support_bounds (h : CoreData w m a g d X) {ell : ℕ} (hell : ell < K) (s : ℤ)
    {x : PhaseGroup K (total w)} (hx : x ∈ (binomA w a ell s).coeff.support) :
    (0 ≤ (coord w x).1 ∧ (coord w x).1 < (K : ℤ)) ∧
      min 0 (s - ((∑ j ∈ Finset.Ico (K - ell) K, a j : ℕ) : ℤ)) ≤ (coord w x).2 := by
  have hKz : (0 : ℤ) < K := by exact_mod_cast h.hK
  obtain ⟨i, hiK, hxi⟩ := support_cases (w := w) s a x hx
  have hT := S_add_tail a (Nat.sub_le K ell)
  rw [h.hA] at hT
  have hT' : (S a 0 (K - ell) : ℤ) + ((∑ j ∈ Finset.Ico (K - ell) K, a j : ℕ) : ℤ) = total w := by
    exact_mod_cast hT
  rcases hxi with rfl | rfl
  · rw [coord_mk w h.hK]
    refine ⟨⟨Int.emod_nonneg _ hKz.ne', Int.emod_lt_of_pos _ hKz⟩, ?_⟩
    simp only
    by_cases hil : i < K - ell
    · obtain ⟨hd0, hm0'⟩ := divmod_small ((ell : ℤ) + i) K hKz (by positivity) (by omega)
      rw [hd0]
      have : (0 : ℤ) ≤ ((∑ j ∈ Finset.Ico (K - ell) K, a j : ℕ) : ℤ) := by positivity
      have : (0 : ℤ) ≤ (S a 0 i : ℤ) := by positivity
      rw [zero_mul, sub_zero]
      exact le_trans (min_le_right _ _) (by linarith)
    · obtain ⟨hd0, hm0'⟩ := divmod_wrap ((ell : ℤ) + i) K hKz (by omega) (by omega)
      rw [hd0]
      have : S a 0 (K - ell) ≤ S a 0 i := S_mono a (by omega)
      have : (S a 0 (K - ell) : ℤ) ≤ (S a 0 i : ℤ) := by exact_mod_cast this
      exact le_trans (min_le_right _ _) (by linarith)
  · rw [coord_mk w h.hK]
    refine ⟨⟨Int.emod_nonneg _ hKz.ne', Int.emod_lt_of_pos _ hKz⟩, ?_⟩
    simp only
    obtain ⟨hd0, hm0'⟩ := divmod_small (i : ℤ) K hKz (by positivity) (by exact_mod_cast hiK)
    rw [hd0, zero_mul, sub_zero]
    exact le_trans (min_le_left _ _) (by positivity)

end Core

section Cleared

variable {K : ℕ} (w : Fin K → ℕ) (m : ℕ)

/-- The cleared numerator of an arbitrary group-ring element. -/
noncomputable def clearedOf (f : AddMonoidAlgebra ℤ (PhaseGroup K (total w)))
    (astar kstar : ℤ) : ℤ :=
  ∑ x ∈ f.coeff.support,
    f.coeff x * 2 ^ ((coord w x).2 - astar).toNat * (m : ℤ) ^ (kstar - (coord w x).1).toNat

lemma clearedOf_cast (hm0 : 0 < m) (f : AddMonoidAlgebra ℤ (PhaseGroup K (total w)))
    (astar kstar : ℤ) (hlow : ∀ x ∈ f.coeff.support, astar ≤ (coord w x).2)
    (hup : ∀ x ∈ f.coeff.support, (coord w x).1 ≤ kstar) :
    ((clearedOf w m f astar kstar : ℤ) : ℚ) =
      (2 : ℚ) ^ (-astar) * (m : ℚ) ^ kstar * lin w m f := by
  have hmq : (m : ℚ) ≠ 0 := by exact_mod_cast hm0.ne'
  have h2 : (2 : ℚ) ≠ 0 := by norm_num
  unfold clearedOf
  rw [lin_apply, Finset.mul_sum]
  push_cast
  refine Finset.sum_congr rfl (fun x hx => ?_)
  have e1 : (2 : ℚ) ^ (((coord w x).2 - astar).toNat) = (2 : ℚ) ^ ((coord w x).2 - astar) := by
    rw [← zpow_natCast, Int.toNat_of_nonneg (by linarith [hlow x hx])]
  have e2 : (m : ℚ) ^ ((kstar - (coord w x).1).toNat) = (m : ℚ) ^ (kstar - (coord w x).1) := by
    rw [← zpow_natCast, Int.toNat_of_nonneg (by linarith [hup x hx])]
  rw [e1, e2]
  unfold phi
  rw [sub_eq_add_neg, zpow_add₀ h2, sub_eq_add_neg, zpow_add₀ hmq]
  ring

end Cleared

section Core6

lemma padic2_pow23 (a b : ℕ) : padicValNat 2 (2 ^ a * 3 ^ b) = a := by
  rw [padicValNat.mul (by positivity) (by positivity), padicValNat.prime_pow]
  have : padicValNat 2 (3 ^ b) = 0 := by
    apply padicValNat.eq_zero_of_not_dvd
    intro h
    have := (Nat.Prime.dvd_of_dvd_pow Nat.prime_two h)
    omega
  omega

lemma padic3_pow23 (a b : ℕ) : padicValNat 3 (2 ^ a * 3 ^ b) = b := by
  rw [padicValNat.mul (by positivity) (by positivity), padicValNat.prime_pow]
  have : padicValNat 3 (2 ^ a) = 0 := by
    apply padicValNat.eq_zero_of_not_dvd
    intro h
    have := (Nat.Prime.dvd_of_dvd_pow Nat.prime_three h)
    omega
  omega

lemma core6_mul_pow (n : ℤ) (a b : ℕ) : core6 (n * (2 ^ a * 3 ^ b)) = core6 n := by
  by_cases hn : n = 0
  · simp [hn, core6]
  have hn' : n.natAbs ≠ 0 := Int.natAbs_ne_zero.mpr hn
  have hab : (2 : ℕ) ^ a * 3 ^ b ≠ 0 := by positivity
  have habs : (n * (2 ^ a * 3 ^ b)).natAbs = n.natAbs * (2 ^ a * 3 ^ b) := by
    rw [Int.natAbs_mul]
    congr 1
  unfold core6
  rw [habs, padicValNat.mul hn' hab, padicValNat.mul hn' hab, padic2_pow23, padic3_pow23]
  have : (2 : ℕ) ^ (padicValNat 2 n.natAbs + a) * 3 ^ (padicValNat 3 n.natAbs + b) =
      (2 ^ padicValNat 2 n.natAbs * 3 ^ padicValNat 3 n.natAbs) * (2 ^ a * 3 ^ b) := by
    rw [pow_add, pow_add]; ring
  rw [this]
  exact Nat.mul_div_mul_right _ _ (Nat.pos_of_ne_zero hab)

lemma core6_mul_coprime (g : ℕ) (hg : 0 < g) (h2 : ¬ 2 ∣ g) (h3 : ¬ 3 ∣ g) (V : ℤ) :
    core6 ((g : ℤ) * V) = g * core6 V := by
  by_cases hV : V = 0
  · simp [hV, core6]
  have hV' : V.natAbs ≠ 0 := Int.natAbs_ne_zero.mpr hV
  have habs : ((g : ℤ) * V).natAbs = g * V.natAbs := by
    rw [Int.natAbs_mul, Int.natAbs_natCast]
  have hv2 : padicValNat 2 g = 0 := padicValNat.eq_zero_of_not_dvd h2
  have hv3 : padicValNat 3 g = 0 := padicValNat.eq_zero_of_not_dvd h3
  unfold core6
  rw [habs, padicValNat.mul hg.ne' hV', padicValNat.mul hg.ne' hV', hv2, hv3, zero_add, zero_add]
  have hd2 : 2 ^ padicValNat 2 V.natAbs ∣ V.natAbs := pow_padicValNat_dvd
  have hd3 : 3 ^ padicValNat 3 V.natAbs ∣ V.natAbs := pow_padicValNat_dvd
  have hcop : Nat.Coprime (2 ^ padicValNat 2 V.natAbs) (3 ^ padicValNat 3 V.natAbs) :=
    Nat.Coprime.pow _ _ (by norm_num)
  exact Nat.mul_div_assoc g (hcop.mul_dvd_of_dvd_of_dvd hd2 hd3)

end Core6

/-- `V = 2^max(b,0) X_l - 2^max(-b,0) X_0`. -/
def Vof (b : ℤ) (xl x0 : ℤ) : ℤ :=
  2 ^ (max b 0).toNat * xl - 2 ^ (max (-b) 0).toNat * x0

lemma Vof_cast (b : ℤ) (xl x0 : ℤ) :
    (2 : ℚ) ^ b * xl - x0 = (2 : ℚ) ^ (min 0 b) * (Vof b xl x0 : ℚ) := by
  have h2 : (2 : ℚ) ≠ 0 := by norm_num
  unfold Vof
  push_cast
  rcases le_or_gt 0 b with hb | hb
  · have e1 : (max b 0).toNat = b.toNat := by rw [max_eq_left hb]
    have e2 : max (-b) 0 = 0 := max_eq_right (by omega)
    rw [min_eq_left hb, e2, e1]
    simp only [Int.toNat_zero, pow_zero, one_mul, zpow_zero]
    rw [← zpow_natCast, Int.toNat_of_nonneg hb]
  · have e1 : max b 0 = 0 := max_eq_right hb.le
    have e2 : (max (-b) 0).toNat = (-b).toNat := by rw [max_eq_left (by omega)]
    rw [min_eq_right hb.le, e1, e2]
    simp only [Int.toNat_zero, pow_zero, one_mul]
    rw [← zpow_natCast, Int.toNat_of_nonneg (by omega), mul_sub, ← mul_assoc, ← zpow_add₀ h2]
    simp

section CoreMain

variable {K : ℕ} {w : Fin K → ℕ} {m : ℕ} {a : ℕ → ℕ} {g : ℕ} {d : ℤ} {X : ℕ → ℤ}

/-- Surviving exponents. -/
def expSet (w : Fin K → ℕ) (N : AddMonoidAlgebra ℤ (PhaseGroup K (total w))) : Set ℤ :=
  {a : ℤ | ∃ x ∈ N.coeff.support, (coord w x).2 = a}

/-- Surviving clocks. -/
def clkSet (w : Fin K → ℕ) (N : AddMonoidAlgebra ℤ (PhaseGroup K (total w))) : Set ℤ :=
  {k : ℤ | ∃ x ∈ N.coeff.support, (coord w x).1 = k}

lemma CoreData.cop_two (h : CoreData w m a g d X) : IsCoprime (g : ℤ) 2 := by
  have h2 : IsCoprime (denom m w) 2 := by
    rw [Int.isCoprime_iff_gcd_eq_one]
    obtain ⟨u, hu⟩ := h.hDodd
    rw [hu]
    simp [Int.gcd_comm]
  exact h2.of_isCoprime_of_dvd_left (Dvd.intro d h.hgd)

lemma CoreData.cop_m (h : CoreData w m a g d X) : IsCoprime (g : ℤ) (m : ℤ) := by
  have hm2 : IsCoprime (m : ℤ) 2 := by
    rw [Int.isCoprime_iff_gcd_eq_one]
    obtain ⟨u, hu⟩ := h.hm
    rw [hu]
    push_cast
    simp [Int.gcd_comm]
  obtain ⟨K', hK'⟩ : ∃ K', K = K' + 1 := ⟨K - 1, by have := h.hK; omega⟩
  have hD : IsCoprime (m : ℤ) (denom m w) := by
    have h1 : IsCoprime (m : ℤ) ((2 : ℤ) ^ total w) := hm2.pow_right
    have h2 := h1.add_mul_left_right (-(m : ℤ) ^ K')
    have : (2 : ℤ) ^ total w + m * (-(m : ℤ) ^ K') = denom m w := by
      have hmK : (m : ℤ) ^ K = (m : ℤ) ^ K' * m := by rw [hK', pow_succ]
      unfold denom
      rw [hmK]
      ring
    rwa [this] at h2
  exact (hD.symm).of_isCoprime_of_dvd_left (Dvd.intro d h.hgd)

theorem core_main (h : CoreData w m a g d X) {ell : ℕ} (hell : ell < K) {s : ℤ}
    (hs : ((ell : ℤ), s) ≠ (0, 0)) {b : ℤ}
    (hb : b = s - ((∑ j ∈ Finset.Ico (K - ell) K, a j : ℕ) : ℤ)) :
    binomA w a ell s ≠ 0 ∧
    (∃ astar kstar : ℤ, IsLeast (expSet w (binomA w a ell s)) astar ∧
      IsGreatest (clkSet w (binomA w a ell s)) kstar) ∧
    ∀ astar kstar : ℤ, IsLeast (expSet w (binomA w a ell s)) astar →
      IsGreatest (clkSet w (binomA w a ell s)) kstar →
      0 ≤ astar - min 0 b ∧ 0 ≤ (K : ℤ) - 1 - kstar ∧
      ((clearedOf w m (binomA w a ell s) astar kstar : ℤ) : ℚ) =
        (g : ℚ) * (Vof b (X (K - ell)) (X 0) : ℚ) /
          (2 ^ (astar - min 0 b).toNat * (m : ℚ) ^ ((K : ℤ) - 1 - kstar).toNat) ∧
      clearedOf w m (binomA w a ell s) astar kstar ≠ 0 ∧
      (2 ^ (astar - min 0 b).toNat * (m : ℤ) ^ ((K : ℤ) - 1 - kstar).toNat) ∣
        Vof b (X (K - ell)) (X 0) ∧
      (m = 3 → core6 (clearedOf w m (binomA w a ell s) astar kstar) =
        g * core6 (Vof b (X (K - ell)) (X 0))) := by
  have hmq : (m : ℚ) ≠ 0 := by exact_mod_cast h.hm0.ne'
  have hgq : (g : ℚ) ≠ 0 := by exact_mod_cast h.hg.ne'
  have h2 : (2 : ℚ) ≠ 0 := by norm_num
  have hlin := h.lin_value hell s
  rw [← hb] at hlin
  have hbr := bracket_ne h hell hs
  rw [← hb] at hbr
  have hlinne : lin w m (binomA w a ell s) ≠ 0 := by
    rw [hlin]
    exact mul_ne_zero (by positivity) hbr
  have hne : binomA w a ell s ≠ 0 := by
    intro h0
    rw [h0, map_zero] at hlinne
    exact hlinne rfl
  have hsupp : (binomA w a ell s).coeff.support.Nonempty := by
    rw [Finsupp.support_nonempty_iff]
    intro h0
    exact hne (AddMonoidAlgebra.coeff_eq_zero.mp h0)
  refine ⟨hne, ?_, ?_⟩
  · obtain ⟨x0, hx0, hmin⟩ := Finset.exists_min_image _ (fun x => (coord w x).2) hsupp
    obtain ⟨x1, hx1, hmax⟩ := Finset.exists_max_image _ (fun x => (coord w x).1) hsupp
    exact ⟨(coord w x0).2, (coord w x1).1,
      ⟨⟨x0, hx0, rfl⟩, by rintro _ ⟨x, hx, rfl⟩; exact hmin x hx⟩,
      ⟨⟨x1, hx1, rfl⟩, by rintro _ ⟨x, hx, rfl⟩; exact hmax x hx⟩⟩
  intro astar kstar hL hG
  have hlow : ∀ x ∈ (binomA w a ell s).coeff.support, astar ≤ (coord w x).2 :=
    fun x hx => hL.2 ⟨x, hx, rfl⟩
  have hup : ∀ x ∈ (binomA w a ell s).coeff.support, (coord w x).1 ≤ kstar :=
    fun x hx => hG.2 ⟨x, hx, rfl⟩
  obtain ⟨x0, hx0, hxa⟩ := hL.1
  obtain ⟨x1, hx1, hxk⟩ := hG.1
  have hα : 0 ≤ astar - min 0 b := by
    have := (h.support_bounds hell s hx0).2
    rw [← hb, hxa] at this
    linarith
  have hβ : 0 ≤ (K : ℤ) - 1 - kstar := by
    have := (h.support_bounds hell s hx1).1.2
    rw [hxk] at this
    linarith
  have hcl0 := clearedOf_cast w m h.hm0 (binomA w a ell s) astar kstar hlow hup
  set α : ℤ := astar - min 0 b with hαdef
  set β : ℤ := (K : ℤ) - 1 - kstar with hβdef
  have hden : (2 : ℚ) ^ α.toNat * (m : ℚ) ^ β.toNat = (2 : ℚ) ^ α * (m : ℚ) ^ β := by
    rw [← zpow_natCast, ← zpow_natCast (m : ℚ), Int.toNat_of_nonneg hα, Int.toNat_of_nonneg hβ]
  have hden0 : (2 : ℚ) ^ α.toNat * (m : ℚ) ^ β.toNat ≠ 0 := by positivity
  have e2 : (2 : ℚ) ^ (-astar) * (2 : ℚ) ^ (min 0 b) * (2 : ℚ) ^ α = 1 := by
    rw [← zpow_add₀ h2, ← zpow_add₀ h2, hαdef]
    simp
  have e3 : (m : ℚ) ^ kstar * (m : ℚ) * (m : ℚ) ^ β = (m : ℚ) ^ K := by
    have : (m : ℚ) ^ kstar * (m : ℚ) ^ (1 : ℤ) * (m : ℚ) ^ β = (m : ℚ) ^ ((K : ℤ)) := by
      rw [← zpow_add₀ hmq, ← zpow_add₀ hmq, hβdef]
      congr 1
      ring
    rw [zpow_one, zpow_natCast] at this
    exact this
  have key : ((clearedOf w m (binomA w a ell s) astar kstar : ℤ) : ℚ) *
      (2 ^ α.toNat * (m : ℚ) ^ β.toNat) = g * (Vof b (X (K - ell)) (X 0) : ℚ) := by
    rw [hcl0, hlin, Vof_cast, hden]
    calc _ = ((2 : ℚ) ^ (-astar) * (2 : ℚ) ^ (min 0 b) * (2 : ℚ) ^ α) *
          (((m : ℚ) ^ kstar * (m : ℚ) * (m : ℚ) ^ β) / (m : ℚ) ^ K) *
          (g * (Vof b (X (K - ell)) (X 0) : ℚ)) := by ring
      _ = _ := by
        rw [e2, e3, div_self (by positivity)]
        ring
  have hcne : clearedOf w m (binomA w a ell s) astar kstar ≠ 0 := by
    intro hz
    have hz' : ((clearedOf w m (binomA w a ell s) astar kstar : ℤ) : ℚ) = 0 := by
      exact_mod_cast hz
    rw [hcl0] at hz'
    exact mul_ne_zero (mul_ne_zero (zpow_ne_zero _ h2) (zpow_ne_zero _ hmq)) hlinne hz'
  have keyZ : clearedOf w m (binomA w a ell s) astar kstar *
      (2 ^ α.toNat * (m : ℤ) ^ β.toNat) = g * Vof b (X (K - ell)) (X 0) := by
    exact_mod_cast key
  refine ⟨hα, hβ, ?_, hcne, ?_, ?_⟩
  · rw [eq_div_iff hden0]
    exact key
  · have hcop : IsCoprime (2 ^ α.toNat * (m : ℤ) ^ β.toNat) (g : ℤ) :=
      IsCoprime.mul_left (h.cop_two.symm.pow_left) (h.cop_m.symm.pow_left)
    have hdvd : (2 ^ α.toNat * (m : ℤ) ^ β.toNat) ∣ Vof b (X (K - ell)) (X 0) * g := by
      exact ⟨_, by rw [mul_comm _ (g : ℤ)]; exact keyZ.symm.trans (mul_comm _ _)⟩
    exact hcop.dvd_of_dvd_mul_right hdvd
  · intro hm3
    subst hm3
    have hc2 : Nat.Coprime g 2 := by
      have := h.cop_two
      exact Nat.isCoprime_iff_coprime.mp (by exact_mod_cast this)
    have hc3 : Nat.Coprime g 3 := by
      have := h.cop_m
      exact Nat.isCoprime_iff_coprime.mp (by exact_mod_cast this)
    have hn2 : ¬ 2 ∣ g := (Nat.Prime.coprime_iff_not_dvd Nat.prime_two).mp hc2.symm
    have hn3 : ¬ 3 ∣ g := (Nat.Prime.coprime_iff_not_dvd Nat.prime_three).mp hc3.symm
    have hk6 : core6 (clearedOf w 3 (binomA w a ell s) astar kstar *
        (2 ^ α.toNat * 3 ^ β.toNat)) = core6 (clearedOf w 3 (binomA w a ell s) astar kstar) :=
      core6_mul_pow _ _ _
    rw [← hk6]
    have : clearedOf w 3 (binomA w a ell s) astar kstar * (2 ^ α.toNat * 3 ^ β.toNat) =
        g * Vof b (X (K - ell)) (X 0) := by
      have := keyZ
      push_cast at this
      exact this
    rw [this]
    exact core6_mul_coprime g h.hg hn2 hn3 _

end CoreMain

section Rotation

variable {K : ℕ} (w : Fin K → ℕ)

lemma sum_period_shift {M : Type*} [AddCommGroup M] (h : ℕ → M) (hper : ∀ i, h (i + K) = h i)
    (c : ℕ) : ∑ j ∈ Finset.range K, h (c + j) = ∑ i ∈ Finset.range K, h i := by
  induction c with
  | zero => simp
  | succ c ih =>
    have h1 : ∑ j ∈ Finset.range (K + 1), h (c + j) =
        ∑ j ∈ Finset.range K, h (c + (j + 1)) + h (c + 0) := Finset.sum_range_succ' _ K
    have h2 : ∑ j ∈ Finset.range (K + 1), h (c + j) =
        ∑ j ∈ Finset.range K, h (c + j) + h (c + K) := Finset.sum_range_succ _ K
    have h3 : ∑ j ∈ Finset.range K, h (c + 1 + j) = ∑ j ∈ Finset.range K, h (c + (j + 1)) :=
      Finset.sum_congr rfl (fun j _ => by rw [show c + 1 + j = c + (j + 1) by omega])
    have h4 : h (c + K) = h c := hper c
    rw [h3, ← ih]
    rw [h4] at h2
    rw [add_zero] at h1
    have := h1.symm.trans h2
    exact add_right_cancel (b := h c) this

lemma pref_add_period (i : ℕ) : pref w (i + K) = pref w i + total w := by
  unfold pref
  rw [Finset.sum_range_add]
  congr 1
  exact (S_periodic (letter_period w) i).trans (S_letter_zero w)

lemma gterm_period (c d : ℤ) (i : ℕ) :
    gterm w (((i + K : ℕ) : ℤ) - c, ((pref w (i + K) : ℕ) : ℤ) - d) =
      gterm w ((i : ℤ) - c, (pref w i : ℤ) - d) := by
  unfold gterm
  congr 1
  rw [QuotientAddGroup.eq, AddSubgroup.mem_zmultiples_iff]
  refine ⟨-1, ?_⟩
  rw [pref_add_period]
  ext <;> simp

lemma S_shift (c j : ℕ) :
    (S (fun t => letter w (c + t)) 0 j : ℤ) = (pref w (c + j) : ℤ) - (pref w c : ℤ) := by
  unfold pref S
  rw [Finset.sum_range_add]
  simp only [zero_add]
  push_cast
  ring

lemma rotated_eq (c ell : ℕ) (s : ℤ) :
    rotated w c ell s = binomA w (fun j => letter w (c + j)) ell s := by
  unfold rotated binomial binomA bigF
  rw [mul_left_comm]
  congr 1
  rw [Finset.mul_sum]
  have h1 : ∀ i ∈ Finset.range K,
      gterm w (-(c : ℤ), -(pref w c : ℤ)) * gterm w ((i : ℤ), (pref w i : ℤ)) =
        gterm w ((i : ℤ) - c, (pref w i : ℤ) - (pref w c : ℤ)) := by
    intro i _
    rw [gterm_mul]
    congr 1
    ext <;> simp [sub_eq_add_neg, add_comm]
  rw [Finset.sum_congr rfl h1]
  have h2 : ∀ j ∈ Finset.range K,
      gterm w ((j : ℤ), (S (fun t => letter w (c + t)) 0 j : ℤ)) =
        gterm w (((c + j : ℕ) : ℤ) - c, (pref w (c + j) : ℤ) - (pref w c : ℤ)) := by
    intro j _
    rw [S_shift]
    congr 2
    push_cast
    ring
  rw [Finset.sum_congr rfl h2]
  exact (sum_period_shift (fun i => gterm w ((i : ℤ) - c, (pref w i : ℤ) - (pref w c : ℤ)))
    (fun i => gterm_period w c (pref w c) i) c).symm

end Rotation

section Final

variable {K : ℕ} (w : Fin K → ℕ) (m : ℕ)

lemma hA_rot (c : ℕ) : S (fun t => letter w (c + t)) 0 K = total w := by
  have h := S_periodic (letter_period w) c
  rw [← S_letter_zero w, ← h]
  unfold S
  simp

lemma coreData_rot (hK : 0 < K) (hpos : ∀ i, 0 < w i) (hm : Odd m) (hprim : IsPrimitive w)
    (c : ℕ) :
    CoreData w m (fun t => letter w (c + t)) (gcdDC m w) (denom m w / (gcdDC m w : ℤ))
      (fun i => nativeCycle m w (c + i)) where
  hK := hK
  hm := hm
  hA := hA_rot w c
  hg := gcdDC_pos w m hK hpos hm
  hgd := Int.mul_ediv_cancel' (gcdDC_dvd_denom w m)
  hDodd := denom_odd' w m hK hpos hm
  hrec := fun i => native_rec w m hK hpos hm (c + i)
  hodd := fun i => native_odd w m hK hpos hm (c + i)
  hper := native_period w m hK hpos hm c
  hdist := fun _ hl0 hlK => native_ne_of_primitive w m hK hpos hm hprim c hl0 hlK

lemma binomial_eq_rotated (ell : ℕ) (s : ℤ) : binomial w ell s = rotated w 0 ell s := by
  unfold rotated
  have h0 : pref w 0 = 0 := by simp [pref]
  rw [h0]
  have := gterm_zero w
  simp only [Nat.cast_zero, neg_zero]
  rw [this, one_mul]

/-- The claim. -/
theorem claim : statement := by
  intro K w m hK hpos hprim hm hm3 ell s hell hs
  refine ⟨?_, fun c hc => ?_⟩
  · have h0 := (core_main (coreData_rot w m hK hpos hm hprim 0) hell hs rfl).1
    rw [binomial_eq_rotated, rotated_eq]
    exact h0
  · have hcore := core_main (coreData_rot w m hK hpos hm hprim c) hell hs
      (b := s - (tailSum w c ell : ℤ)) rfl
    rw [← rotated_eq] at hcore
    exact ⟨hcore.2.1, hcore.2.2⟩

end Final
