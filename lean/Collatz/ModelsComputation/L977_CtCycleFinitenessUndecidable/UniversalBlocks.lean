import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.RegisterMachines

/-!
# Structured programs compiled to register machines

Part of the L977 fragment landing, in `namespace Collatz.CtCycleFiniteness`,
not a claim surface. A structured program `Prog` is built from `inc r`,
`dec r` (decrement when positive), sequencing and the loop `loop r p`, which
exits when register `r` is zero and otherwise decrements it and runs `p`.
`Eval p v w` is its terminating big-step semantics. `Prog.code p a e` places
`p` at state `a` with exit state `e`.

Placed inside a register machine, a program's run either terminates through
its exit with a result `w` such that `Eval p v w`, or stays inside the
program's states for ever (`run_spec`); and every terminating evaluation is
reached (`reaches_of_eval`).
-/

namespace Collatz.CtCycleFiniteness

/-- A structured register program. -/
inductive Prog
  /-- Increment a register. -/
  | inc (r : ℕ)
  /-- Decrement a register when it is positive. -/
  | dec (r : ℕ)
  /-- Run `p`, then `q`. -/
  | seq (p q : Prog)
  /-- While register `r` is positive, decrement it and run `p`. -/
  | loop (r : ℕ) (p : Prog)

namespace Prog

/-- The number of instructions of a program. -/
def len : Prog → ℕ
  | inc _ => 1
  | dec _ => 1
  | seq p q => p.len + q.len
  | loop _ p => p.len + 1

/-- The instructions of `p` placed at state `a`, with exit state `e`. -/
def code : Prog → ℕ → ℕ → List RInstr
  | inc r, _, e => [.inc r e]
  | dec r, _, e => [.dec r e e]
  | seq p q, a, e => p.code a (a + p.len) ++ q.code (a + p.len) e
  | loop r p, a, e => .dec r (a + 1) e :: p.code (a + 1) a

lemma length_code (p : Prog) (a e : ℕ) : (p.code a e).length = p.len := by
  induction p generalizing a e with
  | inc r => rfl
  | dec r => rfl
  | seq p q ihp ihq => simp [code, len, ihp, ihq]
  | loop r p ih => simp [code, len, ih]

lemma len_pos (p : Prog) : 0 < p.len := by
  induction p with
  | inc r => simp [len]
  | dec r => simp [len]
  | seq p q ihp ihq => simp only [len]; omega
  | loop r p ih => simp [len]

/-- The instructions of `p` at `a` move only inside `p` or to the exit. -/
lemma into_code (p : Prog) (a e : ℕ) :
    ∀ ι ∈ p.code a e, ∀ q, ι.Into q → (a ≤ q ∧ q < a + p.len) ∨ q = e := by
  induction p generalizing a e with
  | inc r =>
    intro ι hι q hq
    simp only [code, List.mem_singleton] at hι
    subst hι
    exact Or.inr hq.symm
  | dec r =>
    intro ι hι q hq
    simp only [code, List.mem_singleton] at hι
    subst hι
    rcases hq with hq | hq <;> exact Or.inr hq.symm
  | seq p q ihp ihq =>
    intro ι hι t ht
    simp only [code, List.mem_append] at hι
    simp only [len]
    rcases hι with hι | hι
    · rcases ihp a (a + p.len) ι hι t ht with h | h
      · left; omega
      · left; have := len_pos q; omega
    · rcases ihq (a + p.len) e ι hι t ht with h | h
      · left; omega
      · right; exact h
  | loop r p ih =>
    intro ι hι q hq
    simp only [code, List.mem_cons] at hι
    simp only [len]
    rcases hι with rfl | hι
    · rcases hq with hq | hq
      · left; have := len_pos p; omega
      · right; exact hq.symm
    · rcases ih (a + 1) a ι hι q hq with h | h
      · left; omega
      · left; omega

end Prog

open Prog

/-- Terminating big-step semantics of structured programs. -/
inductive Eval : Prog → (ℕ → ℕ) → (ℕ → ℕ) → Prop
  | inc (r : ℕ) (v : ℕ → ℕ) : Eval (.inc r) v (Function.update v r (v r + 1))
  | dec (r : ℕ) (v : ℕ → ℕ) : Eval (.dec r) v (Function.update v r (v r - 1))
  | seq {p q : Prog} {v u w : ℕ → ℕ} : Eval p v u → Eval q u w → Eval (.seq p q) v w
  | loop_zero {r : ℕ} {p : Prog} {v : ℕ → ℕ} : v r = 0 → Eval (.loop r p) v v
  | loop_succ {r : ℕ} {p : Prog} {v u w : ℕ → ℕ} : 0 < v r →
      Eval p (Function.update v r (v r - 1)) u → Eval (.loop r p) u w → Eval (.loop r p) v w

