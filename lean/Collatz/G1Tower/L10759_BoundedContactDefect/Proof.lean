/-
Collatz/G1Tower/L10759_BoundedContactDefect/Proof.lean -- proof of claim
L10759.

Wiki claim: wiki/theory/g1_tower/L10759_bounded_contact_defect (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Row reduction (`degreeBound_proof`): a pair `(Q, R)` is encoded as
  `phi (Q, R) = Q(X^2) + X R(X^2)` (`phi`), so the grade is read off the
  degree (`phi_degree_le_iff`) and the two leading positions are the two
  parities of the degree (`phi_even`, `phi_odd`). A minimal-degree element
  `B1` and a minimal element `B2` of the other parity form a basis of the
  span (`exists_reduced_basis`, from the cancellation step `reduce_step`
  and the Euclidean argument `euclid_cross`, which shows one parity forces
  rank at most one). The cross of the basis has degree `(e1 + e2 - 1) / 2`
  (`cross_degree`) and is associated to the gcd of the crosses
  (`dvd_cross_span`); combinations of grade at most `n` have bounded
  coefficient degrees (`combo_bounds`), and the count of independent
  vectors gives `j <= 2n + 1 - deg`.
* Rank two (`oneFlipBound_proof`): a rank-one family consists of multiples
  of a minimal contact generator (`line_bound`, from `exists_coprime_gen`,
  `eq_smul_of_cross_zero` and the principal ideal of contact multipliers),
  so the L10758 grade bound `c - r` caps the dimension at `b + r + 2 < j`;
  `rankTwo_of_cross` turns a nonzero cross into rank two, and the degree
  bound gives `deg F <= C`.
* Exact division (`divisionFormula_proof`): Gauss's lemma for the primitive
  `BX - A` (`exact_div`), contact preserved since `X` is coprime to
  `BX - A` (`contact_of_div`), grade by `igrade_smul`, and the `l1` norm
  bound from `l1_mul_le`, `l1_sub_le` and `l1_rootPoly_mul`.
* Division count (`divisionCount_proof`): a generator cross whose
  `(BX - A)`-multiplicity equals that of `F` (`exists_min_cross`), cleared
  of denominators (`exists_int_pair`), and the induction `process` that
  lowers the multiplicity by one per exact division.
-/
import Collatz.G1Tower.L10759_BoundedContactDefect.Statement
import Collatz.G1Tower.L10758_OneFlipContactBorder.Proof

namespace Collatz.L10759

open Polynomial

/-! Encoding of a pair as one polynomial -/

noncomputable def phi (v : ℚ[X] × ℚ[X]) : ℚ[X] :=
  expand ℚ 2 v.1 + X * expand ℚ 2 v.2

theorem phi_add (u v : ℚ[X] × ℚ[X]) : phi (u + v) = phi u + phi v := by
  simp only [phi, Prod.fst_add, Prod.snd_add, map_add]; ring

theorem phi_sub (u v : ℚ[X] × ℚ[X]) : phi (u - v) = phi u - phi v := by
  simp only [phi, Prod.fst_sub, Prod.snd_sub, map_sub]; ring

theorem phi_smul (p : ℚ[X]) (v : ℚ[X] × ℚ[X]) : phi (p • v) = expand ℚ 2 p * phi v := by
  simp only [phi, Prod.smul_fst, Prod.smul_snd, smul_eq_mul, map_mul]; ring

theorem coeff_phi_even (v : ℚ[X] × ℚ[X]) (k : ℕ) : (phi v).coeff (2 * k) = v.1.coeff k := by
  rcases Nat.eq_zero_or_pos k with rfl | hk
  · simp [phi, coeff_expand]
  · obtain ⟨m, hm⟩ : ∃ m, 2 * k = m + 1 := ⟨2 * k - 1, by omega⟩
    have h1 : 2 ∣ m + 1 := ⟨k, by omega⟩
    have h2 : ¬ 2 ∣ m := by omega
    have h3 : (m + 1) / 2 = k := by omega
    simp [phi, hm, coeff_X_mul, coeff_expand, h1, h2, h3]

theorem coeff_phi_odd (v : ℚ[X] × ℚ[X]) (k : ℕ) : (phi v).coeff (2 * k + 1) = v.2.coeff k := by
  simp [phi, coeff_expand]

theorem phi_eq_zero_iff (v : ℚ[X] × ℚ[X]) : phi v = 0 ↔ v = 0 := by
  constructor
  · intro h
    refine Prod.ext (Polynomial.ext fun k => ?_) (Polynomial.ext fun k => ?_)
    · rw [← coeff_phi_even, h]; simp
    · rw [← coeff_phi_odd, h]; simp
  · rintro rfl; simp [phi]

theorem phi_ne_zero {v : ℚ[X] × ℚ[X]} (h : v ≠ 0) : phi v ≠ 0 := fun h' => h ((phi_eq_zero_iff v).1 h')

theorem grade_le_iff (v : ℚ[X] × ℚ[X]) (n : ℕ) :
    grade v ≤ n ↔ v.1.degree ≤ n ∧ v.2.degree < n := by
  unfold grade
  rw [max_le_iff]
  refine and_congr_right fun _ => ?_
  generalize v.2.degree = d
  induction d using WithBot.recBotCoe with
  | bot => simp
  | coe d =>
    rw [← WithBot.coe_one, ← WithBot.coe_add]
    simp only [Nat.cast_withBot, WithBot.coe_le_coe, WithBot.coe_lt_coe]
    omega

theorem phi_degree_le_iff (v : ℚ[X] × ℚ[X]) (n : ℕ) :
    (phi v).degree ≤ ((2 * n : ℕ) : WithBot ℕ) ↔ grade v ≤ n := by
  rw [grade_le_iff, degree_le_iff_coeff_zero, degree_le_iff_coeff_zero,
    degree_lt_iff_coeff_zero]
  constructor
  · intro h
    refine ⟨fun k hk => ?_, fun k hk => ?_⟩
    · have hk' : n < k := by exact_mod_cast hk
      rw [← coeff_phi_even]; apply h; norm_cast; omega
    · have hk' : n ≤ k := by exact_mod_cast hk
      rw [← coeff_phi_odd]; apply h; norm_cast; omega
  · rintro ⟨h1, h2⟩ m hm
    have hm' : 2 * n < m := by exact_mod_cast hm
    obtain ⟨k, rfl | rfl⟩ := Nat.even_or_odd' m
    · rw [coeff_phi_even]; apply h1; norm_cast; omega
    · rw [coeff_phi_odd]; apply h2; omega

theorem phi_even {v : ℚ[X] × ℚ[X]} (hv : v ≠ 0) {d : ℕ} (hd : (phi v).natDegree = 2 * d) :
    v.1.natDegree = d ∧ v.1 ≠ 0 ∧ v.2.degree < d := by
  have hne := phi_ne_zero hv
  have hlc : (phi v).coeff (2 * d) ≠ 0 := by
    rw [← hd]; exact mt leadingCoeff_eq_zero.1 hne
  rw [coeff_phi_even] at hlc
  refine ⟨le_antisymm ?_ (le_natDegree_of_ne_zero hlc), fun h => hlc (by simp [h]), ?_⟩
  · refine natDegree_le_iff_coeff_eq_zero.2 fun k hk => ?_
    rw [← coeff_phi_even]; apply coeff_eq_zero_of_natDegree_lt; omega
  · rw [degree_lt_iff_coeff_zero]; intro k hk
    rw [← coeff_phi_odd]; apply coeff_eq_zero_of_natDegree_lt; omega

theorem phi_odd {v : ℚ[X] × ℚ[X]} (hv : v ≠ 0) {d : ℕ} (hd : (phi v).natDegree = 2 * d + 1) :
    v.2.natDegree = d ∧ v.2 ≠ 0 ∧ v.1.degree ≤ d := by
  have hne := phi_ne_zero hv
  have hlc : (phi v).coeff (2 * d + 1) ≠ 0 := by
    rw [← hd]; exact mt leadingCoeff_eq_zero.1 hne
  rw [coeff_phi_odd] at hlc
  refine ⟨le_antisymm ?_ (le_natDegree_of_ne_zero hlc), fun h => hlc (by simp [h]), ?_⟩
  · refine natDegree_le_iff_coeff_eq_zero.2 fun k hk => ?_
    rw [← coeff_phi_odd]; apply coeff_eq_zero_of_natDegree_lt; omega
  · rw [degree_le_iff_coeff_zero]; intro k hk
    rw [← coeff_phi_even]; apply coeff_eq_zero_of_natDegree_lt
    have : d < k := by exact_mod_cast hk
    omega

/-! Cross products -/

theorem cross_comm (u v : ℚ[X] × ℚ[X]) : cross u v = -cross v u := by
  simp only [cross]; ring

theorem cross_zero_right (u : ℚ[X] × ℚ[X]) : cross u 0 = 0 := by simp [cross]

theorem cross_zero_left (u : ℚ[X] × ℚ[X]) : cross 0 u = 0 := by simp [cross]

theorem cross_self (u : ℚ[X] × ℚ[X]) : cross u u = 0 := by simp only [cross]; ring

theorem cross_smul_right (p : ℚ[X]) (u v : ℚ[X] × ℚ[X]) : cross u (p • v) = p * cross u v := by
  simp only [cross, Prod.smul_fst, Prod.smul_snd, smul_eq_mul]; ring

theorem cross_smul_left (p : ℚ[X]) (u v : ℚ[X] × ℚ[X]) : cross (p • u) v = p * cross u v := by
  simp only [cross, Prod.smul_fst, Prod.smul_snd, smul_eq_mul]; ring

theorem cross_sub_right (u v w : ℚ[X] × ℚ[X]) : cross u (v - w) = cross u v - cross u w := by
  simp only [cross, Prod.fst_sub, Prod.snd_sub]; ring

theorem cross_sub_left (u v w : ℚ[X] × ℚ[X]) : cross (u - v) w = cross u w - cross v w := by
  simp only [cross, Prod.fst_sub, Prod.snd_sub]; ring

theorem cross_add_right (u v w : ℚ[X] × ℚ[X]) : cross u (v + w) = cross u v + cross u w := by
  simp only [cross, Prod.fst_add, Prod.snd_add]; ring

theorem cross_add_left (u v w : ℚ[X] × ℚ[X]) : cross (u + v) w = cross u w + cross v w := by
  simp only [cross, Prod.fst_add, Prod.snd_add]; ring

