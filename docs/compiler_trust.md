---
name: compiler_trust
desc: |
  Record a Lean proof that uses `native_decide` as an accepted proof with the
  compiler as a stated assumption: the audit rule, the manifest fields, the
  claim card, the views, and the pass owed at problem closure.
tags: []
sources: []
created: 2026-09-18T23:36:34Z
updated: 2026-10-19T19:46:06Z
---

# compiler_trust

***

## The policy

A Lean proof in the accepted closure `lean/Collatz/` that uses `native_decide`
is an accepted proof, and the compiler it relies on is recorded as an assumption
in the three places a reader looks: the claim's row of `lean/Manifest.json`, the
claim card, and both generated views. The pass that removes `native_decide` is
owed only when a full problem is closed on such a proof; until then it is a
recorded obligation, not a gate.

Prefer kernel evaluation; use `native_decide` where, in the author's judgment,
it saves substantial time or effort. That preference is the author's judgment,
disclosed on the card in the clause that follows the compiler sentence (see "The
claim card and the views"), not a condition a grader applies: no leg of the tier
contract grades it, and the card states no kernel-route cost and no threshold.

Where the law says "kernel proof" of an accepted claim it names the Lean proof
in the accepted closure; a compiler-assumed proof is one whose card carries
`assumes: compiler`, and the kernel checked every step of it except the
equalities its compiler axioms assert.

## What `native_decide` mints

Facts of the pinned toolchain, recorded as observations and never as criteria:

- `native_decide` compiles the decision procedure of a closed proposition, runs
  it, and on `true` adds one ordinary axiom per call (`Lean/Meta/Native.lean`,
  `nativeEqTrue`): inside `withoutModifyingEnv` an auxiliary definition holding
  the `Bool` term `e` is added with `addAndCompile` and run with `evalConst`;
  the axiom has type `e = true`, is not unsafe, and carries the universe
  parameters collected from `e` and optionally a declaration range. The proof
  term applies `of_decide_eq_true` to the axiom.
- The axiom is named after the declaration with the infix
  `_native.native_decide.ax` and a counter
  (`<decl>._native.native_decide.ax_<n>` as observed); `decide +native` mints
  the same shape under a `_native.decide.ax` infix. One axiom is minted per
  call.
- An axiom constant carries its name, universe parameters, type, and unsafe flag
  only; there is no origin field, and declaration ranges are a public API. A
  hand-written `axiom` command can therefore reproduce the name, the range, and
  the shape of a minted axiom, so none of them shows that compiled evaluation
  ever ran.
- The deprecated `Lean.ofReduceBool` and `Lean.trustCompiler` originate in Init
  and appear in no minted proof.
- `@[csimp]` theorems change what compiled code computes without appearing in
  the logical dependency graph. A corpus `@[csimp]` theorem proved with a
  compiler axiom would make that axiom's re-evaluation circular, so the audit
  refuses `@[csimp]` on corpus constants (see "The audit rule"). Imported
  `csimp` theorems are trusted with the rest of the compiler, not audited.

## What is trusted

Beyond the kernel, a compiler-assumed proof trusts:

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

## The audit rule

The universal audit admits compiler axioms by one rule:

> An axiom is admitted iff it originates in a corpus module, its type is
> `@Eq Bool e Bool.true` for a `Bool` term `e`, and the audit's own compiled
> evaluation of `e` returns `true`. Every other axiom fails: `sorryAx`, an axiom
> of any other type, an axiom of this shape whose `e` fails to compile or
> evaluates to `false`, and every axiom declared outside the corpus modules
> other than `propext`, `Classical.choice` and `Quot.sound`.

`e` is closed automatically: an axiom's type has no free variables and no
enclosing binder. Universe parameters on `e` are carried into the evaluation as
`nativeEqTrue` carries them. A hand-written axiom of the shape is admitted
exactly when it asserts an evaluation the audit observed;
`axiom foo : decide False = true` fails. The deprecated `Lean.ofReduceBool` and
`Lean.trustCompiler` originate in Init, so the forbidden-axiom check refuses
them. Admission is by shape plus the audit's own re-evaluation, never by name or
declaration range: the pinned Lean records no origin on a minted axiom, and a
name or range rule would admit `axiom spoof : decide False = true` and prove
anything. The audit also refuses `@[csimp]` on any corpus constant.

The audit reports one NOTE line per declaration whose proof uses admitted
axioms,
`NOTE <declaration> (<module>): <k> compiler axiom(s) evaluated true in <t>s`,
where `<k>` counts the axioms and `<t>` is the wall-clock time of that
declaration's evaluations; an axiom is evaluated once however many declarations
reach it. Its refusal lines are
`FAIL <axiom> (<module>): compiler axiom evaluates to false`,
`FAIL <axiom> (<module>): compiler axiom does not compile: <message>`, and
`FAIL <const> (<module>): has @[csimp]`. The summary line counts the admitted
axioms:
`audited N constants in M modules, K claims, C compiler axioms: AUDIT PASS|FAIL`.
`AUDIT PASS` with a nonzero compiler-axiom count is a pass with a recorded
assumption. The admission covers compiler axioms only: the audit refuses
`sorryAx`, custom axioms, unsafe, opaque and partial constants, constants of the
quotient kind, `implemented_by`, `extern`, metaprogramming, a corpus module
importing a module from outside the corpus, the toolchain and the dependency
packages (the audit library among them), and claim-shape defects.

The refusal suite under `lean/scripts/selftest/` carries the admit fixture
`native_decide_admitted.lean` (`-- MODE: admit`), which must pass with its
expected NOTE line, `... 1 compiler axiom evaluated true`, and fails the suite
if the audit refuses a `native_decide` proof; the print fixture
`compiler_record.lean` (`-- MODE: print`), a `native_decide` claim and a claim
that uses it, whose manifest printed by `lake exe audit --print` must hold the
minted axiom's record in both claim rows and in the top-level array, as the
consumer rule below says; the refusal fixtures `compiler_axiom_false.lean`,
`compiler_axiom_noncomputable.lean` and `csimp_attr.lean`, which must fail with
their expected diagnostics; and `custom_axiom.lean`, whose hand-written axiom of
another type keeps its `is an axiom` refusal.

The audit re-evaluates every compiler axiom on each run: the gate's `--check`,
`--emit`, and every audit run of the refusal suite (one per fixture plus the
control). A proof whose compiled evaluation takes minutes adds that time to each
of those runs; weigh it against the kernel route before choosing
`native_decide`. No fixed ceiling binds that duration, but it stays within
reason: hours at the most, never days.

## The manifest

Each claim row of `lean/Manifest.json` carries a `compiler` list, rendered
between `decls` and `axioms`, with one record per admitted axiom the row's
declarations reach and per declaration that uses it:

```json
"compiler": [
  {"axiom": "Collatz.L<n>.claim._native.native_decide.ax_1",
   "declaration": "Collatz.L<n>.claim",
   "module": "Collatz.<Area>.L<n>_<CamelSlug>.Proof"}
]
```

The top-level `compiler` array, rendered between `declarations` and `claims`,
holds the same records for the whole corpus, one per admitted axiom and per
declaration that uses it, so a source-owned result that uses `native_decide`
without a claim row is still visible; an admitted axiom that no declaration uses
has no record, though the summary line counts it. The row's `axioms` field stays
the complete transitive set, minted names included, so a reader of that field
alone sees the compiler axioms. A kernel-only corpus writes `"compiler": []` in
both places.

## The claim card and the views

The card's frontmatter key `assumes` is a scalar with exactly one sanctioned
value, `compiler`, defined in [[anatomy]] Claims beside `standing`. It requires
`lean` to name the claim's own proof declaration (`Collatz.L<n>.claim` or
`Collatz.L<n>.refutation`), sits directly before `lean` in the frontmatter, and
is independent of `tier` and of `status`: an author-recorded compiler proof is
tier 0 with `assumes: compiler`, after the fidelity audit it is tier 2 with the
same key, and an open card whose `claim` declaration has landed carries the key
when its row lists compiler axioms. The key is dropped in the change that lands
a kernel-only proof of the same declaration.

