---
name: tools
desc: |
  The shared Python layer: the evidence harness, the ledger generator and
  gate battery contracts, how evidence code builds on them, and the boundary
  between structural validation and mathematical verification, with the
  Collatz-specific library (maps, orbit calculus, exact arithmetic) and the
  reference linter, display gate, merge screen, and hook installer contracts
  in their own section.
tags: []
sources: []
created: 2026-07-23T12:10:08Z
updated: 2026-09-05T00:00:00Z
---

# tools

***

`tools/` at the repository root is the shared Python package behind the corpus's
machine evidence (distribution `collatz-tools`, import name `tools`, one console
script `collatz`). Root `pyproject.toml` owns packaging, dependencies, and check
configuration; the tracked root `uv.lock` pins the local `.venv/`. From the
repository root, install with `uv sync --group test --group lint --group type`,
then prefix commands below with `uv run --no-sync` to use that environment.
Verify the suite with `uv run --no-sync python -m pytest` from the same root.
The root `pyproject.toml` holds the tooling block: the dependency groups
(`evidence`, `test`, `lint`, `type`, `docs`, `security`) and the four-worker
pytest default (`-n 4`). The block is shared with the sibling repository; change
it on both sides. Everything computes with exact integer and
`fractions.Fraction` arithmetic -- no floats anywhere. `tools/README.md`
documents the package itself; this page records the contracts contributors build
against.

## Library surface

- `tools.core.harness` -- `Checker` (named checks, `[ok]`/`[FAIL]` transcript,
  `ALL CHECKS PASS` only for a nonempty passing run, `finish() -> exit code`)
  and `evidence_parser(description)` (argparse with the standard `--quick`).

An empty run reports `NO CHECKS RUN` and returns 1 from `finish()`, including
under `python -O`. `passed` is false until a check succeeds and remains false
after any failure. A driver must propagate `finish()` to its process exit;
calling `summary()` alone neither prints nor enforces a process verdict.

## Ledger contract

`collatz ledger [--path <repo root>] [--check]` regenerates the two generated
views at the top of the mathematics wiki from claim `_index.md` frontmatter in
one scan. `wiki/lemmas.md`, the ledger, carries one row per claim with columns
id | statement | area | status | tier | lean | link, sorted by id.
`wiki/standing.md`, the compact standing table, carries the same rows with
columns id | claim | area | status | tier | lean, where the claim cell links the
claim's readable name — the folder slug with its id dropped and its underscores
spaced — to its `_index.md`. Both views render the shared cells identically: a
`standing: stale` mark renders inside the status cell (`proved (stale)`), the
tier cell stays empty while open, the lean cell is the backticked declaration or
empty, and an `assumes: compiler` mark renders inside the lean cell
(`` `Collatz.L<n>.claim` (compiler) ``). The ledger carries the exact
statements; look one row up with `grep '^| L<id> |' wiki/lemmas.md`. A claim is
any `L<id>_<slug>` folder holding an `_index.md` under `wiki/theory/` (research,
library, and evidence subtrees are not claim homes); an empty corpus yields
valid empty views. Generation preserves each existing file's frontmatter
byte-for-byte (the wiki sweep owns its stamps and re-stamps `updated:` only on a
write of its own) and rewrites only the body, so the gate is
regenerate-and-diff-empty. Malformed claim frontmatter (missing id or statement,
id/folder mismatch, invalid status, standing, or tier, tier on an open claim,
tier 2 without `lean:`, `assumes` without the claim's own proof pin, duplicate
ids), a claim-shaped folder outside a legal claim home (under a `leads/`,
`routes/`, or `doors/` folder or inside another claim), or a claim-shaped folder
at a legal home without an `_index.md` fails the run, naming every offending
folder.

Regeneration is explicit, never a side effect of a wiki sweep: `collatz ledger`
rewrites each stale view and names it (`Wrote standing.md.`),
`collatz ledger --check` names each stale view without writing (exit 1 when
either is stale). Run the writer before `wiki update --path wiki` so a claim
edit and its rows land together. The gate's ledger leg, the reference linter,
and `wiki update --check` report stale generated views without rewriting them.

**The stream convention, shared by every command:** findings/issues print to
stdout; advisory notes and informational detail print to stderr. Scripted
consumers branch on the exit code and parse stdout only. Command errors exit 2;
completed checks with failing findings exit 1.

## Gate battery contract

The Lean leg, labeled `lean build+audit+stamp` in the summary, delegates build,
axiom audit, and self-test stamp validation to `lean/scripts/gate.sh`. It is
heavy and opt-in; skipped legs print SKIPPED visibly — a skipped leg is never
silently certified.

Each leg prints one `[PASS]`, `[FAIL]`, or `[SKIPPED]` line: passing and skipped
legs and a passing count summary go to stderr, failed legs and a failing count
summary go to stdout, the final success line goes to stdout, and the exit code
is 0 when no leg failed, 1 when any leg failed, and 2 on a command or usage
error. The evidence command (`collatz evidence`, "Evidence command contract"
below) and the lead audit are not gate legs: nothing in the gate, the hooks, or
the merge path runs them. The license audit, the other one-off audit, runs as
the gate's `library licenses` leg ("One-off audits" below).

Root pytest discovery is limited to `tests/` and `tools/`, including package
doctests; it does not collect mathematical evidence.

