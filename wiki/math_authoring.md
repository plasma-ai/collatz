---
name: math_authoring
desc: |
  Mechanics of authoring claim pages under math/ with the wiki CLI:
  name normalization, link forms, generated stubs, formatting
  conventions, and the update/lint cycle. Complements anatomy.md
  (the law); this page is the tooling how-to.
tags: []
sources: []
created: 2026-07-23T11:43:30Z
updated: 2026-07-24T21:10:00Z
---

# math_authoring

Anatomy (`wiki/anatomy.md`) is the law of what a claim folder contains; this
page is how the `wiki` CLI behaves while you write one.

- **Names.** The math wiki's page `name:` is root-relative WITHOUT a `math/`
  prefix, and an `_index.md` takes its directory path as its name:
  `spine_potential/L24_windowed_descent_schema` is the claim index,
  `spine_potential/L24_windowed_descent_schema/_proof` its proof page.
  `wiki update --path math` rewrites nonconforming names -- write them correctly
  to keep diffs quiet.
- **Wikilinks.** A link to an index page uses the explicit `/_index` form:
  `[[spine_potential/_index|area chapter]]`,
  `[[spine_potential/L24_windowed_descent_schema/_index|L24]]`. A target that
  names the directory without `/_index` does not resolve, and `wiki lint` does
  not flag it -- `tools reflint` does: its wikilink sweep resolves every
  `[[target]]` under the wiki roots and reports the dangling ones. Same-folder
  non-index pages can use plain relative markdown links
  (`[_proof.md](_proof.md)`).
- **Claim frontmatter.** Wiki fields (name, desc, tags, sources, created,
  updated) PLUS the anatomy fields (id, statement, status, tier, lean,
  depends_on, and the optional standing) coexist in one block; `wiki update`
  preserves the anatomy fields and maintains `updated:`.
- **Generated stubs.** `wiki update --path math` creates `_index.md` stubs for
  new directories (e.g. `evidence/`) with `desc: ...` placeholders and generates
  the link blocks in every `_index.md`. Fill the stub descs yourself -- lint
  flags them -- and let the link blocks be regenerated, not hand-edited. Doors
  included: adding `doors/<slug>/` directories generates a `doors/_index.md`
  stub, and the claim index gets one generated `doors/` row -- hand-added
  per-door link rows on the claim index lint as broken links; reach individual
  doors through prose wikilinks instead. `leads/<slug>/` and `routes/<slug>/`
  directories get the identical treatment.
- **Index prose lives below the separator.** In any `_index.md` (area, theme, or
  claim), body prose written above or among the generated link rows is silently
  dropped on the next `wiki update` -- put narrative content BELOW the `***`
  separator (add the separator if the stub lacks one). This bites hardest on
  theme/organizing directories under thematic nesting, whose stubs generate with
  only link rows.
