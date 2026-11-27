/-
Collatz/G0Cycles/L73_DivisorLatticeStructure/Proof.lean -- proof of
claim L73.

Wiki claim: wiki/theory/g0_cycles/L73_divisor_lattice_structure (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Parity and the 3-adic leg: `D` is odd (`odd_divD`), hence nonzero,
  and `3 ∤ D` (`three_not_dvd_divD`); a prime dividing 6 is 2 or 3, so
  (i) (`not_dvd_six`), and 2 and 3 are nonzero in `ZMod p`.
* Divisibility in `ZMod p`: `p | 2^a - 3^b` iff `2^a = 3^b` in
  `ZMod p` (`dvd_iff_pow_eq`), giving (ii) and, through `zpow` and
  inverses, (iv) (`mem_expLattice_iff`).
* The exponent homomorphism `expHom t s : ℤ × ℤ →+ Additive G`,
  `(u, v) ↦ t^u s^v`, at the units t, s of 2 and 3 in `(ZMod p)ˣ`: its kernel has carrier
  `L_p` (`coe_ker_expHom`), its range is `H` (`mem_range_expHom`,
  `unitsH_eq`), and the first isomorphism theorem gives
  `Z^2/L_p ≃+ Additive H` (`quotientEquiv`), hence `[Z^2 : L_p] = |H|`
  (`index_ker`).
* Rank 2: the kernel embeds in `ℤ × ℤ` (`finrank ≤ 2`) and contains the
  independent pair `(ord_p 2, 0)`, `(0, ord_p 3)` (`finrank ≥ 2`;
  `finrank_ker`).
* The lcm: `ord t` and `ord s` divide `|H|` (Lagrange), and `H` is
  cyclic (a subgroup of the cyclic `(ZMod p)ˣ`) with every element
  killed by `lcm(ord t, ord s)`, so its generator's order divides the
  lcm (`card_unitsH`); `|H|` divides `p - 1` by Lagrange in `(ZMod p)ˣ`
  (`lcm_dvd_sub_one`).
* (v): `ord(z^m) = ord z / gcd(ord z, m)` applied to `2^n = 3^k`
  (`order_link`).
* (vi): complete multiplicativity of the quadratic character gives
  `(2|p)^n = (3|p)^k` (`legendre_pow_eq`); the supplementary law at 2
  (`legendre_two`, via `χ₈`) and the law at 3 (`legendre_three`, by
  reciprocity with the prime 3) evaluate the symbols by residue class, and the case table is
  `omega` over those classes (`legendre_cases`).
-/
import Collatz.G0Cycles.L73_DivisorLatticeStructure.Statement
import Mathlib.FieldTheory.Finite.Basic
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.LinearIndependent.Lemmas
import Mathlib.RingTheory.IntegralDomain
import Mathlib.RingTheory.Noetherian.Basic

namespace Collatz.L73

/-! Parity and the 3-adic leg -/

theorem odd_divD {n k : ℕ} (hn : 1 ≤ n) : Odd (divD n k) := by
  have h2 : Even ((2 : ℤ) ^ n) := (even_two).pow_of_ne_zero (by omega)
  have h3 : Odd ((3 : ℤ) ^ k) := Odd.pow ⟨1, by norm_num⟩
  exact h2.sub_odd h3

theorem divD_ne_zero {n k : ℕ} (hn : 1 ≤ n) : divD n k ≠ 0 := by
  intro h
  obtain ⟨m, hm⟩ := odd_divD (k := k) hn
  omega

theorem three_not_dvd_divD {n k : ℕ} (hk : 1 ≤ k) : ¬ (3 : ℤ) ∣ divD n k := by
  intro h
  have h3 : (3 : ℤ) ∣ 3 ^ k := dvd_pow_self 3 (by omega)
  have h2 : (3 : ℤ) ∣ 2 ^ n := by
    have := dvd_add h h3
    simpa [divD] using this
  have := Int.prime_three.dvd_of_dvd_pow h2
  omega

theorem not_dvd_six {n k p : ℕ} (hn : 1 ≤ n) (hk : 1 ≤ k) (hp : p.Prime)
    (hpD : (p : ℤ) ∣ divD n k) : ¬ p ∣ 6 := by
  intro h6
  rcases (Nat.Prime.dvd_mul hp).mp (show p ∣ 2 * 3 from h6) with h | h
  · have hp2 : p = 2 := (Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp h
    subst hp2
    exact (Int.not_even_iff_odd.mpr (odd_divD hn)) (even_iff_two_dvd.mpr (by exact_mod_cast hpD))
  · have hp3 : p = 3 := (Nat.prime_dvd_prime_iff_eq hp Nat.prime_three).mp h
    subst hp3
    exact three_not_dvd_divD hk (by exact_mod_cast hpD)

/-! Residues in `ZMod p` -/

theorem two_ne_zero_of_not_dvd_six {p : ℕ} (h6 : ¬ p ∣ 6) : (2 : ZMod p) ≠ 0 := by
  intro h
  have h' : ((2 : ℕ) : ZMod p) = 0 := by exact_mod_cast h
  rw [ZMod.natCast_eq_zero_iff] at h'
  exact h6 (dvd_trans h' (by norm_num))

theorem three_ne_zero_of_not_dvd_six {p : ℕ} (h6 : ¬ p ∣ 6) : (3 : ZMod p) ≠ 0 := by
  intro h
  have h' : ((3 : ℕ) : ZMod p) = 0 := by exact_mod_cast h
  rw [ZMod.natCast_eq_zero_iff] at h'
  exact h6 (dvd_trans h' (by norm_num))

theorem dvd_iff_pow_eq (p a b : ℕ) :
    (p : ℤ) ∣ 2 ^ a - 3 ^ b ↔ (2 : ZMod p) ^ a = (3 : ZMod p) ^ b := by
  rw [← ZMod.intCast_zmod_eq_zero_iff_dvd]
  push_cast
  exact sub_eq_zero

theorem mem_expLattice_iff {p : ℕ} [Fact p.Prime] (h3 : (3 : ZMod p) ≠ 0) (a b : ℕ) :
    ((a : ℤ), -(b : ℤ)) ∈ expLattice p ↔ (2 : ZMod p) ^ a = (3 : ZMod p) ^ b := by
  change (2 : ZMod p) ^ (a : ℤ) * (3 : ZMod p) ^ (-(b : ℤ)) = 1 ↔ _
  rw [zpow_neg, zpow_natCast, zpow_natCast]
  exact mul_inv_eq_one₀ (pow_ne_zero _ h3)

/-! The exponent homomorphism -/

/-- `(u, v) ↦ t^u s^v`, the exponent map of a pair of elements of a
commutative group, written additively. -/
def expHom {G : Type*} [CommGroup G] (t s : G) : ℤ × ℤ →+ Additive G where
  toFun x := Additive.ofMul (t ^ x.1 * s ^ x.2)
  map_zero' := by simp
  map_add' x y := by
    rw [← ofMul_mul]
    congr 1
    simp only [Prod.fst_add, Prod.snd_add, zpow_add]
    exact mul_mul_mul_comm _ _ _ _

theorem mem_ker_expHom {G : Type*} [CommGroup G] (t s : G) (x : ℤ × ℤ) :
    x ∈ (expHom t s).ker ↔ t ^ x.1 * s ^ x.2 = 1 := by
  rw [AddMonoidHom.mem_ker]
  exact ofMul_eq_zero

theorem mem_range_expHom {G : Type*} [CommGroup G] (t s : G) (y : Additive G) :
    y ∈ (expHom t s).range ↔ Additive.toMul y ∈ Subgroup.closure ({t, s} : Set G) := by
  rw [AddMonoidHom.mem_range, Subgroup.mem_closure_pair]
  constructor
  · rintro ⟨x, rfl⟩
    exact ⟨x.1, x.2, rfl⟩
  · rintro ⟨u, v, h⟩
    exact ⟨(u, v), by change Additive.ofMul (t ^ u * s ^ v) = y; rw [h]; rfl⟩

section Units

variable {p : ℕ} [Fact p.Prime] (h2 : (2 : ZMod p) ≠ 0) (h3 : (3 : ZMod p) ≠ 0)

theorem coe_ker_expHom :
    ((expHom (Units.mk0 (2 : ZMod p) h2) (Units.mk0 3 h3)).ker : Set (ℤ × ℤ)) =
      expLattice p := by
  ext x
  change x ∈ (expHom _ _).ker ↔ _
  rw [mem_ker_expHom, Units.ext_iff]
  simp [expLattice, Units.val_zpow_eq_zpow_val]

theorem unitsH_eq :
    unitsH p = Subgroup.closure ({Units.mk0 (2 : ZMod p) h2, Units.mk0 3 h3} : Set (ZMod p)ˣ) := by
  unfold unitsH
  congr 1
  ext u
  simp [Units.ext_iff]

/-- `Z^2/L_p ≃+ Additive H`: the first isomorphism theorem for the
exponent homomorphism, its range identified with `H`. -/
noncomputable def quotientEquiv :
    (ℤ × ℤ) ⧸ (expHom (Units.mk0 (2 : ZMod p) h2) (Units.mk0 3 h3)).ker ≃+
      Additive (unitsH p) :=
  (QuotientAddGroup.quotientKerEquivRange _).trans
    { toFun := fun y => Additive.ofMul ⟨Additive.toMul y.1, by
        rw [unitsH_eq h2 h3]
        exact (mem_range_expHom _ _ _).mp y.2⟩
      invFun := fun z => ⟨Additive.ofMul (Additive.toMul z).1, by
        rw [mem_range_expHom, ← unitsH_eq h2 h3]
        exact (Additive.toMul z).2⟩
      left_inv := fun _ => rfl
      right_inv := fun _ => rfl
      map_add' := fun _ _ => rfl }

theorem index_ker :
    (expHom (Units.mk0 (2 : ZMod p) h2) (Units.mk0 3 h3)).ker.index = Nat.card (unitsH p) :=
  (Nat.card_congr (quotientEquiv h2 h3).toEquiv).trans (Nat.card_congr Additive.toMul)

include h2 h3 in
theorem card_unitsH :
    Nat.card (unitsH p) = Nat.lcm (orderOf (2 : ZMod p)) (orderOf (3 : ZMod p)) := by
  have ht : orderOf (2 : ZMod p) = orderOf (Units.mk0 (2 : ZMod p) h2) := by
    rw [← orderOf_units, Units.val_mk0]
  have hs : orderOf (3 : ZMod p) = orderOf (Units.mk0 (3 : ZMod p) h3) := by
    rw [← orderOf_units, Units.val_mk0]
  rw [ht, hs]
  have htH : Units.mk0 (2 : ZMod p) h2 ∈ unitsH p := by
    rw [unitsH_eq h2 h3]
    exact Subgroup.subset_closure (by simp)
  have hsH : Units.mk0 (3 : ZMod p) h3 ∈ unitsH p := by
    rw [unitsH_eq h2 h3]
    exact Subgroup.subset_closure (by simp)
  apply Nat.dvd_antisymm
  · obtain ⟨g, hg⟩ := IsCyclic.exists_generator (α := unitsH p)
    rw [← orderOf_eq_card_of_forall_mem_zpowers hg, ← Subgroup.orderOf_coe]
    apply orderOf_dvd_of_pow_eq_one
    have hle : unitsH p ≤ (powMonoidHom (Nat.lcm (orderOf (Units.mk0 (2 : ZMod p) h2))
        (orderOf (Units.mk0 (3 : ZMod p) h3))) : (ZMod p)ˣ →* (ZMod p)ˣ).ker := by
      rw [unitsH_eq h2 h3, Subgroup.closure_le]
      intro x hx
      rcases hx with rfl | rfl
      · exact orderOf_dvd_iff_pow_eq_one.mp (Nat.dvd_lcm_left _ _)
      · exact orderOf_dvd_iff_pow_eq_one.mp (Nat.dvd_lcm_right _ _)
    exact hle g.2
  · refine Nat.lcm_dvd ?_ ?_
    · rw [← Subgroup.orderOf_mk _ htH]
      exact orderOf_dvd_natCard _
    · rw [← Subgroup.orderOf_mk _ hsH]
      exact orderOf_dvd_natCard _

include h2 h3 in
theorem lcm_dvd_sub_one :
    Nat.lcm (orderOf (2 : ZMod p)) (orderOf (3 : ZMod p)) ∣ p - 1 := by
  rw [← card_unitsH h2 h3, ← ZMod.card_units p, ← Nat.card_eq_fintype_card]
  exact Subgroup.card_subgroup_dvd_card _

theorem finrank_ker :
    Module.finrank ℤ (expHom (Units.mk0 (2 : ZMod p) h2) (Units.mk0 3 h3)).ker = 2 := by
  set S := (expHom (Units.mk0 (2 : ZMod p) h2) (Units.mk0 3 h3)).ker
  let f : S →ₗ[ℤ] ℤ × ℤ := S.subtype.toIntLinearMap
  have hf : Function.Injective f := Subtype.val_injective
  have : Module.Finite ℤ S := Module.Finite.of_injective f hf
  have hprod : Module.finrank ℤ (ℤ × ℤ) = 2 := by simp
  apply le_antisymm
  · exact hprod ▸ LinearMap.finrank_le_finrank_of_injective hf
  · have ha : 0 < orderOf (Units.mk0 (2 : ZMod p) h2) := orderOf_pos _
    have hb : 0 < orderOf (Units.mk0 (3 : ZMod p) h3) := orderOf_pos _
    have hmemA : ((orderOf (Units.mk0 (2 : ZMod p) h2) : ℤ), (0 : ℤ)) ∈ S := by
      rw [mem_ker_expHom]
      simp [pow_orderOf_eq_one]
    have hmemB : ((0 : ℤ), (orderOf (Units.mk0 (3 : ZMod p) h3) : ℤ)) ∈ S := by
      rw [mem_ker_expHom]
      simp [pow_orderOf_eq_one]
    let v : Fin 2 → S := ![⟨_, hmemA⟩, ⟨_, hmemB⟩]
    have hv : LinearIndependent ℤ v := by
      apply LinearIndependent.of_comp f
      rw [show f ∘ v = ![((orderOf (Units.mk0 (2 : ZMod p) h2) : ℤ), (0 : ℤ)),
          ((0 : ℤ), (orderOf (Units.mk0 (3 : ZMod p) h3) : ℤ))] from by
        funext i
        fin_cases i <;> rfl]
      rw [LinearIndependent.pair_iff]
      intro x y hxy
      simp only [Prod.smul_mk, smul_eq_mul, mul_zero, Prod.mk_add_mk, add_zero, zero_add,
        Prod.mk_eq_zero] at hxy
      refine ⟨?_, ?_⟩
      · rcases mul_eq_zero.mp hxy.1 with h | h
        · exact h
        · omega
      · rcases mul_eq_zero.mp hxy.2 with h | h
        · exact h
        · omega
    simpa using hv.fintype_card_le_finrank

end Units

/-! (v): the order link -/

theorem order_link {p n k : ℕ} (hpow : (2 : ZMod p) ^ n = (3 : ZMod p) ^ k) (hn : n ≠ 0)
    (hk : k ≠ 0) :
    orderOf (2 : ZMod p) / Nat.gcd n (orderOf (2 : ZMod p)) =
      orderOf (3 : ZMod p) / Nat.gcd k (orderOf (3 : ZMod p)) := by
  rw [Nat.gcd_comm, Nat.gcd_comm k, ← orderOf_pow' _ hn, ← orderOf_pow' _ hk, hpow]

/-! (vi): the Legendre symbols at 2 and 3 -/

theorem legendre_pow_eq {p n k : ℕ} [Fact p.Prime]
    (hpow : (2 : ZMod p) ^ n = (3 : ZMod p) ^ k) :
    legendreSym p 2 ^ n = legendreSym p 3 ^ k := by
  simp only [legendreSym, Int.cast_ofNat, ← map_pow, hpow]

theorem legendre_two {p : ℕ} [Fact p.Prime] (hp2 : p ≠ 2) :
    legendreSym p 2 = if p % 8 = 1 ∨ p % 8 = 7 then 1 else -1 := by
  have hodd : p % 2 = 1 := (Nat.Prime.mod_two_eq_one_iff_ne_two (Fact.out)).mpr hp2
  rw [legendreSym.at_two hp2, ZMod.χ₈_nat_eq_if_mod_eight]
  split_ifs <;> first | rfl | omega

theorem neg_one_pow_half {p : ℕ} (hodd : p % 2 = 1) :
    (-1 : ℤ) ^ (p / 2) = if p % 4 = 1 then 1 else -1 := by
  rcases Nat.even_or_odd (p / 2) with h | h
  · rw [h.neg_one_pow]
    obtain ⟨r, hr⟩ := h
    split_ifs <;> first | rfl | omega
  · rw [h.neg_one_pow]
    obtain ⟨r, hr⟩ := h
    split_ifs <;> first | rfl | omega

theorem legendre_three {p : ℕ} [Fact p.Prime] (hp2 : p ≠ 2) (hp3 : p ≠ 3) :
    legendreSym p 3 = if p % 12 = 1 ∨ p % 12 = 11 then 1 else -1 := by
  have hodd : p % 2 = 1 := (Nat.Prime.mod_two_eq_one_iff_ne_two (Fact.out)).mpr hp2
  have h3 : p % 3 ≠ 0 := by
    intro h
    exact hp3 ((Nat.prime_dvd_prime_iff_eq Nat.prime_three Fact.out).mp
      (Nat.dvd_of_mod_eq_zero h)).symm
  have hqr : legendreSym p 3 = (-1) ^ (p / 2) * legendreSym 3 p := by
    have := legendreSym.quadratic_reciprocity' (p := 3) (q := p) (by decide) hp2
    simpa using this
  have hmod : legendreSym 3 (p : ℤ) = legendreSym 3 ((p : ℤ) % 3) := legendreSym.mod 3 p
  have h32 : legendreSym 3 2 = -1 := by
    rw [legendreSym.at_two (by decide), ZMod.χ₈_nat_eq_if_mod_eight]
    decide
  rw [hqr, hmod, neg_one_pow_half hodd]
  rcases (show (p : ℤ) % 3 = 1 ∨ (p : ℤ) % 3 = 2 by omega) with h | h <;> rw [h]
  · rw [legendreSym.at_one]
    split_ifs <;> first | rfl | omega
  · rw [h32]
    split_ifs <;> first | rfl | omega

theorem legendre_cases {p n k : ℕ} [Fact p.Prime] (hp2 : p ≠ 2) (hp3 : p ≠ 3)
    (heq : legendreSym p 2 ^ n = legendreSym p 3 ^ k) :
    (Even n → Odd k → (p : ℤ) ≡ 1 [ZMOD 12] ∨ (p : ℤ) ≡ -1 [ZMOD 12]) ∧
    (Odd n → Even k → (p : ℤ) ≡ 1 [ZMOD 8] ∨ (p : ℤ) ≡ -1 [ZMOD 8]) ∧
    (Odd n → Odd k → (p : ℤ) ≡ 1 [ZMOD 24] ∨ (p : ℤ) ≡ -1 [ZMOD 24] ∨
      (p : ℤ) ≡ 5 [ZMOD 24] ∨ (p : ℤ) ≡ -5 [ZMOD 24]) := by
  have hodd : p % 2 = 1 := (Nat.Prime.mod_two_eq_one_iff_ne_two (Fact.out)).mpr hp2
  have h3 : p % 3 ≠ 0 := by
    intro h
    exact hp3 ((Nat.prime_dvd_prime_iff_eq Nat.prime_three Fact.out).mp
      (Nat.dvd_of_mod_eq_zero h)).symm
  rw [legendre_two hp2, legendre_three hp2 hp3] at heq
  simp only [Int.ModEq]
  refine ⟨fun hn hk => ?_, fun hn hk => ?_, fun hn hk => ?_⟩
  · split_ifs at heq <;> simp [hn.neg_one_pow, hk.neg_one_pow] at heq <;> omega
  · split_ifs at heq <;> simp [hn.neg_one_pow, hk.neg_one_pow] at heq <;> omega
  · split_ifs at heq <;> simp [hn.neg_one_pow, hk.neg_one_pow] at heq <;> omega


/-! The claim -/

theorem claim : statement := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro n k hn _hk
    exact divD_ne_zero hn
  · intro n k hn hk p _ hpD
    exact not_dvd_six hn hk Fact.out hpD
  · intro n k _hn _hk p _ hpD
    exact (Int.modEq_iff_dvd.mpr hpD).symm
  · intro n k hn hk p _ hpD
    have h6 := not_dvd_six hn hk Fact.out hpD
    have h2 := two_ne_zero_of_not_dvd_six h6
    have h3 := three_ne_zero_of_not_dvd_six h6
    exact ⟨_, coe_ker_expHom h2 h3, finrank_ker h2 h3, ⟨quotientEquiv h2 h3⟩,
      index_ker h2 h3, card_unitsH h2 h3, lcm_dvd_sub_one h2 h3⟩
  · intro n k hn hk p _ hpD a b
    have h3 := three_ne_zero_of_not_dvd_six (not_dvd_six hn hk Fact.out hpD)
    rw [dvd_iff_pow_eq, mem_expLattice_iff h3]
  · intro n k hn hk p _ hpD
    exact order_link ((dvd_iff_pow_eq p n k).mp hpD) (by omega) (by omega)
  · intro n k hn hk p _ hpD
    have h6 := not_dvd_six hn hk Fact.out hpD
    have hp2 : p ≠ 2 := by
      rintro rfl
      exact h6 (by norm_num)
    have hp3 : p ≠ 3 := by
      rintro rfl
      exact h6 (by norm_num)
    have heq := legendre_pow_eq ((dvd_iff_pow_eq p n k).mp hpD)
    exact ⟨heq, legendre_cases hp2 hp3 heq⟩

end Collatz.L73
