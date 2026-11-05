import Collatz.ModelsComputation.CtFiniteOrbitsEight.FractranCompile
import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.Universal

/-!
# Structured programs inside counter machines

Part of the eight-generator fragment (`Statement.lean`), in
`namespace Collatz.CtFiniteOrbits`, no claim surface; with
`FractranCompile.lean` and `FractranWrapper.lean` it replaces the
Endrullis–Grabmayer–Hendriks premise of the source page
`wiki/research/models_computation/ct_finite_orbits/eight_generators`.

The L977 structured programs `Prog` are placed inside a counter machine
(`CEmbeds`, through `ofR`). A program is safe (`Safe`) when no loop body
increments its loop register; from every state of a placed safe program and
any registers, the run reaches the exit, and from the program's start it
reaches the exit with a result of the program (`reach_exit`). The universal
machine `exists_univ` is the L977 compiler applied to the two-argument
function `(c, n) ↦ Code.eval (ofNat Code c) n`, reading `c` from register `0`
and `n` from register `1` (`input2`).
-/

namespace Collatz.CtFiniteOrbits

open Collatz.CtCycleFiniteness Function

namespace Conway

/-- A register-machine instruction as a counter-machine instruction. -/
def ofR : RInstr → CInstr
  | .inc r q => .add r 1 q
  | .dec r q₁ q₀ => .dec r q₁ q₀

lemma step_ofR {P : CProg} {s : ℕ} {ι : RInstr} (h : P[s]? = some (ofR ι)) {U : RProg} {q : ℕ}
    (hU : U[q]? = some ι) (v : ℕ → ℕ) : P.step (s, v) = U.step (q, v) := by
  cases ι <;> simp [CProg.step, RProg.step, h, hU, ofR]

lemma step_ofR_inc {P : CProg} {s r q : ℕ} (h : P[s]? = some (ofR (.inc r q))) (v : ℕ → ℕ) :
    P.step (s, v) = some (q, update v r (v r + 1)) := by
  simp [CProg.step, h, ofR]

lemma step_ofR_dec {P : CProg} {s r q₁ q₀ : ℕ} (h : P[s]? = some (ofR (.dec r q₁ q₀)))
    (v : ℕ → ℕ) : P.step (s, v) =
      if 0 < v r then some (q₁, update v r (v r - 1)) else some (q₀, v) := by
  simp [CProg.step, h, ofR]

/-- The register-machine list `l` sits in `P` from state `a` on. -/
def CEmbeds (P : CProg) (a : ℕ) (l : List RInstr) : Prop :=
  ∀ i (h : i < l.length), P[a + i]? = some (ofR l[i])

lemma CEmbeds.left {P : CProg} {a : ℕ} {l₁ l₂ : List RInstr} (h : CEmbeds P a (l₁ ++ l₂)) :
    CEmbeds P a l₁ := by
  intro i hi
  rw [h i (by simp; omega), List.getElem_append_left hi]

lemma CEmbeds.right {P : CProg} {a : ℕ} {l₁ l₂ : List RInstr} (h : CEmbeds P a (l₁ ++ l₂)) :
    CEmbeds P (a + l₁.length) l₂ := by
  intro i hi
  rw [Nat.add_assoc, h (l₁.length + i) (by simp; omega), List.getElem_append_right (by omega)]
  simp

lemma CEmbeds.head {P : CProg} {a : ℕ} {ι : RInstr} {l : List RInstr}
    (h : CEmbeds P a (ι :: l)) : P[a]? = some (ofR ι) := by
  have := h 0 (by simp)
  rwa [Nat.add_zero, List.getElem_cons_zero] at this

lemma CEmbeds.tail {P : CProg} {a : ℕ} {ι : RInstr} {l : List RInstr}
    (h : CEmbeds P a (ι :: l)) : CEmbeds P (a + 1) l := by
  intro i hi
  rw [Nat.add_assoc, Nat.add_comm 1 i, h (i + 1) (by simp; omega)]
  simp

/-! ### Safe programs -/

/-- The program never increments register `r`. -/
def NoInc (r : ℕ) : Prog → Prop
  | .inc r' => r' ≠ r
  | .dec _ => True
  | .seq p q => NoInc r p ∧ NoInc r q
  | .loop _ p => NoInc r p

/-- No loop body increments its loop register. -/
def Safe : Prog → Prop
  | .inc _ => True
  | .dec _ => True
  | .seq p q => Safe p ∧ Safe q
  | .loop r p => Safe p ∧ NoInc r p

/-- Every register the program names is below `n`. -/
def RegsLt (n : ℕ) : Prog → Prop
  | .inc r => r < n
  | .dec r => r < n
  | .seq p q => RegsLt n p ∧ RegsLt n q
  | .loop r p => r < n ∧ RegsLt n p

