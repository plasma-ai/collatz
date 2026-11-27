/-
Collatz/SpinePotential/L9003_PrimitivePredecessorRank/Proof.lean -- proof of
claim L9003.

Wiki claim: wiki/theory/spine_potential/paid_excursion/L9003_primitive_predecessor_rank
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Parity-word bookkeeping: `parityWord`, `oddCount` and `coeff` agree
  (`count_parityWord`), prefixes of literal words are literal
  (`parityWord_prefix`), and `lam` factors over orbit segments
  (`lam_add`).
* Edge bounds: the linear-growth inequality `3 ^ o * n ≤ 2 ^ L * T^L n`
  (`pow_mul_le_iter`) gives `n < z` for an edge (`edge_lt`); the first
  prefix of a primitive word gives `coeff W ≤ 3/2` (`coeff_le`).
* The rank: edges strictly increase, so a path ending at `z` has at most
  `z - 1` edges (`IsPath.start_add_le`); the longest path is attained,
  and the last edge gives the recurrence (`rank_spec`).
* The live-time bound: along the orbit, coefficients at different times
  never tie (`lam_ne`); choosing the minimizer of `lam` over `(a, u]`
  gives a primitive edge from `T^a m` to `T^t m`, and induction on `u - a`
  builds a path with `lam u ≤ lam a * (3/2)^k` (`chain`).
-/
import Collatz.SpinePotential.L9003_PrimitivePredecessorRank.Statement

namespace Collatz.L9003

/-! ## Orbit and parity-word bookkeeping -/

theorem collatzT_pos {n : ℕ} (h : 0 < n) : 0 < collatzT n := by
  unfold collatzT
  split_ifs <;> omega

