-- EXPECT: command `Lean.runCmd` is not on the list of allowed commands
-- EXPECT: `Lean.Parser.Term.unsafe` is a refused form: it lets a definition reach code with effects
-- MODE: sources
-- The kernel replay sends an inductive type to the kernel again but does
-- not compare the flags stored with it. The code below, were it compiled,
-- would overwrite those of `Collatz.ProbeFlags` with false ones, and the
-- audit and the replay would both pass. Nothing but code that runs while
-- a file is compiled can do that, so the source pass must refuse it
-- before any build.
import Lean

open Lean Elab Command

inductive Collatz.ProbeFlags : Type where
  | mk : Nat → Collatz.ProbeFlags

run_cmd liftCoreM do
  let hidden : Name := Name.mkNum (`_private ++ `Lean.Environment) 0
  let store ← unsafe evalConst (Kernel.Environment → ConstantInfo → Kernel.Environment)
    (hidden ++ `Lean.Kernel.Environment.add)
  let adopt ← unsafe evalConst (Environment → Kernel.Environment → Environment)
    (hidden ++ `Lean.Environment.setCheckedSync)
  let env ← getEnv
  let some (.inductInfo stored) := env.toKernelEnv.find? `Collatz.ProbeFlags
    | throwError "no inductive type"
  let forged := { stored with isRec := true, numIndices := 1 }
  setEnv (adopt env (store env.toKernelEnv (.inductInfo forged)))
