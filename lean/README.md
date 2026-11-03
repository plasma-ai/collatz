# The Lean kernel corpus

This directory is one lake project holding every machine-checked statement and
proof in the corpus. Its law is `docs/anatomy.md`; this file records the warrant
model and the operating instructions.

## Warrant model

**What a green gate certifies.** The gate has three parts:

1. `lake build` — the Lean kernel checks every proof in the corpus. The lakefile
   builds `Collatz/` by glob (`Collatz.+`): every module under `Collatz/`
   compiles unconditionally, so an unimported orphan module is impossible at the
   lake level. The same build kernel-checks Fidelity examples and runs `#guard`
   pins through the compiler and interpreter: a false pin fails the build, but
   the kernel never checks a pin and the audit never sees one. A build whose log
   reports a declaration using `sorry` fails the gate: the audit walks
   declarations, and an `example` leaves none, so that warning is the one place
   a `sorry` in an example, a Fidelity example included, shows. Before the
   build, the launcher reads the sources with two syntactic checks. The first
   refuses what could hide that warning, matching anywhere in a line, comments
   included: in a corpus module, a `set_option` line that mentions `sorry`, any
   spelling of the `warn.sorry` option, or `#guard_msgs`; in the lakefile, any
   `sorry`. The second refuses a `native_decide`, `decide +native` or
   `native :=` option inside an `example`, whose compiler axiom no declaration
   carries. It finds an example by its command line: a command starts on a line
   that begins in the first column with a command keyword or modifier, a `#`
   command, an attribute or a doc comment, and line comments are ignored.

