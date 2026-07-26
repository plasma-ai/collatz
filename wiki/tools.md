---
name: tools
desc: |
  The shared Python layer: what tools/ provides (maps, orbit calculus,
  exact arithmetic, the evidence harness), the ledger generator and
  reference linter contracts, and how evidence code builds on them.
tags: []
sources: []
created: 2026-07-23T12:10:08Z
updated: 2026-07-23T12:10:08Z
---

# tools

`tools/` at the repository root is the shared Python package behind the corpus's
machine evidence (distribution `collatz-tools`, import name `tools`, one console
script `tools`). Install it editable with `pip install -e tools/`; verify it
with `python -m pytest` from `tools/`. Everything computes with exact integer
and `fractions.Fraction` arithmetic -- no floats anywhere. `tools/README.md`
documents the package itself; this page records the contracts other lanes build
against.

## Library surface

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
- `tools.core.harness` -- `Checker` (named checks, `[ok]`/`[FAIL]` transcript,
  `ALL CHECKS PASS` summary, `finish() -> exit code`) and
  `evidence_parser(description)` (argparse with the standard `--quick`).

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

## Ledger contract

`tools ledger [--path <math root>] [--check]` regenerates `math/lemmas.md` from
claim `_index.md` frontmatter: one row per claim with columns id | statement |
area | status | tier | lean | link, sorted by id. A claim is any `L<id>_<slug>`
folder holding an `_index.md` (`evidence/` and `library/` subtrees are never
scanned); an empty corpus yields a valid empty ledger. Generation preserves the
existing file's frontmatter byte-for-byte (the wiki sweep owns its stamps) and
rewrites only the body, so the gate is regenerate-and-diff-empty. Malformed
claim frontmatter (missing id or statement, id/folder mismatch, invalid status
or tier, tier on an open claim, tier 2 without `lean:`, duplicate ids) fails the
run, naming every offending file.

The math wiki runs the same generator automatically: `math/.wiki/wiki.py`
defines `MathWiki(Wiki)`, whose `update()` regenerates the ledger before the
normal sweep (dry runs write nothing and report a stale ledger as a would-change
file). Wiki hooks execute only for trusted roots, and trust is keyed to the
resolved root path -- run `wiki trust --path math` once per clone (each worktree
counts as its own clone) before the first `wiki update --path math`.

## Reference linter contract

`tools reflint [--path <repo root>]` checks three surfaces and exits nonzero on
findings (`path:line: message` on stdout, advisory notes on stderr):

1. Every relative path reference in the repository's markdown resolves on disk,
   including plain cross-root links between `math/` and `wiki/`. External URLs,
   anchors, and code-masked text are out of scope; absolute paths are findings.
   Wikilinks belong to `wiki lint`.
2. Generated files regenerate to an empty diff (today: the ledger).
3. The claim surface and `lean/Manifest.json` join coherently, both directions.
   Forward: every `tier: 2` claim's `lean:` declaration appears in the manifest.
   Kernel-dependency disclosure: every id in a manifest claim row's `depends`
   list (the other claims whose namespace constants the proof closure reaches)
   must appear in that claim page's `depends_on` — a kernel proof never rides an
   undisclosed input. Backward: every claim-surface declaration there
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

**Manifest schema the linter reads** (the contract for `lake exe audit`): either
a JSON array of fully qualified declaration-name strings, or an object whose
`declarations` array holds strings or objects carrying a `name` field. Anything
else is a finding.