lemma reg_code_lt {n : ℕ} (p : Prog) (hp : RegsLt n p) :
    ∀ a e, ∀ ι ∈ p.code a e, ι.reg < n := by
  induction p with
  | inc r => intro a e ι hι; simp only [Prog.code, List.mem_singleton] at hι; subst hι; exact hp
  | dec r => intro a e ι hι; simp only [Prog.code, List.mem_singleton] at hι; subst hι; exact hp
  | seq p q ihp ihq =>
    intro a e ι hι
    simp only [Prog.code, List.mem_append] at hι
    rcases hι with hι | hι
    · exact ihp hp.1 _ _ ι hι
    · exact ihq hp.2 _ _ ι hι
  | loop r p ih =>
    intro a e ι hι
    simp only [Prog.code, List.mem_cons] at hι
    rcases hι with rfl | hι
    · exact hp.1
    · exact ih hp.2 _ _ ι hι

/-- From every state of a placed safe program the run reaches the exit,
without increasing a register the program never increments; from the start it
reaches the exit with a result of the program. -/
theorem reach_exit {P : CProg} (p : Prog) (hp : Safe p) :
    ∀ {a e : ℕ}, CEmbeds P a (p.code a e) → ∀ s, a ≤ s → s < a + p.len → ∀ v,
      ∃ k w, iter P.step k (s, v) = some (e, w) ∧ (s = a → Eval p v w) ∧
        ∀ r, NoInc r p → w r ≤ v r := by
  induction p with
  | inc r =>
    intro a e hP s hs hs' v
    obtain rfl : s = a := by simp only [Prog.len] at hs'; omega
    refine ⟨1, _, by rw [iter_one, step_ofR_inc hP.head], fun _ => .inc r v, fun r' hr' => ?_⟩
    simp only [NoInc] at hr'
    simp [Ne.symm hr']
  | dec r =>
    intro a e hP s hs hs' v
    obtain rfl : s = a := by simp only [Prog.len] at hs'; omega
    refine ⟨1, update v r (v r - 1), ?_, fun _ => .dec r v, fun r' _ => ?_⟩
    · rw [iter_one, step_ofR_dec hP.head]
      split_ifs with hv
      · rfl
      · rw [update_pred_of_zero (by omega)]
    · simp only [update_apply]
      split_ifs <;> subst_vars <;> omega
  | seq p q ihp ihq =>
    intro a e hP s hs hs' v
    simp only [Prog.code] at hP
    have hPp := hP.left
    have hPq : CEmbeds P (a + p.len) (q.code (a + p.len) e) := by
      simpa [Prog.length_code] using hP.right
    simp only [Prog.len] at hs'
    rcases Nat.lt_or_ge s (a + p.len) with hsp | hsp
    · obtain ⟨k₁, w₁, h₁, he₁, hn₁⟩ := ihp hp.1 hPp s hs hsp v
      obtain ⟨k₂, w₂, h₂, he₂, hn₂⟩ := ihq hp.2 hPq (a + p.len) le_rfl
        (by have := Prog.len_pos q; omega) w₁
      refine ⟨k₁ + k₂, w₂, by rw [iter_add, h₁]; exact h₂,
        fun hsa => .seq (he₁ hsa) (he₂ rfl), fun r hr => (hn₂ r hr.2).trans (hn₁ r hr.1)⟩
    · obtain ⟨k₂, w₂, h₂, -, hn₂⟩ := ihq hp.2 hPq s hsp (by omega) v
      exact ⟨k₂, w₂, h₂, fun hsa => by have := Prog.len_pos p; omega,
        fun r hr => hn₂ r hr.2⟩
  | loop r p ih =>
    intro a e hP s hs hs' v
    simp only [Prog.code] at hP
    have hhead := hP.head
    have hbody := hP.tail
    -- the run from the loop head
    have hloop : ∀ v, ∃ k w, iter P.step k (a, v) = some (e, w) ∧ Eval (.loop r p) v w ∧
        ∀ r', NoInc r' p → w r' ≤ v r' := by
      intro v
      induction hv : v r using Nat.strong_induction_on generalizing v with
      | _ n ihn =>
      rcases Nat.eq_zero_or_pos (v r) with h0 | h0
      · refine ⟨1, v, ?_, .loop_zero h0, fun _ _ => le_rfl⟩
        rw [iter_one, step_ofR_dec hhead]
        simp [h0]
      · obtain ⟨k₁, w₁, h₁, he₁, hn₁⟩ := ih hp.1 hbody (a + 1) le_rfl
          (by have := Prog.len_pos p; omega) (update v r (v r - 1))
        have hw₁ : w₁ r < n := by
          have := hn₁ r hp.2
          simp only [update_self] at this
          omega
        obtain ⟨k₂, w₂, h₂, he₂, hn₂⟩ := ihn (w₁ r) (hv ▸ hw₁) w₁ rfl
        refine ⟨1 + k₁ + k₂, w₂, ?_, .loop_succ h0 (he₁ rfl) he₂, fun r' hr' => ?_⟩
        · rw [iter_add, iter_add, iter_one, step_ofR_dec hhead]
          simp only [h0, ↓reduceIte, Option.bind_some, h₁, h₂]
        · have h₃ := hn₁ r' hr'
          have h₄ := hn₂ r' hr'
          rw [update_apply] at h₃
          split_ifs at h₃ with hrr
          · subst hrr; omega
          · omega
    rcases Nat.eq_or_lt_of_le hs with rfl | hsa
    · obtain ⟨k, w, h, he, hn⟩ := hloop v
      exact ⟨k, w, h, fun _ => he, hn⟩
    · simp only [Prog.len] at hs'
      obtain ⟨k₁, w₁, h₁, -, hn₁⟩ := ih hp.1 hbody s (by omega) (by omega) v
      obtain ⟨k₂, w₂, h₂, -, hn₂⟩ := hloop w₁
      exact ⟨k₁ + k₂, w₂, by rw [iter_add, h₁]; exact h₂, fun h => by omega,
        fun r' hr' => (hn₂ r' hr').trans (hn₁ r' hr')⟩

/-! ### The universal machine -/

/-- Registers holding `c` in register `0`, `n` in register `1`, and zero
elsewhere. -/
def input2 (c n : ℕ) : ℕ → ℕ := update (update 0 0 c) 1 n

open Nat.Partrec (Code) in
/-- One register machine halts from `input2 c n` exactly when
`Code.eval (ofNat Code c) n` is defined; it moves only to its own states and
to the halted state just past them. -/
theorem exists_univ : ∃ U : RProg, 0 < U.length ∧ (∀ ι ∈ U, ∀ q, ι.Into q → q ≤ U.length) ∧
    ∀ c n, Stops U.step (0, input2 c n) ↔ (Code.eval (Denumerable.ofNat Code c) n).Dom := by
  have hf : Nat.Partrec' (n := 2) fun v =>
      Code.eval (Denumerable.ofNat Code v.head) v.tail.head :=
    Nat.Partrec'.part_iff₂ (f := fun c n => Code.eval (Denumerable.ofNat Code c) n) |>.mpr
      (Code.eval_part.comp ((Computable.ofNat Code).comp Computable.fst) Computable.snd)
  obtain ⟨p, hp⟩ := Collatz.CtCycleFiniteness.partrec_compilable hf ![0, 1] 2 3
    ⟨fun i => by fin_cases i <;> decide, by norm_num, fun i => by fin_cases i <;> decide⟩
  let U : RProg := p.code 0 p.len
  have hU : Embeds U 0 (p.code 0 p.len) := fun i hi => by
    rw [Nat.zero_add]
    exact List.getElem?_eq_getElem hi
  have hlen : U.length = p.len := Prog.length_code _ _ _
  refine ⟨U, hlen ▸ Prog.len_pos p, fun ι hι q hq => ?_, fun c n => ?_⟩
  · rcases Prog.into_code p _ _ ι hι q hq with h | h <;> omega
  have hspec : ∀ w, Eval p (input2 c n) w ↔
      ∃ y ∈ Code.eval (Denumerable.ofNat Code c) n, w = update (input2 c n) 2 y := by
    intro w
    rw [hp _ (fun j hj => by
      simp [input2, show j ≠ 0 by omega, show j ≠ 1 by omega]) (by simp [input2])]
    simp [args, input2]
  constructor
  · rintro ⟨N, hN⟩
    rcases run_spec p hU N (input2 c n) with ⟨w, m, hw, -, -⟩ | hst
    · obtain ⟨y, hy, -⟩ := (hspec w).mp hw
      exact Part.dom_iff_mem.mpr ⟨y, hy⟩
    · obtain ⟨d, hd, -⟩ := hst N le_rfl
      rw [hN] at hd
      cases hd
  · intro hdom
    obtain ⟨y, hy⟩ := Part.dom_iff_mem.mp hdom
    obtain ⟨m, hm⟩ := reaches_of_eval ((hspec _).mpr ⟨y, hy, rfl⟩) hU
    refine ⟨m + 1, ?_⟩
    rw [iter_succ, hm]
    simp [RProg.step, hlen]

end Conway

end Collatz.CtFiniteOrbits
