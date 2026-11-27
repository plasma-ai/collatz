/-
Collatz/ModelsComputation/L5334_IntegralInverseNormalPeriods/Proof.lean -- proof of claim L5334.

Wiki claim: wiki/theory/models_computation/weak_proper_interpretations/L5334_integral_inverse_normal_periods
(see Statement.lean for the statement transcription; the card's
_proof.md page carries the prose proof this module renders).

Proof route:

* Doubling orbits modulo `Q = D 3^a`: for `g = 2^P ≡ 1 (mod D 3^u)`,
  `u = v_3(g - 1)`, lifting the exponent makes `m ↦ c g^m mod Q`
  injective on `m < 3^(a-u)` (`pow_ne_mod_of_lt`, `orbit_injOn`), so
  its image is the full residue progression `≡ c (mod D 3^u)`
  (`orbit_image`) -- the card's "coset of <2^h>" step.
* Counting: a residue progression meets each dyadic digit interval in
  its expected share up to an error below 1 (`count_affine`); summing
  over the `P` phases bounds every `r`-block count along the doubling
  orbit uniformly in the unit numerator (`freq_bound`).
* Digits: the periodic expansion of `q` is the parity sequence of
  `⌊N₀ 2^(m+1) / Q⌋` (`periodDigit_eq`), and its `r`-blocks are the bit
  patterns of `⌊2^r R_i / Q⌋`, `R_i = N₀ 2^i mod Q` (`periodDigit_block`).
* Measures: fair Bernoulli gives every block mass `2^(-r)`
  (`integral_truncate_fairBernoulli`), the period measure averages over
  one period and so over any multiple of it (`integral_periodMeasure`,
  `sum_range_mul_of_periodic`), and compactness makes a bounded
  continuous function close to its truncation (`exists_truncate_close`);
  together these give the per-rational estimate `period_close`.
* Denominators: `oddPart C_t.den = D 3^a` with `D ∣ oddPart A.den`,
  `3 ∤ D` and `a ≥ t - |num A|` (`leadCoeff_den`), so a single
  `P = 2 φ(oddPart A.den)` serves every depth and `normalPeriods`
  follows.
* Inverse segments: a residue class of `n_k` modulo `3^(t+1)` holds
  infinitely many `k ∈ E` (`exists_infinite_residue`); 2 generates the
  units modulo `3^(t+1)` (`exists_two_pow_mul_eq_neg_one`, from
  `orbit_image` with `g = 4`), and the explicit odd and even phases
  (`odd_phase`, `even_phase`) give `inverse_segment`.
* End pieces: `x_k = C_t 2^(lk) + B'`; past the preperiod the fractional
  parts of `C_t 2^m` stay `1/Q` away from the integers (`fract_bounds`),
  so the bounded perturbation `B'` leaves every bit above a fixed
  height equal to the expansion digit (`testBit_eq_fracDigit`), and
  `pieces_of_affine` cuts `b(x_k)` into bounded pieces around a
  periodic segment.
* `claim` composes these, with `A > 0` from `n_k ≥ 2^(lk)`
  (`coeff_pos`) and `oddPart C_t.den > 1` once `t > |num A|`.
-/
import Collatz.ModelsComputation.L5334_IntegralInverseNormalPeriods.Statement

namespace Collatz.L5334

open MeasureTheory

/-! ## Powers of a 3-adic unit `g ≡ 1 (mod 3)` -/

/-- `g` with `3 ∣ g - 1` is not divisible by 3. -/
theorem not_three_dvd_of_three_dvd_sub_one {g : ℕ} (hg : 1 < g) (h3 : 3 ∣ g - 1) : ¬ 3 ∣ g := by
  rintro ⟨x, hx⟩
  obtain ⟨y, hy⟩ := h3
  omega

