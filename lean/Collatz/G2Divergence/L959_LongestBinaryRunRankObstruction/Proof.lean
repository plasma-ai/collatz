/-
Collatz/G2Divergence/L959_LongestBinaryRunRankObstruction/Proof.lean -- proof
of claim L959.

Wiki claim: wiki/theory/g2_divergence/L959_longest_binary_run_rank_obstruction
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Run bounds by a finite automaton: `RB b K w` says no run of the digit
  `b` longer than `K` is an infix of `w`, and `RBa b K a v` is the same
  for `v` preceded by `a` copies of `b`; the lemmas `A_*` push it through
  separators, repeated blocks (`Pk`, `Fqk`, `Fik`, the tails `Tq`, `R'`)
  and a repeated `first | refine A_b ?_ | refine A_c .. | exact A_nil ..`
  scan, and `longestRun_eq` turns a bound plus a witnessing infix into
  `longestRun b w = K`.
* Carry blocks: `Blk q i cin cout` records `val i + 2^|q| cout =
  9 val q + cin` for the digit words of a multiplication-by-nine block
  (`Blk_append`; the blocks `Blk_A'`, `Blk_B`, `Blk_T`, `Blk_Pk0/1`,
  `Blk_F`, `Blk_ZT`, `Blk_OT`), assembled in `val_M` into
  `val (Mn ..) = 9 val (Wq ..) + 4`.
* The family (`part2`): for `r = runBound s` and every `L >= 5 S + 28`,
  writing `L = 4 r + 26 + 4 (j0 + 1) + delta`, the word `[1,1,0] ++ Wq ..`
  is the binary expansion of `n = 8 q + 3`, and `T^3 n = 9 q + 4` has
  the word `Mn ..` of length `L + 1`, both with longest zero and one
  runs `r`; `q + 1` is divisible by `2^r`, giving residue `-5` modulo
  `2^s`, and the depths and parities are read off `n + 1 = 4 (2 q + 1)`.
* The claim: with the statistic vector `vv s L` fixed along the family
  (`key`), a function `F` tending to infinity is bounded along the three
  guarded steps `L -> L + 1` by monotonicity, a contradiction, and a
  well-founded relation would carry an infinite descending `TransGen`
  chain.
-/
import Mathlib
import Collatz.G2Divergence.L959_LongestBinaryRunRankObstruction.Statement

open Filter

namespace Collatz.L959

def RB (b K : ℕ) (w : List ℕ) : Prop := ∀ j, List.replicate j b <:+: w → j ≤ K

theorem pre_sep {c : ℕ} : ∀ {u R v : List ℕ}, R <+: u ++ c :: v → c ∉ R → R <+: u
  | [], [], _, _, _ => List.nil_prefix
  | [], x :: R, v, h, hc => by
      rw [List.nil_append, List.cons_prefix_cons] at h
      exact (hc (by rw [← h.1]; exact List.mem_cons_self)).elim
  | _ :: _, [], _, _, _ => List.nil_prefix
  | a :: u, x :: R, v, h, hc => by
      rw [List.cons_append, List.cons_prefix_cons] at h
      rw [List.cons_prefix_cons]
      exact ⟨h.1, pre_sep h.2 (fun hm => hc (List.mem_cons_of_mem _ hm))⟩