- **A list-item continuation line must not consist solely of a code-span path.**
  The linter reads a bare `` `path/to/page/` `` continuation line as a link row,
  which ends the list -- the NEXT `- ` item then lints as a wrapped list marker
  (reported at the next item's line, which hides the cause). Fold the path into
  flowing prose ("Filed at `path` (4 files, ...)") so words share its line.
- **Moving claims into theme subtrees.** `git mv` alone leaves every full-path
  wikilink stale (double-bracket `<area>/L..` forms with and without an
  `/_index` suffix, in prose, link rows, and `_proof.md` pages, from your own
  branch and from in-flight children). After a move, rewrite
  `<area>/L<id>_<slug>` -> `<area>/<theme>/L<id>_<slug>` across the math tree
  (match the prefix followed by `/`, `]`, `|`, or `)` to catch all link forms),
  then `wiki update` + `wiki lint` until silent.
- **The claim ledger is generated -- resolve its merge conflicts by
  regeneration.** `math/lemmas.md` is rebuilt from claim frontmatter by
  `tools ledger`; hand edits are overwritten. When parallel branches both add
  claims, every merge conflicts in `lemmas.md` -- never hand-merge the rows:
  take either side (`git checkout --ours math/lemmas.md`), run `tools ledger`
  over the merged filesystem, and commit the regenerated file.
- **Committed conflict markers block `wiki update` -- for everyone.** A merge
  can land literal conflict markers inside a page body (prose markers read as
  authored page text), and once committed they make `wiki update` refuse the
  whole path for every downstream branch that merges the commit. On the error,
  `grep -rn '<<<<<<<' --include='*.md'` the tree, resolve by checking the
  disputed wording against the pages it cites (prefer the side whose claims the
  cited page's frontmatter actually supports), and rerun.
- **Batch prose edits: guard the statement fields.** `statement:` frontmatter is
  the audited object of record -- fidelity audits match it clause-for-clause, so
  editorial sweeps (clock-words, dates, citations) must not touch it even when
  the offending phrase sits inside one. After any batch edit, run `tools ledger`
  and diff `math/lemmas.md`: the ledger is generated from statements, so an
  unexpected row change is a statement-field edit to revert.
- **A set-identity sentence names its quantification.** An equality of sets can
  be true under catalog semantics (an upper bound on every member's read set)
  and FALSE under the natural per-member realizability reading -- and a hostile
  reader takes the strongest reading, so the filing pen sharpens the quantifier
  ("readable catalog -- an upper bound on every individual word's read set,
  never a per-word realization statement") before the sentence ships.
- **A value quoted for a restricted window is recomputed over exactly that
  window.** Quoting the full-window value in a sentence that states a
  restriction files a wrong number even when the conclusion survives -- when a
  sentence states a restriction, recompute the quoted value under exactly that
  restriction at the pen.
- **Every sentence on a claim page is a claim surface -- write it as one.**
  Independent refutation lands mostly on consequence sentences ("hence X"),
  reproducibility and rerun notes, quoted counts, and exact boundary corners of
  a stated range, while the mathematical core survives; a refuted-as-stated
  verdict on any such sentence is a verdict against the pinned statement as
  written, and the surviving core earns standing only through a narrow repair
  and a fresh pass. At the pen: state exactly what the display proves and no
  more, name each boundary case of a range explicitly (proved, excluded, or not
  claimed), quote only figures recomputed under the sentence's own restriction,
  and prefer budget phrasing ("depletes at rate r, repaid by Z") to forcing
  phrasing ("forces Z") for quantitative consequences -- the verifier attacks
  each of these separately ([[nodes/verify|verify]]).
- **Evidence homes in practice.** Two facts to know when checking the anatomy's
  evidence layout (main.py, util/, assets/, output/) mechanically: `wiki update`
  generates a legal `_index.md` inside each `evidence/` directory (it is a wiki
  node), and running `main.py` leaves `util/__pycache__/` behind -- so gate the
  layout over tracked files (`git ls-files`), never a filesystem walk, or
  runtime artifacts and the generated index read as violations.
- **Generated descs propagate.** The link-row descriptions in an area
  `_index.md` are generated from each claim's own frontmatter `desc:`. Editing a
  link row by hand is silently overwritten on the next `wiki update` -- put the
  wording you want in the claim's `desc:` and let it propagate. Lint notes a
  `desc:` past 500 characters (a soft note that never fails the run), which
  bites on statement-heavy claim descs -- compress the desc rather than fighting
  the note; the exact statement belongs in the `statement:` field.
- **Evidence exit codes.** An `evidence/main.py` signals PASS only through its
  exit status: end `main()` by returning or `sys.exit`-ing `checker.finish()`.
  The harness's `summary()` returns the same PASS banner as a (truthy) string,
  so `sys.exit(checker.summary())` books exit 1 on success -- check the exit
  path, not the banner.
- **Never check with bare `assert`.** A leg built on bare `assert` (or a wrapper
  that asserts) passes vacuously under `python -O`: the asserts are stripped,
  the banner still prints, and exit 0 books green with zero verification
  performed. Use the shared `tools.Checker` (explicit pass/fail records,
  `-O`-immune) -- it is also the area convention for `main.py`. And when quoting
  an assertion count as evidence weight, count substantive checks: a per-step
  termination guard inside a loop can be >90 pct of a naive counter.
- **Check messages evaluate before the guard.** Python evaluates every argument
  at the call site, so an eagerly-evaluated f-string in a check's detail crashes
  the very path its condition guards --
  `check("q", d is not None and x/d < 1, f"{x/d}")` divides by `None` before
  `check` runs. When a message's expression is only defined under the guard,
  build the message conditionally and pass the prebuilt string.
- **Unary minus binds tighter than `%` in Python.** `-(D*rho) % L` computes
  `[-D·rho]_L`, not `[-x]_D` for `x = [D·rho]_L` -- compose modular reductions
  in two explicit steps. And when an audit check fails, decide check-bug vs
  product-bug BEFORE touching the product: the product can be right while the
  check is wrong.
- **Shell digest loops are a vacuous-success trap.** A zsh loop comparing
  unquoted `$var` digests word-splits to empty-vs-empty and passes on nothing.
  Byte-identity checks are done in Python -- hashlib over explicit paths, a
  printed table -- never in an unquoted shell loop.
- **A card's How-to-verify must run VERBATIM in place on bare `python3` at the
  filing pen.** A staged harness that resolves `--python` as a cwd-relative Path
  passes only for seats that feed absolute venv paths and silently fails bare
  invocation -- resolve interpreter arguments with a `shutil.which` resolver.
- **Frozen checkers keep their frozen-era names.** A verifier checker preserved
  verbatim under `evidence/verify/` follows the anatomy's verify-leg law:
  maintained, never re-derived — mechanical maintenance (paths, filenames,
  imports) is legal, the checks themselves are never edited, and provenance is
  the origin commit and the diff history against it, no hashes, no seals. Keep
  that diff history trivial to audit: when one frozen module imports a sibling
  by filename (`from l434 import ...`), renaming the sibling forces a matching
  edit inside the frozen file. Keep frozen files under their frozen-era names —
  even across a claim-id renumber — and put a preserved-labels note on the
  estate page instead of rewriting labels.
- **Stray `__pycache__`.** Running evidence leaves `evidence/__pycache__/`
  behind; the math wiki's `.wiki/settings.json` exclude patterns cover
  `**/__pycache__` alongside `util/`, `output/`, and `assets/`, so `wiki update`
  ignores it. Deleting the dirs
  (`find math -name __pycache__ -exec rm -rf {} +`) keeps trees clean but is
  hygiene, not a required pre-update step.
- **Clear battery/driver residue BEFORE `wiki update`/`wiki lint`.** Update on
  residue ADOPTS untracked junk into tracked link rows. Legal `output/` homes
  are exclude-covered; illegally named output homes (e.g. `final_output/`) are
  not, and a hurried commit sweeps them whole into the lead directory. Evidence
  drivers write only under git-excluded `output/` (or `--outdir`), never in
  place.
- **`git check-ignore` consults the index -- rule-coverage questions pass
  `--no-index`.** A path holding tracked files reports "not ignored" even when a
  rule matches it, so the naive sweep answers "does this hold committed
  content", never "do the rules cover this" (the two readings disagreed on 112
  of 130 output dirs in one fleet-wide sweep).
- **Full evidence batteries dirty other claims' outputs — restore before
  commit.** A full battery re-runs other claims' `evidence/main.py`, which can
  rewrite their committed outputs with run noise and drop new untracked output
  files. Committed outputs carry zero evidentiary weight (the green log is the
  evidence), so before committing: restore tracked outputs outside your write
  fence to HEAD bytes (`git show HEAD:<f> > <f>`) and delete stray untracked
  outputs. `wiki update --path math` will also auto-link a stray evidence output
  into that claim's generated evidence index — restore the index to HEAD bytes
  too.
- **A battery record predating a merge is stale for a finish gate whenever the
  merge changed the BYTES of any in-set leg** -- even with perfect leg-set
  equality, because coverage predicates are provenance-blind. The catch is a
  certificate-provenance check: the log must exhibit output only the live bytes
  print. (Witnessed on a leg whose census exponent changed form across a parent
  merge -- both forms' inequalities were true, so the tooth catches provenance,
  not a false statement.)
- **Profile before believing a full mode is compute-heavy.** A 45-minute full
  mode can be nothing but a per-sample rebuild bug (a DFA construction sitting
  inside a sample-generator loop; hoisted, the identical coverage ran in 15 s).
  Detached measurement runs also give no progress signal while stdout is
  buffered. Before recording a long measured runtime or splitting legs behind a
  `--deep` flag, profile the run piecewise with prints and a timeout -- most
  "expensive" evidence is a hoistable invariant, not real cost.
- **Formatting.** Lint rejects indented equation blocks inside list bullets --
  keep formulas inline in bullets, or lift the equation out of the list.
  Pre-commit excludes `math/` (the wiki gates own it), so mdformat never reflows
  claim pages at commit — and never run bare mdformat over `math/` yourself: it
  backslash-escapes wikilinks; `wiki update` owns the formatting.
- **A list line that is wholly one code span reads as blank.** Lint's
  wrap-mangle pass masks code spans before scanning, so a wrapped continuation
  line consisting entirely of one code span masks to whitespace -- which resets
  the scanner's open-list state, and the NEXT `- ` item is flagged as a "Wrapped
  list marker" (the reported line is the item after the culprit, not the
  culprit). Wrap so every line inside a list item keeps some prose: split a long
  inline tuple list into per-element spans joined by prose commas rather than
  one span broken across lines.
- **Decimal displays: fix the direction AND the marker.** `tools display-gate`
  classifies every parsed rational display by exact arithmetic; ROUND-UP always
  offends, and ROUND-DOWN offends too unless the display carries an ellipsis or
  truncation marker (`0.403...`). So "fixing" a rounded-up display by rounding
  it down without adding the marker keeps the gate red, and counting ROUND-UP
  lines undercounts offenses. Check a proposed fix against the parser directly
  (`tools.core.display_extinction.scan_text('x.md', text)` -- read
  `hit.offending`) before filing or radioing it.
- **Evidence gates pin exact counts, never invented thresholds.** A check like
  `pairs > 100_000` encodes a guess, not a fact, and fails for reasons unrelated
  to its subject (a probe once went red purely on its author's count-threshold
  guesses while the mathematics passed). Compute the exact count the declared
  grid forces, pin it per mode (`888` full / `152` quick), and let a mismatch
  mean what it says.
- **Out-of-sample means varying the controlling invariant.** Two checked cells
  that share the very invariant deciding the statement are one sample, not two
  -- "two-cell-checked" is not out-of-sample. Identify the invariant that
  controls the outcome and vary IT.
- **A battery green only inside the coincidence locus proves nothing about the
  constants.** A statement's explicit constants can be false while every checked
  profile sits exactly where the wrong and right forms coincide (a parameter at
  0, a dropped factor at 1). Identify the coincidence locus of wrong-vs-right
  and test OFF it: the battery includes a cell where every parameter the
  constants depend on is simultaneously nontrivial.
- **Witness pins catch what aggregate counts cannot.** A recount with a
  uniformly shifted base can pass its aggregate checks by coincidence; a named,
  fully-resolved witness row catches the shift immediately. Never ship a probe
  on aggregates alone -- every probe pins at least one fully-resolved witness
  row.
- **Runtime prose states measured, robust figures.** An evidence index that says
  "under 1 s" about a run measured at 0.988 s is true by 12 ms and reads false
  on any slower machine. Round runtime prose to figures that survive machine
  variance ("about fifteen seconds", "under two").
- **A heading is one line.** Never wrap a long heading by starting its
  continuation line with another `##` (at any level) -- a wrapped pair parses as
  TWO headings to every markdown reader and breaks anchors, tables of contents,
  heading greps, and section tooling. However long the heading runs, it stays on
  one line; if that is unbearable, shorten the heading and move the qualifiers
  into the section's first sentence.
- **Organizing indexes need body prose.** A family/organizing `_index.md` whose
  body is only generated link rows lints as `Empty content` -- write a short
  timeless family narrative after the `***` separator (what the family is, what
  its live door is), in addition to the `desc:` frontmatter.
- **No prose between link rows.** The index parser folds every non-blank line
  between two link rows into the PRECEDING row's description -- a rerun command
  or code fence placed mid-section silently becomes part of a row's desc, and
  lint surfaces it only indirectly (a `Missing period` naming a row whose
  visible desc plainly ends in one -- the folded prose is the real tail). Keep
  the link-row section pure rows; every rerun block, sentinel, and narrative
  goes after the `***` separator.
- **Cycle.** After adding or renaming pages: `tools ledger` when claim
  frontmatter changed, then `wiki update --path math`, fix what
  `wiki lint --path math` flags, repeat until lint is silent. Run the same cycle
  on the wiki root you touched.
