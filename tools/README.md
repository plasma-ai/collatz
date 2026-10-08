# tools

Shared tooling for the Collatz corpus: canonical maps, orbit calculus, the claim
ledger generator, the reference linter, the display-extinction gate, the gate
battery, the report-only evidence runner, the one-off audits, the merge screen,
and the repo-local hook installer.

The package holds the logic the corpus's machine evidence shares, so every
claim's `evidence/main.py` states its check against one set of exactly-defined
primitives instead of restating them:

- `tools.core.maps` -- the charter map `C`, the Terras shortcut map `T`, the
  Syracuse odd-to-odd map, and their generalized `(m, b)` steps. Step counts are
  never comparable across maps, so every function names its map.
- `tools.core.dyadic` -- 2-adic and p-adic valuations, odd parts, and the
  valuation of rationals.
- `tools.core.words` -- parity words, their affine data
  (`T^k(n) = (m^a n + rho) / 2^k`), residue-class words mod `2^k`, and exact
  cycle realizers `rho / (2^k - m^a)`.
- `tools.core.orbits` -- orbit iteration, hitting and stopping times, the
  coefficient stopping time, and cycle detection. Whether an orbit reaches 1 is
  the open question, so every search takes a required `max_steps` cap and
  answers `None` at exhaustion.
- `tools.core.exactlog` -- exact logarithm comparisons with integers only: the
  sign of `a + b*log2(3)` and certified `log2` enclosures.
- `tools.core.harness` -- the `Checker` pass/fail protocol and the standard
  `evidence/main.py` argument parser (`--quick`).
- `tools.core.ledger` -- the generator behind `wiki/lemmas.md` and
  `wiki/standing.md`.
- `tools.core.reflint` -- the repository reference linter.
- `tools.core.display_extinction` -- the display-equality extinction gate behind
  `collatz display-gate` (rational and registered irrational decimal displays
  under `wiki/` and `library/`).
- `tools.core.files` -- the working files and prospective tree ids the gate and
  the screen read, as a commit made now would see them.
- `tools.core.gate` -- the convention-6 gate battery behind `collatz gate`.
- `tools.core.evidence` -- the report-only evidence runner behind
  `collatz evidence`.
- `tools.core.audits` -- the report-only lead and license audits behind
  `collatz lead-audit` and `collatz license-audit`.
- `tools.core.screen` -- the merge screen behind `collatz screen`.
- `tools.core.hooks` -- the repo-local git hook installer (the pre-push
  backstop).

Everything computes with exact integer and `fractions.Fraction` arithmetic -- no
floats anywhere.

## Installation

The single Python project is configured at the repository root, not inside this
directory. From the repository root:

```sh
uv sync --group test --group lint --group type
uv run --no-sync pre-commit install
uv run --no-sync wiki config --path wiki
uv run --no-sync wiki config --path library
uv run --no-sync wiki config --path docs
uv run --no-sync wiki config --path campaign/guides
uv run --no-sync collatz gate
```

The root `pyproject.toml` owns the `collatz-tools` distribution, dependencies,
and check configuration. The tracked root `uv.lock` pins the development
environment in `.venv/`. The editable install exposes the `tools` import package
and the `collatz` console script. Run commands with `uv run --no-sync` from the
repository root so they use that environment.

## Usage

Regenerate the generated claim views from claim `_index.md` frontmatter under
`wiki/theory/`: the ledger (`wiki/lemmas.md`, one row per claim with the exact
statement) and the compact standing table (`wiki/standing.md`, the same rows
with a readable name in place of the statement). Library and research pages
never mint claim rows; research has no mandatory lead/route/door taxonomy:

```shell
uv run --no-sync collatz ledger --path .
uv run --no-sync collatz ledger --path . --check   # exit 1 when stale
```

The views are regenerated explicitly, never as a side effect of a wiki sweep:
run `collatz ledger` after any claim edit and before `wiki update --path wiki`,
and let `--check` catch a stale view at the gate.

Lint every reference surface of the repository:

```shell
uv run --no-sync collatz reflint --path .
```

