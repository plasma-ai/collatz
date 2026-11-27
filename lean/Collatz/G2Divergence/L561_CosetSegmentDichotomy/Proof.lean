/-
Collatz/G2Divergence/L561_CosetSegmentDichotomy/Proof.lean -- proof of
claim L561.

Wiki claim: wiki/theory/g2_divergence/L561_coset_segment_dichotomy (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof).

Proof route:

* Order: `8 = 2 ^ 3` in the unit group (`u8_eq`); the square of `2`
  modulo `3 ^ (m + 2)` is `1 + 3`, of order `3 ^ (m + 1)`
  (`ZMod.orderOf_one_add_prime`), and `2` reduces to `-1` modulo 3, so
  `2` has order `2 * 3 ^ (m + 1)` (`ord_u2`) and `8` has order
  `2 * 3 ^ m` (`ord_u8`). Counting against the totient shows `2`
  generates the whole unit group (`card_units`, `zpowers_u2`).
* Cube subgroup and index: `⟨8⟩` is the range of cubing because `2`
  generates (`powMonoidHom`); its cardinality is the order and its
  index follows from `Subgroup.card_mul_index` against `card_units`.
* Mod-9 localization: reduction modulo 9 (`ZMod.unitsMap`) sends `8`
  to `-1` and `2⁻¹` to `5` (`map9_u8`, `map9_u2inv`), so `⟨8⟩` lands
  in `{1, 8}` and `2⁻¹⟨8⟩` in `{4, 5}` (`mod9_w`, `mod9_u2w`), both
  residues being attained at `w = 1` and `w = 8`.
* Full-period minimum: `2⁻¹ 8` is `2 ^ 2`, whose representative is
  `4` (`rep_u2sq`, `M_neg_one`); injectivity of `zpow` modulo the
  order gives `M n k = 4 ↔ k ≡ -1 [ZMOD P_n]` (`M_eq_four`,
  `M_congr`), the mod-9 residues `4, 5` give the lower bound 4, and a
  size comparison on `P_n - 1` gives uniqueness in the window
  (`M_last`). The absence of a growing floor is the witness
  `k = P_n - 1` against a sequence `b` that eventually exceeds 4.
* Duality: `2 ^ (3k+1) M n k` is `1` modulo `3 ^ n` (group identity
  `u2 ^ (3k+1) * (u2⁻¹ * u8⁻¹ ^ k) = 1`) and `1 + 3 ^ n t` modulo
  `2 ^ (3k+1)` (definition of `t`); the Chinese remainder theorem
  (`Nat.modEq_and_modEq_iff_modEq_mul`) and the size bounds on both
  sides give equality in ℕ (`dual`).
-/
import Collatz.G2Divergence.L561_CosetSegmentDichotomy.Statement

namespace Collatz.L561


theorem u8_eq (n : ℕ) : u8 n = u2 n ^ 3 := by
  ext
  simp [u8, u2]
  norm_num

theorem card_units (m : ℕ) : Nat.card (ZMod (3 ^ (m + 2)))ˣ = 2 * 3 ^ (m + 1) := by
  rw [Nat.card_eq_fintype_card, ZMod.card_units_eq_totient,
    Nat.totient_prime_pow Nat.prime_three (by omega)]
  simp [mul_comm]

theorem dvd3 (m : ℕ) : 3 ∣ 3 ^ (m + 2) := dvd_pow_self 3 (by omega)

theorem dvd9 (m : ℕ) : 9 ∣ 3 ^ (m + 2) := ⟨3 ^ m, by ring⟩

theorem map3_u2 (m : ℕ) : ZMod.unitsMap (dvd3 m) (u2 (m + 2)) = -1 := by
  ext
  rw [ZMod.unitsMap_val]
  simp only [u2, ZMod.coe_unitOfCoprime]
  rw [ZMod.cast_natCast (dvd3 m)]
  decide

