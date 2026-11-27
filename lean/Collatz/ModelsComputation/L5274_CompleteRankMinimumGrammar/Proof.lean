/-
Collatz/ModelsComputation/L5274_CompleteRankMinimumGrammar/Proof.lean -- proof of
claim L5274.

Wiki claim: wiki/theory/models_computation/source_elimination/L5274_complete_rank_minimum_grammar
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Children: the listed children of a rank are exactly the ranks with an
  edge from it in the graph of claim L5273, and the even cost `c` of the
  card is that claim's `cost` of the child (`child_edge`, `mem_child_P`).
* Descendants: unfolding the recursion shows that `M d R` is the least
  rank `Q` with `P^k Q = R` for some `k` whose costs `∑_{j<k} cost (P^j Q)`
  total at most `d` (`M_le_of_descendant`, `exists_descendant`).
* Paths: the forward `T`-orbit of the head `Q - 1` of a rank reaches
  `Psi Q` after `Q`'s 2-adic valuation odd steps and then follows the
  first-return chain of `P`, with even steps adding the costs
  (`chain_path`, `visits_cost`); a `T`-path from an odd head is the same as
  a legal inverse word with the same number of E letters (`run_path`,
  `path_run`).
* Identity: both inequalities of `M d R = F_d (Psi R)` come from these
  lemmas and the attainment of claim L5268 at a canonical head
  (`identity_claim`).
* The orbit clause is the descendant bound and the child step; the
  universal clause reduces strictness to the first inverse head and
  induction on the rank (`universal_claim`).
-/
import Collatz.ModelsComputation.L5274_CompleteRankMinimumGrammar.Statement
import Collatz.ModelsComputation.L5268_CompleteEvenBudgetMinimum.Proof
import Collatz.ModelsComputation.L5273_FiberParentFirstReturn.Proof

namespace Collatz.L5274

open Collatz.L5272 (IsRank kappa kappa_decomp kappa_two_mul exists_two_pow_mul)
open Collatz.L5273 (P Psi cost sectionM evenSteps head Edge IsFirstReturn edge_B edge_sibling
  edge_parent exists_edge conj_of_edge Psi_kappa Psi_two_mul_kappa cost_eq head_two_pow_mul
  v2_two_pow_mul iterate_oddrun oddrun_odd isRank_P isRank_iterate_P Psi_injOn Psi_two isRank_two
  Psi_mem Psi_add_one T_even T_odd not_mem_of_odd)
open Collatz.L5268 (minHead reach)

/-! Children and costs -/

theorem cost_B {R Q : ℕ} (hR : IsRank R) (h3 : R % 3 = 2) (hQ : Q = kappa (2 * R - 1)) :
    cost Q = 1 := by
  have hQr := (edge_B hR h3 hQ).1
  have hev : R % 2 = 0 := Nat.even_iff.mp hR.2.1
  have hPsi : Psi Q = 2 * R - 2 := by
    rw [hQ, Psi_kappa (Collatz.L5272.two_mul_sub_one_odd hR.1)]
    omega
  have hc : (Psi Q + 1) % 4 = 3 := by rw [hPsi]; have := hR.1; omega
  rw [cost_eq hQr.1]
  simp [hc]

theorem cost_sibling {R j : ℕ} (hR : IsRank R) (hj : j < padicValNat 2 R) :
    cost (kappa (4 * head R j + 2)) = 2 := by
  have hQrank := (edge_parent (show Edge R (kappa (4 * head R j + 2)) from
    ⟨hR, Or.inr ⟨j, hj, rfl⟩⟩)).1
  obtain ⟨iR, wR, hi, hw, hw3, rfl⟩ := exists_two_pow_mul hR
  rw [v2_two_pow_mul hw] at hj
  rw [head_two_pow_mul hw] at hQrank ⊢
  obtain ⟨a, rfl⟩ := Nat.exists_eq_add_of_lt hj
  rw [show j + a + 1 - j = a + 1 by omega] at hQrank ⊢
  have hw0 : 0 < wR := by rcases hw with ⟨k, hk⟩; omega
  obtain ⟨A, hA⟩ : ∃ A, A = 2 ^ a * (3 ^ j * wR) := ⟨_, rfl⟩
  have hA0 : 0 < A := by rw [hA]; positivity
  have hX : 2 ^ (a + 1) * 3 ^ j * wR = 2 * A := by rw [hA]; ring
  have hN : 4 * (2 * A - 1) + 2 = 2 * (4 * A - 1) := by omega
  have hPsi : Psi (2 * kappa (4 * A - 1)) = 4 * (3 * A - 1) := by
    rw [Psi_two_mul_kappa (show Odd (4 * A - 1) from ⟨2 * A - 1, by omega⟩)]
    omega
  rw [hX, hN, kappa_two_mul] at hQrank ⊢
  rw [cost_eq hQrank.1, hPsi]
  have hc : (4 * (3 * A - 1) + 1) % 4 ≠ 3 := by omega
  simp

