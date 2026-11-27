/-
Collatz/ModelsComputation/L10430_QuadraticBlockTransport/Proof.lean -- proof of
claim L10430.

Wiki claim: wiki/theory/models_computation/pair_trace/L10430_quadratic_block_transport
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Child states: appending `3 * 2^n` to a source `m` gives the state
  `(r + q, q)` of `(r, q)` (`stateOf_shift`), and the two siblings go to
  `Ev` and `Od` of the parent state in the order fixed by the parity of
  `r` (`stateOf_succ`, `children`). With the weights `muWt_succ` this is
  `muState (n + 1) = Jp (muState n)` (`muState_succ`).
* Atoms: `J` and `Jp` are the weighted pushforwards `Lw` over the two
  children (`J_eq`, `Jp_eq`), which carry a finite atomic measure to
  the atomic measure on the branch tree (`Lw_atoms`), so `H_n` and `V_n`
  are step functions of the same grandchild phases (`Hn_eq`, `Vn_eq`),
  and the phase image is the L10429 measure (`map_phase_muState`).
* Exact forcing: `F_{mu_{n+2}} = H_n + V_n` (`cdf_muMeasure_succ_succ`),
  every product of step functions is integrable (`step_int`), and
  expanding the square splits `E_{n+2}` into the `H_n^2` integral and
  `Gamma_n` (`E_succ_succ`).
* Fair split: the odd child sits at the ideal phase or to its right
  (`phase_cases`), so at most one of the four grandchildren of a state
  lies below `1/4` and then only for the ideal one (`child_sum_le`,
  `grand_sum_le`); hence `H_n(t) <= F_{mu_n}(4t)/4` for `t <= 1/4`
  (`Hn_le_quarter`) and `H_n <= 1` (`Hn_le_one`). The substitution
  `u = 4t` and `integral_{1/4}^1 t^(-3) = 15/2` give the recurrence
  (`HH_le_cut`, `recurrence`).
* Old pairs: sources of `M (n + 2)` outside `M n` are at least
  `3 * 2^n`, and `theta >= m` puts every pair involving one at
  `max theta >= 3 * 2^n`; the total mass `2^(n+2) kappa^(n+2)` bounds
  the sum of such pairs by `(16/9) kappa^(2n+4)` (`D_sub_Dold_le`).
* Conditional consequence: either premise forces
  `E_{n+2} <= (1 + a/(n+1)) E_n + eps_n` with `eps` summable
  (`premise_rec`); the parity subsequences then grow like
  `n^(a/2)` (`growth_aux`, `E_growth`), so `h_n(y)^2 <= D_n` is
  `o(n^(2/9))` for every source `y` and L10427 gives a bounded orbit
  (`little_o_of_bound`, `bounded_of_premise`). Every positive start
  reaches a number `2 mod 3` after its first odd step
  (`exists_two_mod_three`), whose bounded orbit excludes divergence
  (`not_divergent_of_bounded`).
-/
import Collatz.ModelsComputation.L10430_QuadraticBlockTransport.Statement
import Collatz.ModelsComputation.L10429_OrderedPairEnergy.Proof
import Collatz.ModelsComputation.L10427_IntegerEnergyConsumer.Proof

namespace Collatz.L10430

open Filter Topology MeasureTheory Collatz.L10427 Collatz.L10429

/-! The child states of a state -/

theorem orbit_succ_back (m n : ℕ) : orbit m (n + 1) = collatzT (orbit m n) :=
  Function.iterate_succ_apply' _ _ _

theorem oddCount_succ_back (m n : ℕ) :
    oddCount m (n + 1) = oddCount m n + (if orbit m n % 2 = 1 then 1 else 0) := by
  unfold oddCount
  rw [Finset.range_add_one, Finset.filter_insert]
  by_cases h : orbit m n % 2 = 1
  · simp only [h, ite_true]
    rw [Finset.card_insert_of_notMem (by simp)]
  · simp [h]

theorem stateOf_succ (n m : ℕ) :
    stateOf (n + 1) m =
      if (stateOf n m).1 % 2 = 1 then Od (stateOf n m) else Ev (stateOf n m) := by
  unfold stateOf Ev Od
  rw [orbit_succ_back, oddCount_succ_back]
  by_cases h : orbit m n % 2 = 1
  · simp only [h, ite_true, collatzT_of_odd h]
    refine Prod.ext ?_ ?_
    · simp
    · simp [pow_succ]; ring
  · have h0 : orbit m n % 2 = 0 := by omega
    simp only [h, ite_false, collatzT_of_even h0]
    refine Prod.ext ?_ ?_
    · simp [h0]
    · simp

theorem stateOf_shift (n m : ℕ) :
    stateOf n (m + 2 ^ n * 3) = ((stateOf n m).1 + (stateOf n m).2, (stateOf n m).2) := by
  unfold stateOf
  obtain ⟨h1, h2⟩ := orbit_shift n m 3
  rw [h1, h2]
  refine Prod.ext ?_ ?_
  · simp [pow_succ]
  · rfl

theorem stateOf_snd_odd (n m : ℕ) : (stateOf n m).2 % 2 = 1 := by
  unfold stateOf
  exact Nat.odd_iff.mp (Odd.pow (by decide))

theorem stateOf_fst_pos {n m : ℕ} (hm : 0 < m) : 0 < (stateOf n m).1 :=
  orbit_pos hm n

theorem Ev_odd_snd (z : ℕ × ℕ) : (Ev z).2 = z.2 := rfl

theorem Od_snd (z : ℕ × ℕ) : (Od z).2 = 3 * z.2 := rfl

