# tools

Shared tooling for the Collatz corpus: canonical maps, orbit calculus, the claim
ledger generator, the reference linter, the display-extinction gate, and the
repo-local hook installer.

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
- `tools.core.ledger` -- the generator behind `collatz/lemmas.md` and
  `collatz/standing.md`.
- `tools.core.reflint` -- the repository reference linter.
- `tools.core.display_extinction` -- the display-equality extinction gate behind
  `tools display-gate` (rational and registered irrational decimal displays
  under `collatz/`).
- `tools.core.hooks` -- the repo-local git hook installer (the pre-push
  backstop).

Everything computes with exact integer and `fractions.Fraction` arithmetic -- no
floats anywhere.

## Installation

```shell
pip install -e tools/
```

The editable install exposes the `tools` import package and the `tools` console
script.

To run the repository gate, install the test runner in the same environment:
`pip install pytest-xdist`. The test configuration uses its parallel workers;
installing the package alone does not install development dependencies.

## Usage

Regenerate the generated claim views from claim `_index.md` frontmatter under
`collatz/theory/`: the ledger (`collatz/lemmas.md`, one row per claim with the
exact statement) and the compact standing table (`collatz/standing.md`, the same
rows with a readable name in place of the statement). Library and research pages
never mint claim rows; research has no mandatory lead/route/door taxonomy:

```shell
tools ledger --path collatz
tools ledger --path collatz --check   # report stale views; exit 1 when stale
```

The views are regenerated explicitly, never as a side effect of a wiki sweep:
run `tools ledger` after any claim edit and before `wiki update --path collatz`,
and let `--check` catch a stale view at the gate.

Lint every reference surface of the repository:

```shell
tools reflint --path .
```

The linter checks tracked and non-ignored untracked working files, including new
destinations of unstaged moves. Ignored scratch is excluded. Every relative
markdown path reference must resolve (including plain cross-root links between
`collatz/` and `wiki/`), that every wikilink under the wiki roots (`collatz/`,
`wiki/`, `campaign/guides/`) resolves to a page or asset, that generated files
regenerate to an empty diff, and -- when `lean/` is present -- that the claim
surface and `lean/Manifest.json` name each other exactly: tier-2 claims name
manifest declarations, manifest claim-surface declarations belong to pinned
claims whose status matches what was declared, and every kernel dependency the
manifest records for a claim is disclosed in that claim's `depends_on`
frontmatter. While `lean/` is absent the manifest check is skipped with a note
on stderr. Findings print as `path:line: message` diagnostics; the exit code is
the contract (0 clean, 1 findings).

Gate the decimal displays of the math tree:

```shell
tools display-gate --path .
```

The gate scans corpus `.md` and `.py` files under `collatz/` and reports
recognized rational equality displays with their original source lines and exact
directions. The rational checks use a restricted integer arithmetic grammar;
registered repaired and irrational sites have separate checks. Exit 0 means
those checks pass and the required sites remain present. Exponent expressions
and unregistered irrational displays are outside that coverage and need separate
justification.

Install the repo-local git hooks (the pre-push backstop):

```shell
tools install-hooks
```

The installer writes `.git/hooks/pre-push` to reject pushed tips containing
runtime records under `.fractal/`, `.worktrees/`, `tmp/`, or `collatz/tmp/`. It
permits clean main and contribution branches. In a linked worktree the hook
lands in the clone's shared common Git directory. Re-running is idempotent; the
installer upgrades its previous blanket-denial hook and refuses to overwrite an
unrelated hook.

This is a **tip-tree check**, not a history or prose audit. It does not
recognize run records copied into ordinary documentation, and cannot establish
that prior commits are suitable for publication. Review contribution branches
and commit messages before publishing. Local campaign configuration and
integration procedures belong to the optional
[Fractal guides](../campaign/guides/_index.md).

`tools gate` checks the current working files without requiring staging. Its
pre-commit leg includes non-ignored new files as well as tracked files. Lean's
build and universal audit run with `tools gate --lean`; otherwise they are
visibly marked skipped. `tools gate --lean-if-changed` runs them only when the
prospective `lean/` tree differs from the validated-tree receipt
(`lean/.lake/validated.json`, written after a passing run whose inputs held
still), inputs that change while the legs run fail the leg, a cold `lean/.lake`
cache (no compiled mathlib objects) fails it instead of building from scratch,
and a missing `lake` fails a requested Lean leg. `tools gate --strict` fails any
leg whose required tool (wiki, pre-commit) is unavailable instead of skipping
it.

`tools screen` rehearses a candidate merge using ordinary Git and the corpus
checks. It checks the entire contribution by default. An integration that
separately removes runtime paths may explicitly pass `--exclude-prefix`; the
screen reports the excluded surface, and the caller remains responsible for
ensuring those paths are actually removed before publication.

Library use from evidence code:

```python
import sys

from tools import Checker, stopping_time

checker = Checker()
checker.check('27 stops', stopping_time(27, max_steps=1000) == 59)
sys.exit(checker.finish())
```

## Development

Run the suite from this directory:

```shell
python -m pytest
```

Lint:

```shell
ruff check . && ruff format --check .
```