The ledger (`wiki/lemmas.md`) and the standing table (`wiki/standing.md`) add no
column: the mark renders inside the lean cell,
`` `Collatz.L<n>.claim` (compiler) ``. The status cell keeps `(stale)` and the
tier cell stays an integer.

The card's standing paragraph carries the compiler sentence:

> This proof assumes the compiler: its `native_decide` evaluations are admitted
> as compiler axioms by the universal audit, which re-evaluates them on every
> run, and are listed in the claim's row of `lean/Manifest.json`; the pass that
> removes them is owed when a full problem is closed on this claim.

followed by one card-specific clause naming what the evaluations decide and any
kernel route set aside, or that none was tried. That clause is the disclosure
the later kernel-only pass reads; it states no cost and no threshold.

`collatz reflint` joins the card and the manifest: for a manifested claim with a
proof role, a nonempty row `compiler` requires `assumes: compiler`
(`<card>:1: manifest records compiler axioms for L<n> but the card lacks assumes: compiler`),
and `assumes: compiler` requires a nonempty row `compiler`
(`<card>:1: assumes: compiler but lean/Manifest.json records no compiler axiom for L<n>`);
the key-side check runs over every card carrying the key, so a keyed card with
no manifest row is the second finding. `collatz reflint` checks the manifest's
shape before the join: a claim row whose `compiler` or `depends` is missing or
malformed, a manifest without the `claims` array, or a surfaced declaration
without its row is a malformed-manifest finding, and a missing `compiler` is
never read as an empty list.

