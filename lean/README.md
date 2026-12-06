# The Lean kernel corpus

This directory is one lake project holding every machine-checked statement and
proof in the corpus. Its law is `docs/anatomy.md`; this file records the warrant
model and the operating instructions.

## Warrant model

**What a green gate certifies.** Before any corpus file is compiled, the
launcher and the audit's source pass refuse what a build must not meet. The gate
then has four parts.

**Before the build.** Code that a source runs while it is compiled could change
that source, the audit or a built file before any later check looks. So what a
source may hold is checked first, on its text.

The launcher's own checks come first, before its first call of Lake or of the
toolchain. In clean mode that is before the cache is fetched, which is itself a
call of Lake.

It refuses five things about the shape of the project:

- a `lakefile.lean`, which Lake would prefer to the `lakefile.toml` the stamp
  binds;
- any tracked file under `.lake`, in any case of the name, where the built files
  that the build takes as given are kept; a revision is refused for the same,
  from its own listing;
- any tracked name at the top of `lean/` that is not one of the nine it admits
  (`.gitignore`, `Audit`, `Collatz`, `Manifest.json`, `README.md`,
  `lake-manifest.json`, `lakefile.toml`, `lean-toolchain`, `scripts`). Names are
  compared byte for byte, in a checkout and in a revision's own listing, so a
  folder that some disk folds into `.lake` is refused whatever it would resolve
  to, and a new name needs the list changed with it;
- any symbolic link in `lean/` outside the build folder: the gate reads sources
  as files, a link's target can lie outside what a reviewer reads, and Lake and
  the audit would follow one;
- any `.git` entry under `lean/` outside the build folder, a folder or a file
  that names one, in any case of the name. With one, Git answers for another
  repository or for none: the launcher would take a checkout for no checkout, or
  not see the files below the entry, and judge nothing that is tracked.

What the gate compiles is, byte for byte, what is tracked. Three rules make that
so:

- **Names.** Every tracked path under `lean/` is made only of the bytes
  `A-Z a-z 0-9 . _ / -`, and no two are equal ignoring ASCII case. Two names
  that a disk folds together leave one file where two are tracked, and the text
  a reader finds at a module's path need not be the text compiled. In a checkout
  the paths are the index's; in clean mode they are the revision's own listing,
  judged before anything is unpacked.

- **A clean copy.** `git archive` obeys attributes: `export-subst` rewrites a
  file's text and `export-ignore` leaves a file out. So after the archive is
  unpacked, every entry of the revision's listing under `lean/` must be a
  regular file, the unpacked file at its path must hash, without filters, to the
  entry's blob, and the copy must hold as many files as the listing has entries.
  That the clean gate checks the committed text rests on this rule.

- **A checkout.** An attribute or a setting can have Git write a file to disk
  with other bytes than its blob holds and still call the file unmodified:
  `ident` expands a keyword, a conversion of line ends rewrites every line. So
  nothing is taken on Git's word. For every entry of the index under `lean/`,
  the launcher compares three ids: B, the entry's blob; N, the file hashed
  without filters; and F, the file hashed with its path's filters.

  | Ids                 | What it is                                    | Result  |
  | ------------------- | --------------------------------------------- | ------- |
  | N = B               | the tracked text                              | judged  |
  | N ≠ B, F = B        | converted; Git would call the file unmodified | refused |
  | N ≠ B, F ≠ B, F ≠ N | neither tracked nor what Git would store      | refused |
  | N ≠ B, F = N        | an edit not yet staged                        | counted |
  | no file at the path | a removal not yet staged                      | counted |

  An unstaged edit on a path that an attribute converts falls in the third row
  and is refused; no attribute applies under `lean/`. An index with unmerged
  entries under `lean/` is refused too: it has no tree to name. So is an entry
  that is not a regular file, as in a clean copy: where the machine writes links
  as plain files (`core.symlinks false`), a tracked link is a plain file on
  disk, and the refusal of links sees none. And the tree that Git writes for the
  index must hold every file the index lists: an empty file added with intent to
  add is in the index, and Lake compiles it, but the tree leaves it out.

Three files decide what Lake and the toolchain do before any check of the audit
can run: Lake reads the manifest, and runs the configuration of every package it
names, when it loads the project for its first command. So the launcher admits
each of them itself:

