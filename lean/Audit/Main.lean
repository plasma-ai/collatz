/-
Audit/Main.lean -- the corpus audit executable (`lake exe audit`).

Run from `lean/` after `lake build`. The tool enumerates every module
under `Collatz/` from the filesystem (the same set the lakefile glob
builds -- a module that fails to import is a hard failure, never
silence), imports them into a fresh environment, and checks:

1. Universal axiom hygiene: EVERY constant originating in a
   `Collatz.*` module reaches the kernel through at most
   {propext, Classical.choice, Quot.sound}. `sorryAx`, native_decide
   artifacts (`Lean.ofReduceBool`, `Lean.trustCompiler`), and custom
   axioms fail anywhere. No roster, no opt-out, no silence.
2. No foreign primitives: no `axiom` declarations, no `unsafe`
   constants, no `opaque` constants, no `partial def`s, no
   `@[implemented_by]` / `@[extern]` attributes in our modules -- an
   opaque or partial constant is a hole the kernel never fills, so a
   statement riding one is unfalsifiable while green. And no
   metaprogramming: no constant in `Collatz/` may reference the
   `Lean.*` compiler API in its signature or body (the math library
   contains zero metaprogramming; the README's law, enforced here).
3. Claim-surface shape: every `Collatz.L<id>.*` namespace has a
   `statement : Prop`; a `claim` must have type syntactically
   `Collatz.L<id>.statement`; a `refutation` must have type
   syntactically `¬ Collatz.L<id>.statement`.
4. The manifest: `--emit` writes `Manifest.json` (committed);
   `--check` re-derives it and fails on any difference. Without a
   flag, checks 1-3 run alone. Each claim row records `depends`: the
   kernel dependency check -- the ids of the other claims whose
   namespace constants the claim triple's transitive constant
   closure reaches. The walk expands corpus constants only (a
   constant outside our modules cannot lead back to one) and stops
   at claim-namespace boundaries: a `Collatz.L<m>.*` constant with
   m /= n is recorded and never expanded, so the field is the DIRECT
   kernel dependency graph and transitive dependence is recoverable
   from the graph. Consumption is consumption: a dependency records
   any use of another claim's namespace -- its proved `claim`, a
   helper lemma, or statement vocabulary -- because the kernel does
   not distinguish riding on a definition from riding on a theorem.
   `collatz reflint` gates each row's `depends` against the claim
   page's `depends_on` disclosure.

Exit status: 0 iff every check passes.
-/
import Lean
import Audit.Sha256

namespace Audit

open Lean

/-- The axioms of classical mathlib -- the only axioms any constant in
the corpus may reach. -/
def allowedAxioms : List Name := [``propext, ``Classical.choice, ``Quot.sound]

/-- Proof-term support under `Lean.*` that is proved lemmas and data,
not compiler API: `omega`, `grind`, and `ac_rfl` emit auxiliary proof
terms referencing these namespaces, and every structure's generated
`injEq` lemma rides `Lean.injEq_helper`. Everything else under
`Lean.*` is metaprogramming and refused in `Collatz/`. -/
def metaExemptPrefixes : List Name :=
  [`Lean.Omega, `Lean.Grind, `Lean.RArray, `Lean.Data.AC, `Lean.injEq_helper]

/-- Pinned pretty-printer options for the manifest's statement
rendering (recorded in the manifest itself; churn at toolchain bumps
is accepted, visible, and reviewable). -/
def ppOptionsList : List (Name × Bool) :=
  [(`pp.fullNames, true), (`pp.universes, false), (`pp.explicit, false),
   (`pp.notation, true), (`pp.funBinderTypes, true)]

/-- Pinned render width for the manifest's statement pretty-print. -/
def ppWidth : Nat := 100

def pinnedOptions : Options :=
  ppOptionsList.foldl (fun opts (name, value) => opts.setBool name value) {}

/-! ## Module enumeration -/

/-- All `.lean` files under `dir`, recursively. -/
partial def leanFilesUnder (dir : System.FilePath) : IO (Array System.FilePath) := do
  let mut out := #[]
  for entry in (← dir.readDir) do
    if (← entry.path.isDir) then
      out := out ++ (← leanFilesUnder entry.path)
    else if entry.path.extension == some "lean" then
      out := out.push entry.path
  return out

/-- Module name of a source path relative to the project root:
`Collatz/Core/Maps.lean` becomes `Collatz.Core.Maps`. -/
def moduleOfPath (path : System.FilePath) : Name :=
  (path.withExtension "").components.foldl Name.mkStr Name.anonymous

/-! ## Claim-surface recognition -/