The pre-commit leg runs `pre-commit run --files` in bounded batches over every
working file the configuration covers. With `--files` pre-commit stashes
nothing, so the fixing hooks rewrite the working files in place. pre-commit
fails a hook as having modified files when the whole tree's `git diff` changed
while it ran, so another process that writes a tracked file or changes the index
meanwhile fails whichever hook is running. A failed batch reports each failed
hook by id, with pre-commit's notes on it (its exit code, or that files were
modified) and the start of its own output. It also names the files whose change
time falls within the batch's run. A batch file written then is most likely a
fixing hook's rewrite, to review and commit. A file outside the batch was
written by another process, since the hooks see only the batch, so leave the
tree alone while the gate runs. When a hook modified files and nothing was
written, another process changed the index or deleted a file. Output that names
no hook, such as a configuration error, keeps its tail.

- `--lean` always runs the complete Lean gate and, when it passes, refreshes the
  validated-tree receipt.
- `--lean-if-changed` (mutually exclusive with `--lean`) fingerprints the
  prospective `lean/` tree — the tree id a commit made now would record for
  `lean/`, computed in a scratch copy of the index so staged, unstaged,
  untracked, deleted, renamed, and force-staged ignored files all count while
  `lean/.lake` runtime content never does (it is kept out of the copy outright,
  whether or not the ignore rules cover it, and is never hashed); the real index
  is never touched. The fingerprint is taken at the Lean leg's position, after
  pre-commit, so formatter rewrites are already applied. When the receipt names
  that tree the leg reports
  `[SKIPPED] unchanged inputs previously validated (receipt lean/.lake/validated.json)`;
  a missing, obsolete, malformed, or mismatching receipt runs the full gate.
  Outside a Git checkout, or when Git cannot produce the prospective tree (a
  `lean/` holding no trackable content), the legs run, the leg's detail states
  the reason, and no receipt is written.
- The receipt `lean/.lake/validated.json` (`{"version": 2, "tree": "<sha>"}`,
  relative paths only, so it travels between worktrees with identical `lean/`
  content) is written only after build, audit, and stamp validation pass and the
  fingerprint recomputed afterwards equals the one taken before. Inputs that
  changed during validation fail the leg with
  `inputs under lean/ changed during validation; rerun the gate (no receipt written)`,
  since the validated bytes are not the bytes the commit would record; like any
  failure, that writes nothing. A commit made without running the gate still
  invalidates: the receipt names content, not a commit. A receipt whose
  `version` is not 2 reads as absent. The receipt is a gate convenience and
  never an acceptance record; a tier-2 warrant is bound to the Lean tree that
  its dated non-author clean gate checked and carries forward over later changes
  to the Lean build inputs while the ordinary gate passes and the claim's
  statement is unchanged in meaning (`docs/verification.md`). The warrant also
  carries forward, whatever a record's own wording, when a change touches only
  Markdown, license texts or attribution records under `lean/`, or only comments
  in a Lean file (`docs/verification.md`).
- The launcher refuses a cold `lean/.lake` cache before any build (see
  `lean/README.md`); a missing `lake` binary fails it at `lake build` with the
  shell's command-not-found exit (127), also before any build. Either way a
  requested leg fails outright, never a skip.
- The launcher and the self-test harness export `LEAN_NUM_THREADS` (default 4)
  before any Lake command, capping the concurrent compiles; `lean/README.md`
  "Building" states the reasoning and the memory a build needs.
- `--strict` turns a `SKIPPED` leg whose required tool is unavailable (`wiki`,
  `pre-commit`) into `FAIL`; deliberate skips (no Lean flag, `--no-precommit`, a
  receipt match) stay `SKIPPED`.

## Evidence command contract

`collatz evidence [--path <repo root>] [--quick] [--lean] [--jobs N] [--select <prefix>]... [--stop-file <file>] [--report <file>] [--list]`
runs the corpus's executable evidence and reports; it gates nothing. No gate
leg, pre-commit hook, merge screen check or merge step runs it. A wrapper that
schedules it records exit 1 as "failures reported" and keeps going.

- **Entry points.** Every `main.py` under an `evidence/` folder of the
  mathematics wiki or the library, plus every program there declared
  `# evidence: entry`, among the tracked and non-ignored untracked files; an
  `assets/`, `util/` or `output/` folder or a dot-folder between `evidence/` and
  the file keeps it out. Each carries a kind -- `owner`
  (`<owner>/evidence/main.py`), `leg` (below `verify/`) or `probe` (any other)
  -- that is reported, never used to filter. The owner is the path before the
  first `evidence/` component.
- **Declarations.** The runner reads one optional `# evidence:` line among the
  leading comment lines, after any shebang and before the docstring: `full`
  (runs only in the full run), `manual` (never started; its page states the
  procedure), `historical` (never started; its page dates the text it read),
  `lean` (runs only with `--lean`), `entry` (enrolls a program not named
  `main.py`) and `args <argv>` (the documented full-check arguments, where
  `{output}` names a private output directory the runner supplies). An unknown
  word, two mode words, a second line, or a declaration on a program that is
  neither `main.py` nor `entry` fails the program without running it. Whether a
  program takes `--quick` or `--stop-file` is read from its source: the flag as
  a string literal, or for `--quick` a call of `evidence_parser(...)` without
  `quick=False`.