/-- Lifting the exponent: for `m < m' < 3^(a-u)`, the powers `g^m` and
`g^m'` differ modulo `3^a`, where `u = v_3(g - 1)`. -/
theorem pow_ne_mod_of_lt {g a u : ℕ} (hg : 1 < g) (h3 : 3 ∣ g - 1)
    (hu : padicValNat 3 (g - 1) = u) {m m' : ℕ} (hm' : m' < 3 ^ (a - u)) (hmm : m < m')
    (h : g ^ m ≡ g ^ m' [MOD 3 ^ a]) : False := by
  have h3g := not_three_dvd_of_three_dvd_sub_one hg h3
  set d := m' - m with hd
  have hd0 : d ≠ 0 := by omega
  have hsplit : g ^ m' = g ^ m * g ^ d := by rw [← pow_add]; congr 1; omega
  rw [hsplit] at h
  have hcop : Nat.gcd (3 ^ a) (g ^ m) = 1 :=
    Nat.Coprime.pow _ _ ((Nat.Prime.coprime_iff_not_dvd Nat.prime_three).mpr h3g)
  have h1 : 1 ≡ g ^ d [MOD 3 ^ a] :=
    Nat.ModEq.cancel_left_of_coprime hcop (by simpa using h)
  have hgd : 1 ≤ g ^ d := Nat.one_le_pow _ _ (by omega)
  have hdvd : 3 ^ a ∣ g ^ d - 1 := (Nat.modEq_iff_dvd' hgd).mp h1
  have hne : g ^ d - 1 ≠ 0 := by
    have : 1 < g ^ d := Nat.one_lt_pow hd0 hg
    omega
  have : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
  have hlte : padicValNat 3 (g ^ d - 1 ^ d) = padicValNat 3 (g - 1) + padicValNat 3 d :=
    padicValNat.pow_sub_pow (by decide) hg h3 h3g hd0
  rw [one_pow] at hlte
  have hle : a ≤ padicValNat 3 (g ^ d - 1) := (padicValNat_dvd_iff_le hne).mp hdvd
  have hdv : 3 ^ (a - u) ∣ d :=
    (Nat.pow_dvd_pow 3 (by omega)).trans (pow_padicValNat_dvd (p := 3) (n := d))
  have := Nat.le_of_dvd (by omega) hdv
  omega

/-- The orbit `m ↦ c g^m mod Q` is injective on `m < 3^(a-u)`. -/
theorem orbit_injOn {g D a u c : ℕ} (hg : 1 < g) (h3 : 3 ∣ g - 1)
    (hu : padicValNat 3 (g - 1) = u) (hc : Nat.Coprime c (D * 3 ^ a)) :
    Set.InjOn (fun m => c * g ^ m % (D * 3 ^ a)) (Finset.range (3 ^ (a - u)) : Set ℕ) := by
  intro m hm m' hm' h
  simp only [Finset.coe_range, Set.mem_Iio] at hm hm'
  have hmod : c * g ^ m ≡ c * g ^ m' [MOD D * 3 ^ a] := h
  have hcop : Nat.gcd (D * 3 ^ a) c = 1 := Nat.Coprime.symm hc
  have h2 : g ^ m ≡ g ^ m' [MOD 3 ^ a] :=
    Nat.ModEq.of_mul_left D (Nat.ModEq.cancel_left_of_coprime hcop hmod)
  rcases lt_trichotomy m m' with hlt | heq | hgt
  · exact (pow_ne_mod_of_lt hg h3 hu hm' hlt h2).elim
  · exact heq
  · exact (pow_ne_mod_of_lt hg h3 hu hm hgt h2.symm).elim

/-- The orbit `{c g^m mod Q : m < 3^(a-u)}`, `Q = D 3^a`, is the full
residue progression `≡ c (mod D 3^u)` in `[0, Q)`. -/
theorem orbit_image {g D a u c : ℕ} (hg : 1 < g) (h3 : 3 ∣ g - 1)
    (hu : padicValNat 3 (g - 1) = u) (hua : u ≤ a) (hD : 0 < D)
    (hgD : D * 3 ^ u ∣ g - 1) (hc : Nat.Coprime c (D * 3 ^ a)) :
    (Finset.range (3 ^ (a - u))).image (fun m => c * g ^ m % (D * 3 ^ a)) =
      (Finset.range (3 ^ (a - u))).image (fun m => c % (D * 3 ^ u) + D * 3 ^ u * m) := by
  have hS : 0 < D * 3 ^ u := by positivity
  have hQ : D * 3 ^ a = D * 3 ^ u * 3 ^ (a - u) := by
    rw [mul_assoc, ← pow_add]; congr 2; omega
  have hinj2 : Set.InjOn (fun m => c % (D * 3 ^ u) + D * 3 ^ u * m)
      (Finset.range (3 ^ (a - u)) : Set ℕ) := by
    intro m _ m' _ h
    simp only at h
    have := Nat.eq_of_mul_eq_mul_left hS (by omega : D * 3 ^ u * m = D * 3 ^ u * m')
    exact this
  refine (Finset.eq_of_subset_of_card_le ?_ ?_).symm.symm
  · intro y hy
    simp only [Finset.mem_image, Finset.mem_range] at hy ⊢
    obtain ⟨m, hm, rfl⟩ := hy
    have hg1 : g ≡ 1 [MOD D * 3 ^ u] := ((Nat.modEq_iff_dvd' (by omega)).mpr hgD).symm
    have hcg : c * g ^ m ≡ c [MOD D * 3 ^ u] := by
      simpa using (Nat.ModEq.mul_left c (hg1.pow m))
    have hmodS : c * g ^ m % (D * 3 ^ a) % (D * 3 ^ u) = c % (D * 3 ^ u) := by
      rw [Nat.mod_mod_of_dvd _ (by rw [hQ]; exact Dvd.intro _ rfl)]
      exact hcg
    refine ⟨c * g ^ m % (D * 3 ^ a) / (D * 3 ^ u), ?_, ?_⟩
    · rw [Nat.div_lt_iff_lt_mul hS]
      calc _ < D * 3 ^ a := Nat.mod_lt _ (by positivity)
        _ = _ := by rw [hQ]; ring
    · rw [← hmodS]
      exact Nat.mod_add_div _ _
  · rw [Finset.card_image_of_injOn hinj2,
      Finset.card_image_of_injOn (orbit_injOn hg h3 hu hc)]

/-- Counting a filter over two injective parametrizations of the same
image. -/
theorem card_filter_eq_of_image_eq {s : Finset ℕ} {f g : ℕ → ℕ} {φ : ℕ → Prop} [DecidablePred φ]
    (hf : Set.InjOn f s) (hg : Set.InjOn g s) (h : s.image f = s.image g) :
    (s.filter (fun m => φ (f m))).card = (s.filter (fun m => φ (g m))).card := by
  calc (s.filter (fun m => φ (f m))).card
      = ((s.filter (fun m => φ (f m))).image f).card :=
        (Finset.card_image_of_injOn (hf.mono (Finset.coe_subset.mpr (Finset.filter_subset _ s)))).symm
    _ = ((s.filter (fun m => φ (g m))).image g).card := by
        rw [← Finset.filter_image, ← Finset.filter_image, h]
    _ = (s.filter (fun m => φ (g m))).card :=
        Finset.card_image_of_injOn (hg.mono (Finset.coe_subset.mpr (Finset.filter_subset _ s)))


/-! ## Counting an affine progression in a digit interval -/

/-- `⌈x⌉₊ < x + 1` once `x > -1`. -/
theorem natCeil_lt_add_one' {x : ℝ} (hx : -1 < x) : (⌈x⌉₊ : ℝ) < x + 1 := by
  rcases le_or_gt x 0 with h | h
  · rw [Nat.ceil_eq_zero.mpr h]; simp only [Nat.cast_zero]; linarith
  · exact Nat.ceil_lt_add_one h.le

/-- The number of `m < M` with `c' + d m < Y` is `⌈(Y - c') / d⌉₊`,
when the bound `m < M` does not bind. -/
theorem card_filter_lt_eq_ceil {M d c' Y : ℕ} (hd : 0 < d) (hY : Y ≤ d * M + c') :
    ((Finset.range M).filter (fun m => c' + d * m < Y)).card = ⌈((Y : ℝ) - c') / d⌉₊ := by
  have hset : (Finset.range M).filter (fun m => c' + d * m < Y) =
      Finset.range ⌈((Y : ℝ) - c') / d⌉₊ := by
    ext m
    simp only [Finset.mem_filter, Finset.mem_range]
    rw [Nat.lt_ceil, lt_div_iff₀ (by exact_mod_cast hd)]
    constructor
    · rintro ⟨-, h⟩
      have : ((c' + d * m : ℕ) : ℝ) < Y := by exact_mod_cast h
      push_cast at this
      linarith
    · intro h
      have h1 : c' + d * m < Y := by
        have : ((c' + d * m : ℕ) : ℝ) < Y := by push_cast; linarith
        exact_mod_cast this
      refine ⟨?_, h1⟩
      by_contra hm
      push Not at hm
      have : d * M ≤ d * m := Nat.mul_le_mul_left d hm
      omega
  rw [hset, Finset.card_range]

/-- A residue progression `c₀ + S m`, `m < M`, meets the dyadic digit
interval `z` of `[0, S M)` in `M / 2^r` points up to an error below 1. -/
theorem count_affine {S M r c₀ z : ℕ} (hS : 0 < S) (hc : c₀ < S) (hz : z < 2 ^ r) :
    |(((Finset.range M).filter (fun m => 2 ^ r * (c₀ + S * m) / (S * M) = z)).card : ℝ) -
      M / 2 ^ r| < 1 := by
  rcases Nat.eq_zero_or_pos M with hM | hM
  · subst hM; simp
  have hQ : 0 < S * M := Nat.mul_pos hS hM
  set d := 2 ^ r * S with hd
  set c' := 2 ^ r * c₀ with hc'
  have hd0 : 0 < d := by positivity
  have hcd : c' < d := Nat.mul_lt_mul_of_pos_left hc (by positivity)
  have hform : ∀ m, 2 ^ r * (c₀ + S * m) = c' + d * m := by intro m; rw [hc', hd]; ring
  -- the three filters
  have hiff : ∀ m, (2 ^ r * (c₀ + S * m) / (S * M) = z) ↔
      (¬ (c' + d * m < z * (S * M)) ∧ c' + d * m < (z + 1) * (S * M)) := by
    intro m
    rw [← hform m]
    have h1 := Nat.le_div_iff_mul_le (k := S * M) (x := z) (y := 2 ^ r * (c₀ + S * m)) hQ
    have h2 := Nat.div_lt_iff_lt_mul (k := S * M) (x := 2 ^ r * (c₀ + S * m)) (y := z + 1) hQ
    constructor
    · intro h; refine ⟨?_, ?_⟩
      · have := h1.mp h.ge; omega
      · exact h2.mp (by omega)
    · rintro ⟨h, h'⟩
      have := h1.mpr (by omega); have := h2.mpr h'; omega
  have hsplit := Finset.card_filter_add_card_filter_not
    (s := (Finset.range M).filter (fun m => c' + d * m < (z + 1) * (S * M)))
    (p := fun m => c' + d * m < z * (S * M))
  rw [Finset.filter_filter, Finset.filter_filter] at hsplit
  have hA : (Finset.range M).filter (fun m => c' + d * m < (z + 1) * (S * M) ∧
      c' + d * m < z * (S * M)) = (Finset.range M).filter (fun m => c' + d * m < z * (S * M)) := by
    apply Finset.filter_congr
    intro m _
    constructor
    · exact fun h => h.2
    · intro h; refine ⟨lt_of_lt_of_le h ?_, h⟩; nlinarith
  have hB : (Finset.range M).filter (fun m => c' + d * m < (z + 1) * (S * M) ∧
      ¬ c' + d * m < z * (S * M)) =
      (Finset.range M).filter (fun m => 2 ^ r * (c₀ + S * m) / (S * M) = z) := by
    apply Finset.filter_congr
    intro m _
    rw [hiff m]; tauto
  rw [hA, hB] at hsplit
  have hz1 : z + 1 ≤ 2 ^ r := hz
  have hY2 : (z + 1) * (S * M) ≤ d * M + c' := by
    have : (z + 1) * (S * M) ≤ 2 ^ r * (S * M) := Nat.mul_le_mul_right _ hz1
    calc (z + 1) * (S * M) ≤ 2 ^ r * (S * M) := this
      _ = d * M := by rw [hd]; ring
      _ ≤ d * M + c' := Nat.le_add_right _ _
  have hY1 : z * (S * M) ≤ d * M + c' :=
    le_trans (Nat.mul_le_mul_right _ (Nat.le_succ z)) hY2
  rw [card_filter_lt_eq_ceil hd0 hY1, card_filter_lt_eq_ceil hd0 hY2] at hsplit
  set x₁ := (((z * (S * M) : ℕ) : ℝ) - c') / d with hx₁
  set x₂ := ((((z + 1) * (S * M) : ℕ) : ℝ) - c') / d with hx₂
  have hcast : (⌈x₁⌉₊ : ℝ) +
      (((Finset.range M).filter (fun m => 2 ^ r * (c₀ + S * m) / (S * M) = z)).card : ℝ) =
      (⌈x₂⌉₊ : ℝ) := by exact_mod_cast hsplit
  have hd' : (0 : ℝ) < d := by exact_mod_cast hd0
  have hcd' : (c' : ℝ) < d := by exact_mod_cast hcd
  have hx₁g : -1 < x₁ := by
    rw [hx₁, lt_div_iff₀ hd']; have : (0 : ℝ) ≤ ((z * (S * M) : ℕ) : ℝ) := by positivity
    linarith
  have hx₂g : -1 < x₂ := by
    rw [hx₂, lt_div_iff₀ hd']; have : (0 : ℝ) ≤ (((z + 1) * (S * M) : ℕ) : ℝ) := by positivity
    linarith
  have hdiff : x₂ - x₁ = M / 2 ^ r := by
    rw [hx₁, hx₂, hd]; push_cast
    field_simp
    ring
  have e1 := Nat.le_ceil x₁
  have e2 := Nat.le_ceil x₂
  have e3 := natCeil_lt_add_one' hx₁g
  have e4 := natCeil_lt_add_one' hx₂g
  rw [abs_sub_lt_iff]
  constructor <;> linarith


/-! ## Block frequencies along the doubling orbit -/

/-- Splitting `i < M P` as `i = m P + i₀`. -/
theorem card_filter_range_mul (M P : ℕ) (φ : ℕ → Prop) [DecidablePred φ] :
    ((Finset.range (M * P)).filter φ).card =
      ∑ i₀ ∈ Finset.range P, ((Finset.range M).filter (fun m => φ (m * P + i₀))).card := by
  induction M with
  | zero => simp
  | succ M ih =>
    rw [Finset.card_filter, show (M + 1) * P = M * P + P by ring, Finset.sum_range_add,
      ← Finset.card_filter, ih]
    simp only [Finset.card_filter, Finset.sum_range_succ]
    rw [Finset.sum_add_distrib]

/-- The odd modulus: `D 3^u ∣ 2^P - 1` forces `D` odd. -/
theorem coprime_two_of_dvd {P D u : ℕ} (hP : 0 < P) (hgD : D * 3 ^ u ∣ 2 ^ P - 1) :
    Nat.Coprime 2 D := by
  rw [Nat.Prime.coprime_iff_not_dvd Nat.prime_two]
  intro h2
  have h2' : 2 ∣ 2 ^ P - 1 := (h2.trans (Dvd.intro _ rfl)).trans hgD
  have : 2 ∣ 2 ^ P := dvd_pow_self 2 hP.ne'
  obtain ⟨x, hx⟩ := h2'
  obtain ⟨y, hy⟩ := this
  have : 1 ≤ 2 ^ P := Nat.one_le_two_pow
  omega

/-- The uniform block count: along the doubling orbit `N₀ 2^i mod Q`,
`Q = D 3^a`, over `i < 3^(a-u) P`, the number of residues in the dyadic
digit interval `z` is `3^(a-u) P / 2^r` up to an error below `P`. -/
theorem freq_bound {P D a u N₀ r z : ℕ} (hP : 0 < P) (h3 : 3 ∣ 2 ^ P - 1)
    (hu : padicValNat 3 (2 ^ P - 1) = u) (hua : u ≤ a) (hD : 0 < D)
    (hgD : D * 3 ^ u ∣ 2 ^ P - 1) (hN : Nat.Coprime N₀ (D * 3 ^ a)) (hz : z < 2 ^ r) :
    |(((Finset.range (3 ^ (a - u) * P)).filter
        (fun i => 2 ^ r * (N₀ * 2 ^ i % (D * 3 ^ a)) / (D * 3 ^ a) = z)).card : ℝ) -
      (3 ^ (a - u) * P : ℕ) / 2 ^ r| < P := by
  have hg : 1 < 2 ^ P := Nat.one_lt_two_pow hP.ne'
  have hS : 0 < D * 3 ^ u := by positivity
  have hQ : D * 3 ^ a = D * 3 ^ u * 3 ^ (a - u) := by
    rw [mul_assoc, ← pow_add]; congr 2; omega
  have h2Q : Nat.Coprime 2 (D * 3 ^ a) :=
    Nat.Coprime.mul_right (coprime_two_of_dvd hP hgD) (Nat.Coprime.pow_right a (by norm_num))
  rw [card_filter_range_mul]
  have hterm : ∀ i₀ ∈ Finset.range P,
      |(((Finset.range (3 ^ (a - u))).filter (fun m =>
        2 ^ r * (N₀ * 2 ^ (m * P + i₀) % (D * 3 ^ a)) / (D * 3 ^ a) = z)).card : ℝ) -
        (3 ^ (a - u) : ℕ) / 2 ^ r| < 1 := by
    intro i₀ _
    have hc : Nat.Coprime (N₀ * 2 ^ i₀) (D * 3 ^ a) :=
      Nat.Coprime.mul_left hN (Nat.Coprime.pow_left _ h2Q)
    have hrw : ∀ m, N₀ * 2 ^ (m * P + i₀) = N₀ * 2 ^ i₀ * (2 ^ P) ^ m := by
      intro m; rw [← pow_mul, pow_add, mul_comm P m]; ring
    simp only [hrw]
    rw [card_filter_eq_of_image_eq (φ := fun y => 2 ^ r * y / (D * 3 ^ a) = z)
      (orbit_injOn hg h3 hu hc) ?_ (orbit_image hg h3 hu hua hD hgD hc)]
    · rw [hQ]
      exact count_affine hS (Nat.mod_lt _ hS) hz
    · intro m _ m' _ h
      simp only at h
      exact Nat.eq_of_mul_eq_mul_left hS (by omega)
  push_cast
  calc |(∑ i₀ ∈ Finset.range P, (((Finset.range (3 ^ (a - u))).filter (fun m =>
        2 ^ r * (N₀ * 2 ^ (m * P + i₀) % (D * 3 ^ a)) / (D * 3 ^ a) = z)).card : ℝ)) -
        (3 : ℝ) ^ (a - u) * P / 2 ^ r|
      = |∑ i₀ ∈ Finset.range P, ((((Finset.range (3 ^ (a - u))).filter (fun m =>
        2 ^ r * (N₀ * 2 ^ (m * P + i₀) % (D * 3 ^ a)) / (D * 3 ^ a) = z)).card : ℝ) -
        (3 : ℝ) ^ (a - u) / 2 ^ r)| := by
        rw [Finset.sum_sub_distrib, Finset.sum_const, Finset.card_range, nsmul_eq_mul]
        congr 2
        ring
    _ ≤ ∑ i₀ ∈ Finset.range P, |(((Finset.range (3 ^ (a - u))).filter (fun m =>
        2 ^ r * (N₀ * 2 ^ (m * P + i₀) % (D * 3 ^ a)) / (D * 3 ^ a) = z)).card : ℝ) -
        (3 : ℝ) ^ (a - u) / 2 ^ r| := Finset.abs_sum_le_sum_abs _ _
    _ < ∑ i₀ ∈ Finset.range P, (1 : ℝ) := by
        apply Finset.sum_lt_sum_of_nonempty ⟨0, by simp [hP]⟩
        intro i₀ hi₀
        have := hterm i₀ hi₀
        push_cast at this
        exact this
    _ = P := by simp


/-! ## Digits of the periodic expansion -/

/-- The periodic digits of `q`, with `Q = oddPart q.den` and
`N₀ = q.num mod Q`: digit `m` is the parity of `⌊N₀ 2^(m+1) / Q⌋`. -/
theorem periodDigit_eq (q : ℚ) (m : ℕ) :
    periodDigit q m = decide ((q.num % (oddPart q.den : ℤ)).toNat * 2 ^ (m + 1) /
      oddPart q.den % 2 = 1) := by
  set Q := oddPart q.den with hQdef
  set e := padicValNat 2 q.den with he
  have hden : q.den = 2 ^ e * Q := (two_pow_padicValNat_mul_oddPart q.den).symm
  have hQ0 : 0 < Q := by
    rcases Nat.eq_zero_or_pos Q with h | h
    · have := q.den_pos; rw [hden, h] at this; simp at this
    · exact h
  have hQ0' : (Q : ℤ) ≠ 0 := by exact_mod_cast hQ0.ne'
  have hrw : q * 2 ^ (e + 1 + m) = ((q.num * 2 ^ (m + 1) : ℤ) : ℚ) / ((Q : ℕ) : ℚ) := by
    conv_lhs => rw [← Rat.num_div_den q, hden]
    push_cast
    rw [pow_add, pow_add]
    field_simp
    ring
  unfold periodDigit fracDigit
  rw [← he, hrw, Rat.floor_intCast_div_natCast]
  set N₀ := (q.num % (Q : ℤ)).toNat with hN₀
  have hN₀z : (N₀ : ℤ) = q.num % Q := Int.toNat_of_nonneg (Int.emod_nonneg _ hQ0')
  have hsplit : q.num * 2 ^ (m + 1) = (q.num / Q * 2 ^ m) * 2 * Q + (N₀ * 2 ^ (m + 1) : ℕ) := by
    push_cast
    rw [hN₀z]
    have := Int.mul_ediv_add_emod q.num Q
    rw [pow_succ]
    linear_combination (2 ^ m * 2) * this.symm
  rw [hsplit, add_comm, Int.add_mul_ediv_right _ _ hQ0']
  set k := q.num / Q * 2 ^ m
  have hw : ((N₀ * 2 ^ (m + 1) : ℕ) : ℤ) / (Q : ℤ) = ((N₀ * 2 ^ (m + 1) / Q : ℕ) : ℤ) := by
    push_cast; rfl
  rw [hw]
  set w := N₀ * 2 ^ (m + 1) / Q
  have : ((w : ℤ) + k * 2) % 2 = ((w % 2 : ℕ) : ℤ) := by push_cast; omega
  rw [this]
  simp only [decide_eq_decide]
  omega

/-- The odd part of a denominator is positive. -/
theorem oddPart_den_pos (q : ℚ) : 0 < oddPart q.den := by
  rcases Nat.eq_zero_or_pos (oddPart q.den) with h | h
  · have h1 := two_pow_padicValNat_mul_oddPart q.den
    rw [h] at h1
    have := q.den_pos
    omega
  · exact h

/-- Shifting the doubling orbit: the parity of `⌊N₀ 2^(i+n+1) / Q⌋` is
bit `r-1-n` of `⌊2^r R_i / Q⌋`, `R_i = N₀ 2^i mod Q`. -/
theorem parity_shift (N₀ Q i n r : ℕ) (hQ : 0 < Q) (hn : n < r) :
    N₀ * 2 ^ (i + n + 1) / Q % 2 = 2 ^ r * (N₀ * 2 ^ i % Q) / Q / 2 ^ (r - 1 - n) % 2 := by
  set R := N₀ * 2 ^ i % Q
  set k := N₀ * 2 ^ i / Q
  have h1 : N₀ * 2 ^ (i + n + 1) = R * 2 ^ (n + 1) + Q * (k * 2 ^ (n + 1)) := by
    have := Nat.mod_add_div (N₀ * 2 ^ i) Q
    rw [show i + n + 1 = i + (n + 1) by ring, pow_add, ← mul_assoc, ← this]; ring
  have h2 : 2 ^ r * R / Q / 2 ^ (r - 1 - n) = R * 2 ^ (n + 1) / Q := by
    rw [Nat.div_div_eq_div_mul]
    have : 2 ^ r * R = R * 2 ^ (n + 1) * 2 ^ (r - 1 - n) := by
      rw [mul_assoc, ← pow_add, show n + 1 + (r - 1 - n) = r by omega]; ring
    rw [this, Nat.mul_div_mul_right _ _ (by positivity)]
  rw [h2, h1, Nat.add_mul_div_left _ _ hQ, pow_succ, show k * (2 ^ n * 2) = k * 2 ^ n * 2 by ring,
    Nat.add_mul_mod_self_right]

/-- The block `ω_(i+n)`, `n < r`, of the periodic expansion is the bit
pattern of `⌊2^r R_i / Q⌋`. -/
theorem periodDigit_block (q : ℚ) (i r n : ℕ) (hn : n < r) :
    periodDigit q (i + n) = (2 ^ r * ((q.num % (oddPart q.den : ℤ)).toNat * 2 ^ i %
      oddPart q.den) / oddPart q.den).testBit (r - 1 - n) := by
  rw [periodDigit_eq, Nat.testBit_eq_decide_div_mod_eq,
    ← parity_shift _ _ _ _ _ (oddPart_den_pos q) hn]

/-! ## The fair Bernoulli measure on blocks -/

instance isProbabilityMeasure_fairCoin_L5334 : IsProbabilityMeasure fairCoin := by
  constructor
  rw [fairCoin, Measure.smul_apply, Measure.add_apply, measure_univ, measure_univ, smul_eq_mul,
    one_add_one_eq_two, ENNReal.inv_mul_cancel two_ne_zero ENNReal.ofNat_ne_top]

instance isProbabilityMeasure_fairBernoulli_L5334 : IsProbabilityMeasure fairBernoulli := by
  unfold fairBernoulli
  infer_instance

theorem fairCoin_singleton (b : Bool) : fairCoin {b} = 2⁻¹ := by
  cases b <;> simp [fairCoin]

/-- The sequence extending a block on `{0, …, r-1}` by `false`. -/
def extendBlock (r : ℕ) (x : Finset.range r → Bool) : ℕ → Bool :=
  fun n => if h : n ∈ Finset.range r then x ⟨n, h⟩ else false

/-- The truncation of a sequence to its first `r` terms. -/
def truncate (r : ℕ) (ω : ℕ → Bool) : ℕ → Bool :=
  extendBlock r ((Finset.range r).restrict ω)

theorem truncate_apply_of_lt {r n : ℕ} (ω : ℕ → Bool) (h : n < r) : truncate r ω n = ω n := by
  simp [truncate, extendBlock, h]

/-- Integrating a function of the first `r` terms against fair
Bernoulli: every block has mass `2^(-r)`. -/
theorem integral_truncate_fairBernoulli (r : ℕ) (G : (ℕ → Bool) → ℝ) :
    ∫ ω, G (truncate r ω) ∂fairBernoulli =
      ∑ x : Finset.range r → Bool, (2⁻¹ : ℝ) ^ r * G (extendBlock r x) := by
  have hmeas : Measurable ((Finset.range r).restrict : (ℕ → Bool) → (Finset.range r → Bool)) := by
    fun_prop
  have hmap := integral_map (μ := fairBernoulli) hmeas.aemeasurable
    (f := fun x => G (extendBlock r x)) (measurable_of_finite _).aestronglyMeasurable
  change ∫ ω, (fun x => G (extendBlock r x)) ((Finset.range r).restrict ω) ∂fairBernoulli = _
  rw [← hmap, fairBernoulli, Measure.infinitePi_map_restrict,
    integral_fintype Integrable.of_finite]
  apply Finset.sum_congr rfl
  intro x _
  rw [smul_eq_mul, measureReal_def, Measure.pi_singleton]
  simp [fairCoin_singleton]

/-- Integrating against the stationary period measure averages over one
period. -/
theorem integral_periodMeasure (q : ℚ) (f : BoundedContinuousFunction (ℕ → Bool) ℝ) :
    ∫ ω, f ω ∂(periodMeasure q) = (periodLength q : ℝ)⁻¹ *
      ∑ i ∈ Finset.range (periodLength q), f (fun n => periodDigit q (i + n)) := by
  rw [periodMeasure, integral_smul_measure, integral_finsetSum_measure (fun i _ => f.integrable _)]
  simp [integral_dirac]

theorem truncate_apply_of_le {r n : ℕ} (ω : ℕ → Bool) (h : r ≤ n) : truncate r ω n = false := by
  simp [truncate, extendBlock, Nat.not_lt.mpr h]

theorem continuous_truncate (r : ℕ) : Continuous (truncate r) := by
  refine continuous_pi fun n => ?_
  rcases lt_or_ge n r with h | h
  · simp only [truncate_apply_of_lt _ h]
    exact continuous_apply n
  · simp only [truncate_apply_of_le _ h]
    exact continuous_const

/-- Uniform continuity on the Cantor space: a bounded continuous function
is within `η` of its value at the truncation to some fixed length. -/
theorem exists_truncate_close (f : BoundedContinuousFunction (ℕ → Bool) ℝ) {η : ℝ} (hη : 0 < η) :
    ∃ r : ℕ, ∀ ω, |f ω - f (truncate r ω)| ≤ η := by
  have hcyl : ∀ ω : ℕ → Bool, ∃ n : ℕ,
      PiNat.cylinder ω n ⊆ f ⁻¹' Metric.ball (f ω) (η / 2) := by
    intro ω
    have hmem : f ⁻¹' Metric.ball (f ω) (η / 2) ∈ nhds ω :=
      f.continuous.continuousAt.preimage_mem_nhds (Metric.ball_mem_nhds _ (by linarith))
    obtain ⟨t, ⟨y, n, rfl⟩, hωt, hts⟩ :=
      (PiNat.isTopologicalBasis_cylinders (fun _ : ℕ => Bool)).mem_nhds_iff.mp hmem
    exact ⟨n, by rw [PiNat.mem_cylinder_iff_eq.mp hωt]; exact hts⟩
  choose n hn using hcyl
  obtain ⟨T, hT⟩ := isCompact_univ.elim_finite_subcover (fun ω => PiNat.cylinder ω (n ω))
    (fun ω => PiNat.isOpen_cylinder _ _ _)
    (fun ω _ => Set.mem_iUnion.mpr ⟨ω, PiNat.self_mem_cylinder _ _⟩)
  refine ⟨T.sup n, fun ω => ?_⟩
  have hω := hT (Set.mem_univ ω)
  simp only [Set.mem_iUnion] at hω
  obtain ⟨ω₀, hω₀T, hωω₀⟩ := hω
  have hle : n ω₀ ≤ T.sup n := Finset.le_sup hω₀T
  have htr : truncate (T.sup n) ω ∈ PiNat.cylinder ω₀ (n ω₀) := by
    rw [PiNat.mem_cylinder_iff] at hωω₀ ⊢
    intro i hi
    rw [truncate_apply_of_lt _ (lt_of_lt_of_le hi hle)]
    exact hωω₀ i hi
  have h1 := hn ω₀ hωω₀
  have h2 := hn ω₀ htr
  simp only [Set.mem_preimage, Metric.mem_ball, Real.dist_eq] at h1 h2
  calc |f ω - f (truncate (T.sup n) ω)|
      ≤ |f ω - f ω₀| + |f ω₀ - f (truncate (T.sup n) ω)| := abs_sub_le _ _ _
    _ ≤ η / 2 + η / 2 := by rw [abs_sub_comm (f ω₀)]; linarith
    _ = η := by ring

/-! ## Periodicity and block counts -/

/-- The bit pattern of a number below `2^r`, read from the top. -/
def blockOf (r z : ℕ) : Finset.range r → Bool :=
  fun n => z.testBit (r - 1 - n)

theorem blockOf_injOn (r : ℕ) : Set.InjOn (blockOf r) (Finset.range (2 ^ r) : Set ℕ) := by
  intro z hz z' hz' h
  simp only [Finset.coe_range, Set.mem_Iio] at hz hz'
  apply Nat.eq_of_testBit_eq
  intro j
  rcases lt_or_ge j r with hj | hj
  · have := congrFun h ⟨r - 1 - j, Finset.mem_range.mpr (by omega)⟩
    simp only [blockOf] at this
    rwa [show r - 1 - (r - 1 - j) = j by omega] at this
  · have hp : 2 ^ r ≤ 2 ^ j := Nat.pow_le_pow_right (by norm_num) hj
    rw [Nat.testBit_eq_false_of_lt (by omega), Nat.testBit_eq_false_of_lt (by omega)]

/-- The block sum over all blocks equals the sum over the numbers below
`2^r`. -/
theorem sum_blocks_eq (r : ℕ) (G : (Finset.range r → Bool) → ℝ) :
    ∑ x : Finset.range r → Bool, G x = ∑ z ∈ Finset.range (2 ^ r), G (blockOf r z) := by
  symm
  apply Finset.sum_nbij (blockOf r) (fun _ _ => Finset.mem_univ _) (blockOf_injOn r)
  · apply Finset.surjOn_of_injOn_of_card_le _ (fun _ _ => Finset.mem_univ _) (blockOf_injOn r)
    simp [Finset.card_univ, Fintype.card_bool]
  · intro _ _; rfl

/-- Two residues of the doubling orbit that agree give the same shifted
expansion. -/
theorem shift_eq_of_mod_eq (q : ℚ) {i i' : ℕ}
    (h : (q.num % (oddPart q.den : ℤ)).toNat * 2 ^ i % oddPart q.den =
      (q.num % (oddPart q.den : ℤ)).toNat * 2 ^ i' % oddPart q.den) :
    (fun n => periodDigit q (i + n)) = (fun n => periodDigit q (i' + n)) := by
  funext n
  rw [periodDigit_block q i (n + 1) n (by omega), periodDigit_block q i' (n + 1) n (by omega), h]

/-- A periodic sequence: the sum over `c` periods is `c` times one
period. -/
theorem sum_range_mul_of_periodic {F : ℕ → ℝ} {H : ℕ} (hF : ∀ i, F (i + H) = F i) (c : ℕ) :
    ∑ i ∈ Finset.range (H * c), F i = c * ∑ i ∈ Finset.range H, F i := by
  have hF' : ∀ k i, F (H * k + i) = F i := by
    intro k
    induction k with
    | zero => simp
    | succ k ih => intro i; rw [show H * (k + 1) + i = H * k + i + H by ring, hF, ih]
  induction c with
  | zero => simp
  | succ c ih =>
    rw [show H * (c + 1) = H * c + H by ring, Finset.sum_range_add, ih]
    simp only [hF']
    push_cast; ring

/-- The sum of a block function along the doubling orbit, grouped by the
block value `⌊2^r R_i / Q⌋`. -/
theorem sum_truncate_eq (q : ℚ) (r L : ℕ) (G : (Finset.range r → Bool) → ℝ) :
    ∑ i ∈ Finset.range L, G ((Finset.range r).restrict (fun n => periodDigit q (i + n))) =
      ∑ z ∈ Finset.range (2 ^ r), (((Finset.range L).filter (fun i =>
        2 ^ r * ((q.num % (oddPart q.den : ℤ)).toNat * 2 ^ i % oddPart q.den) /
          oddPart q.den = z)).card : ℝ) * G (blockOf r z) := by
  set Q := oddPart q.den
  set N₀ := (q.num % (Q : ℤ)).toNat
  have hQ : 0 < Q := oddPart_den_pos q
  have hblock : ∀ i, (Finset.range r).restrict (fun n => periodDigit q (i + n)) =
      blockOf r (2 ^ r * (N₀ * 2 ^ i % Q) / Q) := by
    intro i
    funext ⟨n, hn⟩
    exact periodDigit_block q i r n (Finset.mem_range.mp hn)
  simp only [hblock]
  rw [← Finset.sum_fiberwise_of_maps_to (s := Finset.range L) (t := Finset.range (2 ^ r))
    (g := fun i => 2 ^ r * (N₀ * 2 ^ i % Q) / Q)]
  · apply Finset.sum_congr rfl
    intro z _
    rw [Finset.sum_congr rfl (g := fun _ => G (blockOf r z)), Finset.sum_const, nsmul_eq_mul]
    intro i hi
    rw [(Finset.mem_filter.mp hi).2]
  · intro i _
    rw [Finset.mem_range, Nat.div_lt_iff_lt_mul hQ]
    exact Nat.mul_lt_mul_of_pos_left (Nat.mod_lt _ hQ) (by positivity)

/-- The numerator residue `N₀ = q.num mod Q` is a unit modulo `Q`. -/
theorem coprime_numerator_residue (q : ℚ) :
    Nat.Coprime (q.num % (oddPart q.den : ℤ)).toNat (oddPart q.den) := by
  set Q := oddPart q.den
  have hQ : 0 < Q := oddPart_den_pos q
  have hdvd : Q ∣ q.den := Dvd.intro_left _ (two_pow_padicValNat_mul_oddPart q.den)
  have hcop : Nat.Coprime q.num.natAbs Q := Nat.Coprime.coprime_dvd_right hdvd q.reduced
  rw [← Nat.isCoprime_iff_coprime]
  have hz : ((q.num % (Q : ℤ)).toNat : ℤ) = q.num % Q :=
    Int.toNat_of_nonneg (Int.emod_nonneg _ (by exact_mod_cast hQ.ne'))
  have hc : IsCoprime q.num (Q : ℤ) := by
    rw [Int.isCoprime_iff_gcd_eq_one]
    simpa [Int.gcd] using hcop
  rw [hz, Int.emod_def]
  have := hc.add_mul_left_left (-(q.num / (Q : ℤ)))
  convert this using 1
  ring

/-- The per-rational estimate: for `oddPart q.den = D 3^a`, the period
measure of `q` integrates `f` to within `2 η + 2^r ‖f‖ / 3^(a-u)` of
fair Bernoulli. -/
theorem period_close (f : BoundedContinuousFunction (ℕ → Bool) ℝ) {r : ℕ} {η : ℝ}
    (htr : ∀ ω, |f ω - f (truncate r ω)| ≤ η) {q : ℚ} {P D a u : ℕ} (hP : 0 < P)
    (h3 : 3 ∣ 2 ^ P - 1) (hu : padicValNat 3 (2 ^ P - 1) = u) (hua : u ≤ a) (hD : 0 < D)
    (hD3 : ¬ 3 ∣ D) (hgD : D * 3 ^ u ∣ 2 ^ P - 1) (hq : oddPart q.den = D * 3 ^ a) :
    |∫ ω, f ω ∂(periodMeasure q) - ∫ ω, f ω ∂fairBernoulli| ≤
      2 * η + 2 ^ r * ‖f‖ / 3 ^ (a - u) := by
  set Q := oddPart q.den with hQdef
  set N₀ := (q.num % (Q : ℤ)).toNat with hN₀def
  set H := periodLength q with hHdef
  set M := 3 ^ (a - u) with hMdef
  have hM : 0 < M := by positivity
  have hQ : 0 < Q := oddPart_den_pos q
  have hN₀ : Nat.Coprime N₀ (D * 3 ^ a) := hq ▸ coprime_numerator_residue q
  -- `2^(M P) ≡ 1 (mod Q)`
  have hg : 1 < 2 ^ P := Nat.one_lt_two_pow hP.ne'
  have h3g := not_three_dvd_of_three_dvd_sub_one hg h3
  have hpowM : D * 3 ^ a ∣ (2 ^ P) ^ M - 1 := by
    have hD1 : D ∣ (2 ^ P) ^ M - 1 := by
      have h1 : D ∣ 2 ^ P - 1 := (Dvd.intro _ rfl).trans hgD
      have h2 : 2 ^ P - 1 ∣ (2 ^ P) ^ M - 1 := by
        simpa [one_pow] using Nat.sub_dvd_pow_sub_pow (2 ^ P) 1 M
      exact h1.trans h2
    have h3a : 3 ^ a ∣ (2 ^ P) ^ M - 1 := by
      have : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
      have hlte : padicValNat 3 ((2 ^ P) ^ M - 1 ^ M) =
          padicValNat 3 (2 ^ P - 1) + padicValNat 3 M :=
        padicValNat.pow_sub_pow (by decide) hg h3 h3g hM.ne'
      rw [one_pow, hu, hMdef, padicValNat.prime_pow, show u + (a - u) = a by omega] at hlte
      rw [← hlte]
      exact pow_padicValNat_dvd
    have hcop : Nat.Coprime D (3 ^ a) :=
      Nat.Coprime.pow_right _ ((Nat.Prime.coprime_iff_not_dvd Nat.prime_three).mpr hD3).symm
    exact hcop.mul_dvd_of_dvd_of_dvd hD1 h3a
  have hMP : 0 < M * P := Nat.mul_pos hM hP
  have hpow1 : (2 : ZMod Q) ^ (M * P) = 1 := by
    have h1 : 1 ≤ (2 ^ P) ^ M := Nat.one_le_pow _ _ (by positivity)
    have hmod : 1 ≡ (2 ^ P) ^ M [MOD Q] := by
      rw [hq]; exact (Nat.modEq_iff_dvd' h1).mpr hpowM
    have := (ZMod.natCast_eq_natCast_iff _ _ Q).mpr hmod
    push_cast at this
    rw [mul_comm, pow_mul]
    exact this.symm
  have hHdvd : H ∣ M * P := orderOf_dvd_of_pow_eq_one hpow1
  have hHpos : 0 < H := orderOf_pos_iff.mpr (isOfFinOrder_iff_pow_eq_one.mpr ⟨_, hMP, hpow1⟩)
  obtain ⟨c, hc⟩ := hHdvd
  -- periodicity of the shifted expansion
  have hper : ∀ i, f (fun n => periodDigit q (i + H + n)) = f (fun n => periodDigit q (i + n)) := by
    intro i
    congr 1
    apply shift_eq_of_mod_eq
    have h2H : 2 ^ H % Q = 1 % Q := by
      have := pow_orderOf_eq_one (2 : ZMod Q)
      have h' : ((2 ^ H : ℕ) : ZMod Q) = ((1 : ℕ) : ZMod Q) := by push_cast; exact this
      exact (ZMod.natCast_eq_natCast_iff' _ _ _).mp h'
    have : N₀ * 2 ^ i * 2 ^ H ≡ N₀ * 2 ^ i * 1 [MOD Q] := Nat.ModEq.mul_left _ h2H
    rw [mul_one, mul_assoc, ← pow_add] at this
    exact this
  -- the period average over `M P` terms
  have hν : ∫ ω, f ω ∂(periodMeasure q) =
      ((M * P : ℕ) : ℝ)⁻¹ * ∑ i ∈ Finset.range (M * P), f (fun n => periodDigit q (i + n)) := by
    rw [integral_periodMeasure, hc, sum_range_mul_of_periodic hper c]
    have hc0 : (c : ℝ) ≠ 0 := by
      rintro h; norm_cast at h; subst h; simp at hc; omega
    have hH0 : (H : ℝ) ≠ 0 := by positivity
    rw [← hHdef]
    push_cast
    field_simp
  -- the truncated average, grouped by blocks
  set g : ℕ → ℝ := fun z => f (extendBlock r (blockOf r z)) with hgdef
  set cnt : ℕ → ℕ := fun z => ((Finset.range (M * P)).filter (fun i =>
      2 ^ r * (N₀ * 2 ^ i % Q) / Q = z)).card with hcnt
  have hT : ∑ i ∈ Finset.range (M * P), f (truncate r (fun n => periodDigit q (i + n))) =
      ∑ z ∈ Finset.range (2 ^ r), (cnt z : ℝ) * g z :=
    sum_truncate_eq q r (M * P) (fun x => f (extendBlock r x))
  have hB : ∫ ω, f (truncate r ω) ∂fairBernoulli =
      ∑ z ∈ Finset.range (2 ^ r), (2⁻¹ : ℝ) ^ r * g z := by
    rw [integral_truncate_fairBernoulli,
      sum_blocks_eq r (fun x => (2⁻¹ : ℝ) ^ r * f (extendBlock r x))]
  have hcz : ∀ z ∈ Finset.range (2 ^ r), |(cnt z : ℝ) - (M * P : ℕ) / 2 ^ r| < P := by
    intro z hz
    have := freq_bound (r := r) (z := z) hP h3 hu hua hD hgD hN₀ (Finset.mem_range.mp hz)
    simp only [hcnt]
    rw [hq]
    exact this
  have hMP' : (0 : ℝ) < ((M * P : ℕ) : ℝ) := by exact_mod_cast hMP
  -- three comparisons
  have hFT : |((M * P : ℕ) : ℝ)⁻¹ * ∑ i ∈ Finset.range (M * P), f (fun n => periodDigit q (i + n)) -
      ((M * P : ℕ) : ℝ)⁻¹ *
        ∑ i ∈ Finset.range (M * P), f (truncate r (fun n => periodDigit q (i + n)))| ≤ η := by
    rw [← mul_sub, ← Finset.sum_sub_distrib, abs_mul, abs_inv, Nat.abs_cast]
    calc ((M * P : ℕ) : ℝ)⁻¹ * |∑ i ∈ Finset.range (M * P), (f (fun n => periodDigit q (i + n)) -
          f (truncate r (fun n => periodDigit q (i + n))))|
        ≤ ((M * P : ℕ) : ℝ)⁻¹ * ∑ i ∈ Finset.range (M * P), η := by
          gcongr
          exact (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum fun i _ => htr _)
      _ = η := by
          rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul]
          field_simp
  have hTB : |((M * P : ℕ) : ℝ)⁻¹ *
        ∑ i ∈ Finset.range (M * P), f (truncate r (fun n => periodDigit q (i + n))) -
      ∑ z ∈ Finset.range (2 ^ r), (2⁻¹ : ℝ) ^ r * g z| ≤ 2 ^ r * ‖f‖ / 3 ^ (a - u) := by
    rw [hT, Finset.mul_sum, ← Finset.sum_sub_distrib]
    calc |∑ z ∈ Finset.range (2 ^ r),
          (((M * P : ℕ) : ℝ)⁻¹ * ((cnt z : ℝ) * g z) - (2⁻¹ : ℝ) ^ r * g z)|
        ≤ ∑ z ∈ Finset.range (2 ^ r),
          |((M * P : ℕ) : ℝ)⁻¹ * ((cnt z : ℝ) * g z) - (2⁻¹ : ℝ) ^ r * g z| :=
          Finset.abs_sum_le_sum_abs _ _
      _ ≤ ∑ z ∈ Finset.range (2 ^ r), ‖f‖ / 3 ^ (a - u) := by
          apply Finset.sum_le_sum
          intro z hz
          have hrw : ((M * P : ℕ) : ℝ)⁻¹ * ((cnt z : ℝ) * g z) - (2⁻¹ : ℝ) ^ r * g z =
              (((cnt z : ℝ) - (M * P : ℕ) / 2 ^ r) / ((M * P : ℕ) : ℝ)) * g z := by
            rw [inv_pow]
            field_simp
          rw [hrw, abs_mul, abs_div, abs_of_pos hMP']
          have hgz : |g z| ≤ ‖f‖ := by
            rw [← Real.norm_eq_abs]; exact f.norm_coe_le_norm _
          have hc := (hcz z hz).le
          have hdiv : |(cnt z : ℝ) - (M * P : ℕ) / 2 ^ r| / ((M * P : ℕ) : ℝ) ≤
              1 / 3 ^ (a - u) := by
            rw [div_le_div_iff₀ hMP' (by positivity)]
            calc |(cnt z : ℝ) - (M * P : ℕ) / 2 ^ r| * 3 ^ (a - u) ≤ P * 3 ^ (a - u) :=
                  mul_le_mul_of_nonneg_right hc (by positivity)
              _ = 1 * ((M * P : ℕ) : ℝ) := by rw [hMdef]; push_cast; ring
          calc |(cnt z : ℝ) - (M * P : ℕ) / 2 ^ r| / ((M * P : ℕ) : ℝ) * |g z|
              ≤ 1 / 3 ^ (a - u) * ‖f‖ := by
                apply mul_le_mul hdiv hgz (abs_nonneg _) (by positivity)
            _ = ‖f‖ / 3 ^ (a - u) := by ring
      _ = 2 ^ r * ‖f‖ / 3 ^ (a - u) := by
          rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul]
          push_cast; ring
  have hBI : |∫ ω, f (truncate r ω) ∂fairBernoulli - ∫ ω, f ω ∂fairBernoulli| ≤ η := by
    set ftr := f.compContinuous ⟨truncate r, continuous_truncate r⟩
    have hftr : ∀ ω, ftr ω = f (truncate r ω) := fun ω => rfl
    simp only [← hftr]
    rw [← integral_sub (ftr.integrable _) (f.integrable _)]
    have := norm_integral_le_of_norm_le_const (μ := fairBernoulli) (C := η)
      (f := fun ω => ftr ω - f ω)
      (Filter.Eventually.of_forall (fun ω => by
        rw [Real.norm_eq_abs, hftr, abs_sub_comm]; exact htr ω))
    simpa using this
  have hBI' : |∑ z ∈ Finset.range (2 ^ r), (2⁻¹ : ℝ) ^ r * g z - ∫ ω, f ω ∂fairBernoulli| ≤ η := by
    rw [← hB]; exact hBI
  rw [hν]
  calc |((M * P : ℕ) : ℝ)⁻¹ * ∑ i ∈ Finset.range (M * P), f (fun n => periodDigit q (i + n)) -
        ∫ ω, f ω ∂fairBernoulli|
      ≤ |((M * P : ℕ) : ℝ)⁻¹ * ∑ i ∈ Finset.range (M * P), f (fun n => periodDigit q (i + n)) -
          ((M * P : ℕ) : ℝ)⁻¹ *
            ∑ i ∈ Finset.range (M * P), f (truncate r (fun n => periodDigit q (i + n)))| +
        |((M * P : ℕ) : ℝ)⁻¹ *
            ∑ i ∈ Finset.range (M * P), f (truncate r (fun n => periodDigit q (i + n))) -
          ∑ z ∈ Finset.range (2 ^ r), (2⁻¹ : ℝ) ^ r * g z| +
        |∑ z ∈ Finset.range (2 ^ r), (2⁻¹ : ℝ) ^ r * g z - ∫ ω, f ω ∂fairBernoulli| := by
        have := abs_sub_le (((M * P : ℕ) : ℝ)⁻¹ *
          ∑ i ∈ Finset.range (M * P), f (fun n => periodDigit q (i + n)))
          (((M * P : ℕ) : ℝ)⁻¹ *
            ∑ i ∈ Finset.range (M * P), f (truncate r (fun n => periodDigit q (i + n))))
          (∫ ω, f ω ∂fairBernoulli)
        have := abs_sub_le (((M * P : ℕ) : ℝ)⁻¹ *
            ∑ i ∈ Finset.range (M * P), f (truncate r (fun n => periodDigit q (i + n))))
          (∑ z ∈ Finset.range (2 ^ r), (2⁻¹ : ℝ) ^ r * g z) (∫ ω, f ω ∂fairBernoulli)
        linarith
    _ ≤ η + 2 ^ r * ‖f‖ / 3 ^ (a - u) + η := by linarith
    _ = 2 * η + 2 ^ r * ‖f‖ / 3 ^ (a - u) := by ring

/-! ## The denominators of the leading coefficients -/

/-- The odd part of a nonzero number is odd. -/
theorem not_two_dvd_oddPart {n : ℕ} (hn : n ≠ 0) : ¬ 2 ∣ oddPart n := by
  rintro ⟨k, hk⟩
  have h1 := two_pow_padicValNat_mul_oddPart n
  have : 2 ^ (padicValNat 2 n + 1) ∣ n :=
    ⟨k, calc n = 2 ^ padicValNat 2 n * oddPart n := h1.symm
      _ = 2 ^ padicValNat 2 n * (2 * k) := by rw [hk]
      _ = 2 ^ (padicValNat 2 n + 1) * k := by ring⟩
  exact pow_succ_padicValNat_not_dvd hn this

/-- The odd denominator part of `C_t = 2^(t+j) A / 3^t` is `D 3^a` with
`D` a fixed-type divisor (`D ∣ oddPart A.den`, `3 ∤ D`) and
`a ≥ t - |num A|`. -/
theorem leadCoeff_den {A : ℚ} (hA : A ≠ 0) (t j : ℕ) :
    ∃ D a : ℕ, oddPart (leadCoeff A t j).den = D * 3 ^ a ∧ 0 < D ∧ ¬ 3 ∣ D ∧
      D ∣ oddPart A.den ∧ t ≤ a + A.num.natAbs := by
  set C := leadCoeff A t j with hCdef
  have hC : C ≠ 0 := by rw [hCdef, leadCoeff]; positivity
  -- `C.num 3^t A.den = 2^(t+j) A.num C.den`
  have hrel : C.num.natAbs * (3 ^ t * A.den) = 2 ^ (t + j) * A.num.natAbs * C.den := by
    have hq : (C.num : ℚ) * 3 ^ t * A.den = 2 ^ (t + j) * A.num * C.den := by
      have h1 : C * 3 ^ t = 2 ^ (t + j) * A := by rw [hCdef, leadCoeff]; field_simp
      rw [← Rat.num_div_den C, ← Rat.num_div_den A] at h1
      have hCd : (C.den : ℚ) ≠ 0 := by positivity
      have hAd : (A.den : ℚ) ≠ 0 := by positivity
      field_simp at h1
      linear_combination h1
    have hz : C.num * 3 ^ t * A.den = 2 ^ (t + j) * A.num * C.den := by exact_mod_cast hq
    have := congrArg Int.natAbs hz
    simp only [Int.natAbs_mul, Int.natAbs_pow, Int.natAbs_natCast] at this
    rw [← mul_assoc]
    exact this
  have hd : C.den ∣ 3 ^ t * A.den :=
    (Nat.Coprime.symm C.reduced).dvd_of_dvd_mul_left
      ⟨2 ^ (t + j) * A.num.natAbs, by rw [hrel]; ring⟩
  have h3t : 3 ^ t ∣ A.num.natAbs * C.den := by
    have h1 : 3 ^ t ∣ 2 ^ (t + j) * (A.num.natAbs * C.den) :=
      ⟨C.num.natAbs * A.den, by rw [← mul_assoc, ← hrel]; ring⟩
    exact (Nat.Coprime.pow _ _ (by norm_num : Nat.Coprime 3 2)).dvd_of_dvd_mul_left h1
  set Q := oddPart C.den with hQdef
  obtain ⟨v, hQd⟩ : ∃ v, C.den = 2 ^ v * Q := ⟨_, (two_pow_padicValNat_mul_oddPart _).symm⟩
  have hQ0 : Q ≠ 0 := (oddPart_den_pos C).ne'
  have hQodd : ¬ 2 ∣ Q := not_two_dvd_oddPart C.den_nz
  obtain ⟨a, D, hD3, hQD⟩ := Nat.exists_eq_pow_mul_and_not_dvd hQ0 3 (by norm_num)
  have hD0 : 0 < D := by
    rcases Nat.eq_zero_or_pos D with h | h
    · rw [h, mul_zero] at hQD; exact absurd hQD hQ0
    · exact h
  refine ⟨D, a, by rw [hQD, mul_comm], hD0, hD3, ?_, ?_⟩
  · -- `D ∣ oddPart A.den`
    have hDd : D ∣ 3 ^ t * A.den :=
      Nat.dvd_trans (⟨2 ^ v * 3 ^ a, by rw [hQd, hQD]; ring⟩ : D ∣ C.den) hd
    have hDA : D ∣ A.den :=
      (Nat.Coprime.pow_right _ ((Nat.Prime.coprime_iff_not_dvd Nat.prime_three).mpr hD3).symm
        ).dvd_of_dvd_mul_left hDd
    have hD2 : ¬ 2 ∣ D := fun h => hQodd (h.trans (Dvd.intro_left _ hQD.symm))
    have hcop : Nat.Coprime D (2 ^ padicValNat 2 A.den) :=
      Nat.Coprime.pow_right _ ((Nat.Prime.coprime_iff_not_dvd Nat.prime_two).mpr hD2).symm
    rw [← two_pow_padicValNat_mul_oddPart A.den] at hDA
    exact hcop.dvd_of_dvd_mul_left hDA
  · -- `t ≤ a + |num A|`
    by_contra hlt
    push Not at hlt
    have hAn : A.num.natAbs ≠ 0 := by simpa using hA
    have h3' : 3 ^ a * 3 ^ (t - a) ∣ 3 ^ a * (A.num.natAbs * 2 ^ v * D) := by
      rw [← pow_add, show a + (t - a) = t by omega]
      refine h3t.trans ⟨1, ?_⟩
      rw [hQd, hQD]; ring
    have h3'' := Nat.dvd_of_mul_dvd_mul_left (by positivity) h3'
    have hcop : Nat.Coprime (3 ^ (t - a)) (2 ^ v * D) :=
      Nat.Coprime.pow_left _ (Nat.Coprime.mul_right (Nat.Coprime.pow_right _ (by norm_num))
        ((Nat.Prime.coprime_iff_not_dvd Nat.prime_three).mpr hD3))
    rw [mul_assoc] at h3''
    have h3n : 3 ^ (t - a) ∣ A.num.natAbs := hcop.dvd_of_dvd_mul_right h3''
    have := Nat.le_of_dvd (Nat.pos_of_ne_zero hAn) h3n
    have := Nat.lt_pow_self (n := t - a) (by norm_num : 1 < 3)
    omega

/-! ## Normal periods -/

/-- The period measures of `C_t` tend to fair Bernoulli, uniformly over
every rational with the same odd denominator part. -/
theorem normalPeriods {A : ℚ} (hA : A ≠ 0) (j : ℕ → ℕ) : NormalPeriods A j := by
  intro f ε hε
  obtain ⟨r, hr⟩ := exists_truncate_close f (η := ε / 4) (by linarith)
  set F := oddPart A.den with hFdef
  have hF0 : 0 < F := oddPart_den_pos A
  have hF2 : Nat.Coprime 2 F :=
    (Nat.Prime.coprime_iff_not_dvd Nat.prime_two).mpr (not_two_dvd_oddPart A.den_nz)
  set P := 2 * Nat.totient F with hPdef
  have hP : 0 < P := by have := Nat.totient_pos.mpr hF0; omega
  set u := padicValNat 3 (2 ^ P - 1) with hudef
  have h1P : 1 ≤ 2 ^ P := Nat.one_le_two_pow
  have h3 : 3 ∣ 2 ^ P - 1 := by
    have : 4 ^ Nat.totient F ≡ 1 ^ Nat.totient F [MOD 3] := Nat.ModEq.pow _ (by decide)
    rw [one_pow] at this
    have h4 : 2 ^ P = 4 ^ Nat.totient F := by rw [hPdef, pow_mul]; norm_num
    rw [h4]
    exact (Nat.modEq_iff_dvd' (Nat.one_le_pow _ _ (by norm_num))).mp this.symm
  have hFP : F ∣ 2 ^ P - 1 := by
    have h := Nat.ModEq.pow_totient hF2
    have h2 : 2 ^ P ≡ 1 [MOD F] := by
      rw [hPdef, mul_comm, pow_mul]; simpa using h.pow 2
    exact (Nat.modEq_iff_dvd' h1P).mp h2.symm
  have h3u : 3 ^ u ∣ 2 ^ P - 1 := pow_padicValNat_dvd
  -- the depth beyond which the error term is below `ε / 4`
  obtain ⟨K, hK⟩ := exists_nat_gt (2 ^ r * ‖f‖ * 4 / ε)
  refine ⟨A.num.natAbs + u + K, fun t ht q hq => ?_⟩
  obtain ⟨D, a, hQ, hD0, hD3, hDF, hta⟩ := leadCoeff_den hA t (j t)
  have hua : u ≤ a := by omega
  have hgD : D * 3 ^ u ∣ 2 ^ P - 1 :=
    Nat.Coprime.mul_dvd_of_dvd_of_dvd
      (Nat.Coprime.pow_right _ ((Nat.Prime.coprime_iff_not_dvd Nat.prime_three).mpr hD3).symm)
      (hDF.trans hFP) h3u
  have hclose := period_close f hr hP h3 rfl hua hD0 hD3 hgD (hq.trans hQ)
  have hKa : (K : ℝ) < 3 ^ (a - u) := by
    have : K < 3 ^ (a - u) :=
      lt_of_lt_of_le (Nat.lt_pow_self (by norm_num)) (Nat.pow_le_pow_right (by norm_num) (by omega))
    exact_mod_cast this
  have herr : 2 ^ r * ‖f‖ / 3 ^ (a - u) ≤ ε / 4 := by
    rw [div_le_iff₀ (by positivity)]
    have hK' : 2 ^ r * ‖f‖ * 4 / ε < K := hK
    rw [div_lt_iff₀ hε] at hK'
    nlinarith [norm_nonneg f]
  linarith

/-! ## Integral inverse segments -/

/-- The odd phase: if `x + 1 = 2^t w`, the first `t` shortcut iterates
are odd and `T^i(x) + 1 = 3^i 2^(t-i) w`. -/
theorem odd_phase {x t w : ℕ} (hw : 0 < w) (hx : x + 1 = 2 ^ t * w) :
    ∀ i ≤ t, collatzT^[i] x + 1 = 3 ^ i * 2 ^ (t - i) * w ∧ (i < t → Odd (collatzT^[i] x)) := by
  intro i
  induction i with
  | zero =>
    intro _
    refine ⟨by simpa using hx, fun ht => ?_⟩
    simp only [Function.iterate_zero, id_eq]
    have hm : 0 < 2 ^ (t - 1) * w := by positivity
    have : x + 1 = 2 * (2 ^ (t - 1) * w) := by
      rw [hx, ← mul_assoc, ← pow_succ']; congr 2; omega
    rw [Nat.odd_iff]; omega
  | succ i ih =>
    intro hi
    obtain ⟨h1, -⟩ := ih (by omega)
    set v := collatzT^[i] x
    have hm : 0 < 3 ^ i * 2 ^ (t - i - 1) * w := by positivity
    obtain ⟨s, hs⟩ : ∃ s, t - i = s + 1 := ⟨t - i - 1, by omega⟩
    have hs' : t - i - 1 = s := by omega
    have hv : v + 1 = 2 * (3 ^ i * 2 ^ (t - i - 1) * w) := by
      rw [hs', h1, hs, pow_succ]; ring
    have hvodd : v % 2 = 1 := by omega
    have hstep : collatzT^[i + 1] x = (3 * v + 1) / 2 := by
      rw [Function.iterate_succ_apply', collatzT_of_odd hvodd]
    have hval : collatzT^[i + 1] x + 1 = 3 ^ (i + 1) * 2 ^ (t - (i + 1)) * w := by
      rw [hstep, show t - (i + 1) = t - i - 1 by omega, pow_succ]
      have : 3 ^ i * 3 * 2 ^ (t - i - 1) * w = 3 * (3 ^ i * 2 ^ (t - i - 1) * w) := by ring
      rw [this]; omega
    refine ⟨hval, fun hit => ?_⟩
    have hm' : 0 < 3 ^ (i + 1) * 2 ^ (t - (i + 1) - 1) * w := by positivity
    obtain ⟨s₁, hs₁⟩ : ∃ s₁, t - (i + 1) = s₁ + 1 := ⟨t - (i + 1) - 1, by omega⟩
    have hs₁' : t - (i + 1) - 1 = s₁ := by omega
    have : collatzT^[i + 1] x + 1 = 2 * (3 ^ (i + 1) * 2 ^ (t - (i + 1) - 1) * w) := by
      rw [hs₁', hval, hs₁, pow_succ]; ring
    rw [Nat.odd_iff]; omega

/-- The even phase: `j` halvings from `2^j n` to `n`. -/
theorem even_phase (n j : ℕ) :
    ∀ i ≤ j, collatzT^[i] (2 ^ j * n) = 2 ^ (j - i) * n ∧ (i < j → Even (collatzT^[i] (2 ^ j * n))) := by
  intro i
  induction i with
  | zero =>
    intro _
    refine ⟨by simp, fun hj => ?_⟩
    simp only [Function.iterate_zero, id_eq]
    exact (Nat.even_pow.mpr ⟨even_two, by omega⟩).mul_right _
  | succ i ih =>
    intro hi
    obtain ⟨h1, h2⟩ := ih (by omega)
    have hev := h2 (by omega)
    have hval : collatzT^[i + 1] (2 ^ j * n) = 2 ^ (j - (i + 1)) * n := by
      rw [Function.iterate_succ_apply', collatzT_of_even (Nat.even_iff.mp hev), h1,
        show j - i = j - (i + 1) + 1 by omega, pow_succ]
      rw [mul_comm (2 ^ (j - (i + 1))) 2, mul_assoc, Nat.mul_div_cancel_left _ (by norm_num)]
    refine ⟨hval, fun hij => ?_⟩
    rw [hval]
    exact (Nat.even_pow.mpr ⟨even_two, by omega⟩).mul_right _

/-- The inverse segment: if `3^(t+1) ∣ y + 1` with `y = 2^j n`, then
`x = 2^t (y+1)/3^t - 1` is a positive unit making `t` odd shortcut steps
and then `j` even steps to `n`. -/
theorem inverse_segment {t j n : ℕ} (hdiv : 3 ^ (t + 1) ∣ 2 ^ j * n + 1) :
    ∃ x : ℕ, (x : ℚ) = inverseSource t j n ∧ 0 < x ∧ ¬ 3 ∣ x ∧
      (∀ i < t, Odd (collatzT^[i] x)) ∧ (∀ i < j, Even (collatzT^[t + i] x)) ∧
      collatzT^[t + j] x = n := by
  obtain ⟨c, hc⟩ := hdiv
  have hc0 : 0 < c := by
    rcases Nat.eq_zero_or_pos c with h | h
    · rw [h, mul_zero] at hc; omega
    · exact h
  have hpos : 3 ≤ 2 ^ t * (3 * c) := by
    have := Nat.one_le_two_pow (n := t)
    nlinarith
  set x := 2 ^ t * (3 * c) - 1 with hxdef
  have hx1 : x + 1 = 2 ^ t * (3 * c) := by omega
  obtain ⟨hodd₁, hodd₂⟩ := odd_phase (by omega : 0 < 3 * c) hx1 t le_rfl
  have hyt : collatzT^[t] x = 2 ^ j * n := by
    have : 3 ^ t * 2 ^ (t - t) * (3 * c) = 3 ^ (t + 1) * c := by rw [Nat.sub_self]; ring
    rw [this, ← hc] at hodd₁
    omega
  refine ⟨x, ?_, by omega, ?_, fun i hi => (odd_phase (by omega) hx1 i hi.le).2 hi, ?_, ?_⟩
  · rw [inverseSource]
    have hxq : (x : ℚ) + 1 = 2 ^ t * (3 * c) := by exact_mod_cast hx1
    have hcq : (2 : ℚ) ^ j * n + 1 = 3 ^ (t + 1) * c := by exact_mod_cast hc
    rw [hcq]
    field_simp
    linear_combination (3 ^ t) * hxq
  · intro h3
    have : 3 ∣ x + 1 := ⟨2 ^ t * c, by rw [hx1]; ring⟩
    omega
  · intro i hi
    rw [add_comm t i, Function.iterate_add_apply, hyt]
    exact (even_phase n j i hi.le).2 hi
  · rw [add_comm t j, Function.iterate_add_apply, hyt, (even_phase n j j le_rfl).1, Nat.sub_self, pow_zero,
      one_mul]

/-- `2` generates the units modulo `3^(t+1)`: for `3 ∤ ρ` some `2^j ρ`
is `-1` modulo `3^(t+1)`. -/
theorem exists_two_pow_mul_eq_neg_one {ρ : ℕ} (hρ : ¬ 3 ∣ ρ) (t : ℕ) :
    ∃ j : ℕ, 3 ^ (t + 1) ∣ 2 ^ j * ρ + 1 := by
  have hfact : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
  have hu : padicValNat 3 (4 - 1) = 1 := by norm_num
  -- the residue `c ≡ 2 (mod 3)`: `ρ` itself or `2 ρ`
  obtain ⟨c, e, hce, hc3⟩ : ∃ c e : ℕ, c = 2 ^ e * ρ ∧ c % 3 = 2 := by
    rcases (by omega : ρ % 3 = 1 ∨ ρ % 3 = 2) with h | h
    · exact ⟨2 * ρ, 1, by ring, by omega⟩
    · exact ⟨ρ, 0, by ring, h⟩
  have hcop : Nat.Coprime c (1 * 3 ^ (t + 1)) := by
    rw [one_mul]
    exact Nat.Coprime.pow_right _ ((Nat.Prime.coprime_iff_not_dvd Nat.prime_three).mpr
      (by omega)).symm
  have himg := orbit_image (g := 4) (D := 1) (a := t + 1) (u := 1) (c := c) (by norm_num)
    (by norm_num) hu (by omega) (by norm_num) (by norm_num) hcop
  have hmem : 3 ^ (t + 1) - 1 ∈
      (Finset.range (3 ^ (t + 1 - 1))).image (fun m => c % (1 * 3 ^ 1) + 1 * 3 ^ 1 * m) := by
    rw [Finset.mem_image]
    refine ⟨3 ^ t - 1, ?_, ?_⟩
    · simp only [Nat.add_sub_cancel, Finset.mem_range]
      have := Nat.one_le_pow t 3 (by norm_num); omega
    · have := Nat.one_le_pow t 3 (by norm_num)
      rw [pow_succ]; simp only [one_mul]; omega
  rw [← himg, Finset.mem_image] at hmem
  obtain ⟨m, -, hm⟩ := hmem
  refine ⟨2 * m + e, ?_⟩
  have h1 : 1 ≤ 3 ^ (t + 1) := Nat.one_le_pow _ _ (by norm_num)
  have hrw : 2 ^ (2 * m + e) * ρ = c * 4 ^ m := by
    rw [hce, pow_add, pow_mul]; norm_num; ring
  rw [hrw]
  rw [one_mul] at hm
  have := Nat.div_add_mod (c * 4 ^ m) (3 ^ (t + 1))
  exact ⟨c * 4 ^ m / 3 ^ (t + 1) + 1, by rw [mul_add, mul_one]; omega⟩

/-- Pigeonhole: an infinite set has an infinite residue class. -/
theorem exists_infinite_residue {E : Set ℕ} (hE : E.Infinite) (f : ℕ → ℕ) {N : ℕ} (hN : 0 < N) :
    ∃ ρ < N, {k ∈ E | f k % N = ρ}.Infinite := by
  by_contra h
  push Not at h
  apply hE
  have hfin : (⋃ ρ ∈ Finset.range N, {k ∈ E | f k % N = ρ}).Finite :=
    Set.Finite.biUnion (Finset.finite_toSet _) (fun ρ hρ => h ρ (Finset.mem_range.mp hρ))
  refine hfin.subset fun k hk => ?_
  simp only [Set.mem_iUnion, Finset.mem_range, Set.mem_ofPred_eq]
  exact ⟨f k % N, Nat.mod_lt _ hN, hk, rfl⟩

/-! ## Bounded end pieces -/

theorem binTail_length (x : ℕ) : (binTail x).length = x.size - 1 := by
  simp [binTail, Nat.size_eq_bits_len]

/-- Entry `i` of `b(x)` is bit `size x - 2 - i` of `x`. -/
theorem binTail_getElem (x i : ℕ) (h : i < (binTail x).length) :
    (binTail x)[i] = x.testBit (x.size - 2 - i) := by
  have hl := binTail_length x
  have hb := Nat.size_eq_bits_len x
  simp only [binTail, List.getElem_tail, List.getElem_reverse]
  rw [Nat.testBit_eq_inth, List.getI_eq_getElem _ (by omega)]
  congr 1
  omega

/-- Cutting a list into a prefix of length `n - hi`, a middle of length
`hi - lo` and a suffix of length `lo`. -/
theorem list_split {α : Type} (L M : List α) {n lo hi : ℕ} (hn : L.length = n) (hlo : lo ≤ hi)
    (hhi : hi ≤ n) (hM : M.length = hi - lo)
    (hget : ∀ k (hk : k < M.length), M[k] = L[n - hi + k]'(by omega)) :
    L = L.take (n - hi) ++ M ++ L.drop (n - lo) := by
  have hmid : M = (L.drop (n - hi)).take (hi - lo) := by
    apply List.ext_getElem
    · simp [hM, hn]; omega
    · intro k h1 h2
      rw [hget k h1, List.getElem_take, List.getElem_drop]
  have hdd : (L.drop (n - hi)).drop (hi - lo) = L.drop (n - lo) := by
    rw [List.drop_drop]; congr 1; omega
  rw [hmid]
  calc L = L.take (n - hi) ++ L.drop (n - hi) := (List.take_append_drop _ _).symm
    _ = L.take (n - hi) ++ ((L.drop (n - hi)).take (hi - lo) ++
          (L.drop (n - hi)).drop (hi - lo)) := by
          rw [List.take_append_drop (hi - lo) (L.drop (n - hi))]
    _ = _ := by rw [hdd, ← List.append_assoc]

/-- Beyond the preperiod, the fractional part of `C 2^m` stays at least
`1/Q` away from the integers, `Q = oddPart C.den > 1`. -/
theorem fract_bounds {C : ℚ} (hQ : 1 < oddPart C.den) {m : ℕ} (hm : padicValNat 2 C.den ≤ m) :
    (1 : ℚ) / oddPart C.den ≤ Int.fract (C * 2 ^ m) ∧
      Int.fract (C * 2 ^ m) ≤ 1 - 1 / oddPart C.den := by
  set Q := oddPart C.den with hQdef
  set e := padicValNat 2 C.den with he
  have hden : C.den = 2 ^ e * Q := (two_pow_padicValNat_mul_oddPart C.den).symm
  have hQ0 : (0 : ℚ) < Q := by exact_mod_cast (show 0 < Q by omega)
  have hrw : C * 2 ^ m = ((C.num * 2 ^ (m - e) : ℤ) : ℚ) / ((Q : ℕ) : ℚ) := by
    conv_lhs => rw [← Rat.num_div_den C, hden]
    have : (2 : ℚ) ^ m = 2 ^ e * 2 ^ (m - e) := by rw [← pow_add]; congr 1; omega
    push_cast
    rw [this]
    field_simp
  rw [hrw, Int.fract_div_intCast_eq_div_intCast_mod]
  set ρ := C.num * 2 ^ (m - e) % (Q : ℤ) with hρ
  have hρ0 : 0 ≤ ρ := Int.emod_nonneg _ (by exact_mod_cast (show Q ≠ 0 by omega))
  have hρQ : ρ < Q := Int.emod_lt_of_pos _ (by exact_mod_cast (show 0 < Q by omega))
  have hρne : ρ ≠ 0 := by
    intro h0
    have hdvd : (Q : ℤ) ∣ C.num * 2 ^ (m - e) := Int.dvd_of_emod_eq_zero h0
    have hdvd' : Q ∣ C.num.natAbs * 2 ^ (m - e) := by
      have := Int.natAbs_dvd_natAbs.mpr hdvd
      simpa [Int.natAbs_mul, Int.natAbs_pow] using this
    have hQodd : Nat.Coprime Q (2 ^ (m - e)) :=
      Nat.Coprime.pow_right _ ((Nat.Prime.coprime_iff_not_dvd Nat.prime_two).mpr
        (not_two_dvd_oddPart C.den_nz)).symm
    have h1 : Q ∣ C.num.natAbs := hQodd.dvd_of_dvd_mul_right hdvd'
    have h2 : Q ∣ C.den := ⟨2 ^ e, by rw [hden]; ring⟩
    have := Nat.eq_one_of_dvd_coprimes C.reduced h1 h2
    omega
  have hρ1 : (1 : ℚ) ≤ ρ := by exact_mod_cast (show (1 : ℤ) ≤ ρ by omega)
  have hρ2 : (ρ : ℚ) ≤ Q - 1 := by
    have : ρ ≤ (Q : ℤ) - 1 := by omega
    exact_mod_cast this
  constructor
  · exact div_le_div_of_nonneg_right hρ1 hQ0.le
  · rw [one_sub_div hQ0.ne']
    exact div_le_div_of_nonneg_right hρ2 hQ0.le

/-- A bounded perturbation leaves the middle bits: if `x = C 2^X + B'`
with `|B'| ≤ K`, bit `p` of `x` is the binary digit `X - p` of `C`
whenever `2^p ≥ (K+1) Q` and `X - p` is past the preperiod. -/
theorem testBit_eq_fracDigit {C B' : ℚ} (hQ : 1 < oddPart C.den) {K X p x : ℕ}
    (hB : |B'| ≤ K) (hx : (x : ℚ) = C * 2 ^ X + B') (hp : (K + 1) * oddPart C.den ≤ 2 ^ p)
    (hpX : p + padicValNat 2 C.den ≤ X) :
    x.testBit p = fracDigit C (X - p) := by
  set Q := oddPart C.den with hQdef
  set m := X - p with hmdef
  obtain ⟨h1, h2⟩ := fract_bounds hQ (m := m) (by omega)
  set y := C * 2 ^ m with hydef
  have hQ0 : (0 : ℚ) < Q := by exact_mod_cast (show 0 < Q by omega)
  have hp0 : (0 : ℚ) < 2 ^ p := by positivity
  have hxy : (x : ℚ) / 2 ^ p = y + B' / 2 ^ p := by
    rw [hx, hydef]
    have : (2 : ℚ) ^ X = 2 ^ m * 2 ^ p := by rw [← pow_add]; congr 1; omega
    rw [this]
    field_simp
  have hδ : |B' / 2 ^ p| < 1 / Q := by
    rw [abs_div, abs_of_pos hp0, div_lt_div_iff₀ hp0 hQ0, one_mul]
    have hpq : (((K + 1) * Q : ℕ) : ℚ) ≤ 2 ^ p := by exact_mod_cast hp
    push_cast at hpq
    nlinarith
  have hfloor : ⌊(x : ℚ) / 2 ^ p⌋ = ⌊y⌋ := by
    rw [hxy, Int.floor_eq_iff]
    have hyf := Int.floor_add_fract y
    rw [abs_lt] at hδ
    constructor <;> linarith
  have hcast : ((x / 2 ^ p : ℕ) : ℤ) = ⌊(x : ℚ) / 2 ^ p⌋ := by
    have : (x : ℚ) / 2 ^ p = ((x : ℤ) : ℚ) / ((2 ^ p : ℕ) : ℚ) := by push_cast; rfl
    rw [this, Rat.floor_intCast_div_natCast]
    push_cast
    rfl
  rw [Nat.testBit_eq_decide_div_mod_eq, fracDigit, ← hydef, ← hfloor, ← hcast]
  simp only [decide_eq_decide]
  generalize x / 2 ^ p = w
  omega

/-- Bounded end pieces for an affine sequence `x = C 2^X + B'`: with
`Q = oddPart C.den > 1`, `b(x)` is a bounded prefix, a segment of the
periodic expansion of `C`, and a bounded suffix, once `X` is large. -/
theorem pieces_of_affine {C B' : ℚ} (hC : 0 < C) (hQ : 1 < oddPart C.den) :
    ∃ L K₀ : ℕ, ∀ X x : ℕ, K₀ ≤ X → (x : ℚ) = C * 2 ^ X + B' →
      ∃ (P S : List Bool) (s₀ m : ℕ), P.length ≤ L ∧ S.length ≤ L ∧
        binTail x = P ++ (List.range m).map (fun i => periodDigit C (s₀ + i)) ++ S := by
  set Q := oddPart C.den with hQdef
  set e := padicValNat 2 C.den with he
  obtain ⟨K, hK⟩ : ∃ K : ℕ, |B'| ≤ K := ⟨⌈|B'|⌉₊, Nat.le_ceil _⟩
  set L₀ := (K + 1) * Q with hL₀def
  have hL₀ : (K + 1) * Q ≤ 2 ^ L₀ := (Nat.lt_two_pow_self).le
  obtain ⟨N, hN⟩ : ∃ N : ℕ, 2 ≤ C * 2 ^ N := by
    refine ⟨⌈2 / C⌉₊, ?_⟩
    have h1 : 2 / C ≤ ⌈2 / C⌉₊ := Nat.le_ceil _
    have h2 : ((⌈2 / C⌉₊ : ℕ) : ℚ) < 2 ^ ⌈2 / C⌉₊ := by exact_mod_cast Nat.lt_two_pow_self
    rw [div_le_iff₀ hC] at h1
    nlinarith
  obtain ⟨c₁, hc₁⟩ : ∃ c : ℕ, C + K < 2 ^ c := by
    refine ⟨⌈C + K⌉₊, ?_⟩
    have h1 : C + K ≤ ⌈C + K⌉₊ := Nat.le_ceil _
    have h2 : ((⌈C + K⌉₊ : ℕ) : ℚ) < 2 ^ ⌈C + K⌉₊ := by exact_mod_cast Nat.lt_two_pow_self
    linarith
  set E₀ := e + N with hE₀
  refine ⟨L₀ + c₁ + E₀, L₀ + E₀, fun X x hX hx => ?_⟩
  set hi := X - E₀ with hhidef
  have hX2 : (2 : ℚ) ^ X = 2 ^ hi * 2 ^ e * 2 ^ N := by
    rw [← pow_add, ← pow_add]; congr 1; omega
  have hKhi : (K : ℚ) ≤ 2 ^ hi := by
    have : K < 2 ^ hi :=
      lt_of_lt_of_le Nat.lt_two_pow_self (Nat.pow_le_pow_right (by norm_num) (by
        have : K + 1 ≤ L₀ := Nat.le_mul_of_pos_right _ (by omega)
        omega))
    exact_mod_cast this.le
  have hxlow : 2 ^ hi ≤ x := by
    have he1 : (1 : ℚ) ≤ 2 ^ e := one_le_pow₀ (by norm_num)
    have hB := (abs_le.mp hK).1
    have : (2 : ℚ) ^ hi ≤ x := by
      rw [hx, hX2]
      have hh : (0 : ℚ) < 2 ^ hi := by positivity
      nlinarith [mul_le_mul_of_nonneg_left hN hh.le, mul_le_mul_of_nonneg_left he1 hh.le]
    exact_mod_cast this
  have hxhigh : x < 2 ^ (X + c₁) := by
    have hB := (abs_le.mp hK).2
    have h1 : (1 : ℚ) ≤ 2 ^ X := one_le_pow₀ (by norm_num)
    have : (x : ℚ) < 2 ^ (X + c₁) := by
      rw [hx, pow_add]
      have hK0 : (0 : ℚ) ≤ K := by positivity
      nlinarith [mul_lt_mul_of_pos_left hc₁ (show (0 : ℚ) < 2 ^ X by positivity)]
    exact_mod_cast this
  have hsize_lo : hi + 1 ≤ x.size := Nat.lt_size.mpr hxlow
  have hsize_hi : x.size ≤ X + c₁ := Nat.size_le.mpr hxhigh
  set n := x.size - 1 with hndef
  have hlo : L₀ ≤ hi := by omega
  have hhi : hi ≤ n := by omega
  have hsplit := list_split (binTail x)
    ((List.range (hi - L₀)).map (fun i => periodDigit C (N + i))) (n := n)
    (binTail_length x) hlo hhi (by simp) (by
      intro k hk
      simp only [List.length_map, List.length_range] at hk
      rw [List.getElem_map, List.getElem_range, binTail_getElem]
      rw [show x.size - 2 - (n - hi + k) = hi - 1 - k by omega]
      have hp : (K + 1) * Q ≤ 2 ^ (hi - 1 - k) :=
        hL₀.trans (Nat.pow_le_pow_right (by norm_num) (by omega))
      rw [testBit_eq_fracDigit hQ hK hx hp (by omega), periodDigit]
      congr 1
      omega)
  refine ⟨_, _, N, hi - L₀, ?_, ?_, hsplit⟩
  · rw [List.length_take]; omega
  · rw [List.length_drop, binTail_length]; omega

/-! ## The leading coefficient is positive -/

/-- Reading a word from the accumulator `a` multiplies it by `2^|w|`
at least. -/
theorem foldl_ge (w : List Bool) (a : ℕ) :
    a * 2 ^ w.length ≤ w.foldl (fun acc d => 2 * acc + d.toNat) a := by
  induction w generalizing a with
  | nil => simp
  | cons d w ih =>
    simp only [List.foldl_cons, List.length_cons]
    refine le_trans ?_ (ih _)
    rw [pow_succ]
    nlinarith [Nat.zero_le (d.toNat * 2 ^ w.length)]

/-- `n_k ≥ 2^(l k)`. -/
theorem numeratorWord_ge (p v s : List Bool) (k : ℕ) :
    2 ^ (v.length * k) ≤ numeratorWord p v s k := by
  have h := foldl_ge (p ++ (List.replicate k v).flatten ++ s) 1
  have hlen : v.length * k ≤ (p ++ (List.replicate k v).flatten ++ s).length := by
    simp only [List.length_append, List.length_flatten, List.map_replicate, List.sum_replicate,
      smul_eq_mul]
    nlinarith
  calc 2 ^ (v.length * k) ≤ 2 ^ (p ++ (List.replicate k v).flatten ++ s).length :=
        Nat.pow_le_pow_right (by norm_num) hlen
    _ ≤ numeratorWord p v s k := by
        simpa [numeratorWord, wordValue] using h

/-- `A > 0`: the numerators grow like `2^(l k)`. -/
theorem coeff_pos {p v s : List Bool} (hl : 0 < v.length) {A B : ℚ}
    (hAB : ∀ k : ℕ, (numeratorWord p v s k : ℚ) = A * 2 ^ (v.length * k) + B) : 0 < A := by
  by_contra hA
  push Not at hA
  set k := ⌈B⌉₊ + 1
  have h1 : (2 : ℚ) ^ (v.length * k) ≤ numeratorWord p v s k := by
    exact_mod_cast numeratorWord_ge p v s k
  have h2 : (k : ℚ) < 2 ^ (v.length * k) := by
    have : k < 2 ^ (v.length * k) :=
      lt_of_lt_of_le Nat.lt_two_pow_self (Nat.pow_le_pow_right (by norm_num)
        (Nat.le_mul_of_pos_left _ hl))
    exact_mod_cast this
  have h3 : B < k := by
    have := Nat.le_ceil B
    push_cast [k]
    linarith
  have h4 : A * 2 ^ (v.length * k) ≤ 0 :=
    mul_nonpos_of_nonpos_of_nonneg hA (by positivity)
  rw [hAB k] at h1
  linarith

/-! ## The claim -/

theorem claim : statement := by
  intro p v s hl A B hAB E hE h3E
  have hA : 0 < A := coeff_pos hl hAB
  -- (a) at every depth: a residue class, its exponent `j`, the inverse segments
  have hseg : ∀ t, ∃ (j : ℕ) (E' : Set ℕ), InverseSegments p v s E t j E' := by
    intro t
    obtain ⟨ρ, hρN, hρinf⟩ :=
      exists_infinite_residue hE (numeratorWord p v s) (N := 3 ^ (t + 1)) (by positivity)
    obtain ⟨k₀, hk₀E, hk₀ρ⟩ := hρinf.nonempty
    have hρ3 : ¬ 3 ∣ ρ := by
      intro h
      apply h3E k₀ hk₀E
      rw [← hk₀ρ] at h
      exact (Nat.dvd_mod_iff (dvd_pow_self 3 (by omega))).mp h
    obtain ⟨j, hj⟩ := exists_two_pow_mul_eq_neg_one hρ3 t
    refine ⟨j, {k ∈ E | numeratorWord p v s k % 3 ^ (t + 1) = ρ}, fun k hk => hk.1, hρinf, 0,
      fun k hk _ => inverse_segment ?_⟩
    have hmod : numeratorWord p v s k ≡ ρ [MOD 3 ^ (t + 1)] := by
      rw [Nat.ModEq, hk.2, Nat.mod_eq_of_lt hρN]
    have h2 : 2 ^ j * numeratorWord p v s k + 1 ≡ 2 ^ j * ρ + 1 [MOD 3 ^ (t + 1)] :=
      Nat.ModEq.add_right 1 (Nat.ModEq.mul_left _ hmod)
    exact (Nat.modEq_zero_iff_dvd.mp (h2.trans (Nat.modEq_zero_iff_dvd.mpr hj)))
  choose j E' hjE using hseg
  refine ⟨j, E', hjE, ⟨A.num.natAbs + 1, fun t ht => ?_⟩, normalPeriods hA.ne' j⟩
  -- (b) for depth beyond `|num A|`: the odd denominator part exceeds 1
  obtain ⟨D, a, hQ, hD0, -, -, hta⟩ := leadCoeff_den hA.ne' t (j t)
  have hQ1 : 1 < oddPart (leadCoeff A t (j t)).den := by
    rw [hQ]
    have h3a : 3 ≤ 3 ^ a := by
      calc 3 = 3 ^ 1 := (pow_one 3).symm
        _ ≤ 3 ^ a := Nat.pow_le_pow_right (by norm_num) (by omega)
    nlinarith
  have hC : 0 < leadCoeff A t (j t) := by unfold leadCoeff; positivity
  obtain ⟨L, K₀, hLK⟩ := pieces_of_affine (B' := 2 ^ t * (2 ^ j t * B + 1) / 3 ^ t - 1) hC hQ1
  refine ⟨L, K₀, fun k _ hk x hx => hLK (v.length * k) x ?_ ?_⟩
  · exact le_trans hk (Nat.le_mul_of_pos_left _ hl)
  · rw [hx, inverseSource, hAB k, leadCoeff]
    field_simp
    ring

end Collatz.L5334