Consumers inherit automatically in Lean: a claim whose proof consumes a
compiler-assumed claim reaches the same axioms, its row lists them, and the join
requires the key on its card too. An informal consumer records the premise in
its Premises section as for any premise; the closure walk under "Problem closure
and the pass" finds it through `depends_on`.

## Problem closure and the pass

A problem is closed on a claim when a proof or disproof of it flips a status
resting on that claim. The pass is owed for every claim reached from the closing
claim through `depends_on` that carries `assumes: compiler`. It is a proof-only
change: the statement declaration and the card's `statement:` field stay
byte-identical, so the fidelity acceptance carries over; the change drops
`assumes: compiler` and the compiler sentence, which moves the claim's manifest
row (its axioms), so under the carry-forward rule the warrant is re-bound by a
grade or decision for the claim citing the pass and the ordinary gate that
checked it. Until it lands, the page that presents the solution — a problem page
where the repository has one, otherwise the closing claim's standing paragraph —
carries the disclosure sentence: "The accepted proof assumes the compiler under
`docs/compiler_trust.md`; the kernel-only pass is owed for this closure."

Any compiler-assumed claim a breakthrough rests on is also replicated: the same
computation is rerun in a second, independent implementation (an evidence leg in
another language, as the mathematics wiki does for its computed results) and,
where feasible, under a second Lean toolchain version, and the replication is
named beside the disclosure. The pass replaces each `native_decide` by a kernel
route (`decide +kernel`, accumulator twins, chunked declarations, under
[[lean_authoring]] Kernel-scale decide) until the claim's row lists no compiler
axiom. The carry-over holds when the fidelity record's frozen subject leaves out
the proof files the pass changes; a record whose frozen subject names proof
modules takes a fresh review under its own rule. Like any change to the Lean
build inputs, the pass leaves every other tier-2 warrant under the carry-forward
rule.

## Toolchain changes and removal

