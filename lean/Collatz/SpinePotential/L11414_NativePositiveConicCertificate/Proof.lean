/-
Collatz/SpinePotential/L11414_NativePositiveConicCertificate/Proof.lean --
proof of claim L11414.

Wiki claim: wiki/theory/spine_potential/paid_excursion/L11414_native_positive_conic_certificate
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Coefficients of `c_raw`: `coeff_cRawPoly` reads off
  `C [k = 0] + q b_(k-1) - p b_k` (with `b` padded by zeros, `bb`), and
  `sum_craw` turns any pairing of `c_raw` with a sequence `w` into
  `C w_0 + q ∑ b_j w_(j+1) - p ∑ b_j w_j`.
* Pairings: with the conic equations `p a_i - q a_(i+1) = C e_i`
  (`conic_a`) the pairing with the digits vanishes (`rowR_craw`), with
  the states it is `C Z_0 + d a_0` (`stateS_craw`), with powers of
  `p/q` it is `C` (`phi_craw`). Since `g` divides every coefficient,
  these transfer to `c = c_raw / g` (`sum_scale`); positivity of
  `C Z_0 + d a_0` makes `g` and `S_0(c)` positive.
* Divisibility and the slab bound come from L11408's slab part, applied
  to the digits truncated at `N` (`delta_scale` converts `delta(c)` to
  `delta(c_raw) / g`).
* Terminal mass: iterating the conic equations and the state recurrence
  gives `a_0` and `beta^n Z_n` (`a_iter`, `Z_iter`), whence the
  identity for `S_0(c)` and `xi_h ≤ Z_0 + 1`; both upper bounds on
  `S_0(c)` and `q^h ≤ S_0(c)` give the final inequality.
* Primitive cancellation: a prime dividing `g` but not `q` divides every
  `b_j` and `C` by backward comparison of coefficients
  (`backward_dvd`); one dividing `g` and `C` divides `q`, and forward
  comparison (`forward_dvd`) again gives a contradiction, so
  `gcd(C, g) = 1`; `g ∣ C q^K` from the integer identity
  `∑ c_raw_k p^k q^(K-k) = C q^K` then gives `g ∣ q^K`.
-/
import Collatz.SpinePotential.L11408_FiniteBinarySlabAndCarry.Proof
import Collatz.SpinePotential.L11414_NativePositiveConicCertificate.Statement

namespace Collatz.L11414

/-! ### Coefficients of `c_raw` -/

/-- `b` padded by zeros to `ℕ`. -/
def bb {K : ℕ} (b : Fin K → ℕ) (j : ℕ) : ℤ :=
  if h : j < K then (b ⟨j, h⟩ : ℤ) else 0

theorem bb_fin {K : ℕ} (b : Fin K → ℕ) (j : Fin K) : bb b (j : ℕ) = (b j : ℤ) := by
  simp [bb, j.2]

theorem bb_ge {K : ℕ} (b : Fin K → ℕ) {j : ℕ} (hj : K ≤ j) : bb b j = 0 := by
  simp [bb, not_lt.mpr hj]

theorem sum_bb {K : ℕ} {R : Type} [CommRing R] (b : Fin K → ℕ) (f : ℕ → R) :
    ∑ j : Fin K, (b j : R) * f j = ∑ k ∈ Finset.range K, ((bb b k : ℤ) : R) * f k := by
  rw [← Fin.sum_univ_eq_sum_range (fun k => ((bb b k : ℤ) : R) * f k) K]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [bb_fin]; simp

theorem coeff_sumb {K : ℕ} (b : Fin K → ℕ) (k : ℕ) :
    (∑ j : Fin K, Polynomial.C (b j : ℤ) * Polynomial.X ^ (j : ℕ)).coeff k = bb b k := by
  rw [Polynomial.finsetSum_coeff]
  simp only [Polynomial.coeff_C_mul_X_pow]
  by_cases hk : k < K
  · rw [Finset.sum_eq_single ⟨k, hk⟩]
    · simp [bb, hk]
    · intro j _ hj
      have : k ≠ (j : ℕ) := fun h => hj (Fin.ext h.symm)
      simp [this]
    · simp
  · rw [bb_ge b (not_lt.mp hk)]
    refine Finset.sum_eq_zero fun j _ => ?_
    have : k ≠ (j : ℕ) := by have := j.2; omega
    simp [this]

