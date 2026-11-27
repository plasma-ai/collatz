/-
Collatz/ModelsComputation/L9886_UniformLipschitzReadoutBarrier/Proof.lean -- proof of claim L9886.

Wiki claim: wiki/theory/models_computation/L9886_uniform_lipschitz_readout_barrier (see
Statement.lean for the statement transcription; the card's _proof.md page carries the
prose proof this module renders, with its supporting pages word_concentration.md,
joint_windows.md and periodic_tails.md).

Proof route:

* Automata: closed strongly connected components are reachable from every state, and one
  entry word sends a finite family of readouts into such components (`exists_csc`,
  `exists_entry_word`).
* The finite Poisson equation on a closed strongly connected component, by the maximum
  and minimum principles and rank-nullity (`poisson`); its martingale part has second
  moment at most `ℓ 3^ℓ B²` over all words of length `ℓ` (`xiPart_moment`), so the
  average deviation `dev` of the run cost from `μ ℓ` over all words, in either reading
  direction, is `o(ℓ)` (`l1_runCost`, `dev_avg`).
* Pathwise sandwich: the deviation of a concatenation is at most the sum of the block
  deviations (`dev_flatten`, `dev_read`), with a linear junk bound for short pieces.
* Digits and counting: padded ternary digits `tdig` and their splitting; the exact
  uniform law of low digit windows of an affine image `γ + N m` of a free parameter, and
  a bounded density for its high windows below `log₃ N` (`count_low`, `count_high`),
  giving the averaged head deviation (`head_sum`).
* Periodic tails: after an odd run and `h` halvings, `2^h n ≡ -1 (mod 3^j)`; the digit
  blocks of such a tail are `⌊3^ℓ c / 2^h⌋` for carries `c` with `c 3^k ≡ 1 (mod 2^h)`,
  which repeat only with period divisible by `2^(h-2)` because 3 has order `2^(h-2)`
  modulo `2^h` (`orderOf_three`, `tail_block_sum`, `tail_sum`).
* Collatz dynamics: the Terras affine law and realisation of parity words, parity words
  fixing residues mod `2^d`, odd and even runs, affine size bounds, units preserved
  (`iterate_add_pow`, `terras_exists`, `parity_inj`, `odd_run`, `even_run`,
  `iterate_bounds`).
* Diophantine input: bounded gaps for `{J log₂ 3}` landing near an integer, by Dirichlet
  approximation and irrationality of `log₂ 3` (`dio_three_two`); 2 generates the units
  modulo `3^r` (`exists_two_pow_inv`).
* Construction (`construct`): parity blocks `w E^k O^j E^h` with balanced endpoints
  `2^K ≤ 3^J < 2^K (1 + 1/Den)`, a parity word avoiding the centres mod `2^d`, one free
  parameter fixing the low entry digits and the top entry digits of every endpoint; a
  good parameter by Markov's inequality, then pigeonhole on `(q, bitlen)` gives two
  endpoints with equal features whose readouts differ by at most `ε D`.
* The claim: uniform Lipschitzness against the summed payment `δ D` contradicts this
  (`barrier_holds`); a lattice-valued strictly decreasing scalar pays at least the
  lattice step (`latticeRank_holds`).
-/
import Collatz.ModelsComputation.L9886_UniformLipschitzReadoutBarrier.Statement

namespace Collatz.L9886

open Finset

section Auto

variable (A : TernaryReadout)

theorem runCost_append (s : Fin A.N) (u v : List (Fin 3)) :
    runCost A s (u ++ v) = runCost A s u + runCost A (runEnd A s u) v := by
  induction u generalizing s with
  | nil => simp [runCost, runEnd]
  | cons d u ih => simp only [List.cons_append, runCost, runEnd, ih]; ring

theorem runEnd_append (s : Fin A.N) (u v : List (Fin 3)) :
    runEnd A s (u ++ v) = runEnd A (runEnd A s u) v := by
  induction u generalizing s with
  | nil => simp [runEnd]
  | cons d u ih => simp only [List.cons_append, runEnd, ih]

/-- A set of states closed under all transitions. -/
def IsClosedSet (C : Finset (Fin A.N)) : Prop :=
  ∀ s ∈ C, ∀ d, A.step s d ∈ C

/-- A strongly connected set of states. -/
def IsSCSet (C : Finset (Fin A.N)) : Prop :=
  ∀ s ∈ C, ∀ t ∈ C, ∃ w, runEnd A s w = t

/-- A closed strongly connected component (nonempty). -/
def IsCSC (C : Finset (Fin A.N)) : Prop :=
  C.Nonempty ∧ IsClosedSet A C ∧ IsSCSet A C

theorem runEnd_mem {C : Finset (Fin A.N)} (hC : IsClosedSet A C) {s : Fin A.N} (hs : s ∈ C)
    (w : List (Fin 3)) : runEnd A s w ∈ C := by
  induction w generalizing s with
  | nil => simpa [runEnd] using hs
  | cons d w ih => exact ih (hC s hs d)

theorem exists_csc (s : Fin A.N) : ∃ C, IsCSC A C ∧ ∃ w, runEnd A s w ∈ C := by
  classical
  let reach : Fin A.N → Finset (Fin A.N) := fun x => univ.filter (fun y => ∃ w, runEnd A x w = y)
  have hmem : ∀ x y, y ∈ reach x ↔ ∃ w, runEnd A x w = y := by
    intro x y; simp [reach]
  have htrans : ∀ x y z, y ∈ reach x → z ∈ reach y → z ∈ reach x := by
    intro x y z hy hz
    obtain ⟨w1, rfl⟩ := (hmem _ _).1 hy
    obtain ⟨w2, rfl⟩ := (hmem _ _).1 hz
    exact (hmem _ _).2 ⟨w1 ++ w2, by rw [runEnd_append]⟩
  have hself : ∀ x, x ∈ reach x := fun x => (hmem _ _).2 ⟨[], rfl⟩
  obtain ⟨t, ht, hmin⟩ := (reach s).exists_min_image (fun t => (reach t).card) ⟨s, hself s⟩
  refine ⟨reach t, ⟨⟨t, hself t⟩, ?_, ?_⟩, ?_⟩
  · intro y hy d
    obtain ⟨w, rfl⟩ := (hmem _ _).1 hy
    exact (hmem _ _).2 ⟨w ++ [d], by rw [runEnd_append]; rfl⟩
  · intro y hy z hz
    have hsub : reach y ⊆ reach t := fun z hz => htrans _ _ _ hy hz
    have hys : y ∈ reach s := htrans _ _ _ ht hy
    have hcard := hmin y hys
    have heq : reach y = reach t := Finset.eq_of_subset_of_card_le hsub hcard
    have hz' : z ∈ reach y := heq ▸ hz
    exact (hmem _ _).1 hz'
  · exact (hmem _ _).1 ht |>.elim fun w hw => ⟨w, hw ▸ hself t⟩

end Auto

/-- One word sends every readout of a finite family, after a fixed
prefix, into a closed strongly connected component. -/
theorem exists_entry_word {ι : Type} (F : ι → TernaryReadout) (S : Finset ι)
    (w0 : List (Fin 3)) :
    ∃ u : List (Fin 3), ∀ i ∈ S, ∃ C, IsCSC (F i) C ∧
      runEnd (F i) (F i).start (w0 ++ u) ∈ C := by
  classical
  induction S using Finset.induction_on with
  | empty => exact ⟨[], by simp⟩
  | insert j S hj ih =>
    obtain ⟨u, hu⟩ := ih
    obtain ⟨C, hC, v, hv⟩ := exists_csc (F j) (runEnd (F j) (F j).start (w0 ++ u))
    refine ⟨u ++ v, fun i hi => ?_⟩
    rcases Finset.mem_insert.1 hi with rfl | hi
    · refine ⟨C, hC, ?_⟩
      rw [← List.append_assoc, runEnd_append]; exact hv
    · obtain ⟨C', hC', h'⟩ := hu i hi
      refine ⟨C', hC', ?_⟩
      rw [← List.append_assoc, runEnd_append]
      exact runEnd_mem _ hC'.2.1 h' v

end Collatz.L9886

namespace Collatz.L9886

open Finset

section Poisson

variable (A : TernaryReadout)

/-- Maximum principle: a function harmonic on a closed strongly connected
set is constant there. -/
theorem harmonic_const {C : Finset (Fin A.N)} (hC : IsCSC A C) (G : Fin A.N → ℝ)
    (hG : ∀ x ∈ C, 3 * G x = ∑ d : Fin 3, G (A.step x d)) :
    ∀ x ∈ C, ∀ y ∈ C, G x = G y := by
  obtain ⟨hne, hcl, hsc⟩ := hC
  obtain ⟨s0, hs0, hmax⟩ := C.exists_max_image G hne
  -- every successor of a maximiser is a maximiser
  have hstep : ∀ x ∈ C, G x = G s0 → ∀ d, G (A.step x d) = G s0 := by
    intro x hx hxe d
    have hle : ∀ e, G (A.step x e) ≤ G s0 := fun e => hmax _ (hcl x hx e)
    have hsum := hG x hx
    rw [Fin.sum_univ_three] at hsum
    have h0 := hle 0; have h1 := hle 1; have h2 := hle 2
    fin_cases d <;> simp <;> linarith
  have hrun : ∀ w x, x ∈ C → G x = G s0 → G (runEnd A x w) = G s0 := by
    intro w
    induction w with
    | nil => intro x _ h; simpa [runEnd] using h
    | cons d w ih =>
      intro x hx h
      exact ih _ (hcl x hx d) (hstep x hx h d)
  have hall : ∀ y ∈ C, G y = G s0 := by
    intro y hy
    obtain ⟨w, hw⟩ := hsc s0 hs0 y hy
    rw [← hw]; exact hrun w s0 hs0 rfl
  intro x hx y hy
  rw [hall x hx, hall y hy]

/-- Minimum principle: `G - P G = 1` is impossible on a closed set. -/
theorem not_sub_mean_eq_one {C : Finset (Fin A.N)} (hC : IsCSC A C) (G : Fin A.N → ℝ) :
    ¬ ∀ x ∈ C, 3 * G x - ∑ d : Fin 3, G (A.step x d) = 3 := by
  intro h
  obtain ⟨hne, hcl, _⟩ := hC
  obtain ⟨s0, hs0, hmin⟩ := C.exists_min_image G hne
  have hsum := h s0 hs0
  rw [Fin.sum_univ_three] at hsum
  have h0 := hmin _ (hcl s0 hs0 0)
  have h1 := hmin _ (hcl s0 hs0 1)
  have h2 := hmin _ (hcl s0 hs0 2)
  linarith

/-- The finite Poisson equation on a closed strongly connected set. -/
theorem poisson {C : Finset (Fin A.N)} (hC : IsCSC A C) :
    ∃ (μ : ℝ) (g : Fin A.N → ℝ), ∀ s ∈ C,
      ∑ d : Fin 3, (A.wt s d + g (A.step s d)) = 3 * (μ + g s) := by
  classical
  let L : (Fin A.N → ℝ) →ₗ[ℝ] (Fin A.N → ℝ) :=
    { toFun := fun g x => if x ∈ C then 3 * g x - ∑ d : Fin 3, g (A.step x d) else g x
      map_add' := by
        intro g h; funext x
        by_cases hx : x ∈ C
        · simp only [hx, ite_true, Pi.add_apply, Finset.sum_add_distrib]; ring
        · simp [hx]
      map_smul' := by
        intro c g; funext x
        by_cases hx : x ∈ C
        · simp only [hx, ite_true, Pi.smul_apply, smul_eq_mul, RingHom.id_apply,
            ← Finset.mul_sum]; ring
        · simp [hx] }
  let one : Fin A.N → ℝ := fun x => if x ∈ C then 3 else 0
  have hone : one ≠ 0 := by
    obtain ⟨x, hx⟩ := hC.1
    intro h
    have := congrFun h x
    simp [one, hx] at this
  -- kernel inside the span of `one`
  have hker : LinearMap.ker L ≤ ℝ ∙ one := by
    intro g hg
    rw [LinearMap.mem_ker] at hg
    have hout : ∀ x, x ∉ C → g x = 0 := by
      intro x hx
      have := congrFun hg x
      simpa [L, hx] using this
    have harm : ∀ x ∈ C, 3 * g x = ∑ d : Fin 3, g (A.step x d) := by
      intro x hx
      have := congrFun hg x
      simp only [L, LinearMap.coe_mk, AddHom.coe_mk, hx, ite_true, Pi.zero_apply] at this
      linarith
    have hconst := harmonic_const A hC g harm
    obtain ⟨x0, hx0⟩ := hC.1
    rw [Submodule.mem_span_singleton]
    refine ⟨g x0 / 3, ?_⟩
    funext x
    by_cases hx : x ∈ C
    · simp only [one, Pi.smul_apply, hx, ite_true, smul_eq_mul]
      rw [hconst x hx x0 hx0]; ring
    · simp [one, hx, hout x hx]
  have hnot : one ∉ LinearMap.range L := by
    rintro ⟨g, hg⟩
    apply not_sub_mean_eq_one A hC g
    intro x hx
    have := congrFun hg x
    simpa [L, one, hx] using this
  have hinf : LinearMap.range L ⊓ (ℝ ∙ one) = ⊥ := by
    rw [Submodule.eq_bot_iff]
    intro v hv
    obtain ⟨hv1, hv2⟩ := Submodule.mem_inf.1 hv
    obtain ⟨c, rfl⟩ := Submodule.mem_span_singleton.1 hv2
    by_cases hc : c = 0
    · simp [hc]
    · exfalso; apply hnot
      have := (LinearMap.range L).smul_mem c⁻¹ hv1
      rwa [smul_smul, inv_mul_cancel₀ hc, one_smul] at this
  have hrk := LinearMap.finrank_range_add_finrank_ker L
  have hk1 : Module.finrank ℝ (LinearMap.ker L) ≤ 1 := by
    calc Module.finrank ℝ (LinearMap.ker L) ≤ Module.finrank ℝ (ℝ ∙ one) :=
          Submodule.finrank_mono hker
      _ = 1 := finrank_span_singleton hone
  have hsup := Submodule.finrank_sup_add_finrank_inf_eq (LinearMap.range L) (ℝ ∙ one)
  rw [hinf, finrank_bot, finrank_span_singleton hone] at hsup
  have htop : LinearMap.range L ⊔ (ℝ ∙ one) = ⊤ := by
    apply Submodule.eq_top_of_finrank_eq
    apply le_antisymm (Submodule.finrank_le _)
    omega
  let wbar : Fin A.N → ℝ := fun x => ∑ d : Fin 3, A.wt x d
  have hw : wbar ∈ LinearMap.range L ⊔ (ℝ ∙ one) := by rw [htop]; trivial
  obtain ⟨y, hy, z, hz, hyz⟩ := Submodule.mem_sup.1 hw
  obtain ⟨g, rfl⟩ := hy
  obtain ⟨c, rfl⟩ := Submodule.mem_span_singleton.1 hz
  refine ⟨c, g, fun s hs => ?_⟩
  have := congrFun hyz s
  simp only [L, one, LinearMap.coe_mk, AddHom.coe_mk, hs, ite_true, Pi.add_apply,
    Pi.smul_apply, smul_eq_mul, wbar] at this
  rw [Finset.sum_add_distrib]
  linarith

end Poisson

end Collatz.L9886

namespace Collatz.L9886

open Finset

/-- The sum of `φ` over all ternary words of length `ℓ`. -/
def wsum (ℓ : ℕ) (φ : List (Fin 3) → ℝ) : ℝ :=
  ∑ f : Fin ℓ → Fin 3, φ (List.ofFn f)

theorem wsum_zero (φ : List (Fin 3) → ℝ) : wsum 0 φ = φ [] := by
  simp [wsum]

theorem wsum_succ (ℓ : ℕ) (φ : List (Fin 3) → ℝ) :
    wsum (ℓ + 1) φ = ∑ d : Fin 3, wsum ℓ (fun u => φ (d :: u)) := by
  unfold wsum
  rw [← (Fin.consEquiv (fun _ : Fin (ℓ + 1) => Fin 3)).sum_comp, Fintype.sum_prod_type]
  simp [Fin.consEquiv, List.ofFn_succ]

theorem wsum_congr {ℓ : ℕ} {φ ψ : List (Fin 3) → ℝ}
    (h : ∀ u : List (Fin 3), u.length = ℓ → φ u = ψ u) : wsum ℓ φ = wsum ℓ ψ := by
  unfold wsum
  exact Finset.sum_congr rfl fun f _ => h _ (List.length_ofFn)

theorem wsum_le {ℓ : ℕ} {φ ψ : List (Fin 3) → ℝ}
    (h : ∀ u : List (Fin 3), u.length = ℓ → φ u ≤ ψ u) : wsum ℓ φ ≤ wsum ℓ ψ := by
  unfold wsum
  exact Finset.sum_le_sum fun f _ => h _ (List.length_ofFn)

theorem wsum_add (ℓ : ℕ) (φ ψ : List (Fin 3) → ℝ) :
    wsum ℓ (fun u => φ u + ψ u) = wsum ℓ φ + wsum ℓ ψ := by
  unfold wsum; exact Finset.sum_add_distrib

theorem wsum_mul (ℓ : ℕ) (c : ℝ) (φ : List (Fin 3) → ℝ) :
    wsum ℓ (fun u => c * φ u) = c * wsum ℓ φ := by
  unfold wsum; rw [Finset.mul_sum]

theorem wsum_const (ℓ : ℕ) (c : ℝ) : wsum ℓ (fun _ => c) = 3 ^ ℓ * c := by
  unfold wsum; simp

theorem wsum_finset_sum {ι : Type} (S : Finset ι) (ℓ : ℕ) (φ : ι → List (Fin 3) → ℝ) :
    wsum ℓ (fun u => ∑ i ∈ S, φ i u) = ∑ i ∈ S, wsum ℓ (φ i) := by
  unfold wsum; exact Finset.sum_comm

theorem ofFn_rev_eq_reverse {ℓ : ℕ} (f : Fin ℓ → Fin 3) :
    List.ofFn (fun i => f i.rev) = (List.ofFn f).reverse := by
  apply List.ext_getElem
  · simp
  · intro i h1 h2
    simp only [List.getElem_ofFn, List.getElem_reverse, List.length_ofFn]
    congr 1
    ext
    simp only [List.length_ofFn] at h1
    simp [Fin.rev]
    omega

theorem wsum_reverse (ℓ : ℕ) (φ : List (Fin 3) → ℝ) :
    wsum ℓ (fun u => φ u.reverse) = wsum ℓ φ := by
  unfold wsum
  let e : (Fin ℓ → Fin 3) ≃ (Fin ℓ → Fin 3) :=
    { toFun := fun f i => f i.rev
      invFun := fun f i => f i.rev
      left_inv := fun f => by funext i; simp
      right_inv := fun f => by funext i; simp }
  rw [← e.sum_comp]
  apply Finset.sum_congr rfl
  intro f _
  simp only [e, Equiv.coe_fn_mk, ofFn_rev_eq_reverse, List.reverse_reverse]

section Moment

variable (A : TernaryReadout)

theorem abs_le_sq_div (x a : ℝ) (ha : 0 < a) : |x| ≤ x ^ 2 / a + a / 4 := by
  have h : 0 ≤ (|x| - a / 2) ^ 2 := sq_nonneg _
  have hx : x ^ 2 = |x| ^ 2 := (sq_abs x).symm
  rw [div_add_div _ _ (ne_of_gt ha) (by norm_num : (4:ℝ) ≠ 0), le_div_iff₀ (by positivity)]
  nlinarith

/-- The martingale part of a run. -/
def xiPart (μ : ℝ) (g : Fin A.N → ℝ) (s : Fin A.N) (u : List (Fin 3)) : ℝ :=
  runCost A s u - μ * u.length + g (runEnd A s u) - g s

theorem xiPart_cons (μ : ℝ) (g : Fin A.N → ℝ) (s : Fin A.N) (d : Fin 3) (u : List (Fin 3)) :
    xiPart A μ g s (d :: u) =
      (A.wt s d - μ + g (A.step s d) - g s) + xiPart A μ g (A.step s d) u := by
  simp only [xiPart, runCost, runEnd, List.length_cons, Nat.cast_add, Nat.cast_one]; ring

theorem xiPart_moment {C : Finset (Fin A.N)} (hC : IsClosedSet A C) (μ : ℝ)
    (g : Fin A.N → ℝ)
    (hP : ∀ s ∈ C, ∑ d : Fin 3, (A.wt s d + g (A.step s d)) = 3 * (μ + g s))
    (B : ℝ) (hB : ∀ s ∈ C, ∀ d, |A.wt s d - μ + g (A.step s d) - g s| ≤ B) :
    ∀ ℓ : ℕ, ∀ s ∈ C, wsum ℓ (xiPart A μ g s) = 0 ∧
      wsum ℓ (fun u => (xiPart A μ g s u) ^ 2) ≤ ℓ * 3 ^ ℓ * B ^ 2 := by
  intro ℓ
  induction ℓ with
  | zero =>
    intro s _
    simp [wsum_zero, xiPart, runCost, runEnd]
  | succ ℓ ih =>
    intro s hs
    have hsum0 : ∑ d : Fin 3, (A.wt s d - μ + g (A.step s d) - g s) = 0 := by
      have := hP s hs
      simp only [Fin.sum_univ_three] at this ⊢
      linarith
    constructor
    · rw [wsum_succ]
      simp_rw [xiPart_cons, wsum_add, wsum_const]
      simp_rw [(ih _ (hC s hs _)).1]
      simp only [add_zero, ← Finset.mul_sum, hsum0, mul_zero]
    · rw [wsum_succ]
      have hd : ∀ d : Fin 3, wsum ℓ (fun u => (xiPart A μ g s (d :: u)) ^ 2) ≤
          3 ^ ℓ * B ^ 2 + ℓ * 3 ^ ℓ * B ^ 2 := by
        intro d
        set φ := A.wt s d - μ + g (A.step s d) - g s
        have h1 := ih _ (hC s hs d)
        have hexp : (fun u => (xiPart A μ g s (d :: u)) ^ 2) = fun u =>
            φ ^ 2 + ((2 * φ) * xiPart A μ g (A.step s d) u +
              (xiPart A μ g (A.step s d) u) ^ 2) := by
          funext u; rw [xiPart_cons]; ring
        rw [hexp, wsum_add, wsum_const, wsum_add, wsum_mul, h1.1, mul_zero, zero_add]
        have hφ : φ ^ 2 ≤ B ^ 2 := by
          have := hB s hs d
          have hB0 : 0 ≤ B := le_trans (abs_nonneg _) this
          calc φ ^ 2 = |φ| ^ 2 := (sq_abs φ).symm
            _ ≤ B ^ 2 := pow_le_pow_left₀ (abs_nonneg _) this 2
        have h3 : (0:ℝ) ≤ 3 ^ ℓ := by positivity
        nlinarith [h1.2]
      calc ∑ d : Fin 3, wsum ℓ (fun u => (xiPart A μ g s (d :: u)) ^ 2)
          ≤ ∑ _d : Fin 3, (3 ^ ℓ * B ^ 2 + ℓ * 3 ^ ℓ * B ^ 2) := Finset.sum_le_sum fun d _ => hd d
        _ = ((ℓ + 1 : ℕ) : ℝ) * 3 ^ (ℓ + 1) * B ^ 2 := by
          simp; push_cast; ring

/-- The `L¹` law of large numbers for the run cost under uniform digits. -/
theorem l1_runCost {C : Finset (Fin A.N)} (hC : IsCSC A C) :
    ∃ μ : ℝ, ∀ ε > 0, ∃ ℓ0 : ℕ, ∀ ℓ ≥ ℓ0, ∀ s ∈ C,
      wsum ℓ (fun u => |runCost A s u - μ * u.length|) ≤ ε * ℓ * 3 ^ ℓ := by
  obtain ⟨μ, g, hP⟩ := poisson A hC
  refine ⟨μ, fun ε hε => ?_⟩
  set B : ℝ := ∑ s : Fin A.N, ∑ d : Fin 3, |A.wt s d - μ + g (A.step s d) - g s|
  set Gm : ℝ := ∑ s : Fin A.N, |g s|
  have hB : ∀ s ∈ C, ∀ d, |A.wt s d - μ + g (A.step s d) - g s| ≤ B := by
    intro s _ d
    calc |A.wt s d - μ + g (A.step s d) - g s|
        ≤ ∑ d : Fin 3, |A.wt s d - μ + g (A.step s d) - g s| :=
          Finset.single_le_sum (f := fun d => |A.wt s d - μ + g (A.step s d) - g s|)
            (fun _ _ => abs_nonneg _) (Finset.mem_univ d)
      _ ≤ B := Finset.single_le_sum
          (f := fun s => ∑ d : Fin 3, |A.wt s d - μ + g (A.step s d) - g s|)
          (fun _ _ => Finset.sum_nonneg fun _ _ => abs_nonneg _) (Finset.mem_univ s)
  have hG : ∀ s, |g s| ≤ Gm := fun s =>
    Finset.single_le_sum (f := fun s => |g s|) (fun _ _ => abs_nonneg _) (Finset.mem_univ s)
  have hGm : 0 ≤ Gm := le_trans (abs_nonneg _) (hG ⟨0, by
    rcases hC.1 with ⟨x, _⟩; exact lt_of_le_of_lt (Nat.zero_le _) x.2⟩)
  refine ⟨⌈(B ^ 2 / ε + 4 * Gm) / ε⌉₊ + 1, fun ℓ hℓ s hs => ?_⟩
  have hℓpos : (0:ℝ) < ℓ := by
    have : 1 ≤ ℓ := le_trans (Nat.le_add_left 1 _) hℓ
    exact_mod_cast this
  have hℓbig : (B ^ 2 / ε + 4 * Gm) / ε ≤ ℓ := by
    have h1 := Nat.le_ceil ((B ^ 2 / ε + 4 * Gm) / ε)
    have h2 : ((⌈(B ^ 2 / ε + 4 * Gm) / ε⌉₊ + 1 : ℕ) : ℝ) ≤ ℓ := by exact_mod_cast hℓ
    push_cast at h2
    linarith
  set a : ℝ := 2 * ε * ℓ
  have ha : 0 < a := by positivity
  have hpt : ∀ u : List (Fin 3), u.length = ℓ →
      |runCost A s u - μ * u.length| ≤
        (xiPart A μ g s u) ^ 2 / a + (a / 4 + 2 * Gm) := by
    intro u _
    have h1 := abs_le_sq_div (xiPart A μ g s u) a ha
    have hx : runCost A s u - μ * u.length =
        xiPart A μ g s u - g (runEnd A s u) + g s := by
      simp only [xiPart]; ring
    rw [hx]
    have := hG (runEnd A s u); have := hG s
    calc |xiPart A μ g s u - g (runEnd A s u) + g s|
        ≤ |xiPart A μ g s u| + |g (runEnd A s u)| + |g s| := by
          have := abs_add_le (xiPart A μ g s u - g (runEnd A s u)) (g s)
          have := abs_sub (xiPart A μ g s u) (g (runEnd A s u))
          linarith
      _ ≤ _ := by linarith
  have hm := (xiPart_moment A hC.2.1 μ g hP B hB ℓ s hs).2
  calc wsum ℓ (fun u => |runCost A s u - μ * u.length|)
      ≤ wsum ℓ (fun u => (1 / a) * (xiPart A μ g s u) ^ 2 + (a / 4 + 2 * Gm)) :=
        wsum_le fun u hu => by have := hpt u hu; rw [div_eq_mul_one_div] at this; linarith
    _ = (1 / a) * wsum ℓ (fun u => (xiPart A μ g s u) ^ 2) + 3 ^ ℓ * (a / 4 + 2 * Gm) := by
        rw [wsum_add, wsum_mul, wsum_const]
    _ ≤ (1 / a) * (ℓ * 3 ^ ℓ * B ^ 2) + 3 ^ ℓ * (a / 4 + 2 * Gm) := by
        gcongr
    _ ≤ ε * ℓ * 3 ^ ℓ := by
        have h3 : (0:ℝ) < 3 ^ ℓ := by positivity
        have hk : (1 / a) * (ℓ * 3 ^ ℓ * B ^ 2) = 3 ^ ℓ * (B ^ 2 / (2 * ε)) := by
          simp only [a]; field_simp
        rw [hk]
        have hb : B ^ 2 / (2 * ε) + 2 * Gm ≤ ε * ℓ / 2 := by
          have : B ^ 2 / ε + 4 * Gm ≤ ε * ℓ := by
            rw [div_le_iff₀ hε] at hℓbig; linarith
          have : B ^ 2 / (2 * ε) = (B ^ 2 / ε) / 2 := by field_simp
          linarith
        have : 3 ^ ℓ * (B ^ 2 / (2 * ε)) + 3 ^ ℓ * (a / 4 + 2 * Gm)
            = 3 ^ ℓ * (B ^ 2 / (2 * ε) + 2 * Gm + ε * ℓ / 2) := by simp only [a]; ring
        rw [this]
        nlinarith

