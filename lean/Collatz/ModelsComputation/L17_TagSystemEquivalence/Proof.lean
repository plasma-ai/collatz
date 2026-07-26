/-
Collatz/ModelsComputation/L17_TagSystemEquivalence/Proof.lean -- proof
of claim L17 (tag system equivalence, whole statement).

Proof shape (mirrors the card's _proof.md):

* Clause (i)/(ii) inventories: per-phase inductions on k. The a-phase
  lemma `runA` (delete aa, append bc) is shared; the even b-phase
  (`runB`: delete bc, append a) and the odd pivot (the only step whose
  two deleted symbols differ: read a, delete ab, append bc) and
  c-phase (`runC`: delete cb, append aaa) each get one step-shape
  lemma plus one induction. Side conditions: interior words contain b
  or start with c (never pure-a) and have length >= 2 (never halted).
* Clause (iii): `checkpoint` composes segments along the orbit
  (induction on j, `run_add` splicing at the boundaries), `segIndex`
  locates any earlier time inside a segment, and the segment side
  conditions turn located non-boundary pure-a configurations into
  contradictions. The infinite branch: boundary times grow at least
  linearly (seg >= 2 on orbit values >= 2), and every time up to a
  boundary is defined.
* Clause (iv): the interleaving decomposition. Forward: each T-step
  is one C-step (even) or two (odd: v -> 3v+1 -> (3v+1)/2). Reverse:
  by induction every C-orbit point is a T-orbit point or an inserted
  value 3v+1 (v odd, v a T-orbit point); 1 = 3v+1 has no odd
  solution, so 1 must be a T-orbit point.
* Corollary: chain the composition iff with the bridge iff.
-/
import Collatz.ModelsComputation.L17_TagSystemEquivalence.Statement

namespace Collatz.L17

/-! ## Step and run basics -/

theorem tagStep_cons (s t : Sym) (w : Word) :
    tagStep (s :: t :: w) = some (w ++ production s) := rfl

theorem tagStep_eq_none {v : Word} (h : v.length < 2) : tagStep v = none := by
  match v with
  | [] => rfl
  | [_] => rfl
  | s :: t :: w => simp [List.length_cons] at h

theorem run_zero (w : Word) : run w 0 = some w := rfl

theorem run_succ (w : Word) (t : ℕ) :
    run w (t + 1) = (run w t).bind tagStep := rfl

theorem run_add {w v : Word} {j : ℕ} (h : run w j = some v) (k : ℕ) :
    run w (j + k) = run v k := by
  induction k with
  | zero => exact h
  | succ k ih =>
    rw [show j + (k + 1) = (j + k) + 1 from rfl, run_succ, ih, run_succ]

theorem run_none_succ {w : Word} {t : ℕ} (h : run w t = none) :
    run w (t + 1) = none := by
  rw [run_succ, h]; rfl

theorem run_none_of_le {w : Word} {t t' : ℕ} (h : run w t = none)
    (hle : t ≤ t') : run w t' = none := by
  obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le hle
  clear hle
  induction d with
  | zero => simpa using h
  | succ d ih =>
    rw [show t + (d + 1) = (t + d) + 1 from rfl]
    exact run_none_succ ih

/-! ## Word-shape vocabulary -/

theorem encode_add (p q : ℕ) : encode (p + q) = encode p ++ encode q := by
  simp only [encode, List.replicate_add]

theorem bcRep_append (q : ℕ) : bcRep q ++ [.b, .c] = bcRep (q + 1) := by
  induction q with
  | zero => rfl
  | succ q ih =>
    show .b :: .c :: (bcRep q ++ [.b, .c]) = .b :: .c :: bcRep (q + 1)
    rw [ih]

theorem bcRep_length (q : ℕ) : (bcRep q).length = 2 * q := by
  induction q with
  | zero => rfl
  | succ q ih => simp [bcRep, ih]; omega

theorem encode_length (p : ℕ) : (encode p).length = p := by
  simp [encode]

theorem mem_bcRep_b {q : ℕ} (h : 1 ≤ q) : Sym.b ∈ bcRep q := by
  obtain ⟨q', rfl⟩ : ∃ q', q = q' + 1 := ⟨q - 1, by omega⟩
  simp [bcRep]

theorem not_pureA_of_mem_b {v : Word} (h : Sym.b ∈ v) : ¬ PureA v := by
  rintro ⟨p, hp, rfl⟩
  simp only [encode] at h
  exact absurd (List.eq_of_mem_replicate h) (by decide)

theorem not_pureA_of_mem_c {v : Word} (h : Sym.c ∈ v) : ¬ PureA v := by
  rintro ⟨p, hp, rfl⟩
  simp only [encode] at h
  exact absurd (List.eq_of_mem_replicate h) (by decide)

theorem not_halted_of_length {v : Word} (h : 2 ≤ v.length) : ¬ Halted v := by
  simp only [Halted]; omega

/-! ## Step-shape lemmas: one per phase of the card's proof -/

/-- a-phase step: delete aa, append bc. -/
theorem step_aa {p : ℕ} (hp : 2 ≤ p) (w : Word) :
    tagStep (encode p ++ w) = some ((encode (p - 2) ++ w) ++ [.b, .c]) := by
  obtain ⟨p', rfl⟩ : ∃ p', p = p' + 2 := ⟨p - 2, by omega⟩
  rfl

/-- Even b-phase step: delete bc, append a. -/
theorem step_bc (q : ℕ) (w : Word) :
    tagStep (bcRep (q + 1) ++ w) = some ((bcRep q ++ w) ++ [.a]) := rfl

/-- The odd pivot step (the only step whose two deleted symbols
differ): read head a, delete ab, append bc -- the head c of the
c-phase is exposed by deletion, not produced. -/
theorem step_pivot {q : ℕ} (hq : 1 ≤ q) :
    tagStep (.a :: bcRep q) = some (.c :: bcRep q) := by
  obtain ⟨q', rfl⟩ : ∃ q', q = q' + 1 := ⟨q - 1, by omega⟩
  show some ((Sym.c :: bcRep q') ++ [Sym.b, Sym.c]) = _
  rw [List.cons_append, bcRep_append]

/-- Odd c-phase step: delete cb, append aaa. -/
theorem step_cb (q : ℕ) (x : Word) :
    tagStep (.c :: (bcRep (q + 1) ++ x)) =
      some (.c :: ((bcRep q ++ x) ++ [.a, .a, .a])) := rfl

/-- Final odd step: delete ca, append aaa. -/
theorem step_ca {p : ℕ} (hp : 1 ≤ p) :
    tagStep (.c :: encode p) = some (encode (p + 2)) := by
  obtain ⟨p', rfl⟩ : ∃ p', p = p' + 1 := ⟨p - 1, by omega⟩
  show some (encode p' ++ [Sym.a, Sym.a, Sym.a]) = some (encode (p' + 1 + 2))
  rw [show ([Sym.a, Sym.a, Sym.a] : Word) = encode 3 from rfl, ← encode_add]

/-! ## Phase inventories -/

/-- a-phase inventory (shared by (i) and (ii)): after k steps from
a^n the word is a^(n-2k) (bc)^k, as long as 2k <= n. -/
theorem runA {n : ℕ} (k : ℕ) (h : 2 * k ≤ n) :
    run (encode n) k = some (encode (n - 2 * k) ++ bcRep k) := by
  induction k with
  | zero => show some (encode n) = _; simp [bcRep]
  | succ k ih =>
    rw [run_succ, ih (by omega)]
    show tagStep (encode (n - 2 * k) ++ bcRep k) = _
    rw [step_aa (by omega), List.append_assoc, bcRep_append,
      show n - 2 * k - 2 = n - 2 * (k + 1) from by omega]

/-- Even b-phase inventory: after k steps from (bc)^m the word is
(bc)^(m-k) a^k, for k <= m. -/
theorem runB {m : ℕ} (k : ℕ) (h : k ≤ m) :
    run (bcRep m) k = some (bcRep (m - k) ++ encode k) := by
  induction k with
  | zero => show some (bcRep m) = _; simp [encode]
  | succ k ih =>
    rw [run_succ, ih (by omega)]
    show tagStep (bcRep (m - k) ++ encode k) = _
    obtain ⟨q, hq⟩ : ∃ q, m - k = q + 1 := ⟨m - k - 1, by omega⟩
    rw [hq, step_bc, List.append_assoc,
      show ([Sym.a] : Word) = encode 1 from rfl, ← encode_add,
      show q = m - (k + 1) from by omega]

/-- Odd c-phase inventory: after k steps from c (bc)^m the word is
c (bc)^(m-k) a^(3k), for k <= m. -/
theorem runC {m : ℕ} (k : ℕ) (h : k ≤ m) :
    run (.c :: bcRep m) k = some (.c :: (bcRep (m - k) ++ encode (3 * k))) := by
  induction k with
  | zero => show some (.c :: bcRep m) = _; simp [encode]
  | succ k ih =>
    rw [run_succ, ih (by omega)]
    show tagStep (.c :: (bcRep (m - k) ++ encode (3 * k))) = _
    obtain ⟨q, hq⟩ : ∃ q, m - k = q + 1 := ⟨m - k - 1, by omega⟩
    rw [hq, step_cb, List.append_assoc,
      show ([Sym.a, Sym.a, Sym.a] : Word) = encode 3 from rfl, ← encode_add,
      show q = m - (k + 1) from by omega,
      show 3 * k + 3 = 3 * (k + 1) from by omega]

/-! ## Clause (i): even segments -/

theorem evenSegment_proof : evenSegment := by
  intro m hm
  have hA : ∀ k, k ≤ m →
      run (encode (2 * m)) k = some (encode (2 * m - 2 * k) ++ bcRep k) :=
    fun k hk => runA k (by omega)
  have hmid : run (encode (2 * m)) m = some (bcRep m) := by
    have h := hA m le_rfl
    rw [show 2 * m - 2 * m = 0 from by omega] at h
    simpa [encode] using h
  have hB : ∀ k, k ≤ m →
      run (encode (2 * m)) (m + k) = some (bcRep (m - k) ++ encode k) :=
    fun k hk => by rw [run_add hmid k]; exact runB k hk
  refine ⟨hA, hB, ?_, ?_⟩
  · have h := hB m le_rfl
    rw [show m + m = 2 * m from by omega,
      show m - m = 0 from by omega] at h
    rw [collatzT_of_even (by omega), show 2 * m / 2 = m from by omega]
    simpa [bcRep] using h
  · intro j hj0 hj2m
    by_cases hjm : j ≤ m
    · refine ⟨encode (2 * m - 2 * j) ++ bcRep j, hA j hjm, ?_, ?_⟩
      · apply not_halted_of_length
        rw [List.length_append, encode_length, bcRep_length]; omega
      · exact not_pureA_of_mem_b
          (List.mem_append_right _ (mem_bcRep_b (by omega)))
    · obtain ⟨k, rfl⟩ : ∃ k, j = m + k := ⟨j - m, by omega⟩
      have hkm : k ≤ m := by omega
      refine ⟨bcRep (m - k) ++ encode k, hB k hkm, ?_, ?_⟩
      · apply not_halted_of_length
        rw [List.length_append, encode_length, bcRep_length]; omega
      · exact not_pureA_of_mem_b
          (List.mem_append_left _ (mem_bcRep_b (by omega)))

/-! ## Clause (ii): odd segments -/

theorem oddSegment_proof : oddSegment := by
  intro m hm
  have hA : ∀ k, k ≤ m →
      run (encode (2 * m + 1)) k =
        some (encode (2 * m + 1 - 2 * k) ++ bcRep k) :=
    fun k hk => runA k (by omega)
  have hmid : run (encode (2 * m + 1)) m = some (.a :: bcRep m) := by
    have h := hA m le_rfl
    rw [show 2 * m + 1 - 2 * m = 1 from by omega] at h
    simpa [encode] using h
  have hpiv : run (encode (2 * m + 1)) (m + 1) = some (.c :: bcRep m) := by
    rw [run_add hmid 1]
    show tagStep (.a :: bcRep m) = _
    exact step_pivot hm
  have hC : ∀ k, k ≤ m →
      run (encode (2 * m + 1)) (m + 1 + k) =
        some (.c :: (bcRep (m - k) ++ encode (3 * k))) :=
    fun k hk => by rw [run_add hpiv k]; exact runC k hk
  refine ⟨hA, hpiv, hC, ?_, ?_⟩
  · have h := hC m le_rfl
    rw [show m - m = 0 from by omega] at h
    have h' : run (encode (2 * m + 1)) (m + 1 + m) =
        some (.c :: encode (3 * m)) := by simpa [bcRep] using h
    have hfin := run_add h' 1
    rw [show m + 1 + m + 1 = 2 * m + 2 from by omega] at hfin
    rw [hfin]
    show tagStep (.c :: encode (3 * m)) = _
    rw [step_ca (by omega), collatzT_of_odd (by omega),
      show (3 * (2 * m + 1) + 1) / 2 = 3 * m + 2 from by omega]
  · intro j hj0 hj
    by_cases hjm : j ≤ m
    · refine ⟨encode (2 * m + 1 - 2 * j) ++ bcRep j, hA j hjm, ?_, ?_⟩
      · apply not_halted_of_length
        rw [List.length_append, encode_length, bcRep_length]; omega
      · exact not_pureA_of_mem_b
          (List.mem_append_right _ (mem_bcRep_b (by omega)))
    · obtain ⟨k, rfl⟩ : ∃ k, j = m + 1 + k := ⟨j - (m + 1), by omega⟩
      have hkm : k ≤ m := by omega
      refine ⟨.c :: (bcRep (m - k) ++ encode (3 * k)), hC k hkm, ?_, ?_⟩
      · apply not_halted_of_length
        rw [List.length_cons, List.length_append, encode_length,
          bcRep_length]; omega
      · exact not_pureA_of_mem_c List.mem_cons_self

/-! ## Segment interface for the composition -/

theorem seg_even {v : ℕ} (h : v % 2 = 0) : seg v = v := by
  simp only [seg]; rw [if_pos h]

theorem seg_odd {v : ℕ} (h : v % 2 = 1) : seg v = v + 1 := by
  simp only [seg]; rw [if_neg (by omega)]

/-- One whole segment: from a^v (v >= 2) the run reaches a^(T(v)) in
exactly seg(v) steps, with the side conditions strictly inside. -/
theorem segment {v : ℕ} (hv : 2 ≤ v) :
    run (encode v) (seg v) = some (encode (collatzT v)) ∧
    (∀ j, 0 < j → j < seg v →
      ∃ u : Word, run (encode v) j = some u ∧ ¬ Halted u ∧ ¬ PureA u) := by
  by_cases h : v % 2 = 0
  · obtain ⟨m, rfl⟩ : ∃ m, v = 2 * m := ⟨v / 2, by omega⟩
    obtain ⟨_, _, harr, hside⟩ := evenSegment_proof m (by omega)
    rw [seg_even h]
    exact ⟨harr, hside⟩
  · obtain ⟨m, rfl⟩ : ∃ m, v = 2 * m + 1 := ⟨v / 2, by omega⟩
    obtain ⟨_, _, _, harr, hside⟩ := oddSegment_proof m (by omega)
    rw [seg_odd (by omega)]
    exact ⟨harr, hside⟩

/-- Within a segment every offset is defined. -/
theorem segment_some {v : ℕ} (hv : 2 ≤ v) {d : ℕ} (hd : d ≤ seg v) :
    ∃ u : Word, run (encode v) d = some u := by
  rcases Nat.eq_zero_or_pos d with rfl | hd0
  · exact ⟨encode v, run_zero _⟩
  · rcases eq_or_lt_of_le hd with rfl | hdlt
    · exact ⟨encode (collatzT v), (segment hv).1⟩
    · obtain ⟨u, hu, -, -⟩ := (segment hv).2 d hd0 hdlt
      exact ⟨u, hu⟩

/-! ## Orbit and boundary-time basics -/

theorem collatzT_pos {n : ℕ} (hn : 1 ≤ n) : 1 ≤ collatzT n := by
  by_cases h : n % 2 = 0
  · rw [collatzT_of_even h]; omega
  · rw [collatzT_of_odd (by omega)]; omega

theorem orbit_pos {n : ℕ} (hn : 1 ≤ n) (j : ℕ) : 1 ≤ collatzT^[j] n := by
  induction j with
  | zero => simpa using hn
  | succ j ih => rw [Function.iterate_succ_apply']; exact collatzT_pos ih

theorem seg_ge_two {v : ℕ} (hv : 2 ≤ v) : 2 ≤ seg v := by
  simp only [seg]; split <;> omega

theorem orbitSteps_zero (n : ℕ) : orbitSteps n 0 = 0 := by
  simp [orbitSteps]

theorem orbitSteps_succ (n j : ℕ) :
    orbitSteps n (j + 1) = orbitSteps n j + seg (collatzT^[j] n) := by
  simp [orbitSteps, Finset.sum_range_succ]

/-- Checkpoints: as long as the orbit has not reached 1 before j, the
run sits at a^(n_j) at time S_j. -/
theorem checkpoint {n : ℕ} (hn : 1 ≤ n) (j : ℕ)
    (hpre : ∀ i, i < j → collatzT^[i] n ≠ 1) :
    run (encode n) (orbitSteps n j) = some (encode (collatzT^[j] n)) := by
  induction j with
  | zero => rw [orbitSteps_zero]; rfl
  | succ j ih =>
    have hcp := ih (fun i hi => hpre i (by omega))
    have hO2 : 2 ≤ collatzT^[j] n := by
      have h1 := orbit_pos hn j
      have h2 := hpre j (by omega)
      omega
    rw [orbitSteps_succ, run_add hcp, Function.iterate_succ_apply']
    exact (segment hO2).1

/-- Locate a time strictly below a boundary inside its segment. -/
theorem segIndex (n : ℕ) : ∀ N t : ℕ, t < orbitSteps n N →
    ∃ j, j < N ∧ orbitSteps n j ≤ t ∧ t < orbitSteps n (j + 1) := by
  intro N
  induction N with
  | zero => intro t ht; rw [orbitSteps_zero] at ht; omega
  | succ N ih =>
    intro t ht
    by_cases h : t < orbitSteps n N
    · obtain ⟨j, hj, h1, h2⟩ := ih t h
      exact ⟨j, by omega, h1, h2⟩
    · exact ⟨N, by omega, by omega, ht⟩

/-- Every time up to a boundary is defined (as long as the orbit has
not reached 1 strictly before the boundary index). -/
theorem some_up_to {n : ℕ} (hn : 1 ≤ n) (N : ℕ)
    (hpre : ∀ i, i < N → collatzT^[i] n ≠ 1) :
    ∀ t, t ≤ orbitSteps n N → ∃ v : Word, run (encode n) t = some v := by
  induction N with
  | zero =>
    intro t ht
    rw [orbitSteps_zero] at ht
    obtain rfl : t = 0 := by omega
    exact ⟨encode n, run_zero _⟩
  | succ N ih =>
    intro t ht
    by_cases h : t ≤ orbitSteps n N
    · exact ih (fun i hi => hpre i (by omega)) t h
    · have hcp := checkpoint hn N (fun i hi => hpre i (by omega))
      have hO2 : 2 ≤ collatzT^[N] n := by
        have h1 := orbit_pos hn N
        have h2 := hpre N (by omega)
        omega
      obtain ⟨d, rfl⟩ : ∃ d, t = orbitSteps n N + d :=
        ⟨t - orbitSteps n N, by omega⟩
      have hdle : d ≤ seg (collatzT^[N] n) := by
        rw [orbitSteps_succ] at ht; omega
      obtain ⟨u, hu⟩ := segment_some hO2 hdle
      exact ⟨u, by rw [run_add hcp]; exact hu⟩

/-! ## Clause (iii): composition -/

/-- The run from a^1 is over after time 0. -/
theorem run_encode_one {s : ℕ} (hs : 1 ≤ s) : run (encode 1) s = none := by
  have h1 : run (encode 1) 1 = none := rfl
  exact run_none_of_le h1 hs

theorem infinite_case {n : ℕ} (hn : 1 ≤ n)
    (hne : ∀ j : ℕ, collatzT^[j] n ≠ 1) :
    ∀ t : ℕ, ∃ v : Word, run (encode n) t = some v := by
  intro t
  have hge : ∀ j : ℕ, j ≤ orbitSteps n j := by
    intro j
    induction j with
    | zero => omega
    | succ j ih =>
      have hO2 : 2 ≤ collatzT^[j] n := by
        have h1 := orbit_pos hn j
        have h2 := hne j
        omega
      have := seg_ge_two hO2
      rw [orbitSteps_succ]; omega
  exact some_up_to hn t (fun i _ => hne i) t (hge t)

theorem halts_iff {n : ℕ} (hn : 1 ≤ n) :
    HaltsFrom (encode n) ↔ ReachesOne collatzT n := by
  constructor
  · rintro ⟨t, v, hrun, hhalt⟩
    by_contra hcon
    have hne : ∀ j : ℕ, collatzT^[j] n ≠ 1 := fun j hj => hcon ⟨j, hj⟩
    have hnext : run (encode n) (t + 1) = none := by
      rw [run_succ, hrun]
      exact tagStep_eq_none hhalt
    obtain ⟨u, hu⟩ := infinite_case hn hne (t + 1)
    rw [hu] at hnext
    simp at hnext
  · rintro ⟨k, hk⟩
    have hex : ∃ j : ℕ, collatzT^[j] n = 1 := ⟨k, hk⟩
    have hcp := checkpoint hn (Nat.find hex)
      (fun j hj => Nat.find_min hex hj)
    rw [Nat.find_spec hex] at hcp
    exact ⟨orbitSteps n (Nat.find hex), encode 1, hcp, by
      show (encode 1).length < 2
      rw [encode_length]; omega⟩

/-- Exactness of the pure-a inventory: every pure-a configuration of
a halting run is a checkpoint. -/
theorem pureA_exact {n : ℕ} (hn : 1 ≤ n) {r : ℕ}
    (hr : collatzT^[r] n = 1) (hmin : ∀ j, j < r → collatzT^[j] n ≠ 1)
    {t : ℕ} {v : Word} (hrun : run (encode n) t = some v) (hpa : PureA v) :
    ∃ j : ℕ, j ≤ r ∧ t = orbitSteps n j ∧ v = encode (collatzT^[j] n) := by
  have hcpr : run (encode n) (orbitSteps n r) = some (encode 1) := by
    have h := checkpoint hn r hmin
    rwa [hr] at h
  have htle : t ≤ orbitSteps n r := by
    by_contra hgt
    have h1 : run (encode n) (orbitSteps n r + 1) = none := by
      rw [run_add hcpr]
      exact run_encode_one le_rfl
    have h2 : run (encode n) t = none := run_none_of_le h1 (by omega)
    rw [h2] at hrun
    simp at hrun
  rcases eq_or_lt_of_le htle with heq | hlt
  · refine ⟨r, le_rfl, heq, ?_⟩
    rw [heq] at hrun
    rw [hrun] at hcpr
    rw [Option.some.inj hcpr, hr]
  · obtain ⟨j, hjr, hj1, hj2⟩ := segIndex n r t hlt
    have hcpj := checkpoint hn j (fun i hi => hmin i (by omega))
    have hO2 : 2 ≤ collatzT^[j] n := by
      have h1 := orbit_pos hn j
      have h2 := hmin j hjr
      omega
    obtain ⟨d, rfl⟩ : ∃ d, t = orbitSteps n j + d :=
      ⟨t - orbitSteps n j, by omega⟩
    rcases Nat.eq_zero_or_pos d with rfl | hd0
    · refine ⟨j, by omega, by omega, ?_⟩
      rw [show orbitSteps n j + 0 = orbitSteps n j from by omega] at hrun
      rw [hrun] at hcpj
      exact Option.some.inj hcpj
    · exfalso
      have hdlt : d < seg (collatzT^[j] n) := by
        rw [orbitSteps_succ] at hj2; omega
      obtain ⟨u, hu, -, hnpa⟩ := (segment hO2).2 d hd0 hdlt
      have h3 : run (encode n) (orbitSteps n j + d) = some u := by
        rw [run_add hcpj]; exact hu
      rw [h3] at hrun
      rw [← Option.some.inj hrun] at hpa
      exact hnpa hpa

theorem composition_proof : composition := by
  intro n hn
  refine ⟨halts_iff hn, ?_, fun hne => infinite_case hn hne⟩
  intro r hr hmin
  have hcpr : run (encode n) (orbitSteps n r) = some (encode 1) := by
    have h := checkpoint hn r hmin
    rwa [hr] at h
  refine ⟨fun j hj => checkpoint hn j (fun i hi => hmin i (by omega)),
    hcpr, ?_, fun t v hrun hpa => pureA_exact hn hr hmin hrun hpa⟩
  intro t ht
  obtain ⟨s, rfl⟩ : ∃ s, t = orbitSteps n r + s :=
    ⟨t - orbitSteps n r, by omega⟩
  rw [run_add hcpr]
  exact run_encode_one (by omega)

/-! ## Clause (iv): the charter bridge -/

/-- Forward interleaving: every T-orbit point is a C-orbit point (one
C-step per even value, two per odd value). -/
theorem T_orbit_in_C (n : ℕ) :
    ∀ i : ℕ, ∃ j : ℕ, collatzC^[j] n = collatzT^[i] n := by
  intro i
  induction i with
  | zero => exact ⟨0, rfl⟩
  | succ i ih =>
    obtain ⟨j, hj⟩ := ih
    by_cases h : collatzT^[i] n % 2 = 0
    · refine ⟨j + 1, ?_⟩
      rw [Function.iterate_succ_apply', Function.iterate_succ_apply', hj,
        collatzC_of_even h, collatzT_of_even h]
    · have hodd : collatzT^[i] n % 2 = 1 := by omega
      have h1 : collatzC (collatzT^[i] n) = 3 * collatzT^[i] n + 1 :=
        collatzC_of_odd hodd
      have h2 : collatzC (3 * collatzT^[i] n + 1) =
          (3 * collatzT^[i] n + 1) / 2 :=
        collatzC_of_even (by omega)
      have h3 : collatzT (collatzT^[i] n) = (3 * collatzT^[i] n + 1) / 2 :=
        collatzT_of_odd hodd
      refine ⟨j + 2, ?_⟩
      show collatzC^[(j + 1) + 1] n = _
      rw [Function.iterate_succ_apply', Function.iterate_succ_apply', hj,
        h1, h2, Function.iterate_succ_apply', h3]

/-- Reverse interleaving decomposition: every C-orbit point is a
T-orbit point or an inserted value 3v + 1 for an odd T-orbit point
v. -/
theorem C_orbit_decomp (n : ℕ) :
    ∀ j : ℕ, (∃ i : ℕ, collatzT^[i] n = collatzC^[j] n) ∨
      (∃ (i v : ℕ), v % 2 = 1 ∧ collatzT^[i] n = v ∧
        collatzC^[j] n = 3 * v + 1) := by
  intro j
  induction j with
  | zero => exact Or.inl ⟨0, rfl⟩
  | succ j ih =>
    rcases ih with ⟨i, hi⟩ | ⟨i, v, hv, hiv, hcv⟩
    · by_cases h : collatzC^[j] n % 2 = 0
      · refine Or.inl ⟨i + 1, ?_⟩
        rw [Function.iterate_succ_apply', Function.iterate_succ_apply', hi,
          collatzT_of_even h, collatzC_of_even h]
      · refine Or.inr ⟨i, collatzC^[j] n, by omega, hi, ?_⟩
        rw [Function.iterate_succ_apply', collatzC_of_odd (by omega)]
    · refine Or.inl ⟨i + 1, ?_⟩
      rw [Function.iterate_succ_apply', Function.iterate_succ_apply', hiv,
        hcv, collatzT_of_odd hv, collatzC_of_even (by omega)]

theorem charterBridge_proof : charterBridge := by
  intro n _hn
  constructor
  · rintro ⟨i, hi⟩
    obtain ⟨j, hj⟩ := T_orbit_in_C n i
    exact ⟨j, by rw [hj, hi]⟩
  · rintro ⟨j, hj⟩
    rcases C_orbit_decomp n j with ⟨i, hi⟩ | ⟨i, v, hv, hiv, hcv⟩
    · exact ⟨i, by rw [hi, hj]⟩
    · rw [hj] at hcv
      omega

/-! ## The remaining parts and the claim -/

theorem stepLaw_proof : stepLaw :=
  ⟨fun _ hv => tagStep_eq_none hv, fun _ _ _ => rfl, rfl, rfl, rfl⟩

theorem haltIffCharter_proof : haltIffCharter := by
  intro n hn
  exact (halts_iff hn).trans (charterBridge_proof n hn)

theorem claim : statement :=
  ⟨stepLaw_proof, evenSegment_proof, oddSegment_proof, composition_proof,
    charterBridge_proof, haltIffCharter_proof⟩

end Collatz.L17