/-- The claim id of `Collatz.L<digits>.*` names: `some 24` for
`Collatz.L24.statement`, `none` for shared-vocabulary names. -/
def claimIdOf? (declName : Name) : Option Nat := do
  let components := declName.components
  guard (components.length ≥ 2)
  let (.str .anonymous "Collatz") := components[0]! | none
  let (.str .anonymous second) := components[1]! | none
  guard (second.startsWith "L" && second.length ≥ 2)
  let digits := second.drop 1
  guard (digits.all Char.isDigit)
  digits.toNat?

/-- The roles of the rigid claim triple. -/
inductive Role where
  | statement
  | claim
  | refutation
  deriving BEq

def Role.name : Role → String
  | .statement => "statement"
  | .claim => "claim"
  | .refutation => "refutation"

/-- `Collatz.L<id>.<leaf>`. -/
def claimDecl (id : Nat) (leaf : String) : Name :=
  Name.mkStr1 "Collatz" |>.mkStr s!"L{id}" |>.mkStr leaf

/-! ## The kernel dependency walk -/

/-- The ids (never `rootId` itself) of the claim namespaces reached by
the transitive constant closure of `roots`. The walk expands only
constants in `ourConsts` (a constant outside our modules cannot lead
back to one) and stops at claim-namespace boundaries: a constant
`Collatz.L<m>.*` with `m ≠ rootId` is recorded and never expanded, so
the result is the direct kernel dependency graph's out-edges. -/
def collectClaimDeps (env : Environment) (ourConsts : NameSet)
    (rootId : Nat) (roots : Array Name) : Array Nat := Id.run do
  let mut visited : NameSet := {}
  let mut deps : Array Nat := #[]
  let mut stack : Array Name := roots
  while stack.size > 0 do
    let c := stack.back!
    stack := stack.pop
    if visited.contains c then
      continue
    visited := visited.insert c
    match claimIdOf? c with
    | some m =>
      if m == rootId then
        if ourConsts.contains c then
          if let some cinfo := env.find? c then
            stack := stack ++ cinfo.getUsedConstantsAsSet.toArray
      else
        if !deps.contains m then
          deps := deps.push m
    | none =>
      if ourConsts.contains c then
        if let some cinfo := env.find? c then
          stack := stack ++ cinfo.getUsedConstantsAsSet.toArray
  return deps.qsort (· < ·)

/-! ## The audit -/

structure ClaimEntry where
  id : Nat
  module : Name
  decls : Array (Name × Role)
  axioms : Array Name
  depends : Array Nat
  statementPretty : String
  statementSha : String
  statementShaUnfolded : String

structure AuditResult where
  failures : Array String
  constantCount : Nat
  claims : Array ClaimEntry