theorem ord_u2 (m : ℕ) : orderOf (u2 (m + 2)) = 2 * 3 ^ (m + 1) := by
  have h4 : orderOf (u2 (m + 2) ^ 2) = 3 ^ (m + 1) := by
    rw [← orderOf_units]
    have := ZMod.orderOf_one_add_prime Nat.prime_three (by norm_num) (m + 1)
    have e : ((u2 (m + 2) ^ 2 : (ZMod (3 ^ (m + 2)))ˣ) : ZMod (3 ^ (m + 2)))
        = (1 + ((3 : ℕ) : ZMod (3 ^ (m + 1 + 1)))) := by
      simp [u2]
      norm_num
    rw [e]
    exact this
  have h2 : 2 ∣ orderOf (u2 (m + 2)) := by
    have := orderOf_map_dvd (ZMod.unitsMap (dvd3 m)) (u2 (m + 2))
    rw [map3_u2] at this
    have h : orderOf (-1 : (ZMod 3)ˣ) = 2 := by
      have : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩
      exact orderOf_eq_prime (by decide) (by decide)
    rwa [h] at this
  rw [orderOf_pow_of_dvd two_ne_zero h2] at h4
  omega

theorem ord_u8 (m : ℕ) : orderOf (u8 (m + 2)) = 2 * 3 ^ m := by
  rw [u8_eq, orderOf_pow_of_dvd (by norm_num) (by rw [ord_u2]; exact ⟨2 * 3 ^ m, by ring⟩),
    ord_u2]
  rw [show 2 * 3 ^ (m + 1) = (2 * 3 ^ m) * 3 by ring]
  simp

theorem zpowers_u2 (m : ℕ) : Subgroup.zpowers (u2 (m + 2)) = ⊤ := by
  apply Subgroup.eq_top_of_card_eq
  rw [Nat.card_zpowers, ord_u2, card_units]

theorem rep_mod9 (m : ℕ) (g : (ZMod (3 ^ (m + 2)))ˣ) :
    rep (3 ^ (m + 2)) g % 9 = ((ZMod.unitsMap (dvd9 m) g : (ZMod 9)ˣ) : ZMod 9).val := by
  rw [ZMod.unitsMap_val, ZMod.cast_eq_val, ZMod.val_natCast]
  rfl

def v5 : (ZMod 9)ˣ := ⟨5, 2, by decide, by decide⟩

theorem map9_u2inv (m : ℕ) : ZMod.unitsMap (dvd9 m) (u2 (m + 2))⁻¹ = v5 := by
  rw [map_inv]
  apply inv_eq_of_mul_eq_one_right
  ext
  rw [Units.val_mul, ZMod.unitsMap_val]
  simp only [u2, ZMod.coe_unitOfCoprime]
  rw [ZMod.cast_natCast (dvd9 m)]
  decide

theorem map9_u8 (m : ℕ) : ZMod.unitsMap (dvd9 m) (u8 (m + 2)) = -1 := by
  ext
  rw [ZMod.unitsMap_val]
  simp only [u8, ZMod.coe_unitOfCoprime]
  rw [ZMod.cast_natCast (dvd9 m)]
  decide

theorem map9_zpowers (m : ℕ) (w : (ZMod (3 ^ (m + 2)))ˣ) (hw : w ∈ Subgroup.zpowers (u8 (m + 2))) :
    ZMod.unitsMap (dvd9 m) w = 1 ∨ ZMod.unitsMap (dvd9 m) w = -1 := by
  obtain ⟨k, rfl⟩ := Subgroup.mem_zpowers_iff.mp hw
  rw [map_zpow, map9_u8, neg_one_zpow_eq_ite]
  split_ifs <;> simp

theorem mod9_w (m : ℕ) (w : (ZMod (3 ^ (m + 2)))ˣ) (hw : w ∈ Subgroup.zpowers (u8 (m + 2))) :
    rep (3 ^ (m + 2)) w % 9 = 1 ∨ rep (3 ^ (m + 2)) w % 9 = 8 := by
  rw [rep_mod9]
  rcases map9_zpowers m w hw with h | h <;> rw [h] <;> decide

theorem mod9_u2w (m : ℕ) (w : (ZMod (3 ^ (m + 2)))ˣ) (hw : w ∈ Subgroup.zpowers (u8 (m + 2))) :
    rep (3 ^ (m + 2)) ((u2 (m + 2))⁻¹ * w) % 9 = 5 ∨
      rep (3 ^ (m + 2)) ((u2 (m + 2))⁻¹ * w) % 9 = 4 := by
  rw [rep_mod9, map_mul, map9_u2inv]
  rcases map9_zpowers m w hw with h | h <;> rw [h] <;> decide

