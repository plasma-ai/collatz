/-
Collatz/ModelsComputation/L9493_ExpandingRegisterObstruction/Expanding.lean -- the
expanding register readouts (part (i)) of claim L9493.

Wiki claim: wiki/theory/models_computation/L9493_expanding_register_obstruction.

Sections 1 and 2 of the card's proof. With the last charge near the top,
`c P_L ≤ h(n) ≤ C' P_L` on long units (equation (6)), so
`log h = g + O(1)` with `g = SUM_i log lambda(q_i,d_i)` (equation (7)), and
weak monotonicity of `h` gives `g` a bounded loss along trajectories
(equation (8)). Steering under that loss gives `g` one common mean `mu` on the
unit-reachable closed states, and `mu ≥ log lambda_min > 0` since every
digit weight is at least `log lambda_min`. The averaged window contradiction
then excludes the payment.
-/
import Collatz.ModelsComputation.L9493_ExpandingRegisterObstruction.Register
import Collatz.ModelsComputation.L9493_ExpandingRegisterObstruction.Steer

namespace Collatz.L9493

open L9491

namespace RegisterReadout

variable {Q : Type}

theorem length_numeral_ge {C n : ℕ} (hn : 6 ^ C ≤ n) : C + 1 ≤ (numeral 6 n).length := by
  rw [numeral_eq_pad_append (by norm_num) C hn, List.length_append, length_pad]
  have hpos : 0 < n / 6 ^ C := Nat.div_pos hn (by positivity)
  rw [numeral_eq (by norm_num) hpos, List.length_cons]
  omega

theorem cost_ge (R : RegisterReadout Q) {lmin : ℝ} (hl : ∀ q d, lmin ≤ R.mult q d)
    (hl1 : 1 < lmin) (q : Q) (w : List (Fin 6)) :
    w.length * Real.log lmin ≤ R.logReadout.cost q w := by
  induction w generalizing q with
  | nil => simp [Readout.cost]
  | cons d w ih =>
    simp only [Readout.cost, List.length_cons]
    have h1 := ih (R.logReadout.step q d)
    have h2 : Real.log lmin ≤ R.logReadout.weight q d :=
      Real.log_le_log (by linarith) (hl q d)
    push_cast
    linarith