theorem infix_sep {c : ℕ} {R : List ℕ} (hc : c ∉ R) :
    ∀ {u v : List ℕ}, R <:+: u ++ c :: v → R <:+: u ∨ R <:+: v
  | [], v, h => by
      rw [List.nil_append, List.infix_cons_iff] at h
      rcases h with h | h
      · left; exact (pre_sep (u := []) h hc).isInfix
      · right; exact h
  | a :: u, v, h => by
      rw [List.cons_append, List.infix_cons_iff] at h
      rcases h with h | h
      · left
        have h' : R <+: (a :: u) ++ c :: v := by simpa using h
        exact (pre_sep h' hc).isInfix
      · rcases infix_sep hc h with h | h
        · left; exact List.infix_cons h
        · right; exact h

theorem RB_len {b K : ℕ} {w : List ℕ} (h : w.length ≤ K) : RB b K w := fun j hj => by
  have := hj.length_le; simp at this; omega

theorem RB_sep {b K c : ℕ} (hc : c ≠ b) {u v : List ℕ} (hu : RB b K u) (hv : RB b K v) :
    RB b K (u ++ c :: v) := fun j hj => by
  have hm : c ∉ List.replicate j b := by
    intro h; exact hc (List.eq_of_mem_replicate h)
  rcases infix_sep hm hj with h | h
  · exact hu j h
  · exact hv j h

@[irreducible] def RBa (b K a : ℕ) (w : List ℕ) : Prop := RB b K (List.replicate a b ++ w)

theorem RBa_le {b K a : ℕ} {v : List ℕ} (h : RBa b K a v) : a ≤ K := by
  unfold RBa at h; exact h a (List.prefix_append _ _).isInfix

theorem A_nil {b K a : ℕ} (h : a ≤ K) : RBa b K a [] := by
  unfold RBa; exact RB_len (by simpa using h)

theorem A_b {b K a : ℕ} {v : List ℕ} (h : RBa b K (a+1) v) : RBa b K a (b :: v) := by
  unfold RBa at *; rwa [List.replicate_succ', List.append_assoc] at h

theorem A_c {b K a c : ℕ} {v : List ℕ} (hc : c ≠ b) (ha : a ≤ K) (h : RBa b K 0 v) :
    RBa b K a (c :: v) := by
  unfold RBa at *
  exact RB_sep hc (RB_len (by simpa using ha)) (by simpa using h)

theorem A_chunk {b K a c : ℕ} {u v : List ℕ} (hc : c ≠ b) (ha : a + u.length ≤ K)
    (h : RBa b K 0 v) : RBa b K a (u ++ c :: v) := by
  unfold RBa at *; rw [← List.append_assoc]
  exact RB_sep hc (RB_len (by simpa using ha)) (by simpa using h)

theorem A_repb {b K a n : ℕ} {v : List ℕ} (h : RBa b K (a+n) v) :
    RBa b K a (List.replicate n b ++ v) := by
  unfold RBa at *; rwa [List.replicate_add, List.append_assoc] at h

theorem A_repc0 {b K c : ℕ} {v : List ℕ} (hc : c ≠ b) (h : RBa b K 0 v) :
    ∀ n, RBa b K 0 (List.replicate n c ++ v)
  | 0 => by simpa using h
  | n+1 => by
      rw [List.replicate_succ, List.cons_append]
      exact A_c hc (Nat.zero_le _) (A_repc0 hc h n)

theorem A_repc {b K a c n : ℕ} {v : List ℕ} (hc : c ≠ b) (hn : 1 ≤ n) (ha : a ≤ K)
    (h : RBa b K 0 v) : RBa b K a (List.replicate n c ++ v) := by
  obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
  rw [List.replicate_succ, List.cons_append]
  exact A_c hc ha (A_repc0 hc h m)

theorem A_repc' {b K a c n : ℕ} {v : List ℕ} (hc : c ≠ b) (h1 : RBa b K a v)
    (h0 : RBa b K 0 v) : RBa b K a (List.replicate n c ++ v) := by
  rcases Nat.eq_zero_or_pos n with rfl | hn
  · simpa using h1
  · exact A_repc hc hn (RBa_le h1) h0

theorem RB_of_RBa {b K : ℕ} {w : List ℕ} (h : RBa b K 0 w) : RB b K w := by
  simpa [RBa] using h

theorem longestRun_eq {b K : ℕ} {w : List ℕ} (h1 : List.replicate K b <:+: w) (h2 : RB b K w) :
    longestRun b w = K := by
  unfold longestRun
  rw [Nat.findGreatest_eq_iff]
  refine ⟨?_, fun _ => h1, fun k hk _ hP => ?_⟩
  · have := h1.length_le; simpa using this
  · have := h2 k hP; omega

/-! ## Blocks -/

def P : List ℕ := [1,1,1,0,0,0]
def Pk (k : ℕ) : List ℕ := (List.replicate k P).flatten
def Fq : List ℕ := [1,0,0,0]
def Fi : List ℕ := [1,0,0,1]
def Fqk (j : ℕ) : List ℕ := (List.replicate j Fq).flatten
def Fik (j : ℕ) : List ℕ := (List.replicate j Fi).flatten
def E (e : ℕ) : List ℕ := List.take e P
def z (e : ℕ) : ℕ := if e < 3 then 0 else 1
def Tq (e : ℕ) : List ℕ := E e ++ [z e, 1, 0, 0, 0, 0, 0]
def R' : ℕ → List ℕ
  | 0 => [1,0,0,1,0]
  | 1 => [1,1,0,1,0]
  | 2 => [0,0,1,1,0]
  | 3 => [1,0,0,0,1]
  | 4 => [1,1,1,1,0]
  | _ => [0,1,1,1,0]

theorem Pk_succ (k : ℕ) : Pk (k+1) = P ++ Pk k := by simp [Pk, List.replicate_succ]
theorem Fqk_succ (j : ℕ) : Fqk (j+1) = Fq ++ Fqk j := by simp [Fqk, List.replicate_succ]
theorem Fik_succ (j : ℕ) : Fik (j+1) = Fi ++ Fik j := by simp [Fik, List.replicate_succ]

theorem R'_len (e : ℕ) : (R' e).length = 5 := by unfold R'; split <;> rfl

/-! automaton lemmas for symbolic blocks -/

theorem A_Pk1 {K : ℕ} {v : List ℕ} (hK : 3 ≤ K) (h : RBa 1 K 0 v) :
    ∀ k, RBa 1 K 0 (Pk k ++ v)
  | 0 => by simpa [Pk] using h
  | k+1 => by
      rw [Pk_succ, List.append_assoc]
      show RBa 1 K 0 (1 :: 1 :: 1 :: 0 :: 0 :: 0 :: (Pk k ++ v))
      (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega))))
      exact A_Pk1 hK h k

theorem A_Pk0 {K : ℕ} {v : List ℕ} (hK : 3 ≤ K) (h3 : RBa 0 K 3 v) :
    ∀ k a, a ≤ K → RBa 0 K a v → RBa 0 K a (Pk k ++ v)
  | 0, a, _, h => by simpa [Pk] using h
  | k+1, a, ha, _ => by
      rw [Pk_succ, List.append_assoc]
      show RBa 0 K a (1 :: 1 :: 1 :: 0 :: 0 :: 0 :: (Pk k ++ v))
      (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega))))
      exact A_Pk0 hK h3 k 3 hK h3

theorem A_Fq1 {K : ℕ} {v : List ℕ} (hK : 1 ≤ K) (h : RBa 1 K 0 v) :
    ∀ j, RBa 1 K 0 (Fqk j ++ v)
  | 0 => by simpa [Fqk] using h
  | j+1 => by
      rw [Fqk_succ, List.append_assoc]
      show RBa 1 K 0 (1 :: 0 :: 0 :: 0 :: (Fqk j ++ v))
      (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega))))
      exact A_Fq1 hK h j