theorem rep_u2sq (m : ℕ) : rep (3 ^ (m + 2)) (u2 (m + 2) ^ 2) = 4 := by
  have h : ((u2 (m + 2) ^ 2 : (ZMod (3 ^ (m + 2)))ˣ) : ZMod (3 ^ (m + 2))) = ((4 : ℕ) : ZMod _) := by
    simp [u2]
    norm_num
  unfold rep
  rw [h, ZMod.val_natCast, Nat.mod_eq_of_lt]
  calc 4 < 3 ^ 2 := by norm_num
    _ ≤ 3 ^ (m + 2) := Nat.pow_le_pow_right (by norm_num) (by omega)

theorem M_neg_one (m : ℕ) : M (m + 2) (-1) = 4 := by
  have h : (u2 (m + 2))⁻¹ * (u8 (m + 2))⁻¹ ^ (-1 : ℤ) = u2 (m + 2) ^ 2 := by
    rw [u8_eq]
    group
  unfold M
  rw [h, rep_u2sq]

theorem M_congr (m : ℕ) (k k' : ℤ) (h : k ≡ k' [ZMOD ((2 * 3 ^ m : ℕ) : ℤ)]) :
    M (m + 2) k = M (m + 2) k' := by
  have e : (u8 (m + 2))⁻¹ ^ k = (u8 (m + 2))⁻¹ ^ k' :=
    zpow_eq_zpow_iff_modEq.mpr (by rw [orderOf_inv, ord_u8]; exact h)
  unfold M
  rw [e]

theorem M_eq_four (m : ℕ) (k : ℤ) : M (m + 2) k = 4 ↔ k ≡ -1 [ZMOD ((2 * 3 ^ m : ℕ) : ℤ)] := by
  constructor
  · intro h
    have h' : (u2 (m + 2))⁻¹ * (u8 (m + 2))⁻¹ ^ k
        = (u2 (m + 2))⁻¹ * (u8 (m + 2))⁻¹ ^ (-1 : ℤ) := by
      apply Units.ext
      apply ZMod.val_injective
      have h1 := M_neg_one m
      unfold M rep at h h1
      rw [h, h1]
    have h2 := mul_left_cancel h'
    rwa [zpow_eq_zpow_iff_modEq, orderOf_inv, ord_u8] at h2
  · intro h
    rw [M_congr m k (-1) h, M_neg_one]

theorem M_last (m : ℕ) : M (m + 2) ((2 * 3 ^ m - 1 : ℕ) : ℤ) = 4 := by
  rw [M_eq_four, Int.modEq_iff_dvd]
  have hX : 1 ≤ 2 * 3 ^ m := by have := pow_pos (by norm_num : (0 : ℕ) < 3) m; omega
  rw [Nat.cast_sub hX]
  exact ⟨-1, by push_cast; ring⟩