2. `lake exe audit --check` — the audit walks **every constant originating in a
   `Collatz.*` module** (no roster, no opt-out, no silence) and fails unless
   each reaches the kernel through at most the three axioms of classical
   mathlib, plus the compiler axioms it admits under the rule below:

   - `propext` (propositional extensionality)
   - `Classical.choice` (the axiom of choice)
   - `Quot.sound` (quotient soundness)

   `sorryAx` (an unfinished proof) and any custom `axiom` fail the gate anywhere
   in the accepted closure `Collatz/`. The axioms `native_decide` mints are
   admitted as compiler axioms under one rule: the axiom originates in a
   `Collatz.*` module, its type is `e = true` for a `Bool` term `e`, and the
   audit's own compiled evaluation of `e` returns `true`; names and declaration
   ranges are observations, never the test, and the audit re-evaluates every
   such axiom on every run. Each declaration whose proof term uses admitted
   axioms prints one line before any failures,
   `NOTE <declaration> (<module>): <k> compiler axiom(s) evaluated true in <t>s`
   where `<k>` counts the axioms (`1 compiler axiom`, `3 compiler axioms`) and
   `<t>` is the wall-clock seconds of that declaration's evaluations, and the
   summary line counts the admitted axioms after the claim count
   (`K claims, C compiler axioms: AUDIT PASS`). An axiom of that shape whose `e`
   evaluates to `false` fails with `compiler axiom evaluates to false`; one
   whose `e` does not compile fails with
   `compiler axiom does not compile: <message>`; a `@[csimp]` attribute on a
   corpus constant fails with `has @[csimp]` (a `csimp` rewrite changes what
   compiled code computes without appearing in the kernel's dependency graph, so
   it could make a compiler axiom's re-evaluation circular); `Lean.ofReduceBool`
   and `Lean.trustCompiler` originate in Init and stay refused. The claim card
   of a proof with compiler axioms records `assumes: compiler` under
   `docs/compiler_trust.md`. Read the summary line: `AUDIT PASS` with a nonzero
   compiler-axiom count is a pass with a recorded assumption, and each audit run
   re-runs every compiled evaluation, so a large census adds its evaluation time
   to every gate and commit hook. The audit also rejects foreign primitives in
   our modules — `axiom` declarations other than admitted compiler axioms,
   `unsafe` constants, `opaque` constants, `partial def`s, `@[implemented_by]`,
   `@[extern]`, `@[csimp]`, and any reference to the `Lean.*` compiler API
   (metaprogramming) other than the parser descriptions and expanders of syntax
   macros (`syntax`, `notation`, `macro`, `macro_rules`) — refuses a corpus
   module that imports a non-corpus module of this repository (the audit library
   under `Audit/`), whose constants a statement's surface would record by name
   and type only, never expanded — and checks the claim surface (below), and
   verifies the committed `Manifest.json` is fresh.

3. The self-test stamp matches the audit source, toolchain and dependency pins,
   self-test harness, and refusal fixtures. The in-place gate checks only that
   the stamp is current; only a passing self-test writes it, and the clean gate
   reruns the full refusal suite. A changed bound input requires the full
   refusal suite again.

**What the gate does not certify.** A statement-shell `def` passing the audit
certifies only that the *definition* is axiom-clean, never that the statement
holds: only the presence of `claim` (a kernel-checked proof of `statement`)
warrants `proved`. And no machine check certifies that a Lean statement means
what its wiki prose says — that is the statement-fidelity audit, an independent
mathematical assessment, made bounded by the structure below.

**The assumed surface.** For a kernel-only proof the only code taken as given is
this project's one small, reviewed executable (`Audit/`, lib `CollatzAudit`),
which sits atop the compiler's own `collectAxioms`; the kernel guarantee itself
comes from `lake build`. A compiler-assumed proof also takes as given the Lean
compiler, interpreter and runtime that evaluated each admitted `e`, and the
toolchain and Mathlib binaries as distributed; `docs/compiler_trust.md` lists
them. The math library (`Collatz/`) contains no metaprogramming beyond syntax
macros: tactic shorthands that rewrite syntax into tactics the kernel then
checks, and never touch the environment or run elaboration code.

## The claim surface

Every claim with a Lean claim surface carries a rigid triple in
`namespace Collatz.L<id>` (id-keyed and area-free — the id is the identity; the
folder is a view). One disclosed exception: fragment landings — proved cards
whose kernel scope is narrower than their statements land their disclosed
fragments outside any claim namespace, with no triple, no manifest claim
surface, and an empty `lean:` cell on the card, whose standing prose names the
fragment (the `lean:` rule in `docs/anatomy.md`). The tree holds five: L224 in
the Wall area (plain `namespace Collatz`; see `docs/lean_wall_layout.md`), the
L393 and L581 landings in G2Divergence (plain `namespace Collatz`; the L393 card
describes the shape, and each module but `SharpHeadroom.lean` opens with a
header stating its covered scope), and L690's `KeyholeRigidityCore.lean` in
SpinePotential (`namespace Collatz.KeyholeRigidity`; described on the L690
card), and L977's reductions and source theorems in ModelsComputation
(`namespace Collatz.CtCycleFiniteness`, in the L977 claim folder; each module
opens with a header stating its part, and `Main.lean` states what is left
prose-side). The triple:

- `def Collatz.L<id>.statement : Prop` — always present; the one semantic
  anchor. Multi-part statements are conjunctions of *named* part defs, never
  anonymous nests.
- `theorem Collatz.L<id>.claim : L<id>.statement` — present iff proved. Its type
  must be *syntactically* the constant `L<id>.statement`, so statement drift is
  a type error.
- `theorem Collatz.L<id>.refutation : ¬ L<id>.statement` — present iff refuted.

An independent reviewer auditing a claim statement reads `Collatz/Core.lean`
(and its `Core/` leaves), the claim's `Statement.lean`, its `Fidelity.lean` pins
when present, and the manifest pretty-print — never a proof file.

Layout: one area directory per `wiki/theory/` area (CamelCase of the stem), one
claim folder per lean-bearing wiki claim (`Collatz/<Area>/L<id>_<CamelSlug>/`
with `Statement.lean`, `Proof.lean` when proved, `Fidelity.lean` when the claim
carries statement-correspondence pins — pins of the correspondence between the
Lean statement and the card's prose (kernel-checked examples, compiler-evaluated
`#guard`s), which the statement-fidelity audit reads; the audit's own product is
the record under the card's `evidence/verify/`, and the file's presence warrants
neither an audit nor a tier (statement-only shells and fragment landings may
never carry one) — extra leaves free). Two disclosed exceptions to that layout:
`Wall/L261_CfLadderFloors/` is the one claim folder whose name is not the
CamelCase of its card slug (`theory/wall/wallb/d1/L261_cf_ladder`); the card's
standing prose and `docs/lean_wall_layout.md` name the folder.
`SpinePotential/L527_G1TowerKill/Proof.lean` holds auxiliary kernel-proved
content for the open claim L527 — no `claim`, as its header says — and is
imported by L315's `Proof.lean` and L601's `Minimal.lean`; as everywhere, the
presence of `claim`, not a file name, warrants `proved`. Shared vocabulary lives
in plain `namespace Collatz` with mathlib naming conventions: `Collatz/Core/`
corpus-wide (frozen; extending it is a corpus-level decision), area
`Common.lean` when a third claim in the area needs it, and area-level interface
modules in plain `namespace Collatz` that connect landed fragments to the filed
vocabulary without adding a claim surface — in `G2Divergence/`,
`OddPointExtraction`, `OddPointFullOrbit`, `OrbitDivergence` and
`L581OrbitInstance` serve the L393 and L581 fragments, the L325 package and the
L683 triple, and each module's header states what it bridges and what it does
not prove.

A `Fidelity.lean` may include conditional checks whose hypotheses name a
correspondence the pins do not prove. Such a theorem establishes only its stated
implication: it neither discharges its hypotheses nor certifies whole-statement
fidelity, and the claim's verification record names which checks are conditional
and what evidence supports the correspondence.

