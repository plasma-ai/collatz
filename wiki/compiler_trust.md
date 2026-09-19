---
name: compiler_trust
desc: |
  Label, house, audit, record, replay, and display Lean results that rely on
  compiled evaluation, outside the accepted kernel closure and without tier-2
  credit.
tags: []
sources: []
created: 2026-09-18T23:36:34Z
updated: 2026-09-18T23:36:34Z
---

# compiler_trust

## The label and its assumptions

A **labeled compiler-trusting intermediate** is a Lean result whose dependency
closure reaches a compiler-trust axiom, defined under the labeled audit below.
Under the pinned toolchain, `native_decide` compiles the decision procedure of a
closed proposition, runs it, and on `true` adds one ordinary axiom per call. The
axiom is named after the declaration with the infix `_native.native_decide.ax`
and a counter, its type is `e = true` for the evaluated `Bool` term `e`, and the
proof term applies `of_decide_eq_true` to it; `decide +native` mints the same
shape under a `_native.decide.ax` infix. The older `Lean.ofReduceBool` and
`Lean.trustCompiler` are deprecated in this toolchain and appear in no minted
proof. The contract does not depend on these names, on how many axioms a proof
mints, or on which command minted them; another toolchain may change all three.

Such a result is not a kernel proof. The kernel checked only that each axiom is
well typed and that the rest of the proof follows from it; the equality itself
was established by the compiler, the interpreter, and the runtime that evaluated
`e`. The result earns no tier-2 credit, does not belong in the accepted closure
`lean/Collatz/`, and changes no claim status or tier by itself. The universal
audit continues to reject every such artifact in the accepted closure, and its
refusal fixture stays a refusal.

The owner ruled that `native_decide` may be used when it saves substantial time
or effort, provided the assumptions are explicit. Prefer kernel evaluation
unless compiled evaluation saves substantial time or effort; the accepted
closure already carries kernel-evaluated finite checks at scale. Before writing
a compiler-trusting module, state on the owner page which kernel route was
considered and what it would cost in time and effort. A substantial saving
justifies the label; a preference does not.

No Collatz claim currently uses a compiler-trusting intermediate, and
`lean/CompilerTrust/` does not exist until the first one creates it. The first
consumer follows this page's procedure with one local limit: `collatz reflint`
fails a `status: proved` card whose surface has no `claim` declaration under
[[lean_authoring]], so the `status: proved` option under display and citation
below is unavailable here. Until the linter accepts a statement pin backed by a
filed record, such a claim stays `status: open` at tier 0 with the label in its
standing line. The kernel-route cost statement above belongs on its owner page,
not here.

Beyond the kernel, a compiler-trusting result trusts:

- the Lean compiler that turned `e` and everything it calls into executable
  code, including `csimp` rewrites and `implemented_by` and `extern`
  substitutions in Init, Std, Lean, and Mathlib;
- the interpreter and runtime of the pinned `lean` executable, including
  arbitrary-precision arithmetic, arrays, strings, memory management, and its
  preference for native symbols already present in the process;
- the toolchain binaries and the Mathlib binary cache as distributed for the
  pinned Lean version and Mathlib revision, not rebuilt from source;
- the decision procedures and checker functions whose compiled evaluation
  returned `true`, as compiled rather than as kernel-reduced terms;
- the host that ran the replay.

A committed revision identifies what a record describes; it does not show that a
run occurred. Someone able to replace both a record and its review can forge it;
the repository does not defend against that, as for every filed report. No
hermetic run and no immunity to future Lean changes is claimed. The strategy is
pinned versions, explicit computational assumptions, revision-bound evidence,
and revalidation after every upgrade.

## Library and imports

Compiler-trusting modules live in `lean/CompilerTrust/`, a separate library of
the same Lake project, so one toolchain, one dependency pin set, and one Mathlib
cache serve both libraries while the accepted closure keeps its rules and the
universal audit gains the one refusal below. Declare it in `lean/lakefile.toml`
beside the accepted library, with its own audit executable, and leave
`defaultTargets` unchanged:

```toml
[[lean_lib]]
name = "CollatzCompilerTrust"
globs = ["CompilerTrust.+"]

[[lean_lib]]
name = "CollatzCompilerTrustAudit"
globs = ["CompilerTrustAudit.+"]

[[lean_exe]]
name = "compiler_trust_audit"
root = "CompilerTrustAudit.Main"
supportInterpreter = true
```

