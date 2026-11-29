/-
Collatz/G0Cycles/L7897_EqualBudgetBlockGraph/Proof.lean -- proof of claim
L7897.

Wiki claim: wiki/theory/g0_cycles/unit_support/L7897_equal_budget_block_graph
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Numerator algebra: the front recursion `numer_cons` for the display
  form of `C_u`, positivity and oddness of `C_u`, and the composition
  identity `X y = Y x + q C_u` along an ordinary chain
  (`ordChain_identity`).
* Exact odd endpoint congruence: the 2-adic integrality argument along
  the word (`ordChain_of_eq`) gives the residue-class clause both ways
  (`Family.res_of_ord`, `Family.ord_of_res`); valuations are exact, so a
  word is determined by its input (`OrdChain.det`, `OrdChain.word_eq`).
* Positivity of whole blocks from a positive endpoint (`q < 0`,
  backward) or a positive source (`q > 0`, forward): `posChain_of_ord`.
* Boundary states lie in `I`: the block-boundary states of a periodic
  concatenation satisfy `X s_{j+1} = Y s_j + D z_j`; a maximal state is
  bounded by the predecessor (`D > 0`) or the successor (`D < 0`)
  inequality (`cyc_bound`, lower bound by negation), so every boundary
  state lies in `[min z, max z]` (`Family.boundary_inI`).
* The graph: edges are positive ordinary blocks with endpoints in `I`
  (`Family.edge_posChain`, `Family.edge_of_posChain`); closed walks are
  exactly the periodic concatenations (`Family.cycles_iff`); outdegree at
  most one by exact valuations (`Family.outdegree`); finiteness from the
  integers of `I`; a primitive boundary cycle injects its boundary
  states into the vertex set (`Family.primitive_le`).
* The unit-3 case: `C_u * 2^L + X 2^L <= X Y` by induction on the word
  (`numer_three_bound`), `4 Y < 3 X` from the budget, hence the length of
  `I` is below `2 X` (`Family.unit_bound`); a residue class modulo
  `2 X` has at most one representative in `I` (`Family.res_unique`), so
  a repeated block repeats its boundary state and a primitive boundary
  cycle has no repeated block (`Family.primitive_nodup`).
-/
import Collatz.G0Cycles.L7897_EqualBudgetBlockGraph.Statement

namespace Collatz.L7897

theorem numer_nil (m : ℤ) : numer m [] = 0 := by simp [numer]