A toolchain or Mathlib pin change re-mints the axioms, whose names and counts
may change; the audit re-evaluates them and `--emit` rewrites the rows. The
validated-tree receipt is a gate convenience and never an acceptance record; a
tier-2 warrant is bound to the Lean tree that its dated non-author clean gate
checked and carries forward over later changes to the Lean build inputs while
the ordinary gate passes and the claim's statement is unchanged in meaning
(`docs/verification.md`). The pin files are build inputs under `lean/`, and a
pin change ends the carry-forward: a tier-2 warrant bound to the earlier tree
takes a fresh non-author clean gate of the new one, since the carry-forward
rule's mechanical check stops at the Mathlib boundary; this is the remedy
[[verification]] "Exact subjects and durable evidence" names for a pin change,
and when the pin change also moves the claim's row the change-in-meaning remedy,
re-grading, applies as well. No replay record, receipt, invalidation rule or
`standing: stale` semantics attaches to a compiler-assumed proof: the gate is
the replay, and a false evaluation fails it. A kernel-only proof of the same
declaration removes the assumption by dropping the key and the compiler sentence
in the commit that lands it.

## Collatz-specific

The rules below are specific to this repository and hold in addition to the
shared text above; a sentence that differs from the shared text says that it
governs here.

The policy rests on the maintainer's ruling: "Proofs using the compiler are
fine. Only if we close a full problem will we try to make it bullet-proof and
get rid of native_decide."

A card's standing paragraph here is its `**Standing.**` paragraph.

Here the Lean gate refuses a `native_decide`, `decide +native` or `native :=`
option inside an `example` before the build: an example leaves no declaration,
so the audit would never see or re-evaluate the axiom it mints (`lean/README.md`
"Warrant model").

### Problem closure here

A full problem is a problem page under `wiki/problems/`
([the conjecture](../wiki/problems/collatz/collatz_conjecture/_index.md) among
them), whose claim page for the project's proof moves to `accepted` resting on
the claim card, so that the problem's `status` and `claim` follow; a claim
card's own flip to proved or refuted closes no problem. The disclosure sentence
goes in the problem page's `**Standing.**` paragraph, and the owed pass is
recorded in `wiki/research/verification_obligations.md` under its own heading,
naming each claim it covers. A closure of one of the four named sub-problems
([L526](../wiki/theory/spine_potential/L526_no_nontrivial_t_cycles/_index.md) no
nontrivial T-cycles,
[L527](../wiki/theory/spine_potential/L527_g1_tower_kill/_index.md) the g1 tower
kill,
[L528](../wiki/theory/spine_potential/L528_g2_prime_top_density_kill/_index.md)
the g2 prime-top density kill,
[L529](../wiki/theory/spine_potential/L529_no_divergent_orbit/_index.md) no
divergent orbit) on a compiler-assumed claim is disclosed on its card and in
that register the same way, but its pass waits for the conjecture's closure:
until then, effort goes to the remaining sub-problems, and the compiler-assumed
proof serves as a premise at its tier with the assumption stated. The fidelity
reviewer here reads `Collatz/Core.lean`, the claim's `Statement.lean`, its
`Fidelity.lean` pins and the manifest pretty-print, never a proof file (the
[Lean README](../lean/README.md)), so the pass changes nothing the record
reviewed.

### A candidate consumer

The first candidate consumer is L369's certified census of 1,042,488,102
candidates ([L369](../wiki/theory/g0_cycles/L369_corner_slice_2e58/_index.md),
proved at tier 0 without a `lean` pin): a `native_decide` rendering of the
census predicate in `lean/Collatz/`, chunked per declaration as
[[lean_authoring]] Kernel-scale decide describes, would land as
`Collatz.L369.claim` with `assumes: compiler` and the compiler sentence on its
card. The `(compiler)` mark in `wiki/standing.md` lists the claims that carry
the assumption.
