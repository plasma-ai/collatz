import Collatz.ModelsComputation.CtFiniteOrbitsEight.Defs

/-!
# The class-transposition compiler: counter bases and their valuations

Part of the eight-generator fragment (`Statement.lean`), in
`namespace Collatz.CtFiniteOrbits`, no claim surface: the arithmetic of the
compiler of Section 11 of the source page
`wiki/research/models_computation/ct_finite_orbits/eight_generators`.

Counter `i` gets the prime `p_i`, the least prime factor of the Fermat number
`2 ^ 2 ^ i + 1` (`ctPrime`); distinct Fermat numbers are coprime, so the
primes are distinct. With `F` the product of every `p_j - 1` (`ctExpo`), the
base of counter `i` is `b_i = p_i ^ F` (`ctBase`), and `ctPow e` is the
product of the `b_i ^ e_i`. A configuration is read back from a nonzero
integer by its whole-base valuations (`decode`): `⌊v_{p_i}(x) / F⌋`.

The facts proved here are the five the compiler needs: the valuations of
`ctPow e`; the exact test `x ≡ p_i ^ (F t) (mod p_i ^ (F t + 1))`, which forces
the decoded exponent `t` (`decode_of_exact`); the lower test
`p_i ^ (F t) ∣ x`, which forces an exponent at least `t` (`le_decode_of_dvd`);
the completeness of the exact test on the residual-one sector
(`ctPow_modEq_exact`), by Fermat's theorem, since `b_j ≡ 1 (mod p_i)` for
`j ≠ i`; and the effect on decoded exponents of a multiplicative relation
`x · ctPow e = y · ctPow e'` (`decode_of_mul_eq`).
-/

namespace Collatz.CtFiniteOrbits

/-! ### The counter primes -/

/-- The prime of counter `i`: the least prime factor of the Fermat number
`2 ^ 2 ^ i + 1`. -/
def ctPrime (i : ℕ) : ℕ := Nat.minFac (Nat.fermatNumber i)

lemma ctPrime_prime (i : ℕ) : (ctPrime i).Prime :=
  Nat.minFac_prime (Nat.fermatNumber_ne_one i)

/-- Distinct counters have distinct primes: distinct Fermat numbers are
coprime. -/
lemma ctPrime_injective : Function.Injective ctPrime := by
  intro m n h
  by_contra hmn
  have hc := Nat.coprime_fermatNumber_fermatNumber hmn
  have h1 : ctPrime m ∣ Nat.fermatNumber m := Nat.minFac_dvd _
  have h2 : ctPrime m ∣ Nat.fermatNumber n := h ▸ Nat.minFac_dvd _
  have h3 : ctPrime m ∣ 1 := hc ▸ Nat.dvd_gcd h1 h2
  exact (ctPrime_prime m).not_dvd_one h3

lemma ctPrime_ne {K : ℕ} {i j : Fin K} (h : i ≠ j) : ctPrime i ≠ ctPrime j :=
  fun h' => h (Fin.ext (ctPrime_injective h'))

/-! ### Bases and their products -/

/-- The common exponent `F`: the product of every `p_i - 1`. -/
def ctExpo (K : ℕ) : ℕ := ∏ i : Fin K, (ctPrime i - 1)

lemma ctExpo_pos (K : ℕ) : 0 < ctExpo K :=
  Finset.prod_pos fun i _ => by have := (ctPrime_prime i).two_le; omega

lemma sub_one_dvd_ctExpo {K : ℕ} (i : Fin K) : ctPrime i - 1 ∣ ctExpo K :=
  Finset.dvd_prod_of_mem (fun j : Fin K => ctPrime j - 1) (Finset.mem_univ i)

/-- The base `b_i = p_i ^ F` of counter `i`. -/
def ctBase (K : ℕ) (i : Fin K) : ℕ := ctPrime i ^ ctExpo K

/-- The product of the `b_i ^ e_i`. -/
def ctPow {K : ℕ} (e : Fin K → ℕ) : ℕ := ∏ i, ctBase K i ^ e i

variable {K : ℕ}

lemma ctPow_pos (e : Fin K → ℕ) : 0 < ctPow e :=
  Finset.prod_pos fun i _ => pow_pos (pow_pos (ctPrime_prime i).pos _) _

