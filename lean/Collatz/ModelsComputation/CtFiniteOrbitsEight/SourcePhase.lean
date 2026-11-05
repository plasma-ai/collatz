import Collatz.ModelsComputation.CtFiniteOrbitsEight.SourceBits

/-!
# Source parameters: freshness and phase counts

Part of the eight-generator fragment, in `namespace Collatz.CtFiniteOrbits`,
no claim surface. Arithmetic consequences of `Good P σ` shared by the page's
Sections 3, 4 and 6
(`wiki/research/models_computation/ct_finite_orbits/eight_generators`): the
phase primes divide none of `D₀`, the original fractions and the root
coefficients; every root coefficient lies below `q`; `H + 1 < d`; the phase
count of `d` and of every genuine numerator is `n`, and no number below `2 d`
has phase count above `n` (`src_phase_le`); a number of phase count `n` below
`2 d` is `p ^ a q ^ (n - a) w` with `w` prime to `p q`, `w ≤ 2 d / q ^ n` and
`a ≠ n - 1` (`src_decomp`, `src_cof_le`, `src_vp_ne`).
-/

namespace Collatz.CtFiniteOrbits

variable {P : FracProg} {σ : SrcParams}

/-! ### Freshness -/

/-- The phase primes do not divide `D₀`. -/
lemma src_fresh_D0 (hG : Good P σ) : ¬ σ.p ∣ D0 P ∧ ¬ σ.q ∣ D0 P :=
  hG.2.2.2.2.2.2.1 _ List.mem_cons_self

/-- The phase primes divide no root coefficient. -/
lemma src_fresh_u (hG : Good P σ) {u : ℕ} (hu : u ∈ σ.us) : ¬ σ.p ∣ u ∧ ¬ σ.q ∣ u :=
  hG.2.2.2.2.2.2.1 _ (by simp [hu])

/-- The phase primes divide no numerator of the original program. -/
lemma src_fresh_num (hG : Good P σ) {f : ℕ × ℕ} (hf : f ∈ P) : ¬ σ.p ∣ f.1 ∧ ¬ σ.q ∣ f.1 :=
  hG.2.2.2.2.2.2.1 _ (by
    simp only [List.mem_cons, List.mem_append, List.mem_map]
    exact Or.inr (Or.inl (Or.inl ⟨f, hf, rfl⟩)))

/-- The phase primes divide no denominator of the original program. -/
lemma src_fresh_den (hG : Good P σ) {f : ℕ × ℕ} (hf : f ∈ P) : ¬ σ.p ∣ f.2 ∧ ¬ σ.q ∣ f.2 :=
  hG.2.2.2.2.2.2.1 _ (by
    simp only [List.mem_cons, List.mem_append, List.mem_map]
    exact Or.inr (Or.inl (Or.inr ⟨f, hf, rfl⟩)))

/-- The phase primes are distinct. -/
lemma src_p_ne_q (hG : Good P σ) : σ.p ≠ σ.q := hG.2.2.2.1.ne'

/-- A prime coprime to `x` is coprime to every power of `x`. -/
lemma src_not_dvd_pow {p x : ℕ} (hp : p.Prime) (hx : ¬ p ∣ x) (k : ℕ) : ¬ p ∣ x ^ k :=
  fun h => hx (hp.dvd_of_dvd_pow h)

/-! ### Sizes -/

/-- `H + 1 < d`. -/
lemma src_high_lt_d (hG : Good P σ) : srcHigh P σ + 1 < srcD P σ := by
  have hD := src_D0_pos hG
  have h := hG.2.2.2.2.2.2.2.2.2.2.1
  calc srcHigh P σ + 1 ≤ (srcHigh P σ + 1) * D0 P := Nat.le_mul_of_pos_right _ hD
    _ < srcD P σ := h

/-- Every genuine numerator is below `2 d`. -/
lemma src_num_lt (hG : Good P σ) {m : ℕ} (hm : m ∈ srcNums P σ) : m < 2 * srcD P σ := by
  have h1 := src_lt_num hG m hm
  have h2 := (src_offs_bounds hG (m - srcD P σ) (List.mem_map_of_mem hm)).2
  have h3 := src_high_lt_d hG
  omega