theorem A_Fq0 {K : ℕ} {v : List ℕ} (hK : 3 ≤ K) (h3 : RBa 0 K 3 v) :
    ∀ j a, a ≤ K → RBa 0 K a v → RBa 0 K a (Fqk j ++ v)
  | 0, a, _, h => by simpa [Fqk] using h
  | j+1, a, ha, _ => by
      rw [Fqk_succ, List.append_assoc]
      show RBa 0 K a (1 :: 0 :: 0 :: 0 :: (Fqk j ++ v))
      (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega))))
      exact A_Fq0 hK h3 j 3 hK h3

theorem A_Fi0 {K : ℕ} {v : List ℕ} (hK : 2 ≤ K) (h : RBa 0 K 0 v) :
    ∀ j, RBa 0 K 0 (Fik j ++ v)
  | 0 => by simpa [Fik] using h
  | j+1 => by
      rw [Fik_succ, List.append_assoc]
      show RBa 0 K 0 (1 :: 0 :: 0 :: 1 :: (Fik j ++ v))
      (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega))))
      exact A_Fi0 hK h j

theorem A_Fi1 {K : ℕ} {v : List ℕ} (hK : 2 ≤ K) (h0 : RBa 1 K 0 v) (h1 : RBa 1 K 1 v) :
    ∀ j a, a ≤ 1 → RBa 1 K a (Fik j ++ v)
  | 0, a, ha => by
      interval_cases a
      · simpa [Fik] using h0
      · simpa [Fik] using h1
  | j+1, a, ha => by
      rw [Fik_succ, List.append_assoc]
      show RBa 1 K a (1 :: 0 :: 0 :: 1 :: (Fik j ++ v))
      (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega))))
      exact A_Fi1 hK h0 h1 j 1 le_rfl

theorem T_N1 {K e : ℕ} {v : List ℕ} (hK : 7 ≤ K) (he : e < 6) (h : RBa 1 K 0 v) :
    RBa 1 K 0 (Tq e ++ v) := by
  have : Tq e ++ v = (E e ++ [z e, 1]) ++ 0 :: (0 :: 0 :: 0 :: 0 :: v) := by
    simp [Tq]
  rw [this]
  refine A_chunk (by decide) ?_ ?_
  · simp [E, P]; omega
  · (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega)))); exact h

theorem T_N0 {K e a : ℕ} {v : List ℕ} (hK : 6 ≤ K) (he : e < 6) (ha : a ≤ 5)
    (h : RBa 0 K 5 v) : RBa 0 K a (Tq e ++ v) := by
  interval_cases e <;>
  · simp only [Tq, E, z, P, List.take, List.cons_append, List.nil_append]
    norm_num
    (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega))))
    exact h