theorem coeff_cRawPoly (p q : ℕ) (C : ℤ) {K : ℕ} (b : Fin K → ℕ) (k : ℕ) :
    (cRawPoly p q C b).coeff k =
      (if k = 0 then C else 0) + q * (if k = 0 then 0 else bb b (k - 1)) - p * bb b k := by
  unfold cRawPoly
  have h1 : (Polynomial.C C + (Polynomial.C (q : ℤ) * Polynomial.X - Polynomial.C (p : ℤ)) *
      ∑ j : Fin K, Polynomial.C (b j : ℤ) * Polynomial.X ^ (j : ℕ)) =
      Polynomial.C C + (Polynomial.C (q : ℤ) *
        (Polynomial.X * ∑ j : Fin K, Polynomial.C (b j : ℤ) * Polynomial.X ^ (j : ℕ)) -
        Polynomial.C (p : ℤ) * ∑ j : Fin K, Polynomial.C (b j : ℤ) * Polynomial.X ^ (j : ℕ)) := by
    ring
  rw [h1, Polynomial.coeff_add, Polynomial.coeff_sub, Polynomial.coeff_C_mul,
    Polynomial.coeff_C_mul, Polynomial.coeff_C]
  cases k with
  | zero =>
    rw [Polynomial.coeff_X_mul_zero, coeff_sumb]
    simp [sub_eq_add_neg]
  | succ k =>
    rw [Polynomial.coeff_X_mul, coeff_sumb, coeff_sumb]
    simp

theorem sum_craw {R : Type} [CommRing R] (p q : ℕ) (C : ℤ) {K : ℕ} (b : Fin K → ℕ)
    (w : ℕ → R) :
    ∑ k : Fin (K + 1), ((cRaw p q C b k : ℤ) : R) * w k =
      (C : R) * w 0 + q * ∑ j : Fin K, (b j : R) * w (j + 1) -
        p * ∑ j : Fin K, (b j : R) * w j := by
  have h0 : ∑ k : Fin (K + 1), ((cRaw p q C b k : ℤ) : R) * w k =
      ∑ k ∈ Finset.range (K + 1), (((cRawPoly p q C b).coeff k : ℤ) : R) * w k :=
    Fin.sum_univ_eq_sum_range (fun k => (((cRawPoly p q C b).coeff k : ℤ) : R) * w k) (K + 1)
  have e1 : ∀ k : ℕ, (((cRawPoly p q C b).coeff (k + 1) : ℤ) : R) * w (k + 1) =
      q * (((bb b k : ℤ) : R) * w (k + 1)) - p * (((bb b (k + 1) : ℤ) : R) * w (k + 1)) := by
    intro k
    rw [coeff_cRawPoly]
    simp only [Nat.add_one_ne_zero, ite_false, Nat.add_sub_cancel]
    push_cast
    ring
  have e0 : (((cRawPoly p q C b).coeff 0 : ℤ) : R) * w 0 =
      C * w 0 - p * (((bb b 0 : ℤ) : R) * w 0) := by
    rw [coeff_cRawPoly]
    simp only [ite_true]
    push_cast
    ring
  have hT : ∑ k ∈ Finset.range K, ((bb b (k + 1) : ℤ) : R) * w (k + 1) =
      ∑ k ∈ Finset.range K, ((bb b k : ℤ) : R) * w k - ((bb b 0 : ℤ) : R) * w 0 := by
    have a1 := Finset.sum_range_succ' (fun k => ((bb b k : ℤ) : R) * w k) K
    have a2 := Finset.sum_range_succ (fun k => ((bb b k : ℤ) : R) * w k) K
    rw [bb_ge b le_rfl] at a2
    simp only [Int.cast_zero, zero_mul, add_zero] at a2
    linear_combination a2 - a1
  rw [h0, Finset.sum_range_succ', Finset.sum_congr rfl fun k _ => e1 k, e0,
    Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.mul_sum, sum_bb b (fun k => w (k + 1)),
    sum_bb b w]
  linear_combination (-(p : R)) * hT

/-! ### Pairings of `c_raw` -/

theorem conic_a {p q : ℕ} {C : ℤ} {h K : ℕ} {e : ℕ → ℕ} {b : Fin K → ℕ}
    (hconic : ∀ i, i < h →
      ∑ j : Fin K, ((p : ℤ) * e (i + j) - q * e (i + j + 1)) * b j = C * e i)
    {i : ℕ} (hi : i < h) : (p : ℤ) * aSeq b e i - q * aSeq b e (i + 1) = C * e i := by
  rw [← hconic i hi]
  unfold aSeq
  rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun j _ => ?_
  have : i + 1 + (j : ℕ) = i + j + 1 := by omega
  rw [this]
  ring

