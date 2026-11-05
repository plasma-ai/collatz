import Collatz.ModelsComputation.CtFiniteOrbitsEight.CompileArith

/-!
# The class-transposition compiler: guard classes and letters

Part of the eight-generator fragment (`Statement.lean`), in
`namespace Collatz.CtFiniteOrbits`, no claim surface: the guard compilation
and the letters of Section 11 of the source page
`wiki/research/models_computation/ct_finite_orbits/eight_generators`.

The guard of a row on counter `i` becomes one congruence on the payload `x`
(`guardMod`, `guardRes`): the exact test `c_i = t` is
`x ≡ b_i ^ t (mod p_i b_i ^ t)`, the lower test `c_i ≥ t` is
`x ≡ 0 (mod b_i ^ t)`, the empty test `x ≡ 0 (mod 1)`. Every modulus is a
power of its own prime, so the tests combine by the Chinese remainder theorem
into one class `r (d₀)` (`guardResidue`, `guardModulus`), in closed form:
`r` is `∑ a_i C_i ^ e_i` reduced mod `d₀`, where `C_i` is the product of the
other moduli and the exponent `e_i = (p_i - 1) m_i` is a multiple of the
totient of `m_i`, so that `C_i ^ e_i ≡ 1 (mod m_i)` by Euler's theorem
(`dvd_sub_guardResidue_iff`). The tests are sound on every nonzero payload
(`enabled_of_guardOK`) and complete on the residual-one sector
(`guardOK_ctPow`).

With `λ = num / den` the product of the `b_i ^ δ_i` (`rowNum`, `rowDen`),
every decrement is guarded, so `den` divides `r` and `d₀`
(`rowDen_dvd_guardModulus`, `rowDen_dvd_guardResidue`); the row's letter
(`rowLetter`) is `τ_{(2r)(2d₀), (2r' + 1)(2d')}` with `r' = λ r`, `d' = λ d₀`,
and the bridge pieces (`bridgeLetter`) are `τ_{(2j)(2m), (2j + 1)(2m)}`.
-/

namespace Collatz.CtFiniteOrbits

open Collatz.CtCycleFiniteness

variable {K : ℕ}

/-! ### Guard tests -/

/-- The exponent of `p_i` in the modulus of the test on counter `i`. -/
def guardExp (ρ : Row K) (i : Fin K) : ℕ :=
  match ρ.eqv i with
  | some t => ctExpo K * t + 1
  | none => ctExpo K * ρ.lo i

/-- The residue of the test on counter `i`. -/
def guardRes (ρ : Row K) (i : Fin K) : ℕ :=
  match ρ.eqv i with
  | some t => ctPrime i ^ (ctExpo K * t)
  | none => 0

/-- The modulus of the test on counter `i`. -/
def guardMod (ρ : Row K) (i : Fin K) : ℕ := ctPrime i ^ guardExp ρ i

/-- The modulus `d₀` of the combined guard class. -/
def guardModulus (ρ : Row K) : ℕ := ∏ i, guardMod ρ i

/-- The product of the moduli other than the one of counter `i`. -/
def guardCof (ρ : Row K) (i : Fin K) : ℕ := ∏ j ∈ Finset.univ.erase i, guardMod ρ j

/-- The Euler exponent of counter `i`: a multiple of the totient of its
modulus. -/
def guardEul (ρ : Row K) (i : Fin K) : ℕ := (ctPrime i - 1) * guardMod ρ i

/-- The residue `r` of the combined guard class, by the Chinese remainder
theorem in closed form. -/
def guardResidue (ρ : Row K) : ℕ :=
  (∑ i, guardRes ρ i * guardCof ρ i ^ guardEul ρ i) % guardModulus ρ

/-- The payload passes every test of the row. -/
def GuardOK (ρ : Row K) (x : ℤ) : Prop := ∀ i, (guardMod ρ i : ℤ) ∣ x - guardRes ρ i

lemma guardMod_pos (ρ : Row K) (i : Fin K) : 0 < guardMod ρ i :=
  pow_pos (ctPrime_prime i).pos _

lemma guardModulus_pos (ρ : Row K) : 0 < guardModulus ρ :=
  Finset.prod_pos fun i _ => guardMod_pos ρ i

