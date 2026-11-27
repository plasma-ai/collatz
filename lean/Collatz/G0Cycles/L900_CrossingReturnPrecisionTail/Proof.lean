/-
Collatz/G0Cycles/L900_CrossingReturnPrecisionTail/Proof.lean -- proof of
claim L900.

Wiki claim: wiki/theory/g0_cycles/L900_crossing_return_precision_tail (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Words: `mem_binWords` and the cons recursion give
  `card_binWords` (`binom(n,k)` words of length `n`, weight `k`), hence
  `card_crossSpace` (the size `N`); `card_shiftWords` counts the free
  suffixes as `binomZ`, zero when the weight is invalid.
* First-crossing reflection: on prefix weights `pc` and the prefix
  difference `dif`, a bad pair is swapped through its first visit to
  `-1` (`swp`, `hit`); `dif_swp`, `count_swp`, `swp_swp` and `hit_swp`
  make this a bijection onto the pairs of weights `(h-1, h+1)`
  (`card_bad`, the discrete intermediate value step `ivt`), so the
  allowed pairs number `binom^2 - binom binom` (`card_goodPairs`, (2)).
* The cyclic walk: the letters of `w = 0u1v` (`wBit_zero`, `wBit_u`,
  `wBit_mid`, `wBit_v`, `wBit_period`), the window recurrence
  `window_succ` and its telescoped form `window_eq`
  (`W_{j+1} = k + |v_{<j}|_1 - |u_{<j}|_1` for `j ≤ m - 2`).
* The return: `W_1 = k` and `W_{2m} = k - 1` give a down-crossing before
  `2m` (`exists_cond`, `retR_spec`); the least return is the first
  down-crossing, characterized by the prefix inequality
  (`first_cross_iff`, `retR_eq_iff`), so the type `(j + 1, h0)` reads
  off the two prefixes (`type_iff`).
* Counting: `typeCount_eq` splits each type class as allowed prefix
  pairs times the two free suffixes, and `typeCount_formula` is the
  card's count identity.
* Probability (3): `prob_long` cancels the binomial factors at
  `(r, h) = (m - 2, k - 2)`.
* Family (4): `moment_ge` keeps the long-return class in `E[2^r]`;
  `log_strip` (`3^7 < 2^12`) and `3^14 < 2^23` give the strip and the
  deep conductor, and the numerics give `7 2^(A/2) / (48 A)`
  (`deepFamily_holds`). `momentTail_holds` compares with
  `C A^d 2^(eta A)` through `x^(d+1) exp(-b x) -> 0`.
* `claim` composes the three parts.
-/
import Collatz.G0Cycles.L900_CrossingReturnPrecisionTail.Statement

namespace Collatz.L900

/-! Words of a given length and weight -/

theorem mem_binWords {n k : ℕ} {l : List Bool} :
    l ∈ binWords n k ↔ l.length = n ∧ l.count true = k := by
  unfold binWords
  simp only [Finset.mem_filter, Finset.mem_image, Finset.mem_univ, true_and]
  constructor
  · rintro ⟨⟨f, rfl⟩, h⟩
    exact ⟨List.length_ofFn, h⟩
  · rintro ⟨hl, h⟩
    subst hl
    exact ⟨⟨l.get, List.ofFn_get l⟩, h⟩

/-- Prepending a fixed letter. -/
def consEmb (b : Bool) : List Bool ↪ List Bool :=
  ⟨List.cons b, List.cons_injective⟩

theorem binWords_zero_left (k : ℕ) :
    binWords 0 k = if k = 0 then {[]} else ∅ := by
  ext l
  rw [mem_binWords]
  split_ifs with hk
  · subst hk
    simp only [Finset.mem_singleton]
    constructor
    · rintro ⟨h, -⟩
      exact List.eq_nil_of_length_eq_zero h
    · rintro rfl
      simp
  · simp only [Finset.notMem_empty, iff_false, not_and]
    intro h
    rw [List.eq_nil_of_length_eq_zero h]
    simpa using Ne.symm hk

theorem binWords_succ_zero (n : ℕ) :
    binWords (n + 1) 0 = (binWords n 0).map (consEmb false) := by
  ext l
  rw [mem_binWords, Finset.mem_map]
  constructor
  · rintro ⟨hl, hc⟩
    match l, hl, hc with
    | b :: l', hl, hc =>
      cases b
      · exact ⟨l', mem_binWords.mpr ⟨by simpa using hl, by simpa using hc⟩, rfl⟩
      · simp at hc
  · rintro ⟨l', hl', rfl⟩
    obtain ⟨h1, h2⟩ := mem_binWords.mp hl'
    simp [consEmb, h1, h2]

theorem binWords_succ_succ (n k : ℕ) :
    binWords (n + 1) (k + 1) =
      (binWords n (k + 1)).map (consEmb false) ∪ (binWords n k).map (consEmb true) := by
  ext l
  rw [mem_binWords, Finset.mem_union, Finset.mem_map, Finset.mem_map]
  constructor
  · rintro ⟨hl, hc⟩
    match l, hl, hc with
    | b :: l', hl, hc =>
      cases b
      · exact Or.inl ⟨l', mem_binWords.mpr ⟨by simpa using hl, by simpa using hc⟩, rfl⟩
      · exact Or.inr ⟨l', mem_binWords.mpr ⟨by simpa using hl, by simpa using hc⟩, rfl⟩
  · rintro (⟨l', hl', rfl⟩ | ⟨l', hl', rfl⟩) <;>
    · obtain ⟨h1, h2⟩ := mem_binWords.mp hl'
      simp [consEmb, h1, h2]

theorem card_binWords (n k : ℕ) : (binWords n k).card = n.choose k := by
  induction n generalizing k with
  | zero =>
    rw [binWords_zero_left]
    rcases k with _ | k <;> simp
  | succ n ih =>
    rcases k with _ | k
    · rw [binWords_succ_zero, Finset.card_map, ih]
      simp
    · rw [binWords_succ_succ, Finset.card_union_of_disjoint, Finset.card_map,
        Finset.card_map, ih, ih, Nat.choose_succ_succ', add_comm]
      rw [Finset.disjoint_left]
      rintro l hl1 hl2
      obtain ⟨a, -, rfl⟩ := Finset.mem_map.mp hl1
      obtain ⟨b, -, hb⟩ := Finset.mem_map.mp hl2
      simp [consEmb] at hb

/-- The words of length `n` whose weight plus `c` is `K`. -/
def shiftWords (n c K : ℕ) : Finset (List Bool) :=
  ((Finset.univ : Finset (Fin n → Bool)).image List.ofFn).filter
    (fun l => l.count true + c = K)

theorem mem_shiftWords {n c K : ℕ} {l : List Bool} :
    l ∈ shiftWords n c K ↔ l.length = n ∧ l.count true + c = K := by
  unfold shiftWords
  simp only [Finset.mem_filter, Finset.mem_image, Finset.mem_univ, true_and]
  constructor
  · rintro ⟨⟨f, rfl⟩, h⟩
    exact ⟨List.length_ofFn, h⟩
  · rintro ⟨hl, h⟩
    subst hl
    exact ⟨⟨l.get, List.ofFn_get l⟩, h⟩

theorem binomZ_nat (n j : ℕ) : binomZ n j = n.choose j := by
  unfold binomZ
  split_ifs with h
  · simp
  · rw [Nat.choose_eq_zero_of_lt (by omega)]
    simp

theorem card_shiftWords (n c K : ℕ) :
    ((shiftWords n c K).card : ℤ) = binomZ n ((K : ℤ) - c) := by
  by_cases hc : c ≤ K
  · have : shiftWords n c K = binWords n (K - c) := by
      ext l
      rw [mem_shiftWords, mem_binWords]
      omega
    rw [this, card_binWords, show (K : ℤ) - c = ((K - c : ℕ) : ℤ) by omega, binomZ_nat]
  · have : shiftWords n c K = ∅ := by
      ext l
      rw [mem_shiftWords]
      simp only [Finset.notMem_empty, iff_false, not_and]
      omega
    rw [this, binomZ]
    split_ifs
    · omega
    · simp

/-! Prefix counts and the first-crossing reflection -/

/-- The prefix weight `|take s l|_1`, in `ℤ`. -/
def pc (l : List Bool) (s : ℕ) : ℤ :=
  ((l.take s).count true : ℤ)

/-- The prefix difference of a pair: second weight minus first. -/
def dif (pq : List Bool × List Bool) (s : ℕ) : ℤ :=
  pc pq.2 s - pc pq.1 s

theorem pc_zero (l : List Bool) : pc l 0 = 0 := by
  simp [pc]

theorem pc_succ (l : List Bool) (s : ℕ) :
    pc l s ≤ pc l (s + 1) ∧ pc l (s + 1) ≤ pc l s + 1 := by
  unfold pc
  rw [List.take_add_one]
  rcases l[s]? with _ | b
  · simp
  · cases b <;> simp

theorem pc_le_count (l : List Bool) (s : ℕ) : pc l s ≤ l.count true := by
  unfold pc
  exact_mod_cast (List.take_sublist s l).count_le true

theorem pc_of_le {l : List Bool} {s : ℕ} (h : l.length ≤ s) : pc l s = l.count true := by
  simp [pc, List.take_of_length_le h]

theorem pc_take {l : List Bool} {s j : ℕ} (h : s ≤ j) : pc (l.take j) s = pc l s := by
  simp [pc, List.take_take, Nat.min_eq_left h]

theorem pc_nonneg (l : List Bool) (s : ℕ) : 0 ≤ pc l s := by
  unfold pc
  positivity

/-- A discrete intermediate-value step: a walk rising by at most one
per step passes every level between its ends. -/
theorem ivt (f : ℕ → ℤ) (hstep : ∀ s, f (s + 1) ≤ f s + 1) (c : ℤ) (h0 : f 0 ≤ c) :
    ∀ s, c ≤ f s → ∃ t ≤ s, f t = c := by
  intro s
  induction s with
  | zero => exact fun h => ⟨0, le_rfl, le_antisymm h0 h⟩
  | succ s ih =>
    intro h
    by_cases hs : c ≤ f s
    · obtain ⟨t, ht, hft⟩ := ih hs
      exact ⟨t, by omega, hft⟩
    · exact ⟨s + 1, le_rfl, by have := hstep s; omega⟩

theorem dif_zero (pq : List Bool × List Bool) : dif pq 0 = 0 := by
  simp [dif, pc_zero]

theorem dif_step (pq : List Bool × List Bool) (s : ℕ) :
    dif pq (s + 1) ≤ dif pq s + 1 ∧ dif pq s ≤ dif pq (s + 1) + 1 := by
  have h1 := pc_succ pq.1 s
  have h2 := pc_succ pq.2 s
  unfold dif
  constructor <;> omega

/-- The swap of the two prefixes through `t`. -/
def swp (t : ℕ) (pq : List Bool × List Bool) : List Bool × List Bool :=
  (pq.2.take t ++ pq.1.drop t, pq.1.take t ++ pq.2.drop t)

/-- The first index at which the prefix difference equals `c`. -/
noncomputable def hit (pq : List Bool × List Bool) (c : ℤ) : ℕ :=
  sInf {s | dif pq s = c}

theorem hit_spec {pq : List Bool × List Bool} {c : ℤ} (h : ∃ s, dif pq s = c) :
    dif pq (hit pq c) = c ∧ ∀ s < hit pq c, dif pq s ≠ c := by
  refine ⟨Nat.sInf_mem h, fun s hs => ?_⟩
  exact Nat.notMem_of_lt_sInf hs

theorem hit_eq {pq : List Bool × List Bool} {c : ℤ} {t : ℕ} (h : dif pq t = c)
    (hmin : ∀ s < t, dif pq s ≠ c) : hit pq c = t := by
  apply le_antisymm (Nat.sInf_le h)
  by_contra hlt
  exact hmin (hit pq c) (by unfold hit; omega) (hit_spec ⟨t, h⟩).1

theorem length_swp {t n : ℕ} {pq : List Bool × List Bool} (ht : t ≤ n)
    (h1 : pq.1.length = n) (h2 : pq.2.length = n) :
    (swp t pq).1.length = n ∧ (swp t pq).2.length = n := by
  simp [swp, h1, h2]
  omega

theorem dif_swp {t s : ℕ} {pq : List Bool × List Bool} (h1 : t ≤ pq.1.length)
    (h2 : t ≤ pq.2.length) (hs : s ≤ t) : dif (swp t pq) s = -dif pq s := by
  unfold dif pc swp
  simp only
  rw [List.take_append_of_le_length (by simp; omega),
    List.take_append_of_le_length (by simp; omega), List.take_take, List.take_take,
    Nat.min_eq_left hs]
  ring

theorem count_swp (t : ℕ) (pq : List Bool × List Bool) :
    ((swp t pq).1.count true : ℤ) = pq.1.count true + dif pq t ∧
      ((swp t pq).2.count true : ℤ) = pq.2.count true - dif pq t := by
  have e1 := congrArg (List.count true) (List.take_append_drop t pq.1)
  have e2 := congrArg (List.count true) (List.take_append_drop t pq.2)
  rw [List.count_append] at e1 e2
  unfold swp dif pc
  simp only [List.count_append]
  constructor <;> push_cast <;> omega

theorem swp_swp {t : ℕ} {pq : List Bool × List Bool} (h1 : t ≤ pq.1.length)
    (h2 : t ≤ pq.2.length) : swp t (swp t pq) = pq := by
  unfold swp
  simp only
  rw [List.take_left' (by simp; omega), List.take_left' (by simp; omega),
    List.drop_left' (by simp; omega), List.drop_left' (by simp; omega),
    List.take_append_drop, List.take_append_drop]

theorem hit_swp {t : ℕ} {c : ℤ} {pq : List Bool × List Bool} (h1 : t ≤ pq.1.length)
    (h2 : t ≤ pq.2.length) (h : dif pq t = c) (hmin : ∀ s < t, dif pq s ≠ c) :
    hit (swp t pq) (-c) = t := by
  apply hit_eq
  · rw [dif_swp h1 h2 le_rfl, h]
  · intro s hs
    rw [dif_swp h1 h2 hs.le]
    have := hmin s hs
    omega

/-- Pairs of words of length `n` and weights `a`, `b`. -/
def pairs (n a b : ℕ) : Finset (List Bool × List Bool) :=
  binWords n a ×ˢ binWords n b

/-- Every prefix of the second word carries at least the weight of the
first's. -/
def IsGood (n : ℕ) (pq : List Bool × List Bool) : Prop :=
  ∀ s ∈ Finset.range (n + 1), 0 ≤ dif pq s

instance instDecidableIsGoodL900 (n : ℕ) : DecidablePred (IsGood n) :=
  fun _ => by unfold IsGood; infer_instance

/-- The allowed pairs: equal weights `h` and the prefix dominance. -/
def goodPairs (n h : ℕ) : Finset (List Bool × List Bool) :=
  (pairs n h h).filter (IsGood n)

theorem mem_pairs {n a b : ℕ} {pq : List Bool × List Bool} :
    pq ∈ pairs n a b ↔ (pq.1.length = n ∧ pq.1.count true = a) ∧
      (pq.2.length = n ∧ pq.2.count true = b) := by
  simp [pairs, mem_binWords]

/-- The reflection: bad pairs of weights `(h, h)` correspond to all
pairs of weights `(h - 1, h + 1)`. -/
theorem card_bad (n h : ℕ) (hh : 1 ≤ h) :
    ((pairs n h h).filter (fun pq => ¬ IsGood n pq)).card = (pairs n (h - 1) (h + 1)).card := by
  apply Finset.card_nbij' (fun pq => swp (hit pq (-1)) pq) (fun pq => swp (hit pq 1) pq)
  · intro pq hpq
    simp only [Finset.coe_filter, Set.mem_ofPred_eq] at hpq
    obtain ⟨hp, hbad⟩ := hpq
    obtain ⟨⟨l1, c1⟩, ⟨l2, c2⟩⟩ := mem_pairs.mp hp
    simp only [IsGood, Finset.mem_range, not_forall, not_le] at hbad
    obtain ⟨s, hs, hneg⟩ := hbad
    obtain ⟨t0, ht0, hft0⟩ := ivt (fun s => -dif pq s)
      (fun s => by have := dif_step pq s; omega) 1 (by simp [dif_zero]) s (by omega)
    have hex : ∃ s, dif pq s = -1 := ⟨t0, by omega⟩
    obtain ⟨hh1, -⟩ := hit_spec hex
    have hle : hit pq (-1) ≤ n := by
      have := Nat.sInf_le (show t0 ∈ {s | dif pq s = -1} by simp; omega)
      unfold hit; omega
    obtain ⟨cs1, cs2⟩ := count_swp (hit pq (-1)) pq
    obtain ⟨ls1, ls2⟩ := length_swp (pq := pq) hle l1 l2
    simp only [Finset.mem_coe]
    rw [mem_pairs]
    refine ⟨⟨ls1, ?_⟩, ⟨ls2, ?_⟩⟩ <;> omega
  · intro pq hpq
    simp only [Finset.mem_coe] at hpq
    obtain ⟨⟨l1, c1⟩, ⟨l2, c2⟩⟩ := mem_pairs.mp hpq
    have hn : dif pq n = 2 := by
      unfold dif; rw [pc_of_le (by omega), pc_of_le (by omega)]; omega
    obtain ⟨t0, ht0, hft0⟩ := ivt (fun s => dif pq s)
      (fun s => (dif_step pq s).1) 1 (by simp [dif_zero]) n (by omega)
    have hex : ∃ s, dif pq s = 1 := ⟨t0, hft0⟩
    obtain ⟨hh1, -⟩ := hit_spec hex
    have hle : hit pq 1 ≤ n := le_trans (Nat.sInf_le hft0) ht0
    obtain ⟨cs1, cs2⟩ := count_swp (hit pq 1) pq
    obtain ⟨ls1, ls2⟩ := length_swp (pq := pq) hle l1 l2
    simp only [Finset.coe_filter, Set.mem_ofPred_eq]
    refine ⟨mem_pairs.mpr ⟨⟨ls1, ?_⟩, ⟨ls2, ?_⟩⟩, ?_⟩
    · omega
    · omega
    · simp only [IsGood, Finset.mem_range, not_forall, not_le]
      refine ⟨hit pq 1, by omega, ?_⟩
      rw [dif_swp (by omega) (by omega) le_rfl, hh1]
      norm_num
  · intro pq hpq
    simp only [Finset.coe_filter, Set.mem_ofPred_eq] at hpq
    obtain ⟨hp, hbad⟩ := hpq
    obtain ⟨⟨l1, c1⟩, ⟨l2, c2⟩⟩ := mem_pairs.mp hp
    simp only [IsGood, Finset.mem_range, not_forall, not_le] at hbad
    obtain ⟨s, hs, hneg⟩ := hbad
    obtain ⟨t0, ht0, hft0⟩ := ivt (fun s => -dif pq s)
      (fun s => by have := dif_step pq s; omega) 1 (by simp [dif_zero]) s (by omega)
    have hex : ∃ s, dif pq s = -1 := ⟨t0, by omega⟩
    obtain ⟨hh1, hmin⟩ := hit_spec hex
    have hle : hit pq (-1) ≤ n := by
      have := Nat.sInf_le (show t0 ∈ {s | dif pq s = -1} by simp; omega)
      unfold hit; omega
    simp only
    have := hit_swp (pq := pq) (by omega) (by omega) hh1 hmin
    rw [neg_neg] at this
    rw [this, swp_swp (by omega) (by omega)]
  · intro pq hpq
    simp only [Finset.mem_coe] at hpq
    obtain ⟨⟨l1, c1⟩, ⟨l2, c2⟩⟩ := mem_pairs.mp hpq
    have hn : dif pq n = 2 := by
      unfold dif; rw [pc_of_le (by omega), pc_of_le (by omega)]; omega
    obtain ⟨t0, ht0, hft0⟩ := ivt (fun s => dif pq s)
      (fun s => (dif_step pq s).1) 1 (by simp [dif_zero]) n (by omega)
    have hex : ∃ s, dif pq s = 1 := ⟨t0, hft0⟩
    obtain ⟨hh1, hmin⟩ := hit_spec hex
    have hle : hit pq 1 ≤ n := le_trans (Nat.sInf_le hft0) ht0
    simp only
    rw [hit_swp (pq := pq) (by omega) (by omega) hh1 hmin, swp_swp (by omega) (by omega)]

/-- The ballot count of allowed pairs, equation (2) of the proof. -/
theorem card_goodPairs (n h : ℕ) :
    ((goodPairs n h).card : ℤ) =
      binomZ n h ^ 2 - binomZ n ((h : ℤ) - 1) * binomZ n ((h : ℤ) + 1) := by
  have htot := Finset.card_filter_add_card_filter_not (s := pairs n h h) (IsGood n)
  have hpairs : ∀ a b, (pairs n a b).card = n.choose a * n.choose b := fun a b => by
    rw [pairs, Finset.card_product, card_binWords, card_binWords]
  rcases Nat.eq_zero_or_pos h with rfl | hh
  · have hbad : (pairs n 0 0).filter (fun pq => ¬ IsGood n pq) = ∅ := by
      apply Finset.filter_false_of_mem
      intro pq hpq
      obtain ⟨⟨-, c1⟩, -⟩ := mem_pairs.mp hpq
      simp only [not_not, IsGood]
      intro s _
      have := pc_le_count pq.1 s
      have := pc_nonneg pq.2 s
      unfold dif
      rw [c1] at *
      push_cast at *
      omega
    rw [hbad, Finset.card_empty, add_zero, hpairs] at htot
    unfold goodPairs
    have e1 : binomZ (n : ℤ) (((0 : ℕ) : ℤ) - 1) = 0 := by
      unfold binomZ
      split_ifs
      · omega
      · rfl
    rw [htot, e1, binomZ_nat]
    push_cast
    ring
  · rw [card_bad n h hh, hpairs, hpairs] at htot
    unfold goodPairs
    have e : ((h : ℤ) - 1) = ((h - 1 : ℕ) : ℤ) := by omega
    rw [e, show ((h : ℤ) + 1) = ((h + 1 : ℕ) : ℤ) by push_cast; ring, binomZ_nat, binomZ_nat,
      binomZ_nat]
    have := congrArg (fun x : ℕ => (x : ℤ)) htot
    push_cast at this
    linarith


/-! The cyclic word and its window walk -/

section Cyclic

variable {m : ℕ} {u v : List Bool}

theorem length_crossWord (hm : 2 ≤ m) (hu : u.length = m - 2) (hv : v.length = m) :
    (crossWord u v).length = 2 * m := by
  simp [crossWord, hu, hv]
  omega

theorem wBit_le_one (i : ℕ) : wBit m u v i ≤ 1 := by
  unfold wBit
  exact Bool.toNat_le _

theorem wBit_zero : wBit m u v 0 = 0 := by
  simp [wBit, crossWord]

theorem wBit_u (hm : 3 ≤ m) (hu : u.length = m - 2) (hv : v.length = m) {t : ℕ}
    (ht : t < m - 2) : wBit m u v (t + 1) = (u.getD t false).toNat := by
  unfold wBit crossWord
  rw [Nat.mod_eq_of_lt (by omega), List.getD_cons_succ, List.getD_append _ _ _ _ (by omega)]

theorem wBit_mid (hm : 3 ≤ m) (hu : u.length = m - 2) (hv : v.length = m) :
    wBit m u v (m - 1) = 1 := by
  unfold wBit crossWord
  rw [Nat.mod_eq_of_lt (by omega), show m - 1 = (m - 2) + 1 by omega, List.getD_cons_succ,
    List.getD_append_right _ _ _ _ (by omega), hu, Nat.sub_self]
  rfl

theorem wBit_v (hm : 3 ≤ m) (hu : u.length = m - 2) (hv : v.length = m) {t : ℕ}
    (ht : t < m) : wBit m u v (t + m) = (v.getD t false).toNat := by
  unfold wBit crossWord
  rw [Nat.mod_eq_of_lt (by omega), show t + m = (t + m - 1) + 1 by omega, List.getD_cons_succ,
    List.getD_append_right _ _ _ _ (by omega), hu, show t + m - 1 - (m - 2) = t + 1 by omega,
    List.getD_cons_succ]

theorem wBit_period (i : ℕ) : wBit m u v (i + 2 * m) = wBit m u v i := by
  simp [wBit, Nat.add_mod_right]

theorem window_succ (i : ℕ) :
    window m u v (i + 1) + wBit m u v i = window m u v i + wBit m u v (i + (m - 1)) := by
  unfold window
  have h1 := Finset.sum_range_succ' (fun t => wBit m u v (i + t)) (m - 1)
  have h2 := Finset.sum_range_succ (fun t => wBit m u v (i + t)) (m - 1)
  rw [add_zero] at h1
  have e : ∑ t ∈ Finset.range (m - 1), wBit m u v (i + (t + 1)) =
      ∑ t ∈ Finset.range (m - 1), wBit m u v (i + 1 + t) :=
    Finset.sum_congr rfl (fun t _ => by rw [show i + (t + 1) = i + 1 + t by omega])
  omega

theorem window_period (i : ℕ) : window m u v (i + 2 * m) = window m u v i := by
  unfold window
  apply Finset.sum_congr rfl
  intro t _
  rw [show i + 2 * m + t = i + t + 2 * m by omega, wBit_period]

theorem sum_getD (l : List Bool) (s : ℕ) :
    ∑ t ∈ Finset.range s, (l.getD t false).toNat = (l.take s).count true := by
  induction s with
  | zero => simp
  | succ s ih =>
    rw [Finset.sum_range_succ, ih, List.take_add_one, List.count_append, List.getD_eq_getElem?_getD]
    rcases l[s]? with _ | b
    · simp
    · cases b <;> simp

/-- The telescoped window walk. -/
theorem window_tele (i : ℕ) :
    window m u v i + ∑ t ∈ Finset.range i, wBit m u v t =
      window m u v 0 + ∑ t ∈ Finset.range i, wBit m u v (t + (m - 1)) := by
  induction i with
  | zero => simp
  | succ i ih =>
    rw [Finset.sum_range_succ, Finset.sum_range_succ]
    have := window_succ (m := m) (u := u) (v := v) i
    omega

theorem window_zero (hm : 3 ≤ m) (hu : u.length = m - 2) (hv : v.length = m) :
    window m u v 0 = u.count true := by
  unfold window
  rw [show m - 1 = (m - 2) + 1 by omega, Finset.sum_range_succ']
  simp only [zero_add]
  rw [wBit_zero, add_zero]
  rw [Finset.sum_congr rfl (fun t ht => wBit_u hm hu hv (Finset.mem_range.mp ht)), sum_getD,
    List.take_of_length_le (by omega)]

theorem sum_wBit_lo (hm : 3 ≤ m) (hu : u.length = m - 2) (hv : v.length = m) {j : ℕ}
    (hj : j ≤ m - 2) : ∑ t ∈ Finset.range (j + 1), wBit m u v t = (u.take j).count true := by
  rw [Finset.sum_range_succ', wBit_zero, add_zero,
    Finset.sum_congr rfl (fun t ht => wBit_u hm hu hv (by have := Finset.mem_range.mp ht; omega)),
    sum_getD]

theorem sum_wBit_hi (hm : 3 ≤ m) (hu : u.length = m - 2) (hv : v.length = m) {j : ℕ}
    (hj : j ≤ m) :
    ∑ t ∈ Finset.range (j + 1), wBit m u v (t + (m - 1)) = (v.take j).count true + 1 := by
  rw [Finset.sum_range_succ', zero_add, wBit_mid hm hu hv]
  have e : ∀ t ∈ Finset.range j, wBit m u v (t + 1 + (m - 1)) = (v.getD t false).toNat := by
    intro t ht
    rw [show t + 1 + (m - 1) = t + m by omega, wBit_v hm hu hv (by have := Finset.mem_range.mp ht; omega)]
  rw [Finset.sum_congr rfl e, sum_getD]

/-- `W_{j+1} = k + |v_{<j}|_1 - |u_{<j}|_1` while `j ≤ m - 2`. -/
theorem window_eq (hm : 3 ≤ m) (hu : u.length = m - 2) (hv : v.length = m) {j : ℕ}
    (hj : j ≤ m - 2) :
    (window m u v (j + 1) : ℤ) = u.count true + 1 + pc v j - pc u j := by
  have h := window_tele (m := m) (u := u) (v := v) (j + 1)
  rw [sum_wBit_lo hm hu hv hj, sum_wBit_hi hm hu hv (by omega), window_zero hm hu hv] at h
  unfold pc
  omega

end Cyclic

/-! The first down-crossing of a walk -/

/-- The return condition on an integer walk `W` with letters `B`. -/
def Cond (W B : ℕ → ℤ) (a : ℕ) (k : ℤ) (i : ℕ) : Prop :=
  W i = k ∧ B i = 1 ∧ B (i + a) = 0

theorem exists_cond (W B : ℕ → ℤ) (a N : ℕ) (k : ℤ)
    (hrec : ∀ i, W (i + 1) + B i = W i + B (i + a)) (hB : ∀ i, 0 ≤ B i ∧ B i ≤ 1)
    (h1 : W 1 = k) (hN1 : 1 ≤ N) (hN : W N = k - 1) :
    ∃ j, 0 < j ∧ j < N ∧ Cond W B a k j := by
  classical
  have hN2 : 2 ≤ N := by
    rcases Nat.lt_or_ge N 2 with h | h
    · rw [show N = 1 by omega, h1] at hN
      omega
    · exact h
  have hex : ∃ j, 1 ≤ j ∧ W (j + 1) ≤ k - 1 := ⟨N - 1, by omega, by
    rw [show N - 1 + 1 = N by omega, hN]⟩
  obtain ⟨j, hjdef⟩ : ∃ j, j = Nat.find hex := ⟨_, rfl⟩
  obtain ⟨hj1, hjW⟩ := Nat.find_spec hex
  rw [← hjdef] at hj1 hjW
  have hjk : k ≤ W j := by
    rcases Nat.lt_or_ge j 2 with hlt | hge
    · rw [show j = 1 by omega, h1]
    · have := Nat.find_min hex (show j - 1 < Nat.find hex by omega)
      simp only [not_and, not_le] at this
      have h' := this (by omega)
      rw [show j - 1 + 1 = j by omega] at h'
      omega
  have hjN : j ≤ N - 1 := hjdef ▸ Nat.find_min' hex ⟨by omega, by rw [show N - 1 + 1 = N by omega, hN]⟩
  have hr := hrec j
  have hb1 := hB j
  have hb2 := hB (j + a)
  refine ⟨j, by omega, by omega, ?_, ?_, ?_⟩ <;> omega

theorem first_cross_iff (W B : ℕ → ℤ) (a : ℕ) (k : ℤ)
    (hrec : ∀ i, W (i + 1) + B i = W i + B (i + a)) (hB : ∀ i, 0 ≤ B i ∧ B i ≤ 1)
    (h1 : W 1 = k) (r : ℕ) :
    (Cond W B a k r ∧ ∀ i, 0 < i → i < r → ¬ Cond W B a k i) ↔
      (Cond W B a k r ∧ ∀ i, 1 ≤ i → i ≤ r → k ≤ W i) := by
  constructor
  · rintro ⟨hc, hmin⟩
    refine ⟨hc, fun i hi => ?_⟩
    induction i, hi using Nat.le_induction with
    | base => intro; rw [h1]
    | succ i hi ih =>
      intro hir
      have hk := ih (by omega)
      by_contra hlt
      have hr := hrec i
      have hb1 := hB i
      have hb2 := hB (i + a)
      exact hmin i (by omega) (by omega) ⟨by omega, by omega, by omega⟩
  · rintro ⟨hc, hge⟩
    refine ⟨hc, fun i hi hir ⟨hW, hb1, hb2⟩ => ?_⟩
    have := hge (i + 1) (by omega) (by omega)
    have := hrec i
    omega


/-! The return of a crossing pair -/

section Return

variable {m k : ℕ} {u v : List Bool}

theorem mem_crossSpace {x : List Bool × List Bool} :
    x ∈ crossSpace m k ↔ (x.1.length = m - 2 ∧ x.1.count true = k - 1) ∧
      (x.2.length = m ∧ x.2.count true = k) := by
  simp [crossSpace, mem_binWords]

/-- The window walk in `ℤ`. -/
def Wz (m : ℕ) (u v : List Bool) (i : ℕ) : ℤ := (window m u v i : ℤ)

/-- The letters in `ℤ`. -/
def Bz (m : ℕ) (u v : List Bool) (i : ℕ) : ℤ := (wBit m u v i : ℤ)

theorem Wz_rec (i : ℕ) : Wz m u v (i + 1) + Bz m u v i = Wz m u v i + Bz m u v (i + (m - 1)) := by
  unfold Wz Bz
  exact_mod_cast window_succ i

theorem Bz_range (i : ℕ) : 0 ≤ Bz m u v i ∧ Bz m u v i ≤ 1 := by
  unfold Bz
  exact ⟨by positivity, by exact_mod_cast wBit_le_one i⟩

theorem isReturn_iff (i : ℕ) :
    IsReturn m k u v i ↔ Cond (Wz m u v) (Bz m u v) (m - 1) k i := by
  unfold IsReturn Cond Wz Bz
  constructor
  · rintro ⟨h1, h2, h3⟩
    exact ⟨by exact_mod_cast h1, by exact_mod_cast h2, by exact_mod_cast h3⟩
  · rintro ⟨h1, h2, h3⟩
    exact ⟨by exact_mod_cast h1, by exact_mod_cast h2, by exact_mod_cast h3⟩

theorem Wz_one (hm : 3 ≤ m) (hk : 2 ≤ k) (hu : u.length = m - 2) (hcu : u.count true = k - 1)
    (hv : v.length = m) : Wz m u v 1 = k := by
  unfold Wz
  rw [window_eq hm hu hv (j := 0) (by omega), hcu, pc_zero, pc_zero]
  omega

theorem Wz_end (hm : 3 ≤ m) (hk : 2 ≤ k) (hu : u.length = m - 2) (hcu : u.count true = k - 1)
    (hv : v.length = m) : Wz m u v (2 * m) = k - 1 := by
  unfold Wz
  have := window_period (m := m) (u := u) (v := v) 0
  rw [zero_add] at this
  rw [this, window_zero hm hu hv, hcu]
  omega

/-- "Such an r exists and is less than 2m": the infimum is attained. -/
theorem retR_spec (hm : 3 ≤ m) (hk : 2 ≤ k) (hu : u.length = m - 2)
    (hcu : u.count true = k - 1) (hv : v.length = m) :
    IsLeast {i | 0 < i ∧ IsReturn m k u v i} (retR m k u v) ∧ retR m k u v < 2 * m := by
  obtain ⟨j, hj0, hjN, hj⟩ := exists_cond (Wz m u v) (Bz m u v) (m - 1) (2 * m) k Wz_rec Bz_range
    (Wz_one hm hk hu hcu hv) (by omega) (Wz_end hm hk hu hcu hv)
  have hmem : j ∈ {i | 0 < i ∧ IsReturn m k u v i} := ⟨hj0, (isReturn_iff j).mpr hj⟩
  refine ⟨⟨Nat.sInf_mem ⟨j, hmem⟩, fun i hi => Nat.sInf_le hi⟩, ?_⟩
  exact lt_of_le_of_lt (Nat.sInf_le hmem) hjN

theorem retR_eq_iff (hm : 3 ≤ m) (hk : 2 ≤ k) (hu : u.length = m - 2)
    (hcu : u.count true = k - 1) (hv : v.length = m) {r : ℕ} (hr : 1 ≤ r) :
    retR m k u v = r ↔ (Cond (Wz m u v) (Bz m u v) (m - 1) k r ∧
      ∀ i, 1 ≤ i → i ≤ r → (k : ℤ) ≤ Wz m u v i) := by
  rw [← first_cross_iff (Wz m u v) (Bz m u v) (m - 1) k Wz_rec Bz_range (Wz_one hm hk hu hcu hv)]
  obtain ⟨⟨hmem, hlow⟩, -⟩ := retR_spec hm hk hu hcu hv
  constructor
  · rintro rfl
    refine ⟨(isReturn_iff _).mp hmem.2, fun i hi hir hc => ?_⟩
    have := hlow ⟨hi, (isReturn_iff i).mpr hc⟩
    omega
  · rintro ⟨hc, hmin⟩
    apply le_antisymm (hlow ⟨by omega, (isReturn_iff r).mpr hc⟩)
    by_contra hlt
    exact hmin _ hmem.1 (by omega) ((isReturn_iff _).mp hmem.2)

theorem toNat_eq_one_iff (b : Bool) : ((b.toNat : ℕ) : ℤ) = 1 ↔ b = true := by
  cases b <;> simp

theorem toNat_eq_zero_iff (b : Bool) : ((b.toNat : ℕ) : ℤ) = 0 ↔ b = false := by
  cases b <;> simp

/-- The return type `(r, h) = (j + 1, h0)` read off the two prefixes. -/
theorem type_iff (hm : 3 ≤ m) (hk : 2 ≤ k) (hu : u.length = m - 2)
    (hcu : u.count true = k - 1) (hv : v.length = m) {j h0 : ℕ} (hj : j + 1 ≤ m - 2) :
    (retR m k u v = j + 1 ∧ retH m k u v = h0) ↔
      (u.getD j false = true ∧ v.getD j false = false ∧ pc u j = h0 ∧ pc v j = h0 ∧
        ∀ s ≤ j, pc u s ≤ pc v s) := by
  have hW : ∀ s ≤ j, Wz m u v (s + 1) = k + pc v s - pc u s := fun s hs => by
    unfold Wz
    rw [window_eq hm hu hv (by omega), hcu]
    omega
  have hB1 : Bz m u v (j + 1) = ((u.getD j false).toNat : ℤ) := by
    unfold Bz
    rw [wBit_u hm hu hv (by omega)]
  have hB2 : Bz m u v (j + 1 + (m - 1)) = ((v.getD j false).toNat : ℤ) := by
    unfold Bz
    rw [show j + 1 + (m - 1) = j + m by omega, wBit_v hm hu hv (by omega)]
  have hH : retR m k u v = j + 1 → (retH m k u v : ℤ) = pc u j := fun h => by
    unfold retH
    rw [h, sum_wBit_lo hm hu hv (by omega)]
    rfl
  have hpre : (∀ i, 1 ≤ i → i ≤ j + 1 → (k : ℤ) ≤ Wz m u v i) ↔ ∀ s ≤ j, pc u s ≤ pc v s := by
    constructor
    · intro h s hs
      have := h (s + 1) (by omega) (by omega)
      rw [hW s hs] at this
      omega
    · intro h i hi hij
      obtain ⟨s, rfl⟩ : ∃ s, i = s + 1 := ⟨i - 1, by omega⟩
      rw [hW s (by omega)]
      have := h s (by omega)
      omega
  have hR : retR m k u v = j + 1 ↔ ((pc v j = pc u j ∧ u.getD j false = true ∧
      v.getD j false = false) ∧ ∀ s ≤ j, pc u s ≤ pc v s) := by
    rw [retR_eq_iff hm hk hu hcu hv (by omega), hpre]
    unfold Cond
    rw [hW j le_rfl, hB1, hB2, toNat_eq_one_iff, toNat_eq_zero_iff]
    constructor
    · rintro ⟨⟨h1, h2, h3⟩, h4⟩
      exact ⟨⟨by omega, h2, h3⟩, h4⟩
    · rintro ⟨⟨h1, h2, h3⟩, h4⟩
      exact ⟨⟨by omega, h2, h3⟩, h4⟩
  constructor
  · rintro ⟨hr, hh⟩
    have := hH hr
    obtain ⟨⟨h1, h2, h3⟩, h4⟩ := hR.mp hr
    exact ⟨h2, h3, by omega, by omega, h4⟩
  · rintro ⟨h2, h3, h4, h5, h6⟩
    have hr := hR.mpr ⟨⟨by omega, h2, h3⟩, h6⟩
    have := hH hr
    exact ⟨hr, by omega⟩

end Return


/-! The exact return-type counts -/

theorem split_at {l : List Bool} {j : ℕ} (h : j < l.length) :
    l = l.take j ++ l.getD j false :: l.drop (j + 1) := by
  rw [List.getD_eq_getElem _ _ h, ← List.drop_eq_getElem_cons h, List.take_append_drop]

theorem pc_append {P X : List Bool} {s : ℕ} (hs : s ≤ P.length) : pc (P ++ X) s = pc P s := by
  unfold pc
  rw [List.take_append_of_le_length hs]

theorem card_crossSpace (m k : ℕ) :
    (crossSpace m k).card = (m - 2).choose (k - 1) * m.choose k := by
  rw [crossSpace, Finset.card_product, card_binWords, card_binWords]

/-- The type class `(j + 1, h0)` splits as allowed prefix pairs times the
two free suffixes. -/
theorem typeCount_eq {m k : ℕ} (hm : 3 ≤ m) (hk : 2 ≤ k) {j h0 : ℕ} (hj : j + 1 ≤ m - 2) :
    typeCount m k (j + 1) h0 = (goodPairs j h0).card *
      (shiftWords (m - 2 - (j + 1)) (h0 + 1) (k - 1)).card *
      (shiftWords (m - (j + 1)) h0 k).card := by
  unfold typeCount
  rw [← Finset.card_product, ← Finset.card_product]
  apply Finset.card_nbij'
    (fun x => (((x.1.take j, x.2.take j), x.1.drop (j + 1)), x.2.drop (j + 1)))
    (fun y => (y.1.1.1 ++ true :: y.1.2, y.1.1.2 ++ false :: y.2))
  · intro x hx
    rw [Finset.mem_coe, Finset.mem_filter, mem_crossSpace] at hx
    obtain ⟨⟨⟨hu, hcu⟩, ⟨hv, hcv⟩⟩, ht⟩ := hx
    obtain ⟨g1, g2, g3, g4, g5⟩ := (type_iff hm hk hu hcu hv hj).mp ht
    have su := congrArg (List.count true) (split_at (l := x.1) (j := j) (by omega))
    have sv := congrArg (List.count true) (split_at (l := x.2) (j := j) (by omega))
    rw [g1, List.count_append, List.count_cons_self] at su
    have e : (false :: x.2.drop (j + 1)).count true = (x.2.drop (j + 1)).count true := by simp
    rw [g2, List.count_append, e] at sv
    unfold pc at g3 g4
    simp only [Finset.mem_coe, Finset.mem_product, goodPairs, Finset.mem_filter, mem_pairs,
      mem_shiftWords, List.length_take, List.length_drop]
    refine ⟨⟨⟨⟨⟨by omega, by omega⟩, ⟨by omega, by omega⟩⟩, ?_⟩, by omega, by omega⟩, by omega,
      by omega⟩
    intro s hs
    have := g5 s (by have := Finset.mem_range.mp hs; omega)
    unfold dif
    simp only
    rw [pc_take (by have := Finset.mem_range.mp hs; omega),
      pc_take (by have := Finset.mem_range.mp hs; omega)]
    omega
  · intro y hy
    simp only [Finset.mem_coe, Finset.mem_product, goodPairs, Finset.mem_filter, mem_pairs,
      mem_shiftWords] at hy
    obtain ⟨⟨⟨⟨⟨lP, cP⟩, ⟨lQ, cQ⟩⟩, hg⟩, ls, cs⟩, lt, ct⟩ := hy
    have hu : (y.1.1.1 ++ true :: y.1.2).length = m - 2 := by simp [lP, ls]; omega
    have hcu : (y.1.1.1 ++ true :: y.1.2).count true = k - 1 := by
      simp [List.count_append, cP]; omega
    have hv : (y.1.1.2 ++ false :: y.2).length = m := by simp [lQ, lt]; omega
    have hcv : (y.1.1.2 ++ false :: y.2).count true = k := by
      simp [List.count_append, cQ]; omega
    rw [Finset.mem_coe, Finset.mem_filter, mem_crossSpace]
    refine ⟨⟨⟨hu, hcu⟩, ⟨hv, hcv⟩⟩, (type_iff hm hk hu hcu hv hj).mpr ⟨?_, ?_, ?_, ?_, ?_⟩⟩
    · rw [List.getD_append_right _ _ _ _ (by omega), lP, Nat.sub_self]
      rfl
    · rw [List.getD_append_right _ _ _ _ (by omega), lQ, Nat.sub_self]
      rfl
    · rw [pc_append (by omega), pc_of_le (by omega), cP]
    · rw [pc_append (by omega), pc_of_le (by omega), cQ]
    · intro s hs
      rw [pc_append (by omega), pc_append (by omega)]
      have := hg s (Finset.mem_range.mpr (by omega))
      unfold dif at this
      omega
  · intro x hx
    rw [Finset.mem_coe, Finset.mem_filter, mem_crossSpace] at hx
    obtain ⟨⟨⟨hu, hcu⟩, ⟨hv, hcv⟩⟩, ht⟩ := hx
    obtain ⟨g1, g2, -, -, -⟩ := (type_iff hm hk hu hcu hv hj).mp ht
    have su := split_at (l := x.1) (j := j) (by omega)
    have sv := split_at (l := x.2) (j := j) (by omega)
    rw [g1] at su
    rw [g2] at sv
    simp only
    rw [← su, ← sv]
  · intro y hy
    simp only [Finset.mem_coe, Finset.mem_product, goodPairs, Finset.mem_filter, mem_pairs,
      mem_shiftWords] at hy
    obtain ⟨⟨⟨⟨⟨lP, -⟩, ⟨lQ, -⟩⟩, -⟩, -, -⟩, -, -⟩ := hy
    simp only
    rw [List.take_left' lP, List.take_left' lQ]
    simp [List.drop_append, lP, lQ, List.drop_eq_nil_of_le (show y.1.1.1.length ≤ j + 1 by omega),
      List.drop_eq_nil_of_le (show y.1.1.2.length ≤ j + 1 by omega)]

/-- The card's count identity for `1 ≤ r0 ≤ m - 2`, `h0 ≤ r0 - 1`. -/
theorem typeCount_formula {m k : ℕ} (hm : 3 ≤ m) (hk : 2 ≤ k) {r0 h0 : ℕ} (hr1 : 1 ≤ r0)
    (hr2 : r0 ≤ m - 2) :
    (typeCount m k r0 h0 : ℤ) =
      (binomZ ((r0 : ℤ) - 1) h0 ^ 2 -
          binomZ ((r0 : ℤ) - 1) ((h0 : ℤ) - 1) * binomZ ((r0 : ℤ) - 1) ((h0 : ℤ) + 1)) *
        binomZ ((m : ℤ) - 2 - r0) ((k : ℤ) - 2 - h0) *
        binomZ ((m : ℤ) - r0) ((k : ℤ) - h0) := by
  obtain ⟨j, rfl⟩ : ∃ j, r0 = j + 1 := ⟨r0 - 1, by omega⟩
  rw [typeCount_eq hm hk hr2]
  push_cast
  rw [card_goodPairs, card_shiftWords, card_shiftWords]
  rw [show ((m - 2 - (j + 1) : ℕ) : ℤ) = (m : ℤ) - 2 - ((j : ℤ) + 1) by omega,
    show ((k - 1 : ℕ) : ℤ) - ((h0 + 1 : ℕ) : ℤ) = (k : ℤ) - 2 - h0 by omega,
    show ((m - (j + 1) : ℕ) : ℤ) = (m : ℤ) - ((j : ℤ) + 1) by omega,
    show (j : ℤ) + 1 - 1 = j by ring]


/-! The long-return probability, equation (3) -/

theorem binomZ_pred (n j : ℕ) (hj : j ≤ n) :
    (binomZ n ((j : ℤ) - 1) : ℚ) * ((n : ℚ) - j + 1) = (n.choose j : ℚ) * j := by
  rcases j with _ | i
  · unfold binomZ
    split_ifs
    · omega
    · simp
  · rw [show ((i + 1 : ℕ) : ℤ) - 1 = (i : ℤ) by push_cast; ring, binomZ_nat]
    have h := Nat.choose_succ_right_eq n i
    have h' : ((n.choose (i + 1) : ℕ) : ℚ) * ((i : ℚ) + 1) = (n.choose i : ℚ) * ((n : ℚ) - i) := by
      have := congrArg (Nat.cast : ℕ → ℚ) h
      push_cast [Nat.cast_sub (show i ≤ n by omega)] at this
      exact this
    push_cast
    linarith

theorem prob_long {m k : ℕ} (hm : 3 ≤ m) (hk : 2 ≤ k) (hkm : k ≤ m - 1) :
    (typeCount m k (m - 2) (k - 2) : ℚ) / (crossSpace m k).card =
      ((k : ℚ) * ((k : ℚ) - 1)) / ((m : ℚ) * ((m : ℚ) - 1) * ((m : ℚ) - 2)) := by
  obtain ⟨n, rfl⟩ : ∃ n, m = n + 3 := ⟨m - 3, by omega⟩
  obtain ⟨j, rfl⟩ : ∃ j, k = j + 2 := ⟨k - 2, by omega⟩
  have hjn : j ≤ n := by omega
  have hT := typeCount_formula (m := n + 3) (k := j + 2) (r0 := n + 1) (h0 := j) hm hk
    (by omega) (by omega)
  rw [show ((n + 1 : ℕ) : ℤ) - 1 = (n : ℤ) by push_cast; ring,
    show ((n + 3 : ℕ) : ℤ) - 2 - ((n + 1 : ℕ) : ℤ) = 0 by push_cast; ring,
    show ((j + 2 : ℕ) : ℤ) - 2 - (j : ℤ) = 0 by push_cast; ring,
    show ((n + 3 : ℕ) : ℤ) - ((n + 1 : ℕ) : ℤ) = 2 by push_cast; ring,
    show ((j + 2 : ℕ) : ℤ) - (j : ℤ) = 2 by push_cast; ring,
    show ((j : ℤ) + 1) = ((j + 1 : ℕ) : ℤ) by push_cast; ring, binomZ_nat, binomZ_nat] at hT
  have b00 : binomZ 0 0 = 1 := by decide
  have b22 : binomZ 2 2 = 1 := by decide
  rw [b00, b22, mul_one, mul_one] at hT
  rw [show n + 3 - 2 = n + 1 by omega, show j + 2 - 2 = j by omega, card_crossSpace,
    show n + 3 - 2 = n + 1 by omega, show j + 2 - 1 = j + 1 by omega]
  have hTq : (typeCount (n + 3) (j + 2) (n + 1) j : ℚ) =
      (n.choose j : ℚ) ^ 2 - (binomZ n ((j : ℤ) - 1) : ℚ) * (n.choose (j + 1) : ℚ) := by
    exact_mod_cast hT
  rw [hTq]
  have he := binomZ_pred n j hjn
  have hf : ((n.choose (j + 1) : ℕ) : ℚ) * ((j : ℚ) + 1) = (n.choose j : ℚ) * ((n : ℚ) - j) := by
    have := congrArg (Nat.cast : ℕ → ℚ) (Nat.choose_succ_right_eq n j)
    push_cast [Nat.cast_sub hjn] at this
    exact this
  have hg : ((n + 1 : ℚ)) * (n.choose j : ℚ) = ((n + 1).choose (j + 1) : ℚ) * ((j : ℚ) + 1) := by
    exact_mod_cast Nat.add_one_mul_choose_eq n j
  have hh1 : (n.choose j : ℚ) * ((n : ℚ) + 1) = ((n + 1).choose j : ℚ) * ((n : ℚ) + 1 - j) := by
    have := congrArg (Nat.cast : ℕ → ℚ) (Nat.choose_mul_succ_eq n j)
    push_cast [Nat.cast_sub (show j ≤ n + 1 by omega)] at this
    exact this
  have hh2 : ((n + 2 : ℚ)) * ((n + 1).choose j : ℚ) = ((n + 2).choose (j + 1) : ℚ) * ((j : ℚ) + 1) := by
    exact_mod_cast Nat.add_one_mul_choose_eq (n + 1) j
  have hh3 : ((n + 3 : ℚ)) * ((n + 2).choose (j + 1) : ℚ) =
      ((n + 3).choose (j + 2) : ℚ) * ((j : ℚ) + 2) := by
    exact_mod_cast Nat.add_one_mul_choose_eq (n + 2) (j + 1)
  have hc : (0 : ℚ) < n.choose j := by exact_mod_cast Nat.choose_pos hjn
  have hnj : (0 : ℚ) < (n : ℚ) - j + 1 := by
    have : (j : ℚ) ≤ n := by exact_mod_cast hjn
    linarith
  have hj1 : (0 : ℚ) < (j : ℚ) + 1 := by positivity
  have hj2 : (0 : ℚ) < (j : ℚ) + 2 := by positivity
  set c := (n.choose j : ℚ)
  have e1 : (binomZ n ((j : ℤ) - 1) : ℚ) = c * j / ((n : ℚ) - j + 1) := by
    rw [eq_div_iff hnj.ne']; exact he
  have e2 : ((n.choose (j + 1) : ℕ) : ℚ) = c * ((n : ℚ) - j) / ((j : ℚ) + 1) := by
    rw [eq_div_iff hj1.ne']; exact hf
  have e3 : ((n + 1).choose (j + 1) : ℚ) = (n + 1) * c / ((j : ℚ) + 1) := by
    rw [eq_div_iff hj1.ne']; linarith
  have e4 : ((n + 1).choose j : ℚ) = c * ((n : ℚ) + 1) / ((n : ℚ) - j + 1) := by
    rw [eq_div_iff hnj.ne']; linarith
  have e5 : ((n + 2).choose (j + 1) : ℚ) = (n + 2) * ((n + 1).choose j : ℚ) / ((j : ℚ) + 1) := by
    rw [eq_div_iff hj1.ne']; linarith
  have e6 : ((n + 3).choose (j + 2) : ℚ) = (n + 3) * ((n + 2).choose (j + 1) : ℚ) / ((j : ℚ) + 2) := by
    rw [eq_div_iff hj2.ne']; linarith
  push_cast
  rw [e1, e2, e3, e6, e5, e4, show ((n : ℚ) + 3 - 1) = n + 2 by ring,
    show (n : ℚ) + 3 - 2 = n + 1 by ring, show (j : ℚ) + 2 - 1 = j + 1 by ring]
  have : (0 : ℚ) < n + 1 := by positivity
  have : (0 : ℚ) < n + 2 := by positivity
  have : (0 : ℚ) < n + 3 := by positivity
  field_simp
  ring


/-! The deep-strip family and the moment obstruction, (4) -/

/-- Keeping the long-return class: `E[2^r] ≥ Pr(r = m-2, h = k-2) 2^(m-2)`. -/
theorem moment_ge {m k : ℕ} (hm : 3 ≤ m) (hk : 2 ≤ k) (hkm : k ≤ m - 1) :
    ((k : ℝ) * ((k : ℝ) - 1)) / ((m : ℝ) * ((m : ℝ) - 1) * ((m : ℝ) - 2)) * 2 ^ (m - 2) ≤
      momentTwoPow m k := by
  have hp := congrArg (Rat.cast : ℚ → ℝ) (prob_long hm hk hkm)
  push_cast at hp
  rw [← hp]
  have hN : (0 : ℝ) < (crossSpace m k).card := by
    rw [card_crossSpace]
    have := Nat.choose_pos (show k - 1 ≤ m - 2 by omega)
    have := Nat.choose_pos (show k ≤ m by omega)
    positivity
  unfold momentTwoPow
  rw [div_mul_eq_mul_div]
  apply div_le_div_of_nonneg_right _ hN.le
  unfold typeCount
  calc ((((crossSpace m k).filter
          (fun x => retR m k x.1 x.2 = m - 2 ∧ retH m k x.1 x.2 = k - 2)).card : ℝ) *
          2 ^ (m - 2))
      = ∑ x ∈ (crossSpace m k).filter
          (fun x => retR m k x.1 x.2 = m - 2 ∧ retH m k x.1 x.2 = k - 2),
          (2 : ℝ) ^ retR m k x.1 x.2 := by
        rw [Finset.sum_congr rfl (fun x hx => by rw [(Finset.mem_filter.mp hx).2.1]),
          Finset.sum_const, nsmul_eq_mul]
    _ ≤ ∑ x ∈ crossSpace m k, (2 : ℝ) ^ retR m k x.1 x.2 :=
        Finset.sum_le_sum_of_subset_of_nonneg (Finset.filter_subset _ _)
          (fun _ _ _ => by positivity)

theorem log_strip : (7 / 12 : ℝ) < Real.logb 3 2 := by
  rw [Real.logb, lt_div_iff₀ (Real.log_pos (by norm_num))]
  have h3 : Real.log ((3 : ℝ) ^ 7) < Real.log ((2 : ℝ) ^ 12) :=
    Real.log_lt_log (by norm_num) (by norm_num)
  rw [Real.log_pow, Real.log_pow] at h3
  push_cast at h3
  linarith

theorem deepFamily_holds : deepFamily := by
  intro n m k hn hm hk
  subst hm hk
  have hn' : (1 : ℝ) ≤ n := by exact_mod_cast hn
  refine ⟨by ring, by ring, ?_, ?_, ?_, ?_⟩
  · push_cast
    rw [lt_div_iff₀ (by positivity)]
    linarith
  · push_cast
    rw [show (2 * (7 * (n : ℝ))) / (2 * (12 * n)) = 7 / 12 by field_simp]
    exact log_strip
  · have h1 : (3 : ℤ) ^ (2 * (7 * n)) ≤ 2 ^ (23 * n) := by
      rw [show 2 * (7 * n) = 14 * n by ring, pow_mul, pow_mul]
      exact pow_le_pow_left₀ (by norm_num) (by norm_num) n
    have h2 : (2 : ℤ) ^ (23 * n) ≤ 2 ^ (2 * (12 * n) - 1) :=
      pow_le_pow_right₀ (by norm_num) (by omega)
    have h3 : (2 : ℤ) ^ (2 * (12 * n)) = 2 * 2 ^ (2 * (12 * n) - 1) := by
      rw [← pow_succ', show 2 * (12 * n) - 1 + 1 = 2 * (12 * n) by omega]
    linarith
  · have hmg := moment_ge (m := 12 * n) (k := 7 * n) (by omega) (by omega) (by omega)
    refine le_trans ?_ hmg
    rw [show (((2 * (12 * n) : ℕ) : ℝ) / 2) = ((12 * n : ℕ) : ℝ) by push_cast; ring,
      Real.rpow_natCast]
    have hX : (0 : ℝ) < 2 ^ (12 * n - 2) := by positivity
    rw [show (2 : ℝ) ^ (12 * n) = 4 * 2 ^ (12 * n - 2) by
      rw [show (4 : ℝ) = 2 ^ 2 by norm_num, ← pow_add, show 2 + (12 * n - 2) = 12 * n by omega]]
    push_cast
    rw [show 7 * (4 * (2 : ℝ) ^ (12 * n - 2)) / (48 * (2 * (12 * (n : ℝ)))) =
      7 / (288 * n) * 2 ^ (12 * n - 2) by field_simp; ring]
    apply mul_le_mul_of_nonneg_right _ hX.le
    have hd : 0 < 12 * (n : ℝ) * (12 * n - 1) * (12 * n - 2) :=
      mul_pos (mul_pos (by linarith) (by linarith)) (by linarith)
    rw [div_le_div_iff₀ (by positivity) hd]
    have : 0 ≤ (n : ℝ) * (12 * n ^ 2 + 6 * n - 1) := mul_nonneg (by linarith) (by nlinarith)
    nlinarith

theorem momentTail_holds : momentTail := by
  intro C d η hC _hd hη
  have hL : 0 < Real.log 2 := Real.log_pos (by norm_num)
  set b := (1 / 2 - η) * Real.log 2 with hbdef
  have hb : 0 < b := mul_pos (by linarith) hL
  have h24 : Filter.Tendsto (fun n : ℕ => (24 : ℝ) * n) Filter.atTop Filter.atTop :=
    tendsto_natCast_atTop_atTop.const_mul_atTop (by norm_num)
  have hlim := (tendsto_rpow_mul_exp_neg_mul_atTop_nhds_zero (d + 1) b hb).comp h24
  have hev := hlim.eventually (gt_mem_nhds (show (0 : ℝ) < 7 / (48 * C) by positivity))
  obtain ⟨n₀, hn₀⟩ := Filter.eventually_atTop.mp hev
  refine ⟨n₀, fun n m k hn hn1 hm hk => ?_⟩
  have hfam := (deepFamily_holds n m k hn1 hm hk).2.2.2.2.2
  refine lt_of_lt_of_le ?_ hfam
  have hspec := hn₀ n hn
  simp only [Function.comp] at hspec
  have hA : ((2 * m : ℕ) : ℝ) = 24 * n := by subst hm; push_cast; ring
  rw [hA]
  set A : ℝ := 24 * n with hAdef
  have hApos : 0 < A := by
    have : (1 : ℝ) ≤ n := by exact_mod_cast hn1
    rw [hAdef]; linarith
  rw [Real.rpow_add_one hApos.ne'] at hspec
  rw [Real.rpow_def_of_pos (by norm_num : (0 : ℝ) < 2),
    Real.rpow_def_of_pos (by norm_num : (0 : ℝ) < 2)]
  have hE : Real.exp (-b * A) =
      Real.exp (Real.log 2 * (η * A)) / Real.exp (Real.log 2 * (A / 2)) := by
    rw [← Real.exp_sub]
    congr 1
    rw [hbdef]
    ring
  rw [hE] at hspec
  have hP : 0 < A ^ d := Real.rpow_pos_of_pos hApos d
  have hE1 : 0 < Real.exp (Real.log 2 * (η * A)) := Real.exp_pos _
  have hE2 : 0 < Real.exp (Real.log 2 * (A / 2)) := Real.exp_pos _
  rw [mul_div_assoc', div_lt_div_iff₀ hE2 (by positivity)] at hspec
  rw [lt_div_iff₀ (by positivity)]
  nlinarith

/-- The general cell assembled. -/
theorem generalCell_holds : generalCell := by
  intro m k hm hk hkm
  refine ⟨card_crossSpace m k, fun x hx => ?_, fun r0 h0 hr1 hr2 _ => ?_, prob_long hm hk hkm⟩
  · obtain ⟨⟨hu, hcu⟩, ⟨hv, -⟩⟩ := mem_crossSpace.mp hx
    exact retR_spec hm hk hu hcu hv
  · exact typeCount_formula hm hk hr1 hr2

theorem claim : statement :=
  ⟨generalCell_holds, deepFamily_holds, momentTail_holds⟩

end Collatz.L900
