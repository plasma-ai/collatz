/-
Collatz/G2Divergence/L960_JointProfileRunRankObstruction/Proof.lean -- proof
of claim L960.

Wiki claim: wiki/theory/g2_divergence/L960_joint_profile_run_rank_obstruction
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Reversal and walks: `rev K` reverses `K` state bits (`rev_step`), so the
  card's transitions `(q, b)` are the window-graph edges
  `iota (q, b) = rev q + 2^K b` met by `walk (2^K) (rev q)`
  (`trans_walk`, `count_trans`); `walk N v l` and `endw N v l` are walks
  in the binary graph of claim L957 on `N` vertices, with the closed form
  `endw_eq`. The carry graph `H_(9,M)` is `walk (9 * 2^K)`; its input and
  output projections are `walk_in`, `walk_out`, and `run_out` gives the
  multiplication-by-nine value identity and output memory.
* Graph facts: closed walks are circulations (`closed_circ`), a positive
  circulation contains a cycle of length at most `N` (`cycle_exists`), and
  is a sum of such cycles (`decomp`); maximal edge-disjoint closed walks
  give an Euler circuit `ε` of `H_(9,M)` at the carry root `rho K`
  (`euler`); strong connectivity supplies paths (`path_of_rtg`).
* Finite quotient: from L957 (`base_PD`, `allK`) both coordinates of the
  joint image can be adjusted by multiples of one `d` up to the all-nine
  vector `pv` (`adjust`); classes modulo `d` together with the terminal
  input memory `X` (updated by `phi`) form a finite state space, whose
  eventual cycle yields signed carry circulations `hh` with
  `in(hh (e+1)) = out(hh e) + δ(X e) - kk e • pv` (`flow_cycle`). On any
  cycle of memories some step flushes carry eight (`exists_gain`).
* Run-setting walk: `wW`, `oW` assemble the multiplication-by-nine blocks
  of claim L959 (`Blk_W`) into a closed root walk whose input and output
  have zero and one runs exactly `r` (`W_facts`); the run automaton of
  L959 bounds the prefixes (`nRB0`, `nRB1`, `yRB0`, `yRB1`), and
  `RBa_blocks` bounds concatenations of blocks containing both digits.
* Realization: each `hh e` plus a multiple of the all-one circulation is a
  sum of cycles, each inserted into its own copy of `ε` (`dec`,
  `dec_facts`, `blocks_facts`); the leg word is the low word, `wW`, `t`
  pump copies of `ε`, the decorated and plain circuits, and a terminal
  path to `9X + 8`. `leg_val` reads off `n = 8q + 3`, `T^3 n = 9q + 4`
  and both canonical digit words, `leg_prof` their profile vectors and
  final memories, and `family` checks the run maxima, residues, the
  profile matching after the offset `kk e` and the nine-per-pump
  growth; the positive offset sum follows by summing lengths around the
  cycle.
* The claim: along the cyclic chain of legs with parameters advanced by
  the offsets (`psum`, `idx`), a coercive rank is bounded on integers
  tending to infinity, and a well-founded rank would carry an infinite
  descending `TransGen` chain (`nonexist`).
-/
import Mathlib
import Collatz.G2Divergence.L957_OddMultiplierCirculationLattice.Proof
import Collatz.G2Divergence.L959_LongestBinaryRunRankObstruction.Proof
import Collatz.G2Divergence.L960_JointProfileRunRankObstruction.Statement

namespace Collatz.L960

/-! ## Bit reversal of states -/

/-- Reversal of the `K` low bits of `q`. -/
def rev : ℕ → ℕ → ℕ
  | 0, _ => 0
  | K + 1, q => q % 2 * 2 ^ K + rev K (q / 2)

theorem rev_lt : ∀ (K q : ℕ), rev K q < 2 ^ K
  | 0, _ => by simp [rev]
  | K + 1, q => by
      have h := rev_lt K (q / 2)
      have : q % 2 ≤ 1 := by omega
      simp only [rev, pow_succ]
      nlinarith