lemma ctPow_add (e e' : Fin K → ℕ) : ctPow (e + e') = ctPow e * ctPow e' := by
  simp [ctPow, pow_add, Finset.prod_mul_distrib]

lemma ctBase_pow (i : Fin K) (t : ℕ) : ctBase K i ^ t = ctPrime i ^ (ctExpo K * t) := by
  rw [ctBase, ← pow_mul]

/-- The `p_i`-adic valuation of `ctPow e` is `F e_i`. -/
lemma factorization_ctPow (e : Fin K → ℕ) (i : Fin K) :
    (ctPow e).factorization (ctPrime i) = ctExpo K * e i := by
  rw [ctPow, Nat.factorization_prod (g := fun j => ctBase K j ^ e j)
      fun j _ => (pow_pos (pow_pos (ctPrime_prime j).pos _) _).ne',
    Finset.sum_apply', Finset.sum_eq_single i]
  · rw [ctBase_pow, (ctPrime_prime i).factorization_pow, Finsupp.single_eq_same]
  · intro j _ hji
    rw [ctBase_pow, (ctPrime_prime j).factorization_pow,
      Finsupp.single_eq_of_ne (ctPrime_ne hji).symm]
  · simp

lemma ctPow_injective : Function.Injective (ctPow (K := K)) := by
  intro e e' h
  funext i
  have h1 := factorization_ctPow e i
  rw [h, factorization_ctPow] at h1
  exact (Nat.eq_of_mul_eq_mul_left (ctExpo_pos K) h1).symm

/-- The other bases are one modulo `p_i`: Fermat's theorem, since `p_i - 1`
divides `F`. -/
lemma ctBase_modEq_one {i j : Fin K} (h : j ≠ i) : ctBase K j ≡ 1 [MOD ctPrime i] := by
  obtain ⟨s, hs⟩ := sub_one_dvd_ctExpo i
  have hcop : (ctPrime j).Coprime (ctPrime i) :=
    (Nat.coprime_primes (ctPrime_prime j) (ctPrime_prime i)).mpr (ctPrime_ne h)
  have h1 := Nat.ModEq.pow_totient hcop
  rw [Nat.totient_prime (ctPrime_prime i)] at h1
  rw [ctBase, hs, pow_mul]
  simpa using h1.pow s

/-- Completeness of the exact test on the residual-one sector: `ctPow c` is
`p_i ^ (F c_i)` modulo `p_i ^ (F c_i + 1)`. -/
lemma ctPow_modEq_exact (c : Fin K → ℕ) (i : Fin K) :
    ctPow c ≡ ctPrime i ^ (ctExpo K * c i) [MOD ctPrime i ^ (ctExpo K * c i + 1)] := by
  classical
  have hQ : ∏ j ∈ Finset.univ.erase i, ctBase K j ^ c j ≡ 1 [MOD ctPrime i] := by
    refine Finset.prod_induction _ (fun a => a ≡ 1 [MOD ctPrime i])
      (fun a b ha hb => by simpa using ha.mul hb) rfl fun j hj => ?_
    simpa using (ctBase_modEq_one (Finset.ne_of_mem_erase hj)).pow (c j)
  rw [ctPow, ← Finset.mul_prod_erase _ _ (Finset.mem_univ i), ctBase_pow, pow_succ]
  simpa using hQ.mul_left' (ctPrime i ^ (ctExpo K * c i))

/-! ### Decoding -/

/-- The configuration a nonzero integer encodes: its whole-base valuations
`⌊v_{p_i}(x) / F⌋`. -/
def decode (K : ℕ) (x : ℤ) (i : Fin K) : ℕ :=
  x.natAbs.factorization (ctPrime i) / ctExpo K

lemma decode_ctPow (c : Fin K → ℕ) : decode K (ctPow c : ℤ) = c := by
  funext i
  rw [decode, Int.natAbs_natCast, factorization_ctPow,
    Nat.mul_div_cancel_left _ (ctExpo_pos K)]

/-- The exact test forces the decoded exponent, and excludes zero. -/
lemma decode_of_exact {x : ℤ} {i : Fin K} {t : ℕ}
    (h : ((ctPrime i ^ (ctExpo K * t + 1) : ℕ) : ℤ) ∣ x - (ctPrime i ^ (ctExpo K * t) : ℕ)) :
    x ≠ 0 ∧ decode K x i = t := by
  have hp := ctPrime_prime i
  obtain ⟨s, hs⟩ := h
  -- `x = p ^ (F t) * (1 + p s)`, and `p` does not divide `1 + p s`
  have hx : x = ((ctPrime i ^ (ctExpo K * t) : ℕ) : ℤ) * (1 + ctPrime i * s) := by
    rw [pow_succ] at hs; push_cast at hs ⊢; linear_combination hs
  have hnd : ¬ (ctPrime i : ℤ) ∣ 1 + ctPrime i * s := by
    intro hd
    have h1 : (ctPrime i : ℤ) ∣ 1 := (Int.dvd_add_left (dvd_mul_right _ s)).mp hd
    exact hp.not_dvd_one (Int.natCast_dvd_natCast.mp h1)
  have hu : 1 + (ctPrime i : ℤ) * s ≠ 0 := fun h0 => hnd (h0 ▸ dvd_zero _)
  have hpow : ctPrime i ^ (ctExpo K * t) ≠ 0 := (pow_pos hp.pos _).ne'
  have hux : (1 + (ctPrime i : ℤ) * s).natAbs ≠ 0 := Int.natAbs_ne_zero.mpr hu
  refine ⟨?_, ?_⟩
  · rw [hx]; exact mul_ne_zero (by exact_mod_cast hpow) hu
  · rw [decode, hx, Int.natAbs_mul, Int.natAbs_natCast, Nat.factorization_mul hpow hux,
      Finsupp.add_apply, hp.factorization_pow, Finsupp.single_eq_same,
      Nat.factorization_eq_zero_of_not_dvd (fun hd => hnd (Int.natCast_dvd.mpr hd)), add_zero,
      Nat.mul_div_cancel_left _ (ctExpo_pos K)]

/-- The lower test forces a decoded exponent at least `t` on a nonzero
integer. -/
lemma le_decode_of_dvd {x : ℤ} {i : Fin K} {t : ℕ} (hx : x ≠ 0)
    (h : ((ctPrime i ^ (ctExpo K * t) : ℕ) : ℤ) ∣ x) : t ≤ decode K x i := by
  have h1 := (ctPrime_prime i).pow_dvd_iff_le_factorization (Int.natAbs_ne_zero.mpr hx) |>.mp
    (Int.natCast_dvd.mp h)
  rw [decode, Nat.le_div_iff_mul_le (ctExpo_pos K)]
  linarith

/-- A relation `x · ctPow e = y · ctPow e'` between nonzero integers moves the
decoded exponents by `e - e'`. -/
lemma decode_of_mul_eq {x y : ℤ} (hx : x ≠ 0) (hy : y ≠ 0) {e e' : Fin K → ℕ}
    (h : x * (ctPow e : ℤ) = y * (ctPow e' : ℤ)) (i : Fin K) :
    decode K y i + e' i = decode K x i + e i := by
  have h1 : x.natAbs * ctPow e = y.natAbs * ctPow e' := by
    have := congrArg Int.natAbs h
    rwa [Int.natAbs_mul, Int.natAbs_mul, Int.natAbs_natCast, Int.natAbs_natCast] at this
  have h2 : (x.natAbs * ctPow e).factorization (ctPrime i)
      = (y.natAbs * ctPow e').factorization (ctPrime i) := by rw [h1]
  rw [Nat.factorization_mul (Int.natAbs_ne_zero.mpr hx) (ctPow_pos e).ne',
    Nat.factorization_mul (Int.natAbs_ne_zero.mpr hy) (ctPow_pos e').ne', Finsupp.add_apply,
    Finsupp.add_apply, factorization_ctPow, factorization_ctPow] at h2
  have hF := ctExpo_pos K
  have h3 : (x.natAbs.factorization (ctPrime i) + ctExpo K * e i) / ctExpo K
      = x.natAbs.factorization (ctPrime i) / ctExpo K + e i := Nat.add_mul_div_left _ _ hF
  have h4 : (y.natAbs.factorization (ctPrime i) + ctExpo K * e' i) / ctExpo K
      = y.natAbs.factorization (ctPrime i) / ctExpo K + e' i := Nat.add_mul_div_left _ _ hF
  rw [h2] at h3
  rw [decode, decode]
  omega

end Collatz.CtFiniteOrbits