lemma eval_seq_iff {p q : Prog} {v w : ℕ → ℕ} :
    Eval (.seq p q) v w ↔ ∃ u, Eval p v u ∧ Eval q u w := by
  constructor
  · intro h
    cases h with
    | seq h₁ h₂ => exact ⟨_, h₁, h₂⟩
  · rintro ⟨u, h₁, h₂⟩
    exact .seq h₁ h₂

lemma eval_inc_iff {r : ℕ} {v w : ℕ → ℕ} :
    Eval (.inc r) v w ↔ w = Function.update v r (v r + 1) := by
  constructor
  · intro h; cases h; rfl
  · rintro rfl; exact .inc r v

lemma eval_dec_iff {r : ℕ} {v w : ℕ → ℕ} :
    Eval (.dec r) v w ↔ w = Function.update v r (v r - 1) := by
  constructor
  · intro h; cases h; rfl
  · rintro rfl; exact .dec r v

lemma eval_loop_iff {r : ℕ} {p : Prog} {v w : ℕ → ℕ} :
    Eval (.loop r p) v w ↔ (v r = 0 ∧ w = v) ∨
      (0 < v r ∧ ∃ u, Eval p (Function.update v r (v r - 1)) u ∧ Eval (.loop r p) u w) := by
  constructor
  · intro h
    cases h with
    | loop_zero h => exact Or.inl ⟨h, rfl⟩
    | loop_succ h₀ h₁ h₂ => exact Or.inr ⟨h₀, _, h₁, h₂⟩
  · rintro (⟨h, rfl⟩ | ⟨h₀, u, h₁, h₂⟩)
    · exact .loop_zero h
    · exact .loop_succ h₀ h₁ h₂

/-- The list `l` sits in `P` from state `a` on. -/
def Embeds (P : RProg) (a : ℕ) (l : List RInstr) : Prop :=
  ∀ i (h : i < l.length), P[a + i]? = some l[i]

lemma Embeds.left {P : RProg} {a : ℕ} {l₁ l₂ : List RInstr} (h : Embeds P a (l₁ ++ l₂)) :
    Embeds P a l₁ := by
  intro i hi
  rw [h i (by simp; omega), List.getElem_append_left hi]

lemma Embeds.right {P : RProg} {a : ℕ} {l₁ l₂ : List RInstr} (h : Embeds P a (l₁ ++ l₂)) :
    Embeds P (a + l₁.length) l₂ := by
  intro i hi
  rw [Nat.add_assoc, h (l₁.length + i) (by simp; omega), List.getElem_append_right (by omega)]
  simp

lemma Embeds.head {P : RProg} {a : ℕ} {ι : RInstr} {l : List RInstr} (h : Embeds P a (ι :: l)) :
    P[a]? = some ι := by
  have := h 0 (by simp)
  rwa [Nat.add_zero, List.getElem_cons_zero] at this

lemma Embeds.tail {P : RProg} {a : ℕ} {ι : RInstr} {l : List RInstr} (h : Embeds P a (ι :: l)) :
    Embeds P (a + 1) l := by
  intro i hi
  rw [Nat.add_assoc, Nat.add_comm 1 i, h (i + 1) (by simp; omega)]
  simp

/-- The run of `P` from `c` reaches `d` at step `m`, inside `[a, a + l)` before. -/
def ReachesIn (P : RProg) (c d : FConf) (a l m : ℕ) : Prop :=
  iter P.step m c = some d ∧ ∀ k < m, ∃ d', iter P.step k c = some d' ∧ a ≤ d'.1 ∧ d'.1 < a + l

/-- The run of `P` from `c` stays inside `[a, a + l)` up to step `n`. -/
def StaysIn (P : RProg) (c : FConf) (a l n : ℕ) : Prop :=
  ∀ k ≤ n, ∃ d, iter P.step k c = some d ∧ a ≤ d.1 ∧ d.1 < a + l

lemma step_of_inc {P : RProg} {a r e : ℕ} (h : P[a]? = some (.inc r e)) (v : ℕ → ℕ) :
    P.step (a, v) = some (e, Function.update v r (v r + 1)) := by
  simp [RProg.step, h]