A plain `lake build`, `lean/scripts/gate.sh`, `collatz gate --lean`,
`lake exe audit`, and `lean/Manifest.json` never build or audit a library
module; a green gate certifies nothing about it. Create the library with its
first consumer. Adding it changes `lakefile.toml`, the universal audit and its
fixtures, all inputs to the refusal-suite digest, so run
`lean/scripts/audit_selftest.sh` before the next gate and extend the
[Lean README](../lean/README.md) in the same change. Build outputs stay in the
ignored `lean/.lake/`.

The import direction is fixed. Library modules may import accepted modules and
Mathlib. No module under `Collatz/` imports a library module, or a plain
`lake build` would replay compiled evaluations in every ordinary build. Extend
the universal audit to fail when, after importing every module under `Collatz/`,
the environment contains a module whose name begins with `CompilerTrust`, and
add to `lean/scripts/selftest/` a refusal fixture that imports a small library
module that builds quickly. Keep everything provable without compiled evaluation
in the accepted closure; the library holds the computational obligations and the
theorems that assemble them. Generators of literal data and their exact inputs
live with the mathematical owner under `evidence/` as [[evidence]] requires; the
library holds the generated sources.

Every intermediate proves a statement declared in the accepted closure. For a
claim, `def Collatz.L<n>.statement : Prop` lives in `lean/Collatz/` as
statement-only coverage under [[lean_authoring]], and the library proves

```text
theorem CompilerTrust.L<n>.claim : Collatz.L<n>.statement
theorem CompilerTrust.L<n>.refutation : ¬ Collatz.L<n>.statement
```

with the type syntactically the statement constant, as the universal audit
requires of accepted proofs. The claim page pins `lean: Collatz.L<n>.statement`;
the `lean` field never names a library theorem. A source-owned result states
`def Collatz.Library.<Source>.<result> : Prop` in its source-local accepted
module and proves `theorem CompilerTrust.Library.<Source>.<result>` of that
type; the labeled audit pairs the two by suffix.

## The labeled audit

`lake exe compiler_trust_audit`, run from `lean/` after building the library, is
the library's own audit. It awards nothing and writes no manifest. It enumerates
every `.lean` file under `CompilerTrust/` and `Collatz/` from the filesystem and
imports every module; a missing or broken module fails. It:

- collects the transitive axioms of every constant originating in the library.
  Each must be `propext`, `Classical.choice`, `Quot.sound`, or a
  **compiler-trust axiom**: an axiom constant originating in a `CompilerTrust.*`
  module whose type is `e = true` for a closed `Bool` term `e`. Every other
  axiom fails, including `sorryAx` and any axiom declared outside the library;
  the deprecated `Lean.ofReduceBool` and `Lean.trustCompiler` fail by this shape
  rule, not by name;
- re-evaluates every compiler-trust axiom: it compiles and runs `e` under the
  pinned toolchain and fails unless the result is `true`, so each admitted axiom
  asserts exactly an evaluation the audit itself observed. An axiom whose `e`
  fails to compile, evaluates to `false`, or is not a closed `Bool` term fails.
  A hand-written `axiom` command can declare the same shape, so the shape alone
  does not show that compiled evaluation ever ran; the re-evaluation does;
- applies the universal audit's remaining refusals: no `unsafe`, `opaque`, or
  `partial` constants, no `implemented_by` or `extern`, no non-exempt `Lean.*`
  references;
- repeats the import check: fails if the accepted modules' import closure
  contains a library module;
- checks that every `CompilerTrust.L<n>.claim` or `.refutation` has the
  syntactic type above and that `Collatz.L<n>.statement` exists, and fails if
  `Collatz.L<n>.claim` or `.refutation` exists beside it, since a superseded
  intermediate is removed;
- pairs every `CompilerTrust.Library.*` theorem with the accepted constant of
  the same suffix, fails unless the theorem's type is syntactically that
  constant, and reports theorems without a counterpart, which no record cites as
  a result;
- reports, for each `CompilerTrust.L<n>` namespace, the other claim namespaces
  its closure reaches, for the owner's `depends_on` disclosure; the reference
  check does not read this report;
- reports every **computational obligation**, a constant whose own proof term
  references a compiler-trust axiom directly, with its parent declaration when
  it is an auxiliary constant, and its module. Each row also carries the
  obligation's type pretty-printed under the pinned options recorded in the
  report and the axioms it references. The audit reports the axioms every other
  constant inherits, and reports without failing the constants that reach none,
  which the author moves to the accepted closure.

Classification is structural and, for each axiom, semantic. Names, declaration
ranges, and counts are observations recorded to join the report to the record,
never criteria. A constant that reaches a compiler-trust axiom through any path
inherits the label, including through private helpers and source-owned results;
an unused theorem in the same namespace taints nothing.