/-- Every root coefficient lies below `q`. -/
lemma src_u_lt_q (hG : Good P σ) {u : ℕ} (hu : u ∈ σ.us) : u < σ.q := by
  have h := src_num_lt hG (m := u * σ.q ^ σ.n) (by
    unfold srcNums
    exact List.mem_cons_of_mem _ (List.mem_map_of_mem hu))
  have hph := hG.2.2.2.2.2.2.2.2.2.2.2.1
  have hq := hG.2.2.1.pos
  rw [pow_succ] at hph
  have : u * σ.q ^ σ.n < σ.q * σ.q ^ σ.n := by rw [mul_comm σ.q]; omega
  exact Nat.lt_of_mul_lt_mul_right this

/-! ### Phase counts -/

/-- The phase count is additive. -/
lemma src_phase_mul {p q : ℕ} (hp : p.Prime) (hq : q.Prime) {a b : ℕ} (ha : a ≠ 0)
    (hb : b ≠ 0) : phase p q (a * b) = phase p q a + phase p q b := by
  have := Fact.mk hp
  have := Fact.mk hq
  simp only [phase, padicValNat.mul ha hb]
  ring

/-- A number prime to `p q` has phase count zero. -/
lemma src_phase_eq_zero {p q x : ℕ} (hp : ¬ p ∣ x) (hq : ¬ q ∣ x) : phase p q x = 0 := by
  simp [phase, padicValNat.eq_zero_of_not_dvd hp, padicValNat.eq_zero_of_not_dvd hq]

/-- The phase count of `p ^ a q ^ b` is `a + b`. -/
lemma src_phase_pow {p q : ℕ} (hp : p.Prime) (hq : q.Prime) (hpq : p ≠ q) (a b : ℕ) :
    phase p q (p ^ a * q ^ b) = a + b := by
  have := Fact.mk hp
  have := Fact.mk hq
  rw [src_phase_mul hp hq (pow_ne_zero _ hp.ne_zero) (pow_ne_zero _ hq.ne_zero)]
  have h1 : ¬ p ∣ q ^ b :=
    src_not_dvd_pow hp (fun h => hpq ((Nat.prime_dvd_prime_iff_eq hp hq).1 h)) b
  have h2 : ¬ q ∣ p ^ a :=
    src_not_dvd_pow hq (fun h => hpq ((Nat.prime_dvd_prime_iff_eq hq hp).1 h).symm) a
  simp [phase, padicValNat.eq_zero_of_not_dvd h1,
    padicValNat.eq_zero_of_not_dvd h2]

/-- The phase count of `d` is `n`. -/
lemma src_phase_d (hG : Good P σ) : phase σ.p σ.q (srcD P σ) = σ.n := by
  have hD := src_fresh_D0 hG
  have hpq := src_p_ne_q hG
  have hD0 := src_D0_pos hG
  obtain ⟨hn, hp, hq, -⟩ := hG
  have h := src_phase_pow hp hq hpq (σ.n - 1) 1
  rw [pow_one] at h
  rw [srcD, mul_assoc, src_phase_mul hp hq hD0.ne'
    (Nat.mul_ne_zero (pow_ne_zero _ hp.ne_zero) hq.ne_zero), src_phase_eq_zero hD.1 hD.2, h]
  omega

/-- The phase count of the copy numerator `D₀ p ^ n` is `n`. -/
lemma src_phase_copy (hG : Good P σ) : phase σ.p σ.q (D0 P * σ.p ^ σ.n) = σ.n := by
  have hD := src_fresh_D0 hG
  have hD0 := src_D0_pos hG
  have hpq := src_p_ne_q hG
  obtain ⟨-, hp, hq, -⟩ := hG
  rw [src_phase_mul hp hq hD0.ne' (pow_ne_zero _ hp.ne_zero),
    src_phase_eq_zero hD.1 hD.2, show σ.p ^ σ.n = σ.p ^ σ.n * σ.q ^ 0 by simp,
    src_phase_pow hp hq hpq]
  simp