- `lean-toolchain` is exactly the admitted name and one line break. The file is
  read by elan, and what elan makes of a second line or of other white space is
  not the launcher's to guess. A caller's `ELAN_TOOLCHAIN` outranks the file, so
  the launcher refuses one that is set to anything but the admitted name;
- `lakefile.toml`, its comments and blank lines aside, is the one text the
  launcher carries, with any commit for Mathlib, since the manifest fixes the
  commit Lake builds from. An option for the compiler, however its key is
  spelled, a build folder, another library or another requirement changes what
  the build does or where its files go;
- `lake-manifest.json` has the SHA-256 the launcher carries. That closes the
  kind and not a field: an entry of another type, a packages folder elsewhere, a
  subfolder, a configuration file, or anything else Lake reads from it.

A pin therefore moves only with a change to the launcher. `lakefile.toml`,
`lake-manifest.json`, `lean-toolchain`, the launcher, the audit under `Audit/`
and the self-test stamp are the gate's own base: a change to any of them is
judged by review and not by the gate, and the three admissions make a change to
the first three show as a change to the launcher.

The launcher's last line says what it judged:

| Last line                                                                             | State                                                      |
| ------------------------------------------------------------------------------------- | ---------------------------------------------------------- |
| `Lean gate passed on tree <id>.`                                                      | a checkout with nothing under `lean/` edited or untracked  |
| `Lean gate passed, not on the tracked text: <n> tracked files edited, <m> untracked.` | a checkout with unstaged edits or files Git does not track |
| `Lean gate passed.`                                                                   | outside a checkout: no index, so no tree to name           |
| `Lean gate passed, replay partial: <k> of <n> modules.`                               | a partial replay, for work in progress                     |
| `Lean clean gate passed on tree <id>.`                                                | clean mode, on the revision's own `lean/` tree             |

Both counts are taken under `lean/` outside the build folder, and the second
includes files that Git ignores, since Lake compiles a source whether or not Git
does. `<id>` is the id of `lean/` in the index the launcher was given. "Tracked"
means that index, which can hold staged work that no commit has, so the id is
what says which commit was gated: the gate is a commit's gate when `<id>` is the
tree `git rev-parse <commit>:lean` prints. The second and third lines are never
the gate of a commit, and in a checkout the Python leg fails on the third: there
it means that the launcher judged no tracked file. Nor is the fourth.

A partial replay is a check of work in progress. Asked with
`--partial <base tree> <tree>`, which the root gate's `--lean-partial` passes,
the launcher does everything else in full and replays only the modules whose
source differs between two `lean/` trees: the base, one that passed the full
replay before, and the tree this run names. The list is Git's difference of the
two trees. Every other module is not replayed, whatever changed its built file:
an import, a source changed and changed back, a build folder copied or cleaned.
For those the kernel's check is the build's own, and that it was on rests on the
source pass's lists, which the replay exists to back up. So a partial pass is
never more than the source pass and the build for the modules it skips; the full
replay covers them, in every run that is not asked for a partial one. The
partial replay is taken only when the run names a tree, that tree is the one the
caller gave, Git holds the base, and none of the gate's own files differs
between the two: a pin file, or anything under `Audit/` or `scripts/`, whose
lists every module that is not replayed rests on. It is not taken either when a
changed source's path is not its module's name part for part: Lake calls
`Collatz/A.B.lean` the module `Collatz.«A.B»`, which is not the `Collatz.A.B` of
`Collatz/A/B.lean`. Otherwise the replay is the full one and the run ends as a
full run does. Its last line says "partial" and names no tree. The Python leg
writes no receipt for it and leaves a note of its own,
`lean/.lake/partial.json`, under the receipt's rule: only a leg asked for the
partial replay reads that note, and it skips on it saying that the tree was
checked in part.

Then `lake build audit` builds the audit alone, from `Audit/`, and
`lake exe audit --sources` reads every file under `Collatz/` with Lean's own
parser. No corpus module is compiled or imported for it. The pass refuses:

- **A command that is not on the list of allowed commands.** Allowed are
  `theorem`, `lemma`, `def`, `abbrev`, `instance`, `structure` and `inductive`;
  `namespace`, `section`, `end`, `open`, `variable`, `universe`, `omit` and
  `include`; `set_option` and `attribute`; `#guard` and `#print axioms`; and
  module comments. So an `example` is refused: it leaves no declaration for
  parts 2 and 4 to check, and a kernel pin is a named theorem. Refused with it
  are the commands that run code as a file is compiled (`run_cmd`, `#eval`,
  `initialize`), the ones that declare syntax (`macro`, `syntax`, `notation`,
  `elab`), `#guard_msgs`, `axiom`, `opaque`, `mutual` and `#exit`.
- **An option that is not on its list, wherever it is set:** before a command,
  alone, in a tactic block or in a term. Allowed are `maxHeartbeats`,
  `maxRecDepth`, `exponentiation.threshold`, `synthInstance.maxSize`,
  `linter.unusedVariables`, `linter.unusedSimpArgs`, `linter.unusedSectionVars`
  and `linter.unnecessarySeqFocus`. So `debug.skipKernelTC`, which switches the
  build's kernel check off, and `warn.sorry` are refused.
- **An attribute that is not on its list, and the erasure of one.** Allowed are
  `simp`, `irreducible`, `ext` and `instance`. So `implemented_by`, `extern`,
  `csimp` and `init` are refused, and any attribute that makes a tactic, an
  elaborator or a parser run other code.