theorem numer_cons (m : ℤ) (a : ℕ) (t : List ℕ) :
    numer m (a :: t) = m ^ t.length + 2 ^ a * numer m t := by
  unfold numer
  rw [Fin.sum_univ_eq_sum_range
      (fun i => m ^ ((a :: t).length - 1 - i) * 2 ^ ((a :: t).take i).sum) (a :: t).length,
    Fin.sum_univ_eq_sum_range (fun i => m ^ (t.length - 1 - i) * 2 ^ (t.take i).sum) t.length,
    List.length_cons, Finset.sum_range_succ', Finset.mul_sum]
  simp only [List.take_succ_cons, List.sum_cons, List.take_zero, List.sum_nil, pow_zero,
    mul_one, Nat.add_one_sub_one, pow_add]
  rw [add_comm]
  congr 1
  refine Finset.sum_congr rfl fun i _ => ?_
  have : t.length - (i + 1) = t.length - 1 - i := by omega
  rw [this]
  ring

theorem numer_nonneg {m : ℤ} (hm : 0 < m) (u : List ℕ) : 0 ≤ numer m u := by
  induction u with
  | nil => simp [numer_nil]
  | cons a t ih =>
    rw [numer_cons]
    have := pow_pos hm t.length
    positivity

theorem numer_pos {m : ℤ} (hm : 0 < m) (a : ℕ) (t : List ℕ) : 0 < numer m (a :: t) := by
  rw [numer_cons]
  have := pow_pos hm t.length
  have := numer_nonneg hm t
  positivity

theorem numer_odd {m : ℤ} (hm : Odd m) {a : ℕ} (ha : 1 ≤ a) (t : List ℕ) :
    Odd (numer m (a :: t)) := by
  rw [numer_cons]
  refine Odd.add_even (hm.pow) ?_
  exact (Even.pow_of_ne_zero (by decide) (by omega)).mul_right _

theorem ordChain_identity {m q : ℤ} {u : List ℕ} {x y : ℤ} (h : OrdChain m q u x y) :
    2 ^ u.sum * y = m ^ u.length * x + q * numer m u := by
  induction u generalizing x with
  | nil => simp [OrdChain, numer_nil] at h ⊢; omega
  | cons a t ih =>
    obtain ⟨z, -, -, hz, hr⟩ := h
    have := ih hr
    simp only [List.sum_cons, List.length_cons, numer_cons, pow_add, pow_succ]
    linear_combination (2 ^ a) * this - (m ^ t.length) * hz

theorem isCoprime_two_pow {m : ℤ} (hm : Odd m) (a n : ℕ) : IsCoprime ((2 : ℤ) ^ a) (m ^ n) := by
  obtain ⟨k, rfl⟩ := hm
  have : IsCoprime (2 : ℤ) (2 * k + 1) := ⟨-k, 1, by ring⟩
  exact (this.pow_left).pow_right

theorem ordChain_of_eq {m q : ℤ} (hm : Odd m) (hq : Odd q) :
    ∀ (u : List ℕ), (∀ a ∈ u, 1 ≤ a) → ∀ x y : ℤ, Odd x → Odd y →
      2 ^ u.sum * y = m ^ u.length * x + q * numer m u → OrdChain m q u x y
  | [], _, x, y, _, _, h => by simp [numer_nil] at h; simpa [OrdChain] using h
  | a :: t, hu, x, y, hx, hy, h => by
    have ha : 1 ≤ a := hu a (by simp)
    have ht : ∀ b ∈ t, 1 ≤ b := fun b hb => hu b (by simp [hb])
    simp only [List.sum_cons, List.length_cons, numer_cons, pow_add, pow_succ] at h
    have h1 : (2 : ℤ) ^ a ∣ m ^ t.length * (m * x + q) := by
      refine ⟨2 ^ t.sum * y - q * numer m t, ?_⟩
      linear_combination (-1 : ℤ) * h
    obtain ⟨z, hz⟩ := (isCoprime_two_pow hm a t.length).dvd_of_dvd_mul_left h1
    have h2 : 2 ^ t.sum * y = m ^ t.length * z + q * numer m t := by
      have h3 : (2 : ℤ) ^ a * (2 ^ t.sum * y) = 2 ^ a * (m ^ t.length * z + q * numer m t) := by
        linear_combination h + (m ^ t.length) * hz
      exact mul_left_cancel₀ (by positivity) h3
    have hzodd : Odd z := by
      rcases t with _ | ⟨b, t'⟩
      · simp [numer_nil] at h2
        rw [← h2]; exact hy
      · have hb : 1 ≤ b := ht b (by simp)
        have hmz : Odd (m ^ (b :: t').length * z) := by
          have : m ^ (b :: t').length * z = 2 ^ (b :: t').sum * y - q * numer m (b :: t') := by
            linear_combination -h2
          rw [this]
          refine Even.sub_odd ?_ (hq.mul (numer_odd hm hb t'))
          exact (Even.pow_of_ne_zero (by decide) (by simp; omega)).mul_right _
        exact (Int.odd_mul.mp hmz).2
    exact ⟨z, hx, hzodd, by linear_combination hz, ordChain_of_eq hm hq t ht z y hzodd hy h2⟩

theorem PosChain.ord {m q : ℤ} {u : List ℕ} {x y : ℤ} (h : PosChain m q u x y) :
    OrdChain m q u x y := by
  induction u generalizing x with
  | nil => exact h.1
  | cons a t ih =>
    obtain ⟨-, z, hx, hz, he, hr⟩ := h
    exact ⟨z, hx, hz, he, ih hr⟩

theorem PosChain.pos_left {m q : ℤ} {u : List ℕ} {x y : ℤ} (h : PosChain m q u x y) :
    0 < x := by
  cases u with
  | nil => exact h.2
  | cons a t => exact h.1

theorem PosChain.pos_right {m q : ℤ} {u : List ℕ} {x y : ℤ} (h : PosChain m q u x y) :
    0 < y := by
  induction u generalizing x with
  | nil => obtain ⟨rfl, h⟩ := h; exact h
  | cons a t ih =>
    obtain ⟨-, z, -, -, -, hr⟩ := h
    exact ih hr

theorem OrdChain.odd_right {m q : ℤ} {u : List ℕ} {x y : ℤ} (hu : u ≠ [])
    (h : OrdChain m q u x y) : Odd y := by
  induction u generalizing x with
  | nil => exact absurd rfl hu
  | cons a t ih =>
    obtain ⟨z, -, hz, -, hr⟩ := h
    rcases t with _ | ⟨b, t'⟩
    · obtain rfl := hr; exact hz
    · exact ih (by simp) hr

theorem OrdChain.det {m q : ℤ} {u : List ℕ} {x y y' : ℤ} (h : OrdChain m q u x y)
    (h' : OrdChain m q u x y') : y = y' := by
  induction u generalizing x with
  | nil => rw [h, h']
  | cons a t ih =>
    obtain ⟨z, -, -, hz, hr⟩ := h
    obtain ⟨z', -, -, hz', hr'⟩ := h'
    have : z = z' := by
      have : (2 : ℤ) ^ a * z = 2 ^ a * z' := by rw [← hz, ← hz']
      exact mul_left_cancel₀ (by positivity) this
    subst this
    exact ih hr hr'

theorem pow_two_odd_inj {a b : ℕ} {z z' : ℤ} (hz : Odd z) (hz' : Odd z')
    (h : (2 : ℤ) ^ a * z = 2 ^ b * z') : a = b ∧ z = z' := by
  have key : ∀ {a b : ℕ} {z z' : ℤ}, Odd z → Odd z' → (2 : ℤ) ^ a * z = 2 ^ b * z' →
      ¬ a < b := by
    intro a b z z' hz hz' h hab
    obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_lt hab
    have h2 : z = 2 ^ (d + 1) * z' := by
      have : (2 : ℤ) ^ a * z = 2 ^ a * (2 ^ (d + 1) * z') := by rw [h]; ring
      exact mul_left_cancel₀ (by positivity) this
    have : Even z := by
      rw [h2]; exact (Even.pow_of_ne_zero (by decide) (by omega)).mul_right _
    exact (Int.not_even_iff_odd.mpr hz) this
  have hab : a = b := by
    rcases lt_trichotomy a b with h1 | h1 | h1
    · exact absurd h1 (key hz hz' h)
    · exact h1
    · exact absurd h1 (key hz' hz h.symm)
  subst hab
  exact ⟨rfl, mul_left_cancel₀ (by positivity) h⟩

theorem OrdChain.word_eq {m q : ℤ} {u u' : List ℕ} {x y y' : ℤ} (hl : u.length = u'.length)
    (h : OrdChain m q u x y) (h' : OrdChain m q u' x y') : u = u' := by
  induction u generalizing u' x with
  | nil => simpa using hl.symm
  | cons a t ih =>
    cases u' with
    | nil => simp at hl
    | cons b t' =>
      obtain ⟨z, -, hzo, hz, hr⟩ := h
      obtain ⟨z', -, hzo', hz', hr'⟩ := h'
      obtain ⟨rfl, rfl⟩ := pow_two_odd_inj hzo hzo' (by rw [← hz, ← hz'])
      rw [ih (by simpa using hl) hr hr']

theorem posChain_of_ord_fwd {m q : ℤ} (hm : 0 < m) (hq : 0 ≤ q) :
    ∀ (u : List ℕ) (x y : ℤ), OrdChain m q u x y → 0 < x → PosChain m q u x y
  | [], x, y, h, hx => ⟨h, hx⟩
  | a :: t, x, y, h, hx => by
    obtain ⟨z, hxo, hzo, hz, hr⟩ := h
    have h1 : 0 < 2 ^ a * z := by rw [← hz]; nlinarith
    have : 0 < z := (mul_pos_iff_of_pos_left (by positivity)).mp h1
    exact ⟨hx, z, hxo, hzo, hz, posChain_of_ord_fwd hm hq t z y hr this⟩

theorem posChain_of_ord_bwd {m q : ℤ} (hm : 0 < m) (hq : q ≤ 0) :
    ∀ (u : List ℕ) (x y : ℤ), OrdChain m q u x y → 0 < y → PosChain m q u x y
  | [], x, y, h, hy => ⟨h, by rw [← h]; exact hy⟩
  | a :: t, x, y, h, hy => by
    obtain ⟨z, hxo, hzo, hz, hr⟩ := h
    have hp := posChain_of_ord_bwd hm hq t z y hr hy
    have hz0 := hp.pos_left
    have h1 : 0 < m * x := by
      have : 0 < (2 : ℤ) ^ a * z := by positivity
      linarith
    have : 0 < x := (mul_pos_iff_of_pos_left hm).mp h1
    exact ⟨this, z, hxo, hzo, hz, hp⟩

theorem posChain_of_ord {m q : ℤ} (hm : 0 < m) {u : List ℕ} {x y : ℤ}
    (h : OrdChain m q u x y) (hx : 0 < x) (hy : 0 < y) : PosChain m q u x y := by
  rcases le_total 0 q with hq | hq
  · exact posChain_of_ord_fwd hm hq u x y h hx
  · exact posChain_of_ord_bwd hm hq u x y h hy

/-! The family -/

theorem Family.ne_nil (F : Family) {u : List ℕ} (hu : u ∈ F.U) : u ≠ [] := by
  rintro rfl
  have h1 := F.length_eq _ hu
  have h2 := F.sum_eq _ hu
  have := F.D_ne
  simp at h1 h2
  rw [← h2, ← h1] at this
  simp at this

theorem Family.one_le_E (F : Family) : 1 ≤ F.E := by
  obtain ⟨u, hu⟩ := F.nonempty
  rw [← F.sum_eq u hu]
  obtain ⟨a, t, rfl⟩ := List.exists_cons_of_ne_nil (F.ne_nil hu)
  have := F.pos_letters _ hu a (by simp)
  simp only [List.sum_cons]
  omega

theorem Family.m_pos (F : Family) : 0 < F.m := by have := F.three_le_m; omega

theorem Family.X_pos (F : Family) : 0 < F.X := by unfold Family.X; positivity

theorem Family.D_ne' (F : Family) : F.D ≠ 0 := F.D_ne

theorem Family.D_cast (F : Family) : (((2 : ℤ) ^ F.E - F.m ^ F.L : ℤ) : ℚ) = (F.D : ℚ) := rfl

theorem Family.numer_pos (F : Family) {u : List ℕ} (hu : u ∈ F.U) : 0 < numer F.m u := by
  obtain ⟨a, t, rfl⟩ := List.exists_cons_of_ne_nil (F.ne_nil hu)
  exact Collatz.L7897.numer_pos F.m_pos a t

theorem Family.z_pos (F : Family) {u : List ℕ} (hu : u ∈ F.U) : 0 < F.z u := by
  have h1 := F.qD_pos
  have h2 : (0 : ℚ) < (numer F.m u : ℚ) := by exact_mod_cast F.numer_pos hu
  unfold Family.z
  rw [Family.D_cast] at h1
  push_cast
  rw [mul_div_right_comm]
  positivity

theorem Family.lo_pos (F : Family) : 0 < F.lo := by
  unfold Family.lo
  exact (Finset.lt_inf'_iff _).mpr fun u hu => F.z_pos hu

theorem Family.InI.pos {F : Family} {x : ℤ} (h : F.InI x) : 0 < x := by
  have := F.lo_pos
  have h1 : (0 : ℚ) < (x : ℚ) := lt_of_lt_of_le this h.1
  exact_mod_cast h1

theorem Family.identity (F : Family) {u : List ℕ} (hu : u ∈ F.U) {x y : ℤ}
    (h : OrdChain F.m F.q u x y) : F.X * y = F.Y * x + F.q * numer F.m u := by
  have := ordChain_identity h
  rw [F.sum_eq u hu, F.length_eq u hu] at this
  exact this

theorem Family.Y_odd (F : Family) : Odd F.Y := F.odd_m.pow

theorem Family.coprime (F : Family) : IsCoprime F.Y (2 * F.X) := by
  have := (isCoprime_two_pow F.odd_m (F.E + 1) F.L).symm
  have h2 : (2 : ℤ) ^ (F.E + 1) = 2 * F.X := by unfold Family.X; ring
  rw [h2] at this
  exact this

theorem Family.exists_inv (F : Family) : ∃ r : ℤ, F.Y * r ≡ 1 [ZMOD 2 * F.X] := by
  obtain ⟨r, s, h⟩ := F.coprime
  refine ⟨r, ?_⟩
  rw [Int.modEq_iff_dvd]
  exact ⟨s, by linear_combination -h⟩

theorem Family.numer_odd (F : Family) {u : List ℕ} (hu : u ∈ F.U) : Odd (numer F.m u) := by
  obtain ⟨a, t, rfl⟩ := List.exists_cons_of_ne_nil (F.ne_nil hu)
  exact Collatz.L7897.numer_odd F.odd_m (F.pos_letters _ hu a (by simp)) t

theorem Family.X_even (F : Family) : Even F.X := by
  unfold Family.X
  exact Even.pow_of_ne_zero (by decide) (by have := F.one_le_E; omega)

theorem Family.res_of_ord (F : Family) {u : List ℕ} (hu : u ∈ F.U) {x y : ℤ}
    (h : OrdChain F.m F.q u x y) : InRes F u x := by
  have hy : Odd y := h.odd_right (F.ne_nil hu)
  have hid := F.identity hu h
  obtain ⟨r, hr⟩ := F.exists_inv
  refine ⟨r, hr, ?_⟩
  obtain ⟨s, hs⟩ := hy
  obtain ⟨c, hc⟩ := Int.modEq_iff_dvd.mp hr
  rw [Int.modEq_iff_dvd]
  refine ⟨-(r * s) - x * c, ?_⟩
  subst hs
  linear_combination r * hid - x * hc

theorem Family.ord_of_res (F : Family) {u : List ℕ} (hu : u ∈ F.U) {x : ℤ}
    (h : InRes F u x) : ∃ y : ℤ, OrdChain F.m F.q u x y := by
  obtain ⟨r, hr, hx⟩ := h
  obtain ⟨c, hc⟩ := Int.modEq_iff_dvd.mp hr
  obtain ⟨k, hk⟩ := Int.modEq_iff_dvd.mp hx
  have hrodd : Odd r := by
    have : F.Y * r = 1 - 2 * F.X * c := by linear_combination -hc
    have h2 : Odd (F.Y * r) := by
      rw [this]
      exact odd_one.sub_even ((even_two.mul_right _).mul_right _)
    exact (Int.odd_mul.mp h2).2
  have hxodd : Odd x := by
    have : x = F.X * (r - 2 * k) - F.q * numer F.m u * r := by linear_combination -hk
    rw [this]
    exact Even.sub_odd ((F.X_even).mul_right _) (F.odd_q.mul (F.numer_odd hu) |>.mul hrodd)
  have hexp : F.Y * x + F.q * numer F.m u =
      F.X * (1 + 2 * ((F.X - F.q * numer F.m u) * (-c) + F.Y * (-k))) := by
    linear_combination (-F.Y) * hk - (F.X - F.q * numer F.m u) * hc
  refine ⟨1 + 2 * ((F.X - F.q * numer F.m u) * (-c) + F.Y * (-k)), ?_⟩
  refine ordChain_of_eq F.odd_m F.odd_q u (F.pos_letters u hu) x _ hxodd
    (Even.one_add (even_two.mul_right _)) ?_
  rw [F.sum_eq u hu, F.length_eq u hu]
  have : (2 : ℤ) ^ F.E = F.X := rfl
  have h2 : F.m ^ F.L = F.Y := rfl
  rw [this, h2, ← hexp]

theorem Family.ord_of_res_eq (F : Family) {u : List ℕ} (hu : u ∈ F.U) {x y : ℤ}
    (hr : InRes F u x) (he : F.X * y = F.Y * x + F.q * numer F.m u) :
    OrdChain F.m F.q u x y := by
  obtain ⟨y', hy'⟩ := F.ord_of_res hu hr
  have h1 := F.identity hu hy'
  have : y = y' := mul_left_cancel₀ (F.X_pos.ne') (by rw [he, h1])
  rwa [this]

theorem PosBlocks.states {m q : ℤ} {bs : List (List ℕ)} {x y : ℤ} (h : PosBlocks m q bs x y) :
    ∃ s : ℕ → ℤ, s 0 = x ∧ s bs.length = y ∧
      (∀ (j : ℕ) (hj : j < bs.length), PosChain m q bs[j] (s j) (s (j + 1))) ∧
      ∀ i : ℕ, i ≤ bs.length → PosBlocks m q (bs.take i) x (s i) := by
  induction bs generalizing x with
  | nil => exact ⟨fun _ => x, rfl, h.symm, fun j hj => by simp at hj, fun i hi => by
      have : i = 0 := by simpa using hi
      subst this; rfl⟩
  | cons u bs ih =>
    obtain ⟨z, hu, hr⟩ := h
    obtain ⟨s', h0, hl, hs, ht⟩ := ih hr
    refine ⟨fun j => if j = 0 then x else s' (j - 1), by simp, by simpa using hl, ?_, ?_⟩
    · intro j hj
      rcases j with _ | j
      · simpa [h0] using hu
      · simpa using hs j (by simpa using hj)
    · intro i hi
      rcases i with _ | i
      · rfl
      · simp only [List.take_succ_cons]
        exact ⟨z, hu, by simpa using ht i (by simpa using hi)⟩

theorem cyc_bound (h : ℕ) (hh : 0 < h) (s z : ℕ → ℚ) (X Y D c : ℚ) (hX : 0 < X) (hY : 0 < Y)
    (hD : D = X - Y) (hD0 : D ≠ 0) (hs0 : s h = s 0)
    (hrec : ∀ j < h, X * s (j + 1) = Y * s j + D * z j) (hz : ∀ j < h, z j ≤ c) :
    ∀ j < h, s j ≤ c := by
  obtain ⟨p, hp, hmax⟩ := Finset.exists_max_image (Finset.range h) s ⟨0, by simp [hh]⟩
  rw [Finset.mem_range] at hp
  have hmax' : ∀ j < h, s j ≤ s p := fun j hj => hmax j (by simpa using hj)
  have hsp : s p ≤ c := by
    rcases lt_or_gt_of_ne hD0 with hneg | hpos
    · -- successor
      have hsucc : s (p + 1) ≤ s p := by
        by_cases hp1 : p + 1 < h
        · exact hmax' _ hp1
        · have : p + 1 = h := by omega
          rw [this, hs0]; exact hmax' 0 hh
      have h1 := hrec p hp
      have h2 := hz p hp
      have e1 : X * s (p + 1) ≤ X * s p := mul_le_mul_of_nonneg_left hsucc hX.le
      have e2 : D * z p ≤ D * s p := by rw [hD] at h1 ⊢; linarith
      have e3 : s p ≤ z p := (mul_le_mul_left_of_neg hneg).mp e2
      linarith
    · -- predecessor
      have key : ∃ j < h, X * s p = Y * s j + D * z j := by
        by_cases hp0 : p = 0
        · refine ⟨h - 1, by omega, ?_⟩
          have := hrec (h - 1) (by omega)
          rw [show h - 1 + 1 = h by omega, hs0] at this
          rw [hp0]; exact this
        · refine ⟨p - 1, by omega, ?_⟩
          have := hrec (p - 1) (by omega)
          rw [show p - 1 + 1 = p by omega] at this
          exact this
      obtain ⟨j, hj, hj2⟩ := key
      have h2 := hz j hj
      have h3 := hmax' j hj
      have e1 : Y * s j ≤ Y * s p := mul_le_mul_of_nonneg_left h3 hY.le
      have e2 : D * z j ≤ D * c := mul_le_mul_of_nonneg_left h2 hpos.le
      have e0 : D * s p = X * s p - Y * s p := by rw [hD]; ring
      have e3 : D * s p ≤ D * c := by linarith
      exact le_of_mul_le_mul_left e3 hpos
  intro j hj
  exact (hmax' j hj).trans hsp

theorem cyc_bound_lower (h : ℕ) (hh : 0 < h) (s z : ℕ → ℚ) (X Y D c : ℚ) (hX : 0 < X)
    (hY : 0 < Y) (hD : D = X - Y) (hD0 : D ≠ 0) (hs0 : s h = s 0)
    (hrec : ∀ j < h, X * s (j + 1) = Y * s j + D * z j) (hz : ∀ j < h, c ≤ z j) :
    ∀ j < h, c ≤ s j := by
  have := cyc_bound h hh (fun j => - s j) (fun j => - z j) X Y D (-c) hX hY hD hD0
    (by simp [hs0]) (fun j hj => by have := hrec j hj; show X * -s (j + 1) = Y * -s j + D * -z j; linarith)
    (fun j hj => by have := hz j hj; show -z j ≤ -c; linarith)
  intro j hj
  have h3 : -s j ≤ -c := this j hj
  linarith

theorem PosBlocks.det {m q : ℤ} {bs : List (List ℕ)} {x y y' : ℤ} (h : PosBlocks m q bs x y)
    (h' : PosBlocks m q bs x y') : y = y' := by
  induction bs generalizing x with
  | nil => rw [h, h']
  | cons u bs ih =>
    obtain ⟨z, hu, hr⟩ := h
    obtain ⟨z', hu', hr'⟩ := h'
    obtain rfl := hu.ord.det hu'.ord
    exact ih hr hr'

theorem Family.D_mul_z (F : Family) (u : List ℕ) :
    (F.D : ℚ) * F.z u = ((F.q * numer F.m u : ℤ) : ℚ) := by
  have : (F.D : ℚ) ≠ 0 := by exact_mod_cast F.D_ne
  unfold Family.z
  field_simp

theorem Family.lo_le_z (F : Family) {u : List ℕ} (hu : u ∈ F.U) : F.lo ≤ F.z u :=
  Finset.inf'_le _ hu

theorem Family.z_le_hi (F : Family) {u : List ℕ} (hu : u ∈ F.U) : F.z u ≤ F.hi :=
  Finset.le_sup' _ hu

theorem Family.X_cast_pos (F : Family) : (0 : ℚ) < (F.X : ℚ) := by exact_mod_cast F.X_pos

theorem Family.Y_cast_pos (F : Family) : (0 : ℚ) < (F.Y : ℚ) := by
  have : 0 < F.Y := pow_pos F.m_pos _
  exact_mod_cast this

theorem Family.D_cast_eq (F : Family) : (F.D : ℚ) = (F.X : ℚ) - (F.Y : ℚ) := by
  unfold Family.D; push_cast; ring

theorem Family.boundary_inI (F : Family) {bs : List (List ℕ)} {x : ℤ} (hp : IsPeriodic F bs x)
    (y : ℤ) (hy : IsBoundary F bs x y) : F.InI y := by
  obtain ⟨hne, hU, hch⟩ := hp
  obtain ⟨i, hi, hyi⟩ := hy
  have hh : 0 < bs.length := List.length_pos_of_ne_nil hne
  obtain ⟨s, h0, hl, hs, ht⟩ := hch.states
  have hys : y = s i := hyi.det (ht i hi.le)
  let z' : ℕ → ℚ := fun j => if hj : j < bs.length then F.z bs[j] else 0
  have hrec : ∀ j < bs.length,
      (F.X : ℚ) * (s (j + 1) : ℚ) = (F.Y : ℚ) * (s j : ℚ) + (F.D : ℚ) * z' j := by
    intro j hj
    have hmem : bs[j] ∈ F.U := hU _ (List.getElem_mem hj)
    have := F.identity hmem (hs j hj).ord
    have h2 := F.D_mul_z bs[j]
    simp only [z', hj, dite_true]
    rw [h2]
    exact_mod_cast this
  have hs0 : ((fun j => (s j : ℚ)) bs.length) = (fun j => (s j : ℚ)) 0 := by
    simp only [hl, h0]
  have hup := cyc_bound bs.length hh (fun j => (s j : ℚ)) z' F.X F.Y F.D F.hi F.X_cast_pos
    F.Y_cast_pos F.D_cast_eq (by exact_mod_cast F.D_ne) hs0 hrec (by
      intro j hj
      simp only [z', hj, dite_true]
      exact F.z_le_hi (hU _ (List.getElem_mem hj))) i hi
  have hlo := cyc_bound_lower bs.length hh (fun j => (s j : ℚ)) z' F.X F.Y F.D F.lo F.X_cast_pos
    F.Y_cast_pos F.D_cast_eq (by exact_mod_cast F.D_ne) hs0 hrec (by
      intro j hj
      simp only [z', hj, dite_true]
      exact F.lo_le_z (hU _ (List.getElem_mem hj))) i hi
  rw [hys]
  exact ⟨hlo, hup⟩

theorem Family.edge_posChain (F : Family) {u : List ℕ} {x y : ℤ} (h : Edge F u x y) :
    PosChain F.m F.q u x y :=
  posChain_of_ord F.m_pos (F.ord_of_res_eq h.1 h.2.2.1 h.2.2.2.1) h.2.1.pos h.2.2.2.2.pos

theorem Family.edge_of_posChain (F : Family) {u : List ℕ} (hu : u ∈ F.U) {x y : ℤ}
    (h : PosChain F.m F.q u x y) (hx : F.InI x) (hy : F.InI y) : Edge F u x y :=
  ⟨hu, hx, F.res_of_ord hu h.ord, F.identity hu h.ord, hy⟩

theorem Family.walk_blocks (F : Family) {bs : List (List ℕ)} {x y : ℤ}
    (h : GraphWalk F bs x y) : (∀ u ∈ bs, u ∈ F.U) ∧ PosBlocks F.m F.q bs x y := by
  induction bs generalizing x with
  | nil => exact ⟨by simp, h⟩
  | cons u bs ih =>
    obtain ⟨z, he, hr⟩ := h
    obtain ⟨h1, h2⟩ := ih hr
    exact ⟨by simpa [he.1] using h1, z, F.edge_posChain he, h2⟩

theorem Family.blocks_walk (F : Family) {bs : List (List ℕ)} {x y : ℤ}
    (hU : ∀ u ∈ bs, u ∈ F.U) (h : PosBlocks F.m F.q bs x y)
    (hI : ∀ i : ℕ, i ≤ bs.length → ∀ z : ℤ, PosBlocks F.m F.q (bs.take i) x z → F.InI z) :
    GraphWalk F bs x y := by
  induction bs generalizing x with
  | nil => exact h
  | cons u bs ih =>
    obtain ⟨z, hu, hr⟩ := h
    refine ⟨z, F.edge_of_posChain (hU u (by simp)) hu (hI 0 (by simp) x rfl)
      (hI 1 (by simp) z ⟨z, hu, rfl⟩), ih (fun v hv => hU v (by simp [hv])) hr ?_⟩
    intro i hi w hw
    exact hI (i + 1) (by simpa using hi) w ⟨z, hu, hw⟩

theorem Family.periodic_inI (F : Family) {bs : List (List ℕ)} {x : ℤ} (hp : IsPeriodic F bs x) :
    ∀ i : ℕ, i ≤ bs.length → ∀ z : ℤ, PosBlocks F.m F.q (bs.take i) x z → F.InI z := by
  intro i hi z hz
  have hh : 0 < bs.length := List.length_pos_of_ne_nil hp.1
  rcases lt_or_eq_of_le hi with hlt | rfl
  · exact F.boundary_inI hp z ⟨i, hlt, hz⟩
  · rw [List.take_length] at hz
    have : z = x := hz.det hp.2.2
    rw [this]
    exact F.boundary_inI hp x ⟨0, hh, rfl⟩

theorem Family.cycles_iff (F : Family) (bs : List (List ℕ)) (x : ℤ) (hne : bs ≠ []) :
    GraphWalk F bs x x ↔ IsPeriodic F bs x := by
  constructor
  · intro h
    obtain ⟨h1, h2⟩ := F.walk_blocks h
    exact ⟨hne, h1, h2⟩
  · intro hp
    exact F.blocks_walk hp.2.1 hp.2.2 (F.periodic_inI hp)

theorem Family.outdegree (F : Family) {x : ℤ} {u u' : List ℕ} {y y' : ℤ}
    (h : Edge F u x y) (h' : Edge F u' x y') : u = u' ∧ y = y' := by
  have c1 := F.ord_of_res_eq h.1 h.2.2.1 h.2.2.2.1
  have c2 := F.ord_of_res_eq h'.1 h'.2.2.1 h'.2.2.2.1
  have hu : u = u' := c1.word_eq (by rw [F.length_eq u h.1, F.length_eq u' h'.1]) c2
  subst hu
  exact ⟨rfl, c1.det c2⟩

theorem Family.vertices_finite (F : Family) : (vertices F).Finite := by
  refine (Set.finite_Icc ⌈F.lo⌉ ⌊F.hi⌋).subset ?_
  have key : ∀ x : ℤ, F.InI x → x ∈ Set.Icc ⌈F.lo⌉ ⌊F.hi⌋ := fun x hx =>
    ⟨Int.ceil_le.mpr hx.1, Int.le_floor.mpr hx.2⟩
  rintro x ⟨u, y, h | h⟩
  · exact key x h.2.1
  · exact key x h.2.2.2.2

theorem Family.primitive_le (F : Family) {bs : List (List ℕ)} {x : ℤ} (hp : IsPrimitive F bs x) :
    bs.length ≤ (vertices F).ncard := by
  obtain ⟨hper, hinj⟩ := hp
  obtain ⟨hne, hU, hch⟩ := hper
  have hh : 0 < bs.length := List.length_pos_of_ne_nil hne
  obtain ⟨s, h0, hl, hs, ht⟩ := hch.states
  have hIs : ∀ j ≤ bs.length, F.InI (s j) := fun j hj =>
    F.periodic_inI ⟨hne, hU, hch⟩ j hj (s j) (ht j hj)
  have hmem : ∀ j < bs.length, s j ∈ vertices F := fun j hj =>
    ⟨bs[j], s (j + 1), Or.inl (F.edge_of_posChain (hU _ (List.getElem_mem hj)) (hs j hj)
      (hIs j hj.le) (hIs (j + 1) hj))⟩
  have hcard : ((Finset.range bs.length).image s).card = bs.length := by
    rw [Finset.card_image_of_injOn, Finset.card_range]
    intro i hi j hj hij
    simp only [Finset.coe_range, Set.mem_Iio] at hi hj
    exact hinj i j (s i) hi hj (ht i hi.le) (by rw [hij]; exact ht j hj.le)
  have hsub : (↑((Finset.range bs.length).image s) : Set ℤ) ⊆ vertices F := by
    intro v hv
    simp only [Finset.coe_image, Finset.coe_range, Set.mem_image, Set.mem_Iio] at hv
    obtain ⟨j, hj, rfl⟩ := hv
    exact hmem j hj
  have := Set.ncard_le_ncard hsub F.vertices_finite
  rw [Set.ncard_coe_finset] at this
  omega

theorem length_le_sum : ∀ (u : List ℕ), (∀ a ∈ u, 1 ≤ a) → u.length ≤ u.sum
  | [], _ => by simp
  | a :: t, h => by
    have := length_le_sum t (fun b hb => h b (by simp [hb]))
    have := h a (by simp)
    simp only [List.length_cons, List.sum_cons]
    omega

/-- The numerator bound `C_u < X Y / 2^L` for `m = 3`, in the form
`2^L C_u + 2^L X ≤ X Y`. -/
theorem numer_three_bound : ∀ (u : List ℕ), (∀ a ∈ u, 1 ≤ a) →
    2 ^ u.length * numer 3 u + 2 ^ u.length * 2 ^ u.sum ≤ 2 ^ u.sum * 3 ^ u.length
  | [], _ => by simp [numer_nil]
  | a :: t, h => by
    have ht : ∀ b ∈ t, 1 ≤ b := fun b hb => h b (by simp [hb])
    have ih := numer_three_bound t ht
    have ha : 1 ≤ a := h a (by simp)
    have hlen := length_le_sum t ht
    have hP : (2 : ℤ) ^ (t.length + 1) ≤ 2 ^ (a + t.sum) :=
      pow_le_pow_right₀ (by norm_num) (by omega)
    have hQ : (0 : ℤ) < 3 ^ t.length := by positivity
    have hT : (0 : ℤ) ≤ 2 ^ a := by positivity
    simp only [List.length_cons, List.sum_cons, numer_cons]
    rw [pow_succ, pow_add] at hP ⊢
    rw [pow_succ]
    nlinarith [mul_le_mul_of_nonneg_left ih (by positivity : (0 : ℤ) ≤ 2 * 2 ^ a),
      mul_le_mul_of_nonneg_right hP hQ.le]

theorem Family.unit_bound (F : Family) (hm : F.m = 3) (hq : F.q = 1) (t B k A : ℕ)
    (ht : 1 ≤ t) (hB : 1 ≤ B) (hk : 1 ≤ k) (hL : F.L = t * k + B) (hE : F.E = t * A + 2 * B)
    (hA : 3 ^ k < 2 ^ A) : F.hi - F.lo < ((2 * F.X : ℤ) : ℚ) := by
  have h4 : 4 * F.Y < 3 * F.X := by
    have hY : F.Y = (3 ^ k) ^ t * 3 ^ B := by
      unfold Family.Y; rw [hm, hL]; ring
    have hX : F.X = (2 ^ A) ^ t * 4 ^ B := by
      have h4 : (4 : ℤ) ^ B = 2 ^ (2 * B) := by rw [pow_mul]; norm_num
      unfold Family.X; rw [hE, h4]; ring
    obtain ⟨B', rfl⟩ := Nat.exists_eq_add_of_le' hB
    have h1 : ((3 : ℤ) ^ k) ^ t < (2 ^ A) ^ t :=
      pow_lt_pow_left₀ (by exact_mod_cast hA) (by positivity) (by omega)
    have h2 : (3 : ℤ) ^ B' ≤ 4 ^ B' := pow_le_pow_left₀ (by norm_num) (by norm_num) _
    rw [hY, hX]
    have h3 : (0 : ℤ) < 4 ^ B' := by positivity
    have h5 : (0 : ℤ) < ((3 : ℤ) ^ k) ^ t := by positivity
    simp only [pow_succ]
    nlinarith [mul_le_mul_of_nonneg_left h2 h5.le, mul_lt_mul_of_pos_right h1 h3]
  have hD : F.X < 4 * F.D := by unfold Family.D; linarith
  have hDpos : 0 < F.D := by have := F.X_pos; linarith
  have hL2 : 2 ≤ F.L := by rw [hL]; nlinarith
  have hbound : ∀ u ∈ F.U, 4 * numer F.m u < F.X * F.Y := by
    intro u hu
    have h1 := numer_three_bound u (F.pos_letters u hu)
    rw [F.length_eq u hu, F.sum_eq u hu, ← hm] at h1
    have hX : 0 < F.X := F.X_pos
    have h4L : (4 : ℤ) ≤ 2 ^ F.L := by
      calc (4 : ℤ) = 2 ^ 2 := by norm_num
        _ ≤ 2 ^ F.L := pow_le_pow_right₀ (by norm_num) hL2
    have hC := F.numer_pos hu
    have hXe : (2 : ℤ) ^ F.E = F.X := rfl
    have hYe : F.m ^ F.L = F.Y := rfl
    rw [hXe, hYe] at h1
    nlinarith [mul_le_mul_of_nonneg_right h4L hC.le]
  obtain ⟨u1, hu1, h1⟩ := Finset.exists_mem_eq_sup' F.nonempty F.z
  obtain ⟨u2, hu2, h2⟩ := Finset.exists_mem_eq_inf' F.nonempty F.z
  have hhi : F.hi = F.z u1 := h1
  have hlo : F.lo = F.z u2 := h2
  have hz : ∀ u, F.z u = ((numer F.m u : ℤ) : ℚ) / (F.D : ℚ) := by
    intro u; unfold Family.z; rw [hq]; simp
  rw [hhi, hlo, hz, hz]
  have hD' : (0 : ℚ) < (F.D : ℚ) := by exact_mod_cast hDpos
  have hC2 : (0 : ℚ) < (numer F.m u2 : ℚ) := by exact_mod_cast F.numer_pos hu2
  have hC1 : numer F.m u1 < 2 * F.X * F.D := by
    have := hbound u1 hu1
    have hX : 0 < F.X := F.X_pos
    nlinarith
  have hC1' : (numer F.m u1 : ℚ) < ((2 * F.X : ℤ) : ℚ) * (F.D : ℚ) := by
    have : ((numer F.m u1 : ℤ) : ℚ) < (((2 * F.X * F.D : ℤ)) : ℚ) := by exact_mod_cast hC1
    push_cast at this ⊢
    linarith
  rw [← sub_div, div_lt_iff₀ hD']
  linarith

theorem Family.res_unique (F : Family) {u : List ℕ} (hlt : F.hi - F.lo < ((2 * F.X : ℤ) : ℚ))
    {x x' : ℤ} (hx : F.InI x) (hx' : F.InI x') (h : InRes F u x) (h' : InRes F u x') :
    x = x' := by
  obtain ⟨r, hr, e⟩ := h
  obtain ⟨r', hr', e'⟩ := h'
  obtain ⟨c, hc⟩ := Int.modEq_iff_dvd.mp hr
  obtain ⟨c', hc'⟩ := Int.modEq_iff_dvd.mp hr'
  obtain ⟨k, hk⟩ := Int.modEq_iff_dvd.mp e
  obtain ⟨k', hk'⟩ := Int.modEq_iff_dvd.mp e'
  have hdvd : 2 * F.X ∣ x' - x := by
    refine ⟨(F.X - F.q * numer F.m u) * (r' * c - r * c') + k - k', ?_⟩
    linear_combination (-1 : ℤ) * hk' + hk + (F.X - F.q * numer F.m u) * (r' * hc - r * hc')
  have hq : ((x' : ℚ) - x) < ((2 * F.X : ℤ) : ℚ) ∧ ((x : ℚ) - x') < ((2 * F.X : ℤ) : ℚ) := by
    constructor <;> linarith [hx.1, hx.2, hx'.1, hx'.2]
  have h1 : |x' - x| < 2 * F.X := by
    rw [abs_lt]
    constructor
    · have : ((x : ℚ) - x') < ((2 * F.X : ℤ) : ℚ) := hq.2
      have : (x - x' : ℤ) < 2 * F.X := by exact_mod_cast this
      linarith
    · have : ((x' : ℚ) - x) < ((2 * F.X : ℤ) : ℚ) := hq.1
      exact_mod_cast this
  have := Int.eq_zero_of_abs_lt_dvd hdvd h1
  linarith

theorem Family.primitive_nodup (F : Family) (hlt : F.hi - F.lo < ((2 * F.X : ℤ) : ℚ))
    {bs : List (List ℕ)} {x : ℤ} (hp : IsPrimitive F bs x) : bs.Nodup := by
  obtain ⟨hper, hinj⟩ := hp
  obtain ⟨hne, hU, hch⟩ := hper
  obtain ⟨s, h0, hl, hs, ht⟩ := hch.states
  have hIs : ∀ j ≤ bs.length, F.InI (s j) := fun j hj =>
    F.periodic_inI ⟨hne, hU, hch⟩ j hj (s j) (ht j hj)
  rw [List.nodup_iff_injective_get]
  intro i j hij
  have hi := i.2
  have hj := j.2
  have hij' : bs[(i : ℕ)] = bs[(j : ℕ)] := by simpa using hij
  have hsi : InRes F bs[(i : ℕ)] (s i) :=
    F.res_of_ord (hU _ (List.getElem_mem hi)) (hs i hi).ord
  have hsj : InRes F bs[(j : ℕ)] (s j) :=
    F.res_of_ord (hU _ (List.getElem_mem hj)) (hs j hj).ord
  rw [← hij'] at hsj
  have heq : s i = s j := F.res_unique hlt (hIs i hi.le) (hIs j hj.le) hsi hsj
  exact Fin.ext (hinj i j (s i) hi hj (ht i hi.le) (by rw [heq]; exact ht j hj.le))

/-- The proof of claim L7897. -/
theorem claim : statement := by
  intro F
  refine ⟨fun bs x hp y hy => F.boundary_inI hp y hy, ?_, F.vertices_finite,
    fun bs x hne => F.cycles_iff bs x hne, fun x u u' y y' h h' => F.outdegree h h',
    fun bs x hp => F.primitive_le hp, ?_⟩
  · intro u hu x _
    exact ⟨fun ⟨y, hy⟩ => F.res_of_ord hu hy, fun h => F.ord_of_res hu h⟩
  · intro t B k A ht hB hk hm hq hL hE hA
    have hlt := F.unit_bound hm hq t B k A ht hB hk hL hE hA
    exact ⟨hlt, fun u _ x x' hx hx' h h' => F.res_unique hlt hx hx' h h',
      fun bs x hp => F.primitive_nodup hlt hp⟩

end Collatz.L7897
