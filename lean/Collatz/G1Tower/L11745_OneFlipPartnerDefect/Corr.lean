/-
Collatz/G1Tower/L11745_OneFlipPartnerDefect/Corr.lean -- the trace-sign
autocorrelation of claim L11745.

Wiki claim: wiki/theory/g1_tower/L11745_one_flip_partner_defect.

Proof route:

* Character summation: the powers `alpha^j`, `j < T`, run once over the nonzero
  field elements, the additive character `(-1)^Tr` sums to zero over the field,
  and `1 + alpha^a` is nonzero for `a != 0`, so the cyclic correlation of the
  clean sign sequence is `(T+1) delta_a - 1` (`corr_s`).
* Expanding the one flipped sign gives the cyclic correlation of `epsilon`
  (`corr_eps`).
* The product `G G^*` in the cyclic ring is the sum of these correlations
  against `X^a` (`GGstar_eq`), which is the identity `corrIdentity`.
-/
import Collatz.G1Tower.L11745_OneFlipPartnerDefect.Statement
import Collatz.G1Tower.L10758_OneFlipContactBorder.Proof

namespace Collatz.L11745

open Polynomial

/-- The additive character `(-1)^Tr`. -/
noncomputable def chi (k : ℕ) (x : GaloisField 2 (2 * k)) : ℤ :=
  (-1) ^ (Algebra.trace (ZMod 2) (GaloisField 2 (2 * k)) x).val

theorem chi_add (k : ℕ) (x y : GaloisField 2 (2 * k)) : chi k (x + y) = chi k x * chi k y := by
  unfold chi
  rw [map_add, ← pow_add]
  generalize Algebra.trace (ZMod 2) (GaloisField 2 (2 * k)) x = a
  generalize Algebra.trace (ZMod 2) (GaloisField 2 (2 * k)) y = b
  revert a b; decide

theorem chi_sum_zero (k : ℕ) [Fintype (GaloisField 2 (2 * k))] :
    ∑ x : GaloisField 2 (2 * k), chi k x = 0 := by
  classical
  have hex : ∃ y : GaloisField 2 (2 * k), Algebra.trace (ZMod 2) (GaloisField 2 (2 * k)) y = 1 := by
    by_contra hne
    push Not at hne
    have := L10758.trace_zero_of_all (2 * k) 1 (fun x => by
      have h := hne x
      simp only [one_mul]
      revert h
      generalize Algebra.trace (ZMod 2) (GaloisField 2 (2 * k)) x = a
      revert a; decide)
    exact one_ne_zero this
  obtain ⟨y, hy⟩ := hex
  have hyc : chi k y = -1 := by unfold chi; rw [hy]; decide
  have h1 : ∑ x : GaloisField 2 (2 * k), chi k x =
      ∑ x : GaloisField 2 (2 * k), chi k (x + y) :=
    (Equiv.sum_comp (Equiv.addRight y) (chi k)).symm
  simp_rw [chi_add, hyc, mul_neg_one, Finset.sum_neg_distrib] at h1
  linarith

theorem T_def (k : ℕ) : T k = 2 ^ (2 * k) - 1 := rfl

theorem orderOf_gen (k : ℕ) (hk : 1 ≤ k) (α : GaloisField 2 (2 * k))
    (hα : ∀ x : GaloisField 2 (2 * k), x ≠ 0 → ∃ n : ℕ, α ^ n = x) (hα0 : α ≠ 0) :
    orderOf (Units.mk0 α hα0) = T k := by
  rw [orderOf_eq_card_of_forall_mem_zpowers, Nat.card_units, GaloisField.card 2 (2 * k) (by omega),
    T_def]
  intro y
  obtain ⟨n, hn⟩ := hα y.val y.ne_zero
  refine ⟨n, ?_⟩
  ext
  simpa using hn