The linter checks tracked and non-ignored untracked working files, including new
destinations of unstaged moves. Ignored scratch is excluded. Eight surfaces are
checked: every relative markdown path reference resolves (including plain
cross-root links between `wiki/` and `docs/`); every wikilink under the wiki
roots (`wiki/`, `library/`, `docs/`, `campaign/guides/`) resolves to a page or
asset; generated files regenerate to an empty diff (the ledger scan's
claim-frontmatter and claim-shape findings surface here); every `depends_on` id
names an existing claim; every tier or status a research page writes beside a
cited claim id is the ledger's and no refuted claim is cited as a warrant (the
cited-standing check, surface 5 of `docs/tools.md`); when `lean/` is present,
the claim surface and `lean/Manifest.json` name each other exactly (tier-2
claims name manifest declarations, manifest claim-surface declarations belong to
pinned claims whose status matches what was declared, and every kernel
dependency the manifest records for a claim is disclosed in that claim's
`depends_on` frontmatter; while `lean/` is absent this check is skipped with a
note on stderr); every tracked or non-ignored untracked text file is free of
machine-local references -- absolute home paths, the private temp root, and
paths into another checkout's `.fractal/` or `.worktrees/` tree -- with those
two trees themselves exempt and noted on stderr; and every tracked or
non-ignored untracked text file outside the retained copies and the records the
linter lists is free of retired conventions paths -- the thirteen conventions
pages and the `nodes/` folder named under the folder that held them before
2026-10-05, now the mathematics root, in a plain path, a relative link or a
wikilink -- with the dated note's marker block skipped and no `<name>.md` page
or `nodes/` folder at the top of that root taking one of the names. The two
markdown surfaces skip a converter canonical -- the `.md` at a held PDF's stem
in its `library/<folder>/`, the paper's own words in full and never a page.
Findings print as `path:line: message` diagnostics; the exit code is the
contract (0 clean, 1 findings).

Command errors exit 2; completed checks with failing findings exit 1.

Gate the decimal displays of the math tree:

```shell
uv run --no-sync collatz display-gate
```

The gate scans corpus `.md` and `.py` files under `wiki/` and `library/` and
reports recognized rational equality displays with their original source lines
and exact directions. The rational checks use a restricted integer arithmetic
grammar; registered repaired and irrational sites have separate checks. The
registers are the module-level tables `REPAIRED_SITES` and
`REGISTERED_IRRATIONAL` in `tools/core/display_extinction.py`, so registering a
site is a tools change covered by the tools test suite. Exit 0 means those
checks pass and the required sites remain present. Exponent expressions and
unregistered irrational displays are outside that coverage and need separate
justification. The scan skips a converter canonical -- the `.md` at a held PDF's
stem in its `library/<folder>/`, the paper's own words in full and never edited
to satisfy a check. The scan also skips any path with a dot-directory part, such
as the converter's record files under `.convert/`.

Check the problem folders and their claim pages against the claims schema:

```shell
uv run --no-sync collatz problem-claims --path .
uv run --no-sync collatz problem-claims --path . --settled   # a provisional standing fails
uv run --no-sync collatz problem-claims --path . --write     # set the derived values first
```

The check reads every problem page under `wiki/problems/` and the claim pages of
its `claims/` folder and prints one line per schema defect (keys and
vocabularies, claim page names, the `authors` list between `desc` and `status`,
the evidence order, the shape of `links`, the **Covers.** and **Depends on.**
paragraphs, the dependency rule, the `parts` and `settles` labels of a
multi-part problem and the derivation of each problem's `status` and `claim`),
and one note per dependence on a library result page with the page's read
status; a claim page without `authors`, and a problem with no claim page, which
keeps its provisional standing, are counted as transition debt unless
`--settled` makes each a finding, and repeatable `--problem <slug>` options
scope the write and the check alike to the named folders. The same check is the
`problem claims` leg of `collatz gate`, which accepts `--settled` too. Exit 0
means no findings, 1 findings, 2 a command or usage error.

Install the repo-local git hooks (the pre-push backstop):

```shell
uv run --no-sync collatz install-hooks
```

The installer writes `.git/hooks/pre-push` to reject pushed tips containing
runtime records, then hands the pushed refs to `git lfs pre-push`, which uploads
the objects behind the PDF pointers and fails the push with exit 2 when git-lfs
is not installed. It permits clean main and contribution branches.
`.worktrees/`, `tmp/`, and `wiki/tmp/` are rejected whole; `.worktrees/` is the
directory where the Fractal harness keeps the per-node Git worktrees it checks
out, hidden from the index by the harness-managed `info/exclude` rather than by
`.gitignore`. Under `.fractal/` the guard mirrors Fractal's own publication law,
read from the Fractal 1.3.0 package, so a tracked node seed publishes while
runtime state cannot:

- **Rejected anywhere under `.fractal/`**: every name Fractal's exclude template
  hides (`fractal/_assets/git/exclude`, kept in lockstep with the loop marker
  constants in `fractal/constants.py`) together with its commit pipeline's stage
  excludes (`_STAGE_EXCLUDES` in `fractal/core/commit.py`): `.db`, `.db-*`,
  `registry.db`, `registry.db-*`, `.status`, `.paused`, `.pause_abort`,
  `.headless`, `headless.log`, `.pgid`, `.step_pgid`, `.pgid.lock`, `.socket`,
  `.session`, `config.json.lock`, `setup.log`, `claude.err`, `codex.err`,
  `grok.err`, `opencode.err`, `omp.err`, `.*-*.tmp`, and the directories `tmp/`,
  `.agents/`, `.claude/`, `.codex/`, `.grok/`, `.opencode/`, `.omp/`,
  `skills/.system/`, `.wiki/cache/`, `.obsidian/`, `__pycache__/`, and `.venv/`.
- **Allowed in an estate `.fractal/<branch>/`**: exactly the commit pipeline's
  record allowlist (`_RECORD_FILES`, `_RECORD_DIRS`, `_RECORD_SUFFIXES`,
  `_TOOL_STATE_DIRS`, and `_TOOL_STATE_FILES` in `fractal/core/commit.py`):
  `NODE.md`, `config.json`, and `_template.toml` at the estate root, and under
  `memory/`, `plans/`, `scripts/`, `skills/`, and `steps/` only files with the
  suffixes `.csv`, `.json`, `.md`, `.sh`, `.toml`, `.tsv`, `.txt`, `.yaml`, or
  `.yml`, where `.wiki/` and `.gitkeep` are the only dot-named entries. Every
  other estate path is rejected, and so is any file directly under `.fractal/`
  except the project's settings file `.fractal/.settings.json` (the shared
  project-wiki folder, `docs`, which Fractal reads once at `fractal init`).