- **Each form on the list of refused forms,** through which a proof or a term
  runs code written in the file: a block of code (`by_elab`, `run_tac`,
  `run_conv`, Qq's `by_elabq` and `run_tacq`, Lake's `run_io`); a term that is
  compiled and run (`eval%`, `include_str`, Mathlib's `trace`,
  `success_if_fail_with_msg`, `from_lrat`, `pi_lower_bound`, `pi_upper_bound`,
  `inclusion`, `dyadic_interval`, `plausible`, `with_panel_widgets`, Lake's
  version terms); a tactic's setting given as a term, `(name := e)` or
  `(config := e)`, and Aesop's `(config := e)` and `(simp_config := e)`, since
  some tactics run the term (`+name` and `-name` are unaffected); a declaration
  run by name (Aesop's `(add …)`, `infer_param`); a comment of the Verso kind,
  which runs the code blocks in it; the `unsafe` modifier and the `unsafe` term;
  and the name `autoParam` written out, with which Lean runs a syntax the file
  defines.
- **Every syntax quotation,** `` `(…) ``. One that names a parser,
  `` `(p| …) ``, has the compiler run the parser `p` on the text that follows,
  as the file is parsed, and `p` may be a definition of the corpus. The pass
  does not have corpus definitions: it would read the same text as an ordinary
  quotation of a term, while the compiler's `p` may stop anywhere, even inside
  what the pass took for a comment, and go on to commands the pass never saw.
  The pass cannot tell the two apart, and the corpus holds no metaprogramming
  and needs no quotation.
- **What it cannot read as the compiler does:** a file the parser cannot read to
  its end; a file that begins with `module`; an imported module that part 2's
  import rule would refuse, before anything loads it; and an `open` that may
  mean a namespace of the corpus's own (below).

The first three lists say what is allowed, so a new kind of command, option or
attribute is refused until a change adds it. The list of refused forms says what
is refused, so it is complete only for the versions it was read from.
`Audit/Sources.lean` records the toolchain and every dependency commit beside
it, and the pass refuses to run on any other pin: a move of a pin includes
reading the new sources again ("Deriving the list of refused forms", below).

Three forms that compile and run a term stay allowed, since the proof standard
admits compiled evaluation: `#guard`, `native_decide` and `decide +native`. They
compile the term as safe code. On this toolchain safe code can write to the
error stream (`dbg_trace`, `panic!`) and can abort, and nothing else: it reaches
no file and no process without `unsafe`, `implemented_by`, `extern` or an
initializer, and the pass refuses each of those.

How a file is read. A parse depends on the syntax its environment declares, and
an author controls every file's imports. So each file is parsed in the
environment its own compile has: exactly the modules outside the corpus that it
reaches, through corpus imports too. Corpus modules are left out; they add no
syntax, since every one of them passes this pass, which allows no command that
declares any. Files that reach the same modules share one environment, and each
environment is loaded in a process of its own, `LEAN_NUM_THREADS` at a time.
Within a file the pass follows the compiler's own loop, and between commands it
applies only what changes how later text parses: `namespace`, `section`, `end`
and `set_option` by Lean's own elaborators, and `open` by the function the
parser uses for `open … in`.

One thing about `open` the pass cannot see. Inside `namespace A`, `open B` means
`A.B` when that namespace exists, and the outer `B` only when it does not. The
pass does not know the namespaces that corpus declarations make. So where it
takes `open B` as a library's `B`, it checks every name the corpus declares, and
refuses the `open` when the corpus may have made a nearer `A.B`; write
`open _root_.B` there.

What the pass does not close. It reads syntax kinds before macros expand, so it
rests on the reading that found every library syntax leading to a refused form.
The interpreter and the kernel are compiled code that the toolchain does not
ship as source, and were not read. `bv_decide` runs a solver the toolchain
ships, and LeanSearchClient's search terms and tactics make network requests;
neither runs code written in the file, and neither is refused. A worker of the
pass has no time limit: a source that keeps the parser running hangs the gate,
which fails safe.

What still runs unchecked, before the pass has finished or beside it. The
audit's own build compiles `Audit/`, so code there runs before any check: a
change to `Audit/` is guarded by review alone, as the stamp is. Lake loads the
project before it builds anything, and that runs each dependency package's own
configuration. And the dependency packages' code runs: their initializers when
the pass loads their modules, and their build wherever the cache holds no built
file for a module. A package is taken as given at its pinned commit, and a built
file of a package's module is not compared with its source. For a forged one to
be planted, a tracked path would have to land in the build folder, which the
rule on the names at the top of `lean/` refuses; or the manifest would have to
name another package or another place, which its digest refuses; or code would
have to run during the build, which the pass refuses.

What rests on the machine's own state, and is not closed. The gate judges the
tracked files and what it finds on disk when it looks; it does not guard the
disk between its looks.

- A built file planted between the source pass's judgment of the modules and a
  worker's load of them runs its initializer before the worker checks what it
  loaded.
- The launcher names its tree before the build and does not look at the index or
  the files again after it. The Python leg takes its fingerprint again after the
  launcher and fails when it moved.
- The conditional leg (`--lean-if-changed`) skips on a receipt without running
  the launcher. It does not skip beside a file under `lean/` that Git does not
  track, ignored ones included, which the launcher would count. It does not see
  tracked bytes that changed on disk under an attribute set at the repository's
  root, a state the launcher refuses when it runs.
- An override that elan holds for the folder (`elan override set`) selects the
  toolchain as the `ELAN_TOOLCHAIN` variable does. The launcher holds the
  variable to the admitted name and cannot see an override; the source pass
  refuses another version of Lean, not another origin's binary of the same
  version.
- Outside a checkout there is no tracked text to compare with, and the
  launcher's bare last line says so.

The audit and initializers. A module loaded for use runs its initializers, and
one running inside the audit or inside a worker of the source pass could end the
program or speak for it. The audit loads the built corpus that way, since the
state of the attributes it checks is loaded with the initializers: it cannot
load the corpus without. Two things keep such code out. No corpus initializer
exists by the time anything is loaded: the source pass refuses `initialize` and
the `init` attribute before any corpus file is compiled, and loads no corpus
module itself. And nothing is loaded for use before it is judged: both passes
first load every module they will reach as plain data, which runs no initializer
and builds no extension state, and apply the import rule and the rule on where a
corpus module's built file lies to every module reached; only then does the load
for use happen, after which the rules run again on what was loaded, and a module
that was loaded but not judged is a failure. That first step reads built files
as data and judges names and places. It does not compare a package's built file
with its source. The launcher also requires each audit pass to end with its own
verdict line, counts and all. That shows the audit spoke, not that nothing made
it speak.

**The four parts.**

1. `lake build` — the Lean kernel checks every proof in the corpus as it is
   built. Part 4 repeats the check for every declaration, with no option of a
   source in force. The lakefile builds `Collatz/` by glob (`Collatz.+`): every
   module under `Collatz/` compiles unconditionally, so an unimported orphan
   module is impossible at the lake level. The same build runs `#guard` pins
   through the compiler and interpreter: a false pin fails the build, but the
   kernel never checks a `#guard` and the audit never sees one. A build whose
   log reports a declaration using `sorry` fails the gate, beside the audit's
   refusal of the axiom a `sorry` leaves.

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
   `unsafe` constants, `opaque` constants, `partial def`s, constants of the
   quotient kind (which part 4 does not check against their own name and type),
   `@[implemented_by]`, `@[extern]`, `@[csimp]`, and any reference to the
   `Lean.*` compiler API (metaprogramming) — refuses a corpus module that
   imports a module from outside the checked surface — and checks the claim
   surface (below), and verifies the committed `Manifest.json` is fresh. An
   imported module is admitted when it is a corpus module, a built module of the
   toolchain's library, or a module of a dependency package whose source that
   package's checkout tracks at the commit the manifest pins. Refused are the
   audit library under `Audit/`, whose constants a statement's surface would
   record by name and type only, never expanded, and a stray built module on the
   search path, in the project's own build folder or planted in a package's,
   which neither the audit nor part 4 checks. And a corpus module's own built
   file must lie in the project's build folder: the search path puts the
   packages' build folders first, so one planted there would be read in place of
   what Lake built.

3. The self-test stamp matches the audit source, toolchain and dependency pins,
   self-test harness, and refusal fixtures. The in-place gate checks only that
   the stamp is current; only a passing self-test writes it, and the clean gate
   reruns the full refusal suite. A changed bound input requires the full
   refusal suite again.

4. The kernel replay — the toolchain's checker, `leanchecker`, replays every
   built module of the corpus and of the audit library. It finds them by the
   name prefixes `Collatz` and `Audit`, not by a list of sources, so nothing the
   build produced is left out. For each module it sends the definitions,
   theorems, axioms, opaque constants and inductive types to the kernel in the
   environment of that module's imports, and compares the constructors and
   recursors with the ones the kernel generates. It skips unsafe and partial
   constants, and it does not check a constant of the quotient kind against its
   own name and type; the audit refuses all three. It also skips a theorem that
   an import already holds with the same statement. The kernel check of part 1
   runs inside the build, where a source can switch it off: by an option
   (`debug.skipKernelTC`), or by code that runs while a file is compiled and
   adds a declaration itself. The source pass refuses both, by lists; the replay
   does not rest on a list. The audit of part 2 reads the built environment and
   does not ask the kernel again. The checker honours no option of a source, so
   a definition or theorem the kernel never checked fails here. A built module
   whose source has since been removed is replayed too: if the replay refuses
   one, delete its built files under `.lake/build`. The replay starts from each
   module's built imports, so it takes the Mathlib binaries as distributed, and
   it sees declarations only, which is why the source pass refuses an `example`.

**What the gate does not certify.** A statement-shell `def` passing the audit
certifies only that the *definition* is axiom-clean, never that the statement
holds: only the presence of `claim` (a kernel-checked proof of `statement`)
warrants `proved`. And no machine check certifies that a Lean statement means
what its wiki prose says — that is the statement-fidelity audit, an independent
mathematical assessment, made bounded by the structure below.

**The assumed surface.** For a kernel-only proof the code of this project taken
as given is its one small, reviewed executable (`Audit/`, lib `CollatzAudit`),
which sits atop the compiler's own `collectAxioms`. The kernel guarantee itself
comes from the toolchain: `lake build` checks each proof, and the toolchain's
checker in the kernel replay checks each declaration again, honouring no option
of a source. Also taken as given are the toolchain itself and the built files of
every module outside the corpus: the toolchain's library as distributed, and the
dependency packages' modules, which come from the cache download or, where the
cache holds none, from a local build of the package's source. The replay starts
from them and does not check them. Which packages those are is set by the
lakefile and the manifest, and only review guards a change to either: the stamp
is a digest that anyone can recompute. Code that runs while a file is compiled
could change those files or the checker before either is used: the source pass
refuses each listed way a source runs code of its own, and "Before the build"
says what that list rests on. A compiler-assumed proof also takes as given the
Lean compiler, interpreter and runtime that evaluated each admitted `e`;
`docs/compiler_trust.md` lists them. The math library (`Collatz/`) contains zero
metaprogramming.

## The claim surface

Every claim with a Lean claim surface carries a rigid triple in
`namespace Collatz.L<id>` (id-keyed and area-free — the id is the identity; the
folder is a view). One disclosed exception: fragment landings — proved cards
whose kernel scope is narrower than their statements land their disclosed
fragments outside any claim namespace, with no triple, no manifest claim
surface, and an empty `lean:` cell on the card, whose standing prose names the
fragment (the `lean:` rule in `docs/anatomy.md`). The tree holds four: L224 in
the Wall area (plain `namespace Collatz`; see `docs/lean_wall_layout.md`), the
L393 and L581 landings in G2Divergence (plain `namespace Collatz`; the L393 card
describes the shape, and each module but `SharpHeadroom.lean` opens with a
header stating its covered scope), and L977's reductions and source theorems in
ModelsComputation (`namespace Collatz.CtCycleFiniteness`, in the L977 claim
folder; each module opens with a header stating its part, and `Main.lean` states
what is left prose-side). The triple:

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
Lean statement and the card's prose (kernel-checked private theorems, named
`pin_<n>` where nothing better names them, and compiler-evaluated `#guard`s),
which the statement-fidelity audit reads; the audit's own product is the record
under the card's `evidence/verify/`, and the file's presence warrants neither an
audit nor a tier (statement-only shells and fragment landings may never carry
one) — extra leaves free). Three disclosed exceptions to that layout:
`Wall/L261_CfLadderFloors/` is the one claim folder whose name is not the
CamelCase of its card slug (`theory/wall/wallb/d1/L261_cf_ladder`); the card's
standing prose and `docs/lean_wall_layout.md` name the folder.
`SpinePotential/L527_G1TowerKill/Proof.lean` holds auxiliary kernel-proved
content for the open claim L527 — no `claim`, as its header says — and is
imported by L315's `Proof.lean`, L577's `Proof.lean`, L601's `Minimal.lean`,
L607's `Restatement.lean` and L686's `Proof.lean`; as everywhere, the presence
of `claim`, not a file name, warrants `proved`.
`ModelsComputation/CtFiniteOrbitsEight/` is the one proof package outside its
claim's folder: its modules, in `namespace Collatz.CtFiniteOrbits` with no claim
surface, hold the vocabulary and proof of L13480. The claim's `Statement.lean`
imports the package's `Statement.lean`, which holds definitions only and is read
with it in a statement audit, and the claim's `Proof.lean` imports the package's
`Main.lean`. Shared vocabulary lives in plain `namespace Collatz` with mathlib
naming conventions: `Collatz/Core/` corpus-wide (frozen; extending it is a
corpus-level decision), area `Common.lean` when a third claim in the area needs
it, and area-level interface modules in plain `namespace Collatz` that connect
landed fragments to the filed vocabulary without adding a claim surface — in
`G2Divergence/`, `OddPointExtraction`, `OddPointFullOrbit`, `OrbitDivergence`
and `L581OrbitInstance` serve the L393 and L581 fragments, the L325 package and
the L683 triple, and each module's header states what it bridges and what it
does not prove.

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
build at `LEAN_NUM_THREADS=4` needs about 20 GiB (a measured peak of 19.43 GiB),
and the default of one thread per CPU can take most of a machine's memory.
`scripts/gate.sh` and `scripts/audit_selftest.sh` export the variable with
default 4 before any Lake command, and each refuses a value that is not a
positive whole number (exit 2); a manual build sets it the same way. Lower the
thread count to fit the machine, and start a build only when the memory it needs
is free; a second build at the same time needs as much again.