theorem gen_ne_zero (k : ℕ) (hk : 1 ≤ k) (α : GaloisField 2 (2 * k))
    (hα : ∀ x : GaloisField 2 (2 * k), x ≠ 0 → ∃ n : ℕ, α ^ n = x) : α ≠ 0 := by
  exact (L10758.gen_ne (2 * k) (by omega) α hα).1

theorem pow_T (k : ℕ) (hk : 1 ≤ k) (α : GaloisField 2 (2 * k))
    (hα : ∀ x : GaloisField 2 (2 * k), x ≠ 0 → ∃ n : ℕ, α ^ n = x) : α ^ T k = 1 := by
  have hα0 := gen_ne_zero k hk α hα
  have := orderOf_gen k hk α hα hα0
  have h2 := pow_orderOf_eq_one (Units.mk0 α hα0)
  rw [this] at h2
  simpa using congrArg Units.val h2

theorem pow_inj (k : ℕ) (hk : 1 ≤ k) (α : GaloisField 2 (2 * k))
    (hα : ∀ x : GaloisField 2 (2 * k), x ≠ 0 → ∃ n : ℕ, α ^ n = x) {i j : ℕ}
    (hi : i < T k) (hj : j < T k) (h : α ^ i = α ^ j) : i = j := by
  have hα0 := gen_ne_zero k hk α hα
  have ho := orderOf_gen k hk α hα hα0
  refine pow_injOn_Iio_orderOf (x := Units.mk0 α hα0) ?_ ?_ ?_
  · simpa [ho] using hi
  · simpa [ho] using hj
  · ext; simpa using h

theorem T_pos (k : ℕ) (hk : 1 ≤ k) : 0 < T k := by
  rw [T_def]
  have : 2 ≤ 2 ^ (2 * k) := by
    calc 2 = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ (2 * k) := Nat.pow_le_pow_right (by norm_num) (by omega)
  omega

theorem sum_univ_pow (k : ℕ) (hk : 1 ≤ k) (α : GaloisField 2 (2 * k))
    (hα : ∀ x : GaloisField 2 (2 * k), x ≠ 0 → ∃ n : ℕ, α ^ n = x)
    [Fintype (GaloisField 2 (2 * k))] (f : GaloisField 2 (2 * k) → ℤ) :
    ∑ x, f x = f 0 + ∑ j ∈ Finset.range (T k), f (α ^ j) := by
  classical
  have hα0 := gen_ne_zero k hk α hα
  have hT := pow_T k hk α hα
  have hTpos := T_pos k hk
  have hu : (Finset.univ : Finset (GaloisField 2 (2 * k))) =
      insert 0 ((Finset.range (T k)).image (fun j => α ^ j)) := by
    ext x
    simp only [Finset.mem_univ, Finset.mem_insert, Finset.mem_image, Finset.mem_range, true_iff]
    by_cases hx : x = 0
    · exact Or.inl hx
    · right
      obtain ⟨n, hn⟩ := hα x hx
      refine ⟨n % T k, Nat.mod_lt _ hTpos, ?_⟩
      rw [← hn]
      conv_rhs => rw [← Nat.mod_add_div n (T k), pow_add, pow_mul, hT, one_pow, mul_one]
  rw [hu, Finset.sum_insert, Finset.sum_image]
  · intro i hi j hj h
    exact pow_inj k hk α hα (Finset.mem_range.1 hi) (Finset.mem_range.1 hj) h
  · simp only [Finset.mem_image, Finset.mem_range, not_exists, not_and]
    intro j _ h
    exact pow_ne_zero _ hα0 h

theorem sgn_eq_chi (k : ℕ) (α : GaloisField 2 (2 * k)) (i : ℕ) : sgn k α i = chi k (α ^ i) := rfl

theorem pow_mod_T (k : ℕ) (hk : 1 ≤ k) (α : GaloisField 2 (2 * k))
    (hα : ∀ x : GaloisField 2 (2 * k), x ≠ 0 → ∃ n : ℕ, α ^ n = x) (n : ℕ) :
    α ^ (n % T k) = α ^ n := by
  conv_rhs => rw [← Nat.mod_add_div n (T k), pow_add, pow_mul, pow_T k hk α hα, one_pow, mul_one]