The audit's source under `lean/CompilerTrustAudit/` is outside the universal
refusal-tested digest. Create its own refusal fixtures under
`lean/scripts/compiler_trust_selftest/` and its stamp beside them as
`lean/scripts/compiler_trust_selftest.stamp`, mirroring the universal suite,
with the library, covering each refusal above; rerun that suite when the audit
source, a pin, the self-test harness, or a fixture changes, as the universal
suite requires. A replay fails on a missing or stale stamp, and each record
names the committed revision, which fixes the audit source and its stamp, so a
reviewer knows which checker ran and which refusals it was shown to make.

## The verification record

Each computational obligation has one row in exactly one verification record. A
record may cover every obligation of one owner that shares the same replay. It
lives with the mathematical owner as `evidence/verify/<record_name>/_index.md`
with linked attachments, one folder per record, indexed by
`evidence/verify/_index.md` and shaped like the existing native records under
[[evidence]] and [[math_authoring]]. A record is filed when every part below is
present, including the review. It records:

- **The claim.** The owner page, the L-number or source result label, the exact
  statement constant, whose text the committed revision fixes, the library
  theorem's full name and module, and the audit's confirmation that its type is
  that constant.
- **The code.** The committed revision, which fixes every library module and
  generator together with `lean/lakefile.toml`, `lean/lean-toolchain`, and
  `lean/lake-manifest.json`; and the generator parameters.
- **The toolchain.** The Lean version and Mathlib revision that the committed
  pins name.
- **The inputs.** Every finite input and certificate the obligations consume,
  with role, provenance, and path at the committed revision under
  `evidence/assets/` or its canonical source home. A hash appears only for an
  input whose owner page declares it gold (never to be changed) and says why,
  such as the finite input pair each L369 symbolic certificate binds by hash,
  listed among the gold pins of [[verification]] with its reason, and for bytes
  the repository does not own.
- **The native components executed.** The labeled assumption that the toolchain
  binaries and the Mathlib cache are trusted as distributed. The record does not
  establish that they were built from their sources or enumerate the primitives
  that ran; where source-to-binary provenance is unknown, it says so.
- **The audit report.** The labeled audit's output, which records whether the
  refusal stamp was current; the committed revision fixes the audit source. Each
  obligation row names the obligation, its module, its type pretty-printed under
  the audit's pinned options, the compiler-trust axioms it references, and the
  inputs it consumes. Axiom names and counts are observations, not the
  interface.
- **The replay receipt.** The exact commands, working directory, revision,
  observed exit codes and summary lines, wall time, the runner's role, and where
  the complete build log is kept and its size; the log stays in working storage
  under [[tools]].
- **The review.** An independent report by a reviewer distinct from the author,
  stating the statement fidelity checked, the sources, generators, and inputs
  read, the receipt and any transcript inspected, an independent `#print axioms`
  of every library `claim` or `refutation` theorem compared with the audit
  report, the assumptions above, the reason the kernel route was not taken, the
  verdict, and its limitations.

A record copies and hashes nothing the committed revision fixes: it names the
statement constant, modules, generators, and inputs by path at that revision.
The owner ruled that a live open-source repository should not byte-hash files
unless they are gold, never to be changed; a record names the commit it reviewed
and the paths, with line ranges and reading depth where it has them, under
[[verification]]. A downloaded paper or upstream archive keeps one fingerprint
line in its `_index.md` digest; generated files keep whatever the tooling
writes; anything else that stays pinned must say on its page why it is gold (a
major result, or a stated need), and today only the gold pins of
[[verification]] do. The refusal stamp is such a generated file. The review is a
focused assessment under [[verification]]: it certifies the intermediate's
fidelity to its statement and the identity of what was replayed, not the
compiler and not an informal argument that consumes the result. Identify the
runner and reviewer by role; a record names no person, session, or agent
harness. Every attachment resolves from an ordinary clone. A record is a living
page, not frozen by pinning its bytes: a new replay updates it in place with the
new revision and results, a hygiene edit may correct it, and git history keeps
the earlier state. An assessment is never rewritten to describe a run or review
that did not happen. The owner page's standing line says whether the current
sources are the replayed revision's.

## Display and citation

Tiers, statuses, `standing`, `lean`, `depends_on`, `lean/Manifest.json`, and the
ledger are unchanged. No field names the intermediate; the label is prose. The
owner page's current standing carries one line that says **labeled
compiler-trusting intermediate**, names the library theorem, links the record,
and says whether the current sources are the replayed revision's. Until a record
is filed, the theorem is unreplayed library source: the standing line says so,
carries no label, and nothing cites the theorem as an intermediate.

