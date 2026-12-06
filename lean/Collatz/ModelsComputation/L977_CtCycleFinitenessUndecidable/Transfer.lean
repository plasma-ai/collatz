import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.Flowcharts

/-!
# Orbit properties through a block simulation

Part of the L977 fragment landing, in `namespace Collatz.CtCycleFiniteness`,
not a claim surface. `BlockSim R M bs bd Lab m` says that the flowchart `M`
simulates `R` block by block: state `q` of `R` is the block of `M` starting at
`q * bs`, a configuration `(q, v)` of `R` with label `u` is the boundary
configuration `bd q v u` of `M`, and between two boundary configurations `M`
stays inside blocks; every configuration of `M` reaches a boundary
configuration or stops, both ways. Then mortality, immortality, aperiodicity
and reachability carry over from `R` to `M` (`BlockSim.mortal`,
`BlockSim.immortal`, `BlockSim.not_periodic`, `BlockSim.reach`,
`BlockSim.reach_back`).
-/

namespace Collatz.CtCycleFiniteness

/-- The run of `f` from `a` reaches `b` in `n` steps, passing only through
configurations whose state is not a block entry. -/
def InnerRun (bs : ℕ) (f : FConf → Option FConf) (n : ℕ) (a : FConf) : Prop :=
  ∀ k, 0 < k → k < n → ∃ c, iter f k a = some c ∧ c.1 % bs ≠ 0