theorem corr_s (k : ℕ) (hk : 1 ≤ k) (α : GaloisField 2 (2 * k))
    (hα : ∀ x : GaloisField 2 (2 * k), x ≠ 0 → ∃ n : ℕ, α ^ n = x) (a : ℕ) (ha : a < T k) :
    ∑ j ∈ Finset.range (T k), sgn k α j * sgn k α ((j + a) % T k) =
      (T k + 1 : ℤ) * (if a = 0 then 1 else 0) - 1 := by
  classical
  haveI : Fintype (GaloisField 2 (2 * k)) := Fintype.ofFinite _
  have hα0 := gen_ne_zero k hk α hα
  have e1 : ∀ j : ℕ, sgn k α j * sgn k α ((j + a) % T k) = chi k (α ^ j * (1 + α ^ a)) := by
    intro j
    rw [sgn_eq_chi, sgn_eq_chi, pow_mod_T k hk α hα, ← chi_add, mul_add, mul_one, pow_add]
  simp_rw [e1]
  by_cases h0 : a = 0
  · subst h0
    have : ∀ j : ℕ, chi k (α ^ j * (1 + α ^ 0)) = 1 := by
      intro j
      have h2 : (1 : GaloisField 2 (2 * k)) + α ^ 0 = 0 := by
        rw [pow_zero]
        exact CharTwo.add_self_eq_zero _
      rw [h2, mul_zero]
      simp [chi]
    simp only [this, Finset.sum_const, Finset.card_range, nsmul_eq_mul, mul_one, ite_true]
    push_cast; ring
  · have hβ : (1 + α ^ a) ≠ 0 := by
      intro h
      have h1 : α ^ a = 1 := by
        have := CharTwo.add_eq_zero.1 h
        exact this.symm
      have := pow_inj k hk α hα (i := a) (j := 0) ha (T_pos k hk) (by rw [h1, pow_zero])
      exact h0 this
    have hs := sum_univ_pow k hk α hα (fun x => chi k (x * (1 + α ^ a)))
    have hs2 : ∑ x : GaloisField 2 (2 * k), chi k (x * (1 + α ^ a)) = 0 := by
      rw [← chi_sum_zero k]
      exact Equiv.sum_comp (Equiv.mulRight₀ _ hβ) (chi k)
    simp only [zero_mul, chi, map_zero, ZMod.val_zero, pow_zero] at hs hs2
    simp only [h0, if_false, mul_zero]
    simp only [chi]
    linarith