/-- The deviation of a word: the sum over the component of the run-cost
deviations from the mean. -/
def dev (C : Finset (Fin A.N)) (μ : ℝ) (u : List (Fin 3)) : ℝ :=
  ∑ y ∈ C, |runCost A y u - μ * u.length|

theorem dev_nonneg (C : Finset (Fin A.N)) (μ : ℝ) (u : List (Fin 3)) : 0 ≤ dev A C μ u :=
  Finset.sum_nonneg fun _ _ => abs_nonneg _

theorem le_dev {C : Finset (Fin A.N)} (μ : ℝ) {s : Fin A.N} (hs : s ∈ C) (u : List (Fin 3)) :
    |runCost A s u - μ * u.length| ≤ dev A C μ u :=
  Finset.single_le_sum (f := fun y => |runCost A y u - μ * u.length|)
    (fun _ _ => abs_nonneg _) hs

theorem dev_append_le (μ : ℝ) (s : Fin A.N) (u v : List (Fin 3)) :
    |runCost A s (u ++ v) - μ * (u ++ v).length| ≤
      |runCost A s u - μ * u.length| + |runCost A (runEnd A s u) v - μ * v.length| := by
  rw [runCost_append, List.length_append]
  push_cast
  have := abs_add_le (runCost A s u - μ * u.length) (runCost A (runEnd A s u) v - μ * v.length)
  calc _ = |(runCost A s u - μ * u.length) + (runCost A (runEnd A s u) v - μ * v.length)| := by
        ring_nf
    _ ≤ _ := this

theorem dev_flatten {C : Finset (Fin A.N)} (hC : IsClosedSet A C) (μ : ℝ)
    (ws : List (List (Fin 3))) : ∀ s ∈ C,
    |runCost A s ws.flatten - μ * ws.flatten.length| ≤ (ws.map (dev A C μ)).sum := by
  induction ws with
  | nil => intro s _; simp [runCost]
  | cons w ws ih =>
    intro s hs
    rw [List.flatten_cons, List.map_cons, List.sum_cons]
    calc _ ≤ _ := dev_append_le A μ s w ws.flatten
      _ ≤ _ := add_le_add (le_dev A μ hs w) (ih _ (runEnd_mem A hC hs w))

theorem junk_bound (μ Bw : ℝ) (hBw : ∀ s d, |A.wt s d| ≤ Bw) (s : Fin A.N)
    (u : List (Fin 3)) : |runCost A s u - μ * u.length| ≤ (Bw + |μ|) * u.length := by
  induction u generalizing s with
  | nil => simp [runCost]
  | cons d u ih =>
    have h1 := ih (A.step s d)
    have h2 := hBw s d
    simp only [runCost, List.length_cons, Nat.cast_add, Nat.cast_one]
    have h3 : |A.wt s d + runCost A (A.step s d) u - μ * (u.length + 1)| ≤
        |A.wt s d| + |μ| + |runCost A (A.step s d) u - μ * u.length| := by
      have e : A.wt s d + runCost A (A.step s d) u - μ * (u.length + 1) =
          A.wt s d + (-μ) + (runCost A (A.step s d) u - μ * u.length) := by ring
      rw [e]
      calc _ ≤ |A.wt s d + -μ| + |runCost A (A.step s d) u - μ * u.length| := abs_add_le _ _
        _ ≤ _ := by have := abs_add_le (A.wt s d) (-μ); rw [abs_neg] at this; linarith
    calc _ ≤ _ := h3
      _ ≤ _ := by nlinarith

/-- The average deviation over all words of a long length is small, in
both reading directions. -/
theorem dev_avg {C : Finset (Fin A.N)} (hC : IsCSC A C) :
    ∃ μ : ℝ, ∀ ε > 0, ∃ ℓ0 : ℕ, ∀ ℓ ≥ ℓ0,
      wsum ℓ (dev A C μ) ≤ ε * ℓ * 3 ^ ℓ ∧
      wsum ℓ (fun u => dev A C μ u.reverse) ≤ ε * ℓ * 3 ^ ℓ := by
  obtain ⟨μ, hμ⟩ := l1_runCost A hC
  refine ⟨μ, fun ε hε => ?_⟩
  have hc : (0:ℝ) < C.card := by exact_mod_cast hC.1.card_pos
  obtain ⟨ℓ0, h0⟩ := hμ (ε / C.card) (by positivity)
  refine ⟨ℓ0, fun ℓ hℓ => ?_⟩
  have key : wsum ℓ (dev A C μ) ≤ ε * ℓ * 3 ^ ℓ := by
    unfold dev
    rw [wsum_finset_sum]
    calc ∑ y ∈ C, wsum ℓ (fun u => |runCost A y u - μ * u.length|)
        ≤ ∑ _y ∈ C, ε / C.card * ℓ * 3 ^ ℓ := Finset.sum_le_sum fun y hy => h0 ℓ hℓ y hy
      _ = ε * ℓ * 3 ^ ℓ := by
        rw [Finset.sum_const, nsmul_eq_mul]; field_simp
  exact ⟨key, by rw [wsum_reverse]; exact key⟩

end Moment

end Collatz.L9886

namespace Collatz.L9886

open Finset

/-- The `len` lowest ternary digits of `x`, least significant first,
padded with zeros. -/
def tdig (len x : ℕ) : List (Fin 3) :=
  List.ofFn fun i : Fin len => digitFin (x / 3 ^ (i : ℕ))

theorem tdig_length (len x : ℕ) : (tdig len x).length = len := by
  simp [tdig]

theorem digitFin_mod (x : ℕ) : digitFin (x % 3) = digitFin x := by
  simp [digitFin]