theorem cost_pos (Q : ℕ) : 0 < cost Q := by
  unfold cost
  split_ifs <;> norm_num

theorem child_edge {R Q : ℕ} {c : ℕ+} (hR : IsRank R) (h : (Q, c) ∈ child R) :
    Edge R Q ∧ (c : ℕ) = cost Q := by
  unfold child at h
  rw [Finset.mem_union] at h
  rcases h with h | h
  · split_ifs at h with h3
    · rw [Finset.mem_singleton, Prod.mk.injEq] at h
      obtain ⟨hQ, rfl⟩ := h
      exact ⟨⟨hR, Or.inl ⟨h3, hQ⟩⟩, (cost_B hR h3 hQ).symm⟩
    · simp at h
  · rw [Finset.mem_image] at h
    obtain ⟨j, hj, hjQ⟩ := h
    rw [Finset.mem_range] at hj
    rw [Prod.mk.injEq] at hjQ
    obtain ⟨hQ, rfl⟩ := hjQ
    have hform : kappa (2 ^ (padicValNat 2 R - j + 2) * 3 ^ j * oddPart R - 2) =
        kappa (4 * head R j + 2) := by
      have hpos : 0 < 2 ^ (padicValNat 2 R - j) * 3 ^ j * oddPart R := by
        have : 0 < oddPart R := by
          apply Nat.pos_of_ne_zero
          intro h0
          have := Collatz.two_pow_padicValNat_mul_oddPart R
          rw [h0] at this
          have := hR.1
          omega
        positivity
      rw [head, show 2 ^ (padicValNat 2 R - j + 2) * 3 ^ j * oddPart R =
        4 * (2 ^ (padicValNat 2 R - j) * 3 ^ j * oddPart R) by ring]
      congr 1
      omega
    rw [← hQ, hform]
    exact ⟨⟨hR, Or.inr ⟨j, hj, rfl⟩⟩, (cost_sibling hR hj).symm⟩

theorem mem_child_P {Q : ℕ} {c : ℕ+} (hQ : IsRank Q) (hcc : (c : ℕ) = cost Q) :
    (Q, c) ∈ child (P Q) := by
  obtain ⟨hR, hE⟩ := exists_edge hQ
  obtain ⟨-, hB | ⟨j, hj, hQe⟩⟩ := hE
  · have hc := cost_B hR hB.1 hB.2
    unfold child
    rw [Finset.mem_union]
    left
    simp only [hB.1, ↓reduceIte, Finset.mem_singleton, Prod.mk.injEq]
    refine ⟨hB.2, ?_⟩
    apply PNat.eq
    rw [hcc, hc]
    rfl
  · have hc : cost Q = 2 := by rw [hQe]; exact cost_sibling hR hj
    unfold child
    rw [Finset.mem_union]
    right
    rw [Finset.mem_image]
    refine ⟨j, Finset.mem_range.mpr hj, ?_⟩
    rw [Prod.mk.injEq]
    refine ⟨?_, ?_⟩
    · have hpos : 0 < 2 ^ (padicValNat 2 (P Q) - j) * 3 ^ j * oddPart (P Q) := by
        have : 0 < oddPart (P Q) := by
          apply Nat.pos_of_ne_zero
          intro h0
          have := Collatz.two_pow_padicValNat_mul_oddPart (P Q)
          rw [h0] at this
          have := hR.1
          omega
        positivity
      refine Eq.trans ?_ hQe.symm
      rw [head, show 2 ^ (padicValNat 2 (P Q) - j + 2) * 3 ^ j * oddPart (P Q) =
        4 * (2 ^ (padicValNat 2 (P Q) - j) * 3 ^ j * oddPart (P Q)) by ring]
      congr 1
      omega
    · apply PNat.eq
      rw [hcc, hc]
      rfl

