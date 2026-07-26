/-
Collatz/ModelsComputation/L18_RegularOverApproximation/Proof.lean --
proof of claim L18 (regular over-approximation, whole statement).

Proof shape (mirrors the card's _proof.md):

* (alpha): a^n = S1(n, 0), the canonical overlap.
* (beta)+(gamma): the five closure cases are L17's step-shape lemmas
  (step_aa / step_pivot / step_bc / step_cb / step_ca) specialized to
  the three shapes (`tableS1_even` .. `tableS3_exit`); closure feeds
  the reachability induction along `run`; the halted-set analysis is
  a length computation per shape.
* (delta): per-phase inductions generalize L17's runA/runB/runC to
  carry the shapes' tails (`runS1` / `runS2` / `runS3`), composed
  with `run_add` at the phase boundaries exactly as the card's phase
  analysis (`descentS1_even` .. `descentS3_exit`); the summary
  case-splits every shape into the five descent cases or a halted
  short word; the termination equivalence chains (alpha), the
  descent, and L17's `halts_iff` bridge.
-/
import Collatz.ModelsComputation.L18_RegularOverApproximation.Statement
import Collatz.ModelsComputation.L17_TagSystemEquivalence.Proof

namespace Collatz.L18

open L17 (Sym Word tagStep run encode bcRep Halted PureA HaltsFrom
  tagStep_eq_none run_zero run_succ run_add encode_add bcRep_append
  encode_length bcRep_length step_aa step_bc step_pivot step_cb step_ca
  runC halts_iff)

/-! ## Shape basics -/

theorem shapeS1_length (i j : ℕ) : (shapeS1 i j).length = i + 2 * j := by
  simp [shapeS1, encode_length, bcRep_length]

theorem shapeS2_length (j i : ℕ) : (shapeS2 j i).length = 2 * j + i := by
  simp [shapeS2, encode_length, bcRep_length]

theorem shapeS3_length (j i : ℕ) : (shapeS3 j i).length = 1 + 2 * j + i := by
  simp [shapeS3, encode_length, bcRep_length]; omega

theorem shapeS1_zero_right (i : ℕ) : shapeS1 i 0 = encode i := by
  simp [shapeS1, bcRep]

theorem shapeS2_zero_right (j : ℕ) : shapeS2 j 0 = bcRep j := by
  simp [shapeS2, L17.encode]

theorem shapeS1_zero_left (j : ℕ) : shapeS1 0 j = shapeS2 j 0 := by
  simp [shapeS1, shapeS2, L17.encode]

theorem shapeS2_zero_left (i : ℕ) : shapeS2 0 i = shapeS1 i 0 := by
  simp [shapeS1, shapeS2, bcRep]

theorem shapeS3_zero_right (j : ℕ) : shapeS3 j 0 = Sym.c :: bcRep j := by
  simp [shapeS3, L17.encode]

theorem inR_S1 (i j : ℕ) : InR (shapeS1 i j) := Or.inl ⟨i, j, rfl⟩

theorem inR_S2 (j i : ℕ) : InR (shapeS2 j i) := Or.inr (Or.inl ⟨j, i, rfl⟩)

theorem inR_S3 (j i : ℕ) : InR (shapeS3 j i) := Or.inr (Or.inr ⟨j, i, rfl⟩)

/-! ## The (gamma) table rows: L17's step lemmas on the shapes -/

theorem tableS1_even {i : ℕ} (hi : 2 ≤ i) (j : ℕ) :
    tagStep (shapeS1 i j) = some (shapeS1 (i - 2) (j + 1)) := by
  show tagStep (encode i ++ bcRep j) = _
  rw [step_aa hi, List.append_assoc, bcRep_append]
  rfl

theorem tableS1_pivot {j : ℕ} (hj : 1 ≤ j) :
    tagStep (shapeS1 1 j) = some (shapeS3 j 0) := by
  show tagStep (Sym.a :: bcRep j) = _
  rw [step_pivot hj, shapeS3_zero_right]

theorem tableS2 {j : ℕ} (hj : 1 ≤ j) (i : ℕ) :
    tagStep (shapeS2 j i) = some (shapeS2 (j - 1) (i + 1)) := by
  obtain ⟨q, rfl⟩ : ∃ q, j = q + 1 := ⟨j - 1, by omega⟩
  show tagStep (bcRep (q + 1) ++ encode i) = _
  rw [step_bc, List.append_assoc,
    show ([Sym.a] : Word) = encode 1 from rfl, ← encode_add]
  rfl

theorem tableS3 {j : ℕ} (hj : 1 ≤ j) (i : ℕ) :
    tagStep (shapeS3 j i) = some (shapeS3 (j - 1) (i + 3)) := by
  obtain ⟨q, rfl⟩ : ∃ q, j = q + 1 := ⟨j - 1, by omega⟩
  show tagStep (Sym.c :: (bcRep (q + 1) ++ encode i)) = _
  rw [step_cb, List.append_assoc,
    show ([Sym.a, Sym.a, Sym.a] : Word) = encode 3 from rfl, ← encode_add]
  rfl

theorem tableS3_exit {i : ℕ} (hi : 1 ≤ i) :
    tagStep (shapeS3 0 i) = some (shapeS1 (i + 2) 0) := by
  show tagStep (Sym.c :: encode i) = _
  rw [step_ca hi, shapeS1_zero_right]

/-! ## Parts (alpha), (gamma) -/

theorem encodingsInR_proof : encodingsInR :=
  fun n => Or.inl ⟨n, 0, (shapeS1_zero_right n).symm⟩

theorem canonicalShapes_proof : canonicalShapes :=
  ⟨shapeS1_zero_right, shapeS2_zero_right⟩

theorem parameterTable_proof : parameterTable :=
  ⟨fun _ j hi => tableS1_even hi j, fun _ hj => tableS1_pivot hj,
    by show List.length _ < 2; decide,
    fun _ i hj => tableS2 hj i, fun _ i hj => tableS3 hj i,
    fun _ hi => tableS3_exit hi,
    by show List.length _ < 2; decide,
    by show List.length _ < 2; decide⟩

theorem haltedExactly_proof : haltedExactly := by
  constructor
  · intro w
    constructor
    · rintro ⟨⟨i, j, rfl⟩ | ⟨j, i, rfl⟩ | ⟨j, i, rfl⟩, hh⟩
      · have hlen : (shapeS1 i j).length < 2 := hh
        rw [shapeS1_length] at hlen
        rcases i with _ | (_ | i)
        · obtain rfl : j = 0 := by omega
          left; rfl
        · obtain rfl : j = 0 := by omega
          right; left; rfl
        · exfalso; omega
      · have hlen : (shapeS2 j i).length < 2 := hh
        rw [shapeS2_length] at hlen
        obtain rfl : j = 0 := by omega
        rcases i with _ | (_ | i)
        · left; rfl
        · right; left; rfl
        · exfalso; omega
      · have hlen : (shapeS3 j i).length < 2 := hh
        rw [shapeS3_length] at hlen
        obtain rfl : j = 0 := by omega
        obtain rfl : i = 0 := by omega
        right; right; rfl
    · rintro (rfl | rfl | rfl)
      · exact ⟨Or.inl ⟨0, 0, rfl⟩, by show List.length _ < 2; decide⟩
      · exact ⟨Or.inl ⟨1, 0, rfl⟩, by show List.length _ < 2; decide⟩
      · exact ⟨Or.inr (Or.inr ⟨0, 0, rfl⟩),
          by show List.length _ < 2; decide⟩
  · rintro (⟨i, j, h⟩ | ⟨j, i, h⟩ | ⟨j, i, h⟩)
    · have hlen := congrArg List.length h
      simp only [List.length_cons, List.length_nil, shapeS1_length] at hlen
      obtain rfl : i = 1 := by omega
      obtain rfl : j = 0 := by omega
      exact absurd h (by decide)
    · have hlen := congrArg List.length h
      simp only [List.length_cons, List.length_nil, shapeS2_length] at hlen
      obtain rfl : j = 0 := by omega
      obtain rfl : i = 1 := by omega
      exact absurd h (by decide)
    · have hlen := congrArg List.length h
      simp only [List.length_cons, List.length_nil, shapeS3_length] at hlen
      obtain rfl : j = 0 := by omega
      obtain rfl : i = 0 := by omega
      exact absurd h (by decide)

/-! ## Part (beta): closure and reachability -/

theorem stepClosure_proof : stepClosure := by
  rintro w (⟨i, j, rfl⟩ | ⟨j, i, rfl⟩ | ⟨j, i, rfl⟩) hlen
  · rw [shapeS1_length] at hlen
    rcases i with _ | (_ | i)
    · -- i = 0: the word is (bc)^j = S2(j, 0), j >= 1
      have hj : 1 ≤ j := by omega
      refine ⟨shapeS2 (j - 1) 1, ?_, inR_S2 _ _⟩
      rw [shapeS1_zero_left]
      exact tableS2 hj 0
    · -- i = 1: the pivot row, j >= 1
      have hj : 1 ≤ j := by omega
      exact ⟨shapeS3 j 0, tableS1_pivot hj, inR_S3 _ _⟩
    · exact ⟨shapeS1 (i + 1 + 1 - 2) (j + 1), tableS1_even (by omega) j,
        inR_S1 _ _⟩
  · rw [shapeS2_length] at hlen
    rcases Nat.eq_zero_or_pos j with rfl | hj
    · -- j = 0: the word is a^i = S1(i, 0), i >= 2
      have hi : 2 ≤ i := by omega
      refine ⟨shapeS1 (i - 2) 1, ?_, inR_S1 _ _⟩
      rw [shapeS2_zero_left]
      exact tableS1_even hi 0
    · exact ⟨shapeS2 (j - 1) (i + 1), tableS2 hj i, inR_S2 _ _⟩
  · rcases Nat.eq_zero_or_pos j with rfl | hj
    · rw [shapeS3_length] at hlen
      have hi : 1 ≤ i := by omega
      exact ⟨shapeS1 (i + 2) 0, tableS3_exit hi, inR_S1 _ _⟩
    · exact ⟨shapeS3 (j - 1) (i + 3), tableS3 hj i, inR_S3 _ _⟩

theorem reachableInR_proof : reachableInR := by
  intro n t
  induction t with
  | zero =>
    intro v hv
    rw [run_zero] at hv
    rw [← Option.some.inj hv]
    exact encodingsInR_proof n
  | succ t ih =>
    intro v hv
    rw [run_succ] at hv
    cases hu : run (encode n) t with
    | none =>
      rw [hu] at hv
      exact absurd hv (by simp)
    | some u =>
      rw [hu] at hv
      have hv' : tagStep u = some v := hv
      have huR := ih u hu
      rcases Nat.lt_or_ge u.length 2 with hshort | hlen
      · rw [tagStep_eq_none hshort] at hv'
        exact absurd hv' (by simp)
      · obtain ⟨w', hw', hR⟩ := stepClosure_proof u huR hlen
        rw [hw'] at hv'
        rw [← Option.some.inj hv']
        exact hR

/-! ## Part (delta): the phase inductions with tails -/

/-- a-phase on S1 with a (bc)-tail: k a-steps from a^i (bc)^j reach
a^(i-2k) (bc)^(j+k), for 2k <= i (generalizes L17's `runA`). -/
theorem runS1 {i : ℕ} (j k : ℕ) (h : 2 * k ≤ i) :
    run (shapeS1 i j) k = some (shapeS1 (i - 2 * k) (j + k)) := by
  simp only [shapeS1]
  induction k with
  | zero => rfl
  | succ k ih =>
    rw [run_succ, ih (by omega)]
    show tagStep (encode (i - 2 * k) ++ bcRep (j + k)) = _
    rw [step_aa (show 2 ≤ i - 2 * k by omega), List.append_assoc,
      bcRep_append, show i - 2 * k - 2 = i - 2 * (k + 1) from by omega]
    rfl

/-- b-phase on S2 with an a-tail: k b-steps from (bc)^j a^i reach
(bc)^(j-k) a^(i+k), for k <= j (generalizes L17's `runB`). -/
theorem runS2 {j : ℕ} (i k : ℕ) (h : k ≤ j) :
    run (shapeS2 j i) k = some (shapeS2 (j - k) (i + k)) := by
  simp only [shapeS2]
  induction k with
  | zero => rfl
  | succ k ih =>
    rw [run_succ, ih (by omega)]
    show tagStep (bcRep (j - k) ++ encode (i + k)) = _
    obtain ⟨q, hq⟩ : ∃ q, j - k = q + 1 := ⟨j - k - 1, by omega⟩
    rw [hq, step_bc, List.append_assoc,
      show ([Sym.a] : Word) = encode 1 from rfl, ← encode_add,
      show q = j - (k + 1) from by omega]
    rfl

/-- c-phase on S3 with an a-tail: k c-steps from c (bc)^j a^i reach
c (bc)^(j-k) a^(i+3k), for k <= j (generalizes L17's `runC`). -/
theorem runS3 {j : ℕ} (i k : ℕ) (h : k ≤ j) :
    run (shapeS3 j i) k = some (shapeS3 (j - k) (i + 3 * k)) := by
  simp only [shapeS3]
  induction k with
  | zero => rfl
  | succ k ih =>
    rw [run_succ, ih (by omega)]
    show tagStep (Sym.c :: (bcRep (j - k) ++ encode (i + 3 * k))) = _
    obtain ⟨q, hq⟩ : ∃ q, j - k = q + 1 := ⟨j - k - 1, by omega⟩
    rw [hq, step_cb, List.append_assoc,
      show ([Sym.a, Sym.a, Sym.a] : Word) = encode 3 from rfl, ← encode_add,
      show q = j - (k + 1) from by omega,
      show i + 3 * k + 3 = i + 3 * (k + 1) from by omega]

/-! ## Part (delta): the exact descent counts -/

/-- Even S1 descent: q a-steps to (bc)^(j+q) = S2(j+q, 0), then j+q
b-steps to the pure-a word a^(j+q). -/
theorem descentS1_even {q : ℕ} (_hq : 1 ≤ q) (j : ℕ) :
    run (shapeS1 (2 * q) j) (q + (j + q)) = some (encode (j + q)) := by
  have hA : run (shapeS1 (2 * q) j) q = some (shapeS2 (j + q) 0) := by
    have h := runS1 (i := 2 * q) j q (by omega)
    rwa [show 2 * q - 2 * q = 0 from by omega, shapeS1_zero_left] at h
  rw [run_add hA]
  have h := runS2 (j := j + q) 0 (j + q) le_rfl
  rwa [Nat.sub_self, show 0 + (j + q) = j + q from by omega,
    shapeS2_zero_left, shapeS1_zero_right] at h

/-- Odd S1 descent: q a-steps to a (bc)^(j+q), the pivot, j+q c-steps
tripling into the a-block, and the exit -- reaching a^(3(j+q)+2). -/
theorem descentS1_odd {q j : ℕ} (hjq : 1 ≤ j + q) :
    run (shapeS1 (2 * q + 1) j) (q + 1 + (j + q) + 1) =
      some (encode (3 * (j + q) + 2)) := by
  have hA : run (shapeS1 (2 * q + 1) j) q = some (Sym.a :: bcRep (j + q)) := by
    have h := runS1 (i := 2 * q + 1) j q (by omega)
    rw [show 2 * q + 1 - 2 * q = 1 from by omega] at h
    exact h
  have hP : run (shapeS1 (2 * q + 1) j) (q + 1) =
      some (Sym.c :: bcRep (j + q)) := by
    rw [run_add hA]
    show tagStep (Sym.a :: bcRep (j + q)) = _
    exact step_pivot hjq
  have hC : run (shapeS1 (2 * q + 1) j) (q + 1 + (j + q)) =
      some (Sym.c :: encode (3 * (j + q))) := by
    rw [run_add hP]
    have h := runC (m := j + q) (j + q) le_rfl
    rwa [Nat.sub_self] at h
  rw [run_add hC]
  show tagStep (Sym.c :: encode (3 * (j + q))) = _
  rw [step_ca (by omega)]

/-- S2 descent: j b-steps to the pure-a word a^(i+j). -/
theorem descentS2 (j i : ℕ) :
    run (shapeS2 j i) j = some (encode (i + j)) := by
  have h := runS2 (j := j) i j le_rfl
  rwa [Nat.sub_self, shapeS2_zero_left, shapeS1_zero_right] at h

/-- S3 descent (j >= 1): j c-steps to c a^(i+3j), then the exit --
reaching a^(i+3j+2). -/
theorem descentS3 {j : ℕ} (hj : 1 ≤ j) (i : ℕ) :
    run (shapeS3 j i) (j + 1) = some (encode (i + 3 * j + 2)) := by
  have hC : run (shapeS3 j i) j = some (Sym.c :: encode (i + 3 * j)) := by
    have h := runS3 (j := j) i j le_rfl
    rwa [Nat.sub_self] at h
  rw [run_add hC]
  show tagStep (Sym.c :: encode (i + 3 * j)) = _
  rw [step_ca (by omega)]

/-- S3 exit descent: one step from c a^i to a^(i+2). -/
theorem descentS3_exit {i : ℕ} (hi : 1 ≤ i) :
    run (shapeS3 0 i) 1 = some (encode (i + 2)) := by
  show tagStep (Sym.c :: encode i) = _
  rw [step_ca hi]

theorem descentCounts_proof : descentCounts :=
  ⟨fun _ j hq => descentS1_even hq j, fun _ _ hjq => descentS1_odd hjq,
    fun j i _ => descentS2 j i, fun _ i hj => descentS3 hj i,
    fun _ hi => descentS3_exit hi⟩

/-! ## Part (delta): summary and termination equivalence -/

theorem pureAReach_proof : pureAReach := by
  rintro w (⟨i, j, rfl⟩ | ⟨j, i, rfl⟩ | ⟨j, i, rfl⟩)
  · obtain ⟨q, rfl | rfl⟩ : ∃ q, i = 2 * q ∨ i = 2 * q + 1 :=
      ⟨i / 2, by omega⟩
    · rcases Nat.eq_zero_or_pos q with rfl | hq
      · rcases Nat.eq_zero_or_pos j with rfl | hj
        · -- the empty word S1(0, 0)
          exact Or.inl ⟨0, shapeS1 (2 * 0) 0, run_zero _,
            by show List.length _ < 2; decide⟩
        · -- (bc)^j = S2(j, 0), j >= 1
          right
          refine ⟨j, encode (0 + j), ?_, 0 + j, by omega, rfl⟩
          rw [show (2 : ℕ) * 0 = 0 from rfl, shapeS1_zero_left]
          exact descentS2 j 0
      · exact Or.inr ⟨q + (j + q), encode (j + q), descentS1_even hq j,
          j + q, by omega, rfl⟩
    · rcases Nat.eq_zero_or_pos (j + q) with hjq | hjq
      · -- j + q = 0: the word is a^1 = "a", halted
        obtain rfl : j = 0 := by omega
        obtain rfl : q = 0 := by omega
        exact Or.inl ⟨0, shapeS1 (2 * 0 + 1) 0, run_zero _,
          by show List.length _ < 2; decide⟩
      · exact Or.inr ⟨q + 1 + (j + q) + 1, encode (3 * (j + q) + 2),
          descentS1_odd hjq, 3 * (j + q) + 2, by omega, rfl⟩
  · rcases Nat.eq_zero_or_pos j with rfl | hj
    · rcases Nat.eq_zero_or_pos i with rfl | hi
      · exact Or.inl ⟨0, shapeS2 0 0, run_zero _,
          by show List.length _ < 2; decide⟩
      · exact Or.inr ⟨0, shapeS2 0 i, run_zero _, i, hi,
          (shapeS2_zero_left i).trans (shapeS1_zero_right i)⟩
    · exact Or.inr ⟨j, encode (i + j), descentS2 j i, i + j, by omega, rfl⟩
  · rcases Nat.eq_zero_or_pos j with rfl | hj
    · rcases Nat.eq_zero_or_pos i with rfl | hi
      · exact Or.inl ⟨0, shapeS3 0 0, run_zero _,
          by show List.length _ < 2; decide⟩
      · exact Or.inr ⟨1, encode (i + 2), descentS3_exit hi, i + 2,
          by omega, rfl⟩
    · exact Or.inr ⟨j + 1, encode (i + 3 * j + 2), descentS3 hj i,
        i + 3 * j + 2, by omega, rfl⟩

theorem terminationEquiv_proof : terminationEquiv := by
  have h1 : (∀ w : Word, InR w → HaltsFrom w) ↔
      (∀ n : ℕ, 1 ≤ n → HaltsFrom (encode n)) := by
    constructor
    · exact fun h n _ => h (encode n) (encodingsInR_proof n)
    · intro h w hw
      rcases pureAReach_proof w hw with hH | ⟨t, v, hrun, p, hp, rfl⟩
      · exact hH
      · obtain ⟨s, u, hs, hu⟩ := h p hp
        exact ⟨t + s, u, by rw [run_add hrun]; exact hs, hu⟩
  refine ⟨h1, ?_⟩
  constructor
  · exact fun h n hn => (halts_iff hn).mp (h n hn)
  · exact fun h n hn => (halts_iff hn).mpr (h n hn)

/-! ## The claim -/

theorem claim : statement :=
  ⟨encodingsInR_proof, stepClosure_proof, reachableInR_proof,
    canonicalShapes_proof, parameterTable_proof, haltedExactly_proof,
    descentCounts_proof, pureAReach_proof, terminationEquiv_proof⟩

end Collatz.L18