lemma guardEul_pos (ρ : Row K) (i : Fin K) : 0 < guardEul ρ i :=
  Nat.mul_pos (by have := (ctPrime_prime i).two_le; omega) (guardMod_pos ρ i)

lemma guardMod_dvd_guardModulus (ρ : Row K) (i : Fin K) : guardMod ρ i ∣ guardModulus ρ :=
  Finset.dvd_prod_of_mem _ (Finset.mem_univ i)

lemma guardMod_coprime (ρ : Row K) {i j : Fin K} (h : i ≠ j) :
    (guardMod ρ i).Coprime (guardMod ρ j) :=
  Nat.Coprime.pow _ _ ((Nat.coprime_primes (ctPrime_prime i) (ctPrime_prime j)).mpr (ctPrime_ne h))

/-- Euler's theorem for the cofactor: `C_i ^ e_i ≡ 1 (mod m_i)`. -/
lemma guardCof_pow_modEq (ρ : Row K) (i : Fin K) :
    guardCof ρ i ^ guardEul ρ i ≡ 1 [MOD guardMod ρ i] := by
  have hcop : (guardCof ρ i).Coprime (guardMod ρ i) :=
    Nat.Coprime.prod_left fun j hj => guardMod_coprime ρ (Finset.ne_of_mem_erase hj)
  rcases Nat.eq_zero_or_pos (guardExp ρ i) with he | he
  · rw [guardMod, he, pow_zero]; exact Nat.modEq_one
  · obtain ⟨n, hn⟩ : ∃ n, guardExp ρ i = n + 1 := ⟨guardExp ρ i - 1, by omega⟩
    have h1 := Nat.ModEq.pow_totient hcop
    rw [guardMod, hn, Nat.totient_prime_pow_succ (ctPrime_prime i)] at h1
    rw [guardEul, guardMod, hn,
      show (ctPrime i - 1) * ctPrime i ^ (n + 1) = ctPrime i ^ n * (ctPrime i - 1) * ctPrime i by
        ring, pow_mul]
    simpa using h1.pow (ctPrime i)