theorem rowR_craw (p q : ℕ) (C : ℤ) {K : ℕ} (b : Fin K → ℕ) (e : ℕ → ℕ) (i : ℕ) :
    L11408.rowR (cRaw p q C b) e i =
      C * e i + q * aSeq b e (i + 1) - p * aSeq b e i := by
  have := sum_craw (R := ℤ) p q C b (fun k => (e (i + k) : ℤ))
  simp only [Int.cast_id, add_zero] at this
  unfold L11408.rowR aSeq
  rw [this]
  have hs : ∑ j : Fin K, (b j : ℤ) * (e (i + ((j : ℕ) + 1)) : ℤ) =
      ∑ j : Fin K, (b j : ℤ) * (e (i + 1 + j) : ℤ) :=
    Finset.sum_congr rfl fun j _ => by rw [show i + ((j : ℕ) + 1) = i + 1 + j by omega]
  rw [hs]

theorem stateS_craw (p q : ℕ) (C : ℤ) {K : ℕ} (b : Fin K → ℕ) (e : ℕ → ℕ) (Z : ℕ → ℤ)
    (hZ : ∀ i, i < K → (q : ℤ) * Z (i + 1) = p * Z i + ((p : ℤ) - q) * e i) :
    L11408.stateS (cRaw p q C b) Z 0 = C * Z 0 + ((p : ℤ) - q) * aSeq b e 0 := by
  have := sum_craw (R := ℤ) p q C b (fun k => Z (0 + k))
  simp only [Int.cast_id, zero_add] at this
  unfold L11408.stateS aSeq
  simp only [zero_add]
  rw [this]
  have key : (q : ℤ) * ∑ j : Fin K, (b j : ℤ) * Z ((j : ℕ) + 1) -
      p * ∑ j : Fin K, (b j : ℤ) * Z j = ((p : ℤ) - q) * ∑ j : Fin K, (b j : ℤ) * (e j : ℤ) := by
    rw [Finset.mul_sum, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun j _ => ?_
    have := hZ j j.2
    linear_combination (b j : ℤ) * this
  linear_combination key

theorem phi_craw {p q : ℕ} (hq : 2 ≤ q) (C : ℤ) {K : ℕ} (b : Fin K → ℕ) :
    L11408.phi p q (cRaw p q C b) = C := by
  have := sum_craw (R := ℝ) p q C b (fun k => ((p : ℝ) / q) ^ k)
  unfold L11408.phi
  rw [this]
  have hq0 : (q : ℝ) ≠ 0 := by
    have : (2 : ℝ) ≤ q := by exact_mod_cast hq
    linarith
  have hρ : (q : ℝ) * ((p : ℝ) / q) = p := by field_simp
  have key : (q : ℝ) * ∑ j : Fin K, (b j : ℝ) * ((p : ℝ) / q) ^ ((j : ℕ) + 1) -
      p * ∑ j : Fin K, (b j : ℝ) * ((p : ℝ) / q) ^ (j : ℕ) = 0 := by
    rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
    refine Finset.sum_eq_zero fun j _ => ?_
    linear_combination ((b j : ℝ) * ((p : ℝ) / q) ^ (j : ℕ)) * hρ
  rw [pow_zero]
  linear_combination key

theorem sum_scale {R : Type} [CommRing R] {n : ℕ} (cr c : Fin n → ℤ) (g : ℤ)
    (hc : ∀ k, cr k = g * c k) (w : Fin n → R) :
    ∑ k, ((cr k : ℤ) : R) * w k = g * ∑ k, ((c k : ℤ) : R) * w k := by
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [hc k]
  push_cast
  ring

theorem delta_scale {n : ℕ} (cr c : Fin n → ℤ) (g : ℤ) (hg : 0 < g)
    (hc : ∀ k, cr k = g * c k) : L11408.delta cr = g * L11408.delta c := by
  unfold L11408.delta
  have f1 : Finset.univ.filter (fun j => 0 < cr j) = Finset.univ.filter (fun j => 0 < c j) :=
    Finset.filter_congr fun j _ => by
      rw [hc j]
      constructor <;> intro h <;> nlinarith
  have f2 : Finset.univ.filter (fun j => cr j < 0) = Finset.univ.filter (fun j => c j < 0) :=
    Finset.filter_congr fun j _ => by
      rw [hc j]
      constructor <;> intro h <;> nlinarith
  have s1 : ∑ j ∈ Finset.univ.filter (fun j => 0 < c j), cr j =
      g * ∑ j ∈ Finset.univ.filter (fun j => 0 < c j), c j := by
    rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun j _ => hc j
  have s2 : ∑ j ∈ Finset.univ.filter (fun j => c j < 0), cr j =
      g * ∑ j ∈ Finset.univ.filter (fun j => c j < 0), c j := by
    rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun j _ => hc j
  rw [f1, f2, s1, s2, show -(g * ∑ j ∈ Finset.univ.filter (fun j => c j < 0), c j) =
    g * -∑ j ∈ Finset.univ.filter (fun j => c j < 0), c j by ring,
    ← mul_max_of_nonneg _ _ hg.le]

/-! ### Iterating the conic equations and the state recurrence -/

theorem a_iter {p q : ℕ} (hp : 0 < p) {A E : ℕ → ℝ} {C : ℝ} {h : ℕ}
    (hrel : ∀ i, i < h → (p : ℝ) * A i - q * A (i + 1) = C * E i) :
    ∀ n, n ≤ h → A 0 = ∑ i ∈ Finset.range n, ((q : ℝ) / p) ^ i * (C / p * E i) +
      ((q : ℝ) / p) ^ n * A n := by
  have hp0 : (p : ℝ) ≠ 0 := by exact_mod_cast hp.ne'
  intro n
  induction n with
  | zero => intro _; simp
  | succ n ih =>
    intro hn
    have hA : A n = (q : ℝ) / p * A (n + 1) + C / p * E n := by
      have := hrel n (by omega)
      field_simp
      linear_combination this
    rw [ih (by omega), hA, Finset.sum_range_succ]
    ring

theorem Z_iter {p q : ℕ} (hp : 0 < p) (hq : 0 < q) {Z E : ℕ → ℝ} {N : ℕ}
    (hrel : ∀ i, i < N → (q : ℝ) * Z (i + 1) = p * Z i + ((p : ℝ) - q) * E i) :
    ∀ n, n ≤ N → ((q : ℝ) / p) ^ n * Z n =
      Z 0 + (((p : ℝ) - q) / p) * ∑ i ∈ Finset.range n, ((q : ℝ) / p) ^ i * E i := by
  have hp0 : (p : ℝ) ≠ 0 := by exact_mod_cast hp.ne'
  have hq0 : (q : ℝ) ≠ 0 := by exact_mod_cast hq.ne'
  intro n
  induction n with
  | zero => intro _; simp
  | succ n ih =>
    intro hn
    have hZ : (q : ℝ) / p * Z (n + 1) = Z n + ((p : ℝ) - q) / p * E n := by
      have := hrel n (by omega)
      field_simp
      linear_combination this
    have := ih (by omega)
    rw [Finset.sum_range_succ, pow_succ]
    calc ((q : ℝ) / p) ^ n * ((q : ℝ) / p) * Z (n + 1)
        = ((q : ℝ) / p) ^ n * ((q : ℝ) / p * Z (n + 1)) := by ring
      _ = ((q : ℝ) / p) ^ n * (Z n + ((p : ℝ) - q) / p * E n) := by rw [hZ]
      _ = _ := by rw [mul_add, this]; ring

/-! ### Primitive cancellation -/

theorem backward_dvd {ℓ p q K : ℕ} (hℓ : ℓ.Prime) (bf : ℕ → ℤ) (hK : bf K = 0)
    (hq : ¬ (ℓ : ℤ) ∣ q)
    (hd : ∀ k, k + 1 ≤ K → (ℓ : ℤ) ∣ q * bf k - p * bf (k + 1)) :
    ∀ m, m ≤ K → (ℓ : ℤ) ∣ bf (K - m) := by
  intro m
  induction m with
  | zero => intro _; simp [hK]
  | succ m ih =>
    intro hm
    have hk : K - m = (K - (m + 1)) + 1 := by omega
    have h1 := ih (by omega)
    rw [hk] at h1
    have h2 := hd (K - (m + 1)) (by omega)
    have h3 : (ℓ : ℤ) ∣ q * bf (K - (m + 1)) := by
      have := dvd_add h2 (dvd_mul_of_dvd_right h1 (p : ℤ))
      simpa using this
    exact ((Nat.prime_iff_prime_int.mp hℓ).dvd_or_dvd h3).resolve_left hq

theorem forward_dvd {ℓ p q K : ℕ} {C : ℤ} (hℓ : ℓ.Prime) (bf : ℕ → ℤ)
    (hq : (ℓ : ℤ) ∣ q) (hp : ¬ (ℓ : ℤ) ∣ p) (hC : (ℓ : ℤ) ∣ C)
    (h0 : (ℓ : ℤ) ∣ C - p * bf 0)
    (hd : ∀ k, k + 1 ≤ K → (ℓ : ℤ) ∣ q * bf k - p * bf (k + 1)) :
    ∀ j, j ≤ K → (ℓ : ℤ) ∣ bf j := by
  intro j
  cases j with
  | zero =>
    intro _
    have h3 : (ℓ : ℤ) ∣ p * bf 0 := by
      have := dvd_sub hC h0
      simpa using this
    exact ((Nat.prime_iff_prime_int.mp hℓ).dvd_or_dvd h3).resolve_left hp
  | succ j =>
    intro hj
    have h2 := hd j hj
    have h3 : (ℓ : ℤ) ∣ p * bf (j + 1) := by
      have := dvd_sub (dvd_mul_of_dvd_left hq (bf j)) h2
      simpa using this
    exact ((Nat.prime_iff_prime_int.mp hℓ).dvd_or_dvd h3).resolve_left hp

/-! ### The claim -/

theorem claim : statement := by
  intro p q hq hqp hcop h K hh hK e Z hbin hA C b hC hconic g hg c hc
  have hq0 : 0 < q := by omega
  have hp0 : 0 < p := by omega
  have hZ : ∀ i, i < K → (q : ℤ) * Z (i + 1) = p * Z i + ((p : ℤ) - q) * e i :=
    fun i hi => hA.2 i (by omega)
  have hcraw : ∀ k, cRaw p q C b k = g * c k := by
    intro k
    subst hg hc
    unfold cLift
    exact (Int.mul_ediv_cancel' (Finset.gcd_dvd (Finset.mem_univ k))).symm
  have hg0 : 0 ≤ g := by
    subst hg
    exact Int.nonneg_of_normalize_eq_self Finset.normalize_gcd
  have hqp' : (q : ℤ) < p := by exact_mod_cast hqp
  have hZ0 : 0 < Z 0 := hA.1 0 (by omega)
  have ha0 : 0 ≤ aSeq b e 0 :=
    Finset.sum_nonneg fun j _ => mul_nonneg (Nat.cast_nonneg _) (Nat.cast_nonneg _)
  -- positivity of the source evaluation
  have hS : g * L11408.stateS c Z 0 = C * Z 0 + ((p : ℤ) - q) * aSeq b e 0 := by
    rw [← stateS_craw p q C b e Z hZ]
    have := sum_scale (R := ℤ) (cRaw p q C b) c g hcraw (fun k => Z (0 + k))
    simpa [L11408.stateS] using this.symm
  have hpos : 0 < C * Z 0 + ((p : ℤ) - q) * aSeq b e 0 :=
    add_pos_of_pos_of_nonneg (mul_pos hC hZ0) (mul_nonneg (by linarith) ha0)
  have hgpos : 0 < g := by
    rcases hg0.lt_or_eq with h1 | h1
    · exact h1
    · rw [← h1] at hS
      linarith
  have hSpos : 0 < L11408.stateS c Z 0 := by
    by_contra hn
    rw [not_lt] at hn
    nlinarith [mul_nonpos_of_nonneg_of_nonpos hgpos.le hn]
  have hgR : (g : ℝ) ≠ 0 := by exact_mod_cast hgpos.ne'
  -- the rows vanish
  have hR : ∀ i, i < h → L11408.rowR c e i = 0 := by
    intro i hi
    have h2 : L11408.rowR (cRaw p q C b) e i = g * L11408.rowR c e i := by
      have := sum_scale (R := ℤ) (cRaw p q C b) c g hcraw (fun k => (e (i + k) : ℤ))
      simpa [L11408.rowR] using this
    have h3 := conic_a hconic hi
    have h1 : g * L11408.rowR c e i = 0 := by
      rw [← h2, rowR_craw]
      linear_combination (-1 : ℤ) * h3
    exact (mul_eq_zero.mp h1).resolve_left hgpos.ne'
  -- the value at p / q
  have hphi : L11408.phi p q c = (C : ℝ) / g := by
    have h1 := sum_scale (R := ℝ) (cRaw p q C b) c g hcraw (fun k => ((p : ℝ) / q) ^ (k : ℕ))
    have h2 := phi_craw (p := p) (q := q) hq C b
    unfold L11408.phi at h2 ⊢
    rw [eq_div_iff hgR]
    linear_combination (-1 : ℝ) * h1 + h2
  -- the slab of L11408 for the digits truncated at N
  have hslab := L11408.slab_proof
  have hbin' : ∀ i, (fun i => if i < h + K then e i else 0) i ≤ 1 := by
    intro i
    simp only
    split_ifs with hi
    · exact hbin i hi
    · exact Nat.zero_le _
  have hA' : L11408.Admitted p q Z (fun i => if i < h + K then e i else 0) (h + (K + 1) - 1) := by
    rw [show h + (K + 1) - 1 = h + K by omega]
    refine ⟨hA.1, fun i hi => ?_⟩
    have := hA.2 i hi
    simp only [hi, ↓reduceIte]
    exact this
  have hR' : ∀ i, i < h → L11408.rowR c (fun i => if i < h + K then e i else 0) i = 0 := by
    intro i hi
    rw [← hR i hi]
    unfold L11408.rowR
    refine Finset.sum_congr rfl fun j _ => ?_
    have := j.2
    simp only
    simp only [show (i : ℕ) + j < h + K by omega, ↓reduceIte]
  obtain ⟨hdiv, hsl, hx0, hx1⟩ := hslab p q hq hqp hcop h (K + 1) hh (by omega) c
    (fun i => if i < h + K then e i else 0) Z hbin' hA' hR'
  -- real identities
  have hrelA : ∀ i, i < h → (p : ℝ) * (aSeq b e i : ℝ) - q * (aSeq b e (i + 1) : ℝ) =
      (C : ℝ) * (e i : ℝ) := by
    intro i hi
    exact_mod_cast conic_a hconic hi
  have hrelZ : ∀ i, i < h + K → (q : ℝ) * (Z (i + 1) : ℝ) =
      p * (Z i : ℝ) + ((p : ℝ) - q) * (e i : ℝ) := by
    intro i hi
    exact_mod_cast hA.2 i hi
  have hia := a_iter hp0 (A := fun i => (aSeq b e i : ℝ)) (E := fun i => (e i : ℝ))
    (C := (C : ℝ)) hrelA h le_rfl
  have hiZ := Z_iter hp0 hq0 (Z := fun i => (Z i : ℝ)) (E := fun i => (e i : ℝ))
    (N := h + K) hrelZ h (by omega)
  have hSR : (g : ℝ) * (L11408.stateS c Z 0 : ℝ) =
      (C : ℝ) * Z 0 + ((p : ℝ) - q) * (aSeq b e 0 : ℝ) := by
    exact_mod_cast hS
  have hid : (L11408.stateS c Z 0 : ℝ) =
      ((C : ℝ) / g) * (((q : ℝ) / p) ^ h * Z h) +
        (((p : ℝ) - q) / g) * ((q : ℝ) / p) ^ h * (aSeq b e h : ℝ) := by
    have hsum : ∑ i ∈ Finset.range h, ((q : ℝ) / p) ^ i * ((C : ℝ) / p * (e i : ℝ)) =
        ((C : ℝ) / p) * ∑ i ∈ Finset.range h, ((q : ℝ) / p) ^ i * (e i : ℝ) := by
      rw [Finset.mul_sum]
      exact Finset.sum_congr rfl fun i _ => by ring
    have key : (g : ℝ) * (L11408.stateS c Z 0 : ℝ) =
        (C : ℝ) * (((q : ℝ) / p) ^ h * Z h) +
          ((p : ℝ) - q) * (((q : ℝ) / p) ^ h * (aSeq b e h : ℝ)) := by
      rw [hSR]
      linear_combination (-(C : ℝ)) * hiZ + ((p : ℝ) - q) * hia + ((p : ℝ) - q) * hsum
    field_simp
    linear_combination key
  have hxi : ((q : ℝ) / p) ^ h * Z h ≤ Z 0 + 1 := by
    have hβ : (0 : ℝ) < (q : ℝ) / p := by positivity
    have h1 : ((p : ℝ) - q) / p = 1 - (q : ℝ) / p := by
      field_simp
    have h2 : ∑ i ∈ Finset.range h, ((q : ℝ) / p) ^ i * (e i : ℝ) ≤
        ∑ i ∈ Finset.range h, ((q : ℝ) / p) ^ i := by
      refine Finset.sum_le_sum fun i hi => ?_
      have := hbin i (by have := Finset.mem_range.mp hi; omega)
      have h3 : (e i : ℝ) ≤ 1 := by exact_mod_cast this
      exact mul_le_of_le_one_right (pow_nonneg hβ.le i) h3
    have h4 : 0 ≤ ((p : ℝ) - q) / p := by
      rw [h1]
      have : (q : ℝ) / p < 1 := by
        rw [div_lt_one (by positivity)]
        exact_mod_cast hqp
      linarith
    have h5 := mul_le_mul_of_nonneg_left h2 h4
    rw [h1, mul_neg_geom_sum] at h5
    rw [hiZ, h1]
    have : 0 ≤ ((q : ℝ) / p) ^ h := pow_nonneg hβ.le h
    linarith
  -- the terminal-mass bounds on `S_0(c)`
  have hqS : (q : ℝ) ^ h ≤ (L11408.stateS c Z 0 : ℝ) := by
    have := Int.le_of_dvd hSpos hdiv
    exact_mod_cast this
  have hCg : 0 < (C : ℝ) / g := by
    have : (0 : ℝ) < C := by exact_mod_cast hC
    have : (0 : ℝ) < g := by exact_mod_cast hgpos
    positivity
  have hβh : 0 ≤ ((q : ℝ) / p) ^ h := by positivity
  have hb1 : (q : ℝ) ^ h ≤ ((C : ℝ) / g) * ((Z 0 : ℝ) + 1) +
      ((((((p : ℤ) - q) * aSeq b e h : ℤ)) : ℝ) / g) * ((q : ℝ) / p) ^ h := by
    push_cast
    have := mul_le_mul_of_nonneg_left hxi hCg.le
    rw [hid] at hqS
    have e1 : (((p : ℝ) - q) / g) * ((q : ℝ) / p) ^ h * (aSeq b e h : ℝ) =
        (((p : ℝ) - q) * (aSeq b e h : ℝ) / g) * ((q : ℝ) / p) ^ h := by ring
    linarith
  have hb2 : (q : ℝ) ^ h ≤ ((C : ℝ) / g) * ((Z 0 : ℝ) + 1) +
      (((L11408.delta (cRaw p q C b) : ℤ) : ℝ) / g) * ((q : ℝ) / p) ^ h := by
    have hdel : (L11408.delta (cRaw p q C b) : ℝ) = g * (L11408.delta c : ℝ) := by
      exact_mod_cast delta_scale (cRaw p q C b) c g hgpos hcraw
    have hdel' : (L11408.delta (cRaw p q C b) : ℝ) / g = (L11408.delta c : ℝ) := by
      rw [hdel]; field_simp
    rw [hdel']
    rw [hphi] at hsl
    have h1 := (abs_le.mp hsl).2
    have h2 := mul_le_mul_of_nonneg_right hx1 hCg.le
    nlinarith [h1, h2]
  have hfin : ∀ X : ℝ, (q : ℝ) ^ h ≤ ((C : ℝ) / g) * ((Z 0 : ℝ) + 1) +
      (X / g) * ((q : ℝ) / p) ^ h →
      (1 : ℝ) ≤ ((Z 0 : ℝ) + 1) * C / (g * (q : ℝ) ^ h) + X / (g * (p : ℝ) ^ h) := by
    intro X hX
    have hqh : (0 : ℝ) < (q : ℝ) ^ h := by positivity
    have hpe : (p : ℝ) ≠ 0 := by exact_mod_cast hp0.ne'
    have hqe : (q : ℝ) ≠ 0 := by exact_mod_cast hq0.ne'
    have : ((Z 0 : ℝ) + 1) * C / (g * (q : ℝ) ^ h) + X / (g * (p : ℝ) ^ h) =
        (((C : ℝ) / g) * ((Z 0 : ℝ) + 1) + (X / g) * ((q : ℝ) / p) ^ h) / (q : ℝ) ^ h := by
      rw [div_pow]
      field_simp
    rw [this, le_div_iff₀ hqh]
    linarith
  -- primitive cancellation
  have hgd : ∀ k, k ≤ K → g ∣ (cRawPoly p q C b).coeff k := by
    intro k hk
    subst hg
    exact Finset.gcd_dvd (Finset.mem_univ (⟨k, by omega⟩ : Fin (K + 1)))
  have hd0 : g ∣ C - p * bb b 0 := by
    have := hgd 0 (by omega)
    rw [coeff_cRawPoly] at this
    simpa using this
  have hds : ∀ k, k + 1 ≤ K → g ∣ q * bb b k - p * bb b (k + 1) := by
    intro k hk
    have := hgd (k + 1) hk
    rw [coeff_cRawPoly] at this
    simpa using this
  have hbK : bb b K = 0 := bb_ge b le_rfl
  have hcomm : ∀ ℓ : ℕ, ℓ.Prime → (ℓ : ℤ) ∣ C → (∀ j : Fin K, (ℓ : ℤ) ∣ (b j : ℤ)) →
      Int.gcd C (Finset.univ.gcd fun j : Fin K => (b j : ℤ)) = 1 → False := by
    intro ℓ hℓ hC1 hb1 hgcd
    have h1 : ℓ ∣ Int.gcd C (Finset.univ.gcd fun j : Fin K => (b j : ℤ)) :=
      Int.dvd_gcd hC1 (Finset.dvd_gcd fun j _ => hb1 j)
    rw [hgcd] at h1
    exact hℓ.one_lt.ne' (Nat.dvd_one.mp h1)
  have hall : ∀ ℓ : ℕ, (∀ j, j ≤ K → (ℓ : ℤ) ∣ bb b j) → ∀ j : Fin K, (ℓ : ℤ) ∣ (b j : ℤ) := by
    intro ℓ H j
    have := H j j.2.le
    rwa [bb_fin] at this
  refine ⟨hR, hphi, ⟨hS, hpos⟩, hdiv, ?_, ⟨hxi, hid⟩, ?_⟩
  · intro hgcd
    have hqg : ∀ ℓ : ℕ, ℓ.Prime → (ℓ : ℤ) ∣ g → (ℓ : ℤ) ∣ q := by
      intro ℓ hℓ hlg
      by_contra hnq
      have hb := backward_dvd (p := p) hℓ (bb b) hbK hnq
        (fun k hk => dvd_trans hlg (hds k hk))
      have hall' : ∀ j, j ≤ K → (ℓ : ℤ) ∣ bb b j := by
        intro j hj
        have := hb (K - j) (by omega)
        rwa [show K - (K - j) = j by omega] at this
      have hCl : (ℓ : ℤ) ∣ C := by
        have h1 := dvd_trans hlg hd0
        have h2 := dvd_mul_of_dvd_right (hall' 0 (by omega)) (p : ℤ)
        simpa using dvd_add h1 h2
      exact hcomm ℓ hℓ hCl (hall ℓ hall') hgcd
    have hcop' : Int.gcd C g = 1 := by
      by_contra hne
      obtain ⟨ℓ, hℓ, hld⟩ := Nat.exists_prime_and_dvd hne
      have hlC : (ℓ : ℤ) ∣ C :=
        dvd_trans (Int.natCast_dvd_natCast.mpr hld) (Int.gcd_dvd_left C g)
      have hlg : (ℓ : ℤ) ∣ g :=
        dvd_trans (Int.natCast_dvd_natCast.mpr hld) (Int.gcd_dvd_right C g)
      have hlq := hqg ℓ hℓ hlg
      have hnp : ¬ (ℓ : ℤ) ∣ p := by
        intro hp'
        have := Nat.dvd_gcd (Int.natCast_dvd_natCast.mp hp') (Int.natCast_dvd_natCast.mp hlq)
        rw [hcop.gcd_eq_one] at this
        exact hℓ.one_lt.ne' (Nat.dvd_one.mp this)
      have hf := forward_dvd hℓ (bb b) hlq hnp hlC (dvd_trans hlg hd0)
        (fun k hk => dvd_trans hlg (hds k hk))
      exact hcomm ℓ hℓ hlC (hall ℓ hf) hgcd
    refine ⟨hcop', ?_⟩
    have hid2 := sum_craw (R := ℤ) p q C b (fun k => (p : ℤ) ^ k * (q : ℤ) ^ (K - k))
    simp only [Int.cast_id] at hid2
    have hsum : (q : ℤ) * ∑ j : Fin K, (b j : ℤ) * ((p : ℤ) ^ ((j : ℕ) + 1) *
          (q : ℤ) ^ (K - ((j : ℕ) + 1))) =
        p * ∑ j : Fin K, (b j : ℤ) * ((p : ℤ) ^ (j : ℕ) * (q : ℤ) ^ (K - (j : ℕ))) := by
      rw [Finset.mul_sum, Finset.mul_sum]
      refine Finset.sum_congr rfl fun j _ => ?_
      have hj := j.2
      rw [show K - (j : ℕ) = (K - ((j : ℕ) + 1)) + 1 by omega]
      ring
    have hmul : g ∣ C * (q : ℤ) ^ K := by
      have h1 : ∑ k : Fin (K + 1), cRaw p q C b k * ((p : ℤ) ^ (k : ℕ) * (q : ℤ) ^ (K - k)) =
          C * (q : ℤ) ^ K := by
        rw [hid2, hsum]
        simp
      rw [← h1]
      refine Finset.dvd_sum fun k _ => dvd_mul_of_dvd_left ?_ _
      subst hg
      exact Finset.gcd_dvd (Finset.mem_univ k)
    exact (Int.isCoprime_iff_gcd_eq_one.mpr (by rw [Int.gcd_comm]; exact hcop')).dvd_of_dvd_mul_left
      hmul
  · rcases min_choice (L11408.delta (cRaw p q C b)) (((p : ℤ) - q) * aSeq b e h) with hm | hm
    · rw [hm]
      exact hfin _ hb2
    · rw [hm]
      exact hfin _ hb1

end Collatz.L11414