## The manifest

`Manifest.json` is generated by `lake exe audit --emit`, committed, and
freshness-checked by `--check` (any diff fails). Per claim it records the triple
declarations present with roles, the axiom set, the compiler axioms (`compiler`:
one record per admitted axiom the triple's closure reaches and per declaration
that uses it, with that declaration and its module; the `axioms` set stays
complete, minted names included), the source module, the direct kernel
dependency ids (`depends`), and the statement's pretty-print under the pinned pp
options recorded in the manifest itself, with two SHA-256 digests of that
rendering: `sha256` digests the `statement` body as printed, so for a
named-parts statement it renders only the part names and does not move under an
edit inside a part; `sha256Unfolded` first delta-unfolds every constant in the
claim's own `Collatz.L<id>` namespace and so is the one that reflects an edit
inside a named part. A statement is still identified by path and date, never by
either digest (`docs/anatomy.md`), and neither digest tracks constants in the
shared `Collatz` namespace. The `surface` object beside them closes that gap:
its `sha256` digests a canonical serialization of the statement's definitional
closure — the walk from the statement's type and value through every corpus
constant it reaches, shared namespace and claim-local alike, taking a
definition's type and value, an inductive's type and constructors, and a
theorem's type alone, never a proof. The walk stops at the Mathlib boundary,
where each constant outside our modules enters by name and type and is not
expanded; `constants` and `external` count the corpus constants expanded and the
boundary constants recorded. Binder names are omitted, so an alpha-rename moves
nothing, while an edit inside any definition a statement reaches moves its row
and a toolchain or Mathlib bump moves every row into the full re-check. The
refusal suite under `scripts/selftest/` cannot exercise the surface check, since
a fixture adds a probe module and cannot change an existing definition. Clause
(b) of the carry-forward rule (`docs/verification.md` "Exact subjects and
durable evidence") holds when (1) the claim's committed row on the new tree,
surface included, equals its row on the bound tree over every field both rows
carry except `module`, (2) `--check` passes on the new tree (so the committed
row is the live one; `--check` compares a tree only with a fresh render of
itself and never sees the bound tree), (3) the card's statement field is
unchanged and (4) no toolchain or Mathlib pin changed; the root
`scripts/claim_carry_forward.py` computes conditions (1), (3) and (4) between
two trees without Lean, in two legs when the bound tree's row predates the
surface field, and condition (2) is the gate's part. Pretty-print churn at
toolchain bumps is accepted: visible, diffable, reviewable. The top-level
`compiler` array holds the same records for the whole corpus, one per admitted
axiom and per declaration that uses it, so a result without a claim row is still
visible; an admitted axiom that no declaration uses has no record, though the
summary line counts it. A kernel-only corpus writes `"compiler": []` in every
row and at top level. The `declarations` array is the cross-check surface the
repo-level reference linter (`collatz reflint`) joins against claim frontmatter
(`lean:` fields, tiers) in `wiki/theory/`; reflint also gates each row's
`depends` against the claim page's `depends_on` disclosure and joins each row's
`compiler` list to the card's `assumes: compiler` in both directions.

`lake exe audit --print` writes the same rendering to standard output, after the
audit's report lines and before its verdict line, whether or not the audit
passes (it exits 1 on a failure), and neither reads nor writes the file; the
self-test reads a probe's rows this way.

## Building

```sh
cd lean
lake exe cache get   # fetch mathlib binaries -- never build mathlib from source
LEAN_NUM_THREADS=4 lake build
LEAN_NUM_THREADS=4 lake exe audit --check
```

Lake compiles one module per worker thread of its Lean runtime, and
`LEAN_NUM_THREADS` sizes that pool. Memory grows with the thread count: a full
build at `LEAN_NUM_THREADS=4` needs about 20 GiB (a peak of 19.43 GiB, measured
on 2026-09-22), and the default of one thread per CPU can take most of a
machine's memory. `scripts/gate.sh` and `scripts/audit_selftest.sh` export the
variable with default 4 before any Lake command, and each refuses a value that
is not a positive whole number (exit 2); a manual build sets it the same way.
Lower the thread count to fit the machine, and start a build only when the
memory it needs is free; a second build at the same time needs as much again.

`scripts/gate.sh` runs the build and audit in place and additionally checks that
the audit self-test stamp matches the audited surface. The root
`uv run --no-sync collatz gate --lean` uses this same shell gate. In-place
validation requires an already compiled Mathlib cache; a missing root object at
`.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean` (or the older
`lib/Mathlib.olean` location) fails before any build, with instructions to fetch
the cache. A present sentinel does not prove that the whole cache is current or
complete; Lake's trace checks detect stale or partial build state. Run
`lake exe cache get` after pin changes before requesting the gate. If the stamp
is missing or stale, run `scripts/audit_selftest.sh` and inspect its result. The
tier law in `docs/anatomy.md` requires the clean-checkout form, run by a
non-author, at every tier-2 promotion; it archives a revision to a temp dir,
fetches its binary cache, checks the cache sentinel, and then hands the archived
tree to its own launcher, which runs those checks end-to-end against the tree's
own audit and stamp, and to its own self-test harness, which reruns the full
refusal suite there:

```sh
scripts/gate.sh --clean [rev]   # default rev: HEAD
```

Unknown flags and extra arguments fail before any build. Uncommitted changes are
not part of a clean revision check: the calling launcher only archives the
revision, fetches its cache and checks the sentinel, so an old revision runs
under its own launcher. The validated-tree receipt that the root gate's
`--lean-if-changed` reads is a gate convenience and never an acceptance record;
a tier-2 warrant is bound to the Lean tree that its dated non-author clean gate
checked and carries forward over later changes to the Lean build inputs while
the ordinary gate passes and the claim's statement is unchanged in meaning
(`docs/verification.md`). The warrant also carries forward, whatever a record's
own wording, when a change touches only Markdown, license texts or attribution
records under `lean/`, or only comments in a Lean file (`docs/verification.md`).
See [docs/tools.md](../docs/tools.md) for the receipt contract.

Toolchain and mathlib pins (`lean-toolchain`, `lakefile.toml`,
`lake-manifest.json`) move only by explicit corpus-level decision, never as a
side effect of other work.

### Expected build profile

With the mathlib cache in place, fresh corpus builds take minutes. The main
kernel-computation leaves provide useful scale anchors: the `L261`
cell-certificate leaf takes a few minutes, the `L224` table leaf tens of
seconds, and the `L260` census leaf seconds. The `L715` positive-density proof
adds a large analytic development of roughly 390 modules; with the mathlib cache
in place it compiles in minutes and rebuilds no mathlib targets.

These timings give scale, not a universal bound: hardware, parallelism and cache
state affect the total. Incremental builds reuse unaffected modules, so ordinary
edits rarely pay for the whole corpus. Fetch mathlib binaries before building,
and use a warm copy of the complete `lean/.lake` tree for new worktrees when
available, with matching toolchain and dependency pins. The thread cap trades
wall-clock for memory: an incremental gate compiles nothing and is unaffected,
while a fresh full build takes longer at fewer threads.

## The audit self-test

The audit's value is its refusals, so those refusals are themselves tested.
`scripts/audit_selftest.sh` injects one probe module per fixture
(`scripts/selftest/`): seventeen refusals — sorried proof, custom axiom, a
compiler-shaped axiom evaluating to false, a compiler-shaped axiom that does not
compile, `@[csimp]`, unsafe constant, opaque constant, partial def,
`@[implemented_by]`, `@[extern]`, metaprogramming, four malformed claim triples,
stale manifest, a corpus module importing the audit library
(`audit_import.lean`) — each of which the audit must fail with its expected
message; two admit fixtures (`-- MODE: admit`): a `native_decide` proof that the
audit must pass with its expected NOTE line
(`... 1 compiler axiom evaluated true`), and a proof by a tactic macro
(`macro_admitted.lean`) that it must pass; one print fixture (`-- MODE: print`,
`compiler_record.lean`, a `native_decide` claim and a claim that uses it) that
the audit must pass under `--print` with its expected lines, and whose printed
manifest must hold the minted axiom's compiler record, naming the declaration
whose proof term uses it, in both claim rows and in the top-level array; then
the unmodified corpus must pass. A fixture may carry several `-- EXPECT:` lines,
and each must appear in the output. The harness places each compiler record by
reading the printed manifest's structure with `python3`, never by matching its
text, against the fixture's `-- RECORD: <claim id or top> <declaration>` lines;
a row or array those lines leave unnamed must hold no record from the probe, and
a print fixture without them fails. Run it after any change to `Audit/`, the
self-test harness, a fixture, and at every toolchain or mathlib bump — a bump
that silently disarms a check is exactly what it exists to catch. It refuses a
cold compiled cache or an existing probe path, including a symlink, before
injecting source. It rebuilds and re-imports the corpus once per fixture
(minutes, not seconds), removes the injected probe on exit, and rewrites the
stamp only after every refusal, the admit and print fixtures and the control
pass. It takes the stamp's digest before the first fixture and again after the
control, and writes the first only when the two match, so an input edited during
the run is never certified. The clean gate runs the archived revision's own
harness the same way. Ignored build state may change on any run.

The stamp records the refusal-tested surface, not a test of the gate launcher or
digest helper. Root Python tests cover those shell workflow contracts; changes
to either helper still require their relevant checks and a full gate.