`scripts/gate.sh` runs the build and audit in place, checks that the audit
self-test stamp matches the audited surface, and then runs the kernel replay.
The root `uv run --no-sync collatz gate --lean` uses this same shell gate.
In-place validation requires an already compiled Mathlib cache; a missing root
object at `.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean` (or the
older `lib/Mathlib.olean` location) fails before any build, with instructions to
fetch the cache. A present sentinel does not prove that the whole cache is
current or complete; Lake's trace checks detect stale or partial build state.
Run `lake exe cache get` after pin changes before requesting the gate. If the
stamp is missing or stale, run `scripts/audit_selftest.sh` and inspect its
result. The tier law in `docs/anatomy.md` requires the clean-checkout form, run
by a non-author, at every tier-2 promotion; it archives a revision to a temp
dir, fetches its binary cache, checks the cache sentinel, and then hands the
archived tree to its own launcher, which runs those checks end-to-end against
the tree's own audit and stamp, and to its own self-test harness, which reruns
the full refusal suite there:

```sh
scripts/gate.sh --clean [rev]   # default rev: HEAD
```

Unknown flags and extra arguments fail before any build. Uncommitted changes are
not part of a clean revision check. The calling launcher judges the revision's
names, archives it, compares the unpacked copy with the revision's own blobs,
admits the three pin files, fetches the cache and checks the sentinel; the rest
is the archived tree's own launcher, so an old revision runs under its own. The
validated-tree receipt that the root gate's `--lean-if-changed` reads is a gate
convenience and never an acceptance record; a tier-2 warrant is bound to the
Lean tree that its dated non-author clean gate checked and carries forward over
later changes to the Lean build inputs while the ordinary gate passes and the
claim's statement is unchanged in meaning (`docs/verification.md`). The warrant
also carries forward, whatever a record's own wording, when a change touches
only Markdown, license texts or attribution records under `lean/`, or only
comments in a Lean file (`docs/verification.md`). See
[docs/tools.md](../docs/tools.md) for the receipt contract.

