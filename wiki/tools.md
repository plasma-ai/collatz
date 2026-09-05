---
name: tools
desc: |
  The shared Python layer: what tools/ provides (maps, orbit calculus,
  exact arithmetic, the evidence harness), the ledger generator, reference
  linter, display gate, and hook installer contracts, and how evidence
  code builds on them.
tags: []
sources: []
created: 2026-07-23T12:10:08Z
updated: 2026-09-05T00:00:00Z
---

# tools

`tools/` at the repository root is the shared Python package behind the corpus's
machine evidence (distribution `collatz-tools`, import name `tools`, one console
script `tools`). Install it editable with `pip install -e tools/`; verify it
with `python -m pytest` from `tools/`. Everything computes with exact integer
and `fractions.Fraction` arithmetic -- no floats anywhere. `tools/README.md`
documents the package itself; this page records the contracts contributors build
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

`tools ledger [--path <corpus root>] [--check]` regenerates `collatz/lemmas.md`
from claim `_index.md` frontmatter: one row per claim with columns id |
statement | area | status | tier | lean | link, sorted by id. A
`standing: stale` mark renders inside the status cell (`proved (stale)`). A
claim is any `L<id>_<slug>` folder holding an `_index.md` under
`collatz/theory/` (research, library, and evidence subtrees are not claim
homes); an empty corpus yields a valid empty ledger. Generation preserves the
existing file's frontmatter byte-for-byte (the wiki sweep owns its stamps) and
rewrites only the body, so the gate is regenerate-and-diff-empty. Malformed
claim frontmatter (missing id or statement, id/folder mismatch, invalid status,
standing, or tier, tier on an open claim, tier 2 without `lean:`, duplicate ids)
or a claim-shaped folder outside a legal claim home (outside theory or inside
another claim) fails the run, naming every offending file.

Regeneration is explicit, never a side effect of a wiki sweep: `tools ledger`
writes the view, `tools ledger --check` reports staleness without writing (exit
1 when stale). Run the writer before `wiki update --path collatz` so a claim
edit and its ledger row land together. The gate's ledger comparison and
`wiki update --check` report stale generated views without rewriting them.

**The stream convention, shared by every command:** findings/issues print to
stdout; advisory notes and informational detail print to stderr. Scripted
consumers branch on the exit code and parse stdout only — a parser reading
stderr as findings rewrites a recorded mis-triage class.

## Reference linter contract

`tools reflint [--path <repo root>]` checks six surfaces and exits nonzero on
findings (`path:line: message` on stdout, advisory notes on stderr):

1. Every relative path reference in the repository's markdown resolves on disk,
   including plain cross-root links between `collatz/` and `wiki/`. External
   URLs, anchors, and code-masked text are out of scope; absolute paths are
   findings. Wikilinks belong to the wikilink sweep.
2. Every wikilink under the wiki roots (the mathematics, repository guidance,
   and optional integration manual) resolves to a page or asset -- `wiki lint`
   is blind to directory-form targets that never arrive, so this sweep owns
   them; code-masked and placeholder targets never count.
3. Generated files regenerate to an empty diff (today: the ledger).
4. Claim ids and claim directory shapes stay inside `collatz/theory/`. Research
   has no required lead/route/door taxonomy; its optional organizing labels do
   not create claims or verification tiers.
5. The claim surface and `lean/Manifest.json` join coherently, both directions.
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
6. Machine-local references (convention 8): every tracked text file, read from
   `git ls-files` and swept UNMASKED (code spans and fences count -- driver
   source and run recipes leaked exactly there), is free of other-world
   references: absolute home paths (a leading slash before `Users/` or `home/`),
   the private temp root, and cross-world node estate paths (a dotted node name
   under the estate directory). Private runtime data must not appear in the
   publication tree. Outside a Git checkout the tracked-file sweep is skipped
   with a note.

**Manifest schema the linter reads** (the contract for `lake exe audit`): either
a JSON array of fully qualified declaration-name strings, or an object whose
`declarations` array holds strings or objects carrying a `name` field. Anything
else is a finding. Claim rows ride the object form's `claims` array (`id`: an
`L<n>` string, `depends`: a list of `L<n>` strings); the kernel-dependency check
reads only what the manifest records, so a manifest emitted without claim rows
silently skips it.

## Display gate contract

`tools display-gate [--path <repo root>]` scans corpus `.md` and `.py` files
under `collatz/` and reports recognized rational equality displays with their
source lines and exact directions. The rational checks use a restricted integer
arithmetic grammar; registered repaired and irrational sites have separate
checks. Exit 0 means those checks pass and the required sites remain present.
Exponent expressions and unregistered irrational displays are outside that
coverage and need separate justification.

## Gate battery contract

`tools gate [--path <repo root>] [--lean] [--precommit/--no-precommit]` runs the
whole binding convention-6 battery as one command with a per-leg summary line
(`[PASS]`/`[FAIL]`/`[SKIPPED]`, failures on stdout, the rest on stderr) and a
single exit code: the generated ledger current, `wiki update --check` +
`wiki lint` clean per wiki root present, the reference linter clean, the display
gate clean, the tools test suite green, and pre-commit clean. The Lean legs
(`lake build` + `lake exe audit --check`) are heavy and opt-in via `--lean`;
skipped legs print SKIPPED visibly — a skipped leg is never silently certified.

## Merge screen contract

The screen is optional coordination support when contributions have assigned
ownership or custody constraints. It does not replace the required repository
battery or establish the correctness of the mathematics.

`tools screen --owner <name> --docket <prefixes> --target <ref> --candidate <ref> [--id-block lo:hi] [--custody prefix=custodian]... [--anchor <rev>] [--admit CHECK:path --warrant '<text>']... [--exclude-prefix <prefix>]...`
is the integration gate's runnable carrier — the mechanical contract is
[[integration_gate]]'s: resolved hashes printed, the merge rehearsed uncommitted
in a self-managed scratch worktree, one verdict line per check (C1 scope, C2
custody, C3 ids, C4 tiers, C5 freshness, C6 gates, C7 refuted standing), and a
final verdict. Explicit private bookkeeping exclusions must be named with
`--exclude-prefix`; no runtime directory is excluded by default. Exit 0 iff no
BLOCK and the baseline holds (2 on a failed baseline). C6 runs the binding gates
on the rehearsed tree: wiki lint per touched root, the reference linter, the
display gate, plus the conditional legs — pytest when `tools/` is touched,
pre-commit on paths outside `collatz/` and `lean/`; a `lean/` touch is FLAGGED
(build + audit owed, never silently certified). A recorded waiver —
`--admit CHECK:path` paired in order with `--warrant '<text>'` — prints a
`[WAIVED]` verdict line carrying the warrant, so the screen's output is the
complete decision record: re-running with the recorded waivers reproduces the
decision, not just the blocks. Unused admissions are disclosed as notes.

## Hooks contract

`tools install-hooks [--path <repo root>]` installs the repository's optional
pre-push safeguard. A linked worktree shares the clone's common Git hooks, so
installation affects every checkout in that clone. The installer refuses to
overwrite a hook it does not own. Consult `tools/README.md` for the supported
publication policy and invocation; a local hook complements review and does not
make ordinary documentation timeless by itself.