/-! The recursion and descendants -/

theorem M_le_self (d R : ℕ) : M d R ≤ R := by
  rw [M]
  exact min_le_left _ _

theorem M_le_child {d R Q : ℕ} {c : ℕ+} (h : (Q, c) ∈ child R) (hc : (c : ℕ) ≤ d) :
    M d R ≤ M (d - c) Q := by
  rw [M]
  refine le_trans (min_le_right _ _) ?_
  refine le_trans (iInf₂_le (Q, c) h) ?_
  simp only
  simp only [hc, ↓reduceDIte]
  exact le_rfl

theorem M_le_child' {d e R Q : ℕ} {c : ℕ+} (h : (Q, c) ∈ child R) (hc : (c : ℕ) + e = d) :
    M d R ≤ M e Q := by
  have := M_le_child h (show (c : ℕ) ≤ d by omega)
  rwa [show d - (c : ℕ) = e by omega] at this

/-- A descendant of `R` within the even budget bounds `M d R`. -/
theorem M_le_of_descendant : ∀ (k Q R d : ℕ), IsRank Q → P^[k] Q = R →
    ∑ j ∈ Finset.range k, cost (P^[j] Q) ≤ d → M d R ≤ Q := by
  intro k
  induction k with
  | zero =>
    intro Q R d _ hk _
    simp only [Function.iterate_zero, id] at hk
    subst hk
    exact M_le_self _ _
  | succ k ih =>
    intro Q R d hQ hk hs
    rw [Finset.sum_range_succ] at hs
    have hQ' : IsRank (P^[k] Q) := isRank_iterate_P hQ k
    have hPR : P (P^[k] Q) = R := by rw [← Function.iterate_succ_apply' P k Q]; exact hk
    have hmem := mem_child_P (c := ⟨cost (P^[k] Q), cost_pos _⟩) hQ' rfl
    rw [hPR] at hmem
    have hle := M_le_child hmem (show cost (P^[k] Q) ≤ d by omega)
    refine le_trans hle ?_
    refine ih Q (P^[k] Q) (d - cost (P^[k] Q)) hQ rfl ?_
    omega

/-- `M d R` is attained at a descendant of `R` within the even budget. -/
theorem exists_descendant : ∀ (d R : ℕ), IsRank R → ∃ Q k : ℕ, IsRank Q ∧ P^[k] Q = R ∧
    ∑ j ∈ Finset.range k, cost (P^[j] Q) ≤ d ∧ M d R = Q := by
  intro d
  induction d using Nat.strong_induction_on with
  | _ d ih =>
    intro R hR
    by_cases hM : M d R = R
    · exact ⟨R, 0, hR, rfl, by simp, hM⟩
    have hmin : M d R = ⨅ p ∈ child R, if h : (p.2 : ℕ) ≤ d then M (d - p.2) p.1 else ⊤ := by
      rcases min_choice (R : ℕ∞) (⨅ p ∈ child R,
          if h : (p.2 : ℕ) ≤ d then M (d - p.2) p.1 else ⊤) with h | h
      · exact absurd (by rw [M]; exact h) hM
      · rw [M]; exact h
    rw [← Finset.inf_eq_iInf] at hmin
    have hne : (child R).Nonempty := by
      by_contra hne
      rw [Finset.not_nonempty_iff_eq_empty] at hne
      rw [hne, Finset.inf_empty] at hmin
      have := M_le_self d R
      rw [hmin] at this
      exact absurd (top_le_iff.mp this) (by simp)
    obtain ⟨p, hp, hpe⟩ := Finset.exists_mem_eq_inf _ hne
      (fun p => if h : (p.2 : ℕ) ≤ d then M (d - p.2) p.1 else ⊤)
    obtain ⟨Q1, c⟩ := p
    obtain ⟨hedge, hcost⟩ := child_edge hR hp
    have hcpos := c.pos
    have hcd : (c : ℕ) ≤ d := by
      by_contra hcd
      rw [hpe] at hmin
      simp only [hcd, ↓reduceDIte] at hmin
      have := M_le_self d R
      rw [hmin] at this
      exact absurd (top_le_iff.mp this) (by simp)
    simp only [hcd, ↓reduceDIte] at hpe
    obtain ⟨hQ1, hPQ1⟩ := edge_parent hedge
    obtain ⟨Q, k, hQ, hk, hs, hMQ⟩ := ih (d - c) (by omega) Q1 hQ1
    refine ⟨Q, k + 1, hQ, ?_, ?_, ?_⟩
    · rw [Function.iterate_succ_apply', hk, hPQ1]
    · rw [Finset.sum_range_succ, hk, ← hcost]
      omega
    · rw [hmin, hpe, hMQ]

/-! Paths of the shortcut map -/

theorem evenSteps_add (y t1 t2 : ℕ) :
    evenSteps y (t2 + t1) = evenSteps y t1 + evenSteps (collatzT^[t1] y) t2 := by
  unfold evenSteps
  rw [Finset.card_filter, Finset.card_filter, Finset.card_filter, add_comm t2 t1,
    Finset.sum_range_add]
  congr 1
  refine Finset.sum_congr rfl fun x _ => ?_
  rw [add_comm t1 x, Function.iterate_add_apply]

theorem evenSteps_zero (y : ℕ) : evenSteps y 0 = 0 := by
  simp [evenSteps]

theorem evenSteps_succ (y t : ℕ) :
    evenSteps y (t + 1) = evenSteps y t + if Even (collatzT^[t] y) then 1 else 0 := by
  unfold evenSteps
  rw [Finset.card_filter, Finset.card_filter, Finset.sum_range_succ]

theorem evenSteps_one (y : ℕ) : evenSteps y 1 = if Even y then 1 else 0 := by
  rw [show (1 : ℕ) = 0 + 1 from rfl, evenSteps_succ, evenSteps_zero]
  by_cases h : Even y <;> simp [h]

/-- The head `Q - 1` of a rank reaches `Psi Q` by an odd run. -/
theorem head_path {Q : ℕ} (hQ : IsRank Q) :
    collatzT^[padicValNat 2 Q] (Q - 1) = Psi Q ∧ evenSteps (Q - 1) (padicValNat 2 Q) = 0 ∧
      ∀ s, s < padicValNat 2 Q → collatzT^[s] (Q - 1) % 2 = 1 := by
  obtain ⟨i, w, hi, hw, hw3, rfl⟩ := exists_two_pow_mul hQ
  have hw0 : 0 < w := by rcases hw with ⟨k, hk⟩; omega
  rw [v2_two_pow_mul hw]
  refine ⟨?_, ?_, fun s hs => oddrun_odd hw0 hs⟩
  · rw [iterate_oddrun hw0 i le_rfl, Collatz.L5273.Psi_two_pow_mul hw, Nat.sub_self, pow_zero,
      one_mul]
  · unfold evenSteps
    rw [Finset.card_eq_zero, Finset.filter_eq_empty_iff]
    intro s hs
    have := oddrun_odd hw0 (Finset.mem_range.mp hs)
    rw [Nat.not_even_iff]
    exact this

/-- Following the first-return chain of `P` from the head of `Q`. -/
theorem chain_path : ∀ (k Q : ℕ), IsRank Q → ∃ n, collatzT^[n] (Q - 1) = Psi (P^[k] Q) ∧
    evenSteps (Q - 1) n = ∑ j ∈ Finset.range k, cost (P^[j] Q) := by
  intro k
  induction k with
  | zero =>
    intro Q hQ
    obtain ⟨h1, h2, -⟩ := head_path hQ
    exact ⟨_, h1, by simpa using h2⟩
  | succ k ih =>
    intro Q hQ
    obtain ⟨n, hn, he⟩ := ih Q hQ
    have hQ' : IsRank (P^[k] Q) := isRank_iterate_P hQ k
    obtain ⟨t, ht, hte⟩ := conj_of_edge (exists_edge hQ').2
    refine ⟨t + n, ?_, ?_⟩
    · rw [Function.iterate_add_apply, hn, ht.2.1, Function.iterate_succ_apply']
    · rw [evenSteps_add, he, hn, hte, Finset.sum_range_succ]

/-- Visits of the orbit of `Psi Q` to the section are `Psi (P^k Q)`, with the even steps
adding up the costs. -/
theorem visits_cost : ∀ (s Q : ℕ), IsRank Q → collatzT^[s] (Psi Q) ∈ sectionM →
    ∃ k, collatzT^[s] (Psi Q) = Psi (P^[k] Q) ∧
      evenSteps (Psi Q) s = ∑ j ∈ Finset.range k, cost (P^[j] Q) := by
  intro s
  induction s using Nat.strong_induction_on with
  | _ s ih =>
    intro Q hQ hs
    rcases Nat.eq_zero_or_pos s with rfl | hs0
    · exact ⟨0, rfl, by simp [evenSteps]⟩
    obtain ⟨t, ht, hte⟩ := conj_of_edge (exists_edge hQ).2
    obtain ⟨ht1, htz, -, hfirst⟩ := ht
    have hts : t ≤ s := by
      by_contra hlt
      exact hfirst s hs0 (by omega) hs
    have hst : collatzT^[s] (Psi Q) = collatzT^[s - t] (Psi (P Q)) := by
      rw [← htz, ← Function.iterate_add_apply, Nat.sub_add_cancel hts]
    rw [hst] at hs ⊢
    obtain ⟨k, hk, hke⟩ := ih (s - t) (by omega) (P Q) (isRank_P hQ) hs
    refine ⟨k + 1, by rw [hk, Function.iterate_succ_apply], ?_⟩
    rw [show s = (s - t) + t by omega, evenSteps_add, hte, htz, hke,  Finset.sum_range_succ', add_comm]
    simp [Function.iterate_succ_apply]

/-! Inverse words and forward paths -/

theorem run_path : ∀ (w : List Bool) (z h : ℕ), Collatz.L5268.run w z = some h →
    collatzT^[w.length] h = z ∧ evenSteps h w.length = w.count false := by
  intro w
  induction w with
  | nil =>
    intro z h hr
    simp only [Collatz.L5268.run, Option.some.injEq] at hr
    subst hr
    simp [evenSteps]
  | cons b w ih =>
    intro z h hr
    simp only [Collatz.L5268.run, Option.bind_eq_some_iff] at hr
    obtain ⟨z', hz', hr'⟩ := hr
    obtain ⟨h1, h2⟩ := ih z' h hr'
    rw [List.length_cons, evenSteps_succ, Function.iterate_succ_apply', h1, h2, List.count_cons]
    cases b
    · simp only [Collatz.L5268.invStep, Option.some.injEq] at hz'
      subst hz'
      refine ⟨by rw [T_even], ?_⟩
      simp
    · simp only [Collatz.L5268.invStep] at hz'
      split_ifs at hz' with h3
      · simp only [Option.some.injEq] at hz'
        subst hz'
        refine ⟨?_, ?_⟩
        · rw [collatzT_of_odd (by omega)]
          omega
        · have : ¬ Even ((2 * z - 1) / 3) := by
            rw [Nat.not_even_iff_odd, Nat.odd_iff]
            omega
          simp [this]

theorem run_append : ∀ (w : List Bool) (b : Bool) (z : ℕ),
    Collatz.L5268.run (w ++ [b]) z = (Collatz.L5268.run w z).bind (Collatz.L5268.invStep b) := by
  intro w
  induction w with
  | nil =>
    intro b z
    simp [Collatz.L5268.run]
  | cons c w ih =>
    intro b z
    simp only [List.cons_append, Collatz.L5268.run]
    cases hs : Collatz.L5268.invStep c z with
    | none => simp
    | some z' => simp [ih]

theorem path_run : ∀ (n h z : ℕ), collatzT^[n] h = z → ∃ w : List Bool, w.length = n ∧
    Collatz.L5268.run w z = some h ∧ w.count false = evenSteps h n := by
  intro n
  induction n with
  | zero =>
    intro h z hz
    simp only [Function.iterate_zero, id] at hz
    subst hz
    exact ⟨[], rfl, rfl, by simp [evenSteps]⟩
  | succ n ih =>
    intro h z hz
    rw [Function.iterate_succ_apply] at hz
    obtain ⟨w, hl, hr, hc⟩ := ih (collatzT h) z hz
    have hes : evenSteps h (n + 1) = evenSteps h 1 + evenSteps (collatzT h) n := by
      rw [evenSteps_add]
      rfl
    rcases Nat.even_or_odd h with he | ho
    · refine ⟨w ++ [false], by simp [hl], ?_, ?_⟩
      · rw [run_append, hr]
        have := Nat.even_iff.mp he
        simp only [Option.bind_some, Collatz.L5268.invStep]
        rw [collatzT_of_even this]
        simp only [Option.some.injEq]
        omega
      · rw [hes, List.count_append, hc]
        have : evenSteps h 1 = 1 := by simp [evenSteps_one, he]
        rw [this]
        simp [add_comm]
    · refine ⟨w ++ [true], by simp [hl], ?_, ?_⟩
      · rw [run_append, hr]
        have := Nat.odd_iff.mp ho
        simp only [Option.bind_some, Collatz.L5268.invStep]
        rw [collatzT_of_odd this]
        have h3 : (3 * h + 1) / 2 % 3 = 2 := by omega
        simp only [h3, ↓reduceIte]
        simp only [Option.some.injEq]
        omega
      · rw [hes, List.count_append, hc]
        have : evenSteps h 1 = 0 := by
          simp [evenSteps_one, Nat.not_even_iff_odd.mpr ho]
        rw [this]
        simp

/-! The finite recursion and the identity -/

theorem finiteness_claim : finiteness := by
  intro R _
  unfold child
  refine le_trans (Finset.card_union_le _ _) ?_
  have h1 : (if R % 3 = 2 then ({(kappa (2 * R - 1), (1 : ℕ+))} : Finset (ℕ × ℕ+)) else ∅).card ≤ 1 := by
    split_ifs
    · simp
    · simp
  have h2 := Finset.card_image_le (s := Finset.range (padicValNat 2 R))
    (f := fun j => (kappa (2 ^ (padicValNat 2 R - j + 2) * 3 ^ j * oddPart R - 2), (2 : ℕ+)))
  rw [Finset.card_range] at h2
  omega

theorem recursion_claim : recursion := by
  intro R _ d
  rw [M]
  simp only [dite_eq_ite]

theorem identity_claim : identity := by
  intro R hR d
  have hPsi : 1 ≤ Psi R := by have := (Psi_mem hR).1; omega
  -- `F_d (Psi R) ≤ M d R`
  have hle : minHead d (Psi R) ≤ M d R := by
    obtain ⟨Q, k, hQ, hk, hs, hM⟩ := exists_descendant d R hR
    obtain ⟨n, hn, he⟩ := chain_path k Q hQ
    rw [hk] at hn
    obtain ⟨w, -, hr, hc⟩ := path_run n (Q - 1) (Psi R) hn
    have hQ1 : Q - 1 + 1 = Q := by have := hQ.1; omega
    have hodd : Odd (Q - 1) := by
      have := Nat.even_iff.mp hQ.2.1
      have := hQ.1
      rw [Nat.odd_iff]
      omega
    have hmem : Q - 1 ∈ reach d (Psi R) := ⟨hodd, w, by rw [hc, he]; exact hs, hr⟩
    rw [hM]
    unfold minHead
    refine le_trans (iInf₂_le (Q - 1) hmem) ?_
    rw [hQ1]
  refine le_antisymm ?_ hle
  have hfin : minHead d (Psi R) ≠ ⊤ := by
    intro htop
    rw [htop] at hle
    have := M_le_self d R
    exact absurd (top_le_iff.mp (le_trans hle this)) (by simp)
  have hatt := Collatz.L5268.claim.2.1 (Psi R) d hPsi
  have hne : (reach d (Psi R)).Nonempty := by
    rcases Set.eq_empty_or_nonempty (reach d (Psi R)) with h | h
    · exact absurd (hatt.1 h) hfin
    · exact h
  obtain ⟨h, hmem, hF, h3⟩ := hatt.2 hne
  obtain ⟨hodd, w, hcount, hrun⟩ := hmem
  have hQ0 : IsRank (h + 1) := by
    refine ⟨by omega, ?_, h3⟩
    obtain ⟨k, hk⟩ := hodd
    exact ⟨k + 1, by omega⟩
  have hh : h + 1 - 1 = h := by omega
  obtain ⟨hp1, hp2, hp3⟩ := head_path hQ0
  rw [hh] at hp1 hp2 hp3
  obtain ⟨hl, he⟩ := run_path w (Psi R) h hrun
  -- the path to `Psi R` first enters the section at `Psi (h + 1)`
  have hi : padicValNat 2 (h + 1) ≤ w.length := by
    by_contra hlt
    exact not_mem_of_odd (hp3 w.length (by omega)) (hl ▸ Psi_mem hR)
  obtain ⟨m, hm⟩ := Nat.exists_eq_add_of_le' hi
  rw [hm, Function.iterate_add_apply, hp1] at hl
  obtain ⟨k, hk, hke⟩ := visits_cost m (h + 1) hQ0 (hl ▸ Psi_mem hR)
  have hRk : P^[k] (h + 1) = R :=
    Psi_injOn (isRank_iterate_P hQ0 k) hR (by rw [← hk, hl])
  have hbudget : ∑ j ∈ Finset.range k, cost (P^[j] (h + 1)) ≤ d := by
    rw [← hke]
    have := he
    rw [hm, evenSteps_add, hp2, hp1, zero_add] at this
    omega
  rw [hF]
  exact M_le_of_descendant k (h + 1) R d hQ0 hRk hbudget

/-! The orbit clause and the universal clause -/

theorem orbit_claim : orbit := by
  intro R0 hR0 k b
  refine ⟨?_, ?_⟩
  · refine M_le_of_descendant k R0 (A R0 k) (D R0 k + b) hR0 rfl ?_
    unfold D A
    omega
  · have hA : IsRank (A R0 k) := isRank_iterate_P hR0 k
    have hmem := mem_child_P (c := ⟨cost (A R0 k), cost_pos _⟩) hA rfl
    have hS : A R0 (k + 1) = P (A R0 k) := Function.iterate_succ_apply' P k R0
    rw [hS]
    have hD : D R0 (k + 1) = D R0 k + cost (A R0 k) := Finset.sum_range_succ _ _
    exact M_le_child' hmem (by rw [hD]; show cost (A R0 k) + (D R0 k + b) = _; omega)

theorem P_two : P 2 = 2 := by
  have := Collatz.L5273.P_case_one (i := 1) (w := 1) odd_one (by norm_num)
  simpa using this

theorem universal_claim : universal := by
  unfold universal
  rw [← Collatz.L5273.reaches_two_iff]
  constructor
  · intro H Q hQ
    induction Q using Nat.strong_induction_on with
    | _ Q ih =>
      by_cases hQ2 : Q = 2
      · exact ⟨0, hQ2⟩
      have hgt : 2 < Q := by
        have := hQ.1
        have := Nat.even_iff.mp hQ.2.1
        omega
      obtain ⟨k, b, hk⟩ := H Q hQ hgt
      have hR : IsRank (A Q k) := isRank_iterate_P hQ k
      obtain ⟨Q', k', hQ', hk', -, hM⟩ := exists_descendant (D Q k + b) (A Q k) hR
      rw [hM] at hk
      have hlt : Q' < Q := by exact_mod_cast hk
      obtain ⟨j, hj⟩ := ih Q' hlt hQ'
      refine ⟨j + k, ?_⟩
      have hR' : P^[k] Q = A Q k := rfl
      rw [Function.iterate_add_apply, hR', ← hk', ← Function.iterate_add_apply, add_comm,
        Function.iterate_add_apply, hj]
      exact Function.iterate_fixed P_two k'
  · intro H R0 hR0 hgt
    obtain ⟨k, hk⟩ := H R0 hR0
    refine ⟨k, 0, ?_⟩
    have hA : A R0 k = 2 := hk
    rw [hA]
    refine lt_of_le_of_lt (M_le_self _ _) ?_
    exact_mod_cast hgt

theorem claim : statement :=
  ⟨finiteness_claim, recursion_claim, identity_claim, orbit_claim, universal_claim⟩

end Collatz.L5274