theorem A_R1 {K e a : ℕ} {v : List ℕ} (hK : 6 ≤ K) (ha : a ≤ 1) (h : RBa 1 K 0 v) :
    RBa 1 K a (R' e ++ 0 :: v) :=
  A_chunk (by decide) (by rw [R'_len]; omega) h

theorem A_R0 {K e a : ℕ} {v : List ℕ} (hK : 4 ≤ K) (he : e < 6) (ha : a ≤ 1)
    (h : RBa 0 K 0 v) : RBa 0 K a (R' e ++ 0 :: 1 :: v) := by
  interval_cases e <;> interval_cases a <;>
  · simp only [R', List.cons_append, List.nil_append]
    (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega))))
    exact h

/-! ## Values -/

def val (l : List ℕ) : ℕ := Nat.ofDigits 2 l

def Blk (q i : List ℕ) (cin cout : ℕ) : Prop :=
  q.length = i.length ∧ val i + 2 ^ q.length * cout = 9 * val q + cin

theorem val_append (l1 l2 : List ℕ) : val (l1 ++ l2) = val l1 + 2 ^ l1.length * val l2 :=
  Nat.ofDigits_append

theorem Blk_append {q1 i1 q2 i2 : List ℕ} {c0 c1 c2 : ℕ} (h1 : Blk q1 i1 c0 c1)
    (h2 : Blk q2 i2 c1 c2) : Blk (q1 ++ q2) (i1 ++ i2) c0 c2 := by
  obtain ⟨l1, v1⟩ := h1
  obtain ⟨l2, v2⟩ := h2
  refine ⟨by simp [l1, l2], ?_⟩
  rw [val_append, val_append, List.length_append, pow_add, ← l1]
  have : 2 ^ q1.length * val i2 + 2 ^ q1.length * 2 ^ q2.length * c2
      = 2 ^ q1.length * (9 * val q2 + c1) := by rw [← v2]; ring
  nlinarith [this]

theorem val_rep0 (n : ℕ) : val (List.replicate n 0) = 0 := by
  induction n with
  | zero => rfl
  | succ n ih => simp [val, List.replicate_succ, Nat.ofDigits_cons] at *

theorem val_rep1 (n : ℕ) : val (List.replicate n 1) + 1 = 2 ^ n := by
  induction n with
  | zero => rfl
  | succ n ih =>
      simp only [val, List.replicate_succ, Nat.ofDigits_cons] at *
      rw [pow_succ]; omega

theorem Blk_nil (c : ℕ) : Blk [] [] c c := by simp [Blk, val]

theorem Blk_A (c : ℕ) : Blk (List.replicate (c+8) 1 ++ List.replicate (c+8) 0)
    ([1,1,0] ++ List.replicate (c+5) 1 ++ [0,0,0,1] ++ List.replicate (c+4) 0) 4 0 := by
  refine ⟨by simp; omega, ?_⟩
  simp only [List.append_assoc, val_append, val_rep0]
  have h1 := val_rep1 (c+8)
  have h2 := val_rep1 (c+5)
  have e1 : val [1,1,0] = 3 := by decide
  have e2 : val [0,0,0,1] = 8 := by decide
  simp only [List.length_replicate, List.length_cons, List.length_nil, e1, e2] at *
  rw [show c + 8 = (c+5) + 3 by ring, pow_add] at h1 ⊢
  norm_num at *
  omega

theorem Blk_B : Blk [1,1,1,1,1,0,0,0] [1,1,1,0,1,0,0,0] 0 1 := by unfold Blk; decide

theorem Blk_T : Blk [1,1,1,1,0,0,0,0] [1,1,1,0,0,0,0,1] 0 0 := by unfold Blk; decide

theorem Blk_rep0 (n : ℕ) : Blk (List.replicate n 0) (List.replicate n 0) 0 0 := by
  simp [Blk, val_rep0]

theorem Blk_Pk1 : ∀ k, Blk (Pk k) (List.replicate (6*k) 1) 0 0
  | 0 => by simpa [Pk] using Blk_nil 0
  | k+1 => by
      rw [Pk_succ, show 6 * (k+1) = 6 + 6 * k by ring, List.replicate_add]
      exact Blk_append (by unfold Blk; decide) (Blk_Pk1 k)

theorem Blk_Pk0 : ∀ k, Blk (Pk k) (List.replicate (6*k) 0) 1 1
  | 0 => by simpa [Pk] using Blk_nil 1
  | k+1 => by
      rw [Pk_succ, show 6 * (k+1) = 6 + 6 * k by ring, List.replicate_add]
      exact Blk_append (by unfold Blk; decide) (Blk_Pk0 k)

theorem Blk_F : ∀ j, Blk (Fqk j) (Fik j) 0 0
  | 0 => by simpa [Fqk, Fik] using Blk_nil 0
  | j+1 => by
      rw [Fqk_succ, Fik_succ]
      exact Blk_append (by unfold Blk; decide) (Blk_F j)

theorem Blk_ZT {e : ℕ} (he : e < 6) :
    Blk (Tq e) (List.replicate e 0 ++ 1 :: (R' e ++ [0])) 1 0 := by
  interval_cases e <;> (unfold Blk; decide)

theorem Blk_OT {e : ℕ} (he : e < 6) :
    Blk (Tq e) (List.replicate e 1 ++ 0 :: (R' e ++ [0])) 0 0 := by
  interval_cases e <;> (unfold Blk; decide)

theorem Blk_A' (r : ℕ) (hr : 8 ≤ r) : Blk (List.replicate r 1 ++ List.replicate r 0)
    ([1,1,0] ++ List.replicate (r-3) 1 ++ [0,0,0,1] ++ List.replicate (r-4) 0) 4 0 := by
  obtain ⟨c, rfl⟩ : ∃ c, r = c + 8 := ⟨r - 8, by omega⟩
  rw [show c + 8 - 3 = c + 5 by omega, show c + 8 - 4 = c + 4 by omega]
  exact Blk_A c

/-! ## The words -/

def Wq (r k e k' e' j0 δ : ℕ) : List ℕ :=
  List.replicate r 1 ++ (List.replicate r 0 ++ ([1,1,1,1,1,0,0,0] ++ (Pk k' ++ (Tq e' ++
    (Pk k ++ (Tq e ++ (Fqk (j0+1) ++ (List.replicate δ 0 ++ [1,1,1,1]))))))))

def Mn (r e e' j0 δ : ℕ) : List ℕ :=
  [1,1,0] ++ (List.replicate (r-3) 1 ++ ([0,0,0,1] ++ (List.replicate (r-4) 0 ++
    ([1,1,1,0,1] ++ (List.replicate r 0 ++ (1 :: (R' e' ++ (0 :: (List.replicate r 1 ++
    (0 :: (R' e ++ (0 :: (Fik (j0+1) ++ (List.replicate δ 0 ++ [1,1,1,0,0,0,0,1]))))))))))))))

theorem M_RB1 {r e e' j0 δ : ℕ} (hr : 8 ≤ r) (hδ : δ < 4) :
    RBa 1 r 0 (Mn r e e' j0 δ) := by
  unfold Mn
  (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega))))
  refine A_repb ?_
  (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega))))
  refine A_repc (by decide) (by omega) (by omega) ?_
  (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega))))
  refine A_repc (by decide) (by omega) (by omega) ?_
  (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega))))
  refine A_R1 (by omega) (by omega) ?_
  refine A_repb ?_
  (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega))))
  refine A_R1 (by omega) (by omega) ?_
  refine A_Fi1 (by omega) ?_ ?_ (j0+1) 0 (by omega)
  all_goals refine A_repc' (by decide) ?_ ?_
  all_goals (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega))))

theorem M_RB0 {r e e' j0 δ : ℕ} (hr : 8 ≤ r) (he : e < 6) (he' : e' < 6) (hδ : δ < 4) :
    RBa 0 r 0 (Mn r e e' j0 δ) := by
  have hrep : List.replicate r 1 = 1 :: List.replicate (r-1) 1 := by
    cases r with
    | zero => omega
    | succ n => rfl
  unfold Mn
  (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega))))
  refine A_repc (by decide) (by omega) (by omega) ?_
  (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega))))
  refine A_repb ?_
  (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega))))
  refine A_repb ?_
  (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega))))
  rw [hrep]
  refine A_R0 (by omega) he' (by omega) ?_
  refine A_repc (by decide) (by omega) (by omega) ?_
  (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega))))
  refine A_R0 (by omega) he (by omega) ?_
  (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega))))
  refine A_Fi0 (by omega) ?_ j0
  refine A_repb ?_
  (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega))))

