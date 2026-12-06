import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.Flowcharts

/-!
# Register machines

Part of the L977 fragment landing, in `namespace Collatz.CtCycleFiniteness`,
not a claim surface. A register machine is a list of instructions over
registers `ℕ → ℕ`: `inc r q` increments register `r` and goes to state `q`;
`dec r q₁ q₀` decrements `r` and goes to `q₁` when `r` is positive, and goes to
`q₀` leaving `r` at zero otherwise. A state past the list is halted. The
machine is deterministic; it starts at state `0` with its input in register
`0` (`input n`).
-/

namespace Collatz.CtCycleFiniteness

/-- A register machine instruction. -/
inductive RInstr
  /-- Increment register `r` and go to `q`. -/
  | inc (r q : ℕ)
  /-- Decrement register `r` and go to `q₁` when it is positive, else go to
  `q₀`. -/
  | dec (r q₁ q₀ : ℕ)
  deriving DecidableEq

/-- A register machine: its instructions, indexed by state. -/
abbrev RProg := List RInstr

namespace RInstr

/-- The register the instruction reads. -/
def reg : RInstr → ℕ
  | inc r _ => r
  | dec r _ _ => r

/-- The instruction can move to state `q`. -/
def Into : RInstr → ℕ → Prop
  | inc _ q', q => q' = q
  | dec _ q₁ q₀, q => q₁ = q ∨ q₀ = q

end RInstr

/-- One step of a register machine; `none` at a halted state. -/
def RProg.step (P : RProg) (c : FConf) : Option FConf :=
  match P[c.1]? with
  | none => none
  | some (.inc r q) => some (q, Function.update c.2 r (c.2 r + 1))
  | some (.dec r q₁ q₀) =>
    if 0 < c.2 r then some (q₁, Function.update c.2 r (c.2 r - 1)) else some (q₀, c.2)

/-- Registers holding `n` in register `0` and zero elsewhere. -/
def input (n : ℕ) : ℕ → ℕ := Function.update 0 0 n

end Collatz.CtCycleFiniteness
