/-
Collatz/G0Cycles/L2542_JointSourceProjectionTransport/Proof.lean -- proof of
claim L2542.

Wiki claim: wiki/theory/g0_cycles/L2542_joint_source_projection_transport (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Intertwining: the affine recursion intertwines each pair of steps and
  carries `x_i` to `y_(k+i)`; equal exponent sums make the slope periodic,
  and the periodic phases make the intercept periodic (`prefix_period`,
  `prefix_step`, `block_sum`, `intertwine`, `tracks`, `slope_formula`).
* Phase correction: with `U(j) = m^(-j) 2^(H(j))` and `r = 2^A / m^K`,
  `U(j+K) = r U(j)`, so the class of `U(j)/(r - 1)` modulo `Z[1/(2m)]` is
  periodic; the carry map permutes these classes, and telescoping the
  normalized phase recurrences gives the correction `E_j` (`density`,
  `periodRatio`, `density_period`, `density_step`, `primitive`,
  `convolve`, `density_translate`, `projection`).
* Conductor: the closed-cycle equation makes every target denominator
  divide `|D|`, coprimality of the initial slope and intercept
  denominators gives `den(y_k) | den(x_0)`, and since `D` is odd this
  propagates around the target cycle (`state_closed`, `int_multiple_den`,
  `phase_den_bound`, `phase_den_step`, `conductor_transport`).
-/
import Collatz.G0Cycles.L2542_JointSourceProjectionTransport.Statement

open Collatz.L2542

namespace Collatz.L2542

namespace JointTransport

private theorem periodic_mod {B : Type*} {f : ℤ → B} {p : ℤ}
    (hf : Function.Periodic f p) (j : ℤ) : f (j % p) = f j := by
  rw [Int.emod_def, mul_comm p]
  exact hf.sub_int_mul_eq _

private theorem prefix_period {K A : ℕ} (hK : 0 < K) {w : ℤ → ℕ}
    (hA : ∑ i ∈ Finset.range K, w (i : ℤ) = A) (j : ℤ) :
    prefixSum K w (j + K) = prefixSum K w j + A := by
  have h : (∑ i ∈ Finset.range K, (w (i : ℤ) : ℤ)) = (A : ℤ) := by
    exact_mod_cast hA
  simp only [prefixSum, Int.add_emod_right, Int.add_ediv_of_dvd_right,
    dvd_refl, Int.ediv_self (show (K : ℤ) ≠ 0 by omega), h]
  ring

private theorem prefix_nat {K i : ℕ} {w : ℤ → ℕ} (hi : i ≤ K) :
    prefixSum K w (i : ℤ) = ∑ t ∈ Finset.range i, (w (t : ℤ) : ℤ) := by
  obtain h | rfl := lt_or_eq_of_le hi
  · have h' : (i : ℤ) < (K : ℤ) := by omega
    simp [prefixSum, Int.emod_eq_of_lt (Int.natCast_nonneg _) h',
      Int.ediv_eq_zero_of_lt (Int.natCast_nonneg _) h']
  · by_cases hi0 : i = 0
    · simp [hi0, prefixSum]
    · simp [prefixSum, Int.ediv_self (show (i : ℤ) ≠ 0 by omega)]

private theorem prefix_step {K A : ℕ} (hK : 0 < K) {w : ℤ → ℕ}
    (hw : Function.Periodic w (K : ℤ))
    (hA : ∑ i ∈ Finset.range K, w (i : ℤ) = A) (j : ℤ) :
    prefixSum K w (j + 1) = prefixSum K w j + w j := by
  let d (j : ℤ) := prefixSum K w (j + 1) - prefixSum K w j
  have hd : Function.Periodic d (K : ℤ) := by
    intro n
    dsimp [d]
    rw [show n + ↑K + 1 = n + 1 + ↑K by omega, prefix_period hK hA, prefix_period hK hA]
    ring
  let i := (j % (K : ℤ)).toNat
  have h0 := Int.emod_nonneg j (show (K : ℤ) ≠ 0 by omega)
  have hlt := Int.emod_lt_of_pos j (show (0 : ℤ) < K by omega)
  have hi : i < K := by dsimp [i]; omega
  have hi' : (i : ℤ) = j % (K : ℤ) := Int.toNat_of_nonneg h0
  have hl : d (i : ℤ) = w (i : ℤ) := by
    dsimp [d]
    rw [← Nat.cast_succ, prefix_nat (Nat.succ_le_of_lt hi), prefix_nat hi.le,
      Finset.sum_range_succ]
    abel
  rw [hi', periodic_mod hd, periodic_mod hw] at hl
  exact sub_eq_iff_eq_add'.mp hl

private theorem prefix_block {K A : ℕ} (hK : 0 < K) {w : ℤ → ℕ}
    (hw : Function.Periodic w (K : ℤ))
    (hA : ∑ i ∈ Finset.range K, w (i : ℤ) = A) (j : ℤ) (n : ℕ) :
    prefixSum K w (j + n) = prefixSum K w j + ↑(∑ i ∈ Finset.range n, w (j + i)) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Nat.cast_succ, ← add_assoc, prefix_step hK hw hA, ih, Finset.sum_range_succ,
      Nat.cast_add, add_assoc]

private theorem block_sum {K A : ℕ} (hK : 0 < K) {w : ℤ → ℕ}
    (hw : Function.Periodic w (K : ℤ))
    (hA : ∑ i ∈ Finset.range K, w (i : ℤ) = A) (j : ℤ) :
    ∑ i ∈ Finset.range K, w (j + i) = A := by
  have h := prefix_block hK hw hA j K
  rw [prefix_period hK hA] at h
  exact_mod_cast (add_left_cancel h).symm

private theorem intertwine (m b : ℤ) (w v : ℤ → ℕ) (k : ℤ) (α γ : ℚ) (i : ℕ)
    (z : ℚ) :
    affineMap m b (v (k + i)) (stateMap m b w v k α γ i z) =
      stateMap m b w v k α γ (i+1) (affineMap m b (w i) z) := by
  simp only [stateMap, stateSeq, affineMap, zpow_sub₀ (by norm_num : (2 : ℚ) ≠ 0),
    zpow_natCast]
  field_simp
  ring

private theorem tracks (m b : ℤ) (w v : ℤ → ℕ) (x y : ℤ → ℚ) (k : ℤ) (α γ : ℚ)
    (hinit : α * x 0 + γ = y k)
    (hx : ∀ j, (m : ℚ) * x j + b = 2 ^ (w j) * x (j + 1))
    (hy : ∀ j, (m : ℚ) * y j + b = 2 ^ (v j) * y (j + 1)) (i : ℕ) :
    stateMap m b w v k α γ i (x (i : ℤ)) = y (k + i) := by
  have step {u : ℤ → ℚ} {a : ℤ → ℕ} (h : ∀ j, (m : ℚ) * u j + b = 2 ^ (a j) * u (j+1))
      (j : ℤ) : affineMap m b (a j) (u j) = u (j+1) := by
    dsimp [affineMap]
    rw [h]
    field_simp
  induction i with
  | zero => simpa [stateMap, stateSeq] using hinit
  | succ i ih =>
    rw [Nat.cast_succ, ← step hx, ← intertwine, ih, step hy, add_assoc]

private theorem slope_formula (m b : ℤ) {K A : ℕ} (hK : 0 < K) {w v : ℤ → ℕ}
    (hw : Function.Periodic w (K : ℤ)) (hv : Function.Periodic v (K : ℤ))
    (hAw : ∑ i ∈ Finset.range K, w (i : ℤ) = A)
    (hAv : ∑ i ∈ Finset.range K, v (i : ℤ) = A) (k : ℤ) (α γ : ℚ) (i : ℕ) :
    (stateSeq m b w v k α γ i).1 = α * (2 : ℚ) ^
      (prefixSum K w i - prefixSum K w 0 - (prefixSum K v (k+i) - prefixSum K v k)) := by
  induction i with
  | zero => simp [stateSeq]
  | succ i ih =>
    simp only [stateSeq, ih, mul_assoc, ← zpow_add₀ (by norm_num : (2 : ℚ) ≠ 0),
      Nat.cast_succ, ← add_assoc k, prefix_step hK hw hAw, prefix_step hK hv hAv]
    congr 2
    ring

private theorem state_closed (m b : ℤ) {K A : ℕ} (hK : 0 < K) {w v : ℤ → ℕ}
    (hw : Function.Periodic w (K : ℤ)) (hv : Function.Periodic v (K : ℤ))
    (hAw : ∑ i ∈ Finset.range K, w (i : ℤ) = A)
    (hAv : ∑ i ∈ Finset.range K, v (i : ℤ) = A) {x y : ℤ → ℚ}
    (hxp : Function.Periodic x (K : ℤ)) (hyp : Function.Periodic y (K : ℤ))
    (k : ℤ) (α γ : ℚ)
    (ht : ∀ i : ℕ, stateMap m b w v k α γ i (x i) = y (k+i)) (i : ℕ) :
    stateSeq m b w v k α γ (i+K) = stateSeq m b w v k α γ i := by
  have h₁ : (stateSeq m b w v k α γ (i+K)).1 = (stateSeq m b w v k α γ i).1 := by
    rw [slope_formula m b hK hw hv hAw hAv, slope_formula m b hK hw hv hAw hAv,
      Nat.cast_add, ← add_assoc, prefix_period hK hAw, prefix_period hK hAv]
    congr 2
    ring
  apply Prod.ext h₁
  have h := ht (i+K)
  simp only [stateMap, Nat.cast_add, ← add_assoc k, hxp _, hyp _, h₁] at h
  exact add_left_cancel (h.trans (ht i).symm)

private theorem int_multiple_den {q : ℚ} {d z : ℤ} (he : (d : ℚ) * q = z) :
    q.den ∣ d.natAbs := by
  by_cases hd : d = 0
  · simp [hd]
  have hq : q = Rat.divInt z d := by
    rw [Rat.divInt_eq_div, eq_div_iff (by exact_mod_cast hd), mul_comm]
    exact he
  rw [hq]
  simpa only [Int.natAbs_natCast] using Int.natAbs_dvd_natAbs.mpr (Rat.den_dvd z d)

private theorem phase_iterate {m b : ℤ} {v : ℤ → ℕ} {y : ℤ → ℚ}
    (hy : ∀ j, (m : ℚ) * y j + b = 2 ^ (v j) * y (j+1)) (j : ℤ) (n : ℕ) :
    ∃ z : ℤ, (2 : ℚ) ^ (∑ i ∈ Finset.range n, v (j+i)) * y (j+n) =
      (m : ℚ) ^ n * y j + z := by
  induction n with
  | zero => exact ⟨0, by simp⟩
  | succ n ih =>
    obtain ⟨z, hz⟩ := ih
    refine ⟨m*z + b*(2 : ℤ)^(∑ i ∈ Finset.range n, v (j+i)), ?_⟩
    push_cast
    rw [Finset.sum_range_succ, pow_add, ← add_assoc j, pow_succ]
    linear_combination (m : ℚ) * hz - (2 : ℚ) ^ (∑ i ∈ Finset.range n, v (j+i)) * hy (j+n)

private theorem phase_den_bound {m b : ℤ} {K A : ℕ} (hK : 0 < K)
    {v : ℤ → ℕ} {y : ℤ → ℚ} (hv : Function.Periodic v (K : ℤ))
    (hA : ∑ i ∈ Finset.range K, v (i : ℤ) = A) (hp : Function.Periodic y (K : ℤ))
    (hy : ∀ j, (m : ℚ) * y j + b = 2 ^ (v j) * y (j+1)) (j : ℤ) :
    (y j).den ∣ ((2 : ℤ)^A - m^K).natAbs := by
  obtain ⟨z, hz⟩ := phase_iterate hy j K
  rw [block_sum hK hv hA, hp j] at hz
  apply int_multiple_den (z := z)
  push_cast
  linear_combination hz

private theorem phase_den_step {m b : ℤ} {v : ℤ → ℕ} {y : ℤ → ℚ}
    (hy : ∀ j, (m : ℚ) * y j + b = 2 ^ (v j) * y (j+1)) (j : ℤ)
    (hc : (y (j+1)).den.Coprime 2) : (y (j+1)).den ∣ (y j).den := by
  apply (hc.pow_right (v j)).dvd_of_dvd_mul_left
  let d := (2 ^ v j * (y j).den : ℕ)
  have h : ((d : ℤ) : ℚ) * y (j+1) = ((m * (y j).num + b * (y j).den : ℤ) : ℚ) := by
    dsimp [d]
    push_cast
    linear_combination (m : ℚ) * Rat.den_mul_eq_num (y j) - ((y j).den : ℚ) * hy j
  simpa only [Int.natAbs_natCast] using int_multiple_den h

private theorem conductor_transport {m b : ℤ} {K A : ℕ} (hK : 0 < K)
    (hm : Odd m) {v : ℤ → ℕ} (hpos : ∀ j, 1 ≤ v j)
    (hv : Function.Periodic v (K : ℤ)) (hA : ∑ i ∈ Finset.range K, v (i : ℤ) = A)
    {x y : ℤ → ℚ} (hp : Function.Periodic y (K : ℤ))
    (hy : ∀ j, (m : ℚ) * y j + b = 2 ^ (v j) * y (j+1))
    (k : ℤ) (α γ : ℚ) (hinit : α * x 0 + γ = y k)
    (hα : α.den.Coprime ((2 : ℤ) ^ A - m ^ K).natAbs)
    (hγ : γ.den.Coprime ((2 : ℤ) ^ A - m ^ K).natAbs) :
    conductor K y ∣ conductor K x := by
  have hApos : 0 < A := by
    rw [← hA]
    apply lt_of_lt_of_le (show 0 < v (0 : ℤ) from hpos 0)
    simpa only [Nat.cast_zero] using
      (Finset.single_le_sum (f := fun i : ℕ => v (i : ℤ)) (fun i _ => Nat.zero_le _)
        (Finset.mem_range.mpr hK))
  have hDodd : Odd ((2 : ℤ)^A - m^K).natAbs :=
    ((even_two.pow_of_ne_zero hApos.ne').sub_odd hm.pow).natAbs
  have bound := phase_den_bound hK hv hA hp hy
  have hd0 : (y k).den ∣ (x 0).den := by
    apply (Nat.Coprime.of_dvd_left (bound k) hα.symm).dvd_of_dvd_mul_left
    apply (Nat.Coprime.of_dvd_left (bound k) hγ.symm).dvd_of_dvd_mul_right
    rw [← hinit]
    exact (Rat.add_den_dvd _ _).trans
      (Nat.mul_dvd_mul_right (Rat.mul_den_dvd _ _) _)
  have hd (n : ℕ) : (y (k+n)).den ∣ (y k).den := by
    induction n with
    | zero => simp
    | succ n ih =>
      rw [Nat.cast_succ, ← add_assoc]
      exact (phase_den_step hy (k+n) (.of_dvd_left (bound _) hDodd.coprime_two_right)).trans ih
  have hp' : Function.Periodic (fun z => y (k+z)) (K : ℤ) := by
    intro i
    simpa only [← add_assoc] using hp (k+i)
  apply Finset.lcm_dvd
  intro j _
  let r := ((j : ℤ) - k) % (K : ℤ)
  have hr : 0 ≤ r := Int.emod_nonneg _ (by omega)
  have hj : y (k + (r.toNat : ℤ)) = y (j : ℤ) := by
    rw [Int.toNat_of_nonneg hr]
    simpa [r] using periodic_mod hp' ((j : ℤ)-k)
  have hsource : (x (0 : ℤ)).den ∣ conductor K x := by
    simpa only [Nat.cast_zero, Collatz.L2542.conductor] using
      (Finset.dvd_lcm (f := fun i : ℕ => (x (i : ℤ)).den) (Finset.mem_range.mpr hK))
  rw [← hj]
  exact ((hd r.toNat).trans hd0).trans hsource

/-- For a periodic summand, the carry map permutes a complete period. -/
private theorem reindex_period {B : Type*} [AddCommMonoid B] {K : ℕ} (hK : 0 < K)
    {c : ℤ → ℤ} (hc : bijMod K c) {f : ℤ → B} (hf : Function.Periodic f (K : ℤ)) :
    ∑ i ∈ Finset.range K, f ((i : ℤ) - c i) = ∑ i ∈ Finset.range K, f (i : ℤ) := by
  classical
  let : NeZero K := ⟨hK.ne'⟩
  let p (i : Fin K) : Fin K := ⟨(((i : ℤ) - c i : ℤ) : ZMod K).val, ZMod.val_lt _⟩
  have hinj : Function.Injective p := by
    intro i j h
    have hij := hc.1 i j (ZMod.val_injective K (congrArg Fin.val h))
    have hv := congrArg ZMod.val hij
    apply Fin.ext
    simpa only [Int.cast_natCast, ZMod.val_natCast_of_lt i.isLt,
      ZMod.val_natCast_of_lt j.isLt] using hv
  let e := Equiv.ofBijective p hinj.bijective_of_finite
  have hrepr (i : Fin K) : ((p i).val : ℤ) = ((i : ℤ) - c i) % K := ZMod.val_intCast _
  calc
    _ = ∑ i : Fin K, f ((i : ℤ) - c i) := (Fin.sum_univ_eq_sum_range _ K).symm
    _ = ∑ i : Fin K, f ((p i).val : ℤ) := by
      apply Finset.sum_congr rfl
      intro i _
      rw [hrepr, periodic_mod hf]
    _ = ∑ i : Fin K, f (i : ℤ) := e.sum_comp (fun i : Fin K => f (i : ℤ))
    _ = _ := Fin.sum_univ_eq_sum_range (fun n : ℕ => f (n : ℤ)) K

/-- A primitive with period multiplier r is determined at zero by its increments. -/
private theorem sum_increments {K : ℕ} {r : ℚ} (hr : r - 1 ≠ 0) {P U : ℤ → ℚ}
    (hp : ∀ j, P (j+1) - P j = U j) (hc : P (K : ℤ) = r * P 0) :
    P 0 = ∑ i ∈ Finset.range K, U (i : ℤ) / (r-1) := by
  have h : ∑ i ∈ Finset.range K, U (i : ℤ) = P K - P 0 := by
    simpa only [Nat.cast_succ, hp, Nat.cast_zero] using
      Finset.sum_range_sub (fun n : ℕ => P (n : ℤ)) K
  rw [← Finset.sum_div, eq_div_iff hr, h, hc]
  ring

/-- Compare the two primitives in the additive quotient by the localization.
Dividing an increment by r-1 gives a periodic class, since the change over
one period is the original increment. -/
private theorem compare_primitives {K : ℕ} (hK : 0 < K) {c : ℤ → ℤ} (hc : bijMod K c)
    (R : AddSubgroup ℚ) {r : ℚ} (hr : r - 1 ≠ 0) {U P Q : ℤ → ℚ}
    (hmem : ∀ j, U j ∈ R) (hU : ∀ j, U (j+K) = r * U j)
    (hP : ∀ j, P (j+1) - P j = U (j - c j)) (hPc : P (K : ℤ) = r * P 0)
    (hQ : ∀ j, Q (j+1) - Q j = U j) (hQc : Q (K : ℤ) = r * Q 0)
    (l j : ℤ) : Q l - P j ∈ R := by
  let π := QuotientAddGroup.mk' R
  have hper : Function.Periodic (fun j => π (U j / (r-1))) (K : ℤ) := by
    intro j
    apply QuotientAddGroup.eq_iff_sub_mem.mpr
    rw [hU, ← sub_div, show r * U j - U j = U j * (r-1) by ring, mul_div_cancel_right₀ _ hr]
    exact hmem j
  have hzero : π (P 0) = π (Q 0) := by
    rw [sum_increments hr hP hPc, sum_increments hr hQ hQc, map_sum, map_sum]
    exact reindex_period hK hc hper
  have const (F : ℤ → ℚ) (h : ∀ i, F (i+1) - F i ∈ R) (i : ℤ) : π (F i) = π (F 0) := by
    have h1 : Function.Periodic (fun i => π (F i)) 1 :=
      fun t => QuotientAddGroup.eq_iff_sub_mem.mpr (h t)
    simpa only [mul_one, Int.cast_id] using h1.int_mul_eq i
  apply QuotientAddGroup.eq_iff_sub_mem.mp
  calc
    π (Q l) = π (Q 0) := const Q (by intro i; rw [hQ]; exact hmem _) l
    _ = π (P 0) := hzero.symm
    _ = π (P j) := (const P (by intro i; rw [hP]; exact hmem _) j).symm

private def density (m : ℤ) (K : ℕ) (w : ℤ → ℕ) (j : ℤ) : ℚ :=
  (m : ℚ)^(-j) * (2 : ℚ)^(prefixSum K w j)

private def periodRatio (m : ℤ) (K A : ℕ) : ℚ := (2 : ℚ)^A / (m : ℚ)^K

private theorem density_ne_zero {m : ℤ} (hm : (m : ℚ) ≠ 0) (K : ℕ) (w : ℤ → ℕ) (j : ℤ) :
    density m K w j ≠ 0 := mul_ne_zero (zpow_ne_zero _ hm) (zpow_ne_zero _ (by norm_num))

private theorem density_period {m : ℤ} (hm : (m : ℚ) ≠ 0) {K A : ℕ} (hK : 0 < K)
    {w : ℤ → ℕ} (hA : ∑ i ∈ Finset.range K, w (i : ℤ) = A) (j : ℤ) :
    density m K w (j+K) = periodRatio m K A * density m K w j := by
  simp only [density, periodRatio, prefix_period hK hA, neg_add, zpow_add₀ hm,
    zpow_add₀ (by norm_num : (2 : ℚ) ≠ 0), zpow_neg, zpow_natCast, div_eq_mul_inv]
  ring

private theorem density_step {m : ℤ} (hm : (m : ℚ) ≠ 0) {K A : ℕ} (hK : 0 < K)
    {w : ℤ → ℕ} (hw : Function.Periodic w (K : ℤ))
    (hA : ∑ i ∈ Finset.range K, w (i : ℤ) = A) (j : ℤ) :
    density m K w (j+1) = density m K w j * (2 : ℚ)^(w j) / (m : ℚ) := by
  simp only [density, prefix_step hK hw hA, neg_add, zpow_add₀ hm,
    zpow_add₀ (by norm_num : (2 : ℚ) ≠ 0), zpow_neg_one, zpow_natCast, div_eq_mul_inv]
  ring

private def primitive (m b : ℤ) (K : ℕ) (w : ℤ → ℕ) (x : ℤ → ℚ) (j : ℤ) : ℚ :=
  (m : ℚ)/b * density m K w j * x j

private theorem primitive_step {m b : ℤ} (hm : (m : ℚ) ≠ 0) (hb : (b : ℚ) ≠ 0)
    {K A : ℕ} (hK : 0 < K) {w : ℤ → ℕ} (hw : Function.Periodic w (K : ℤ))
    (hA : ∑ i ∈ Finset.range K, w (i : ℤ) = A) {x : ℤ → ℚ}
    (hx : ∀ j, (m : ℚ) * x j + b = 2 ^ (w j) * x (j+1)) (j : ℤ) :
    primitive m b K w x (j+1) - primitive m b K w x j = density m K w j := by
  simp only [primitive, density_step hm hK hw hA]
  calc
    _ = density m K w j / b * ((2 : ℚ)^(w j)*x (j+1) - (m : ℚ)*x j) := by
      field_simp [hm, hb]
    _ = _ := by rw [← hx]; field_simp [hb]; ring

private theorem primitive_period {m b : ℤ} (hm : (m : ℚ) ≠ 0) {K A : ℕ} (hK : 0 < K)
    {w : ℤ → ℕ} (hA : ∑ i ∈ Finset.range K, w (i : ℤ) = A) {x : ℤ → ℚ}
    (hx : Function.Periodic x (K : ℤ)) (j : ℤ) :
    primitive m b K w x (j+K) = periodRatio m K A * primitive m b K w x j := by
  simp only [primitive, density_period hm hK hA, hx j]
  ring

private def convolve (K : ℕ) (a : ℕ → ℚ) (u : ℤ → ℚ) (j : ℤ) : ℚ :=
  ∑ t ∈ Finset.range K, a t * u (j-t)

private theorem convolve_step (K : ℕ) (a : ℕ → ℚ) {u f : ℤ → ℚ}
    (h : ∀ j, u (j+1) - u j = f j) (j : ℤ) :
    convolve K a u (j+1) - convolve K a u j = convolve K a f j := by
  unfold convolve
  rw [← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro t _
  rw [← mul_sub, show j+1-t = (j-t)+1 by omega, h]

private theorem convolve_period (K : ℕ) (a : ℕ → ℚ) {u : ℤ → ℚ} {r : ℚ}
    (h : ∀ j, u (j+K) = r * u j) (j : ℤ) :
    convolve K a u (j+K) = r * convolve K a u j := by
  unfold convolve
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro t _
  rw [show j+K-t = (j-t)+K by omega, h]
  ring

private theorem density_translate {m : ℤ} (hm : (m : ℚ) ≠ 0) (K : ℕ) (w : ℤ → ℕ)
    (j : ℤ) (t : ℕ) : (m : ℚ)^(-(t : ℤ)) * density m K w (j-t) =
      (m : ℚ)^(-j) * (2 : ℚ)^(prefixSum K w (j-t)) := by
  rw [density, ← mul_assoc, ← zpow_add₀ hm, show -(t : ℤ) + -(j-t) = -j by omega]

private theorem local_zpow (R : Subring ℚ) {u : ℚ} (hu : u ∈ R) (hi : u⁻¹ ∈ R)
    (i : ℤ) : u^i ∈ R := by
  cases i with
  | ofNat i => exact R.pow_mem hu i
  | negSucc i =>
    rw [zpow_negSucc, ← inv_pow]
    exact R.pow_mem hi _

private theorem projection {m b : ℤ} (hm : (m : ℚ) ≠ 0) (hb : (b : ℚ) ≠ 0)
    {K A : ℕ} (hK : 0 < K) {w v : ℤ → ℕ}
    (hw : Function.Periodic w (K : ℤ)) (hv : Function.Periodic v (K : ℤ))
    (hAw : ∑ i ∈ Finset.range K, w (i : ℤ) = A)
    (hAv : ∑ i ∈ Finset.range K, v (i : ℤ) = A)
    (hD : (2 : ℤ)^A - m^K ≠ 0) {x y : ℤ → ℚ}
    (hxp : Function.Periodic x (K : ℤ)) (hyp : Function.Periodic y (K : ℤ))
    (hx : ∀ j, (m : ℚ) * x j + b = 2 ^ (w j) * x (j+1))
    (hy : ∀ j, (m : ℚ) * y j + b = 2 ^ (v j) * y (j+1))
    {β : ℕ → ℚ} {c : ℤ → ℤ} (hc : bijMod K c)
    (hZ : ∀ j, convSum K w β j = (m : ℚ)^(c j) * (2 : ℚ)^(prefixSum K v (j-c j))) :
    ∀ j : ℤ, ∃ E ∈ Algebra.adjoin ℤ {((2 * (m : ℚ))⁻¹)},
      y (j-c j) = ∑ t ∈ Finset.range K, weight K w β j t * x (j-t) + b*E := by
  let a (t : ℕ) := β t * (m : ℚ)^(-(t : ℤ))
  let P := convolve K a (primitive m b K w x)
  let Q := primitive m b K v y
  have hcar (j : ℤ) : (m : ℚ)^(-j) * convSum K w β j = density m K v (j-c j) := by
    rw [hZ, density, ← mul_assoc, ← zpow_add₀ hm, show -j + c j = -(j-c j) by omega]
  have hZn (j : ℤ) : convSum K w β j ≠ 0 := by
    rw [hZ]
    exact mul_ne_zero (zpow_ne_zero _ hm) (zpow_ne_zero _ (by norm_num))
  have hforce (j : ℤ) : convolve K a (density m K w) j = density m K v (j-c j) := by
    rw [← hcar, convolve, convSum, Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro t _
    dsimp only [a]
    rw [mul_assoc, density_translate hm]
    ring
  have hP (j : ℤ) : P (j+1) - P j = density m K v (j-c j) :=
    (convolve_step K a (primitive_step hm hb hK hw hAw hx) j).trans (hforce j)
  have hPc : P K = periodRatio m K A * P 0 := by
    simpa only [P, zero_add] using
      convolve_period K a (primitive_period (b := b) hm hK hAw hxp) 0
  have hQc : Q K = periodRatio m K A * Q 0 := by
    simpa only [Q, zero_add] using primitive_period (b := b) hm hK hAv hyp 0
  have hr : periodRatio m K A - 1 ≠ 0 := by
    intro he
    have he' := sub_eq_zero.mp he
    rw [periodRatio, div_eq_iff (pow_ne_zero _ hm), one_mul] at he'
    apply hD
    exact sub_eq_zero.mpr (by exact_mod_cast he')
  let R := (Algebra.adjoin ℤ {((2 * (m : ℚ))⁻¹)}).toSubring
  have hgen : (2 * (m : ℚ))⁻¹ ∈ R := Algebra.subset_adjoin (Set.mem_singleton _)
  have htwo : (2 : ℚ) ∈ R := ofNat_mem R 2
  have hmint : (m : ℚ) ∈ R := intCast_mem R m
  have hmi : (m : ℚ)⁻¹ ∈ R := by
    rw [show (m : ℚ)⁻¹ = 2 * (2 * (m : ℚ))⁻¹ by field_simp [hm]]
    exact R.mul_mem htwo hgen
  have hti : (2 : ℚ)⁻¹ ∈ R := by
    rw [show (2 : ℚ)⁻¹ = (m : ℚ) * (2 * (m : ℚ))⁻¹ by field_simp [hm]]
    exact R.mul_mem hmint hgen
  have hmem (j : ℤ) : density m K v j ∈ R :=
    R.mul_mem (local_zpow R hmint hmi _) (local_zpow R htwo hti _)
  have hinv (j : ℤ) : (density m K v j)⁻¹ ∈ R := by
    rw [density, mul_inv_rev, ← zpow_neg, ← zpow_neg]
    exact R.mul_mem (local_zpow R htwo hti _) (local_zpow R hmint hmi _)
  have hdiff (j : ℤ) : Q (j-c j) - P j ∈ R :=
    compare_primitives hK hc R.toAddSubgroup hr hmem (density_period hm hK hAv)
      hP hPc (primitive_step hm hb hK hv hAv hy) hQc (j-c j) j
  have hweight (j : ℤ) (t : ℕ) : weight K w β j t * density m K v (j-c j) =
      a t * density m K w (j-t) := by
    calc
      _ = (m : ℚ)^(-j) * (β t * (2 : ℚ)^(prefixSum K w (j-t))) := by
        rw [← hcar, weight]
        field_simp [hZn j]
      _ = _ := by dsimp only [a]; rw [mul_assoc (β t), density_translate hm]; ring
  let avg (j : ℤ) := ∑ t ∈ Finset.range K, weight K w β j t * x (j-t)
  have hPavg (j : ℤ) : P j = (m : ℚ)/b * density m K v (j-c j) * avg j := by
    dsimp only [P, convolve, primitive, avg]
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro t _
    calc
      _ = (m : ℚ)/b * (a t * density m K w (j-t)) * x (j-t) := by ring
      _ = _ := by rw [← hweight]; ring
  intro j
  refine ⟨(Q (j-c j) - P j) * (density m K v (j-c j))⁻¹ * (m : ℚ)⁻¹,
    R.mul_mem (R.mul_mem (hdiff j) (hinv _)) hmi, ?_⟩
  change y (j-c j) = avg j + b *
    ((Q (j-c j) - P j) * (density m K v (j-c j))⁻¹ * (m : ℚ)⁻¹)
  rw [hPavg]
  dsimp only [Q, primitive]
  field_simp [density_ne_zero hm, hm, hb]
  ring

end JointTransport

open JointTransport

/-- Claim L2542. -/
theorem claim : statement := by
  intro m b K A w v x y β c hm hmodd hb _ _ hvpos hw hv hAw hAv hD hxp hyp hx hy _ hβ _ hc hZ
  obtain ⟨t, ht, _⟩ := hβ
  have hK : 0 < K := by omega
  let k := startIndex K c
  let α := alphaInit m K w β
  let γ := gammaInit m K w β x y c
  have hinit : α * x 0 + γ = y k := by dsimp only [α, γ, k, gammaInit]; ring
  have htrack := tracks m b w v x y k α γ hinit hx hy
  refine ⟨fun i => ⟨intertwine m b w v k α γ i, htrack i,
    state_closed m b hK hw hv hAw hAv hxp hyp k α γ htrack i⟩, ?_, ?_⟩
  · exact projection (by exact_mod_cast (show m ≠ 0 by omega)) (by exact_mod_cast hb)
      hK hw hv hAw hAv hD hxp hyp hx hy hc hZ
  · intro hα hγ
    have hdiv := conductor_transport hK hmodd hvpos hv hAv hyp hy k α γ hinit hα hγ
    exact ⟨hdiv, fun h => Nat.dvd_one.mp (h ▸ hdiv)⟩

end Collatz.L2542
