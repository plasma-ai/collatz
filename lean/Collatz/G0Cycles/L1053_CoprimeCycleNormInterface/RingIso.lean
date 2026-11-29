/-
Collatz/G0Cycles/L1053_CoprimeCycleNormInterface/RingIso.lean -- helper module of the
proof of claim L1053: the isomorphism R/(beta) = Z/Delta.

Wiki claim: wiki/theory/g0_cycles/L1053_coprime_cycle_norm_interface.
-/
import Collatz.G0Cycles.L1053_CoprimeCycleNormInterface.RingUnits

open Polynomial

namespace Collatz.L1053

section Iso

variable {K A : ℕ} (hK : 0 < K) {α : ℝ} (hα0 : 0 < α) (hαK : α ^ K = 2)
  (hcop : Nat.Coprime A K) {n : ℕ} (hn : n = ((2 : ℤ) ^ A - 3 ^ K).natAbs)
  (hn2 : Nat.Coprime 2 n) (hn3 : Nat.Coprime 3 n)
include hK hα0 hαK hcop hn hn2 hn3

theorem exists_ev_data :
    ∃ (E : ringR α →+* ZMod n) (G : (ZMod n)ˣ),
      (G : ZMod n) ^ K = 2 ∧ (G : ZMod n) ^ A = 3 ∧
      (∀ c : ℤ, ∃ x : ringR α, (x : ℝ) = α ^ c ∧ E x = ((G ^ c : (ZMod n)ˣ) : ZMod n)) ∧
      (∀ (x : ringR α) (s : ℕ) (p : ℤ[X]), (x : ℝ) = aeval α p / 2 ^ s →
        ∃ i2 : ZMod n, 2 * i2 = 1 ∧ E x = evalG (G : ZMod n) p * i2 ^ s) ∧
      (∀ x : ringR α, x ∈ betaIdeal α A ↔ E x = 0) ∧
      Nonempty ((ringR α ⧸ betaIdeal α A) ≃+* ZMod n) := by
  have h23 : (2 : ZMod n) ^ A = 3 ^ K := by
    have h1 : (((2 : ℤ) ^ A - 3 ^ K : ℤ) : ZMod n) = 0 := by
      rw [CharP.intCast_eq_zero_iff (ZMod n) n, hn]
      exact Int.natAbs_dvd_self
    push_cast at h1
    exact sub_eq_zero.mp h1
  set U2 : (ZMod n)ˣ := ZMod.unitOfCoprime 2 hn2 with hU2
  set U3 : (ZMod n)ˣ := ZMod.unitOfCoprime 3 hn3 with hU3
  have hU : U2 ^ A = U3 ^ K := by
    apply Units.ext
    simpa [hU2, hU3] using h23
  obtain ⟨u, v, huv, hG1, hG2⟩ := exists_root_units hcop U2 U3 hU
  set G : (ZMod n)ˣ := U2 ^ u * U3 ^ v with hG
  have hg : (G : ZMod n) ^ K = 2 := by
    have := congrArg Units.val hG1
    simpa [hU2] using this
  have hg3 : (G : ZMod n) ^ A = 3 := by
    have := congrArg Units.val hG2
    simp [hU3] at this
    exact this
  set i2 : ZMod n := ((U2⁻¹ : (ZMod n)ˣ) : ZMod n) with hi2def
  have hi2 : 2 * i2 = 1 := by
    have := U2.mul_inv
    simpa [hU2, hi2def] using this
  set E : ringR α →+* ZMod n := evHom (G : ZMod n) i2 hK hαK hg hi2 with hE
  have hEspec : ∀ (x : ringR α) (s : ℕ) (p : ℤ[X]), (x : ℝ) = aeval α p / 2 ^ s →
      E x = evalG (G : ZMod n) p * i2 ^ s := fun x s p hx =>
    ev_spec (G : ZMod n) i2 hK hαK hg hi2 x s p hx
  let aR : ringR α := ⟨α, alpha_mem_ringR α⟩
  have hEa : E aR = G := by
    rw [hEspec aR 0 X (by simp [aR])]; simp [evalG]
  let bR : ringR α := aR ^ A - 3
  have hbR : (bR : ℝ) = α ^ A - 3 := by simp [bR, aR]; rfl
  have hbmem : bR ∈ betaIdeal α A := Ideal.subset_span hbR
  have hEb : E bR = 0 := by rw [map_sub, map_pow, hEa, hg3, map_ofNat]; exact sub_self _
  have hker : ∀ x ∈ betaIdeal α A, E x = 0 := by
    intro x hx
    have : betaIdeal α A ≤ RingHom.ker E := by
      refine Ideal.span_le.mpr fun b hb => ?_
      have : b = bR := Subtype.ext (by rw [hbR]; exact hb)
      rw [SetLike.mem_coe, RingHom.mem_ker, this, hEb]
    exact this hx
  let evq : (ringR α ⧸ betaIdeal α A) →+* ZMod n := Ideal.Quotient.lift (betaIdeal α A) E hker
  let π : ringR α →+* (ringR α ⧸ betaIdeal α A) := Ideal.Quotient.mk (betaIdeal α A)
  have haK : aR ^ K = 2 := Subtype.ext (by simp [aR, hαK]; rfl)
  have hΔmem : ((2 : ringR α) ^ A - 3 ^ K) ∈ betaIdeal α A := by
    have h1 : (2 : ringR α) ^ A - 3 ^ K = (aR ^ A) ^ K - 3 ^ K := by
      rw [← pow_mul, mul_comm, pow_mul, haK]
    rw [h1]
    obtain ⟨c, hc⟩ := sub_dvd_pow_sub_pow (aR ^ A) (3 : ringR α) K
    rw [hc]
    exact Ideal.mul_mem_right c _ hbmem
  have hΔπ : π ((2 : ringR α) ^ A - 3 ^ K) = 0 := Ideal.Quotient.eq_zero_iff_mem.mpr hΔmem
  have hnQ : ((n : ℤ) : ringR α ⧸ betaIdeal α A) = 0 := by
    have hΔQ : (((2 : ℤ) ^ A - 3 ^ K : ℤ) : ringR α ⧸ betaIdeal α A) = 0 := by
      have h1 : π ((2 : ringR α) ^ A - 3 ^ K) =
          (2 : ringR α ⧸ betaIdeal α A) ^ A - 3 ^ K := by
        rw [map_sub, map_pow, map_pow, map_ofNat π 2, map_ofNat π 3]
      have h2 : (((2 : ℤ) ^ A - 3 ^ K : ℤ) : ringR α ⧸ betaIdeal α A) =
          (2 : ringR α ⧸ betaIdeal α A) ^ A - 3 ^ K := by push_cast; rfl
      rw [h2, ← h1, hΔπ]
    rcases Int.natAbs_eq ((2 : ℤ) ^ A - 3 ^ K) with h | h
    · rw [← hn] at h
      rw [h] at hΔQ
      exact hΔQ
    · rw [← hn] at h
      rw [h] at hΔQ
      simpa using hΔQ
  let ψ : ZMod n →+* (ringR α ⧸ betaIdeal α A) :=
    (Ideal.Quotient.lift (Ideal.span {(n : ℤ)}) (Int.castRingHom (ringR α ⧸ betaIdeal α A))
      (fun a ha => by
        obtain ⟨c, rfl⟩ := Ideal.mem_span_singleton.mp ha
        rw [map_mul, eq_intCast, hnQ, zero_mul])).comp (Int.quotientSpanNatEquivZMod n).symm.toRingHom
  have hcomp : evq.comp ψ = RingHom.id _ := RingHom.ext_zmod _ _
  let a' : ringR α := ⟨α⁻¹, alpha_inv_mem_ringR hK hα0 hαK⟩
  have haa' : aR * a' = 1 := Subtype.ext (by simp [aR, a', hα0.ne'])
  let Ua : (ringR α ⧸ betaIdeal α A)ˣ := Units.mkOfMulEqOne (π aR) (π a')
    (by rw [← map_mul, haa', map_one])
  let V2 : (ringR α ⧸ betaIdeal α A)ˣ := Units.map ψ.toMonoidHom U2
  let V3 : (ringR α ⧸ betaIdeal α A)ˣ := Units.map ψ.toMonoidHom U3
  have hUa1 : Ua ^ K = V2 := by
    apply Units.ext
    simp only [Units.val_pow_eq_pow_val, Units.val_mkOfMulEqOne, V2, Units.coe_map,
      MonoidHom.coe_coe, hU2, ZMod.coe_unitOfCoprime, Ua, Nat.cast_ofNat]
    rw [← map_pow, haK, map_ofNat π 2]
    exact (map_ofNat ψ 2).symm
  have hUa2 : Ua ^ A = V3 := by
    apply Units.ext
    simp only [Units.val_pow_eq_pow_val, Units.val_mkOfMulEqOne, V3, Units.coe_map,
      MonoidHom.coe_coe, hU3, ZMod.coe_unitOfCoprime, Ua, Nat.cast_ofNat]
    have h1 : aR ^ A = bR + 3 := by simp [bR]
    rw [← map_pow, h1, map_add, Ideal.Quotient.eq_zero_iff_mem.mpr hbmem, zero_add,
      map_ofNat π 3]
    exact (map_ofNat ψ 3).symm
  have hUa : Ua = Units.map ψ.toMonoidHom G := by
    rw [eq_zpow_mul_zpow Ua V2 V3 u v huv hUa1 hUa2, hG]
    simp [V2, V3, map_zpow]
  have hpa : π aR = ψ (G : ZMod n) := by
    have := congrArg Units.val hUa
    simpa [Ua] using this
  let hR : ringR α := ⟨1 / 2, half_mem_ringR α⟩
  have h2R : (2 : ringR α) * hR = 1 := Subtype.ext (by
    show ((2 : ringR α) : ℝ) * (1 / 2) = 1
    have : ((2 : ringR α) : ℝ) = 2 := rfl
    rw [this]; norm_num)
  have hph : π hR = ψ i2 := by
    have e1 : (2 : ringR α ⧸ betaIdeal α A) * π hR = 1 := by
      rw [← map_ofNat π 2, ← map_mul, h2R, map_one]
    have e2 : (2 : ringR α ⧸ betaIdeal α A) * ψ i2 = 1 := by
      rw [← map_ofNat ψ 2, ← map_mul, hi2, map_one]
    calc π hR = π hR * (2 * ψ i2) := by rw [e2, mul_one]
      _ = (2 * π hR) * ψ i2 := by ring
      _ = ψ i2 := by rw [e1, one_mul]
  have key : ∀ y (hy : y ∈ Subring.closure ({1 / 2, α} : Set ℝ)),
      π ⟨y, hy⟩ ∈ ψ.range := by
    intro y hy
    induction hy using Subring.closure_induction with
    | mem x hx =>
      simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hx
      rcases hx with rfl | rfl
      · exact ⟨i2, hph.symm⟩
      · exact ⟨G, hpa.symm⟩
    | zero =>
      show π (0 : ringR α) ∈ ψ.range
      rw [map_zero]; exact zero_mem _
    | one =>
      show π (1 : ringR α) ∈ ψ.range
      rw [map_one]; exact one_mem _
    | add x y hx hy ihx ihy =>
      have : (⟨x + y, add_mem hx hy⟩ : ringR α) = ⟨x, hx⟩ + ⟨y, hy⟩ := rfl
      rw [this, map_add]; exact add_mem ihx ihy
    | neg x hx ihx =>
      have : (⟨-x, neg_mem hx⟩ : ringR α) = -⟨x, hx⟩ := rfl
      rw [this, map_neg]; exact neg_mem ihx
    | mul x y hx hy ihx ihy =>
      have : (⟨x * y, mul_mem hx hy⟩ : ringR α) = ⟨x, hx⟩ * ⟨y, hy⟩ := rfl
      rw [this, map_mul]; exact mul_mem ihx ihy
  have hsurj : ∀ q : ringR α ⧸ betaIdeal α A, ∃ z, ψ z = q := by
    intro q
    obtain ⟨x, rfl⟩ := Ideal.Quotient.mk_surjective q
    exact key x.1 x.2
  have hinj : Function.Injective ψ := by
    intro a b h
    have h1 := RingHom.congr_fun hcomp a
    have h2 := RingHom.congr_fun hcomp b
    simp only [RingHom.comp_apply, RingHom.id_apply] at h1 h2
    rw [← h1, ← h2, h]
  have hEπ : ∀ x : ringR α, evq (π x) = E x := fun x => rfl
  have hkernel : ∀ x : ringR α, x ∈ betaIdeal α A ↔ E x = 0 := by
    intro x
    refine ⟨hker x, fun hx => ?_⟩
    obtain ⟨z, hz⟩ := hsurj (π x)
    have h1 : z = 0 := by
      have := RingHom.congr_fun hcomp z
      simp only [RingHom.comp_apply, RingHom.id_apply] at this
      rw [← this, hz, hEπ, hx]
    have h2 : π x = 0 := by rw [← hz, h1, map_zero]
    exact Ideal.Quotient.eq_zero_iff_mem.mp h2
  have hEa' : E a' = ((G⁻¹ : (ZMod n)ˣ) : ZMod n) := by
    have h := congrArg E haa'
    rw [map_mul, hEa, map_one] at h
    calc E a' = ((G⁻¹ : (ZMod n)ˣ) : ZMod n) * ((G : ZMod n) * E a') := by
          rw [← mul_assoc, Units.inv_mul, one_mul]
      _ = ((G⁻¹ : (ZMod n)ˣ) : ZMod n) := by rw [h, mul_one]
  refine ⟨E, G, hg, hg3, ?_, fun x s p hx => ⟨i2, hi2, hEspec x s p hx⟩, hkernel,
    ⟨(RingEquiv.ofBijective ψ ⟨hinj, hsurj⟩).symm⟩⟩
  intro c
  rcases Int.eq_nat_or_neg c with ⟨m, rfl | rfl⟩
  · refine ⟨aR ^ m, by simp [aR], ?_⟩
    rw [map_pow, hEa, zpow_natCast, Units.val_pow_eq_pow_val]
  · refine ⟨a' ^ m, by simp [a'], ?_⟩
    rw [map_pow, hEa', zpow_neg, zpow_natCast, ← inv_pow, Units.val_pow_eq_pow_val]

end Iso

end Collatz.L1053