- **Modes.** The full run (the default) starts every entry point not declared
  `manual` or `historical` with its declared arguments and no time limit.
  `--quick` skips programs declared `full` and passes `--quick` to programs that
  take it. Neither mode has a wall-clock stop.
- **Lean.** Programs declared `lean` run only with `--lean`, after all other
  programs and one at a time, with `LEAN_NUM_THREADS` defaulting to 4. Without
  `--lean` a shim directory first on each child's `PATH` holds failing `lean`
  and `lake` stubs, so an undeclared Lean use fails visibly instead of starting
  a compile. `--list` reports programs that spawn worker pools
  (`multiprocessing`, `concurrent.futures`) so a schedule can place them.
- **Parallelism.** `--jobs N` (default 4, minimum 1) owners run at once; one
  owner's entry points run one after another, because an aggregator and its
  probes share `output/`.
- **Stop file.** The only stop is cooperative. Once the `--stop-file` appears,
  nothing new starts: a running program that takes `--stop-file` was given the
  path and ends itself, every other running process group gets SIGTERM and then
  SIGKILL after a grace, each reports STOPPED with no verdict, and pending
  programs report SKIPPED. A stop file present at start is a usage error.
- **Environment.** Each program runs as `sys.executable <path> [args]` (a shell
  entry with `bash`) with the repository root as its working directory, the root
  prepended to `PYTHONPATH` so `import tools` resolves to the checkout being
  run, `PYTHONDONTWRITEBYTECODE=1`, and `PYTHONOPTIMIZE` removed. Two preflights
  fail the command before any program starts: a child must `import tools`, and
  no file under the mathematics wiki or the library may be a Git LFS pointer.
  The third-party packages the programs import form the `evidence` dependency
  group, a default group that `uv sync --group test --group lint --group type`
  installs; a failure ending in `ModuleNotFoundError` reads
  `missing module X (sync the evidence group)` and is still a FAIL.
- **Output.** Streams follow the convention above. Each program prints one line
  as it completes -- `[PASS] path  1.2 s`,
  `[FAIL] path  exit 1: <last output, folded>`,
  `[STOPPED] path  stop file (no verdict)`, `[SKIPPED] path  declared manual` --
  and the summary reads
  `evidence: N entry points: P passed, F failed, S stopped, K skipped; G program regions without a main.py`,
  with `(quick run: reduced scope)` appended in a quick run. The run ends with
  `Evidence run passed.` on stdout and exit 0 only when at least one entry point
  ran and none failed or stopped. Otherwise it prints
  `Evidence run incomplete: S stopped, K skipped` and exits 1, as any failure
  does. A command or usage error exits 2: no Git checkout, a bad option, an
  unmatched `--select`, a report path Git would publish, a stop file present at
  start, or a failed preflight.
- **Report.** The private report is JSON Lines at `--report` (default
  `tmp/evidence/<UTC stamp>-<full|quick>.jsonl`, ignored): a header record
  (mode, lean, jobs, UTC start, root, HEAD, dirty paths, Python), one record per
  program written as it finishes (path, owner, kind, declaration, argv, state,
  detail, exit code, milliseconds, the last 4,000 characters of each stream),
  one per gap, a tree record, and a summary record, so a crash still leaves a
  valid prefix. A `--report` path inside the repository that Git does not ignore
  is refused. Git runs with `--no-optional-locks`. Tracked pages cite a run by
  program path and date only.
- **Tree check.** When the working tree is clean at the start -- a checkout
  dedicated to the run -- `git status --porcelain` is compared after the run:
  any change is a run-level FAIL naming the paths, and a moved HEAD is a note. A
  tree dirty at the start is recorded in the header and not compared.
- **Coverage gaps.** `--list` and the report name every program region holding a
  `.py`, `.sh` or `.lean` file (`produce.py` and `__init__.py` excepted) but no
  entry point: an owner's `evidence/` tree with its `util/` and `assets/`, each
  probe folder directly under `evidence/`, the files directly in `verify/`, each
  folder directly under `verify/`, and any folder outside an `evidence/` tree.
  Dot-folders are outside the scan. Gaps never run; the run summary prints only
  their count.
- **Selection.** `--select <prefix>` (repeatable) restricts the run to the entry
  points and gaps under a repository-relative path prefix, whole components at a
  time; a prefix matching neither is a usage error.

## One-off audits

A one-off audit is a report-only command that checks one slice of the corpus's
metadata against its documented vocabulary. It writes nothing. No gate leg,
pre-commit hook or merge step runs a one-off audit, with one exception: the
gate's `library licenses` leg runs the license audit, as "License audit
contract" below states.

### Lead audit contract

`collatz lead-audit [--path <repo root>]` audits the lead pages' frontmatter
keys and vocabulary under [[research]] "Lead pages".

- **Lead pages.** The `_index.md` of a folder directly under a folder named
  `leads`, anywhere under the mathematics wiki outside dot-folders, among the
  tracked and non-ignored untracked files. The `leads/` folder's own `_index.md`
  is never one, and a deeper `leads/x/y/_index.md` is not one.
