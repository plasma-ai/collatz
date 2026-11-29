/-
Collatz/G0Cycles/L2787_PositiveCyclicConvolutionTransport/Proof.lean -- proof
of claim L2787.

Wiki claim: wiki/theory/g0_cycles/L2787_positive_cyclic_convolution_transport
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Localization at denominators coprime to `D`: the predicate `Loc` and the
  congruence `Congruent` are closed under sums and products, and `2`, `3`
  have coprime-to-`D` denominators (`coprime_two_three`, `Loc.zpow`).
* Full-modulus reindexing: the summand `3^(K-1-l) 2^(F l)` is `K`-periodic
  modulo `D` because `2^A = 3^K` there (`term_periodic`), so a sum over one
  period is invariant under any map injective on residues mod `K`
  (`sum_reindex`). Applied to the shifts `j - t` and to the carry map
  `sigma`, it gives the congruence `2^H_0 C_f = (sum beta_t 3^(-t)) C_w`
  (`main_congruence`).
* Denominator comparison: the congruence writes the target fixed point as
  `rho * x + rho'` with `rho`, `rho'` of denominator coprime to `D`, and
  it has denominator dividing `D` (`den_dvd_source`).
* Whole-orbit closure: the rotated numerators satisfy
  `3 C^(i) + D = 2^f_i C^(i+1)` (`Cq_step`) and are odd and positive
  (`Cz_odd`, `Cz_pos`); an integral first phase makes each next phase have
  denominator dividing `2^f_i` and `D`, hence integral, and periodicity
  covers negative indices (`target_phases`).
* The inverse: dividing the carry rows by `2^S_j` gives the certificate,
  and `S_j = H_(sigma j) - r_j` recovers the prefixes, exponents,
  numerator and the unique fixed point (`claim`).
-/
import Collatz.G0Cycles.L2787_PositiveCyclicConvolutionTransport.Statement

namespace Collatz.L2787

/-- Localization predicate: reduced denominator coprime to `D`. -/
def Loc (D : ℤ) (q : ℚ) : Prop := Nat.Coprime q.den D.natAbs

theorem Loc.zero (D : ℤ) : Loc D 0 := by simp [Loc]

theorem Loc.add {D : ℤ} {a b : ℚ} (ha : Loc D a) (hb : Loc D b) : Loc D (a + b) :=
  Nat.Coprime.coprime_dvd_left (Rat.add_den_dvd a b) (Nat.coprime_mul_iff_left.mpr ⟨ha, hb⟩)

theorem Loc.mul {D : ℤ} {a b : ℚ} (ha : Loc D a) (hb : Loc D b) : Loc D (a * b) :=
  Nat.Coprime.coprime_dvd_left (Rat.mul_den_dvd a b) (Nat.coprime_mul_iff_left.mpr ⟨ha, hb⟩)

theorem Loc.neg {D : ℤ} {a : ℚ} (ha : Loc D a) : Loc D (-a) := by
  simpa [Loc] using ha

theorem Loc.sum {D : ℤ} {s : Finset ℕ} {f : ℕ → ℚ} (h : ∀ i ∈ s, Loc D (f i)) :
    Loc D (∑ i ∈ s, f i) := by
  induction s using Finset.induction_on with
  | empty => simpa using Loc.zero D
  | insert a s ha ih =>
    rw [Finset.sum_insert ha]
    exact (h a (Finset.mem_insert_self a s)).add
      (ih fun i hi => h i (Finset.mem_insert_of_mem hi))

theorem Loc.natCast (D : ℤ) (n : ℕ) : Loc D (n : ℚ) := by simp [Loc]

theorem Loc.zpow {D : ℤ} {b : ℕ} (hb : Nat.Coprime b D.natAbs) (n : ℤ) :
    Loc D ((b : ℚ) ^ n) := by
  rcases n with k | k
  · rw [Int.ofNat_eq_natCast, zpow_natCast, ← Nat.cast_pow]; exact Loc.natCast D _
  · rw [zpow_negSucc, ← Nat.cast_pow, Loc, Rat.inv_natCast_den]
    split_ifs
    · simp
    · exact Nat.Coprime.pow_left _ hb

theorem Congruent.refl (D : ℤ) (x : ℚ) : Congruent D x x :=
  ⟨0, Loc.zero D, by simp⟩

theorem Congruent.symm {D : ℤ} {x y : ℚ} (h : Congruent D x y) : Congruent D y x := by
  obtain ⟨q, hq, h⟩ := h
  exact ⟨-q, Loc.neg hq, by linear_combination -h⟩