/-- Run every check over the given modules' constants; collect
failures and the manifest's claim entries. -/
def runAudit (ourModules : Array Name) : CoreM AuditResult := do
  let env ← getEnv
  let mut failures : Array String := #[]
  -- gather (constant, module) for every constant originating in our modules
  let mut ours : Array (Name × Name) := #[]
  for modName in ourModules do
    let some modIdx := env.header.moduleNames.idxOf? modName
      | failures := failures.push s!"module {modName} missing from environment"
        continue
    for constName in env.header.moduleData[modIdx]!.constNames do
      ours := ours.push (constName, modName)
  -- the corpus constant set, for the kernel dependency walk
  let mut oursSet : NameSet := {}
  for (constName, _) in ours do
    oursSet := oursSet.insert constName
  -- checks 1 and 2, universally
  for (constName, modName) in ours do
    let axs ← collectAxioms constName
    let bad := axs.filter (fun ax => !allowedAxioms.contains ax)
    unless bad.isEmpty do
      failures := failures.push
        s!"{constName} ({modName}): forbidden axioms {bad.toList}"
    let some cinfo := env.find? constName
      | failures := failures.push s!"{constName} ({modName}): not in environment"
        continue
    if cinfo matches .axiomInfo _ then
      failures := failures.push s!"{constName} ({modName}): is an axiom"
    if cinfo.isUnsafe then
      failures := failures.push s!"{constName} ({modName}): unsafe constant"
    -- a `partial def f` presents as an opaque `f` plus a
    -- partial-safety `f._unsafe_rec`; a plain `opaque` has no helper
    if cinfo matches .opaqueInfo _ then
      if env.contains (Name.mkStr constName "_unsafe_rec") then
        failures := failures.push s!"{constName} ({modName}): partial def"
      else
        failures := failures.push s!"{constName} ({modName}): opaque constant"
    if let .defnInfo defn := cinfo then
      if defn.safety matches .partial then
        -- a TOTAL def's compiler-generated `._unsafe_rec` execution
        -- helper is partial-safety by construction and never
        -- kernel-relevant; every other partial-safety def is refused
        let compilerHelper :=
          if let .str parent "_unsafe_rec" := constName then
            if let some (.defnInfo parentDefn) := env.find? parent then
              parentDefn.safety matches .safe
            else
              false
          else
            false
        unless compilerHelper do
          failures := failures.push s!"{constName} ({modName}): partial def"
    if (Compiler.getImplementedBy? env constName).isSome then
      failures := failures.push s!"{constName} ({modName}): has @[implemented_by]"
    if (getExternAttrData? env constName).isSome then
      failures := failures.push s!"{constName} ({modName}): has @[extern]"
    -- no metaprogramming in the math library: a constant whose
    -- signature or body reaches the `Lean.*` compiler API is a
    -- syntax/elaboration extension, never mathematics. Tactic-support
    -- namespaces under `Lean.*` whose contents are proved lemmas and
    -- data (referenced by `omega`/`grind` proof terms) are exempt.
    let metaRefs := cinfo.getUsedConstantsAsSet.toArray.filter fun n =>
      n.getRoot == `Lean && !metaExemptPrefixes.any (·.isPrefixOf n)
    unless metaRefs.isEmpty do
      failures := failures.push
        s!"{constName} ({modName}): metaprogramming (references \
          {metaRefs.toList} in the Lean.* compiler API)"
  -- check 3: the claim surface
  let mut claimDecls : Std.HashMap Nat (Array (Name × Name)) := {}
  for (constName, modName) in ours do
    if let some id := claimIdOf? constName then
      claimDecls := claimDecls.insert id ((claimDecls.getD id #[]).push (constName, modName))
  let ids := (claimDecls.keys.toArray.qsort (· < ·))
  let mut claims : Array ClaimEntry := #[]
  for id in ids do
    let members := claimDecls.getD id #[]
    let stmtName := claimDecl id "statement"
    let some (stmtInfo) := env.find? stmtName
      | failures := failures.push
          s!"namespace Collatz.L{id} has declarations but no statement"
        continue
    unless stmtInfo.type.isProp do
      failures := failures.push s!"{stmtName}: type is not Prop"
    -- the triple, with syntactic type checks
    let mut decls : Array (Name × Role) := #[]
    decls := decls.push (stmtName, .statement)
    let claimNm := claimDecl id "claim"
    if let some claimInfo := env.find? claimNm then
      unless claimInfo.type == .const stmtName [] do
        failures := failures.push
          s!"{claimNm}: type is not syntactically {stmtName}"
      decls := decls.push (claimNm, .claim)
    let refutationNm := claimDecl id "refutation"
    if let some refutationInfo := env.find? refutationNm then
      unless refutationInfo.type == mkApp (.const ``Not []) (.const stmtName []) do
        failures := failures.push
          s!"{refutationNm}: type is not syntactically ¬{stmtName}"
      decls := decls.push (refutationNm, .refutation)
    -- axiom set: union over the triple
    let mut axiomSet : NameSet := {}
    for (declName, _) in decls do
      for ax in (← collectAxioms declName) do
        axiomSet := axiomSet.insert ax
    -- kernel dependencies: the claim namespaces the triple's closure reaches
    let depends := collectClaimDeps env oursSet id (decls.map (·.1))
    -- Statement pretty-print under the pinned options, digested twice.
    -- `sha256` digests the body as printed: a named-parts statement
    -- renders as its part names, so an edit inside a part leaves it
    -- unchanged.  `sha256Unfolded` first delta-expands every definition
    -- in this claim's own `Collatz.L<id>` namespace, recursively, then
    -- applies the same pretty-printer and SHA-256, so an edit inside a
    -- named part moves it.
    let some stmtValue := stmtInfo.value?
      | failures := failures.push s!"{stmtName}: has no definition body"
        continue
    let format ← Meta.MetaM.run' (Meta.ppExpr stmtValue)
    let pretty := format.pretty ppWidth
    let unfolded ← Meta.deltaExpand stmtValue (fun n => claimIdOf? n == some id)
    let unfoldedFormat ← Meta.MetaM.run' (Meta.ppExpr unfolded)
    let unfoldedPretty := unfoldedFormat.pretty ppWidth
    let module := (members.find? (fun (n, _) => n == stmtName)).map (·.2) |>.getD .anonymous
    claims := claims.push {
      id, module, decls, depends
      axioms := axiomSet.toArray.qsort Name.lt
      statementPretty := pretty
      statementSha := Sha256.hex pretty
      statementShaUnfolded := Sha256.hex unfoldedPretty
    }
  return { failures, constantCount := ours.size, claims }

/-! ## The manifest -/

/-- Render the manifest. The `declarations` array is the `collatz
reflint` contract surface: exactly the claim-triple declarations
present in the corpus. -/
def manifestJson (ourModules : Array Name) (result : AuditResult) : Json :=
  let declarations := result.claims.flatMap fun c =>
    c.decls.map fun (n, _) => Json.str n.toString
  let claims := result.claims.map fun c => Json.mkObj [
    ("id", Json.str s!"L{c.id}"),
    ("module", Json.str c.module.toString),
    ("decls", Json.arr (c.decls.map fun (n, r) =>
      Json.mkObj [("name", Json.str n.toString), ("role", Json.str r.name)])),
    ("axioms", Json.arr (c.axioms.map (Json.str ·.toString))),
    ("depends", Json.arr (c.depends.map fun m => Json.str s!"L{m}")),
    ("statement", Json.mkObj [
      ("pretty", Json.str c.statementPretty),
      ("sha256", Json.str c.statementSha),
      ("sha256Unfolded", Json.str c.statementShaUnfolded)])]
  Json.mkObj [
    ("declarations", Json.arr declarations),
    ("claims", Json.arr claims),
    ("modules", Json.arr (ourModules.map (Json.str ·.toString))),
    ("ppOptions", Json.mkObj (ppOptionsList.map fun (n, v) => (n.toString, Json.bool v))),
    ("ppWidth", Json.num ppWidth)]

def manifestPath : System.FilePath := "Manifest.json"

/-- Per-claim rows of a manifest JSON, as `(id, compressed row)` pairs
-- the locality surface for staleness diffs. -/
def claimRowsOf (manifest : Json) : Array (String × String) :=
  match manifest.getObjVal? "claims" with
  | .ok (.arr rows) =>
    rows.map fun row =>
      let id := ((row.getObjVal? "id").toOption.bind (·.getStr?.toOption)).getD "?"
      (id, row.compress)
  | _ => #[]

/-- Print per-claim locality for a stale manifest: which claim rows
differ, which exist on only one side, and whether the drift is
confined to the non-claim fields. -/
def printManifestDiff (committed : String) (fresh : Json) : IO Unit := do
  match Json.parse committed with
  | .error _ =>
    IO.println "  committed manifest unparseable -- whole-file drift"
  | .ok old =>
    let oldRows := claimRowsOf old
    let newRows := claimRowsOf fresh
    let mut localized := false
    for (id, row) in newRows do
      match oldRows.find? (·.1 == id) with
      | none =>
        IO.println s!"  claim {id}: missing from the committed manifest"
        localized := true
      | some (_, oldRow) =>
        if oldRow != row then
          IO.println s!"  claim {id}: row differs from the committed manifest"
          localized := true
    for (id, _) in oldRows do
      if (newRows.find? (·.1 == id)).isNone then
        IO.println s!"  claim {id}: committed row has no regenerated counterpart"
        localized := true
    unless localized do
      IO.println "  claim rows identical -- a non-claim field moved \
        (declarations, modules, or pp pins)"

end Audit

open Audit Lean in
unsafe def main (args : List String) : IO UInt32 := do
  -- mode
  let mode ← match args with
    | [] => pure "audit"
    | ["--emit"] => pure "emit"
    | ["--check"] => pure "check"
    | _ => do
      IO.eprintln "usage: lake exe audit [--emit | --check]"
      return 2
  -- enumerate the corpus modules from the filesystem (the lakefile
  -- glob's set); run from lean/
  unless (← System.FilePath.isDir "Collatz") do
    IO.eprintln "audit: Collatz/ not found -- run from the lean project root"
    return 2
  let files ← leanFilesUnder "Collatz"
  let ourModules := (files.map moduleOfPath).qsort Name.lt
  -- import them all; a missing or broken module is a hard failure
  Lean.initSearchPath (← Lean.findSysroot)
  Lean.enableInitializersExecution
  let env ← importModules (ourModules.map ({ module := · })) {}
    (trustLevel := 1024) (loadExts := true)
  -- audit under the pinned options
  let coreCtx : Core.Context := {
    fileName := "<audit>", fileMap := default, options := pinnedOptions }
  let (result, _) ← (runAudit ourModules).toIO coreCtx { env }
  for failure in result.failures do
    IO.println s!"FAIL {failure}"
  -- manifest emit / check
  let mut manifestFailure := false
  if mode != "audit" then
    let rendered := (manifestJson ourModules result).pretty ppWidth ++ "\n"
    if mode == "emit" then
      if result.failures.isEmpty then
        IO.FS.writeFile manifestPath rendered
        IO.println s!"wrote {manifestPath}"
      else
        IO.println s!"FAIL not writing {manifestPath}: the audit is failing"
    else
      let committed ← try IO.FS.readFile manifestPath catch _ => pure ""
      if committed != rendered then
        IO.println s!"FAIL {manifestPath} is stale (run `lake exe audit --emit`)"
        printManifestDiff committed (manifestJson ourModules result)
        manifestFailure := true
  -- verdict
  let failed := !result.failures.isEmpty || manifestFailure
  IO.println s!"audited {result.constantCount} constants in {ourModules.size} modules, \
    {result.claims.size} claims: {if failed then "AUDIT FAIL" else "AUDIT PASS"}"
  return if failed then 1 else 0