Toolchain and mathlib pins (`lean-toolchain`, `lakefile.toml`,
`lake-manifest.json`) move only by explicit corpus-level decision, never as a
side effect of other work, and only with the launcher, which admits each of the
three files ("Before the build").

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
wall-clock for memory: an incremental gate compiles nothing, so only its kernel
replay takes longer at fewer threads, while a fresh full build takes longer as
well.

The kernel replay is not incremental: every run but a partial one replays every
built module, each from a fresh import of its dependencies. The corpus holds
roughly 1,600 modules, and the times and memory figures in the rest of this
section were measured on about 1,200. On those the replay takes about 25 minutes
at `LEAN_NUM_THREADS=4` and about 12 at 12, and at four threads it needs about
15 GiB (a measured peak footprint of 15.08 GiB). Its resident size reads far
higher, about 41 GiB, because that figure counts the shared mappings of the
Mathlib binaries once for every worker thread.

A partial replay ("Before the build") takes about a minute and a half for a few
changed modules. At four threads one module replays in 67 seconds at 4.8 GiB and
three in 86 seconds at 13.7 GiB; loading the library's built files takes about a
minute of that, however few the modules.

The source pass is not incremental either: every run reads every source. On
about 1,200 files, which reach 320 different sets of modules, it takes about 3
minutes at `LEAN_NUM_THREADS=4` and about 2.5 at 8.