theorem dual (m k : ℕ) :
    0 < t (m + 2) (3 * k + 1) ∧ t (m + 2) (3 * k + 1) < 2 ^ (3 * k + 1) ∧
      2 ^ (3 * k + 1) * M (m + 2) k = 1 + 3 ^ (m + 2) * t (m + 2) (3 * k + 1) := by
  have he : 1 < 2 ^ (3 * k + 1) := Nat.one_lt_two_pow (by omega)
  have : Fact (1 < 2 ^ (3 * k + 1)) := ⟨he⟩
  have ht0 : 0 < t (m + 2) (3 * k + 1) := by
    unfold t rep
    rw [ZMod.val_pos]
    exact Units.ne_zero _
  have hta : t (m + 2) (3 * k + 1) < 2 ^ (3 * k + 1) := ZMod.val_lt _
  have hMa : M (m + 2) k < 3 ^ (m + 2) := ZMod.val_lt _
  refine ⟨ht0, hta, ?_⟩
  have h1 : 2 ^ (3 * k + 1) * M (m + 2) k ≡ 1 + 3 ^ (m + 2) * t (m + 2) (3 * k + 1)
      [MOD 3 ^ (m + 2)] := by
    rw [← ZMod.natCast_eq_natCast_iff]
    have hu : u2 (m + 2) ^ (3 * k + 1) * ((u2 (m + 2))⁻¹ * (u8 (m + 2))⁻¹ ^ (k : ℤ)) = 1 := by
      rw [u8_eq]
      group
    have h := congrArg (fun x : (ZMod (3 ^ (m + 2)))ˣ => (x : ZMod (3 ^ (m + 2)))) hu
    simp only [Units.val_mul, Units.val_pow_eq_pow_val, Units.val_one] at h
    rw [Nat.cast_add, Nat.cast_mul (3 ^ (m + 2)), ZMod.natCast_self, zero_mul, add_zero,
      Nat.cast_one, Nat.cast_mul]
    unfold M rep
    rw [ZMod.natCast_zmod_val]
    simpa [u2] using h
  have h2 : 2 ^ (3 * k + 1) * M (m + 2) k ≡ 1 + 3 ^ (m + 2) * t (m + 2) (3 * k + 1)
      [MOD 2 ^ (3 * k + 1)] := by
    rw [← ZMod.natCast_eq_natCast_iff]
    rw [Nat.cast_mul (2 ^ (3 * k + 1)), ZMod.natCast_self, zero_mul, Nat.cast_add, Nat.cast_one,
      Nat.cast_mul]
    unfold t rep
    rw [ZMod.natCast_zmod_val, Units.val_neg,
      ← ZMod.coe_unitOfCoprime (3 ^ (m + 2)) (Nat.Coprime.pow (m + 2) (3 * k + 1) (by norm_num)),
      mul_neg]
    rw [show ((ZMod.unitOfCoprime (3 ^ (m + 2))
        (Nat.Coprime.pow (m + 2) (3 * k + 1) (by norm_num)) : (ZMod (2 ^ (3 * k + 1)))ˣ) :
          ZMod (2 ^ (3 * k + 1))) * ((u3 (m + 2) (3 * k + 1))⁻¹ : (ZMod (2 ^ (3 * k + 1)))ˣ) = 1
        from Units.mul_inv _]
    ring
  have hcop : Nat.Coprime (3 ^ (m + 2)) (2 ^ (3 * k + 1)) := Nat.Coprime.pow _ _ (by norm_num)
  have h := (Nat.modEq_and_modEq_iff_modEq_mul hcop).mp ⟨h1, h2⟩
  have h3 : 2 ≤ 3 ^ (m + 2) := by
    calc 2 ≤ 3 ^ 1 := by norm_num
      _ ≤ 3 ^ (m + 2) := Nat.pow_le_pow_right (by norm_num) (by omega)
  apply h.eq_of_lt_of_lt
  · rw [mul_comm (3 ^ (m + 2))]
    exact Nat.mul_lt_mul_of_pos_left hMa (by positivity)
  · nlinarith