/-! One reduction step: cancel a leading term -/

theorem reduce_step {v w : ℚ[X] × ℚ[X]} (hv : v ≠ 0) (hw : w ≠ 0) {k : ℕ}
    (hk : (phi w).natDegree = (phi v).natDegree + 2 * k) :
    ∃ c : ℚ, (phi (w - (C c * X ^ k) • v)).degree < (phi w).degree := by
  have hpv := phi_ne_zero hv
  have hpw := phi_ne_zero hw
  have hlv : (phi v).leadingCoeff ≠ 0 := leadingCoeff_ne_zero.2 hpv
  have hlw : (phi w).leadingCoeff ≠ 0 := leadingCoeff_ne_zero.2 hpw
  refine ⟨(phi w).leadingCoeff / (phi v).leadingCoeff, ?_⟩
  have hc : (phi w).leadingCoeff / (phi v).leadingCoeff ≠ 0 := div_ne_zero hlw hlv
  have hexp : expand ℚ 2 (C ((phi w).leadingCoeff / (phi v).leadingCoeff) * X ^ k)
      = C ((phi w).leadingCoeff / (phi v).leadingCoeff) * X ^ (2 * k) := by
    simp [pow_mul]
  rw [phi_sub, phi_smul, hexp]
  apply degree_sub_lt_left
  · rw [degree_mul, degree_mul, degree_C hc, degree_X_pow, degree_eq_natDegree hpv,
      degree_eq_natDegree hpw, hk]
    norm_cast
    omega
  · exact hpw
  · rw [leadingCoeff_mul, leadingCoeff_mul, leadingCoeff_C, leadingCoeff_X_pow]
    field_simp

theorem exists_min_natDegree (P : ℚ[X] × ℚ[X] → Prop) (h : ∃ w, P w) :
    ∃ B, P B ∧ ∀ w, P w → (phi B).natDegree ≤ (phi w).natDegree := by
  classical
  have hex : ∃ n, ∃ w, P w ∧ (phi w).natDegree = n := by
    obtain ⟨w, hw⟩ := h; exact ⟨_, w, hw, rfl⟩
  obtain ⟨B, hB, hBn⟩ := Nat.find_spec hex
  refine ⟨B, hB, fun w hw => ?_⟩
  rw [hBn]
  exact Nat.find_min' hex ⟨w, hw, rfl⟩

/-! The Euclidean argument: one parity forces rank at most one -/