/-- The closed-form sum is `a_i` modulo `m_i`. -/
lemma guardSum_modEq (ρ : Row K) (i : Fin K) :
    ∑ j, guardRes ρ j * guardCof ρ j ^ guardEul ρ j ≡ guardRes ρ i [MOD guardMod ρ i] := by
  classical
  rw [← Finset.add_sum_erase _ _ (Finset.mem_univ i)]
  have h0 : ∑ j ∈ Finset.univ.erase i, guardRes ρ j * guardCof ρ j ^ guardEul ρ j
      ≡ 0 [MOD guardMod ρ i] := by
    refine Nat.modEq_zero_iff_dvd.mpr (Finset.dvd_sum fun j hj => ?_)
    have hji : i ∈ Finset.univ.erase j := Finset.mem_erase.mpr ⟨(Finset.ne_of_mem_erase hj).symm,
      Finset.mem_univ i⟩
    exact Dvd.dvd.mul_left ((Finset.dvd_prod_of_mem _ hji).trans
      (dvd_pow_self _ (guardEul_pos ρ j).ne')) _
  simpa using (Nat.ModEq.mul_left (guardRes ρ i) (guardCof_pow_modEq ρ i)).add h0

/-- The Chinese remainder theorem: the payload lies in the combined class if
and only if it passes every test. -/
lemma dvd_sub_guardResidue_iff (ρ : Row K) (x : ℤ) :
    (guardModulus ρ : ℤ) ∣ x - guardResidue ρ ↔ GuardOK ρ x := by
  have hres : ∀ i, (guardMod ρ i : ℤ) ∣ (guardResidue ρ : ℤ) - guardRes ρ i := fun i =>
    Nat.modEq_iff_dvd.mp ((((Nat.mod_modEq _ _).of_dvd (guardMod_dvd_guardModulus ρ i)).trans
      (guardSum_modEq ρ i)).symm)
  constructor
  · intro h i
    have h1 : (guardMod ρ i : ℤ) ∣ x - guardResidue ρ :=
      (Int.natCast_dvd_natCast.mpr (guardMod_dvd_guardModulus ρ i)).trans h
    have h2 := dvd_add h1 (hres i)
    rwa [sub_add_sub_cancel] at h2
  · intro h
    have h1 : ∀ i, (guardMod ρ i : ℤ) ∣ x - guardResidue ρ := fun i => by
      have h2 := dvd_sub (h i) (hres i)
      rwa [sub_sub_sub_cancel_right] at h2
    rw [guardModulus, Nat.cast_prod]
    exact Fintype.prod_dvd_of_coprime
      (fun i j hij => Nat.isCoprime_iff_coprime.mpr (guardMod_coprime ρ hij)) h1

/-- Soundness of the tests: a nonzero payload that passes them decodes to a
configuration the row's guards accept. -/
lemma enabled_of_guardOK {ρ : Row K} (hS : ρ.Sound) {x : ℤ} (hx : x ≠ 0) (h : GuardOK ρ x) :
    ρ.Enabled (decode K x) := by
  intro i
  have hi := h i
  cases he : ρ.eqv i with
  | some t =>
    simp only [guardMod, guardExp, guardRes, he] at hi
    have hd := (decode_of_exact hi).2
    refine ⟨hd ▸ hS.1 i t he, fun t' ht' => ?_⟩
    rw [Option.some.injEq] at ht'
    exact ht' ▸ hd
  | none =>
    simp only [guardMod, guardExp, guardRes, he, Nat.cast_zero, sub_zero] at hi
    exact ⟨le_decode_of_dvd hx hi, fun t ht => by simp at ht⟩

/-- Completeness of the tests on the residual-one sector. -/
lemma guardOK_ctPow {ρ : Row K} {c : Fin K → ℕ} (h : ρ.Enabled c) : GuardOK ρ (ctPow c) := by
  intro i
  obtain ⟨hlo, heq⟩ := h i
  cases he : ρ.eqv i with
  | some t =>
    simp only [guardMod, guardExp, guardRes, he]
    have h1 := ctPow_modEq_exact c i
    rw [heq t he] at h1
    exact Nat.modEq_iff_dvd.mp h1.symm
  | none =>
    simp only [guardMod, guardExp, guardRes, he, Nat.cast_zero, sub_zero]
    refine Int.natCast_dvd_natCast.mpr ((pow_dvd_pow _ (Nat.mul_le_mul_left _ hlo)).trans ?_)
    rw [← ctBase_pow]
    exact Finset.dvd_prod_of_mem (fun j => ctBase K j ^ c j) (Finset.mem_univ i)

/-! ### The multiplier -/

/-- The numerator of the multiplier `λ`: the product of `b_i ^ δ_i` over the
increments. -/
def rowNum (ρ : Row K) : ℕ := ctPow fun i => (ρ.delta i).toNat

/-- The denominator of the multiplier `λ`: the product of `b_i ^ (-δ_i)` over
the decrements. -/
def rowDen (ρ : Row K) : ℕ := ctPow fun i => (-ρ.delta i).toNat

lemma rowNum_pos (ρ : Row K) : 0 < rowNum ρ := ctPow_pos _

lemma rowDen_pos (ρ : Row K) : 0 < rowDen ρ := ctPow_pos _

/-- Every decrement is guarded, so its factor of the denominator divides the
test's modulus and residue. -/
lemma den_dvd_guard {ρ : Row K} (hS : ρ.Sound) (i : Fin K) :
    ctBase K i ^ (-ρ.delta i).toNat ∣ guardMod ρ i ∧
      ctBase K i ^ (-ρ.delta i).toNat ∣ guardRes ρ i := by
  rw [ctBase_pow]
  cases he : ρ.eqv i with
  | some t =>
    have hle : (-ρ.delta i).toNat ≤ t := by
      by_cases hneg : ρ.delta i < 0
      · rcases hS.2 i hneg with h | ⟨t', ht', h⟩
        · exact h.trans (hS.1 i t he)
        · rw [he, Option.some.injEq] at ht'
          exact ht' ▸ h
      · omega
    simp only [guardMod, guardExp, guardRes, he]
    exact ⟨pow_dvd_pow _ ((Nat.mul_le_mul_left _ hle).trans (Nat.le_succ _)),
      pow_dvd_pow _ (Nat.mul_le_mul_left _ hle)⟩
  | none =>
    have hle : (-ρ.delta i).toNat ≤ ρ.lo i := by
      by_cases hneg : ρ.delta i < 0
      · rcases hS.2 i hneg with h | ⟨t', ht', _⟩
        · exact h
        · rw [he] at ht'; cases ht'
      · omega
    simp only [guardMod, guardExp, guardRes, he]
    exact ⟨pow_dvd_pow _ (Nat.mul_le_mul_left _ hle), dvd_zero _⟩

lemma rowDen_dvd_guardModulus {ρ : Row K} (hS : ρ.Sound) : rowDen ρ ∣ guardModulus ρ :=
  Finset.prod_dvd_prod_of_dvd _ _ fun i _ => (den_dvd_guard hS i).1

lemma rowDen_dvd_guardResidue {ρ : Row K} (hS : ρ.Sound) : rowDen ρ ∣ guardResidue ρ := by
  classical
  refine (Nat.dvd_mod_iff (rowDen_dvd_guardModulus hS)).mpr (Finset.dvd_sum fun i _ => ?_)
  rw [rowDen, ctPow, ← Finset.mul_prod_erase _ _ (Finset.mem_univ i)]
  refine mul_dvd_mul (den_dvd_guard hS i).2 ((Finset.prod_dvd_prod_of_dvd _ _ fun j _ =>
    (den_dvd_guard hS j).1).trans (dvd_pow_self _ (guardEul_pos ρ i).ne'))

/-! ### The letters -/

/-- The letter of a row: `τ_{(2r)(2d₀), (2r' + 1)(2d')}`, with `r' = λ r` and
`d' = λ d₀`; it sends `2x` to `2 λ x + 1` on the payloads `x` in the guard
class. -/
def rowLetter (ρ : Row K) : Letter :=
  (2 * guardResidue ρ, 2 * guardModulus ρ,
    2 * (rowNum ρ * (guardResidue ρ / rowDen ρ)) + 1,
    2 * (rowNum ρ * (guardModulus ρ / rowDen ρ)))

/-- The bridge piece `τ_{(2j)(2m), (2j + 1)(2m)}`; the pieces for `j < m`
partition the parity bridge `2x ↔ 2x + 1`. -/
def bridgeLetter (m j : ℕ) : Letter := (2 * j, 2 * m, 2 * j + 1, 2 * m)

/-- An even class and an odd class are disjoint. -/
lemma not_inClass_even_odd (a n b m : ℕ) (x : ℤ) :
    ¬ (InClass (2 * a) (2 * n) x ∧ InClass (2 * b + 1) (2 * m) x) := by
  rintro ⟨h1, h2⟩
  unfold InClass at h1 h2
  have e1 := Int.emod_emod_of_dvd x (show (2 : ℤ) ∣ ((2 * n : ℕ) : ℤ) from ⟨n, by push_cast; ring⟩)
  have e2 := Int.emod_emod_of_dvd x (show (2 : ℤ) ∣ ((2 * m : ℕ) : ℤ) from ⟨m, by push_cast; ring⟩)
  rw [h1] at e1
  rw [h2] at e2
  push_cast at e1 e2
  omega

lemma rowLetter_valid {ρ : Row K} (hS : ρ.Sound) : (rowLetter ρ).Valid := by
  have hM := guardModulus_pos ρ
  have hN := rowNum_pos ρ
  have hD := rowDen_pos ρ
  have hlt : guardResidue ρ < guardModulus ρ := Nat.mod_lt _ hM
  have hq : guardResidue ρ / rowDen ρ < guardModulus ρ / rowDen ρ :=
    Nat.div_lt_div_of_lt_of_dvd (rowDen_dvd_guardModulus hS) hlt
  have hq' := Nat.mul_lt_mul_of_pos_left hq hN
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · show 0 < 2 * guardModulus ρ; omega
  · show 2 * guardResidue ρ < 2 * guardModulus ρ; omega
  · show 0 < 2 * (rowNum ρ * (guardModulus ρ / rowDen ρ)); omega
  · show 2 * (rowNum ρ * (guardResidue ρ / rowDen ρ)) + 1 <
      2 * (rowNum ρ * (guardModulus ρ / rowDen ρ)); omega
  · exact not_inClass_even_odd _ _ _ _

lemma bridgeLetter_valid {m j : ℕ} (hj : j < m) : (bridgeLetter m j).Valid := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · show 0 < 2 * m; omega
  · show 2 * j < 2 * m; omega
  · show 0 < 2 * m; omega
  · show 2 * j + 1 < 2 * m; omega
  · exact not_inClass_even_odd _ _ _ _

end Collatz.CtFiniteOrbits
