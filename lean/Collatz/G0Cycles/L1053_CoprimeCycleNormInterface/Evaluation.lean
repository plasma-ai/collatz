/-
Collatz/G0Cycles/L1053_CoprimeCycleNormInterface/Evaluation.lean -- helper module of the
proof of claim L1053: the evaluation of R at a root in Z/nZ.

Wiki claim: wiki/theory/g0_cycles/L1053_coprime_cycle_norm_interface.
-/
import Collatz.G0Cycles.L1053_CoprimeCycleNormInterface.RingExpansion

open Polynomial

namespace Collatz.L1053

theorem dvd_of_aeval_eq_zero {K : ℕ} (hK : 0 < K) {α : ℝ} (hαK : α ^ K = 2) (q : ℤ[X]) (h : aeval α q = 0) :
    (X ^ K - C (2 : ℤ)) ∣ q := by
  have h1 : aeval α (q.map (algebraMap ℤ ℚ)) = 0 := by rw [aeval_map_algebraMap]; exact h
  have h2 := minpoly.dvd ℚ α h1
  rw [minpoly_alpha hK hαK] at h2
  have h3 : (X ^ K - C (2 : ℤ)).map (algebraMap ℤ ℚ) = X ^ K - C (2 : ℚ) := by simp [map_ofNat]
  rw [← h3] at h2
  exact (Polynomial.map_dvd_map (algebraMap ℤ ℚ) (RingHom.injective_int _)
    (monic_X_pow_sub_C _ hK.ne')).mp h2

section Ev2

variable {K : ℕ} {n : ℕ} (g i2 : ZMod n) (hg : g ^ K = 2) (hi2 : 2 * i2 = 1)

/-- Evaluation of an integer polynomial at `g` in `ZMod n`. -/
def evalG (g : ZMod n) (p : ℤ[X]) : ZMod n := p.eval₂ (Int.castRingHom (ZMod n)) g

theorem evalG_add (p q : ℤ[X]) : evalG g (p + q) = evalG g p + evalG g q := by
  simp [evalG, eval₂_add]

theorem evalG_mul (p q : ℤ[X]) : evalG g (p * q) = evalG g p * evalG g q := by
  simp [evalG, eval₂_mul]

theorem evalG_neg (p : ℤ[X]) : evalG g (-p) = - evalG g p := by
  simp [evalG, eval₂_neg]

theorem evalG_sub (p q : ℤ[X]) : evalG g (p - q) = evalG g p - evalG g q := by
  simp [evalG, eval₂_sub]

theorem evalG_two (g : ZMod n) : evalG g (2 : ℤ[X]) = 2 := by
  simp [evalG, eval₂_ofNat]

include hg in
theorem evalG_dvd {q : ℤ[X]} (h : (X ^ K - C (2 : ℤ)) ∣ q) : evalG g q = 0 := by
  obtain ⟨r, rfl⟩ := h
  rw [evalG_mul]
  have : evalG g (X ^ K - C (2 : ℤ)) = 0 := by
    simp [evalG, hg, sub_eq_zero]
  rw [this, zero_mul]

/-- The evaluation `R → ZMod n`, `alpha ↦ g`, `1/2 ↦ i2`, read off a representation
`x = p(alpha) / 2^s`. -/
noncomputable def ev (α : ℝ) (g i2 : ZMod n) (x : ringR α) : ZMod n :=
  evalG g (Classical.choose (Classical.choose_spec ((mem_ringR_iff α x).mp x.2))) *
    i2 ^ (Classical.choose ((mem_ringR_iff α x).mp x.2))

theorem ev_spec (hK : 0 < K) {α : ℝ} (hαK : α ^ K = 2) (hg : g ^ K = 2) (hi2 : 2 * i2 = 1)
    (x : ringR α) (s : ℕ) (p : ℤ[X]) (hx : (x : ℝ) = aeval α p / 2 ^ s) :
    ev α g i2 x = evalG g p * i2 ^ s := by
  set s0 := Classical.choose ((mem_ringR_iff α x).mp x.2) with hs0
  set p0 := Classical.choose (Classical.choose_spec ((mem_ringR_iff α x).mp x.2)) with hp0
  have hx0 : (x : ℝ) = aeval α p0 / 2 ^ s0 :=
    Classical.choose_spec (Classical.choose_spec ((mem_ringR_iff α x).mp x.2))
  have h1 : aeval α (p0 * 2 ^ s - p * 2 ^ s0) = 0 := by
    simp only [map_sub, map_mul, map_pow, map_ofNat]
    have := hx0.symm.trans hx
    field_simp at this
    linarith
  have h2 := evalG_dvd g hg (dvd_of_aeval_eq_zero hK hαK _ h1)
  rw [evalG_sub, evalG_mul, evalG_mul, sub_eq_zero] at h2
  have hpow : ∀ m : ℕ, evalG g ((2 : ℤ[X]) ^ m) = 2 ^ m := by
    intro m
    induction m with
    | zero => simp [evalG]
    | succ m ih => rw [pow_succ, evalG_mul, ih, evalG_two, pow_succ]
  rw [hpow, hpow] at h2
  show evalG g p0 * i2 ^ s0 = evalG g p * i2 ^ s
  calc evalG g p0 * i2 ^ s0 = evalG g p0 * i2 ^ s0 * (2 * i2) ^ s := by rw [hi2, one_pow, mul_one]
    _ = (evalG g p0 * 2 ^ s) * i2 ^ s0 * i2 ^ s := by rw [mul_pow]; ring
    _ = (evalG g p * 2 ^ s0) * i2 ^ s0 * i2 ^ s := by rw [h2]
    _ = evalG g p * i2 ^ s * (2 * i2) ^ s0 := by rw [mul_pow]; ring
    _ = evalG g p * i2 ^ s := by rw [hi2, one_pow, mul_one]

theorem evalG_one : evalG g 1 = 1 := by simp [evalG]

theorem evalG_zero : evalG g 0 = 0 := by simp [evalG]

/-- The evaluation `R → ZMod n` as a ring homomorphism. -/
noncomputable def evHom (hK : 0 < K) {α : ℝ} (hαK : α ^ K = 2) (hg : g ^ K = 2)
    (hi2 : 2 * i2 = 1) : ringR α →+* ZMod n where
  toFun := ev α g i2
  map_one' := by
    rw [ev_spec g i2 hK hαK hg hi2 1 0 1 (by simp)]
    simp [evalG_one]
  map_zero' := by
    rw [ev_spec g i2 hK hαK hg hi2 0 0 0 (by simp)]
    simp [evalG_zero]
  map_mul' x y := by
    obtain ⟨s, p, hx⟩ := (mem_ringR_iff α x).mp x.2
    obtain ⟨t, q, hy⟩ := (mem_ringR_iff α y).mp y.2
    have hxy : ((x * y : ringR α) : ℝ) = aeval α (p * q) / 2 ^ (s + t) := by
      rw [Subring.coe_mul, hx, hy, map_mul, pow_add]; field_simp
    show ev α g i2 (x * y) = ev α g i2 x * ev α g i2 y
    rw [ev_spec g i2 hK hαK hg hi2 _ _ _ hxy, ev_spec g i2 hK hαK hg hi2 x s p hx,
      ev_spec g i2 hK hαK hg hi2 y t q hy, evalG_mul, pow_add]
    ring
  map_add' x y := by
    obtain ⟨s, p, hx⟩ := (mem_ringR_iff α x).mp x.2
    obtain ⟨t, q, hy⟩ := (mem_ringR_iff α y).mp y.2
    have hxy : ((x + y : ringR α) : ℝ) = aeval α (p * 2 ^ t + q * 2 ^ s) / 2 ^ (s + t) := by
      rw [Subring.coe_add, hx, hy]
      simp only [map_add, map_mul, map_pow, map_ofNat]
      rw [pow_add]; field_simp
    show ev α g i2 (x + y) = ev α g i2 x + ev α g i2 y
    rw [ev_spec g i2 hK hαK hg hi2 _ _ _ hxy, ev_spec g i2 hK hαK hg hi2 x s p hx,
      ev_spec g i2 hK hαK hg hi2 y t q hy, evalG_add, evalG_mul, evalG_mul]
    have hpow : ∀ m : ℕ, evalG g ((2 : ℤ[X]) ^ m) = 2 ^ m := by
      intro m
      induction m with
      | zero => simp [evalG]
      | succ m ih => rw [pow_succ, evalG_mul, ih, evalG_two, pow_succ]
    rw [hpow, hpow, pow_add]
    have e1 : (2 : ZMod n) ^ t * i2 ^ t = 1 := by rw [← mul_pow, hi2, one_pow]
    have e2 : (2 : ZMod n) ^ s * i2 ^ s = 1 := by rw [← mul_pow, hi2, one_pow]
    linear_combination (evalG g p * i2 ^ s) * e1 + (evalG g q * i2 ^ t) * e2

end Ev2

end Collatz.L1053
