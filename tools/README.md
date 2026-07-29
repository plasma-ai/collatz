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
- `tools.core.ledger` -- the generator behind `math/lemmas.md`.
- `tools.core.reflint` -- the repository reference linter.
- `tools.core.display_extinction` -- the display-equality extinction gate behind
  `tools display-gate` (rational and registered irrational decimal displays
  under `math/`).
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

## Usage

Regenerate the claim ledger (`math/lemmas.md`, one row per claim) from claim
`_index.md` frontmatter:

```shell
tools ledger --path math
tools ledger --path math --check   # report staleness; exit 1 when stale
```

The ledger is regenerated explicitly, never as a side effect of a wiki sweep:
run `tools ledger` after any claim edit and before `wiki update --path math`,
and let `--check` catch a stale view at the gate.

Lint every reference surface of the repository:

```shell
tools reflint --path .
```

The linter checks that every relative markdown path reference resolves
(including plain cross-root links between `math/` and `wiki/`), that every
wikilink under the wiki roots (`math/`, `wiki/`, `helm/`) resolves to a page or
asset, that generated files regenerate to an empty diff, that approach-ladder
entries under `math/` obey the door law (per-rung status vocabulary, one slug
per ladder, no nested ladders under lead or route entries), and -- when `lean/`
is present -- that the claim surface and `lean/Manifest.json` name each other
exactly: tier-2 claims name manifest declarations, manifest claim-surface
declarations belong to pinned claims whose status matches what was declared, and
every kernel dependency the manifest records for a claim is disclosed in that
claim's `depends_on` frontmatter. While `lean/` is absent the manifest check is
skipped with a note on stderr. Findings print as `path:line: message`
diagnostics; the exit code is the contract (0 clean, 1 findings).

Gate the decimal displays of the math tree:

```shell
tools display-gate --path .
```

The gate scans every `.md` and `.py` file under `math/`, reports each parsed
rational display with its original source line and exact direction, and verifies
the registered repaired and irrational sites; exit 0 means every display is
honest and every required site remains present and visible to the parser.

Install the repo-local git hooks (the pre-push backstop):

```shell
tools install-hooks
```

The installer writes `.git/hooks/pre-push` to refuse every push, per
`helm/orders.md` standing order 1 (no node or operator ever pushes this repo).
In a linked worktree the hook lands in the clone's shared common git directory,
so one install guards every checkout. Re-running is idempotent: the installer
overwrites only its own hook and refuses to clobber a pre-push hook it did not
write.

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