## Deriving the list of refused forms

The list in `Audit/Sources.lean` holds every syntax through which a proof or a
term runs code written in the file. It was read from the sources of the pinned
toolchain and of every package in the manifest, and a move of any pin repeats
the reading:

1. Find the evaluators. Search every source for the functions that run code at
   compile time: `evalExpr`, `evalExpr'`, `evalTerm`, `evalConst`,
   `evalConstCheck`, `evalDecl`, `evalSyntaxConstant` and each wrapper a package
   defines around them, found by searching for their callers.
2. Sort each call. One that evaluates a constant the package itself fixes is no
   finding. One that evaluates an expression or a block built from the file's
   syntax, or a declaration the file names, is.
3. Trace each finding to the syntax that reaches it, and take that syntax's
   kind. For a configuration elaborator, say whether it runs the term or reads
   its shape; the ones that run it are findings.
4. Search for each finding's keyword in the macros and elaborators of every
   package, to find the outer syntax that expands to it with the file's text.
5. Read the parser for what it evaluates while it parses and for the options it
   reads.
6. Parse a probe for each form and take the kind's name from the parse, not from
   the declaration: several are generated.

Then set `derivedForToolchain` and `derivedForPackages` to the new pins, add a
declaration for each new form to `scripts/selftest/source_form.lean`, and run
the self-test.

Nothing forces this reading when a pin and its record move together in one pull
request: the pass checks only that the two agree. A reviewer of such a pull
request asks for the reading.

## The audit self-test