theorem rev_top : ∀ (K q : ℕ), q < 2 ^ (K + 1) →
    rev (K + 1) q = 2 * rev K (q % 2 ^ K) + q / 2 ^ K
  | 0, q, h => by simp [rev]; omega
  | K + 1, q, h => by
      have ih := rev_top K (q / 2) (by rw [pow_succ] at h; omega)
      have e1 : q % 2 ^ (K + 1) % 2 = q % 2 := by
        rw [pow_succ', Nat.mod_mul_right_mod]
      have e2 : q % 2 ^ (K + 1) / 2 = q / 2 % 2 ^ K := by
        rw [pow_succ', Nat.mod_mul_right_div_self]
      have e3 : q / 2 / 2 ^ K = q / 2 ^ (K + 1) := by
        rw [Nat.div_div_eq_div_mul, pow_succ, mul_comm]
      rw [rev, ih, rev, e1, e2, e3, pow_succ]
      ring

theorem rev_step (K q b : ℕ) (hq : q < 2 ^ K) (hb : b < 2) :
    rev K ((2 * q + b) % 2 ^ K) = (rev K q + 2 ^ K * b) / 2 := by
  cases K with
  | zero => simp [rev]; omega
  | succ K =>
      have hw : (2 * q + b) % 2 ^ (K + 1) % 2 = b := by
        rw [pow_succ', Nat.mod_mul_right_mod]; omega
      have hw2 : (2 * q + b) % 2 ^ (K + 1) / 2 = q % 2 ^ K := by
        rw [pow_succ', Nat.mod_mul_right_div_self, show (2 * q + b) / 2 = q by omega]
      have ht := rev_top K q hq
      have hlt : q / 2 ^ K < 2 := by
        rw [Nat.div_lt_iff_lt_mul (by positivity)]; rw [pow_succ] at hq; omega
      rw [rev, hw, hw2, ht, pow_succ]
      rw [show 2 ^ K * 2 * b = 2 * (b * 2 ^ K) by ring]
      generalize b * 2 ^ K = B
      generalize rev K (q % 2 ^ K) = R
      generalize q / 2 ^ K = G at hlt ⊢
      omega

theorem rev_inj : ∀ (K q q' : ℕ), q < 2 ^ K → q' < 2 ^ K → rev K q = rev K q' → q = q'
  | 0, q, q', h, h', _ => by simp at h h'; omega
  | K + 1, q, q', h, h', he => by
      simp only [rev] at he
      have r1 := rev_lt K (q / 2)
      have r2 := rev_lt K (q' / 2)
      have a1 : q % 2 = q' % 2 := by
        rcases Nat.mod_two_eq_zero_or_one q with x | x <;>
        rcases Nat.mod_two_eq_zero_or_one q' with y | y <;> simp [x, y] at he ⊢ <;> omega
      rw [a1] at he
      have := rev_inj K (q / 2) (q' / 2) (by rw [pow_succ] at h; omega)
        (by rw [pow_succ] at h'; omega) (by omega)
      omega

theorem rev_ones : ∀ K : ℕ, rev K (2 ^ K - 1) = 2 ^ K - 1
  | 0 => by simp [rev]
  | K + 1 => by
      have h1 : (2 ^ (K + 1) - 1) % 2 = 1 := by
        rw [pow_succ]; have := Nat.one_le_two_pow (n := K); omega
      have h2 : (2 ^ (K + 1) - 1) / 2 = 2 ^ K - 1 := by
        rw [pow_succ]; have := Nat.one_le_two_pow (n := K); omega
      rw [rev, h1, h2, rev_ones K, pow_succ]
      have := Nat.one_le_two_pow (n := K); omega

theorem rev_zero : ∀ K : ℕ, rev K 0 = 0
  | 0 => rfl
  | K + 1 => by simp [rev, rev_zero K]

theorem rev_one (K : ℕ) : rev (K + 1) 1 = 2 ^ K := by
  simp [rev, rev_zero]

/-! ## Walks in the binary graphs -/

/-- The edges of the walk from `v` reading the bits `l` in the binary graph on
`N` vertices: the digit `e` at vertex `v` is the edge `v + N e`. -/
def walk (N : ℕ) : ℕ → List ℕ → List ℕ
  | _, [] => []
  | v, e :: l => (v + N * e) :: walk N ((v + N * e) / 2) l

/-- The end vertex of that walk. -/
def endw (N : ℕ) : ℕ → List ℕ → ℕ
  | v, [] => v
  | v, e :: l => endw N ((v + N * e) / 2) l

theorem walk_append (N v : ℕ) (l1 l2 : List ℕ) :
    walk N v (l1 ++ l2) = walk N v l1 ++ walk N (endw N v l1) l2 := by
  induction l1 generalizing v with
  | nil => rfl
  | cons e l ih => simp [walk, endw, ih]

theorem endw_append (N v : ℕ) (l1 l2 : List ℕ) :
    endw N v (l1 ++ l2) = endw N (endw N v l1) l2 := by
  induction l1 generalizing v with
  | nil => rfl
  | cons e l ih => simp [endw, ih]

theorem walk_length (N v : ℕ) (l : List ℕ) : (walk N v l).length = l.length := by
  induction l generalizing v with
  | nil => rfl
  | cons e l ih => simp [walk, ih]

def bits (l : List ℕ) : Prop := ∀ x ∈ l, x < 2

theorem endw_lt (N v : ℕ) (l : List ℕ) (hv : v < N) (hl : bits l) : endw N v l < N := by
  induction l generalizing v with
  | nil => exact hv
  | cons e l ih =>
      have he := hl e (by simp)
      exact ih _ (by
        have : N * e ≤ N := by
          rcases (show e = 0 ∨ e = 1 by omega) with h | h <;> subst h <;> simp
        omega) (fun x hx => hl x (by simp [hx]))

theorem walk_lt (N v : ℕ) (l : List ℕ) (hv : v < N) (hl : bits l) :
    ∀ R ∈ walk N v l, R < 2 * N := by
  induction l generalizing v with
  | nil => simp [walk]
  | cons e l ih =>
      have he := hl e (by simp)
      have hN : N * e ≤ N := by
        rcases (show e = 0 ∨ e = 1 by omega) with h | h <;> subst h <;> simp
      intro R hR
      simp only [walk, List.mem_cons] at hR
      rcases hR with h | h
      · omega
      · exact ih _ (by omega) (fun x hx => hl x (by simp [hx])) R h

/-- The value of a bit list read least significant bit first. -/
def val (l : List ℕ) : ℕ := Nat.ofDigits 2 l

theorem val_cons (b : ℕ) (l : List ℕ) : val (b :: l) = b + 2 * val l := by
  simp [val, Nat.ofDigits_cons]

theorem val_append' (l1 l2 : List ℕ) : val (l1 ++ l2) = val l1 + 2 ^ l1.length * val l2 :=
  Nat.ofDigits_append

theorem val_lt (l : List ℕ) (hl : bits l) : val l < 2 ^ l.length := by
  induction l with
  | nil => simp [val]
  | cons b l ih =>
      rw [val_cons, List.length_cons, pow_succ]
      have := ih (fun x hx => hl x (by simp [hx]))
      have := hl b (by simp)
      omega

theorem endw_eq (N v : ℕ) (l : List ℕ) : endw N v l = (v + N * val l) / 2 ^ l.length := by
  induction l generalizing v with
  | nil => simp [endw, val]
  | cons e l ih =>
      rw [endw, ih, val_cons, List.length_cons, pow_succ, mul_comm (2 ^ l.length) 2,
        ← Nat.div_div_eq_div_mul]
      congr 1
      rw [show v + N * (e + 2 * val l) = (v + N * e) + 2 * (N * val l) by ring,
        Nat.add_mul_div_left _ _ (by norm_num)]

theorem val_inj (l l' : List ℕ) (hl : bits l) (hl' : bits l') (hlen : l.length = l'.length)
    (hv : val l = val l') : l = l' := by
  induction l generalizing l' with
  | nil =>
      cases l' with
      | nil => rfl
      | cons _ _ => simp at hlen
  | cons b l ih =>
      cases l' with
      | nil => simp at hlen
      | cons b' l' =>
          rw [val_cons, val_cons] at hv
          have hb := hl b (by simp)
          have hb' := hl' b' (by simp)
          have e1 : b = b' := by omega
          subst e1
          rw [ih l' (fun x hx => hl x (by simp [hx])) (fun x hx => hl' x (by simp [hx]))
            (by simpa using hlen) (by omega)]

/-! ## Claim states and the window graph -/

theorem transitions_append (K q : ℕ) (l1 l2 : List ℕ) :
    transitions K q (l1 ++ l2) = transitions K q l1 ++ transitions K (finalState K q l1) l2 := by
  induction l1 generalizing q with
  | nil => rfl
  | cons b l ih => simp [transitions, finalState, ih]

theorem finalState_append (K q : ℕ) (l1 l2 : List ℕ) :
    finalState K q (l1 ++ l2) = finalState K (finalState K q l1) l2 := by
  induction l1 generalizing q with
  | nil => rfl
  | cons b l ih => simp [finalState, ih]

theorem finalState_lt (K q : ℕ) (l : List ℕ) (hq : q < 2 ^ K) : finalState K q l < 2 ^ K := by
  induction l generalizing q with
  | nil => exact hq
  | cons b l ih => exact ih _ (Nat.mod_lt _ (by positivity))

/-- The index `rev q + 2^K b` of the window-graph edge of the transition `(q, b)`. -/
def iota (K : ℕ) (p : ℕ × ℕ) : ℕ := rev K p.1 + 2 ^ K * p.2

theorem trans_walk (K q : ℕ) (l : List ℕ) (hq : q < 2 ^ K) (hl : bits l) :
    (transitions K q l).map (iota K) = walk (2 ^ K) (rev K q) l ∧
      rev K (finalState K q l) = endw (2 ^ K) (rev K q) l := by
  induction l generalizing q with
  | nil => exact ⟨rfl, rfl⟩
  | cons b l ih =>
      have hb := hl b (by simp)
      obtain ⟨i1, i2⟩ := ih (stepState K q b) (Nat.mod_lt _ (by positivity))
        (fun x hx => hl x (by simp [hx]))
      have hs : rev K (stepState K q b) = (rev K q + 2 ^ K * b) / 2 := rev_step K q b hq hb
      refine ⟨?_, ?_⟩
      · simp only [transitions, List.map_cons, walk, iota, i1, hs]
      · simp only [finalState, endw, i2, hs]

theorem trans_mem (K q : ℕ) (l : List ℕ) (hq : q < 2 ^ K) (hl : bits l) :
    ∀ p ∈ transitions K q l, p.1 < 2 ^ K ∧ p.2 < 2 := by
  induction l generalizing q with
  | nil => simp [transitions]
  | cons b l ih =>
      intro p hp
      simp only [transitions, List.mem_cons] at hp
      rcases hp with h | h
      · subst h; exact ⟨hq, hl b (by simp)⟩
      · exact ih _ (Nat.mod_lt _ (by positivity)) (fun x hx => hl x (by simp [hx])) p h

theorem iota_inj (K : ℕ) (p p' : ℕ × ℕ) (h1 : p.1 < 2 ^ K) (h2 : p.2 < 2)
    (h1' : p'.1 < 2 ^ K) (h2' : p'.2 < 2) (he : iota K p = iota K p') : p = p' := by
  unfold iota at he
  have r1 := rev_lt K p.1
  have r2 := rev_lt K p'.1
  have e2 : p.2 = p'.2 := by
    rcases (show p.2 = 0 ∨ p.2 = 1 by omega) with a | a <;>
    rcases (show p'.2 = 0 ∨ p'.2 = 1 by omega) with b | b <;> rw [a, b] at he <;>
      simp at he <;> omega
  rw [e2] at he
  have e1 := rev_inj K _ _ h1 h1' (by omega)
  exact Prod.ext e1 e2

theorem iota_lt (K : ℕ) (p : ℕ × ℕ) (h2 : p.2 < 2) : iota K p < 2 * 2 ^ K := by
  unfold iota
  have := rev_lt K p.1
  have : 2 ^ K * p.2 ≤ 2 ^ K := by
    rcases (show p.2 = 0 ∨ p.2 = 1 by omega) with a | a <;> rw [a] <;> simp
  omega

theorem count_trans (K q : ℕ) (l : List ℕ) (hq : q < 2 ^ K) (hl : bits l) (p : ℕ × ℕ)
    (h1 : p.1 < 2 ^ K) (h2 : p.2 < 2) :
    (transitions K q l).count p = (walk (2 ^ K) (rev K q) l).count (iota K p) := by
  rw [← (trans_walk K q l hq hl).1]
  have hm := trans_mem K q l hq hl
  generalize transitions K q l = T at hm
  induction T with
  | nil => simp
  | cons a T ih =>
      have ha := hm a (by simp)
      rw [List.map_cons, List.count_cons, List.count_cons,
        ih (fun x hx => hm x (by simp [hx]))]
      congr 1
      by_cases hpa : a = p
      · subst hpa; simp
      · have : iota K a ≠ iota K p := fun he => hpa (iota_inj K a p ha.1 ha.2 h1 h2 he)
        simp [hpa, this]

theorem count_trans_out (K q : ℕ) (l : List ℕ) (hq : q < 2 ^ K) (hl : bits l) (p : ℕ × ℕ)
    (h : ¬ (p.1 < 2 ^ K ∧ p.2 < 2)) : (transitions K q l).count p = 0 := by
  rw [List.count_eq_zero]
  intro hp
  exact h (trans_mem K q l hq hl p hp)

/-! ## The multiplication-by-nine transducer -/

/-- The output bits of the transducer `H_(9,M)` from the state `v` reading `l`. -/
def outbits (M : ℕ) : ℕ → List ℕ → List ℕ
  | _, [] => []
  | v, e :: l => ((v / M + 9 * e) % 2) :: outbits M ((v + 9 * M * e) / 2) l

theorem outbits_append (M v : ℕ) (l1 l2 : List ℕ) :
    outbits M v (l1 ++ l2) = outbits M v l1 ++ outbits M (endw (9 * M) v l1) l2 := by
  induction l1 generalizing v with
  | nil => rfl
  | cons e l ih => simp [outbits, endw, ih]

theorem outbits_length (M v : ℕ) (l : List ℕ) : (outbits M v l).length = l.length := by
  induction l generalizing v with
  | nil => rfl
  | cons e l ih => simp [outbits, ih]

theorem outbits_bits (M v : ℕ) (l : List ℕ) : bits (outbits M v l) := by
  induction l generalizing v with
  | nil => simp [bits, outbits]
  | cons e l ih =>
      intro x hx
      simp only [outbits, List.mem_cons] at hx
      rcases hx with h | h
      · rw [h]; exact Nat.mod_lt _ (by norm_num)
      · exact ih _ x h

theorem step_div (M v e : ℕ) (hM : 0 < M) :
    (v + 9 * M * e) / 2 / M = (v / M + 9 * e) / 2 ∧
      (v + 9 * M * e) / 2 % M = (v % M + M * ((v / M + 9 * e) % 2)) / 2 := by
  have hv := Nat.div_add_mod v M
  set k := v / M
  set Y := v % M
  have hY : Y < M := Nat.mod_lt _ hM
  have e1 : v + 9 * M * e = M * (2 * ((k + 9 * e) / 2)) + (Y + M * ((k + 9 * e) % 2)) := by
    have := Nat.div_add_mod (k + 9 * e) 2
    rw [← hv]
    calc M * k + Y + 9 * M * e = M * (2 * ((k + 9 * e) / 2) + (k + 9 * e) % 2) + Y := by
          rw [this]; ring
      _ = _ := by ring
  have hf : (k + 9 * e) % 2 < 2 := Nat.mod_lt _ (by norm_num)
  have hlt : (Y + M * ((k + 9 * e) % 2)) / 2 < M := by
    have : M * ((k + 9 * e) % 2) ≤ M := by
      rcases (show (k + 9 * e) % 2 = 0 ∨ (k + 9 * e) % 2 = 1 by omega) with a | a <;>
        rw [a] <;> simp
    omega
  have e2 : (v + 9 * M * e) / 2 = M * ((k + 9 * e) / 2) + (Y + M * ((k + 9 * e) % 2)) / 2 := by
    rw [e1, show M * (2 * ((k + 9 * e) / 2)) = 2 * (M * ((k + 9 * e) / 2)) by ring,
      Nat.add_comm, Nat.add_mul_div_left _ _ (by norm_num), Nat.add_comm]
  refine ⟨?_, ?_⟩
  · rw [e2, Nat.add_comm, Nat.add_mul_div_left _ _ hM, Nat.div_eq_of_lt hlt, zero_add]
  · rw [e2, Nat.add_comm, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hlt]

/-- Carry and output-memory dynamics of a transducer run. -/
theorem run_out (M v : ℕ) (l : List ℕ) (hM : 0 < M) (hl : bits l) :
    val (outbits M v l) + 2 ^ l.length * (endw (9 * M) v l / M) = 9 * val l + v / M ∧
      endw (9 * M) v l % M = endw M (v % M) (outbits M v l) := by
  induction l generalizing v with
  | nil => simp [outbits, endw, val]
  | cons e l ih =>
      obtain ⟨s1, s2⟩ := step_div M v e hM
      obtain ⟨i1, i2⟩ := ih ((v + 9 * M * e) / 2) (fun x hx => hl x (by simp [hx]))
      rw [s1] at i1
      rw [s2] at i2
      refine ⟨?_, ?_⟩
      · simp only [outbits, endw, val_cons, List.length_cons, pow_succ]
        have := Nat.div_add_mod (v / M + 9 * e) 2
        nlinarith
      · simp only [outbits, endw]
        exact i2

theorem walk_in (M v : ℕ) (l : List ℕ) :
    (walk (9 * M) v l).map (· / 9) = walk M (v / 9) l := by
  induction l generalizing v with
  | nil => rfl
  | cons e l ih =>
      have h1 : (v + 9 * M * e) / 9 = v / 9 + M * e := by
        rw [show v + 9 * M * e = v + 9 * (M * e) by ring, Nat.add_mul_div_left _ _ (by norm_num)]
      have h2 : (v + 9 * M * e) / 2 / 9 = (v / 9 + M * e) / 2 := by
        rw [Nat.div_div_eq_div_mul, mul_comm 2 9, ← Nat.div_div_eq_div_mul, h1]
      simp only [walk, List.map_cons, ih, h2, h1]

theorem walk_out (M v : ℕ) (l : List ℕ) (hM : 0 < M) :
    (walk (9 * M) v l).map (· % (2 * M)) = walk M (v % M) (outbits M v l) := by
  induction l generalizing v with
  | nil => rfl
  | cons e l ih =>
      have h1 : (v + 9 * M * e) % (2 * M) = v % M + M * ((v / M + 9 * e) % 2) := by
        have hv := Nat.div_add_mod v M
        have hY : v % M < M := Nat.mod_lt _ hM
        have hf := Nat.div_add_mod (v / M + 9 * e) 2
        have e1 : v + 9 * M * e = (v % M + M * ((v / M + 9 * e) % 2)) +
            (2 * M) * ((v / M + 9 * e) / 2) := by
          calc v + 9 * M * e = M * (v / M + 9 * e) + v % M := by
                conv_lhs => rw [← hv]
                ring
            _ = M * (2 * ((v / M + 9 * e) / 2) + (v / M + 9 * e) % 2) + v % M := by rw [hf]
            _ = _ := by ring
        have hlt : v % M + M * ((v / M + 9 * e) % 2) < 2 * M := by
          have : M * ((v / M + 9 * e) % 2) ≤ M := by
            rcases (show (v / M + 9 * e) % 2 = 0 ∨ (v / M + 9 * e) % 2 = 1 by omega) with a | a <;>
              rw [a] <;> simp
          omega
        rw [e1, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hlt]
      have h2 := (step_div M v e hM).2
      simp only [walk, List.map_cons, outbits, ih, h1, h2]

end Collatz.L960

namespace Collatz.L960

open Finset

/-! ## Edge counts of walks -/

/-- The edge-count vector of a list of edges. -/
def cnt (n : ℕ) (l : List ℕ) : Fin n → ℤ := fun R => (l.count R.val : ℤ)

theorem cnt_append (n : ℕ) (l1 l2 : List ℕ) : cnt n (l1 ++ l2) = cnt n l1 + cnt n l2 := by
  funext R; simp [cnt, List.count_append]

theorem cnt_nil (n : ℕ) : cnt n [] = 0 := by funext R; simp [cnt]

theorem cnt_nonneg (n : ℕ) (l : List ℕ) (R : Fin n) : 0 ≤ cnt n l R := by
  simp [cnt]

theorem at'_cnt (n : ℕ) (l : List ℕ) (k : ℕ) (hk : k < n) : L957.at' (cnt n l) k = l.count k := by
  rw [L957.at'_of_lt _ hk]; rfl

theorem sum_fiber (n : ℕ) (l : List ℕ) (hl : ∀ x ∈ l, x < n) (g : ℕ → ℕ) (u : ℕ) :
    (∑ R : Fin n with g R.val = u, cnt n l R) = ((l.map g).count u : ℤ) := by
  induction l with
  | nil => simp [cnt]
  | cons a l ih =>
      have ha := hl a (by simp)
      have e : ∀ R : Fin n, cnt n (a :: l) R = cnt n l R + if (⟨a, ha⟩ : Fin n) = R then 1 else 0 := by
        intro R
        simp only [cnt, List.count_cons, Fin.ext_iff]
        split_ifs with h1 h2 h2 <;> simp_all
      simp only [e, Finset.sum_add_distrib, ih (fun x hx => hl x (by simp [hx]))]
      rw [Finset.sum_ite_eq]
      simp only [Finset.mem_filter, Finset.mem_univ, true_and, List.map_cons, List.count_cons]
      split_ifs <;> simp_all

theorem sum_cnt (n : ℕ) (l : List ℕ) (hl : ∀ x ∈ l, x < n) :
    (∑ R : Fin n, cnt n l R) = l.length := by
  have := sum_fiber n l hl (fun _ => 0) 0
  rw [Finset.filter_true_of_mem (fun x _ => rfl)] at this
  rw [this, List.count_eq_length.mpr (by simp)]
  simp

theorem push_cnt {n m : ℕ} (g : Fin n → Fin m) (g' : ℕ → ℕ) (hg : ∀ R : Fin n, (g R).val = g' R.val)
    (l : List ℕ) (hl : ∀ x ∈ l, x < n) : L957.push g (cnt n l) = cnt m (l.map g') := by
  funext I
  rw [L957.push_apply]
  have : (∑ R with g R = I, cnt n l R) = ∑ R : Fin n with g' R.val = I.val, cnt n l R := by
    apply Finset.sum_congr _ (fun _ _ => rfl)
    ext R; simp [Fin.ext_iff, hg]
  rw [this, sum_fiber n l hl g' I.val]
  rfl

theorem count_mod (N : ℕ) (W : List ℕ) (hW : ∀ x ∈ W, x < 2 * N) (u : ℕ) (hu : u < N) :
    (W.map (· % N)).count u = W.count u + W.count (u + N) := by
  induction W with
  | nil => simp
  | cons a W ih =>
      have ha := hW a (by simp)
      simp only [List.map_cons, List.count_cons, ih (fun x hx => hW x (by simp [hx]))]
      rw [L957.mod_two_mul ha]
      split_ifs <;> simp_all <;> omega

theorem count_div (W : List ℕ) (u : ℕ) :
    (W.map (· / 2)).count u = W.count (2 * u) + W.count (2 * u + 1) := by
  induction W with
  | nil => simp
  | cons a W ih =>
      simp only [List.map_cons, List.count_cons, ih]
      split_ifs <;> simp_all <;> omega

theorem walk_balance (N v : ℕ) (l : List ℕ) (hv : v < N) (hl : bits l) :
    v :: (walk N v l).map (· / 2) = (walk N v l).map (· % N) ++ [endw N v l] := by
  induction l generalizing v with
  | nil => rfl
  | cons e l ih =>
      have he := hl e (by simp)
      have h : (v + N * e) / 2 < N := by
        have : N * e ≤ N := by
          rcases (show e = 0 ∨ e = 1 by omega) with a | a <;> rw [a] <;> simp
        omega
      simp only [walk, endw, List.map_cons, List.cons_append]
      rw [← ih _ h (fun x hx => hl x (by simp [hx])), Nat.add_mul_mod_self_left,
        Nat.mod_eq_of_lt hv]

end Collatz.L960

namespace Collatz.L960

open Finset

/-! ## Closed walks, cycles and Euler circuits -/

theorem bits_append {l1 l2 : List ℕ} (h1 : bits l1) (h2 : bits l2) : bits (l1 ++ l2) := by
  intro x hx; rcases List.mem_append.1 hx with h | h
  · exact h1 x h
  · exact h2 x h

theorem bits_cons {a : ℕ} {l : List ℕ} (ha : a < 2) (h : bits l) : bits (a :: l) := by
  intro x hx; rcases List.mem_cons.1 hx with h' | h'
  · omega
  · exact h x h'

theorem bits_tail {a : ℕ} {l : List ℕ} (h : bits (a :: l)) : bits l :=
  fun x hx => h x (by simp [hx])

theorem bits_left {l1 l2 : List ℕ} (h : bits (l1 ++ l2)) : bits l1 :=
  fun x hx => h x (by simp [hx])

theorem bits_right {l1 l2 : List ℕ} (h : bits (l1 ++ l2)) : bits l2 :=
  fun x hx => h x (by simp [hx])

/-- The count vector of a walk with given balance at every vertex. -/
theorem walk_flow (N v : ℕ) (l : List ℕ) (hv : v < N) (hl : bits l) (u : ℕ) (hu : u < N) :
    L957.at' (cnt (2 * N) (walk N v l)) u + L957.at' (cnt (2 * N) (walk N v l)) (u + N) +
      (if endw N v l = u then 1 else 0) =
    L957.at' (cnt (2 * N) (walk N v l)) (2 * u) + L957.at' (cnt (2 * N) (walk N v l)) (2 * u + 1) +
      (if v = u then 1 else 0) := by
  have hW := walk_lt N v l hv hl
  have hb := congrArg (fun L => (L.count u : ℤ)) (walk_balance N v l hv hl)
  simp only [List.count_cons, List.count_append, count_mod N _ hW u hu, count_div] at hb
  rw [at'_cnt _ _ _ (by omega), at'_cnt _ _ _ (by omega), at'_cnt _ _ _ (by omega),
    at'_cnt _ _ _ (by omega)]
  push_cast at hb
  split_ifs at hb ⊢ <;> simp_all

theorem closed_circ (N v : ℕ) (l : List ℕ) (hv : v < N) (hl : bits l) (hc : endw N v l = v) :
    cnt (2 * N) (walk N v l) ∈ L957.circ N := by
  rw [L957.circ_iff]
  intro u hu
  have := walk_flow N v l hv hl u hu
  rw [hc] at this
  linarith

theorem mem_walk (N v : ℕ) (l : List ℕ) (R : ℕ) :
    R ∈ walk N v l ↔ ∃ l1 e l2, l = l1 ++ e :: l2 ∧ R = endw N v l1 + N * e := by
  induction l generalizing v with
  | nil => simp [walk]
  | cons a l ih =>
      simp only [walk, List.mem_cons, ih]
      constructor
      · rintro (h | ⟨l1, e, l2, h1, h2⟩)
        · exact ⟨[], a, l, rfl, by simp [endw, h]⟩
        · exact ⟨a :: l1, e, l2, by simp [h1], by simp [endw, h2]⟩
      · rintro ⟨l1, e, l2, h1, h2⟩
        cases l1 with
        | nil =>
            simp only [List.nil_append, List.cons.injEq] at h1
            left; rw [h2, h1.1]; rfl
        | cons b l1 =>
            simp only [List.cons_append, List.cons.injEq] at h1
            right
            refine ⟨l1, e, l2, h1.2, ?_⟩
            rw [h2, h1.1]; rfl

theorem cnt_le_sum {n : ℕ} (cs : List (Fin n → ℤ)) (hc : ∀ f ∈ cs, ∀ R, 0 ≤ f R) :
    ∀ f ∈ cs, ∀ R, f R ≤ cs.sum R := by
  induction cs with
  | nil => simp
  | cons g cs ih =>
      intro f hf R
      rw [List.sum_cons, Pi.add_apply]
      have hg := hc g (by simp) R
      have hs : 0 ≤ cs.sum R := by
        rw [Pi.list_sum_apply]
        apply List.sum_nonneg
        intro x hx; obtain ⟨f', hf', rfl⟩ := List.mem_map.1 hx; exact hc f' (by simp [hf']) R
      rcases List.mem_cons.1 hf with h | h
      · subst h; linarith
      · have := ih (fun f hf' => hc f (by simp [hf'])) f h R; linarith

section Cycles

variable (N : ℕ) (h : Fin (2 * N) → ℤ)

/-- From a positive edge into `u`, a positive edge out of `u`. -/
theorem out_pos (_hN : 0 < N) (hc : h ∈ L957.circ N) (hnn : ∀ R, 0 ≤ h R) (R : Fin (2 * N))
    (hR : 0 < h R) : ∃ e, e < 2 ∧ ∃ hlt : R.val / 2 + N * e < 2 * N,
      0 < h ⟨R.val / 2 + N * e, hlt⟩ := by
  have hu : R.val / 2 < N := by have := R.2; omega
  have hbal := (L957.circ_iff.1 hc) (R.val / 2) hu
  have hin : 0 < L957.at' h (2 * (R.val / 2)) + L957.at' h (2 * (R.val / 2) + 1) := by
    have a1 : 0 ≤ L957.at' h (2 * (R.val / 2)) := by
      unfold L957.at'; split_ifs <;> simp [hnn]
    have a2 : 0 ≤ L957.at' h (2 * (R.val / 2) + 1) := by
      unfold L957.at'; split_ifs <;> simp [hnn]
    rcases Nat.mod_two_eq_zero_or_one R.val with hp | hp
    · have : L957.at' h (2 * (R.val / 2)) = h R := by
        rw [L957.at'_of_lt _ (by have := R.2; omega)]; congr 1; ext; simp; omega
      linarith
    · have : L957.at' h (2 * (R.val / 2) + 1) = h R := by
        rw [L957.at'_of_lt _ (by have := R.2; omega)]; congr 1; ext; simp; omega
      linarith
  rw [← hbal] at hin
  rw [L957.at'_of_lt _ (by omega), L957.at'_of_lt _ (by omega)] at hin
  by_cases h0 : 0 < h ⟨R.val / 2, by omega⟩
  · exact ⟨0, by norm_num, by simp; omega, by simpa using h0⟩
  · refine ⟨1, by norm_num, by omega, ?_⟩
    simp only [mul_one]
    linarith

end Cycles

/-- A positive circulation contains a cycle of length at most `N`. -/
theorem cycle_exists (N : ℕ) (hN : 0 < N) (h : Fin (2 * N) → ℤ) (hc : h ∈ L957.circ N)
    (hnn : ∀ R, 0 ≤ h R) (hne : h ≠ 0) :
    ∃ v c, v < N ∧ bits c ∧ c ≠ [] ∧ c.length ≤ N ∧ endw N v c = v ∧
      ∀ R, cnt (2 * N) (walk N v c) R ≤ h R := by
  classical
  -- active vertices and the selector
  let act : ℕ → Prop := fun u => ∃ e, e < 2 ∧ ∃ hlt : u + N * e < 2 * N, 0 < h ⟨u + N * e, hlt⟩
  let sel : ℕ → ℕ := fun u => if hu : act u then Classical.choose hu else 0
  have sel_spec : ∀ u, act u → sel u < 2 ∧ ∃ hlt : u + N * sel u < 2 * N,
      0 < h ⟨u + N * sel u, hlt⟩ := by
    intro u hu
    simp only [sel, hu]
    exact Classical.choose_spec hu
  have sel_lt : ∀ u, sel u < 2 := by
    intro u
    by_cases hu : act u
    · exact (sel_spec u hu).1
    · simp only [sel, hu]; norm_num
  -- a starting active vertex
  obtain ⟨R0, hR0⟩ : ∃ R0, 0 < h R0 := by
    by_contra hcon
    simp only [not_exists, not_lt] at hcon
    exact hne (funext fun R => le_antisymm (hcon R) (hnn R))
  obtain ⟨e0, he0, hlt0, hpos0⟩ := out_pos N h hN hc hnn R0 hR0
  let u : ℕ → ℕ := fun k => Nat.rec (R0.val / 2) (fun _ x => (x + N * sel x) / 2) k
  have u_succ : ∀ k, u (k + 1) = (u k + N * sel (u k)) / 2 := fun k => rfl
  have u_act : ∀ k, act (u k) := by
    intro k
    induction k with
    | zero => exact ⟨e0, he0, hlt0, hpos0⟩
    | succ k ih =>
        obtain ⟨_, hlt, hp⟩ := sel_spec _ ih
        obtain ⟨e, he, hlt', hp'⟩ := out_pos N h hN hc hnn _ hp
        rw [u_succ]
        exact ⟨e, he, hlt', hp'⟩
  have u_lt : ∀ k, u k < N := by
    intro k
    induction k with
    | zero => show R0.val / 2 < N; have := R0.2; omega
    | succ k ih =>
        rw [u_succ]
        have := sel_lt (u k)
        have : N * sel (u k) ≤ N := by
          rcases (show sel (u k) = 0 ∨ sel (u k) = 1 by omega) with a | a <;> rw [a] <;> simp
        omega
  -- pigeonhole
  have hpig : ∃ j, j ≤ N ∧ ∃ i, i < j ∧ u i = u j := by
    obtain ⟨a, b, hab, he⟩ := Fintype.exists_ne_map_eq_of_card_lt
      (fun k : Fin (N + 1) => (⟨u k.val, u_lt k.val⟩ : Fin N)) (by simp)
    simp only [Fin.mk.injEq] at he
    rcases Nat.lt_or_gt_of_ne (fun h' => hab (Fin.ext h')) with h1 | h1
    · exact ⟨b.val, by omega, a.val, h1, he⟩
    · exact ⟨a.val, by omega, b.val, h1, he.symm⟩
  let P : ℕ → Prop := fun j => j ≤ N ∧ ∃ i, i < j ∧ u i = u j
  have hP : ∃ j, P j := hpig
  obtain ⟨j, hj, hmin⟩ : ∃ j, P j ∧ ∀ j', j' < j → ¬ P j' :=
    ⟨@Nat.find P (fun _ => Classical.propDecidable _) hP,
      @Nat.find_spec P (fun _ => Classical.propDecidable _) hP,
      fun _ h' => @Nat.find_min P (fun _ => Classical.propDecidable _) hP _ h'⟩
  obtain ⟨hjN, i, hij, hu⟩ := hj
  have hdist : ∀ a b, i ≤ a → a < b → b < j → u a ≠ u b := by
    intro a b _ hab hb he
    exact hmin b hb ⟨by omega, a, hab, he⟩
  -- the cycle
  let f : ℕ → ℕ := fun k => sel (u (i + k))
  have hwalk : ∀ n a, walk N (u a) ((List.range n).map (fun k => sel (u (a + k)))) =
      (List.range n).map (fun k => u (a + k) + N * sel (u (a + k))) ∧
      endw N (u a) ((List.range n).map (fun k => sel (u (a + k)))) = u (a + n) := by
    intro n
    induction n with
    | zero => intro a; simp [walk, endw]
    | succ n ih =>
        intro a
        obtain ⟨i1, i2⟩ := ih (a + 1)
        rw [List.range_succ_eq_map, List.map_cons, List.map_cons, List.map_map, List.map_map]
        simp only [walk, endw, Nat.add_zero]
        rw [← u_succ]
        have e1 : (fun k => sel (u (a + k))) ∘ Nat.succ = fun k => sel (u (a + 1 + k)) := by
          funext k; simp [Nat.succ_eq_add_one, Nat.add_assoc, Nat.add_comm 1 k]
        have e2 : (fun k => u (a + k) + N * sel (u (a + k))) ∘ Nat.succ =
            fun k => u (a + 1 + k) + N * sel (u (a + 1 + k)) := by
          funext k; simp [Nat.succ_eq_add_one, Nat.add_assoc, Nat.add_comm 1 k]
        rw [e1, e2, i1, i2]
        refine ⟨rfl, by rw [show a + 1 + n = a + (n + 1) by omega]⟩
  obtain ⟨hw1, hw2⟩ := hwalk (j - i) i
  refine ⟨u i, (List.range (j - i)).map f, u_lt i, ?_, ?_, ?_, ?_, ?_⟩
  · intro x hx
    obtain ⟨k, _, rfl⟩ := List.mem_map.1 hx
    exact sel_lt _
  · simp; omega
  · simp; omega
  · rw [hw2, show i + (j - i) = j by omega, hu]
  · intro R
    rw [hw1]
    have hnd : ((List.range (j - i)).map (fun k => u (i + k) + N * sel (u (i + k)))).Nodup := by
      refine List.Nodup.map_on ?_ List.nodup_range
      intro a ha b hb hab
      simp only [List.mem_range] at ha hb
      have h1 : (u (i + a) + N * sel (u (i + a))) % N = u (i + a) := by
        rw [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt (u_lt _)]
      have h2 : (u (i + b) + N * sel (u (i + b))) % N = u (i + b) := by
        rw [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt (u_lt _)]
      have he : u (i + a) = u (i + b) := by rw [← h1, ← h2, hab]
      by_contra hne'
      rcases Nat.lt_or_gt_of_ne hne' with hl | hl
      · exact hdist (i + a) (i + b) (by omega) (by omega) (by omega) he
      · exact hdist (i + b) (i + a) (by omega) (by omega) (by omega) he.symm
    have hc1 := List.nodup_iff_count_le_one.1 hnd R.val
    by_cases hm : R.val ∈ (List.range (j - i)).map (fun k => u (i + k) + N * sel (u (i + k)))
    · obtain ⟨k, _, hk⟩ := List.mem_map.1 hm
      obtain ⟨_, hlt, hp⟩ := sel_spec _ (u_act (i + k))
      have : h R = h ⟨u (i + k) + N * sel (u (i + k)), hlt⟩ := by congr 1; ext; simp [hk]
      simp only [cnt]
      have : (1 : ℤ) ≤ h R := by omega
      exact le_trans (by exact_mod_cast hc1) this
    · simp only [cnt, List.count_eq_zero_of_not_mem hm, Nat.cast_zero]
      exact hnn R

end Collatz.L960

namespace Collatz.L960

open Finset

/-- A cycle: a closed walk of length at most `N` based at a vertex. -/
def IsCyc (N : ℕ) (x : ℕ × List ℕ) : Prop :=
  x.1 < N ∧ bits x.2 ∧ x.2.length ≤ N ∧ endw N x.1 x.2 = x.1

theorem sum_cnt_walk (N v : ℕ) (l : List ℕ) (hv : v < N) (hl : bits l) :
    (∑ R, cnt (2 * N) (walk N v l) R) = l.length := by
  rw [sum_cnt _ _ (walk_lt N v l hv hl), walk_length]

/-- Every nonnegative integral circulation is a sum of cycles. -/
theorem decomp (N : ℕ) (hN : 0 < N) :
    ∀ (n : ℕ) (h : Fin (2 * N) → ℤ), (∑ R, h R) ≤ n → h ∈ L957.circ N → (∀ R, 0 ≤ h R) →
      ∃ cs : List (ℕ × List ℕ), (∀ x ∈ cs, IsCyc N x) ∧
        (cs.map (fun x => cnt (2 * N) (walk N x.1 x.2))).sum = h := by
  intro n
  induction n with
  | zero =>
      intro h hs _ hnn
      refine ⟨[], by simp, ?_⟩
      have : ∀ R, h R = 0 := by
        intro R
        have := Finset.single_le_sum (fun R _ => hnn R) (Finset.mem_univ R)
        have := hnn R
        omega
      simp only [List.map_nil, List.sum_nil]
      funext R; rw [this R]; rfl
  | succ n ih =>
      intro h hs hc hnn
      by_cases h0 : h = 0
      · exact ⟨[], by simp, by simp [h0]⟩
      obtain ⟨v, c, hv, hb, hne, hlen, he, hle⟩ := cycle_exists N hN h hc hnn h0
      have hcc := closed_circ N v c hv hb he
      have hsum := sum_cnt_walk N v c hv hb
      have hpos : (1 : ℤ) ≤ c.length := by
        have : c.length ≠ 0 := fun h' => hne (List.length_eq_zero_iff.1 h')
        exact_mod_cast Nat.one_le_iff_ne_zero.2 this
      obtain ⟨cs, hcs, hcs'⟩ := ih (h - cnt (2 * N) (walk N v c))
        (by simp only [Pi.sub_apply, Finset.sum_sub_distrib, hsum]; push_cast at hs; linarith)
        (sub_mem hc hcc) (fun R => by simp only [Pi.sub_apply]; linarith [hle R])
      refine ⟨(v, c) :: cs, ?_, ?_⟩
      · intro x hx
        rcases List.mem_cons.1 hx with h' | h'
        · subst h'; exact ⟨hv, hb, hlen, he⟩
        · exact hcs x h'
      · simp only [List.map_cons, List.sum_cons, hcs']
        abel

/-- Vertices visited by a walk from `ρ`. -/
def Vis (N ρ : ℕ) (ε : List ℕ) (u : ℕ) : Prop := ∃ ε1 ε2, ε = ε1 ++ ε2 ∧ endw N ρ ε1 = u

theorem path_of_rtg (N : ℕ) (u w : Fin N) (h : Relation.ReflTransGen (L957.Adj N) u w) :
    ∃ γ, bits γ ∧ endw N u.val γ = w.val := by
  induction h with
  | refl => exact ⟨[], by simp [bits], rfl⟩
  | tail _ hbc ih =>
      obtain ⟨γ, hγ, he⟩ := ih
      obtain ⟨R, hs, ht⟩ := hbc
      have hR := R.2
      refine ⟨γ ++ [R.val / N], bits_append hγ (bits_cons (by
        have : 0 < N := by omega
        rw [Nat.div_lt_iff_lt_mul this]; omega) (by simp [bits])), ?_⟩
      rw [endw_append, he, endw, endw]
      have h1 : R.val % N = _ := congrArg Fin.val hs
      have h2 : R.val / 2 = _ := congrArg Fin.val ht
      rw [← h1, ← h2, Nat.mod_add_div]

theorem rotate_cyc (N u : ℕ) (c1 c2 : List ℕ) (e : ℕ)
    (hc : endw N u (c1 ++ e :: c2) = u) :
    endw N (endw N u c1) ((e :: c2) ++ c1) = endw N u c1 ∧
      cnt (2 * N) (walk N (endw N u c1) ((e :: c2) ++ c1)) =
        cnt (2 * N) (walk N u (c1 ++ e :: c2)) := by
  have hc' : endw N (endw N u c1) (e :: c2) = u := by rw [← endw_append]; exact hc
  refine ⟨by rw [endw_append, hc'], ?_⟩
  rw [walk_append, walk_append, hc', cnt_append, cnt_append, add_comm]

/-- An Euler circuit at `ρ`: a closed walk using every edge exactly once. -/
theorem euler (N : ℕ) (hN : 0 < N) (h1 : (1 : Fin (2 * N) → ℤ) ∈ L957.circ N)
    (hsc : L957.StronglyConnected N) (ρ : ℕ) (hρ : ρ < N) :
    ∃ ε, bits ε ∧ endw N ρ ε = ρ ∧ cnt (2 * N) (walk N ρ ε) = 1 := by
  classical
  let S : List ℕ → Prop := fun ε => bits ε ∧ endw N ρ ε = ρ ∧ ∀ R, cnt (2 * N) (walk N ρ ε) R ≤ 1
  have hlen : ∀ ε, S ε → ε.length ≤ 2 * N := by
    intro ε hε
    have := sum_cnt_walk N ρ ε hρ hε.1
    have h2 : (∑ R, cnt (2 * N) (walk N ρ ε) R) ≤ ∑ _R : Fin (2 * N), (1 : ℤ) :=
      Finset.sum_le_sum (fun R _ => hε.2.2 R)
    simp at h2
    omega
  have hext : ∀ ε, S ε → cnt (2 * N) (walk N ρ ε) ≠ 1 → ∃ ε', S ε' ∧ ε.length < ε'.length := by
    intro ε ⟨hb, hc, hle⟩ hne
    let h : Fin (2 * N) → ℤ := 1 - cnt (2 * N) (walk N ρ ε)
    have hcirc : h ∈ L957.circ N := sub_mem h1 (closed_circ N ρ ε hρ hb hc)
    have hnn : ∀ R, 0 ≤ h R := fun R => by simp only [h, Pi.sub_apply, Pi.one_apply]; linarith [hle R]
    have hne' : h ≠ 0 := by
      intro h0; apply hne; funext R
      have := congrFun h0 R; simp only [h, Pi.sub_apply, Pi.one_apply, Pi.zero_apply] at this
      simp only [Pi.one_apply]; linarith
    -- a positive edge at a visited vertex
    have hvis : ∃ R : Fin (2 * N), 0 < h R ∧ Vis N ρ ε (R.val % N) := by
      by_contra hcon
      simp only [not_exists, not_and] at hcon
      have hstep : ∀ u, u < N → Vis N ρ ε u → ∀ e, e < 2 → Vis N ρ ε ((u + N * e) / 2) := by
        intro u hu hv e he
        have hR : u + N * e < 2 * N := by
          have : N * e ≤ N := by
            rcases (show e = 0 ∨ e = 1 by omega) with a | a <;> rw [a] <;> simp
          omega
        have hmod : (u + N * e) % N = u := by
          rw [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hu]
        have h0 : h ⟨u + N * e, hR⟩ = 0 := by
          have := hcon ⟨u + N * e, hR⟩
          have hn := hnn ⟨u + N * e, hR⟩
          by_contra hne2
          exact this (lt_of_le_of_ne hn (Ne.symm hne2)) (by rw [hmod]; exact hv)
        have hc1 : cnt (2 * N) (walk N ρ ε) ⟨u + N * e, hR⟩ = 1 := by
          simp only [h, Pi.sub_apply, Pi.one_apply] at h0; linarith
        have hm : u + N * e ∈ walk N ρ ε := by
          simp only [cnt] at hc1
          exact List.count_pos_iff.1 (by omega)
        obtain ⟨l1, e', l2, hl, hR'⟩ := (mem_walk N ρ ε _).1 hm
        refine ⟨l1 ++ [e'], l2, by simp [hl], ?_⟩
        rw [endw_append, endw, endw, ← hR']
      have hall : ∀ w : Fin N, Vis N ρ ε w.val := by
        intro w
        have hr := hsc ⟨ρ, hρ⟩ w
        induction hr with
        | refl => exact ⟨[], ε, rfl, rfl⟩
        | tail _ hbc ih =>
            obtain ⟨R, hs, ht⟩ := hbc
            have h1' : R.val % N = _ := congrArg Fin.val hs
            have h2' : R.val / 2 = _ := congrArg Fin.val ht
            have hRl := R.2
            have := hstep (R.val % N) (Nat.mod_lt _ hN) (by rw [h1']; exact ih) (R.val / N)
              (by rw [Nat.div_lt_iff_lt_mul hN]; omega)
            rw [Nat.mod_add_div] at this
            rw [← h2']
            exact this
      apply hne'
      funext R
      have := hcon R
      have hn := hnn R
      have hv := hall ⟨R.val % N, Nat.mod_lt _ hN⟩
      by_contra hne2
      exact this (lt_of_le_of_ne hn (Ne.symm hne2)) hv
    obtain ⟨R0, hR0, ε1, ε2, hε, hε1⟩ := hvis
    obtain ⟨cs, hcs, hsum⟩ := decomp N hN (∑ R, h R).toNat h (Int.self_le_toNat _) hcirc hnn
    -- a cycle through R0
    have hmem : ∃ x ∈ cs, 0 < cnt (2 * N) (walk N x.1 x.2) R0 := by
      by_contra hcon
      simp only [not_exists, not_and, not_lt] at hcon
      have : (cs.map (fun x => cnt (2 * N) (walk N x.1 x.2))).sum R0 ≤ 0 := by
        rw [Pi.list_sum_apply, List.sum_eq_zero]
        intro y hy
        obtain ⟨f, hf, rfl⟩ := List.mem_map.1 hy
        obtain ⟨x, hx, rfl⟩ := List.mem_map.1 hf
        exact le_antisymm (hcon x hx) (cnt_nonneg _ _ _)
      rw [hsum] at this
      linarith
    obtain ⟨⟨u, c⟩, hx, hpos⟩ := hmem
    obtain ⟨hu, hcb, _, hce⟩ := hcs _ hx
    have hm : R0.val ∈ walk N u c := by
      simp only [cnt] at hpos
      exact List.count_pos_iff.1 (by omega)
    obtain ⟨c1, e, c2, hcl, hRc⟩ := (mem_walk N u c _).1 hm
    have hbc : bits (c1 ++ e :: c2) := hcl ▸ hcb
    have hev : endw N u c1 = R0.val % N := by
      have h1' : endw N u c1 < N := endw_lt N u c1 hu (bits_left hbc)
      have he2 : e < 2 := hbc e (by simp)
      rw [hRc, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt h1']
    obtain ⟨r1, r2⟩ := rotate_cyc N u c1 c2 e (hcl ▸ hce)
    have hle_c : ∀ R, cnt (2 * N) (walk N u c) R ≤ h R := by
      intro R
      rw [← hsum]
      exact cnt_le_sum _ (by
        intro f hf R'; obtain ⟨y, _, rfl⟩ := List.mem_map.1 hf; exact cnt_nonneg _ _ _)
        _ (List.mem_map.2 ⟨(u, c), hx, rfl⟩) R
    let c' := (e :: c2) ++ c1
    refine ⟨ε1 ++ (c' ++ ε2), ⟨?_, ?_, ?_⟩, ?_⟩
    · rw [hε] at hb
      exact bits_append (bits_left hb) (bits_append (bits_append (bits_right hbc)
        (bits_left hbc)) (bits_right hb))
    · rw [endw_append, endw_append, hε1, ← hev, r1, hev, ← hε1, ← endw_append, ← hε]
      exact hc
    · intro R
      rw [walk_append, walk_append, hε1, ← hev, r1, cnt_append, cnt_append]
      have hε' : cnt (2 * N) (walk N ρ ε) = cnt (2 * N) (walk N ρ ε1) +
          cnt (2 * N) (walk N (endw N u c1) ε2) := by
        rw [hε, walk_append, cnt_append, hε1, hev]
      have := congrArg (fun f => f R) r2
      have hRle := hle_c R
      rw [hcl] at hRle
      simp only [Pi.add_apply, c']
      rw [this]
      have := congrFun hε' R
      simp only [Pi.add_apply] at this
      simp only [h, Pi.sub_apply, Pi.one_apply] at hRle
      linarith
    · rw [hε]
      simp only [c', List.length_append, List.length_cons]
      omega
  -- the maximal element
  have hS0 : S [] := by
    show bits [] ∧ endw N ρ [] = ρ ∧ ∀ R, cnt (2 * N) (walk N ρ []) R ≤ 1
    exact ⟨by simp [bits], rfl, fun R => by simp [walk, cnt]⟩
  have hP0 : ∃ ε, S ε ∧ ε.length = 0 := ⟨[], hS0, rfl⟩
  let L := Nat.findGreatest (fun L => ∃ ε, S ε ∧ ε.length = L) (2 * N)
  have hL : ∃ ε, S ε ∧ ε.length = L := Nat.findGreatest_spec (P := fun L => ∃ ε, S ε ∧ ε.length = L) (Nat.zero_le _) hP0
  obtain ⟨ε, hS, hεL⟩ := hL
  by_cases hfull : cnt (2 * N) (walk N ρ ε) = 1
  · exact ⟨ε, hS.1, hS.2.1, hfull⟩
  · obtain ⟨ε', hS', hlt⟩ := hext ε hS hfull
    have := Nat.le_findGreatest (P := fun L => ∃ ε, S ε ∧ ε.length = L) (hlen ε' hS')
      ⟨ε', hS', rfl⟩
    omega

end Collatz.L960

namespace Collatz.L960

open Finset

/-! ## The finite quotient and the signed flow cycle -/

/-- The all-nine vector `p`. -/
def pv (M : ℕ) : Fin (2 * M) → ℤ := fun _ => 9

theorem L957_facts (K : ℕ) :
    L957.PS 9 (2 ^ K) ∧ ∃ n : ℤ, n ≠ 0 ∧ L957.PD 9 (2 ^ K) n := by
  obtain ⟨n, hn0, hPD1⟩ := L957.base_PD (a := 9) (c := 4) (by norm_num) (by norm_num)
  obtain ⟨hS, hD⟩ := L957.allK (a := 9) (c := 4) (by norm_num) (by norm_num) n hPD1 K
  exact ⟨hS, n, hn0, hD⟩

theorem one_facts (K : ℕ) (hK : 1 ≤ K) :
    (1 : Fin (2 * (9 * 2 ^ K)) → ℤ) ∈ L957.circ (9 * 2 ^ K) ∧
      L957.push (L957.inEdge 9 (2 ^ K)) 1 = pv (2 ^ K) ∧
      L957.push (L957.outEdge 9 (2 ^ K)) 1 = pv (2 ^ K) ∧
      L957.StronglyConnected (9 * 2 ^ K) ∧
      L957.jointImage 9 (2 ^ K) ≤ L957.eqLen (2 ^ K) := by
  obtain ⟨h1, -, -, -, h5, -, h7, -, h9, h10⟩ :=
    L957.claim 9 K (2 ^ K) (by norm_num) (by decide) hK rfl
  exact ⟨h7, h9, h10, h5, h1⟩

theorem pv_circ (K : ℕ) (hK : 1 ≤ K) : pv (2 ^ K) ∈ L957.circ (2 ^ K) := by
  obtain ⟨h1, h2, h3, -, h5⟩ := one_facts K hK
  have : (pv (2 ^ K), pv (2 ^ K)) ∈ L957.jointImage 9 (2 ^ K) := by
    refine AddSubgroup.mem_map.2 ⟨1, h1, ?_⟩
    simp [h2, h3]
  exact (h5 this).1

theorem ell_pv (M : ℕ) : L957.ell M (pv M) = 18 * M := by
  simp [L957.ell_apply, pv]; ring

/-- Independent adjustment of both coordinates by multiples of `d`, up to `p`. -/
theorem adjust (K : ℕ) (hK : 1 ≤ K) :
    ∃ d : ℕ, 0 < d ∧ ∀ u ∈ L957.circ (2 ^ K), ∀ v ∈ L957.circ (2 ^ K), ∃ k : ℤ,
      ((d : ℤ) • u, (d : ℤ) • v + k • pv (2 ^ K)) ∈ L957.jointImage 9 (2 ^ K) := by
  obtain ⟨-, n, hn0, hD⟩ := L957_facts K
  have hp := pv_circ K hK
  refine ⟨n.natAbs * (18 * 2 ^ K), by
    have := Int.natAbs_pos.2 hn0; positivity, ?_⟩
  intro u hu v hv
  have hq : (((18 * 2 ^ K : ℕ) : ℤ) • u, ((18 * 2 ^ K : ℕ) : ℤ) • v +
      (L957.ell _ u - L957.ell _ v) • pv (2 ^ K)) ∈ L957.eqLen (2 ^ K) := by
    refine ⟨zsmul_mem hu _, add_mem (zsmul_mem hv _) (zsmul_mem hp _), ?_⟩
    simp only [map_add, map_zsmul, ell_pv, smul_eq_mul]
    push_cast; ring
  have := hD _ hq
  rcases Int.natAbs_eq n with h | h
  · refine ⟨n * (L957.ell _ u - L957.ell _ v), ?_⟩
    convert this using 1
    refine Prod.ext ?_ ?_
    · simp only [Prod.smul_fst]
      rw [smul_smul]; congr 1; push_cast; rw [abs_of_nonneg (by omega)]
    · simp only [Prod.smul_snd, smul_add, smul_smul]
      congr 1; congr 1; push_cast; rw [abs_of_nonneg (by omega)]
  · refine ⟨-n * (L957.ell _ u - L957.ell _ v), ?_⟩
    have := neg_mem this
    convert this using 1
    refine Prod.ext ?_ ?_
    · simp only [Prod.smul_fst, Prod.fst_neg]
      rw [smul_smul, ← neg_smul]; congr 1; push_cast
      rw [abs_of_nonpos (by omega)]; ring
    · simp only [Prod.smul_snd, smul_add, smul_smul, ← neg_smul]
      congr 1
      · congr 1; push_cast
        rw [abs_of_nonpos (by omega)]

/-- Saturation of the circulation lattice. -/
theorem circ_sat (M : ℕ) (d : ℕ) (hd : 0 < d) (w : Fin (2 * M) → ℤ)
    (hw : (d : ℤ) • w ∈ L957.circ M) : w ∈ L957.circ M := by
  rw [L957.circ_iff_push] at hw ⊢
  simp only [map_zsmul] at hw
  funext i
  have := congrFun hw i
  simp only [Pi.smul_apply, smul_eq_mul] at this
  have hd' : (d : ℤ) ≠ 0 := by exact_mod_cast hd.ne'
  exact mul_left_cancel₀ hd' this

theorem exists_gain (m : ℕ) (X : Fin (m + 1) → ℕ) (φ : ℕ → ℕ) (G : ℕ → Prop)
    (hX : ∀ e, X (e + 1) = φ (X e)) (hinc : ∀ x, ¬ G x → x < φ x) : ∃ e, G (X e) := by
  by_contra hcon
  simp only [not_exists] at hcon
  have hmono : ∀ j (hj : j ≤ m), X 0 + j ≤ X ⟨j, by omega⟩ := by
    intro j
    induction j with
    | zero => intro _; simp
    | succ j ih =>
        intro hj
        have h1 := ih (by omega)
        have h2 := hX ⟨j, by omega⟩
        have h3 : (⟨j, by omega⟩ + 1 : Fin (m + 1)) = ⟨j + 1, by omega⟩ := by
          ext; simp [Fin.val_add]; omega
        rw [h3] at h2
        have := hinc _ (hcon ⟨j, by omega⟩)
        omega
  have h1 := hmono m le_rfl
  have h2 := hX ⟨m, by omega⟩
  have h3 : (⟨m, by omega⟩ + 1 : Fin (m + 1)) = 0 := by
    ext; simp [Fin.val_add]
  rw [h3] at h2
  have := hinc _ (hcon ⟨m, by omega⟩)
  omega

/-- The cycle of signed carry circulations. -/
theorem flow_cycle (K : ℕ) (hK : 1 ≤ K) (Q : ℕ → Prop) (φ : ℕ → ℕ)
    (hφ : ∀ X, Q X → Q (φ X)) (hQ : ∀ X, Q X → X < 2 ^ K) (X0 : ℕ) (hX0 : Q X0)
    (δ : ℕ → Fin (2 * 2 ^ K) → ℤ) (hδ : ∀ X, Q X → δ X ∈ L957.circ (2 ^ K)) :
    ∃ m : ℕ, ∃ X : Fin (m + 1) → ℕ, ∃ hh : Fin (m + 1) → Fin (2 * (9 * 2 ^ K)) → ℤ,
      ∃ k : Fin (m + 1) → ℤ,
      (∀ e, Q (X e)) ∧ (∀ e, X (e + 1) = φ (X e)) ∧ (∀ e, hh e ∈ L957.circ (9 * 2 ^ K)) ∧
      ∀ e, L957.push (L957.inEdge 9 (2 ^ K)) (hh (e + 1)) =
        L957.push (L957.outEdge 9 (2 ^ K)) (hh e) + δ (X e) - k e • pv (2 ^ K) := by
  classical
  obtain ⟨hPS, -⟩ := L957_facts K
  obtain ⟨-, -, -, -, hJle⟩ := one_facts K hK
  obtain ⟨d, hd, hadj⟩ := adjust K hK
  haveI : NeZero d := ⟨hd.ne'⟩
  let V := Fin (2 * (2 ^ K)) → ℤ
  let κ : V → (Fin (2 * (2 ^ K)) → ZMod d) := fun x i => (x i : ZMod d)
  let rep : (Fin (2 * (2 ^ K)) → ZMod d) → V := fun c =>
    if h : ∃ x ∈ L957.circ (2 ^ K), κ x = c then Classical.choose h else 0
  have rep_spec : ∀ c, (∃ x ∈ L957.circ (2 ^ K), κ x = c) → rep c ∈ L957.circ (2 ^ K) ∧ κ (rep c) = c := by
    intro c h
    simp only [rep, dif_pos h]
    exact Classical.choose_spec h
  let outc : V → V := fun x =>
    if h : ∃ v, (x, v) ∈ L957.jointImage 9 (2 ^ K) then Classical.choose h else 0
  have outc_spec : ∀ x ∈ L957.circ (2 ^ K), (x, outc x) ∈ L957.jointImage 9 (2 ^ K) := by
    intro x hx
    have h : ∃ v, (x, v) ∈ L957.jointImage 9 (2 ^ K) := by
      obtain ⟨f, hf, hfx⟩ := hPS x hx
      exact ⟨L957.push (L957.outEdge 9 (2 ^ K)) f, AddSubgroup.mem_map.2 ⟨f, hf, by simp [hfx]⟩⟩
    simp only [outc, dif_pos h]
    exact Classical.choose_spec h
  -- states
  let St := ℕ × (Fin (2 * (2 ^ K)) → ZMod d)
  let σ : St → St := fun s => (φ s.1, κ (outc (rep s.2) + δ s.1))
  let seq : ℕ → St := fun j => Nat.rec (X0, κ 0) (fun _ s => σ s) j
  have seq_succ : ∀ j, seq (j + 1) = σ (seq j) := fun j => rfl
  have seq_ok : ∀ j, Q (seq j).1 ∧ ∃ x ∈ L957.circ (2 ^ K), κ x = (seq j).2 := by
    intro j
    induction j with
    | zero => exact ⟨hX0, 0, zero_mem _, rfl⟩
    | succ j ih =>
        obtain ⟨hq, hx⟩ := ih
        obtain ⟨hr, -⟩ := rep_spec _ hx
        rw [seq_succ]
        refine ⟨hφ _ hq, outc (rep (seq j).2) + δ (seq j).1, add_mem ?_ (hδ _ hq), rfl⟩
        exact (hJle (outc_spec _ hr)).2.1
  -- the edge lemma
  have edge : ∀ s : St, (Q s.1 ∧ ∃ x ∈ L957.circ (2 ^ K), κ x = s.2) →
      ∃ h ∈ L957.circ (9 * (2 ^ K)), ∃ k : ℤ, L957.push (L957.inEdge 9 (2 ^ K)) h = rep s.2 ∧
        L957.push (L957.outEdge 9 (2 ^ K)) h = rep (σ s).2 - δ s.1 + k • pv (2 ^ K) := by
    intro s ⟨hq, hx⟩
    obtain ⟨hr, _⟩ := rep_spec _ hx
    have hJ := outc_spec _ hr
    have hv : outc (rep s.2) ∈ L957.circ (2 ^ K) := (hJle hJ).2.1
    have hx' : ∃ x ∈ L957.circ (2 ^ K), κ x = (σ s).2 := ⟨_, add_mem hv (hδ _ hq), rfl⟩
    obtain ⟨hr', hκ'⟩ := rep_spec _ hx'
    -- the difference is divisible by d
    set y := outc (rep s.2) + δ s.1 - rep (σ s).2 with hy
    have hdiv : ∀ i, (d : ℤ) ∣ y i := by
      intro i
      rw [← ZMod.intCast_zmod_eq_zero_iff_dvd]
      have h2 : ((rep (σ s).2 i : ℤ) : ZMod d) = (((outc (rep s.2) + δ s.1) i : ℤ) : ZMod d) :=
        congrFun hκ' i
      rw [hy, Pi.sub_apply, Int.cast_sub, h2, sub_self]
    let w : V := fun i => y i / d
    have hyw : y = (d : ℤ) • w := by
      funext i; simp only [w, Pi.smul_apply, smul_eq_mul]
      exact (Int.mul_ediv_cancel' (hdiv i)).symm
    have hyc : y ∈ L957.circ (2 ^ K) := sub_mem (add_mem hv (hδ _ hq)) hr'
    have hw : w ∈ L957.circ (2 ^ K) := circ_sat (2 ^ K) d hd w (hyw ▸ hyc)
    obtain ⟨k, hk⟩ := hadj 0 (zero_mem _) (-w) (neg_mem hw)
    have hsum := add_mem hJ hk
    obtain ⟨h, hh, he⟩ := AddSubgroup.mem_map.1 hsum
    refine ⟨h, hh, k, ?_, ?_⟩
    · have := congrArg Prod.fst he
      simpa using this
    · have := congrArg Prod.snd he
      simp only [AddMonoidHom.prod_apply, Prod.snd_add] at this
      rw [this]
      have : outc (rep s.2) = y + rep (σ s).2 - δ s.1 := by rw [hy]; abel
      rw [this, hyw]
      simp only [smul_neg, smul_zero]
      abel
  -- pigeonhole
  let fin : ℕ → Fin (2 ^ K) × (Fin (2 * (2 ^ K)) → ZMod d) := fun j =>
    (⟨(seq j).1, hQ _ (seq_ok j).1⟩, (seq j).2)
  obtain ⟨a0, b0, hab0, he0⟩ := Finite.exists_ne_map_eq_of_infinite fin
  have hseq : ∀ x y, fin x = fin y → seq x = seq y := by
    intro x y h
    have h1 := congrArg (fun z => z.1.val) h
    have h2 := congrArg Prod.snd h
    exact Prod.ext h1 h2
  obtain ⟨a, b, hab, he⟩ : ∃ a b, a < b ∧ seq a = seq b := by
    rcases Nat.lt_or_gt_of_ne hab0 with h | h
    · exact ⟨a0, b0, h, hseq _ _ he0⟩
    · exact ⟨b0, a0, h, (hseq _ _ he0).symm⟩
  let m := b - a - 1
  let st : Fin (m + 1) → St := fun e => seq (a + e.val)
  have st_succ : ∀ e : Fin (m + 1), st (e + 1) = σ (st e) := by
    intro e
    simp only [st]
    rcases Nat.lt_or_ge e.val m with h | h
    · rw [Fin.val_add_one_of_lt (by simp [Fin.lt_iff_val_lt_val]; omega), ← Nat.add_assoc,
        seq_succ]
    · have hem : e.val = m := by have := e.2; omega
      have hlast : e + 1 = 0 := by
        ext; simp [Fin.val_add, hem]
      have hv : (e + 1).val = 0 := by rw [hlast]; rfl
      rw [hv, Nat.add_zero, he, hem, ← seq_succ, show a + m + 1 = b by omega]
  have edge' : ∀ e : Fin (m + 1), ∃ h ∈ L957.circ (9 * (2 ^ K)), ∃ k : ℤ,
      L957.push (L957.inEdge 9 (2 ^ K)) h = rep (st e).2 ∧
        L957.push (L957.outEdge 9 (2 ^ K)) h = rep (σ (st e)).2 - δ (st e).1 + k • pv (2 ^ K) :=
    fun e => edge (st e) (seq_ok _)
  choose hh hhc k hin hout using edge'
  refine ⟨m, fun e => (st e).1, hh, k, fun e => (seq_ok _).1, fun e => by
    show (st (e + 1)).1 = _; rw [st_succ], hhc, ?_⟩
  intro e
  rw [hin, hout, st_succ]
  abel

end Collatz.L960

namespace Collatz.L960

open L959 (RB RBa A_b A_c A_nil A_repb A_repc A_repc0 A_Pk1 A_Pk0 T_N1 T_N0 A_R1 A_R0 Pk Tq R'
  Blk Blk_append Blk_A' Blk_B Blk_Pk0 Blk_Pk1 Blk_ZT Blk_OT inf_head inf_app_left)

/-! ## The run-setting walk -/

/-- The core input word: both input runs of length `r`, then the blocks
whose image sets both output runs. -/
def Qw (r k e k' e' : ℕ) : List ℕ :=
  List.replicate r 1 ++ (List.replicate r 0 ++ ([1,1,1,1,1,0,0,0] ++ (Pk k' ++ (Tq e' ++
    (Pk k ++ Tq e)))))

/-- Its multiplication-by-nine image from carry four to carry zero. -/
def Mc (r e e' : ℕ) : List ℕ :=
  [1,1,0] ++ (List.replicate (r-3) 1 ++ ([0,0,0,1] ++ (List.replicate (r-4) 0 ++
    ([1,1,1,0,1] ++ (List.replicate r 0 ++ (1 :: (R' e' ++ (0 :: (List.replicate r 1 ++
    (0 :: (R' e ++ [0])))))))))))

/-- The run-setting closed walk at the carry root, as an input word. -/
def wW (K r k e k' e' : ℕ) : List ℕ := 0 :: (Qw r k e k' e' ++ List.replicate (K + 4) 1)

/-- Its output word. -/
def oW (K r e e' : ℕ) : List ℕ := 0 :: (Mc r e e' ++ ([1,1,1,0] ++ List.replicate K 1))

theorem Blk_ones (K : ℕ) : Blk (List.replicate (K + 4) 1) ([1,1,1,0] ++ List.replicate K 1) 0 8 := by
  refine ⟨by simp, ?_⟩
  simp only [L959.val_append, List.length_replicate, List.length_cons, List.length_nil]
  have h1 := L959.val_rep1 (K + 4)
  have h2 := L959.val_rep1 K
  have e1 : L959.val [1,1,1,0] = 7 := by decide
  rw [e1]
  have h3 : 2 ^ (K + 4) = 16 * 2 ^ K := by rw [pow_add]; ring
  rw [h3] at h1 ⊢
  norm_num
  omega

theorem Blk_W (K r k e k' e' : ℕ) (hr : 8 ≤ r) (hk : r = 6 * k + e) (he : e < 6)
    (hk' : r - 3 = 6 * k' + e') (he' : e' < 6) :
    Blk (wW K r k e k' e') (oW K r e e') 8 8 := by
  have h0 : Blk [0] [0] 8 4 := by unfold Blk; decide
  have hB := Blk_append h0 (Blk_append (Blk_A' r hr) (Blk_append Blk_B (Blk_append (Blk_Pk0 k')
    (Blk_append (Blk_ZT he') (Blk_append (Blk_Pk1 k) (Blk_append (Blk_OT he) (Blk_ones K)))))))
  have hq : [0] ++ ((List.replicate r 1 ++ List.replicate r 0) ++ ([1,1,1,1,1,0,0,0] ++ (Pk k' ++
      (Tq e' ++ (Pk k ++ (Tq e ++ List.replicate (K + 4) 1)))))) = wW K r k e k' e' := by
    simp [wW, Qw]
  have hi : [0] ++ (([1,1,0] ++ List.replicate (r-3) 1 ++ [0,0,0,1] ++ List.replicate (r-4) 0) ++
      ([1,1,1,0,1,0,0,0] ++ (List.replicate (6*k') 0 ++ ((List.replicate e' 0 ++ 1 :: (R' e' ++ [0]))
      ++ (List.replicate (6*k) 1 ++ ((List.replicate e 1 ++ 0 :: (R' e ++ [0])) ++
      ([1,1,1,0] ++ List.replicate K 1))))))) = oW K r e e' := by
    have h0 : List.replicate r 0 = List.replicate 3 0 ++ (List.replicate (6*k') 0 ++
        List.replicate e' 0) := by
      rw [← List.replicate_add, ← List.replicate_add]; congr 1; omega
    have h1 : List.replicate r 1 = List.replicate (6*k) 1 ++ List.replicate e 1 := by
      rw [← List.replicate_add]; congr 1
    simp only [oW, Mc, h0, h1]
    simp
    rw [← List.append_assoc (List.replicate (6*k') 0), List.replicate_append_replicate,
      ← List.append_assoc (List.replicate (6*k) 1), List.replicate_append_replicate]
  rw [hq, hi] at hB
  exact hB

end Collatz.L960

namespace Collatz.L960

open L959 (RB RBa A_b A_c A_nil A_repb A_repc A_repc0 A_Pk1 A_Pk0 T_N1 T_N0 A_R1 A_R0 Pk Tq R'
  A_chunk RBa_le RB_len inf_head inf_app_left)

/-! ## Run bounds -/

theorem RB_infix {b K : ℕ} {l l' : List ℕ} (h : RB b K l) (hi : l' <:+: l) : RB b K l' :=
  fun j hj => h j (hj.trans hi)

theorem RBa_mono {b K a a' : ℕ} {w : List ℕ} (h : RBa b K a' w) (ha : a ≤ a') : RBa b K a w := by
  unfold RBa at *
  refine RB_infix h ?_
  have : List.replicate a' b ++ w = List.replicate (a' - a) b ++ (List.replicate a b ++ w) := by
    rw [← List.append_assoc, List.replicate_append_replicate]; congr 2; omega
  rw [this]
  exact (List.suffix_append _ _).isInfix

/-- Replacing a prefix by copies of the digit only lengthens its runs. -/
theorem RBa_dom {b K : ℕ} : ∀ (x : List ℕ) (a : ℕ) {w : List ℕ},
    RBa b K (a + x.length) w → RBa b K a (x ++ w)
  | [], a, w, h => by simpa using h
  | y :: x, a, w, h => by
      by_cases hy : y = b
      · subst hy
        refine A_b ?_
        exact RBa_dom x (a + 1) (by simpa [Nat.add_assoc, Nat.add_comm 1] using h)
      · refine A_c hy (by have := RBa_le h; simp at this; omega) ?_
        exact RBa_dom x 0 (RBa_mono h (by simp; omega))

/-- Blocks that each contain the other digit and have bounded length. -/
theorem RBa_blocks {b K B : ℕ} (c : ℕ) (hc : c ≠ b) (hB : 2 * B ≤ K) {tail : List ℕ}
    (ht : RBa b K B tail) : ∀ (bs : List (List ℕ)), (∀ x ∈ bs, c ∈ x ∧ x.length ≤ B) →
      ∀ a, a ≤ B → RBa b K a (bs.flatten ++ tail)
  | [], _, a, ha => by simpa using RBa_mono ht ha
  | x :: bs, hbs, a, ha => by
      obtain ⟨hcx, hlx⟩ := hbs x (by simp)
      obtain ⟨u, v, rfl⟩ := List.append_of_mem hcx
      simp only [List.flatten_cons, List.append_assoc, List.cons_append]
      refine A_chunk hc (by simp at hlx; omega) ?_
      refine RBa_dom v 0 ?_
      refine RBa_mono (RBa_blocks c hc hB ht bs (fun y hy => hbs y (by simp [hy])) B le_rfl) ?_
      simp at hlx; omega

theorem nRB1 {K S r k e k' e' : ℕ} {T : List ℕ} (hr : 8 ≤ r) (he : e < 6) (he' : e' < 6)
    (hS : S - 3 ≤ r) (hT : RBa 1 r (K + 4) T) :
    RBa 1 r 0 ([1,1,0] ++ (List.replicate (S - 3) 1 ++ (wW K r k e k' e' ++ T))) := by
  simp only [wW, Qw, List.append_assoc, List.cons_append]
  (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega))))
  refine A_repb ?_
  refine A_c (by decide) (by omega) ?_
  refine A_repb ?_
  refine A_repc (by decide) (by omega) (by omega) ?_
  (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega))))
  refine A_Pk1 (by omega) ?_ k'
  refine T_N1 (by omega) he' ?_
  refine A_Pk1 (by omega) ?_ k
  refine T_N1 (by omega) he ?_
  refine A_repb ?_
  simpa using hT

theorem nRB0 {K S r k e k' e' : ℕ} {T : List ℕ} (hr : 8 ≤ r) (he : e < 6) (he' : e' < 6)
    (hS : 4 ≤ S) (hT : RBa 0 r 0 T) :
    RBa 0 r 0 ([1,1,0] ++ (List.replicate (S - 3) 1 ++ (wW K r k e k' e' ++ T))) := by
  simp only [wW, Qw, List.append_assoc, List.cons_append]
  (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega))))
  refine A_repc (by decide) (by omega) (by omega) ?_
  (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega))))
  refine A_repc (by decide) (by omega) (by omega) ?_
  refine A_repb ?_
  (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega))))
  refine A_Pk0 (by omega) ?_ k' _ (by omega) ?_
  all_goals refine T_N0 (by omega) he' (by omega) ?_
  all_goals refine A_Pk0 (by omega) ?_ k _ (by omega) ?_
  all_goals refine T_N0 (by omega) he (by omega) ?_
  all_goals exact A_repc (b := 0) (c := 1) (by decide) (by omega) (by omega) hT

theorem yRB1 {K S r e e' : ℕ} {T : List ℕ} (hr : 8 ≤ r) (hS : S - 6 ≤ r) (hKr : K ≤ r)
    (hT : RBa 1 r K T) :
    RBa 1 r 0 ([1,1,0] ++ (List.replicate (S - 6) 1 ++ (oW K r e e' ++ T))) := by
  simp only [oW, Mc, List.append_assoc, List.cons_append]
  (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega))))
  refine A_repb ?_
  refine A_c (by decide) (by omega) ?_
  (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega))))
  refine A_repb ?_
  (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega))))
  refine A_repc (by decide) (by omega) (by omega) ?_
  (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega))))
  refine A_repc (b := 1) (c := 0) (by decide) (by omega) (by omega) ?_
  refine A_b ?_
  refine A_R1 (by omega) (by omega) ?_
  refine A_repb ?_
  refine A_c (by decide) (by omega) ?_
  refine A_R1 (by omega) (by omega) ?_
  (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega))))
  refine A_repb ?_
  simpa using hT

theorem yRB0 {K S r e e' : ℕ} {T : List ℕ} (hr : 8 ≤ r) (he : e < 6) (he' : e' < 6)
    (hS : 7 ≤ S) (hK : 1 ≤ K) (hT : RBa 0 r 0 T) :
    RBa 0 r 0 ([1,1,0] ++ (List.replicate (S - 6) 1 ++ (oW K r e e' ++ T))) := by
  have hrep : List.replicate r 1 = 1 :: List.replicate (r - 1) 1 := by
    cases r with
    | zero => omega
    | succ n => rfl
  simp only [oW, Mc, List.append_assoc, List.cons_append]
  (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega))))
  refine A_repc (by decide) (by omega) (by omega) ?_
  (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega))))
  refine A_repc (by decide) (by omega) (by omega) ?_
  (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega))))
  refine A_repb ?_
  (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega))))
  refine A_repb ?_
  (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega))))
  rw [hrep]
  refine A_R0 (by omega) he' (by omega) ?_
  refine A_repc0 (b := 0) (c := 1) (by decide) ?_ (r - 1)
  (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega))))
  refine A_R0 (by omega) he (by omega) ?_
  (((try simp only [List.cons_append, List.nil_append, List.append_eq]); repeat (first | refine A_b ?_ | refine A_c (by decide) (by omega) ?_ | exact A_nil (by omega))))
  exact A_repc (b := 0) (c := 1) (by decide) (by omega) (by omega) hT

end Collatz.L960

namespace Collatz.L960

open Finset

/-! ## Assembly lemmas -/

theorem endw_in (M v : ℕ) (l : List ℕ) : endw (9 * M) v l / 9 = endw M (v / 9) l := by
  rw [endw_eq, endw_eq, Nat.div_div_eq_div_mul, mul_comm (2 ^ l.length) 9,
    ← Nat.div_div_eq_div_mul]
  congr 1
  rw [show v + 9 * M * val l = v + 9 * (M * val l) by ring, Nat.add_mul_div_left _ _ (by norm_num)]

theorem endw_ones (K Y : ℕ) (hY : Y < 2 ^ K) : endw (2 ^ K) Y (List.replicate K 1) = 2 ^ K - 1 := by
  rw [endw_eq, List.length_replicate]
  have h := L959.val_rep1 K
  have : val (List.replicate K 1) = 2 ^ K - 1 := by
    show L959.val _ = _; omega
  rw [this]
  have hp : 0 < 2 ^ K := by positivity
  rw [show Y + 2 ^ K * (2 ^ K - 1) = Y + (2 ^ K - 1) * 2 ^ K by ring, Nat.add_mul_div_right _ _ hp,
    Nat.div_eq_of_lt hY, zero_add]

theorem endw_ones' (K Y j : ℕ) (hY : Y < 2 ^ K) (hj : K ≤ j) :
    endw (2 ^ K) Y (List.replicate j 1) = 2 ^ K - 1 := by
  have : List.replicate j 1 = List.replicate (j - K) 1 ++ List.replicate K 1 := by
    rw [List.replicate_append_replicate]; congr 1; omega
  rw [this, endw_append]
  exact endw_ones K _ (endw_lt _ _ _ hY (fun x hx => by rw [List.eq_of_mem_replicate hx]; norm_num))

theorem bits_rep {n b : ℕ} (hb : b < 2) : bits (List.replicate n b) := fun x hx => by
  rw [List.eq_of_mem_replicate hx]; exact hb

theorem last_one (N v : ℕ) (l : List ℕ) (hv : v < N) (hl : bits l) (hne : l ≠ [])
    (he : N ≤ 2 * endw N v l) : l.getLast hne = 1 := by
  obtain ⟨l', a, rfl⟩ := List.eq_nil_or_concat l |>.resolve_left hne
  simp only [List.concat_eq_append] at hl hne he ⊢
  rw [List.getLast_append_singleton]
  rw [endw_append, endw, endw] at he
  have h1 := endw_lt N v l' hv (bits_left hl)
  have ha := hl a (by simp)
  rcases (show a = 0 ∨ a = 1 by omega) with h | h
  · subst h; simp at he; omega
  · exact h

/-- Walks along concatenations of closed walks at a vertex. -/
theorem flat_closed (N ρ : ℕ) (M : ℕ) (ps : List (List ℕ)) (hps : ∀ p ∈ ps, endw N ρ p = ρ) :
    endw N ρ ps.flatten = ρ ∧ walk N ρ ps.flatten = (ps.map (walk N ρ)).flatten ∧
      (N = 9 * M → outbits M ρ ps.flatten = (ps.map (outbits M ρ)).flatten) := by
  induction ps with
  | nil => exact ⟨rfl, rfl, fun _ => rfl⟩
  | cons p ps ih =>
      obtain ⟨i1, i2, i3⟩ := ih (fun q hq => hps q (by simp [hq]))
      have hp := hps p (by simp)
      refine ⟨?_, ?_, ?_⟩
      · rw [List.flatten_cons, endw_append, hp, i1]
      · rw [List.flatten_cons, walk_append, hp, i2]; rfl
      · intro hN
        subst hN
        rw [List.flatten_cons, outbits_append, hp, i3 rfl]; rfl

theorem cnt_flat (n : ℕ) (ls : List (List ℕ)) :
    cnt n ls.flatten = (ls.map (cnt n)).sum := by
  induction ls with
  | nil => simp [cnt_nil]
  | cons l ls ih => rw [List.flatten_cons, cnt_append, ih]; rfl

/-- Two walks with the same ends differ by a circulation. -/
theorem walk_diff_circ (N v : ℕ) (l l' : List ℕ) (hv : v < N) (hl : bits l) (hl' : bits l')
    (he : endw N v l = endw N v l') :
    cnt (2 * N) (walk N v l) - cnt (2 * N) (walk N v l') ∈ L957.circ N := by
  rw [L957.circ_iff]
  intro u hu
  have h1 := walk_flow N v l hv hl u hu
  have h2 := walk_flow N v l' hv hl' u hu
  rw [he] at h1
  simp only [L957.at'_sub]
  linarith

/-- The profile of `n` read off its digit list `1 :: l`. -/
theorem profile_eq (K n : ℕ) (l : List ℕ) (h : Nat.digits 2 n = 1 :: l) :
    profile K n = (1, fun p => (transitions K 1 l).count p, finalState K 1 l) := by
  unfold profile; rw [h]

theorem profile_ext (K : ℕ) (hK : 1 ≤ K) (l l' : List ℕ) (hl : bits l) (hl' : bits l')
    (hc : cnt (2 * 2 ^ K) (walk (2 ^ K) (rev K 1) l) = cnt (2 * 2 ^ K) (walk (2 ^ K) (rev K 1) l'))
    (he : endw (2 ^ K) (rev K 1) l = endw (2 ^ K) (rev K 1) l') :
    ((1 : ℕ), (fun p => (transitions K 1 l).count p), finalState K 1 l) =
      (1, fun p => (transitions K 1 l').count p, finalState K 1 l') := by
  have h1 : 1 < 2 ^ K := Nat.one_lt_two_pow (by omega)
  refine Prod.ext rfl (Prod.ext ?_ ?_)
  · funext p
    show (transitions K 1 l).count p = (transitions K 1 l').count p
    by_cases hp : p.1 < 2 ^ K ∧ p.2 < 2
    · rw [count_trans K 1 l h1 hl p hp.1 hp.2, count_trans K 1 l' h1 hl' p hp.1 hp.2]
      have := congrFun hc ⟨iota K p, iota_lt K p hp.2⟩
      simp only [cnt] at this
      exact_mod_cast this
    · rw [count_trans_out K 1 l h1 hl p hp, count_trans_out K 1 l' h1 hl' p hp]
  · have e1 := (trans_walk K 1 l h1 hl).2
    have e2 := (trans_walk K 1 l' h1 hl').2
    show finalState K 1 l = finalState K 1 l'
    exact rev_inj K _ _ (finalState_lt K 1 l h1) (finalState_lt K 1 l' h1) (by rw [e1, e2, he])

theorem count_vec (K : ℕ) (hK : 1 ≤ K) (l : List ℕ) (hl : bits l) (p : ℕ × ℕ)
    (h1 : p.1 < 2 ^ K) (h2 : p.2 < 2) :
    ((transitions K 1 l).count p : ℤ) =
      cnt (2 * 2 ^ K) (walk (2 ^ K) (rev K 1) l) ⟨iota K p, iota_lt K p h2⟩ := by
  rw [count_trans K 1 l (Nat.one_lt_two_pow (by omega)) hl p h1 h2]
  rfl

theorem sum_rot {m : ℕ} (f : Fin (m + 1) → ℤ) : (∑ e, f (e + 1)) = ∑ e, f e :=
  Fintype.sum_equiv (Equiv.addRight 1) _ _ (fun _ => rfl)

theorem digits_len (k : ℕ) (h1 : 4 ≤ k) (h2 : k ≤ 8) :
    (Nat.digits 2 k).length = if k < 8 then 3 else 4 := by
  interval_cases k <;> simp

end Collatz.L960

open Filter

namespace Collatz.L960

/-! ## From the pumped family to the rank obstruction -/

theorem seg_shape (n : ℕ) (h1 : n % 2 = 1) (h2 : collatzT n % 2 = 1)
    (h3 : collatzT (collatzT n) % 2 = 0) :
    ∃ q, n = 8 * q + 3 ∧ collatzT n = 12 * q + 5 ∧ collatzT (collatzT n) = 18 * q + 8 := by
  have e1 : collatzT n = (3 * n + 1) / 2 := collatzT_of_odd h1
  rw [e1] at h2 h3
  have e2 : collatzT ((3 * n + 1) / 2) = (3 * ((3 * n + 1) / 2) + 1) / 2 := collatzT_of_odd h2
  rw [e2] at h3
  refine ⟨n / 8, by omega, by rw [e1]; omega, by rw [e1, e2]; omega⟩

theorem transitions_length (K q : ℕ) (l : List ℕ) : (transitions K q l).length = l.length := by
  induction l generalizing q with
  | nil => rfl
  | cons b l ih => simp [transitions, ih]

theorem count_le (K n : ℕ) (p : ℕ × ℕ) : (profile K n).2.1 p ≤ n := by
  unfold profile
  have hlen : (Nat.digits 2 n).length ≤ n :=
    (Nat.digits_length_le_iff (b := 2) (k := n) (by norm_num) n).2 Nat.lt_two_pow_self
  generalize hd : Nat.digits 2 n = D at hlen
  cases D with
  | nil => simp
  | cons b l =>
      simp only
      have := List.count_le_length (a := p) (l := transitions K b l)
      rw [transitions_length] at this
      simp at hlen
      omega

theorem mod_of_modEq {s x y : ℕ} (hx : (x : ℤ) ≡ -5 [ZMOD 2 ^ s]) (hy : (y : ℤ) ≡ -5 [ZMOD 2 ^ s]) :
    x % 2 ^ s = y % 2 ^ s := by
  have h : (x : ℤ) % 2 ^ s = (y : ℤ) % 2 ^ s := hx.trans hy.symm
  have : ((x % 2 ^ s : ℕ) : ℤ) = ((y % 2 ^ s : ℕ) : ℤ) := by push_cast; exact h
  exact_mod_cast this

section Chain

variable (K s : ℕ) (r m : ℕ) (nn yy : Fin (m + 1) → ℕ → ℕ) (b : Fin (m + 1) → ℤ)

/-- The leg index and parameter along the chain. -/
def idx (j : ℕ) : Fin (m + 1) := ⟨j % (m + 1), Nat.mod_lt _ (by omega)⟩

def psum (j : ℕ) : ℤ := ∑ l ∈ Finset.range j, b (idx m l)

theorem idx_succ (j : ℕ) : idx m (j + 1) = idx m j + 1 := by
  ext
  simp only [idx, Fin.val_add, Fin.val_one']
  exact Nat.add_mod _ _ _

theorem psum_period (j : ℕ) : psum m b (j + (m + 1)) = psum m b j + ∑ i, b i := by
  unfold psum
  rw [Finset.sum_range_add]
  congr 1
  have : ∀ l ∈ Finset.range (m + 1), b (idx m (j + l)) = b (idx m (j % (m + 1) + l)) := by
    intro l _; congr 1; ext; simp [idx, Nat.add_mod]
  rw [Finset.sum_congr rfl this]
  -- a full period of a periodic sequence
  have hj := Nat.mod_lt j (show 0 < m + 1 by omega)
  generalize j % (m + 1) = a at hj
  rw [← Fin.sum_univ_eq_sum_range (fun l => b (idx m (a + l)))]
  exact Fintype.sum_equiv (Equiv.addLeft ⟨a, hj⟩) _ _ (fun l => by
    congr 1)

theorem psum_bound (j : ℕ) (hj : j ≤ m) : -(∑ i, |b i|) ≤ psum m b j := by
  unfold psum
  have : ∀ l ∈ Finset.range j, -|b (idx m l)| ≤ b (idx m l) := fun l _ => neg_abs_le _
  have h1 := Finset.sum_le_sum this
  have h2 : (∑ l ∈ Finset.range j, |b (idx m l)|) ≤ ∑ l ∈ Finset.range (m + 1), |b (idx m l)| :=
    Finset.sum_le_sum_of_subset_of_nonneg (Finset.range_subset_range.2 (by omega))
      (fun _ _ _ => abs_nonneg _)
  have h3 : (∑ l ∈ Finset.range (m + 1), |b (idx m l)|) = ∑ i, |b i| := by
    rw [← Fin.sum_univ_eq_sum_range (fun l => |b (idx m l)|)]
    apply Finset.sum_congr rfl
    intro i _
    congr 2; ext; simp [idx, Nat.mod_eq_of_lt i.2]
  simp only [Finset.sum_neg_distrib] at h1
  linarith

theorem psum_mul (c j : ℕ) (hj : j ≤ m) :
    psum m b (c * (m + 1) + j) = c * (∑ i, b i) + psum m b j := by
  induction c with
  | zero => simp
  | succ c ih =>
      rw [show (c + 1) * (m + 1) + j = (c * (m + 1) + j) + (m + 1) by ring, psum_period, ih]
      push_cast; ring

end Chain

theorem nonexist (K s d : ℕ) (hK : 1 ≤ K) (hd : 2 ≤ d) (r m : ℕ)
    (nn yy : Fin (m + 1) → ℕ → ℕ) (b : Fin (m + 1) → ℤ) (hb : 0 < ∑ i, b i)
    (hseg : ∀ i (t : ℕ),
        0 < nn i t ∧ nn i t % 2 = 1 ∧ collatzT (nn i t) % 2 = 1 ∧
        collatzT (collatzT (nn i t)) % 2 = 0 ∧ yy i t = collatzT^[3] (nn i t) ∧
        L959.zRun (nn i t) = r ∧ L959.oRun (nn i t) = r ∧
        L959.zRun (yy i t) = r ∧ L959.oRun (yy i t) = r ∧
        (nn i t : ℤ) ≡ -5 [ZMOD 2 ^ s] ∧ (yy i t : ℤ) ≡ -5 [ZMOD 2 ^ s])
    (hmatch : ∀ i (t t' : ℕ), (t' : ℤ) = t + b i → profile K (yy i t) = profile K (nn (i + 1) t'))
    (hgrow : ∀ i (t q c : ℕ), q < 2 ^ K → c < 2 →
        (profile K (nn i (t + 1))).2.1 (q, c) = (profile K (nn i t)).2.1 (q, c) + 9) :
    (¬ ∃ F : (ℕ × (ℕ × ℕ → ℕ) × ℕ) × ℕ × ℕ × ℕ → ℝ,
        Tendsto (fun n : ℕ => F (data K s n)) atTop atTop ∧
        ∀ n : ℕ, 2 ≤ n → padicValNat 2 (n + 1) ≤ d →
          F (data K s (collatzT n)) ≤ F (data K s n)) ∧
    (¬ ∃ rel : ((ℕ × (ℕ × ℕ → ℕ) × ℕ) × ℕ × ℕ × ℕ) →
          ((ℕ × (ℕ × ℕ → ℕ) × ℕ) × ℕ × ℕ × ℕ) → Prop,
        WellFounded rel ∧
        ∀ n : ℕ, 2 ≤ n → padicValNat 2 (n + 1) ≤ d →
          rel (data K s (collatzT n)) (data K s n)) := by
  -- each leg: three guarded steps, and the identification of data
  have hstep3 : ∀ i t, (2 ≤ nn i t ∧ padicValNat 2 (nn i t + 1) ≤ d) ∧
      (2 ≤ collatzT (nn i t) ∧ padicValNat 2 (collatzT (nn i t) + 1) ≤ d) ∧
      (2 ≤ collatzT (collatzT (nn i t)) ∧
        padicValNat 2 (collatzT (collatzT (nn i t)) + 1) ≤ d) ∧
      collatzT (collatzT (collatzT (nn i t))) = yy i t := by
    intro i t
    obtain ⟨-, h1, h2, h3, h4, -⟩ := hseg i t
    obtain ⟨q, e1, e2, e3⟩ := seg_shape _ h1 h2 h3
    refine ⟨⟨by omega, ?_⟩, ⟨by omega, ?_⟩, ⟨by omega, ?_⟩, h4.symm⟩
    · rw [e1, show 8 * q + 3 + 1 = 2 ^ 2 * (2 * q + 1) by ring,
        padicValNat.mul (by norm_num) (by omega), padicValNat.prime_pow,
        L959.padic_odd (by omega)]; omega
    · rw [e2, show 12 * q + 5 + 1 = 2 ^ 1 * (6 * q + 3) by ring,
        padicValNat.mul (by norm_num) (by omega), padicValNat.prime_pow,
        L959.padic_odd (by omega)]; omega
    · rw [e3, L959.padic_odd (by omega)]; omega
  have hdata : ∀ i (t t' : ℕ), (t' : ℤ) = t + b i → data K s (yy i t) = data K s (nn (i + 1) t') := by
    intro i t t' ht
    obtain ⟨-, -, -, -, -, -, -, h8, h9, -, h11⟩ := hseg i t
    obtain ⟨-, -, -, -, -, h6, h7, -, -, h10, -⟩ := hseg (i + 1) t'
    simp only [data, hmatch i t t' ht, h6, h7, h8, h9, mod_of_modEq h11 h10]
  -- the chain parameters
  set t0 : ℕ := (∑ i, |b i|).toNat with ht0
  let τ : ℕ → ℕ := fun j => (t0 + psum m b j).toNat
  have hτ : ∀ j, (τ j : ℤ) = t0 + psum m b j := by
    intro j
    have hjm := Nat.mod_lt j (show 0 < m + 1 by omega)
    have hdec : psum m b j = (j / (m + 1) : ℕ) * (∑ i, b i) + psum m b (j % (m + 1)) := by
      conv_lhs => rw [← Nat.div_add_mod j (m + 1), mul_comm]
      exact psum_mul m b _ _ (by omega)
    have hb2 := psum_bound m b (j % (m + 1)) (by omega)
    have hpos : 0 ≤ (t0 : ℤ) + psum m b j := by
      rw [hdec, ht0, Int.toNat_of_nonneg (Finset.sum_nonneg (fun i _ => abs_nonneg (b i)))]
      have : (0 : ℤ) ≤ (j / (m + 1) : ℕ) * (∑ i, b i) := by positivity
      linarith
    exact Int.toNat_of_nonneg hpos
  have hτs : ∀ j, (τ (j + 1) : ℤ) = τ j + b (idx m j) := by
    intro j; rw [hτ, hτ]; simp only [psum, Finset.sum_range_succ]; ring
  have hlink : ∀ j, data K s (yy (idx m j) (τ j)) = data K s (nn (idx m (j + 1)) (τ (j + 1))) := by
    intro j
    rw [idx_succ]
    exact hdata _ _ _ (hτs j)
  have hτc : ∀ c : ℕ, (τ (c * (m + 1)) : ℤ) = t0 + c * (∑ i, b i) := by
    intro c
    rw [hτ, show c * (m + 1) = c * (m + 1) + 0 by ring, psum_mul m b c 0 (by omega)]
    simp [psum]
  have hidx0 : ∀ c : ℕ, idx m (c * (m + 1)) = 0 := by
    intro c; ext; simp [idx]
  -- growth of the legs
  have hgrowth : ∀ t, 9 * t ≤ nn 0 t := by
    intro t
    have h0 : ∀ t, 9 * t ≤ (profile K (nn 0 t)).2.1 (0, 0) := by
      intro t
      induction t with
      | zero => omega
      | succ t ih => rw [hgrow 0 t 0 0 (by positivity) (by norm_num)]; omega
    exact (h0 t).trans (count_le K _ _)
  constructor
  · rintro ⟨F, hF, hst⟩
    have hmono : ∀ j, F (data K s (nn (idx m (j + 1)) (τ (j + 1)))) ≤
        F (data K s (nn (idx m j) (τ j))) := by
      intro j
      obtain ⟨⟨a1, b1⟩, ⟨a2, b2⟩, ⟨a3, b3⟩, a4⟩ := hstep3 (idx m j) (τ j)
      have s1 := hst _ a1 b1
      have s2 := hst _ a2 b2
      have s3 := hst _ a3 b3
      rw [a4] at s3
      rw [← hlink j]
      linarith
    have hb' : ∀ j, F (data K s (nn (idx m j) (τ j))) ≤ F (data K s (nn (idx m 0) (τ 0))) := by
      intro j
      induction j with
      | zero => exact le_refl _
      | succ j ih => exact (hmono j).trans ih
    obtain ⟨N0, hN0⟩ := Filter.eventually_atTop.1
      (Filter.tendsto_atTop.1 hF (F (data K s (nn (idx m 0) (τ 0))) + 1))
    have hc := hτc N0
    have hBpos : (1 : ℤ) ≤ ∑ i, b i := hb
    have hbig : N0 ≤ nn 0 (τ (N0 * (m + 1))) := by
      have := hgrowth (τ (N0 * (m + 1)))
      have : (N0 : ℤ) ≤ τ (N0 * (m + 1)) := by
        rw [hc]; nlinarith
      omega
    have h1 := hN0 _ hbig
    have h2 := hb' (N0 * (m + 1))
    rw [hidx0] at h2
    linarith
  · rintro ⟨rel, hwf, hst⟩
    have hT := hwf.transGen
    have hchain : ∀ j, Relation.TransGen rel (data K s (nn (idx m (j + 1)) (τ (j + 1))))
        (data K s (nn (idx m j) (τ j))) := by
      intro j
      obtain ⟨⟨a1, b1⟩, ⟨a2, b2⟩, ⟨a3, b3⟩, a4⟩ := hstep3 (idx m j) (τ j)
      have s3 := hst _ a3 b3
      rw [a4, hlink j] at s3
      exact ((Relation.TransGen.single s3).tail (hst _ a2 b2)).tail (hst _ a1 b1)
    obtain ⟨j, hj⟩ := @WellFounded.not_rel_apply_succ _ _ hT
      (fun j => data K s (nn (idx m j) (τ j)))
    exact hj (hchain j)

end Collatz.L960

namespace Collatz.L960

/-! ## One actual segment -/

/-- The carry root `9M - 1`. -/
def rho (K : ℕ) : ℕ := 9 * 2 ^ K - 1

/-- The phase map on terminal input memories. -/
def phi (K X : ℕ) : ℕ := if 9 * X + 8 < 8 * 2 ^ K then (9 * X + 8) / 8 else (9 * X + 8) / 16

/-- Admissible terminal input memories (top bit one). -/
def QQ (K X : ℕ) : Prop := 2 ^ K / 2 ≤ X ∧ X < 2 ^ K

/-- The flushed carry of the accepting vertex `9X + 8`. -/
def fl (K X : ℕ) : List ℕ := Nat.digits 2 ((9 * X + 8) / 2 ^ K)

theorem pow_even (K : ℕ) (hK : 1 ≤ K) : 2 ^ K = 2 * (2 ^ K / 2) := by
  obtain ⟨j, rfl⟩ : ∃ j, K = j + 1 := ⟨K - 1, by omega⟩
  rw [pow_succ]; omega

theorem carry_bounds (K X : ℕ) (hK : 1 ≤ K) (hX : QQ K X) :
    4 ≤ (9 * X + 8) / 2 ^ K ∧ (9 * X + 8) / 2 ^ K ≤ 8 := by
  have he := pow_even K hK
  have hp : 0 < 2 ^ K := by positivity
  obtain ⟨h1, h2⟩ := hX
  constructor
  · rw [Nat.le_div_iff_mul_le hp]; omega
  · rw [Nat.div_le_iff_le_mul_add_pred hp]; omega

theorem QQ_phi (K X : ℕ) (hK : 1 ≤ K) (hX : QQ K X) : QQ K (phi K X) := by
  have he := pow_even K hK
  obtain ⟨h1, h2⟩ := hX
  unfold phi QQ
  split_ifs with h <;> constructor <;> omega

theorem phi_gt (K X : ℕ) (h : 9 * X + 8 < 8 * 2 ^ K) : X < phi K X := by
  unfold phi; rw [if_pos h]; omega

theorem fl_len (K X : ℕ) (hK : 1 ≤ K) (hX : QQ K X) :
    (fl K X).length = if 9 * X + 8 < 8 * 2 ^ K then 3 else 4 := by
  obtain ⟨c1, c2⟩ := carry_bounds K X hK hX
  unfold fl
  rw [digits_len _ c1 c2]
  have hp : 0 < 2 ^ K := by positivity
  have : (9 * X + 8) / 2 ^ K < 8 ↔ 9 * X + 8 < 8 * 2 ^ K := by
    rw [Nat.div_lt_iff_lt_mul hp]
  by_cases h : 9 * X + 8 < 8 * 2 ^ K
  · rw [if_pos (this.2 h), if_pos h]
  · rw [if_neg (fun h' => h (this.1 h')), if_neg h]

theorem rho_div9 (K : ℕ) (hK : 1 ≤ K) : rho K / 9 = 2 ^ K - 1 := by
  unfold rho; have : 1 ≤ 2 ^ K := Nat.one_le_two_pow; omega

theorem rho_modM (K : ℕ) (hK : 1 ≤ K) : rho K % 2 ^ K = 2 ^ K - 1 := by
  unfold rho
  have : 1 ≤ 2 ^ K := Nat.one_le_two_pow
  rw [show 9 * 2 ^ K - 1 = 2 ^ K - 1 + 2 ^ K * 8 by omega, Nat.add_mul_mod_self_left,
    Nat.mod_eq_of_lt (by omega)]

theorem rho_divM (K : ℕ) (hK : 1 ≤ K) : rho K / 2 ^ K = 8 := by
  unfold rho
  have : 1 ≤ 2 ^ K := Nat.one_le_two_pow
  rw [show 9 * 2 ^ K - 1 = 2 ^ K - 1 + 2 ^ K * 8 by omega, Nat.add_mul_div_left _ _ (by omega),
    Nat.div_eq_of_lt (by omega)]

theorem rho_lt (K : ℕ) : rho K < 9 * 2 ^ K := by
  unfold rho; have : 1 ≤ 2 ^ K := Nat.one_le_two_pow; omega

theorem val_lo (j : ℕ) : val ([1,1,0] ++ List.replicate j 1) + 5 = 8 * 2 ^ j := by
  rw [val_append']
  have h := L959.val_rep1 j
  have : val (List.replicate j 1) + 1 = 2 ^ j := h
  simp only [List.length_cons, List.length_nil]
  have e : val [1,1,0] = 3 := by decide
  rw [e]; omega

theorem bits_110 : bits [1,1,0] := by intro x hx; simp at hx; omega

theorem bits_lo (j : ℕ) : bits ([1,1,0] ++ List.replicate j 1) :=
  bits_append bits_110 (bits_rep (by norm_num))

/-- The value and digit facts of one segment. -/
theorem leg_val (K s : ℕ) (hK : 1 ≤ K) (ib : List ℕ) (X : ℕ) (hX : QQ K X) (hib : bits ib)
    (hne : ib ≠ []) (hend : endw (9 * 2 ^ K) (rho K) ib = 9 * X + 8) :
    let S := K + s + 7
    let n := val ([1,1,0] ++ (List.replicate (S - 3) 1 ++ ib))
    let y := val ([1,1,0] ++ (List.replicate (S - 6) 1 ++ (outbits (2 ^ K) (rho K) ib ++ fl K X)))
    Nat.digits 2 n = [1,1,0] ++ (List.replicate (S - 3) 1 ++ ib) ∧
    Nat.digits 2 y = [1,1,0] ++ (List.replicate (S - 6) 1 ++ (outbits (2 ^ K) (rho K) ib ++ fl K X)) ∧
    ∃ q, n = 8 * q + 3 ∧ y = 9 * q + 4 ∧ q + 1 = 2 ^ (S - 3) * (val ib + 1) := by
  intro S n y
  obtain ⟨c1, c2⟩ := carry_bounds K X hK hX
  have hp : 0 < 2 ^ K := by positivity
  have hro := run_out (2 ^ K) (rho K) ib hp hib
  rw [hend, rho_divM K hK] at hro
  have hfl : val (fl K X) = (9 * X + 8) / 2 ^ K := Nat.ofDigits_digits 2 _
  have hflb : bits (fl K X) := fun x hx => Nat.digits_lt_base (by norm_num) hx
  have hob := outbits_bits (2 ^ K) (rho K) ib
  have hobl := outbits_length (2 ^ K) (rho K) ib
  -- values
  have hn : n + 5 = 2 ^ S * (val ib + 1) := by
    simp only [n]
    have hlen : ([1,1,0] ++ List.replicate (S - 3) 1).length = S := by simp; omega
    rw [← List.append_assoc, val_append', hlen]
    have := val_lo (S - 3)
    have h8 : 8 * 2 ^ (S - 3) = 2 ^ S := by
      have e : S = (S - 3) + 3 := by omega
      calc 8 * 2 ^ (S - 3) = 2 ^ ((S - 3) + 3) := by rw [pow_add]; ring
        _ = 2 ^ S := by rw [← e]
    rw [mul_add, mul_one]
    omega
  have hy : y + 5 = 9 * (2 ^ (S - 3) * (val ib + 1)) := by
    simp only [y]
    have hlen : ([1,1,0] ++ List.replicate (S - 6) 1).length = S - 3 := by simp; omega
    rw [← List.append_assoc, val_append' ([1,1,0] ++ List.replicate (S - 6) 1), hlen,
      val_append' (outbits (2 ^ K) (rho K) ib) (fl K X), hfl, hobl, hro.1]
    have := val_lo (S - 6)
    have h8 : 8 * 2 ^ (S - 6) = 2 ^ (S - 3) := by
      have e : S - 3 = (S - 6) + 3 := by omega
      rw [e, pow_add]; ring
    nlinarith
  have hS3 : 8 * 2 ^ (S - 3) = 2 ^ S := by
    have e : S = (S - 3) + 3 := by omega
    calc 8 * 2 ^ (S - 3) = 2 ^ ((S - 3) + 3) := by rw [pow_add]; ring
      _ = 2 ^ S := by rw [← e]
  have hP : 2 ^ S * (val ib + 1) = 8 * (2 ^ (S - 3) * (val ib + 1)) := by rw [← hS3]; ring
  have hpos : 1 ≤ 2 ^ (S - 3) * (val ib + 1) := by
    have : 1 ≤ 2 ^ (S - 3) := Nat.one_le_two_pow
    nlinarith
  refine ⟨?_, ?_, 2 ^ (S - 3) * (val ib + 1) - 1, by omega, by omega, by omega⟩
  · refine Nat.digits_ofDigits 2 (by norm_num) _ ?_ ?_
    · exact bits_append bits_110 (bits_append (bits_rep (by norm_num)) hib)
    · intro h
      rw [List.getLast_append_of_ne_nil _ (by simp [hne]),
        List.getLast_append_of_ne_nil _ hne]
      rw [last_one (9 * 2 ^ K) (rho K) ib (rho_lt K) hib hne (by
        rw [hend]; have := pow_even K hK; have := hX.1; omega)]
      norm_num
  · refine Nat.digits_ofDigits 2 (by norm_num) _ ?_ ?_
    · exact bits_append bits_110 (bits_append (bits_rep (by norm_num)) (bits_append hob hflb))
    · intro h
      have hfn : fl K X ≠ [] := by
        unfold fl; exact Nat.digits_ne_nil_iff_ne_zero.2 (by omega)
      rw [List.getLast_append_of_ne_nil _ (by simp [hfn]),
        List.getLast_append_of_ne_nil _ (by simp [hfn]), List.getLast_append_of_ne_nil _ hfn]
      exact Nat.getLast_digit_ne_zero 2 (by omega)

theorem lo_end (K j : ℕ) (hK : 1 ≤ K) (hj : K ≤ j) :
    endw (2 ^ K) (rev K 1) ([1,0] ++ List.replicate j 1) = 2 ^ K - 1 := by
  rw [endw_append]
  have h1 : rev K 1 < 2 ^ K := rev_lt K 1
  exact endw_ones' K _ j (endw_lt _ _ _ h1 (by intro x hx; simp at hx; omega)) hj

theorem push_in_walk (K v : ℕ) (l : List ℕ) (hv : v < 9 * 2 ^ K) (hl : bits l) :
    L957.push (L957.inEdge 9 (2 ^ K)) (cnt (2 * (9 * 2 ^ K)) (walk (9 * 2 ^ K) v l)) =
      cnt (2 * 2 ^ K) (walk (2 ^ K) (v / 9) l) := by
  rw [push_cnt _ (· / 9) (fun R => rfl) _ (walk_lt _ v l hv hl), walk_in]

theorem push_out_walk (K v : ℕ) (l : List ℕ) (hv : v < 9 * 2 ^ K) (hl : bits l) :
    L957.push (L957.outEdge 9 (2 ^ K)) (cnt (2 * (9 * 2 ^ K)) (walk (9 * 2 ^ K) v l)) =
      cnt (2 * 2 ^ K) (walk (2 ^ K) (v % 2 ^ K) (outbits (2 ^ K) v l)) := by
  rw [push_cnt _ (· % (2 * 2 ^ K)) (fun R => rfl) _ (walk_lt _ v l hv hl),
    walk_out _ _ _ (by positivity)]

/-- The profile vectors and final memories of one segment. -/
theorem leg_prof (K s : ℕ) (hK : 1 ≤ K) (ib : List ℕ) (X : ℕ) (hX : QQ K X) (hib : bits ib)
    (hend : endw (9 * 2 ^ K) (rho K) ib = 9 * X + 8) :
    let S := K + s + 7
    let rn := [1,0] ++ (List.replicate (S - 3) 1 ++ ib)
    let ry := [1,0] ++ (List.replicate (S - 6) 1 ++ (outbits (2 ^ K) (rho K) ib ++ fl K X))
    cnt (2 * 2 ^ K) (walk (2 ^ K) (rev K 1) rn) =
      cnt (2 * 2 ^ K) (walk (2 ^ K) (rev K 1) ([1,0] ++ List.replicate (S - 3) 1)) +
        L957.push (L957.inEdge 9 (2 ^ K)) (cnt (2 * (9 * 2 ^ K)) (walk (9 * 2 ^ K) (rho K) ib)) ∧
    cnt (2 * 2 ^ K) (walk (2 ^ K) (rev K 1) ry) =
      cnt (2 * 2 ^ K) (walk (2 ^ K) (rev K 1) ([1,0] ++ List.replicate (S - 6) 1)) +
        L957.push (L957.outEdge 9 (2 ^ K)) (cnt (2 * (9 * 2 ^ K)) (walk (9 * 2 ^ K) (rho K) ib)) +
        cnt (2 * 2 ^ K) (walk (2 ^ K) ((9 * X + 8) % 2 ^ K) (fl K X)) ∧
    endw (2 ^ K) (rev K 1) rn = X ∧ endw (2 ^ K) (rev K 1) ry = phi K X ∧
    bits rn ∧ bits ry := by
  intro S rn ry
  have hp : 0 < 2 ^ K := by positivity
  have e1 : endw (2 ^ K) (rev K 1) ([1,0] ++ List.replicate (S - 3) 1) = 2 ^ K - 1 :=
    lo_end K _ hK (by omega)
  have e2 : endw (2 ^ K) (rev K 1) ([1,0] ++ List.replicate (S - 6) 1) = 2 ^ K - 1 :=
    lo_end K _ hK (by omega)
  have hro := run_out (2 ^ K) (rho K) ib hp hib
  rw [hend, rho_modM K hK] at hro
  have hflb : bits (fl K X) := fun x hx => Nat.digits_lt_base (by norm_num) hx
  have b10 : bits [1,0] := by intro x hx; simp at hx; omega
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · simp only [rn]
    rw [← List.append_assoc, walk_append, cnt_append, e1,
      push_in_walk K _ ib (rho_lt K) hib, rho_div9 K hK]
  · simp only [ry]
    rw [← List.append_assoc, walk_append (2 ^ K) (rev K 1) ([1,0] ++ List.replicate (S - 6) 1),
      cnt_append, e2, walk_append (2 ^ K) (2 ^ K - 1) (outbits (2 ^ K) (rho K) ib) (fl K X),
      cnt_append, ← rho_modM K hK, ← push_out_walk K _ ib (rho_lt K) hib, rho_modM K hK, ← hro.2,
      add_assoc]
  · simp only [rn]
    rw [← List.append_assoc, endw_append, e1, ← rho_div9 K hK, ← endw_in, hend]
    omega
  · simp only [ry]
    rw [← List.append_assoc, endw_append, e2, endw_append, ← hro.2, endw_eq]
    have hfl : val (fl K X) = (9 * X + 8) / 2 ^ K := Nat.ofDigits_digits 2 _
    rw [hfl, Nat.mod_add_div, fl_len K X hK hX]
    unfold phi
    split_ifs <;> norm_num
  · exact bits_append b10 (bits_append (bits_rep (by norm_num)) hib)
  · exact bits_append b10 (bits_append (bits_rep (by norm_num))
      (bits_append (outbits_bits _ _ _) hflb))

end Collatz.L960

namespace Collatz.L960

/-! ## The run-setting walk and the decorated circuits -/

theorem bits_Qw (r k e k' e' : ℕ) : bits (Qw r k e k' e') := by
  unfold Qw
  refine bits_append (bits_rep (by norm_num)) (bits_append (bits_rep (by norm_num))
    (bits_append (by intro x hx; simp at hx; omega) (bits_append (L959.all_Pk k')
    (bits_append (L959.all_Tq e') (bits_append (L959.all_Pk k) (L959.all_Tq e))))))

theorem bits_Mc (r e e' : ℕ) : bits (Mc r e e') := by
  unfold Mc
  refine bits_append bits_110 (bits_append (bits_rep (by norm_num)) (bits_append
    (by intro x hx; simp at hx; omega) (bits_append (bits_rep (by norm_num)) (bits_append
    (by intro x hx; simp at hx; omega) (bits_append (bits_rep (by norm_num)) (bits_cons
    (by norm_num) (bits_append (L959.all_R' e') (bits_cons (by norm_num) (bits_append
    (bits_rep (by norm_num)) (bits_cons (by norm_num) (bits_append (L959.all_R' e)
    (by intro x hx; simp at hx; omega))))))))))))

theorem W_facts (K r k e k' e' : ℕ) (hK : 1 ≤ K) (hr : 8 ≤ r) (hk : r = 6 * k + e) (he : e < 6)
    (hk' : r - 3 = 6 * k' + e') (he' : e' < 6) :
    bits (wW K r k e k' e') ∧ endw (9 * 2 ^ K) (rho K) (wW K r k e k' e') = rho K ∧
      outbits (2 ^ K) (rho K) (wW K r k e k' e') = oW K r e e' := by
  have hp : 0 < 2 ^ K := by positivity
  have hb : bits (wW K r k e k' e') :=
    bits_cons (by norm_num) (bits_append (bits_Qw _ _ _ _ _) (bits_rep (by norm_num)))
  have hbo : bits (oW K r e e') :=
    bits_cons (by norm_num) (bits_append (bits_Mc _ _ _) (bits_append
      (by intro x hx; simp at hx; omega) (bits_rep (by norm_num))))
  obtain ⟨hlen, hv⟩ := Blk_W K r k e k' e' hr hk he hk' he'
  have hro := run_out (2 ^ K) (rho K) (wW K r k e k' e') hp hb
  rw [rho_divM K hK, rho_modM K hK] at hro
  have hv' : val (oW K r e e') + 2 ^ (wW K r k e k' e').length * 8 =
      9 * val (wW K r k e k' e') + 8 := hv
  have h1 := val_lt _ (outbits_bits (2 ^ K) (rho K) (wW K r k e k' e'))
  have h2 := val_lt _ hbo
  rw [outbits_length] at h1
  rw [← hlen] at h2
  have hro1 := hro.1
  have hc8 : endw (9 * 2 ^ K) (rho K) (wW K r k e k' e') / 2 ^ K = 8 := by
    generalize endw (9 * 2 ^ K) (rho K) (wW K r k e k' e') / 2 ^ K = c at hro1
    generalize (wW K r k e k' e').length = L at hro1 hv' h1 h2
    have hL : 0 < 2 ^ L := by positivity
    rcases lt_trichotomy c 8 with h | h | h
    · have : 2 ^ L * c + 2 ^ L ≤ 2 ^ L * 8 := by nlinarith
      omega
    · exact h
    · have : 2 ^ L * 8 + 2 ^ L ≤ 2 ^ L * c := by nlinarith
      omega
  have hvo : val (outbits (2 ^ K) (rho K) (wW K r k e k' e')) = val (oW K r e e') := by
    rw [hc8] at hro1; omega
  have hob : outbits (2 ^ K) (rho K) (wW K r k e k' e') = oW K r e e' :=
    val_inj _ _ (outbits_bits _ _ _) hbo (by rw [outbits_length, hlen]) hvo
  refine ⟨hb, ?_, hob⟩
  have hm := hro.2
  rw [hob] at hm
  have hend : endw (2 ^ K) (2 ^ K - 1) (oW K r e e') = 2 ^ K - 1 := by
    have : oW K r e e' = (0 :: (Mc r e e' ++ [1,1,1,0])) ++ List.replicate K 1 := by
      simp [oW]
    rw [this, endw_append]
    exact endw_ones K _ (endw_lt _ _ _ (by omega) (bits_left (this ▸ hbo)))
  rw [hend] at hm
  have := Nat.div_add_mod (endw (9 * 2 ^ K) (rho K) (wW K r k e k' e')) (2 ^ K)
  rw [hc8, hm] at this
  unfold rho at this ⊢
  have : 1 ≤ 2 ^ K := Nat.one_le_two_pow
  omega

section Euler

variable (K : ℕ) (ε : List ℕ)

theorem eps_split (hεb : bits ε) (hεc : cnt (2 * (9 * 2 ^ K)) (walk (9 * 2 ^ K) (rho K) ε) = 1)
    (u : ℕ) (hu : u < 9 * 2 ^ K) :
    ∃ ε1 ε2, ε = ε1 ++ 0 :: ε2 ∧ endw (9 * 2 ^ K) (rho K) ε1 = u := by
  have h := congrFun hεc ⟨u, by omega⟩
  simp only [cnt, Pi.one_apply] at h
  have hm : u ∈ walk (9 * 2 ^ K) (rho K) ε := List.count_pos_iff.1 (by omega)
  obtain ⟨l1, e, l2, hl, hR⟩ := (mem_walk _ _ _ _).1 hm
  have he : e < 2 := hεb e (by rw [hl]; simp)
  have : e = 0 := by
    rcases (show e = 0 ∨ e = 1 by omega) with h | h
    · exact h
    · subst h; omega
  subst this
  exact ⟨l1, l2, hl, by omega⟩

theorem eps_len (hεb : bits ε) (hεc : cnt (2 * (9 * 2 ^ K)) (walk (9 * 2 ^ K) (rho K) ε) = 1) :
    ε.length = 2 * (9 * 2 ^ K) := by
  have := sum_cnt_walk (9 * 2 ^ K) (rho K) ε (rho_lt K) hεb
  rw [hεc] at this
  have h2 : (∑ R : Fin (2 * (9 * 2 ^ K)), (1 : Fin (2 * (9 * 2 ^ K)) → ℤ) R) =
      ((2 * (9 * 2 ^ K) : ℕ) : ℤ) := by simp
  rw [h2] at this
  exact_mod_cast this.symm

theorem eps_bits01 (hεb : bits ε) (hεc : cnt (2 * (9 * 2 ^ K)) (walk (9 * 2 ^ K) (rho K) ε) = 1) :
    0 ∈ ε ∧ 1 ∈ ε := by
  constructor
  · obtain ⟨ε1, ε2, h, _⟩ := eps_split K ε hεb hεc (rho K) (rho_lt K)
    rw [h]; simp
  · have h := congrFun hεc ⟨rho K + 9 * 2 ^ K, by have := rho_lt K; omega⟩
    simp only [cnt, Pi.one_apply] at h
    have hm : rho K + 9 * 2 ^ K ∈ walk (9 * 2 ^ K) (rho K) ε := List.count_pos_iff.1 (by omega)
    obtain ⟨l1, e, l2, hl, hR⟩ := (mem_walk _ _ _ _).1 hm
    have he : e < 2 := hεb e (by rw [hl]; simp)
    have h1 := endw_lt (9 * 2 ^ K) (rho K) l1 (rho_lt K) (fun x hx => hεb x (by rw [hl]; simp [hx]))
    have : e = 1 := by
      rcases (show e = 0 ∨ e = 1 by omega) with h | h
      · subst h; have := rho_lt K; omega
      · exact h
    subst this
    rw [hl]; simp

theorem eps_out01 (hK : 1 ≤ K) (hεb : bits ε)
    (hεc : cnt (2 * (9 * 2 ^ K)) (walk (9 * 2 ^ K) (rho K) ε) = 1) :
    0 ∈ outbits (2 ^ K) (rho K) ε ∧ 1 ∈ outbits (2 ^ K) (rho K) ε := by
  have hp : 0 < 2 ^ K := by positivity
  have hwo := walk_out (2 ^ K) (rho K) ε hp
  have hob := outbits_bits (2 ^ K) (rho K) ε
  have key : ∀ R, R < 2 * (9 * 2 ^ K) → R % (2 * 2 ^ K) ∈
      walk (2 ^ K) (rho K % 2 ^ K) (outbits (2 ^ K) (rho K) ε) := by
    intro R hR
    have h := congrFun hεc ⟨R, hR⟩
    simp only [cnt, Pi.one_apply] at h
    have hm : R ∈ walk (9 * 2 ^ K) (rho K) ε := List.count_pos_iff.1 (by omega)
    rw [← hwo]
    exact List.mem_map.2 ⟨R, hm, rfl⟩
  have hY : rho K % 2 ^ K < 2 ^ K := Nat.mod_lt _ hp
  constructor
  · have hm := key 0 (by positivity)
    rw [Nat.zero_mod] at hm
    obtain ⟨l1, f, l2, hl, hR⟩ := (mem_walk _ _ _ _).1 hm
    have hf : f < 2 := hob f (by rw [hl]; simp)
    have : f = 0 := by
      rcases (show f = 0 ∨ f = 1 by omega) with h | h
      · exact h
      · subst h; omega
    subst this; rw [hl]; simp
  · have hm := key (2 ^ K) (by omega)
    rw [Nat.mod_eq_of_lt (show 2 ^ K < 2 * 2 ^ K by omega)] at hm
    obtain ⟨l1, f, l2, hl, hR⟩ := (mem_walk _ _ _ _).1 hm
    have hf : f < 2 := hob f (by rw [hl]; simp)
    have h1 := endw_lt (2 ^ K) _ l1 hY (fun x hx => hob x (by rw [hl]; simp [hx]))
    have : f = 1 := by
      rcases (show f = 0 ∨ f = 1 by omega) with h | h
      · subst h; omega
      · exact h
    subst this; rw [hl]; simp

open Classical in
/-- The decorated circuit: the cycle `c` at `u` inserted into `ε`. -/
noncomputable def dec (x : ℕ × List ℕ) : List ℕ :=
  if h : ∃ ε1 ε2, ε = ε1 ++ 0 :: ε2 ∧ endw (9 * 2 ^ K) (rho K) ε1 = x.1 then
    Classical.choose h ++ (x.2 ++ (0 :: Classical.choose (Classical.choose_spec h)))
  else ε

theorem dec_facts (hK : 1 ≤ K) (hεb : bits ε) (hεe : endw (9 * 2 ^ K) (rho K) ε = rho K)
    (hεc : cnt (2 * (9 * 2 ^ K)) (walk (9 * 2 ^ K) (rho K) ε) = 1) (x : ℕ × List ℕ)
    (hx : IsCyc (9 * 2 ^ K) x) :
    bits (dec K ε x) ∧ endw (9 * 2 ^ K) (rho K) (dec K ε x) = rho K ∧
    cnt (2 * (9 * 2 ^ K)) (walk (9 * 2 ^ K) (rho K) (dec K ε x)) =
      1 + cnt (2 * (9 * 2 ^ K)) (walk (9 * 2 ^ K) x.1 x.2) ∧
    (dec K ε x).length ≤ 27 * 2 ^ K ∧
    (0 ∈ dec K ε x ∧ 1 ∈ dec K ε x) ∧
    (0 ∈ outbits (2 ^ K) (rho K) (dec K ε x) ∧ 1 ∈ outbits (2 ^ K) (rho K) (dec K ε x)) := by
  obtain ⟨hu, hcb, hcl, hce⟩ := hx
  have hex := eps_split K ε hεb hεc x.1 hu
  have hd : dec K ε x = Classical.choose hex ++ (x.2 ++ (0 :: Classical.choose
      (Classical.choose_spec hex))) := by
    simp only [dec, dif_pos hex]
  obtain ⟨hsp, hse⟩ := Classical.choose_spec (Classical.choose_spec hex)
  set ε1 := Classical.choose hex
  set ε2 := Classical.choose (Classical.choose_spec hex)
  rw [hd]
  have hb1 : bits ε1 := bits_left (hsp ▸ hεb)
  have hb2 : bits (0 :: ε2) := bits_right (hsp ▸ hεb)
  have hend2 : endw (9 * 2 ^ K) x.1 (0 :: ε2) = rho K := by
    rw [← hse, ← endw_append, ← hsp, hεe]
  have hlen := eps_len K ε hεb hεc
  have h01 := eps_bits01 K ε hεb hεc
  have ho01 := eps_out01 K ε hK hεb hεc
  rw [hsp] at h01 ho01 hlen
  rw [outbits_append, hse] at ho01
  refine ⟨bits_append hb1 (bits_append hcb hb2), ?_, ?_, ?_, ?_, ?_⟩
  · rw [endw_append, hse, endw_append, hce, hend2]
  · rw [walk_append, hse, walk_append, hce, cnt_append, cnt_append]
    have : cnt (2 * (9 * 2 ^ K)) (walk (9 * 2 ^ K) (rho K) ε) =
        cnt (2 * (9 * 2 ^ K)) (walk (9 * 2 ^ K) (rho K) ε1) +
          cnt (2 * (9 * 2 ^ K)) (walk (9 * 2 ^ K) x.1 (0 :: ε2)) := by
      rw [hsp, walk_append, hse, cnt_append]
    rw [← hεc, this]; abel
  · simp only [List.length_append, List.length_cons] at hlen ⊢
    omega
  · constructor
    · rcases List.mem_append.1 h01.1 with h | h
      · exact List.mem_append_left _ h
      · exact List.mem_append_right _ (List.mem_append_right _ h)
    · rcases List.mem_append.1 h01.2 with h | h
      · exact List.mem_append_left _ h
      · exact List.mem_append_right _ (List.mem_append_right _ h)
  · rw [outbits_append, hse, outbits_append, hce]
    constructor
    · rcases List.mem_append.1 ho01.1 with h | h
      · exact List.mem_append_left _ h
      · exact List.mem_append_right _ (List.mem_append_right _ h)
    · rcases List.mem_append.1 ho01.2 with h | h
      · exact List.mem_append_left _ h
      · exact List.mem_append_right _ (List.mem_append_right _ h)

end Euler

end Collatz.L960

namespace Collatz.L960

open L959 (RB RBa inf_head inf_app_left)

theorem RBa_tail {b K a : ℕ} {v : List ℕ} (h : a + v.length ≤ K) : RBa b K a v := by
  unfold L959.RBa; exact L959.RB_len (by simpa using h)

theorem infix_n (K S r k e k' e' : ℕ) (T : List ℕ) :
    List.replicate r 1 <:+: [1,1,0] ++ (List.replicate (S - 3) 1 ++ (wW K r k e k' e' ++ T)) ∧
    List.replicate r 0 <:+: [1,1,0] ++ (List.replicate (S - 3) 1 ++ (wW K r k e k' e' ++ T)) := by
  unfold wW Qw
  simp only [List.append_assoc, List.cons_append]
  constructor
  · (repeat (first | exact inf_head _ _ | refine inf_app_left ?_ _ | refine List.infix_cons ?_))
  · (repeat (first | exact inf_head _ _ | refine inf_app_left ?_ _ | refine List.infix_cons ?_))

theorem infix_y (K S r e e' : ℕ) (T : List ℕ) :
    List.replicate r 1 <:+: [1,1,0] ++ (List.replicate (S - 6) 1 ++ (oW K r e e' ++ T)) ∧
    List.replicate r 0 <:+: [1,1,0] ++ (List.replicate (S - 6) 1 ++ (oW K r e e' ++ T)) := by
  unfold oW Mc
  simp only [List.append_assoc, List.cons_append]
  constructor
  · (repeat (first | exact inf_head _ _ | refine inf_app_left ?_ _ | refine List.infix_cons ?_))
  · (repeat (first | exact inf_head _ _ | refine inf_app_left ?_ _ | refine List.infix_cons ?_))

end Collatz.L960

namespace Collatz.L960

open L959 (RB RBa)

/-- The blocks of one leg and their walk data. -/
theorem blocks_facts (K : ℕ) (hK : 1 ≤ K) (ε : List ℕ) (hεb : bits ε)
    (hεe : endw (9 * 2 ^ K) (rho K) ε = rho K)
    (hεc : cnt (2 * (9 * 2 ^ K)) (walk (9 * 2 ^ K) (rho K) ε) = 1)
    (cs : List (ℕ × List ℕ)) (hcs : ∀ x ∈ cs, IsCyc (9 * 2 ^ K) x) (t n : ℕ) :
    let bs := List.replicate t ε ++ (cs.map (dec K ε) ++ List.replicate n ε)
    (∀ p ∈ bs, bits p ∧ endw (9 * 2 ^ K) (rho K) p = rho K ∧ p.length ≤ 27 * 2 ^ K ∧
      (0 ∈ p ∧ 1 ∈ p) ∧ (0 ∈ outbits (2 ^ K) (rho K) p ∧ 1 ∈ outbits (2 ^ K) (rho K) p)) ∧
    cnt (2 * (9 * 2 ^ K)) (walk (9 * 2 ^ K) (rho K) bs.flatten) =
      ((t + n + cs.length : ℕ) : ℤ) • (1 : Fin (2 * (9 * 2 ^ K)) → ℤ) +
        (cs.map (fun x => cnt (2 * (9 * 2 ^ K)) (walk (9 * 2 ^ K) x.1 x.2))).sum := by
  intro bs
  have hεl := eps_len K ε hεb hεc
  have hε01 := eps_bits01 K ε hεb hεc
  have hεo := eps_out01 K ε hK hεb hεc
  have hεp : bits ε ∧ endw (9 * 2 ^ K) (rho K) ε = rho K ∧ ε.length ≤ 27 * 2 ^ K ∧
      (0 ∈ ε ∧ 1 ∈ ε) ∧ (0 ∈ outbits (2 ^ K) (rho K) ε ∧ 1 ∈ outbits (2 ^ K) (rho K) ε) :=
    ⟨hεb, hεe, by omega, hε01, hεo⟩
  have hall : ∀ p ∈ bs, bits p ∧ endw (9 * 2 ^ K) (rho K) p = rho K ∧ p.length ≤ 27 * 2 ^ K ∧
      (0 ∈ p ∧ 1 ∈ p) ∧ (0 ∈ outbits (2 ^ K) (rho K) p ∧ 1 ∈ outbits (2 ^ K) (rho K) p) := by
    intro p hp
    simp only [bs, List.mem_append, List.mem_replicate, List.mem_map] at hp
    rcases hp with ⟨_, rfl⟩ | ⟨x, hx, rfl⟩ | ⟨_, rfl⟩
    · exact hεp
    · obtain ⟨a1, a2, -, a4, a5, a6⟩ := dec_facts K ε hK hεb hεe hεc x (hcs x hx)
      exact ⟨a1, a2, a4, a5, a6⟩
    · exact hεp
  refine ⟨hall, ?_⟩
  obtain ⟨-, hw, -⟩ := flat_closed (9 * 2 ^ K) (rho K) (2 ^ K) bs (fun p hp => (hall p hp).2.1)
  rw [hw, cnt_flat, List.map_map]
  simp only [bs, List.map_append, List.sum_append, List.map_replicate, List.sum_replicate,
    List.map_map]
  have hd : (cs.map ((cnt (2 * (9 * 2 ^ K))) ∘ walk (9 * 2 ^ K) (rho K) ∘ dec K ε)) =
      cs.map (fun x => 1 + cnt (2 * (9 * 2 ^ K)) (walk (9 * 2 ^ K) x.1 x.2)) := by
    apply List.map_congr_left
    intro x hx
    exact (dec_facts K ε hK hεb hεe hεc x (hcs x hx)).2.2.1
  simp only [Function.comp_def] at hd ⊢
  rw [hd, List.sum_map_add, List.map_const', List.sum_replicate, hεc]
  push_cast
  simp only [add_smul, natCast_zsmul]
  abel

end Collatz.L960

namespace Collatz.L960

open L959 (RB RBa)

theorem push_lin (K : ℕ) (g : Fin (2 * (9 * 2 ^ K)) → Fin (2 * 2 ^ K))
    (hg : L957.push g 1 = pv (2 ^ K)) (a h : Fin (2 * (9 * 2 ^ K)) → ℤ) (n : ℕ) :
    L957.push g (a + (n : ℤ) • 1 + h) = L957.push g a + (n : ℤ) • pv (2 ^ K) + L957.push g h := by
  rw [map_add, map_add, map_zsmul, hg]

/-- The pumped family of actual segments. -/
theorem family (K s : ℕ) (hK : 1 ≤ K) (hs : 1 ≤ s) :
    ∃ r m : ℕ, ∃ nn yy : Fin (m + 1) → ℕ → ℕ, ∃ b : Fin (m + 1) → ℤ,
      0 < ∑ i, b i ∧
      (∀ i (t : ℕ),
        0 < nn i t ∧ nn i t % 2 = 1 ∧ collatzT (nn i t) % 2 = 1 ∧
        collatzT (collatzT (nn i t)) % 2 = 0 ∧ yy i t = collatzT^[3] (nn i t) ∧
        L959.zRun (nn i t) = r ∧ L959.oRun (nn i t) = r ∧
        L959.zRun (yy i t) = r ∧ L959.oRun (yy i t) = r ∧
        (nn i t : ℤ) ≡ -5 [ZMOD 2 ^ s] ∧ (yy i t : ℤ) ≡ -5 [ZMOD 2 ^ s]) ∧
      (∀ i (t t' : ℕ), (t' : ℤ) = t + b i → profile K (yy i t) = profile K (nn (i + 1) t')) ∧
      (∀ i (t q c : ℕ), q < 2 ^ K → c < 2 →
        (profile K (nn i (t + 1))).2.1 (q, c) = (profile K (nn i t)).2.1 (q, c) + 9 ∧
        (profile K (yy i (t + 1))).2.1 (q, c) = (profile K (yy i t)).2.1 (q, c) + 9) := by
  classical
  obtain ⟨h1, hin1, hout1, hsc, -⟩ := one_facts K hK
  have hN : 0 < 9 * 2 ^ K := by positivity
  have hp : 0 < 2 ^ K := by positivity
  have hKM : K < 2 ^ K := Nat.lt_two_pow_self
  obtain ⟨ε, hεb, hεe, hεc⟩ := euler (9 * 2 ^ K) hN h1 hsc (rho K) (rho_lt K)
  -- the terminal paths
  have hpath : ∀ X, QQ K X → ∃ γ, bits γ ∧ endw (9 * 2 ^ K) (rho K) γ = 9 * X + 8 := by
    intro X hX
    have hz : 9 * X + 8 < 9 * 2 ^ K := by have := hX.2; omega
    exact path_of_rtg _ ⟨rho K, rho_lt K⟩ ⟨9 * X + 8, hz⟩ (hsc _ _)
  let γ : ℕ → List ℕ := fun X => if h : QQ K X then Classical.choose (hpath X h) else []
  have hγ : ∀ X, QQ K X → bits (γ X) ∧ endw (9 * 2 ^ K) (rho K) (γ X) = 9 * X + 8 := by
    intro X hX; simp only [γ, dif_pos hX]; exact Classical.choose_spec (hpath X hX)
  let Γ := ∑ X ∈ Finset.range (2 ^ K), (γ X).length
  have hΓ : ∀ X, QQ K X → (γ X).length ≤ Γ := fun X hX =>
    Finset.single_le_sum (f := fun X => (γ X).length) (fun _ _ => Nat.zero_le _)
      (Finset.mem_range.2 hX.2)
  -- the parameters
  let r := K + s + 7 + 54 * 2 ^ K + Γ + 16
  have hk : r = 6 * (r / 6) + r % 6 := (Nat.div_add_mod r 6).symm
  have he : r % 6 < 6 := Nat.mod_lt _ (by norm_num)
  have hk' : r - 3 = 6 * ((r - 3) / 6) + (r - 3) % 6 := (Nat.div_add_mod (r - 3) 6).symm
  have he' : (r - 3) % 6 < 6 := Nat.mod_lt _ (by norm_num)
  let W := wW K r (r / 6) (r % 6) ((r - 3) / 6) ((r - 3) % 6)
  obtain ⟨hWb, hWe, hWo⟩ := W_facts K r (r / 6) (r % 6) ((r - 3) / 6) ((r - 3) % 6) hK
    (by omega) hk he hk' he'
  have hWγ : ∀ X, QQ K X → bits (W ++ γ X) ∧ endw (9 * 2 ^ K) (rho K) (W ++ γ X) = 9 * X + 8 := by
    intro X hX
    refine ⟨bits_append hWb (hγ X hX).1, ?_⟩
    rw [endw_append, hWe, (hγ X hX).2]
  -- profile vectors
  let Vn : List ℕ → Fin (2 * 2 ^ K) → ℤ := fun ib =>
    cnt (2 * 2 ^ K) (walk (2 ^ K) (rev K 1) ([1,0] ++ (List.replicate (K + s + 7 - 3) 1 ++ ib)))
  let Vy : ℕ → List ℕ → Fin (2 * 2 ^ K) → ℤ := fun X ib =>
    cnt (2 * 2 ^ K) (walk (2 ^ K) (rev K 1) ([1,0] ++ (List.replicate (K + s + 7 - 6) 1 ++
      (outbits (2 ^ K) (rho K) ib ++ fl K X))))
  let δ : ℕ → Fin (2 * 2 ^ K) → ℤ := fun X => Vy X (W ++ γ X) - Vn (W ++ γ (phi K X))
  have hδ : ∀ X, QQ K X → δ X ∈ L957.circ (2 ^ K) := by
    intro X hX
    have hφ := QQ_phi K X hK hX
    obtain ⟨-, -, -, hey, -, hby⟩ := leg_prof K s hK (W ++ γ X) X hX (hWγ X hX).1 (hWγ X hX).2
    obtain ⟨-, -, hen, -, hbn, -⟩ := leg_prof K s hK (W ++ γ (phi K X)) (phi K X) hφ
      (hWγ _ hφ).1 (hWγ _ hφ).2
    exact walk_diff_circ (2 ^ K) (rev K 1) _ _ (rev_lt K 1) hby hbn (by rw [hey, hen])
  have hQ0 : QQ K (2 ^ K - 1) := by
    have := pow_even K hK; constructor <;> omega
  obtain ⟨m, X, hh, kk, hQX, hXs, hhc, hrel⟩ := flow_cycle K hK (QQ K) (phi K)
    (fun X hX => QQ_phi K X hK hX) (fun X hX => hX.2) (2 ^ K - 1) hQ0 δ hδ
  -- positive parts and their cycles
  let c : Fin (m + 1) → ℕ := fun i => (∑ R, |hh i R|).toNat
  have hcpos : ∀ i R, 0 ≤ hh i R + (c i : ℤ) := by
    intro i R
    have h2 : |hh i R| ≤ ∑ R, |hh i R| :=
      Finset.single_le_sum (f := fun R => |hh i R|) (fun _ _ => abs_nonneg _) (Finset.mem_univ R)
    have h3 : (∑ R, |hh i R|) ≤ (c i : ℤ) := Int.self_le_toNat _
    have := neg_abs_le (hh i R)
    linarith
  have hdec : ∀ i, ∃ cs : List (ℕ × List ℕ), (∀ x ∈ cs, IsCyc (9 * 2 ^ K) x) ∧
      (cs.map (fun x => cnt (2 * (9 * 2 ^ K)) (walk (9 * 2 ^ K) x.1 x.2))).sum =
        hh i + (c i : ℤ) • 1 := by
    intro i
    exact decomp _ hN _ _ (Int.self_le_toNat _) (add_mem (hhc i) (zsmul_mem h1 _))
      (fun R => by simp only [Pi.add_apply, Pi.smul_apply, Pi.one_apply, smul_eq_mul, mul_one];
                   exact hcpos i R)
  choose cs hcs hcsum using hdec
  let Nb := ∑ i, (c i + (cs i).length) + 1
  have hNb : ∀ i, c i + (cs i).length < Nb := by
    intro i
    have := Finset.single_le_sum (f := fun i => c i + (cs i).length) (fun _ _ => Nat.zero_le _)
      (Finset.mem_univ i)
    omega
  let bl : Fin (m + 1) → ℕ → List (List ℕ) := fun i t =>
    List.replicate t ε ++ ((cs i).map (dec K ε) ++ List.replicate (Nb - c i - (cs i).length) ε)
  let ib : Fin (m + 1) → ℕ → List ℕ := fun i t => W ++ ((bl i t).flatten ++ γ (X i))
  have hbl : ∀ i t, (∀ p ∈ bl i t, bits p ∧ endw (9 * 2 ^ K) (rho K) p = rho K ∧
      p.length ≤ 27 * 2 ^ K ∧ (0 ∈ p ∧ 1 ∈ p) ∧
      (0 ∈ outbits (2 ^ K) (rho K) p ∧ 1 ∈ outbits (2 ^ K) (rho K) p)) ∧
      cnt (2 * (9 * 2 ^ K)) (walk (9 * 2 ^ K) (rho K) (bl i t).flatten) =
        ((t + Nb : ℕ) : ℤ) • (1 : Fin (2 * (9 * 2 ^ K)) → ℤ) + hh i := by
    intro i t
    obtain ⟨a1, a2⟩ := blocks_facts K hK ε hεb hεe hεc (cs i) (hcs i) t (Nb - c i - (cs i).length)
    refine ⟨a1, ?_⟩
    rw [a2, hcsum i]
    have := hNb i
    have e1 : ((t + (Nb - c i - (cs i).length) + (cs i).length : ℕ) : ℤ) + c i = (t + Nb : ℕ) := by
      push_cast [Nat.sub_sub, Nat.cast_sub (show c i + (cs i).length ≤ Nb by omega)]
      ring
    rw [← e1, add_smul]
    abel
  have hflat : ∀ i t, endw (9 * 2 ^ K) (rho K) (bl i t).flatten = rho K ∧
      outbits (2 ^ K) (rho K) (bl i t).flatten = ((bl i t).map (outbits (2 ^ K) (rho K))).flatten ∧
      bits (bl i t).flatten := by
    intro i t
    obtain ⟨a1, -, a3⟩ := flat_closed (9 * 2 ^ K) (rho K) (2 ^ K) (bl i t)
      (fun p hp => ((hbl i t).1 p hp).2.1)
    refine ⟨a1, a3 rfl, ?_⟩
    intro x hx
    obtain ⟨p, hp, hxp⟩ := List.mem_flatten.1 hx
    exact ((hbl i t).1 p hp).1 x hxp
  have hib : ∀ i t, bits (ib i t) ∧ ib i t ≠ [] ∧
      endw (9 * 2 ^ K) (rho K) (ib i t) = 9 * X i + 8 ∧
      cnt (2 * (9 * 2 ^ K)) (walk (9 * 2 ^ K) (rho K) (ib i t)) =
        cnt (2 * (9 * 2 ^ K)) (walk (9 * 2 ^ K) (rho K) (W ++ γ (X i))) +
          ((t + Nb : ℕ) : ℤ) • (1 : Fin (2 * (9 * 2 ^ K)) → ℤ) + hh i := by
    intro i t
    obtain ⟨f1, -, f3⟩ := hflat i t
    have hγi := hγ (X i) (hQX i)
    refine ⟨bits_append hWb (bits_append f3 hγi.1), by simp [ib, W, wW], ?_, ?_⟩
    · rw [endw_append, hWe, endw_append, f1, hγi.2]
    · rw [walk_append, hWe, walk_append, f1, walk_append, hWe, cnt_append, cnt_append, cnt_append,
        (hbl i t).2]
      abel
  -- the segments
  have hseg : ∀ i t, Nat.digits 2 (val ([1,1,0] ++ (List.replicate (K + s + 7 - 3) 1 ++ ib i t))) =
        [1,1,0] ++ (List.replicate (K + s + 7 - 3) 1 ++ ib i t) ∧
      Nat.digits 2 (val ([1,1,0] ++ (List.replicate (K + s + 7 - 6) 1 ++
        (outbits (2 ^ K) (rho K) (ib i t) ++ fl K (X i))))) =
        [1,1,0] ++ (List.replicate (K + s + 7 - 6) 1 ++ (outbits (2 ^ K) (rho K) (ib i t) ++ fl K (X i))) ∧
      ∃ q, val ([1,1,0] ++ (List.replicate (K + s + 7 - 3) 1 ++ ib i t)) = 8 * q + 3 ∧
        val ([1,1,0] ++ (List.replicate (K + s + 7 - 6) 1 ++
          (outbits (2 ^ K) (rho K) (ib i t) ++ fl K (X i)))) = 9 * q + 4 ∧
        q + 1 = 2 ^ (K + s + 7 - 3) * (val (ib i t) + 1) := fun i t =>
    leg_val K s hK (ib i t) (X i) (hQX i) (hib i t).1 (hib i t).2.1 (hib i t).2.2.1
  have hprof : ∀ (i : Fin (m + 1)) (l : List ℕ), bits l →
      endw (9 * 2 ^ K) (rho K) l = 9 * X i + 8 →
      Vn l = cnt (2 * 2 ^ K) (walk (2 ^ K) (rev K 1) ([1,0] ++ List.replicate (K + s + 7 - 3) 1)) +
        L957.push (L957.inEdge 9 (2 ^ K)) (cnt (2 * (9 * 2 ^ K)) (walk (9 * 2 ^ K) (rho K) l)) ∧
      Vy (X i) l = cnt (2 * 2 ^ K) (walk (2 ^ K) (rev K 1) ([1,0] ++ List.replicate (K + s + 7 - 6) 1)) +
        L957.push (L957.outEdge 9 (2 ^ K)) (cnt (2 * (9 * 2 ^ K)) (walk (9 * 2 ^ K) (rho K) l)) +
        cnt (2 * 2 ^ K) (walk (2 ^ K) ((9 * X i + 8) % 2 ^ K) (fl K (X i))) ∧
      endw (2 ^ K) (rev K 1) ([1,0] ++ (List.replicate (K + s + 7 - 3) 1 ++ l)) = X i ∧
      endw (2 ^ K) (rev K 1) ([1,0] ++ (List.replicate (K + s + 7 - 6) 1 ++
        (outbits (2 ^ K) (rho K) l ++ fl K (X i)))) = phi K (X i) ∧
      bits ([1,0] ++ (List.replicate (K + s + 7 - 3) 1 ++ l)) ∧
      bits ([1,0] ++ (List.replicate (K + s + 7 - 6) 1 ++ (outbits (2 ^ K) (rho K) l ++ fl K (X i)))) :=
    fun i l hl hle => leg_prof K s hK l (X i) (hQX i) hl hle
  -- vectors of the legs
  have hVn : ∀ i t, Vn (ib i t) = Vn (W ++ γ (X i)) + ((t + Nb : ℕ) : ℤ) • pv (2 ^ K) +
      L957.push (L957.inEdge 9 (2 ^ K)) (hh i) := by
    intro i t
    rw [(hprof i _ (hib i t).1 (hib i t).2.2.1).1, (hprof i _ (hWγ _ (hQX i)).1 (hWγ _ (hQX i)).2).1,
      (hib i t).2.2.2, push_lin K _ hin1]
    abel
  have hVy : ∀ i t, Vy (X i) (ib i t) = Vy (X i) (W ++ γ (X i)) + ((t + Nb : ℕ) : ℤ) • pv (2 ^ K) +
      L957.push (L957.outEdge 9 (2 ^ K)) (hh i) := by
    intro i t
    rw [(hprof i _ (hib i t).1 (hib i t).2.2.1).2.1,
      (hprof i _ (hWγ _ (hQX i)).1 (hWγ _ (hQX i)).2).2.1, (hib i t).2.2.2, push_lin K _ hout1]
    abel
  have hout : ∀ i t, outbits (2 ^ K) (rho K) (ib i t) = oW K r (r % 6) ((r - 3) % 6) ++
      (((bl i t).map (outbits (2 ^ K) (rho K))).flatten ++ outbits (2 ^ K) (rho K) (γ (X i))) := by
    intro i t
    rw [outbits_append, hWe, hWo, outbits_append, (hflat i t).1, (hflat i t).2.1]
  have hB : 2 * (27 * 2 ^ K) ≤ r := by omega
  have hflen : ∀ i, (fl K (X i)).length ≤ 4 := by
    intro i; rw [fl_len K _ hK (hQX i)]; split_ifs <;> norm_num
  refine ⟨r, m, fun i t => val ([1,1,0] ++ (List.replicate (K + s + 7 - 3) 1 ++ ib i t)),
    fun i t => val ([1,1,0] ++ (List.replicate (K + s + 7 - 6) 1 ++
      (outbits (2 ^ K) (rho K) (ib i t) ++ fl K (X i)))), kk, ?_, ?_, ?_, ?_⟩
  · -- the net offset is positive
    have htot : ∀ v l, v < 2 ^ K → bits l → (∑ I, cnt (2 * 2 ^ K) (walk (2 ^ K) v l) I) = l.length :=
      fun v l hv hl => sum_cnt_walk (2 ^ K) v l hv hl
    have hsum : ∀ i, (∑ R, hh (i + 1) R) = (∑ R, hh i R) + (∑ I, δ (X i) I) -
        kk i * (18 * 2 ^ K) := by
      intro i
      have := congrArg (fun v => ∑ I, v I) (hrel i)
      simp only [L957.sum_push, Pi.sub_apply, Pi.add_apply, Finset.sum_sub_distrib,
        Finset.sum_add_distrib, Pi.smul_apply, smul_eq_mul, pv, Finset.sum_const,
        Finset.card_univ, Fintype.card_fin, nsmul_eq_mul] at this
      rw [this]; push_cast; ring
    have hδsum : ∀ i, (∑ I, δ (X i) I) = ((γ (X i)).length : ℤ) - (γ (X (i + 1))).length +
        ((fl K (X i)).length - 3) := by
      intro i
      have hφ := QQ_phi K (X i) hK (hQX i)
      obtain ⟨-, -, -, -, -, hby⟩ := hprof i _ (hWγ _ (hQX i)).1 (hWγ _ (hQX i)).2
      have hbn : bits ([1,0] ++ (List.replicate (K + s + 7 - 3) 1 ++ (W ++ γ (phi K (X i))))) :=
        bits_append (by intro x hx; simp at hx; omega) (bits_append (bits_rep (by norm_num))
          (hWγ _ hφ).1)
      simp only [δ, Vy, Vn, Pi.sub_apply, Finset.sum_sub_distrib]
      rw [htot _ _ (rev_lt K 1) hby, htot _ _ (rev_lt K 1) hbn, hXs i]
      simp only [List.length_append, List.length_replicate, List.length_cons, List.length_nil,
        outbits_length]
      push_cast
      ring_nf
    have hrot1 := sum_rot (fun i => ∑ R, hh i R)
    have hrot2 := sum_rot (fun i => ((γ (X i)).length : ℤ))
    have hmain : (∑ i, kk i) * (18 * 2 ^ K) = ∑ i, (((fl K (X i)).length : ℤ) - 3) := by
      have h := Finset.sum_congr rfl (fun i (_ : i ∈ Finset.univ) => hsum i)
      simp only [hδsum, Finset.sum_sub_distrib, Finset.sum_add_distrib] at h
      rw [Finset.sum_mul, Finset.sum_sub_distrib]
      linarith only [h, hrot1, hrot2]
    obtain ⟨i0, hi0⟩ := exists_gain m X (phi K) (fun x => ¬ (9 * x + 8 < 8 * 2 ^ K)) hXs
      (fun x hx => phi_gt K x (by simpa using hx))
    have hg0 : ∀ i, (0 : ℤ) ≤ ((fl K (X i)).length : ℤ) - 3 := by
      intro i; rw [fl_len K _ hK (hQX i)]; split_ifs <;> norm_num
    have hg1 : ((fl K (X i0)).length : ℤ) - 3 = 1 := by
      rw [fl_len K _ hK (hQX i0), if_neg hi0]; norm_num
    have hge : (1 : ℤ) ≤ ∑ i, (((fl K (X i)).length : ℤ) - 3) := by
      rw [← hg1]
      exact Finset.single_le_sum (f := fun i => ((fl K (X i)).length : ℤ) - 3)
        (fun i _ => hg0 i) (Finset.mem_univ i0)
    by_contra hcon
    have hle : (∑ i, kk i) ≤ 0 := by omega
    have : (∑ i, kk i) * (18 * 2 ^ K) ≤ 0 :=
      mul_nonpos_of_nonpos_of_nonneg hle (by positivity)
    linarith
  · -- the actual segments
    intro i t
    beta_reduce
    obtain ⟨hdn, hdy, q, hnq, hyq, hq⟩ := hseg i t
    have hT1 : collatzT (8 * q + 3) = 12 * q + 5 := by rw [collatzT_of_odd (by omega)]; omega
    have hT2 : collatzT (12 * q + 5) = 18 * q + 8 := by rw [collatzT_of_odd (by omega)]; omega
    have hT3 : collatzT (18 * q + 8) = 9 * q + 4 := by rw [collatzT_of_even (by omega)]; omega
    have hγl := hΓ (X i) (hQX i)
    have hblk := (hbl i t).1
    have hTn1 : RBa 1 r (K + 4) ((bl i t).flatten ++ γ (X i)) :=
      RBa_blocks (b := 1) 0 (by decide) hB (RBa_tail (by omega)) (bl i t)
        (fun x hx => ⟨(hblk x hx).2.2.2.1.1, (hblk x hx).2.2.1⟩) (K + 4) (by omega)
    have hTn0 : RBa 0 r 0 ((bl i t).flatten ++ γ (X i)) :=
      RBa_blocks (b := 0) 1 (by decide) hB (RBa_tail (by omega)) (bl i t)
        (fun x hx => ⟨(hblk x hx).2.2.2.1.2, (hblk x hx).2.2.1⟩) 0 (Nat.zero_le _)
    have hob : ∀ x ∈ (bl i t).map (outbits (2 ^ K) (rho K)),
        (0 ∈ x ∧ 1 ∈ x) ∧ x.length ≤ 27 * 2 ^ K := by
      intro x hx
      obtain ⟨p, hp, rfl⟩ := List.mem_map.1 hx
      exact ⟨(hblk p hp).2.2.2.2, by rw [outbits_length]; exact (hblk p hp).2.2.1⟩
    have htl : (outbits (2 ^ K) (rho K) (γ (X i)) ++ fl K (X i)).length ≤ Γ + 4 := by
      rw [List.length_append, outbits_length]; have := hflen i; omega
    have hTy1 : RBa 1 r K (((bl i t).map (outbits (2 ^ K) (rho K))).flatten ++
        (outbits (2 ^ K) (rho K) (γ (X i)) ++ fl K (X i))) :=
      RBa_blocks (b := 1) 0 (by decide) hB (RBa_tail (by omega)) _
        (fun x hx => ⟨(hob x hx).1.1, (hob x hx).2⟩) K (by omega)
    have hTy0 : RBa 0 r 0 (((bl i t).map (outbits (2 ^ K) (rho K))).flatten ++
        (outbits (2 ^ K) (rho K) (γ (X i)) ++ fl K (X i))) :=
      RBa_blocks (b := 0) 1 (by decide) hB (RBa_tail (by omega)) _
        (fun x hx => ⟨(hob x hx).1.2, (hob x hx).2⟩) 0 (Nat.zero_le _)
    have hdy' : Nat.digits 2 (val ([1,1,0] ++ (List.replicate (K + s + 7 - 6) 1 ++
        (outbits (2 ^ K) (rho K) (ib i t) ++ fl K (X i))))) =
        [1,1,0] ++ (List.replicate (K + s + 7 - 6) 1 ++ (oW K r (r % 6) ((r - 3) % 6) ++
          (((bl i t).map (outbits (2 ^ K) (rho K))).flatten ++
            (outbits (2 ^ K) (rho K) (γ (X i)) ++ fl K (X i))))) := by
      rw [hdy, hout]; simp only [List.append_assoc]
    have hn1 := L959.RB_of_RBa (nRB1 (K := K) (S := K + s + 7) (k := r / 6) (k' := (r - 3) / 6)
      (by omega) he he' (by omega) hTn1)
    have hn0 := L959.RB_of_RBa (nRB0 (K := K) (S := K + s + 7) (k := r / 6) (k' := (r - 3) / 6)
      (by omega) he he' (by omega) hTn0)
    have hy1 := L959.RB_of_RBa (yRB1 (K := K) (S := K + s + 7) (e := r % 6) (e' := (r - 3) % 6)
      (by omega) (by omega) (by omega) hTy1)
    have hy0 := L959.RB_of_RBa (yRB0 (K := K) (S := K + s + 7) (by omega) he he' (by omega) hK hTy0)
    obtain ⟨in1, in0⟩ := infix_n K (K + s + 7) r (r / 6) (r % 6) ((r - 3) / 6) ((r - 3) % 6)
      ((bl i t).flatten ++ γ (X i))
    obtain ⟨iy1, iy0⟩ := infix_y K (K + s + 7) r (r % 6) ((r - 3) % 6)
      (((bl i t).map (outbits (2 ^ K) (rho K))).flatten ++
        (outbits (2 ^ K) (rho K) (γ (X i)) ++ fl K (X i)))
    have hdvd : (2 : ℤ) ^ s ∣ (q : ℤ) + 1 := by
      have : (2 : ℕ) ^ s ∣ q + 1 := by
        rw [hq]; exact Dvd.dvd.mul_right (pow_dvd_pow 2 (by omega)) _
      exact_mod_cast this
    refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
    · rw [hnq]; omega
    · rw [hnq]; omega
    · rw [hnq, hT1]; omega
    · rw [hnq, hT1, hT2]; omega
    · rw [hnq, hyq]
      show 9 * q + 4 = collatzT (collatzT (collatzT (8 * q + 3)))
      rw [hT1, hT2, hT3]
    · unfold L959.zRun; rw [hdn]; exact L959.longestRun_eq in0 hn0
    · unfold L959.oRun; rw [hdn]; exact L959.longestRun_eq in1 hn1
    · unfold L959.zRun; rw [hdy']; exact L959.longestRun_eq iy0 hy0
    · unfold L959.oRun; rw [hdy']; exact L959.longestRun_eq iy1 hy1
    · rw [hnq, Int.modEq_iff_dvd]
      have : (-5 : ℤ) - ((8 * q + 3 : ℕ) : ℤ) = -8 * ((q : ℤ) + 1) := by push_cast; ring
      rw [this]; exact Dvd.dvd.mul_left hdvd _
    · rw [hyq, Int.modEq_iff_dvd]
      have : (-5 : ℤ) - ((9 * q + 4 : ℕ) : ℤ) = -9 * ((q : ℤ) + 1) := by push_cast; ring
      rw [this]; exact Dvd.dvd.mul_left hdvd _
  · -- adjacent profiles match
    intro i t t' ht
    beta_reduce
    obtain ⟨-, hdy, -⟩ := hseg i t
    obtain ⟨hdn, -, -⟩ := hseg (i + 1) t'
    rw [profile_eq K _ _ hdy, profile_eq K _ _ hdn]
    have P1 := hprof i _ (hib i t).1 (hib i t).2.2.1
    have P2 := hprof (i + 1) _ (hib (i + 1) t').1 (hib (i + 1) t').2.2.1
    refine profile_ext K hK _ _ P1.2.2.2.2.2 P2.2.2.2.2.1 ?_ ?_
    · show Vy (X i) (ib i t) = Vn (ib (i + 1) t')
      rw [hVy, hVn, hrel i]
      simp only [δ, hXs i]
      funext I
      simp only [Pi.add_apply, Pi.sub_apply, Pi.smul_apply, smul_eq_mul, pv]
      push_cast
      have ht' : (t' : ℤ) = t + kk i := ht
      rw [ht']
      ring
    · rw [hXs i] at P2
      exact P1.2.2.2.1.trans P2.2.2.1.symm
  · -- each unit of the pump adds nine
    intro i t q c hq hc
    beta_reduce
    obtain ⟨hdn, hdy, -⟩ := hseg i t
    obtain ⟨hdn', hdy', -⟩ := hseg i (t + 1)
    rw [profile_eq K _ _ hdn, profile_eq K _ _ hdn', profile_eq K _ _ hdy, profile_eq K _ _ hdy']
    have P1 := hprof i _ (hib i t).1 (hib i t).2.2.1
    have P2 := hprof i _ (hib i (t + 1)).1 (hib i (t + 1)).2.2.1
    have hvn : Vn (ib i (t + 1)) = Vn (ib i t) + pv (2 ^ K) := by
      rw [hVn, hVn]; push_cast; simp only [add_smul, one_smul]; abel
    have hvy : Vy (X i) (ib i (t + 1)) = Vy (X i) (ib i t) + pv (2 ^ K) := by
      rw [hVy, hVy]; push_cast; simp only [add_smul, one_smul]; abel
    constructor
    · show (transitions K 1 _).count (q, c) = (transitions K 1 _).count (q, c) + 9
      have e1 := count_vec K hK _ P2.2.2.2.2.1 (q, c) hq hc
      have e2 := count_vec K hK _ P1.2.2.2.2.1 (q, c) hq hc
      have := congrFun hvn ⟨iota K (q, c), iota_lt K _ hc⟩
      have h3 : ((transitions K 1 ([1,0] ++ (List.replicate (K + s + 7 - 3) 1 ++ ib i (t + 1)))).count
          (q, c) : ℤ) = (transitions K 1 ([1,0] ++ (List.replicate (K + s + 7 - 3) 1 ++
            ib i t))).count (q, c) + 9 := by
        rw [e1, e2]; exact this
      exact_mod_cast h3
    · show (transitions K 1 _).count (q, c) = (transitions K 1 _).count (q, c) + 9
      have e1 := count_vec K hK _ P2.2.2.2.2.2 (q, c) hq hc
      have e2 := count_vec K hK _ P1.2.2.2.2.2 (q, c) hq hc
      have := congrFun hvy ⟨iota K (q, c), iota_lt K _ hc⟩
      have h3 : ((transitions K 1 ([1,0] ++ (List.replicate (K + s + 7 - 6) 1 ++
          (outbits (2 ^ K) (rho K) (ib i (t + 1)) ++ fl K (X i))))).count (q, c) : ℤ) =
          (transitions K 1 ([1,0] ++ (List.replicate (K + s + 7 - 6) 1 ++
            (outbits (2 ^ K) (rho K) (ib i t) ++ fl K (X i))))).count (q, c) + 9 := by
        rw [e1, e2]; exact this
      exact_mod_cast h3

end Collatz.L960

namespace Collatz.L960

theorem claim : statement := by
  intro K s hK hs
  obtain ⟨r, m, nn, yy, b, hb, hseg, hmatch, hgrow⟩ := family K s hK hs
  exact ⟨fun d hd => nonexist K s d hK hd r m nn yy b hb hseg hmatch
    (fun i t q c hq hc => (hgrow i t q c hq hc).1), r, m, nn, yy, b, hb, hseg, hmatch, hgrow⟩

end Collatz.L960