- **Findings.** One per defect, each naming its page: `research_state` missing
  or not one of `candidate`, `ready`, `blocked`, `deferred`, `closed`;
  `review_status` missing or not one of `unreviewed`, `reviewed`,
  `needs_update`; a `desc` that does not begin with `Closed (<outcome>): ` (the
  outcome `resolved`, `refuted`, `superseded` or `no longer applicable`) while
  `research_state` is `closed`, or that begins with it while `research_state` is
  not `closed`, the `desc` read as its loaded value so a block scalar counts;
  `last_reviewed` present but not a calendar date `YYYY-MM-DD`; a target field
  (`LEAD_TARGET_FIELDS` in `tools/constants.py`) missing or not a nonempty list
  of distinct positive integers, booleans rejected; a forbidden key
  (`LEAD_FORBIDDEN_KEYS` there) present; frontmatter missing or invalid, a
  duplicate key included, which ends that page's checks. The audit checks keys
  and vocabulary only: a closed page's outcome is read from its `desc` prefix,
  and the prose rules (a deferred page records its reason) are not checked.
- **Output.** Streams follow the convention above. Each finding prints on its
  own line as `<path>: <message>`, then the summary
  `lead audit: N lead page(s), F finding(s)` (stderr when there are no findings,
  stdout otherwise), then `Lead audit passed.` on stdout with exit 0 when there
  are no findings. Findings exit 1. A command or usage error exits 2: no
  checkout at the root, or no mathematics wiki under it.

### License audit contract

`collatz license-audit [--path <repo root>]` audits the library cards' `license`
terms against the third-party files they hold and the holding policy, and each
held PDF's transcription; `library/_index.md` "Holding policy" states what a
card records. The gate's `library licenses` leg runs the same audit.

- **Cards.** The `_index.md` exactly `LIBRARY_CARD_DEPTH` folders
  (`tools/constants.py`, 1 here: `library/<slug>/_index.md`) below `library/` at
  the repository root (`LIBRARY_DIR` there), outside dot-folders, among the
  tracked and non-ignored untracked files. The library's own `_index.md` is
  never one, nor is any index at another depth. A repository without `library/`
  is a note, not an error.
- **Held files.** Every file directly in the card folder is a third-party file
  the card holds, each carrying a term, except the corpus's own: its markdown
  pages and its records, files ending `.json` or `.json.gz`. A PDF, a source
  bundle, a page capture and a file of any other kind are held alike. A markdown
  file without frontmatter is a transcription of the work, never an authored
  page: it shares the term of the held file its stem names (`<stem>.pdf` for
  `<stem>.md`), and is held itself when no such file is held. Files in
  subfolders carry no term of their own: `.arxiv/` holds records, and the
  conversion sidecars `.convert/`, `.html/` and `.tex/` (an extracted arXiv
  source, or a source bundle from outside arXiv, which has no record) carry the
  work's text under the term of the held file beside them. Beside no held file,
  the sidecars are held under each term the card records, so the text left when
  a file is removed stays audited. Only tracked and non-ignored files are read,
  so a sidecar git ignores is not held. In this repository the root `.gitignore`
  ignores all three sidecars, so none is held.
- **The `license` key.** A scalar term when the card holds exactly one held
  file; a mapping from file name to term, keys in byte order, when it holds
  several; optional when it holds neither a file nor a sidecar, so the term a
  card read stays when its file is not held.
- **The holding policy.** With `LIBRARY_OPEN_TERMS_ONLY` (`tools/constants.py`)
  set, a held file under a term that is not an open license is a finding: the
  library holds a paper's file only under an open license, and otherwise the
  card cites the source. `reserved`, `unstated` and every Creative Commons term
  with a NonCommercial or NoDerivatives element, in SPDX or `LicenseRef-CC-*`
  spelling, are not open; every other term of the vocabulary is. The constant is
  `False` in a repository that records terms without enforcing the policy yet.
- **Transcriptions.** Each held `<stem>.pdf` has its transcription `<stem>.md`
  beside it, a markdown file without frontmatter, unless the card's
  `transcription` key records why not: `book` (a whole book), `terms` (holding
  terms that forbid a full copy) or `unreadable` (a source the converter cannot
  read), `TRANSCRIPTION_REASONS` in `tools/core/audits.py`. The key is absent
  when every held PDF has its transcription, a scalar reason when the card holds
  one PDF, and a mapping from each untranscribed PDF's file name to its reason,
  keys in byte order, when it holds several. Other held files need no
  transcription; [[anatomy]] "Library cards" states the rule. In a node checkout
  a held PDF with neither is a note, not a finding: a node converts nothing, so
  its transcription is pending there. A node checkout is one whose current
  branch is the one the `NODE_BRANCH` environment variable names, or a
  descendant node's branch under it (that name, a dot and the rest), where a
  node's step commits a child's inputs; the engine running a node exports the
  variable into each step it launches, so the commit hook and the merge
  validation a step runs inherit it. Every other checkout, the clone a run lands
  in among them, reports the finding whatever the variable names.
- **Vocabulary.** An SPDX license identifier as the SPDX list spells it, a
  single identifier with no space, `+` or parenthesis
  (`packaging.licenses.canonicalize_license_expression(term) == term`); a
  Creative Commons license named without a version, one of `LicenseRef-CC-BY`,
  `LicenseRef-CC-BY-SA`, `LicenseRef-CC-BY-ND`, `LicenseRef-CC-BY-NC`,
  `LicenseRef-CC-BY-NC-SA`, `LicenseRef-CC-BY-NC-ND` (`LICENSE_REFS` in
  `tools/core/audits.py`; no other `LicenseRef-` term); `reserved` (all rights
  reserved, the usage notice quoted on the card); `unstated` (no terms found).