set_option maxHeartbeats 4000000 in
/-- Part (i): no admissible register readout pays all unit edges. -/
theorem not_pays [Fintype Q] (R : RegisterReadout Q) (hA : R.Admissible) : ¬ Pays R.value := by
  classical
  intro hp
  have hne : (Finset.univ : Finset (Q × Fin 6)).Nonempty := ⟨(R.start, 0), Finset.mem_univ _⟩
  have hQne : (Finset.univ : Finset Q).Nonempty := ⟨R.start, Finset.mem_univ _⟩
  obtain ⟨pmin, -, hpmin⟩ :=
    Finset.exists_min_image Finset.univ (fun p : Q × Fin 6 => R.mult p.1 p.2) hne
  obtain ⟨pmax, -, hpmax⟩ :=
    Finset.exists_max_image Finset.univ (fun p : Q × Fin 6 => R.mult p.1 p.2) hne
  obtain ⟨pw, -, hpw⟩ :=
    Finset.exists_max_image Finset.univ (fun p : Q × Fin 6 => R.weight p.1 p.2) hne
  obtain ⟨qf, -, hqf⟩ := Finset.exists_max_image Finset.univ R.final hQne
  set lmin := R.mult pmin.1 pmin.2 with hlmin
  set lmax := R.mult pmax.1 pmax.2 with hlmax
  set wmax := R.weight pw.1 pw.2 with hwmax
  set τmax := R.final qf with hτmax
  have hl : ∀ q d, lmin ≤ R.mult q d := fun q d => hpmin (q, d) (Finset.mem_univ _)
  have hl1 : 1 < lmin := hA.2.2 _ _
  have hL : ∀ q d, R.mult q d ≤ lmax := fun q d => hpmax (q, d) (Finset.mem_univ _)
  have hL1 : 1 < lmax := lt_of_lt_of_le hl1 (hl pmax.1 pmax.2)
  have hwm : ∀ q d, R.weight q d ≤ wmax := fun q d => hpw (q, d) (Finset.mem_univ _)
  have hwm0 : 0 ≤ wmax := hA.1 _ _
  have hτ : ∀ q, R.final q ≤ τmax := fun q => hqf q (Finset.mem_univ _)
  have hτ0 : 0 ≤ τmax := hA.2.1 _
  -- the smallest positive weight
  set Pset : Finset ℝ := ((Finset.univ.image fun p : Q × Fin 6 => R.weight p.1 p.2) ∪
    Finset.univ.image R.final).filter (0 < ·) with hPset
  by_cases hP : Pset.Nonempty
  swap
  · -- without a positive weight the readout vanishes
    have hw0 : ∀ q d, R.weight q d = 0 := by
      intro q d
      rcases (hA.1 q d).lt_or_eq with h | h
      · exact absurd ⟨_, Finset.mem_filter.mpr ⟨Finset.mem_union_left _
          (Finset.mem_image_of_mem (fun p : Q × Fin 6 => R.weight p.1 p.2)
            (Finset.mem_univ (q, d))), h⟩⟩ hP
      · exact h.symm
    have hf0 : ∀ q, R.final q = 0 := by
      intro q
      rcases (hA.2.1 q).lt_or_eq with h | h
      · exact absurd ⟨_, Finset.mem_filter.mpr ⟨Finset.mem_union_right _
          (Finset.mem_image_of_mem R.final (Finset.mem_univ q)), h⟩⟩ hP
      · exact h.symm
    have hz : ∀ (w : List (Fin 6)) (q : Q), R.hw q w = 0 := by
      intro w
      induction w with
      | nil => intro q; rw [hw_nil, hf0]
      | cons d w ih => intro q; rw [hw_cons, hw0, ih]; ring
    have := hp 5 (by norm_num) (by norm_num)
    rw [value_eq, value_eq, hz, hz] at this
    norm_num at this
  set δ := Pset.min' hP with hδdef
  have hδ : 0 < δ := (Finset.mem_filter.mp (Pset.min'_mem hP)).2
  have hδw : ∀ q d, 0 < R.weight q d → δ ≤ R.weight q d := fun q d h =>
    Pset.min'_le _ (Finset.mem_filter.mpr ⟨Finset.mem_union_left _
      (Finset.mem_image_of_mem (fun p : Q × Fin 6 => R.weight p.1 p.2)
        (Finset.mem_univ (q, d))), h⟩)
  have hδf : ∀ q, 0 < R.final q → δ ≤ R.final q := fun q h =>
    Pset.min'_le _ (Finset.mem_filter.mpr ⟨Finset.mem_union_right _
      (Finset.mem_image_of_mem R.final (Finset.mem_univ q)), h⟩)
  set C := Fintype.card Q + 1 with hC
  set c := wmax / (lmin - 1) with hc
  have hc0 : 0 ≤ c := div_nonneg hwm0 (by linarith)
  have hcw : ∀ q d, R.weight q d ≤ c * (lmin - 1) := by
    intro q d
    rw [hc, div_mul_cancel₀ _ (by linarith)]
    exact hwm q d
  -- equation (6): the output against the growth
  have hupper : ∀ n, R.value n ≤ (c + τmax + 1) * R.growth R.start (numeral 6 n) := by
    intro n
    rw [value_eq]
    unfold hw
    have h1 := charge_le hA hl hcw hc0 R.start (numeral 6 n)
    have h2 := hτ (R.logReadout.run R.start (numeral 6 n))
    have h3 := one_le_growth hA R.start (numeral 6 n)
    nlinarith
  have hlower : ∀ n, 0 < n → ¬ 3 ∣ n → 6 ^ C ≤ n →
      δ * R.growth R.start (numeral 6 n) ≤ lmax ^ C * R.value n := by
    intro n hn h3 hnC
    set w := numeral 6 n with hw
    have hlen := length_numeral_ge hnC
    rw [← hw] at hlen
    set u := w.take (w.length - C)
    set v := w.drop (w.length - C)
    have hnum : numeral 6 n = u ++ v := (List.take_append_drop _ _).symm
    have hv : v.length = Fintype.card Q + 1 := by simp [v]; omega
    have hu : u ≠ [] := by
      intro h; have := congrArg List.length h; simp [u] at this; omega
    have hne := last_charge hA hp hδ hδw hδf hl hl1 hn h3 hnum hu hv
    have hge := (hw_dichotomy hA hδw hδf (R.logReadout.run R.start u) v).resolve_left hne
    have e1 : R.value n = R.charge R.start u +
        R.growth R.start u * R.hw (R.logReadout.run R.start u) v := by
      rw [value_eq, hnum, hw_append]
    have e2 : R.growth R.start w = R.growth R.start u *
        R.growth (R.logReadout.run R.start u) v := by
      rw [show w = u ++ v from hnum, growth_append]
    have g1 := one_le_growth hA R.start u
    have g2 := growth_le hA hL (R.logReadout.run R.start u) v
    rw [hv, ← hC] at g2
    have c1 := charge_nonneg hA R.start u
    have hlC : 0 < lmax ^ C := by positivity
    rw [e2, e1]
    have h1 : δ * (R.growth R.start u * R.growth (R.logReadout.run R.start u) v) ≤
        δ * (R.growth R.start u * lmax ^ C) :=
      mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left g2 (by linarith)) hδ.le
    have h2 : R.growth R.start u * δ ≤
        R.growth R.start u * R.hw (R.logReadout.run R.start u) v :=
      mul_le_mul_of_nonneg_left hge (by linarith)
    have h3 : lmax ^ C * (R.growth R.start u * δ) ≤
        lmax ^ C * (R.charge R.start u + R.growth R.start u * R.hw (R.logReadout.run R.start u) v) :=
      mul_le_mul_of_nonneg_left (by linarith) hlC.le
    have e3 : δ * (R.growth R.start u * lmax ^ C) = lmax ^ C * (R.growth R.start u * δ) := by ring
    linarith
  -- equation (7): `log h = g + O(1)`
  set g := R.logReadout with hgdef
  set A₁ := Real.log (c + τmax + 1) - Real.log δ + C * Real.log lmax with hA₁
  have hlogup : ∀ n, 0 < R.value n → Real.log (R.value n) ≤ Real.log (c + τmax + 1) + g.value n := by
    intro n hv
    rw [logReadout_value hA, ← Real.log_mul (by positivity)
      (by linarith [one_le_growth hA R.start (numeral 6 n)])]
    exact Real.log_le_log hv (hupper n)
  have hloglo : ∀ n, 0 < n → ¬ 3 ∣ n → 6 ^ C ≤ n →
      0 < R.value n ∧ g.value n + Real.log δ - C * Real.log lmax ≤ Real.log (R.value n) := by
    intro n hn h3 hnC
    have h1 := hlower n hn h3 hnC
    have hg1 := one_le_growth hA R.start (numeral 6 n)
    have hv : 0 < R.value n := by
      have : 0 < lmax ^ C * R.value n := lt_of_lt_of_le (by positivity) h1
      exact pos_of_mul_pos_right this (by positivity)
    refine ⟨hv, ?_⟩
    have h2 := Real.log_le_log (by positivity) h1
    rw [Real.log_mul hδ.ne' (by linarith), Real.log_mul (by positivity) hv.ne', Real.log_pow,
      ← logReadout_value hA] at h2
    linarith
  -- equation (8): a bounded loss along trajectories
  have hbl : ∀ x N, ¬ 3 ∣ x → 2 ^ (N + 1) ≤ x → 6 ^ C ≤ collatzT^[N] x →
      g.value (collatzT^[N] x) ≤ g.value x + |A₁| := by
    intro x N hx3 hxN hy
    have hy3 := not_three_dvd_iterate hx3 N
    have hypos : 0 < collatzT^[N] x := lt_of_lt_of_le (by positivity) hy
    have hdesc := pays_descent hp hx3 N hxN
    obtain ⟨hv, hlo⟩ := hloglo _ hypos hy3 hy
    have hvx : 0 < R.value x := lt_of_lt_of_le hv hdesc
    have h1 := Real.log_le_log hv hdesc
    have h2 := hlogup x hvx
    have := le_abs_self A₁
    linarith
  -- the readout `g`
  have hgM : g.Nonneg := ⟨fun q d => Real.log_nonneg (hA.2.2 q d).le, fun _ => le_rfl⟩
  set Wg := Real.log lmax with hWg
  have hWg0 : 0 ≤ Wg := Real.log_nonneg hL1.le
  have hgW : ∀ q d, g.weight q d ≤ Wg := fun q d =>
    Real.log_le_log (by linarith [hA.2.2 q d]) (hL q d)
  have hgWf : ∀ q, g.final q ≤ Wg := fun _ => hWg0
  obtain ⟨S, k₀, μ, C', hcl, hSmem, hμ0, hμW, hC', hdev⟩ :=
    mixed_common_mean_loss (α := 1) (β := 1) le_rfl le_rfl (B := 6) (by norm_num) g hgM hgW hgWf
      hWg0 (abs_nonneg A₁) hbl
  -- the common mean is at least `log lambda_min`
  have hq₀ : g.run g.start (pad 6 (max k₀ 1) 1) ∈ S :=
    hSmem _ (le_max_left _ _) (le_max_right _ _) 1 (by norm_num)
  have hlmin0 : 0 < Real.log lmin := Real.log_pos hl1
  have hmean : ∀ L : ℕ, L * Real.log lmin ≤ meanCost g (g.run g.start (pad 6 (max k₀ 1) 1)) L := by
    intro L
    rw [meanCost, ← avgW_const (B := 6) L (L * Real.log lmin)]
    refine avgW_mono fun w hw => ?_
    have := cost_ge R hl hl1 (g.run g.start (pad 6 (max k₀ 1) 1)) w
    rw [hw] at this
    exact this
  have hμpos : 0 < μ := by
    by_contra hcon
    push Not at hcon
    obtain ⟨L, hL⟩ : ∃ L : ℕ, L = ⌈C' / Real.log lmin⌉₊ + 1 := ⟨_, rfl⟩
    have h1 := hmean L
    have h2 := hdev _ hq₀ L
    rw [abs_le] at h2
    have h3 : C' / Real.log lmin < L := by
      rw [hL]; push_cast; linarith [Nat.le_ceil (C' / Real.log lmin)]
    rw [div_lt_iff₀ hlmin0] at h3
    have : μ * L ≤ 0 := mul_nonpos_of_nonpos_of_nonneg hcon (Nat.cast_nonneg _)
    linarith
  -- the averaged window contradiction
  refine core_contra g.value (c₀ := μ) (κ := 0) (D := Wg + |A₁|) hμpos (by positivity)
    (max k₀ 1) (6 ^ C) ?_ ?_
  · intro ε hε
    set s := (S.card : ℝ) with hs
    have hs0 : 0 ≤ s := Nat.cast_nonneg _
    set V := Wg ^ 2 + 2 * Wg * C' with hV
    have hV0 : 0 ≤ V := by positivity
    set ε' := ε / (2 * (s + 1)) with hε'
    have hε'0 : 0 < ε' := by positivity
    obtain ⟨ℓ, hℓ⟩ : ∃ ℓ : ℕ, ℓ = ⌈2 * s * V / (ε' * ε)⌉₊ + 1 := ⟨_, rfl⟩
    have hℓ1 : 1 ≤ ℓ := by omega
    have hℓr : 2 * s * V / (ε' * ε) ≤ ℓ := by
      rw [hℓ]; push_cast; linarith [Nat.le_ceil (2 * s * V / (ε' * ε))]
    refine ⟨ℓ, hℓ1, μ * ℓ, devSum g S μ, le_rfl, devSum_nonneg μ, ?_, by positivity, ?_, ?_⟩
    · have h1 := avgW_devSum hcl hgM hgW hμ0 hμW hC' hdev hε'0 ℓ
      rw [← hs, ← hV] at h1
      have h2 : s * (ε' * ℓ) ≤ ε * ℓ / 2 := by
        have e : s * (ε' * ℓ) = ε * ℓ / 2 * (s / (s + 1)) := by rw [hε']; field_simp
        rw [e]
        have : s / (s + 1) ≤ 1 := by rw [div_le_one (by positivity)]; linarith
        have : 0 ≤ ε * ℓ / 2 := by positivity
        nlinarith
      have h3 : s * (V / ε') ≤ ε * ℓ / 2 := by
        rw [div_le_iff₀ (by positivity)] at hℓr
        have e : s * (V / ε') = s * V / ε' := by ring
        rw [e, div_le_iff₀ hε'0]
        nlinarith
      nlinarith
    · intro x i₀ J τ hk hx3 _ hxhi
      have hup := value_upper (by norm_num) hcl hgM hgW hgWf μ i₀ J ℓ τ hxhi
        (hSmem i₀ (le_of_max_le_left hk) (le_of_max_le_right hk) x hx3)
      have hi0 : (0 : ℝ) ≤ i₀ := Nat.cast_nonneg _
      have hτ0 : (0 : ℝ) ≤ τ := Nat.cast_nonneg _
      have e : μ * ((J * ℓ : ℕ) : ℝ) = J * (μ * ℓ + 0) := by push_cast; ring
      have hAa := abs_nonneg A₁
      have : Wg * i₀ + Wg * τ + Wg ≤ (Wg + |A₁|) * (i₀ + τ + 1) := by nlinarith
      linarith
    · intro x i₀ J hk hx3 hxlo
      have hlow := value_lower (by norm_num) hcl hgM μ i₀ J ℓ hxlo
        (hSmem i₀ (le_of_max_le_left hk) (le_of_max_le_right hk) x hx3)
      have hi0 : (0 : ℝ) ≤ i₀ := Nat.cast_nonneg _
      have e : μ * ((J * ℓ : ℕ) : ℝ) = J * (μ * ℓ - 0) := by push_cast; ring
      have : 0 ≤ (Wg + |A₁|) * (i₀ + 1) := by positivity
      linarith
  · intro R' u hu
    have hu1 : 1 ≤ u := le_trans (Nat.one_le_pow _ _ (by norm_num)) hu
    have hT : 6 ^ C ≤ 3 ^ (R' + 1) * u - 1 := by
      have : 3 ≤ 3 ^ (R' + 1) := Nat.le_self_pow (by omega) 3
      have : 3 * u ≤ 3 ^ (R' + 1) * u := Nat.mul_le_mul_right _ this
      omega
    have hT3 : ¬ 3 ∣ 3 ^ (R' + 1) * u - 1 := by
      have h1 : 3 ∣ 3 ^ (R' + 1) * u := Dvd.dvd.mul_right (dvd_pow_self 3 (by omega)) _
      have h2 : 1 ≤ 3 ^ (R' + 1) * u := le_trans hu1 (Nat.le_mul_of_pos_left _ (by positivity))
      omega
    obtain ⟨hv, hlo⟩ := hloglo _ (lt_of_lt_of_le (by positivity) hT) hT3 hT
    have hc := odd_chain hp hu1 R'
    have hvs : R.value (3 ^ (R' + 1) * u - 1) ≤ R.value (3 * 2 ^ R' * u - 1) := by
      have : (0 : ℝ) ≤ R' := Nat.cast_nonneg _
      linarith
    have h1 := Real.log_le_log hv hvs
    have h2 := hlogup _ (lt_of_lt_of_le hv hvs)
    have := le_abs_self A₁
    linarith

end RegisterReadout

/-- Part (i). -/
theorem registerPart_holds : registerPart := fun _ _ R hA => R.not_pays hA

end Collatz.L9493
