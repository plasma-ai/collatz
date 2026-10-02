# AGENTS

This file provides guidance to coding agents (Claude Code, Codex) when working
with code in this repository. If you are not Claude Code (which already reads
parent directories), also check the parent directory for `AGENTS.md`.

## Overview

Guidance for agents working on the Collatz research corpus. `collatz/` is the
mathematical wiki: `collatz/theory/` holds precise claims, proofs, refutations,
and evidence; `collatz/library/` holds source documents, digests, and extracted
results; `collatz/research/frontiers.md` maps research directions and
obstructions. `wiki/` extends these instructions with repository conventions and
context, and `tools/` holds the shared package and its maintained commands.

### Read first

Read `README.md` first, then `wiki/anatomy.md` for the corpus conventions. Read
`wiki/verification.md` and `wiki/evidence.md` before changing proof standing.
Before choosing or attacking a research route, read `wiki/approach_vetting.md`.
Read `wiki/math_authoring.md` (page mechanics and formatting) and
`wiki/weaving.md` (how labeled links between claims, research, and sources are
written) before writing corpus pages, and `lean/README.md` and
`wiki/lean_authoring.md` before Lean work. `wiki/tools.md` records the tooling
contracts; use `wiki map --path wiki` to find further guidance. The repository
can be used without Fractal; its optional instructions start at
`campaign/AGENTS.md`. Independent examinations follow their commissioned read
set and verification rules; general reading links do not expand that set.

### Research policy

Aim at solving meaningful mathematical problems. Sustained attacks own editable
proof sketches and may replace their decomposition or the existing strategy.
Scouting can precede a sketch. Collaborators may build on explicit provisional
premises; sharing or reusing a result does not trigger an independent audit.
Attack first; spend on verification only when a result becomes load-bearing, is
about to be built on or contested, or is claimed as a solution. Commission
review when pivotal uncertainty threatens substantial wasted effort, and
preserve the exact standing of every retained result. `wiki/research.md`
explains the method; `wiki/anatomy.md` "Tiers" states when review is
commissioned.

## Build & Development

Steps that only this repository needs, and their place in the sequences below,
are listed under `## Collatz-specific`.

### Git LFS

PDFs are stored in Git LFS. Data assets over 1 MB are stored in Git LFS as well,
each by an exact path line in `.gitattributes` under "Data assets over 1 MB", so
small JSON and TSV files stay plain text; a change that lands such a file adds
its line. The rendered pages and the images inside the conversion sidecars
(`.tex/`, `.html/` and `.arxiv/` beside a library PDF) are covered by the
pattern lines under "Sidecar members" instead of exact path lines. Under
`.convert/`, the converter's working output, git tracks only each work's
records: its state file and ledger (`_state.json`, `_history.jsonl`), its review
notes (`_notes.md`) and the repair's committed page payloads
(`_execution/*/pages/*.md`), all plain text; the bulk renderings stay out. The
managed block that `mdconvert ignore collatz/library` writes into
`collatz/library/.gitignore` makes that choice and is itself tracked, so a clone
keeps every canonical's seed and repair record, while `mdconvert diff` against a
rendering needs a local pass first. The canonical conversions and the tracked
records land byte-exact, since pre-commit's rewriting hooks skip them, and the
converter's tree lock (`collatz/library/.mdconvert.lock`) is git-ignored.
History is not rewritten: the file is re-added as a pointer. Install Git LFS and
run `git lfs install` once before cloning, so the clone fetches the PDFs. In a
clone whose PDFs are still pointer text, run `git lfs install` inside the clone
and then `git lfs pull`; `git lfs pull` alone leaves the PDFs as pointer text
until the clone has the LFS filters.

### Python tooling

The root `pyproject.toml` owns packaging, dependencies, and Python check
configuration. Shared Python code lives in `tools/` (distribution
`collatz-tools`, import `tools`, CLI `collatz`); all tooling and repository
tests live in root `tests/`, outside the mathematical corpus. The separate
import and CLI names and tracked root `uv.lock` are deliberate choices. This
manually maintained project follows org patterns and selected template blocks;
it is not cruft-managed. Use the repository-local `.venv/`, not a global
editable install. From the repository root:

```sh
uv sync --group test --group lint --group type
uv run --no-sync pre-commit install
uv run --no-sync wiki config --path collatz
uv run --no-sync wiki config --path wiki
uv run --no-sync wiki config --path campaign/guides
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
`lake exe audit --check`, and the self-test stamp validation;
`collatz gate --lean` runs the same script.

### Checks

The three wiki roots are `collatz/`, `wiki/`, and `campaign/guides/`. After
changing claims, regenerate the ledger before updating the mathematics wiki:
`collatz ledger` regenerates the two generated claim views, `collatz/lemmas.md`
(the ledger) and `collatz/standing.md` (the compact standing table). Look up one
claim's row with `grep '^| L<id> |' collatz/lemmas.md`; pinned to a revision,
`git show REV:collatz/lemmas.md | grep '^| L<id> |'`.

```sh
uv run --no-sync collatz ledger
uv run --no-sync wiki update --path collatz
uv run --no-sync wiki lint --path collatz
uv run --no-sync wiki update --path wiki
uv run --no-sync wiki lint --path wiki
uv run --no-sync wiki update --path campaign/guides
uv run --no-sync wiki lint --path campaign/guides
uv run --no-sync collatz gate --lean
```

`collatz gate --lean` runs the complete repository battery and reports each leg.
Without `--lean`, the Lean checks are visibly skipped; `--lean-if-changed` runs
them only when the `lean/` tree differs from the validated-tree receipt
(`lean/.lake/validated.json`), a gate convenience and never an acceptance
record; `--strict` fails a leg whose required tool is unavailable instead of
skipping it. The gate never runs mathematical evidence and awards no
verification tier. Corpus checks require no Fractal installation. Run expensive
claim evidence separately when the change affects it; passing the repository
battery does not certify every mathematical computation. `wiki/tools.md` "Gate
battery contract" states the battery's rules. `collatz evidence` runs every
evidence entry point (or `--select <owner path>` for one owner's) and writes a
private report under ignored `tmp/evidence/`; it gates nothing, and
`wiki/tools.md` "Evidence command contract" states its rules.

## Binding conventions

Convention numbers are immutable, and a citation names a heading or a numbered
convention, never a line; `wiki/verification.md` "Exact subjects and durable
evidence" states the numbering and citation guarantee.

1. **Corpus law.** `wiki/anatomy.md` governs mathematical contributions;
   `wiki/verification.md` defines independent verification. Research is
   free-form, but its established results, conjectures, and limitations must be
   distinguishable. Precise open and refuted claims belong in theory too.
2. **Tier honesty.** Tiers are warranted by this tree: 2 = Lean proof passing
   the axiom audit, any compiler axioms recorded on the card as
   `assumes: compiler`, plus independent whole-statement fidelity audit; 1 =
   independent, fresh-context adversarial verification; 0 = author-recorded. The
   complete warrant for each tier is stated in `wiki/anatomy.md` "Tiers". Never
   promote your own work or claim a tier the retained evidence cannot support.
3. **Timelessness.** Retained pages explain the mathematics and reusable
   procedures. Run logs, active assignments, budgets, queues, and session notes
   belong in ignored `tmp/`, local runtime storage, or outside the repository. A
   fresh clone must need no previous-run cleanup. `wiki/anatomy.md` states the
   rule.
4. **Re-runnable evidence.** Verify a claim by running its `evidence/main.py`.
   Cached success output warrants nothing. Preserve necessary witnesses, exact
   inputs, and independent verification records with the mathematical claim. A
   verification record identifies its subject by git identity (see convention
   9). A path change must not change a check or the statement it audited. See
   `wiki/evidence.md` "Local executable evidence".
5. **Generated views.** Never hand-edit `collatz/lemmas.md`,
   `collatz/standing.md`, `lean/Manifest.json`, or wiki index link rows. Fix
   their source and regenerate. See `wiki/anatomy.md` "Generated views".
6. **Gates before commits.** Wiki update and lint must be clean on all three
   roots, and every other leg of the repository battery, including pre-commit,
   must pass. Lean changes require the complete Lean gate: build, axiom audit,
   and self-test stamp validation (`lean/scripts/gate.sh`). Use
   `collatz gate --lean` for the full battery. See `wiki/tools.md` "Gate battery
   contract".
7. **Claim IDs.** `L<n>` IDs are immutable and never reused. Coordinate new
   allocations with the maintainers before parallel work; uniqueness is checked
   by the ledger. Existing claims retain their IDs when moved. See
   `wiki/anatomy.md` "Naming".
8. **Self-contained corpus.** Committed content must not depend on machine-local
   paths, private session artifacts, or prior campaign archives. Mathematical
   references and their required evidence must remain accessible to a reader of
   the repository. Committed files are identified by commit and path, not by
   byte hash (see convention 9). `wiki/anatomy.md` "Naming" and
   `wiki/evidence.md` state the rule.
9. **Git identity, not byte hashes.** A verification, review or acceptance
   record identifies what it examined by git identity: the commit and the
   repository-relative paths (line ranges and reading depth where it has them),
   and nothing else. The owner ruled that a live open-source repository does not
   byte-hash its own files unless they are gold, never to be changed; here the
   gold set is the short list under 'Gold pins' in `wiki/verification.md`, each
   with its reason on its own page. A SHA-256 otherwise appears only as a
   provenance line for bytes the repository does not own (downloaded source
   PDFs, upstream archives, web captures), in fingerprints that tooling
   regenerates (`lean/Manifest.json` declaration hashes,
   `lean/scripts/selftest.stamp`, generated Lean module headers and other
   generated views), in a digest of a computed mathematical object recorded as a
   result, and in a program's own record of what it ran with. No program refuses
   to run because another program's or page's hash changed; the gate and the
   tests exercise the programs. Filed records may be edited in place, keeping
   their subject revision, paths, scope, dates and verdict and removing names of
   people, seats, sessions and tool harnesses; see `wiki/verification.md`.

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
`wiki/tools.md` "Hooks contract" states the rest of the contract.

### Display gate

The display gate is a leg of this repository's battery: `collatz display-gate`
must pass before a commit, with the shared legs. `wiki/tools.md` "Display gate
contract" states the contract.