- **arXiv cross-check.** For each held `<stem>.pdf` with a record
  `.arxiv/<stem>.json` in the card folder, the card's term for the file must
  equal the record's mapped license: a Creative Commons URL
  `creativecommons.org/licenses/<elements>/<version>/` maps to
  `CC-<ELEMENTS>-<version>` with the elements uppercased,
  `creativecommons.org/publicdomain/zero/1.0/` to `CC0-1.0`,
  `arxiv.org/licenses/nonexclusive-distrib/1.0/` to `reserved`, and an empty or
  absent license to `reserved`, arXiv's assumed license; http and https, with or
  without a trailing slash, both match. A record URL with no mapping is a
  finding. A card term `reserved` against a different mapped value is a note
  (`confirm the card quotes the printed notice`), not a finding; a term outside
  the vocabulary is not cross-checked.
- **Findings.** One per defect, each naming its card: held files or sidecars
  without a `license`; a mapping for one held file or a scalar for several;
  mapping keys that do not name exactly the held files (the missing and extra
  ones named) or are out of byte order; a term outside the vocabulary; a held
  file, or the sidecars beside none, under a term that is not an open license,
  under the holding policy; the term of a PDF disagreeing with its arXiv record;
  a record URL with no mapping; a held PDF with neither its transcription nor a
  transcription reason, outside a node checkout; a reason for a PDF that has its
  transcription, for a file that is not a held PDF or on a card holding no PDF;
  a reason outside the vocabulary; a `transcription` mapping for one PDF, a
  scalar for several, or keys out of byte order; frontmatter missing or invalid,
  a duplicate key included, which ends that card's checks.
- **Output.** Streams follow the convention above. Each finding prints on its
  own line on stdout as `<path>: <message>`; the notes and the summary
  `license-audit: N cards, H held files, F findings, M notes` print on stderr;
  then `License audit passed.` prints on stdout with exit 0 when there are no
  findings. Findings exit 1. A command or usage error exits 2: no checkout at
  the root, or no mathematics wiki under it.

## Collatz-specific

The rules below are specific to this repository and hold in addition to the
shared text above; a sentence that differs from the shared text says that it
governs here.

### Library surface

- `tools.core.maps` -- `collatz_c`, `collatz_t`, `syracuse` (exact canonical
  definitions), `c_step`/`t_step`/`syr_step` with generalized `(m, b)`
  parameters covering the `3n-1` twin and `5n+1` cousin. `syr_step` returns
  `(odd_value, valuation)`. Step counts are never comparable across maps; every
  function names its map.
- `tools.core.dyadic` -- `v2`, `vp`, `odd_part`, `v2_fraction`. Zero is refused
  (its valuation is infinite).
- `tools.core.words` -- `parity_word`, `word_affine` (`(a, rho)` with
  `T^k(n) = (m^a n + rho) / 2^k`), `prefix_affine` (fused), `class_word`
  (residue mod `2^k` -> word, the Terras bijection), `realizer` (exact cycle
  fixed point `rho / (2^k - m^a)` as a `Fraction`).
- `tools.core.orbits` -- `orbit`, `orbit_until`, `hitting_time`,
  `total_stopping_time`, `stopping_time` (sigma), `coefficient_stopping_time`
  (chi), `find_cycle`. Reaching 1 is the open question, so every search takes a
  required `max_steps` and answers `None` at exhaustion -- exhaustion is data,
  not an error.
- `tools.core.exactlog` -- `sign_log2_form(a, b)` (exact sign of `a + b*log2(3)`
  by integer power comparison) and `log2_enclosure(n, p)` (certified `Fraction`
  bounds at width `2^-p`).

The canonical `evidence/main.py` shape:

```python
import sys

from tools import Checker, evidence_parser, stopping_time

arguments = evidence_parser('Verify the claim statement.').parse_args()
checker = Checker()
bound = 10**3 if arguments.quick else 10**6
checker.check('sigma(27) = 59', stopping_time(27, max_steps=bound) == 59)
sys.exit(checker.finish())
```

**Recipe: a certified continued-fraction ladder of log2 3.** Several g0 evidence
legs need the convergents p_j/q_j (the corner cells are convergent
denominators). The dependency-free certified route: `log2_enclosure(3, bits)`
gives exact `Fraction` bounds `lo <= log2 3 <= hi`; run the continued-fraction
algorithm on `lo` and `hi` simultaneously and keep partial quotients only while
the two agree -- every emitted quotient is certified, no mpmath, no floats. 2200
bits certifies 215+ terms (level 43, the corner cell 205632218873398596256,
needs ~45); validate the small upper convergents additionally by exact
`3^q < 2^p` integer comparison. Worked instances: the evidence legs of g0 claims
L531 and L337.

### Ledger examples

In `wiki/standing.md`, `L24_windowed_descent_schema` reads "windowed descent
schema". Look one ledger row up with `grep '^| L527 |' wiki/lemmas.md`.

### Reference linter contract

`collatz reflint [--path <repo root>]` checks eight surfaces and exits nonzero
on findings (`path:line: message` on stdout, advisory notes on stderr):

1. Every relative path reference in the repository's markdown resolves on disk,
   including plain cross-root links between `wiki/` and `docs/`. External URLs,
   anchors, and code-masked text are out of scope; absolute paths are findings.
   Wikilinks belong to the wikilink sweep.