theorem iter_pos {n : ℕ} (h : 0 < n) (k : ℕ) : 0 < collatzT^[k] n := by
  induction k with
  | zero => simpa using h
  | succ k ih => rw [Function.iterate_succ_apply']; exact collatzT_pos ih

theorem length_parityWord (n L : ℕ) : (parityWord n L).length = L := by
  simp [parityWord]

theorem parityWord_succ (n L : ℕ) :
    parityWord n (L + 1) = parityWord n L ++ [decide (collatzT^[L] n % 2 = 1)] := by
  simp [parityWord, List.range_succ]

theorem oddCount_succ (m u : ℕ) :
    oddCount m (u + 1) = oddCount m u + if collatzT^[u] m % 2 = 1 then 1 else 0 := by
  unfold oddCount
  rw [List.range_succ, List.filter_append]
  split_ifs with h <;> simp [h]

theorem count_parityWord (n L : ℕ) : (parityWord n L).count true = oddCount n L := by
  induction L with
  | zero => simp [parityWord, oddCount]
  | succ L ih =>
    rw [parityWord_succ, List.count_append, ih, oddCount_succ]
    by_cases h : collatzT^[L] n % 2 = 1 <;> simp [h]

theorem coeff_parityWord (n L : ℕ) : coeff (parityWord n L) = 3 ^ oddCount n L / 2 ^ L := by
  rw [coeff, count_parityWord, length_parityWord]

theorem parityWord_prefix {n L : ℕ} {V : List Bool} (h : V <+: parityWord n L) :
    V = parityWord n V.length := by
  have hlen : V.length ≤ L := by simpa [length_parityWord] using h.length_le
  rw [List.prefix_iff_eq_take] at h
  conv_lhs => rw [h]
  simp only [parityWord]
  rw [← List.map_take, List.take_range, Nat.min_eq_left hlen]

theorem oddCount_add (m a L : ℕ) :
    oddCount m (a + L) = oddCount m a + oddCount (collatzT^[a] m) L := by
  induction L with
  | zero => simp [oddCount]
  | succ L ih =>
    rw [← add_assoc, oddCount_succ, oddCount_succ, ih, add_assoc]
    have : collatzT^[a + L] m = collatzT^[L] (collatzT^[a] m) := by
      rw [add_comm, Function.iterate_add_apply]
    rw [this]

theorem lam_add (m a L : ℕ) :
    lam m (a + L) = lam m a * coeff (parityWord (collatzT^[a] m) L) := by
  rw [coeff_parityWord, lam, lam, oddCount_add, pow_add, pow_add]
  field_simp

theorem lam_pos (m u : ℕ) : 0 < lam m u := by
  unfold lam; positivity

theorem lam_zero (m : ℕ) : lam m 0 = 1 := by
  simp [lam, oddCount]

/-- Coefficients at different times never tie: `3 ^ a = 2 ^ b` forces
`a = b = 0`. -/
theorem lam_ne (m : ℕ) {v w : ℕ} (h : v < w) : lam m v ≠ lam m w := by
  intro heq
  unfold lam at heq
  rw [div_eq_div_iff (by positivity) (by positivity)] at heq
  have h' : 3 ^ oddCount m v * 2 ^ w = 3 ^ oddCount m w * 2 ^ v := by exact_mod_cast heq
  obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_lt h
  have h2 : 3 ^ oddCount m v * 2 ^ (d + 1) = 3 ^ oddCount m (v + d + 1) := by
    have hp : 0 < 2 ^ v := by positivity
    refine Nat.eq_of_mul_eq_mul_right hp ?_
    rw [← h']
    ring
  have h3 : Even (3 ^ oddCount m v * 2 ^ (d + 1)) := by
    apply Even.mul_left
    exact (Nat.even_pow.mpr ⟨even_two, by omega⟩)
  rw [h2] at h3
  have : Odd (3 ^ oddCount m (v + d + 1)) := Odd.pow (by decide)
  exact (Nat.not_even_iff_odd.mpr this) h3

/-! ## Edge bounds -/

/-- The linear-growth inequality `3 ^ o * n ≤ 2 ^ L * T^L n`. -/
theorem pow_mul_le_iter (n L : ℕ) : 3 ^ oddCount n L * n ≤ 2 ^ L * collatzT^[L] n := by
  induction L with
  | zero => simp [oddCount]
  | succ L ih =>
    rw [oddCount_succ, Function.iterate_succ_apply']
    generalize collatzT^[L] n = y at ih ⊢
    generalize oddCount n L = o at ih ⊢
    by_cases hy : y % 2 = 1
    · have hz : 2 * collatzT y = 3 * y + 1 := by
        unfold collatzT; split_ifs <;> omega
      simp only [hy, ↓reduceIte]
      calc 3 ^ (o + 1) * n = 3 * (3 ^ o * n) := by ring
        _ ≤ 3 * (2 ^ L * y) := Nat.mul_le_mul_left _ ih
        _ ≤ 2 ^ L * (3 * y + 1) := by nlinarith [pow_pos (by norm_num : 0 < 2) L]
        _ = 2 ^ L * (2 * collatzT y) := by rw [hz]
        _ = 2 ^ (L + 1) * collatzT y := by ring
    · have hz : 2 * collatzT y = y := by
        unfold collatzT; split_ifs <;> omega
      simp only [hy, ↓reduceIte]
      calc 3 ^ (o + 0) * n ≤ 2 ^ L * y := by simpa using ih
        _ = 2 ^ L * (2 * collatzT y) := by rw [hz]
        _ = 2 ^ (L + 1) * collatzT y := by ring

theorem coeff_le {W : List Bool} (h : Primitive W) : coeff W ≤ 3 / 2 := by
  obtain ⟨hne, h1, hpre⟩ := h
  obtain ⟨b, rest, rfl⟩ := List.exists_cons_of_ne_nil hne
  have hb : coeff [b] ≤ 3 / 2 := by cases b <;> norm_num [coeff]
  by_cases hr : rest = []
  · subst hr; exact hb
  · have := hpre [b] ⟨rest, rfl⟩ (by simp) (by simpa using hr)
    linarith

theorem edge_lt {n z : ℕ} {W : List Bool} (hn : 0 < n) (hW : Primitive W)
    (hl : Literal W n) (hz : z = collatzT^[W.length] n) : n < z := by
  have h1 := hW.2.1
  have hc : coeff W = 3 ^ oddCount n W.length / 2 ^ W.length := by
    rw [hl]; simp only [coeff_parityWord, length_parityWord]
  rw [hc, lt_div_iff₀ (by positivity), one_mul] at h1
  have h2 : 2 ^ W.length < 3 ^ oddCount n W.length := by exact_mod_cast h1
  have h3 := pow_mul_le_iter n W.length
  rw [← hz] at h3
  have h4 : 2 ^ W.length * n < 2 ^ W.length * z :=
    calc 2 ^ W.length * n < 3 ^ oddCount n W.length * n := Nat.mul_lt_mul_of_pos_right h2 hn
      _ ≤ _ := h3
  exact Nat.lt_of_mul_lt_mul_left h4

theorem edge_lt' {n z : ℕ} (h : Edge n z) : n < z := by
  obtain ⟨hn, W, hW, hl, hz⟩ := h
  exact edge_lt hn hW hl hz

/-! ## The rank -/

theorem IsPath.start_add_le {p : ℕ → ℕ} {k : ℕ} (h : IsPath p k) : p 0 + k ≤ p k := by
  induction k with
  | zero => simp
  | succ k ih =>
    have h' : IsPath p k := ⟨fun i hi => h.1 i (by omega), fun i hi => h.2 i (by omega)⟩
    have := edge_lt' (h.2 k (by omega))
    have := ih h'
    omega

theorem IsPath.snoc {p : ℕ → ℕ} {k z : ℕ} (h : IsPath p k) (hz : 0 < z)
    (he : Edge (p k) z) : IsPath (fun i => if i = k + 1 then z else p i) (k + 1) := by
  refine ⟨fun i hi => ?_, fun i hi => ?_⟩
  · by_cases hik : i = k + 1
    · simpa [hik] using hz
    · simpa [hik] using h.1 i (by omega)
  · by_cases hik : i = k
    · subst hik; simpa using he
    · have h1 : i ≠ k + 1 := by omega
      have h2 : i + 1 ≠ k + 1 := by omega
      simpa [h1, h2, hik] using h.2 i (by omega)

theorem IsPath.cons {p : ℕ → ℕ} {k a : ℕ} (h : IsPath p k) (ha : 0 < a)
    (he : Edge a (p 0)) : IsPath (fun i => if i = 0 then a else p (i - 1)) (k + 1) := by
  refine ⟨fun i hi => ?_, fun i hi => ?_⟩
  · by_cases hi0 : i = 0
    · simpa [hi0] using ha
    · simpa [hi0] using h.1 (i - 1) (by omega)
  · by_cases hi0 : i = 0
    · subst hi0; simpa using he
    · have h1 : i + 1 ≠ 0 := by omega
      have h2 : i + 1 - 1 = (i - 1) + 1 := by omega
      simpa [hi0, h1, h2] using h.2 (i - 1) (by omega)

theorem IsPath.take {p : ℕ → ℕ} {k j : ℕ} (h : IsPath p k) (hj : j ≤ k) : IsPath p j :=
  ⟨fun i hi => h.1 i (by omega), fun i hi => h.2 i (by omega)⟩

theorem zero_mem_pathLengths {z : ℕ} (hz : 0 < z) : 0 ∈ pathLengths z :=
  ⟨fun _ => z, ⟨fun _ _ => hz, fun i hi => by omega⟩, rfl⟩

theorem pathLengths_le {z k : ℕ} (hz : 0 < z) (hk : k ∈ pathLengths z) : k ≤ z - 1 := by
  obtain ⟨p, hp, hpk⟩ := hk
  have := hp.start_add_le
  have := hp.1 0 (by omega)
  omega

theorem pathLengths_bdd {z : ℕ} (hz : 0 < z) : BddAbove (pathLengths z) :=
  ⟨z - 1, fun _ hk => pathLengths_le hz hk⟩

theorem rank_mem {z : ℕ} (hz : 0 < z) : rank z ∈ pathLengths z :=
  Nat.sSup_mem ⟨0, zero_mem_pathLengths hz⟩ (pathLengths_bdd hz)

theorem le_rank {z k : ℕ} (hz : 0 < z) (hk : k ∈ pathLengths z) : k ≤ rank z :=
  le_csSup (pathLengths_bdd hz) hk

theorem rank_succ_le {n z : ℕ} (hz : 0 < z) (he : Edge n z) : rank n + 1 ≤ rank z := by
  have hn := he.1
  obtain ⟨p, hp, hpk⟩ := rank_mem hn
  have he' : Edge (p (rank n)) z := by rw [hpk]; exact he
  exact le_rank hz ⟨_, hp.snoc hz he', by simp⟩

theorem rank_spec {z : ℕ} (hz : 0 < z) :
    IsGreatest (pathLengths z) (rank z) ∧ rank z ≤ z - 1 ∧
      IsGreatest ({0} ∪ {k | ∃ n, Edge n z ∧ k = rank n + 1}) (rank z) := by
  refine ⟨⟨rank_mem hz, fun k hk => le_rank hz hk⟩, pathLengths_le hz (rank_mem hz), ?_, ?_⟩
  · obtain ⟨p, hp, hpk⟩ := rank_mem hz
    cases hk : rank z with
    | zero => exact Or.inl rfl
    | succ j =>
      rw [hk] at hp hpk
      right
      have he : Edge (p j) z := hpk ▸ hp.2 j (by omega)
      have hpos : 0 < p j := hp.1 j (by omega)
      refine ⟨p j, he, ?_⟩
      have h1 : j ≤ rank (p j) := le_rank hpos ⟨p, hp.take (by omega), rfl⟩
      have h2 := rank_succ_le hz he
      omega
  · intro k hk
    rcases hk with hk | ⟨n, he, rfl⟩
    · rw [Set.mem_singleton_iff] at hk; omega
    · exact rank_succ_le hz he

/-! ## The live-time bound -/

/-- The selection step: following the orbit of `m` from time `a` to time
`u`, with every later coefficient at least `lam m a`, there is a path of
`k` edges from `T^a m` to `T^u m` with `lam m u ≤ lam m a * (3/2)^k`. -/
theorem chain (m : ℕ) (hm : 0 < m) (u : ℕ) :
    ∀ d a : ℕ, a + d = u → (∀ w, a < w → w ≤ u → lam m a ≤ lam m w) →
      ∃ (k : ℕ) (p : ℕ → ℕ), IsPath p k ∧ p 0 = collatzT^[a] m ∧
        p k = collatzT^[u] m ∧ lam m u ≤ lam m a * (3 / 2) ^ k := by
  intro d
  induction d using Nat.strong_induction_on with
  | _ d ih =>
    intro a had hlive
    have hxa : 0 < collatzT^[a] m := iter_pos hm a
    by_cases hd : d = 0
    · subst hd
      have : a = u := by omega
      subst this
      exact ⟨0, fun _ => collatzT^[a] m, ⟨fun _ _ => hxa, fun i hi => by omega⟩, rfl, rfl,
        by simp⟩
    obtain ⟨t, htmem, hmin⟩ := Finset.exists_min_image (Finset.Ioc a u) (lam m)
      ⟨u, Finset.mem_Ioc.mpr ⟨by omega, le_rfl⟩⟩
    obtain ⟨hat, htu⟩ := Finset.mem_Ioc.mp htmem
    obtain ⟨L, hL⟩ : ∃ L, t = a + L := ⟨t - a, by omega⟩
    have hxt : collatzT^[t] m = collatzT^[L] (collatzT^[a] m) := by
      rw [hL, add_comm, Function.iterate_add_apply]
    have hlt : lam m t = lam m a * coeff (parityWord (collatzT^[a] m) L) := by
      rw [hL]; exact lam_add m a L
    have hpos := lam_pos m a
    have hat' : lam m a < lam m t :=
      lt_of_le_of_ne (hlive t hat htu) (lam_ne m hat)
    have hprim : Primitive (parityWord (collatzT^[a] m) L) := by
      refine ⟨?_, ?_, ?_⟩
      · intro h
        have := length_parityWord (collatzT^[a] m) L
        rw [h] at this
        simp at this
        omega
      · rw [hlt] at hat'
        exact (lt_mul_iff_one_lt_right hpos).mp hat'
      · intro V hV hV0 hVW
        have hV' := parityWord_prefix hV
        have hjL : V.length ≤ L := by simpa [length_parityWord] using hV.length_le
        have hj0 : V.length ≠ 0 := fun h => hV0 (List.length_eq_zero_iff.mp h)
        have hjL' : V.length ≠ L := fun h =>
          hVW (hV.eq_of_length (by rw [length_parityWord]; exact h))
        have hlv : lam m (a + V.length) = lam m a * coeff V := by
          rw [lam_add]; congr 1; rw [← hV']
        have hlt' : lam m t < lam m (a + V.length) := by
          refine lt_of_le_of_ne (hmin _ (Finset.mem_Ioc.mpr ⟨by omega, by omega⟩)) ?_
          exact (lam_ne m (by omega)).symm
        rw [hlv, hlt] at hlt'
        exact lt_of_mul_lt_mul_left hlt' hpos.le
    have hedge : Edge (collatzT^[a] m) (collatzT^[t] m) :=
      ⟨hxa, _, hprim, by unfold Literal; rw [length_parityWord], by rw [length_parityWord, hxt]⟩
    have hc := coeff_le hprim
    obtain ⟨k, p, hp, hp0, hpk, hbound⟩ := ih (u - t) (by omega) t (by omega)
      (fun w hw hwu => hmin w (Finset.mem_Ioc.mpr ⟨by omega, hwu⟩))
    refine ⟨k + 1, fun i => if i = 0 then collatzT^[a] m else p (i - 1),
      hp.cons hxa (by rw [hp0]; exact hedge), by simp, by simpa using hpk, ?_⟩
    calc lam m u ≤ lam m t * (3 / 2) ^ k := hbound
      _ ≤ (lam m a * (3 / 2)) * (3 / 2) ^ k := by
        rw [hlt]
        gcongr
      _ = lam m a * (3 / 2) ^ (k + 1) := by ring

theorem claim : statement := by
  refine ⟨?_, fun z hz => rank_spec hz, ?_⟩
  · intro n z W hn hW hl hz
    exact ⟨edge_lt hn hW hl hz, hW.2.1, coeff_le hW⟩
  · intro m hm u hu
    have hlive : ∀ w, 0 < w → w ≤ u → lam m 0 ≤ lam m w := by
      intro w hw hwu
      rw [lam_zero]
      by_contra hlt
      rw [not_le] at hlt
      have h1 : sigma m ≤ (w : ℕ∞) := sInf_le ⟨w, hw, hlt, rfl⟩
      have h2 : (w : ℕ∞) ≤ (u : ℕ∞) := by exact_mod_cast hwu
      exact absurd (lt_of_lt_of_le hu (h1.trans h2)) (lt_irrefl _)
    obtain ⟨k, p, hp, hp0, hpk, hbound⟩ := chain m hm u u 0 (by omega) hlive
    have hk : k ≤ rank (collatzT^[u] m) := le_rank (iter_pos hm u) ⟨p, hp, hpk⟩
    calc lam m u ≤ lam m 0 * (3 / 2) ^ k := hbound
      _ = (3 / 2) ^ k := by rw [lam_zero, one_mul]
      _ ≤ (3 / 2) ^ rank (collatzT^[u] m) := pow_le_pow_right₀ (by norm_num) hk

end Collatz.L9003