/-- The phase count of a root numerator `u q ^ n` is `n`. -/
lemma src_phase_root (hG : Good P σ) {u : ℕ} (hu : u ∈ σ.us) :
    phase σ.p σ.q (u * σ.q ^ σ.n) = σ.n := by
  have hf := src_fresh_u hG hu
  have hpq := src_p_ne_q hG
  obtain ⟨-, hp, hq, -⟩ := hG
  have hu0 : u ≠ 0 := fun h => hf.1 (h ▸ dvd_zero _)
  rw [src_phase_mul hp hq hu0 (pow_ne_zero _ hq.ne_zero),
    src_phase_eq_zero hf.1 hf.2, show σ.q ^ σ.n = σ.p ^ 0 * σ.q ^ σ.n by simp,
    src_phase_pow hp hq hpq]
  simp

/-- The phase count of every genuine numerator is `n`. -/
lemma src_phase_num (hG : Good P σ) {m : ℕ} (hm : m ∈ srcNums P σ) :
    phase σ.p σ.q m = σ.n := by
  rcases List.mem_cons.1 hm with rfl | hm
  · exact src_phase_copy hG
  · obtain ⟨u, hu, rfl⟩ := List.mem_map.1 hm
    exact src_phase_root hG hu

/-- A positive number decomposes as `p ^ a q ^ b w` with `w` prime to `p q`. -/
lemma src_decomp {p q m : ℕ} (hp : p.Prime) (hq : q.Prime) (hpq : p ≠ q) (hm : m ≠ 0) :
    m = p ^ padicValNat p m * q ^ padicValNat q m *
        (m / (p ^ padicValNat p m * q ^ padicValNat q m)) ∧
      ¬ p ∣ m / (p ^ padicValNat p m * q ^ padicValNat q m) ∧
      ¬ q ∣ m / (p ^ padicValNat p m * q ^ padicValNat q m) := by
  have := Fact.mk hp
  have := Fact.mk hq
  have hcop : Nat.Coprime (p ^ padicValNat p m) (q ^ padicValNat q m) :=
    Nat.Coprime.pow _ _ ((Nat.coprime_primes hp hq).2 hpq)
  have hdvd := hcop.mul_dvd_of_dvd_of_dvd pow_padicValNat_dvd pow_padicValNat_dvd
  have he := (Nat.mul_div_cancel' hdvd).symm
  refine ⟨he, fun h => ?_, fun h => ?_⟩
  · apply pow_succ_padicValNat_not_dvd (p := p) hm
    obtain ⟨c, hc⟩ := h
    refine ⟨q ^ padicValNat q m * c, ?_⟩
    conv_lhs => rw [he, hc]
    ring
  · apply pow_succ_padicValNat_not_dvd (p := q) hm
    obtain ⟨c, hc⟩ := h
    refine ⟨p ^ padicValNat p m * c, ?_⟩
    conv_lhs => rw [he, hc]
    ring

/-- No positive number below `q ^ (k + 1)` has phase count above `k` (for `q ≤ p`). -/
lemma src_phase_le_of_lt {p q m k : ℕ} (hp : p.Prime) (hq : q.Prime) (hqp : q < p)
    (hm0 : 0 < m) (hm : m < q ^ (k + 1)) : phase p q m ≤ k := by
  by_contra hk
  rw [not_le] at hk
  obtain ⟨he, -⟩ := src_decomp hp hq hqp.ne' hm0.ne'
  have hw : 0 < m / (p ^ padicValNat p m * q ^ padicValNat q m) := by
    rcases Nat.eq_zero_or_pos (m / (p ^ padicValNat p m * q ^ padicValNat q m)) with h | h
    · rw [h, mul_zero] at he; omega
    · exact h
  have h1 : q ^ (k + 1) ≤ q ^ (padicValNat p m + padicValNat q m) :=
    Nat.pow_le_pow_right hq.pos hk
  have h2 : q ^ padicValNat p m ≤ p ^ padicValNat p m := Nat.pow_le_pow_left hqp.le _
  have h3 : q ^ (padicValNat p m + padicValNat q m) ≤ m := by
    rw [pow_add]
    calc q ^ padicValNat p m * q ^ padicValNat q m
        ≤ p ^ padicValNat p m * q ^ padicValNat q m := Nat.mul_le_mul_right _ h2
      _ ≤ p ^ padicValNat p m * q ^ padicValNat q m *
          (m / (p ^ padicValNat p m * q ^ padicValNat q m)) := Nat.le_mul_of_pos_right _ hw
      _ = m := he.symm
  omega

/-- No positive number below `2 d` has phase count above `n`. -/
lemma src_phase_le (hG : Good P σ) {m : ℕ} (hm0 : 0 < m) (hm : m < 2 * srcD P σ) :
    phase σ.p σ.q m ≤ σ.n := by
  obtain ⟨-, hp, hq, hqp, -, -, -, -, -, -, -, hph, -⟩ := hG
  exact src_phase_le_of_lt hp hq hqp hm0 (hm.trans hph)

/-- The cofactor of a number of phase count `n` below `2 d` is at most `2 d / q ^ n`. -/
lemma src_cof_le (hG : Good P σ) {m : ℕ} (hm0 : 0 < m) (hm : m < 2 * srcD P σ)
    (hph : phase σ.p σ.q m = σ.n) :
    m / (σ.p ^ padicValNat σ.p m * σ.q ^ padicValNat σ.q m) ≤
      2 * srcD P σ / σ.q ^ σ.n := by
  obtain ⟨-, hp, hq, hqp, -⟩ := hG
  obtain ⟨he, -⟩ := src_decomp hp hq hqp.ne' hm0.ne'
  rw [Nat.le_div_iff_mul_le (pow_pos hq.pos _)]
  have h2 : σ.q ^ padicValNat σ.p m ≤ σ.p ^ padicValNat σ.p m := Nat.pow_le_pow_left hqp.le _
  have h3 : σ.q ^ σ.n ≤ σ.p ^ padicValNat σ.p m * σ.q ^ padicValNat σ.q m := by
    rw [← hph, phase, pow_add]
    exact Nat.mul_le_mul_right _ h2
  calc m / (σ.p ^ padicValNat σ.p m * σ.q ^ padicValNat σ.q m) * σ.q ^ σ.n
      ≤ m / (σ.p ^ padicValNat σ.p m * σ.q ^ padicValNat σ.q m) *
        (σ.p ^ padicValNat σ.p m * σ.q ^ padicValNat σ.q m) := Nat.mul_le_mul_left _ h3
    _ = m := by rw [mul_comm]; exact he.symm
    _ ≤ 2 * srcD P σ := hm.le

/-- A number of phase count `n` in `(d, d + H + 1]` has `p`-valuation other than
`n - 1`: its cofactor would exceed `D₀`, putting it at least `p ^ (n - 1) q > H + 1`
above `d`. -/
lemma src_vp_ne (hG : Good P σ) {r : ℕ} (hr1 : 1 ≤ r) (hr : r ≤ srcHigh P σ + 1)
    (hph : phase σ.p σ.q (srcD P σ + r) = σ.n) :
    padicValNat σ.p (srcD P σ + r) ≠ σ.n - 1 := by
  intro ha
  have hn := hG.1
  have hHD := hG.2.2.2.2.2.2.2.2.2.2.1
  obtain ⟨-, hp, hq, hqp, -⟩ := hG
  obtain ⟨he, -⟩ := src_decomp hp hq hqp.ne' (m := srcD P σ + r) (by omega)
  have hb : padicValNat σ.q (srcD P σ + r) = 1 := by unfold phase at hph; omega
  rw [ha, hb, pow_one] at he
  set K := σ.p ^ (σ.n - 1) * σ.q
  set w := (srcD P σ + r) / K
  have hd : srcD P σ = D0 P * K := by simp only [srcD, K]; ring
  have hlt : K * D0 P < K * w := by rw [← he, mul_comm, ← hd]; omega
  have hw : D0 P + 1 ≤ w := Nat.lt_of_mul_lt_mul_left hlt
  have h1 : K * (D0 P + 1) ≤ K * w := Nat.mul_le_mul_left _ hw
  have h2 : srcHigh P σ + 1 < K := by
    rw [hd, mul_comm (D0 P)] at hHD
    exact Nat.lt_of_mul_lt_mul_right hHD
  have h3 : srcD P σ + K ≤ srcD P σ + r := by
    calc srcD P σ + K = K * (D0 P + 1) := by rw [hd]; ring
      _ ≤ K * w := h1
      _ = _ := he.symm
  omega

end Collatz.CtFiniteOrbits
