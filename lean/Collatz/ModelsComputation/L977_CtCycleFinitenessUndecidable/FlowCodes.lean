import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.Flowcharts

/-!
# Flowchart instructions as tuples

Part of the L977 fragment landing, in `namespace Collatz.CtCycleFiniteness`,
not a claim surface. Forward instructions and backward annotations are coded
as quadruples of naturals (`Fwd.code`, `Bwd.code`, with inverses `Fwd.ofCode`,
`Bwd.ofCode`), so that a family of flowcharts can be shown primitive recursive
through the codes of its instructions (`Flow.FPrimrec`).
-/

namespace Collatz.CtCycleFiniteness

/-- A quadruple of naturals. -/
abbrev Quad := ℕ × ℕ × ℕ × ℕ

namespace Fwd

/-- The code of a forward instruction. -/
def code : Fwd → Quad
  | inc i t => (0, i, t, 0)
  | dec i t => (1, i, t, 0)
  | test i t₀ t₁ => (2, i, t₀, t₁)
  | stop => (3, 0, 0, 0)

/-- The forward instruction of a code. -/
def ofCode (x : Quad) : Fwd :=
  if x.1 = 0 then inc x.2.1 x.2.2.1
  else if x.1 = 1 then dec x.2.1 x.2.2.1
  else if x.1 = 2 then test x.2.1 x.2.2.1 x.2.2.2
  else stop

@[simp] lemma ofCode_code (f : Fwd) : ofCode f.code = f := by
  cases f <;> rfl

end Fwd

namespace Bwd

/-- The code of a backward annotation. -/
def code : Bwd → Quad
  | none => (0, 0, 0, 0)
  | single s => (1, 0, s, 0)
  | join i s₀ s₁ => (2, i, s₀, s₁)

/-- The backward annotation of a code. -/
def ofCode (x : Quad) : Bwd :=
  if x.1 = 0 then none
  else if x.1 = 1 then single x.2.2.1
  else join x.2.1 x.2.2.1 x.2.2.2

@[simp] lemma ofCode_code (b : Bwd) : ofCode b.code = b := by
  cases b <;> rfl

end Bwd

namespace Flow

/-- A family of flowcharts whose instruction and annotation codes are
primitive recursive in the index and the state. -/
def FPrimrec (M : ℕ → Flow) : Prop :=
  Primrec (fun p : ℕ × ℕ => ((M p.1).fwd p.2).code) ∧
    Primrec (fun p : ℕ × ℕ => ((M p.1).bwd p.2).code)

end Flow

end Collatz.CtCycleFiniteness