theorem N_RB1 {r k e k' e' j0 δ : ℕ} (hr : 8 ≤ r) (he : e < 6) (he' : e' < 6) (hδ : δ < 4) :
    RBa 1 r 0 ([1,1,0] ++ Wq r k e k' e' j0 δ) := by
  unfold Wq
  (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega))))
  refine A_repb ?_
  refine A_repc (by decide) (by omega) (by omega) ?_
  (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega))))
  refine A_Pk1 (by omega) ?_ k'
  refine T_N1 (by omega) he' ?_
  refine A_Pk1 (by omega) ?_ k
  refine T_N1 (by omega) he ?_
  refine A_Fq1 (by omega) ?_ (j0+1)
  refine A_repc0 (by decide) ?_ δ
  (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega))))

theorem N_RB0 {r k e k' e' j0 δ : ℕ} (hr : 8 ≤ r) (he : e < 6) (he' : e' < 6) (hδ : δ < 4) :
    RBa 0 r 0 ([1,1,0] ++ Wq r k e k' e' j0 δ) := by
  unfold Wq
  (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega))))
  refine A_repc (by decide) (by omega) (by omega) ?_
  refine A_repb ?_
  (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega))))
  refine A_Pk0 (by omega) ?_ k' _ (by omega) ?_
  all_goals refine T_N0 (by omega) he' (by omega) ?_
  all_goals refine A_Pk0 (by omega) ?_ k _ (by omega) ?_
  all_goals refine T_N0 (by omega) he (by omega) ?_
  all_goals refine A_Fq0 (by omega) ?_ (j0+1) _ (by omega) ?_
  all_goals refine A_repb ?_
  all_goals (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega))))