theorem children (n m : ℕ) :
    (stateOf (n + 1) m, stateOf (n + 1) (m + 2 ^ n * 3)) =
      if (stateOf n m).1 % 2 = 1 then (Od (stateOf n m), Ev (stateOf n m))
      else (Ev (stateOf n m), Od (stateOf n m)) := by
  have hq := stateOf_snd_odd n m
  have hs := stateOf_shift n m
  rw [stateOf_succ, stateOf_succ, hs]
  generalize stateOf n m = z at hq hs ⊢
  obtain ⟨r, q⟩ := z
  simp only at hq ⊢
  by_cases h : r % 2 = 1
  · have h' : (r + q) % 2 = 0 := by omega
    have h'' : ¬ (r + q) % 2 = 1 := by omega
    simp only [h, h'', ite_true, ite_false]
    refine Prod.ext rfl ?_
    simp only [Ev, h, h']
    refine Prod.ext ?_ rfl
    omega
  · have h0 : r % 2 = 0 := by omega
    have h' : (r + q) % 2 = 1 := by omega
    simp only [h, h', ite_true, ite_false]
    refine Prod.ext rfl ?_
    simp only [Od, h0, h']
    refine Prod.ext ?_ rfl
    omega

/-! Atomic measures and the operators `J`, `J_p` -/

/-- The two child maps indexed by `Bool`: `true` is `Od`, `false` is `Ev`. -/
def ch (b : Bool) (z : ℕ × ℕ) : ℕ × ℕ :=
  if b then Od z else Ev z

/-- A finite atomic measure on states. -/
noncomputable def atoms {ι : Type} (s : Finset ι) (c : ι → ℝ) (z : ι → ℕ × ℕ) :
    Measure (ℕ × ℕ) :=
  ∑ i ∈ s, ENNReal.ofReal (c i) • Measure.dirac (z i)

/-- The weighted pushforward combination `sum_b w_b (ch b)_* nu`. -/
noncomputable def Lw (w : Bool → ℝ) (ν : Measure (ℕ × ℕ)) : Measure (ℕ × ℕ) :=
  ∑ b : Bool, ENNReal.ofReal (w b) • ν.map (ch b)

theorem ch_true : ch true = Od := by
  funext z; simp [ch]

theorem ch_false : ch false = Ev := by
  funext z; simp [ch]

/-- The weights of `J_p`. -/
noncomputable def wP (b : Bool) : ℝ :=
  if b then cc / (1 + cc) else 1 / (1 + cc)

theorem cc_pos : 0 < cc := by
  unfold cc; positivity

theorem wP_nonneg (b : Bool) : 0 ≤ wP b := by
  have := cc_pos
  unfold wP; split_ifs <;> positivity

theorem measurable_state {β : Type} [MeasurableSpace β] (f : ℕ × ℕ → β) : Measurable f :=
  measurable_of_countable f

theorem J_eq (ν : Measure (ℕ × ℕ)) : J ν = Lw (fun _ => 1 / 2) ν := by
  unfold J Lw
  have h : ENNReal.ofReal (1 / 2) = (2 : ENNReal)⁻¹ := by
    rw [one_div, ENNReal.ofReal_inv_of_pos (by norm_num)]; simp
  rw [Fintype.sum_bool, smul_add, add_comm]
  rw [ch_true, ch_false, h]

theorem Jp_eq (ν : Measure (ℕ × ℕ)) : Jp ν = Lw wP ν := by
  have := cc_pos
  unfold Jp Lw
  rw [Fintype.sum_bool, smul_add, smul_smul, ← ENNReal.ofReal_mul (by positivity), add_comm]
  rw [ch_true, ch_false]
  simp only [wP, ite_true, ite_false, Bool.false_eq_true]
  congr 3
  ring

theorem map_atoms {ι : Type} (s : Finset ι) (c : ι → ℝ) (z : ι → ℕ × ℕ) (f : ℕ × ℕ → ℕ × ℕ) :
    (atoms s c z).map f = atoms s c (fun i => f (z i)) := by
  classical
  unfold atoms
  induction s using Finset.induction_on with
  | empty => simp
  | insert a s ha ih =>
    rw [Finset.sum_insert ha, Finset.sum_insert ha, Measure.map_add _ _ (measurable_state f),
      ih, Measure.map_smul, Measure.map_dirac' (measurable_state f)]
    exact (measurable_state f).aemeasurable

theorem Lw_atoms {ι : Type} (w : Bool → ℝ) (hw : ∀ b, 0 ≤ w b) (s : Finset ι) (c : ι → ℝ)
    (z : ι → ℕ × ℕ) :
    Lw w (atoms s c z) =
      atoms (s ×ˢ (Finset.univ : Finset Bool)) (fun p => w p.2 * c p.1)
        (fun p => ch p.2 (z p.1)) := by
  unfold Lw
  simp_rw [map_atoms]
  unfold atoms
  rw [Finset.sum_product]
  simp_rw [Finset.smul_sum]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun b _ => ?_
  rw [smul_smul, ← ENNReal.ofReal_mul (hw b)]

/-! The state measure at depth `n + 1` is `J_p` of the one at depth `n` -/

theorem muWt_eq (n m : ℕ) : muWt n m = cc ^ oddCount m n / (1 + cc) ^ n := by
  unfold muWt cc
  rw [three_rpow_oddCount]

theorem muWt_succ (n m : ℕ) :
    muWt (n + 1) m =
      (if (stateOf n m).1 % 2 = 1 then cc else 1) / (1 + cc) * muWt n m := by
  have := cc_pos
  rw [muWt_eq, muWt_eq, oddCount_succ_back]
  show _ = (if orbit m n % 2 = 1 then cc else 1) / (1 + cc) * _
  by_cases h : orbit m n % 2 = 1
  · simp only [h, ite_true, pow_succ]
    field_simp
  · simp only [h, ite_false, add_zero, pow_succ]
    field_simp

theorem muWt_shift (n m : ℕ) : muWt n (m + 2 ^ n * 3) = muWt n m := by
  rw [muWt_eq, muWt_eq, (orbit_shift n m 3).2]

theorem M_succ (n : ℕ) :
    M (n + 1) = M n ∪ (M n).image (fun m => m + 2 ^ n * 3) := by
  ext m
  simp only [mem_M, Finset.mem_union, Finset.mem_image]
  have h2 : 2 ^ (n + 1) = 2 * 2 ^ n := by ring
  constructor
  · rintro ⟨k, hk, rfl⟩
    by_cases h : k < 2 ^ n
    · exact Or.inl ⟨k, h, rfl⟩
    · refine Or.inr ⟨3 * (k - 2 ^ n) + 2, ⟨k - 2 ^ n, by omega, rfl⟩, by omega⟩
  · rintro (⟨k, hk, rfl⟩ | ⟨a, ⟨k, hk, rfl⟩, rfl⟩)
    · exact ⟨k, by omega, rfl⟩
    · exact ⟨k + 2 ^ n, by omega, by ring⟩

theorem M_succ_disjoint (n : ℕ) :
    Disjoint (M n) ((M n).image (fun m => m + 2 ^ n * 3)) := by
  rw [Finset.disjoint_left]
  intro m hm hm'
  simp only [Finset.mem_image] at hm'
  obtain ⟨a, ha, rfl⟩ := hm'
  rw [mem_M] at hm ha
  obtain ⟨k, hk, hk'⟩ := hm
  obtain ⟨k', hk'', hk'''⟩ := ha
  omega

theorem muState_eq (n : ℕ) : muState n = atoms (M n) (muWt n) (stateOf n) := rfl

theorem muState_succ (n : ℕ) : muState (n + 1) = Jp (muState n) := by
  rw [Jp_eq, muState_eq n, Lw_atoms wP wP_nonneg]
  rw [muState_eq (n + 1)]
  unfold atoms
  rw [M_succ, Finset.sum_union (M_succ_disjoint n),
    Finset.sum_image (fun a _ b _ h => by simpa using h), ← Finset.sum_add_distrib,
    Finset.sum_product]
  refine Finset.sum_congr rfl fun m _ => ?_
  have hc := children n m
  have hs := stateOf_shift n m
  have hq := stateOf_snd_odd n m
  have hw1 := muWt_succ n m
  have hw2 := muWt_succ n (m + 2 ^ n * 3)
  rw [muWt_shift] at hw2
  rw [hs] at hw2
  dsimp only at hw2 ⊢
  rw [Fintype.sum_bool]
  by_cases h : (stateOf n m).1 % 2 = 1
  · have h' : ¬ ((stateOf n m).1 + (stateOf n m).2) % 2 = 1 := by omega
    simp only [h, ite_true] at hc hw1
    simp only [h', ite_false] at hw2
    obtain ⟨c1, c2⟩ := Prod.mk.inj hc
    rw [c1, c2, hw1, hw2]
    simp only [wP, ch_true, ch_false, ite_true, ite_false, Bool.false_eq_true]
  · have h' : ((stateOf n m).1 + (stateOf n m).2) % 2 = 1 := by omega
    simp only [h, ite_false] at hc hw1
    simp only [h', ite_true] at hw2
    obtain ⟨c1, c2⟩ := Prod.mk.inj hc
    rw [c1, c2, hw1, hw2]
    simp only [wP, ch_true, ch_false, ite_true, ite_false, Bool.false_eq_true]
    rw [add_comm]

/-! Phases of the two children of a state -/

theorem Ev_fst_even {z : ℕ × ℕ} (h : z.1 % 2 = 0) : 2 * (Ev z).1 = z.1 := by
  obtain ⟨r, q⟩ := z
  simp only at h
  simp only [Ev, h]
  omega

theorem Ev_fst_odd {z : ℕ × ℕ} (h : z.1 % 2 = 1) (hq : z.2 % 2 = 1) :
    2 * (Ev z).1 = z.1 + z.2 := by
  obtain ⟨r, q⟩ := z
  simp only at h hq
  simp only [Ev, h]
  omega

theorem Od_fst_odd {z : ℕ × ℕ} (h : z.1 % 2 = 1) : 2 * (Od z).1 = 3 * z.1 + 1 := by
  obtain ⟨r, q⟩ := z
  simp only at h
  simp only [Od, h]
  omega

theorem Od_fst_even {z : ℕ × ℕ} (h : z.1 % 2 = 0) (hq : z.2 % 2 = 1) :
    2 * (Od z).1 = 3 * z.1 + 1 + 3 * z.2 := by
  obtain ⟨r, q⟩ := z
  simp only at h hq
  simp only [Od, h]
  omega

theorem Ev_fst_pos {z : ℕ × ℕ} (hr : 0 < z.1) (hq : z.2 % 2 = 1) : 0 < (Ev z).1 := by
  rcases Nat.mod_two_eq_zero_or_one z.1 with h | h
  · have := Ev_fst_even h; omega
  · have := Ev_fst_odd h hq; omega

theorem Od_fst_pos {z : ℕ × ℕ} (hq : z.2 % 2 = 1) : 0 < (Od z).1 := by
  rcases Nat.mod_two_eq_zero_or_one z.1 with h | h
  · have := Od_fst_even h hq; omega
  · have := Od_fst_odd h; omega

theorem Ev_snd_odd {z : ℕ × ℕ} (hq : z.2 % 2 = 1) : (Ev z).2 % 2 = 1 := hq

theorem Od_snd_odd {z : ℕ × ℕ} (hq : z.2 % 2 = 1) : (Od z).2 % 2 = 1 := by
  simp only [Od]; omega

theorem phase_pos {z : ℕ × ℕ} (hr : 0 < z.1) (hq : z.2 % 2 = 1) : 0 < phase z := by
  unfold phase
  have : 0 < z.2 := by omega
  positivity

theorem phase_cases {z : ℕ × ℕ} (hq : z.2 % 2 = 1) :
    (phase z / 2 ≤ phase (Ev z) ∧ (phase z + 1) / 2 ≤ phase (Od z)) ∨
    ((phase z + 1) / 2 ≤ phase (Ev z) ∧ phase z / 2 ≤ phase (Od z)) := by
  have hq0 : (0 : ℝ) < z.2 := by
    have : 0 < z.2 := by omega
    exact_mod_cast this
  have hE2 : ((Ev z).2 : ℝ) = z.2 := rfl
  have hO2 : ((Od z).2 : ℝ) = 3 * z.2 := by
    simp only [Od]; push_cast; ring
  rcases Nat.mod_two_eq_zero_or_one z.1 with h | h
  · left
    have e1 : (2 : ℝ) * (Ev z).1 = z.1 := by exact_mod_cast Ev_fst_even h
    have e2 : (2 : ℝ) * (Od z).1 = 3 * z.1 + 1 + 3 * z.2 := by
      exact_mod_cast Od_fst_even h hq
    unfold phase
    rw [hE2, hO2]
    constructor
    · rw [div_div, div_le_div_iff₀ (by positivity) hq0]
      nlinarith
    · rw [div_add_one hq0.ne', div_div, div_le_div_iff₀ (by positivity) (by positivity)]
      nlinarith
  · right
    have e1 : (2 : ℝ) * (Ev z).1 = z.1 + z.2 := by exact_mod_cast Ev_fst_odd h hq
    have e2 : (2 : ℝ) * (Od z).1 = 3 * z.1 + 1 := by exact_mod_cast Od_fst_odd h
    unfold phase
    rw [hE2, hO2]
    constructor
    · rw [div_add_one hq0.ne', div_div, div_le_div_iff₀ (by positivity) hq0]
      nlinarith
    · rw [div_div, div_le_div_iff₀ (by positivity) (by positivity)]
      nlinarith

theorem child_sum_le {z : ℕ × ℕ} (hr : 0 < z.1) (hq : z.2 % 2 = 1) {t : ℝ} (ht : t ≤ 1 / 2) :
    (if phase (Ev z) ≤ t then (1 : ℝ) else 0) + (if phase (Od z) ≤ t then 1 else 0) ≤
      if phase z ≤ 2 * t then 1 else 0 := by
  have hp := phase_pos hr hq
  have key : ¬ (phase z + 1) / 2 ≤ t := by intro h; linarith
  rcases phase_cases hq with ⟨h1, h2⟩ | ⟨h1, h2⟩
  · by_cases hE : phase (Ev z) ≤ t
    · have : phase z ≤ 2 * t := by linarith
      have hO : ¬ phase (Od z) ≤ t := by intro h; exact key (le_trans h2 h)
      simp [hE, hO, this]
    · have hO : ¬ phase (Od z) ≤ t := by intro h; exact key (le_trans h2 h)
      simp [hE, hO]
      split_ifs <;> norm_num
  · by_cases hO : phase (Od z) ≤ t
    · have : phase z ≤ 2 * t := by linarith
      have hE : ¬ phase (Ev z) ≤ t := by intro h; exact key (le_trans h1 h)
      simp [hE, hO, this]
    · have hE : ¬ phase (Ev z) ≤ t := by intro h; exact key (le_trans h1 h)
      simp [hE, hO]
      split_ifs <;> norm_num

theorem grand_sum_le {z : ℕ × ℕ} (hr : 0 < z.1) (hq : z.2 % 2 = 1) {t : ℝ} (ht : t ≤ 1 / 4) :
    ∑ b1 : Bool, ∑ b2 : Bool, (if phase (ch b2 (ch b1 z)) ≤ t then (1 : ℝ) else 0) ≤
      if phase z ≤ 4 * t then 1 else 0 := by
  have hE := child_sum_le (z := Ev z) (Ev_fst_pos hr hq) (Ev_snd_odd hq) (t := t) (by linarith)
  have hO := child_sum_le (z := Od z) (Od_fst_pos hq) (Od_snd_odd hq) (t := t) (by linarith)
  have h0 := child_sum_le hr hq (t := 2 * t) (by linarith)
  rw [Fintype.sum_bool, Fintype.sum_bool, Fintype.sum_bool]
  simp only [ch_true, ch_false]
  have e : 2 * (2 * t) = 4 * t := by ring
  rw [e] at h0
  linarith

/-! The cumulative functions of `J^2 mu_n` and `J_p^2 mu_n` as step functions -/

theorem map_atoms_gen {ι : Type} {β : Type} [MeasurableSpace β] (s : Finset ι) (c : ι → ℝ)
    (z : ι → ℕ × ℕ) (f : ℕ × ℕ → β) :
    (atoms s c z).map f = ∑ i ∈ s, ENNReal.ofReal (c i) • Measure.dirac (f (z i)) := by
  classical
  unfold atoms
  induction s using Finset.induction_on with
  | empty => simp
  | insert a s ha ih =>
    rw [Finset.sum_insert ha, Finset.sum_insert ha, Measure.map_add _ _ (measurable_state f),
      ih, Measure.map_smul, Measure.map_dirac' (measurable_state f)]
    exact (measurable_state f).aemeasurable

theorem stateCdf_eq (ν : Measure (ℕ × ℕ)) (t : ℝ) :
    stateCdf ν t = cdf (ν.map phase) t := by
  unfold stateCdf cdf
  rw [Measure.map_apply (measurable_state phase) measurableSet_Ioc]

theorem stateCdf_atoms {ι : Type} (s : Finset ι) (c : ι → ℝ) (z : ι → ℕ × ℕ)
    (hz : ∀ i ∈ s, 0 < phase (z i)) (hc : ∀ i ∈ s, 0 ≤ c i) (t : ℝ) :
    stateCdf (atoms s c z) t = stepFn s (fun i => phase (z i)) c t := by
  rw [stateCdf_eq, map_atoms_gen]
  exact cdf_atoms s (fun i => phase (z i)) c hz hc t

theorem phase_stateOf (n m : ℕ) : phase (stateOf n m) = tn n m := by
  rw [tn_eq]
  unfold phase stateOf
  push_cast
  rfl

theorem ch_state {n m : ℕ} (hm : m ∈ M n) (b : Bool) :
    ∃ m' ∈ M (n + 1), ch b (stateOf n m) = stateOf (n + 1) m' := by
  have hc := children n m
  have h1 : m ∈ M (n + 1) := by rw [M_succ]; exact Finset.mem_union_left _ hm
  have h2 : m + 2 ^ n * 3 ∈ M (n + 1) := by
    rw [M_succ]
    exact Finset.mem_union_right _ (Finset.mem_image.mpr ⟨m, hm, rfl⟩)
  by_cases h : (stateOf n m).1 % 2 = 1
  · simp only [h, ite_true] at hc
    obtain ⟨c1, c2⟩ := Prod.mk.inj hc
    cases b
    · exact ⟨_, h2, by rw [ch_false, c2]⟩
    · exact ⟨_, h1, by rw [ch_true, c1]⟩
  · simp only [h, ite_false] at hc
    obtain ⟨c1, c2⟩ := Prod.mk.inj hc
    cases b
    · exact ⟨_, h1, by rw [ch_false, c1]⟩
    · exact ⟨_, h2, by rw [ch_true, c2]⟩

/-- The index set of the four grandchildren of every source. -/
def Tset (n : ℕ) : Finset ((ℕ × Bool) × Bool) :=
  (M n ×ˢ (Finset.univ : Finset Bool)) ×ˢ (Finset.univ : Finset Bool)

/-- The grandchild state of an index. -/
def gz (n : ℕ) (q : (ℕ × Bool) × Bool) : ℕ × ℕ :=
  ch q.2 (ch q.1.2 (stateOf n q.1.1))

/-- The weight of a grandchild under the branch weights `w`. -/
noncomputable def cw (w : Bool → ℝ) (n : ℕ) (q : (ℕ × Bool) × Bool) : ℝ :=
  w q.2 * (w q.1.2 * muWt n q.1.1)

theorem L2_muState (w : Bool → ℝ) (hw : ∀ b, 0 ≤ w b) (n : ℕ) :
    Lw w (Lw w (muState n)) = atoms (Tset n) (cw w n) (gz n) := by
  rw [muState_eq n, Lw_atoms w hw, Lw_atoms w hw]
  rfl

theorem gz_phase_mem {n : ℕ} {q : (ℕ × Bool) × Bool} (hq : q ∈ Tset n) :
    0 < phase (gz n q) ∧ phase (gz n q) < 1 := by
  simp only [Tset, Finset.mem_product, Finset.mem_univ, and_true] at hq
  obtain ⟨m', hm', e1⟩ := ch_state hq (q.1.2)
  obtain ⟨m'', hm'', e2⟩ := ch_state hm' (q.2)
  unfold gz
  rw [e1, e2, phase_stateOf]
  exact tn_mem hm''

theorem cw_nonneg (w : Bool → ℝ) (hw : ∀ b, 0 ≤ w b) (n : ℕ) (q : (ℕ × Bool) × Bool) :
    0 ≤ cw w n q := by
  unfold cw
  have := muWt_nonneg n q.1.1
  have := hw q.2
  have := hw q.1.2
  positivity

theorem stateCdf_L2 (w : Bool → ℝ) (hw : ∀ b, 0 ≤ w b) (n : ℕ) (t : ℝ) :
    stateCdf (Lw w (Lw w (muState n))) t =
      stepFn (Tset n) (fun q => phase (gz n q)) (cw w n) t := by
  rw [L2_muState w hw]
  exact stateCdf_atoms _ _ _ (fun q hq => (gz_phase_mem hq).1) (fun q _ => cw_nonneg w hw n q) t

theorem half_nonneg : ∀ b : Bool, (0 : ℝ) ≤ (fun _ => 1 / 2) b := fun _ => by norm_num

theorem Hn_eq (n : ℕ) (t : ℝ) :
    Hn n t = stepFn (Tset n) (fun q => phase (gz n q)) (cw (fun _ => 1 / 2) n) t := by
  unfold Hn
  rw [J_eq, J_eq (muState n)]
  exact stateCdf_L2 _ half_nonneg n t

theorem Vn_eq (n : ℕ) (t : ℝ) :
    Vn n t = stepFn (Tset n) (fun q => phase (gz n q))
      (fun q => cw wP n q - cw (fun _ => 1 / 2) n q) t := by
  have h1 := Hn_eq n t
  have h2 : stateCdf (Jp (Jp (muState n))) t =
      stepFn (Tset n) (fun q => phase (gz n q)) (cw wP n) t := by
    rw [Jp_eq, Jp_eq (muState n)]
    exact stateCdf_L2 _ wP_nonneg n t
  unfold Hn at h1
  unfold Vn
  rw [h2, h1, stepFn_sub]

theorem HV_eq (n : ℕ) (t : ℝ) :
    Hn n t + Vn n t = stateCdf (Jp (Jp (muState n))) t := by
  unfold Vn Hn; ring

/-! Bounds on `H_n` -/

theorem sum_muWt (n : ℕ) : ∑ m ∈ M n, muWt n m = 1 := by
  have := cc_pos
  simp_rw [muWt_eq]
  rw [← Finset.sum_div, sum_pow_oddCount]
  exact div_self (by positivity)

theorem Hn_nonneg (n : ℕ) (t : ℝ) : 0 ≤ Hn n t := by
  rw [Hn_eq]
  unfold stepFn
  refine Finset.sum_nonneg fun q _ => ?_
  split_ifs
  · exact cw_nonneg _ half_nonneg n q
  · exact le_refl _

theorem Hn_le_one (n : ℕ) (t : ℝ) : Hn n t ≤ 1 := by
  rw [Hn_eq]
  unfold stepFn
  calc _ ≤ ∑ q ∈ Tset n, cw (fun _ => 1 / 2) n q := by
        refine Finset.sum_le_sum fun q _ => ?_
        split_ifs
        · exact le_refl _
        · exact cw_nonneg _ half_nonneg n q
    _ = 1 := by
        unfold Tset
        rw [Finset.sum_product, Finset.sum_product]
        simp only [cw, Finset.sum_const, Finset.card_univ, Fintype.card_bool, nsmul_eq_mul]
        conv_rhs => rw [← sum_muWt n]
        refine Finset.sum_congr rfl fun m _ => ?_
        push_cast
        ring

theorem Hn_le_quarter (n : ℕ) {t : ℝ} (ht : t ≤ 1 / 4) :
    Hn n t ≤ 1 / 4 * cdf (muMeasure n) (4 * t) := by
  rw [Hn_eq, cdf_muMeasure]
  unfold stepFn Tset
  rw [Finset.sum_product, Finset.sum_product, Finset.mul_sum]
  refine Finset.sum_le_sum fun m hm => ?_
  have h := grand_sum_le (stateOf_fst_pos (pos_of_mem_M hm)) (stateOf_snd_odd n m) ht
  rw [phase_stateOf] at h
  have e : ∀ b1 b2 : Bool,
      (if phase (gz n ((m, b1), b2)) ≤ t then cw (fun _ => 1 / 2) n ((m, b1), b2) else 0) =
        muWt n m / 4 * (if phase (ch b2 (ch b1 (stateOf n m))) ≤ t then (1 : ℝ) else 0) := by
    intro b1 b2
    unfold cw gz
    dsimp only
    split_ifs <;> ring
  simp_rw [e, ← Finset.mul_sum]
  have hm0 := muWt_nonneg n m
  by_cases hh : tn n m ≤ 4 * t
  · simp only [hh, ite_true] at h ⊢
    nlinarith
  · simp only [hh, ite_false] at h ⊢
    nlinarith

/-! The quadratic recurrence -/

theorem phi_int (n : ℕ) :
    IntervalIntegrable (fun t => cdf (muMeasure n) t ^ 2 / t ^ 3) volume 0 1 := by
  have hrange : ∀ m ∈ M n, 0 < tn n m ∧ tn n m ≤ 1 := fun m hm =>
    ⟨(tn_mem hm).1, (tn_mem hm).2.le⟩
  have hfun : (fun t => cdf (muMeasure n) t ^ 2 / t ^ 3) =
      fun t => stepFn (M n) (tn n) (muWt n) t * stepFn (M n) (tn n) (muWt n) t / t ^ 3 := by
    funext t
    rw [cdf_muMeasure, sq]
  rw [hfun]
  exact (step_product (M n) (tn n) hrange (muWt n) (muWt n)).1

theorem step_int (n : ℕ) (c d : (ℕ × Bool) × Bool → ℝ) :
    IntervalIntegrable (fun t => stepFn (Tset n) (fun q => phase (gz n q)) c t *
      stepFn (Tset n) (fun q => phase (gz n q)) d t / t ^ 3) volume 0 1 :=
  (step_product (Tset n) _ (fun _ hq => ⟨(gz_phase_mem hq).1, (gz_phase_mem hq).2.le⟩) c d).1

theorem HH_int (n : ℕ) : IntervalIntegrable (fun t => Hn n t * Hn n t / t ^ 3) volume 0 1 := by
  simp_rw [Hn_eq]
  exact step_int n _ _

theorem HV_int (n : ℕ) : IntervalIntegrable (fun t => Hn n t * Vn n t / t ^ 3) volume 0 1 := by
  simp_rw [Hn_eq, Vn_eq]
  exact step_int n _ _

theorem VV_int (n : ℕ) : IntervalIntegrable (fun t => Vn n t * Vn n t / t ^ 3) volume 0 1 := by
  simp_rw [Vn_eq]
  exact step_int n _ _

theorem cross_int (n : ℕ) :
    IntervalIntegrable (fun t => (2 * Hn n t * Vn n t + Vn n t ^ 2) / t ^ 3) volume 0 1 := by
  have h := ((HV_int n).const_mul 2).add (VV_int n)
  convert h using 2 with t
  ring

theorem map_phase_muState (n : ℕ) : Measure.map phase (muState n) = muMeasure n := by
  rw [muState_eq, map_atoms_gen]
  unfold muMeasure
  refine Finset.sum_congr rfl fun m _ => ?_
  rw [phase_stateOf]

theorem cdf_muMeasure_succ_succ (n : ℕ) (t : ℝ) :
    cdf (muMeasure (n + 2)) t = Hn n t + Vn n t := by
  rw [HV_eq, ← map_phase_muState, ← stateCdf_eq, muState_succ, muState_succ]

theorem E_succ_succ (n : ℕ) :
    E (n + 2) = kappa ^ (2 * (n + 2)) * ((∫ t in (0 : ℝ)..1, Hn n t * Hn n t / t ^ 3) +
      ∫ t in (0 : ℝ)..1, (2 * Hn n t * Vn n t + Vn n t ^ 2) / t ^ 3) := by
  rw [← intervalIntegral.integral_add (HH_int n) (cross_int n)]
  unfold E
  congr 1
  refine intervalIntegral.integral_congr fun t _ => ?_
  simp only [cdf_muMeasure_succ_succ]
  ring

theorem HH_le_cut (n : ℕ) :
    ∫ t in (0 : ℝ)..1, Hn n t * Hn n t / t ^ 3 ≤
      (∫ t in (0 : ℝ)..1, cdf (muMeasure n) t ^ 2 / t ^ 3) + 15 / 2 := by
  have hq : (0 : ℝ) < 1 / 4 := by norm_num
  have hsub1 : Set.uIcc (0 : ℝ) (1 / 4) ⊆ Set.uIcc 0 1 := by
    rw [Set.uIcc_of_le (by norm_num), Set.uIcc_of_le (by norm_num)]
    exact Set.Icc_subset_Icc_right (by norm_num)
  have hsub2 : Set.uIcc (1 / 4 : ℝ) 1 ⊆ Set.uIcc 0 1 := by
    rw [Set.uIcc_of_le (by norm_num), Set.uIcc_of_le (by norm_num)]
    exact Set.Icc_subset_Icc_left (by norm_num)
  have h1 := (HH_int n).mono_set hsub1
  have h2 := (HH_int n).mono_set hsub2
  rw [← intervalIntegral.integral_add_adjacent_intervals h1 h2]
  have hphi := ((phi_int n).comp_mul_left (c := 4) enorm_ne_top enorm_ne_top).const_mul 4
  have e0 : (0 : ℝ) / 4 = 0 := by norm_num
  have e1 : (1 : ℝ) / 4 = 1 / 4 := rfl
  rw [e0] at hphi
  have hA : ∫ t in (0 : ℝ)..1 / 4, Hn n t * Hn n t / t ^ 3 ≤
      ∫ t in (0 : ℝ)..1 / 4, 4 * (cdf (muMeasure n) (4 * t) ^ 2 / (4 * t) ^ 3) := by
    refine intervalIntegral.integral_mono_on hq.le h1 hphi fun t ht => ?_
    rcases eq_or_lt_of_le ht.1 with h0 | h0
    · subst h0; simp
    · have hb := Hn_le_quarter n ht.2
      have hn0 := Hn_nonneg n t
      have hsq : Hn n t * Hn n t ≤ (1 / 4 * cdf (muMeasure n) (4 * t)) ^ 2 := by
        rw [sq]; exact mul_le_mul hb hb hn0 (le_trans hn0 hb)
      calc Hn n t * Hn n t / t ^ 3 ≤ (1 / 4 * cdf (muMeasure n) (4 * t)) ^ 2 / t ^ 3 :=
            div_le_div_of_nonneg_right hsq (by positivity)
        _ = _ := by field_simp
  have hB : ∫ t in (1 / 4 : ℝ)..1, Hn n t * Hn n t / t ^ 3 ≤
      ∫ t in (1 / 4 : ℝ)..1, (t ^ 3)⁻¹ := by
    refine intervalIntegral.integral_mono_on (by norm_num) h2 ?_ fun t ht => ?_
    · refine ContinuousOn.intervalIntegrable ?_
      refine ContinuousOn.inv₀ (by fun_prop) fun t ht => ?_
      rw [Set.uIcc_of_le (by norm_num)] at ht
      have : 0 < t := lt_of_lt_of_le hq ht.1
      positivity
    · have h0 : 0 < t := lt_of_lt_of_le hq ht.1
      have hn0 := Hn_nonneg n t
      have hn1 := Hn_le_one n t
      rw [← one_div, div_le_div_iff_of_pos_right (by positivity)]
      nlinarith
  have hC : ∫ t in (0 : ℝ)..1 / 4, 4 * (cdf (muMeasure n) (4 * t) ^ 2 / (4 * t) ^ 3) =
      ∫ t in (0 : ℝ)..1, cdf (muMeasure n) t ^ 2 / t ^ 3 := by
    rw [intervalIntegral.integral_const_mul,
      intervalIntegral.integral_comp_mul_left (fun t => cdf (muMeasure n) t ^ 2 / t ^ 3)
        (by norm_num : (4 : ℝ) ≠ 0)]
    norm_num
    ring
  have hD : ∫ t in (1 / 4 : ℝ)..1, (t ^ 3)⁻¹ = 15 / 2 := by
    rw [integral_inv_cube hq]; norm_num
  linarith

/-! The recurrence and the old-pair bounds -/

theorem recurrence (n : ℕ) :
    E (n + 2) ≤ kappa ^ 4 * E n + Gam n + 15 / 2 * kappa ^ (2 * n + 4) := by
  have hk : 0 ≤ kappa ^ (2 * n + 4) := pow_nonneg kappa_nonneg _
  have h := HH_le_cut n
  rw [E_succ_succ]
  unfold Gam E
  have e1 : kappa ^ (2 * (n + 2)) = kappa ^ (2 * n + 4) := by ring_nf
  have e2 : kappa ^ 4 * (kappa ^ (2 * n) * ∫ t in (0 : ℝ)..1, cdf (muMeasure n) t ^ 2 / t ^ 3) =
      kappa ^ (2 * n + 4) * ∫ t in (0 : ℝ)..1, cdf (muMeasure n) t ^ 2 / t ^ 3 := by ring
  rw [e1, e2]
  nlinarith

theorem M_mono (n : ℕ) : M n ⊆ M (n + 2) := by
  intro m hm
  have h1 : m ∈ M (n + 1) := by rw [M_succ]; exact Finset.mem_union_left _ hm
  rw [M_succ (n + 1)]
  exact Finset.mem_union_left _ h1

theorem le_of_mem_sdiff {n m : ℕ} (hm : m ∈ M (n + 2)) (hn : m ∉ M n) : 3 * 2 ^ n ≤ m := by
  obtain ⟨k, hk, rfl⟩ := mem_M.mp hm
  by_contra h
  rw [not_le] at h
  apply hn
  rw [mem_M]
  exact ⟨k, by omega, rfl⟩

/-- The term of the pair sum at depth `n + 2`. -/
noncomputable def fterm (n : ℕ) (p : ℕ × ℕ) : ℝ :=
  wt p.1 (n + 2) * wt p.2 (n + 2) / (max (theta p.1 (n + 2)) (theta p.2 (n + 2))) ^ 2

theorem wt_nonneg (m n : ℕ) : 0 ≤ wt m n := by
  unfold wt lam
  positivity

theorem fterm_nonneg (n : ℕ) (p : ℕ × ℕ) : 0 ≤ fterm n p := by
  unfold fterm
  exact div_nonneg (mul_nonneg (wt_nonneg _ _) (wt_nonneg _ _)) (sq_nonneg _)

theorem D_eq_prod (n : ℕ) : D (n + 2) = ∑ p ∈ M (n + 2) ×ˢ M (n + 2), fterm n p := by
  unfold D fterm
  rw [Finset.sum_product]

theorem Dold_eq_prod (n : ℕ) : Dold n = ∑ p ∈ M n ×ˢ M n, fterm n p := by
  unfold Dold fterm
  rw [Finset.sum_product]

theorem Dold_le (n : ℕ) : Dold n ≤ D (n + 2) := by
  rw [D_eq_prod, Dold_eq_prod]
  exact Finset.sum_le_sum_of_subset_of_nonneg
    (Finset.product_subset_product (M_mono n) (M_mono n)) fun p _ _ => fterm_nonneg n p

theorem D_sub_Dold_le (n : ℕ) : D (n + 2) - Dold n ≤ 16 / 9 * kappa ^ (2 * n + 4) := by
  have hsub : M n ×ˢ M n ⊆ M (n + 2) ×ˢ M (n + 2) :=
    Finset.product_subset_product (M_mono n) (M_mono n)
  have h1 := Finset.sum_sdiff (f := fterm n) hsub
  have hdiff : D (n + 2) - Dold n =
      ∑ p ∈ (M (n + 2) ×ˢ M (n + 2)) \ (M n ×ˢ M n), fterm n p := by
    rw [D_eq_prod, Dold_eq_prod]; linarith
  rw [hdiff]
  have hb : ∀ p ∈ (M (n + 2) ×ˢ M (n + 2)) \ (M n ×ˢ M n),
      fterm n p ≤ wt p.1 (n + 2) * wt p.2 (n + 2) / (3 * 2 ^ n) ^ 2 := by
    intro p hp
    simp only [Finset.mem_sdiff, Finset.mem_product, not_and] at hp
    obtain ⟨⟨hp1, hp2⟩, hp3⟩ := hp
    have hmax : (3 * 2 ^ n : ℝ) ≤ max (theta p.1 (n + 2)) (theta p.2 (n + 2)) := by
      by_cases h1 : p.1 ∈ M n
      · have h2 := hp3 h1
        have := le_of_mem_sdiff hp2 h2
        have h3 := m_le_theta (pos_of_mem_M hp2) (n + 2)
        refine le_trans ?_ (le_max_right _ _)
        refine le_trans ?_ h3
        exact_mod_cast this
      · have := le_of_mem_sdiff hp1 h1
        have h3 := m_le_theta (pos_of_mem_M hp1) (n + 2)
        refine le_trans ?_ (le_max_left _ _)
        refine le_trans ?_ h3
        exact_mod_cast this
    unfold fterm
    refine div_le_div_of_nonneg_left (mul_nonneg (wt_nonneg _ _) (wt_nonneg _ _))
      (by positivity) ?_
    exact pow_le_pow_left₀ (by positivity) hmax 2
  refine le_trans (Finset.sum_le_sum hb) ?_
  refine le_trans (Finset.sum_le_sum_of_subset_of_nonneg
    (Finset.sdiff_subset (s := M (n + 2) ×ˢ M (n + 2)) (t := M n ×ˢ M n))
    (fun p _ _ => div_nonneg (mul_nonneg (wt_nonneg _ _) (wt_nonneg _ _)) (sq_nonneg _))) ?_
  rw [← Finset.sum_div, Finset.sum_product]
  dsimp only
  rw [← Finset.sum_mul_sum, sum_wt]
  refine le_of_eq ?_
  field_simp
  ring

theorem D_sub_Dold_nonneg (n : ℕ) : 0 ≤ D (n + 2) - Dold n :=
  sub_nonneg.mpr (Dold_le n)

/-! The conditional consequence: the forced recurrence for `E_n` -/

theorem E_nonneg (n : ℕ) : 0 ≤ E n := by
  unfold E
  refine mul_nonneg (pow_nonneg kappa_nonneg _) ?_
  refine intervalIntegral.integral_nonneg zero_le_one fun t ht => ?_
  have : 0 ≤ t := ht.1
  positivity

theorem D_eq_E (n : ℕ) : D n = 2 / 9 * (E n + kappa ^ (2 * n) / 2) := by
  rw [E_eq]; ring

theorem kappa_pow_le (n : ℕ) : kappa ^ (2 * n + 4) ≤ kappa ^ (2 * n) :=
  pow_le_pow_of_le_one kappa_nonneg kappa_lt_one.le (by omega)

theorem premise_rec (e : ℕ → ℝ) {a : ℝ} (ha : 0 ≤ a) (n : ℕ)
    (h : Dold n ≤ D n + e n ∨ Gam n ≤ (1 - kappa ^ 4 + a / (n + 1)) * E n + e n) :
    E (n + 2) ≤ (1 + a / (n + 1)) * E n + (9 / 2 * max (e n) 0 + 9 * kappa ^ (2 * n)) := by
  have hE := E_nonneg n
  have hk := kappa_pow_le n
  have hk0 : 0 ≤ kappa ^ (2 * n + 4) := pow_nonneg kappa_nonneg _
  have hen : e n ≤ max (e n) 0 := le_max_left _ _
  have hen0 : 0 ≤ max (e n) 0 := le_max_right _ _
  have han : 0 ≤ a / (n + 1) := by positivity
  rcases h with h | h
  · have h1 := D_sub_Dold_le n
    have h2 := D_eq_E n
    have h3 := E_eq (n + 2)
    have h4 : kappa ^ (2 * (n + 2)) = kappa ^ (2 * n + 4) := by ring_nf
    rw [h4] at h3
    have h5 : 0 ≤ a / (n + 1) * E n := mul_nonneg han hE
    nlinarith
  · have h1 := recurrence n
    have h5 : kappa ^ 4 * E n + (1 - kappa ^ 4 + a / (n + 1)) * E n = (1 + a / (n + 1)) * E n := by
      ring
    nlinarith

/-! Growth of `E_n` under the forced recurrence -/

theorem growth_aux (b ε x : ℕ → ℝ) (hb : ∀ k, b (k + 1) ≤ (1 + x k) * b k + ε k)
    (hx : ∀ k, 0 ≤ x k) (hε : ∀ k, 0 ≤ ε k) (hb0 : 0 ≤ b 0) :
    ∀ k, b k ≤ (b 0 + ∑ j ∈ Finset.range k, ε j) * Real.exp (∑ j ∈ Finset.range k, x j) := by
  intro k
  induction k with
  | zero => simp
  | succ k ih =>
    have hS : 0 ≤ ∑ j ∈ Finset.range k, ε j := Finset.sum_nonneg fun j _ => hε j
    have hX : 0 ≤ ∑ j ∈ Finset.range k, x j := Finset.sum_nonneg fun j _ => hx j
    rw [Finset.sum_range_succ, Finset.sum_range_succ, Real.exp_add]
    have h1 : 1 + x k ≤ Real.exp (x k) := by linarith [Real.add_one_le_exp (x k)]
    have h2 : 1 ≤ Real.exp (∑ j ∈ Finset.range k, x j) := Real.one_le_exp hX
    have h3 : 1 ≤ Real.exp (x k) := Real.one_le_exp (hx k)
    have h4 := hb k
    have h5 : (1 + x k) * b k ≤ (1 + x k) *
        ((b 0 + ∑ j ∈ Finset.range k, ε j) * Real.exp (∑ j ∈ Finset.range k, x j)) :=
      mul_le_mul_of_nonneg_left ih (by linarith [hx k])
    have h6 : (1 + x k) * ((b 0 + ∑ j ∈ Finset.range k, ε j) *
        Real.exp (∑ j ∈ Finset.range k, x j)) ≤ Real.exp (x k) * ((b 0 + ∑ j ∈ Finset.range k, ε j) *
        Real.exp (∑ j ∈ Finset.range k, x j)) :=
      mul_le_mul_of_nonneg_right h1 (by positivity)
    have h7 : ε k ≤ ε k * (Real.exp (∑ j ∈ Finset.range k, x j) * Real.exp (x k)) := by
      have := mul_le_mul_of_nonneg_left (one_le_mul_of_one_le_of_one_le h2 h3) (hε k)
      linarith
    nlinarith

theorem sum_odd_recip_le (k : ℕ) :
    ∑ j ∈ Finset.range (k + 1), (1 : ℝ) / (2 * j + 1) ≤ 1 + 1 / 2 * (harmonic k : ℝ) := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ, harmonic_succ]
    push_cast
    have h : (1 : ℝ) / (2 * ((k : ℝ) + 1) + 1) ≤ 1 / 2 * ((k : ℝ) + 1)⁻¹ := by
      calc (1 : ℝ) / (2 * ((k : ℝ) + 1) + 1) ≤ 1 / (2 * ((k : ℝ) + 1)) :=
            one_div_le_one_div_of_le (by positivity) (by linarith)
        _ = 1 / 2 * ((k : ℝ) + 1)⁻¹ := by field_simp
    linarith

theorem sum_odd_recip_log (k : ℕ) :
    ∑ j ∈ Finset.range k, (1 : ℝ) / (2 * j + 1) ≤ 3 / 2 + 1 / 2 * Real.log k := by
  rcases k with _ | k
  · norm_num
  · have h1 := sum_odd_recip_le k
    have h2 := harmonic_le_one_add_log k
    have h3 : Real.log k ≤ Real.log (k + 1 : ℕ) := by
      rcases Nat.eq_zero_or_pos k with h | h
      · subst h; simp
      · exact Real.log_le_log (by exact_mod_cast h) (by push_cast; linarith)
    linarith

theorem log_nat_le {k n : ℕ} (h : k ≤ n + 1) : Real.log k ≤ Real.log ((n : ℝ) + 1) := by
  rcases Nat.eq_zero_or_pos k with h0 | h0
  · subst h0
    simp only [Nat.cast_zero, Real.log_zero]
    exact Real.log_nonneg (by linarith [(Nat.cast_nonneg n : (0 : ℝ) ≤ n)])
  · exact Real.log_le_log (by exact_mod_cast h0) (by exact_mod_cast h)

theorem growth_parity (ε : ℕ → ℝ) (hε : ∀ n, 0 ≤ ε n) (hs : Summable ε) {a : ℝ} (ha : 0 ≤ a)
    (hrec : ∀ n : ℕ, E (n + 2) ≤ (1 + a / (n + 1)) * E n + ε n) (r k : ℕ) :
    E (2 * k + r) ≤ (E r + ∑' n, ε n) * Real.exp (a * (3 / 2 + 1 / 2 * Real.log k)) := by
  have hb : ∀ j : ℕ, E (2 * (j + 1) + r) ≤
      (1 + a / (2 * (j : ℝ) + r + 1)) * E (2 * j + r) + ε (2 * j + r) := by
    intro j
    have := hrec (2 * j + r)
    have e : 2 * (j + 1) + r = 2 * j + r + 2 := by ring
    rw [e]
    push_cast at this
    convert this using 3
  have hx : ∀ j : ℕ, 0 ≤ a / (2 * (j : ℝ) + r + 1) := fun j => by positivity
  have hg := growth_aux (fun j => E (2 * j + r)) (fun j => ε (2 * j + r))
    (fun j => a / (2 * (j : ℝ) + r + 1)) hb hx (fun j => hε _) (E_nonneg _) k
  simp only [mul_zero, zero_add] at hg
  have hsum : ∑ j ∈ Finset.range k, ε (2 * j + r) ≤ ∑' n, ε n := by
    have hinj : Set.InjOn (fun j : ℕ => 2 * j + r) (Finset.range k : Set ℕ) :=
      fun a _ b _ h => by simp only at h; omega
    rw [← Finset.sum_image (f := ε) (s := Finset.range k) (g := fun j : ℕ => 2 * j + r) hinj]
    exact Summable.sum_le_tsum _ (fun j _ => hε _) hs
  have hexp : ∑ j ∈ Finset.range k, a / (2 * (j : ℝ) + r + 1) ≤
      a * (3 / 2 + 1 / 2 * Real.log k) := by
    calc ∑ j ∈ Finset.range k, a / (2 * (j : ℝ) + r + 1)
        ≤ ∑ j ∈ Finset.range k, a * (1 / (2 * (j : ℝ) + 1)) := by
          refine Finset.sum_le_sum fun j _ => ?_
          rw [mul_one_div]
          exact div_le_div_of_nonneg_left ha (by positivity) (by linarith [(Nat.cast_nonneg r : (0 : ℝ) ≤ r)])
      _ = a * ∑ j ∈ Finset.range k, 1 / (2 * (j : ℝ) + 1) := by rw [Finset.mul_sum]
      _ ≤ a * (3 / 2 + 1 / 2 * Real.log k) :=
          mul_le_mul_of_nonneg_left (sum_odd_recip_log k) ha
  refine le_trans hg ?_
  refine mul_le_mul (by linarith) (Real.exp_le_exp.mpr hexp) (Real.exp_nonneg _) ?_
  have := E_nonneg r
  have : 0 ≤ ∑' n, ε n := tsum_nonneg hε
  linarith

theorem E_growth (ε : ℕ → ℝ) (hε : ∀ n, 0 ≤ ε n) (hs : Summable ε) {a : ℝ} (ha : 0 ≤ a)
    (hrec : ∀ n : ℕ, E (n + 2) ≤ (1 + a / (n + 1)) * E n + ε n) :
    ∃ C : ℝ, 0 ≤ C ∧ ∀ n : ℕ, E n ≤ C * ((n : ℝ) + 1) ^ (a / 2) := by
  have hT : 0 ≤ ∑' n, ε n := tsum_nonneg hε
  refine ⟨(E 0 + E 1 + ∑' n, ε n) * Real.exp (3 / 2 * a), by
    have := E_nonneg 0; have := E_nonneg 1; positivity, fun n => ?_⟩
  have hn : n = 2 * (n / 2) + n % 2 := by omega
  have h1 := growth_parity ε hε hs ha hrec (n % 2) (n / 2)
  rw [← hn] at h1
  have hr : E (n % 2) ≤ E 0 + E 1 := by
    have h0 := E_nonneg 0
    have h1' := E_nonneg 1
    rcases Nat.mod_two_eq_zero_or_one n with h | h <;> rw [h] <;> linarith
  have hlog := log_nat_le (k := n / 2) (n := n) (by omega)
  have hexp : Real.exp (a * (3 / 2 + 1 / 2 * Real.log ((n / 2 : ℕ) : ℝ))) ≤
      Real.exp (3 / 2 * a) * ((n : ℝ) + 1) ^ (a / 2) := by
    rw [Real.rpow_def_of_pos (by positivity), ← Real.exp_add]
    refine Real.exp_le_exp.mpr ?_
    nlinarith
  calc E n ≤ (E (n % 2) + ∑' n, ε n) * Real.exp (a * (3 / 2 + 1 / 2 * Real.log ((n / 2 : ℕ) : ℝ))) := h1
    _ ≤ (E 0 + E 1 + ∑' n, ε n) * (Real.exp (3 / 2 * a) * ((n : ℝ) + 1) ^ (a / 2)) :=
        mul_le_mul (by linarith) hexp (Real.exp_nonneg _) (by
          have := E_nonneg 0; have := E_nonneg 1; positivity)
    _ = _ := by ring

/-! From slow growth of `E_n` to a bounded orbit -/

theorem little_o_of_bound (f : ℕ → ℝ) {a : ℝ} (ha0 : 0 ≤ a) (ha : a < 4 / 9) {C : ℝ}
    (hC : 0 ≤ C)
    (hf : ∀ᶠ n : ℕ in atTop, 0 ≤ f n ∧ f n ≤ 2 / 9 * (C * ((n : ℝ) + 1) ^ (a / 2) + 1 / 2)) :
    f =o[atTop] fun n : ℕ => (n : ℝ) ^ ((2 : ℝ) / 9) := by
  have hcast : Tendsto (fun n : ℕ => (n : ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  have hy1 : Tendsto (fun n : ℕ => (n : ℝ) ^ (-(2 / 9 - a / 2))) atTop (𝓝 0) :=
    (tendsto_rpow_neg_atTop (by linarith)).comp hcast
  have hy2 : Tendsto (fun n : ℕ => (n : ℝ) ^ (-(2 / 9 : ℝ))) atTop (𝓝 0) :=
    (tendsto_rpow_neg_atTop (by norm_num)).comp hcast
  have hV : Tendsto (fun n : ℕ => 2 / 9 * (C * 2 ^ (a / 2) * (n : ℝ) ^ (-(2 / 9 - a / 2)) +
      1 / 2 * (n : ℝ) ^ (-(2 / 9 : ℝ)))) atTop (𝓝 0) := by
    have := ((hy1.const_mul (C * 2 ^ (a / 2))).add (hy2.const_mul (1 / 2))).const_mul (2 / 9)
    simpa using this
  rw [Asymptotics.isLittleO_iff_tendsto' (by
    filter_upwards [eventually_ge_atTop 1] with n hn h0
    exfalso
    have : (0 : ℝ) < (n : ℝ) ^ ((2 : ℝ) / 9) := by
      have : (0 : ℝ) < n := by exact_mod_cast hn
      positivity
    exact this.ne' h0)]
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds hV ?_ ?_
  · filter_upwards [hf, eventually_ge_atTop 1] with n hn hn1
    have : (0 : ℝ) < n := by exact_mod_cast hn1
    exact div_nonneg hn.1 (by positivity)
  · filter_upwards [hf, eventually_ge_atTop 1] with n hn hn1
    have hn0 : (0 : ℝ) < n := by exact_mod_cast hn1
    have hn1' : (n : ℝ) + 1 ≤ 2 * n := by
      have : (1 : ℝ) ≤ n := by exact_mod_cast hn1
      linarith
    have hg : (0 : ℝ) < (n : ℝ) ^ ((2 : ℝ) / 9) := by positivity
    rw [div_le_iff₀ hg]
    have h1 : ((n : ℝ) + 1) ^ (a / 2) ≤ 2 ^ (a / 2) * (n : ℝ) ^ (a / 2) := by
      rw [← Real.mul_rpow (by norm_num) hn0.le]
      exact Real.rpow_le_rpow (by positivity) hn1' (by linarith)
    have e1 : (n : ℝ) ^ (a / 2) = (n : ℝ) ^ (-(2 / 9 - a / 2)) * (n : ℝ) ^ ((2 : ℝ) / 9) := by
      rw [← Real.rpow_add hn0]; congr 1; ring
    have e2 : (1 : ℝ) = (n : ℝ) ^ (-(2 / 9 : ℝ)) * (n : ℝ) ^ ((2 : ℝ) / 9) := by
      rw [← Real.rpow_add hn0]; simp
    calc f n ≤ 2 / 9 * (C * ((n : ℝ) + 1) ^ (a / 2) + 1 / 2) := hn.2
      _ ≤ 2 / 9 * (C * (2 ^ (a / 2) * (n : ℝ) ^ (a / 2)) + 1 / 2 * 1) := by
          have := mul_le_mul_of_nonneg_left h1 hC
          linarith
      _ = _ := by rw [e1]; nth_rewrite 2 [e2]; ring

theorem exists_odd_orbit : ∀ x : ℕ, 0 < x → ∃ j, orbit x j % 2 = 1 := by
  intro x
  induction x using Nat.strong_induction_on with
  | _ x ih =>
    intro hx
    by_cases h : x % 2 = 1
    · exact ⟨0, by simpa [orbit_zero] using h⟩
    · have h0 : x % 2 = 0 := by omega
      have hT : collatzT x = x / 2 := collatzT_of_even h0
      obtain ⟨j, hj⟩ := ih (collatzT x) (by rw [hT]; omega) (by rw [hT]; omega)
      exact ⟨j + 1, by rwa [orbit_succ_front]⟩

theorem exists_two_mod_three {x : ℕ} (hx : 0 < x) : ∃ j, orbit x j % 3 = 2 := by
  obtain ⟨j, hj⟩ := exists_odd_orbit x hx
  refine ⟨j + 1, ?_⟩
  rw [orbit_succ_back, collatzT_of_odd hj]
  omega

theorem orbit_add (x i j : ℕ) : orbit x (i + j) = orbit (orbit x i) j := by
  unfold orbit
  rw [add_comm, Function.iterate_add_apply]

theorem not_divergent_of_bounded {n j : ℕ} (hb : BoundedOrbit (orbit n j)) :
    ¬ Collatz.L529.DivergentOrbit n := by
  intro hd
  obtain ⟨B, hB⟩ := hb
  have := (Filter.tendsto_atTop.mp hd) (B + 1)
  obtain ⟨k, hk⟩ := (this.and (Filter.eventually_ge_atTop j)).exists
  obtain ⟨hk1, hk2⟩ := hk
  have h := hB (k - j)
  rw [← orbit_add, Nat.add_sub_cancel' hk2] at h
  have : orbit n k = collatzT^[k] n := rfl
  omega

theorem summable_eps {e : ℕ → ℝ} (hs : Summable (fun n => max (e n) 0)) :
    Summable (fun n => 9 / 2 * max (e n) 0 + 9 * kappa ^ (2 * n)) := by
  refine (hs.mul_left _).add ?_
  have hk : kappa ^ 2 < 1 := by
    have := kappa_lt_one
    have := kappa_nonneg
    nlinarith
  have := (summable_geometric_of_lt_one (by positivity) hk).mul_left 9
  simpa [pow_mul] using this

theorem bounded_of_premise {e : ℕ → ℝ} {a : ℝ} (hs : Summable (fun n => max (e n) 0))
    (ha0 : 0 ≤ a) (ha : a < 4 / 9)
    (hp : ∀ n : ℕ, Dold n ≤ D n + e n ∨
      Gam n ≤ (1 - kappa ^ 4 + a / (n + 1)) * E n + e n)
    {y : ℕ} (hy : y % 3 = 2) : BoundedOrbit y := by
  have hε : ∀ n, 0 ≤ 9 / 2 * max (e n) 0 + 9 * kappa ^ (2 * n) := fun n => by
    have := le_max_right (e n) 0
    have := kappa_nonneg
    positivity
  obtain ⟨C, hC, hEC⟩ := E_growth _ hε (summable_eps hs) ha0 (fun n => premise_rec e ha0 n (hp n))
  have hy0 : 0 < y := by omega
  obtain ⟨k0, hk0⟩ : ∃ k, y = 3 * k + 2 := ⟨y / 3, by omega⟩
  refine (Collatz.L10427.claim y hy0).2.2.2.2.2.1 ?_
  refine little_o_of_bound _ ha0 ha hC ?_
  filter_upwards [eventually_ge_atTop k0] with n hn
  have hmem : y ∈ M n := by
    rw [mem_M]
    exact ⟨k0, lt_of_lt_of_le Nat.lt_two_pow_self (Nat.pow_le_pow_right (by norm_num) hn), hk0⟩
  refine ⟨sq_nonneg _, ?_⟩
  have h1 := energy_sq_le_D hmem
  have h2 := D_eq_E n
  have h3 := hEC n
  have h4 : kappa ^ (2 * n) ≤ 1 := pow_le_one₀ kappa_nonneg kappa_lt_one.le
  nlinarith

/-! The claim -/

theorem claim : statement :=
  ⟨fun n => ⟨map_phase_muState n, recurrence n, D_sub_Dold_nonneg n, D_sub_Dold_le n⟩,
    fun _ _ hs ha0 ha hp n hn => by
      obtain ⟨j, hj⟩ := exists_two_mod_three (x := n) hn
      exact not_divergent_of_bounded (bounded_of_premise hs ha0 ha hp hj)⟩

end Collatz.L10430
