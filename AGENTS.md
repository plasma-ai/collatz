# AGENTS

This file provides guidance to coding agents (Claude Code, Codex) when working
with code in this repository.

## Overview

Guidance for agents working on the Collatz research corpus. The mathematics wiki
is the plasma-wiki under `wiki/`: `wiki/theory/` holds precise claims, proofs,
refutations, and evidence, `wiki/research/frontiers.md` maps research directions
and obstructions, and `wiki/problems/` holds one folder per problem the corpus
tracks, its page and its claim pages; `library/`, a second wiki beside it, holds
source documents, digests, and extracted results, and the two wikis link each
other through the wiki tool's external links. `docs/` extends these instructions
with repository rules and conventions, and `tools/` holds the shared package and
its maintained commands.

### Read first

Read `README.md` first, then `docs/anatomy.md` for the corpus conventions. Read
`docs/verification.md` and `docs/evidence.md` before changing proof standing.
Before choosing or attacking a research route, read `docs/approach_vetting.md`.
Read `docs/math_authoring.md` (page mechanics and formatting) and
`docs/weaving.md` (how labeled links between claims, research, and sources are
written) before writing corpus pages, and `lean/README.md` and
`docs/lean_authoring.md` before Lean work. `docs/tools.md` records the tooling
contracts; use `wiki map --path docs` to find further guidance. Independent
examinations follow their commissioned read set and verification rules; general
reading links do not expand that set.

### Research policy

Aim at solving meaningful mathematical problems. Sustained attacks own editable
proof sketches and may replace their decomposition or the existing strategy.
Each round of work on an attack places the bet with the highest expected value
toward solving its target and aims at tangible progress along its sketch, real
distance toward the target, as `docs/research.md` "Develop the argument" defines
it; agents tend to undershoot toward more reachable goals, and reaching one does
not advance the target. Partial results and obstructions met on the way are kept
at their exact standing, but they are not the round's goal. Where known methods
stall, attempt boldly: seek connections not yet made to the problem and build
new theory. A failed attempt is useful work when it meets the conditions in
`docs/research.md` "Develop the argument", and every failed attempt ends in a
post-mortem that asks whether to retry its angle or revise the sketch. Boldness
governs what is attempted, never what is claimed. Scouting can precede a sketch
and aims to lay one out. Independent examinations keep their charge to refute,
and other non-research work its own product. Collaborators may build on explicit
provisional premises; sharing or reusing a result does not trigger an
independent audit. Attack first; spend on verification only when a result
becomes load-bearing, is about to be built on or contested, or is claimed as a
solution. Commission review when pivotal uncertainty threatens substantial
wasted effort, and preserve the exact standing of every retained result.
`docs/research.md` explains the method; `docs/anatomy.md` "Tiers" states when
review is commissioned.

## Build & Development

Steps that only this repository needs, and their place in the sequences below,
are listed under `## Collatz-specific`.

### Git LFS

PDFs are stored in Git LFS. Data assets over 1 MB are stored in Git LFS as well,
each by an exact path line in `.gitattributes` under "Data assets over 1 MB", so
small JSON and TSV files stay plain text; a change that lands such a file adds
its line. History is not rewritten: the file is re-added as a pointer. The
conversion sidecars `.tex/`, `.html/` and `.convert/` beside a library PDF are
working files: the root `.gitignore` ignores them, so a clone has none, and the
tools that fetch and convert sources rebuild them in the checkout where they
run. The converter's records there, each work's state file and ledger
(`_state.json`, `_history.jsonl`), review notes (`_notes.md`) and repair page
payloads (`_execution/*/pages/*.md`), stay local to that checkout, so the
converter's `diff`, `state`, `check` and `status` commands need a local pass
first. A pass in a clone finds no record for a canonical, so it treats a tracked
canonical as curated and never replaces it without a deliberate re-conversion.
The `.arxiv/` record beside a held arXiv PDF is tracked, since the license audit
reads it (`docs/tools.md` "License audit contract"). The canonical conversions
and the `.arxiv/` records land byte-exact, since pre-commit's rewriting hooks
skip them, and the converter's tree lock under `library/` is git-ignored.
Install Git LFS and run `git lfs install` once before cloning, so the clone
fetches the PDFs. In a clone whose PDFs are still pointer text, run
`git lfs install` inside the clone and then `git lfs pull`; `git lfs pull` alone
leaves the PDFs as pointer text until the clone has the LFS filters.

### Python tooling

The root `pyproject.toml` owns packaging, dependencies, and Python check
configuration. Shared Python code lives in `tools/` (distribution
`collatz-tools`, import `tools`, CLI `collatz`); all tooling and repository
tests live in root `tests/`, outside the mathematical corpus. The separate
import and CLI names and tracked root `uv.lock` are deliberate choices. This
manually maintained project is not cruft-managed. Use the repository-local
`.venv/`, not a global editable install. From the repository root:

```sh
uv sync --locked --group test --group lint --group type
uv run --no-sync pre-commit install
uv run --no-sync wiki config --path wiki
uv run --no-sync wiki config --path library
uv run --no-sync wiki config --path docs
```

### Lean

Lean uses [elan](https://github.com/leanprover/elan) and the toolchain pinned in
`lean/lean-toolchain`; `lean/README.md` holds the project's operating
instructions:

```sh
(
  cd lean &&
  lake exe cache get &&
  scripts/gate.sh
)
```

`lean/scripts/gate.sh` is the complete Lean gate: `lake build`,
`lake exe audit --check`, the self-test stamp validation, and the kernel replay;
`collatz gate --lean` runs the same script.

### Checks

The three wiki roots are `wiki/`, `library/`, and `docs/`; `collatz gate` checks
all three. After changing claims, regenerate the ledger before updating the
mathematics wiki: `collatz ledger` regenerates the two generated claim views,
`wiki/lemmas.md` (the ledger) and `wiki/standing.md` (the compact standing
table). Look up one claim's row with `grep '^| L<id> |' wiki/lemmas.md`; pinned
to a revision, `git show REV:wiki/lemmas.md | grep '^| L<id> |'`.

```sh
uv run --no-sync collatz ledger
uv run --no-sync wiki update --path wiki
uv run --no-sync wiki lint --path wiki
uv run --no-sync wiki update --path library
uv run --no-sync wiki lint --path library
uv run --no-sync wiki update --path docs
uv run --no-sync wiki lint --path docs
uv run --no-sync collatz gate --lean
```

`collatz gate --lean` runs the complete repository battery and reports each leg.
Without `--lean`, the Lean checks are visibly skipped; `--lean-if-changed` runs
them only when the `lean/` tree differs from the validated-tree receipt
(`lean/.lake/validated.json`), a gate convenience and never an acceptance
record, written only for a pass on the tracked text and never trusted beside a
file under `lean/` outside the build folder that Git does not track, and fails,
trusting no receipt, while `lean/` tracks a path whose name
`lean/scripts/gate.sh` refuses; `--strict` fails a leg whose required tool is
unavailable instead of skipping it. The gate never runs mathematical evidence
and awards no verification tier. Run expensive claim evidence separately when
the change affects it; passing the repository battery does not certify every
mathematical computation. `docs/tools.md` "Gate battery contract" states the
battery's rules. `collatz evidence` runs every evidence entry point (or
`--select <owner path>` for one owner's) and writes a private report under
ignored `tmp/evidence/`; it gates nothing, and `docs/tools.md` "Evidence command
contract" states its rules.

## Binding conventions

Convention numbers are immutable, and a citation names a heading or a numbered
convention, never a line; `docs/verification.md` "Exact subjects and durable
evidence" states the numbering and citation guarantee.

01. **Corpus law.** `docs/anatomy.md` governs mathematical contributions;
    `docs/verification.md` defines independent verification. Research is
    free-form, but its established results, conjectures, and limitations must be
    distinguishable. Precise open and refuted claims belong in theory too.
02. **Tier honesty.** Tiers are warranted by this tree: 2 = Lean proof passing
    the axiom audit, any compiler axioms recorded on the card as
    `assumes: compiler`, plus independent whole-statement fidelity audit; 1 =
    independent, fresh-context adversarial verification; 0 = author-recorded.
    The complete warrant for each tier is stated in `docs/anatomy.md` "Tiers".
    Never promote your own work or claim a tier the retained evidence cannot
    support.
03. **Timelessness.** Retained pages explain the mathematics and reusable
    procedures. Run logs, active assignments, budgets, queues, and session notes
    belong in ignored `tmp/`, local runtime storage, or outside the repository.
    A fresh clone must need no previous-run cleanup. `docs/anatomy.md` states
    the rule.
04. **Re-runnable evidence.** Verify a claim by running its `evidence/main.py`.
    Cached success output warrants nothing. Preserve necessary witnesses, exact
    inputs, and independent verification records with the mathematical claim. A
    verification record identifies its subject by path and date (see convention
    9). A path change must not change a check or the statement it audited. See
    `docs/evidence.md` "Local executable evidence".
05. **Generated views.** Never hand-edit `wiki/lemmas.md`, `wiki/standing.md`,
    `lean/Manifest.json`, or wiki index link rows. Fix their source and
    regenerate. See `docs/anatomy.md` "Generated views".
06. **Gates before commits.** Wiki update and lint must be clean on all three
    roots, and every other leg of the repository battery, including pre-commit,
    must pass. Lean changes require the complete Lean gate: build, axiom audit,
    self-test stamp validation, and kernel replay (`lean/scripts/gate.sh`). Use
    `collatz gate --lean` for the full battery. See `docs/tools.md` "Gate
    battery contract".
07. **Claim IDs.** `L<n>` IDs are immutable and never reused. Coordinate new
    allocations with the maintainers before parallel work; uniqueness is checked
    by the ledger. Existing claims retain their IDs when moved. See
    `docs/anatomy.md` "Naming".
08. **Self-contained corpus.** Committed content must not depend on
    machine-local paths, private session artifacts, or private archives.
    Mathematical references and their required evidence must remain accessible
    to a reader of the repository. Committed files are identified by path and
    date, not by commit or byte hash (see convention 9). `docs/anatomy.md`
    "Naming" and `docs/evidence.md` state the rule.
09. **Paths and dates, not hashes.** A verification, review, grading or
    acceptance record names what it examined by its repository-relative paths
    (with line ranges, sections and reading depth where it has them) and the UTC
    date of the examination. Tracked content carries no commit, tree or blob id,
    no file or folder named after a commit, and no per-file hash: the history
    may be squashed, and a record must stand without it, even though the exact
    text it examined may then be lost. A later substantive change to examined
    text is disclosed on the owning page. A retained check reads its inputs from
    the tree by path, never from a commit. A checksum or commit id appears only
    where it is absolutely necessary, on the closed lists in
    `docs/verification.md` "Exact subjects and durable evidence": tool data, the
    gold data under "Gold pins", the listed computed-result digests, and an
    external source's commit where a record relies on that exact content. A
    verbatim copy keeps the digests and commit ids it prints: a quotation of a
    source, an external URL, a transcription or retained copy of a third-party
    file, or a preserved snapshot of reviewed text. No program refuses to run
    because a file's hash changed, unless the file is gold data or the program
    is the Lean gate, which admits its own pins and its self-test stamp. Filed
    records may be edited in place to remove any other commit id or hash,
    replacing a removed commit with its UTC date where a sentence needs one, and
    to remove the names of people, agents, sessions and tool harnesses, keeping
    their paths, scope, dates and verdict. A filed record may also be edited in
    place where a sentence says where a file is kept and the repository does not
    hold that file: the sentence then says that the file is not held, no check,
    scope, date or verdict changes, and the record's index page lists the edit.
    Private run state that never reaches the default branch may name commits.
10. **No change logs.** Prose carries no change logs. Correct a page in place:
    never record what it used to say, when it changed or who changed it, since
    git holds that history. A date enters prose only as a fact in its own right:
    when a review examined or accepted something, when a Lean clean check or
    carry-forward check ran, when a literature search whose findings the page
    reports was made, a snapshot of an outside source that can change and that
    the page relies on, the reading of a license page, or an outside event in
    the history of a problem or a source, such as a publication. A filed review
    whose subject has since changed may say so on the owning page, without a
    date. The dated notes on moved paths in `docs/verification.md` are the one
    exception: the reference linter reads the markers around their mapping
    table, so they are an instruction to a tool, not a history.
    `docs/anatomy.md` states the rule.

## Collatz-specific

The rules below are specific to this repository and hold in addition to the
shared text above; a sentence that differs from the shared text says that it
governs here.

### Pre-push hook

Run `collatz install-hooks` last, after the Python tooling block and after any
`git lfs install`:

```sh
uv run --no-sync collatz install-hooks
```

It writes the pre-push hook: the publication guard (no runtime records in a
pushed tip) followed by the Git LFS upload of the PDFs behind the pushed
pointers. The installer replaces Git LFS's own pre-push hook, which
`git lfs install` and a clone made with the LFS filters set both write. A later
`git lfs install` inside the clone sets the filters, reports
`Hook already exists: pre-push` (exit 2), and leaves the hook in place; do not
take its `git lfs update --force` advice, which would replace the guard with
LFS's stub (re-run `collatz install-hooks` if that happens).
`git lfs install --skip-repo` sets the filters without touching hooks.
`docs/tools.md` "Hooks contract" states the rest of the contract.

### Display gate

The display gate is a leg of this repository's battery: `collatz display-gate`
must pass before a commit, with the shared legs. `docs/tools.md` "Display gate
contract" states the contract.

### Lean source pass

Here the complete Lean gate begins before the build, with the audit's source
pass: `lake exe audit --sources` reads every corpus source with Lean's own
parser and refuses an `example`, any command, option or attribute that is not on
its list, and each listed form through which a proof or a term runs code written
in the file. A kernel pin is a named theorem. Before any Lake call the launcher
admits the toolchain file, the lakefile and the manifest, and holds every
tracked file under `lean/` to its name and its bytes; its last line names the
`lean/` tree it judged, or says that it did not run on the tracked text.
`lean/README.md` "Before the build" states the lists and the rules; this governs
here where the shared text names the gate's parts.

### Problem pages

A problem is the folder `wiki/problems/<area>/<slug>/`, its page carrying
`status`, `claim` and `tags`, the first two derived from the claim pages under
its `claims/` folder as `docs/anatomy.md` "Problems and claims" states and its
tags drawn from the library's shelves; the `problem claims` gate leg checks
them, and `collatz problem-claims` runs the same check alone. The project's own
claims stay claim cards, named on the problem pages in prose. `docs/anatomy.md`
"Problem pages" states the names, areas and layout.