2. Every wikilink under the three wiki roots (`wiki/`, `library/` and `docs/`)
   resolves to a page or asset -- `wiki lint` is blind to directory-form targets
   that never arrive, so this sweep owns them; code-masked and placeholder
   targets never count.
3. Generated files regenerate to an empty diff: the ledger and the standing
   view, each reported as missing or stale by name. The ledger scan's own
   findings surface here too: malformed claim frontmatter and, inside
   `wiki/theory/`, claim-shaped folders lacking an `_index.md` or nested under a
   `leads/`, `routes/`, or `doors/` folder or inside another claim. Research has
   no required lead/route/door taxonomy; its optional organizing labels do not
   create claims or verification tiers.
4. Every `depends_on` id in claim frontmatter names an existing claim: an edge
   naming no claim books exposure against nothing and is unreachable by any
   blast-radius sweep.
5. Cited standings: a page of the research layer (`wiki/research/` and
   `wiki/theory/`, outside evidence records, refutation records and the folders
   of refuted claims) that writes a tier or a status beside a claim id, in the
   forms the check reads (`L21 (tier 1)`, `L147(c) (proved, tier 0)`,
   `L585 stands at tier 1`, `L21 and L22 are both rows tier 1`,
   `L418 is refuted`), writes the ledger's, a stale row with its stale mark; and
   a refuted claim is not cited as a warrant (`by L419`, `L419 gives`) in a
   sentence that does not say it is refuted. A clause that dates, conditions or
   negates the citation is the page's own history or hypothesis and is not
   checked; wikilinks are read by their labels; code is masked. The drift this
   catches is the research layer's: a tier raised or lowered on a card, or a row
   refuted, while the pages that cite it keep the old words.
6. The claim surface and `lean/Manifest.json` join coherently, both directions.
   Forward: every `tier: 2` claim's `lean:` declaration appears in the manifest.
   Kernel-dependency disclosure: every id in a manifest claim row's `depends`
   list (the other claims whose namespace constants the proof closure reaches)
   must appear in that claim page's `depends_on` — a kernel proof never rides an
   undisclosed input. Compiler assumption: a manifest claim row whose `compiler`
   list is nonempty requires `assumes: compiler` on the card, and the key
   requires a nonempty list. The manifest's shape is checked before the join: a
   claim row whose `compiler` or `depends` is missing or malformed, a manifest
   without the `claims` array, or a surfaced declaration without its row is a
   malformed-manifest finding, and a missing `compiler` is never read as an
   empty list. Backward: every claim-surface declaration there
   (`Collatz.L<id>.statement|claim|refutation`) belongs to an existing claim
   whose `lean:` pin names one of its own surfaced declarations, and the surface
   must match the claim's status -- the `statement` declaration anchors every
   surfaced claim, `refuted` status and a `refutation` declaration require each
   other, `proved` status requires the `claim` declaration, and a statement-only
   surface on an open claim with a `lean:` pin is green. One sanctioned
   intermediate: a `claim` declaration while status is still `open` (the proof
   landed first) is an advisory note -- wiki promotion by a non-author remains
   pending -- never a finding. While `lean/` is absent the check is skipped with
   a note.