theorem val_M {r k e k' e' j0 δ : ℕ} (hr : 8 ≤ r) (hk : r = 6*k+e) (he : e < 6)
    (hk' : r - 3 = 6*k'+e') (he' : e' < 6) :
    val (Mn r e e' j0 δ) = 9 * val (Wq r k e k' e' j0 δ) + 4 := by
  have hB := Blk_append (Blk_A' r hr) (Blk_append Blk_B (Blk_append (Blk_Pk0 k')
    (Blk_append (Blk_ZT he') (Blk_append (Blk_Pk1 k) (Blk_append (Blk_OT he)
    (Blk_append (Blk_F (j0+1)) (Blk_append (Blk_rep0 δ) Blk_T)))))))
  obtain ⟨_, hv⟩ := hB
  have hq : (List.replicate r 1 ++ List.replicate r 0) ++ ([1,1,1,1,1,0,0,0] ++ (Pk k' ++
      (Tq e' ++ (Pk k ++ (Tq e ++ (Fqk (j0+1) ++ (List.replicate δ 0 ++ [1,1,1,1,0,0,0,0])))))))
      = Wq r k e k' e' j0 δ ++ [0,0,0,0] := by simp [Wq]
  have hi : ([1,1,0] ++ List.replicate (r-3) 1 ++ [0,0,0,1] ++ List.replicate (r-4) 0) ++
      ([1,1,1,0,1,0,0,0] ++ (List.replicate (6*k') 0 ++ ((List.replicate e' 0 ++ 1 :: (R' e' ++ [0]))
      ++ (List.replicate (6*k) 1 ++ ((List.replicate e 1 ++ 0 :: (R' e ++ [0])) ++
      (Fik (j0+1) ++ (List.replicate δ 0 ++ [1,1,1,0,0,0,0,1])))))))
      = Mn r e e' j0 δ := by
    have h0 : List.replicate r 0 = List.replicate 3 0 ++ (List.replicate (6*k') 0 ++
        List.replicate e' 0) := by
      rw [← List.replicate_add, ← List.replicate_add]; congr 1; omega
    have h1 : List.replicate r 1 = List.replicate (6*k) 1 ++ List.replicate e 1 := by
      rw [← List.replicate_add]; congr 1
    simp only [Mn, h0, h1]
    simp
    rw [← List.append_assoc (List.replicate (6*k') 0), List.replicate_append_replicate,
      ← List.append_assoc (List.replicate (6*k) 1), List.replicate_append_replicate]
  rw [hq, hi, val_append] at hv
  have : val [0,0,0,0] = 0 := by decide
  rw [this] at hv
  simpa using hv

theorem len_Pk (k : ℕ) : (Pk k).length = 6 * k := by simp [Pk, P]; ring
theorem len_Fqk (j : ℕ) : (Fqk j).length = 4 * j := by simp [Fqk, Fq]; ring
theorem len_Fik (j : ℕ) : (Fik j).length = 4 * j := by simp [Fik, Fi]; ring
theorem len_Tq {e : ℕ} (he : e < 6) : (Tq e).length = e + 7 := by
  simp [Tq, E, P]; omega

theorem all_app {l1 l2 : List ℕ} (h1 : ∀ x ∈ l1, x < 2) (h2 : ∀ x ∈ l2, x < 2) :
    ∀ x ∈ l1 ++ l2, x < 2 := by
  intro x hx; rcases List.mem_append.1 hx with h | h
  · exact h1 x h
  · exact h2 x h
theorem all_cons {a : ℕ} {l : List ℕ} (ha : a < 2) (h : ∀ x ∈ l, x < 2) :
    ∀ x ∈ a :: l, x < 2 := by
  intro x hx; rcases List.mem_cons.1 hx with h' | h'
  · omega
  · exact h x h'
theorem all_nil : ∀ x ∈ ([] : List ℕ), x < 2 := by simp
theorem all_rep {b n : ℕ} (hb : b < 2) : ∀ x ∈ List.replicate n b, x < 2 := by
  intro x hx; rw [List.eq_of_mem_replicate hx]; exact hb
theorem all_P : ∀ x ∈ P, x < 2 := by decide
theorem all_Pk (k : ℕ) : ∀ x ∈ Pk k, x < 2 := by
  intro x hx; simp only [Pk, List.mem_flatten, List.mem_replicate] at hx
  obtain ⟨l, ⟨_, rfl⟩, hl⟩ := hx; exact all_P x hl
theorem all_Fqk (j : ℕ) : ∀ x ∈ Fqk j, x < 2 := by
  intro x hx; simp only [Fqk, List.mem_flatten, List.mem_replicate] at hx
  obtain ⟨l, ⟨_, rfl⟩, hl⟩ := hx; simp [Fq] at hl; omega
theorem all_Fik (j : ℕ) : ∀ x ∈ Fik j, x < 2 := by
  intro x hx; simp only [Fik, List.mem_flatten, List.mem_replicate] at hx
  obtain ⟨l, ⟨_, rfl⟩, hl⟩ := hx; simp [Fi] at hl; omega
theorem all_Tq (e : ℕ) : ∀ x ∈ Tq e, x < 2 := by
  refine all_app (fun x hx => all_P x (List.mem_of_mem_take hx)) ?_
  refine all_cons (by unfold z; split <;> norm_num) ?_
  decide
theorem all_R' (e : ℕ) : ∀ x ∈ R' e, x < 2 := by
  unfold R'; split <;> decide

theorem last1 {X : List ℕ} : ∀ h : X ++ [1] ≠ [], (X ++ [1]).getLast h ≠ 0 := by
  intro h; simp

theorem inf_app_left {R w : List ℕ} (h : R <:+: w) (x : List ℕ) : R <:+: x ++ w :=
  h.trans (List.suffix_append x w).isInfix
theorem inf_head (R t : List ℕ) : R <:+: R ++ t := (List.prefix_append R t).isInfix

theorem padic_odd {x : ℕ} (h : x % 2 = 1) : padicValNat 2 x = 0 :=
  padicValNat.eq_zero_of_not_dvd (by omega)

theorem part2 (s : ℕ) (hs : 1 ≤ s) (L : ℕ) (hL : 5 * bigS s + 28 ≤ L) :
    ∃ n : ℕ,
      2 ≤ n ∧ 2 ≤ collatzT n ∧ 2 ≤ collatzT (collatzT n) ∧
      ell n = L ∧ ell (collatzT^[3] n) = L + 1 ∧
      zRun n = runBound s ∧ oRun n = runBound s ∧
      zRun (collatzT^[3] n) = runBound s ∧ oRun (collatzT^[3] n) = runBound s ∧
      (n : ℤ) ≡ -5 [ZMOD 2 ^ s] ∧ ((collatzT^[3] n : ℕ) : ℤ) ≡ -5 [ZMOD 2 ^ s] ∧
      n % 2 = 1 ∧ collatzT n % 2 = 1 ∧ collatzT (collatzT n) % 2 = 0 ∧
      padicValNat 2 (n + 1) = 2 ∧ padicValNat 2 (collatzT n + 1) = 1 ∧
      padicValNat 2 (collatzT (collatzT n) + 1) = 0 := by
  have hbS : bigS s = runBound s + 2 := by simp only [runBound, bigS]; omega
  have hr8 : 8 ≤ runBound s := by simp only [runBound, bigS]; omega
  have hsr : s + 1 ≤ runBound s := by simp only [runBound, bigS]; omega
  generalize runBound s = r at hbS hr8 hsr ⊢
  rw [hbS] at hL
  obtain ⟨k, e, hk, he⟩ : ∃ k e, r = 6 * k + e ∧ e < 6 :=
    ⟨r / 6, r % 6, (Nat.div_add_mod r 6).symm, Nat.mod_lt _ (by norm_num)⟩
  obtain ⟨k', e', hk', he'⟩ : ∃ k e, r - 3 = 6 * k + e ∧ e < 6 :=
    ⟨(r-3) / 6, (r-3) % 6, (Nat.div_add_mod (r-3) 6).symm, Nat.mod_lt _ (by norm_num)⟩
  obtain ⟨j0, δ, hj, hδ⟩ : ∃ j0 δ, L = 4 * r + 26 + 4 * (j0 + 1) + δ ∧ δ < 4 :=
    ⟨(L - 4 * r - 26) / 4 - 1, (L - 4 * r - 26) % 4, by omega, Nat.mod_lt _ (by norm_num)⟩
  obtain ⟨q, hq⟩ : ∃ q, q = val (Wq r k e k' e' j0 δ) := ⟨_, rfl⟩
  have hNv : val ([1,1,0] ++ Wq r k e k' e' j0 δ) = 8 * q + 3 := by
    rw [val_append, show val [1,1,0] = 3 by decide, ← hq]; simp; ring
  have hMv : val (Mn r e e' j0 δ) = 9 * q + 4 := by rw [hq]; exact val_M hr8 hk he hk' he'
  have hdN : Nat.digits 2 (8 * q + 3) = [1,1,0] ++ Wq r k e k' e' j0 δ := by
    rw [← hNv]
    refine Nat.digits_ofDigits 2 (by norm_num) _ ?_ ?_
    · unfold Wq; (repeat (first | exact all_nil | exact all_rep (by norm_num) | exact all_Pk _ | exact all_Fqk _ | exact all_Fik _ | exact all_Tq _ | exact all_R' _ | refine all_app ?_ ?_ | refine all_cons (by norm_num) ?_))
    · have : [1,1,0] ++ Wq r k e k' e' j0 δ = ([1,1,0] ++ (List.replicate r 1 ++ (List.replicate r 0 ++
          ([1,1,1,1,1,0,0,0] ++ (Pk k' ++ (Tq e' ++ (Pk k ++ (Tq e ++ (Fqk (j0+1) ++
          (List.replicate δ 0 ++ [1,1,1])))))))))) ++ [1] := by
        simp [Wq]
      rw [this]; exact last1
  have hdM : Nat.digits 2 (9 * q + 4) = Mn r e e' j0 δ := by
    rw [← hMv]
    refine Nat.digits_ofDigits 2 (by norm_num) _ ?_ ?_
    · unfold Mn; (repeat (first | exact all_nil | exact all_rep (by norm_num) | exact all_Pk _ | exact all_Fqk _ | exact all_Fik _ | exact all_Tq _ | exact all_R' _ | refine all_app ?_ ?_ | refine all_cons (by norm_num) ?_))
    · have : Mn r e e' j0 δ = ([1,1,0] ++ (List.replicate (r-3) 1 ++ ([0,0,0,1] ++
          (List.replicate (r-4) 0 ++ ([1,1,1,0,1] ++ (List.replicate r 0 ++ (1 :: (R' e' ++
          (0 :: (List.replicate r 1 ++ (0 :: (R' e ++ (0 :: (Fik (j0+1) ++
          (List.replicate δ 0 ++ [1,1,1,0,0,0,0]))))))))))))))) ++ [1] := by
        simp [Mn]
      rw [this]; exact last1
  have hT1 : collatzT (8 * q + 3) = 12 * q + 5 := by
    rw [collatzT_of_odd (by omega)]; omega
  have hT2 : collatzT (12 * q + 5) = 18 * q + 8 := by
    rw [collatzT_of_odd (by omega)]; omega
  have hT3 : collatzT (18 * q + 8) = 9 * q + 4 := by
    rw [collatzT_of_even (by omega)]; omega
  have hit : collatzT^[3] (8 * q + 3) = 9 * q + 4 := by
    show collatzT (collatzT (collatzT (8 * q + 3))) = _
    rw [hT1, hT2, hT3]
  -- residue
  have hdvd : (2:ℤ) ^ s ∣ (q:ℤ) + 1 := by
    have h1 := val_rep1 r
    have hq' : q = val (List.replicate r 1) + 2 ^ r * val (List.replicate r 0 ++
        ([1,1,1,1,1,0,0,0] ++ (Pk k' ++ (Tq e' ++ (Pk k ++ (Tq e ++ (Fqk (j0+1) ++
        (List.replicate δ 0 ++ [1,1,1,1])))))))) := by
      rw [hq]; unfold Wq; rw [val_append, List.length_replicate]
    have : q + 1 = 2 ^ r * (1 + val (List.replicate r 0 ++
        ([1,1,1,1,1,0,0,0] ++ (Pk k' ++ (Tq e' ++ (Pk k ++ (Tq e ++ (Fqk (j0+1) ++
        (List.replicate δ 0 ++ [1,1,1,1]))))))))) := by rw [hq']; ring_nf; omega
    have hd : 2 ^ s ∣ q + 1 := by
      rw [this]; exact Dvd.dvd.mul_right (pow_dvd_pow 2 (by omega)) _
    exact_mod_cast hd
  refine ⟨8 * q + 3, by omega, by rw [hT1]; omega, by rw [hT1, hT2]; omega, ?_, ?_, ?_, ?_,
    ?_, ?_, ?_, ?_, by omega, by rw [hT1]; omega, by rw [hT1, hT2]; omega, ?_, ?_, ?_⟩
  · unfold ell; rw [hdN]; simp [Wq, len_Pk, len_Tq he, len_Tq he', len_Fqk]; omega
  · unfold ell; rw [hit, hdM]; simp [Mn, len_Fik, R'_len]; omega
  · unfold zRun; rw [hdN]
    refine longestRun_eq ?_ (RB_of_RBa (N_RB0 hr8 he he' hδ))
    · unfold Wq; (repeat (first | exact inf_head _ _ | refine inf_app_left ?_ _ | refine List.infix_cons ?_))
  · unfold oRun; rw [hdN]
    refine longestRun_eq ?_ (RB_of_RBa (N_RB1 hr8 he he' hδ))
    · unfold Wq; (repeat (first | exact inf_head _ _ | refine inf_app_left ?_ _ | refine List.infix_cons ?_))
  · unfold zRun; rw [hit, hdM]
    refine longestRun_eq ?_ (RB_of_RBa (M_RB0 hr8 he he' hδ))
    · unfold Mn; (repeat (first | exact inf_head _ _ | refine inf_app_left ?_ _ | refine List.infix_cons ?_))
  · unfold oRun; rw [hit, hdM]
    refine longestRun_eq ?_ (RB_of_RBa (M_RB1 hr8 hδ))
    · unfold Mn; (repeat (first | exact inf_head _ _ | refine inf_app_left ?_ _ | refine List.infix_cons ?_))
  · rw [Int.modEq_iff_dvd]
    have : (-5 : ℤ) - ((8 * q + 3 : ℕ) : ℤ) = -8 * ((q:ℤ) + 1) := by push_cast; ring
    rw [this]; exact Dvd.dvd.mul_left hdvd _
  · rw [hit, Int.modEq_iff_dvd]
    have : (-5 : ℤ) - ((9 * q + 4 : ℕ) : ℤ) = -9 * ((q:ℤ) + 1) := by push_cast; ring
    rw [this]; exact Dvd.dvd.mul_left hdvd _
  · rw [show 8 * q + 3 + 1 = 2 ^ 2 * (2 * q + 1) by ring, padicValNat.mul (by norm_num) (by omega),
      padicValNat.prime_pow, padic_odd (by omega)]
  · rw [hT1, show 12 * q + 5 + 1 = 2 ^ 1 * (6 * q + 3) by ring,
      padicValNat.mul (by norm_num) (by omega), padicValNat.prime_pow, padic_odd (by omega)]
  · rw [hT1, hT2]; exact padic_odd (by omega)

def vv (s L : ℕ) : ℕ × ℕ × ℕ × ℕ := (L, runBound s, runBound s, ((-5 : ℤ) % 2 ^ s).toNat)

theorem hres {s x : ℕ} (hx : (x:ℤ) ≡ -5 [ZMOD 2^s]) : x % 2^s = ((-5 : ℤ) % 2 ^ s).toNat := by
  have : ((x % 2^s : ℕ) : ℤ) = (-5) % 2^s := by push_cast; exact hx
  rw [← this, Int.toNat_natCast]

theorem key (s : ℕ) (hs : 1 ≤ s) (d : ℕ) (hd : 2 ≤ d) (L : ℕ) (hL : 5 * bigS s + 28 ≤ L) :
    ∃ n, 2 ≤ n ∧ 2 ≤ collatzT n ∧ 2 ≤ collatzT (collatzT n) ∧ stats s n = vv s L ∧
      stats s (collatzT (collatzT (collatzT n))) = vv s (L+1) ∧
      padicValNat 2 (n+1) ≤ d ∧ padicValNat 2 (collatzT n + 1) ≤ d ∧
      padicValNat 2 (collatzT (collatzT n) + 1) ≤ d ∧ L ≤ n := by
  obtain ⟨n, h1, h2, h3, h4, h5, h6, h7, h8, h9, h10, h11, -, -, -, h15, h16, h17⟩ :=
    part2 s hs L hL
  refine ⟨n, h1, h2, h3, ?_, ?_, by omega, by omega, by omega, ?_⟩
  · simp only [stats, vv, h4, h6, h7, hres h10]
  · have e3 : collatzT (collatzT (collatzT n)) = collatzT^[3] n := rfl
    rw [e3]; simp only [stats, vv, h5, h8, h9, hres h11]
  · rw [← h4]; unfold ell
    exact (Nat.digits_length_le_iff (b := 2) (k := n) (by norm_num) n).2 Nat.lt_two_pow_self

theorem claim : statement := by
  unfold statement
  refine ⟨fun s hs d hd => ⟨?_, ?_⟩, fun s hs L hL => part2 s hs L hL⟩
  · rintro ⟨F, hF, hstep⟩
    have hmono : ∀ L, 5 * bigS s + 28 ≤ L → F (vv s (L+1)) ≤ F (vv s L) := by
      intro L hL
      obtain ⟨n, h1, h2, h3, h4, h5, h6, h7, h8, -⟩ := key s hs d hd L hL
      have a1 := hstep n h1 h6
      have a2 := hstep _ h2 h7
      have a3 := hstep _ h3 h8
      rw [← h4, ← h5]; linarith
    have hb : ∀ L, 5 * bigS s + 28 ≤ L →
        F (vv s L) ≤ F (vv s (5 * bigS s + 28)) := by
      intro L hL
      induction L, hL using Nat.le_induction with
      | base => exact le_refl _
      | succ L hL ih => exact (hmono L hL).trans ih
    obtain ⟨N, hN⟩ := Filter.eventually_atTop.1
      (Filter.tendsto_atTop.1 hF (F (vv s (5 * bigS s + 28)) + 1))
    obtain ⟨n, -, -, -, h4, -, -, -, -, h9⟩ :=
      key s hs d hd (5 * bigS s + 28 + N) (by omega)
    have h1 := hN n (by omega)
    rw [h4] at h1
    have h2 := hb (5 * bigS s + 28 + N) (by omega)
    linarith
  · rintro ⟨rel, hwf, hstep⟩
    have hT := hwf.transGen
    have hchain : ∀ i, Relation.TransGen rel (vv s (5 * bigS s + 28 + (i+1)))
        (vv s (5 * bigS s + 28 + i)) := by
      intro i
      obtain ⟨n, h1, h2, h3, h4, h5, h6, h7, h8, -⟩ :=
        key s hs d hd (5 * bigS s + 28 + i) (by omega)
      rw [← h4, show 5 * bigS s + 28 + (i+1) = 5 * bigS s + 28 + i + 1
        by ring, ← h5]
      exact ((Relation.TransGen.single (hstep _ h3 h8)).tail (hstep _ h2 h7)).tail (hstep _ h1 h6)
    obtain ⟨i, hi⟩ := @WellFounded.not_rel_apply_succ _ _ hT
      (fun i => vv s (5 * bigS s + 28 + i))
    exact hi (hchain i)

end Collatz.L959