theorem euclid_cross (M : Submodule ℚ[X] (ℚ[X] × ℚ[X])) (N p : ℕ)
    (hM : ∀ w ∈ M, w ≠ 0 → (phi w).natDegree ≤ N → (phi w).natDegree % 2 = p) :
    ∀ s : ℕ, ∀ u ∈ M, ∀ u' ∈ M, (phi u).natDegree ≤ N → (phi u').natDegree ≤ N →
      (phi u).natDegree + (phi u').natDegree = s → cross u u' = 0 := by
  intro s
  induction s using Nat.strong_induction_on with
  | _ s ih =>
    have key : ∀ a ∈ M, ∀ b ∈ M, a ≠ 0 → b ≠ 0 → (phi b).natDegree ≤ N →
        (phi a).natDegree ≤ (phi b).natDegree → (phi a).natDegree % 2 = (phi b).natDegree % 2 →
        (phi a).natDegree + (phi b).natDegree = s → cross a b = 0 := by
      intro a ha b hb h0 h0' hN' hle hpar hs
      obtain ⟨k, hk⟩ : ∃ k, (phi b).natDegree = (phi a).natDegree + 2 * k :=
        ⟨((phi b).natDegree - (phi a).natDegree) / 2, by omega⟩
      obtain ⟨c, hc⟩ := reduce_step h0 h0' hk
      set b' := b - (C c * X ^ k) • a with hb'
      have hmem : b' ∈ M := M.sub_mem hb (M.smul_mem _ ha)
      have hcr : cross a b' = cross a b := by
        rw [hb', cross_sub_right, cross_smul_right, cross_self]; ring
      rw [← hcr]
      by_cases hz : b' = 0
      · rw [hz]; exact cross_zero_right _
      have hlt : (phi b').natDegree < (phi b).natDegree :=
        natDegree_lt_natDegree (phi_ne_zero hz) hc
      exact ih ((phi a).natDegree + (phi b').natDegree) (by omega) a ha b' hmem
        (by omega) (by omega) rfl
    intro u hu u' hu' hN hN' hs
    by_cases h0 : u = 0
    · rw [h0]; exact cross_zero_left _
    by_cases h0' : u' = 0
    · rw [h0']; exact cross_zero_right _
    have hpu := hM u hu h0 hN
    have hpu' := hM u' hu' h0' hN'
    rcases le_total (phi u).natDegree (phi u').natDegree with hle | hle
    · exact key u hu u' hu' h0 h0' hN' hle (by omega) hs
    · rw [cross_comm, key u' hu' u hu h0' h0 hN hle (by omega) (by omega), neg_zero]

theorem reduce_mem (M : Submodule ℚ[X] (ℚ[X] × ℚ[X])) {B w : ℚ[X] × ℚ[X]} (hB : B ∈ M)
    (hw : w ∈ M) (hB0 : B ≠ 0) (hw0 : w ≠ 0) (hle : (phi B).natDegree ≤ (phi w).natDegree)
    (hpar : (phi B).natDegree % 2 = (phi w).natDegree % 2) :
    ∃ a : ℚ[X], w - a • B ∈ M ∧ (phi (w - a • B)).degree < (phi w).degree := by
  obtain ⟨k, hk⟩ : ∃ k, (phi w).natDegree = (phi B).natDegree + 2 * k :=
    ⟨((phi w).natDegree - (phi B).natDegree) / 2, by omega⟩
  obtain ⟨c, hc⟩ := reduce_step hB0 hw0 hk
  exact ⟨C c * X ^ k, M.sub_mem hw (M.smul_mem _ hB), hc⟩

/-! The reduced basis -/

theorem exists_reduced_basis (M : Submodule ℚ[X] (ℚ[X] × ℚ[X])) (N : ℕ) (u u' : ℚ[X] × ℚ[X])
    (hu : u ∈ M) (hu' : u' ∈ M) (hN : (phi u).natDegree ≤ N) (hN' : (phi u').natDegree ≤ N)
    (hc : cross u u' ≠ 0) :
    ∃ B1 ∈ M, ∃ B2 ∈ M, B1 ≠ 0 ∧ B2 ≠ 0 ∧ (phi B1).natDegree ≤ N ∧ (phi B2).natDegree ≤ N ∧
      (phi B1).natDegree % 2 ≠ (phi B2).natDegree % 2 ∧
      ∀ w ∈ M, ∃ a b : ℚ[X], w = a • B1 + b • B2 := by
  have hu0 : u ≠ 0 := by rintro rfl; exact hc (cross_zero_left _)
  obtain ⟨B1, ⟨hB1, hB10⟩, hmin1⟩ := exists_min_natDegree (fun w => w ∈ M ∧ w ≠ 0) ⟨u, hu, hu0⟩
  have hd1 : (phi B1).natDegree ≤ N := (hmin1 u ⟨hu, hu0⟩).trans hN
  have hex : ∃ w, w ∈ M ∧ w ≠ 0 ∧ (phi w).natDegree % 2 ≠ (phi B1).natDegree % 2 ∧
      (phi w).natDegree ≤ N := by
    by_contra hcon
    push Not at hcon
    apply hc
    refine euclid_cross M N ((phi B1).natDegree % 2) (fun w hw hw0 hwN => ?_) _ u hu u' hu' hN hN' rfl
    by_contra hne
    exact absurd hwN (not_le.2 (hcon w hw hw0 hne))
  obtain ⟨w0, hw0M, hw00, hw0p, hw0N⟩ := hex
  obtain ⟨B2, ⟨hB2, hB20, hB2p⟩, hmin2⟩ := exists_min_natDegree
    (fun w => w ∈ M ∧ w ≠ 0 ∧ (phi w).natDegree % 2 ≠ (phi B1).natDegree % 2) ⟨w0, hw0M, hw00, hw0p⟩
  have hd2 : (phi B2).natDegree ≤ N := (hmin2 w0 ⟨hw0M, hw00, hw0p⟩).trans hw0N
  refine ⟨B1, hB1, B2, hB2, hB10, hB20, hd1, hd2, fun h => hB2p h.symm, ?_⟩
  intro w
  induction' hn : (phi w).natDegree using Nat.strong_induction_on with n ih generalizing w
  intro hw
  by_cases hw0 : w = 0
  · exact ⟨0, 0, by simp [hw0]⟩
  by_cases hpar : (phi w).natDegree % 2 = (phi B1).natDegree % 2
  · obtain ⟨a, haM, hlt⟩ := reduce_mem M hB1 hw hB10 hw0 (hmin1 w ⟨hw, hw0⟩) hpar.symm
    by_cases hz : w - a • B1 = 0
    · exact ⟨a, 0, by rw [sub_eq_zero] at hz; simp [hz]⟩
    have hlt' := natDegree_lt_natDegree (phi_ne_zero hz) hlt
    obtain ⟨a', b', h'⟩ := ih _ (hn ▸ hlt') (w - a • B1) rfl haM
    exact ⟨a' + a, b', by rw [add_smul, add_assoc, add_comm (a • B1), ← add_assoc, ← h']; simp⟩
  · obtain ⟨a, haM, hlt⟩ := reduce_mem M hB2 hw hB20 hw0 (hmin2 w ⟨hw, hw0, hpar⟩) (by omega)
    by_cases hz : w - a • B2 = 0
    · exact ⟨0, a, by rw [sub_eq_zero] at hz; simp [hz]⟩
    have hlt' := natDegree_lt_natDegree (phi_ne_zero hz) hlt
    obtain ⟨a', b', h'⟩ := ih _ (hn ▸ hlt') (w - a • B2) rfl haM
    exact ⟨a', b' + a, by
      have := sub_eq_iff_eq_add.1 h'
      rw [add_smul, this]; abel⟩

/-! Degrees of combinations and of the basis cross -/

theorem degree_mul_lt_nat {p q : ℚ[X]} {a b : ℕ} (hp : p.degree ≤ a) (hq : q.degree < b) :
    (p * q).degree < ((a + b : ℕ) : WithBot ℕ) := by
  by_cases hp0 : p = 0
  · rw [hp0, zero_mul, degree_zero]; exact WithBot.bot_lt_coe _
  by_cases hq0 : q = 0
  · rw [hq0, mul_zero, degree_zero]; exact WithBot.bot_lt_coe _
  have h1 : p.natDegree ≤ a := natDegree_le_of_degree_le hp
  have h2 : q.natDegree < b := (natDegree_lt_iff_degree_lt hq0).2 hq
  rw [degree_eq_natDegree (mul_ne_zero hp0 hq0), natDegree_mul hp0 hq0]
  exact_mod_cast (by omega : p.natDegree + q.natDegree < a + b)

theorem cross_degree_even_odd {B1 B2 : ℚ[X] × ℚ[X]} {d1 d2 : ℕ}
    (h1 : (phi B1).natDegree = 2 * d1) (h2 : (phi B2).natDegree = 2 * d2 + 1)
    (hB1 : B1 ≠ 0) (hB2 : B2 ≠ 0) :
    cross B1 B2 ≠ 0 ∧ (cross B1 B2).natDegree = d1 + d2 := by
  obtain ⟨hq1, hq10, hr1⟩ := phi_even hB1 h1
  obtain ⟨hr2, hr20, hq2⟩ := phi_odd hB2 h2
  have hd : (B1.1 * B2.2).degree = ((d1 + d2 : ℕ) : WithBot ℕ) := by
    rw [degree_mul, degree_eq_natDegree hq10, degree_eq_natDegree hr20, hq1, hr2]
    norm_cast
  have hlt : (B2.1 * B1.2).degree < (B1.1 * B2.2).degree := by
    rw [hd]
    have := degree_mul_lt_nat hq2 hr1
    rwa [Nat.add_comm] at this
  have hc : (cross B1 B2).degree = ((d1 + d2 : ℕ) : WithBot ℕ) := by
    unfold cross
    rw [degree_sub_eq_left_of_degree_lt hlt, hd]
  refine ⟨?_, natDegree_eq_of_degree_eq_some hc⟩
  intro h0
  rw [h0, degree_zero] at hc
  exact WithBot.bot_ne_coe hc

theorem cross_degree {B1 B2 : ℚ[X] × ℚ[X]} (hB1 : B1 ≠ 0) (hB2 : B2 ≠ 0)
    (hpar : (phi B1).natDegree % 2 ≠ (phi B2).natDegree % 2) :
    cross B1 B2 ≠ 0 ∧ 2 * (cross B1 B2).natDegree + 1 = (phi B1).natDegree + (phi B2).natDegree := by
  rcases Nat.even_or_odd' (phi B1).natDegree with ⟨d1, h1 | h1⟩
  · obtain ⟨d2, h2⟩ : ∃ d2, (phi B2).natDegree = 2 * d2 + 1 := ⟨(phi B2).natDegree / 2, by omega⟩
    obtain ⟨hne, hdeg⟩ := cross_degree_even_odd h1 h2 hB1 hB2
    exact ⟨hne, by omega⟩
  · obtain ⟨d2, h2⟩ : ∃ d2, (phi B2).natDegree = 2 * d2 := ⟨(phi B2).natDegree / 2, by omega⟩
    obtain ⟨hne, hdeg⟩ := cross_degree_even_odd h2 h1 hB2 hB1
    rw [cross_comm]
    refine ⟨neg_ne_zero.2 hne, ?_⟩
    rw [natDegree_neg]; omega

theorem natDegree_add_ge {p q : ℚ[X]} (h : p.natDegree ≠ q.natDegree) :
    p.natDegree ≤ (p + q).natDegree ∧ q.natDegree ≤ (p + q).natDegree := by
  rcases lt_or_gt_of_ne h with hlt | hlt
  · rw [natDegree_add_eq_right_of_natDegree_lt hlt]; exact ⟨hlt.le, le_rfl⟩
  · rw [natDegree_add_eq_left_of_natDegree_lt hlt]; exact ⟨le_rfl, hlt.le⟩

/-- A combination `a B1 + b B2` of grade at most `n`: degree bounds on `a` and `b`. -/
theorem combo_bounds {B1 B2 : ℚ[X] × ℚ[X]} (hB1 : B1 ≠ 0) (hB2 : B2 ≠ 0)
    (hpar : (phi B1).natDegree % 2 ≠ (phi B2).natDegree % 2) (a b : ℚ[X]) {m : ℕ}
    (hm : (phi (a • B1 + b • B2)).natDegree ≤ m) :
    (a = 0 ∨ 2 * a.natDegree + (phi B1).natDegree ≤ m) ∧
      (b = 0 ∨ 2 * b.natDegree + (phi B2).natDegree ≤ m) := by
  have hp1 := phi_ne_zero hB1
  have hp2 := phi_ne_zero hB2
  rw [phi_add, phi_smul, phi_smul] at hm
  have hexp : ∀ c : ℚ[X], c ≠ 0 → expand ℚ 2 c ≠ 0 := fun c hc h =>
    hc ((expand_eq_zero (by norm_num : 0 < 2)).1 h)
  have hdeg1 : ∀ c : ℚ[X], c ≠ 0 → (expand ℚ 2 c * phi B1).natDegree = 2 * c.natDegree + (phi B1).natDegree := by
    intro c hc
    rw [natDegree_mul (hexp c hc) hp1, natDegree_expand]; ring
  have hdeg2 : ∀ c : ℚ[X], c ≠ 0 → (expand ℚ 2 c * phi B2).natDegree = 2 * c.natDegree + (phi B2).natDegree := by
    intro c hc
    rw [natDegree_mul (hexp c hc) hp2, natDegree_expand]; ring
  by_cases ha : a = 0
  · by_cases hb : b = 0
    · simp [ha, hb]
    · refine ⟨Or.inl ha, Or.inr ?_⟩
      rw [ha] at hm; simp only [map_zero, zero_mul, zero_add] at hm
      rw [hdeg2 b hb] at hm; exact hm
  · by_cases hb : b = 0
    · refine ⟨Or.inr ?_, Or.inl hb⟩
      rw [hb] at hm; simp only [map_zero, zero_mul, add_zero] at hm
      rw [hdeg1 a ha] at hm; exact hm
    · have hne : (expand ℚ 2 a * phi B1).natDegree ≠ (expand ℚ 2 b * phi B2).natDegree := by
        rw [hdeg1 a ha, hdeg2 b hb]; omega
      obtain ⟨h1, h2⟩ := natDegree_add_ge hne
      rw [hdeg1 a ha] at h1; rw [hdeg2 b hb] at h2
      exact ⟨Or.inr (h1.trans hm), Or.inr (h2.trans hm)⟩

/-! Rank and parallel pairs -/

theorem exists_coprime_gen (v : ℚ[X] × ℚ[X]) (hv : v ≠ 0) :
    ∃ (g : ℚ[X]) (w : ℚ[X] × ℚ[X]), g ≠ 0 ∧ v = g • w ∧ IsCoprime w.1 w.2 := by
  classical
  by_cases h2 : v.2 = 0
  · have h1 : v.1 ≠ 0 := fun h => hv (Prod.ext h h2)
    refine ⟨v.1, (1, 0), h1, ?_, isCoprime_one_left⟩
    ext <;> simp [h2]
  · have hg : GCDMonoid.gcd v.1 v.2 ≠ 0 := gcd_ne_zero_of_right h2
    refine ⟨GCDMonoid.gcd v.1 v.2, (v.1 / GCDMonoid.gcd v.1 v.2, v.2 / GCDMonoid.gcd v.1 v.2), hg,
      ?_, isCoprime_div_gcd_div_gcd h2⟩
    refine Prod.ext ?_ ?_
    · exact (EuclideanDomain.mul_div_cancel' hg (GCDMonoid.gcd_dvd_left _ _)).symm
    · exact (EuclideanDomain.mul_div_cancel' hg (GCDMonoid.gcd_dvd_right _ _)).symm

theorem eq_smul_of_cross_zero {w v : ℚ[X] × ℚ[X]} (hw : IsCoprime w.1 w.2) (h : cross w v = 0) :
    ∃ q : ℚ[X], v = q • w := by
  obtain ⟨s, t, hst⟩ := hw
  refine ⟨s * v.1 + t * v.2, ?_⟩
  have h' : w.1 * v.2 = v.1 * w.2 := by unfold cross at h; linear_combination h
  refine Prod.ext ?_ ?_
  · simp only [Prod.smul_fst, smul_eq_mul]
    linear_combination (-v.1) * hst - t * h'
  · simp only [Prod.smul_snd, smul_eq_mul]
    linear_combination (-v.2) * hst + s * h'

theorem finrank_span_le_one {j : ℕ} (v : Fin j → ℚ[X] × ℚ[X]) (h : ∀ i l, cross (v i) (v l) = 0) :
    Module.finrank ℚ[X] (Submodule.span ℚ[X] (Set.range v)) ≤ 1 := by
  have key : ∃ w : ℚ[X] × ℚ[X], ∀ l, ∃ q : ℚ[X], v l = q • w := by
    by_cases hz : ∀ i, v i = 0
    · exact ⟨0, fun l => ⟨0, by simp [hz l]⟩⟩
    push Not at hz
    obtain ⟨i0, hi0⟩ := hz
    obtain ⟨g, w, hg, hvw, hcop⟩ := exists_coprime_gen _ hi0
    refine ⟨w, fun l => eq_smul_of_cross_zero hcop ?_⟩
    have := h i0 l
    rw [hvw, cross_smul_left] at this
    exact (mul_eq_zero.1 this).resolve_left hg
  obtain ⟨w, hw⟩ := key
  have hle : Submodule.span ℚ[X] (Set.range v) ≤ Submodule.span ℚ[X] {w} := by
    refine Submodule.span_le.2 ?_
    rintro _ ⟨l, rfl⟩
    obtain ⟨q, hq⟩ := hw l
    rw [hq]
    exact Submodule.smul_mem _ _ (Submodule.subset_span rfl)
  calc Module.finrank ℚ[X] (Submodule.span ℚ[X] (Set.range v))
      ≤ Module.finrank ℚ[X] (Submodule.span ℚ[X] {w}) := Submodule.finrank_mono hle
    _ ≤ 1 := by simpa using finrank_span_le_card (R := ℚ[X]) ({w} : Set (ℚ[X] × ℚ[X]))

theorem exists_cross_ne_zero {j : ℕ} {v : Fin j → ℚ[X] × ℚ[X]} (h : RankTwo v) :
    ∃ i l, cross (v i) (v l) ≠ 0 := by
  by_contra hcon
  push Not at hcon
  have := finrank_span_le_one v hcon
  unfold RankTwo at h
  omega

theorem rankTwo_of_cross {j : ℕ} {v : Fin j → ℚ[X] × ℚ[X]} {i l : Fin j}
    (h : cross (v i) (v l) ≠ 0) : RankTwo v := by
  unfold RankTwo
  apply le_antisymm
  · calc Module.finrank ℚ[X] (Submodule.span ℚ[X] (Set.range v))
        ≤ Module.finrank ℚ[X] (ℚ[X] × ℚ[X]) := Submodule.finrank_le _
      _ = 2 := by simp [Module.finrank_prod]
  · have hli : LinearIndependent ℚ[X] ![v i, v l] := by
      rw [LinearIndependent.pair_iff]
      intro s t hst
      have h1 : cross (s • v i + t • v l) (v l) = 0 := by rw [hst]; exact cross_zero_left _
      have h2 : cross (v i) (s • v i + t • v l) = 0 := by rw [hst]; exact cross_zero_right _
      rw [cross_add_left, cross_smul_left, cross_smul_left, cross_self, mul_zero, add_zero] at h1
      rw [cross_add_right, cross_smul_right, cross_smul_right, cross_self, mul_zero, zero_add] at h2
      exact ⟨(mul_eq_zero.1 h1).resolve_right h, (mul_eq_zero.1 h2).resolve_right h⟩
    have hspan : Module.finrank ℚ[X] (Submodule.span ℚ[X] (Set.range ![v i, v l])) = 2 := by
      rw [finrank_span_eq_card hli]; simp
    rw [← hspan]
    apply Submodule.finrank_mono
    refine Submodule.span_mono ?_
    rintro _ ⟨k, rfl⟩
    fin_cases k
    · exact ⟨i, rfl⟩
    · exact ⟨l, rfl⟩

theorem dvd_cross_span (S : Set (ℚ[X] × ℚ[X])) (e : ℚ[X])
    (h : ∀ x ∈ S, ∀ y ∈ S, e ∣ cross x y) :
    ∀ x ∈ Submodule.span ℚ[X] S, ∀ y ∈ Submodule.span ℚ[X] S, e ∣ cross x y := by
  intro x hx
  induction hx using Submodule.span_induction with
  | mem x hx =>
    intro y hy
    induction hy using Submodule.span_induction with
    | mem y hy => exact h x hx y hy
    | zero => rw [cross_zero_right]; exact dvd_zero _
    | add y z _ _ hy hz => rw [cross_add_right]; exact dvd_add hy hz
    | smul a y _ hy => rw [cross_smul_right]; exact hy.mul_left a
  | zero => intro y _; rw [cross_zero_left]; exact dvd_zero _
  | add x z _ _ hx hz => intro y hy; rw [cross_add_left]; exact dvd_add (hx y hy) (hz y hy)
  | smul a x _ hx => intro y hy; rw [cross_smul_left]; exact (hx y hy).mul_left a

/-! The degree bound -/

theorem mem_degreeLT_of {p : ℚ[X]} {m : ℕ} (h : p = 0 ∨ p.natDegree < m) : p ∈ degreeLT ℚ m := by
  rw [mem_degreeLT]
  rcases h with rfl | h
  · rw [degree_zero]; exact WithBot.bot_lt_coe _
  · by_cases hp : p = 0
    · rw [hp, degree_zero]; exact WithBot.bot_lt_coe _
    · exact (natDegree_lt_iff_degree_lt hp).1 h

theorem finrank_degreeLT_pair (m₁ m₂ : ℕ) :
    Module.finrank ℚ (degreeLT ℚ m₁ × degreeLT ℚ m₂) = m₁ + m₂ := by
  rw [Module.finrank_prod, (degreeLTEquiv ℚ m₁).finrank_eq, (degreeLTEquiv ℚ m₂).finrank_eq]
  simp

theorem degreeBound_proof : degreeBound := by
  intro G T n j _ _ v hind hgr _ hrank F hF
  classical
  obtain ⟨i0, l0, hne⟩ := exists_cross_ne_zero hrank
  set M := Submodule.span ℚ[X] (Set.range v) with hM
  have hvM : ∀ i, v i ∈ M := fun i => Submodule.subset_span ⟨i, rfl⟩
  have hdeg : ∀ i, (phi (v i)).natDegree ≤ 2 * n := fun i =>
    natDegree_le_of_degree_le ((phi_degree_le_iff _ _).2 (hgr i))
  obtain ⟨B1, hB1, B2, hB2, hB10, hB20, hd1, hd2, hpar, hrep⟩ :=
    exists_reduced_basis M (2 * n) (v i0) (v l0) (hvM _) (hvM _) (hdeg _) (hdeg _) hne
  obtain ⟨hcne, hcdeg⟩ := cross_degree hB10 hB20 hpar
  choose a b hab using fun i => hrep (v i) (hvM i)
  have hcr : ∀ i l, cross (v i) (v l) = (a i * b l - a l * b i) * cross B1 B2 := by
    intro i l
    rw [hab i, hab l]
    simp only [cross_add_left, cross_add_right, cross_smul_left, cross_smul_right, cross_self,
      cross_comm B2 B1]
    ring
  have hall : ∀ i l, (X ^ T * F) ∣ cross (v i) (v l) := by
    intro i l
    rcases lt_trichotomy i l with h | rfl | h
    · exact (hF _).1 dvd_rfl i l h
    · rw [cross_self]; exact dvd_zero _
    · rw [cross_comm]; exact (dvd_neg).2 ((hF _).1 dvd_rfl l i h)
  have hDdvd : (X ^ T * F) ∣ cross B1 B2 :=
    dvd_cross_span (Set.range v) (X ^ T * F) (by rintro _ ⟨i, rfl⟩ _ ⟨l, rfl⟩; exact hall i l)
      B1 hB1 B2 hB2
  have hBdvd : cross B1 B2 ∣ X ^ T * F :=
    (hF _).2 fun i l _ => ⟨a i * b l - a l * b i, by rw [hcr]; ring⟩
  have hF0 : F ≠ 0 := by
    rintro rfl
    rw [mul_zero] at hDdvd
    exact hcne (zero_dvd_iff.1 hDdvd)
  have hDne : (X ^ T * F : ℚ[X]) ≠ 0 := mul_ne_zero (pow_ne_zero _ X_ne_zero) hF0
  have hnd : T + F.natDegree = (cross B1 B2).natDegree := by
    rw [← natDegree_X_pow (R := ℚ) T, ← natDegree_mul (pow_ne_zero _ X_ne_zero) hF0]
    exact le_antisymm (natDegree_le_of_dvd hDdvd hcne) (natDegree_le_of_dvd hBdvd hDne)
  -- counting
  have hbd : ∀ i, (a i = 0 ∨ 2 * (a i).natDegree + (phi B1).natDegree ≤ 2 * n) ∧
      (b i = 0 ∨ 2 * (b i).natDegree + (phi B2).natDegree ≤ 2 * n) := by
    intro i
    apply combo_bounds hB10 hB20 hpar
    rw [← hab i]; exact hdeg i
  have hmem1 : ∀ i, a i ∈ degreeLT ℚ ((2 * n - (phi B1).natDegree) / 2 + 1) := fun i =>
    mem_degreeLT_of ((hbd i).1.imp_right (by omega))
  have hmem2 : ∀ i, b i ∈ degreeLT ℚ ((2 * n - (phi B2).natDegree) / 2 + 1) := fun i =>
    mem_degreeLT_of ((hbd i).2.imp_right (by omega))
  let Ψ : (degreeLT ℚ ((2 * n - (phi B1).natDegree) / 2 + 1) ×
      degreeLT ℚ ((2 * n - (phi B2).natDegree) / 2 + 1)) →ₗ[ℚ] ℚ[X] × ℚ[X] :=
    { toFun := fun x => x.1.1 • B1 + x.2.1 • B2
      map_add' := by intro x y; simp only [Prod.fst_add, Prod.snd_add, Submodule.coe_add, add_smul]; abel
      map_smul' := by intro c x; simp [smul_add, smul_assoc] }
  let c : Fin j → degreeLT ℚ ((2 * n - (phi B1).natDegree) / 2 + 1) ×
      degreeLT ℚ ((2 * n - (phi B2).natDegree) / 2 + 1) :=
    fun i => (⟨a i, hmem1 i⟩, ⟨b i, hmem2 i⟩)
  have hcomp : Ψ ∘ c = v := by
    funext i
    exact (hab i).symm
  have hli : LinearIndependent ℚ c := LinearIndependent.of_comp Ψ (hcomp ▸ hind)
  have hcard := hli.fintype_card_le_finrank
  rw [Fintype.card_fin, finrank_degreeLT_pair] at hcard
  have hF' : F.degree = (F.natDegree : WithBot ℕ) := degree_eq_natDegree hF0
  rw [hF']
  have hfin : F.natDegree + T + j ≤ 2 * n + 1 := by omega
  exact_mod_cast hfin

/-! The one-flip family: rank one is impossible -/

theorem grade_smul {a : ℚ[X]} (ha : a ≠ 0) (m : ℚ[X] × ℚ[X]) :
    grade (a • m) = (a.natDegree : WithBot ℕ) + grade m := by
  unfold grade
  simp only [Prod.smul_fst, Prod.smul_snd, smul_eq_mul]
  rw [degree_mul, degree_mul, degree_eq_natDegree ha, add_assoc, max_add_add_left]

theorem line_bound {G : ℚ[X]} {T n s j : ℕ} (v : Fin j → ℚ[X] × ℚ[X])
    (hind : LinearIndependent ℚ v) (hcr : ∀ i l, cross (v i) (v l) = 0)
    (hgr : ∀ i, grade (v i) ≤ n) (hcon : ∀ i, Contact G T (v i))
    (hs : ∀ u : ℚ[X] × ℚ[X], u ≠ 0 → grade u ≤ n → Contact G T u → (s : WithBot ℕ) ≤ grade u)
    (hj : 0 < j) : j + s ≤ n + 1 := by
  classical
  have hv0 : ∀ i, v i ≠ 0 := fun i => hind.ne_zero i
  set i0 : Fin j := ⟨0, hj⟩ with hi0def
  obtain ⟨g, w0, hg, hvw, hcop⟩ := exists_coprime_gen _ (hv0 i0)
  have hw0 : w0 ≠ 0 := by rintro rfl; apply hv0 i0; rw [hvw]; simp
  set Δ : ℚ[X] := w0.1 * G - w0.2 with hΔ
  let I : Ideal ℚ[X] :=
    { carrier := {a | (X ^ T : ℚ[X]) ∣ a * Δ}
      add_mem' := fun {a b} ha hb => by simpa [add_mul] using dvd_add ha hb
      zero_mem' := by simp
      smul_mem' := fun c a ha => by simpa [smul_eq_mul, mul_assoc] using ha.mul_left c }
  have hXI : (X ^ T : ℚ[X]) ∈ I := dvd_mul_right _ _
  obtain ⟨k, hk⟩ : ∃ k, I = Ideal.span {k} := (IsPrincipalIdealRing.principal I).principal
  have hkI : k ∈ I := by rw [hk]; exact Ideal.subset_span rfl
  have hk0 : k ≠ 0 := by
    rintro rfl
    rw [hk, Ideal.span_singleton_eq_bot.2 rfl] at hXI
    exact pow_ne_zero T (X_ne_zero (R := ℚ)) (Ideal.mem_bot.1 hXI)
  set m := k • w0 with hm
  have hm0 : m ≠ 0 := by
    intro h
    apply hw0
    have := congrArg Prod.fst h
    have h2 := congrArg Prod.snd h
    simp only [hm, Prod.smul_fst, Prod.smul_snd, smul_eq_mul, Prod.fst_zero, Prod.snd_zero,
      mul_eq_zero, hk0, false_or] at this h2
    exact Prod.ext this h2
  have hmcon : Contact G T m := by
    have : m.1 * G - m.2 = k * Δ := by simp only [hm, Prod.smul_fst, Prod.smul_snd, smul_eq_mul, hΔ]; ring
    unfold Contact; rw [this]; exact hkI
  -- every pair is a multiple of m
  have hmul : ∀ l, ∃ a : ℚ[X], v l = a • m := by
    intro l
    have h1 : cross w0 (v l) = 0 := by
      have := hcr i0 l
      rw [hvw, cross_smul_left] at this
      exact (mul_eq_zero.1 this).resolve_left hg
    obtain ⟨q, hq⟩ := eq_smul_of_cross_zero hcop h1
    have hqI : q ∈ I := by
      have := hcon l
      unfold Contact at this
      rw [hq] at this
      have e : (q • w0).1 * G - (q • w0).2 = q * Δ := by
        simp only [Prod.smul_fst, Prod.smul_snd, smul_eq_mul, hΔ]; ring
      rw [e] at this
      exact this
    rw [hk, Ideal.mem_span_singleton'] at hqI
    obtain ⟨a, ha⟩ := hqI
    exact ⟨a, by rw [hq, hm, smul_smul, ← ha]⟩
  choose a ha using hmul
  have hsn : s ≤ n := by
    have := hs _ (hv0 i0) (hgr i0) (hcon i0)
    have h2 := this.trans (hgr i0)
    exact_mod_cast h2
  have hsm : (s : WithBot ℕ) ≤ grade m := by
    by_cases hmn : grade m ≤ n
    · exact hs m hm0 hmn hmcon
    · push Not at hmn
      exact (WithBot.coe_le_coe.2 hsn).trans hmn.le
  have hmem : ∀ l, a l ∈ degreeLT ℚ (n - s + 1) := by
    intro l
    have ha0 : a l ≠ 0 := by
      intro h; apply hv0 l; rw [ha l, h]; simp
    apply mem_degreeLT_of
    right
    have h1 := hgr l
    rw [ha l, grade_smul ha0] at h1
    have h2 : ((a l).natDegree : WithBot ℕ) + (s : WithBot ℕ) ≤ n :=
      (add_le_add le_rfl hsm).trans h1
    have h3 : (a l).natDegree + s ≤ n := by exact_mod_cast h2
    omega
  let Ψ : degreeLT ℚ (n - s + 1) →ₗ[ℚ] ℚ[X] × ℚ[X] :=
    { toFun := fun x => x.1 • m
      map_add' := by intro x y; simp [add_smul]
      map_smul' := by intro c x; simp [smul_assoc] }
  let c : Fin j → degreeLT ℚ (n - s + 1) := fun l => ⟨a l, hmem l⟩
  have hcomp : Ψ ∘ c = v := by funext l; exact (ha l).symm
  have hli : LinearIndependent ℚ c := LinearIndependent.of_comp Ψ (hcomp ▸ hind)
  have hcard := hli.fintype_card_le_finrank
  rw [Fintype.card_fin, (degreeLTEquiv ℚ (n - s + 1)).finrank_eq] at hcard
  simp at hcard
  omega

theorem G_degree_lt (r : ℕ) (α : GaloisField 2 r) :
    ((Collatz.L10758.G r α).map (Int.castRingHom ℚ)).degree < (Collatz.L10758.T r : WithBot ℕ) := by
  refine lt_of_le_of_lt degree_map_le ?_
  rw [Polynomial.degree_lt_iff_coeff_zero]
  intro m hm
  have hm' : Collatz.L10758.T r ≤ m := by exact_mod_cast hm
  unfold Collatz.L10758.G
  rw [finsetSum_coeff]
  apply Finset.sum_eq_zero
  intro j hj
  have := Finset.mem_range.1 hj
  rw [coeff_C_mul_X_pow]
  exact ite_eq_right_iff.2 (fun h => by omega)

theorem two_pow_ge (r : ℕ) (hr : 4 ≤ r) : 2 * r + 2 ≤ 2 ^ r := by
  induction r, hr using Nat.le_induction with
  | base => norm_num
  | succ k hk ih => rw [pow_succ]; omega

theorem oneFlipBound_proof : oneFlipBound := by
  intro r hr α hα C b n j hb hn hnT hj v hind hgr hcon
  have h2 := two_pow_ge r hr
  have hpow : 2 ∣ 2 ^ r := dvd_pow_self 2 (by omega)
  have hT : Collatz.L10758.T r = 2 ^ r - 1 := rfl
  have hc : Collatz.L10758.c r = (Collatz.L10758.T r - 1) / 2 := rfl
  have hn' : n = Collatz.L10758.c r + 1 + b := by omega
  have hbn : Collatz.L10758.c r + 1 + b < Collatz.L10758.T r := by omega
  have hgb := (Collatz.L10758.claim r hr α hα b (by omega) hbn).2.2.2.2.1
  rw [← hn'] at hgb
  have hrank : RankTwo v := by
    by_contra hR
    have hcr : ∀ i l, cross (v i) (v l) = 0 := fun i l => by
      by_contra h; exact hR (rankTwo_of_cross h)
    have hjpos : 0 < j := by omega
    have := line_bound (G := (Collatz.L10758.G r α).map (Int.castRingHom ℚ))
      (T := Collatz.L10758.T r) (n := n) (s := Collatz.L10758.c r - r) v hind hcr hgr hcon
      (fun u hu hgu hcu => by
        rw [grade_le_iff] at hgu
        exact hgb u.1 u.2 (by
          by_contra hne; push Not at hne; exact hu (Prod.ext hne.1 hne.2)) hgu.1 hgu.2 hcu) hjpos
    omega
  refine ⟨hrank, fun F hF => ?_⟩
  have hdb := degreeBound_proof _ _ n j (G_degree_lt r α) hnT v hind hgr hcon hrank F hF
  by_cases hF0 : F = 0
  · simp [hF0]
  rw [degree_eq_natDegree hF0] at hdb ⊢
  have : F.natDegree + Collatz.L10758.T r + j ≤ 2 * n + 1 := by exact_mod_cast hdb
  have hCle : F.natDegree ≤ C := by omega
  exact_mod_cast hCle

/-! Integral pairs: exact division by `BX - A` -/

theorem toQ_fst (u : ℤ[X] × ℤ[X]) : (toQ u).1 = u.1.map (Int.castRingHom ℚ) := rfl

theorem toQ_snd (u : ℤ[X] × ℤ[X]) : (toQ u).2 = u.2.map (Int.castRingHom ℚ) := rfl

theorem toQ_add (u v : ℤ[X] × ℤ[X]) : toQ (u + v) = toQ u + toQ v := by
  simp [toQ, Polynomial.map_add]

theorem toQ_sub (u v : ℤ[X] × ℤ[X]) : toQ (u - v) = toQ u - toQ v := by
  simp [toQ, Polynomial.map_sub]

theorem toQ_smul (p : ℤ[X]) (u : ℤ[X] × ℤ[X]) :
    toQ (p • u) = p.map (Int.castRingHom ℚ) • toQ u := by
  simp [toQ, Polynomial.map_mul]

theorem aeval_eq_eval_map (w : ℚ) (p : ℤ[X]) : aeval w p = eval w (p.map (Int.castRingHom ℚ)) := by
  rw [aeval_def, eval₂_eq_eval_map]; rfl

theorem specCross_eq (w : ℚ) (U V : ℤ[X] × ℤ[X]) :
    specCross w U V = eval w (cross (toQ U) (toQ V)) := by
  simp [specCross, cross, toQ, aeval_eq_eval_map]

theorem rootPoly_map (A B : ℕ) (hB : 0 < B) :
    (rootPoly A B).map (Int.castRingHom ℚ) = C (B : ℚ) * (X - C ((A : ℚ) / B)) := by
  have hB' : (B : ℚ) ≠ 0 := by exact_mod_cast hB.ne'
  unfold rootPoly
  rw [Polynomial.map_sub, Polynomial.map_mul, Polynomial.map_C, Polynomial.map_X, Polynomial.map_C,
    mul_sub, ← C_mul, mul_div_cancel₀ _ hB']
  simp

theorem rootPoly_isPrimitive (A B : ℕ) (hcop : Nat.Coprime A B) : (rootPoly A B).IsPrimitive := by
  intro r hr
  rw [C_dvd_iff_dvd_coeff] at hr
  have h1 := hr 1
  have h0 := hr 0
  simp only [rootPoly, coeff_sub, coeff_C, coeff_C_mul] at h1 h0
  simp at h1 h0
  have hc : IsCoprime (A : ℤ) (B : ℤ) := Nat.isCoprime_iff_coprime.2 hcop
  exact hc.isUnit_of_dvd' h0 h1

theorem exact_div {A B : ℕ} (hB : 0 < B) (hcop : Nat.Coprime A B) (P : ℤ[X])
    (hP : aeval ((A : ℚ) / B) P = 0) : ∃ P' : ℤ[X], P = rootPoly A B * P' := by
  have hdvd : (rootPoly A B).map (Int.castRingHom ℚ) ∣ P.map (Int.castRingHom ℚ) := by
    rw [rootPoly_map A B hB]
    have hB' : (B : ℚ) ≠ 0 := by exact_mod_cast hB.ne'
    refine (IsUnit.mul_left_dvd (isUnit_C.2 hB'.isUnit)).2 (dvd_iff_isRoot.2 ?_)
    rw [IsRoot, ← aeval_eq_eval_map]
    exact hP
  exact (Polynomial.IsPrimitive.Int.dvd_iff_map_cast_dvd_map_cast _ _ (rootPoly_isPrimitive A B hcop)).2 hdvd

/-! The `l1` norm -/

theorem l1_eq_sum (p : ℤ[X]) (N : ℕ) (h : p.natDegree < N) :
    l1 p = ∑ i ∈ Finset.range N, |p.coeff i| := by
  unfold l1
  apply Finset.sum_subset
  · intro i hi
    exact Finset.mem_range.2 (lt_of_le_of_lt (le_natDegree_of_mem_supp i hi) h)
  · intro i _ hi
    rw [notMem_support_iff.1 hi]; simp

theorem l1_add_le (p q : ℤ[X]) : l1 (p + q) ≤ l1 p + l1 q := by
  have hN : (p + q).natDegree < max p.natDegree q.natDegree + 1 :=
    lt_of_le_of_lt (natDegree_add_le _ _) (Nat.lt_succ_self _)
  rw [l1_eq_sum _ _ hN, l1_eq_sum p (max p.natDegree q.natDegree + 1) (by omega),
    l1_eq_sum q (max p.natDegree q.natDegree + 1) (by omega), ← Finset.sum_add_distrib]
  exact Finset.sum_le_sum fun i _ => by rw [coeff_add]; exact abs_add_le _ _

theorem l1_C_mul (a : ℤ) (p : ℤ[X]) : l1 (C a * p) = |a| * l1 p := by
  have hN : (C a * p).natDegree < p.natDegree + 1 :=
    lt_of_le_of_lt (natDegree_C_mul_le _ _) (Nat.lt_succ_self _)
  rw [l1_eq_sum _ _ hN, l1_eq_sum p (p.natDegree + 1) (Nat.lt_succ_self _), Finset.mul_sum]
  exact Finset.sum_congr rfl fun i _ => by rw [coeff_C_mul, abs_mul]

theorem l1_X_mul (p : ℤ[X]) : l1 (X * p) = l1 p := by
  have hN : (X * p).natDegree < p.natDegree + 1 + 1 := by
    have h1 := natDegree_mul_le (p := (X : ℤ[X])) (q := p)
    have h2 := natDegree_X_le (R := ℤ)
    omega
  rw [l1_eq_sum _ _ hN, l1_eq_sum p (p.natDegree + 1) (Nat.lt_succ_self _), Finset.sum_range_succ']
  simp [coeff_X_mul]

theorem l1_X_pow_mul (k : ℕ) (p : ℤ[X]) : l1 (X ^ k * p) = l1 p := by
  induction k with
  | zero => simp
  | succ k ih => rw [pow_succ, mul_comm (X ^ k) X, mul_assoc, l1_X_mul, ih]

theorem l1_monomial_mul (i : ℕ) (a : ℤ) (q : ℤ[X]) : l1 (monomial i a * q) = |a| * l1 q := by
  rw [← C_mul_X_pow_eq_monomial, mul_assoc, l1_C_mul, l1_X_pow_mul]

theorem l1_mul_le (p q : ℤ[X]) : l1 (p * q) ≤ l1 p * l1 q := by
  have key : ∀ s : Finset ℕ, l1 ((∑ i ∈ s, monomial i (p.coeff i)) * q) ≤
      (∑ i ∈ s, |p.coeff i|) * l1 q := by
    intro s
    induction s using Finset.induction_on with
    | empty => simp [l1]
    | insert i s hi ih =>
      rw [Finset.sum_insert hi, Finset.sum_insert hi, add_mul, add_mul]
      refine (l1_add_le _ _).trans ?_
      rw [l1_monomial_mul]
      linarith
  have := key p.support
  rw [← p.as_sum_support] at this
  exact this

theorem l1_neg (p : ℤ[X]) : l1 (-p) = l1 p := by
  simp [l1]

theorem l1_sub_le (p q : ℤ[X]) : l1 (p - q) ≤ l1 p + l1 q := by
  rw [sub_eq_add_neg]
  have := l1_add_le p (-q)
  rwa [l1_neg] at this

theorem l1_rootPoly_mul (A B : ℕ) (P : ℤ[X]) :
    ((B : ℤ) - A) * l1 P ≤ l1 (rootPoly A B * P) := by
  have h : C (B : ℤ) * (X * P) = rootPoly A B * P + C (A : ℤ) * P := by unfold rootPoly; ring
  have h1 : l1 (C (B : ℤ) * (X * P)) = B * l1 P := by
    rw [l1_C_mul, l1_X_mul]; simp
  have h2 := l1_add_le (rootPoly A B * P) (C (A : ℤ) * P)
  rw [← h, h1, l1_C_mul] at h2
  simp only [Nat.abs_cast] at h2
  linarith

/-! Grade and contact of integral pairs -/

theorem igrade_le_iff (u : ℤ[X] × ℤ[X]) (n : ℕ) :
    igrade u ≤ n ↔ u.1.degree ≤ n ∧ u.2.degree < n := by
  unfold igrade
  rw [max_le_iff]
  refine and_congr_right fun _ => ?_
  generalize u.2.degree = d
  induction d using WithBot.recBotCoe with
  | bot => simp
  | coe d =>
    rw [← WithBot.coe_one, ← WithBot.coe_add]
    simp only [Nat.cast_withBot, WithBot.coe_le_coe, WithBot.coe_lt_coe]
    omega

theorem igrade_smul {a : ℤ[X]} (ha : a ≠ 0) (m : ℤ[X] × ℤ[X]) :
    igrade (a • m) = (a.natDegree : WithBot ℕ) + igrade m := by
  unfold igrade
  simp only [Prod.smul_fst, Prod.smul_snd, smul_eq_mul]
  rw [degree_mul, degree_mul, degree_eq_natDegree ha, add_assoc, max_add_add_left]

theorem igrade_smul_le (p : ℤ[X]) (u : ℤ[X] × ℤ[X]) {k n : ℕ} (hp : p.natDegree ≤ k)
    (hu : igrade u ≤ n) : igrade (p • u) ≤ ((k + n : ℕ) : WithBot ℕ) := by
  by_cases h0 : p = 0
  · subst h0
    simp [igrade]
  · rw [igrade_smul h0]
    calc (p.natDegree : WithBot ℕ) + igrade u ≤ (k : WithBot ℕ) + (n : WithBot ℕ) :=
          add_le_add (by exact_mod_cast hp) hu
      _ = ((k + n : ℕ) : WithBot ℕ) := by push_cast; rfl

theorem igrade_sub_le {u u' : ℤ[X] × ℤ[X]} {N : ℕ} (hu : igrade u ≤ N) (hu' : igrade u' ≤ N) :
    igrade (u - u') ≤ N := by
  rw [igrade_le_iff] at *
  refine ⟨(degree_sub_le _ _).trans (max_le hu.1 hu'.1), ?_⟩
  exact lt_of_le_of_lt (degree_sub_le _ _) (max_lt hu.2 hu'.2)

theorem rootPoly_natDegree (A B : ℕ) (hB : 0 < B) : (rootPoly A B).natDegree = 1 := by
  have : rootPoly A B = C (B : ℤ) * X + C (-(A : ℤ)) := by
    unfold rootPoly; rw [C_neg]; ring
  rw [this]
  exact natDegree_linear (by exact_mod_cast hB.ne')

theorem rootPoly_ne_zero (A B : ℕ) (hB : 0 < B) : rootPoly A B ≠ 0 := by
  intro h
  have := rootPoly_natDegree A B hB
  rw [h] at this
  simp at this

theorem isCoprime_X_pow_rootPoly (T A B : ℕ) (hA : 0 < A) :
    IsCoprime (X ^ T : ℚ[X]) ((rootPoly A B).map (Int.castRingHom ℚ)) := by
  have hA' : (A : ℚ) ≠ 0 := by exact_mod_cast hA.ne'
  refine IsCoprime.pow_left ?_
  refine ⟨C ((B : ℚ) / A), C (-1 / (A : ℚ)), ?_⟩
  unfold rootPoly
  rw [Polynomial.map_sub, Polynomial.map_mul, Polynomial.map_C, Polynomial.map_X, Polynomial.map_C]
  have e : C ((B : ℚ) / A) * X + C (-1 / (A : ℚ)) *
      (C ((Int.castRingHom ℚ) (B : ℤ)) * X - C ((Int.castRingHom ℚ) (A : ℤ))) =
      C ((B : ℚ) / A + (-1 / (A : ℚ)) * B) * X - C ((-1 / (A : ℚ)) * A) := by
    simp only [C_add, C_mul, eq_intCast, Int.cast_natCast]; ring
  rw [e]
  have h1 : (B : ℚ) / A + (-1 / (A : ℚ)) * B = 0 := by field_simp; ring
  have h2 : (-1 / (A : ℚ)) * A = -1 := by field_simp
  rw [h1, h2]; simp

theorem contact_comb {G : ℚ[X]} {T : ℕ} {U V : ℤ[X] × ℤ[X]} (H J : ℤ[X])
    (hU : Contact G T (toQ U)) (hV : Contact G T (toQ V)) :
    Contact G T (toQ (H • V - J • U)) := by
  unfold Contact at *
  rw [toQ_sub, toQ_smul, toQ_smul]
  have : (H.map (Int.castRingHom ℚ) • toQ V - J.map (Int.castRingHom ℚ) • toQ U).1 * G -
      (H.map (Int.castRingHom ℚ) • toQ V - J.map (Int.castRingHom ℚ) • toQ U).2 =
      H.map (Int.castRingHom ℚ) * ((toQ V).1 * G - (toQ V).2) -
        J.map (Int.castRingHom ℚ) * ((toQ U).1 * G - (toQ U).2) := by
    simp only [Prod.fst_sub, Prod.snd_sub, Prod.smul_fst, Prod.smul_snd, smul_eq_mul]; ring
  rw [this]
  exact dvd_sub (hV.mul_left _) (hU.mul_left _)

theorem contact_of_div {G : ℚ[X]} {T : ℕ} (A B : ℕ) (hA : 0 < A) (W : ℤ[X] × ℤ[X])
    (h : Contact G T (toQ (rootPoly A B • W))) : Contact G T (toQ W) := by
  unfold Contact at *
  rw [toQ_smul] at h
  have e : (((rootPoly A B).map (Int.castRingHom ℚ)) • toQ W).1 * G -
      (((rootPoly A B).map (Int.castRingHom ℚ)) • toQ W).2 =
      (rootPoly A B).map (Int.castRingHom ℚ) * ((toQ W).1 * G - (toQ W).2) := by
    simp only [Prod.smul_fst, Prod.smul_snd, smul_eq_mul]; ring
  rw [e] at h
  exact (isCoprime_X_pow_rootPoly T A B hA).dvd_of_dvd_mul_left h

/-! The exact division formula -/

theorem exact_div_pair {A B : ℕ} (hB : 0 < B) (hcop : Nat.Coprime A B) (P : ℤ[X] × ℤ[X])
    (h1 : aeval ((A : ℚ) / B) P.1 = 0) (h2 : aeval ((A : ℚ) / B) P.2 = 0) :
    ∃ W : ℤ[X] × ℤ[X], P = rootPoly A B • W := by
  obtain ⟨W1, hW1⟩ := exact_div hB hcop _ h1
  obtain ⟨W2, hW2⟩ := exact_div hB hcop _ h2
  exact ⟨(W1, W2), Prod.ext hW1 hW2⟩

theorem divisionFormula_proof : divisionFormula := by
  intro G T n A B hA hAB hcop U V hUc hVc hUg hVg H J hH h1 h2
  have hB : 0 < B := by omega
  have hHne : H ≠ 0 := by rintro rfl; apply hH; simp
  obtain ⟨W, hW⟩ := exact_div_pair hB hcop (H • V - J • U) h1 h2
  refine ⟨W, hW, ?_, ?_, ?_⟩
  · exact contact_of_div A B hA W (hW ▸ contact_comb H J hUc hVc)
  · have hcomb : igrade (H • V - J • U) ≤ ((max H.natDegree J.natDegree + n : ℕ) : WithBot ℕ) := by
      apply igrade_sub_le
      · exact igrade_smul_le H V (le_max_left _ _) hVg
      · exact igrade_smul_le J U (le_max_right _ _) hUg
    rw [hW, igrade_smul (rootPoly_ne_zero A B hB), rootPoly_natDegree A B hB] at hcomb
    have : igrade W + 1 ≤ ((max H.natDegree J.natDegree + n : ℕ) : WithBot ℕ) := by
      rw [add_comm]; exact_mod_cast hcomb
    rwa [Nat.add_comm] at this
  · have hlow : ((B : ℤ) - A) * pnorm W ≤ pnorm (H • V - J • U) := by
      rw [hW]
      unfold pnorm
      have a1 := l1_rootPoly_mul A B W.1
      have a2 := l1_rootPoly_mul A B W.2
      simp only [Prod.smul_fst, Prod.smul_snd, smul_eq_mul]
      linarith
    have hup : pnorm (H • V - J • U) ≤ l1 H * pnorm V + l1 J * pnorm U := by
      unfold pnorm
      simp only [Prod.fst_sub, Prod.snd_sub, Prod.smul_fst, Prod.smul_snd, smul_eq_mul]
      have b1 := l1_sub_le (H * V.1) (J * U.1)
      have b2 := l1_sub_le (H * V.2) (J * U.2)
      have c1 := l1_mul_le H V.1
      have c2 := l1_mul_le H V.2
      have c3 := l1_mul_le J U.1
      have c4 := l1_mul_le J U.2
      nlinarith
    have hpos : (0 : ℚ) < (B : ℚ) - A := by
      have : (A : ℚ) < B := by exact_mod_cast hAB
      linarith
    rw [le_div_iff₀ hpos]
    have := hlow.trans hup
    have h3 : ((pnorm W * ((B : ℤ) - A) : ℤ) : ℚ) ≤ ((l1 H * pnorm V + l1 J * pnorm U : ℤ) : ℚ) := by
      exact_mod_cast (by linarith : pnorm W * ((B : ℤ) - A) ≤ l1 H * pnorm V + l1 J * pnorm U)
    push_cast at h3 ⊢
    exact h3

/-! The division process -/

theorem rootPoly_map_ne_zero (A B : ℕ) (hB : 0 < B) :
    (rootPoly A B).map (Int.castRingHom ℚ) ≠ 0 := by
  rw [rootPoly_map A B hB]
  have hB' : (B : ℚ) ≠ 0 := by exact_mod_cast hB.ne'
  exact mul_ne_zero (by simpa using hB') (X_sub_C_ne_zero _)

theorem rootMult_rootPoly (A B : ℕ) (hB : 0 < B) :
    ((rootPoly A B).map (Int.castRingHom ℚ)).rootMultiplicity ((A : ℚ) / B) = 1 := by
  have hB' : (B : ℚ) ≠ 0 := by exact_mod_cast hB.ne'
  rw [rootPoly_map A B hB, rootMultiplicity_mul (mul_ne_zero (by simpa using hB')
    (X_sub_C_ne_zero _)), rootMultiplicity_C, rootMultiplicity_X_sub_C_self]

theorem rootMult_D_mul {A B : ℕ} (hB : 0 < B) {c : ℚ[X]} (hc : c ≠ 0) :
    ((rootPoly A B).map (Int.castRingHom ℚ) * c).rootMultiplicity ((A : ℚ) / B) =
      1 + c.rootMultiplicity ((A : ℚ) / B) := by
  rw [rootMultiplicity_mul (mul_ne_zero (rootPoly_map_ne_zero A B hB) hc), rootMult_rootPoly A B hB]

theorem rootMult_C_mul {a : ℚ} (ha : a ≠ 0) {c : ℚ[X]} (hc : c ≠ 0) (x : ℚ) :
    (C a * c).rootMultiplicity x = c.rootMultiplicity x := by
  rw [rootMultiplicity_mul (mul_ne_zero (by simpa using ha) hc), rootMultiplicity_C, zero_add]

theorem process {G : ℚ[X]} {T A B : ℕ} (hA : 0 < A) (hAB : A < B) (hcop : Nat.Coprime A B) :
    ∀ e : ℕ, ∀ U V : ℤ[X] × ℤ[X], Contact G T (toQ U) → Contact G T (toQ V) →
      cross (toQ U) (toQ V) ≠ 0 → (cross (toQ U) (toQ V)).rootMultiplicity ((A : ℚ) / B) = e →
      ∃ k ≤ e, ∃ U' V' : ℤ[X] × ℤ[X], DivSteps A B k (U, V) (U', V') ∧ Contact G T (toQ U') ∧
        Contact G T (toQ V') ∧ specCross ((A : ℚ) / B) U' V' ≠ 0 := by
  have hB : 0 < B := by omega
  intro e
  induction e with
  | zero =>
    intro U V hUc hVc hne hm
    refine ⟨0, le_rfl, U, V, DivSteps.refl _, hUc, hVc, fun hs => ?_⟩
    rw [specCross_eq] at hs
    have := (rootMultiplicity_pos hne).2 hs
    omega
  | succ e ih =>
    intro U V hUc hVc hne hm
    by_cases hs : specCross ((A : ℚ) / B) U V = 0
    swap
    · exact ⟨0, Nat.zero_le _, U, V, DivSteps.refl _, hUc, hVc, hs⟩
    by_cases hU0 : aeval ((A : ℚ) / B) U.1 = 0 ∧ aeval ((A : ℚ) / B) U.2 = 0
    · obtain ⟨U', hU'⟩ := exact_div_pair hB hcop U hU0.1 hU0.2
      have hcr : cross (toQ U) (toQ V) =
          (rootPoly A B).map (Int.castRingHom ℚ) * cross (toQ U') (toQ V) := by
        rw [hU', toQ_smul, cross_smul_left]
      have hne' : cross (toQ U') (toQ V) ≠ 0 := fun h => hne (by rw [hcr, h, mul_zero])
      rw [hcr, rootMult_D_mul hB hne'] at hm
      obtain ⟨k, hk, U'', V'', hsteps, hc1, hc2, hsc⟩ :=
        ih U' V (contact_of_div A B hA U' (hU' ▸ hUc)) hVc hne' (by omega)
      exact ⟨k + 1, by omega, U'', V'', DivSteps.step _ _ _ _ (DivStep.left U U' V hU') hsteps,
        hc1, hc2, hsc⟩
    by_cases hV0 : aeval ((A : ℚ) / B) V.1 = 0 ∧ aeval ((A : ℚ) / B) V.2 = 0
    · obtain ⟨V', hV'⟩ := exact_div_pair hB hcop V hV0.1 hV0.2
      have hcr : cross (toQ U) (toQ V) =
          (rootPoly A B).map (Int.castRingHom ℚ) * cross (toQ U) (toQ V') := by
        rw [hV', toQ_smul, cross_smul_right]
      have hne' : cross (toQ U) (toQ V') ≠ 0 := fun h => hne (by rw [hcr, h, mul_zero])
      rw [hcr, rootMult_D_mul hB hne'] at hm
      obtain ⟨k, hk, U'', V'', hsteps, hc1, hc2, hsc⟩ :=
        ih U V' hUc (contact_of_div A B hA V' (hV' ▸ hVc)) hne' (by omega)
      exact ⟨k + 1, by omega, U'', V'', DivSteps.step _ _ _ _ (DivStep.right U V V' hV') hsteps,
        hc1, hc2, hsc⟩
    -- proportional nonzero specializations
    set w : ℚ := (A : ℚ) / B with hw
    rw [specCross] at hs
    obtain ⟨lam, hl1, hl2⟩ : ∃ lam : ℚ, aeval w V.1 = lam * aeval w U.1 ∧
        aeval w V.2 = lam * aeval w U.2 := by
      by_cases hu1 : aeval w U.1 = 0
      · have hu2 : aeval w U.2 ≠ 0 := fun h => hU0 ⟨hu1, h⟩
        have hv1 : aeval w V.1 = 0 := by
          rw [hu1, zero_mul, zero_sub, neg_eq_zero] at hs
          exact (mul_eq_zero.1 hs).resolve_right hu2
        exact ⟨aeval w V.2 / aeval w U.2, by rw [hv1, hu1]; simp, by field_simp⟩
      · refine ⟨aeval w V.1 / aeval w U.1, by field_simp, ?_⟩
        field_simp
        linear_combination hs
    set H : ℤ[X] := C (lam.den : ℤ) with hH
    set J : ℤ[X] := C lam.num with hJ
    have hden : (lam.den : ℚ) ≠ 0 := by exact_mod_cast lam.den_nz
    have hHev : aeval w H ≠ 0 := by simp [hH, hden]
    have hnum : lam.num = lam * lam.den := (Rat.mul_den_eq_num lam).symm
    have hn1 : aeval w (H * V.1 - J * U.1) = 0 := by
      simp only [map_sub, map_mul, hH, hJ, aeval_C, hl1]
      simp only [eq_intCast, Int.cast_natCast]
      rw [hnum]; ring
    have hn2 : aeval w (H * V.2 - J * U.2) = 0 := by
      simp only [map_sub, map_mul, hH, hJ, aeval_C, hl2]
      simp only [eq_intCast, Int.cast_natCast]
      rw [hnum]; ring
    obtain ⟨W, hW⟩ := exact_div_pair hB hcop (H • V - J • U) hn1 hn2
    have hcr : (rootPoly A B).map (Int.castRingHom ℚ) * cross (toQ U) (toQ W) =
        C (lam.den : ℚ) * cross (toQ U) (toQ V) := by
      rw [← cross_smul_right, ← toQ_smul, ← hW, toQ_sub, toQ_smul, toQ_smul, cross_sub_right,
        cross_smul_right, cross_smul_right, cross_self, mul_zero, sub_zero]
      simp [hH]
    have hne' : cross (toQ U) (toQ W) ≠ 0 := by
      intro h
      rw [h, mul_zero] at hcr
      exact hne ((mul_eq_zero.1 hcr.symm).resolve_left (by simp))
    have h3 : 1 + (cross (toQ U) (toQ W)).rootMultiplicity w = e + 1 := by
      rw [← rootMult_D_mul hB hne', hcr, rootMult_C_mul hden hne, hm]
    obtain ⟨k, hk, U'', V'', hsteps, hc1, hc2, hsc⟩ :=
      ih U W hUc (contact_of_div A B hA W (hW ▸ contact_comb H J hUc hVc)) hne' (by omega)
    exact ⟨k + 1, by omega, U'', V'', DivSteps.step _ _ _ _ (DivStep.comb U V W H J hHev hW) hsteps,
      hc1, hc2, hsc⟩

/-! The division count -/

theorem exists_int_poly (p : ℚ[X]) :
    ∃ d : ℤ, d ≠ 0 ∧ ∃ P : ℤ[X], P.map (Int.castRingHom ℚ) = C (d : ℚ) * p := by
  obtain ⟨b, hb, h⟩ := IsLocalization.integerNormalization_spec (nonZeroDivisors ℤ) p
  refine ⟨b, nonZeroDivisors.ne_zero hb, IsLocalization.integerNormalization (nonZeroDivisors ℤ) p, ?_⟩
  have h' : (IsLocalization.integerNormalization (nonZeroDivisors ℤ) p).map (Int.castRingHom ℚ) =
      b • p := h
  rw [h']
  ext n
  simp

theorem exists_int_pair (v : ℚ[X] × ℚ[X]) :
    ∃ c : ℚ, c ≠ 0 ∧ ∃ U : ℤ[X] × ℤ[X], toQ U = C c • v := by
  obtain ⟨d1, hd1, P1, h1⟩ := exists_int_poly v.1
  obtain ⟨d2, hd2, P2, h2⟩ := exists_int_poly v.2
  refine ⟨(d1 : ℚ) * d2, by exact_mod_cast mul_ne_zero hd1 hd2, (C d2 * P1, C d1 * P2), ?_⟩
  refine Prod.ext ?_ ?_
  · simp only [toQ_fst, Polynomial.map_mul, Polynomial.map_C, h1, Prod.smul_fst, smul_eq_mul]
    simp only [eq_intCast, C_mul]; ring
  · simp only [toQ_snd, Polynomial.map_mul, Polynomial.map_C, h2, Prod.smul_snd, smul_eq_mul]
    simp only [eq_intCast, C_mul]; ring

theorem cross_dvd_all {j : ℕ} {v : Fin j → ℚ[X] × ℚ[X]} {D : ℚ[X]} (hF : IsCrossGcd v D)
    (i l : Fin j) : D ∣ cross (v i) (v l) := by
  rcases lt_trichotomy i l with h | rfl | h
  · exact (hF _).1 dvd_rfl i l h
  · rw [cross_self]; exact dvd_zero _
  · rw [cross_comm]; exact (dvd_neg).2 ((hF _).1 dvd_rfl l i h)

theorem exists_min_cross {j : ℕ} {v : Fin j → ℚ[X] × ℚ[X]} {T : ℕ} {F : ℚ[X]}
    (hrank : RankTwo v) (hF : IsCrossGcd v (X ^ T * F)) (w : ℚ) (hw : w ≠ 0) :
    ∃ i l : Fin j, i < l ∧ cross (v i) (v l) ≠ 0 ∧
      (cross (v i) (v l)).rootMultiplicity w = F.rootMultiplicity w := by
  obtain ⟨i0, l0, hne⟩ := exists_cross_ne_zero hrank
  have hF0 : F ≠ 0 := by
    rintro rfl
    rw [mul_zero] at hF
    exact hne (zero_dvd_iff.1 (cross_dvd_all hF i0 l0))
  have hDne : (X ^ T * F : ℚ[X]) ≠ 0 := mul_ne_zero (pow_ne_zero _ X_ne_zero) hF0
  have hXT : (X ^ T : ℚ[X]).rootMultiplicity w = 0 :=
    rootMultiplicity_eq_zero (by simp [IsRoot, hw])
  have hD : (X ^ T * F : ℚ[X]).rootMultiplicity w = F.rootMultiplicity w := by
    rw [rootMultiplicity_mul hDne, hXT, zero_add]
  have hex : ∃ i l : Fin j, i < l ∧ ¬ (X - C w) ^ (F.rootMultiplicity w + 1) ∣ cross (v i) (v l) := by
    by_contra hcon
    push Not at hcon
    have := (le_rootMultiplicity_iff hDne).2 ((hF _).2 hcon)
    omega
  obtain ⟨i, l, hlt, hnd⟩ := hex
  have hc0 : cross (v i) (v l) ≠ 0 := fun h => hnd (by rw [h]; exact dvd_zero _)
  refine ⟨i, l, hlt, hc0, le_antisymm ?_ ?_⟩
  · exact (rootMultiplicity_le_iff hc0 w _).2 hnd
  · rw [← hD]
    exact (le_rootMultiplicity_iff hc0).2
      ((pow_rootMultiplicity_dvd _ w).trans (cross_dvd_all hF i l))

theorem divisionCount_proof : divisionCount := by
  intro G T n j _ _ v hind hgr hcon hrank F hF A B hA hAB hcop
  have hw : ((A : ℚ) / B) ≠ 0 := by
    have : (0 : ℚ) < A := by exact_mod_cast hA
    have : (0 : ℚ) < B := by exact_mod_cast (hA.trans hAB)
    positivity
  obtain ⟨i, l, hlt, hc0, hmult⟩ := exists_min_cross hrank hF _ hw
  obtain ⟨c, hc, U, hU⟩ := exists_int_pair (v i)
  obtain ⟨d, hd, V, hV⟩ := exists_int_pair (v l)
  have hcr : cross (toQ U) (toQ V) = C (c * d) * cross (v i) (v l) := by
    rw [hU, hV, cross_smul_left, cross_smul_right, C_mul]; ring
  have hcd : c * d ≠ 0 := mul_ne_zero hc hd
  have hne : cross (toQ U) (toQ V) ≠ 0 := by
    rw [hcr]; exact mul_ne_zero (by simpa using hcd) hc0
  have hm : (cross (toQ U) (toQ V)).rootMultiplicity ((A : ℚ) / B) =
      F.rootMultiplicity ((A : ℚ) / B) := by
    rw [hcr, rootMult_C_mul hcd hc0, hmult]
  have hUc : Contact G T (toQ U) := by
    rw [hU]
    unfold Contact at *
    have := hcon i
    have e : (C c • v i).1 * G - (C c • v i).2 = C c * ((v i).1 * G - (v i).2) := by
      simp only [Prod.smul_fst, Prod.smul_snd, smul_eq_mul]; ring
    rw [e]; exact this.mul_left _
  have hVc : Contact G T (toQ V) := by
    rw [hV]
    unfold Contact at *
    have := hcon l
    have e : (C d • v l).1 * G - (C d • v l).2 = C d * ((v l).1 * G - (v l).2) := by
      simp only [Prod.smul_fst, Prod.smul_snd, smul_eq_mul]; ring
    rw [e]; exact this.mul_left _
  obtain ⟨k, hk, U', V', hsteps, hc1, hc2, hsc⟩ :=
    process hA hAB hcop _ U V hUc hVc hne hm
  exact ⟨i, l, hlt, U, V, ⟨c, d, hc, hd, by rw [hU]; exact Prod.ext (by simp [Polynomial.smul_eq_C_mul]) (by simp [Polynomial.smul_eq_C_mul]),
    by rw [hV]; exact Prod.ext (by simp [Polynomial.smul_eq_C_mul]) (by simp [Polynomial.smul_eq_C_mul])⟩, k, hk, U', V', hsteps, hc1, hc2, hsc⟩

theorem claim : statement :=
  ⟨degreeBound_proof, oneFlipBound_proof, divisionCount_proof, divisionFormula_proof⟩

end Collatz.L10759
