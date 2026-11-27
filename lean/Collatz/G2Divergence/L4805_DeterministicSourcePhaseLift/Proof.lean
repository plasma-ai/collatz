/-
Collatz/G2Divergence/L4805_DeterministicSourcePhaseLift/Proof.lean -- proof of
claim L4805.

Wiki claim: wiki/theory/g2_divergence/L4805_deterministic_source_phase_lift (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Formal identities (`vPow_*`, `Lhat_*`, `liftP_vPow_one_zero`,
  `forcing`, `liftP_succ`, `even_support`, `orbit_shift`): the monomial
  rule for `Lhat`, the telescoping of `s * Lhat P_N` against the two
  endpoint monomials, the doubling identity of the prefixes and the
  shifted-seed orbit formula `x_t + h A_{N,t}`, each by unwinding the sum
  over `t < N` and the relation `A_{N,t+1} = a^{x_t mod 2} A_{N,t} / 2`.
* Moments (`parseval`, `second_moment`, `core_valuation`, `quad`,
  `fourth_moment`): characters of the torus are orthonormal, so
  `∫ |P_N|^2` and `∫ |P_N|^4` count coincident frequency pairs; the
  2-adic valuation of `A_{N,t}` is `N - t`, so the largest index of a
  nontrivial balanced quadruple is unique and the quadruples are the
  trivial ones.
* Characteristic function (`chr_kv_shift_lt`, `chr_kv_shift_eq`,
  `integral_prodPhi`, `D_close`, `charfun_est`): the translation of the
  `v` phase by `1 / 2^(N-k+1)` fixes the terms before time `k` and negates
  the term at time `k`, which makes the product of the factors
  `exp(i lam y_t) / cos(lam y_t)` (the martingale of the card) have mean
  one; the cosine product is compared with `exp(-theta^2/4)` through
  `∑ y_t^2 = N/2 + Re(∑ z_t^2)/2` and the `L^2` bound `∫ |∑ z_t^2|^2 = N`.
* Limit (`charFun_tendsto`, `gam_big`, `W_ge_prob`, `W_lower`,
  `W_upper`, `W_asymp`): Levy's convergence theorem turns the
  characteristic functions into convergence of the law of
  `Re P_N / sqrt N` to the Gaussian of variance `1/2`; the portmanteau
  bound on the open set `{|y| > r}` and Markov-type truncation give the
  lower bound `W_N >= (1 - eta) log N`, and Jensen's inequality in its
  tangent-line form gives `W_N <= log (1 + N)`.
* `claim` composes these for the orbit and, through `W_asymp` for
  arbitrary tapes and odd multipliers, the deterministic assertion.
-/
import Mathlib
import Collatz.G2Divergence.L4805_DeterministicSourcePhaseLift.Statement

open MeasureTheory AddCircle Filter Topology

namespace Collatz.L4805

section Algebra

variable {x : ℕ → ℤ} {a c : ℤ}

theorem vPow_add (m : ℤ) (f g : Laur) : vPow m (f + g) = vPow m f + vPow m g := by
  unfold vPow
  rw [AddMonoidAlgebra.coeff_add, Finsupp.mapDomain_add]
  rfl

theorem vPow_zero_poly (m : ℤ) : vPow m 0 = 0 := by
  unfold vPow
  rw [AddMonoidAlgebra.coeff_zero, Finsupp.mapDomain_zero]
  rfl

theorem vPow_mono (m i j k : ℤ) : vPow m (mono i j k) = mono i j (m * k) := by
  unfold vPow mono
  rw [AddMonoidAlgebra.coeff_single, Finsupp.mapDomain_single]
  rfl

theorem vPow_sum (m : ℤ) (s : Finset ℕ) (f : ℕ → Laur) :
    vPow m (∑ t ∈ s, f t) = ∑ t ∈ s, vPow m (f t) := by
  induction s using Finset.induction_on with
  | empty => simp [vPow_zero_poly]
  | insert i s hi ih => rw [Finset.sum_insert hi, Finset.sum_insert hi, vPow_add, ih]

theorem Lhat_add (f g : Laur) : Lhat a c (f + g) = Lhat a c f + Lhat a c g := by
  unfold Lhat
  rw [AddMonoidAlgebra.coeff_add, Finsupp.sum_add_index']
  · intro k; simp
  · intro k b₁ b₂
    split_ifs
    · rw [AddMonoidAlgebra.single_add]
    · simp

theorem Lhat_zero : Lhat a c 0 = 0 := by
  unfold Lhat
  rw [AddMonoidAlgebra.coeff_zero, Finsupp.sum_zero_index]

theorem Lhat_mono (i j k : ℤ) :
    Lhat a c (mono i j k) =
      if Even k then mono i (step a c j) (a ^ (j % 2).toNat * (k / 2)) else 0 := by
  unfold Lhat mono
  rw [AddMonoidAlgebra.coeff_single, Finsupp.sum_single_index]
  simp

theorem Lhat_sum (s : Finset ℕ) (f : ℕ → Laur) :
    Lhat a c (∑ t ∈ s, f t) = ∑ t ∈ s, Lhat a c (f t) := by
  induction s using Finset.induction_on with
  | empty => simp [Lhat_zero]
  | insert i s hi ih => rw [Finset.sum_insert hi, Finset.sum_insert hi, Lhat_add, ih]

theorem mono_mul_mono (i j k i' j' k' : ℤ) :
    mono i j k * mono i' j' k' = mono (i + i') (j + j') (k + k') := by
  unfold mono
  rw [AddMonoidAlgebra.single_mul_single]
  simp [Prod.mk_add_mk]

theorem mono_one_zero_mul_sum (s : Finset ℕ) (f : ℕ → Laur) :
    mono 1 0 0 * ∑ t ∈ s, f t = ∑ t ∈ s, mono 1 0 0 * f t := by
  rw [Finset.mul_sum]

end Algebra

end Collatz.L4805

namespace Collatz.L4805

section Identities

theorem orbit_zero (a c n : ℤ) : orbit a c n 0 = n := rfl

theorem orbit_succ (a c n : ℤ) (t : ℕ) :
    orbit a c n (t + 1) = step a c (orbit a c n t) :=
  Function.iterate_succ_apply' _ _ _

theorem oddCount_zero (x : ℕ → ℤ) : oddCount x 0 = 0 := by
  simp [oddCount]

theorem oddCount_succ (x : ℕ → ℤ) (t : ℕ) :
    oddCount x (t + 1) = oddCount x t + (x t % 2).toNat := by
  unfold oddCount
  rw [Finset.range_add_one, Finset.filter_insert]
  have h2 : x t % 2 = 0 ∨ x t % 2 = 1 := by omega
  rcases h2 with h2 | h2
  · simp [h2]
  · rw [if_pos h2, Finset.card_insert_of_notMem (by simp)]
    simp [h2]

theorem srcExp_succ_step (x : ℕ → ℤ) (a : ℤ) {N t : ℕ} (ht : t < N) :
    srcExp x a N t = 2 * (2 ^ (N - (t + 1)) * a ^ oddCount x t) ∧
    a ^ (x t % 2).toNat * (srcExp x a N t / 2) = srcExp x a N (t + 1) := by
  have hN : N - t = (N - (t + 1)) + 1 := by omega
  have h1 : srcExp x a N t = 2 * (2 ^ (N - (t + 1)) * a ^ oddCount x t) := by
    unfold srcExp; rw [hN, pow_succ]; ring
  refine ⟨h1, ?_⟩
  rw [h1, Int.mul_ediv_cancel_left _ (by norm_num)]
  unfold srcExp
  rw [oddCount_succ, pow_add]
  ring

theorem even_srcExp (x : ℕ → ℤ) (a : ℤ) {N t : ℕ} (ht : t < N) : Even (srcExp x a N t) := by
  rw [(srcExp_succ_step x a ht).1]
  exact even_two_mul _

theorem srcExp_succ_left (x : ℕ → ℤ) (a : ℤ) {N t : ℕ} (ht : t ≤ N) :
    srcExp x a (N + 1) t = 2 * srcExp x a N t := by
  unfold srcExp
  have : N + 1 - t = (N - t) + 1 := by omega
  rw [this, pow_succ]; ring

theorem liftP_vPow_one_zero (x : ℕ → ℤ) (a : ℤ) (N : ℕ) :
    vPow 0 (liftP x a N) = srcF x N := by
  simp [liftP, srcF, vPow_sum, vPow_mono]

theorem liftP_succ (x : ℕ → ℤ) (a : ℤ) (N : ℕ) :
    liftP x a (N + 1) = vPow 2 (liftP x a N) + mono N (x N) (2 * a ^ oddCount x N) := by
  unfold liftP
  rw [Finset.sum_range_succ, vPow_sum]
  congr 1
  · apply Finset.sum_congr rfl
    intro t ht
    rw [vPow_mono, srcExp_succ_left x a (Finset.mem_range.mp ht).le]
  · simp [srcExp]

theorem even_support (x : ℕ → ℤ) (a : ℤ) (N : ℕ) :
    ∀ k ∈ (liftP x a N).coeff.support, Even k.2.2 := by
  intro k hk
  rw [Finsupp.mem_support_iff] at hk
  unfold liftP at hk
  rw [AddMonoidAlgebra.coeff_sum, Finsupp.finsetSum_apply] at hk
  obtain ⟨t, ht, hne⟩ := Finset.exists_ne_zero_of_sum_ne_zero hk
  unfold mono at hne
  rw [AddMonoidAlgebra.coeff_single, Finsupp.single_apply] at hne
  have hk' : ((t : ℤ), x t, srcExp x a N t) = k := by
    by_contra hcon
    rw [if_neg hcon] at hne
    exact hne rfl
  rw [← hk']
  exact even_srcExp x a (Finset.mem_range.mp ht)

theorem Lhat_mono_zero (a c x A : ℤ) (hA : Even A) :
    Lhat a c (mono 0 x A) = mono 0 (step a c x) (a ^ (x % 2).toNat * (A / 2)) := by
  rw [Lhat_mono, if_pos hA]

theorem forcing (x : ℕ → ℤ) (a c : ℤ) (hx : ∀ t, x (t + 1) = step a c (x t)) (N : ℕ) :
    mono 1 0 0 * Lhat a c (liftP x a N) =
      liftP x a N + mono N (x N) (a ^ oddCount x N) - mono 0 (x 0) (2 ^ N) := by
  have key : mono 1 0 0 * Lhat a c (liftP x a N) =
      ∑ t ∈ Finset.range N, mono ((t + 1 : ℕ) : ℤ) (x (t + 1)) (srcExp x a N (t + 1)) := by
    unfold liftP
    rw [Lhat_sum, mono_one_zero_mul_sum]
    apply Finset.sum_congr rfl
    intro t ht
    have ht' := Finset.mem_range.mp ht
    rw [Lhat_mono, if_pos (even_srcExp x a ht'), (srcExp_succ_step x a ht').2, ← hx,
      mono_mul_mono]
    push_cast
    rw [add_comm (1 : ℤ), zero_add, zero_add]
  rw [key]
  have h1 := Finset.sum_range_succ (fun t => mono (t : ℤ) (x t) (srcExp x a N t)) N
  have h2 := Finset.sum_range_succ' (fun t => mono (t : ℤ) (x t) (srcExp x a N t)) N
  have h3 : srcExp x a N N = a ^ oddCount x N := by simp [srcExp]
  have h4 : srcExp x a N 0 = 2 ^ N := by simp [srcExp, oddCount_zero]
  rw [h3] at h1
  rw [h4] at h2
  unfold liftP
  rw [eq_sub_iff_add_eq]
  simp only [Nat.cast_zero, Nat.cast_add, Nat.cast_one] at h1 h2 ⊢
  rw [← h2, h1]

theorem step_shift (a c X B' h : ℤ) (ha : Odd a) (hc : Odd c) :
    step a c (X + 2 * (h * B')) = step a c X + h * (a ^ (X % 2).toNat * B') := by
  have h2 : X % 2 = 0 ∨ X % 2 = 1 := by omega
  rcases h2 with h2 | h2
  · have e1 : (X + 2 * (h * B')) % 2 = 0 := by omega
    unfold step
    rw [if_pos e1, if_pos h2, h2]
    simp only [Int.toNat_zero, pow_zero, one_mul]
    omega
  · have e1 : (X + 2 * (h * B')) % 2 = 1 := by omega
    obtain ⟨p, hp⟩ := ha
    obtain ⟨q, hq⟩ := hc
    obtain ⟨r, hr⟩ : ∃ r, X = 2 * r + 1 := ⟨X / 2, by omega⟩
    have hodd : (a * X + c) % 2 = 0 := by
      subst hp hq hr
      ring_nf; omega
    have e2 : (a * (X + 2 * (h * B')) + c) = (a * X + c) + 2 * (a * h * B') := by ring
    unfold step
    rw [if_neg (by omega), if_neg (by omega), h2, e2]
    simp only [Int.toNat_one, pow_one]
    have e3 : (a * X + c) = 2 * ((a * X + c) / 2) := by omega
    have e4 : a * h * B' = h * (a * B') := by ring
    omega

theorem orbit_shift (a c n : ℤ) (ha : Odd a) (hc : Odd c) (N : ℕ) (h : ℕ) :
    ∀ t : ℕ, t ≤ N →
      orbit a c (n + 2 ^ N * h) t = orbit a c n t + h * srcExp (orbit a c n) a N t := by
  intro t
  induction t with
  | zero =>
    intro _
    simp [orbit_zero, srcExp, oddCount_zero]
    ring
  | succ t ih =>
    intro ht
    have ih' := ih (by omega)
    obtain ⟨hB, hB2⟩ := srcExp_succ_step (orbit a c n) a (show t < N by omega)
    have e : orbit a c n t + ↑h * srcExp (orbit a c n) a N t =
        orbit a c n t + 2 * (↑h * (2 ^ (N - (t + 1)) * a ^ oddCount (orbit a c n) t)) := by
      rw [hB]; ring
    rw [orbit_succ, orbit_succ, ih', e, step_shift a c _ _ _ ha hc, ← hB2, hB,
      Int.mul_ediv_cancel_left _ (by norm_num)]

end Identities

end Collatz.L4805

namespace Collatz.L4805

section Torus

abbrev Tor : Type := UnitAddCircle × UnitAddCircle × UnitAddCircle

instance instIsProbabilityMeasureTorusL4805 : IsProbabilityMeasure torusMeasure := by
  unfold torusMeasure; infer_instance

/-- The character `s^i u^j v^k` of the torus. -/
noncomputable def chr (k : ℤ × ℤ × ℤ) (ω : Tor) : ℂ :=
  fourier k.1 ω.1 * (fourier k.2.1 ω.2.1 * fourier k.2.2 ω.2.2)

theorem chr_add (k k' : ℤ × ℤ × ℤ) (ω : Tor) : chr (k + k') ω = chr k ω * chr k' ω := by
  unfold chr
  simp only [Prod.fst_add, Prod.snd_add, fourier_add]
  ring

theorem chr_neg (k : ℤ × ℤ × ℤ) (ω : Tor) : chr (-k) ω = (starRingEnd ℂ) (chr k ω) := by
  unfold chr
  simp only [Prod.fst_neg, Prod.snd_neg, fourier_neg, map_mul]

theorem chr_zero (ω : Tor) : chr 0 ω = 1 := by
  simp [chr]

theorem chr_continuous (k : ℤ × ℤ × ℤ) : Continuous (chr k) := by
  unfold chr
  fun_prop

theorem norm_chr (k : ℤ × ℤ × ℤ) (ω : Tor) : ‖chr k ω‖ = 1 := by
  unfold chr
  simp

theorem integrable_chr (k : ℤ × ℤ × ℤ) : Integrable (chr k) torusMeasure := by
  refine Integrable.of_bound (C := 1) (chr_continuous k).aestronglyMeasurable ?_
  exact Filter.Eventually.of_forall fun ω => by rw [norm_chr]

theorem integral_fourier_haar (n : ℤ) :
    ∫ t : UnitAddCircle, fourier n t ∂(haarAddCircle : Measure UnitAddCircle) =
      if n = 0 then 1 else 0 := by
  have h := congrFun (fourierCoeff_fourier (T := 1) n) 0
  unfold fourierCoeff at h
  simp only [neg_zero, fourier_zero, one_smul] at h
  rw [h, Pi.single_apply]
  by_cases hn : n = 0
  · simp [hn]
  · simp [hn, Ne.symm hn]

theorem integral_chr (k : ℤ × ℤ × ℤ) :
    ∫ ω, chr k ω ∂torusMeasure = if k = 0 then 1 else 0 := by
  unfold torusMeasure chr
  rw [integral_prod_mul (fun p : UnitAddCircle => fourier k.1 p)
    (fun q : UnitAddCircle × UnitAddCircle => fourier k.2.1 q.1 * fourier k.2.2 q.2)]
  rw [integral_prod_mul (fun p : UnitAddCircle => fourier k.2.1 p)
    (fun q : UnitAddCircle => fourier k.2.2 q)]
  rw [integral_fourier_haar, integral_fourier_haar, integral_fourier_haar]
  obtain ⟨i, j, l⟩ := k
  by_cases hi : i = 0 <;> by_cases hj : j = 0 <;> by_cases hl : l = 0 <;>
    simp [hi, hj, hl, Prod.ext_iff]

end Torus

end Collatz.L4805

namespace Collatz.L4805

section Moments

theorem evalAt_mono (i j k : ℤ) (ω : Tor) : evalAt (mono i j k) ω = chr (i, j, k) ω := by
  unfold evalAt mono chr
  rw [AddMonoidAlgebra.coeff_single, Finsupp.sum_single_index]
  · simp [mul_assoc]
  · simp

theorem evalAt_add (f g : Laur) (ω : Tor) : evalAt (f + g) ω = evalAt f ω + evalAt g ω := by
  unfold evalAt
  rw [AddMonoidAlgebra.coeff_add, Finsupp.sum_add_index']
  · intro k; simp
  · intro k b₁ b₂; ring

theorem evalAt_zero (ω : Tor) : evalAt 0 ω = 0 := by
  unfold evalAt
  rw [AddMonoidAlgebra.coeff_zero, Finsupp.sum_zero_index]

theorem evalAt_sum (s : Finset ℕ) (f : ℕ → Laur) (ω : Tor) :
    evalAt (∑ t ∈ s, f t) ω = ∑ t ∈ s, evalAt (f t) ω := by
  induction s using Finset.induction_on with
  | empty => simp [evalAt_zero]
  | insert i s hi ih => rw [Finset.sum_insert hi, Finset.sum_insert hi, evalAt_add, ih]

/-- The exponent vector of the `t`-th term of `P_N`. -/
def kv (x : ℕ → ℤ) (a : ℤ) (N t : ℕ) : ℤ × ℤ × ℤ := ((t : ℤ), x t, srcExp x a N t)

theorem evalAt_liftP (x : ℕ → ℤ) (a : ℤ) (N : ℕ) (ω : Tor) :
    evalAt (liftP x a N) ω = ∑ t ∈ Finset.range N, chr (kv x a N t) ω := by
  unfold liftP
  rw [evalAt_sum]
  simp [evalAt_mono, kv]

/-- Parseval for a finite family of characters: `∫ |∑ χ_{κ i}|²` counts the coincident pairs. -/
theorem parseval {ι : Type} (s : Finset ι) (κ : ι → ℤ × ℤ × ℤ) :
    ∫ ω, ‖∑ i ∈ s, chr (κ i) ω‖ ^ 2 ∂torusMeasure =
      (((s ×ˢ s).filter fun p => κ p.1 = κ p.2).card : ℝ) := by
  have h1 : ∀ ω : Tor, (((‖∑ i ∈ s, chr (κ i) ω‖ ^ 2 : ℝ)) : ℂ) =
      ∑ p ∈ s ×ˢ s, chr (κ p.1 - κ p.2) ω := by
    intro ω
    rw [← Complex.normSq_eq_norm_sq, ← Complex.mul_conj, Finset.sum_product, map_sum, Finset.sum_mul_sum]
    apply Finset.sum_congr rfl
    intro i _
    apply Finset.sum_congr rfl
    intro j _
    rw [sub_eq_add_neg, chr_add, chr_neg]
  have h2 : (((∫ ω, ‖∑ i ∈ s, chr (κ i) ω‖ ^ 2 ∂torusMeasure : ℝ)) : ℂ) =
      (((s ×ˢ s).filter fun p => κ p.1 = κ p.2).card : ℂ) := by
    rw [← integral_complex_ofReal]
    simp_rw [h1]
    rw [integral_finsetSum _ (fun p _ => integrable_chr _)]
    simp_rw [integral_chr, sub_eq_zero]
    rw [Finset.sum_boole]
  exact_mod_cast h2

theorem kv_injective (x : ℕ → ℤ) (a : ℤ) (N : ℕ) : Function.Injective (kv x a N) := by
  intro t t' h
  have := congrArg Prod.fst h
  simpa [kv] using this

theorem second_moment (x : ℕ → ℤ) (a : ℤ) (N : ℕ) :
    ∫ ω, ‖evalAt (liftP x a N) ω‖ ^ 2 ∂torusMeasure = N := by
  simp_rw [evalAt_liftP]
  rw [parseval (Finset.range N) (kv x a N)]
  have : ((Finset.range N ×ˢ Finset.range N).filter fun p => kv x a N p.1 = kv x a N p.2) =
      (Finset.range N).image fun t => (t, t) := by
    ext ⟨p, q⟩
    simp only [Finset.mem_filter, Finset.mem_product, Finset.mem_image, Prod.mk.injEq]
    constructor
    · rintro ⟨⟨hp, _⟩, h⟩
      exact ⟨p, hp, rfl, (kv_injective x a N h)⟩
    · rintro ⟨t, ht, rfl, rfl⟩
      exact ⟨⟨ht, ht⟩, rfl⟩
  rw [this, Finset.card_image_of_injective _ (fun t t' h => (Prod.mk.inj h).1)]
  simp

end Moments

end Collatz.L4805

namespace Collatz.L4805

section FourthMoment

theorem core_valuation (x : ℕ → ℤ) {a : ℤ} (ha : Odd a) {N u v w z : ℕ}
    (hv : v < u) (hw : w < u) (hz : z < u) (hu : u < N)
    (h : srcExp x a N u + srcExp x a N v = srcExp x a N w + srcExp x a N z) : False := by
  have hdvd : ∀ t, t < u → (2 : ℤ) ^ (N - u + 1) ∣ srcExp x a N t := by
    intro t ht
    unfold srcExp
    exact Dvd.dvd.mul_right (pow_dvd_pow 2 (by omega)) _
  have h1 : (2 : ℤ) ^ (N - u + 1) ∣ srcExp x a N u := by
    have : srcExp x a N u = srcExp x a N w + srcExp x a N z - srcExp x a N v := by linarith
    rw [this]
    exact dvd_sub (dvd_add (hdvd w hw) (hdvd z hz)) (hdvd v hv)
  unfold srcExp at h1
  rw [pow_succ, mul_dvd_mul_iff_left (by positivity)] at h1
  have hodd : Odd (a ^ oddCount x u) := ha.pow
  have : (2 : ℤ) ∣ a ^ oddCount x u := h1
  exact absurd (even_iff_two_dvd.mpr this) (Int.not_even_iff_odd.mpr hodd)

theorem quad (x : ℕ → ℤ) {a : ℤ} (ha : Odd a) {N t1 t2 t3 t4 : ℕ}
    (h1 : t1 < N) (h2 : t2 < N) (h3 : t3 < N) (h4 : t4 < N)
    (h : kv x a N t1 + kv x a N t2 = kv x a N t3 + kv x a N t4) :
    (t1 = t3 ∧ t2 = t4) ∨ (t1 = t4 ∧ t2 = t3) := by
  have hs : (t1 : ℤ) + t2 = t3 + t4 := by
    have := congrArg Prod.fst h
    simpa [kv] using this
  have hA : srcExp x a N t1 + srcExp x a N t2 = srcExp x a N t3 + srcExp x a N t4 := by
    have := congrArg (fun p => p.2.2) h
    simpa [kv] using this
  by_contra hcon
  have hcases : (t2 < t1 ∧ t3 < t1 ∧ t4 < t1) ∨ (t1 < t2 ∧ t3 < t2 ∧ t4 < t2) ∨
      (t1 < t3 ∧ t2 < t3 ∧ t4 < t3) ∨ (t1 < t4 ∧ t2 < t4 ∧ t3 < t4) := by omega
  rcases hcases with ⟨a1, a2, a3⟩ | ⟨a1, a2, a3⟩ | ⟨a1, a2, a3⟩ | ⟨a1, a2, a3⟩
  · exact core_valuation x ha a1 a2 a3 h1 hA
  · exact core_valuation x ha a1 a2 a3 h2 (by linarith)
  · exact core_valuation x ha a3 a1 a2 h3 (by linarith)
  · exact core_valuation x ha a3 a1 a2 h4 (by linarith)

theorem fourth_moment (x : ℕ → ℤ) {a : ℤ} (ha : Odd a) (N : ℕ) :
    ∫ ω, ‖evalAt (liftP x a N) ω‖ ^ 4 ∂torusMeasure = 2 * (N : ℝ) ^ 2 - N := by
  have hF : ∀ ω : Tor, ‖evalAt (liftP x a N) ω‖ ^ 4 =
      ‖∑ p ∈ Finset.range N ×ˢ Finset.range N,
        chr (kv x a N p.1 + kv x a N p.2) ω‖ ^ 2 := by
    intro ω
    have : (∑ p ∈ Finset.range N ×ˢ Finset.range N, chr (kv x a N p.1 + kv x a N p.2) ω) =
        (∑ t ∈ Finset.range N, chr (kv x a N t) ω) ^ 2 := by
      rw [sq, Finset.sum_mul_sum, Finset.sum_product]
      simp_rw [chr_add]
    rw [this, evalAt_liftP, norm_pow]
    ring
  simp_rw [hF]
  rw [parseval (Finset.range N ×ˢ Finset.range N) (fun p => kv x a N p.1 + kv x a N p.2)]
  set S := Finset.range N ×ˢ Finset.range N with hS
  have hcount : ∀ p ∈ S, (S.filter fun q => kv x a N q.1 + kv x a N q.2 =
      kv x a N p.1 + kv x a N p.2).card = if p.1 = p.2 then 1 else 2 := by
    rintro ⟨p1, p2⟩ hp
    have hp' := Finset.mem_product.mp hp
    have hp1 := Finset.mem_range.mp hp'.1
    have hp2 := Finset.mem_range.mp hp'.2
    have : S.filter (fun q => kv x a N q.1 + kv x a N q.2 =
        kv x a N (p1, p2).1 + kv x a N (p1, p2).2) = {(p1, p2), (p2, p1)} := by
      ext ⟨q1, q2⟩
      simp only [Finset.mem_filter, hS, Finset.mem_product, Finset.mem_range,
        Finset.mem_insert, Finset.mem_singleton, Prod.mk.injEq]
      constructor
      · rintro ⟨⟨hq1, hq2⟩, hq⟩
        rcases quad x ha hq1 hq2 hp1 hp2 hq with ⟨e1, e2⟩ | ⟨e1, e2⟩
        · exact Or.inl ⟨e1, e2⟩
        · exact Or.inr ⟨e1, e2⟩
      · rintro (⟨e1, e2⟩ | ⟨e1, e2⟩)
        · subst e1 e2; exact ⟨⟨hp1, hp2⟩, rfl⟩
        · subst e1 e2; exact ⟨⟨hp2, hp1⟩, add_comm _ _⟩
    rw [this]
    by_cases hpp : p1 = p2
    · subst hpp; simp
    · rw [Finset.card_pair (by simpa [Prod.ext_iff, eq_comm] using hpp)]
      simp [hpp]
  have hsum : ∀ p ∈ S, (∑ q ∈ S, if kv x a N p.1 + kv x a N p.2 =
      kv x a N q.1 + kv x a N q.2 then 1 else 0) = if p.1 = p.2 then 1 else 2 := by
    intro p hp
    rw [← hcount p hp, Finset.card_filter]
    apply Finset.sum_congr rfl
    intro q _
    simp only [eq_comm]
  have hdiag : (∑ p ∈ S, if p.1 = p.2 then 1 else 0) = N := by
    rw [← Finset.card_filter]
    have : S.filter (fun p => p.1 = p.2) = (Finset.range N).image fun t => (t, t) := by
      ext ⟨p, q⟩
      simp only [hS, Finset.mem_filter, Finset.mem_product, Finset.mem_range,
        Finset.mem_image, Prod.mk.injEq]
      constructor
      · rintro ⟨⟨hp, _⟩, rfl⟩
        exact ⟨p, hp, rfl, rfl⟩
      · rintro ⟨t, ht, rfl, rfl⟩
        exact ⟨⟨ht, ht⟩, rfl⟩
    rw [this, Finset.card_image_of_injective _ (fun t t' h => (Prod.mk.inj h).1)]
    simp
  have htot : (∑ p ∈ S, if p.1 = p.2 then 1 else 2) +
      (∑ p ∈ S, if p.1 = p.2 then 1 else 0) = 2 * N * N := by
    rw [← Finset.sum_add_distrib]
    have : ∀ p ∈ S, ((if p.1 = p.2 then 1 else 2) + (if p.1 = p.2 then 1 else 0)) = 2 := by
      intro p _
      split_ifs <;> rfl
    rw [Finset.sum_congr rfl this]
    simp [hS, Finset.card_product]
    ring
  rw [hdiag] at htot
  rw [Finset.card_filter, Finset.sum_product]
  simp only []
  rw [Finset.sum_congr rfl hsum]
  have : ((∑ p ∈ S, if p.1 = p.2 then 1 else 2 : ℕ) : ℝ) = 2 * (N : ℝ) ^ 2 - N := by
    have h := congrArg (Nat.cast : ℕ → ℝ) htot
    rw [Nat.cast_add, Nat.cast_mul, Nat.cast_mul, Nat.cast_ofNat] at h
    linarith
  exact_mod_cast this

end FourthMoment

end Collatz.L4805

namespace Collatz.L4805

section RealEstimates

theorem one_le_mul_cos {x : ℝ} (hx : |x| ≤ 1 / 2) : 1 ≤ (1 + x ^ 2) * Real.cos x := by
  have hb := Real.cos_bound (x := x) (by linarith)
  have hx2 : x ^ 2 ≤ 1 / 4 := by
    have := sq_abs x
    nlinarith [abs_nonneg x]
  have h4 : |x| ^ 4 = (x ^ 2) ^ 2 := by
    rw [show (4 : ℕ) = 2 * 2 from rfl, pow_mul, sq_abs]
  rw [h4] at hb
  have hlow := (abs_le.mp hb).1
  have hu0 : 0 ≤ x ^ 2 := sq_nonneg x
  nlinarith [mul_nonneg hu0 hu0, mul_nonneg hu0 (sub_nonneg.mpr hx2)]

theorem abs_cos_sub_exp_le {x : ℝ} (hx : |x| ≤ 1) :
    |Real.cos x - Real.exp (-(x ^ 2) / 2)| ≤ x ^ 4 := by
  have hb := Real.cos_bound hx
  have h4 : |x| ^ 4 = x ^ 4 := by
    rw [show (4 : ℕ) = 2 * 2 from rfl, pow_mul, sq_abs, pow_mul]
  rw [h4] at hb
  have hx2 : x ^ 2 ≤ 1 := by
    have := sq_abs x
    nlinarith [abs_nonneg x]
  have he := Real.abs_exp_sub_one_sub_id_le (x := -(x ^ 2) / 2) (by
    rw [abs_le]; constructor <;> nlinarith [sq_nonneg x])
  have h5 : (-(x ^ 2) / 2) ^ 2 = x ^ 4 / 4 := by ring
  rw [h5] at he
  have e1 : Real.cos x - Real.exp (-(x ^ 2) / 2) =
      (Real.cos x - (1 - x ^ 2 / 2)) - (Real.exp (-(x ^ 2) / 2) - 1 - (-(x ^ 2) / 2)) := by ring
  rw [e1]
  calc _ ≤ |Real.cos x - (1 - x ^ 2 / 2)| + |Real.exp (-(x ^ 2) / 2) - 1 - (-(x ^ 2) / 2)| :=
        abs_sub _ _
    _ ≤ x ^ 4 * (5 / 96) + x ^ 4 / 4 := add_le_add hb he
    _ ≤ x ^ 4 := by nlinarith [pow_nonneg (sq_nonneg x) 2, show x ^ 4 = (x ^ 2) ^ 2 by ring]

theorem abs_prod_sub_prod_le {ι : Type} (s : Finset ι) (f g : ι → ℝ)
    (hf0 : ∀ i, 0 ≤ f i) (hf1 : ∀ i, f i ≤ 1) (hg0 : ∀ i, 0 ≤ g i) (hg1 : ∀ i, g i ≤ 1) :
    |∏ i ∈ s, f i - ∏ i ∈ s, g i| ≤ ∑ i ∈ s, |f i - g i| := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | insert j s hj ih =>
    rw [Finset.prod_insert hj, Finset.prod_insert hj, Finset.sum_insert hj]
    have hPf0 : 0 ≤ ∏ i ∈ s, f i := Finset.prod_nonneg fun i _ => hf0 i
    have hPg0 : 0 ≤ ∏ i ∈ s, g i := Finset.prod_nonneg fun i _ => hg0 i
    have hPf1 : ∏ i ∈ s, f i ≤ 1 := Finset.prod_le_one₀ (fun i _ => hf0 i) fun i _ => hf1 i
    have e : f j * ∏ i ∈ s, f i - g j * ∏ i ∈ s, g i =
        (f j - g j) * ∏ i ∈ s, f i + g j * (∏ i ∈ s, f i - ∏ i ∈ s, g i) := by ring
    rw [e]
    calc _ ≤ |(f j - g j) * ∏ i ∈ s, f i| + |g j * (∏ i ∈ s, f i - ∏ i ∈ s, g i)| :=
          abs_add_le _ _
      _ ≤ |f j - g j| + |∏ i ∈ s, f i - ∏ i ∈ s, g i| := by
          apply add_le_add
          · rw [abs_mul, abs_of_nonneg hPf0]
            exact mul_le_of_le_one_right (abs_nonneg _) hPf1
          · rw [abs_mul, abs_of_nonneg (hg0 j)]
            exact mul_le_of_le_one_left (abs_nonneg _) (hg1 j)
      _ ≤ _ := by linarith

theorem abs_exp_sub_one_le_mul {x : ℝ} : |Real.exp x - 1| ≤ |x| * Real.exp |x| := by
  rcases le_total 0 x with hx | hx
  · rw [abs_of_nonneg hx]
    have h1 := Real.add_one_le_exp (-x)
    have h2 : 1 ≤ Real.exp x := Real.one_le_exp hx
    have h3 : Real.exp x * Real.exp (-x) = 1 := by rw [← Real.exp_add]; simp
    rw [abs_of_nonneg (by linarith)]
    nlinarith [Real.exp_pos x]
  · rw [abs_of_nonpos hx]
    have h1 := Real.add_one_le_exp x
    have h2 : Real.exp x ≤ 1 := Real.exp_le_one_iff.mpr hx
    rw [abs_of_nonpos (by linarith)]
    have : 1 ≤ Real.exp (-x) := Real.one_le_exp (by linarith)
    nlinarith

end RealEstimates

end Collatz.L4805

namespace Collatz.L4805

section Martingale

instance instIsAddRightInvariantTorusL4805 : torusMeasure.IsAddRightInvariant := by
  unfold torusMeasure
  have h2 : ((haarAddCircle : Measure UnitAddCircle).prod
      (haarAddCircle : Measure UnitAddCircle)).IsAddRightInvariant := inferInstance
  exact MeasureTheory.Measure.prod.instIsAddRightInvariant

theorem fourier_point_add (n : ℤ) (x y : UnitAddCircle) :
    fourier n (x + y) = fourier n x * fourier n y := by
  simp only [fourier_apply, smul_add, AddCircle.toCircle_add, Circle.coe_mul]

theorem fourier_dyadic_one (m : ℕ) (j : ℤ) :
    fourier ((2 : ℤ) ^ m * j) (((1 / (2 : ℝ) ^ m : ℝ)) : UnitAddCircle) = 1 := by
  rw [fourier_coe_apply]
  have h2 : ((2 : ℝ) ^ m) ≠ 0 := by positivity
  have : (2 * (Real.pi : ℂ) * Complex.I * (((2 : ℤ) ^ m * j : ℤ) : ℂ) * ((1 / (2 : ℝ) ^ m : ℝ) : ℂ)
      / ((1 : ℝ) : ℂ)) = (j : ℂ) * (2 * Real.pi * Complex.I) := by
    push_cast
    field_simp
  rw [this]
  exact Complex.exp_int_mul_two_pi_mul_I j

theorem fourier_dyadic_neg (m : ℕ) (b : ℤ) (hb : Odd b) :
    fourier ((2 : ℤ) ^ m * b) (((1 / (2 : ℝ) ^ (m + 1) : ℝ)) : UnitAddCircle) = -1 := by
  rw [fourier_coe_apply]
  have h2 : ((2 : ℝ) ^ m) ≠ 0 := by positivity
  have : (2 * (Real.pi : ℂ) * Complex.I * (((2 : ℤ) ^ m * b : ℤ) : ℂ) *
      ((1 / (2 : ℝ) ^ (m + 1) : ℝ) : ℂ) / ((1 : ℝ) : ℂ)) = (b : ℂ) * (Real.pi * Complex.I) := by
    push_cast
    field_simp
    ring
  rw [this, Complex.exp_int_mul, Complex.exp_pi_mul_I, hb.neg_one_zpow]

/-- Translation of the third coordinate. -/
def sh (r : ℝ) : Tor := (0, 0, (r : UnitAddCircle))

theorem chr_sh (k : ℤ × ℤ × ℤ) (r : ℝ) (ω : Tor) :
    chr k (ω + sh r) = chr k ω * fourier k.2.2 (r : UnitAddCircle) := by
  unfold chr sh
  simp only [Prod.fst_add, Prod.snd_add, add_zero]
  rw [fourier_point_add]
  ring

end Martingale

end Collatz.L4805

namespace Collatz.L4805

section Martingale2

theorem integrable_of_continuous {E : Type} [NormedAddCommGroup E] (f : Tor → E)
    (hf : Continuous f) : Integrable f torusMeasure :=
  hf.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace f)

theorem integral_shift (f : Tor → ℂ) (r : ℝ) :
    ∫ ω, f (ω + sh r) ∂torusMeasure = ∫ ω, f ω ∂torusMeasure :=
  integral_add_right_eq_self f (sh r)

/-- The real part of the `t`-th term. -/
noncomputable def yv (x : ℕ → ℤ) (a : ℤ) (N t : ℕ) (ω : Tor) : ℝ := (chr (kv x a N t) ω).re

theorem abs_yv_le (x : ℕ → ℤ) (a : ℤ) (N t : ℕ) (ω : Tor) : |yv x a N t ω| ≤ 1 := by
  unfold yv
  calc |(chr (kv x a N t) ω).re| ≤ ‖chr (kv x a N t) ω‖ := Complex.abs_re_le_norm _
    _ = 1 := norm_chr _ _

theorem yv_continuous (x : ℕ → ℤ) (a : ℤ) (N t : ℕ) : Continuous (yv x a N t) :=
  Complex.continuous_re.comp (chr_continuous _)

theorem cos_pos_of_abs_le {z : ℝ} (hz : |z| ≤ 1 / 2) : 0 < Real.cos z := by
  have h := one_le_mul_cos hz
  by_contra hneg
  push Not at hneg
  nlinarith [sq_nonneg z]

/-- The martingale factor at time `t`. -/
noncomputable def Phi (x : ℕ → ℤ) (a : ℤ) (N : ℕ) (lam : ℝ) (t : ℕ) (ω : Tor) : ℂ :=
  Complex.exp (((lam * yv x a N t ω : ℝ) : ℂ) * Complex.I) /
    ((Real.cos (lam * yv x a N t ω) : ℝ) : ℂ)

/-- The factor at time `t` with the sign of the increment reversed. -/
noncomputable def Phi' (x : ℕ → ℤ) (a : ℤ) (N : ℕ) (lam : ℝ) (t : ℕ) (ω : Tor) : ℂ :=
  Complex.exp (-((lam * yv x a N t ω : ℝ) : ℂ) * Complex.I) /
    ((Real.cos (lam * yv x a N t ω) : ℝ) : ℂ)

theorem abs_lam_yv_le {lam : ℝ} (hlam : |lam| ≤ 1 / 2) (x : ℕ → ℤ) (a : ℤ) (N t : ℕ)
    (ω : Tor) : |lam * yv x a N t ω| ≤ 1 / 2 := by
  rw [abs_mul]
  calc |lam| * |yv x a N t ω| ≤ 1 / 2 * 1 :=
        mul_le_mul hlam (abs_yv_le x a N t ω) (abs_nonneg _) (by norm_num)
    _ = 1 / 2 := by norm_num

theorem cos_ne_zero_lam {lam : ℝ} (hlam : |lam| ≤ 1 / 2) (x : ℕ → ℤ) (a : ℤ) (N t : ℕ)
    (ω : Tor) : ((Real.cos (lam * yv x a N t ω) : ℝ) : ℂ) ≠ 0 := by
  exact_mod_cast (cos_pos_of_abs_le (abs_lam_yv_le hlam x a N t ω)).ne'

theorem Phi_continuous {lam : ℝ} (hlam : |lam| ≤ 1 / 2) (x : ℕ → ℤ) (a : ℤ) (N t : ℕ) :
    Continuous (Phi x a N lam t) := by
  unfold Phi
  have hy := yv_continuous x a N t
  refine Continuous.div (by fun_prop) (by fun_prop) fun ω => cos_ne_zero_lam hlam x a N t ω

theorem Phi'_continuous {lam : ℝ} (hlam : |lam| ≤ 1 / 2) (x : ℕ → ℤ) (a : ℤ) (N t : ℕ) :
    Continuous (Phi' x a N lam t) := by
  unfold Phi'
  have hy := yv_continuous x a N t
  refine Continuous.div (by fun_prop) (by fun_prop) fun ω => cos_ne_zero_lam hlam x a N t ω

theorem Phi_add_Phi' {lam : ℝ} (hlam : |lam| ≤ 1 / 2) (x : ℕ → ℤ) (a : ℤ) (N t : ℕ)
    (ω : Tor) : Phi x a N lam t ω + Phi' x a N lam t ω = 2 := by
  unfold Phi Phi'
  rw [← add_div, div_eq_iff (cos_ne_zero_lam hlam x a N t ω)]
  rw [Complex.ofReal_cos, Complex.two_cos]

end Martingale2

end Collatz.L4805

namespace Collatz.L4805

section Martingale3

theorem oddCount_odd {a : ℤ} (ha : Odd a) (x : ℕ → ℤ) (t : ℕ) : Odd (a ^ oddCount x t) :=
  ha.pow

theorem chr_kv_shift_lt (x : ℕ → ℤ) {a : ℤ} {N k t : ℕ} (_hN : k < N) (ht : t < k) (ω : Tor) :
    chr (kv x a N t) (ω + sh (1 / (2 : ℝ) ^ (N - k + 1))) = chr (kv x a N t) ω := by
  rw [chr_sh]
  have : (kv x a N t).2.2 = (2 : ℤ) ^ (N - k + 1) * (2 ^ (k - t - 1) * a ^ oddCount x t) := by
    show srcExp x a N t = _
    unfold srcExp
    have : N - t = (N - k + 1) + (k - t - 1) := by omega
    rw [this, pow_add]; ring
  rw [this, fourier_dyadic_one, mul_one]

theorem chr_kv_shift_eq (x : ℕ → ℤ) {a : ℤ} (ha : Odd a) {N k : ℕ} (hN : k < N) (ω : Tor) :
    chr (kv x a N k) (ω + sh (1 / (2 : ℝ) ^ (N - k + 1))) = - chr (kv x a N k) ω := by
  rw [chr_sh]
  have : (kv x a N k).2.2 = (2 : ℤ) ^ (N - k) * a ^ oddCount x k := rfl
  rw [this, fourier_dyadic_neg _ _ (oddCount_odd ha x k)]
  ring

theorem yv_shift_lt (x : ℕ → ℤ) {a : ℤ} {N k t : ℕ} (hN : k < N) (ht : t < k) (ω : Tor) :
    yv x a N t (ω + sh (1 / (2 : ℝ) ^ (N - k + 1))) = yv x a N t ω := by
  unfold yv
  rw [chr_kv_shift_lt x hN ht]

theorem yv_shift_eq (x : ℕ → ℤ) {a : ℤ} (ha : Odd a) {N k : ℕ} (hN : k < N) (ω : Tor) :
    yv x a N k (ω + sh (1 / (2 : ℝ) ^ (N - k + 1))) = - yv x a N k ω := by
  unfold yv
  rw [chr_kv_shift_eq x ha hN, Complex.neg_re]

theorem integral_prodPhi (x : ℕ → ℤ) {a : ℤ} (ha : Odd a) (N : ℕ) {lam : ℝ}
    (hlam : |lam| ≤ 1 / 2) :
    ∀ k, k ≤ N → ∫ ω, ∏ t ∈ Finset.range k, Phi x a N lam t ω ∂torusMeasure = 1 := by
  intro k
  induction k with
  | zero => intro _; simp
  | succ k ih =>
    intro hk
    have hkN : k < N := hk
    have ih' := ih hkN.le
    set η : ℝ := 1 / (2 : ℝ) ^ (N - k + 1) with hη
    have hcont : ∀ k', Continuous fun ω => ∏ t ∈ Finset.range k', Phi x a N lam t ω :=
      fun k' => continuous_finsetProd _ fun t _ => Phi_continuous hlam x a N t
    -- the shifted product
    have hshift : ∀ ω, ∏ t ∈ Finset.range (k + 1), Phi x a N lam t (ω + sh η) =
        (∏ t ∈ Finset.range k, Phi x a N lam t ω) * Phi' x a N lam k ω := by
      intro ω
      rw [Finset.prod_range_succ]
      congr 1
      · apply Finset.prod_congr rfl
        intro t ht
        unfold Phi
        rw [yv_shift_lt x hkN (Finset.mem_range.mp ht)]
      · unfold Phi Phi'
        rw [yv_shift_eq x ha hkN, mul_neg, Real.cos_neg]
        push_cast
        ring_nf
    have h1 : ∫ ω, ∏ t ∈ Finset.range (k + 1), Phi x a N lam t ω ∂torusMeasure =
        ∫ ω, (∏ t ∈ Finset.range k, Phi x a N lam t ω) * Phi' x a N lam k ω ∂torusMeasure := by
      rw [← integral_shift _ η]
      simp_rw [hshift]
    have hint1 : Integrable (fun ω => ∏ t ∈ Finset.range (k + 1), Phi x a N lam t ω)
        torusMeasure := integrable_of_continuous _ (hcont (k + 1))
    have hint2 : Integrable (fun ω => (∏ t ∈ Finset.range k, Phi x a N lam t ω) *
        Phi' x a N lam k ω) torusMeasure :=
      integrable_of_continuous _ ((hcont k).mul (Phi'_continuous hlam x a N k))
    have h2 : ∫ ω, ∏ t ∈ Finset.range (k + 1), Phi x a N lam t ω ∂torusMeasure +
        ∫ ω, (∏ t ∈ Finset.range k, Phi x a N lam t ω) * Phi' x a N lam k ω ∂torusMeasure =
        ∫ ω, 2 * ∏ t ∈ Finset.range k, Phi x a N lam t ω ∂torusMeasure := by
      rw [← integral_add hint1 hint2]
      apply integral_congr_ae
      refine Filter.Eventually.of_forall fun ω => ?_
      simp only []
      rw [Finset.prod_range_succ, ← mul_add, Phi_add_Phi' hlam]
      ring
    rw [integral_const_mul, ih'] at h2
    rw [← h1] at h2
    linear_combination h2 / 2

end Martingale3

end Collatz.L4805

namespace Collatz.L4805

section CharFun

theorem yv_sq (x : ℕ → ℤ) (a : ℤ) (N t : ℕ) (ω : Tor) :
    yv x a N t ω ^ 2 = 1 / 2 + (chr (kv x a N t + kv x a N t) ω).re / 2 := by
  have h1 : ‖chr (kv x a N t) ω‖ = 1 := norm_chr _ _
  have h2 : (chr (kv x a N t) ω).re ^ 2 + (chr (kv x a N t) ω).im ^ 2 = 1 := by
    have := Complex.sq_norm (chr (kv x a N t) ω)
    rw [h1, Complex.normSq_apply] at this
    nlinarith
  rw [chr_add, Complex.mul_re]
  unfold yv
  nlinarith

theorem re_evalAt_liftP (x : ℕ → ℤ) (a : ℤ) (N : ℕ) (ω : Tor) :
    (evalAt (liftP x a N) ω).re = ∑ t ∈ Finset.range N, yv x a N t ω := by
  rw [evalAt_liftP, Complex.re_sum]
  rfl

theorem exp_eq_prod_Phi_mul {lam : ℝ} (hlam : |lam| ≤ 1 / 2) (x : ℕ → ℤ) (a : ℤ) (N : ℕ)
    (ω : Tor) :
    Complex.exp (((lam * (evalAt (liftP x a N) ω).re : ℝ) : ℂ) * Complex.I) =
      (∏ t ∈ Finset.range N, Phi x a N lam t ω) *
        ((∏ t ∈ Finset.range N, Real.cos (lam * yv x a N t ω) : ℝ) : ℂ) := by
  rw [re_evalAt_liftP, Finset.mul_sum, Complex.ofReal_sum, Finset.sum_mul, Complex.exp_sum,
    Complex.ofReal_prod, ← Finset.prod_mul_distrib]
  apply Finset.prod_congr rfl
  intro t _
  unfold Phi
  rw [div_mul_cancel₀ _ (cos_ne_zero_lam hlam x a N t ω)]

theorem norm_prodPhi_le {lam : ℝ} (hlam : |lam| ≤ 1 / 2) (x : ℕ → ℤ) (a : ℤ) (N : ℕ)
    (ω : Tor) : ‖∏ t ∈ Finset.range N, Phi x a N lam t ω‖ ≤ Real.exp (lam ^ 2 * N) := by
  rw [norm_prod]
  have hb : ∀ t ∈ Finset.range N, ‖Phi x a N lam t ω‖ ≤ 1 + lam ^ 2 := by
    intro t _
    unfold Phi
    rw [norm_div, Complex.norm_exp_ofReal_mul_I, Complex.norm_real, Real.norm_eq_abs,
      abs_of_pos (cos_pos_of_abs_le (abs_lam_yv_le hlam x a N t ω)), div_le_iff₀
      (cos_pos_of_abs_le (abs_lam_yv_le hlam x a N t ω))]
    have h := one_le_mul_cos (abs_lam_yv_le hlam x a N t ω)
    have hy : (lam * yv x a N t ω) ^ 2 ≤ lam ^ 2 := by
      rw [mul_pow]
      have : yv x a N t ω ^ 2 ≤ 1 := by
        have := abs_yv_le x a N t ω
        nlinarith [abs_nonneg (yv x a N t ω), sq_abs (yv x a N t ω)]
      nlinarith [sq_nonneg lam]
    have hc := cos_pos_of_abs_le (abs_lam_yv_le hlam x a N t ω)
    nlinarith
  calc ∏ t ∈ Finset.range N, ‖Phi x a N lam t ω‖ ≤ ∏ t ∈ Finset.range N, (1 + lam ^ 2) :=
        Finset.prod_le_prod₀ (fun _ _ => norm_nonneg _) hb
    _ = (1 + lam ^ 2) ^ N := by simp
    _ ≤ Real.exp (lam ^ 2) ^ N := by
        gcongr
        linarith [Real.add_one_le_exp (lam ^ 2)]
    _ = Real.exp (lam ^ 2 * N) := by rw [← Real.exp_nat_mul]; ring_nf

end CharFun

end Collatz.L4805

namespace Collatz.L4805

section CharFun2

/-- `S = ∑ z_t²`. -/
noncomputable def Ssq (x : ℕ → ℤ) (a : ℤ) (N : ℕ) (ω : Tor) : ℂ :=
  ∑ t ∈ Finset.range N, chr (kv x a N t + kv x a N t) ω

theorem sum_yv_sq (x : ℕ → ℤ) (a : ℤ) (N : ℕ) (ω : Tor) :
    ∑ t ∈ Finset.range N, yv x a N t ω ^ 2 = N / 2 + (Ssq x a N ω).re / 2 := by
  simp_rw [yv_sq]
  rw [Finset.sum_add_distrib, Ssq, Complex.re_sum]
  simp [Finset.sum_div]
  ring

theorem abs_re_Ssq_le (x : ℕ → ℤ) (a : ℤ) (N : ℕ) (ω : Tor) : |(Ssq x a N ω).re| ≤ N := by
  unfold Ssq
  rw [Complex.re_sum]
  calc |∑ t ∈ Finset.range N, (chr (kv x a N t + kv x a N t) ω).re|
      ≤ ∑ t ∈ Finset.range N, |(chr (kv x a N t + kv x a N t) ω).re| :=
        Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ t ∈ Finset.range N, (1 : ℝ) := by
        apply Finset.sum_le_sum
        intro t _
        calc |(chr (kv x a N t + kv x a N t) ω).re| ≤ ‖chr (kv x a N t + kv x a N t) ω‖ :=
              Complex.abs_re_le_norm _
          _ = 1 := norm_chr _ _
    _ = N := by simp

theorem D_close {lam : ℝ} (hlam : |lam| ≤ 1 / 2) (x : ℕ → ℤ) (a : ℤ) (N : ℕ) (ω : Tor) :
    |(∏ t ∈ Finset.range N, Real.cos (lam * yv x a N t ω)) - Real.exp (-(lam ^ 2 * N) / 4)| ≤
      lam ^ 4 * N + lam ^ 2 * ‖Ssq x a N ω‖ / 4 := by
  set f : ℕ → ℝ := fun t => Real.cos (lam * yv x a N t ω) with hf
  set g : ℕ → ℝ := fun t => Real.exp (-((lam * yv x a N t ω) ^ 2) / 2) with hg
  have hf0 : ∀ t, 0 ≤ f t := fun t => (cos_pos_of_abs_le (abs_lam_yv_le hlam x a N t ω)).le
  have hf1 : ∀ t, f t ≤ 1 := fun t => Real.cos_le_one _
  have hg0 : ∀ t, 0 ≤ g t := fun t => (Real.exp_pos _).le
  have hg1 : ∀ t, g t ≤ 1 := fun t => by
    rw [hg]; simp only []
    rw [Real.exp_le_one_iff]
    have : 0 ≤ (lam * yv x a N t ω) ^ 2 := sq_nonneg _
    linarith
  have h1 := abs_prod_sub_prod_le (Finset.range N) f g hf0 hf1 hg0 hg1
  have h2 : ∑ t ∈ Finset.range N, |f t - g t| ≤ lam ^ 4 * N := by
    calc ∑ t ∈ Finset.range N, |f t - g t| ≤ ∑ t ∈ Finset.range N, lam ^ 4 := by
          apply Finset.sum_le_sum
          intro t _
          have := abs_cos_sub_exp_le (x := lam * yv x a N t ω)
            (by linarith [abs_lam_yv_le hlam x a N t ω])
          refine this.trans ?_
          rw [mul_pow]
          have hy : yv x a N t ω ^ 4 ≤ 1 := by
            have h := abs_yv_le x a N t ω
            have : |yv x a N t ω| ^ 4 ≤ 1 := pow_le_one₀ (abs_nonneg _) h
            rwa [show (4 : ℕ) = 2 * 2 from rfl, pow_mul, sq_abs, ← pow_mul] at this
          have hl : 0 ≤ lam ^ 4 := by positivity
          nlinarith
      _ = lam ^ 4 * N := by simp [mul_comm]
  have h3 : ∏ t ∈ Finset.range N, g t = Real.exp (-(lam ^ 2 * N) / 4 - lam ^ 2 * (Ssq x a N ω).re / 4) := by
    rw [hg, ← Real.exp_sum]
    congr 1
    have : ∑ t ∈ Finset.range N, (-((lam * yv x a N t ω) ^ 2) / 2) =
        -(lam ^ 2 / 2) * ∑ t ∈ Finset.range N, yv x a N t ω ^ 2 := by
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro t _
      ring
    rw [this, sum_yv_sq]
    ring
  set s : ℝ := lam ^ 2 * (Ssq x a N ω).re / 4 with hs
  have hsle : |s| ≤ lam ^ 2 * ‖Ssq x a N ω‖ / 4 := by
    rw [hs, abs_div, abs_mul, abs_of_nonneg (sq_nonneg lam)]
    have : |(Ssq x a N ω).re| ≤ ‖Ssq x a N ω‖ := Complex.abs_re_le_norm _
    have hl : 0 ≤ lam ^ 2 := sq_nonneg _
    rw [abs_of_pos (by norm_num : (0 : ℝ) < 4)]
    gcongr
  have hsN : |s| ≤ lam ^ 2 * N / 4 := by
    rw [hs, abs_div, abs_mul, abs_of_nonneg (sq_nonneg lam)]
    have := abs_re_Ssq_le x a N ω
    rw [abs_of_pos (by norm_num : (0 : ℝ) < 4)]
    gcongr
  have h4 : |Real.exp (-(lam ^ 2 * N) / 4 - s) - Real.exp (-(lam ^ 2 * N) / 4)| ≤ |s| := by
    have e : Real.exp (-(lam ^ 2 * N) / 4 - s) - Real.exp (-(lam ^ 2 * N) / 4) =
        Real.exp (-(lam ^ 2 * N) / 4) * (Real.exp (-s) - 1) := by
      have : -(lam ^ 2 * N) / 4 - s = -(lam ^ 2 * N) / 4 + (-s) := by ring
      rw [this, Real.exp_add]; ring
    rw [e, abs_mul, abs_of_pos (Real.exp_pos _)]
    have h5 := abs_exp_sub_one_le_mul (x := -s)
    rw [abs_neg] at h5
    calc Real.exp (-(lam ^ 2 * N) / 4) * |Real.exp (-s) - 1|
        ≤ Real.exp (-(lam ^ 2 * N) / 4) * (|s| * Real.exp |s|) :=
          mul_le_mul_of_nonneg_left h5 (Real.exp_pos _).le
      _ ≤ Real.exp (-(lam ^ 2 * N) / 4) * (|s| * Real.exp (lam ^ 2 * N / 4)) := by
          gcongr
      _ = |s| := by
          have : Real.exp (-(lam ^ 2 * N) / 4) * Real.exp (lam ^ 2 * N / 4) = 1 := by
            rw [← Real.exp_add]; ring_nf; simp
          calc _ = |s| * (Real.exp (-(lam ^ 2 * N) / 4) * Real.exp (lam ^ 2 * N / 4)) := by ring
            _ = |s| := by rw [this, mul_one]
  have h6 : |(∏ t ∈ Finset.range N, f t) - Real.exp (-(lam ^ 2 * N) / 4)| ≤
      |(∏ t ∈ Finset.range N, f t) - ∏ t ∈ Finset.range N, g t| +
        |(∏ t ∈ Finset.range N, g t) - Real.exp (-(lam ^ 2 * N) / 4)| := abs_sub_le _ _ _
  rw [h3] at h6 h1
  have h7 : -(lam ^ 2 * N) / 4 - lam ^ 2 * (Ssq x a N ω).re / 4 = -(lam ^ 2 * N) / 4 - s := by
    rw [hs]
  rw [h7] at h6
  linarith

end CharFun2

end Collatz.L4805

namespace Collatz.L4805

section CharFun3

theorem Ssq_continuous (x : ℕ → ℤ) (a : ℤ) (N : ℕ) : Continuous (Ssq x a N) := by
  unfold Ssq
  exact continuous_finsetSum _ fun t _ => chr_continuous _

theorem integral_norm_Ssq_sq (x : ℕ → ℤ) (a : ℤ) (N : ℕ) :
    ∫ ω, ‖Ssq x a N ω‖ ^ 2 ∂torusMeasure = N := by
  unfold Ssq
  rw [parseval (Finset.range N) (fun t => kv x a N t + kv x a N t)]
  have : ((Finset.range N ×ˢ Finset.range N).filter
      fun p => kv x a N p.1 + kv x a N p.1 = kv x a N p.2 + kv x a N p.2) =
      (Finset.range N).image fun t => (t, t) := by
    ext ⟨p, q⟩
    simp only [Finset.mem_filter, Finset.mem_product, Finset.mem_image, Prod.mk.injEq,
      Finset.mem_range]
    constructor
    · rintro ⟨⟨hp, _⟩, h⟩
      have := congrArg Prod.fst h
      simp only [kv, Prod.fst_add] at this
      exact ⟨p, hp, rfl, by omega⟩
    · rintro ⟨t, ht, rfl, rfl⟩
      exact ⟨⟨ht, ht⟩, rfl⟩
  rw [this, Finset.card_image_of_injective _ (fun t t' h => (Prod.mk.inj h).1)]
  simp

theorem integral_norm_Ssq_le (x : ℕ → ℤ) (a : ℤ) {N : ℕ} (hN : 0 < N) :
    ∫ ω, ‖Ssq x a N ω‖ ∂torusMeasure ≤ Real.sqrt N := by
  have hs : 0 < Real.sqrt N := Real.sqrt_pos.mpr (by exact_mod_cast hN)
  have hsq : Real.sqrt N ^ 2 = N := Real.sq_sqrt (Nat.cast_nonneg N)
  have hcont : Continuous fun ω => ‖Ssq x a N ω‖ := (Ssq_continuous x a N).norm
  have hi1 : Integrable (fun ω => ‖Ssq x a N ω‖) torusMeasure :=
    integrable_of_continuous _ hcont
  have hi2 : Integrable (fun ω => ‖Ssq x a N ω‖ ^ 2 / Real.sqrt N) torusMeasure :=
    integrable_of_continuous _ ((hcont.pow 2).div_const _)
  have hpt : ∀ ω, ‖Ssq x a N ω‖ ≤ (‖Ssq x a N ω‖ ^ 2 / Real.sqrt N + Real.sqrt N) / 2 := by
    intro ω
    have e : (‖Ssq x a N ω‖ ^ 2 / Real.sqrt N + Real.sqrt N) / 2 - ‖Ssq x a N ω‖ =
        (‖Ssq x a N ω‖ - Real.sqrt N) ^ 2 / (2 * Real.sqrt N) := by
      field_simp; ring
    have e2 : (‖Ssq x a N ω‖ - Real.sqrt N) ^ 2 / (2 * Real.sqrt N) ≥ 0 := by positivity
    linarith
  calc ∫ ω, ‖Ssq x a N ω‖ ∂torusMeasure
      ≤ ∫ ω, (‖Ssq x a N ω‖ ^ 2 / Real.sqrt N + Real.sqrt N) / 2 ∂torusMeasure :=
        integral_mono hi1 ((hi2.add (integrable_const _)).div_const _) hpt
    _ = (N / Real.sqrt N + Real.sqrt N) / 2 := by
        rw [integral_div, integral_add hi2 (integrable_const _), integral_div,
          integral_norm_Ssq_sq]
        simp
    _ = Real.sqrt N := by
        field_simp
        rw [hsq]; ring

end CharFun3

end Collatz.L4805

namespace Collatz.L4805

section CharFun4

theorem charfun_est (x : ℕ → ℤ) {a : ℤ} (ha : Odd a) {N : ℕ} (hN : 0 < N) {lam : ℝ}
    (hlam : |lam| ≤ 1 / 2) :
    ‖(∫ ω, Complex.exp (((lam * (evalAt (liftP x a N) ω).re : ℝ) : ℂ) * Complex.I)
        ∂torusMeasure) - ((Real.exp (-(lam ^ 2 * N) / 4) : ℝ) : ℂ)‖ ≤
      Real.exp (lam ^ 2 * N) * (lam ^ 4 * N + lam ^ 2 * Real.sqrt N / 4) := by
  set c : ℝ := Real.exp (-(lam ^ 2 * N) / 4) with hc
  set Zm : Tor → ℂ := fun ω => ∏ t ∈ Finset.range N, Phi x a N lam t ω with hZm
  set D : Tor → ℝ := fun ω => ∏ t ∈ Finset.range N, Real.cos (lam * yv x a N t ω) with hD
  have hZcont : Continuous Zm := continuous_finsetProd _ fun t _ => Phi_continuous hlam x a N t
  have hDcont : Continuous D :=
    continuous_finsetProd _ fun t _ => Real.continuous_cos.comp (continuous_const.mul
      (yv_continuous x a N t))
  have hZ1 : ∫ ω, Zm ω ∂torusMeasure = 1 := integral_prodPhi x ha N hlam N le_rfl
  have hexp : ∀ ω, Complex.exp (((lam * (evalAt (liftP x a N) ω).re : ℝ) : ℂ) * Complex.I) =
      Zm ω * (D ω : ℂ) := fun ω => exp_eq_prod_Phi_mul hlam x a N ω
  have hint1 : Integrable (fun ω => Zm ω * (D ω : ℂ)) torusMeasure :=
    integrable_of_continuous _ (hZcont.mul (Complex.continuous_ofReal.comp hDcont))
  have hint2 : Integrable (fun ω => Zm ω * (c : ℂ)) torusMeasure :=
    integrable_of_continuous _ (hZcont.mul continuous_const)
  have hdiff : (∫ ω, Complex.exp (((lam * (evalAt (liftP x a N) ω).re : ℝ) : ℂ) * Complex.I)
        ∂torusMeasure) - (c : ℂ) = ∫ ω, Zm ω * ((D ω : ℂ) - (c : ℂ)) ∂torusMeasure := by
    simp_rw [hexp, mul_sub]
    rw [integral_sub hint1 hint2, integral_mul_const, hZ1, one_mul]
  rw [hdiff]
  have hg : Integrable (fun ω => Real.exp (lam ^ 2 * N) *
      (lam ^ 4 * N + lam ^ 2 * ‖Ssq x a N ω‖ / 4)) torusMeasure :=
    integrable_of_continuous _ (continuous_const.mul (continuous_const.add
      ((continuous_const.mul (Ssq_continuous x a N).norm).div_const _)))
  refine (norm_integral_le_of_norm_le hg (Filter.Eventually.of_forall fun ω => ?_)).trans ?_
  · rw [norm_mul]
    have h1 := norm_prodPhi_le hlam x a N ω
    have h2 := D_close hlam x a N ω
    have h3 : ‖(D ω : ℂ) - (c : ℂ)‖ ≤ lam ^ 4 * N + lam ^ 2 * ‖Ssq x a N ω‖ / 4 := by
      rw [← Complex.ofReal_sub, Complex.norm_real, Real.norm_eq_abs]
      exact h2
    exact mul_le_mul h1 h3 (norm_nonneg _) (Real.exp_pos _).le
  · have hS : Integrable (fun ω => lam ^ 2 * ‖Ssq x a N ω‖ / 4) torusMeasure :=
      integrable_of_continuous _ ((continuous_const.mul (Ssq_continuous x a N).norm).div_const _)
    have hI : ∫ ω, (lam ^ 4 * N + lam ^ 2 * ‖Ssq x a N ω‖ / 4) ∂torusMeasure =
        lam ^ 4 * N + lam ^ 2 * (∫ ω, ‖Ssq x a N ω‖ ∂torusMeasure) / 4 := by
      rw [integral_add (integrable_const _) hS, integral_div]
      simp [integral_const_mul]
    rw [integral_const_mul, hI]
    have h := integral_norm_Ssq_le x a hN
    have hl : 0 ≤ lam ^ 2 := sq_nonneg _
    have := mul_le_mul_of_nonneg_left h hl
    exact mul_le_mul_of_nonneg_left (by linarith) (Real.exp_pos _).le

end CharFun4

end Collatz.L4805

namespace Collatz.L4805

section Limit

open scoped NNReal

/-- The limiting Gaussian: mean `0`, variance `1/2`. -/
noncomputable def gam : Measure ℝ := ProbabilityTheory.gaussianReal 0 (1 / 2 : ℝ≥0)

/-- The normalized real part of `P_N`. -/
noncomputable def XN (x : ℕ → ℤ) (a : ℤ) (N : ℕ) (ω : Tor) : ℝ :=
  (evalAt (liftP x a N) ω).re / Real.sqrt N

theorem evalAt_liftP_continuous (x : ℕ → ℤ) (a : ℤ) (N : ℕ) :
    Continuous (evalAt (liftP x a N)) := by
  have : evalAt (liftP x a N) = fun ω => ∑ t ∈ Finset.range N, chr (kv x a N t) ω := by
    ext ω; exact evalAt_liftP x a N ω
  rw [this]
  exact continuous_finsetSum _ fun t _ => chr_continuous _

theorem XN_continuous (x : ℕ → ℤ) (a : ℤ) (N : ℕ) : Continuous (XN x a N) :=
  (Complex.continuous_re.comp (evalAt_liftP_continuous x a N)).div_const _

theorem charFun_gam (θ : ℝ) :
    MeasureTheory.charFun gam θ = ((Real.exp (-(θ ^ 2) / 4) : ℝ) : ℂ) := by
  unfold gam
  rw [ProbabilityTheory.charFun_gaussianReal]
  rw [Complex.ofReal_exp]
  congr 1
  push_cast
  ring

theorem charFun_map_XN (x : ℕ → ℤ) (a : ℤ) {N : ℕ} (hN : 0 < N) (θ : ℝ) :
    MeasureTheory.charFun (torusMeasure.map (XN x a N)) θ =
      ∫ ω, Complex.exp (((θ / Real.sqrt N * (evalAt (liftP x a N) ω).re : ℝ) : ℂ)
        * Complex.I) ∂torusMeasure := by
  rw [MeasureTheory.charFun_apply_real,
    integral_map (XN_continuous x a N).aemeasurable
      (by exact (by fun_prop : Continuous fun y : ℝ =>
        Complex.exp ((θ : ℂ) * (y : ℂ) * Complex.I)).aestronglyMeasurable)]
  apply integral_congr_ae
  refine Filter.Eventually.of_forall fun ω => ?_
  simp only [XN]
  congr 2
  push_cast
  ring

end Limit

end Collatz.L4805

namespace Collatz.L4805

section Limit2

open scoped NNReal

theorem charFun_tendsto (tape : ℕ → ℕ → ℤ) (mult : ℕ → ℤ) (hodd : ∀ N, Odd (mult N)) (θ : ℝ) :
    Tendsto (fun N : ℕ => MeasureTheory.charFun
      (torusMeasure.map (XN (tape N) (mult N) N)) θ) atTop
      (𝓝 (MeasureTheory.charFun gam θ)) := by
  rw [charFun_gam]
  set b : ℕ → ℝ := fun N => Real.exp (θ ^ 2) * (θ ^ 4 * (N : ℝ)⁻¹ +
    θ ^ 2 / 4 * (Real.sqrt N)⁻¹) with hb
  have hb0 : Tendsto b atTop (𝓝 0) := by
    have h1 : Tendsto (fun N : ℕ => (N : ℝ)⁻¹) atTop (𝓝 0) :=
      tendsto_inv_atTop_zero.comp tendsto_natCast_atTop_atTop
    have h2 : Tendsto (fun N : ℕ => (Real.sqrt N)⁻¹) atTop (𝓝 0) :=
      tendsto_inv_atTop_zero.comp (Real.tendsto_sqrt_atTop.comp tendsto_natCast_atTop_atTop)
    have := ((h1.const_mul (θ ^ 4)).add (h2.const_mul (θ ^ 2 / 4))).const_mul (Real.exp (θ ^ 2))
    simpa [hb] using this
  refine tendsto_iff_norm_sub_tendsto_zero.mpr
    (squeeze_zero' (Filter.Eventually.of_forall fun _ => norm_nonneg _) ?_ hb0)
  filter_upwards [Filter.eventually_ge_atTop (⌈4 * θ ^ 2⌉₊ + 1)] with N hN
  have hNpos : 0 < N := by omega
  have hNreal : (0 : ℝ) < N := by exact_mod_cast hNpos
  have h4 : 4 * θ ^ 2 ≤ N := by
    have := Nat.le_ceil (4 * θ ^ 2)
    have h : (⌈4 * θ ^ 2⌉₊ : ℝ) + 1 ≤ N := by exact_mod_cast hN
    linarith
  have hs : 0 < Real.sqrt N := Real.sqrt_pos.mpr hNreal
  have hsq : Real.sqrt N ^ 2 = N := Real.sq_sqrt hNreal.le
  have hlam : |θ / Real.sqrt N| ≤ 1 / 2 := by
    rw [abs_div, abs_of_pos hs, div_le_iff₀ hs]
    have : (2 * |θ|) ^ 2 ≤ Real.sqrt N ^ 2 := by
      rw [hsq, mul_pow, sq_abs]; linarith
    have := abs_le_of_sq_le_sq' this hs.le
    nlinarith [abs_nonneg θ, this.2]
  rw [charFun_map_XN _ _ hNpos]
  have key := charfun_est (tape N) (hodd N) hNpos hlam
  have e1 : (θ / Real.sqrt N) ^ 2 * N = θ ^ 2 := by
    rw [div_pow, hsq]; field_simp
  rw [e1] at key
  have e2 : (θ / Real.sqrt N) ^ 4 * N = θ ^ 4 * (N : ℝ)⁻¹ := by
    have : (θ / Real.sqrt N) ^ 4 = (θ ^ 2) ^ 2 / (Real.sqrt N ^ 2) ^ 2 := by
      rw [div_pow, ← pow_mul, ← pow_mul]
    rw [this, hsq]; field_simp
  have e3 : (θ / Real.sqrt N) ^ 2 * Real.sqrt N / 4 = θ ^ 2 / 4 * (Real.sqrt N)⁻¹ := by
    rw [div_pow, hsq]; field_simp; rw [hsq]
  rw [e2, e3] at key
  exact key

end Limit2

end Collatz.L4805

namespace Collatz.L4805

section WBounds

theorem W_integrand_continuous (x : ℕ → ℤ) (a : ℤ) (N : ℕ) :
    Continuous fun ω => Real.log (1 + ‖evalAt (liftP x a N) ω‖ ^ 2) := by
  have h := (evalAt_liftP_continuous x a N).norm
  refine Real.continuousOn_log.comp_continuous (by fun_prop) fun ω => ?_
  simp only [Set.mem_compl_iff, Set.mem_singleton_iff]
  positivity

theorem W_nonneg (x : ℕ → ℤ) (a : ℤ) (N : ℕ) : 0 ≤ W x a N := by
  unfold W
  apply integral_nonneg
  intro ω
  apply Real.log_nonneg
  have := sq_nonneg ‖evalAt (liftP x a N) ω‖
  linarith

theorem W_le (x : ℕ → ℤ) (a : ℤ) (N : ℕ) : W x a N ≤ Real.log (1 + N) := by
  unfold W
  have hN : (0 : ℝ) < 1 + N := by positivity
  have hcont : Continuous fun ω => ‖evalAt (liftP x a N) ω‖ ^ 2 :=
    (evalAt_liftP_continuous x a N).norm.pow 2
  have hint : Integrable (fun ω => Real.log (1 + ‖evalAt (liftP x a N) ω‖ ^ 2)) torusMeasure :=
    integrable_of_continuous _ (W_integrand_continuous x a N)
  have hint2 : Integrable (fun ω => Real.log (1 + N) +
      (‖evalAt (liftP x a N) ω‖ ^ 2 - N) / (1 + N)) torusMeasure :=
    integrable_of_continuous _ (continuous_const.add ((hcont.sub continuous_const).div_const _))
  refine (integral_mono hint hint2 fun ω => ?_).trans (le_of_eq ?_)
  · simp only []
    have hM := sq_nonneg ‖evalAt (liftP x a N) ω‖
    have h1 := Real.log_le_sub_one_of_pos
      (show 0 < (1 + ‖evalAt (liftP x a N) ω‖ ^ 2) / (1 + N) by positivity)
    rw [Real.log_div (by positivity) hN.ne'] at h1
    have e : (1 + ‖evalAt (liftP x a N) ω‖ ^ 2) / (1 + N) - 1 =
        (‖evalAt (liftP x a N) ω‖ ^ 2 - N) / (1 + N) := by
      field_simp; ring
    linarith
  · have hI : ∫ ω, (‖evalAt (liftP x a N) ω‖ ^ 2 - N) / (1 + N) ∂torusMeasure = 0 := by
      rw [integral_div, integral_sub (integrable_of_continuous _ hcont) (integrable_const _),
        second_moment]
      simp
    have hdiv : Integrable (fun ω => (‖evalAt (liftP x a N) ω‖ ^ 2 - N) / (1 + N))
        torusMeasure := integrable_of_continuous _ ((hcont.sub continuous_const).div_const _)
    rw [integral_add (integrable_const _) hdiv, hI]
    simp

end WBounds

end Collatz.L4805

namespace Collatz.L4805

section Portmanteau

open scoped NNReal ENNReal

instance instIsProbabilityMeasureGamL4805 : IsProbabilityMeasure gam := by
  unfold gam; infer_instance

theorem gam_big (ε : ℝ) (hε : 0 < ε) (hε1 : ε < 1) :
    ∃ r : ℝ, 0 < r ∧ ENNReal.ofReal (1 - ε) < gam {y : ℝ | r < |y|} := by
  set U : ℕ → Set ℝ := fun k => {y : ℝ | 1 / ((k : ℝ) + 1) < |y|} with hU
  have hmono : Monotone U := by
    intro j k hjk y hy
    simp only [hU, Set.mem_setOf_eq] at hy ⊢
    refine lt_of_le_of_lt ?_ hy
    exact one_div_le_one_div_of_le (by positivity) (by exact_mod_cast (by omega : j + 1 ≤ k + 1) |>.trans' le_rfl)
  have hunion : (⋃ k, U k) = {y : ℝ | y ≠ 0} := by
    ext y
    simp only [hU, Set.mem_iUnion, Set.mem_setOf_eq]
    constructor
    · rintro ⟨k, hk⟩ rfl
      simp at hk
      have : (0 : ℝ) < 1 / ((k : ℝ) + 1) := by positivity
      linarith
    · intro hy
      obtain ⟨k, hk⟩ := exists_nat_one_div_lt (abs_pos.mpr hy)
      exact ⟨k, hk⟩
  have hz : gam {y : ℝ | y ≠ 0} = 1 := by
    have h0 : gam {0} = 0 := by
      unfold gam
      exact (ProbabilityTheory.gaussianReal_absolutelyContinuous 0 (by norm_num)) (by simp)
    have : {y : ℝ | y ≠ 0} = ({0} : Set ℝ)ᶜ := by ext y; simp
    rw [this, prob_compl_eq_one_iff (measurableSet_singleton 0), h0]
  have hlim := tendsto_measure_iUnion_atTop (μ := gam) hmono
  rw [hunion, hz] at hlim
  have hev := hlim.eventually (lt_mem_nhds (show ENNReal.ofReal (1 - ε) < 1 by
    rw [← ENNReal.ofReal_one]
    exact (ENNReal.ofReal_lt_ofReal_iff (by norm_num)).mpr (by linarith)))
  obtain ⟨k, hk⟩ := hev.exists
  exact ⟨1 / ((k : ℝ) + 1), by positivity, hk⟩

end Portmanteau

end Collatz.L4805

namespace Collatz.L4805

section LowerBound

open scoped NNReal ENNReal

theorem W_ge_prob (x : ℕ → ℤ) (a : ℤ) {N : ℕ} (hN : 0 < N) (r : ℝ) (hr : 0 < r) :
    Real.log (1 + r ^ 2 * N) * (torusMeasure {ω | r < |XN x a N ω|}).toReal ≤ W x a N := by
  have hs : 0 < Real.sqrt N := Real.sqrt_pos.mpr (by exact_mod_cast hN)
  have hsq : Real.sqrt N ^ 2 = N := Real.sq_sqrt (Nat.cast_nonneg N)
  set A : Set Tor := {ω | r < |XN x a N ω|} with hA
  have hAm : MeasurableSet A :=
    measurableSet_lt measurable_const (XN_continuous x a N).measurable.abs
  have hind : Integrable (A.indicator fun _ => Real.log (1 + r ^ 2 * N)) torusMeasure :=
    (integrable_const _).indicator hAm
  have hint : Integrable (fun ω => Real.log (1 + ‖evalAt (liftP x a N) ω‖ ^ 2)) torusMeasure :=
    integrable_of_continuous _ (W_integrand_continuous x a N)
  have h := integral_mono hind hint (fun ω => by
    by_cases hω : ω ∈ A
    · rw [Set.indicator_of_mem hω]
      have h1 : r < |XN x a N ω| := hω
      unfold XN at h1
      rw [abs_div, abs_of_pos hs, lt_div_iff₀ hs] at h1
      have h2 : |(evalAt (liftP x a N) ω).re| ≤ ‖evalAt (liftP x a N) ω‖ := Complex.abs_re_le_norm _
      have h3 : r * Real.sqrt N < ‖evalAt (liftP x a N) ω‖ := lt_of_lt_of_le h1 h2
      have h4 : (r * Real.sqrt N) ^ 2 < ‖evalAt (liftP x a N) ω‖ ^ 2 :=
        pow_lt_pow_left₀ h3 (by positivity) (by norm_num)
      rw [mul_pow, hsq] at h4
      exact Real.log_le_log (by positivity) (by linarith)
    · rw [Set.indicator_of_notMem hω]
      apply Real.log_nonneg
      have := sq_nonneg ‖evalAt (liftP x a N) ω‖
      linarith)
  rw [integral_indicator_const _ hAm] at h
  unfold W
  simpa [Measure.real, mul_comm] using h

theorem W_lower (tape : ℕ → ℕ → ℤ) (mult : ℕ → ℤ) (hodd : ∀ N, Odd (mult N)) {η : ℝ}
    (hη : 0 < η) (hη1 : η < 1) :
    ∀ᶠ N : ℕ in atTop, 1 - η < W (tape N) (mult N) N / Real.log N := by
  -- the weak convergence of the laws
  have hmeas : ∀ N, Measurable (XN (tape N) (mult N) N) := fun N =>
    (XN_continuous (tape N) (mult N) N).measurable
  let μs : ℕ → ProbabilityMeasure ℝ := fun N =>
    ⟨torusMeasure.map (XN (tape N) (mult N) N),
      inferInstance⟩
  let μ₀ : ProbabilityMeasure ℝ := ⟨gam, inferInstance⟩
  have hlim : Tendsto μs atTop (𝓝 μ₀) := by
    refine ProbabilityMeasure.tendsto_of_tendsto_charFun fun θ => ?_
    exact charFun_tendsto tape mult hodd θ
  -- a large open set
  obtain ⟨r, hr, hgam⟩ := gam_big (η / 3) (by linarith) (by linarith)
  have hopen : IsOpen {y : ℝ | r < |y|} := isOpen_lt continuous_const continuous_abs
  have hport := ProbabilityMeasure.le_liminf_measure_open_of_tendsto hlim hopen
  have hlt : ENNReal.ofReal (1 - η / 3) < atTop.liminf fun N => (μs N : Measure ℝ) {y | r < |y|} :=
    lt_of_lt_of_le hgam hport
  have hev := Filter.eventually_lt_of_lt_liminf hlt
  have hlog : Tendsto (fun N : ℕ => Real.log N) atTop atTop :=
    Real.tendsto_log_atTop.comp tendsto_natCast_atTop_atTop
  have hlogr : ∀ᶠ N : ℕ in atTop, -Real.log (r ^ 2) ≤ (η / 3) * Real.log N :=
    (hlog.const_mul_atTop (by linarith : 0 < η / 3)).eventually_ge_atTop _
  have hlog2 : ∀ᶠ N : ℕ in atTop, 0 < Real.log N := hlog.eventually_gt_atTop 0
  filter_upwards [hev, hlogr, hlog2, Filter.eventually_ge_atTop 1] with N h1 h2 h3 h4
  have hN : 0 < N := h4
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN
  have hq : 1 - η / 3 < (torusMeasure {ω | r < |XN (tape N) (mult N) N ω|}).toReal := by
    have e : (μs N : Measure ℝ) {y | r < |y|} =
        torusMeasure {ω | r < |XN (tape N) (mult N) N ω|} := by
      show (torusMeasure.map (XN (tape N) (mult N) N)) {y | r < |y|} = _
      rw [Measure.map_apply (hmeas N) (hopen.measurableSet)]
      rfl
    rw [e] at h1
    exact (ENNReal.ofReal_lt_iff_lt_toReal (by linarith) (measure_ne_top _ _)).mp h1
  have hL : (1 - η / 3) * Real.log N ≤ Real.log (1 + r ^ 2 * N) := by
    have : Real.log (r ^ 2 * N) = Real.log (r ^ 2) + Real.log N :=
      Real.log_mul (by positivity) hNr.ne'
    have h5 : Real.log (r ^ 2 * N) ≤ Real.log (1 + r ^ 2 * N) :=
      Real.log_le_log (by positivity) (by linarith)
    nlinarith
  have hW := W_ge_prob (tape N) (mult N) hN r hr
  rw [lt_div_iff₀ h3]
  have hq0 : 0 ≤ (torusMeasure {ω | r < |XN (tape N) (mult N) N ω|}).toReal := ENNReal.toReal_nonneg
  have hL0 : 0 ≤ (1 - η / 3) * Real.log N := mul_nonneg (by linarith) h3.le
  have hsq : 1 - η < (1 - η / 3) * (1 - η / 3) := by nlinarith
  calc (1 - η) * Real.log N < ((1 - η / 3) * (1 - η / 3)) * Real.log N :=
        mul_lt_mul_of_pos_right hsq h3
    _ = (1 - η / 3) * Real.log N * (1 - η / 3) := by ring
    _ ≤ Real.log (1 + r ^ 2 * N) *
        (torusMeasure {ω | r < |XN (tape N) (mult N) N ω|}).toReal :=
        mul_le_mul hL hq.le (by linarith) (by linarith)
    _ ≤ W (tape N) (mult N) N := hW

end LowerBound

end Collatz.L4805

namespace Collatz.L4805

section Asymptotics

theorem W_upper (tape : ℕ → ℕ → ℤ) (mult : ℕ → ℤ) {η : ℝ} (hη : 0 < η) :
    ∀ᶠ N : ℕ in atTop, W (tape N) (mult N) N / Real.log N < 1 + η := by
  have hlog : Tendsto (fun N : ℕ => Real.log N) atTop atTop :=
    Real.tendsto_log_atTop.comp tendsto_natCast_atTop_atTop
  filter_upwards [hlog.eventually_gt_atTop (1 / η), Filter.eventually_ge_atTop 1] with N h1 h2
  have hNr : (1 : ℝ) ≤ N := by exact_mod_cast h2
  have hlogpos : 0 < Real.log N := lt_trans (by positivity) h1
  rw [div_lt_iff₀ hlogpos]
  have h3 := W_le (tape N) (mult N) N
  have h4 : Real.log (1 + N) ≤ Real.log N + 1 / N := by
    have : Real.log (1 + N) = Real.log N + Real.log (1 + 1 / N) := by
      rw [← Real.log_mul (by positivity) (by positivity)]
      congr 1
      field_simp
      ring
    rw [this]
    have := Real.log_le_sub_one_of_pos (show 0 < 1 + 1 / (N : ℝ) by positivity)
    linarith
  have h5 : 1 / (N : ℝ) ≤ 1 := by
    rw [div_le_one (by linarith)]; exact hNr
  have h6 : 1 < η * Real.log N := by
    rw [div_lt_iff₀ hη] at h1; linarith
  nlinarith

theorem W_asymp (tape : ℕ → ℕ → ℤ) (mult : ℕ → ℤ) (hodd : ∀ N, Odd (mult N)) :
    Tendsto (fun N : ℕ => W (tape N) (mult N) N / Real.log N) atTop (𝓝 1) := by
  refine tendsto_order.2 ⟨fun a ha => ?_, fun b hb => ?_⟩
  · have hη : 0 < min (1 - a) (1 / 2) := lt_min (by linarith) (by norm_num)
    have hη1 : min (1 - a) (1 / 2) < 1 := lt_of_le_of_lt (min_le_right _ _) (by norm_num)
    filter_upwards [W_lower tape mult hodd hη hη1] with N hN
    have := min_le_left (1 - a) (1 / 2)
    linarith
  · exact W_upper tape mult (η := b - 1) (by linarith) |>.mono fun N hN => by linarith

end Asymptotics

section Main

theorem claim : statement := by
  intro a c n ha3 hodd hc hn
  have hc' : Odd c := by
    rcases hc with rfl | rfl
    · exact odd_one
    · exact (by decide : Odd (-1 : ℤ))
  refine ⟨fun N => ?_, ?_, fun tape mult hm => W_asymp tape mult hm⟩
  · refine ⟨liftP_vPow_one_zero _ _ _, ?_, liftP_succ _ _ _, even_support _ _ _,
      fun x A hA => Lhat_mono_zero a c x A hA, ?_, second_moment _ _ _,
      fourth_moment _ hodd _⟩
    · exact forcing (orbit a c n) a c (fun t => orbit_succ a c n t) N
    · intro h t ht
      exact orbit_shift a c n hodd hc' N h t ht
  · exact W_asymp (fun _ => orbit a c n) (fun _ => a) (fun _ => hodd)

end Main

end Collatz.L4805