The audit's value is its refusals, so those refusals are themselves tested.
`scripts/audit_selftest.sh` injects one probe module per fixture
(`scripts/selftest/`): twenty-one refusals — sorried proof, custom axiom, a
compiler-shaped axiom evaluating to false, a compiler-shaped axiom that does not
compile, `@[csimp]`, unsafe constant, opaque constant, partial def, a constant
of the quotient kind, `@[implemented_by]`, `@[extern]`, metaprogramming, four
malformed claim triples, stale manifest, and three imports from outside the
checked surface: the audit library (`audit_import.lean`), a stray built module
in the project's build folder (`import_stray_build.lean`) and the same module
planted in a dependency package's (`import_stray_package.lean`), for which the
harness compiles `scripts/selftest/stray/AuditSelfTestStray.lean` into the
folder the fixture's `-- STRAY:` line names, the stray module carrying an
initializer that would end an audit with status 0 as soon as the audit loaded
it, so that each fixture fails unless the module is judged before any load; and
a corpus module's built file read from a dependency package's build folder
(`built_elsewhere.lean`, for which the harness copies the probe's built file
into the folder the fixture's `-- SHADOW:` line names, the probe carrying the
same kind of initializer) — each of which the audit must fail with its expected
message; one admit fixture (`-- MODE: admit`, a `native_decide` proof) that the
audit must pass with its expected NOTE line
(`... 1 compiler axiom evaluated true`); one print fixture (`-- MODE: print`,
`compiler_record.lean`, a `native_decide` claim and a claim that uses it) that
the audit must pass under `--print` with its expected lines, and whose printed
manifest must hold the minted axiom's compiler record, naming the declaration
whose proof term uses it, in both claim rows and in the top-level array; two
replay fixtures (`-- MODE: replay`: a declaration whose kernel check an option
switched off, and a declaration added by code that runs while the file is
compiled) that the audit must pass and the kernel replay of the probe module
must refuse with its expected lines; the kernel replay must also pass the admit
fixture's probe module; sixteen source fixtures (`-- MODE: sources`: an
`example` in three layouts, commands, options and attributes off their lists,
every form on the list of refused forms, a file the parser cannot read, an
`open` that a corpus namespace may turn elsewhere, a declared name that holds a
line break, a quotation that names a parser of the corpus's own, an import the
audit would refuse, the stray module with its initializer named by a source, a
module under the name of a real package's module (`Qq`) with the same
initializer, planted ahead of that package on the search path, a `module`
header, and three pieces of code run at compile time: one that forges an
inductive type's stored flags, which the kernel replay does not compare, one
that builds an `example` of `False` from strings, and one that swaps a
function's compiled code) that the source pass must refuse with its expected
lines, each read as the one source of a scratch project with this project's pins
and built dependencies and never compiled; the same scratch project with another
toolchain and other package commits, which the pass must refuse for its pins,
and the same project with a symbolic link among its sources, which the pass must
refuse; then the unmodified corpus must pass the source pass, the build and the
audit. A fixture may carry several `-- EXPECT:` lines, and each must appear in
the output. The harness places each compiler record by reading the printed
manifest's structure with `python3`, never by matching its text, against the
fixture's `-- RECORD: <claim id or top> <declaration>` lines; a row or array
those lines leave unnamed must hold no record from the probe, and a print
fixture without them fails. Run it after any change to `Audit/`, the self-test
harness, a fixture, and at every toolchain or mathlib bump — a bump that
silently disarms a check is exactly what it exists to catch. It refuses a cold
compiled cache or an existing probe path, including a symlink, before injecting
source. It rebuilds and re-imports the corpus once per fixture (minutes, not
seconds), removes the injected probe and its built module on exit, since the
gate replays every built module and a refused probe left built would fail it,
and rewrites the stamp only after every refusal, the admit, print and replay
fixtures and the control pass. It takes the stamp's digest before the first
fixture and again after the control, and writes the first only when the two
match, so an input edited during the run is never certified. The clean gate runs
the archived revision's own harness the same way. Ignored build state may change
on any run.

The stamp records the refusal-tested surface, not a test of the gate launcher or
digest helper. Root Python tests cover those shell workflow contracts; changes
to either helper still require their relevant checks and a full gate.