`fractal track` lifts the user seed's self-ignore so that
`git add -- .fractal/<root branch>` stages exactly that record set; child
estates ride their own branches, and the squash toward the base never adds them.
In a linked worktree the hook lands in the clone's shared common Git directory;
the command prints the resolved path it wrote. Re-running is idempotent; the
installer rewrites only its own hook, replaces Git LFS's own pre-push hook
(written by `git lfs install` and by a clone made with the LFS filters set)
because the collatz hook performs that upload itself, and refuses to overwrite
any other hook. Run it after `git lfs install`; a later `git lfs install` inside
the clone sets the filters, reports `Hook already exists: pre-push` (exit 2),
and leaves the hook in place. Do not take its `git lfs update --force` advice,
which would replace the guard with LFS's stub (re-run `collatz install-hooks` if
that happens); `git lfs install --skip-repo` sets the filters without touching
hooks.

This is a **tip-tree check**, not a history or prose audit. It does not
recognize run records copied into ordinary documentation, and cannot establish
that prior commits are suitable for publication. Review contribution branches
and commit messages before publishing. Local campaign configuration and
integration procedures belong to the optional
[Fractal guides](../campaign/guides/_index.md).

`collatz gate` checks the current working files without requiring staging. Its
pre-commit leg includes non-ignored new files as well as tracked files,
excluding symlinks and paths below symlinked directories, and hands over every
path the pre-commit configuration's own top-level `files` and `exclude` patterns
cover, read from `.pre-commit-config.yaml` and applied as pre-commit applies
them, so the converter's sidecars and canonicals, the evidence records and the
Lean project apart from its README and gate scripts stay out of the hooks by the
one rule the hooks follow. Failed Git enumeration fails this mutating leg, even
without `--strict`; it never substitutes a filesystem walk. Read-only
reference/display inspection retains an explicit non-Git fallback and does not
establish complete Git publication coverage.

Lean's build, universal audit, and self-test stamp validation run through
`lean/scripts/gate.sh` with `collatz gate --lean`; otherwise they are visibly
marked skipped. `collatz gate --lean-if-changed` runs them only when the
prospective `lean/` tree differs from the validated-tree receipt
(`lean/.lake/validated.json`, written after a passing run whose inputs held
still), inputs that change while the legs run fail the leg, and a requested Lean
leg fails when `lean/scripts/gate.sh` refuses a cold `lean/.lake` cache (no
compiled mathlib objects) before any build or finds no `lake` at `lake build`.
`collatz gate --strict` fails any leg whose required tool (wiki, pre-commit) is
unavailable instead of skipping it.

Run the corpus's executable evidence and report, gating nothing:

```shell
uv run --no-sync collatz evidence --list
uv run --no-sync collatz evidence --quick --jobs 1
uv run --no-sync collatz evidence --select wiki/theory/g0_cycles/L1_cycle_bijection
```

`collatz evidence` finds every `main.py` under an `evidence/` folder of `wiki/`
or `library/`, plus programs declared `# evidence: entry`, runs each from the
repository root with the same interpreter, prints one line per program under the
stream convention, and writes a JSON Lines report under ignored `tmp/evidence/`.
The default run is each program's full declared computation; `--quick` is the
reduced run, `--lean` admits programs declared `lean` and unblocks the Lean
toolchain, `--jobs` sets how many owners run at once, and `--stop-file` names
the cooperative stop. Exit 0 means at least one program passed and none failed
or stopped; 1 a failure or nothing passed; 2 a command or usage error. The
third-party packages the evidence programs import live in the `evidence`
dependency group, a default group the sync above installs. No gate leg or hook
runs the command; `docs/tools.md` "Evidence command contract" states its rules.

