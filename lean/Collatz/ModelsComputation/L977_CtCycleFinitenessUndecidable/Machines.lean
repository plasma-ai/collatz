import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.Words

/-!
# Counter machines in Kari and Ollinger's model

Part of the L977 fragment landing (card
`wiki/theory/models_computation/L977_ct_cycle_finiteness_undecidable`), in
`namespace Collatz.CtCycleFiniteness`, not a claim surface.

A `k`-counter machine has states `0, …, s - 1` and a table of instructions
`(s, u, i, φ, t)`, the model of Kari and Ollinger (MFCS 2008, pages 3-4): the
instruction applies to a configuration `(s, c)` exactly when the zero pattern
of `c` is `u`, changes counter `i` by `φ - 1` (`φ = 0, 1, 2` for
`-1, 0, +1`) and moves to state `t`. `Promise k` is the class of machines the
reductions take: well-formed tables whose step is total, deterministic and
injective. Every complete reversible machine of Kari and Ollinger is in this
class, its reverse machine being deterministic; so `KO3` and `KO6` below, the
undecidability of periodicity and of a periodic configuration over this
class, follow from their Theorems 3 and 6, which are not formalized here and
enter the final theorems as hypotheses.
-/

namespace Collatz.CtCycleFiniteness

/-- An instruction `(s, u, i, φ, t)`. -/
abbrev Instr := ℕ × List Bool × ℕ × ℕ × ℕ

/-- A counter machine: its number of states and its table. -/
abbrev Machine := ℕ × List Instr

namespace Instr

/-- The source state. -/
def src (ι : Instr) : ℕ := ι.1

/-- The zero pattern the instruction reads, `true` for a positive counter. -/
def pat (ι : Instr) : List Bool := ι.2.1

/-- The counter the instruction changes. -/
def ctr (ι : Instr) : ℕ := ι.2.2.1

/-- The change `φ`, coded `0, 1, 2` for `-1, 0, +1`. -/
def op (ι : Instr) : ℕ := ι.2.2.2.1

/-- The target state. -/
def tgt (ι : Instr) : ℕ := ι.2.2.2.2

/-- The effect of an instruction on a counter vector. -/
def act {k : ℕ} (ι : Instr) (c : Fin k → ℕ) : Fin k → ℕ :=
  fun j => if (j : ℕ) = ι.ctr then c j + ι.op - 1 else c j

end Instr

/-- The zero pattern of a counter vector. -/
def pattern {k : ℕ} (c : Fin k → ℕ) : List Bool := List.ofFn fun j => decide (0 < c j)

/-- The instruction a table selects at a state and a zero pattern: the first
one with that source and pattern, or a default when none has. -/
def pick (tbl : List Instr) (q : ℕ) (u : List Bool) : Instr :=
  tbl.getD (tbl.findIdx fun ι => ι.src == q && ι.pat == u) (0, [], 0, 1, 0)

/-- One step of a machine. -/
def step {k : ℕ} (M : Machine) (z : ℕ × (Fin k → ℕ)) : ℕ × (Fin k → ℕ) :=
  ((pick M.2 z.1 (pattern z.2)).tgt, (pick M.2 z.1 (pattern z.2)).act z.2)

/-- A well-formed table: states, counter and change in range, patterns of
length `k`, and no decrement of a counter the pattern reads as zero. -/
def WellFormed (k : ℕ) (M : Machine) : Prop :=
  ∀ ι ∈ M.2, ι.src < M.1 ∧ ι.tgt < M.1 ∧ ι.ctr < k ∧ ι.op ≤ 2 ∧ ι.pat.length = k ∧
    (ι.op = 0 → ι.pat.getD ι.ctr false = true)

/-- Complete and deterministic: at every configuration of every state exactly
one instruction applies. -/
def CompleteDet (k : ℕ) (M : Machine) : Prop :=
  ∀ q < M.1, ∀ c : Fin k → ℕ, ∃! ι : Instr, ι ∈ M.2 ∧ ι.src = q ∧ ι.pat = pattern c

/-- The step is injective on the configurations of the machine's states. -/
def StepInjective (k : ℕ) (M : Machine) : Prop :=
  ∀ q₁ < M.1, ∀ q₂ < M.1, ∀ c₁ c₂ : Fin k → ℕ,
    step M (q₁, c₁) = step M (q₂, c₂) → q₁ = q₂ ∧ c₁ = c₂

/-- The machines the reductions take. -/
def Promise (k : ℕ) (M : Machine) : Prop :=
  WellFormed k M ∧ CompleteDet k M ∧ StepInjective k M

/-- A configuration returns to itself. -/
def PeriodicConfig {k : ℕ} (M : Machine) (z : ℕ × (Fin k → ℕ)) : Prop :=
  ∃ t : ℕ, 0 < t ∧ (step M)^[t] z = z

/-- Every configuration of the machine returns to itself. -/
def Periodic (k : ℕ) (M : Machine) : Prop :=
  ∀ q < M.1, ∀ c : Fin k → ℕ, PeriodicConfig M (q, c)

/-- Some configuration of the machine returns to itself. -/
def HasPeriodicConfig (k : ℕ) (M : Machine) : Prop :=
  ∃ q < M.1, ∃ c : Fin k → ℕ, PeriodicConfig M (q, c)

/-- Kari and Ollinger's Theorem 3 over the promise class: no algorithm decides
whether a complete reversible two-counter machine is periodic. -/
def KO3 : Prop := ¬ DecidableOn (Promise 2) (Periodic 2)

/-- Kari and Ollinger's Theorem 6 over the promise class: no algorithm decides
whether a complete reversible three-counter machine has a periodic
configuration. -/
def KO6 : Prop := ¬ DecidableOn (Promise 3) (HasPeriodicConfig 3)

section pick

variable {k : ℕ} {M : Machine}

/-- Under completeness the selected instruction is in the table and applies. -/
lemma pick_spec (hc : CompleteDet k M) {q : ℕ} (hq : q < M.1) (c : Fin k → ℕ) :
    pick M.2 q (pattern c) ∈ M.2 ∧ (pick M.2 q (pattern c)).src = q ∧
      (pick M.2 q (pattern c)).pat = pattern c := by
  obtain ⟨ι, ⟨hι, hs, hp⟩, -⟩ := hc q hq c
  have hex : ∃ x ∈ M.2, (fun ι : Instr => ι.src == q && ι.pat == pattern c) x = true :=
    ⟨ι, hι, by simp [hs, hp]⟩
  have hlt := List.findIdx_lt_length_of_exists hex
  have hget := List.findIdx_getElem (w := hlt)
  unfold pick
  rw [List.getD_eq_getElem _ _ hlt]
  refine ⟨List.getElem_mem _, ?_⟩
  simpa using hget

/-- Under completeness and determinism, any applicable instruction is the
selected one. -/
lemma pick_eq (hc : CompleteDet k M) {q : ℕ} (hq : q < M.1) (c : Fin k → ℕ) {ι : Instr}
    (hι : ι ∈ M.2) (hs : ι.src = q) (hp : ι.pat = pattern c) : pick M.2 q (pattern c) = ι := by
  obtain ⟨ι₀, -, huniq⟩ := hc q hq c
  rw [huniq _ ⟨hι, hs, hp⟩, huniq _ (pick_spec hc hq c)]

end pick

end Collatz.CtCycleFiniteness
