/-
Collatz/G2Divergence/L8774_LosslessOddSpineGraph/Proof.lean -- proof of
claim L8774.

Wiki claim: wiki/theory/g2_divergence/L8774_lossless_odd_spine_graph (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Spine factorization: `psi_mk` computes `psi` on `2^a 3^b U - 1`, and
  `psi_decomp` factors every positive `x + 1` this way, so the fibers
  of `psi` are the spines (`spine_pos`, `psi_spine`, `exists_spine`).
* Spine dynamics: `p_h` odd with `T p_h = p_{h+1}`, `p_D` even, odd
  edges stay in a spine, and the forward edge is the quotient of
  `x -> x/2` (`spine_step`, `psi_collatzT_odd`, `fwd_psi_even`).
* Ports: `E_h` is a vertex with `fwd E_h = v` (`isVertex_port`,
  `fwd_port`), and every vertex with forward edge `v` is some `E_h`
  (`exists_port_of_fwd`), giving the port characterization and the
  representation of positive even edges.
* Depth bound: `R_h` is `-1` mod 3 for `h >= 1`, so those ports have depth
  zero; the top port has `3^b_0 <= R_0 < 2^(D+1) U`, and induction along
  the path gives `depth <= H` (`port_depth_le`, `reach_bound`).
* Finiteness: some `H >= D0` has `K 2^(H+1) <= 3^(H+1)` (`exists_H`),
  confining the reachable set to the finite box `[0, K] x [0, H]`.
-/
import Collatz.G2Divergence.L8774_LosslessOddSpineGraph.Statement
import Mathlib.Algebra.Order.Archimedean.Real.Basic

namespace Collatz.L8774

theorem not_two_dvd_of_coprime {U : ℕ} (hc : Nat.Coprime U 6) : ¬ 2 ∣ U := by
  intro h
  have := Nat.dvd_gcd h (by norm_num : 2 ∣ 6)
  rw [hc] at this
  omega

theorem not_three_dvd_of_coprime {U : ℕ} (hc : Nat.Coprime U 6) : ¬ 3 ∣ U := by
  intro h
  have := Nat.dvd_gcd h (by norm_num : 3 ∣ 6)
  rw [hc] at this
  omega

theorem coprime_six_of {U : ℕ} (h2 : ¬ 2 ∣ U) (h3 : ¬ 3 ∣ U) : Nat.Coprime U 6 := by
  have a : Nat.Coprime U 2 := (Nat.Prime.coprime_iff_not_dvd Nat.prime_two).mpr h2 |>.symm
  have b : Nat.Coprime U 3 := (Nat.Prime.coprime_iff_not_dvd Nat.prime_three).mpr h3 |>.symm
  exact Nat.Coprime.mul_right a b

theorem pv2_mk (a b U : ℕ) (hU : 0 < U) (hc : Nat.Coprime U 6) :
    padicValNat 2 (2 ^ a * 3 ^ b * U) = a := by
  have h3 : ¬ 2 ∣ 3 ^ b := fun h => by
    have := Nat.Prime.dvd_of_dvd_pow Nat.prime_two h
    omega
  have : padicValNat 2 (3 ^ b * U) = 0 := by
    apply padicValNat.eq_zero_of_not_dvd
    intro h
    rcases (Nat.Prime.dvd_mul Nat.prime_two).mp h with h | h
    · exact h3 h
    · exact not_two_dvd_of_coprime hc h
  rw [mul_assoc, padicValNat.mul (by positivity) (by positivity), this]
  simp

theorem pv3_mk (a b U : ℕ) (hU : 0 < U) (hc : Nat.Coprime U 6) :
    padicValNat 3 (2 ^ a * 3 ^ b * U) = b := by
  have h3 : ¬ 3 ∣ 2 ^ a := fun h => by
    have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three h
    omega
  have : padicValNat 3 (2 ^ a) = 0 := padicValNat.eq_zero_of_not_dvd h3
  rw [padicValNat.mul (by positivity) (by positivity),
    padicValNat.mul (by positivity) (by positivity), this]
  simp [padicValNat.eq_zero_of_not_dvd (not_three_dvd_of_coprime hc)]

theorem psi_mk (a b U : ℕ) (hU : 0 < U) (hc : Nat.Coprime U 6) :
    psi (2 ^ a * 3 ^ b * U - 1) = (U, a + b) := by
  have hpos : 0 < 2 ^ a * 3 ^ b * U := by positivity
  have h : 2 ^ a * 3 ^ b * U - 1 + 1 = 2 ^ a * 3 ^ b * U := Nat.sub_add_cancel hpos
  unfold psi
  rw [h, pv2_mk a b U hU hc, pv3_mk a b U hU hc]
  simp [Nat.mul_div_cancel_left U (by positivity : 0 < 2 ^ a * 3 ^ b)]

theorem psi_decomp (x : ℕ) :
    x + 1 = 2 ^ padicValNat 2 (x + 1) * 3 ^ padicValNat 3 (x + 1) * (psi x).1 ∧
      IsVertex (psi x) ∧ (psi x).2 = padicValNat 2 (x + 1) + padicValNat 3 (x + 1) := by
  have hn : x + 1 ≠ 0 := by omega
  have h2 : 2 ^ padicValNat 2 (x + 1) ∣ x + 1 := pow_padicValNat_dvd
  have h3 : 3 ^ padicValNat 3 (x + 1) ∣ x + 1 := pow_padicValNat_dvd
  have hcop : Nat.Coprime (2 ^ padicValNat 2 (x + 1)) (3 ^ padicValNat 3 (x + 1)) :=
    Nat.Coprime.pow _ _ (by decide : Nat.Coprime 2 3)
  obtain ⟨m, hm⟩ := hcop.mul_dvd_of_dvd_of_dvd h2 h3
  have hpsi : (psi x).1 = m := by
    show (x + 1) / (2 ^ padicValNat 2 (x + 1) * 3 ^ padicValNat 3 (x + 1)) = m
    exact Nat.div_eq_of_eq_mul_right (by positivity) hm
  refine ⟨by rw [hpsi]; exact hm, ?_, rfl⟩
  rw [IsVertex, hpsi]
  have hm0 : 0 < m := by
    rcases Nat.eq_zero_or_pos m with h | h
    · rw [h] at hm; omega
    · exact h
  refine ⟨hm0, coprime_six_of ?_ ?_⟩
  · rintro ⟨m', rfl⟩
    apply pow_succ_padicValNat_not_dvd (p := 2) hn
    exact ⟨3 ^ padicValNat 3 (x + 1) * m', (hm.trans (by ring))⟩
  · rintro ⟨m', rfl⟩
    apply pow_succ_padicValNat_not_dvd (p := 3) hn
    exact ⟨2 ^ padicValNat 2 (x + 1) * m', (hm.trans (by ring))⟩

theorem spine_pos {v : ℕ × ℕ} (hv : IsVertex v) (hne : v ≠ (1, 0)) {h : ℕ} (hh : h ≤ v.2) :
    0 < spine v h := by
  obtain ⟨U, D⟩ := v
  obtain ⟨hU, hc⟩ := hv
  simp only [spine] at *
  have hp : 0 < 2 ^ (D - h) * 3 ^ h * U := by positivity
  by_contra hcon
  have h1 : 2 ^ (D - h) * 3 ^ h * U = 1 := by omega
  simp [mul_eq_one] at h1
  apply hne
  simp only [Prod.mk.injEq]
  omega

theorem psi_spine {v : ℕ × ℕ} (hv : IsVertex v) {h : ℕ} (hh : h ≤ v.2) :
    psi (spine v h) = v := by
  obtain ⟨U, D⟩ := v
  obtain ⟨hU, hc⟩ := hv
  simp only [spine] at *
  rw [psi_mk _ _ _ hU hc]
  have : D - h + h = D := by omega
  rw [this]

theorem exists_spine {v : ℕ × ℕ} {x : ℕ} (hx : psi x = v) : ∃ h ≤ v.2, x = spine v h := by
  obtain ⟨hd, -, hd2⟩ := psi_decomp x
  rw [hx] at hd hd2
  refine ⟨padicValNat 3 (x + 1), by omega, ?_⟩
  simp only [spine]
  have : v.2 - padicValNat 3 (x + 1) = padicValNat 2 (x + 1) := by omega
  rw [this, ← hd]
  omega

theorem spine_step {v : ℕ × ℕ} (hv : IsVertex v) (hne : v ≠ (1, 0)) :
    (∀ h < v.2, spine v h % 2 = 1 ∧ collatzT (spine v h) = spine v (h + 1)) ∧
      spine v v.2 % 2 = 0 := by
  obtain ⟨U, D⟩ := v
  obtain ⟨hU, hc⟩ := hv
  constructor
  · intro h hh
    simp only [spine] at *
    have hQ : 0 < 2 ^ (D - h - 1) * 3 ^ h * U := by positivity
    have e1 : 2 ^ (D - h) * 3 ^ h * U = 2 * (2 ^ (D - h - 1) * 3 ^ h * U) := by
      have : D - h = (D - h - 1) + 1 := by omega
      rw [this, pow_succ]
      simp only [Nat.add_sub_cancel]
      ring
    have e2 : 2 ^ (D - (h + 1)) * 3 ^ (h + 1) * U = 3 * (2 ^ (D - h - 1) * 3 ^ h * U) := by
      have : D - (h + 1) = D - h - 1 := by omega
      rw [this, pow_succ]
      ring
    rw [e1, e2]
    refine ⟨by omega, ?_⟩
    rw [collatzT_of_odd (by omega)]
    omega
  · simp only [spine, Nat.sub_self, pow_zero, one_mul]
    have h1 : 3 ^ D * U % 2 = 1 := by
      rw [← Nat.odd_iff]
      refine Nat.odd_mul.mpr ⟨Odd.pow (by decide), ?_⟩
      exact Nat.odd_iff.mpr (by have := not_two_dvd_of_coprime hc; omega)
    omega

theorem odd_pow_three_mul {b m : ℕ} (hc : Nat.Coprime m 6) : 3 ^ b * m % 2 = 1 := by
  rw [← Nat.odd_iff]
  refine Nat.odd_mul.mpr ⟨Odd.pow (by decide), ?_⟩
  exact Nat.odd_iff.mpr (by have := not_two_dvd_of_coprime hc; omega)

theorem psi_collatzT_odd {x : ℕ} (hx : x % 2 = 1) : psi (collatzT x) = psi x := by
  obtain ⟨hd, hv, hd2⟩ := psi_decomp x
  generalize padicValNat 2 (x + 1) = a at hd hd2
  generalize padicValNat 3 (x + 1) = b at hd hd2
  obtain ⟨hU, hc⟩ := hv
  generalize hm : (psi x).1 = m at hd hU hc
  have hpx : psi x = (m, a + b) := by rw [Prod.ext_iff]; exact ⟨hm, hd2⟩
  rcases a with _ | a
  · have := odd_pow_three_mul (b := b) hc
    simp only [pow_zero, one_mul] at hd
    omega
  · have e : collatzT x = 2 ^ a * 3 ^ (b + 1) * m - 1 := by
      rw [collatzT_of_odd hx]
      have e1 : 2 ^ (a + 1) * 3 ^ b * m = 2 * (2 ^ a * 3 ^ b * m) := by ring
      have e2 : 2 ^ a * 3 ^ (b + 1) * m = 3 * (2 ^ a * 3 ^ b * m) := by ring
      have hpos : 0 < 2 ^ a * 3 ^ b * m := by positivity
      rw [e1] at hd
      rw [e2]
      omega
    rw [e, psi_mk _ _ _ hU hc, hpx]
    congr 1
    omega

theorem fwd_psi_even {x : ℕ} (hx : x % 2 = 0) : fwd (psi x) = psi (collatzT x) := by
  obtain ⟨hd, hv, hd2⟩ := psi_decomp x
  have ha : padicValNat 2 (x + 1) = 0 := by
    apply padicValNat.eq_zero_of_not_dvd
    omega
  rw [ha] at hd hd2
  simp only [pow_zero, one_mul, zero_add] at hd hd2
  unfold fwd
  rw [hd2, collatzT_of_even hx]
  congr 1
  omega

/-- An odd `R` splits as `3^b U'` with `(U', b)` a vertex, `b = v3 R`. -/
theorem split_three {R : ℕ} (hR : R % 2 = 1) :
    R = 3 ^ padicValNat 3 R * (R / 3 ^ padicValNat 3 R) ∧
      IsVertex (R / 3 ^ padicValNat 3 R, padicValNat 3 R) := by
  have hR0 : R ≠ 0 := by omega
  have hd : 3 ^ padicValNat 3 R ∣ R := pow_padicValNat_dvd
  have hm : R = 3 ^ padicValNat 3 R * (R / 3 ^ padicValNat 3 R) := (Nat.mul_div_cancel' hd).symm
  refine ⟨hm, ?_, coprime_six_of ?_ ?_⟩
  · apply Nat.div_pos (Nat.le_of_dvd (by omega) hd) (by positivity)
  · rintro ⟨m', hm'⟩
    have e := hm
    simp only at hm'
    rw [hm'] at e
    have : 2 ∣ R := ⟨3 ^ padicValNat 3 R * m', e.trans (by ring)⟩
    omega
  · rintro ⟨m', hm'⟩
    apply pow_succ_padicValNat_not_dvd (p := 3) hR0
    exact ⟨m', by rw [pow_succ, mul_assoc, ← hm']; exact (Nat.mul_div_cancel' hd).symm⟩

theorem center_odd (v : ℕ × ℕ) (h : ℕ) : center v h % 2 = 1 := by
  simp only [center]
  omega

theorem isVertex_port (v : ℕ × ℕ) (h : ℕ) : IsVertex (port v h) :=
  (split_three (center_odd v h)).2

theorem port_ne {v : ℕ × ℕ} (hv : IsVertex v) (hne : v ≠ (1, 0)) {h : ℕ} (hh : h ≤ v.2) :
    port v h ≠ (1, 0) := by
  intro hp
  have hs := spine_pos hv hne hh
  have hsplit := (split_three (center_odd v h)).1
  have h1 : padicValNat 3 (center v h) = 0 := by
    have := congrArg Prod.snd hp
    simpa [port] using this
  have h2 : center v h / 3 ^ padicValNat 3 (center v h) = 1 := by
    have := congrArg Prod.fst hp
    simpa [port] using this
  rw [h1] at h2
  simp only [pow_zero, Nat.div_one] at h2
  simp only [center] at h2
  omega

theorem fwd_port {v : ℕ × ℕ} (hv : IsVertex v) {h : ℕ} (hh : h ≤ v.2) :
    fwd (port v h) = v := by
  have hsplit := (split_three (center_odd v h)).1
  unfold fwd
  have : (3 ^ (port v h).2 * (port v h).1 - 1) / 2 = spine v h := by
    simp only [port]
    rw [← hsplit]
    simp only [center]
    omega
  rw [this]
  exact psi_spine hv hh

theorem exists_port_of_fwd {v w : ℕ × ℕ} (hw : IsVertex w) (hf : fwd w = v) :
    ∃ h ≤ v.2, w = port v h := by
  obtain ⟨U', b⟩ := w
  obtain ⟨hU, hc⟩ := hw
  obtain ⟨h, hh, hy⟩ := exists_spine (x := (3 ^ b * U' - 1) / 2) hf
  have hodd : 3 ^ b * U' % 2 = 1 := odd_pow_three_mul hc
  have hpos : 0 < 3 ^ b * U' := by positivity
  have hcen : center v h = 3 ^ b * U' := by
    simp only [center]
    rw [← hy]
    omega
  refine ⟨h, hh, ?_⟩
  simp only [port]
  rw [hcen]
  have hv3 : padicValNat 3 (3 ^ b * U') = b := by
    have := pv3_mk 0 b U' hU hc
    simpa using this
  rw [hv3]
  simp [Nat.mul_div_cancel_left U' (by positivity : 0 < 3 ^ b)]

theorem port_depth_le {v : ℕ × ℕ} (hv : IsVertex v) (hne : v ≠ (1, 0)) {h K H : ℕ}
    (hh : h ≤ v.2) (hK : v.1 ≤ K) (hH : v.2 ≤ H) (hKH : K * 2 ^ (H + 1) ≤ 3 ^ (H + 1)) :
    (port v h).2 ≤ H := by
  obtain ⟨U, D⟩ := v
  obtain ⟨hU, hc⟩ := hv
  simp only at hh hK hH
  have hR0 : 0 < center (U, D) h := by simp only [center]; omega
  have hd : 3 ^ padicValNat 3 (center (U, D) h) ∣ center (U, D) h := pow_padicValNat_dvd
  show padicValNat 3 (center (U, D) h) ≤ H
  rcases Nat.eq_zero_or_pos h with rfl | hpos
  · have hs := spine_pos ⟨hU, hc⟩ hne hh
    have hle := Nat.le_of_dvd hR0 hd
    clear hd hR0
    simp only [center, spine, Nat.sub_zero, pow_zero, mul_one] at hle hs ⊢
    have h1 : 2 * (2 ^ D * U) ≤ 3 ^ (H + 1) := by
      have e : 2 ^ (D + 1) * U = 2 * (2 ^ D * U) := by ring
      have := Nat.mul_le_mul (Nat.pow_le_pow_right (by norm_num : 0 < 2) (by omega : D + 1 ≤ H + 1)) hK
      rw [e] at this
      exact this.trans (by rw [mul_comm]; exact hKH)
    generalize padicValNat 3 (2 * (2 ^ D * U - 1) + 1) = b at hle ⊢
    generalize 2 ^ D * U = P at hs hle h1
    have h2 : 3 ^ b < 3 ^ (H + 1) := by omega
    by_contra hcon
    have := Nat.pow_le_pow_right (by norm_num : 0 < 3) (by omega : H + 1 ≤ b)
    omega
  · have h3 : padicValNat 3 (center (U, D) h) = 0 := by
      apply padicValNat.eq_zero_of_not_dvd
      have hs := spine_pos ⟨hU, hc⟩ hne hh
      simp only [center, spine] at hs ⊢
      have h3 : 3 ∣ 2 ^ (D - h) * 3 ^ h * U := by
        apply Dvd.dvd.mul_right
        apply Dvd.dvd.mul_left
        exact dvd_pow_self 3 (by omega)
      omega
    rw [h3]
    exact Nat.zero_le _

theorem reach_bound {U0 D0 K H : ℕ} (hv : IsVertex (U0, D0)) (hK : U0 ≤ K) (hH : D0 ≤ H)
    (hKH : K * 2 ^ (H + 1) ≤ 3 ^ (H + 1)) {w : ℕ × ℕ}
    (hr : Relation.ReflTransGen (invEdge K) (U0, D0) w) :
    IsVertex w ∧ w.1 ≤ K ∧ w.2 ≤ H := by
  induction hr with
  | refl => exact ⟨hv, hK, hH⟩
  | tail _ hbc ih =>
    obtain ⟨hvb, hKb, hHb⟩ := ih
    obtain ⟨hne, ⟨h, hh, rfl⟩, hKc⟩ := hbc
    exact ⟨isVertex_port _ _, hKc, port_depth_le hvb hne hh hKb hHb hKH⟩

theorem exists_H (K D0 : ℕ) : ∃ H, D0 ≤ H ∧ K * 2 ^ (H + 1) ≤ 3 ^ (H + 1) := by
  obtain ⟨n, hn⟩ := pow_unbounded_of_one_lt (K : ℝ) (by norm_num : (1 : ℝ) < 3 / 2)
  refine ⟨n + D0, by omega, ?_⟩
  have h1 : (3 / 2 : ℝ) ^ n ≤ (3 / 2) ^ (n + D0 + 1) :=
    pow_le_pow_right₀ (by norm_num) (by omega)
  have h2 : (K : ℝ) < (3 / 2) ^ (n + D0 + 1) := lt_of_lt_of_le hn h1
  rw [div_pow, lt_div_iff₀ (by positivity)] at h2
  exact_mod_cast h2.le

theorem claim : statement := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro v hv hne
    exact ⟨fun h hh => ⟨spine_pos hv hne hh, psi_spine hv hh⟩, fun x _ hx => exists_spine hx⟩
  · intro x hx
    refine ⟨(psi_decomp x).2.1, fun hpsi => ?_⟩
    obtain ⟨h, hh, hx'⟩ := exists_spine hpsi
    obtain rfl : h = 0 := by simpa using hh
    simp [spine] at hx'
    omega
  · intro v hv hne
    exact spine_step hv hne
  · intro x _ hx
    exact psi_collatzT_odd hx
  · intro x _ hx
    exact fwd_psi_even hx
  · intro v hv hne w
    constructor
    · rintro ⟨h, hh, rfl⟩
      exact ⟨isVertex_port _ _, port_ne hv hne hh, fwd_port hv hh⟩
    · rintro ⟨hw, -, hf⟩
      exact exists_port_of_fwd hw hf
  · intro x _ hx
    exact exists_port_of_fwd (psi_decomp x).2.1 (fwd_psi_even hx)
  · intro U0 D0 K H hv hK hH hKH w hr
    exact (reach_bound hv hK hH hKH hr).2.2
  · intro U0 D0 K hv hK
    obtain ⟨H, hH, hKH⟩ := exists_H K D0
    refine (Set.Finite.prod (Set.finite_Iic K) (Set.finite_Iic H)).subset ?_
    intro w hw
    have := reach_bound hv hK hH hKH hw
    exact ⟨this.2.1, this.2.2⟩

end Collatz.L8774
