-- EXPECT: metaprogramming (references
-- The math library holds no metaprogramming beyond syntax macros: a
-- constant whose signature or body reaches the Lean.* compiler API other
-- than a macro's parser description or expander is a syntax or
-- elaboration extension, never mathematics -- the audit must refuse it.
import Lean
def Collatz.probeMeta : Lean.Elab.Tactic.Tactic := fun _ => pure ()