theorem claim : statement := by
  refine ⟨fun n hn => ?_, ?_⟩
  · obtain ⟨m, rfl⟩ : ∃ m, n = m + 2 := ⟨n - 2, by omega⟩
    have hP : P (m + 2) = 2 * 3 ^ m := by simp [P]
    have h3pos : 0 < 3 ^ m := pow_pos (by norm_num) m
    rw [hP]
    refine ⟨⟨?_, ?_, ?_, ?_, ?_⟩, ⟨?_, ?_, ?_⟩, ⟨?_, ?_, ?_⟩, ?_⟩
    -- (a1)
    · exact ord_u8 m
    -- (a2)
    · intro k k' h
      exact M_congr m k k' h
    -- (a3)
    · ext g
      rw [Subgroup.mem_zpowers_iff, MonoidHom.mem_range]
      constructor
      · rintro ⟨k, rfl⟩
        refine ⟨u2 (m + 2) ^ k, ?_⟩
        rw [powMonoidHom_apply, u8_eq, ← zpow_natCast, ← zpow_natCast, ← zpow_mul,
          ← zpow_mul, mul_comm]
      · rintro ⟨x, rfl⟩
        have hx : x ∈ Subgroup.zpowers (u2 (m + 2)) := by
          rw [zpowers_u2]
          trivial
        obtain ⟨k, rfl⟩ := Subgroup.mem_zpowers_iff.mp hx
        refine ⟨k, ?_⟩
        rw [powMonoidHom_apply, u8_eq, ← zpow_natCast, ← zpow_natCast, ← zpow_mul,
          ← zpow_mul, mul_comm]
    -- (a4)
    · rw [Nat.card_zpowers, ord_u8]
    -- (a5)
    · have h := Subgroup.card_mul_index (Subgroup.zpowers (u8 (m + 2)))
      rw [Nat.card_zpowers, ord_u8, card_units,
        show 2 * 3 ^ (m + 1) = 2 * 3 ^ m * 3 by ring] at h
      exact Nat.eq_of_mul_eq_mul_left (by omega) h
    -- (b1)
    · ext x
      simp only [Set.mem_setOf_eq, Set.mem_insert_iff, Set.mem_singleton_iff]
      constructor
      · rintro ⟨w, hw, rfl⟩
        exact mod9_w m w hw
      · rintro (rfl | rfl)
        · refine ⟨1, Subgroup.one_mem _, ?_⟩
          show rep _ 1 % 9 = 1
          rw [rep_mod9, map_one]
          decide
        · refine ⟨u8 (m + 2), Subgroup.mem_zpowers _, ?_⟩
          show rep _ (u8 (m + 2)) % 9 = 8
          rw [rep_mod9, map9_u8]
          decide
    -- (b2)
    · ext x
      simp only [Set.mem_setOf_eq, Set.mem_insert_iff, Set.mem_singleton_iff]
      constructor
      · rintro ⟨w, hw, rfl⟩
        exact (mod9_u2w m w hw).symm
      · rintro (rfl | rfl)
        · refine ⟨u8 (m + 2), Subgroup.mem_zpowers _, ?_⟩
          rw [rep_mod9, map_mul, map9_u2inv, map9_u8]
          decide
        · refine ⟨1, Subgroup.one_mem _, ?_⟩
          rw [rep_mod9, map_mul, map9_u2inv, map_one]
          decide
    -- (b3)
    · intro k
      exact (mod9_u2w m _
        (Subgroup.zpow_mem _ (Subgroup.inv_mem _ (Subgroup.mem_zpowers _)) k)).symm
    -- (c1)
    · refine ⟨⟨2 * 3 ^ m - 1, by omega, M_last m⟩, ?_⟩
      rintro x ⟨k, -, rfl⟩
      rcases mod9_u2w m _
        (Subgroup.zpow_mem _ (Subgroup.inv_mem _ (Subgroup.mem_zpowers _)) (k : ℤ)) with h | h
      · change M (m + 2) k % 9 = 5 at h
        omega
      · change M (m + 2) k % 9 = 4 at h
        omega
    -- (c2)
    · intro k
      exact M_eq_four m k
    -- (c3)
    · intro k hk
      constructor
      · intro h4
        rw [M_eq_four, Int.modEq_iff_dvd] at h4
        obtain ⟨c, hc⟩ := h4
        generalize hX : 3 ^ m = X at *
        push_cast at hc
        have hc1 : c ≤ -1 := by
          by_contra hcon
          have : 0 ≤ c := by omega
          nlinarith
        have hc2 : -1 ≤ c := by
          by_contra hcon
          have : c ≤ -2 := by omega
          nlinarith
        have hc3 : c = -1 := by omega
        subst hc3
        omega
      · intro hk'
        rw [hk']
        exact M_last m
    -- (e)
    · intro k _
      exact dual m k
  -- (d)
  · rintro ⟨b, hb, N, hN⟩
    obtain ⟨n, hn1, hn2⟩ :=
      ((hb.eventually_gt_atTop 4).and (Filter.eventually_ge_atTop (N + 2))).exists
    obtain ⟨m, rfl⟩ : ∃ m, n = m + 2 := ⟨n - 2, by omega⟩
    have hP : P (m + 2) = 2 * 3 ^ m := by simp [P]
    have h3pos : 0 < 3 ^ m := pow_pos (by norm_num) m
    have h := hN (m + 2) (by omega) (by omega) (2 * 3 ^ m - 1) (by rw [hP]; omega)
    rw [M_last] at h
    norm_num at h
    linarith

end Collatz.L561