Audit the lead pages' metadata and report, gating nothing:

```shell
uv run --no-sync collatz lead-audit
```

`collatz lead-audit` finds every lead page -- the `_index.md` of a folder
directly under a `leads/` folder of `wiki/`, among the tracked and non-ignored
untracked files -- and prints one line per defect in its frontmatter: a missing
or unknown `research_state` or `review_status`, a closed lead whose `desc` does
not begin with `Closed (<outcome>): ` or an unclosed lead whose `desc` does, a
`last_reviewed` that is not a calendar date `YYYY-MM-DD`, a target field
(`LEAD_TARGET_FIELDS` in `tools/constants.py`, empty here) missing or not a
nonempty list of distinct positive integers, a forbidden key
(`LEAD_FORBIDDEN_KEYS` there), or frontmatter that does not parse. It checks
keys and vocabulary only, never the prose, and writes nothing. Exit 0 means no
findings; 1 findings; 2 a command or usage error. No gate leg or hook runs the
command; `docs/tools.md` "One-off audits" states its rules.

Audit the library cards' license terms and report, gating nothing:

```shell
uv run --no-sync collatz license-audit
```

`collatz license-audit` finds every library card -- the `_index.md` of a folder
directly under `library/` (`LIBRARY_CARD_DEPTH` in `tools/constants.py`, 1
here), among the tracked and non-ignored untracked files -- and prints one line
per defect of its `license` key against the third-party files the card folder
holds (every file directly in it but its markdown pages and `.json` records, a
transcription whose file is not held, and the conversion sidecars beside no held
file): held files or sidecars without a `license`, a mapping for one held file
or a scalar for several, mapping keys that do not name exactly the held files in
byte order, a term outside the vocabulary (an SPDX license identifier, an
unversioned Creative Commons `LicenseRef-CC-*` term, `reserved` or `unstated`),
a held file under a term that is not an open license when the holding policy is
enforced (`LIBRARY_OPEN_TERMS_ONLY` in `tools/constants.py`, off here: files are
held under the terms the cards record), the term of a PDF disagreeing with its
arXiv record, a record naming a license URL with no mapping, or frontmatter that
does not parse. `reserved` terms whose arXiv record maps differently are notes,
as is a missing `library/`. It writes nothing. Exit 0 means no findings; 1
findings; 2 a command or usage error. No gate leg or hook runs the command;
`docs/tools.md` "License audit contract" states its rules. The same audit is the
`library licenses` leg of `collatz gate`.

`collatz screen` rehearses a candidate merge using ordinary Git and the corpus
checks. It checks the entire contribution by default. An integration that
separately removes runtime paths may explicitly pass `--exclude-prefix`; the
screen reports the excluded surface, and the caller remains responsible for
ensuring those paths are actually removed before publication.

Screened Python commands load the rehearsed checkout's own `tools` package and
root `pyproject.toml`, with isolated bytecode caches. They still use the
invoking Python environment. Project or lockfile changes therefore receive a
FLAG requiring a fresh environment, wheel/install, and entry-point check. The
screen does not prove lifetime uniqueness of an allocated claim ID; the
maintainer's allocation review remains required even when current-tree ID checks
pass. Missing pre-commit is a visible FLAG, not a passing check.

Library use from evidence code:

```python
import sys

from tools import Checker, stopping_time

checker = Checker()
checker.check('27 stops', stopping_time(27, max_steps=1000) == 59)
sys.exit(checker.finish())
```

`Checker.passed` requires at least one successful check and no failures.
`finish()` reports `NO CHECKS RUN` and returns 1 for an empty run, including
under optimized Python. Always propagate its exit code; reading or discarding
`summary()` does not terminate a process with the appropriate verdict.

## Development

Run the suite from the repository root:

```shell
uv run --no-sync python -m pytest
```

The suite drives the generated pre-push hook through real pushes, so it needs
`git-lfs` on `PATH`, as a clone does.

The root `tests/` mirrors the shared package and holds repository-wide tests.
Root pytest discovery is limited to `tests/` and `tools/`, including package
doctests. Mathematical evidence and campaign scripts are not collected. The
station deployment check, `campaign/scripts/validate_stations.py`, runs
separately under the campaign instructions; it is not part of pytest or the
repository gate.

Lint and type-check the tooling:

```shell
uv run --no-sync ruff check tools tests
uv run --no-sync ruff format --check tools tests
uv run --no-sync pyright
```

The `docs` (Sphinx) and `security` (`safety`) dependency groups are template
blocks carried from the org package template. The repository has no Sphinx
configuration and runs no `safety` audit, so no install step names them;
`uv sync` installs only the default `evidence` group unless asked.