lemma step_of_dec {P : RProg} {a r q₁ q₀ : ℕ} (h : P[a]? = some (.dec r q₁ q₀)) (v : ℕ → ℕ) :
    P.step (a, v) = if 0 < v r then some (q₁, Function.update v r (v r - 1)) else some (q₀, v) := by
  simp [RProg.step, h]

lemma update_pred_of_zero {v : ℕ → ℕ} {r : ℕ} (h : v r = 0) : Function.update v r (v r - 1) = v := by
  have : v r - 1 = v r := by omega
  rw [this, Function.update_eq_self]

/-- Every terminating evaluation is reached through the program's exit. -/
theorem reaches_of_eval {p : Prog} {v w : ℕ → ℕ} (h : Eval p v w) :
    ∀ {P : RProg} {a e : ℕ}, Embeds P a (p.code a e) → ∃ m, iter P.step m (a, v) = some (e, w) := by
  induction h with
  | inc r v =>
    intro P a e hP
    exact ⟨1, by rw [iter_one, step_of_inc hP.head]⟩
  | dec r v =>
    intro P a e hP
    refine ⟨1, ?_⟩
    rw [iter_one, step_of_dec hP.head]
    split_ifs with hv
    · rfl
    · rw [update_pred_of_zero (by omega)]
  | seq _ _ ih₁ ih₂ =>
    intro P a e hP
    simp only [code] at hP
    obtain ⟨m₁, h₁⟩ := ih₁ hP.left
    obtain ⟨m₂, h₂⟩ := ih₂ (by simpa [length_code] using hP.right)
    exact ⟨m₁ + m₂, by rw [iter_add, h₁]; exact h₂⟩
  | loop_zero hv =>
    intro P a e hP
    simp only [code] at hP
    exact ⟨1, by rw [iter_one, step_of_dec hP.head]; simp [hv]⟩
  | loop_succ hv _ _ ih₁ ih₂ =>
    intro P a e hP
    simp only [code] at hP
    obtain ⟨m₁, h₁⟩ := ih₁ hP.tail
    obtain ⟨m₂, h₂⟩ := ih₂ (by simpa [code] using hP)
    refine ⟨1 + m₁ + m₂, ?_⟩
    rw [iter_add, iter_add, iter_one, step_of_dec hP.head]
    simp only [hv, ↓reduceIte]
    simp only [Option.bind_some]
    rw [h₁]
    exact h₂

