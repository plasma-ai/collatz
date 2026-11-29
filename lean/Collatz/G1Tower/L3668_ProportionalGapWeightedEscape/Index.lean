/-
Collatz/G1Tower/L3668_ProportionalGapWeightedEscape/Index.lean -- the integer forms `c_0`, `c_1` as additive maps, the divisibility `3^e_h ∣ c_1`, the index
`[S_h : B_h] = 3^e_h` and the primitive escape.
-/
import Collatz.G1Tower.L3668_ProportionalGapWeightedEscape.Adic

section
open Polynomial Collatz.L3663 Collatz.L3667

namespace Collatz.L3668

theorem CU_add (a : ℕ) (η : ℤ) (h : ℕ) (x y : Vec) :
    CU a η h (mm h) (uPoly (x + y)) = CU a η h (mm h) (uPoly x) + CU a η h (mm h) (uPoly y) := by
  rw [CU_uPoly, CU_uPoly, CU_uPoly, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun p _ => ?_
  simp only [Pi.add_apply]
  rw [Int.cast_add, map_add, add_mul]

theorem AU_add (a h : ℕ) (x y : Vec) :
    AU a h (mm h) (uPoly (x + y)) = AU a h (mm h) (uPoly x) + AU a h (mm h) (uPoly y) := by
  rw [AU_uPoly, AU_uPoly, AU_uPoly, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun p _ => ?_
  simp only [Pi.add_apply]
  rw [Int.cast_add, map_add, add_mul]

theorem c0_add {η : ℤ} (hη : η = 1 ∨ η = -1) {h : ℕ} (hh : 1 ≤ h) (x y : Vec) :
    c0 η h (x + y) = c0 η h x + c0 η h y := by
  have ha : Odd (3 : ℕ) := by decide
  obtain ⟨cx, hx⟩ := form_exists ha hη hh x
  obtain ⟨cy, hy⟩ := form_exists ha hη hh y
  obtain ⟨cxy, hxy⟩ := form_exists ha hη hh (x + y)
  rw [c0_eq hx, c0_eq hy, c0_eq hxy]
  have : (cxy.2 : ℚ) = cx.2 + cy.2 := by
    rw [hxy.2, hx.2, hy.2, CU_add, proj_add]; ring
  exact_mod_cast this

theorem c1_add {η : ℤ} (hη : η = 1 ∨ η = -1) {h : ℕ} (hh : 1 ≤ h) (x y : Vec) :
    c1 h (x + y) = c1 h x + c1 h y := by
  have ha : Odd (3 : ℕ) := by decide
  obtain ⟨cx, hx⟩ := form_exists ha hη hh x
  obtain ⟨cy, hy⟩ := form_exists ha hη hh y
  obtain ⟨cxy, hxy⟩ := form_exists ha hη hh (x + y)
  rw [c1_eq hx, c1_eq hy, c1_eq hxy]
  have : (cxy.1 : ℚ) = cx.1 + cy.1 := by
    rw [hxy.1, hx.1, hy.1, AU_add, proj_add]; ring
  exact_mod_cast this

theorem c1_div {η : ℤ} {h : ℕ} (hh : 1 ≤ h) {x : Vec} {c : ℤ × ℤ}
    (hc : IsForm 3 η h x c) : (3 : ℤ) ^ eh h ∣ c.1 := by
  have ha : Odd (3 : ℕ) := by decide
  rw [c1_eq_gz ha hh hc]
  refine Finset.dvd_sum fun p _ => Dvd.dvd.mul_left ?_ _
  have hj : (p.1 : ℕ) ≤ 2 := by have := p.1.isLt; omega
  obtain ⟨z, hz⟩ := projA_int_div ha hh ((p.2 : ℕ) + 0) p.1 hj
  simp only [Nat.cast_ofNat] at hz
  refine ⟨z, ?_⟩
  have h1 : ((gz 3 h p : ℤ) : ℚ) = (DD 3 h : ℚ) * rowP 3 h p 0 := gz_spec ha hh p
  unfold rowP at h1
  have hDD : (DD 3 h : ℚ) = (2 : ℚ) ^ dd h * (3 : ℚ) ^ (28 * h + 60) := by
    unfold DD; push_cast; ring
  have hT : T1 (2 * h) = 2 * h ^ 2 + h := T1_two_mul h
  have h3 : ((3 : ℚ) ^ T1 (2 * h)) ≠ 0 := by positivity
  have h2 : (2 : ℚ) ^ dd h * proj (tt ^ ((p.2 : ℕ) + 0) * Aj 3 h (mm h) p.1) =
      (3 : ℚ) ^ T1 (2 * h) * z := by
    rw [← hz]; field_simp
  have : ((gz 3 h p : ℤ) : ℚ) = (((3 : ℤ) ^ eh h * z : ℤ) : ℚ) := by
    rw [h1, hDD]
    push_cast
    have e : eh h = 28 * h + 60 + T1 (2 * h) := by unfold eh; rw [hT]; ring
    rw [e, pow_add (3 : ℚ) (28 * h + 60) (T1 (2 * h))]
    calc (2 : ℚ) ^ dd h * 3 ^ (28 * h + 60) * proj (tt ^ ((p.2 : ℕ) + 0) * Aj 3 h (mm h) p.1)
        = 3 ^ (28 * h + 60) * ((2 : ℚ) ^ dd h * proj (tt ^ ((p.2 : ℕ) + 0) * Aj 3 h (mm h) p.1)) := by
          ring
      _ = _ := by rw [h2]; ring
  exact_mod_cast this

end Collatz.L3668
end

section
open Polynomial Collatz.L3663 Collatz.L3667

namespace Collatz.L3668

/-- `S_h` as an additive subgroup. -/
def Sspan (h : ℕ) : AddSubgroup Vec := (Submodule.span ℤ (Sh 3 h)).toAddSubgroup

theorem mem_Sspan {h : ℕ} (hh : 1 ≤ h) {x : Vec} : x ∈ Sspan h ↔ x ∈ Sh 3 h := by
  have ha : Odd (3 : ℕ) := by decide
  have e := (lattice_part ha le_rfl hh).1
  exact Set.ext_iff.1 e x

/-- The reduction `c_0 mod N` on `S_h`. -/
noncomputable def c0mod (η : ℤ) (hη : η = 1 ∨ η = -1) {h : ℕ} (hh : 1 ≤ h) (N : ℕ) : Sspan h →+ ZMod N :=
  (Int.castAddHom (ZMod N)).comp
    (AddMonoidHom.mk' (fun s : Sspan h => c0 η h s.1) fun s t => c0_add hη hh s.1 t.1)

theorem c0mod_apply (η : ℤ) (hη : η = 1 ∨ η = -1) {h : ℕ} (hh : 1 ≤ h) (N : ℕ) (s : Sspan h) :
    c0mod η hη hh N s = ((c0 η h s.1 : ℤ) : ZMod N) := rfl

theorem c0mod_surj (η : ℤ) (hη : η = 1 ∨ η = -1) {h : ℕ} (hh : 1 ≤ h) (N : ℕ)
    (hN : (N : ℤ) = 3 ^ eh h) : Function.Surjective (c0mod η hη hh N) := by
  obtain ⟨x0, hx0, hu⟩ := exists_unit_member η hη hh
  have hcop : IsCoprime ((3 : ℤ) ^ eh h) (c0 η h x0) :=
    (Int.prime_three.irreducible.coprime_iff_not_dvd.2 hu).pow_left
  rw [← hN] at hcop
  obtain ⟨u, v, huv⟩ := hcop
  intro r
  obtain ⟨n, rfl⟩ := ZMod.intCast_surjective r
  refine ⟨(v * n) • ⟨x0, (mem_Sspan hh).2 hx0⟩, ?_⟩
  rw [map_zsmul, c0mod_apply]
  simp only [zsmul_eq_mul]
  have h3 : ((N : ℕ) : ZMod N) = 0 := ZMod.natCast_self _
  have : ((u * (N : ℤ) + v * c0 η h x0 : ℤ) : ZMod N) = 1 := by rw [huv]; simp
  push_cast at this
  rw [h3, mul_zero, zero_add] at this
  calc ((v * n : ℤ) : ZMod N) * (c0 η h x0 : ZMod N)
      = (n : ZMod N) * ((v : ZMod N) * (c0 η h x0 : ZMod N)) := by
        push_cast; ring
    _ = n := by rw [this]; simp

end Collatz.L3668
end

section
open Polynomial Collatz.L3663 Collatz.L3667

namespace Collatz.L3668

theorem relIndex_eq (η : ℤ) (hη : η = 1 ∨ η = -1) {h : ℕ} (hh : 1 ≤ h) :
    AddSubgroup.relIndex (AddSubgroup.closure (Bh η h)) (Sspan h) = 3 ^ eh h := by
  obtain ⟨N, hN⟩ : ∃ N : ℕ, N = 3 ^ eh h := ⟨_, rfl⟩
  have hNZ : (N : ℤ) = 3 ^ eh h := by rw [hN]; push_cast; rfl
  have hker : (Bh η h : Set Vec) =
      ((c0mod η hη hh N).ker.map (Sspan h).subtype : AddSubgroup Vec) := by
    ext x
    constructor
    · rintro ⟨hx, hd⟩
      refine ⟨⟨x, (mem_Sspan hh).2 hx⟩, ?_, rfl⟩
      rw [SetLike.mem_coe, AddMonoidHom.mem_ker, c0mod_apply, ZMod.intCast_zmod_eq_zero_iff_dvd, hNZ]
      exact hd
    · rintro ⟨s, hs, rfl⟩
      rw [SetLike.mem_coe, AddMonoidHom.mem_ker, c0mod_apply, ZMod.intCast_zmod_eq_zero_iff_dvd, hNZ] at hs
      exact ⟨(mem_Sspan hh).1 s.2, hs⟩
  have hcm : ((c0mod η hη hh N).ker.map (Sspan h).subtype).addSubgroupOf (Sspan h) =
      (c0mod η hη hh N).ker :=
    AddSubgroup.comap_map_eq_self_of_injective Subtype.val_injective _
  rw [hker, AddSubgroup.closure_eq, AddSubgroup.relIndex, hcm,
    AddSubgroup.index_ker, AddMonoidHom.range_eq_top_of_surjective _ (c0mod_surj η hη hh N hNZ)]
  rw [AddSubgroup.card_top, Nat.card_zmod, hN]


theorem primitive_ne (η : ℤ) {h : ℕ} (hh : 1 ≤ h) {x : Vec} (hx : x ∈ Sh 3 h) (hxB : x ∉ Bh η h)
    {c : ℤ × ℤ} (hc : IsForm 3 η h x c) (M : ℤ) :
    c.1 / (Int.gcd c.1 c.2 : ℤ) * M + c.2 / (Int.gcd c.1 c.2 : ℤ) ≠ 0 := by
  intro H
  have hd1 : (3 : ℤ) ^ eh h ∣ c.1 := c1_div hh hc
  have hd2 : ¬ (3 : ℤ) ^ eh h ∣ c.2 := fun hd => hxB ⟨hx, by rw [c0_eq hc]; exact hd⟩
  have hc2 : c.2 ≠ 0 := fun h0 => hd2 (by rw [h0]; exact dvd_zero _)
  have hg : (Int.gcd c.1 c.2 : ℤ) ≠ 0 := by
    intro h0
    have := Int.gcd_eq_zero_iff.1 (by exact_mod_cast h0)
    exact hc2 this.2
  have e1 : c.1 / (Int.gcd c.1 c.2 : ℤ) * (Int.gcd c.1 c.2 : ℤ) = c.1 :=
    Int.ediv_mul_cancel (Int.gcd_dvd_left _ _)
  have e2 : c.2 / (Int.gcd c.1 c.2 : ℤ) * (Int.gcd c.1 c.2 : ℤ) = c.2 :=
    Int.ediv_mul_cancel (Int.gcd_dvd_right _ _)
  have H2 : c.1 * M + c.2 = 0 := by
    have := congrArg (fun t => t * (Int.gcd c.1 c.2 : ℤ)) H
    simp only [add_mul, zero_mul] at this
    rw [mul_right_comm, e1, e2] at this
    exact this
  apply hd2
  have : c.2 = -(c.1 * M) := by linarith
  rw [this]
  exact (hd1.mul_right M).neg_right

end Collatz.L3668
end