theorem tdig_succ (len x : ℕ) : tdig (len + 1) x = digitFin x :: tdig len (x / 3) := by
  simp only [tdig, List.ofFn_succ, Fin.val_zero, pow_zero, Nat.div_one, Fin.val_succ]
  congr 1
  congr 1
  funext i
  rw [pow_succ', Nat.div_div_eq_div_mul]

theorem tdig_add (a b x : ℕ) : tdig (a + b) x = tdig a x ++ tdig b (x / 3 ^ a) := by
  simp only [tdig]
  rw [List.ofFn_add]
  congr 1
  congr 1
  funext i
  simp only [Fin.natAdd, Fin.val_mk]
  rw [pow_add, Nat.div_div_eq_div_mul]

theorem tdig_zero (x : ℕ) : tdig 0 x = [] := by simp [tdig]

theorem tdig_mod (len x : ℕ) : tdig len (x % 3 ^ len) = tdig len x := by
  induction len generalizing x with
  | zero => simp [tdig]
  | succ len ih =>
    rw [tdig_succ, tdig_succ]
    have h1 : x % 3 ^ (len + 1) % 3 = x % 3 := by
      rw [pow_succ', Nat.mod_mul_right_mod]
    have h2 : x % 3 ^ (len + 1) / 3 = (x / 3) % 3 ^ len := by
      rw [pow_succ', Nat.mod_mul_right_div_self]
    rw [← digitFin_mod (x % 3 ^ (len + 1)), h1, digitFin_mod, h2, ih]

theorem tdig_eq_of_mod {len x y : ℕ} (h : x % 3 ^ len = y % 3 ^ len) :
    tdig len x = tdig len y := by
  rw [← tdig_mod len x, h, tdig_mod]

theorem canonicalWord_eq_tdig : ∀ (L n : ℕ), 3 ^ L ≤ n → n < 3 ^ (L + 1) →
    canonicalWord n = tdig (L + 1) n := by
  intro L
  induction L with
  | zero =>
    intro n h1 h2
    simp only [pow_zero] at h1
    have hn3 : n / 3 = 0 := Nat.div_eq_of_lt (by simpa using h2)
    rw [tdig_succ, tdig_zero, canonicalWord, Nat.digits_def' (by norm_num) (by omega), hn3]
    simp [digitFin_mod]
  | succ L ih =>
    intro n h1 h2
    have hpos : 0 < n := lt_of_lt_of_le (by positivity) h1
    rw [canonicalWord, Nat.digits_def' (by norm_num) hpos, List.map_cons, tdig_succ,
      digitFin_mod]
    congr 1
    apply ih
    · rw [Nat.le_div_iff_mul_le (by norm_num)]; rw [pow_succ] at h1; exact h1
    · rw [Nat.div_lt_iff_lt_mul (by norm_num)]; rw [pow_succ] at h2; exact h2

/-- Splitting a sum over `range (3 * M)` by the residue mod 3. -/
theorem sum_range_three_mul (M : ℕ) (F : ℕ → ℝ) :
    ∑ v ∈ range (3 * M), F v = ∑ d : Fin 3, ∑ w ∈ range M, F (d + 3 * w) := by
  induction M with
  | zero => simp
  | succ M ih =>
    rw [show 3 * (M + 1) = 3 * M + 1 + 1 + 1 by ring, Finset.sum_range_succ,
      Finset.sum_range_succ, Finset.sum_range_succ, ih]
    simp only [Finset.sum_range_succ, Fin.sum_univ_three, Fin.val_zero, Fin.val_one,
      Fin.val_two]
    push_cast
    ring_nf

theorem sum_range_tdig (ℓ : ℕ) (φ : List (Fin 3) → ℝ) :
    ∑ v ∈ range (3 ^ ℓ), φ (tdig ℓ v) = wsum ℓ φ := by
  induction ℓ generalizing φ with
  | zero => simp [wsum_zero, tdig_zero]
  | succ ℓ ih =>
    rw [pow_succ', sum_range_three_mul, wsum_succ]
    apply Finset.sum_congr rfl
    intro d _
    rw [← ih]
    apply Finset.sum_congr rfl
    intro w _
    rw [tdig_succ]
    have h1 : digitFin ((d : ℕ) + 3 * w) = d := by
      ext; simp [digitFin]
    have h2 : ((d : ℕ) + 3 * w) / 3 = w := by omega
    rw [h1, h2]

/-- Bounding a sum over parameters through the fibres of a ternary value. -/
theorem sum_le_fiber {S : Finset ℕ} {ℓ : ℕ} (val : ℕ → ℕ) (hval : ∀ m ∈ S, val m < 3 ^ ℓ)
    (c : ℝ) (hc : ∀ v < 3 ^ ℓ, ((S.filter fun m => val m = v).card : ℝ) ≤ c)
    (F : List (Fin 3) → ℝ) (hF : ∀ u, 0 ≤ F u) :
    ∑ m ∈ S, F (tdig ℓ (val m)) ≤ c * wsum ℓ F := by
  rw [← Finset.sum_fiberwise_of_maps_to (t := range (3 ^ ℓ)) (g := val)
    (fun m hm => Finset.mem_range.2 (hval m hm)), ← sum_range_tdig, Finset.mul_sum]
  apply Finset.sum_le_sum
  intro v hv
  have : ∑ m ∈ S with val m = v, F (tdig ℓ (val m)) =
      ((S.filter fun m => val m = v).card : ℝ) * F (tdig ℓ v) := by
    rw [Finset.sum_congr rfl (g := fun _ => F (tdig ℓ v))
      (fun m hm => by rw [(Finset.mem_filter.1 hm).2]), Finset.sum_const, nsmul_eq_mul]
  rw [this]
  exact mul_le_mul_of_nonneg_right (hc v (Finset.mem_range.1 hv)) (hF _)

end Collatz.L9886

namespace Collatz.L9886

open Finset

theorem count_low (N γ lam p ℓ V : ℕ) (hN : Nat.Coprime N 3) (h : p + ℓ ≤ lam) :
    ((range (3 ^ lam)).filter (fun m => ((γ + N * m) / 3 ^ p) % 3 ^ ℓ = V)).card ≤
      3 ^ (lam - ℓ) := by
  set Q := 3 ^ (p + ℓ) with hQ
  have hQpos : 0 < Q := by positivity
  have hsplit : 3 ^ lam = Q * 3 ^ (lam - p - ℓ) := by
    rw [hQ, ← pow_add]; congr 1; omega
  have hcard : (range (3 ^ (lam - p - ℓ)) ×ˢ range (3 ^ p)).card = 3 ^ (lam - ℓ) := by
    rw [Finset.card_product, card_range, card_range, ← pow_add]; congr 1; omega
  rw [← hcard]
  apply Finset.card_le_card_of_injOn (fun m => (m / Q, (γ + N * m) % 3 ^ p))
  · intro m hm
    have hm' := Finset.mem_range.1 (Finset.mem_filter.1 hm).1
    simp only [Finset.coe_product, Set.mem_prod, Finset.mem_coe, Finset.mem_range]
    refine ⟨?_, Nat.mod_lt _ (by positivity)⟩
    rw [Nat.div_lt_iff_lt_mul hQpos]; rw [hsplit] at hm'; linarith
  · intro m1 hm1 m2 hm2 heq
    simp only [Prod.mk.injEq] at heq
    obtain ⟨hq, hr⟩ := heq
    have hv1 := (Finset.mem_filter.1 hm1).2
    have hv2 := (Finset.mem_filter.1 hm2).2
    have hmodQ : (γ + N * m1) % Q = (γ + N * m2) % Q := by
      rw [hQ, pow_add, Nat.mod_mul, Nat.mod_mul, hr, hv1, hv2]
    have hcong : N * m1 ≡ N * m2 [MOD Q] := by
      have : γ + N * m1 ≡ γ + N * m2 [MOD Q] := hmodQ
      exact Nat.ModEq.add_left_cancel' γ this
    have hcop : Nat.Coprime N Q := Nat.Coprime.pow_right _ hN
    have hm : m1 ≡ m2 [MOD Q] := Nat.ModEq.cancel_left_of_coprime (by
      rw [Nat.gcd_comm]; exact hcop) hcong
    rw [← Nat.div_add_mod m1 Q, ← Nat.div_add_mod m2 Q, hq, hm]

theorem count_high (N γ lam p ℓ V : ℕ) (hN1 : 1 ≤ N) (hNp : N ≤ 3 ^ p)
    (hpl : 3 ^ (p + ℓ) ≤ N * 3 ^ lam) :
    ((range (3 ^ lam)).filter (fun m => ((γ + N * m) / 3 ^ p) % 3 ^ ℓ = V)).card ≤
      6 * 3 ^ (lam - ℓ) := by
  set Q := 3 ^ (p + ℓ) with hQ
  have hQpos : 0 < Q := by positivity
  have hp3 : 0 < 3 ^ p := by positivity
  set α := N * 3 ^ lam / Q
  set β := 3 ^ p / N
  have hα : 1 ≤ α := (Nat.le_div_iff_mul_le hQpos).2 (by simpa using hpl)
  have hβ : 1 ≤ β := (Nat.le_div_iff_mul_le (by omega)).2 (by simpa using hNp)
  have hℓ : ℓ ≤ lam := by
    have : 3 ^ (p + ℓ) ≤ 3 ^ (p + lam) := by
      rw [pow_add 3 p lam]; calc _ ≤ N * 3 ^ lam := hpl
        _ ≤ 3 ^ p * 3 ^ lam := Nat.mul_le_mul_right _ hNp
    have := (Nat.pow_le_pow_iff_right (by norm_num : 1 < 3)).1 this
    omega
  have hαβ : α * β ≤ 3 ^ (lam - ℓ) := by
    calc α * β ≤ (N * 3 ^ lam * 3 ^ p) / (Q * N) := Nat.div_mul_div_le _ _ _ _
      _ = 3 ^ (lam - ℓ) := by
        rw [Nat.div_eq_iff_eq_mul_left (by positivity)]
        · rw [hQ]
          have : 3 ^ lam = 3 ^ (lam - ℓ) * 3 ^ ℓ := by rw [← pow_add]; congr 1; omega
          rw [this, pow_add]; ring
        · refine ⟨3 ^ (lam - ℓ), ?_⟩
          rw [hQ]
          have : 3 ^ lam = 3 ^ (lam - ℓ) * 3 ^ ℓ := by rw [← pow_add]; congr 1; omega
          rw [this, pow_add]; ring
  calc _ ≤ (range (α + 2) ×ˢ range (β + 1)).card := by
        apply Finset.card_le_card_of_injOn
          (fun m => ((γ + N * m) / Q - γ / Q, ((γ + N * m) % 3 ^ p) / N))
        · intro m hm
          have hm' := Finset.mem_range.1 (Finset.mem_filter.1 hm).1
          simp only [Finset.coe_product, Set.mem_prod, Finset.mem_coe, Finset.mem_range]
          constructor
          · have h1 : (γ + N * m) / Q ≤ (γ + N * 3 ^ lam) / Q :=
              Nat.div_le_div_right (by nlinarith)
            have h2 : (γ + N * 3 ^ lam) / Q ≤ γ / Q + α + 1 := by
              rw [Nat.add_div hQpos]; split_ifs <;> simp [α]
            omega
          · have := Nat.mod_lt (γ + N * m) hp3
            have : (γ + N * m) % 3 ^ p / N ≤ 3 ^ p / N := Nat.div_le_div_right this.le
            omega
        · intro m1 hm1 m2 hm2 heq
          simp only [Prod.mk.injEq] at heq
          obtain ⟨hq, hr⟩ := heq
          have hv1 := (Finset.mem_filter.1 hm1).2
          have hv2 := (Finset.mem_filter.1 hm2).2
          have hge : ∀ m, γ / Q ≤ (γ + N * m) / Q := fun m => Nat.div_le_div_right (by omega)
          have hq' : (γ + N * m1) / Q = (γ + N * m2) / Q := by
            have := hge m1; have := hge m2; omega
          have hdiv : ∀ x, x / 3 ^ p = x / 3 ^ p % 3 ^ ℓ + 3 ^ ℓ * (x / Q) := by
            intro x
            rw [hQ, pow_add, ← Nat.div_div_eq_div_mul]
            exact (Nat.mod_add_div _ _).symm
          have hw : (γ + N * m1) / 3 ^ p = (γ + N * m2) / 3 ^ p := by
            rw [hdiv, hdiv (γ + N * m2), hv1, hv2, hq']
          by_contra hne
          rcases Nat.lt_or_gt_of_ne hne with hlt | hlt
          · have e1 := Nat.div_add_mod (γ + N * m1) (3 ^ p)
            have e2 := Nat.div_add_mod (γ + N * m2) (3 ^ p)
            have hk : (γ + N * m2) % 3 ^ p = (γ + N * m1) % 3 ^ p + N * (m2 - m1) := by
              have : N * m2 = N * m1 + N * (m2 - m1) := by
                rw [← Nat.mul_add]; congr 1; omega
              rw [← hw] at e2; linarith
            rw [hk, Nat.add_mul_div_left _ _ (by omega)] at hr
            have : 1 ≤ m2 - m1 := by omega
            omega
          · have e1 := Nat.div_add_mod (γ + N * m1) (3 ^ p)
            have e2 := Nat.div_add_mod (γ + N * m2) (3 ^ p)
            have hk : (γ + N * m1) % 3 ^ p = (γ + N * m2) % 3 ^ p + N * (m1 - m2) := by
              have : N * m1 = N * m2 + N * (m1 - m2) := by
                rw [← Nat.mul_add]; congr 1; omega
              rw [hw] at e1; linarith
            rw [hk, Nat.add_mul_div_left _ _ (by omega)] at hr
            have : 1 ≤ m1 - m2 := by omega
            omega
    _ = (α + 2) * (β + 1) := by rw [Finset.card_product, card_range, card_range]
    _ ≤ 6 * 3 ^ (lam - ℓ) := by nlinarith

theorem count_tail (h ℓ V : ℕ) :
    ((range (2 ^ h)).filter (fun c => 3 ^ ℓ * c / 2 ^ h = V)).card ≤ 2 ^ h / 3 ^ ℓ + 2 := by
  have h3 : 0 < 3 ^ ℓ := by positivity
  have h2 : 0 < 2 ^ h := by positivity
  set c0 := V * 2 ^ h / 3 ^ ℓ
  calc _ ≤ (range (2 ^ h / 3 ^ ℓ + 2)).card := by
        apply Finset.card_le_card_of_injOn (fun c => c - c0)
        · intro c hc
          have hv := (Finset.mem_filter.1 hc).2
          simp only [Finset.mem_coe, Finset.mem_range]
          have hlo : V * 2 ^ h ≤ 3 ^ ℓ * c := by
            rw [← hv]; exact Nat.div_mul_le_self _ _
          have hhi : 3 ^ ℓ * c < (V + 1) * 2 ^ h := by
            have e1 := Nat.div_add_mod (3 ^ ℓ * c) (2 ^ h)
            have e2 := Nat.mod_lt (3 ^ ℓ * c) h2
            rw [hv] at e1; nlinarith
          have hc0 : V * 2 ^ h < 3 ^ ℓ * (c0 + 1) := by
            have e1 := Nat.div_add_mod (V * 2 ^ h) (3 ^ ℓ)
            have e2 := Nat.mod_lt (V * 2 ^ h) h3
            simp only [c0]; nlinarith
          have e := Nat.lt_div_mul_add (a := 2 ^ h) h3
          have hm : 3 ^ ℓ * c < 3 ^ ℓ * (c0 + (2 ^ h / 3 ^ ℓ + 2)) := by nlinarith
          have := lt_of_mul_lt_mul_left hm (Nat.zero_le _)
          generalize 2 ^ h / 3 ^ ℓ = q at this ⊢
          clear_value c0
          omega
        · intro c1 hc1 c2 hc2 heq
          simp only at heq
          have hge : ∀ c ∈ (range (2 ^ h)).filter (fun c => 3 ^ ℓ * c / 2 ^ h = V), c0 ≤ c := by
            intro c hc
            have hv := (Finset.mem_filter.1 hc).2
            have hlo : V * 2 ^ h ≤ 3 ^ ℓ * c := by
              rw [← hv]; exact Nat.div_mul_le_self _ _
            simp only [c0]
            exact Nat.div_le_of_le_mul hlo
          have := hge c1 hc1; have := hge c2 hc2
          omega
    _ = _ := card_range _

theorem count_period (cb : ℕ → ℕ) (P nb c : ℕ) (_hP : 0 < P)
    (hper : ∀ b1 b2, b1 ≤ b2 → cb b1 = cb b2 → P ∣ b2 - b1) :
    ((range nb).filter (fun b => cb b = c)).card ≤ nb / P + 1 := by
  calc _ ≤ (range (nb / P + 1)).card := by
        apply Finset.card_le_card_of_injOn (fun b => b / P)
        · intro b hb
          have := Finset.mem_range.1 (Finset.mem_filter.1 hb).1
          simp only [Finset.mem_coe, Finset.mem_range]
          have : b / P ≤ nb / P := Nat.div_le_div_right this.le
          omega
        · intro b1 hb1 b2 hb2 heq
          simp only at heq
          have e1 := (Finset.mem_filter.1 hb1).2
          have e2 := (Finset.mem_filter.1 hb2).2
          have hmod : b1 % P = b2 % P := by
            rcases le_total b1 b2 with h | h
            · have := hper b1 b2 h (e1.trans e2.symm)
              exact ((Nat.modEq_iff_dvd' h).2 this)
            · have := hper b2 b1 h (e2.trans e1.symm)
              exact ((Nat.modEq_iff_dvd' h).2 this).symm
          rw [← Nat.div_add_mod b1 P, ← Nat.div_add_mod b2 P, heq, hmod]
    _ = _ := card_range _

end Collatz.L9886

namespace Collatz.L9886

open Finset

theorem three_pow_two_pow (m : ℕ) (hm : 1 ≤ m) :
    ∃ o : ℕ, Odd o ∧ 3 ^ (2 ^ m) = 1 + 2 ^ (m + 2) * o := by
  induction m, hm using Nat.le_induction with
  | base => exact ⟨1, odd_one, by norm_num⟩
  | succ m hm ih =>
    obtain ⟨o, ho, he⟩ := ih
    refine ⟨o + 2 ^ (m + 1) * o ^ 2, ?_, ?_⟩
    · have : Even (2 ^ (m + 1) * o ^ 2) := ⟨2 ^ m * o ^ 2, by rw [pow_succ]; ring⟩
      exact ho.add_even this
    · rw [pow_succ, pow_mul, he]; ring

/-- The order of 3 modulo `2^h` (`h ≥ 4`) is `2^(h-2)`. -/
theorem orderOf_three (h : ℕ) (hh : 4 ≤ h) : orderOf (3 : ZMod (2 ^ h)) = 2 ^ (h - 2) := by
  have : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩
  have hk : h - 2 = (h - 3) + 1 := by omega
  rw [hk]
  apply orderOf_eq_prime_pow
  · obtain ⟨o, ho, he⟩ := three_pow_two_pow (h - 3) (by omega)
    intro heq
    have : ((3 ^ 2 ^ (h - 3) : ℕ) : ZMod (2 ^ h)) = ((1 : ℕ) : ZMod (2 ^ h)) := by
      push_cast; exact heq
    rw [ZMod.natCast_eq_natCast_iff', he] at this
    have h2 : 2 ^ (h - 3 + 2) * o = 2 ^ (h - 1) * o := by congr 2; omega
    rw [h2] at this
    have h1 : 1 % 2 ^ h = 1 := Nat.mod_eq_of_lt (Nat.one_lt_two_pow (by omega))
    rw [h1] at this
    obtain ⟨t, rfl⟩ := ho
    have hp : 2 ^ h = 2 ^ (h - 1) * 2 := by rw [← pow_succ]; congr 1; omega
    have hq : 2 ≤ 2 ^ (h - 1) := by
      calc 2 = 2 ^ 1 := by norm_num
        _ ≤ 2 ^ (h - 1) := Nat.pow_le_pow_right (by norm_num) (by omega)
    have e2 : 1 + 2 ^ (h - 1) * (2 * t + 1) = (1 + 2 ^ (h - 1)) + 2 ^ h * t := by
      rw [hp]; ring
    rw [e2, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt (by omega)] at this
    omega
  · obtain ⟨o, _, he⟩ := three_pow_two_pow (h - 3 + 1) (by omega)
    have : ((3 ^ 2 ^ (h - 3 + 1) : ℕ) : ZMod (2 ^ h)) = ((1 : ℕ) : ZMod (2 ^ h)) := by
      rw [ZMod.natCast_eq_natCast_iff', he]
      have h2 : 2 ^ (h - 3 + 1 + 2) = 2 ^ h := by congr 1; omega
      rw [h2, Nat.add_mul_mod_self_left]
    push_cast at this; exact this

theorem dvd_of_three_pow_eq_one (h x : ℕ) (hh : 4 ≤ h) (hx : (3 : ZMod (2 ^ h)) ^ x = 1) :
    2 ^ (h - 2) ∣ x := by
  rw [← orderOf_three h hh]; exact orderOf_dvd_of_pow_eq_one hx

/-- The tail carries: `c_k = (2^h (N mod 3^k) + 1) / 3^k`. -/
def tailC (h N k : ℕ) : ℕ := (2 ^ h * (N % 3 ^ k) + 1) / 3 ^ k

theorem tailC_spec (h N K k : ℕ) (hdiv : 3 ^ K ∣ 2 ^ h * N + 1) (hk : k ≤ K) :
    3 ^ k * tailC h N k = 2 ^ h * (N % 3 ^ k) + 1 := by
  have hdk : 3 ^ k ∣ 2 ^ h * N + 1 := (pow_dvd_pow 3 hk).trans hdiv
  have : 3 ^ k ∣ 2 ^ h * (N % 3 ^ k) + 1 := by
    have e : 2 ^ h * N + 1 = (2 ^ h * (N % 3 ^ k) + 1) + 3 ^ k * (2 ^ h * (N / 3 ^ k)) := by
      have := Nat.mod_add_div N (3 ^ k)
      calc 2 ^ h * N + 1 = 2 ^ h * (N % 3 ^ k + 3 ^ k * (N / 3 ^ k)) + 1 := by rw [this]
        _ = _ := by ring
    rw [e] at hdk
    exact (Nat.dvd_add_right (dvd_mul_right _ _)).1 (by simpa [add_comm] using hdk)
  exact Nat.mul_div_cancel' this

theorem tailC_lt (h N K k : ℕ) (hh : 1 ≤ h) (hdiv : 3 ^ K ∣ 2 ^ h * N + 1) (hk : k ≤ K) :
    tailC h N k < 2 ^ h := by
  have e := tailC_spec h N K k hdiv hk
  have h1 : N % 3 ^ k < 3 ^ k := Nat.mod_lt _ (by positivity)
  have h3 : 0 < 3 ^ k := by positivity
  by_contra hc
  push Not at hc
  have : 3 ^ k * 2 ^ h ≤ 3 ^ k * tailC h N k := Nat.mul_le_mul_left _ hc
  have : 2 ^ h * (N % 3 ^ k) + 2 ^ h ≤ 2 ^ h * 3 ^ k := by
    have := Nat.mul_le_mul_left (2 ^ h) (Nat.succ_le_of_lt h1); linarith
  have : 2 ≤ 2 ^ h := by
    calc 2 = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ h := Nat.pow_le_pow_right (by norm_num) hh
  have : 3 ^ k * 2 ^ h = 2 ^ h * 3 ^ k := Nat.mul_comm _ _
  linarith

theorem tailC_unit (h N K k : ℕ) (hdiv : 3 ^ K ∣ 2 ^ h * N + 1) (hk : k ≤ K) :
    (tailC h N k : ZMod (2 ^ h)) * 3 ^ k = 1 := by
  have e := tailC_spec h N K k hdiv hk
  have : ((3 ^ k * tailC h N k : ℕ) : ZMod (2 ^ h)) = ((2 ^ h * (N % 3 ^ k) + 1 : ℕ) : ZMod (2 ^ h)) := by
    rw [e]
  push_cast at this
  have h0 : (2 : ZMod (2 ^ h)) ^ h = 0 := by exact_mod_cast ZMod.natCast_self (2 ^ h)
  rw [h0, zero_mul, zero_add] at this
  rw [mul_comm]; exact this

theorem tail_block_val (h N K k ℓ : ℕ) (hh : 1 ≤ h) (hdiv : 3 ^ K ∣ 2 ^ h * N + 1) (hk : k + ℓ ≤ K) :
    (N / 3 ^ k) % 3 ^ ℓ = 3 ^ ℓ * tailC h N (k + ℓ) / 2 ^ h := by
  have e1 := tailC_spec h N K (k + ℓ) hdiv hk
  have e0 := tailC_spec h N K k hdiv (by omega)
  have hlt := tailC_lt h N K k hh hdiv (by omega)
  have hm : N % 3 ^ (k + ℓ) = N % 3 ^ k + 3 ^ k * ((N / 3 ^ k) % 3 ^ ℓ) := by
    rw [pow_add, Nat.mod_mul]
  set V := (N / 3 ^ k) % 3 ^ ℓ
  have key : 3 ^ ℓ * tailC h N (k + ℓ) = tailC h N k + 2 ^ h * V := by
    have h3 : 0 < 3 ^ k := by positivity
    apply Nat.eq_of_mul_eq_mul_left h3
    calc 3 ^ k * (3 ^ ℓ * tailC h N (k + ℓ)) = 3 ^ (k + ℓ) * tailC h N (k + ℓ) := by
          rw [pow_add]; ring
      _ = 2 ^ h * (N % 3 ^ k + 3 ^ k * V) + 1 := by rw [e1, hm]
      _ = 3 ^ k * tailC h N k + 3 ^ k * (2 ^ h * V) := by rw [e0]; ring
      _ = _ := by ring
  rw [key, Nat.add_mul_div_left _ _ (by positivity), Nat.div_eq_of_lt hlt, zero_add]

/-- The block sum over a periodic tail: blocks of odd length `ℓ` of the
low ternary digits of `N` with `2^h N ≡ -1 (mod 3^(k0 + nb ℓ))`. -/
theorem tail_block_sum (h ℓ k0 nb N : ℕ) (hh : 4 ≤ h) (hℓ : Odd ℓ)
    (hdiv : 3 ^ (k0 + nb * ℓ) ∣ 2 ^ h * N + 1) (D : List (Fin 3) → ℝ) (hD : ∀ u, 0 ≤ D u) :
    ∑ b ∈ range nb, D (tdig ℓ (N / 3 ^ (k0 + b * ℓ))) ≤
      ((nb / 2 ^ (h - 2) + 1 : ℕ) : ℝ) * (((2 ^ h / 3 ^ ℓ + 2 : ℕ) : ℝ) * wsum ℓ D) := by
  set cb : ℕ → ℕ := fun b => tailC h N (k0 + b * ℓ + ℓ)
  have hval : ∀ b ∈ range nb, tdig ℓ (N / 3 ^ (k0 + b * ℓ)) = tdig ℓ (3 ^ ℓ * cb b / 2 ^ h) := by
    intro b hb
    have hb' := Finset.mem_range.1 hb
    have : b * ℓ + ℓ ≤ nb * ℓ := by
      have := Nat.mul_le_mul_right ℓ (Nat.succ_le_of_lt hb'); rw [Nat.succ_mul] at this; exact this
    rw [← tdig_mod ℓ (N / 3 ^ (k0 + b * ℓ)),
      tail_block_val h N (k0 + nb * ℓ) _ ℓ (by omega) hdiv (by omega)]
  have hcb_lt : ∀ b ∈ range nb, cb b < 2 ^ h := by
    intro b hb
    have hb' := Finset.mem_range.1 hb
    apply tailC_lt h N (k0 + nb * ℓ) _ (by omega) hdiv
    have := Nat.mul_le_mul_right ℓ (Nat.succ_le_of_lt hb'); rw [Nat.succ_mul] at this; omega
  have hper : ∀ b1 b2, b1 ≤ b2 → b2 < nb → cb b1 = cb b2 → 2 ^ (h - 2) ∣ b2 - b1 := by
    intro b1 b2 h12 h2 heq
    have hk2 : k0 + b2 * ℓ + ℓ ≤ k0 + nb * ℓ := by
      have := Nat.mul_le_mul_right ℓ (Nat.succ_le_of_lt h2); rw [Nat.succ_mul] at this; omega
    have hk1 : k0 + b1 * ℓ + ℓ ≤ k0 + nb * ℓ := by
      have := Nat.mul_le_mul_right ℓ h12; omega
    have u1 := tailC_unit h N _ _ hdiv hk1
    have u2 := tailC_unit h N _ _ hdiv hk2
    have hk : k0 + b2 * ℓ + ℓ = (k0 + b1 * ℓ + ℓ) + (b2 - b1) * ℓ := by
      rw [Nat.sub_mul]; have := Nat.mul_le_mul_right ℓ h12; omega
    have h3 : (3 : ZMod (2 ^ h)) ^ ((b2 - b1) * ℓ) = 1 := by
      have heq' : (tailC h N (k0 + b1 * ℓ + ℓ) : ZMod (2 ^ h)) =
          (tailC h N (k0 + b2 * ℓ + ℓ) : ZMod (2 ^ h)) := by
        simp only [cb] at heq; rw [heq]
      rw [← heq', hk, pow_add, ← mul_assoc, u1, one_mul] at u2
      exact u2
    have hd := dvd_of_three_pow_eq_one h _ hh h3
    have hcop : Nat.Coprime (2 ^ (h - 2)) ℓ := by
      apply Nat.Coprime.pow_left
      exact (Nat.coprime_two_left.2 hℓ)
    exact hcop.dvd_of_dvd_mul_right hd
  rw [Finset.sum_congr rfl (fun b hb => by rw [hval b hb])]
  rw [← Finset.sum_fiberwise_of_maps_to (t := range (2 ^ h)) (g := cb)
    (fun b hb => Finset.mem_range.2 (hcb_lt b hb))]
  calc ∑ c ∈ range (2 ^ h), ∑ b ∈ range nb with cb b = c, D (tdig ℓ (3 ^ ℓ * cb b / 2 ^ h))
      = ∑ c ∈ range (2 ^ h), (((range nb).filter fun b => cb b = c).card : ℝ) *
          D (tdig ℓ (3 ^ ℓ * c / 2 ^ h)) := by
        apply Finset.sum_congr rfl; intro c _
        rw [Finset.sum_congr rfl (g := fun _ => D (tdig ℓ (3 ^ ℓ * c / 2 ^ h)))
          (fun b hb => by rw [(Finset.mem_filter.1 hb).2]), Finset.sum_const, nsmul_eq_mul]
    _ ≤ ∑ c ∈ range (2 ^ h), ((nb / 2 ^ (h - 2) + 1 : ℕ) : ℝ) * D (tdig ℓ (3 ^ ℓ * c / 2 ^ h)) := by
        apply Finset.sum_le_sum; intro c _
        apply mul_le_mul_of_nonneg_right _ (hD _)
        have := count_period (fun b => if b < nb then cb b else 2 ^ h + b) (2 ^ (h - 2)) nb c
          (by positivity) (by
            intro b1 b2 h12 heq
            by_cases hb2 : b2 < nb
            · have hb1 : b1 < nb := lt_of_le_of_lt h12 hb2
              simp only [hb1, hb2, ite_true] at heq
              exact hper b1 b2 h12 hb2 heq
            · by_cases hb1 : b1 < nb
              · simp only [hb1, hb2, ite_true, ite_false] at heq
                have := hcb_lt b1 (Finset.mem_range.2 hb1); omega
              · simp only [hb1, hb2, ite_false] at heq
                have : b1 = b2 := by omega
                subst this; simp)
        have hfilt : ((range nb).filter fun b => cb b = c) =
            ((range nb).filter fun b => (if b < nb then cb b else 2 ^ h + b) = c) := by
          apply Finset.filter_congr
          intro b hb; simp [Finset.mem_range.1 hb]
        rw [hfilt]
        exact_mod_cast this
    _ = ((nb / 2 ^ (h - 2) + 1 : ℕ) : ℝ) * ∑ c ∈ range (2 ^ h), D (tdig ℓ (3 ^ ℓ * c / 2 ^ h)) := by
        rw [Finset.mul_sum]
    _ ≤ _ := by
        apply mul_le_mul_of_nonneg_left _ (by positivity)
        apply sum_le_fiber (fun c => 3 ^ ℓ * c / 2 ^ h)
        · intro c hc
          have := Finset.mem_range.1 hc
          rw [Nat.div_lt_iff_lt_mul (by positivity)]
          exact Nat.mul_lt_mul_of_pos_left this (by positivity)
        · intro v _
          exact_mod_cast count_tail h ℓ v
        · exact hD

end Collatz.L9886

namespace Collatz.L9886

open Finset

theorem collatzT_even' {x : ℕ} (h : x % 2 = 0) : 2 * collatzT x = x := by
  rw [collatzT_of_even h]; omega

theorem collatzT_odd' {x : ℕ} (h : x % 2 = 1) : 2 * collatzT x = 3 * x + 1 := by
  rw [collatzT_of_odd h]; omega

theorem oddSteps_succ' (n k : ℕ) : oddSteps n (k + 1) = oddSteps n k + collatzT^[k] n % 2 := by
  simp [oddSteps, Finset.sum_range_succ, parityVec]

theorem iterate_succ_apply'' (k n : ℕ) : collatzT^[k + 1] n = collatzT (collatzT^[k] n) :=
  Function.iterate_succ_apply' _ _ _

theorem collatzT_add_two_mul (x c : ℕ) :
    collatzT (x + 2 * c) = collatzT x + (if x % 2 = 0 then c else 3 * c) := by
  rcases Nat.mod_two_eq_zero_or_one x with hx | hx
  · have hz : (x + 2 * c) % 2 = 0 := by omega
    rw [collatzT_of_even hz, collatzT_of_even hx]; split_ifs <;> omega
  · have hz : (x + 2 * c) % 2 = 1 := by omega
    rw [collatzT_of_odd hz, collatzT_of_odd hx]; split_ifs <;> omega

/-- The Terras affine law: adding `2^K y` shifts the first `K` iterates
affinely. -/
theorem iterate_add_pow (n y K : ℕ) : ∀ k ≤ K,
    collatzT^[k] (n + 2 ^ K * y) = collatzT^[k] n + 3 ^ oddSteps n k * 2 ^ (K - k) * y := by
  intro k
  induction k with
  | zero => intro _; simp [oddSteps]
  | succ k ih =>
    intro hk
    have h := ih (by omega)
    rw [iterate_succ_apply'', iterate_succ_apply'', h, oddSteps_succ']
    have hK : 3 ^ oddSteps n k * 2 ^ (K - k) * y =
        2 * (3 ^ oddSteps n k * 2 ^ (K - (k + 1)) * y) := by
      have h2 : 2 ^ (K - k) = 2 * 2 ^ (K - (k + 1)) := by rw [← pow_succ']; congr 1; omega
      rw [h2]; ring
    rw [hK, collatzT_add_two_mul]
    split_ifs with hc
    · rw [hc, add_zero]
    · have hx : collatzT^[k] n % 2 = 1 := by omega
      rw [hx, pow_succ]; ring

theorem parity_add_pow (n y K t : ℕ) (ht : t < K) :
    collatzT^[t] (n + 2 ^ K * y) % 2 = collatzT^[t] n % 2 := by
  rw [iterate_add_pow n y K t ht.le]
  have : 3 ^ oddSteps n t * 2 ^ (K - t) * y = 2 * (3 ^ oddSteps n t * 2 ^ (K - t - 1) * y) := by
    have h2 : 2 ^ (K - t) = 2 * 2 ^ (K - t - 1) := by rw [← pow_succ']; congr 1; omega
    rw [h2]; ring
  rw [this]; omega

theorem oddSteps_add_pow (n y K k : ℕ) (hk : k ≤ K) :
    oddSteps (n + 2 ^ K * y) k = oddSteps n k := by
  unfold oddSteps parityVec
  apply Finset.sum_congr rfl
  intro t ht
  exact parity_add_pow n y K t (lt_of_lt_of_le (Finset.mem_range.1 ht) hk)

/-- Every parity word is realised by a residue class mod `2^K`. -/
theorem terras_exists (pw : ℕ → ℕ) (hpw : ∀ t, pw t < 2) :
    ∀ K, ∃ β < 2 ^ K, ∀ t < K, collatzT^[t] β % 2 = pw t := by
  intro K
  induction K with
  | zero => exact ⟨0, by norm_num, fun t ht => absurd ht (Nat.not_lt_zero _)⟩
  | succ K ih =>
    obtain ⟨β, hβ, hp⟩ := ih
    by_cases hc : collatzT^[K] β % 2 = pw K
    · refine ⟨β, lt_of_lt_of_le hβ (Nat.pow_le_pow_right (by norm_num) (by omega)), ?_⟩
      intro t ht
      rcases Nat.lt_succ_iff_lt_or_eq.1 ht with ht | rfl
      · exact hp t ht
      · exact hc
    · refine ⟨β + 2 ^ K * 1, by rw [pow_succ]; omega, ?_⟩
      intro t ht
      rcases Nat.lt_succ_iff_lt_or_eq.1 ht with ht | rfl
      · rw [parity_add_pow β 1 _ t ht]; exact hp t ht
      · rw [iterate_add_pow β 1 t t le_rfl, Nat.sub_self, pow_zero, mul_one, mul_one]
        have h3 : 3 ^ oddSteps β t % 2 = 1 := Nat.odd_iff.1 (Odd.pow (by decide))
        have := hpw t
        omega

/-- Parity words determine the residue mod `2^d`. -/
theorem parity_inj : ∀ (d n n' : ℕ), (∀ t < d, collatzT^[t] n % 2 = collatzT^[t] n' % 2) →
    ((2 : ℤ) ^ d ∣ (n : ℤ) - n') := by
  intro d
  induction d with
  | zero => intro n n' _; simp
  | succ d ih =>
    intro n n' h
    have h0 := h 0 (by omega)
    simp only [Function.iterate_zero, id] at h0
    have hrec := ih (collatzT n) (collatzT n') (fun t ht => by
      have := h (t + 1) (by omega)
      rwa [Function.iterate_succ_apply, Function.iterate_succ_apply] at this)
    rcases Nat.mod_two_eq_zero_or_one n with hn | hn
    · have hn' : n' % 2 = 0 := by omega
      have a1 := collatzT_even' hn
      have a2 := collatzT_even' hn'
      have : (n : ℤ) - n' = 2 * ((collatzT n : ℤ) - collatzT n') := by
        have e1 : (2 * collatzT n : ℤ) = n := by exact_mod_cast a1
        have e2 : (2 * collatzT n' : ℤ) = n' := by exact_mod_cast a2
        linarith
      rw [this, pow_succ, mul_comm ((2:ℤ) ^ d)]
      exact mul_dvd_mul_left 2 hrec
    · have hn' : n' % 2 = 1 := by omega
      have a1 := collatzT_odd' hn
      have a2 := collatzT_odd' hn'
      have : 3 * ((n : ℤ) - n') = 2 * ((collatzT n : ℤ) - collatzT n') := by
        have e1 : (2 * collatzT n : ℤ) = 3 * n + 1 := by exact_mod_cast a1
        have e2 : (2 * collatzT n' : ℤ) = 3 * n' + 1 := by exact_mod_cast a2
        linarith
      have hd : (2 : ℤ) ^ (d + 1) ∣ 3 * ((n : ℤ) - n') := by
        rw [this, pow_succ, mul_comm ((2:ℤ) ^ d)]
        exact mul_dvd_mul_left 2 hrec
      have hcop : IsCoprime ((2 : ℤ) ^ (d + 1)) 3 := by
        apply IsCoprime.pow_left
        exact Int.isCoprime_iff_gcd_eq_one.2 (by norm_num)
      exact hcop.dvd_of_dvd_mul_left hd

/-- An odd run of length `j`. -/
theorem odd_run (x j : ℕ) (h : ∀ t < j, collatzT^[t] x % 2 = 1) :
    2 ^ j * (collatzT^[j] x + 1) = 3 ^ j * (x + 1) := by
  induction j with
  | zero => simp
  | succ j ih =>
    have h1 := ih (fun t ht => h t (by omega))
    have hj := h j (by omega)
    rw [iterate_succ_apply'']
    have a := collatzT_odd' hj
    rw [pow_succ, pow_succ]
    calc 2 ^ j * 2 * (collatzT (collatzT^[j] x) + 1)
        = 2 ^ j * (2 * collatzT (collatzT^[j] x)) + 2 ^ j * 2 := by ring
      _ = 2 ^ j * (3 * collatzT^[j] x + 1) + 2 ^ j * 2 := by rw [a]
      _ = 3 * (2 ^ j * (collatzT^[j] x + 1)) := by ring
      _ = 3 * (3 ^ j * (x + 1)) := by rw [h1]
      _ = 3 ^ j * 3 * (x + 1) := by ring

/-- An even run of length `h`. -/
theorem even_run (x h : ℕ) (hh : ∀ t < h, collatzT^[t] x % 2 = 0) :
    2 ^ h * collatzT^[h] x = x := by
  induction h with
  | zero => simp
  | succ h ih =>
    have h1 := ih (fun t ht => hh t (by omega))
    have hj := hh h (by omega)
    rw [iterate_succ_apply'']
    have a := collatzT_even' hj
    rw [pow_succ]
    calc 2 ^ h * 2 * collatzT (collatzT^[h] x) = 2 ^ h * (2 * collatzT (collatzT^[h] x)) := by ring
      _ = x := by rw [a, h1]

/-- Two-sided affine bounds: `3^a n ≤ 2^k T^k(n) ≤ 3^a (n + k 2^k)`. -/
theorem iterate_bounds (n : ℕ) : ∀ k, 3 ^ oddSteps n k * n ≤ 2 ^ k * collatzT^[k] n ∧
    2 ^ k * collatzT^[k] n ≤ 3 ^ oddSteps n k * (n + k * 2 ^ k) := by
  intro k
  induction k with
  | zero => simp [oddSteps]
  | succ k ih =>
    obtain ⟨h1, h2⟩ := ih
    rw [iterate_succ_apply'', oddSteps_succ']
    set x := collatzT^[k] n
    set o := oddSteps n k
    have h3 : 1 ≤ 3 ^ o := Nat.one_le_pow _ _ (by norm_num)
    have hp : 0 < 2 ^ k := by positivity
    rcases Nat.mod_two_eq_zero_or_one x with hx | hx
    · have a := collatzT_even' hx
      rw [hx, add_zero, pow_succ]
      have hxx : 2 ^ k * 2 * collatzT x = 2 ^ k * x := by rw [mul_assoc, a]
      rw [hxx]
      refine ⟨h1, ?_⟩
      calc 2 ^ k * x ≤ 3 ^ o * (n + k * 2 ^ k) := h2
        _ ≤ 3 ^ o * (n + (k + 1) * (2 ^ k * 2)) := by
          apply Nat.mul_le_mul_left; nlinarith [Nat.zero_le (2 ^ k)]
    · have a := collatzT_odd' hx
      rw [hx, pow_succ, pow_succ]
      have e : 2 ^ k * 2 * collatzT x = 3 * (2 ^ k * x) + 2 ^ k := by
        rw [mul_assoc, a]; ring
      rw [e]
      have e2 : 3 ^ o * 3 * n = 3 * (3 ^ o * n) := by ring
      have e3 : 3 ^ o * 3 * (n + (k + 1) * (2 ^ k * 2)) =
          3 * (3 ^ o * (n + k * 2 ^ k)) + 3 ^ o * (2 ^ k * (3 * k + 6)) := by ring
      constructor
      · rw [e2]; linarith
      · rw [e3]
        have : 2 ^ k ≤ 3 ^ o * (2 ^ k * (3 * k + 6)) := by
          calc 2 ^ k ≤ 2 ^ k * (3 * k + 6) := Nat.le_mul_of_pos_right _ (by omega)
            _ ≤ 3 ^ o * (2 ^ k * (3 * k + 6)) := Nat.le_mul_of_pos_left _ (by omega)
        linarith

theorem le_two_pow_mul_iterate (n k : ℕ) : n ≤ 2 ^ k * collatzT^[k] n := by
  have := (iterate_bounds n k).1
  have h3 : 1 ≤ 3 ^ oddSteps n k := Nat.one_le_pow _ _ (by norm_num)
  nlinarith

theorem not_three_dvd_collatzT {n : ℕ} (hn : ¬ 3 ∣ n) : ¬ 3 ∣ collatzT n := by
  intro h
  rcases Nat.mod_two_eq_zero_or_one n with hx | hx
  · have := collatzT_even' hx; omega
  · have := collatzT_odd' hx; omega

theorem not_three_dvd_iterate {n : ℕ} (hn : ¬ 3 ∣ n) (k : ℕ) : ¬ 3 ∣ collatzT^[k] n := by
  induction k with
  | zero => simpa using hn
  | succ k ih => rw [iterate_succ_apply'']; exact not_three_dvd_collatzT ih

end Collatz.L9886

namespace Collatz.L9886

/-- Bounded gaps for an irrational rotation landing in `[0, ε0)`. -/
theorem dio_core (θ ε0 : ℝ) (hε0 : 0 < ε0)
    (hirr : ∀ q : ℕ, 0 < q → ∀ p : ℤ, (q : ℝ) * θ ≠ p) :
    ∃ G : ℕ, ∀ x : ℕ, ∃ t ≤ G, ∃ K : ℤ, (K : ℝ) ≤ ((x + t : ℕ) : ℝ) * θ ∧
      ((x + t : ℕ) : ℝ) * θ < K + ε0 := by
  obtain ⟨Q, hQ⟩ := exists_nat_gt (1 / ε0)
  have hQpos : 0 < Q := by
    have : (0:ℝ) < Q := lt_trans (by positivity) hQ
    exact_mod_cast this
  obtain ⟨q, hq0, _, hqa⟩ := Real.exists_nat_abs_mul_sub_round_le θ hQpos
  set p : ℤ := round ((q : ℝ) * θ)
  set δ := (q : ℝ) * θ - p
  have hδ : |δ| < ε0 := by
    calc |δ| ≤ 1 / ((Q : ℝ) + 1) := hqa
      _ < ε0 := by
        rw [div_lt_iff₀ (by positivity)]
        rw [div_lt_iff₀ hε0] at hQ
        nlinarith
  have hδ0 : δ ≠ 0 := by
    intro h; apply hirr q hq0 p; simp only [δ] at h; linarith
  have hδpos : 0 < |δ| := abs_pos.2 hδ0
  set T0 := ⌈1 / |δ|⌉₊ + 1
  refine ⟨q * T0, fun x => ?_⟩
  set y := (x : ℝ) * θ
  have key : ∀ t' : ℕ, (((x + q * t' : ℕ) : ℝ)) * θ = y + t' * p + t' * δ := by
    intro t'; simp only [δ, y]; push_cast; ring
  rcases lt_or_gt_of_ne hδ0 with hneg | hpos
  · -- δ < 0: descend to ⌊y⌋
    set z := ⌊y⌋
    have hz1 : (z : ℝ) ≤ y := Int.floor_le y
    have hz2 : y < z + 1 := Int.lt_floor_add_one y
    have hd : |δ| = -δ := abs_of_neg hneg
    set t' := ⌊(y - z) / |δ|⌋₊
    have ht1 : (t' : ℝ) ≤ (y - z) / |δ| := Nat.floor_le (div_nonneg (by linarith) hδpos.le)
    have ht2 : (y - z) / |δ| < t' + 1 := Nat.lt_floor_add_one _
    refine ⟨q * t', ?_, z + t' * p, ?_, ?_⟩
    · apply Nat.mul_le_mul_left
      have : (t' : ℝ) < T0 := by
        have h1 : (y - z) / |δ| < 1 / |δ| := by
          apply div_lt_div_of_pos_right _ hδpos; linarith
        have h2 : 1 / |δ| ≤ ⌈1 / |δ|⌉₊ := Nat.le_ceil _
        simp only [T0]; push_cast; linarith
      exact_mod_cast this.le
    · rw [key]; push_cast
      have : (t' : ℝ) * |δ| ≤ y - z := by rwa [le_div_iff₀ hδpos] at ht1
      rw [hd] at this; nlinarith
    · rw [key]; push_cast
      have : y - z < (t' + 1) * |δ| := by rwa [div_lt_iff₀ hδpos] at ht2
      rw [hd] at this
      have : y + t' * δ < z - δ := by nlinarith
      have : -δ < ε0 := by rw [← hd]; exact hδ
      linarith
  · -- δ > 0: ascend to ⌈y⌉
    set z := ⌈y⌉
    have hz1 : y ≤ (z : ℝ) := Int.le_ceil y
    have hz2 : (z : ℝ) < y + 1 := Int.ceil_lt_add_one y
    have hd : |δ| = δ := abs_of_pos hpos
    set t' := ⌈(z - y) / δ⌉₊
    have ht1 : (z - y) / δ ≤ t' := Nat.le_ceil _
    have ht2 : (t' : ℝ) < (z - y) / δ + 1 := Nat.ceil_lt_add_one (div_nonneg (by linarith) hpos.le)
    refine ⟨q * t', ?_, z + t' * p, ?_, ?_⟩
    · apply Nat.mul_le_mul_left
      have : (t' : ℝ) ≤ T0 := by
        have h1 : (z - y) / δ ≤ 1 / |δ| := by
          rw [hd]; apply div_le_div_of_nonneg_right _ hpos.le; linarith
        have h2 : 1 / |δ| ≤ ⌈1 / |δ|⌉₊ := Nat.le_ceil _
        simp only [T0]; push_cast; linarith
      exact_mod_cast this
    · rw [key]; push_cast
      have : z - y ≤ t' * δ := by rwa [div_le_iff₀ hpos] at ht1
      linarith
    · rw [key]; push_cast
      have : (t' - 1) * δ < z - y := by
        have := ht2; rw [← sub_lt_iff_lt_add, lt_div_iff₀ hpos] at this; linarith
      have : δ < ε0 := by rw [← hd]; exact hδ
      nlinarith

/-- Balanced endpoints: for each `Den ≥ 1` there are bounded gaps between
odd counts `J` admitting `K` with `2^K ≤ 3^J < 2^K (1 + 1/Den)`. -/
theorem dio_three_two (Den : ℕ) (hDen : 1 ≤ Den) :
    ∃ G : ℕ, ∀ x : ℕ, ∃ t ≤ G, ∃ K : ℕ, 2 ^ K ≤ 3 ^ (x + t) ∧
      3 ^ (x + t) * Den < 2 ^ K * (Den + 1) := by
  set θ := Real.log 3 / Real.log 2
  have hl2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hl3 : 0 < Real.log 3 := Real.log_pos (by norm_num)
  have hD : (0:ℝ) < Den := by exact_mod_cast hDen
  set ε0 := min 1 (Real.log (1 + 1 / Den) / Real.log 2)
  have hε0 : 0 < ε0 := lt_min one_pos (div_pos (Real.log_pos (by
    have : (0:ℝ) < 1 / Den := by positivity
    linarith)) hl2)
  have hirr : ∀ q : ℕ, 0 < q → ∀ p : ℤ, (q : ℝ) * θ ≠ p := by
    intro q hq p h
    have h1 : (q : ℝ) * Real.log 3 = p * Real.log 2 := by
      simp only [θ] at h; field_simp at h; linarith
    have hp : 0 < p := by
      by_contra hp; push Not at hp
      have : (q : ℝ) * Real.log 3 > 0 := by positivity
      have : (p : ℝ) * Real.log 2 ≤ 0 := mul_nonpos_of_nonpos_of_nonneg (by exact_mod_cast hp) hl2.le
      linarith
    obtain ⟨pn, rfl⟩ : ∃ pn : ℕ, p = pn := ⟨p.toNat, (Int.toNat_of_nonneg hp.le).symm⟩
    have h2 : Real.log ((3:ℝ) ^ q) = Real.log ((2:ℝ) ^ pn) := by
      rw [Real.log_pow, Real.log_pow]; push_cast at h1; linarith
    have h3 : ((3:ℝ) ^ q) = (2:ℝ) ^ pn :=
      Real.log_injOn_pos (Set.mem_Ioi.2 (by positivity)) (Set.mem_Ioi.2 (by positivity)) h2
    have h4 : (3 ^ q : ℕ) = 2 ^ pn := by exact_mod_cast h3
    have hpn : 0 < pn := by exact_mod_cast hp
    have : 3 ^ q % 2 = 1 := Nat.odd_iff.1 (Odd.pow (by decide))
    have : 2 ^ pn % 2 = 0 := by
      obtain ⟨m, rfl⟩ : ∃ m, pn = m + 1 := ⟨pn - 1, by omega⟩
      rw [pow_succ]; simp
    omega
  obtain ⟨G, hG⟩ := dio_core θ ε0 hε0 hirr
  refine ⟨G, fun x => ?_⟩
  obtain ⟨t, htG, K, hK1, hK2⟩ := hG x
  set J := x + t
  have hKnn : 0 ≤ K := by
    have : (0:ℝ) ≤ (J : ℝ) * θ := by positivity
    have : ε0 ≤ 1 := min_le_left _ _
    have : (K : ℝ) > -1 := by linarith
    have : (-1 : ℤ) < K := by exact_mod_cast this
    omega
  obtain ⟨Kn, rfl⟩ : ∃ Kn : ℕ, K = Kn := ⟨K.toNat, (Int.toNat_of_nonneg hKnn).symm⟩
  refine ⟨t, htG, Kn, ?_, ?_⟩
  · have h1 : (Kn : ℝ) * Real.log 2 ≤ J * Real.log 3 := by
      have := hK1; simp only [θ] at this; push_cast at this
      rw [mul_div_assoc', le_div_iff₀ hl2] at this; exact_mod_cast this
    have h2 : Real.log ((2:ℝ) ^ Kn) ≤ Real.log ((3:ℝ) ^ J) := by
      rw [Real.log_pow, Real.log_pow]; exact h1
    have h3 : ((2:ℝ) ^ Kn) ≤ (3:ℝ) ^ J :=
      (Real.log_le_log_iff (by positivity) (by positivity)).1 h2
    exact_mod_cast h3
  · have h1 : (J : ℝ) * Real.log 3 < Kn * Real.log 2 + Real.log (1 + 1 / Den) := by
      have := hK2; simp only [θ] at this; push_cast at this
      have hm : ε0 ≤ Real.log (1 + 1 / Den) / Real.log 2 := min_le_right _ _
      rw [mul_div_assoc', div_lt_iff₀ hl2] at this
      rw [le_div_iff₀ hl2] at hm
      nlinarith
    have h2 : Real.log ((3:ℝ) ^ J) < Real.log ((2:ℝ) ^ Kn * (1 + 1 / Den)) := by
      rw [Real.log_mul (by positivity) (by positivity), Real.log_pow, Real.log_pow]; exact h1
    have h3 : (3:ℝ) ^ J < (2:ℝ) ^ Kn * (1 + 1 / Den) :=
      (Real.log_lt_log_iff (by positivity) (by positivity)).1 h2
    have h4 : (3:ℝ) ^ J * Den < (2:ℝ) ^ Kn * (Den + 1) := by
      have e : (2:ℝ) ^ Kn * (Den + 1) = (2:ℝ) ^ Kn * (1 + 1 / Den) * Den := by
        field_simp
      rw [e]; exact mul_lt_mul_of_pos_right h3 hD
    exact_mod_cast h4

end Collatz.L9886

namespace Collatz.L9886

theorem four_pow_three_pow (m : ℕ) : ∃ u : ℕ, ¬ 3 ∣ u ∧ 4 ^ (3 ^ m) = 1 + 3 ^ (m + 1) * u := by
  induction m with
  | zero => exact ⟨1, by norm_num, by norm_num⟩
  | succ m ih =>
    obtain ⟨u, hu, he⟩ := ih
    refine ⟨u + 3 ^ (m + 1) * u ^ 2 + 3 ^ (2 * m + 1) * u ^ 3, ?_, ?_⟩
    · intro h
      apply hu
      have h1 : 3 ∣ 3 ^ (m + 1) * u ^ 2 := Dvd.dvd.mul_right (dvd_pow_self 3 (by omega)) _
      have h2 : 3 ∣ 3 ^ (2 * m + 1) * u ^ 3 := Dvd.dvd.mul_right (dvd_pow_self 3 (by omega)) _
      rw [add_assoc] at h
      exact (Nat.dvd_add_left (dvd_add h1 h2)).1 h
    · rw [pow_succ, pow_mul, he]; ring

theorem two_pow_odd_mod_three (k : ℕ) (hk : Odd k) : 2 ^ k % 3 = 2 := by
  obtain ⟨a, rfl⟩ := hk
  rw [pow_succ, pow_mul, Nat.mul_mod, Nat.pow_mod]; norm_num

theorem orderOf_two_mod (r : ℕ) (hr : 1 ≤ r) :
    orderOf (2 : ZMod (3 ^ r)) = 2 * 3 ^ (r - 1) := by
  apply orderOf_eq_of_pow_and_pow_div_prime (by positivity)
  · obtain ⟨u, _, he⟩ := four_pow_three_pow (r - 1)
    have : ((2 ^ (2 * 3 ^ (r - 1)) : ℕ) : ZMod (3 ^ r)) = ((1 : ℕ) : ZMod (3 ^ r)) := by
      rw [ZMod.natCast_eq_natCast_iff', pow_mul, show (2:ℕ) ^ 2 = 4 by norm_num, he,
        show r - 1 + 1 = r by omega, Nat.add_mul_mod_self_left]
    push_cast at this; exact this
  · intro p hp hpd
    rcases (Nat.Prime.dvd_mul hp).1 hpd with h2 | h3
    · have : p = 2 := (Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).1 h2
      subst this
      rw [Nat.mul_div_cancel_left _ (by norm_num)]
      intro heq
      have : ((2 ^ (3 ^ (r - 1)) : ℕ) : ZMod (3 ^ r)) = ((1 : ℕ) : ZMod (3 ^ r)) := by
        push_cast; exact heq
      rw [ZMod.natCast_eq_natCast_iff'] at this
      have h3 : 2 ^ (3 ^ (r - 1)) % 3 = 1 % 3 := by
        have hd : 3 ∣ 3 ^ r := dvd_pow_self 3 (by omega)
        rw [← Nat.mod_mod_of_dvd _ hd, this, Nat.mod_mod_of_dvd _ hd]
      rw [two_pow_odd_mod_three _ (Odd.pow (by decide))] at h3
      norm_num at h3
    · have : p = 3 := (Nat.prime_dvd_prime_iff_eq hp Nat.prime_three).1 (hp.dvd_of_dvd_pow h3)
      subst this
      have hr2 : 2 ≤ r := by
        by_contra hc
        have : r = 1 := by omega
        subst this; simp at h3
      have e : 2 * 3 ^ (r - 1) / 3 = 2 * 3 ^ (r - 2) := by
        rw [show r - 1 = (r - 2) + 1 by omega, pow_succ, ← mul_assoc,
          Nat.mul_div_cancel _ (by norm_num)]
      rw [e]
      intro heq
      obtain ⟨u, hu, he⟩ := four_pow_three_pow (r - 2)
      have : ((2 ^ (2 * 3 ^ (r - 2)) : ℕ) : ZMod (3 ^ r)) = ((1 : ℕ) : ZMod (3 ^ r)) := by
        push_cast; exact heq
      rw [ZMod.natCast_eq_natCast_iff', pow_mul, show (2:ℕ) ^ 2 = 4 by norm_num, he,
        show r - 2 + 1 = r - 1 by omega] at this
      have h1 : 1 % 3 ^ r = 1 := Nat.mod_eq_of_lt (Nat.one_lt_pow (by omega) (by norm_num))
      rw [h1] at this
      have hdvd : 3 ^ r ∣ 3 ^ (r - 1) * u := by
        have h4 := Nat.div_add_mod (1 + 3 ^ (r - 1) * u) (3 ^ r)
        rw [this] at h4
        exact ⟨(1 + 3 ^ (r - 1) * u) / 3 ^ r, by omega⟩
      rw [show 3 ^ r = 3 ^ (r - 1) * 3 by rw [← pow_succ]; congr 1; omega] at hdvd
      exact hu (Nat.dvd_of_mul_dvd_mul_left (by positivity) hdvd)

/-- Powers of two reach every unit residue modulo `3^r`: some `h ≥ H0`
has `2^h U ≡ -1`. -/
theorem exists_two_pow_inv (r U H0 : ℕ) (hr : 1 ≤ r) (hU : ¬ 3 ∣ U) :
    ∃ h ≥ H0, 3 ^ r ∣ 2 ^ h * U + 1 := by
  have : NeZero (3 ^ r) := ⟨by positivity⟩
  have hc2 : Nat.Coprime 2 (3 ^ r) := Nat.Coprime.pow_right _ (by norm_num)
  have hcU : Nat.Coprime U (3 ^ r) :=
    Nat.Coprime.pow_right _ ((Nat.coprime_comm.1 ((Nat.Prime.coprime_iff_not_dvd
      Nat.prime_three).2 hU)))
  set g := ZMod.unitOfCoprime 2 hc2
  set uU := ZMod.unitOfCoprime U hcU
  have hord : orderOf g = 2 * 3 ^ (r - 1) := by
    rw [← orderOf_units]; exact orderOf_two_mod r hr
  have hcard : Nat.card (ZMod (3 ^ r))ˣ = 2 * 3 ^ (r - 1) := by
    rw [Nat.card_eq_fintype_card, ZMod.card_units_eq_totient,
      Nat.totient_prime_pow Nat.prime_three (by omega)]
    ring
  have htop : Subgroup.zpowers g = ⊤ :=
    Subgroup.eq_top_of_card_eq _ (by rw [Nat.card_zpowers, hord, hcard])
  have hmem : -uU⁻¹ ∈ Submonoid.powers g := by
    rw [mem_powers_iff_mem_zpowers, htop]; trivial
  obtain ⟨e, he⟩ := hmem
  have he' : g ^ e = -uU⁻¹ := he
  refine ⟨e + 2 * 3 ^ (r - 1) * H0, by nlinarith [Nat.one_le_pow (r - 1) 3 (by norm_num)], ?_⟩
  have hg1 : g ^ (2 * 3 ^ (r - 1)) = 1 := by rw [← hord]; exact pow_orderOf_eq_one g
  have hpow : g ^ (e + 2 * 3 ^ (r - 1) * H0) = -uU⁻¹ := by
    rw [pow_add, pow_mul, hg1, one_pow, mul_one, he']
  have hz : ((2 ^ (e + 2 * 3 ^ (r - 1) * H0) * U + 1 : ℕ) : ZMod (3 ^ r)) = 0 := by
    have h1 := congrArg Units.val hpow
    rw [Units.val_pow_eq_pow_val] at h1
    simp only [g, ZMod.coe_unitOfCoprime, Nat.cast_ofNat, Units.val_neg] at h1
    have : ((uU⁻¹ : (ZMod (3 ^ r))ˣ) : ZMod (3 ^ r)) * (U : ZMod (3 ^ r)) = 1 := by
      simp [uU, ZMod.coe_unitOfCoprime]
    push_cast
    rw [h1, neg_mul, this]; ring
  exact (ZMod.natCast_eq_zero_iff _ _).1 hz

end Collatz.L9886

namespace Collatz.L9886

/-- `Follows n l`: the shortcut orbit of `n` has parity word `l`. -/
def Follows : ℕ → List ℕ → Prop
  | _, [] => True
  | n, b :: l => n % 2 = b ∧ Follows (collatzT n) l

theorem follows_append (l1 l2 : List ℕ) : ∀ n, Follows n (l1 ++ l2) ↔
    Follows n l1 ∧ Follows (collatzT^[l1.length] n) l2 := by
  induction l1 with
  | nil => intro n; simp [Follows]
  | cons b l ih =>
    intro n
    simp only [List.cons_append, Follows, ih, List.length_cons, Function.iterate_succ_apply]
    tauto

theorem follows_iff (l : List ℕ) : ∀ n, Follows n l ↔
    ∀ t < l.length, collatzT^[t] n % 2 = l.getD t 0 := by
  induction l with
  | nil => intro n; simp [Follows]
  | cons b l ih =>
    intro n
    simp only [Follows, ih, List.length_cons]
    constructor
    · rintro ⟨h0, h1⟩ t ht
      cases t with
      | zero => simpa using h0
      | succ t =>
        rw [Function.iterate_succ_apply]; simpa using h1 t (by omega)
    · intro h
      refine ⟨by simpa using h 0 (by omega), fun t ht => ?_⟩
      have := h (t + 1) (by omega)
      rw [Function.iterate_succ_apply] at this; simpa using this

theorem oddSteps_succ_left (n k : ℕ) : oddSteps n (k + 1) = n % 2 + oddSteps (collatzT n) k := by
  unfold oddSteps parityVec
  rw [Finset.sum_range_succ']
  simp only [Function.iterate_zero, id, Function.iterate_succ_apply]
  ring

theorem follows_oddSteps (l : List ℕ) : ∀ n, Follows n l → oddSteps n l.length = l.sum := by
  induction l with
  | nil => intro n _; simp [oddSteps]
  | cons b l ih =>
    intro n h
    rw [List.length_cons, oddSteps_succ_left, h.1, ih _ h.2, List.sum_cons]

theorem follows_add_pow (l : List ℕ) (n y K : ℕ) (hK : l.length ≤ K) (h : Follows n l) :
    Follows (n + 2 ^ K * y) l := by
  rw [follows_iff] at h ⊢
  intro t ht
  rw [parity_add_pow n y K t (by omega)]; exact h t ht

theorem follows_odd_run (x j : ℕ) (h : Follows x (List.replicate j 1)) :
    2 ^ j * (collatzT^[j] x + 1) = 3 ^ j * (x + 1) := by
  apply odd_run
  rw [follows_iff] at h
  intro t ht
  have := h t (by simpa using ht)
  rw [this]; simp [List.getD_eq_getElem?_getD, ht]

theorem follows_even_run (x h : ℕ) (hh : Follows x (List.replicate h 0)) :
    2 ^ h * collatzT^[h] x = x := by
  apply even_run
  rw [follows_iff] at hh
  intro t ht
  have := hh t (by simpa using ht)
  rw [this]; simp [List.getD_eq_getElem?_getD, ht]

/-- The parity word of the first `d` steps of `c`. -/
def parityWord (c d : ℕ) : List ℕ :=
  (List.range d).map fun t => collatzT^[t] c % 2

theorem follows_parityWord (c d : ℕ) : Follows c (parityWord c d) := by
  rw [follows_iff]
  intro t ht
  simp only [parityWord, List.length_map, List.length_range] at ht
  simp [parityWord, List.getD_eq_getElem?_getD, ht]

theorem parityWord_length (c d : ℕ) : (parityWord c d).length = d := by
  simp [parityWord]

theorem dvd_of_follows_parityWord (c d x : ℕ) (h : Follows x (parityWord c d)) :
    (2 : ℤ) ^ d ∣ (x : ℤ) - c := by
  apply parity_inj
  intro t ht
  rw [follows_iff] at h
  have h1 := h t (by rw [parityWord_length]; exact ht)
  have h2 := (follows_iff _ c).1 (follows_parityWord c d) t (by rw [parityWord_length]; exact ht)
  rw [h1, h2]

theorem parityWord_le_one (c d : ℕ) : ∀ b ∈ parityWord c d, b < 2 := by
  intro b hb
  simp only [parityWord, List.mem_map] at hb
  obtain ⟨t, _, rfl⟩ := hb
  exact Nat.mod_lt _ (by norm_num)

theorem follows_realise (l : List ℕ) (hl : ∀ b ∈ l, b < 2) :
    ∃ β < 2 ^ l.length, Follows β l := by
  obtain ⟨β, hβ, hp⟩ := terras_exists (fun t => l.getD t 0) (by
    intro t
    by_cases ht : t < l.length
    · rw [List.getD_eq_getElem _ _ ht]; exact hl _ (List.getElem_mem ht)
    · rw [List.getD_eq_default _ _ (by omega)]; norm_num) l.length
  exact ⟨β, hβ, (follows_iff l β).2 hp⟩

end Collatz.L9886

namespace Collatz.L9886

open Finset

/-- A word in a reading direction. -/
def rd (b : Bool) (w : List (Fin 3)) : List (Fin 3) := if b then w.reverse else w

theorem rd_length (b : Bool) (w : List (Fin 3)) : (rd b w).length = w.length := by
  cases b <;> simp [rd]

theorem list_sum_range (n : ℕ) (f : ℕ → ℝ) :
    ((List.range n).map f).sum = ∑ i ∈ range n, f i := by
  induction n with
  | zero => simp
  | succ n ih => rw [List.range_succ, List.map_append, List.sum_append, ih, sum_range_succ]; simp

section Readout

variable (A : TernaryReadout)

theorem dev_read {C : Finset (Fin A.N)} (hC : IsClosedSet A C) (μ : ℝ) (b : Bool)
    (ws : List (List (Fin 3))) (s : Fin A.N) (hs : s ∈ C) :
    |runCost A s (rd b ws.flatten) - μ * ws.flatten.length| ≤
      (ws.map fun w => dev A C μ (rd b w)).sum := by
  cases b
  · simpa [rd] using dev_flatten A hC μ ws s hs
  · simp only [rd, ite_true]
    rw [List.reverse_flatten]
    have h := dev_flatten A hC μ ((ws.map List.reverse).reverse) s hs
    have hl : ((ws.map List.reverse).reverse.flatten).length = ws.flatten.length := by
      rw [← List.reverse_flatten, List.length_reverse]
    rw [hl] at h
    calc _ ≤ _ := h
      _ = _ := by
        rw [List.map_reverse, List.sum_reverse, List.map_map]
        rfl

theorem dev_junk (C : Finset (Fin A.N)) (μ Bw : ℝ) (hBw : ∀ s d, |A.wt s d| ≤ Bw)
    (w : List (Fin 3)) : dev A C μ w ≤ C.card * (Bw + |μ|) * w.length := by
  unfold dev
  calc ∑ y ∈ C, |runCost A y w - μ * w.length| ≤ ∑ _y ∈ C, (Bw + |μ|) * w.length :=
        Finset.sum_le_sum fun y _ => junk_bound A μ Bw hBw y w
    _ = _ := by rw [Finset.sum_const, nsmul_eq_mul]; ring

/-- The readout as entry cost plus the deviation of the rest. -/
theorem readout_dev {C : Finset (Fin A.N)} (hC : IsClosedSet A C) (μ Fb : ℝ)
    (hFb : ∀ s, |A.finalWt s| ≤ Fb) (n : ℕ) (eL πr : List (Fin 3))
    (ws : List (List (Fin 3))) (hword : canonicalWord n = eL ++ ws.flatten ++ πr)
    (hent : runEnd A A.start (if A.msbFirst then πr.reverse else eL) ∈ C) :
    |readout A n - (A.initWt + runCost A A.start (if A.msbFirst then πr.reverse else eL) +
        μ * (ws.flatten.length + (if A.msbFirst then eL else πr).length))| ≤
      Fb + (ws.map fun w => dev A C μ (rd A.msbFirst w)).sum +
        dev A C μ (rd A.msbFirst (if A.msbFirst then eL else πr)) := by
  unfold readout readWord
  rw [hword]
  cases hb : A.msbFirst
  · simp only [hb, Bool.false_eq_true, ite_false] at hent ⊢
    have e1 : eL ++ ws.flatten ++ πr = eL ++ (ws ++ [πr]).flatten := by simp
    rw [e1, runCost_append, runEnd_append]
    simp only [List.flatten_append, List.flatten_singleton]
    generalize runEnd A A.start eL = s' at hent ⊢
    have h := dev_read A hC μ false (ws ++ [πr]) s' hent
    simp only [rd, Bool.false_eq_true, ite_false] at h ⊢
    simp only [List.flatten_append, List.flatten_singleton, List.length_append,
      List.map_append, List.map_singleton, List.sum_append, List.sum_singleton] at h
    have hF := hFb (runEnd A s' (ws.flatten ++ πr))
    push_cast at h ⊢
    have : |runCost A s' (ws.flatten ++ πr) - μ * (↑ws.flatten.length + ↑πr.length)| ≤
        (ws.map fun w => dev A C μ w).sum + dev A C μ πr := by
      simpa using h
    calc _ = |(runCost A s' (ws.flatten ++ πr) - μ * (↑ws.flatten.length + ↑πr.length)) +
          A.finalWt (runEnd A s' (ws.flatten ++ πr))| := by congr 1; ring
      _ ≤ _ := abs_add_le _ _
      _ ≤ _ := by linarith
  · simp only [hb, ite_true] at hent ⊢
    have e1 : (eL ++ ws.flatten ++ πr).reverse = πr.reverse ++ (rd true ((eL :: ws).flatten)) := by
      simp [rd]
    rw [e1, runCost_append, runEnd_append]
    generalize runEnd A A.start πr.reverse = s' at hent ⊢
    have h := dev_read A hC μ true (eL :: ws) s' hent
    simp only [List.flatten_cons, List.length_append, List.map_cons, List.sum_cons] at h
    have hF := hFb (runEnd A s' (rd true (eL :: ws).flatten))
    push_cast at h ⊢
    have hl : ((eL :: ws).flatten).length = eL.length + ws.flatten.length := by simp
    calc _ = |(runCost A s' (rd true (eL :: ws).flatten) -
            μ * ((eL :: ws).flatten.length : ℕ)) +
          A.finalWt (runEnd A s' (rd true (eL :: ws).flatten))| := by
          rw [hl]; push_cast; congr 1; ring
      _ ≤ _ := abs_add_le _ _
      _ ≤ _ := by
        have h' : |runCost A s' (rd true (eL :: ws).flatten) -
            μ * ((eL :: ws).flatten.length : ℕ)| ≤
            dev A C μ (rd true eL) + (ws.map fun w => dev A C μ (rd true w)).sum := by
          simpa [List.flatten_cons] using h
        linarith

end Readout

/-- Block decomposition of a padded digit word. -/
theorem tdig_blocks (ℓ rem : ℕ) : ∀ nb x, tdig (nb * ℓ + rem) x =
    ((List.range nb).map (fun b => tdig ℓ (x / 3 ^ (b * ℓ))) ++
      [tdig rem (x / 3 ^ (nb * ℓ))]).flatten := by
  intro nb
  induction nb with
  | zero => intro x; simp
  | succ nb ih =>
    intro x
    rw [show (nb + 1) * ℓ + rem = ℓ + (nb * ℓ + rem) by ring, tdig_add, ih,
      List.range_succ_eq_map]
    simp only [List.map_cons, List.map_map, List.cons_append, List.flatten_cons, zero_mul,
      pow_zero, Nat.div_one]
    have hm : List.map (fun b => tdig ℓ (x / 3 ^ ℓ / 3 ^ (b * ℓ))) (List.range nb) =
        List.map ((fun b => tdig ℓ (x / 3 ^ (b * ℓ))) ∘ Nat.succ) (List.range nb) := by
      apply List.map_congr_left
      intro b _
      simp only [Function.comp_apply, Nat.div_div_eq_div_mul, ← pow_add]
      congr 3; rw [Nat.succ_eq_add_one]; ring
    have hr : x / 3 ^ ℓ / 3 ^ (nb * ℓ) = x / 3 ^ ((nb + 1) * ℓ) := by
      rw [Nat.div_div_eq_div_mul, ← pow_add]; congr 2; ring
    rw [hm, hr]

/-- Telescoping a strict payment along an orbit segment. -/
theorem pay_telescope (F : ℕ → ℝ) (δ : ℝ)
    (hpay : ∀ n ∈ ternaryUnits, 1 < n → δ ≤ F n - F (collatzT n)) :
    ∀ D x, (∀ e < D, 1 < collatzT^[e] x ∧ collatzT^[e] x ∈ ternaryUnits) →
      δ * D ≤ F x - F (collatzT^[D] x) := by
  intro D
  induction D with
  | zero => intro x _; simp
  | succ D ih =>
    intro x hx
    have h0 := hx 0 (by omega)
    simp only [Function.iterate_zero, id] at h0
    have h1 := hpay x h0.2 h0.1
    have h2 := ih (collatzT x) (fun e he => by
      have := hx (e + 1) (by omega)
      rwa [Function.iterate_succ_apply] at this)
    rw [Function.iterate_succ_apply]
    push_cast
    linarith

/-- Markov's inequality for finite sums. -/
theorem markov_card (S : Finset ℕ) (f : ℕ → ℝ) (hf : ∀ m, 0 ≤ f m) (τ : ℝ) (_hτ : 0 < τ) :
    ((S.filter fun m => τ < f m).card : ℝ) * τ ≤ ∑ m ∈ S, f m := by
  calc ((S.filter fun m => τ < f m).card : ℝ) * τ = ∑ _m ∈ S.filter (fun m => τ < f m), τ := by
        rw [Finset.sum_const, nsmul_eq_mul]
    _ ≤ ∑ m ∈ S.filter (fun m => τ < f m), f m :=
        Finset.sum_le_sum fun m hm => (Finset.mem_filter.1 hm).2.le
    _ ≤ ∑ m ∈ S, f m := Finset.sum_le_sum_of_subset_of_nonneg (Finset.filter_subset _ _)
        (fun m _ _ => hf m)

/-- The averaged head deviation over a free progression parameter. -/
theorem head_sum (N γ lam e ℓ : ℕ) (hN : Nat.Coprime N 3) (hN1 : 1 ≤ N) (hNl : N ≤ 3 ^ lam)
    (hNe : 3 ^ e ≤ N) (D : List (Fin 3) → ℝ) (hD : ∀ u, 0 ≤ D u) (ε : ℝ) (hε : 0 ≤ ε)
    (hw : wsum ℓ D ≤ ε * ℓ * 3 ^ ℓ) :
    ∑ m ∈ range (3 ^ lam), (∑ b ∈ range (lam / ℓ), D (tdig ℓ ((γ + N * m) / 3 ^ (b * ℓ))) +
      ∑ b ∈ range (e / ℓ), D (tdig ℓ ((γ + N * m) / 3 ^ (lam + b * ℓ)))) ≤
      7 * ((lam + e : ℕ) : ℝ) * ε * 3 ^ lam := by
  rw [Finset.sum_add_distrib, Finset.sum_comm, Finset.sum_comm (s := range (3 ^ lam))]
  have hw0 : 0 ≤ wsum ℓ D := by unfold wsum; exact Finset.sum_nonneg fun _ _ => hD _
  have hlow : ∀ b ∈ range (lam / ℓ),
      ∑ m ∈ range (3 ^ lam), D (tdig ℓ ((γ + N * m) / 3 ^ (b * ℓ))) ≤ ε * ℓ * 3 ^ lam := by
    intro b hb
    have hb' := Finset.mem_range.1 hb
    have hℓ : 0 < ℓ := by
      rcases Nat.eq_zero_or_pos ℓ with h | h
      · subst h; simp at hb'
      · exact h
    have hpl : b * ℓ + ℓ ≤ lam := by
      have := Nat.mul_le_mul_right ℓ (Nat.succ_le_of_lt hb')
      rw [Nat.succ_mul] at this; exact this.trans (Nat.div_mul_le_self lam ℓ)
    calc _ = ∑ m ∈ range (3 ^ lam), D (tdig ℓ (((γ + N * m) / 3 ^ (b * ℓ)) % 3 ^ ℓ)) := by
          apply Finset.sum_congr rfl; intro m _; rw [tdig_mod]
      _ ≤ (3 ^ (lam - ℓ) : ℕ) * wsum ℓ D := by
          apply sum_le_fiber (fun m => ((γ + N * m) / 3 ^ (b * ℓ)) % 3 ^ ℓ)
            (fun m _ => Nat.mod_lt _ (by positivity))
          · intro v _; exact_mod_cast count_low N γ lam (b * ℓ) ℓ v hN hpl
          · exact hD
      _ ≤ (3 ^ (lam - ℓ) : ℕ) * (ε * ℓ * 3 ^ ℓ) := by gcongr
      _ = ε * ℓ * 3 ^ lam := by
          push_cast
          have : (3:ℝ) ^ lam = 3 ^ (lam - ℓ) * 3 ^ ℓ := by
            rw [← pow_add]; congr 1; omega
          rw [this]; ring
  have hhigh : ∀ b ∈ range (e / ℓ),
      ∑ m ∈ range (3 ^ lam), D (tdig ℓ ((γ + N * m) / 3 ^ (lam + b * ℓ))) ≤
        6 * (ε * ℓ * 3 ^ lam) := by
    intro b hb
    have hb' := Finset.mem_range.1 hb
    have hℓ : 0 < ℓ := by
      rcases Nat.eq_zero_or_pos ℓ with h | h
      · subst h; simp at hb'
      · exact h
    have hpl : b * ℓ + ℓ ≤ e := by
      have := Nat.mul_le_mul_right ℓ (Nat.succ_le_of_lt hb')
      rw [Nat.succ_mul] at this; exact this.trans (Nat.div_mul_le_self e ℓ)
    have hNp : N ≤ 3 ^ (lam + b * ℓ) :=
      hNl.trans (Nat.pow_le_pow_right (by norm_num) (by omega))
    have hpow : 3 ^ (lam + b * ℓ + ℓ) ≤ N * 3 ^ lam := by
      calc 3 ^ (lam + b * ℓ + ℓ) ≤ 3 ^ (lam + e) := Nat.pow_le_pow_right (by norm_num) (by omega)
        _ = 3 ^ e * 3 ^ lam := by rw [pow_add]; ring
        _ ≤ N * 3 ^ lam := Nat.mul_le_mul_right _ hNe
    have hℓl : ℓ ≤ lam := by
      have : 3 ^ (lam + b * ℓ + ℓ) ≤ 3 ^ (lam + b * ℓ + lam) := by
        calc _ ≤ N * 3 ^ lam := hpow
          _ ≤ 3 ^ (lam + b * ℓ) * 3 ^ lam := Nat.mul_le_mul_right _ hNp
          _ = _ := by rw [← pow_add]
      have := (Nat.pow_le_pow_iff_right (by norm_num : 1 < 3)).1 this
      omega
    calc _ = ∑ m ∈ range (3 ^ lam),
          D (tdig ℓ (((γ + N * m) / 3 ^ (lam + b * ℓ)) % 3 ^ ℓ)) := by
          apply Finset.sum_congr rfl; intro m _; rw [tdig_mod]
      _ ≤ ((6 * 3 ^ (lam - ℓ) : ℕ) : ℝ) * wsum ℓ D := by
          apply sum_le_fiber (fun m => ((γ + N * m) / 3 ^ (lam + b * ℓ)) % 3 ^ ℓ)
            (fun m _ => Nat.mod_lt _ (by positivity))
          · intro v _; exact_mod_cast count_high N γ lam (lam + b * ℓ) ℓ v hN1 hNp hpow
          · exact hD
      _ ≤ ((6 * 3 ^ (lam - ℓ) : ℕ) : ℝ) * (ε * ℓ * 3 ^ ℓ) := by gcongr
      _ = 6 * (ε * ℓ * 3 ^ lam) := by
          push_cast
          have : (3:ℝ) ^ lam = 3 ^ (lam - ℓ) * 3 ^ ℓ := by
            rw [← pow_add]; congr 1; omega
          rw [this]; ring
  calc _ ≤ ∑ _b ∈ range (lam / ℓ), ε * ℓ * 3 ^ lam +
        ∑ _b ∈ range (e / ℓ), 6 * (ε * ℓ * 3 ^ lam) :=
        add_le_add (Finset.sum_le_sum hlow) (Finset.sum_le_sum hhigh)
    _ = ((lam / ℓ : ℕ) * ℓ : ℝ) * ε * 3 ^ lam + 6 * (((e / ℓ : ℕ) * ℓ : ℝ) * ε * 3 ^ lam) := by
        simp only [Finset.sum_const, card_range, nsmul_eq_mul]; ring
    _ ≤ (lam : ℝ) * ε * 3 ^ lam + 6 * ((e : ℝ) * ε * 3 ^ lam) := by
        have h1 : ((lam / ℓ : ℕ) * ℓ : ℝ) ≤ lam := by exact_mod_cast Nat.div_mul_le_self lam ℓ
        have h2 : ((e / ℓ : ℕ) * ℓ : ℝ) ≤ e := by exact_mod_cast Nat.div_mul_le_self e ℓ
        have h3 : (0:ℝ) ≤ ε * 3 ^ lam := by positivity
        nlinarith
    _ ≤ _ := by
        push_cast
        have h3 : (0:ℝ) ≤ ε * 3 ^ lam := by positivity
        have : (0:ℝ) ≤ (lam : ℝ) := by positivity
        nlinarith

/-- The periodic tail bound in usable form. -/
theorem tail_sum (h ℓ k0 nb N : ℕ) (hh : 4 ≤ h) (hℓ : Odd ℓ) (hℓh : 3 ^ ℓ ≤ 2 ^ (h - 2))
    (hdiv : 3 ^ (k0 + nb * ℓ) ∣ 2 ^ h * N + 1) (D : List (Fin 3) → ℝ) (hD : ∀ u, 0 ≤ D u)
    (ε : ℝ) (hε : 0 ≤ ε) (hw : wsum ℓ D ≤ ε * ℓ * 3 ^ ℓ) :
    ∑ b ∈ range nb, D (tdig ℓ (N / 3 ^ (k0 + b * ℓ))) ≤
      6 * ε * (nb * ℓ : ℕ) + 6 * 2 ^ (h - 2) * ε * ℓ := by
  have h1 := tail_block_sum h ℓ k0 nb N hh hℓ hdiv D hD
  set P := 2 ^ (h - 2) with hP
  have hP0 : 0 < P := by positivity
  have h4 : 2 ^ h = 4 * P := by
    rw [hP, show h = (h - 2) + 2 by omega, pow_add]; norm_num; ring
  have hc : (((2 ^ h / 3 ^ ℓ + 2 : ℕ) : ℝ)) * 3 ^ ℓ ≤ 6 * P := by
    have : (2 ^ h / 3 ^ ℓ) * 3 ^ ℓ ≤ 2 ^ h := Nat.div_mul_le_self _ _
    have : ((2 ^ h / 3 ^ ℓ + 2) * 3 ^ ℓ : ℕ) ≤ 6 * P := by
      rw [add_mul]; omega
    exact_mod_cast this
  have hnb : ((nb / P : ℕ) : ℝ) * P ≤ nb := by exact_mod_cast Nat.div_mul_le_self nb P
  have hw0 : 0 ≤ wsum ℓ D := by unfold wsum; exact Finset.sum_nonneg fun _ _ => hD _
  calc _ ≤ _ := h1
    _ ≤ ((nb / P + 1 : ℕ) : ℝ) * (((2 ^ h / 3 ^ ℓ + 2 : ℕ) : ℝ) * (ε * ℓ * 3 ^ ℓ)) := by
        gcongr
    _ = ((nb / P + 1 : ℕ) : ℝ) * ((((2 ^ h / 3 ^ ℓ + 2 : ℕ) : ℝ) * 3 ^ ℓ) * (ε * ℓ)) := by ring
    _ ≤ ((nb / P + 1 : ℕ) : ℝ) * ((6 * P) * (ε * ℓ)) := by gcongr
    _ = 6 * ε * ℓ * (((nb / P : ℕ) : ℝ) * P) + 6 * P * ε * ℓ := by push_cast; ring
    _ ≤ 6 * ε * ℓ * nb + 6 * P * ε * ℓ := by gcongr
    _ = _ := by rw [hP]; push_cast; ring

end Collatz.L9886

namespace Collatz.L9886

open Finset

theorem tdig_split (n rL t Jr lam e lp : ℕ) (hrt : rL ≤ t) (htJ : t ≤ Jr) :
    tdig (Jr + lam + e + 3 + lp) n =
      tdig rL n ++ (tdig (t - rL) (n / 3 ^ rL) ++ (tdig (Jr - t) (n / 3 ^ t) ++
        (tdig lam (n / 3 ^ Jr) ++ (tdig e (n / 3 ^ Jr / 3 ^ lam) ++
          (tdig 3 (n / 3 ^ Jr / 3 ^ lam / 3 ^ e) ++
            tdig lp (n / 3 ^ (Jr + lam + e + 3))))))) := by
  have e1 : Jr + lam + e + 3 + lp = rL + ((t - rL) + ((Jr - t) + (lam + (e + (3 + lp))))) := by
    omega
  rw [e1, tdig_add, tdig_add, tdig_add, tdig_add, tdig_add, tdig_add]
  have d1 : n / 3 ^ rL / 3 ^ (t - rL) = n / 3 ^ t := by
    rw [Nat.div_div_eq_div_mul, ← pow_add]; congr 2; omega
  have d2 : n / 3 ^ t / 3 ^ (Jr - t) = n / 3 ^ Jr := by
    rw [Nat.div_div_eq_div_mul, ← pow_add]; congr 2; omega
  have d3 : n / 3 ^ Jr / 3 ^ lam / 3 ^ e / 3 ^ 3 = n / 3 ^ (Jr + lam + e + 3) := by
    simp only [Nat.div_div_eq_div_mul, ← pow_add]
  rw [d1, d2, d3]

section Endpoint

variable (A : TernaryReadout)

/-- The deviation of one endpoint readout from its common comparison value. -/
theorem endpoint_bound {C : Finset (Fin A.N)} (hC : IsClosedSet A C) (μ Fb Bw : ℝ)
    (hFb : ∀ s, |A.finalWt s| ≤ Fb) (hBw : ∀ s d, |A.wt s d| ≤ Bw)
    (eL eM : List (Fin 3)) (n rL t Jr lam e lp ℓ : ℕ) (hℓ : 0 < ℓ) (hrt : rL ≤ t) (htJ : t ≤ Jr)
    (hn1 : 3 ^ (Jr + lam + e + 3 + lp - 1) ≤ n) (hn2 : n < 3 ^ (Jr + lam + e + 3 + lp))
    (heL : tdig rL n = eL) (heM : tdig lp (n / 3 ^ (Jr + lam + e + 3)) = eM.reverse)
    (hent : runEnd A A.start (if A.msbFirst then eM else eL) ∈ C) :
    |readout A n - (A.initWt + runCost A A.start (if A.msbFirst then eM else eL) +
        μ * (((Jr + lam + e + 3 + lp : ℕ) : ℝ) - ((if A.msbFirst then lp else rL : ℕ) : ℝ)))| ≤
      Fb + ∑ b ∈ range ((t - rL) / ℓ),
          dev A C μ (rd A.msbFirst (tdig ℓ (n / 3 ^ rL / 3 ^ (b * ℓ)))) +
        (∑ b ∈ range (lam / ℓ), dev A C μ (rd A.msbFirst (tdig ℓ (n / 3 ^ Jr / 3 ^ (b * ℓ)))) +
          ∑ b ∈ range (e / ℓ),
            dev A C μ (rd A.msbFirst (tdig ℓ (n / 3 ^ Jr / 3 ^ lam / 3 ^ (b * ℓ))))) +
        C.card * (Bw + |μ|) * ((Jr - t : ℕ) + 3 * ℓ + 3 + rL + lp) := by
  set L := Jr + lam + e + 3 + lp with hL
  have hLpos : 1 ≤ L := by omega
  have hcw : canonicalWord n = tdig L n := by
    have := canonicalWord_eq_tdig (L - 1) n (by rwa [show L - 1 = L - 1 from rfl]) (by
      rwa [show L - 1 + 1 = L by omega])
    rwa [show L - 1 + 1 = L by omega] at this
  set nbt := (t - rL) / ℓ
  set nbl := lam / ℓ
  set nbe := e / ℓ
  have ht : t - rL = nbt * ℓ + (t - rL) % ℓ := (Nat.div_add_mod' _ _).symm
  have hl : lam = nbl * ℓ + lam % ℓ := (Nat.div_add_mod' _ _).symm
  have he : e = nbe * ℓ + e % ℓ := (Nat.div_add_mod' _ _).symm
  set X := n / 3 ^ Jr
  set tailBlocks := (List.range nbt).map (fun b => tdig ℓ (n / 3 ^ rL / 3 ^ (b * ℓ)))
  set lowBlocks := (List.range nbl).map (fun b => tdig ℓ (X / 3 ^ (b * ℓ)))
  set highBlocks := (List.range nbe).map (fun b => tdig ℓ (X / 3 ^ lam / 3 ^ (b * ℓ)))
  set ws : List (List (Fin 3)) := tailBlocks ++ [tdig ((t - rL) % ℓ) (n / 3 ^ rL / 3 ^ (nbt * ℓ)),
    tdig (Jr - t) (n / 3 ^ t)] ++ lowBlocks ++ [tdig (lam % ℓ) (X / 3 ^ (nbl * ℓ))] ++
    highBlocks ++ [tdig (e % ℓ) (X / 3 ^ lam / 3 ^ (nbe * ℓ)), tdig 3 (X / 3 ^ lam / 3 ^ e)]
  have hword : canonicalWord n = eL ++ ws.flatten ++ eM.reverse := by
    rw [hcw, hL, tdig_split n rL t Jr lam e lp hrt htJ, heL, heM]
    conv_lhs => rw [ht, tdig_blocks ℓ _ nbt, show tdig lam X = tdig (nbl * ℓ + lam % ℓ) X by
      rw [← hl], tdig_blocks ℓ _ nbl, show tdig e (X / 3 ^ lam) = tdig (nbe * ℓ + e % ℓ)
      (X / 3 ^ lam) by rw [← he], tdig_blocks ℓ _ nbe]
    simp only [ws, List.flatten_append, List.flatten_cons, List.flatten_nil, List.append_assoc,
      List.append_nil]
    rfl
  have hent' : runEnd A A.start (if A.msbFirst then eM.reverse.reverse else eL) ∈ C := by
    simpa using hent
  have h := readout_dev A hC μ Fb hFb n eL eM.reverse ws hword hent'
  simp only [List.reverse_reverse] at h
  have hlenL : eL.length = rL := by rw [← heL, tdig_length]
  have hlenM : eM.length = lp := by rw [← List.length_reverse, ← heM, tdig_length]
  have hwsl : ws.flatten.length + (if A.msbFirst then eL else eM.reverse).length =
      L - (if A.msbFirst then lp else rL) := by
    have := congrArg List.length hword
    rw [hcw, tdig_length] at this
    simp only [List.length_append, List.length_reverse] at this
    split_ifs <;> (try simp only [List.length_reverse] at this ⊢) <;> omega
  have hJ : ∀ w : List (Fin 3), dev A C μ (rd A.msbFirst w) ≤
      C.card * (Bw + |μ|) * w.length := by
    intro w
    have := dev_junk A C μ Bw hBw (rd A.msbFirst w)
    rwa [rd_length] at this
  have hJ0 : (0:ℝ) ≤ C.card * (Bw + |μ|) := by
    have : 0 ≤ Bw := le_trans (abs_nonneg _) (hBw A.start 0)
    exact mul_nonneg (Nat.cast_nonneg _) (add_nonneg this (abs_nonneg _))
  set c := C.card * (Bw + |μ|)
  have hsum : (ws.map fun w => dev A C μ (rd A.msbFirst w)).sum =
      ∑ b ∈ range nbt, dev A C μ (rd A.msbFirst (tdig ℓ (n / 3 ^ rL / 3 ^ (b * ℓ)))) +
      dev A C μ (rd A.msbFirst (tdig ((t - rL) % ℓ) (n / 3 ^ rL / 3 ^ (nbt * ℓ)))) +
      dev A C μ (rd A.msbFirst (tdig (Jr - t) (n / 3 ^ t))) +
      ∑ b ∈ range nbl, dev A C μ (rd A.msbFirst (tdig ℓ (X / 3 ^ (b * ℓ)))) +
      dev A C μ (rd A.msbFirst (tdig (lam % ℓ) (X / 3 ^ (nbl * ℓ)))) +
      ∑ b ∈ range nbe, dev A C μ (rd A.msbFirst (tdig ℓ (X / 3 ^ lam / 3 ^ (b * ℓ)))) +
      dev A C μ (rd A.msbFirst (tdig (e % ℓ) (X / 3 ^ lam / 3 ^ (nbe * ℓ)))) +
      dev A C μ (rd A.msbFirst (tdig 3 (X / 3 ^ lam / 3 ^ e))) := by
    simp only [ws, tailBlocks, lowBlocks, highBlocks, List.map_append, List.map_cons,
      List.map_nil, List.sum_append, List.sum_cons, List.sum_nil, List.map_map]
    rw [← list_sum_range, ← list_sum_range, ← list_sum_range]
    simp only [Function.comp_def]
    ring
  have j1 := hJ (tdig ((t - rL) % ℓ) (n / 3 ^ rL / 3 ^ (nbt * ℓ)))
  have j2 := hJ (tdig (Jr - t) (n / 3 ^ t))
  have j3 := hJ (tdig (lam % ℓ) (X / 3 ^ (nbl * ℓ)))
  have j4 := hJ (tdig (e % ℓ) (X / 3 ^ lam / 3 ^ (nbe * ℓ)))
  have j5 := hJ (tdig 3 (X / 3 ^ lam / 3 ^ e))
  have j6 := hJ (if A.msbFirst then eL else eM.reverse)
  simp only [tdig_length] at j1 j2 j3 j4 j5 j6
  have r1 : (((t - rL) % ℓ : ℕ) : ℝ) ≤ ℓ := by
    exact_mod_cast (Nat.mod_lt _ hℓ).le
  have r2 : ((lam % ℓ : ℕ) : ℝ) ≤ ℓ := by
    exact_mod_cast (Nat.mod_lt _ hℓ).le
  have r3 : ((e % ℓ : ℕ) : ℝ) ≤ ℓ := by
    exact_mod_cast (Nat.mod_lt _ hℓ).le
  have r6 : ((if A.msbFirst then eL else eM.reverse).length : ℝ) ≤ rL + lp := by
    split_ifs
    · rw [hlenL]; simp
    · rw [List.length_reverse, hlenM]; simp
  have hrdother : rd A.msbFirst (if A.msbFirst then eL else eM.reverse) =
      rd A.msbFirst (if A.msbFirst then eL else eM.reverse) := rfl
  rw [hsum] at h
  have hμ : μ * ((ws.flatten.length : ℝ) + ((if A.msbFirst then eL else eM.reverse).length : ℝ)) =
      μ * ((L : ℝ) - (if A.msbFirst then lp else rL : ℕ)) := by
    have : ((ws.flatten.length + (if A.msbFirst then eL else eM.reverse).length : ℕ) : ℝ) =
        ((L - (if A.msbFirst then lp else rL) : ℕ) : ℝ) := by rw [hwsl]
    push_cast at this
    rw [this]
    have hle : (if A.msbFirst then lp else rL) ≤ L := by split_ifs <;> omega
    rw [Nat.cast_sub hle]
  rw [hμ] at h
  have hc3 : c * ((3 : ℕ) : ℝ) = c * 3 := by norm_num
  have hcomb : c * (((t - rL) % ℓ : ℕ) : ℝ) + c * ((Jr - t : ℕ) : ℝ) + c * ((lam % ℓ : ℕ) : ℝ) +
      c * ((e % ℓ : ℕ) : ℝ) + c * ((3 : ℕ) : ℝ) +
      c * ((if A.msbFirst then eL else eM.reverse).length : ℝ) ≤
      c * ((Jr - t : ℕ) + 3 * ℓ + 3 + rL + lp) := by
    have := mul_le_mul_of_nonneg_left r1 hJ0
    have := mul_le_mul_of_nonneg_left r2 hJ0
    have := mul_le_mul_of_nonneg_left r3 hJ0
    have := mul_le_mul_of_nonneg_left r6 hJ0
    push_cast; nlinarith
  calc _ ≤ _ := h
    _ ≤ _ := by linarith

end Endpoint

end Collatz.L9886

namespace Collatz.L9886

open Finset

/-- The value of a least-significant-first ternary word. -/
def wval : List (Fin 3) → ℕ
  | [] => 0
  | d :: l => d + 3 * wval l

theorem tdig_wval : ∀ l : List (Fin 3), tdig l.length (wval l) = l := by
  intro l
  induction l with
  | nil => simp [tdig]
  | cons d l ih =>
    rw [List.length_cons, tdig_succ, wval]
    have h1 : digitFin ((d : ℕ) + 3 * wval l) = d := by ext; simp [digitFin]
    have h2 : ((d : ℕ) + 3 * wval l) / 3 = wval l := by omega
    rw [h1, h2, ih]

theorem wval_lt : ∀ l : List (Fin 3), wval l < 3 ^ l.length := by
  intro l
  induction l with
  | nil => simp [wval]
  | cons d l ih => rw [wval, List.length_cons, pow_succ]; have := d.2; omega

theorem wval_append_one (l : List (Fin 3)) : 3 ^ l.length ≤ wval (l ++ [1]) := by
  induction l with
  | nil => simp [wval]
  | cons d l ih => rw [List.cons_append, wval, List.length_cons, pow_succ]; omega

theorem wval_cons_one_mod (l : List (Fin 3)) : wval (1 :: l) % 3 = 1 := by
  rw [wval]; simp

theorem sq_le_two_pow : ∀ K, 4 ≤ K → K ^ 2 ≤ 2 ^ K := by
  intro K hK
  induction K, hK using Nat.le_induction with
  | base => norm_num
  | succ K hK ih =>
    rw [pow_succ 2]
    nlinarith

/-- The balanced block lengths. -/
theorem exists_seqs (a R s G Den d h : ℕ) (hDen : 1 ≤ Den)
    (hG : ∀ x, ∃ t ≤ G, ∃ K, 2 ^ K ≤ 3 ^ (x + t) ∧ 3 ^ (x + t) * Den < 2 ^ K * (Den + 1))
    (hs : 2 * (d + h + Den + 1) ≤ s) (hR : 1 ≤ R) :
    ∃ JJ KK jj : ℕ → ℕ, JJ 0 = 0 ∧ KK 0 = 0 ∧ (∀ i, JJ (i + 1) = JJ i + a + jj i) ∧
      (∀ i, R * (JJ i + s) ≤ jj i ∧ jj i ≤ R * (JJ i + s) + G) ∧
      (∀ i, 2 ^ KK i ≤ 3 ^ JJ i ∧ 3 ^ JJ i * Den < 2 ^ KK i * (Den + 1)) ∧
      (∀ i, KK i + d + jj i + h ≤ KK (i + 1)) := by
  choose tsel htsel Ksel hK1 hK2 using hG
  let xx : ℕ → ℕ := fun J => J + a + R * (J + s)
  let JJ : ℕ → ℕ := fun i => Nat.rec 0 (fun _ Ji => xx Ji + tsel (xx Ji)) i
  let KK : ℕ → ℕ := fun i => Nat.rec 0 (fun i _ => Ksel (xx (JJ i))) i
  let jj : ℕ → ℕ := fun i => R * (JJ i + s) + tsel (xx (JJ i))
  have hJ : ∀ i, JJ (i + 1) = JJ i + a + jj i := by
    intro i; show xx (JJ i) + tsel (xx (JJ i)) = _; simp only [xx, jj]; ring
  have hKs : ∀ i, KK (i + 1) = Ksel (xx (JJ i)) := fun i => rfl
  have hJs : ∀ i, JJ (i + 1) = xx (JJ i) + tsel (xx (JJ i)) := fun i => rfl
  have hjb : ∀ i, R * (JJ i + s) ≤ jj i ∧ jj i ≤ R * (JJ i + s) + G := by
    intro i
    have := htsel (xx (JJ i))
    simp only [jj]; omega
  refine ⟨JJ, KK, jj, rfl, rfl, hJ, hjb, ?_, ?_⟩
  · intro i
    cases i with
    | zero => simp [JJ, KK]
    | succ i => rw [hKs, hJs]; exact ⟨hK1 _, hK2 _⟩
  · intro i
    -- 3^jj ≥ 2^(jj + d + h) * (Den + 1)
    have hjj : s ≤ jj i := by
      have := (hjb i).1
      nlinarith
    set m := d + h + Den + 1
    have hpow : 2 ^ (jj i + d + h) * (Den + 1) ≤ 3 ^ jj i := by
      have h1 : 2 ^ (d + h) * (Den + 1) ≤ 2 ^ m := by
        have : Den + 1 ≤ 2 ^ (Den + 1) := (Nat.lt_two_pow_self).le
        calc 2 ^ (d + h) * (Den + 1) ≤ 2 ^ (d + h) * 2 ^ (Den + 1) := Nat.mul_le_mul_left _ this
          _ = 2 ^ m := by rw [← pow_add]; simp only [m]; ring_nf
      have h2 : 2 ^ (jj i + m) ≤ 3 ^ jj i := by
        have hsplit : jj i = 2 * m + (jj i - 2 * m) := by omega
        have e1 : 2 ^ (jj i + m) = 8 ^ m * 2 ^ (jj i - 2 * m) := by
          rw [show (8:ℕ) = 2 ^ 3 by norm_num, ← pow_mul, ← pow_add]; congr 1; try omega
        have e2 : 3 ^ jj i = 9 ^ m * 3 ^ (jj i - 2 * m) := by
          rw [show (9:ℕ) = 3 ^ 2 by norm_num, ← pow_mul, ← pow_add]; congr 1; try omega
        rw [e1, e2]
        exact Nat.mul_le_mul (Nat.pow_le_pow_left (by norm_num) _)
          (Nat.pow_le_pow_left (by norm_num) _)
      calc 2 ^ (jj i + d + h) * (Den + 1) = 2 ^ jj i * (2 ^ (d + h) * (Den + 1)) := by
            rw [show jj i + d + h = jj i + (d + h) by ring, pow_add]; ring
        _ ≤ 2 ^ jj i * 2 ^ m := Nat.mul_le_mul_left _ h1
        _ = 2 ^ (jj i + m) := by rw [← pow_add]
        _ ≤ _ := h2
    have hA : 2 ^ KK i ≤ 3 ^ JJ i := by
      cases i with
      | zero => simp [JJ, KK]
      | succ i => rw [hKs, hJs]; exact hK1 _
    have hB : 3 ^ JJ (i + 1) * Den < 2 ^ KK (i + 1) * (Den + 1) := by
      rw [hKs, hJs]; exact hK2 _
    rw [hJ] at hB
    have : 2 ^ (KK i + d + jj i + h) < 2 ^ KK (i + 1) := by
      have e : 2 ^ (KK i + d + jj i + h) * (Den + 1) ≤ 3 ^ (JJ i + a + jj i) * Den := by
        calc 2 ^ (KK i + d + jj i + h) * (Den + 1) = 2 ^ KK i * (2 ^ (jj i + d + h) * (Den + 1)) := by
              rw [show KK i + d + jj i + h = KK i + (jj i + d + h) by ring, pow_add]; ring
          _ ≤ 3 ^ JJ i * 3 ^ jj i := Nat.mul_le_mul hA hpow
          _ ≤ 3 ^ (JJ i + a + jj i) := by
              rw [← pow_add]; exact Nat.pow_le_pow_right (by norm_num) (by omega)
          _ ≤ 3 ^ (JJ i + a + jj i) * Den := Nat.le_mul_of_pos_right _ hDen
      have := lt_of_le_of_lt e hB
      exact lt_of_mul_lt_mul_right this (Nat.zero_le _)
    exact ((Nat.pow_lt_pow_iff_right (by norm_num)).1 this).le

end Collatz.L9886

namespace Collatz.L9886

open Finset

/-- The parity block parity word and what following it implies. -/
theorem parity_struct (wl : List ℕ) (hwl : ∀ b ∈ wl, b < 2) (h : ℕ) (KK jj : ℕ → ℕ)
    (hK0 : KK 0 = 0) (hgap : ∀ i, KK i + wl.length + jj i + h ≤ KK (i + 1)) (M : ℕ) :
    ∃ full : List ℕ, full.length = KK M + wl.length ∧ (∀ b ∈ full, b < 2) ∧
      ∀ n, Follows n full →
        (∀ i ≤ M, Follows (collatzT^[KK i] n) wl ∧
          oddSteps n (KK i) = ∑ t ∈ range i, (wl.sum + jj t)) ∧
        (∀ i < M, ∃ y, collatzT^[KK (i + 1)] n = collatzT^[h] (collatzT^[jj i] y) ∧
          Follows y (List.replicate (jj i) 1) ∧
          Follows (collatzT^[jj i] y) (List.replicate h 0)) := by
  let kk : ℕ → ℕ := fun i => KK (i + 1) - KK i - wl.length - jj i - h
  let blk : ℕ → List ℕ := fun i =>
    wl ++ (List.replicate (kk i) 0 ++ (List.replicate (jj i) 1 ++ List.replicate h 0))
  let pre : ℕ → List ℕ := fun i => Nat.rec [] (fun i P => P ++ blk i) i
  have hpre : ∀ i, pre (i + 1) = pre i ++ blk i := fun i => rfl
  have hblk_len : ∀ i, (blk i).length = KK (i + 1) - KK i := by
    intro i; have := hgap i; simp only [blk, kk, List.length_append, List.length_replicate]
    omega
  have hblk_sum : ∀ i, (blk i).sum = wl.sum + jj i := by
    intro i; simp [blk, List.sum_replicate]
  have hpre_len : ∀ i, (pre i).length = KK i := by
    intro i
    induction i with
    | zero => simp [pre, hK0]
    | succ i ih => rw [hpre, List.length_append, ih, hblk_len]; have := hgap i; omega
  have hpre_sum : ∀ i, (pre i).sum = ∑ t ∈ range i, (wl.sum + jj t) := by
    intro i
    induction i with
    | zero => simp [pre]
    | succ i ih => rw [hpre, List.sum_append, ih, hblk_sum, Finset.sum_range_succ]
  have hpre_ext : ∀ i j, ∃ X, pre (i + j) = pre i ++ X := by
    intro i j
    induction j with
    | zero => exact ⟨[], by simp⟩
    | succ j ih =>
      obtain ⟨X, hX⟩ := ih
      exact ⟨X ++ blk (i + j), by rw [← add_assoc, hpre, hX, List.append_assoc]⟩
  have hbin : ∀ i, ∀ b ∈ blk i, b < 2 := by
    intro i b hb
    simp only [blk, List.mem_append, List.mem_replicate] at hb
    rcases hb with hb | ⟨_, rfl⟩ | ⟨_, rfl⟩ | ⟨_, rfl⟩
    · exact hwl b hb
    all_goals norm_num
  have hpbin : ∀ i, ∀ b ∈ pre i, b < 2 := by
    intro i
    induction i with
    | zero => simp [pre]
    | succ i ih =>
      intro b hb; rw [hpre, List.mem_append] at hb
      rcases hb with hb | hb
      · exact ih b hb
      · exact hbin i b hb
  refine ⟨pre M ++ wl, by rw [List.length_append, hpre_len], ?_, ?_⟩
  · intro b hb; rw [List.mem_append] at hb
    rcases hb with hb | hb
    · exact hpbin M b hb
    · exact hwl b hb
  intro n hn
  -- following a prefix
  have hpref : ∀ i ≤ M, ∃ X, Follows n (pre i) ∧ Follows (collatzT^[KK i] n) X ∧
      (pre M ++ wl) = pre i ++ X := by
    intro i hi
    obtain ⟨X, hX⟩ := hpre_ext i (M - i)
    rw [show i + (M - i) = M by omega] at hX
    refine ⟨X ++ wl, ?_, ?_, by rw [hX, List.append_assoc]⟩
    · rw [hX, List.append_assoc, follows_append] at hn; exact hn.1
    · rw [hX, List.append_assoc, follows_append, hpre_len] at hn; exact hn.2
  constructor
  · intro i hi
    obtain ⟨X, h1, h2, hX⟩ := hpref i hi
    constructor
    · rcases Nat.lt_or_ge i M with hlt | hge
      · obtain ⟨Y, _, h3, hY⟩ := hpref (i + 1) hlt
        rw [hY, hpre, List.append_assoc] at hX
        have hX' := List.append_cancel_left hX
        rw [← hX'] at h2
        have hb : Follows (collatzT^[KK i] n)
            (wl ++ (List.replicate (kk i) 0 ++ (List.replicate (jj i) 1 ++ List.replicate h 0))) :=
          ((follows_append _ _ _).1 h2).1
        exact ((follows_append _ _ _).1 hb).1
      · have : i = M := by omega
        subst this
        have hX' := List.append_cancel_left hX
        rw [← hX'] at h2; exact h2
    · have := follows_oddSteps (pre i) n h1
      rw [hpre_len] at this; rw [this, hpre_sum]
  · intro i hi
    obtain ⟨X, _, h2, hX⟩ := hpref i hi.le
    obtain ⟨Y, _, _, hY⟩ := hpref (i + 1) hi
    rw [hY, hpre, List.append_assoc] at hX
    have hX' := List.append_cancel_left hX
    rw [← hX'] at h2
    have hb : Follows (collatzT^[KK i] n)
        (wl ++ (List.replicate (kk i) 0 ++ (List.replicate (jj i) 1 ++ List.replicate h 0))) :=
      ((follows_append _ _ _).1 h2).1
    have e1 := (follows_append wl _ _).1 hb
    have e2 := (follows_append (List.replicate (kk i) 0) _ _).1 e1.2
    have e3 := (follows_append (List.replicate (jj i) 1) _ _).1 e2.2
    have h3 := e3.1
    have h4 := e3.2
    simp only [List.length_replicate] at h3 h4
    refine ⟨collatzT^[kk i] (collatzT^[wl.length] (collatzT^[KK i] n)), ?_, h3, h4⟩
    simp only [← Function.iterate_add_apply]
    congr 1
    have := hgap i
    simp only [kk]
    omega

theorem valuation_eq_of_cong (d c x y : ℕ) (pc : ℤ_[2])
    (hx : (2 : ℤ) ^ d ∣ (x : ℤ) - c) (hy : (2 : ℤ) ^ d ∣ (y : ℤ) - c)
    (hpc : PadicInt.toZModPow d pc ≠ (c : ZMod (2 ^ d))) :
    ((x : ℤ_[2]) - pc).valuation = ((y : ℤ_[2]) - pc).valuation := by
  set z : ℤ_[2] := (c : ℤ_[2]) - pc
  have hz : ¬ ‖z‖ ≤ ((2 : ℕ) : ℝ) ^ (-(d : ℤ)) := by
    intro hle
    rw [PadicInt.norm_le_pow_iff_mem_span_pow, ← PadicInt.ker_toZModPow, RingHom.mem_ker,
      map_sub, map_natCast, sub_eq_zero] at hle
    exact hpc hle.symm
  have hsmall : ∀ w : ℕ, (2 : ℤ) ^ d ∣ (w : ℤ) - c →
      ‖((w : ℤ_[2]) - c)‖ ≤ ((2 : ℕ) : ℝ) ^ (-(d : ℤ)) := by
    intro w hw
    obtain ⟨u, hu⟩ := hw
    rw [PadicInt.norm_le_pow_iff_mem_span_pow, Ideal.mem_span_singleton]
    refine ⟨(u : ℤ_[2]), ?_⟩
    have : ((w : ℤ) : ℤ_[2]) - ((c : ℤ) : ℤ_[2]) = (((2:ℤ) ^ d * u : ℤ) : ℤ_[2]) := by
      rw [← hu]; push_cast; ring
    push_cast at this ⊢
    rw [this]
  have hnorm : ∀ w : ℕ, (2 : ℤ) ^ d ∣ (w : ℤ) - c → ‖(w : ℤ_[2]) - pc‖ = ‖z‖ := by
    intro w hw
    have h1 := hsmall w hw
    have hne : ‖((w : ℤ_[2]) - c)‖ ≠ ‖z‖ := by
      intro he; rw [he] at h1; exact hz h1
    have e : (w : ℤ_[2]) - pc = ((w : ℤ_[2]) - c) + z := by simp only [z]; ring
    rw [e, PadicInt.norm_add_eq_max_of_ne hne]
    exact max_eq_right (le_of_lt (lt_of_le_of_lt h1 (lt_of_not_ge hz)))
  have hzpos : z ≠ 0 := by
    intro h0; apply hz; rw [h0, norm_zero]; positivity
  have hx0 : (x : ℤ_[2]) - pc ≠ 0 := by
    intro h0; have := hnorm x hx; rw [h0, norm_zero] at this
    exact hzpos (norm_eq_zero.1 this.symm)
  have hy0 : (y : ℤ_[2]) - pc ≠ 0 := by
    intro h0; have := hnorm y hy; rw [h0, norm_zero] at this
    exact hzpos (norm_eq_zero.1 this.symm)
  have e1 := PadicInt.norm_eq_zpow_neg_valuation hx0
  have e2 := PadicInt.norm_eq_zpow_neg_valuation hy0
  rw [hnorm x hx] at e1; rw [hnorm y hy] at e2
  rw [e1] at e2
  have := zpow_right_injective₀ (a := ((2 : ℕ) : ℝ)) (by norm_num) (by norm_num) e2
  simp only [neg_inj, Nat.cast_inj] at this
  exact this

end Collatz.L9886

namespace Collatz.L9886

open Finset

theorem endpoint_sizes (n0 ni J Kk Den P L' : ℕ) (hP : 1 ≤ P) (hDen : Den = 2 * P + 2)
    (h1 : 3 ^ J * n0 ≤ 2 ^ Kk * ni) (h2 : 2 ^ Kk * ni ≤ 3 ^ J * (n0 + Kk * 2 ^ Kk))
    (h3 : 2 ^ Kk ≤ 3 ^ J) (h4 : 3 ^ J * Den < 2 ^ Kk * (Den + 1))
    (hn0a : P * 3 ^ L' < n0) (hn0b : n0 ≤ P * 3 ^ L' + 3 ^ (L' - 1)) (hL' : 1 ≤ L')
    (hsmall : Den * (3 ^ J * Kk) < 3 ^ (L' - 1)) :
    n0 ≤ ni ∧ ni < 2 * n0 ∧ P * 3 ^ L' ≤ ni ∧ ni < (P + 1) * 3 ^ L' := by
  have hpos : 0 < 2 ^ Kk := by positivity
  have hle : n0 ≤ ni := by
    have : 2 ^ Kk * n0 ≤ 2 ^ Kk * ni := le_trans (Nat.mul_le_mul_right _ h3) h1
    exact Nat.le_of_mul_le_mul_left this hpos
  set T := 3 ^ (L' - 1)
  have hT : 3 ^ L' = 3 * T := by
    simp only [T]; rw [← pow_succ']; congr 1; omega
  have hkey : Den * ni ≤ (Den + 1) * n0 + Den * (3 ^ J * Kk) := by
    have e1 : 2 ^ Kk * (Den * ni) ≤ Den * (3 ^ J * n0) + 2 ^ Kk * (Den * (3 ^ J * Kk)) := by
      calc 2 ^ Kk * (Den * ni) = Den * (2 ^ Kk * ni) := by ring
        _ ≤ Den * (3 ^ J * (n0 + Kk * 2 ^ Kk)) := Nat.mul_le_mul_left _ h2
        _ = Den * (3 ^ J * n0) + 2 ^ Kk * (Den * (3 ^ J * Kk)) := by ring
    have e2 : Den * (3 ^ J * n0) ≤ 2 ^ Kk * ((Den + 1) * n0) := by
      calc Den * (3 ^ J * n0) = (3 ^ J * Den) * n0 := by ring
        _ ≤ (2 ^ Kk * (Den + 1)) * n0 := Nat.mul_le_mul_right _ h4.le
        _ = _ := by ring
    have : 2 ^ Kk * (Den * ni) ≤ 2 ^ Kk * ((Den + 1) * n0 + Den * (3 ^ J * Kk)) := by
      rw [Nat.mul_add]; omega
    exact Nat.le_of_mul_le_mul_left this hpos
  have hTn : T ≤ n0 := by
    have : T ≤ P * 3 ^ L' := by rw [hT]; nlinarith
    omega
  refine ⟨hle, ?_, by omega, ?_⟩
  · have hD2 : 2 ≤ Den := by omega
    have : Den * ni < Den * (2 * n0) := by nlinarith
    exact lt_of_mul_lt_mul_left this (Nat.zero_le _)
  · have hD0 : 0 < Den := by omega
    have : Den * ni < Den * ((P + 1) * 3 ^ L') := by
      rw [hT]
      have e3 : (Den + 1) * n0 ≤ (Den + 1) * (P * (3 * T) + T) := by
        rw [hT] at hn0b; exact Nat.mul_le_mul_left _ hn0b
      rw [hDen] at e3 hkey hsmall ⊢
      nlinarith
    exact lt_of_mul_lt_mul_left this (Nat.zero_le _)

theorem exists_good {β : Type} (N : ℕ) (ι : Finset β) (HD : β → ℕ → ℝ)
    (hHD : ∀ j m, 0 ≤ HD j m) (B τ : ℝ) (hτ : 0 < τ)
    (hsum : ∀ j ∈ ι, ∑ m ∈ range N, HD j m ≤ B) (hB : ι.card * B < τ * N) :
    ∃ m < N, ∀ j ∈ ι, HD j m ≤ τ := by
  classical
  by_contra hcon
  push Not at hcon
  have hsub : range N ⊆ ι.biUnion (fun j => (range N).filter fun m => τ < HD j m) := by
    intro m hm
    obtain ⟨j, hj, hlt⟩ := hcon m (Finset.mem_range.1 hm)
    exact Finset.mem_biUnion.2 ⟨j, hj, Finset.mem_filter.2 ⟨hm, hlt⟩⟩
  have hc := (Finset.card_le_card hsub).trans Finset.card_biUnion_le
  have hc' : (N : ℝ) * τ ≤ ∑ j ∈ ι, (((range N).filter fun m => τ < HD j m).card : ℝ) * τ := by
    rw [← Finset.sum_mul]
    have : (N : ℝ) ≤ ∑ j ∈ ι, (((range N).filter fun m => τ < HD j m).card : ℝ) := by
      have := hc; rw [card_range] at this; exact_mod_cast this
    exact mul_le_mul_of_nonneg_right this hτ.le
  have hm : ∀ j ∈ ι, (((range N).filter fun m => τ < HD j m).card : ℝ) * τ ≤ B := fun j hj =>
    (markov_card (range N) (HD j) (hHD j) τ hτ).trans (hsum j hj)
  have := hc'.trans (Finset.sum_le_sum hm)
  rw [Finset.sum_const, nsmul_eq_mul] at this
  linarith

end Collatz.L9886

namespace Collatz.L9886

open Finset

set_option maxHeartbeats 8000000 in
theorem construct {α : Type} (q : ℕ → α) (hq : (q '' ternaryUnits).Finite) {k : ℕ}
    (p : Fin k → ℤ_[2]) {r : ℕ} (W : Fin r → TernaryReadout) (ε0 : ℝ) (hε0 : 0 < ε0) :
    ∃ x D : ℕ, 0 < D ∧ (∀ e < D, 1 < collatzT^[e] x ∧ collatzT^[e] x ∈ ternaryUnits) ∧
      features q p x = features q p (collatzT^[D] x) ∧
      ∀ i, |readout (W i) x - readout (W i) (collatzT^[D] x)| ≤ ε0 * D := by
  classical
  -- entry words and closed components
  obtain ⟨uL, huL⟩ := exists_entry_word W (univ.filter fun i => (W i).msbFirst = false) [1]
  obtain ⟨uM, huM⟩ := exists_entry_word W (univ.filter fun i => (W i).msbFirst = true) [1]
  set eL : List (Fin 3) := 1 :: uL with heL
  set eM : List (Fin 3) := 1 :: uM with heM
  have hCex : ∀ i, ∃ C, IsCSC (W i) C ∧
      runEnd (W i) (W i).start (if (W i).msbFirst then eM else eL) ∈ C := by
    intro i
    cases hb : (W i).msbFirst
    · obtain ⟨C, h1, h2⟩ := huL i (by simp [hb])
      exact ⟨C, h1, by simpa [hb] using h2⟩
    · obtain ⟨C, h1, h2⟩ := huM i (by simp [hb])
      exact ⟨C, h1, by simpa [hb] using h2⟩
  choose C hC hCent using hCex
  choose μ hμ using fun i => dev_avg (W i) (hC i)
  -- constants
  let Bw : Fin r → ℝ := fun i => ∑ s : Fin (W i).N, ∑ d : Fin 3, |(W i).wt s d|
  have hBw : ∀ i s d, |(W i).wt s d| ≤ Bw i := by
    intro i s d
    calc |(W i).wt s d| ≤ ∑ d : Fin 3, |(W i).wt s d| :=
          Finset.single_le_sum (f := fun d => |(W i).wt s d|) (fun _ _ => abs_nonneg _)
            (mem_univ d)
      _ ≤ Bw i := Finset.single_le_sum (f := fun s => ∑ d : Fin 3, |(W i).wt s d|)
          (fun _ _ => Finset.sum_nonneg fun _ _ => abs_nonneg _) (mem_univ s)
  have hBw0 : ∀ i, 0 ≤ Bw i := fun i =>
    Finset.sum_nonneg fun _ _ => Finset.sum_nonneg fun _ _ => abs_nonneg _
  let Fb : Fin r → ℝ := fun i => ∑ s : Fin (W i).N, |(W i).finalWt s|
  have hFb : ∀ i s, |(W i).finalWt s| ≤ Fb i := fun i s =>
    Finset.single_le_sum (f := fun s => |(W i).finalWt s|) (fun _ _ => abs_nonneg _) (mem_univ s)
  have hFb0 : ∀ i, 0 ≤ Fb i := fun i => Finset.sum_nonneg fun _ _ => abs_nonneg _
  let cJ : Fin r → ℝ := fun i => ((C i).card : ℝ) * (Bw i + |μ i|)
  have hcJ0 : ∀ i, 0 ≤ cJ i := fun i =>
    mul_nonneg (Nat.cast_nonneg _) (add_nonneg (hBw0 i) (abs_nonneg _))
  let Ctot : ℝ := ∑ i, (cJ i + Fb i) + 1
  have hCt : ∀ i, cJ i ≤ Ctot ∧ Fb i ≤ Ctot := by
    intro i
    have h1 : cJ i + Fb i ≤ ∑ i, (cJ i + Fb i) :=
      Finset.single_le_sum (f := fun i => cJ i + Fb i)
        (fun i _ => add_nonneg (hcJ0 i) (hFb0 i)) (mem_univ i)
    have := hcJ0 i; have := hFb0 i
    constructor <;> simp only [Ctot] <;> linarith
  have hCt1 : 1 ≤ Ctot := by
    have : 0 ≤ ∑ i, (cJ i + Fb i) := Finset.sum_nonneg fun i _ => add_nonneg (hcJ0 i) (hFb0 i)
    simp only [Ctot]; linarith
  clear_value Ctot
  -- numbers of endpoints and the growth ratio
  obtain ⟨Q, hQ⟩ : ∃ Q, Q = hq.toFinset.card := ⟨_, rfl⟩
  obtain ⟨M, hM⟩ : ∃ M, M = 2 * Q + 1 := ⟨_, rfl⟩
  obtain ⟨η, hη⟩ : ∃ η, η = ε0 / 4 := ⟨_, rfl⟩
  have hηpos : 0 < η := by rw [hη]; positivity
  obtain ⟨R, hR⟩ : ∃ R : ℕ, R = ⌈2 * Ctot / η⌉₊ + 1 := ⟨_, rfl⟩
  have hR1 : 1 ≤ R := by omega
  have hRC : Ctot ≤ η / 2 * R := by
    have h1 : 2 * Ctot / η ≤ ⌈2 * Ctot / η⌉₊ := Nat.le_ceil _
    have h2 : ((⌈2 * Ctot / η⌉₊ : ℕ) : ℝ) ≤ R := by rw [hR]; push_cast; linarith
    rw [div_le_iff₀ hηpos] at h1
    nlinarith
  -- entry values
  obtain ⟨rL, hrL⟩ : ∃ rL, rL = eL.length := ⟨_, rfl⟩
  obtain ⟨lp, hlp⟩ : ∃ lp, lp = eM.length := ⟨_, rfl⟩
  have hrL1 : 1 ≤ rL := by rw [hrL, heL]; simp
  have hlp1 : 1 ≤ lp := by rw [hlp, heM]; simp
  obtain ⟨Uval, hUval⟩ : ∃ Uval, Uval = wval eL := ⟨_, rfl⟩
  obtain ⟨P, hPdef⟩ : ∃ P, P = wval eM.reverse := ⟨_, rfl⟩
  have hUt : tdig rL Uval = eL := by rw [hrL, hUval]; exact tdig_wval eL
  have hU3 : ¬ 3 ∣ Uval := by
    have := wval_cons_one_mod uL; rw [hUval, heL]; omega
  have hPt : tdig lp P = eM.reverse := by
    rw [hlp, hPdef]
    have := tdig_wval eM.reverse; rwa [List.length_reverse] at this
  have hPlt : P < 3 ^ lp := by
    rw [hlp, hPdef]
    have := wval_lt eM.reverse; rwa [List.length_reverse] at this
  have hPge : 3 ^ (lp - 1) ≤ P := by
    rw [hlp, hPdef]
    have e : eM.reverse = uM.reverse ++ [1] := by simp [eM]
    have h1 := wval_append_one uM.reverse
    rw [← e, List.length_reverse] at h1
    have h2 : eM.length - 1 = uM.length := by simp [eM]
    rw [h2]; exact h1
  have hP1 : 1 ≤ P := le_trans (Nat.one_le_pow _ _ (by norm_num)) hPge
  obtain ⟨Den, hDen⟩ : ∃ Den, Den = 2 * P + 2 := ⟨_, rfl⟩
  obtain ⟨G, hG⟩ := dio_three_two Den (by omega)
  -- a residue avoiding the centres
  obtain ⟨d, hd⟩ : ∃ d, d = k + 3 := ⟨_, rfl⟩
  obtain ⟨cs, hcs, hcsp⟩ : ∃ c : ℕ, c < 2 ^ d ∧ ∀ i, PadicInt.toZModPow d (p i) ≠ (c : ZMod (2 ^ d)) := by
    have : NeZero (2 ^ d) := ⟨by positivity⟩
    set Sm := (univ : Finset (Fin k)).image fun i => PadicInt.toZModPow d (p i)
    have hcard : Sm.card < (univ : Finset (ZMod (2 ^ d))).card := by
      rw [Finset.card_univ, ZMod.card]
      calc Sm.card ≤ (univ : Finset (Fin k)).card := Finset.card_image_le
        _ = k := by simp
        _ < 2 ^ k := Nat.lt_two_pow_self
        _ ≤ 2 ^ d := Nat.pow_le_pow_right (by norm_num) (by omega)
    obtain ⟨z, _, hz⟩ := Finset.exists_mem_notMem_of_card_lt_card hcard
    refine ⟨z.val, ZMod.val_lt z, fun i hi => hz ?_⟩
    rw [ZMod.natCast_zmod_val] at hi
    exact Finset.mem_image.2 ⟨i, mem_univ _, hi⟩
  obtain ⟨wl, hwl⟩ : ∃ wl, wl = parityWord cs d := ⟨_, rfl⟩
  obtain ⟨a, ha⟩ : ∃ a, a = wl.sum := ⟨_, rfl⟩
  have hwl_len : wl.length = d := by rw [hwl]; exact parityWord_length cs d
  have had : a ≤ d := by
    have := List.sum_le_length_nsmul wl 1 (fun x hx => by
      rw [hwl] at hx; have := parityWord_le_one cs d x hx; omega)
    rw [ha]; simpa [hwl_len] using this
  -- block length, tail exponent
  obtain ⟨cL, hcL⟩ : ∃ cL : ℝ, cL = ((5 * (R + 3) ^ M : ℕ) : ℝ) := ⟨_, rfl⟩
  have hcL1 : 1 ≤ cL := by
    have : 1 ≤ 5 * (R + 3) ^ M := by have := Nat.one_le_pow M (R + 3) (by omega); omega
    rw [hcL]; exact_mod_cast this
  obtain ⟨ε', hε'⟩ : ∃ ε' : ℝ, ε' = η / (64 * (M + 1) * (r + 1) * cL * Ctot) := ⟨_, rfl⟩
  have hε'pos : 0 < ε' := by
    rw [hε']; have := hcL1; have := hCt1; positivity
  choose ℓ0 hℓ0 using fun i => hμ i ε' hε'pos
  obtain ⟨ℓ, hℓ⟩ : ∃ ℓ, ℓ = 2 * (∑ i, ℓ0 i) + 1 := ⟨_, rfl⟩
  have hℓodd : Odd ℓ := by rw [hℓ]; exact ⟨_, rfl⟩
  have hℓ1 : 0 < ℓ := by omega
  have hℓge : ∀ i, ℓ0 i ≤ ℓ := by
    intro i
    have := Finset.single_le_sum (f := fun i => ℓ0 i) (fun _ _ => Nat.zero_le _) (mem_univ i)
    omega
  have hwsum : ∀ i, wsum ℓ (fun u => dev (W i) (C i) (μ i) (rd (W i).msbFirst u)) ≤
      ε' * ℓ * 3 ^ ℓ := by
    intro i
    have := hℓ0 i ℓ (hℓge i)
    cases hb : (W i).msbFirst
    · simpa [rd] using this.1
    · simpa [rd] using this.2
  obtain ⟨h, hhge, hdivU⟩ := exists_two_pow_inv rL Uval (2 * ℓ + 4) hrL1 hU3
  have hh4 : 4 ≤ h := by omega
  have hℓh : 3 ^ ℓ ≤ 2 ^ (h - 2) := by
    calc 3 ^ ℓ ≤ 4 ^ ℓ := Nat.pow_le_pow_left (by norm_num) _
      _ = 2 ^ (2 * ℓ) := by rw [pow_mul]; norm_num
      _ ≤ 2 ^ (h - 2) := Nat.pow_le_pow_right (by norm_num) (by omega)
  -- the scale
  obtain ⟨Kc, hKc⟩ : ∃ Kc : ℝ, Kc = Ctot * (1 + 3 * ℓ + 3 + rL + lp) + 6 * 2 ^ (h - 2) * ε' * ℓ := ⟨_, rfl⟩
  obtain ⟨s, hs⟩ : ∃ s : ℕ, s = a + G + rL + lp + 2 * d + 4 + 2 * (d + h + Den + 1) + Den + 4 + ⌈8 * Kc / η⌉₊ := ⟨_, rfl⟩
  have hsKc : Kc ≤ η / 8 * s := by
    have h1 : 8 * Kc / η ≤ ⌈8 * Kc / η⌉₊ := Nat.le_ceil _
    have h2 : ((⌈8 * Kc / η⌉₊ : ℕ) : ℝ) ≤ s := by rw [hs]; push_cast; linarith
    rw [div_le_iff₀ hηpos] at h1
    nlinarith
  obtain ⟨JJ, KK, jj, hJ0, hK0, hJs, hjb, hKJ, hgap⟩ :=
    exists_seqs a R s G Den d h (by omega) hG (by omega) hR1
  -- sequence facts
  have hjs : ∀ i, s ≤ jj i := fun i => by have := (hjb i).1; nlinarith
  have hJmono : ∀ i j, i ≤ j → JJ i ≤ JJ j := by
    intro i j hij
    induction j, hij using Nat.le_induction with
    | base => exact le_rfl
    | succ j _ ih => rw [hJs]; omega
  have hKmono : ∀ i j, i ≤ j → KK i ≤ KK j := by
    intro i j hij
    induction j, hij using Nat.le_induction with
    | base => exact le_rfl
    | succ j _ ih => have := hgap j; omega
  have hodd : ∀ i, ∑ t ∈ range i, (a + jj t) = JJ i := by
    intro i
    induction i with
    | zero => simp [hJ0]
    | succ i ih => rw [Finset.sum_range_succ, ih, hJs]; ring
  have hJgrow : ∀ i, JJ i + s ≤ (R + 3) ^ i * s := by
    intro i
    induction i with
    | zero => simp [hJ0]
    | succ i ih =>
      have h1 := (hjb i).2
      have h2 : a + G ≤ s := by omega
      calc JJ (i + 1) + s = JJ i + a + jj i + s := by rw [hJs]
        _ ≤ (R + 3) * (JJ i + s) := by nlinarith
        _ ≤ (R + 3) * ((R + 3) ^ i * s) := Nat.mul_le_mul_left _ ih
        _ = (R + 3) ^ (i + 1) * s := by ring
  -- the parity word and its realisation
  obtain ⟨full, hflen, hfbin, hfol⟩ := parity_struct wl
    (by rw [hwl]; exact parityWord_le_one cs d) h KK jj hK0
    (by intro i; rw [hwl_len]; exact hgap i) M
  obtain ⟨K, hK⟩ : ∃ K, K = KK M + d := ⟨_, rfl⟩
  rw [hwl_len, ← hK] at hflen
  obtain ⟨β, hβlt, hβf⟩ := follows_realise full hfbin
  rw [hflen] at hβlt
  have hM1 : 1 ≤ M := by omega
  have hKs : s ≤ K := by
    have h0 : KK 0 + d + jj 0 + h ≤ KK 1 := hgap 0
    have := hjs 0; have := hKmono 1 M hM1; omega
  -- the ternary length scale
  obtain ⟨κ, hκ⟩ : ∃ κ, κ = Nat.log 3 (2 ^ K) + 1 := ⟨_, rfl⟩
  have hκ1 : 3 ^ (κ - 1) ≤ 2 ^ K := by
    rw [hκ, Nat.add_sub_cancel]; exact Nat.pow_log_le_self 3 (by positivity)
  have hκ2 : 2 ^ K < 3 ^ κ := by rw [hκ]; exact Nat.lt_pow_succ_log_self (by norm_num) _
  have hJκ : JJ M + 1 < κ := by
    have h1 := (hKJ M).2
    have h1' : 2 ^ KK M * (Den + 1) ≤ 2 ^ (KK M + 1) * Den := by
      rw [pow_succ]; have : 1 ≤ Den := by omega
      nlinarith [Nat.zero_le (2 ^ KK M)]
    have h2 : 3 ^ JJ M < 2 ^ (KK M + 1) :=
      lt_of_mul_lt_mul_right (lt_of_lt_of_le h1 h1') (Nat.zero_le _)
    have h3 : 3 ^ (JJ M + 1) < 3 ^ κ := by
      calc 3 ^ (JJ M + 1) = 3 * 3 ^ JJ M := by ring
        _ < 3 * 2 ^ (KK M + 1) := by omega
        _ ≤ 2 ^ (KK M + 3) := by rw [pow_succ, pow_succ, pow_succ]; omega
        _ ≤ 2 ^ K := Nat.pow_le_pow_right (by norm_num) (by omega)
        _ < 3 ^ κ := hκ2
    exact (Nat.pow_lt_pow_iff_right (by norm_num)).1 h3
  have hJκ' : ∀ i ≤ M, JJ i + 1 < κ := fun i hi =>
    lt_of_le_of_lt (by have := hJmono i M hi; omega) hJκ
  have hDK : Den * K * 3 ^ κ < 3 ^ (2 * κ + 1) := by
    have h1 : Den * K ≤ K ^ 2 := by rw [sq]; apply Nat.mul_le_mul_right; omega
    have h2 : K ^ 2 ≤ 2 ^ K := sq_le_two_pow K (by omega)
    calc Den * K * 3 ^ κ ≤ 3 ^ κ * 3 ^ κ := Nat.mul_le_mul_right _ (by omega)
      _ < 3 ^ κ * 3 ^ κ * 3 := by have : 0 < 3 ^ κ * 3 ^ κ := by positivity
                                  omega
      _ = 3 ^ (2 * κ + 1) := by ring
  -- CRT base point
  have hcop : Nat.Coprime (2 ^ K) (3 ^ rL) := Nat.Coprime.pow _ _ (by norm_num)
  obtain ⟨⟨β', hβ'1, hβ'2⟩, hβ'eq⟩ : ∃ x : {x // x ≡ β [MOD 2 ^ K] ∧ x ≡ Uval [MOD 3 ^ rL]},
      x = Nat.chineseRemainder hcop β Uval := ⟨_, rfl⟩
  have hβ'lt : β' < 2 ^ K * 3 ^ rL := by
    have := Nat.chineseRemainder_lt_mul hcop β Uval (by positivity) (by positivity)
    rw [← hβ'eq] at this; exact this
  have hβ'dec : β' = β + 2 ^ K * (β' / 2 ^ K) := by
    have h1 : β' % 2 ^ K = β := by
      have := hβ'1; unfold Nat.ModEq at this; rw [this, Nat.mod_eq_of_lt hβlt]
    have := Nat.mod_add_div β' (2 ^ K); omega
  -- the free family
  obtain ⟨lam, hlam⟩ : ∃ lam, lam = κ := ⟨_, rfl⟩
  obtain ⟨L', hL'⟩ : ∃ L', L' = rL + 2 * κ + 2 := ⟨_, rfl⟩
  obtain ⟨mlo, hmlo⟩ : ∃ mlo, mlo = P * 3 ^ L' / (2 ^ K * 3 ^ rL) + 1 := ⟨_, rfl⟩
  obtain ⟨n0, hn0⟩ : ∃ n0 : ℕ → ℕ, n0 = fun m => β' + 2 ^ K * (3 ^ rL * (mlo + m)) :=
    ⟨_, rfl⟩
  have hβ'f : Follows β' full := by
    rw [hβ'dec]; exact follows_add_pow full β _ K (by rw [hflen]) hβf
  have hn0f : ∀ m, Follows (n0 m) full := by
    intro m
    have : n0 m = β + 2 ^ K * (β' / 2 ^ K + 3 ^ rL * (mlo + m)) := by
      rw [hn0]; dsimp only; conv_lhs => rw [hβ'dec]
      ring
    rw [this]; exact follows_add_pow full β _ K (by rw [hflen]) hβf
  have hn0lo : ∀ m, P * 3 ^ L' < n0 m := by
    intro m
    have h1 : P * 3 ^ L' < 2 ^ K * 3 ^ rL * mlo := by
      rw [hmlo]; exact Nat.lt_mul_div_succ _ (by positivity)
    have h2 : 2 ^ K * 3 ^ rL * mlo ≤ n0 m := by
      rw [hn0]; dsimp only
      have : 2 ^ K * (3 ^ rL * (mlo + m)) = 2 ^ K * 3 ^ rL * mlo + 2 ^ K * 3 ^ rL * m := by ring
      omega
    omega
  have hL'e : 3 ^ (L' - 1) = 3 ^ κ * 3 ^ rL * 3 ^ lam * 3 := by
    rw [hL', hlam, show rL + 2 * κ + 2 - 1 = κ + rL + κ + 1 by omega]; ring
  have hn0hi : ∀ m < 3 ^ lam, n0 m ≤ P * 3 ^ L' + 3 ^ (L' - 1) := by
    intro m hm
    obtain ⟨X, hX⟩ : ∃ X, X = 2 ^ K * 3 ^ rL := ⟨_, rfl⟩
    have hq : X * (P * 3 ^ L' / X) ≤ P * 3 ^ L' := Nat.mul_div_le _ _
    have hK' : X * 3 ^ lam * 3 ≤ 3 ^ (L' - 1) := by
      rw [hL'e, hX]
      have := hκ2.le
      calc 2 ^ K * 3 ^ rL * 3 ^ lam * 3 = 2 ^ K * (3 ^ rL * 3 ^ lam * 3) := by ring
        _ ≤ 3 ^ κ * (3 ^ rL * 3 ^ lam * 3) := Nat.mul_le_mul_right _ this
        _ = _ := by ring
    have e : n0 m = β' + X * (P * 3 ^ L' / X) + X * (1 + m) := by
      rw [hn0, hX]; dsimp only; rw [hmlo]; ring
    have h5 : X * (1 + m) ≤ X * 3 ^ lam := Nat.mul_le_mul_left _ (by omega)
    have h6 : X ≤ X * 3 ^ lam := Nat.le_mul_of_pos_right _ (by positivity)
    have h7 : β' < X := by rw [hX]; exact hβ'lt
    rw [e]; omega
  -- endpoint facts
  have hKiK : ∀ i ≤ M, KK i ≤ K := fun i hi => by have := hKmono i M hi; omega
  have hoddn : ∀ m, ∀ i ≤ M, oddSteps (n0 m) (KK i) = JJ i := fun m i hi => by
    rw [((hfol (n0 m) (hn0f m)).1 i hi).2, ← ha, hodd]
  have hnn : ∀ m, ∀ i ≤ M, collatzT^[KK i] (n0 m) =
      collatzT^[KK i] β' + 3 ^ (JJ i + rL) * (2 ^ (K - KK i) * (mlo + m)) := by
    intro m i hi
    have h1 := iterate_add_pow β' (3 ^ rL * (mlo + m)) K (KK i) (hKiK i hi)
    have h2 : oddSteps β' (KK i) = JJ i := by rw [((hfol β' hβ'f).1 i hi).2, ← ha, hodd]
    have e : n0 m = β' + 2 ^ K * (3 ^ rL * (mlo + m)) := by rw [hn0]
    rw [e, h1, h2]; ring
  have hX : ∀ m, ∀ i ≤ M, collatzT^[KK i] (n0 m) / 3 ^ (JJ i + rL) =
      (collatzT^[KK i] β' / 3 ^ (JJ i + rL) + 2 ^ (K - KK i) * mlo) + 2 ^ (K - KK i) * m := by
    intro m i hi
    rw [hnn m i hi, Nat.add_mul_div_left _ _ (by positivity)]; ring
  -- tail congruences
  have htail1 : ∀ m, ∀ i < M, 3 ^ jj i ∣ 2 ^ h * collatzT^[KK (i + 1)] (n0 m) + 1 := by
    intro m i hi
    obtain ⟨y, hy, h1, h2⟩ := (hfol (n0 m) (hn0f m)).2 i hi
    have e1 := follows_odd_run y (jj i) h1
    have e2 := follows_even_run _ h h2
    rw [hy, e2]
    have : 3 ^ jj i ∣ 2 ^ jj i * (collatzT^[jj i] y + 1) := ⟨y + 1, e1⟩
    exact (Nat.Coprime.pow _ _ (by norm_num : Nat.Coprime 3 2)).dvd_of_dvd_mul_left this
  have htail0 : ∀ m, 3 ^ rL ∣ 2 ^ h * n0 m + 1 := by
    intro m
    have h1 : n0 m ≡ Uval [MOD 3 ^ rL] := by
      have : n0 m = β' + 3 ^ rL * (2 ^ K * (mlo + m)) := by rw [hn0]; ring
      rw [this]
      exact (Nat.ModEq.add_right_cancel' 0 (by simpa using
        (Nat.add_mul_mod_self_left β' (3 ^ rL) (2 ^ K * (mlo + m))))).trans hβ'2
    have h2 : 2 ^ h * n0 m + 1 ≡ 2 ^ h * Uval + 1 [MOD 3 ^ rL] :=
      Nat.ModEq.add_right 1 (Nat.ModEq.mul_left _ h1)
    exact (Nat.modEq_zero_iff_dvd).1 (h2.trans ((Nat.modEq_zero_iff_dvd).2 hdivU))
  obtain ⟨tt, htt⟩ : ∃ tt : ℕ → ℕ, tt = fun i => if i = 0 then rL else jj (i - 1) := ⟨_, rfl⟩
  have htt0 : tt 0 = rL := by rw [htt]; simp
  have httS : ∀ i, tt (i + 1) = jj i := fun i => by rw [htt]; simp
  have htdiv : ∀ m, ∀ i ≤ M, 3 ^ tt i ∣ 2 ^ h * collatzT^[KK i] (n0 m) + 1 := by
    intro m i hi
    cases i with
    | zero => rw [htt0, hK0]; exact htail0 m
    | succ i => rw [httS]; exact htail1 m i (by omega)
  have htt_lo : ∀ i, rL ≤ tt i := by
    intro i; cases i with
    | zero => rw [htt0]
    | succ i => rw [httS]; have := hjs i; omega
  have htt_hi : ∀ i, tt i ≤ JJ i + rL := by
    intro i; cases i with
    | zero => rw [htt0, hJ0]; omega
    | succ i => rw [httS, hJs]; omega
  have hlowdig : ∀ m, ∀ i ≤ M, collatzT^[KK i] (n0 m) ≡ Uval [MOD 3 ^ rL] := by
    intro m i hi
    have h1 : 3 ^ rL ∣ 2 ^ h * collatzT^[KK i] (n0 m) + 1 :=
      (pow_dvd_pow 3 (htt_lo i)).trans (htdiv m i hi)
    have h2 : 2 ^ h * collatzT^[KK i] (n0 m) + 1 ≡ 2 ^ h * Uval + 1 [MOD 3 ^ rL] :=
      ((Nat.modEq_zero_iff_dvd).2 h1).trans ((Nat.modEq_zero_iff_dvd).2 hdivU).symm
    have h3 := Nat.ModEq.add_right_cancel' 1 h2
    exact Nat.ModEq.cancel_left_of_coprime (by
      rw [Nat.gcd_comm]; exact Nat.Coprime.pow _ _ (by norm_num)) h3
  have hunit : ∀ m, ∀ i ≤ M, ¬ 3 ∣ collatzT^[KK i] (n0 m) := by
    intro m i hi h3
    have h1 := Nat.ModEq.of_dvd (dvd_pow_self 3 (by omega : rL ≠ 0)) (hlowdig m i hi)
    apply hU3
    have := (Nat.modEq_zero_iff_dvd).2 h3
    exact (Nat.modEq_zero_iff_dvd).1 (h1.symm.trans this)
  -- sizes
  have hsize : ∀ m < 3 ^ lam, ∀ i ≤ M, n0 m ≤ collatzT^[KK i] (n0 m) ∧
      collatzT^[KK i] (n0 m) < 2 * n0 m ∧ P * 3 ^ L' ≤ collatzT^[KK i] (n0 m) ∧
      collatzT^[KK i] (n0 m) < (P + 1) * 3 ^ L' := by
    intro m hm i hi
    have hb := iterate_bounds (n0 m) (KK i)
    rw [hoddn m i hi] at hb
    apply endpoint_sizes (n0 m) _ (JJ i) (KK i) Den P L' hP1 hDen hb.1 hb.2 (hKJ i).1 (hKJ i).2
      (hn0lo m) (hn0hi m hm) (by omega)
    have h1 : 3 ^ JJ i ≤ 3 ^ κ := Nat.pow_le_pow_right (by norm_num) (by have := hJκ' i hi; omega)
    have h2 : KK i ≤ K := hKiK i hi
    have h3 : 3 ^ (2 * κ + 1) ≤ 3 ^ (L' - 1) := Nat.pow_le_pow_right (by norm_num) (by omega)
    calc Den * (3 ^ JJ i * KK i) ≤ Den * K * 3 ^ κ := by
          calc Den * (3 ^ JJ i * KK i) = Den * KK i * 3 ^ JJ i := by ring
            _ ≤ Den * K * 3 ^ κ := Nat.mul_le_mul (Nat.mul_le_mul_left _ h2) h1
      _ < 3 ^ (2 * κ + 1) := hDK
      _ ≤ _ := h3
  -- the ratio of length to scale
  obtain ⟨L, hL⟩ : ∃ L, L = L' + lp := ⟨_, rfl⟩
  have hLs : (L : ℝ) ≤ cL * s := by
    have h1 : κ ≤ K + 1 := by
      have : 3 ^ (κ - 1) ≤ 3 ^ K := hκ1.trans (Nat.pow_le_pow_left (by norm_num) K)
      have := (Nat.pow_le_pow_iff_right (by norm_num : 1 < 3)).1 this
      omega
    have h2 : KK M ≤ 2 * JJ M := by
      have : 2 ^ KK M ≤ 2 ^ (2 * JJ M) := by
        calc 2 ^ KK M ≤ 3 ^ JJ M := (hKJ M).1
          _ ≤ 4 ^ JJ M := Nat.pow_le_pow_left (by norm_num) _
          _ = 2 ^ (2 * JJ M) := by rw [pow_mul]; norm_num
      exact (Nat.pow_le_pow_iff_right (by norm_num)).1 this
    have h3 := hJgrow M
    have h4 : s ≤ (R + 3) ^ M * s := Nat.le_mul_of_pos_left _ (Nat.one_le_pow _ _ (by omega))
    have h5 : L ≤ 5 * ((R + 3) ^ M * s) := by rw [hL, hL']; omega
    have : (L : ℝ) ≤ ((5 * ((R + 3) ^ M * s) : ℕ) : ℝ) := by exact_mod_cast h5
    rw [hcL]; push_cast at this ⊢; linarith
  -- head deviations and a good parameter
  obtain ⟨HD, hHD⟩ : ∃ HD : ℕ × Fin r → ℕ → ℝ, HD = fun j m =>
      ∑ b ∈ range (lam / ℓ), dev (W j.2) (C j.2) (μ j.2) (rd (W j.2).msbFirst
        (tdig ℓ (collatzT^[KK j.1] (n0 m) / 3 ^ (JJ j.1 + rL) / 3 ^ (b * ℓ)))) +
      ∑ b ∈ range ((κ - 1 - JJ j.1) / ℓ), dev (W j.2) (C j.2) (μ j.2) (rd (W j.2).msbFirst
        (tdig ℓ (collatzT^[KK j.1] (n0 m) / 3 ^ (JJ j.1 + rL) / 3 ^ lam / 3 ^ (b * ℓ)))) :=
    ⟨_, rfl⟩
  have hHD0 : ∀ j m, 0 ≤ HD j m := by
    intro j m; rw [hHD]
    exact add_nonneg (Finset.sum_nonneg fun _ _ => dev_nonneg _ _ _ _)
      (Finset.sum_nonneg fun _ _ => dev_nonneg _ _ _ _)
  have hHDsum : ∀ j ∈ (range (M + 1)) ×ˢ (univ : Finset (Fin r)),
      ∑ m ∈ range (3 ^ lam), HD j m ≤ 7 * L * ε' * 3 ^ lam := by
    rintro ⟨i, ρ⟩ hj
    have hi : i ≤ M := by
      have := (Finset.mem_product.1 hj).1; rw [Finset.mem_range] at this; omega
    obtain ⟨γ, hγ⟩ : ∃ γ, γ = collatzT^[KK i] β' / 3 ^ (JJ i + rL) + 2 ^ (K - KK i) * mlo :=
      ⟨_, rfl⟩
    have hrw : ∀ m, collatzT^[KK i] (n0 m) / 3 ^ (JJ i + rL) = γ + 2 ^ (K - KK i) * m := by
      intro m; rw [hX m i hi, hγ]
    have hNe : 3 ^ (κ - 1 - JJ i) ≤ 2 ^ (K - KK i) := by
      have e1 : 3 ^ (κ - 1 - JJ i) * 3 ^ JJ i = 3 ^ (κ - 1) := by
        rw [← pow_add]; congr 1; have := hJκ' i hi; omega
      have e2 : 2 ^ (K - KK i) * 2 ^ KK i = 2 ^ K := by
        rw [← pow_add]; congr 1; have := hKiK i hi; omega
      have : 3 ^ (κ - 1 - JJ i) * 3 ^ JJ i ≤ 2 ^ (K - KK i) * 3 ^ JJ i := by
        rw [e1]
        calc 3 ^ (κ - 1) ≤ 2 ^ K := hκ1
          _ = 2 ^ (K - KK i) * 2 ^ KK i := e2.symm
          _ ≤ 2 ^ (K - KK i) * 3 ^ JJ i := Nat.mul_le_mul_left _ (hKJ i).1
      exact Nat.le_of_mul_le_mul_right this (by positivity)
    have hNl : 2 ^ (K - KK i) ≤ 3 ^ lam := by
      rw [hlam]; exact le_trans (Nat.pow_le_pow_right (by norm_num) (by omega)) hκ2.le
    have hs := head_sum (2 ^ (K - KK i)) γ lam (κ - 1 - JJ i) ℓ
      (Nat.Coprime.pow_left _ (by norm_num)) (Nat.one_le_two_pow) hNl hNe
      (fun u => dev (W ρ) (C ρ) (μ ρ) (rd (W ρ).msbFirst u)) (fun u => dev_nonneg _ _ _ _)
      ε' hε'pos.le (hwsum ρ)
    have hle : ((lam + (κ - 1 - JJ i) : ℕ) : ℝ) ≤ L := by
      have : lam + (κ - 1 - JJ i) ≤ L := by rw [hL, hL', hlam]; omega
      exact_mod_cast this
    calc ∑ m ∈ range (3 ^ lam), HD (i, ρ) m
        = ∑ m ∈ range (3 ^ lam),
            (∑ b ∈ range (lam / ℓ), dev (W ρ) (C ρ) (μ ρ) (rd (W ρ).msbFirst
              (tdig ℓ ((γ + 2 ^ (K - KK i) * m) / 3 ^ (b * ℓ)))) +
            ∑ b ∈ range ((κ - 1 - JJ i) / ℓ), dev (W ρ) (C ρ) (μ ρ) (rd (W ρ).msbFirst
              (tdig ℓ ((γ + 2 ^ (K - KK i) * m) / 3 ^ (lam + b * ℓ))))) := by
          apply Finset.sum_congr rfl; intro m _
          rw [hHD]; dsimp only
          rw [hrw m]
          congr 1
          apply Finset.sum_congr rfl; intro b _
          rw [Nat.div_div_eq_div_mul, ← pow_add]
      _ ≤ 7 * ((lam + (κ - 1 - JJ i) : ℕ) : ℝ) * ε' * 3 ^ lam := hs
      _ ≤ 7 * L * ε' * 3 ^ lam := by gcongr
  have hτ : 0 < η / 8 * s := by
    have : (0:ℝ) < s := by have : 4 ≤ s := by omega
                           exact_mod_cast (by omega : 0 < s)
    positivity
  have hcardB : (((range (M + 1)) ×ˢ (univ : Finset (Fin r))).card : ℝ) *
      (7 * L * ε' * 3 ^ lam) < η / 8 * s * 3 ^ lam := by
    rw [Finset.card_product, card_range, Finset.card_univ, Fintype.card_fin]
    have hε'e : ε' * (64 * (M + 1) * (r + 1) * cL * Ctot) = η := by
      rw [hε']; field_simp
    have hspos : (0:ℝ) < s := by have : 0 < s := by omega
                                 exact_mod_cast this
    have h3 : (0:ℝ) < 3 ^ lam := by positivity
    have hr : (r : ℝ) ≤ r + 1 := by linarith
    have hL0 : (0:ℝ) ≤ L := by positivity
    calc (((M + 1) * r : ℕ) : ℝ) * (7 * L * ε' * 3 ^ lam)
        = 7 * ((M + 1 : ℝ) * r * L * ε') * 3 ^ lam := by push_cast; ring
      _ ≤ 7 * ((M + 1 : ℝ) * (r + 1) * (cL * s) * ε' * Ctot) * 3 ^ lam := by
          have hcs0 : (0:ℝ) ≤ cL * s := by have := hcL1; positivity
          have hA : (r : ℝ) * L ≤ (r + 1) * (cL * s) := mul_le_mul hr hLs hL0 (by positivity)
          have hB : (r + 1 : ℝ) * (cL * s) ≤ (r + 1) * (cL * s) * Ctot :=
            le_mul_of_one_le_right (by positivity) hCt1
          have hM0 : (0:ℝ) ≤ (M + 1 : ℝ) * ε' := by positivity
          have := mul_le_mul_of_nonneg_left (hA.trans hB) hM0
          have e1 : (M + 1 : ℝ) * r * L * ε' = (M + 1) * ε' * (r * L) := by ring
          have e2 : (M + 1 : ℝ) * (r + 1) * (cL * s) * ε' * Ctot =
              (M + 1) * ε' * ((r + 1) * (cL * s) * Ctot) := by ring
          rw [e1, e2]; gcongr
      _ = 7 * s / 64 * (ε' * (64 * (M + 1) * (r + 1) * cL * Ctot)) * 3 ^ lam := by ring
      _ = 7 * s / 64 * η * 3 ^ lam := by rw [hε'e]
      _ < η / 8 * s * 3 ^ lam := by nlinarith
  obtain ⟨m, hm, hgood⟩ := exists_good (3 ^ lam) _ HD hHD0 _ _ hτ hHDsum (by push_cast; exact hcardB)
  have hm' : m < 3 ^ lam := hm
  have hε'η : 6 * ε' ≤ η / 2 := by
    have a1 : (1:ℝ) ≤ (M:ℝ) + 1 := by have : (0:ℝ) ≤ M := Nat.cast_nonneg M; linarith
    have a2 : (1:ℝ) ≤ (r:ℝ) + 1 := by have : (0:ℝ) ≤ r := Nat.cast_nonneg r; linarith
    have hX : (64:ℝ) ≤ 64 * (M + 1) * (r + 1) * cL * Ctot := by
      calc (64:ℝ) = 64 * 1 * 1 * 1 * 1 := by norm_num
        _ ≤ 64 * (M + 1) * (r + 1) * cL * Ctot := by gcongr
    have : ε' ≤ η / 64 := by
      rw [hε']; exact div_le_div_of_nonneg_left hηpos.le (by norm_num) hX
    linarith
  -- endpoint deviations
  obtain ⟨base, hbase⟩ : ∃ base : Fin r → ℝ, base = fun ρ => (W ρ).initWt +
      runCost (W ρ) (W ρ).start (if (W ρ).msbFirst then eM else eL) +
      μ ρ * ((L : ℝ) - ((if (W ρ).msbFirst then lp else rL : ℕ) : ℝ)) := ⟨_, rfl⟩
  have hE : ∀ i ≤ M, ∀ ρ, |readout (W ρ) (collatzT^[KK i] (n0 m)) - base ρ| ≤
      η * (tt i + s) := by
    intro i hi ρ
    have hsz := hsize m hm' i hi
    have hJi := hJκ' i hi
    have hLe : JJ i + rL + lam + (κ - 1 - JJ i) + 3 + lp = L := by rw [hL, hL', hlam]; omega
    have hLe' : JJ i + rL + lam + (κ - 1 - JJ i) + 3 = L' := by rw [hL', hlam]; omega
    have hn1 : 3 ^ (JJ i + rL + lam + (κ - 1 - JJ i) + 3 + lp - 1) ≤
        collatzT^[KK i] (n0 m) := by
      rw [hLe, hL, show L' + lp - 1 = (lp - 1) + L' by omega, pow_add]
      exact le_trans (Nat.mul_le_mul_right _ hPge) hsz.2.2.1
    have hn2 : collatzT^[KK i] (n0 m) < 3 ^ (JJ i + rL + lam + (κ - 1 - JJ i) + 3 + lp) := by
      rw [hLe, hL, pow_add, mul_comm (3 ^ L')]
      exact lt_of_lt_of_le hsz.2.2.2 (Nat.mul_le_mul_right _ hPlt)
    have heL' : tdig rL (collatzT^[KK i] (n0 m)) = eL := by
      rw [tdig_eq_of_mod (hlowdig m i hi), hUt]
    have heM' : tdig lp (collatzT^[KK i] (n0 m) / 3 ^ (JJ i + rL + lam + (κ - 1 - JJ i) + 3)) =
        eM.reverse := by
      rw [hLe', Nat.div_eq_of_lt_le hsz.2.2.1 hsz.2.2.2, hPt]
    have hb := endpoint_bound (W ρ) (hC ρ).2.1 (μ ρ) (Fb ρ) (Bw ρ) (hFb ρ) (hBw ρ) eL eM
      (collatzT^[KK i] (n0 m)) rL (tt i) (JJ i + rL) lam (κ - 1 - JJ i) lp ℓ hℓ1 (htt_lo i)
      (htt_hi i) hn1 hn2 heL' heM' (hCent ρ)
    rw [hLe] at hb
    -- the tail
    obtain ⟨nb, hnbd⟩ : ∃ nb, nb = (tt i - rL) / ℓ := ⟨_, rfl⟩
    rw [← hnbd] at hb
    have hnb : rL + nb * ℓ ≤ tt i := by
      have := Nat.div_mul_le_self (tt i - rL) ℓ; have := htt_lo i; rw [hnbd]; omega
    have htl := tail_sum h ℓ rL nb (collatzT^[KK i] (n0 m)) hh4 hℓodd hℓh
      ((pow_dvd_pow 3 hnb).trans (htdiv m i hi))
      (fun u => dev (W ρ) (C ρ) (μ ρ) (rd (W ρ).msbFirst u)) (fun u => dev_nonneg _ _ _ _)
      ε' hε'pos.le (hwsum ρ)
    have htl' : ∑ b ∈ range nb, dev (W ρ) (C ρ) (μ ρ) (rd (W ρ).msbFirst
        (tdig ℓ (collatzT^[KK i] (n0 m) / 3 ^ rL / 3 ^ (b * ℓ)))) ≤
        6 * ε' * (nb * ℓ : ℕ) + 6 * 2 ^ (h - 2) * ε' * ℓ := by
      calc _ = ∑ b ∈ range nb, dev (W ρ) (C ρ) (μ ρ) (rd (W ρ).msbFirst
            (tdig ℓ (collatzT^[KK i] (n0 m) / 3 ^ (rL + b * ℓ)))) := by
            apply Finset.sum_congr rfl; intro b _; rw [Nat.div_div_eq_div_mul, ← pow_add]
        _ ≤ _ := htl
    have hnbt : ((nb * ℓ : ℕ) : ℝ) ≤ tt i := by exact_mod_cast (by omega : nb * ℓ ≤ tt i)
    -- the head
    have hhd := hgood (i, ρ) (Finset.mem_product.2 ⟨Finset.mem_range.2 (by omega),
      Finset.mem_univ _⟩)
    rw [hHD] at hhd; dsimp only at hhd
    -- older digits
    have hcJ : ((C ρ).card : ℝ) * (Bw ρ + |μ ρ|) ≤ Ctot := (hCt ρ).1
    have hcJ0' : (0 : ℝ) ≤ ((C ρ).card : ℝ) * (Bw ρ + |μ ρ|) := hcJ0 ρ
    have hold : ((C ρ).card : ℝ) * (Bw ρ + |μ ρ|) * ((JJ i + rL - tt i : ℕ) : ℝ) ≤
        η / 2 * tt i := by
      cases i with
      | zero =>
        rw [htt0, hJ0]; simp only [zero_add, Nat.sub_self, Nat.cast_zero, mul_zero]
        positivity
      | succ i =>
        rw [httS, hJs]
        have hsa : JJ i + a + jj i + rL - jj i ≤ JJ i + s := by omega
        have h1 : ((JJ i + a + jj i + rL - jj i : ℕ) : ℝ) ≤ JJ i + s := by
          exact_mod_cast hsa
        have h2 : ((R * (JJ i + s) : ℕ) : ℝ) ≤ jj i := by exact_mod_cast (hjb i).1
        push_cast at h2
        have h3 : (0 : ℝ) ≤ JJ i + s := by positivity
        calc ((C ρ).card : ℝ) * (Bw ρ + |μ ρ|) * ((JJ i + a + jj i + rL - jj i : ℕ) : ℝ)
            ≤ Ctot * (JJ i + s) := mul_le_mul hcJ h1 (Nat.cast_nonneg _) (by linarith)
          _ ≤ η / 2 * R * (JJ i + s) := by nlinarith
          _ ≤ η / 2 * jj i := by nlinarith
    -- constants
    have hconst : Fb ρ + ((C ρ).card : ℝ) * (Bw ρ + |μ ρ|) * (3 * ℓ + 3 + rL + lp) +
        6 * 2 ^ (h - 2) * ε' * ℓ ≤ η / 8 * s := by
      have hF := (hCt ρ).2
      have hX0 : (0 : ℝ) ≤ 3 * ℓ + 3 + rL + lp := by positivity
      have : ((C ρ).card : ℝ) * (Bw ρ + |μ ρ|) * (3 * ℓ + 3 + rL + lp) ≤
          Ctot * (3 * ℓ + 3 + rL + lp) := mul_le_mul_of_nonneg_right hcJ hX0
      have hKc' : Kc = Ctot * (1 + 3 * ℓ + 3 + rL + lp) + 6 * 2 ^ (h - 2) * ε' * ℓ := hKc
      nlinarith
    have he : ((C ρ).card : ℝ) * (Bw ρ + |μ ρ|) *
        (((JJ i + rL - tt i : ℕ) : ℝ) + 3 * ℓ + 3 + rL + lp) =
        ((C ρ).card : ℝ) * (Bw ρ + |μ ρ|) * ((JJ i + rL - tt i : ℕ) : ℝ) +
        ((C ρ).card : ℝ) * (Bw ρ + |μ ρ|) * (3 * ℓ + 3 + rL + lp) := by ring
    rw [he] at hb
    have hbase' : base ρ = (W ρ).initWt +
        runCost (W ρ) (W ρ).start (if (W ρ).msbFirst then eM else eL) +
        μ ρ * ((L : ℝ) - ((if (W ρ).msbFirst then lp else rL : ℕ) : ℝ)) := by rw [hbase]
    rw [hbase']
    have h6 : 6 * ε' * ((nb * ℓ : ℕ) : ℝ) ≤ η / 2 * tt i := by
      have : (0:ℝ) ≤ ((nb * ℓ : ℕ) : ℝ) := Nat.cast_nonneg _
      have : (0:ℝ) ≤ (tt i : ℝ) := Nat.cast_nonneg _
      nlinarith
    linarith
  -- pigeonhole on the finite data
  have hn0pos : 0 < n0 m := lt_of_le_of_lt (Nat.zero_le _) (hn0lo m)
  obtain ⟨B0, hB0⟩ : ∃ B0, B0 = Nat.log 2 (n0 m) := ⟨_, rfl⟩
  obtain ⟨Fp, hFp⟩ : ∃ Fp : ℕ → α × ℕ, Fp = fun i =>
      (q (collatzT^[KK i] (n0 m)), (Nat.digits 2 (collatzT^[KK i] (n0 m))).length) := ⟨_, rfl⟩
  have hmaps : Set.MapsTo Fp (range (M + 1) : Set ℕ)
      ((hq.toFinset ×ˢ ({B0 + 1, B0 + 2} : Finset ℕ) : Finset (α × ℕ)) : Set (α × ℕ)) := by
    intro i hi
    have hi' : i ≤ M := by
      have := Finset.mem_coe.1 hi; rw [Finset.mem_range] at this; omega
    have hsz := hsize m hm' i hi'
    have hpos : 0 < collatzT^[KK i] (n0 m) := lt_of_lt_of_le hn0pos hsz.1
    rw [Finset.mem_coe, Finset.mem_product, hFp]
    refine ⟨?_, ?_⟩
    · dsimp only
      rw [Set.Finite.mem_toFinset]; exact Set.mem_image_of_mem q ⟨hpos, hunit m i hi'⟩
    · dsimp only
      rw [Nat.length_digits 2 _ (by norm_num) hpos.ne', Finset.mem_insert, Finset.mem_singleton]
      have h1 := Nat.log_mono_right (b := 2) hsz.1
      have h2 : Nat.log 2 (collatzT^[KK i] (n0 m)) ≤ Nat.log 2 (n0 m * 2) :=
        Nat.log_mono_right (by omega)
      rw [Nat.log_mul_base (by norm_num) hn0pos.ne'] at h2
      omega
  have hcardP : (hq.toFinset ×ˢ ({B0 + 1, B0 + 2} : Finset ℕ)).card < (range (M + 1)).card := by
    rw [Finset.card_product, card_range, ← hQ]
    have := Finset.card_le_two (a := B0 + 1) (b := B0 + 2)
    have : Q * ({B0 + 1, B0 + 2} : Finset ℕ).card ≤ Q * 2 := Nat.mul_le_mul_left _ this
    omega
  obtain ⟨i1, hi1, i2, hi2, hne, heq⟩ := Finset.exists_ne_map_eq_of_card_lt_of_maps_to hcardP hmaps
  rw [Finset.mem_range] at hi1 hi2
  obtain ⟨a0, b0, hab, hb0M, heqab⟩ : ∃ a0 b0, a0 < b0 ∧ b0 ≤ M ∧ Fp a0 = Fp b0 := by
    rcases Nat.lt_or_gt_of_ne hne with h12 | h12
    · exact ⟨i1, i2, h12, by omega, heq⟩
    · exact ⟨i2, i1, h12, by omega, heq.symm⟩
  rw [hFp] at heqab
  simp only [Prod.mk.injEq] at heqab
  have hKab : KK a0 < KK b0 := lt_of_lt_of_le
    (by have := hgap a0; have := hjs a0; omega) (hKmono (a0 + 1) b0 hab)
  have hiter : collatzT^[KK b0 - KK a0] (collatzT^[KK a0] (n0 m)) = collatzT^[KK b0] (n0 m) := by
    rw [← Function.iterate_add_apply, Nat.sub_add_cancel hKab.le]
  have hmod : ∀ i ≤ M, (2 : ℤ) ^ d ∣ ((collatzT^[KK i] (n0 m) : ℕ) : ℤ) - cs := fun i hi =>
    dvd_of_follows_parityWord cs d _ (by rw [← hwl]; exact ((hfol (n0 m) (hn0f m)).1 i hi).1)
  have hu0 : ¬ 3 ∣ n0 m := by
    have h0 := hunit m 0 (by omega); rw [hK0] at h0; simpa using h0
  refine ⟨collatzT^[KK a0] (n0 m), KK b0 - KK a0, by omega, ?_, ?_, ?_⟩
  · intro e he
    rw [← Function.iterate_add_apply]
    have heK : e + KK a0 < K := by have := hKiK b0 hb0M; omega
    have hgt := le_two_pow_mul_iterate (n0 m) (e + KK a0)
    have h3 : 2 ^ (e + KK a0) < n0 m := by
      calc 2 ^ (e + KK a0) < 2 ^ K := Nat.pow_lt_pow_right (by norm_num) heK
        _ < 3 ^ κ := hκ2
        _ ≤ 3 ^ L' := Nat.pow_le_pow_right (by norm_num) (by omega)
        _ ≤ P * 3 ^ L' := Nat.le_mul_of_pos_left _ hP1
        _ < n0 m := hn0lo m
    have hgt1 : 1 < collatzT^[e + KK a0] (n0 m) := by
      by_contra hc
      push Not at hc
      have : 2 ^ (e + KK a0) * collatzT^[e + KK a0] (n0 m) ≤ 2 ^ (e + KK a0) * 1 :=
        Nat.mul_le_mul_left _ hc
      omega
    exact ⟨hgt1, show 0 < _ ∧ _ from ⟨by omega, not_three_dvd_iterate hu0 _⟩⟩
  · rw [hiter]
    simp only [features, Prod.mk.injEq]
    refine ⟨heqab.1, heqab.2, funext fun j => ?_⟩
    exact valuation_eq_of_cong d cs _ _ (p j) (hmod a0 (by omega)) (hmod b0 hb0M) (hcsp j)
  · intro ρ
    rw [hiter]
    have h1 := hE a0 (by omega) ρ
    have h2 := hE b0 hb0M ρ
    obtain ⟨b', rfl⟩ : ∃ b', b0 = b' + 1 := ⟨b0 - 1, by omega⟩
    have hgb := hgap b'
    have hKa : KK a0 ≤ KK b' := hKmono a0 b' (by omega)
    have htb : tt (b' + 1) ≤ KK (b' + 1) - KK a0 := by rw [httS]; omega
    have hsb : s ≤ KK (b' + 1) - KK a0 := by have := hjs b'; omega
    have hta : tt a0 ≤ KK (b' + 1) - KK a0 := by
      cases a0 with
      | zero => rw [htt0]; omega
      | succ a' =>
        rw [httS]
        have h4 : jj a' ≤ JJ (a' + 1) := by rw [hJs]; omega
        have h5 := hJmono (a' + 1) b' (by omega)
        have h6 := (hjb b').1
        have h7 : JJ b' ≤ R * (JJ b' + s) := by nlinarith
        omega
    have hD : ((tt a0 : ℕ) : ℝ) + s + (tt (b' + 1) + s) ≤ 4 * ((KK (b' + 1) - KK a0 : ℕ) : ℝ) := by
      have : tt a0 + s + (tt (b' + 1) + s) ≤ 4 * (KK (b' + 1) - KK a0) := by omega
      exact_mod_cast this
    calc |readout (W ρ) (collatzT^[KK a0] (n0 m)) - readout (W ρ) (collatzT^[KK (b' + 1)] (n0 m))|
        ≤ |readout (W ρ) (collatzT^[KK a0] (n0 m)) - base ρ| +
          |readout (W ρ) (collatzT^[KK (b' + 1)] (n0 m)) - base ρ| := by
          rw [abs_sub_comm (readout (W ρ) (collatzT^[KK (b' + 1)] (n0 m)))]
          exact abs_sub_le _ _ _
      _ ≤ η * (tt a0 + s) + η * (tt (b' + 1) + s) := add_le_add h1 h2
      _ ≤ ε0 * ((KK (b' + 1) - KK a0 : ℕ) : ℝ) := by rw [hη]; nlinarith

end Collatz.L9886

namespace Collatz.L9886

theorem barrier_holds : barrier := by
  intro α q hq k p _hp r W Psi Λ hLip ⟨δ, hδ, hpay⟩
  obtain ⟨Λ', hΛ'⟩ : ∃ Λ', Λ' = max Λ 1 := ⟨_, rfl⟩
  have hΛ'pos : 0 < Λ' := by rw [hΛ']; exact lt_of_lt_of_le one_pos (le_max_right _ _)
  obtain ⟨x, D, hD, hit, hf, hW⟩ := construct q hq p W (δ / (2 * Λ')) (by positivity)
  have h1 := pay_telescope (fun n => Psi (features q p n) (fun i => readout (W i) n)) δ
    (fun n hn h1 => hpay n hn h1) D x hit
  have hnorm : ‖(fun i => readout (W i) x) - (fun i => readout (W i) (collatzT^[D] x))‖ ≤
      δ / (2 * Λ') * D := by
    apply (pi_norm_le_iff_of_nonneg (by positivity)).2
    intro i
    rw [Pi.sub_apply, Real.norm_eq_abs]
    exact hW i
  have h2 : Psi (features q p x) (fun i => readout (W i) x) -
      Psi (features q p (collatzT^[D] x)) (fun i => readout (W i) (collatzT^[D] x)) ≤
      Λ' * (δ / (2 * Λ') * D) := by
    have hL := hLip (features q p x) (fun i => readout (W i) x)
      (fun i => readout (W i) (collatzT^[D] x))
    rw [← hf]
    calc _ ≤ |Psi (features q p x) (fun i => readout (W i) x) -
          Psi (features q p x) (fun i => readout (W i) (collatzT^[D] x))| := le_abs_self _
      _ ≤ Λ * ‖(fun i => readout (W i) x) - (fun i => readout (W i) (collatzT^[D] x))‖ := hL
      _ ≤ Λ' * ‖(fun i => readout (W i) x) - (fun i => readout (W i) (collatzT^[D] x))‖ :=
          mul_le_mul_of_nonneg_right (by rw [hΛ']; exact le_max_left _ _) (norm_nonneg _)
      _ ≤ Λ' * (δ / (2 * Λ') * D) := mul_le_mul_of_nonneg_left hnorm hΛ'pos.le
  have he : Λ' * (δ / (2 * Λ') * D) = δ * D / 2 := by field_simp
  have hDpos : (0:ℝ) < D := by exact_mod_cast hD
  nlinarith

theorem latticeRank_holds : latticeRank := by
  intro α q hq k p hp r W Psi Λ hLip c hc hlat hdec
  apply barrier_holds α q hq k p hp r W Psi Λ hLip
  refine ⟨c, hc, fun n hn h1 => ?_⟩
  have h := hdec n hn h1
  obtain ⟨z1, hz1⟩ := hlat (features q p n) (fun i => readout (W i) n)
  obtain ⟨z2, hz2⟩ := hlat (features q p (collatzT n)) (fun i => readout (W i) (collatzT n))
  rw [hz1, hz2] at h ⊢
  have hlt : z2 < z1 := by
    by_contra hh
    push Not at hh
    have : (z1 : ℝ) ≤ z2 := by exact_mod_cast hh
    nlinarith
  have : (z2 : ℝ) + 1 ≤ z1 := by exact_mod_cast hlt
  nlinarith

theorem claim : statement := ⟨barrier_holds, latticeRank_holds⟩

end Collatz.L9886