theorem corr_fin {n : ℕ} [NeZero n] (s : Fin n → ℤ) (hs : ∀ i, s i * s i = 1) (cF : Fin n)
    (a : Fin n) :
    ∑ j : Fin n, (s (a + j) - 2 * s cF * (if a + j = cF then 1 else 0)) *
        (s j - 2 * s cF * (if j = cF then 1 else 0)) =
      ∑ j : Fin n, s (a + j) * s j - 2 * s cF * (s (cF - a) + s (a + cF)) +
        4 * (if a = 0 then 1 else 0) := by
  have e : ∀ j : Fin n, (s (a + j) - 2 * s cF * (if a + j = cF then 1 else 0)) *
        (s j - 2 * s cF * (if j = cF then 1 else 0)) =
      s (a + j) * s j - 2 * s cF * (if j = cF then s (a + j) else 0) -
        2 * s cF * (if j = cF - a then s j else 0) +
        4 * (s cF * s cF) * (if j = cF then (if a = 0 then 1 else 0) else 0) := by
    intro j
    have h1 : (a + j = cF) ↔ (j = cF - a) := by
      constructor
      · intro h; rw [← h]; abel
      · intro h; rw [h]; abel
    rw [show (if a + j = cF then (1 : ℤ) else 0) = if j = cF - a then 1 else 0 by simp [h1]]
    by_cases hj : j = cF
    · subst hj
      by_cases ha : a = 0
      · subst ha; simp; ring
      · have : (j = j - a) = False := by
          simp only [eq_iff_iff, iff_false]
          intro h
          apply ha
          have := congrArg (fun x => x - j) h
          simpa using this
        simp [this, ha]; ring
    · by_cases hc : j = cF - a
      · have ha : a ≠ 0 := by
          rintro rfl
          simp at hc
          exact hj hc
        simp [hj, hc, ha]
        ring
      · simp [hj, hc]
  simp_rw [e]
  rw [Finset.sum_add_distrib, Finset.sum_sub_distrib, Finset.sum_sub_distrib]
  simp only [← Finset.mul_sum, Finset.sum_ite_eq', Finset.mem_univ, ite_true, ← Finset.sum_mul, ite_true]
  rw [hs cF]
  ring

theorem c_lt_T (k : ℕ) (hk : 1 ≤ k) : c k < T k := by
  have := L10758.T_eq (2 * k) (by omega)
  unfold c T at *
  omega

theorem T_eq_two_c (k : ℕ) (hk : 1 ≤ k) : T k = 2 * c k + 1 := L10758.T_eq (2 * k) (by omega)

/-- The clean sign sequence on `Fin T`. -/
noncomputable def sF (k : ℕ) (α : GaloisField 2 (2 * k)) (i : Fin (T k)) : ℤ := sgn k α i.val

/-- The flipped sign sequence on `Fin T`. -/
noncomputable def eF (k : ℕ) (α : GaloisField 2 (2 * k)) (i : Fin (T k)) : ℤ :=
  L10758.eps (2 * k) α i.val

/-- The index `c` as an element of `Fin T`. -/
def cF (k : ℕ) (hk : 1 ≤ k) : Fin (T k) := ⟨c k, c_lt_T k hk⟩

theorem sF_sq (k : ℕ) (α : GaloisField 2 (2 * k)) (i : Fin (T k)) : sF k α i * sF k α i = 1 := by
  unfold sF sgn
  rw [← pow_add]
  generalize (Algebra.trace (ZMod 2) (GaloisField 2 (2 * k)) (α ^ i.val)).val = m
  rw [← two_mul, pow_mul]; simp

theorem eF_eq (k : ℕ) (hk : 1 ≤ k) (α : GaloisField 2 (2 * k)) (i : Fin (T k)) :
    eF k α i = sF k α i - 2 * sF k α (cF k hk) * (if i = cF k hk then 1 else 0) := by
  unfold eF sF L10758.eps
  have hc : (cF k hk).val = c k := rfl
  have hcs : sgn k α (cF k hk).val = sgn k α (c k) := rfl
  by_cases h : i = cF k hk
  · have h' : i.val = L10758.c (2 * k) := by rw [h]; rfl
    subst h
    rw [if_pos h', if_pos rfl, hcs]
    unfold sgn
    rw [hc, pow_succ]
    ring
  · have h' : ¬ i.val = L10758.c (2 * k) := fun e => h (Fin.ext e)
    rw [if_neg h', if_neg h]
    unfold sgn
    ring

theorem corr_s_fin (k : ℕ) (hk : 1 ≤ k) (α : GaloisField 2 (2 * k))
    (hα : ∀ x : GaloisField 2 (2 * k), x ≠ 0 → ∃ n : ℕ, α ^ n = x) [NeZero (T k)]
    (a : Fin (T k)) :
    ∑ j : Fin (T k), sF k α (a + j) * sF k α j =
      (T k + 1 : ℤ) * (if a = 0 then 1 else 0) - 1 := by
  have h := corr_s k hk α hα a.val a.isLt
  have e : ∀ j : Fin (T k), sF k α (a + j) * sF k α j =
      sgn k α j.val * sgn k α ((j.val + a.val) % T k) := by
    intro j
    unfold sF
    rw [Fin.val_add, add_comm a.val j.val, mul_comm]
  simp_rw [e]
  rw [Fin.sum_univ_eq_sum_range (fun j => sgn k α j * sgn k α ((j + a.val) % T k)), h]
  have : (a.val = 0) ↔ (a = 0) := by
    rw [Fin.ext_iff]; simp
  simp only [this]

theorem corr_eps_fin (k : ℕ) (hk : 1 ≤ k) (α : GaloisField 2 (2 * k))
    (hα : ∀ x : GaloisField 2 (2 * k), x ≠ 0 → ∃ n : ℕ, α ^ n = x) [NeZero (T k)]
    (a : Fin (T k)) :
    ∑ j : Fin (T k), eF k α (a + j) * eF k α j =
      (T k + 5 : ℤ) * (if a = 0 then 1 else 0) - 1 -
        2 * sF k α (cF k hk) * (sF k α (cF k hk - a) + sF k α (a + cF k hk)) := by
  simp_rw [eF_eq k hk α]
  rw [corr_fin (sF k α) (sF_sq k α) (cF k hk) a, corr_s_fin k hk α hα a]
  ring

/-- `X` in the cyclic ring. -/
noncomputable def uu (k : ℕ) : CycRing k := Ideal.Quotient.mk _ X

theorem uu_pow_T (k : ℕ) : uu k ^ T k = 1 := by
  have h : Ideal.Quotient.mk (Ideal.span {(X ^ T k - 1 : ℤ[X])}) (X ^ T k - 1) = 0 :=
    Ideal.Quotient.eq_zero_iff_mem.2 (Ideal.subset_span rfl)
  rw [map_sub, map_pow, map_one, sub_eq_zero] at h
  exact h

theorem uu_pow_mod (k : ℕ) (n : ℕ) : uu k ^ (n % T k) = uu k ^ n := by
  conv_rhs => rw [← Nat.mod_add_div n (T k), pow_add, pow_mul, uu_pow_T, one_pow, mul_one]

/-- `X^a` for `a` in `Fin T`. -/
noncomputable def pu (k : ℕ) (a : Fin (T k)) : CycRing k := uu k ^ (a : ℕ)

theorem pu_add (k : ℕ) [NeZero (T k)] (x y : Fin (T k)) : pu k (x + y) = pu k x * pu k y := by
  unfold pu
  rw [Fin.val_add, uu_pow_mod, pow_add]

theorem pu_zero (k : ℕ) [NeZero (T k)] : pu k 0 = 1 := by simp [pu]

theorem xinv_eq (k : ℕ) (hk : 1 ≤ k) [NeZero (T k)] (x : Fin (T k)) :
    xinv k ^ (x : ℕ) = pu k (-x) := by
  have hx : xinv k * uu k = 1 := by
    unfold xinv uu
    rw [← pow_succ, Nat.sub_add_cancel (T_pos k hk)]
    exact uu_pow_T k
  have h1 : xinv k ^ (x : ℕ) * uu k ^ (x : ℕ) = 1 := by rw [← mul_pow, hx, one_pow]
  have h2 : pu k (-x) * uu k ^ (x : ℕ) = 1 := by
    have := pu_add k (-x) x
    rw [neg_add_cancel, pu_zero] at this
    exact this.symm
  calc xinv k ^ (x : ℕ) = xinv k ^ (x : ℕ) * (uu k ^ (x : ℕ) * pu k (-x)) := by
        rw [mul_comm (uu k ^ (x : ℕ)), h2, mul_one]
    _ = pu k (-x) := by rw [← mul_assoc, h1, one_mul]

theorem mk_poly_sum (k : ℕ) (e : ℕ → ℤ) [NeZero (T k)] :
    Ideal.Quotient.mk (Ideal.span {(X ^ T k - 1 : ℤ[X])})
        (∑ j ∈ Finset.range (T k), C (e j) * X ^ j) =
      ∑ i : Fin (T k), ((e i.val : ℤ) : CycRing k) * pu k i := by
  rw [map_sum, ← Fin.sum_univ_eq_sum_range (fun j => Ideal.Quotient.mk (Ideal.span {(X ^ T k - 1 : ℤ[X])})
    (C (e j) * X ^ j))]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [map_mul, map_pow]
  simp [pu, uu, C_eq_intCast]

theorem star_poly_sum (k : ℕ) (hk : 1 ≤ k) (e : ℕ → ℤ) [NeZero (T k)] :
    starC k (∑ j ∈ Finset.range (T k), C (e j) * X ^ j) =
      ∑ i : Fin (T k), ((e i.val : ℤ) : CycRing k) * pu k (-i) := by
  unfold starC
  rw [map_sum, ← Fin.sum_univ_eq_sum_range (fun j => aeval (xinv k) (C (e j) * X ^ j : ℤ[X]))]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [← xinv_eq k hk]
  simp

theorem GGstar_sum (k : ℕ) (hk : 1 ≤ k) (α : GaloisField 2 (2 * k)) [NeZero (T k)] :
    Ideal.Quotient.mk _ (L10758.G (2 * k) α) * starC k (L10758.G (2 * k) α) =
      ∑ a : Fin (T k), ((∑ j : Fin (T k), eF k α (a + j) * eF k α j : ℤ) : CycRing k) * pu k a := by
  have hGe : L10758.G (2 * k) α = ∑ j ∈ Finset.range (T k),
      C (L10758.eps (2 * k) α j) * X ^ j := rfl
  rw [hGe, mk_poly_sum k _, star_poly_sum k hk _, Finset.sum_mul_sum]
  have e1 : ∀ i j : Fin (T k), ((L10758.eps (2 * k) α i.val : ℤ) : CycRing k) * pu k i *
      (((L10758.eps (2 * k) α j.val : ℤ) : CycRing k) * pu k (-j)) =
      ((eF k α i * eF k α j : ℤ) : CycRing k) * pu k (i + -j) := by
    intro i j
    rw [pu_add]; unfold eF; push_cast; ring
  simp_rw [e1]
  have e2 : ∀ j : Fin (T k), ∑ i : Fin (T k), ((eF k α i * eF k α j : ℤ) : CycRing k) * pu k (i + -j) =
      ∑ a : Fin (T k), ((eF k α (a + j) * eF k α j : ℤ) : CycRing k) * pu k a := by
    intro j
    rw [← Equiv.sum_comp (Equiv.addRight j)]
    refine Finset.sum_congr rfl fun a _ => ?_
    show _ * pu k ((a + j) + -j) = _ * pu k a
    rw [add_neg_cancel_right]
    rfl
  rw [Finset.sum_comm]
  simp_rw [e2]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun a _ => ?_
  rw [Int.cast_sum, Finset.sum_mul]

theorem Phi_sum (k : ℕ) [NeZero (T k)] : Phi k = ∑ a : Fin (T k), pu k a := by
  unfold Phi
  rw [map_sum, ← Fin.sum_univ_eq_sum_range (fun i => Ideal.Quotient.mk
    (Ideal.span {(X ^ T k - 1 : ℤ[X])}) ((X : ℤ[X]) ^ i))]
  refine Finset.sum_congr rfl fun i _ => ?_
  simp [pu, uu]

theorem xc_G0 (k : ℕ) (hk : 1 ≤ k) (α : GaloisField 2 (2 * k)) [NeZero (T k)] :
    xinv k ^ c k * Ideal.Quotient.mk _ (G0 k α) =
      ∑ a : Fin (T k), ((sF k α (a + cF k hk) : ℤ) : CycRing k) * pu k a := by
  have h1 : xinv k ^ c k = pu k (-cF k hk) := xinv_eq k hk (cF k hk)
  have h2 : Ideal.Quotient.mk _ (G0 k α) =
      ∑ i : Fin (T k), ((sF k α i : ℤ) : CycRing k) * pu k i := mk_poly_sum k (sgn k α)
  rw [h1, h2, Finset.mul_sum, ← Equiv.sum_comp (Equiv.addRight (cF k hk))]
  refine Finset.sum_congr rfl fun a _ => ?_
  show _ = _ * pu k a
  rw [mul_left_comm, ← pu_add]
  congr 2
  show -cF k hk + (a + cF k hk) = a
  abel

theorem xc_G0star (k : ℕ) (hk : 1 ≤ k) (α : GaloisField 2 (2 * k)) [NeZero (T k)] :
    uu k ^ c k * starC k (G0 k α) =
      ∑ a : Fin (T k), ((sF k α (cF k hk - a) : ℤ) : CycRing k) * pu k a := by
  have h1 : uu k ^ c k = pu k (cF k hk) := rfl
  have h2 : starC k (G0 k α) =
      ∑ i : Fin (T k), ((sF k α i : ℤ) : CycRing k) * pu k (-i) := star_poly_sum k hk (sgn k α)
  rw [h1, h2, Finset.mul_sum, ← Equiv.sum_comp (Equiv.subLeft (cF k hk))]
  refine Finset.sum_congr rfl fun a _ => ?_
  show _ = _ * pu k a
  rw [mul_left_comm, ← pu_add]
  congr 2
  show cF k hk + -(cF k hk - a) = a
  abel

theorem rhs_sum (k : ℕ) (hk : 1 ≤ k) (α : GaloisField 2 (2 * k)) [NeZero (T k)] :
    ((T k + 1 : ℕ) : CycRing k) + Kcor k α = ∑ a : Fin (T k),
      (((T k + 5 : ℤ) * (if a = 0 then 1 else 0) - 1 -
        2 * sF k α (cF k hk) * (sF k α (cF k hk - a) + sF k α (a + cF k hk)) : ℤ) : CycRing k) *
        pu k a := by
  unfold Kcor
  rw [Phi_sum, xc_G0 k hk, show (Ideal.Quotient.mk _ X : CycRing k) = uu k from rfl,
    xc_G0star k hk]
  have hsc : sgn k α (c k) = sF k α (cF k hk) := rfl
  rw [hsc]
  have hterm : ∀ a : Fin (T k),
      (((T k + 5 : ℤ) * (if a = 0 then 1 else 0) - 1 -
        2 * sF k α (cF k hk) * (sF k α (cF k hk - a) + sF k α (a + cF k hk)) : ℤ) : CycRing k) *
        pu k a =
      ((T k + 5 : ℤ) : CycRing k) * (if a = 0 then pu k a else 0) - pu k a -
        2 * ((sF k α (cF k hk) : ℤ) : CycRing k) *
          (((sF k α (a + cF k hk) : ℤ) : CycRing k) * pu k a +
            ((sF k α (cF k hk - a) : ℤ) : CycRing k) * pu k a) := by
    intro a
    by_cases h : a = 0 <;> simp [h] <;> ring
  simp_rw [hterm]
  rw [Finset.sum_sub_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.mul_sum,
    Finset.sum_add_distrib, Finset.sum_ite_eq']
  simp only [Finset.mem_univ, ite_true, pu_zero]
  push_cast
  ring

theorem corrIdentity_proof (k : ℕ) (hk : 3 ≤ k) (α : GaloisField 2 (2 * k))
    (hα : ∀ x : GaloisField 2 (2 * k), x ≠ 0 → ∃ n : ℕ, α ^ n = x) : corrIdentity k α := by
  have : NeZero (T k) := ⟨(T_pos k (by omega)).ne'⟩
  unfold corrIdentity
  rw [GGstar_sum k (by omega) α, rhs_sum k (by omega) α]
  refine Finset.sum_congr rfl fun a _ => ?_
  rw [corr_eps_fin k (by omega) α hα a]

end Collatz.L11745
