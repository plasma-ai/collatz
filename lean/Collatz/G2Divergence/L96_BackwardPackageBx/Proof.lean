/-
Collatz/G2Divergence/L96_BackwardPackageBx/Proof.lean -- proof of claim L96.

Wiki claim: wiki/theory/g2_divergence/bx/L96_backward_package_bx (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* `ZMod` bookkeeping for the 3-adic labels: reduction `red`, its kernel
  (`red_eq_zero_of`, `three_mul_eq_zero_of_red`), division by 3, the unit `2`,
  the bijection of enabled source classes onto target classes
  (`enabled_bijection`) and the three lifts of a class (`lifts_card`).
* Section 2 of the proof: preimage counts by branch (`pre_ncard`), the
  level-drop law (`level_drop`), the gauge lemma (`gauge`), and the size
  window from Ax2 alone (`lipschitz`, `odd_window`).
* Section 3 (Theorem D): finiteness of the ancestor counts from L32's
  `count_finite`, and the injections `E` and `O` behind (D1), (D2) and the
  fiber sum, (D3) (`diff_D1`, `diff_D2`, `diff_sum`, `diff_D3`).
* Section 4: the arithmetic members. The even and odd preimage laws of
  `T_b` on `Z_{>=1}` (`sys_even_pre`, `sys_odd_pre`), uniqueness of the
  odd-type preimage through L33's injectivity `stepZ_inj`
  (`sys_odd_unique`), the natural labels (`nat_transport`), the j = 1
  threshold iff (`j1_pre_iff`), the exact verdict at `b = +-1`
  (`oddLaw_j1`), the refutation for `3 | b` (`no_labeling_of_dvd`), the
  offset-mixing example (`mix_levelM`, `mix_pre`, `mix_not_oddLaw`), and the
  unmixed converse through the bijection of odd classes onto `Z/2^j` that
  (Nd) forces (`nd_surj`, `pre_exists`).
* The ghost-ray member has no even-type preimage of any ghost point
  (`ghost_no_even`).
* The claim composes these.
-/
import Collatz.G2Divergence.L96_BackwardPackageBx.Statement
import Collatz.G2Divergence.L32_ClassAStatistics.Proof
import Collatz.G2Divergence.L33_TminusCycleExclusionKill.Proof
import Collatz.G2Divergence.L34_GhostRayDivergence.Proof

namespace Collatz.L96

open Collatz.L32 Collatz.L33 Collatz.L34

section ZModFacts

lemma red_val {m n : ℕ} (h : m ≤ n) (d : ZMod (3 ^ n)) :
    red h d = ((d.val : ℕ) : ZMod (3 ^ m)) := by
  unfold red
  rw [ZMod.castHom_apply, ZMod.cast_eq_val]

lemma red_red {l m n : ℕ} (h1 : l ≤ m) (h2 : m ≤ n) (d : ZMod (3 ^ n)) :
    red h1 (red h2 d) = red (h1.trans h2) d := by
  unfold red
  have := ZMod.castHom_comp (pow_dvd_pow 3 h1) (pow_dvd_pow 3 h2)
  exact congrArg (fun f => f d) this

lemma red_self {n : ℕ} (h : n ≤ n) (d : ZMod (3 ^ n)) : red h d = d := by
  unfold red
  exact congrArg (fun f => f d) (ZMod.castHom_self (n := 3 ^ n))

lemma red_eq_zero_of (k : ℕ) (d : ZMod (3 ^ (k + 1))) (h : 3 * d = 0) :
    red (Nat.le_succ k) d = 0 := by
  rw [red_val]
  have h1 : ((3 * d.val : ℕ) : ZMod (3 ^ (k + 1))) = 0 := by
    push_cast
    rw [ZMod.natCast_zmod_val]; exact h
  rw [ZMod.natCast_eq_zero_iff] at h1
  rw [ZMod.natCast_eq_zero_iff]
  have e : 3 ^ (k + 1) = 3 * 3 ^ k := pow_succ' 3 k
  generalize d.val = n at h1 ⊢
  rw [e] at h1
  exact Nat.dvd_of_mul_dvd_mul_left (by norm_num) h1

lemma three_mul_eq_zero_of_red (k : ℕ) (d : ZMod (3 ^ (k + 1)))
    (h : red (Nat.le_succ k) d = 0) : 3 * d = 0 := by
  rw [red_val] at h
  rw [ZMod.natCast_eq_zero_iff] at h
  have h1 : ((3 * d.val : ℕ) : ZMod (3 ^ (k + 1))) = 0 := by
    have e : 3 ^ (k + 1) = 3 * 3 ^ k := pow_succ' 3 k
    rw [ZMod.natCast_eq_zero_iff]
    generalize d.val = n at h ⊢
    rw [e]
    exact Nat.mul_dvd_mul_left 3 h
  push_cast at h1
  rwa [ZMod.natCast_zmod_val] at h1

lemma three_eq_zero : (3 : ZMod (3 ^ 1)) = 0 := by decide

lemma exists_three_mul (k : ℕ) (d : ZMod (3 ^ (k + 1)))
    (h : red (Nat.succ_le_succ (Nat.zero_le k)) d = 0) : ∃ q : ZMod (3 ^ (k + 1)), d = 3 * q := by
  rw [red_val, ZMod.natCast_eq_zero_iff] at h
  obtain ⟨m, hm⟩ := h
  refine ⟨(m : ZMod (3 ^ (k + 1))), ?_⟩
  have : d = ((d.val : ℕ) : ZMod (3 ^ (k + 1))) := (ZMod.natCast_zmod_val d).symm
  rw [this, hm]
  push_cast
  rfl

lemma two_inv (n : ℕ) : ∃ i : ZMod (3 ^ n), 2 * i = 1 := by
  have hodd : Odd (3 ^ n) := Odd.pow (by decide)
  obtain ⟨m, hm⟩ := hodd
  refine ⟨((m + 1 : ℕ) : ZMod (3 ^ n)), ?_⟩
  have h0 : ((3 ^ n : ℕ) : ZMod (3 ^ n)) = 0 := ZMod.natCast_self _
  have h1 : (2 : ZMod (3 ^ n)) * ((m + 1 : ℕ) : ZMod (3 ^ n)) = ((2 * m + 2 : ℕ) : ZMod (3 ^ n)) := by
    push_cast; ring
  rw [h1]
  have : 2 * m + 2 = 3 ^ n + 1 := by omega
  rw [this]
  push_cast at h0 ⊢
  rw [h0]; simp

lemma two_mul_cancel {n : ℕ} {a a' : ZMod (3 ^ n)} (h : 2 * a = 2 * a') : a = a' := by
  obtain ⟨i, hi⟩ := two_inv n
  calc a = (i * 2) * a := by rw [mul_comm i 2, hi, one_mul]
    _ = i * (2 * a) := by ring
    _ = i * (2 * a') := by rw [h]
    _ = (i * 2) * a' := by ring
    _ = a' := by rw [mul_comm i 2, hi, one_mul]

lemma sq_one (c : ℤ) (hc : ¬ (3 : ℤ) ∣ c) : (c : ZMod (3 ^ 1)) * c = 1 := by
  have h : ((c * c : ℤ) : ZMod (3 ^ 1)) = ((1 : ℤ) : ZMod (3 ^ 1)) := by
    rw [ZMod.intCast_eq_intCast_iff]
    unfold Int.ModEq
    push_cast
    have h3 : c % 3 = 1 ∨ c % 3 = 2 := by omega
    rcases h3 with h3 | h3 <;> simp [Int.mul_emod, h3]
  simpa using h

end ZModFacts

section Bijection

lemma enabled_bijection (eps : ℤ) (k : ℕ) (c : ZMod (3 ^ k)) :
    ∃! a : ZMod (3 ^ (k + 1)),
      red (Nat.succ_le_succ (Nat.zero_le k)) a = 2 * (eps : ZMod (3 ^ 1)) ∧
      ∃ q : ZMod (3 ^ (k + 1)),
        2 * a - (eps : ZMod (3 ^ (k + 1))) = 3 * q ∧ red (Nat.le_succ k) q = c := by
  obtain ⟨i, hi⟩ := two_inv (k + 1)
  set q0 : ZMod (3 ^ (k + 1)) := ((c.val : ℕ) : ZMod (3 ^ (k + 1))) with hq0
  have hq0red : red (Nat.le_succ k) q0 = c := by
    rw [red_val]
    have hlt : c.val < 3 ^ (k + 1) :=
      lt_of_lt_of_le (ZMod.val_lt c) (Nat.pow_le_pow_right (by norm_num) (Nat.le_succ k))
    have : q0.val = c.val := ZMod.val_natCast_of_lt hlt
    rw [this, ZMod.natCast_zmod_val]
  refine ⟨i * ((eps : ZMod (3 ^ (k + 1))) + 3 * q0), ⟨?_, q0, ?_, hq0red⟩, ?_⟩
  · -- the class mod 3
    have h2 : (2 : ZMod (3 ^ 1)) * red (Nat.succ_le_succ (Nat.zero_le k)) i = 1 := by
      have := congrArg (red (Nat.succ_le_succ (Nat.zero_le k))) hi
      rwa [map_mul, map_ofNat, map_one] at this
    have h4 : (4 : ZMod (3 ^ 1)) = 1 := by decide
    have hi1 : red (Nat.succ_le_succ (Nat.zero_le k)) i = 2 := by
      calc red (Nat.succ_le_succ (Nat.zero_le k)) i
          = 4 * red (Nat.succ_le_succ (Nat.zero_le k)) i := by rw [h4, one_mul]
        _ = 2 * (2 * red (Nat.succ_le_succ (Nat.zero_le k)) i) := by ring
        _ = 2 := by rw [h2, mul_one]
    simp only [map_mul, map_add, map_intCast, hi1, map_ofNat]
    rw [show (3 : ZMod (3 ^ 1)) = 0 from three_eq_zero]
    simp
  · calc 2 * (i * ((eps : ZMod (3 ^ (k + 1))) + 3 * q0)) - (eps : ZMod (3 ^ (k + 1)))
        = (2 * i) * ((eps : ZMod (3 ^ (k + 1))) + 3 * q0) - eps := by ring
      _ = 3 * q0 := by rw [hi]; ring
  · rintro a ⟨ha, q, hq, hqc⟩
    apply two_mul_cancel
    have : 2 * a = eps + 3 * q := by rw [← hq]; ring
    rw [this]
    calc (eps : ZMod (3 ^ (k + 1))) + 3 * q
        = eps + 3 * q0 + 3 * (q - q0) := by ring
      _ = eps + 3 * q0 + 0 := by
        rw [three_mul_eq_zero_of_red k (q - q0) (by rw [map_sub, hqc, hq0red, sub_self])]
      _ = 2 * (i * (eps + 3 * q0)) := by
        rw [add_zero]
        calc (eps : ZMod (3 ^ (k + 1))) + 3 * q0 = (2 * i) * (eps + 3 * q0) := by rw [hi, one_mul]
          _ = _ := by ring

end Bijection

section Lifts

lemma lifts_card (k : ℕ) (c : ZMod (3 ^ k)) :
    (Finset.univ.filter (fun b : ZMod (3 ^ (k + 1)) => red (Nat.le_succ k) b = c)).card = 3 := by
  classical
  have hpos : 0 < 3 ^ k := by positivity
  have hpow : 3 ^ (k + 1) = 3 * 3 ^ k := pow_succ' 3 k
  -- the fiber is the image of the three residues `c.val + 3^k t`
  have hset : (Finset.univ.filter (fun b : ZMod (3 ^ (k + 1)) => red (Nat.le_succ k) b = c)) =
      (Finset.range 3).image (fun t : ℕ => ((c.val + 3 ^ k * t : ℕ) : ZMod (3 ^ (k + 1)))) := by
    ext b
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_image, Finset.mem_range]
    constructor
    · intro h
      rw [red_val] at h
      have hv : b.val % 3 ^ k = c.val := by
        have := congrArg ZMod.val h
        rwa [ZMod.val_natCast] at this
      have hlt : b.val < 3 * 3 ^ k := by rw [← hpow]; exact ZMod.val_lt b
      refine ⟨b.val / 3 ^ k, ?_, ?_⟩
      · rw [Nat.div_lt_iff_lt_mul hpos]; omega
      · rw [← hv, Nat.mod_add_div, ZMod.natCast_zmod_val]
    · rintro ⟨t, ht, rfl⟩
      rw [red_val]
      have hlt : c.val + 3 ^ k * t < 3 ^ (k + 1) := by
        have := ZMod.val_lt c
        rw [hpow]
        nlinarith
      rw [ZMod.val_natCast_of_lt hlt]
      push_cast
      have h0 : ((3 ^ k : ℕ) : ZMod (3 ^ k)) = 0 := ZMod.natCast_self _
      push_cast at h0
      rw [h0, zero_mul, add_zero, ZMod.natCast_zmod_val]
  rw [hset, Finset.card_image_of_injOn, Finset.card_range]
  intro t ht t' ht' h
  simp only [Finset.coe_range, Set.mem_Iio] at ht ht'
  have hlt : c.val + 3 ^ k * t < 3 ^ (k + 1) := by
    have := ZMod.val_lt c
    rw [hpow]; nlinarith
  have hlt' : c.val + 3 ^ k * t' < 3 ^ (k + 1) := by
    have := ZMod.val_lt c
    rw [hpow]; nlinarith
  have := congrArg ZMod.val h
  rw [ZMod.val_natCast_of_lt hlt, ZMod.val_natCast_of_lt hlt'] at this
  have : 3 ^ k * t = 3 ^ k * t' := by omega
  exact Nat.eq_of_mul_eq_mul_left hpos this

end Lifts

section Package

variable {X : Type} {S : ParitySystem X} {eps : ℤ} {K : ℕ∞} {lam : Labels X}

lemma IsLabeling.coherent (hL : IsLabeling S eps K lam) : Coherent K lam := hL.2.1
lemma IsLabeling.evenComplete (hL : IsLabeling S eps K lam) : EvenComplete S := hL.2.2.1
lemma IsLabeling.transport (hL : IsLabeling S eps K lam) : Transport S eps K lam :=
  hL.2.2.2.1
lemma IsLabeling.oddLaw (hL : IsLabeling S eps K lam) : OddLaw S eps lam := hL.2.2.2.2

lemma pi_cases (y : X) : S.pi y = 0 ∨ S.pi y = 1 := fin2_cases _

lemma even_pre_ncard (hL : IsLabeling S eps K lam) (x : X) :
    {y : X | S.pi y = 0 ∧ S.T y = x}.ncard = 1 := by
  obtain ⟨y, hy, huniq⟩ := hL.evenComplete x
  have : {y : X | S.pi y = 0 ∧ S.T y = x} = {y} := by
    ext z
    simp only [Set.mem_ofPred_eq, Set.mem_singleton_iff]
    exact ⟨fun h => huniq z h, fun h => h ▸ hy⟩
  rw [this, Set.ncard_singleton]

lemma odd_pre_ncard (hL : IsLabeling S eps K lam) (x : X) :
    {y : X | S.pi y = 1 ∧ S.T y = x}.ncard =
      (if lam 1 x = 2 * (eps : ZMod (3 ^ 1)) then 1 else 0) := by
  obtain ⟨hiff, huniq⟩ := hL.oddLaw x
  split_ifs with h
  · obtain ⟨y, hy1, hy2⟩ := hiff.2 h
    have : {y : X | S.pi y = 1 ∧ S.T y = x} = {y} := by
      ext z
      simp only [Set.mem_ofPred_eq, Set.mem_singleton_iff]
      exact ⟨fun hz => huniq z y hz.1 hz.2 hy1 hy2, fun hz => hz ▸ ⟨hy1, hy2⟩⟩
    rw [this, Set.ncard_singleton]
  · have : {y : X | S.pi y = 1 ∧ S.T y = x} = ∅ := by
      ext z
      simp only [Set.mem_ofPred_eq, Set.mem_empty_iff_false, iff_false]
      exact fun hz => h (hiff.1 ⟨z, hz⟩)
    rw [this, Set.ncard_empty]

lemma pre_ncard (hL : IsLabeling S eps K lam) (x : X) :
    {y : X | S.T y = x}.ncard =
      1 + (if lam 1 x = 2 * (eps : ZMod (3 ^ 1)) then 1 else 0) := by
  have hdisj : Disjoint {y : X | S.pi y = 0 ∧ S.T y = x} {y : X | S.pi y = 1 ∧ S.T y = x} := by
    rw [Set.disjoint_left]
    intro y h0 h1
    have h0' : S.pi y = 0 := h0.1
    have h1' : S.pi y = 1 := h1.1
    rw [h0'] at h1'
    exact absurd h1' (by decide)
  have hfin0 : {y : X | S.pi y = 0 ∧ S.T y = x}.Finite :=
    Set.finite_of_ncard_ne_zero (by rw [even_pre_ncard hL]; norm_num)
  have hfin1 : {y : X | S.pi y = 1 ∧ S.T y = x}.Finite := by
    by_cases h : lam 1 x = 2 * (eps : ZMod (3 ^ 1))
    · exact Set.finite_of_ncard_ne_zero (by rw [odd_pre_ncard hL]; simp [h])
    · have : {y : X | S.pi y = 1 ∧ S.T y = x} = ∅ := by
        ext z
        simp only [Set.mem_ofPred_eq, Set.mem_empty_iff_false, iff_false]
        exact fun hz => h ((hL.oddLaw x).1.1 ⟨z, hz⟩)
      rw [this]; exact Set.finite_empty
  have hunion : {y : X | S.T y = x} =
      {y : X | S.pi y = 0 ∧ S.T y = x} ∪ {y : X | S.pi y = 1 ∧ S.T y = x} := by
    ext y
    simp only [Set.mem_ofPred_eq, Set.mem_union]
    constructor
    · intro h
      rcases pi_cases (S := S) y with h0 | h1
      · exact Or.inl ⟨h0, h⟩
      · exact Or.inr ⟨h1, h⟩
    · rintro (h | h) <;> exact h.2
  rw [hunion, Set.ncard_union_eq hdisj hfin0 hfin1, even_pre_ncard hL, odd_pre_ncard hL]

/-- Coherence reduces every level to a lower one. -/
lemma red_lam (hL : IsLabeling S eps K lam) (k : ℕ) (hk : ((k + 1 : ℕ) : ℕ∞) ≤ K) (y : X) :
    red (Nat.le_succ k) (lam (k + 1) y) = lam k y := by
  rcases Nat.eq_zero_or_pos k with rfl | hk0
  · have : Subsingleton (ZMod (3 ^ 0)) := ZMod.subsingleton_iff.2 (pow_zero 3)
    exact Subsingleton.elim _ _
  · exact hL.coherent k hk0 hk y

lemma red_lam_one (hL : IsLabeling S eps K lam) (k : ℕ) (hk : ((k + 1 : ℕ) : ℕ∞) ≤ K)
    (y : X) : red (Nat.succ_le_succ (Nat.zero_le k)) (lam (k + 1) y) = lam 1 y := by
  induction k with
  | zero => exact red_self _ _
  | succ k ih =>
    have hk' : ((k + 1 : ℕ) : ℕ∞) ≤ K :=
      le_trans (by exact_mod_cast Nat.le_succ (k + 1)) hk
    have h1 := red_lam hL (k + 1) hk y
    have h2 := ih hk'
    rw [← h2, ← h1, red_red]

/-- Level drop. -/
lemma level_drop (hL : IsLabeling S eps K lam) (k : ℕ) (hk : ((k + 1 : ℕ) : ℕ∞) ≤ K)
    (x y : X) (hy : S.pi y = 1) (hT : S.T y = x) :
    (∃ q : ZMod (3 ^ (k + 1)), 2 * lam (k + 1) x - (eps : ZMod (3 ^ (k + 1))) = 3 * q) ∧
      ∀ q : ZMod (3 ^ (k + 1)),
        2 * lam (k + 1) x - (eps : ZMod (3 ^ (k + 1))) = 3 * q →
          red (Nat.le_succ k) q = lam k y := by
  have htr := (hL.transport (k + 1) (Nat.succ_pos k) hk).2 y hy
  rw [hT] at htr
  have hq : 2 * lam (k + 1) x - (eps : ZMod (3 ^ (k + 1))) = 3 * lam (k + 1) y := by
    rw [htr]; ring
  refine ⟨⟨lam (k + 1) y, hq⟩, fun q hq' => ?_⟩
  have h3 : 3 * (q - lam (k + 1) y) = 0 := by
    rw [mul_sub, ← hq', hq, sub_self]
  have := red_eq_zero_of k _ h3
  rw [map_sub, sub_eq_zero, red_lam hL k hk] at this
  exact this

/-- The gauge lemma. -/
lemma gauge (hL : IsLabeling S eps K lam) (c : ℤ) (hc : ¬ (3 : ℤ) ∣ c) :
    IsLabeling S (c * eps) K (fun k x => (c : ZMod (3 ^ k)) * lam k x) := by
  obtain ⟨h1, hcoh, hev, htr, hodd⟩ := hL
  refine ⟨h1, ?_, hev, ?_, ?_⟩
  · intro k hk hkK x
    simp only [map_mul, map_intCast]
    rw [hcoh k hk hkK x]
  · intro k hk hkK
    obtain ⟨he, ho⟩ := htr k hk hkK
    refine ⟨fun y hy => ?_, fun y hy => ?_⟩
    · show (c : ZMod (3 ^ k)) * lam k y = 2 * ((c : ZMod (3 ^ k)) * lam k (S.T y))
      rw [he y hy]; ring
    · have := ho y hy
      show 2 * ((c : ZMod (3 ^ k)) * lam k (S.T y)) =
        3 * ((c : ZMod (3 ^ k)) * lam k y) + ((c * eps : ℤ) : ZMod (3 ^ k))
      push_cast
      linear_combination (c : ZMod (3 ^ k)) * this
  · intro x
    obtain ⟨hiff, huniq⟩ := hodd x
    refine ⟨?_, huniq⟩
    have hm : ((c * eps : ℤ) : ZMod (3 ^ 1)) = (c : ZMod (3 ^ 1)) * eps := Int.cast_mul _ _
    show ((∃ y : X, S.pi y = 1 ∧ S.T y = x) ↔
      (c : ZMod (3 ^ 1)) * lam 1 x = 2 * ((c * eps : ℤ) : ZMod (3 ^ 1)))
    rw [hiff, hm]
    constructor
    · intro h
      rw [h]; ring
    · intro h
      have hsq := sq_one c hc
      calc lam 1 x = ((c : ZMod (3 ^ 1)) * c) * lam 1 x := by rw [hsq, one_mul]
        _ = (c : ZMod (3 ^ 1)) * (c * lam 1 x) := by ring
        _ = (c : ZMod (3 ^ 1)) * c * (2 * eps) := by rw [h]; ring
        _ = 2 * eps := by rw [hsq, one_mul]

end Package

section Size

variable {X : Type} (S : ParitySystem X)

lemma sTilde_pos (z : X) : 0 ≤ sTilde S z := by
  unfold sTilde
  have := S.C1_ge
  positivity

lemma lipschitz (y : X) : sTilde S y ≤ 2 * sTilde S (S.T y) := by
  unfold sTilde
  have hC := S.C1_ge
  have hs : (0 : ℝ) ≤ S.s (S.T y) := Nat.cast_nonneg _
  rcases pi_cases (S := S) y with h | h
  · have := S.ax2_even y h
    rw [abs_le] at this
    linarith [this.1, this.2]
  · have := S.ax2_odd y h
    rw [abs_le] at this
    linarith [this.1, this.2]

lemma odd_window (y : X) (h : S.pi y = 1) :
    (S.s y : ℝ) ≤ 2 / 3 * ((S.s (S.T y) : ℝ) + S.C1) := by
  have := S.ax2_odd y h
  rw [abs_le] at this
  linarith [this.1, this.2]

lemma anc_finite (u0 : X) (k : ℕ) (lam : Labels X) (a : ZMod (3 ^ k)) (x : ℝ) :
    {z : X | z ∈ ancestors S.T u0 ∧ lam k z = a ∧ sTilde S z ≤ x}.Finite := by
  apply (count_finite S ⌈x⌉₊).subset
  intro z hz
  have h := hz.2.2
  unfold sTilde at h
  have hC := S.C1_ge
  show S.s z ≤ ⌈x⌉₊
  have : (S.s z : ℝ) ≤ (⌈x⌉₊ : ℝ) := by
    have := Nat.le_ceil x
    linarith
  exact_mod_cast this

lemma ncard_le_of_pre {A B : Set X} (hB : B.Finite) (H : ∀ a ∈ A, ∃ b ∈ B, S.T b = a) :
    A.ncard ≤ B.ncard := by
  classical
  let f : X → X := fun a => if h : a ∈ A then (H a h).choose else a
  have hf : ∀ a (ha : a ∈ A), f a = (H a ha).choose := fun a ha => by simp [f, ha]
  apply Set.ncard_le_ncard_of_injOn f _ _ hB
  · intro a ha
    rw [hf a ha]
    exact (H a ha).choose_spec.1
  · intro a ha a' ha' hfa
    have h1 : S.T (f a) = a := by rw [hf a ha]; exact (H a ha).choose_spec.2
    have h2 : S.T (f a') = a' := by rw [hf a' ha']; exact (H a' ha').choose_spec.2
    rw [← h1, ← h2, hfa]

end Size

section Diff

variable {X : Type} {S : ParitySystem X} {eps : ℤ} {K : ℕ∞} {lam : Labels X}

lemma anc_step {u0 z y : X} (hz : z ∈ ancestors S.T u0) (hy : S.T y = z) :
    y ∈ ancestors S.T u0 := by
  obtain ⟨m, hm⟩ := hz
  exact ⟨m + 1, by rw [Function.iterate_succ_apply, hy]; exact hm⟩

lemma diff_D1 (hL : IsLabeling S eps K lam) (u0 : X) (k : ℕ) (hk1 : 1 ≤ k)
    (hkK : (k : ℕ∞) ≤ K) (a : ZMod (3 ^ k)) (x : ℝ) :
    ancCount S lam u0 k a x ≤ ancCount S lam u0 k (2 * a) (2 * x) := by
  unfold ancCount
  apply ncard_le_of_pre S (anc_finite S u0 k lam _ _)
  intro z hz
  obtain ⟨y, hy0, hyT⟩ := (hL.evenComplete z).exists
  refine ⟨y, ⟨anc_step hz.1 hyT, ?_, ?_⟩, hyT⟩
  · rw [(hL.transport k hk1 hkK).1 y hy0, hyT, hz.2.1]
  · have h1 := lipschitz S y
    rw [hyT] at h1
    have h2 := hz.2.2
    linarith

lemma diff_D2 (hL : IsLabeling S eps K lam) (u0 : X) (k : ℕ) (hk : ((k + 1 : ℕ) : ℕ∞) ≤ K)
    (a : ZMod (3 ^ (k + 1)))
    (ha : red (Nat.succ_le_succ (Nat.zero_le k)) a = 2 * (eps : ZMod (3 ^ 1)))
    (q : ZMod (3 ^ (k + 1))) (hq : 2 * a - (eps : ZMod (3 ^ (k + 1))) = 3 * q) (x : ℝ) :
    ancCount S lam u0 (k + 1) a x ≤
      ancCount S lam u0 k (red (Nat.le_succ k) q) (2 / 3 * x + 2 * S.C1) := by
  unfold ancCount
  apply ncard_le_of_pre S (anc_finite S u0 k lam _ _)
  intro z hz
  have hen : lam 1 z = 2 * (eps : ZMod (3 ^ 1)) := by
    rw [← red_lam_one hL k hk z, hz.2.1]; exact ha
  obtain ⟨y, hy1, hyT⟩ := ((hL.oddLaw z).1).2 hen
  refine ⟨y, ⟨anc_step hz.1 hyT, ?_, ?_⟩, hyT⟩
  · have hq' : 2 * lam (k + 1) z - (eps : ZMod (3 ^ (k + 1))) = 3 * q := by
      rw [hz.2.1]; exact hq
    exact ((level_drop hL k hk z y hy1 hyT).2 q hq').symm
  · have h1 := odd_window S y hy1
    rw [hyT] at h1
    have h2 := hz.2.2
    unfold sTilde at h2 ⊢
    have hC := S.C1_ge
    linarith

lemma diff_sum (hL : IsLabeling S eps K lam) (u0 : X) (k : ℕ) (hk : ((k + 1 : ℕ) : ℕ∞) ≤ K)
    (c : ZMod (3 ^ k)) (y : ℝ) :
    ancCount S lam u0 k c y =
      ∑ b ∈ Finset.univ.filter (fun b : ZMod (3 ^ (k + 1)) => red (Nat.le_succ k) b = c),
        ancCount S lam u0 (k + 1) b y := by
  classical
  set A : Set X := {z : X | z ∈ ancestors S.T u0 ∧ lam k z = c ∧ sTilde S z ≤ y} with hA
  have hAfin : A.Finite := anc_finite S u0 k lam c y
  have hAsub : ∀ b : ZMod (3 ^ (k + 1)),
      {z : X | z ∈ ancestors S.T u0 ∧ lam (k + 1) z = b ∧ sTilde S z ≤ y}.Finite :=
    fun b => anc_finite S u0 (k + 1) lam b y
  have hcard : ∀ b : ZMod (3 ^ (k + 1)), red (Nat.le_succ k) b = c →
      ancCount S lam u0 (k + 1) b y =
        (hAfin.toFinset.filter (fun z => lam (k + 1) z = b)).card := by
    intro b hb
    unfold ancCount
    rw [Set.ncard_eq_toFinset_card _ (hAsub b)]
    congr 1
    ext z
    simp only [Set.Finite.mem_toFinset, Finset.mem_filter, hA, Set.mem_ofPred_eq]
    constructor
    · rintro ⟨h1, h2, h3⟩
      refine ⟨⟨h1, ?_, h3⟩, h2⟩
      rw [← red_lam hL k hk z, h2]; exact hb
    · rintro ⟨⟨h1, _, h3⟩, h2⟩
      exact ⟨h1, h2, h3⟩
  unfold ancCount
  rw [Set.ncard_eq_toFinset_card A hAfin]
  rw [Finset.card_eq_sum_card_fiberwise (f := fun z => lam (k + 1) z)
    (t := Finset.univ.filter (fun b : ZMod (3 ^ (k + 1)) => red (Nat.le_succ k) b = c))]
  · apply Finset.sum_congr rfl
    intro b hb
    rw [Finset.mem_filter] at hb
    exact (hcard b hb.2).symm
  · intro z hz
    have hz' : z ∈ A := by simpa using hz
    simp only [Finset.coe_filter, Finset.mem_univ, true_and, Set.mem_ofPred_eq]
    rw [red_lam hL k hk z]
    exact hz'.2.1

end Diff

section Diff3

variable {X : Type} {S : ParitySystem X} {eps : ℤ} {K : ℕ∞} {lam : Labels X}

lemma exists_q (k : ℕ) (a : ZMod (3 ^ (k + 1)))
    (ha : red (Nat.succ_le_succ (Nat.zero_le k)) a = 2 * (eps : ZMod (3 ^ 1))) :
    ∃ q : ZMod (3 ^ (k + 1)), 2 * a - (eps : ZMod (3 ^ (k + 1))) = 3 * q := by
  have h0 : red (Nat.succ_le_succ (Nat.zero_le k)) (2 * a - (eps : ZMod (3 ^ (k + 1)))) = 0 := by
    rw [map_sub, map_mul, map_ofNat, map_intCast, ha]
    have : (2 : ZMod (3 ^ 1)) * (2 * eps) - eps = 3 * eps := by ring
    rw [this, three_eq_zero, zero_mul]
  obtain ⟨q, hq⟩ := exists_three_mul k _ h0
  exact ⟨q, hq⟩

lemma diff_D3 (hL : IsLabeling S eps K lam) (A B : Set X) (hA : A.Finite) (hB : B.Finite)
    (hen : ∀ x ∈ B, lam 1 x = 2 * (eps : ZMod (3 ^ 1))) :
    Disjoint (evenImage S A) (oddImage S B) ∧
      (evenImage S A ∪ oddImage S B).ncard = A.ncard + B.ncard := by
  have hdisj : Disjoint (evenImage S A) (oddImage S B) := by
    rw [Set.disjoint_left]
    intro y h0 h1
    have h0' : S.pi y = 0 := h0.1
    have h1' : S.pi y = 1 := h1.1
    rw [h0'] at h1'
    exact absurd h1' (by decide)
  have hEinj : Set.InjOn S.T (evenImage S A) := by
    intro y hy y' hy' h
    obtain ⟨z, _, hz⟩ := hL.evenComplete (S.T y)
    rw [hz y ⟨hy.1, rfl⟩, hz y' ⟨hy'.1, h.symm⟩]
  have hOinj : Set.InjOn S.T (oddImage S B) := by
    intro y hy y' hy' h
    exact ((hL.oddLaw (S.T y)).2) y y' hy.1 rfl hy'.1 h.symm
  have hEfin : (evenImage S A).Finite := Set.Finite.of_injOn (fun y hy => hy.2) hEinj hA
  have hOfin : (oddImage S B).Finite := Set.Finite.of_injOn (fun y hy => hy.2) hOinj hB
  have hEc : (evenImage S A).ncard = A.ncard := by
    apply Set.ncard_congr (fun y _ => S.T y)
    · intro y hy; exact hy.2
    · intro y y' hy hy' h; exact hEinj hy hy' h
    · intro a ha
      obtain ⟨y, hy0, hyT⟩ := (hL.evenComplete a).exists
      exact ⟨y, ⟨hy0, by rw [hyT]; exact ha⟩, hyT⟩
  have hOc : (oddImage S B).ncard = B.ncard := by
    apply Set.ncard_congr (fun y _ => S.T y)
    · intro y hy; exact hy.2
    · intro y y' hy hy' h; exact hOinj hy hy' h
    · intro a ha
      obtain ⟨y, hy1, hyT⟩ := ((hL.oddLaw a).1).2 (hen a ha)
      exact ⟨y, ⟨hy1, by rw [hyT]; exact ha⟩, hyT⟩
  refine ⟨hdisj, ?_⟩
  rw [Set.ncard_union_eq hdisj hEfin hOfin, hEc, hOc]

lemma part_package (eps : ℤ) (K : ℕ∞) (lam : Labels X) (hL : IsLabeling S eps K lam) :
    (∀ x : X,
      {y : X | S.pi y = 0 ∧ S.T y = x}.ncard = 1 ∧
      {y : X | S.pi y = 1 ∧ S.T y = x}.ncard =
        (if lam 1 x = 2 * (eps : ZMod (3 ^ 1)) then 1 else 0) ∧
      {y : X | S.T y = x}.ncard =
        1 + (if lam 1 x = 2 * (eps : ZMod (3 ^ 1)) then 1 else 0)) :=
  fun x => ⟨even_pre_ncard hL x, odd_pre_ncard hL x, pre_ncard hL x⟩

end Diff3

section Arith

variable {j : ℕ} {b : ZMod (2 ^ j) → ℤ} {S : ParitySystem ↥pointSet}

lemma sys_pi_zero (hS : IsSystemOf pointSet j b S) (y : ↥pointSet) :
    S.pi y = 0 ↔ (y : ℕ) % 2 = 0 := by
  have h := hS.2.2 y
  constructor
  · intro h0
    rw [h0] at h
    simpa using h.symm
  · intro h0
    apply Fin.ext
    rw [h]
    simpa using h0

lemma sys_pi_one (hS : IsSystemOf pointSet j b S) (y : ↥pointSet) :
    S.pi y = 1 ↔ (y : ℕ) % 2 = 1 := by
  have h := hS.2.2 y
  constructor
  · intro h0
    rw [h0] at h
    simpa using h.symm
  · intro h0
    apply Fin.ext
    rw [h]
    simpa using h0

lemma sys_T_val (hL : LevelM j b) (hS : IsSystemOf pointSet j b S) (y : ↥pointSet) :
    (((S.T y : ↥pointSet) : ℕ) : ℤ) = stepZ j b ((y : ℕ) : ℤ) := by
  have h1 := hS.1 y
  have h2 : 1 ≤ stepZ j b ((y : ℕ) : ℤ) := hL.2.2.1 y y.2
  rw [h1]
  unfold Tb
  omega

lemma sys_T_even (hL : LevelM j b) (hS : IsSystemOf pointSet j b S) (y : ↥pointSet)
    (h : (y : ℕ) % 2 = 0) : (S.T y : ℕ) = (y : ℕ) / 2 := by
  have := sys_T_val hL hS y
  rw [stepZ_even _ (by omega)] at this
  omega

lemma sys_T_odd (hL : LevelM j b) (hS : IsSystemOf pointSet j b S) (y : ↥pointSet)
    (h : (y : ℕ) % 2 = 1) :
    2 * (((S.T y : ↥pointSet) : ℕ) : ℤ) = 3 * ((y : ℕ) : ℤ) + b (((y : ℕ) : ℤ) : ZMod (2 ^ j)) := by
  have := sys_T_val hL hS y
  have h2 := two_mul_stepZ hL.1 hL.2.1 (j := j) (b := b) ((y : ℕ) : ℤ)
  simp only [show ¬ (((y : ℕ) : ℤ) % 2 = 0) by omega, ↓reduceIte] at h2
  rw [this]; exact h2

lemma sys_even_pre (hL : LevelM j b) (hS : IsSystemOf pointSet j b S) (x y : ↥pointSet) :
    (S.pi y = 0 ∧ S.T y = x) ↔ (y : ℕ) = 2 * (x : ℕ) := by
  rw [sys_pi_zero hS]
  constructor
  · rintro ⟨h0, hT⟩
    have := sys_T_even hL hS y h0
    rw [hT] at this
    omega
  · intro h
    refine ⟨by omega, Subtype.ext ?_⟩
    rw [sys_T_even hL hS y (by omega)]
    omega

lemma sys_evenComplete (hL : LevelM j b) (hS : IsSystemOf pointSet j b S) : EvenComplete S := by
  intro x
  have hx1 : 1 ≤ (x : ℕ) := x.2
  have hy0 : 1 ≤ 2 * (x : ℕ) := by omega
  refine ⟨⟨2 * (x : ℕ), hy0⟩, (sys_even_pre hL hS x ⟨2 * (x : ℕ), hy0⟩).2 rfl, ?_⟩
  intro y hy
  apply Subtype.ext
  exact (sys_even_pre hL hS x y).1 hy

lemma sys_odd_pre (hL : LevelM j b) (hS : IsSystemOf pointSet j b S) (x y : ↥pointSet) :
    (S.pi y = 1 ∧ S.T y = x) ↔
      ((y : ℕ) % 2 = 1 ∧
        3 * ((y : ℕ) : ℤ) + b (((y : ℕ) : ℤ) : ZMod (2 ^ j)) = 2 * ((x : ℕ) : ℤ)) := by
  rw [sys_pi_one hS]
  constructor
  · rintro ⟨h1, hT⟩
    have := sys_T_odd hL hS y h1
    rw [hT] at this
    exact ⟨h1, by omega⟩
  · rintro ⟨h1, h2⟩
    refine ⟨h1, Subtype.ext ?_⟩
    have := sys_T_odd hL hS y h1
    omega

/-- At most one odd-type preimage. -/
lemma sys_odd_unique (hL : LevelM j b) (hS : IsSystemOf pointSet j b S)
    (x y y' : ↥pointSet) (hy : S.pi y = 1) (hT : S.T y = x) (hy' : S.pi y' = 1)
    (hT' : S.T y' = x) : y = y' := by
  have h1 := (sys_pi_one hS y).1 hy
  have h1' := (sys_pi_one hS y').1 hy'
  have hv := sys_T_val hL hS y
  have hv' := sys_T_val hL hS y'
  rw [hT] at hv
  rw [hT'] at hv'
  have heq : stepZ j b ((y : ℕ) : ℤ) = stepZ j b ((y' : ℕ) : ℤ) := by rw [← hv, ← hv']
  set e : ℕ := max j (max (y : ℕ) (y' : ℕ)) with he
  have hje : j ≤ e := le_max_left _ _
  have hy1 : (y : ℕ) < 2 ^ (e + 1) := by
    have : (y : ℕ) < 2 ^ (y : ℕ) := Nat.lt_two_pow_self
    have h2 : (y : ℕ) ≤ e := le_trans (le_max_left _ _) (le_max_right _ _)
    calc (y : ℕ) < 2 ^ (y : ℕ) := this
      _ ≤ 2 ^ (e + 1) := Nat.pow_le_pow_right (by norm_num) (by omega)
  have hy2 : (y' : ℕ) < 2 ^ (e + 1) := by
    have : (y' : ℕ) < 2 ^ (y' : ℕ) := Nat.lt_two_pow_self
    have h2 : (y' : ℕ) ≤ e := le_trans (le_max_right _ _) (le_max_right _ _)
    calc (y' : ℕ) < 2 ^ (y' : ℕ) := this
      _ ≤ 2 ^ (e + 1) := Nat.pow_le_pow_right (by norm_num) (by omega)
  have := stepZ_inj hL.1 hL.2.1 hL.2.2.2 hje hy1 hy2 (by omega) (by rw [heq])
  exact Subtype.ext this

end Arith

section Natural

variable {j : ℕ} {b : ZMod (2 ^ j) → ℤ} {S : ParitySystem ↥pointSet}

lemma nat_coherent (K : ℕ∞) : Coherent K natLam := by
  intro k _ _ x
  exact map_natCast (red (Nat.le_succ k)) (x : ℕ)

lemma nat_transport (hL : LevelM j b) (hS : IsSystemOf pointSet j b S) (eps : ℤ) (K : ℕ∞)
    (hbk : ∀ r : ZMod (2 ^ j), r.val % 2 = 1 → ∀ k : ℕ, 1 ≤ k → (k : ℕ∞) ≤ K →
      ((b r : ℤ) : ZMod (3 ^ k)) = (eps : ZMod (3 ^ k))) :
    Transport S eps K natLam := by
  intro k hk hkK
  refine ⟨fun y hy => ?_, fun y hy => ?_⟩
  · have h0 := (sys_pi_zero hS y).1 hy
    have h1 := sys_T_even hL hS y h0
    have h2 : (y : ℕ) = 2 * (S.T y : ℕ) := by omega
    have h3 := congrArg (Nat.cast : ℕ → ZMod (3 ^ k)) h2
    push_cast at h3
    exact h3
  · have h1 := (sys_pi_one hS y).1 hy
    have h2 := sys_T_odd hL hS y h1
    have h3 := congrArg (Int.cast : ℤ → ZMod (3 ^ k)) h2
    have hr := val_cast_mod_two hL.1 (y : ℕ)
    have hr' : (((y : ℕ) : ZMod (2 ^ j))).val % 2 = 1 := by
      rw [hr]; omega
    have h4 := hbk _ hr' k hk hkK
    push_cast at h3
    show 2 * ((((S.T y : ↥pointSet) : ℕ)) : ZMod (3 ^ k)) =
      3 * (((y : ℕ)) : ZMod (3 ^ k)) + (eps : ZMod (3 ^ k))
    rw [← h4]
    exact h3

lemma natLam_one_iff (x : ↥pointSet) (e : ℤ) :
    natLam 1 x = 2 * (e : ZMod (3 ^ 1)) ↔ (((x : ℕ) : ℤ) ≡ 2 * e [ZMOD 3]) := by
  have h : natLam 1 x = (((x : ℕ) : ℤ) : ZMod (3 ^ 1)) := by
    unfold natLam; simp
  have h2 : 2 * (e : ZMod (3 ^ 1)) = ((2 * e : ℤ) : ZMod (3 ^ 1)) := by push_cast; ring
  rw [h, h2, ZMod.intCast_eq_intCast_iff]
  simp

end Natural

section One

variable {b : ℤ} {S : ParitySystem ↥pointSet}

lemma odd_b1 (hL : LevelM 1 (fun _ => b)) : b % 2 = 1 := by
  have := hL.2.1 ((1 : ℕ) : ZMod (2 ^ 1)) (by decide)
  obtain ⟨c, hc⟩ := this
  have hc' : b = 2 * c + 1 := hc
  omega

lemma ge_b1 (hL : LevelM 1 (fun _ => b)) : -1 ≤ b := by
  have h := hL.2.2.1 1 le_rfl
  simp [stepZ] at h
  omega

lemma j1_pre_iff (hL : LevelM 1 (fun _ => b)) (hS : IsSystemOf pointSet 1 (fun _ => b) S)
    (x : ↥pointSet) :
    (∃ y : ↥pointSet, S.pi y = 1 ∧ S.T y = x) ↔
      ((((x : ℕ) : ℤ) ≡ 2 * b [ZMOD 3]) ∧ b + 3 ≤ 2 * ((x : ℕ) : ℤ)) := by
  constructor
  · rintro ⟨y, hy⟩
    obtain ⟨h1, h2⟩ := (sys_odd_pre hL hS x y).1 hy
    have hy1 : 1 ≤ (y : ℕ) := y.2
    have h2' : 3 * ((y : ℕ) : ℤ) + b = 2 * ((x : ℕ) : ℤ) := h2
    unfold Int.ModEq
    constructor <;> omega
  · rintro ⟨h1, h2⟩
    unfold Int.ModEq at h1
    have hb := odd_b1 hL
    obtain ⟨n, hn⟩ : ∃ n : ℕ, (n : ℤ) = (2 * ((x : ℕ) : ℤ) - b) / 3 := ⟨_, Int.toNat_of_nonneg (by omega)⟩
    have hy3 : 3 * (n : ℤ) = 2 * ((x : ℕ) : ℤ) - b := by omega
    have hn1 : 1 ≤ n := by omega
    refine ⟨⟨n, hn1⟩, ?_⟩
    rw [sys_odd_pre hL hS]
    refine ⟨by show n % 2 = 1; omega, ?_⟩
    show 3 * (n : ℤ) + b = _
    omega

lemma oddLaw_j1 (hL : LevelM 1 (fun _ => b)) (hS : IsSystemOf pointSet 1 (fun _ => b) S)
    (h3 : ¬ (3 : ℤ) ∣ b) :
    OddLaw S b natLam ↔ b = 1 ∨ b = -1 := by
  have hb := odd_b1 hL
  have hb1 := ge_b1 hL
  constructor
  · intro hO
    by_contra hne
    have hne1 : b ≠ 1 := fun h => hne (Or.inl h)
    have hne2 : b ≠ -1 := fun h => hne (Or.inr h)
    obtain ⟨x0, hx0, hx0', hx0''⟩ : ∃ x0 : ℕ, 1 ≤ x0 ∧ x0 ≤ 2 ∧ (x0 : ℤ) ≡ 2 * b [ZMOD 3] := by
      unfold Int.ModEq
      by_cases hc : (2 * b) % 3 = 1
      · exact ⟨1, le_rfl, by norm_num, by omega⟩
      · exact ⟨2, by norm_num, le_rfl, by omega⟩
    have hmem : 1 ≤ x0 := hx0
    have := ((hO ⟨x0, hmem⟩).1.2 ((natLam_one_iff ⟨x0, hmem⟩ b).2 hx0''))
    have h2 := ((j1_pre_iff hL hS ⟨x0, hmem⟩).1 this).2
    have h4 : (((⟨x0, hmem⟩ : ↥pointSet) : ℕ) : ℤ) = (x0 : ℤ) := rfl
    rw [h4] at h2
    omega
  · intro h x
    refine ⟨?_, fun y y' hy hT hy' hT' => sys_odd_unique hL hS x y y' hy hT hy' hT'⟩
    rw [natLam_one_iff, j1_pre_iff hL hS]
    have hx : 1 ≤ (x : ℕ) := x.2
    constructor
    · exact fun h' => h'.1
    · intro h'
      refine ⟨h', ?_⟩
      unfold Int.ModEq at h'
      rcases h with rfl | rfl <;> omega

end One

section Refute

variable {b : ℤ} {S : ParitySystem ↥pointSet}

/-- Lemma C: for `3 ∣ b` no labeling satisfies `BX(eps, 1)`. -/
lemma no_labeling_of_dvd (hL : LevelM 1 (fun _ => b)) (hS : IsSystemOf pointSet 1 (fun _ => b) S)
    (h3 : (3 : ℤ) ∣ b) (eps : ℤ) (heps : ¬ (3 : ℤ) ∣ eps) (lam : Labels ↥pointSet) :
    ¬ IsLabeling S eps 1 lam := by
  intro hlab
  have hb := odd_b1 hL
  have hb1 := ge_b1 hL
  have hb3 : 3 ≤ b := by omega
  obtain ⟨n0, hn0⟩ : ∃ n0 : ℕ, (n0 : ℤ) = b + 3 := ⟨_, Int.toNat_of_nonneg (by omega)⟩
  have hn1 : 1 ≤ n0 := by omega
  let x0 : ↥pointSet := ⟨n0, hn1⟩
  obtain ⟨y, hy0, hyT⟩ := (hlab.evenComplete x0).exists
  have hy : (y : ℕ) = 2 * n0 := (sys_even_pre hL hS x0 y).1 ⟨hy0, hyT⟩
  have hen0 : lam 1 x0 = 2 * (eps : ZMod (3 ^ 1)) := by
    rw [← (hlab.oddLaw x0).1]
    rw [j1_pre_iff hL hS]
    have : ((x0 : ℕ) : ℤ) = b + 3 := hn0
    refine ⟨?_, by omega⟩
    unfold Int.ModEq
    omega
  have hen1 : lam 1 y = 2 * (eps : ZMod (3 ^ 1)) := by
    rw [← (hlab.oddLaw y).1]
    rw [j1_pre_iff hL hS]
    have : ((y : ℕ) : ℤ) = 2 * (b + 3) := by rw [hy]; push_cast; rw [hn0]
    refine ⟨?_, by omega⟩
    unfold Int.ModEq
    omega
  have htr := (hlab.transport 1 le_rfl (by simp)).1 y hy0
  rw [hyT, hen0, hen1] at htr
  have h4 : ((2 * eps : ℤ) : ZMod (3 ^ 1)) = ((2 * (2 * eps) : ℤ) : ZMod (3 ^ 1)) := by
    push_cast; exact htr
  rw [ZMod.intCast_eq_intCast_iff] at h4
  have h5 : (2 * eps) ≡ 2 * (2 * eps) [ZMOD 3] := by simpa using h4
  unfold Int.ModEq at h5
  omega

end Refute

section Mixing

lemma mix_levelM : LevelM 2 mixOffset := by
  refine ⟨by norm_num, ?_, ?_, ?_⟩
  · intro r hr
    unfold mixOffset
    split_ifs
    · exact ⟨2, by norm_num⟩
    · exact ⟨0, by norm_num⟩
  · intro n hn
    have hb : 1 ≤ mixOffset ((n : ℤ) : ZMod (2 ^ 2)) := by
      unfold mixOffset; split_ifs <;> norm_num
    unfold stepZ
    split_ifs with h
    · omega
    · omega
  · intro _ r r' hr hr' _ _ h
    have hr8 : r < 8 := by simpa using hr
    have hr8' : r' < 8 := by simpa using hr'
    interval_cases r <;> interval_cases r' <;> first | rfl | (exfalso; revert h; decide +kernel) | omega

variable {S : ParitySystem ↥pointSet}

lemma mix_pre (hS : IsSystemOf pointSet 2 mixOffset S) :
    (∀ x : ↥pointSet, (x : ℕ) = 4 →
      ∃ y : ↥pointSet, S.pi y = 1 ∧ S.T y = x ∧ (y : ℕ) = 1) ∧
    (∀ x : ↥pointSet, (x : ℕ) = 5 →
      ∃ y : ↥pointSet, S.pi y = 1 ∧ S.T y = x ∧ (y : ℕ) = 3) := by
  have hT1 : (((S.T ⟨1, (by norm_num : 1 ≤ 1)⟩ : ↥pointSet) : ℕ)) = 4 := by
    rw [hS.1]; decide +kernel
  have hT3 : (((S.T ⟨3, (by norm_num : 1 ≤ 3)⟩ : ↥pointSet) : ℕ)) = 5 := by
    rw [hS.1]; decide +kernel
  refine ⟨fun x hx => ⟨⟨1, (by norm_num : 1 ≤ 1)⟩, (sys_pi_one hS _).2 rfl, Subtype.ext (by rw [hT1, hx]), rfl⟩,
    fun x hx => ⟨⟨3, (by norm_num : 1 ≤ 3)⟩, (sys_pi_one hS _).2 rfl, Subtype.ext (by rw [hT3, hx]), rfl⟩⟩

lemma mix_not_oddLaw (hS : IsSystemOf pointSet 2 mixOffset S) (eps : ℤ) :
    ¬ OddLaw S eps natLam := by
  intro hO
  obtain ⟨h4, h5⟩ := mix_pre hS
  have e4 := ((hO ⟨4, (by norm_num : 1 ≤ 4)⟩).1.1 (by obtain ⟨y, hy⟩ := h4 ⟨4, (by norm_num : 1 ≤ 4)⟩ rfl; exact ⟨y, hy.1, hy.2.1⟩))
  have e5 := ((hO ⟨5, (by norm_num : 1 ≤ 5)⟩).1.1 (by obtain ⟨y, hy⟩ := h5 ⟨5, (by norm_num : 1 ≤ 5)⟩ rfl; exact ⟨y, hy.1, hy.2.1⟩))
  have : natLam 1 ⟨4, (by norm_num : 1 ≤ 4)⟩ = natLam 1 ⟨5, (by norm_num : 1 ≤ 5)⟩ := by rw [e4, e5]
  unfold natLam at this
  revert this
  decide

end Mixing

section Converse

variable {j : ℕ} {b : ZMod (2 ^ j) → ℤ} {S : ParitySystem ↥pointSet}

lemma card_odd_range (M : ℕ) :
    ((Finset.range (2 * M)).filter (fun r : ℕ => r % 2 = 1)).card = M := by
  have : (Finset.range (2 * M)).filter (fun r : ℕ => r % 2 = 1) =
      (Finset.range M).image (fun t => 2 * t + 1) := by
    ext r
    simp only [Finset.mem_filter, Finset.mem_range, Finset.mem_image]
    constructor
    · rintro ⟨h1, h2⟩
      exact ⟨r / 2, by omega, by omega⟩
    · rintro ⟨t, ht, rfl⟩
      exact ⟨by omega, by omega⟩
  rw [this, Finset.card_image_of_injective _ (fun a b h => by simp at h; omega)]
  simp

lemma toNat_emod_lt (z : ℤ) (m : ℕ) (hm : 0 < m) : (z % (m : ℤ)).toNat < m := by
  have h1 := Int.emod_nonneg z (by omega : (m : ℤ) ≠ 0)
  have h2 := Int.emod_lt_of_pos z (by omega : (0 : ℤ) < m)
  omega

/-- (Nd) makes the step a bijection from the odd classes mod `2^(j+1)` onto `Z/2^j`. -/
lemma nd_surj (hL : LevelM j b) (x : ℤ) :
    ∃ r : ℕ, r < 2 ^ (j + 1) ∧ r % 2 = 1 ∧ stepZ j b r ≡ x [ZMOD 2 ^ j] := by
  classical
  obtain ⟨M, hMdef⟩ : ∃ M : ℕ, M = 2 ^ j := ⟨_, rfl⟩
  have hM : (M : ℤ) = 2 ^ j := by simp [hMdef]
  have hMpos : 0 < M := by rw [hMdef]; positivity
  let s : Finset ℕ := (Finset.range (2 ^ (j + 1))).filter (fun r : ℕ => r % 2 = 1)
  have hs : s.card = M := by
    have : 2 ^ (j + 1) = 2 * 2 ^ j := pow_succ' 2 j
    simp only [s]
    rw [this, hMdef]
    exact card_odd_range _
  let f : ∀ r ∈ s, ℕ := fun r _ => ((stepZ j b r) % (M : ℤ)).toNat
  have hf : ∀ r (hr : r ∈ s), f r hr ∈ Finset.range M := by
    intro r hr
    simp only [f, Finset.mem_range]
    exact toNat_emod_lt _ _ hMpos
  have hinj : ∀ r r' (hr : r ∈ s) (hr' : r' ∈ s), f r hr = f r' hr' → r = r' := by
    intro r r' hr hr' h
    simp only [s, Finset.mem_filter, Finset.mem_range] at hr hr'
    have h1 := Int.emod_nonneg (stepZ j b r) (by omega : (M : ℤ) ≠ 0)
    have h1' := Int.emod_nonneg (stepZ j b r') (by omega : (M : ℤ) ≠ 0)
    simp only [f] at h
    have h2 : stepZ j b r ≡ stepZ j b r' [ZMOD 2 ^ j] := by
      rw [← hM]
      unfold Int.ModEq; omega
    exact nd_all hL.1 hL.2.1 hL.2.2.2 hr.1 hr'.1 hr.2 hr'.2 h2
  have hsurj := Finset.surj_on_of_inj_on_of_card_le f hf hinj (by rw [Finset.card_range, hs])
  have hxm : (x % (M : ℤ)).toNat ∈ Finset.range M := by
    simp only [Finset.mem_range]
    exact toNat_emod_lt _ _ hMpos
  obtain ⟨r, hr, hfr⟩ := hsurj _ hxm
  simp only [s, Finset.mem_filter, Finset.mem_range] at hr
  refine ⟨r, hr.1, hr.2, ?_⟩
  simp only [f] at hfr
  have h1 := Int.emod_nonneg x (by omega : (M : ℤ) ≠ 0)
  have h1' := Int.emod_nonneg (stepZ j b r) (by omega : (M : ℤ) ≠ 0)
  rw [← hM]
  unfold Int.ModEq
  omega

lemma pre_exists (hL : LevelM j b) (hS : IsSystemOf pointSet j b S) (eps : ℤ)
    (hb3 : ∀ r : ZMod (2 ^ j), r.val % 2 = 1 → (b r) % 3 = eps % 3) (x : ↥pointSet)
    (hx : ((x : ℕ) : ℤ) % 3 = (2 * eps) % 3)
    (hthr : ∀ r : ZMod (2 ^ j), r.val % 2 = 1 → b r + 3 ≤ 2 * ((x : ℕ) : ℤ)) :
    ∃ y : ↥pointSet, S.pi y = 1 ∧ S.T y = x := by
  obtain ⟨r, hr, hr2, hrx⟩ := nd_surj hL ((x : ℕ) : ℤ)
  set β : ℤ := b ((r : ℤ) : ZMod (2 ^ j)) with hβ
  have hrv : (((r : ℤ) : ZMod (2 ^ j))).val % 2 = 1 := by
    rw [val_cast_int_mod_two hL.1]; omega
  have hβ3 := hb3 _ hrv
  have hβthr := hthr _ hrv
  have hstep : 2 * stepZ j b r = 3 * (r : ℤ) + β := by
    have := two_mul_stepZ hL.1 hL.2.1 (j := j) (b := b) (r : ℤ)
    simp only [show ¬ (((r : ℕ) : ℤ) % 2 = 0) by omega, ↓reduceIte] at this
    exact this
  obtain ⟨n, hn⟩ : ∃ n : ℕ, (n : ℤ) = (2 * ((x : ℕ) : ℤ) - β) / 3 :=
    ⟨_, Int.toNat_of_nonneg (by omega)⟩
  have hy3 : 3 * (n : ℤ) = 2 * ((x : ℕ) : ℤ) - β := by omega
  have hn1 : 1 ≤ n := by omega
  -- n ≡ r mod 2^(j+1)
  have hdiv : (2 : ℤ) ^ (j + 1) ∣ (n - r) * 3 := by
    have h1 := Int.modEq_iff_dvd.1 hrx.symm
    obtain ⟨t, ht⟩ := h1
    refine ⟨-t, ?_⟩
    have hK : (2 : ℤ) ^ (j + 1) = 2 * 2 ^ j := pow_succ' 2 j
    rw [hK]
    have : stepZ j b r - ((x : ℕ) : ℤ) = 2 ^ j * t := ht
    nlinarith
  have hcop : IsCoprime ((2 : ℤ) ^ (j + 1)) 3 :=
    IsCoprime.pow_left (Int.isCoprime_iff_gcd_eq_one.2 (by norm_num))
  have hdiv' := hcop.dvd_of_dvd_mul_right hdiv
  have hmod : (n : ℤ) ≡ r [ZMOD 2 ^ (j + 1)] := Int.modEq_iff_dvd.2 (dvd_sub_comm.1 hdiv')
  have hmodj : (n : ℤ) ≡ r [ZMOD 2 ^ j] := Int.ModEq.of_dvd (pow_dvd_pow 2 (by omega)) hmod
  have hodd : n % 2 = 1 := by
    have h2 : (2 : ℤ) ∣ 2 ^ (j + 1) := dvd_pow_self 2 (by omega)
    have := Int.ModEq.of_dvd h2 hmod
    unfold Int.ModEq at this
    omega
  refine ⟨⟨n, hn1⟩, ?_⟩
  rw [sys_odd_pre hL hS]
  refine ⟨hodd, ?_⟩
  show 3 * (n : ℤ) + b (((n : ℕ) : ℤ) : ZMod (2 ^ j)) = 2 * ((x : ℕ) : ℤ)
  rw [cast_eq_of_modEq hmodj]
  omega

end Converse

section Compliance

lemma levelM_const (b : ℤ) (hb : b % 2 = 1) (hb1 : -1 ≤ b) : LevelM 1 (fun _ => b) := by
  refine ⟨le_rfl, ?_, ?_, fun h => absurd h (by norm_num)⟩
  · intro r _
    exact ⟨b / 2, by show b = 2 * (b / 2) + 1; omega⟩
  · intro n hn
    simp only [stepZ]
    split_ifs with h
    · omega
    · omega

variable {b : ℤ} {S : ParitySystem ↥pointSet}

lemma labeling_pm1 (hL : LevelM 1 (fun _ => b)) (hS : IsSystemOf pointSet 1 (fun _ => b) S)
    (hpm : b = 1 ∨ b = -1) (K : ℕ∞) (hK : 1 ≤ K) : IsLabeling S b K natLam := by
  have h3 : ¬ (3 : ℤ) ∣ b := by rcases hpm with rfl | rfl <;> omega
  exact ⟨hK, nat_coherent K, sys_evenComplete hL hS,
    nat_transport hL hS b K (fun _ _ _ _ _ => rfl), (oddLaw_j1 hL hS h3).2 hpm⟩

lemma bx_pm1 (hL : LevelM 1 (fun _ => b)) (hS : IsSystemOf pointSet 1 (fun _ => b) S)
    (hpm : b = 1 ∨ b = -1) (K : ℕ∞) (hK : 1 ≤ K) (eps : ℤ) (heps : ¬ (3 : ℤ) ∣ eps) :
    BX S eps K := by
  have hlab := labeling_pm1 hL hS hpm K hK
  have hc : ¬ (3 : ℤ) ∣ eps * b := by rcases hpm with rfl | rfl <;> omega
  refine ⟨heps, fun k x => ((eps * b : ℤ) : ZMod (3 ^ k)) * natLam k x, ?_⟩
  have := gauge hlab (eps * b) hc
  rwa [show eps * b * b = eps by rcases hpm with rfl | rfl <;> ring] at this

lemma genuine_part (hL : LevelM 1 (fun _ => (1 : ℤ)))
    (hS : IsSystemOf pointSet 1 (fun _ => (1 : ℤ)) S) :
    (∀ K : ℕ∞, 1 ≤ K → IsLabeling S 1 K natLam ∧
        ∀ eps : ℤ, ¬ (3 : ℤ) ∣ eps → BX S eps K) ∧
      (∀ x : ↥pointSet, (∃ y : ↥pointSet, S.pi y = 1 ∧ S.T y = x) ↔ (x : ℕ) % 3 = 2) ∧
      (∀ x y : ↥pointSet, S.pi y = 1 → S.T y = x → 3 * (y : ℕ) + 1 = 2 * (x : ℕ)) := by
  refine ⟨fun K hK => ⟨labeling_pm1 hL hS (Or.inl rfl) K hK,
      fun eps heps => bx_pm1 hL hS (Or.inl rfl) K hK eps heps⟩, fun x => ?_, fun x y hy hT => ?_⟩
  · rw [j1_pre_iff hL hS]
    have hx : 1 ≤ (x : ℕ) := x.2
    unfold Int.ModEq
    omega
  · have := ((sys_odd_pre hL hS x y).1 ⟨hy, hT⟩).2
    have h' : 3 * ((y : ℕ) : ℤ) + _ = 2 * ((x : ℕ) : ℤ) := this
    omega

lemma minus_part (hL : LevelM 1 (fun _ => (-1 : ℤ)))
    (hS : IsSystemOf pointSet 1 (fun _ => (-1 : ℤ)) S) :
    (∀ K : ℕ∞, 1 ≤ K → IsLabeling S (-1) K natLam ∧
        ∀ eps : ℤ, ¬ (3 : ℤ) ∣ eps → BX S eps K) ∧
      (∀ x : ↥pointSet, (∃ y : ↥pointSet, S.pi y = 1 ∧ S.T y = x) ↔ (x : ℕ) % 3 = 1) ∧
      (∀ x y : ↥pointSet, S.pi y = 1 → S.T y = x → 3 * (y : ℕ) = 2 * (x : ℕ) + 1) := by
  refine ⟨fun K hK => ⟨labeling_pm1 hL hS (Or.inr rfl) K hK,
      fun eps heps => bx_pm1 hL hS (Or.inr rfl) K hK eps heps⟩, fun x => ?_, fun x y hy hT => ?_⟩
  · rw [j1_pre_iff hL hS]
    have hx : 1 ≤ (x : ℕ) := x.2
    unfold Int.ModEq
    omega
  · have := ((sys_odd_pre hL hS x y).1 ⟨hy, hT⟩).2
    have h' : 3 * ((y : ℕ) : ℤ) + _ = 2 * ((x : ℕ) : ℤ) := this
    omega

lemma threshold_part (hL : LevelM 1 (fun _ => b)) (hS : IsSystemOf pointSet 1 (fun _ => b) S)
    (h3 : ¬ (3 : ℤ) ∣ b) :
    (∀ K : ℕ∞, 1 ≤ K →
        Coherent K natLam ∧ EvenComplete S ∧ Transport S b K natLam) ∧
      (∀ x : ↥pointSet, (∃ y : ↥pointSet, S.pi y = 1 ∧ S.T y = x) ↔
        (((x : ℕ) : ℤ) ≡ 2 * b [ZMOD 3] ∧ b + 3 ≤ 2 * ((x : ℕ) : ℤ))) ∧
      (∀ x y : ↥pointSet, S.pi y = 1 → S.T y = x →
        3 * ((y : ℕ) : ℤ) + b = 2 * ((x : ℕ) : ℤ)) ∧
      (OddLaw S b natLam ↔ b = 1 ∨ b = -1) :=
  ⟨fun K _ => ⟨nat_coherent K, sys_evenComplete hL hS,
      nat_transport hL hS b K (fun _ _ _ _ _ => rfl)⟩,
    j1_pre_iff hL hS,
    fun x y hy hT => ((sys_odd_pre hL hS x y).1 ⟨hy, hT⟩).2,
    oddLaw_j1 hL hS h3⟩

end Compliance

section ConverseAssemble

variable {j : ℕ} {b : ZMod (2 ^ j) → ℤ} {S : ParitySystem ↥pointSet}

lemma converse_part (hL : LevelM j b) (eps : ℤ) (K : ℕ∞) (hK : 1 ≤ K)
    (hbk : ∀ r : ZMod (2 ^ j), r.val % 2 = 1 → ∀ k : ℕ, 1 ≤ k → (k : ℕ∞) ≤ K →
      ((b r : ℤ) : ZMod (3 ^ k)) = (eps : ZMod (3 ^ k)))
    (hS : IsSystemOf pointSet j b S) :
    Coherent K natLam ∧ EvenComplete S ∧ Transport S eps K natLam ∧
      (∀ x : ↥pointSet,
        (∀ r : ZMod (2 ^ j), r.val % 2 = 1 → b r + 3 ≤ 2 * ((x : ℕ) : ℤ)) →
        ((∃ y : ↥pointSet, S.pi y = 1 ∧ S.T y = x) ↔
          natLam 1 x = 2 * (eps : ZMod (3 ^ 1)))) ∧
      ∀ x y y' : ↥pointSet, S.pi y = 1 → S.T y = x → S.pi y' = 1 → S.T y' = x →
        y = y' := by
  have hb3 : ∀ r : ZMod (2 ^ j), r.val % 2 = 1 → (b r) % 3 = eps % 3 := by
    intro r hr
    have h := hbk r hr 1 le_rfl (by exact_mod_cast hK)
    rw [ZMod.intCast_eq_intCast_iff] at h
    have h' : b r ≡ eps [ZMOD 3] := by simpa using h
    exact h'
  refine ⟨nat_coherent K, sys_evenComplete hL hS, nat_transport hL hS eps K hbk, ?_,
    fun x y y' hy hT hy' hT' => sys_odd_unique hL hS x y y' hy hT hy' hT'⟩
  intro x hthr
  rw [natLam_one_iff]
  constructor
  · rintro ⟨y, hy⟩
    obtain ⟨h1, h2⟩ := (sys_odd_pre hL hS x y).1 hy
    have hrv : (((y : ℕ) : ZMod (2 ^ j))).val % 2 = 1 := by
      rw [val_cast_mod_two hL.1]; omega
    have := hb3 _ hrv
    have h2' : 3 * ((y : ℕ) : ℤ) + b (((y : ℕ) : ℤ) : ZMod (2 ^ j)) = 2 * ((x : ℕ) : ℤ) := h2
    simp only [Int.cast_natCast] at h2'
    unfold Int.ModEq
    omega
  · intro h
    unfold Int.ModEq at h
    exact pre_exists hL hS eps hb3 x (by omega) hthr

end ConverseAssemble

section Ghost

lemma ghost_no_even (S : ParitySystem PointSpace) (hS : IsAdjoined S dSeq (fun _ => 1))
    (i : ℕ) : ¬ ∃ y : PointSpace, S.pi y = 0 ∧ S.T y = Sum.inr i := by
  rintro ⟨y, h0, hT⟩
  rcases y with n | m
  · rw [hS.1] at hT
    exact absurd hT (by simp [adjT])
  · rw [hS.2.2] at h0
    exact absurd h0 (by simp [adjPi])

lemma ghost_part (S : ParitySystem PointSpace) (hS : IsAdjoined S dSeq (fun _ => 1)) :
    (∀ i : ℕ, ¬ ∃ y : PointSpace, S.pi y = 0 ∧ S.T y = Sum.inr i) ∧
      ¬ EvenComplete S ∧ ∀ (eps : ℤ) (K : ℕ∞), ¬ BX S eps K := by
  have hnev : ¬ EvenComplete S := by
    intro h
    obtain ⟨y, hy, _⟩ := h (Sum.inr 0)
    exact ghost_no_even S hS 0 ⟨y, hy⟩
  exact ⟨ghost_no_even S hS, hnev, fun eps K hB => hnev hB.2.choose_spec.evenComplete⟩

end Ghost

/-- The claim: the backward package BX. -/
theorem claim : statement := by
  unfold statement
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro X S eps K lam _ hL
    refine ⟨fun x => ⟨even_pre_ncard hL x, odd_pre_ncard hL x, pre_ncard hL x⟩,
      fun k _ hkK x y hy hT => level_drop hL k hkK x y hy hT,
      fun c hc => gauge hL c hc, fun u0 => ⟨fun k a x => anc_finite S u0 k lam a x,
        fun k hk c y => diff_sum hL u0 k hk c y,
        fun k hk1 hkK a x _ => diff_D1 hL u0 k hk1 hkK a x,
        fun k hk a ha => ⟨exists_q k a ha, fun q hq x _ => diff_D2 hL u0 k hk a ha q hq x⟩⟩,
      fun A B hA hB hen => diff_D3 hL A B hA hB hen⟩
  · exact enabled_bijection
  · exact lifts_card
  · exact fun X S y => lipschitz S y
  · intro j b hL
    refine ⟨?_, fun S hS => ⟨sys_evenComplete hL hS, fun x y => sys_even_pre hL hS x y,
      fun x y y' hy hT hy' hT' => sys_odd_unique hL hS x y y' hy hT hy' hT'⟩⟩
    obtain ⟨S, hS, _⟩ := Collatz.L33.part_a j b hL
    exact ⟨S, hS⟩
  · have hL : LevelM 1 (fun _ => (1 : ℤ)) := levelM_const 1 (by norm_num) (by norm_num)
    exact ⟨hL, fun S hS => genuine_part hL hS⟩
  · have hL : LevelM 1 (fun _ => (-1 : ℤ)) := levelM_const (-1) (by norm_num) (by norm_num)
    exact ⟨hL, fun S hS => minus_part hL hS⟩
  · exact fun b hL h3 S hS => threshold_part hL hS h3
  · intro b hL h3
    refine ⟨?_, fun S hS eps heps lam => no_labeling_of_dvd hL hS h3 eps heps lam⟩
    obtain ⟨S, hS, _⟩ := Collatz.L33.part_a 1 (fun _ => b) hL
    exact ⟨S, hS⟩
  · exact ⟨mix_levelM, fun S hS => ⟨(mix_pre hS).1, (mix_pre hS).2, mix_not_oddLaw hS⟩⟩
  · intro j b hL eps K heps hK hbk S hS
    exact converse_part hL eps K hK hbk hS
  · refine ⟨?_, fun S hS => ghost_part S hS⟩
    exact Collatz.L34.part_a

end Collatz.L96