The tier stays what the recorded evidence warrants. An author may record
`status: proved` at tier 0 once the record is filed and the intermediate,
together with the accepted statement, is a complete author-recorded argument;
the standing line carries the label. Tier 1 requires the whole-claim report of
[[verification]], including its structurally different reproduction for
computational batches; the report may cite the record as its computation
evidence but is not replaced by it. Tier 2 requires a kernel-only proof in the
accepted closure; no record, replay, or review substitutes for it.
`collatz reflint` sees only the statement pin.

A research page may mention the intermediate as qualified local formal evidence,
linking the owner page. It must not present it as a kernel proof, an accepted
project solution, or a source-backed bound, and must not change the page's
`status`. Later work cites the owner page and the record. A Lean consumer lives
in the library and inherits the label. An informal consumer lists the
intermediate as an explicit premise, carries the label in its own standing, and
treats it as an established tier-1 premise only when the intermediate itself
holds tier 1 under [[verification]]. `depends_on` records L-to-L consumption as
before, including the namespaces the labeled audit reports.

## Replay admission and invalidation

Producing or refreshing a record requires a replay by a non-author on the
committed revision under the pinned toolchain. Archive the committed `lean/`
subtree of that revision, as `lean/scripts/gate.sh --clean` does, and fetch the
Mathlib cache. Run `lean/scripts/compiler_trust_selftest_digest.sh`, compare its
digest with the stamp, and record the comparison in the receipt; a stale stamp
yields no record. This mirrors the universal gate's stamp check: the stamp is a
generated file the tooling writes, and refusing on a stale one guards the
refusal tests, not a pinned page. Before the build, regenerate every generated
module from the retained inputs and parameters and record that the bytes match
the committed sources; a mismatch yields no record. Then build the accepted
modules the audit imports, build the library, and run the labeled audit:

```bash
lake exe cache get
lake build
lake build CollatzCompilerTrust
lake exe compiler_trust_audit
```

File the replay receipt with the record; the full build log stays in working
storage, and the receipt says where and how large it is. A replay observes one
build of the library on that host; it is evidence about that run only. A failed
build, a false evaluation, a timeout, a crash, a regeneration mismatch, or a
stale stamp yields no record. A working-tree build, a cached success, or an
author's run does not admit one.

A record is valid for the committed revision it names. A change between that
revision and the current one to `lean/lean-toolchain` or
`lean/lake-manifest.json`, or to the `[leanOptions]`, `[[require]]`, or library
`[[lean_lib]]` entries of `lean/lakefile.toml`, invalidates every record until a
new replay under the new pins refreshes it; an edit elsewhere in the lakefile is
reconciled as a mechanical change under [[verification]]. A change to a named
library module, generator, input, statement constant, or accepted module the
library imports invalidates the records of the affected obligations.
`git diff <revision> HEAD -- <paths>` over the paths a record names shows
whether anything changed; a person reads it, and no program refuses to run
because a hash recorded on a page changed. The minted axioms may change with the
toolchain, so the labeled audit is rerun and its report re-reviewed. The
fidelity comparison may be carried forward only when the statement, module
sources, and inputs are unchanged since the reviewed revision, the Mathlib
definitions the statement and checkers use are unchanged in meaning, and the new
review says so. Mark affected standing lines as pending replay; never leave an
old success in place. Do not lower the pinned Lean version to reduce the number
of minted axioms. Replays are expensive and stay outside a plain `lake build`,
the gate, and every ordinary check; run them only under an explicit commission.

Invalidation changes records, not tiers. A claim whose complete argument is the
intermediate carries `standing: stale` from invalidation until a new replay
refreshes the record. A tier-1 verdict stands on its report's own reviewed
revision and structurally different reproduction; a tier-2 promotion needs the
kernel proof regardless.

## Supersession by a kernel proof

A kernel-only proof of the same statement constant belongs in `lean/Collatz/` as
`Collatz.L<n>.claim` or `.refutation` under [[lean_authoring]]: universal audit,
manifest, non-author clean gate, and the independently graded fidelity audit for
tier 2. It supersedes the intermediate. Remove the superseded modules from the
library, move the `lean` pin to the proof, and update the owner page's standing
line to name the kernel proof; the labeled audit fails while both proofs exist.
The record stays with a superseding standing line; its assessment still
describes the replay that happened and is not rewritten. Consumers drop the
label only when no compiler-trusting premise remains. A kernel proof of a
different statement supersedes nothing.