/-- Inside a register machine, the run of a placed program either reaches its
exit with a result of the program by step `n`, staying inside before, or stays
inside up to step `n`. -/
theorem run_spec (p : Prog) :
    ∀ {P : RProg} {a e : ℕ}, Embeds P a (p.code a e) → ∀ (n : ℕ) (v : ℕ → ℕ),
      (∃ w m, Eval p v w ∧ m ≤ n ∧ ReachesIn P (a, v) (e, w) a p.len m) ∨
        StaysIn P (a, v) a p.len n := by
  induction p with
  | inc r =>
    intro P a e hP n v
    rcases n with _ | n
    · right
      intro k hk
      exact ⟨(a, v), by rw [Nat.le_zero.mp hk]; rfl, le_rfl, by simp [len]⟩
    · left
      refine ⟨_, 1, .inc r v, by omega, by rw [iter_one, step_of_inc hP.head], ?_⟩
      intro k hk
      exact ⟨(a, v), by rw [Nat.lt_one_iff.mp hk]; rfl, le_rfl, by simp [len]⟩
  | dec r =>
    intro P a e hP n v
    rcases n with _ | n
    · right
      intro k hk
      exact ⟨(a, v), by rw [Nat.le_zero.mp hk]; rfl, le_rfl, by simp [len]⟩
    · left
      refine ⟨_, 1, .dec r v, by omega, ?_, ?_⟩
      · rw [iter_one, step_of_dec hP.head]
        split_ifs with hv
        · rfl
        · rw [update_pred_of_zero (by omega)]
      · intro k hk
        exact ⟨(a, v), by rw [Nat.lt_one_iff.mp hk]; rfl, le_rfl, by simp [len]⟩
  | seq p q ihp ihq =>
    intro P a e hP n v
    simp only [code] at hP
    have hPp := hP.left
    have hPq : Embeds P (a + p.len) (q.code (a + p.len) e) := by
      simpa [length_code] using hP.right
    rcases ihp hPp n v with ⟨u, m, hu, hm, hr, hin⟩ | hst
    · rcases ihq hPq (n - m) u with ⟨w, m', hw, hm', hr', hin'⟩ | hst'
      · left
        refine ⟨w, m + m', .seq hu hw, by omega, by rw [iter_add, hr]; exact hr', ?_⟩
        intro k hk
        rcases Nat.lt_or_ge k m with hkm | hkm
        · obtain ⟨d, hd, h₁, h₂⟩ := hin k hkm
          exact ⟨d, hd, h₁, by simp only [len]; omega⟩
        · obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le hkm
          obtain ⟨d, hd, h₁, h₂⟩ := hin' j (by omega)
          exact ⟨d, by rw [iter_add, hr]; exact hd, by omega, by simp only [len]; omega⟩
      · right
        intro k hk
        rcases Nat.lt_or_ge k m with hkm | hkm
        · obtain ⟨d, hd, h₁, h₂⟩ := hin k hkm
          exact ⟨d, hd, h₁, by simp only [len]; omega⟩
        · obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le hkm
          obtain ⟨d, hd, h₁, h₂⟩ := hst' j (by omega)
          exact ⟨d, by rw [iter_add, hr]; exact hd, by omega, by simp only [len]; omega⟩
    · right
      intro k hk
      obtain ⟨d, hd, h₁, h₂⟩ := hst k hk
      exact ⟨d, hd, h₁, by simp only [len]; omega⟩
  | loop r p ih =>
    intro P a e hP n
    simp only [code] at hP
    have hhead := hP.head
    have hbody := hP.tail
    induction n using Nat.strong_induction_on with
    | _ n ihn =>
    intro v
    rcases n with _ | n
    · right
      intro k hk
      exact ⟨(a, v), by rw [Nat.le_zero.mp hk]; rfl, le_rfl, by simp [len]⟩
    by_cases hv : v r = 0
    · left
      refine ⟨v, 1, .loop_zero hv, by omega, ?_, ?_⟩
      · rw [iter_one, step_of_dec hhead]; simp [hv]
      · intro k hk
        exact ⟨(a, v), by rw [Nat.lt_one_iff.mp hk]; rfl, le_rfl, by simp [len]⟩
    have hv' : 0 < v r := Nat.pos_of_ne_zero hv
    have h1 : iter P.step 1 (a, v) = some (a + 1, Function.update v r (v r - 1)) := by
      rw [iter_one, step_of_dec hhead]
      simp only [hv', ↓reduceIte]
    have hfirst : ∀ k, iter P.step (1 + k) (a, v) =
        iter P.step k (a + 1, Function.update v r (v r - 1)) := by
      intro k; rw [iter_add, h1]; rfl
    -- the configurations before and at step `1 + k` from the body's states
    have hlift : ∀ m, (∀ k < m, ∃ d, iter P.step k (a + 1, Function.update v r (v r - 1)) = some d ∧
        a + 1 ≤ d.1 ∧ d.1 < a + 1 + p.len) →
        ∀ k < 1 + m, ∃ d, iter P.step k (a, v) = some d ∧ a ≤ d.1 ∧ d.1 < a + (p.len + 1) := by
      intro m hm k hk
      rcases k with _ | k
      · exact ⟨(a, v), rfl, le_rfl, by omega⟩
      · obtain ⟨d, hd, h₁, h₂⟩ := hm k (by omega)
        exact ⟨d, by rw [Nat.add_comm, hfirst]; exact hd, by omega, by omega⟩
    rcases ih hbody n (Function.update v r (v r - 1)) with ⟨u, m, hu, hm, hr, hin⟩ | hst
    · have hu' : iter P.step (1 + m) (a, v) = some (a, u) := by rw [hfirst]; exact hr
      rcases ihn (n - m) (by omega) u with ⟨w, m', hw, hm', hr', hin'⟩ | hst'
      · left
        refine ⟨w, 1 + m + m', .loop_succ hv' hu hw, by omega,
          by rw [iter_add, hu']; exact hr', ?_⟩
        intro k hk
        rcases Nat.lt_or_ge k (1 + m) with hkm | hkm
        · exact hlift m hin k hkm
        · obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le hkm
          obtain ⟨d, hd, h₁, h₂⟩ := hin' j (by omega)
          exact ⟨d, by rw [iter_add, hu']; exact hd, h₁, h₂⟩
      · right
        intro k hk
        rcases Nat.lt_or_ge k (1 + m) with hkm | hkm
        · exact hlift m hin k hkm
        · obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le hkm
          obtain ⟨d, hd, h₁, h₂⟩ := hst' j (by omega)
          exact ⟨d, by rw [iter_add, hu']; exact hd, h₁, h₂⟩
    · right
      intro k hk
      exact hlift (n + 1) (fun k hk => hst k (by omega)) k (by omega)

end Collatz.CtCycleFiniteness