theorem Congruent.trans {D : ℤ} {x y z : ℚ} (h : Congruent D x y) (h' : Congruent D y z) :
    Congruent D x z := by
  obtain ⟨q, hq, h⟩ := h
  obtain ⟨q', hq', h'⟩ := h'
  exact ⟨q + q', Loc.add hq hq', by linear_combination h + h'⟩

theorem Congruent.add {D : ℤ} {x y x' y' : ℚ} (h : Congruent D x y) (h' : Congruent D x' y') :
    Congruent D (x + x') (y + y') := by
  obtain ⟨q, hq, h⟩ := h
  obtain ⟨q', hq', h'⟩ := h'
  exact ⟨q + q', Loc.add hq hq', by linear_combination h + h'⟩

theorem Congruent.mul_left {D : ℤ} {a x y : ℚ} (ha : Loc D a) (h : Congruent D x y) :
    Congruent D (a * x) (a * y) := by
  obtain ⟨q, hq, h⟩ := h
  exact ⟨a * q, Loc.mul ha hq, by linear_combination a * h⟩

theorem Congruent.sum {D : ℤ} {s : Finset ℕ} {f g : ℕ → ℚ}
    (h : ∀ i ∈ s, Congruent D (f i) (g i)) : Congruent D (∑ i ∈ s, f i) (∑ i ∈ s, g i) := by
  induction s using Finset.induction_on with
  | empty => simpa using Congruent.refl D 0
  | insert a s ha ih =>
    rw [Finset.sum_insert ha, Finset.sum_insert ha]
    exact (h a (Finset.mem_insert_self a s)).add
      (ih fun i hi => h i (Finset.mem_insert_of_mem hi))

/-- A function congruent to itself under every shift by `K` is congruent along residues mod `K`. -/
theorem congruent_of_modEq {D : ℤ} {K : ℕ} {g : ℤ → ℚ}
    (hg : ∀ l : ℤ, Congruent D (g (l + K)) (g l)) {l l' : ℤ} (h : l ≡ l' [ZMOD K]) :
    Congruent D (g l) (g l') := by
  obtain ⟨z, hz⟩ := (Int.modEq_iff_dvd.mp h.symm : (K : ℤ) ∣ l - l')
  have key : ∀ z : ℤ, Congruent D (g (l' + K * z)) (g l') := by
    intro z
    induction z using Int.induction_on with
    | zero => simpa using Congruent.refl D _
    | succ n ih =>
      have := hg (l' + K * n)
      rw [show l' + K * n + K = l' + K * (n + 1) by ring] at this
      exact this.trans ih
    | pred n ih =>
      have := hg (l' + K * (-(n : ℤ) - 1))
      rw [show l' + K * (-(n : ℤ) - 1) + K = l' + K * (-(n : ℤ)) by ring] at this
      exact this.symm.trans ih
  have := key z
  rwa [show l' + K * z = l by linarith] at this

/-- Reindexing a sum over one period along a map injective on residues. -/
theorem sum_reindex {D : ℤ} {K : ℕ} (hK : 0 < K) {g : ℤ → ℚ}
    (hg : ∀ l : ℤ, Congruent D (g (l + K)) (g l)) {φ : ℤ → ℤ}
    (hφ : ∀ j j' : ℤ, φ j ≡ φ j' [ZMOD K] → j ≡ j' [ZMOD K]) :
    Congruent D (∑ j ∈ Finset.range K, g (φ j)) (∑ j ∈ Finset.range K, g j) := by
  set π : ℕ → ℕ := fun j => (φ j % K).toNat with hπ
  have hπK : ∀ j, ((π j : ℕ) : ℤ) = φ j % K := fun j => by
    simp only [hπ]
    exact Int.toNat_of_nonneg (Int.emod_nonneg _ (by omega))
  have hmaps : ∀ j ∈ Finset.range K, π j ∈ Finset.range K := fun j _ => by
    rw [Finset.mem_range]
    have := hπK j
    have := Int.emod_lt_of_pos (φ j) (show (0 : ℤ) < K by omega)
    omega
  have hinj : Set.InjOn π (Finset.range K : Set ℕ) := fun j hj j' hj' h => by
    simp only [Finset.coe_range, Set.mem_Iio] at hj hj'
    have h1 : φ j ≡ φ j' [ZMOD K] := by
      have := congrArg (fun n : ℕ => (n : ℤ)) h
      simp only [hπK] at this
      exact this
    have := hφ j j' h1
    unfold Int.ModEq at this
    rw [Int.emod_eq_of_lt (by omega) (by omega), Int.emod_eq_of_lt (by omega) (by omega)] at this
    omega
  have himg : (Finset.range K).image π = Finset.range K :=
    Finset.eq_of_subset_of_card_le
      (fun x hx => by
        obtain ⟨j, hj, rfl⟩ := Finset.mem_image.mp hx
        exact hmaps j hj)
      (by rw [Finset.card_image_of_injOn hinj])
  have hsum : ∑ j ∈ Finset.range K, g (π j) = ∑ j ∈ Finset.range K, g j := by
    conv_rhs => rw [← himg]
    rw [Finset.sum_image hinj]
  rw [← hsum]
  refine Congruent.sum fun j _ => ?_
  refine congruent_of_modEq hg ?_
  rw [hπK j]
  exact (Int.mod_modEq _ _).symm

theorem coprime_two_three {K A : ℕ} (hK : 0 < K) (hD : 0 < conductor K A) :
    Nat.Coprime 2 (conductor K A).natAbs ∧ Nat.Coprime 3 (conductor K A).natAbs := by
  have hA : 1 ≤ A := by
    by_contra h
    have : A = 0 := by omega
    subst this
    have : (1 : ℤ) ≤ 3 ^ K := one_le_pow₀ (by norm_num)
    simp only [conductor, pow_zero] at hD
    omega
  constructor
  · rw [Nat.Prime.coprime_iff_not_dvd Nat.prime_two]
    intro h
    have h2 : ((2 : ℕ) : ℤ) ∣ conductor K A := Int.natCast_dvd.mpr h
    have h3 : (2 : ℤ) ∣ 3 ^ K := by
      have := dvd_sub (dvd_pow_self (2 : ℤ) (show A ≠ 0 by omega)) h2
      have e : (2 : ℤ) ^ A - conductor K A = 3 ^ K := by simp [conductor]
      rwa [e] at this
    have := Int.prime_two.dvd_of_dvd_pow h3
    omega
  · rw [Nat.Prime.coprime_iff_not_dvd Nat.prime_three]
    intro h
    have h2 : ((3 : ℕ) : ℤ) ∣ conductor K A := Int.natCast_dvd.mpr h
    have h3 : (3 : ℤ) ∣ 2 ^ A := by
      have := dvd_add (dvd_pow_self (3 : ℤ) (show K ≠ 0 by omega)) h2
      have e : (3 : ℤ) ^ K + conductor K A = 2 ^ A := by simp [conductor]
      rwa [e] at this
    have := Int.prime_three.dvd_of_dvd_pow h3
    omega

theorem Loc.zpow_two {D : ℤ} (h : Nat.Coprime 2 D.natAbs) (n : ℤ) : Loc D ((2 : ℚ) ^ n) := by
  simpa using Loc.zpow h n

theorem Loc.zpow_three {D : ℤ} (h : Nat.Coprime 3 D.natAbs) (n : ℤ) : Loc D ((3 : ℚ) ^ n) := by
  simpa using Loc.zpow h n

/-- The periodic summand `3^(K-1-l) 2^(F l)` is `K`-periodic modulo `D`. -/
theorem term_periodic {K A : ℕ} (hK : 0 < K) (hD : 0 < conductor K A) {F : ℤ → ℤ}
    (hF : ∀ l, F (l + K) = F l + A) (l : ℤ) :
    Congruent (conductor K A)
      ((3 : ℚ) ^ ((K : ℤ) - 1 - ((l + K : ℤ))) * (2 : ℚ) ^ F (l + K))
      ((3 : ℚ) ^ ((K : ℤ) - 1 - l) * (2 : ℚ) ^ F l) := by
  obtain ⟨h2, h3⟩ := coprime_two_three hK hD
  refine ⟨(3 : ℚ) ^ (-1 - l) * (2 : ℚ) ^ F l,
    Loc.mul (Loc.zpow_three h3 _) (Loc.zpow_two h2 _), ?_⟩
  have e1 : (3 : ℚ) ^ ((K : ℤ) - 1 - ((l + K : ℤ))) = 3 ^ (-1 - l) := by
    congr 1; ring
  have e2 : (3 : ℚ) ^ ((K : ℤ) - 1 - l) = 3 ^ K * 3 ^ (-1 - l) := by
    rw [← zpow_natCast, ← zpow_add₀ (by norm_num)]; congr 1; ring
  have e3 : (2 : ℚ) ^ F (l + K) = 2 ^ F l * 2 ^ A := by
    rw [hF, zpow_add₀ (by norm_num), zpow_natCast]
  rw [e1, e2, e3]
  simp only [conductor]
  push_cast
  ring

theorem main_congruence {K A : ℕ} (hK : 0 < K) (hD : 0 < conductor K A)
    {S H c : ℤ → ℤ} {β : ℕ → ℚ}
    (hS : ∀ l, S (l + K) = S l + A) (hH : ∀ l, H (l + K) = H l + A)
    (hβ : ∀ t < K, Nat.Coprime (β t).den (conductor K A).natAbs)
    (hσ : ∀ j j' : ℤ, (j - c j) ≡ (j' - c j') [ZMOD K] → j ≡ j' [ZMOD K])
    (hZ : ∀ j : ℤ, ∑ t ∈ Finset.range K, β t * (2 : ℚ) ^ S (j - (t : ℤ)) =
      (3 : ℚ) ^ c j * (2 : ℚ) ^ H (j - c j)) :
    Congruent (conductor K A)
      ((2 : ℚ) ^ H 0 * numerator K (fun j => H j - H 0))
      (convCoeff K β * numerator K S) := by
  obtain ⟨h2, h3⟩ := coprime_two_three hK hD
  set gS : ℤ → ℚ := fun l => (3 : ℚ) ^ ((K : ℤ) - 1 - l) * (2 : ℚ) ^ S l with hgS
  set gH : ℤ → ℚ := fun l => (3 : ℚ) ^ ((K : ℤ) - 1 - l) * (2 : ℚ) ^ H l with hgH
  have pS : ∀ l, Congruent (conductor K A) (gS (l + K)) (gS l) := term_periodic hK hD hS
  have pH : ∀ l, Congruent (conductor K A) (gH (l + K)) (gH l) := term_periodic hK hD hH
  -- the left side
  have hL : (2 : ℚ) ^ H 0 * numerator K (fun j => H j - H 0) = ∑ j ∈ Finset.range K, gH j := by
    rw [numerator, Finset.mul_sum]
    refine Finset.sum_congr rfl fun j _ => ?_
    simp only [hgH]
    rw [show H (j : ℤ) = H 0 + (H j - H 0) by ring, zpow_add₀ (by norm_num)]
    ring_nf
  -- the carry side
  have hCarry : ∑ j ∈ Finset.range K, (3 : ℚ) ^ ((K : ℤ) - 1 - j) *
      ∑ t ∈ Finset.range K, β t * (2 : ℚ) ^ S ((j : ℤ) - (t : ℤ)) =
      ∑ j ∈ Finset.range K, gH ((j : ℤ) - c j) := by
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [hZ j]
    simp only [hgH]
    rw [show (K : ℤ) - 1 - ((j : ℤ) - c j) = ((K : ℤ) - 1 - j) + c j by ring,
      zpow_add₀ (by norm_num)]
    ring
  have hStep1 : Congruent (conductor K A) (∑ j ∈ Finset.range K, gH j)
      (∑ j ∈ Finset.range K, gH ((j : ℤ) - c j)) :=
    (sum_reindex hK pH (φ := fun j => j - c j) hσ).symm
  -- the convolution side
  have hConv : ∑ j ∈ Finset.range K, (3 : ℚ) ^ ((K : ℤ) - 1 - j) *
      ∑ t ∈ Finset.range K, β t * (2 : ℚ) ^ S ((j : ℤ) - (t : ℤ)) =
      ∑ t ∈ Finset.range K, (β t * (3 : ℚ) ^ (-(t : ℤ))) *
        ∑ j ∈ Finset.range K, gS ((j : ℤ) - t) := by
    simp only [Finset.mul_sum]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun t _ => Finset.sum_congr rfl fun j _ => ?_
    simp only [hgS]
    rw [show (K : ℤ) - 1 - ((j : ℤ) - t) = ((K : ℤ) - 1 - j) + t by ring,
      zpow_add₀ (by norm_num)]
    have : (3 : ℚ) ^ (-(t : ℤ)) * (3 : ℚ) ^ (t : ℤ) = 1 := by
      rw [← zpow_add₀ (by norm_num)]; simp
    linear_combination (-(β t * (3 : ℚ) ^ ((K : ℤ) - 1 - j) * (2 : ℚ) ^ S ((j : ℤ) - t))) * this
  have hStep2 : Congruent (conductor K A)
      (∑ t ∈ Finset.range K, (β t * (3 : ℚ) ^ (-(t : ℤ))) *
        ∑ j ∈ Finset.range K, gS ((j : ℤ) - t))
      (convCoeff K β * numerator K S) := by
    rw [convCoeff, Finset.sum_mul]
    refine Congruent.sum fun t ht => ?_
    have ht' := Finset.mem_range.mp ht
    refine Congruent.mul_left (Loc.mul (hβ t ht') (Loc.zpow_three h3 _)) ?_
    exact sum_reindex hK pS (φ := fun j => j - t) (fun j j' h => by
      exact Int.ModEq.add_right_cancel' (-(t : ℤ)) (by simpa [sub_eq_add_neg] using h))
  rw [hL]
  refine hStep1.trans ?_
  rw [← hCarry, hConv]
  exact hStep2

theorem den_dvd_of_mul_int (y : ℚ) {N : ℕ} (hN : 0 < N) (t : ℤ) (h : (N : ℚ) * y = t) :
    y.den ∣ N := by
  have hy : y = (t : ℚ) / (N : ℚ) := by
    rw [← h]; field_simp
  have := Rat.den_dvd t (N : ℤ)
  rw [Rat.divInt_eq_div] at this
  push_cast at this
  rw [← hy] at this
  exact Int.natCast_dvd_natCast.mp this

theorem den_dvd_source {D : ℤ} (hD : 0 < D) (h2 : Nat.Coprime 2 D.natAbs) {a n : ℤ}
    {Cw u : ℚ} (hu : Loc D u) (h : Congruent D ((2 : ℚ) ^ n * a) (u * Cw)) :
    ((a : ℚ) / D).den ∣ (Cw / D).den := by
  obtain ⟨q, hq, h⟩ := h
  have hD' : (D : ℚ) ≠ 0 := by exact_mod_cast hD.ne'
  set x : ℚ := Cw / D with hx
  set y : ℚ := (a : ℚ) / D with hy
  set ρ : ℚ := (2 : ℚ) ^ (-n) * u with hρ
  set ρ' : ℚ := (2 : ℚ) ^ (-n) * q with hρ'
  have hρL : Loc D ρ := Loc.mul (Loc.zpow_two h2 _) hu
  have hρ'L : Loc D ρ' := Loc.mul (Loc.zpow_two h2 _) hq
  have hyx : y = ρ * x + ρ' := by
    have e : (2 : ℚ) ^ (-n) * (2 : ℚ) ^ n = 1 := by
      rw [← zpow_add₀ (by norm_num)]; simp
    have ha : (a : ℚ) = (2 : ℚ) ^ (-n) * (u * Cw + D * q) := by
      have : (2 : ℚ) ^ n * a = u * Cw + D * q := by linear_combination h
      linear_combination (a : ℚ) * (-e) + (2 : ℚ) ^ (-n) * this
    simp only [hy, hx, hρ, hρ']
    rw [ha]
    field_simp
  -- common denominator
  have hden : y.den ∣ x.den * (ρ.den * ρ'.den) := by
    have hpos : 0 < x.den * (ρ.den * ρ'.den) :=
      Nat.mul_pos x.den_pos (Nat.mul_pos ρ.den_pos ρ'.den_pos)
    refine den_dvd_of_mul_int y hpos (ρ.num * x.num * ρ'.den + ρ'.num * x.den * ρ.den) ?_
    have e1 := Rat.mul_den_eq_num ρ
    have e2 := Rat.mul_den_eq_num ρ'
    have e3 := Rat.mul_den_eq_num x
    rw [hyx]
    push_cast
    rw [← e1, ← e2, ← e3]
    ring
  have hyD : y.den ∣ D.natAbs := by
    refine den_dvd_of_mul_int y (Int.natAbs_pos.mpr hD.ne') a ?_
    rw [hy]
    have : ((D.natAbs : ℕ) : ℚ) = D := by
      have : ((D.natAbs : ℕ) : ℤ) = D := Int.natAbs_of_nonneg hD.le
      rw [← Int.cast_natCast, this]
    rw [this]; field_simp
  have hcop : Nat.Coprime (ρ.den * ρ'.den) y.den :=
    Nat.Coprime.coprime_dvd_right hyD (Nat.coprime_mul_iff_left.mpr ⟨hρL, hρ'L⟩)
  exact hcop.symm.dvd_of_dvd_mul_right hden

/-- The rotated target numerator `C_f^(i) = sum_(j<K) 3^(K-1-j) 2^(H_(i+j) - H_i)`. -/
noncomputable def Cq (K : ℕ) (H : ℤ → ℤ) (i : ℤ) : ℚ :=
  numerator K (fun j => H (i + j) - H i)

/-- The same numerator as an integer. -/
def Cz (K : ℕ) (H : ℤ → ℤ) (i : ℤ) : ℤ :=
  ∑ j ∈ Finset.range K, 3 ^ (K - 1 - j) * 2 ^ (H (i + j) - H i).toNat

theorem H_le_add {H : ℤ → ℤ} (hf : ∀ i : ℤ, 1 ≤ H (i + 1) - H i) (a : ℤ) (n : ℕ) :
    H a + n ≤ H (a + n) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have := hf (a + n)
    rw [show a + ((n + 1 : ℕ) : ℤ) = a + n + 1 by push_cast; ring]
    push_cast
    linarith

theorem H_lt {H : ℤ → ℤ} (hf : ∀ i : ℤ, 1 ≤ H (i + 1) - H i) {a b : ℤ} (h : a < b) :
    H a < H b := by
  have := H_le_add hf a (b - a).toNat
  rw [Int.toNat_of_nonneg (by omega), show a + (b - a) = b by ring] at this
  omega

theorem Cz_cast {K : ℕ} {H : ℤ → ℤ} (hf : ∀ i : ℤ, 1 ≤ H (i + 1) - H i) (i : ℤ) :
    (Cz K H i : ℚ) = Cq K H i := by
  rw [Cz, Cq, numerator]
  push_cast
  refine Finset.sum_congr rfl fun j hj => ?_
  have hj' := Finset.mem_range.mp hj
  have hle : H i ≤ H (i + j) := by
    rcases Nat.eq_zero_or_pos j with h | h
    · subst h; simp
    · exact (H_lt hf (by omega)).le
  congr 1
  · rw [show ((K : ℤ) - 1 - (j : ℤ)) = ((K - 1 - j : ℕ) : ℤ) by omega, zpow_natCast]
  · have e : (((H (i + j) - H i).toNat : ℕ) : ℤ) = H (i + j) - H i := Int.toNat_of_nonneg (by omega)
    rw [← zpow_natCast, e]

theorem Cz_pos {K : ℕ} (hK : 0 < K) (H : ℤ → ℤ) (i : ℤ) : 0 < Cz K H i := by
  refine Finset.sum_pos (fun j _ => by positivity) ?_
  exact ⟨0, Finset.mem_range.mpr hK⟩

theorem Cz_odd {K : ℕ} (hK : 0 < K) {H : ℤ → ℤ} (hf : ∀ i : ℤ, 1 ≤ H (i + 1) - H i) (i : ℤ) :
    Odd (Cz K H i) := by
  obtain ⟨K', rfl⟩ : ∃ K', K = K' + 1 := ⟨K - 1, by omega⟩
  rw [Cz, Finset.sum_range_succ']
  refine Even.add_odd ?_ ?_
  · refine even_iff_two_dvd.mpr (Finset.dvd_sum fun j _ => ?_)
    have h1 : 1 ≤ H (i + ((j + 1 : ℕ) : ℤ)) - H i := by
      have := H_lt hf (show i < i + ((j + 1 : ℕ) : ℤ) by push_cast; omega)
      omega
    have : (2 : ℤ) ∣ 2 ^ (H (i + ((j + 1 : ℕ) : ℤ)) - H i).toNat :=
      dvd_pow_self 2 (by omega)
    exact Dvd.dvd.mul_left this _
  · simp
    exact Odd.pow (by decide)

theorem Cq_period {K : ℕ} {A : ℕ} {H : ℤ → ℤ} (hH : ∀ i : ℤ, H (i + K) = H i + A) (i : ℤ) :
    Cq K H (i + K) = Cq K H i := by
  have : ∀ j : ℤ, H (i + K + j) - H (i + K) = H (i + j) - H i := fun j => by
    rw [show i + (K : ℤ) + j = (i + j) + K by ring, hH, hH]; ring
  simp only [Cq, this]

theorem Cq_step {K A : ℕ} {H : ℤ → ℤ} (hH : ∀ i : ℤ, H (i + K) = H i + A) (i : ℤ) :
    3 * Cq K H i + (conductor K A : ℚ) = (2 : ℚ) ^ (H (i + 1) - H i) * Cq K H (i + 1) := by
  set V : ℕ → ℚ := fun j => (3 : ℚ) ^ ((K : ℤ) - 1 - j) * (2 : ℚ) ^ (H (i + j) - H i) with hV
  have h1 : Cq K H i = ∑ j ∈ Finset.range K, V j := rfl
  have h2 : (2 : ℚ) ^ (H (i + 1) - H i) * Cq K H (i + 1) =
      3 * ∑ j ∈ Finset.range K, V (j + 1) := by
    rw [Cq, numerator, Finset.mul_sum, Finset.mul_sum]
    refine Finset.sum_congr rfl fun j _ => ?_
    simp only [hV]
    push_cast
    have e1 : (3 : ℚ) ^ ((K : ℤ) - 1 - (j : ℤ)) = 3 * 3 ^ ((K : ℤ) - 1 - ((j : ℤ) + 1)) := by
      rw [show (K : ℤ) - 1 - (j : ℤ) = 1 + ((K : ℤ) - 1 - ((j : ℤ) + 1)) by ring,
        zpow_add₀ (by norm_num)]
      simp
    have e2 : (2 : ℚ) ^ (H (i + 1) - H i) * (2 : ℚ) ^ (H (i + 1 + (j : ℤ)) - H (i + 1)) =
        (2 : ℚ) ^ (H (i + ((j : ℤ) + 1)) - H i) := by
      rw [← zpow_add₀ (by norm_num)]
      congr 1
      rw [show i + 1 + (j : ℤ) = i + ((j : ℤ) + 1) by ring]
      ring
    rw [e1, ← e2]
    ring
  have h3 : ∑ j ∈ Finset.range K, V (j + 1) =
      ∑ j ∈ Finset.range K, V j + V K - V 0 := by
    have a := Finset.sum_range_succ V K
    have b := Finset.sum_range_succ' V K
    linarith
  have hVK : V K = (3 : ℚ)⁻¹ * 2 ^ A := by
    simp only [hV]
    rw [hH i, show (K : ℤ) - 1 - (K : ℤ) = -1 by ring, zpow_neg_one,
      show H i + (A : ℤ) - H i = (A : ℤ) by ring, zpow_natCast]
  have hV0 : V 0 = (3 : ℚ) ^ ((K : ℤ) - 1) := by
    simp [hV]
  have h3K : (3 : ℚ) ^ K = 3 * (3 : ℚ) ^ ((K : ℤ) - 1) := by
    rw [← zpow_natCast, ← zpow_one_add₀ (by norm_num)]; congr 1; ring
  rw [h2, h3, h1, hVK, hV0]
  simp only [conductor]
  push_cast
  rw [h3K]
  field_simp
  ring

theorem target_phases {K A : ℕ} (hK : 0 < K) (hD : 0 < conductor K A) {H : ℤ → ℤ}
    (hH : ∀ i : ℤ, H (i + K) = H i + A) (hf : ∀ i : ℤ, 1 ≤ H (i + 1) - H i)
    (h0 : (Cq K H 0 / (conductor K A : ℚ)).den = 1) :
    ∃ y : ℤ → ℤ, (y 0 : ℚ) = Cq K H 0 / (conductor K A : ℚ) ∧
      (∀ i : ℤ, y (i + K) = y i) ∧
      (∀ i : ℤ, 0 < y i ∧ Odd (y i)) ∧
      (∀ i : ℤ, 3 * y i + 1 = 2 ^ (H (i + 1) - H i).toNat * y (i + 1)) := by
  obtain ⟨h2, -⟩ := coprime_two_three hK hD
  have hDq : (conductor K A : ℚ) ≠ 0 := by exact_mod_cast hD.ne'
  have hDN : ((conductor K A).natAbs : ℚ) = (conductor K A : ℚ) := by
    have : (((conductor K A).natAbs : ℕ) : ℤ) = conductor K A := Int.natAbs_of_nonneg hD.le
    rw [← Int.cast_natCast, this]
  set Y : ℤ → ℚ := fun i => Cq K H i / (conductor K A : ℚ) with hY
  have hYD : ∀ i, (Y i).den ∣ (conductor K A).natAbs := fun i => by
    refine den_dvd_of_mul_int (Y i) (Int.natAbs_pos.mpr hD.ne') (Cz K H i) ?_
    have hc := Cz_cast (K := K) hf i
    rw [hDN, hc]
    simp only [hY]; field_simp
  have hYstep : ∀ i, 3 * Y i + 1 = (2 : ℚ) ^ (H (i + 1) - H i) * Y (i + 1) := fun i => by
    simp only [hY]
    have := Cq_step (K := K) (A := A) hH i
    field_simp
    linear_combination this
  have hnat : ∀ n : ℕ, (Y n).den = 1 := by
    intro n
    induction n with
    | zero => simpa [hY] using h0
    | succ n ih =>
      have hnum : (Y n) = ((Y n).num : ℚ) := (Rat.coe_int_num_of_den_eq_one ih).symm
      have hfpos : 1 ≤ H ((n : ℤ) + 1) - H n := hf n
      have hst := hYstep n
      have hdv : (Y ((n + 1 : ℕ) : ℤ)).den ∣ 2 ^ (H ((n : ℤ) + 1) - H n).toNat := by
        refine den_dvd_of_mul_int _ (by positivity) (3 * (Y n).num + 1) ?_
        have e : (((2 : ℕ) ^ (H ((n : ℤ) + 1) - H n).toNat : ℕ) : ℚ) =
            (2 : ℚ) ^ (H ((n : ℤ) + 1) - H n) := by
          push_cast
          rw [← zpow_natCast, Int.toNat_of_nonneg (by omega)]
        push_cast
        push_cast at e
        rw [e, ← hst, ← hnum]
      have hcop : Nat.Coprime (2 ^ (H ((n : ℤ) + 1) - H n).toNat) (conductor K A).natAbs :=
        Nat.Coprime.pow_left _ h2
      exact Nat.Coprime.eq_one_of_dvd
        (Nat.Coprime.coprime_dvd_right (hYD _) hcop).symm hdv
  have hper : ∀ (n : ℕ) (i : ℤ), Y (i + K * n) = Y i := by
    intro n
    induction n with
    | zero => intro i; simp
    | succ n ih =>
      intro i
      rw [show i + (K : ℤ) * ((n + 1 : ℕ) : ℤ) = (i + K * n) + K by push_cast; ring]
      simp only [hY, Cq_period hH]
      exact ih i
  have hall : ∀ i, (Y i).den = 1 := fun i => by
    have hm : 0 ≤ i + (K : ℤ) * (i.natAbs : ℤ) := by
      have : (1 : ℤ) ≤ K := by exact_mod_cast hK
      have h1 : -i ≤ (i.natAbs : ℤ) := by omega
      have := mul_nonneg (sub_nonneg.mpr this) (Int.natCast_nonneg i.natAbs)
      nlinarith
    have := hnat (i + (K : ℤ) * (i.natAbs : ℤ)).toNat
    rw [Int.toNat_of_nonneg hm, hper] at this
    exact this
  have hYint : ∀ i, ((Y i).num : ℚ) = Y i := fun i => Rat.coe_int_num_of_den_eq_one (hall i)
  refine ⟨fun i => (Y i).num, ?_, ?_, ?_, ?_⟩
  · exact hYint 0
  · intro i
    have := hper 1 i
    apply_fun ((↑) : ℤ → ℚ)
    · simp only [hYint]; simpa using this
    · exact Int.cast_injective
  · intro i
    have hmul : (((Y i).num * conductor K A : ℤ) : ℚ) = (Cz K H i : ℚ) := by
      push_cast
      rw [hYint, Cz_cast (K := K) hf]
      simp only [hY]; field_simp
    have hmul' : (Y i).num * conductor K A = Cz K H i := by exact_mod_cast hmul
    refine ⟨?_, ?_⟩
    · have := Cz_pos hK H i
      rw [← hmul'] at this
      exact pos_of_mul_pos_left this hD.le |> fun h => by simpa using h
    · have := Cz_odd hK hf i
      rw [← hmul'] at this
      exact (Int.odd_mul.mp this).1
  · intro i
    have hq := hYstep i
    have e : (2 : ℚ) ^ (H (i + 1) - H i).toNat = (2 : ℚ) ^ (H (i + 1) - H i) := by
      rw [← zpow_natCast]
      rw [Int.toNat_of_nonneg (by have := hf i; omega)]
    have : (((3 * (Y i).num + 1 : ℤ)) : ℚ) =
        ((2 ^ (H (i + 1) - H i).toNat * (Y (i + 1)).num : ℤ) : ℚ) := by
      push_cast
      rw [e, hYint, hYint]
      exact hq
    exact_mod_cast this

theorem claim : statement := by
  intro K e S β c H hadm
  obtain ⟨-, hD, hS0, hS1, hSK, -, -, hβden, -, hσ, hH, hZ, hf⟩ := hadm
  have hK : 0 < K := by
    by_contra h
    have : K = 0 := by omega
    subst this
    simp [conductor, total] at hD
  have hDq : (conductor K (total K e) : ℚ) ≠ 0 := by exact_mod_cast hD.ne'
  obtain ⟨h2, h3⟩ := coprime_two_three hK hD
  have hCf : numerator K (fun j => H j - H 0) = Cq K H 0 := by
    simp [Cq]
  have hcong := main_congruence hK hD hSK hH hβden hσ hZ
  have hu : Loc (conductor K (total K e)) (convCoeff K β) :=
    Loc.sum fun t ht => Loc.mul (hβden t (Finset.mem_range.mp ht)) (Loc.zpow_three h3 _)
  have hden : ((Cq K H 0) / (conductor K (total K e) : ℚ)).den ∣
      (numerator K S / (conductor K (total K e) : ℚ)).den := by
    have hc' : Congruent (conductor K (total K e))
        ((2 : ℚ) ^ H 0 * (Cz K H 0 : ℤ)) (convCoeff K β * numerator K S) := by
      rw [Cz_cast hf, ← hCf]; exact hcong
    have := den_dvd_source (D := conductor K (total K e)) hD h2 hu hc'
    rwa [Cz_cast hf] at this
  refine ⟨hcong, by rwa [hCf], fun hord => ?_, fun r hr => ?_⟩
  · have h0 : (Cq K H 0 / (conductor K (total K e) : ℚ)).den = 1 :=
      Nat.dvd_one.mp (hord ▸ hden)
    rw [hCf]
    exact target_phases hK hD hH hf h0
  · have hc : ∀ j, S j = H (j - c j) - r j := fun j => by have := hr j; omega
    refine ⟨fun j => ?_, by have := hr 0; omega, hc, fun j => ?_, ?_, fun x => ?_⟩
    · have hr' : (2 : ℚ) ^ r j = (2 : ℚ) ^ H (j - c j) * ((2 : ℚ) ^ S j)⁻¹ := by
        rw [← zpow_neg, ← zpow_add₀ (by norm_num)]; congr 1; have := hr j; omega
      rw [hr', ← mul_assoc, ← hZ j, Finset.sum_mul]
      refine Finset.sum_congr rfl fun t _ => ?_
      rw [zpow_sub₀ (by norm_num)]
      ring
    · have h1 := hS1 j
      have h2 := hc ((j : ℤ) + 1)
      have h3 := hc (j : ℤ)
      omega
    · unfold numerator
      refine Finset.sum_congr rfl fun j _ => ?_
      rw [hc (j : ℤ)]
    · have h2A : (2 : ℚ) ^ total K e ≠ 0 := by positivity
      simp only [conductor] at hDq ⊢
      push_cast at hDq ⊢
      constructor
      · intro h
        rw [div_eq_iff h2A] at h
        rw [eq_div_iff hDq]
        linear_combination -h
      · intro h
        rw [div_eq_iff h2A, h]
        field_simp
        ring

end Collatz.L2787