7. Machine-local references (convention 8): every tracked or non-ignored
   untracked text file, read from `git ls-files` and swept UNMASKED (code spans
   and fences count, since code and recipes carry paths too), is free of
   references into another machine or checkout: absolute home paths (a leading
   slash before `Users/` or `home/`), the private temp root, paths into a
   Fractal node's private state, and named checkouts under `.worktrees/`. A
   match inside an `http://` or `https://` URL is the web server's path, not
   this machine's, and passes; a `file://` URL, a bare path and an image target
   stay findings. A machine-local path that a held source prints in its own
   text, which its transcription and sidecars keep as printed, passes only in
   files under that source's folder, by its entry in the register
   `_PRINTED_LOCAL_PATHS` in `tools/core/reflint.py` (the folder and the exact
   printed string); registering one is a tools change covered by the tools test
   suite, and any other match in those files is still a finding. A node's state
   lives at `.fractal/<node>/`; a child node's name carries a dot (Fractal names
   each child after its branch, `<parent>.<child>`, while the root node rides
   the user's own branch), so a dotted name under `.fractal/` points into one
   child node's private tree and is a finding labeled `cross-world node path`; a
   named checkout under `.worktrees/` (where Fractal keeps the per-node Git
   worktrees) is labeled `cross-world worktree path`. A `git show <rev>:<path>`
   citation is for corpus paths: a dotted node path under `.fractal/` stays a
   `cross-world node path` finding even with a revision anchored to it, so a
   retained copy is cited by the commit it was recovered from ("recovered from
   commit `<rev>`, where it was the verifier's tracked `REPORT.md`"), never by
   the node path. A bracketed name under `.fractal/` is a placeholder whatever
   it holds and passes, and a retained copy that brackets a real node name
   records the substitution on its home page. The `.fractal/` and `.worktrees/`
   trees are themselves exempt, with a note on stderr. Private runtime data must
   not appear in the publication tree. Outside a Git checkout the machine-local
   sweep is skipped with a note.
8. Retired conventions paths (the swap guard): every tracked or non-ignored
   untracked text file, swept UNMASKED like surface 7, is free of the thirteen
   conventions page names and the `nodes/` folder under `wiki/`, the folder the
   conventions left at the folder swap (now the mathematics wiki) -- in a plain
   path ending at `.md` (or at the folder's slash), in a relative link that
   climbs to that folder, and in a wikilink whose target ends at the name, its
   label or its fragment; a longer target behind the same climb is a folder of
   the mathematics wiki and passes. The names are reserved as well: a
   `<name>.md` page or a `nodes/` folder at the top of the mathematics wiki is a
   finding, reported by its path with no line. Retained copies and the filed
   records the linter lists by path (the records that kept a retired path as
   history at the swap, under their resolve-at-the-base rule) are exempt; a
   record filed later is swept. So are the lines between the dated note's
   markers in `verification.md` (`<!-- swap note 2026-10-05 -->` and
   `<!-- end swap note -->`), which hold the mapping table; the markers belong
   to that page alone, exactly one pair, and a marker elsewhere or an unpaired
   one is a finding.

Surfaces 1 and 2 skip a converter canonical -- the `.md` at a held PDF's stem in
its `library/<folder>/`, the paper's own words in full and never a page -- and
the predicate is `is_library_canonical` in `tools/core/files.py`, so widening or
narrowing the exemption is a tools change covered by the tools test suite.

**Manifest schema the linter reads** (the contract for `lake exe audit`): an
object whose `declarations` array holds fully qualified declaration-name strings
or objects carrying a `name` field. Anything else is a finding. Claim rows ride
the manifest's `claims` array (`id`: an `L<n>` string, `depends`: a list of
`L<n>` strings, `compiler`: a list of objects with string fields `axiom`,
`declaration`, `module`); a present `compiler` value of another shape is the
finding `compiler must be a list of axiom records`. The kernel-dependency and
compiler-assumption checks read only what the manifest records, so a manifest
emitted without claim rows silently skips them.

### Display gate contract

`collatz display-gate [--path <repo root>]` scans corpus `.md` and `.py` files
under `wiki/` and `library/` and reports recognized rational equality displays
with their source lines and exact directions. The rational checks use a
restricted integer arithmetic grammar; registered repaired and irrational sites
have separate checks. The registers are the module-level tables `REPAIRED_SITES`
and `REGISTERED_IRRATIONAL` in `tools/core/display_extinction.py`, so
registering a site is a tools change covered by the tools test suite. Exit 0
means those checks pass and the required sites remain present. Exponent
expressions and unregistered irrational displays are outside that coverage and
need separate justification. The scan skips a converter canonical -- the `.md`
at a held PDF's stem in its `library/<folder>/`, the paper's own words in full
and never edited to satisfy a check -- and the predicate is
`is_library_canonical` in `tools/core/files.py`, so the exemption is a tools
change covered by the tools test suite. The scan also skips any path with a
dot-directory part, such as the converter's record files under `.convert/`.

### Gate battery command

`collatz gate [--path <repo root>] [--lean | --lean-if-changed] [--strict] [--settled] [--precommit/--no-precommit]`
runs the whole binding convention-6 battery as one command, printing and exiting
under the gate output contract above: both generated views current, the problem
and claim pages consistent with the claims schema (the `problem claims` leg,
below), `wiki update --check` + `wiki lint` clean per wiki root, the reference
linter clean, the display gate clean, the library license audit clean (the
`library licenses` leg), the root Python test suite green, and pre-commit clean
on every working file the configuration covers. The gate reads the top-level
`files` and `exclude` patterns of `.pre-commit-config.yaml` and applies them as
pre-commit does, so the two agree without a hand-kept mirror: the hooks stay off
the converter's sidecars and canonical conversions, the evidence records (an
`evidence/` folder's `assets/`, and its `verify/` apart from the Markdown report
pages) and the Lean project apart from `lean/README.md` and the three gate
scripts under `lean/scripts/` (`audit_selftest.sh`, `gate.sh`,
`selftest_digest.sh`, checked by shfmt and shellcheck); the Markdown formatter
also stays off the problem folders (the problem pages and their claim pages),
the library, research and theory pages, whose LaTeX it would escape, and off the
generated claim views. Mutating hook coverage uses Git's file list and fails on
Git errors, excluding symlinks and paths below symlinked directories. It does
not use the explicit non-Git fallback available to read-only reference/display
inspection. The native gate covers the accepted native closure, compiler-assumed
proofs included: the audit re-evaluates every compiler axiom on each run under
[[compiler_trust]].

The three wiki roots validate page names by the same rules, `ascii` and
`identifier` in each root's `.wiki/settings.json` naming block. The mathematics
and library roots allow `.` in a name, because the wiki tool validates a
non-Markdown page (a held PDF, an evidence program) by its full file name,
extension included.

### Problem claims contract