/-- `M` simulates `R` block by block through boundary configurations. -/
structure BlockSim (R M : Flow) (bs : ℕ) (bd : ℕ → (ℕ → ℕ) → ℕ → FConf) (Lab : ℕ → Prop)
    (m : ℕ) : Prop where
  /-- The boundary configuration of `(q, v)` sits at the entry of block `q`. -/
  bd_state : ∀ q v u, (bd q v u).1 = q * bs
  /-- A step of `R` is a run of `M` between boundary configurations. -/
  sim : ∀ {q t : ℕ} {v v' : ℕ → ℕ} {u : ℕ}, Lab u → R.F (q, v) = some (t, v') →
    ∃ n, 0 < n ∧ iter M.F n (bd q v u) = some (bd t v' u) ∧ InnerRun bs M.F n (bd q v u)
  /-- A stuck forward step of `R` is a run of `M` that stops inside blocks. -/
  stopF : ∀ {q : ℕ} {v : ℕ → ℕ} {u : ℕ}, Lab u → R.F (q, v) = none →
    ∃ n, iter M.F n (bd q v u) = none ∧ InnerRun bs M.F n (bd q v u)
  /-- A stuck backward step of `R` is a backward run of `M` that stops. -/
  stopB : ∀ {q : ℕ} {v : ℕ → ℕ} {u : ℕ}, Lab u → R.B (q, v) = none →
    ∃ n, iter M.B n (bd q v u) = none
  /-- Every configuration reaches a boundary configuration or stops. -/
  reachF : ∀ c : FConf, Low 2 c.2 →
    ∃ n, iter M.F n c = none ∨ ∃ q v u, Lab u ∧ iter M.F n c = some (bd q v u)
  /-- Every configuration reaches a boundary configuration or stops,
  backwards. -/
  reachB : ∀ c : FConf, Low 2 c.2 →
    ∃ n, iter M.B n c = none ∨ ∃ q v u, Lab u ∧ iter M.B n c = some (bd q v u)
  /-- A block entry that is no boundary configuration stops inside blocks. -/
  entryF : ∀ c : FConf, c.1 % bs = 0 → Low 2 c.2 → (¬ ∃ v u, Lab u ∧ c = bd (c.1 / bs) v u) →
    ∃ n, iter M.F n c = none ∧ InnerRun bs M.F n c
  /-- Boundary configurations determine the state, the counters below `m` and
  the label. -/
  bd_inj : ∀ {q q' : ℕ} {v v' : ℕ → ℕ} {u u' : ℕ}, Lab u → Lab u' → bd q v u = bd q' v' u' →
    q = q' ∧ (∀ j < m, v j = v' j) ∧ u = u'
  /-- The block size is positive. -/
  bs_pos : 0 < bs

/-- A forward step changes only the counter its instruction reads. -/
lemma Flow.F_other {M : Flow} {q s : ℕ} {v w : ℕ → ℕ} (h : M.F (q, v) = some (s, w)) {i : ℕ}
    (hi : i ≠ (M.fwd q).ctr) : w i = v i := by
  cases hf : M.fwd q with
  | inc j t =>
    simp only [Flow.F, hf, Option.some.injEq, Prod.mk.injEq] at h
    obtain ⟨-, rfl⟩ := h
    simp only [hf, Fwd.ctr] at hi
    simp [hi]
  | dec j t =>
    simp only [Flow.F, hf] at h
    split_ifs at h
    simp only [Option.some.injEq, Prod.mk.injEq] at h
    obtain ⟨-, rfl⟩ := h
    simp only [hf, Fwd.ctr] at hi
    simp [hi]
  | test j t₀ t₁ =>
    simp only [Flow.F, hf, Option.some.injEq, Prod.mk.injEq] at h
    obtain ⟨-, rfl⟩ := h
    rfl
  | stop => simp [Flow.F, hf] at h

namespace BlockSim

variable {R M : Flow} {bs : ℕ} {bd : ℕ → (ℕ → ℕ) → ℕ → FConf} {Lab : ℕ → Prop} {m : ℕ}
  (hs : BlockSim R M bs bd Lab m)
include hs

lemma bd_mod (q : ℕ) (v : ℕ → ℕ) (u : ℕ) : (bd q v u).1 % bs = 0 := by
  rw [hs.bd_state]; exact Nat.mul_mod_left _ _

lemma bd_div (q : ℕ) (v : ℕ → ℕ) (u : ℕ) : (bd q v u).1 / bs = q := by
  rw [hs.bd_state]; exact Nat.mul_div_cancel _ hs.bs_pos

/-- A run of `M` from a boundary configuration stops if the run of `R` does. -/
lemma stops_of_stops {q : ℕ} {v : ℕ → ℕ} {u : ℕ} (hu : Lab u) (h : Stops R.F (q, v)) :
    Stops M.F (bd q v u) := by
  obtain ⟨k, hk⟩ := h
  induction k generalizing q v with
  | zero => cases hk
  | succ k ih =>
    rw [iter_succ'] at hk
    cases hR : R.F (q, v) with
    | none =>
      obtain ⟨n, hn, -⟩ := hs.stopF hu hR
      exact ⟨n, hn⟩
    | some d =>
      obtain ⟨t, v'⟩ := d
      rw [hR] at hk
      obtain ⟨n, -, hn, -⟩ := hs.sim hu hR
      exact stops_of_iter _ hn (ih hk)

/-- The configurations of `M` that a run from a boundary configuration visits at
block entries are the boundary configurations of the run of `R`. -/
lemma visit {K : ℕ} {q : ℕ} {v : ℕ → ℕ} {u : ℕ} (hu : Lab u) {c : FConf}
    (hK : iter M.F K (bd q v u) = some c) (hc : c.1 % bs = 0) :
    ∃ j v', iter R.F j (q, v) = some (c.1 / bs, v') ∧ c = bd (c.1 / bs) v' u ∧ (0 < K → 0 < j) := by
  induction K using Nat.strong_induction_on generalizing q v with
  | _ K ih =>
    rcases Nat.eq_zero_or_pos K with rfl | hKpos
    · simp only [iter_zero, Option.some.injEq] at hK
      subst hK
      exact ⟨0, v, by rw [hs.bd_div]; rfl, by rw [hs.bd_div], by omega⟩
    cases hR : R.F (q, v) with
    | none =>
      obtain ⟨n, hn, hin⟩ := hs.stopF hu hR
      rcases Nat.lt_or_ge K n with hlt | hge
      · obtain ⟨c', hc', hne⟩ := hin K hKpos hlt
        rw [hK] at hc'
        cases hc'
        exact absurd hc hne
      · rw [iter_none_of_le _ hn hge] at hK; cases hK
    | some d =>
      obtain ⟨t, v'⟩ := d
      obtain ⟨n, hnpos, hn, hin⟩ := hs.sim hu hR
      rcases Nat.lt_or_ge K n with hlt | hge
      · obtain ⟨c', hc', hne⟩ := hin K hKpos hlt
        rw [hK] at hc'
        cases hc'
        exact absurd hc hne
      · obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le hge
        rw [iter_add, hn] at hK
        obtain ⟨j, v'', hj, hc', -⟩ := ih d (by omega) hK
        refine ⟨j + 1, v'', ?_, hc', fun _ => by omega⟩
        rw [iter_succ', hR]
        exact hj

/-- If `R` stops from every configuration both ways, so does `M` from every
configuration over counters `0, 1`. -/
theorem mortal (hM : M.WF) (hR : R.WF) (h : ∀ c, Stops R.F c ∧ Stops R.B c) (c : FConf)
    (hc : Low 2 c.2) : Stops M.F c ∧ Stops M.B c := by
  constructor
  · obtain ⟨n, hn | ⟨q, v, u, hu, hn⟩⟩ := hs.reachF c hc
    · exact ⟨n, hn⟩
    · exact stops_of_iter _ hn (hs.stops_of_stops hu (h (q, v)).1)
  · obtain ⟨n, hn | ⟨q, v, u, hu, hn⟩⟩ := hs.reachB c hc
    · exact ⟨n, hn⟩
    · refine stops_of_iter _ hn ?_
      obtain ⟨k, hk⟩ := (h (q, v)).2
      clear hn
      induction k generalizing q v with
      | zero => cases hk
      | succ k ih =>
        rw [iter_succ'] at hk
        cases hB : R.B (q, v) with
        | none =>
          obtain ⟨n, hn⟩ := hs.stopB hu hB
          exact ⟨n, hn⟩
        | some d =>
          obtain ⟨s, w⟩ := d
          rw [hB] at hk
          have hF := (Flow.F_eq_some_iff hR _ _).mpr hB
          obtain ⟨n, -, hn, -⟩ := hs.sim hu hF
          exact stops_of_iter _ ((Flow.iter_F_eq_some_iff hM n _ _).mp hn) (ih s w hk)

/-- If `R` runs forever from `(q, v)`, so does `M` from its boundary
configuration. -/
theorem immortal {q : ℕ} {v : ℕ → ℕ} {u : ℕ} (hu : Lab u) (h : ¬ Stops R.F (q, v)) :
    ¬ Stops M.F (bd q v u) := by
  rintro ⟨K, hK⟩
  apply h
  clear h
  induction K using Nat.strong_induction_on generalizing q v with
  | _ K ih =>
    cases hR : R.F (q, v) with
    | none => exact ⟨1, by rw [iter_one, hR]⟩
    | some d =>
      obtain ⟨t, v'⟩ := d
      obtain ⟨n, hnpos, hn, -⟩ := hs.sim hu hR
      rcases Nat.lt_or_ge K n with hlt | hge
      · rw [iter_none_of_le _ hK hlt.le] at hn; cases hn
      · obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le hge
        rw [iter_add, hn] at hK
        exact stops_of_iter _ (by rw [iter_one, hR]) (ih d (by omega) hK)

/-- Runs of `R` are runs of `M` between boundary configurations. -/
theorem reach {k : ℕ} {q t : ℕ} {v v' : ℕ → ℕ} {u : ℕ} (hu : Lab u)
    (h : iter R.F k (q, v) = some (t, v')) : ∃ n, iter M.F n (bd q v u) = some (bd t v' u) := by
  induction k generalizing q v with
  | zero =>
    simp only [iter_zero, Option.some.injEq, Prod.mk.injEq] at h
    obtain ⟨rfl, rfl⟩ := h
    exact ⟨0, rfl⟩
  | succ k ih =>
    rw [iter_succ'] at h
    cases hR : R.F (q, v) with
    | none => rw [hR] at h; cases h
    | some d =>
      obtain ⟨s, w⟩ := d
      rw [hR] at h
      obtain ⟨n, -, hn, -⟩ := hs.sim hu hR
      obtain ⟨n', hn'⟩ := ih h
      exact ⟨n + n', by rw [iter_add, hn]; exact hn'⟩

/-- A run of `M` from a block entry to a block entry, over counters `0, 1`,
comes from a run of `R`. -/
theorem reach_back {K q t : ℕ} {w : ℕ → ℕ} {c : FConf} (hw : Low 2 w)
    (hK : iter M.F K (q * bs, w) = some c) (hc : c.1 = t * bs) (hpos : 0 < K) :
    ∃ v v' j, iter R.F j (q, v) = some (t, v') := by
  have hcm : c.1 % bs = 0 := by rw [hc]; exact Nat.mul_mod_left _ _
  have hq : (q * bs, w).1 / bs = q := Nat.mul_div_cancel _ hs.bs_pos
  by_cases hb : ∃ v u, Lab u ∧ (q * bs, w) = bd ((q * bs, w).1 / bs) v u
  · obtain ⟨v, u, hu, he⟩ := hb
    rw [hq] at he
    rw [he] at hK
    obtain ⟨j, v', hj, -, -⟩ := hs.visit hu hK hcm
    refine ⟨v, v', j, ?_⟩
    rw [hj, hc, Nat.mul_div_cancel _ hs.bs_pos]
  · obtain ⟨n, hn, hin⟩ := hs.entryF (q * bs, w) (Nat.mul_mod_left _ _) hw hb
    rcases Nat.lt_or_ge K n with hlt | hge
    · obtain ⟨c', hc', hne⟩ := hin K hpos hlt
      rw [hK] at hc'
      cases hc'
      exact absurd hcm hne
    · rw [iter_none_of_le _ hn hge] at hK; cases hK

omit hs in
/-- The counters from `m` on stay put along runs of `R` when `R` reads only
counters below `m`. -/
lemma iter_high (hRU : R.Uses m) {j : ℕ} {q t : ℕ} {v v' : ℕ → ℕ}
    (h : iter R.F j (q, v) = some (t, v')) : ∀ i, m ≤ i → v' i = v i := by
  induction j generalizing q v with
  | zero =>
    simp only [iter_zero, Option.some.injEq, Prod.mk.injEq] at h
    obtain ⟨rfl, rfl⟩ := h
    exact fun _ _ => rfl
  | succ j ih =>
    rw [iter_succ'] at h
    cases hR : R.F (q, v) with
    | none => rw [hR] at h; cases h
    | some d =>
      obtain ⟨s, w⟩ := d
      rw [hR] at h
      intro i hi
      rw [ih h i hi]
      exact Flow.F_other hR (by have := (hRU q).1; omega)

/-- If `R` has no periodic configuration, neither has `M` over counters
`0, 1`. -/
theorem not_periodic (hRU : R.Uses m) (h : ∀ c, ¬ IsPeriodic R.F c) (c : FConf)
    (hc : Low 2 c.2) : ¬ IsPeriodic M.F c := by
  rintro ⟨p, hp, hcp⟩
  have hmul : ∀ k, iter M.F (k * p) c = some c := by
    intro k
    induction k with
    | zero => rw [Nat.zero_mul]; rfl
    | succ k ih => rw [Nat.succ_mul, iter_add, ih]; exact hcp
  obtain ⟨n, hn | ⟨q, v, u, hu, hn⟩⟩ := hs.reachF c hc
  · have := iter_none_of_le _ hn (show n ≤ (n + 1) * p by nlinarith)
    rw [hmul] at this; cases this
  · have hbp : iter M.F p (bd q v u) = some (bd q v u) := by
      have h1 : iter M.F (n + p) c = iter M.F p (bd q v u) := by rw [iter_add, hn]; rfl
      have h2 : iter M.F (p + n) c = some (bd q v u) := by rw [iter_add, hcp]; exact hn
      rw [← h1, Nat.add_comm, h2]
    obtain ⟨j, v', hj, he, hjpos⟩ := hs.visit hu hbp (hs.bd_mod q v u)
    rw [hs.bd_div] at hj he
    obtain ⟨-, hlow, -⟩ := hs.bd_inj hu hu he.symm
    have hv : v' = v := funext fun i => by
      rcases Nat.lt_or_ge i m with hi | hi
      · exact hlow i hi
      · exact iter_high hRU hj i hi
    subst hv
    exact h (q, v') ⟨j, hjpos hp, hj⟩

end BlockSim

end Collatz.CtCycleFiniteness