The required `problem claims` gate leg reads every problem page (an `_index.md`
under `wiki/problems/` carrying a `status`) and the claim pages of its `claims/`
folder, and checks them against the claims schema in [[anatomy]] "Problems and
claims": the keys and their vocabularies (`tags` against `PROBLEM_TAGS` in
`tools/constants.py` when that constant closes the vocabulary), the claim page
name `<YYYY_MM_DD>_<claimant>.md`, the `authors` list (distinct nonempty names
after `desc` and before `status`; a claim page without it is counted in the
leg's detail and is a finding with `--settled`), the evidence list's fixed
order, its presence on an accepted claim and its absence from a pending one,
each link's `url`-first shape, kind and date (`YYYY-MM-DD`, or `YYYY-MM` or
`YYYY` when only the month or the year is known), the `submitted` date (a
calendar date, or `null`), the **Covers.** paragraph of a partial claim, the
**Depends on.** wikilinks (wiki pages, each resolving, none unaccepted under an
accepted claim; or library result pages, each resolving, reported as a note with
the page's read status and never counted toward the standing, a card in place of
a result page being a finding), the optional `parts` list (distinct short
labels) and each partial claim's `settles` labels (only on partial claims, only
labels the problem lists), and the derivation of the problem's `status` and
`claim` from its claims, part by part where parts are listed. A `not_provable`
or `not_disprovable` claim states one side of an independence result and must be
partial: on its own it leaves the problem, or the part it settles, open, and one
accepted claim of each kind settles it as `independent`. A problem with no claim
page that stands `open` with claim `none` has the standing zero claims derive,
so the leg neither counts it nor fails it. Any other standing on a problem with
no claim page is provisional: the leg counts such problems in its detail and
passes; with `--settled` each is a finding, the mode a release gate uses once
the claim pages are written. `collatz problem-claims` runs the same check
standalone, and `collatz problem-claims --write` sets the derived values on
every problem that has claim pages before checking; repeatable
`--problem <slug>` selections scope the write and the check alike. The leg reads
frontmatter and the two labeled paragraphs only; it assesses no mathematics and
awards no standing. The shared module `tools.core.problem_claims` is the sibling
repositories' common code and knows no problem numbering, area list or site.

### Merge screen contract

The screen is optional coordination support when contributions have assigned
ownership or custody constraints. It does not replace the required repository
battery or establish the correctness of the mathematics.

`collatz screen [--path <repo root>] --owner <name> --docket <prefixes> --target <ref> --candidate <ref> [--id-block lo:hi] [--custody prefix=custodian]... [--anchor <rev>] [--admit CHECK:path --warrant '<text>']... [--exclude-prefix <prefix>]...`
is the integration gate's runnable carrier — the mechanical contract is
[[integration_gate]]'s: resolved hashes printed, the merge rehearsed uncommitted
in a self-managed scratch worktree, one verdict line per check (C1 scope, C2
custody, C3 ids, C4 tiers, C5 freshness, C6 gates, C7 refuted standing), and a
final verdict. Explicit private bookkeeping exclusions must be named with
`--exclude-prefix`; no runtime directory is excluded by default. Exit 0 iff no
BLOCK and the baseline holds (2 on a failed baseline). C6 runs the binding gates
on the rehearsed tree: wiki lint per touched root, the reference linter, the
display gate, plus the conditional legs — pytest when `tools/`, `tests/`, root
`pyproject.toml`, or root `uv.lock` is touched, pre-commit on the touched paths
the configuration's top-level `files` and `exclude` patterns cover, read from
`.pre-commit-config.yaml` as the gate reads them; a `lean/` touch is FLAGGED
(build, audit, and self-test stamp validation owed, never silently certified). A
recorded waiver — `--admit CHECK:path` paired in order with `--warrant '<text>'`
— prints a `[WAIVED]` verdict line carrying the warrant, so the screen's output
is the complete decision record: re-running with the recorded waivers reproduces
the decision, not just the blocks. Unused admissions are disclosed as notes.

The CLI rejects malformed allocation blocks, empty docket/custody components,
and unpaired admissions before inspecting the repository. Malformed candidate
claim IDs or tiers produce BLOCK findings rather than aborting the decision
record. C6 emits one verdict with BLOCK taking precedence over FLAG, and FLAG
over PASS; failed commands retain bounded, single-line diagnostics from both
output streams. Unavailable pre-commit is a FLAG, never PASS. Failed Git file
enumeration blocks C6 before any mutating hook runs.

Screened Python commands load the rehearsed checkout's own `tools` package and
root `pyproject.toml`, with a fresh bytecode cache per subprocess. The
interpreter and installed dependencies still come from the invoking environment.
A project or lockfile change is therefore FLAGGED for a fresh environment sync,
wheel/install, and entry-point validation outside the screen. A passing
current-tree ID check does not establish lifetime uniqueness of an allocation:
C3 does not search a durable history of deleted or retired IDs. Maintainers must
establish that the allocated block is unused before authorizing new claims; this
obligation is not discharged by a PASS verdict.

### Hooks contract

`collatz install-hooks [--path <repo root>]` installs the repository's pre-push
hook, part of the standard setup in `AGENTS.md`: the publication guard (no
runtime records in a pushed tip) followed by `git lfs pre-push`, which uploads
the objects behind the PDF pointers being pushed and fails the push with exit 2
when git-lfs is not installed. It is the upload path for the PDFs: the installer
replaces Git LFS's own pre-push hook (the `git lfs pre-push "$@"` stub that
`git lfs install` and a clone made with the LFS filters set both write), so run
it after `git lfs install`; any other hook it does not own is refused, never
overwritten. A linked worktree shares the clone's common Git hooks, so
installation affects every checkout in that clone. Consult `tools/README.md` for
the supported publication policy and invocation; a local hook complements review
and does not make ordinary documentation timeless by itself.

### Historical declarations

The runner here reads the date of a historical program's text from its
declaration: `historical <YYYY-MM-DD>` lists the program with that date, and
`historical` without its date fails the program without running it. This governs
here.
